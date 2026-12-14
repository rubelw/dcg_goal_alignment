"""Prepare a private review of Board question clips. Never edit the public page."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from difflib import SequenceMatcher
from urllib.parse import parse_qs, urlparse


ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "docs/dcg-board-questions.md"
LINK = re.compile(r"\[(Question|Response|Discussion|Comment) at [^\]]+\]\((https://[^)]+)\)")
CUE = re.compile(r"(?m)^(\d\d:\d\d(?::\d\d)?)[.,]\d+\s+-->[^\n]*\n")
STOP = set("a an are at by could did do does for from had has have how in is it of on or "
           "should that the their them there this to was we were what when who will with would you".split())


def seconds(value):
    result = 0
    for part in value.split(":"):
        result = result * 60 + int(part)
    return result


def tokens(value):
    return [word for word in re.findall(r"[a-z0-9]+", value.lower()) if word not in STOP]


def caption_windows(path):
    data = path.read_text(encoding="utf-8-sig")
    matches = list(CUE.finditer(data))
    cues = []
    for i, match in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(data)
        line = data[match.end():end].strip().partition("\n\n")[0]
        cues.append((seconds(match[1]), re.sub(r"<[^>]*>", "", line)))
    return [(time, " ".join(text for _, text in cues[i:i + 4]))
            for i, (time, _) in enumerate(cues)]


def locate(question, windows):
    target = tokens(question)
    if len(target) < 4:
        return []
    ranked = []
    for at, text in windows:
        words = tokens(text)
        overlap = len(set(target) & set(words))
        if overlap < 3 or overlap / len(set(target)) < 0.45:
            continue
        sequence = SequenceMatcher(None, target, words, autojunk=False).ratio()
        score = (sequence + overlap / len(set(target))) / 2
        ranked.append((score, at))
    leads = []
    for score, at in sorted(ranked, reverse=True):
        if all(abs(at - lead["seconds"]) > 15 for lead in leads):
            leads.append({"seconds": at, "text_similarity": round(score, 3)})
        if len(leads) == 3:
            break
    return leads


def private_path(path, base):
    path = (base / path).resolve()
    if path.is_relative_to(ROOT):
        raise ValueError("Put configuration, recordings, references, and reports outside the checkout.")
    return path


def parse_link(url):
    args = parse_qs(urlparse(url).query)
    return args["v"][0], int(args["t"][0].removesuffix("s"))


def questions(section):
    match = re.search(rf"(?ms)^## .*?\{{#{re.escape(section)}\}}\n(.*?)(?=^## |\Z)",
                      PAGE.read_text())
    if not match:
        raise ValueError(f"Unknown meeting section {section!r}. Use the heading anchor.")
    for block in re.split(r"(?m)^### ", match[1])[1:]:
        heading, _, rest = block.partition("\n")
        metadata = rest.strip().splitlines()[0]
        label = re.match(r"\*\*(.*?)\*\*", metadata)[1]
        links = {kind: parse_link(url) for kind, url in LINK.findall(block)}
        yield heading, label, links


def review(settings, section, base, min_similarity, include_same_recording, group_matching=False):
    import numpy as np
    import sherpa_onnx

    meeting = settings["meetings"][section]
    recordings = {key: private_path(value, base) for key, value in meeting["recordings"].items()}
    attendees = set(meeting["attendees"])
    windows = {key: caption_windows(private_path(value, base))
               for key, value in meeting.get("captions", {}).items()}
    model = private_path(settings["model"], base)
    engine = sherpa_onnx.SpeakerEmbeddingExtractor(
        sherpa_onnx.SpeakerEmbeddingExtractorConfig(model=str(model), num_threads=2)
    )

    def embedding(path, start, end):
        if start < 0 or end - start < 3:
            raise ValueError("A comparison needs at least three seconds of audio.")
        result = subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-ss", str(start), "-i", str(path),
             "-t", str(end - start), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
            capture_output=True, check=True, timeout=30,
        )
        waveform = np.frombuffer(result.stdout, dtype="<f4")
        if waveform.size < 48000 or not np.isfinite(waveform).all() or np.max(np.abs(waveform)) < 0.001:
            raise ValueError("Clip is too short or quiet for a comparison.")
        stream = engine.create_stream()
        stream.accept_waveform(16000, waveform)
        stream.input_finished()
        vector = np.asarray(engine.compute(stream))
        norm = np.linalg.norm(vector)
        if not np.isfinite(norm) or norm == 0:
            raise ValueError("No usable voice vector.")
        return vector / norm

    reference_vectors = []
    for ref in settings["references"]:
        path = private_path(ref["recording"], base)
        if ref["name"] not in attendees:
            continue
        if path in recordings.values() and not include_same_recording:
            continue
        reference_vectors.append((ref, path, embedding(path, ref["start"], ref["end"])))

    def rank(vector, clips):
        best = {}
        for ref, path, ref_vector in reference_vectors:
            same_recording = any(path == recording for recording, _, _ in clips)
            if any(path == recording and ref["start"] < end + 3 and ref["end"] > start - 3
                   for recording, start, end in clips):
                continue
            name = ref["name"]
            score = float(vector @ ref_vector)
            if name not in best or score > best[name]["cosine"]:
                best[name] = {"name": name, "cosine": score, "reference": ref["evidence"],
                              "same_recording": same_recording}
        return sorted(best.values(), key=lambda item: item["cosine"], reverse=True)[:3]

    rows = []
    groups = {}
    for question, label, links in questions(section):
        row = {"question": question, "public_label": label, "status": "review needed"}
        rows.append(row)
        clip = meeting.get("clips", {}).get(question)
        source = links.get("Question") or links.get("Comment")
        if clip:
            video, start, end = clip["video"], clip["start"], clip["end"]
        elif source:
            video, start = source
            responses = [time for kind, (key, time) in links.items()
                         if kind in ("Response", "Discussion") and key == video and time >= start]
            if not responses:
                row.update(video=video, start=start, status="clip end needs review")
                continue
            end = min(start + 9, min(responses))
        else:
            row["status"] = "question timestamp needs review"
            row["timestamp_leads"] = [
                {"video": video, **lead}
                for video, cues in windows.items() for lead in locate(question, cues)
            ]
            continue
        row.update(video=video, start=start, end=end)
        if video not in recordings:
            row["status"] = "matching local recording unavailable"
            continue
        if end - start < 3:
            row["status"] = "short question clip needs review"
            continue
        try:
            vector = embedding(recordings[video], start, end)
        except (ValueError, subprocess.SubprocessError):
            row["status"] = "could not score local question clip"
            continue
        clip_info = (recordings[video], start, end)
        row["voice_leads"] = rank(vector, [clip_info])
        row["automatic_candidate"] = next(
            (lead for lead in row["voice_leads"] if lead["cosine"] >= min_similarity),
            None,
        )
        for number, members in groups.items():
            if all(float(vector @ member) >= 0.79 for _, member, _ in members):
                members.append((row, vector, clip_info))
                row["group"] = number
                break
        else:
            number = len(groups) + 1
            groups[number] = [(row, vector, clip_info)]
            row["group"] = number
    if group_matching:
        for members in groups.values():
            if len(members) < 2:
                continue
            center = np.mean([vector for _, vector, _ in members], axis=0)
            center /= np.linalg.norm(center)
            leads = rank(center, [clip for _, _, clip in members])
            if not leads or leads[0]["cosine"] < min_similarity:
                continue
            candidate = leads[0]
            if len(leads) > 1 and candidate["cosine"] - leads[1]["cosine"] < 0.05:
                continue
            named = {row["public_label"].split(" (", 1)[0] for row, _, _ in members
                     if any(marker in row["public_label"]
                            for marker in ("user-confirmed", "minutes and", "audio and video"))}
            if named and named != {candidate["name"]}:
                continue
            for row, _, _ in members:
                row["group_voice_lead"] = candidate
                individual = row["voice_leads"]
                if (not row["automatic_candidate"] and individual
                        and individual[0]["name"] == candidate["name"]
                        and individual[0]["cosine"] >= min_similarity - 0.05):
                    row["automatic_candidate"] = {**candidate, "basis": "speaker group"}
    return {"meeting": section, "min_cosine_similarity": min_similarity,
            "includes_same_recording": include_same_recording,
            "group_matching": group_matching,
            "note": "Private leads only. Cosine similarity is not a probability. "
                    "Check the recording before naming a questioner.",
            "questions": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True, type=Path, help="Private JSON configuration")
    parser.add_argument("--meeting", required=True, help="Meeting section anchor")
    parser.add_argument("--output", required=True, type=Path, help="Private JSON report outside the checkout")
    parser.add_argument("--min-similarity", type=float, default=0.70,
                        help="Minimum cosine similarity for a private automatic candidate (default: 0.70)")
    parser.add_argument("--include-same-recording", action="store_true",
                        help="Also compare confirmed clips from separate parts of the same recording")
    parser.add_argument("--group-matching", action="store_true",
                        help="Also rank consistent groups against independent reference clips")
    args = parser.parse_args()
    if not 0 <= args.min_similarity <= 1:
        parser.error("--min-similarity must be between 0 and 1")
    try:
        config = private_path(args.config, Path.cwd())
        output = private_path(args.output, Path.cwd())
        if output == config or output.exists():
            raise ValueError("Choose a new report filename.")
        result = review(json.loads(config.read_text()), args.meeting, config.parent,
                        args.min_similarity, args.include_same_recording, args.group_matching)
        with os.fdopen(os.open(output, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "w") as stream:
            json.dump(result, stream, ensure_ascii=False, indent=2, allow_nan=False)
            stream.write("\n")
        print(f"Reviewed {len(result['questions'])} question entries. Private report saved.")
    except (OSError, ValueError, KeyError, TypeError, ModuleNotFoundError, subprocess.SubprocessError) as error:
        print(f"Speaker review could not run ({type(error).__name__}). "
              "Check the private configuration, local files, and dependencies.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
