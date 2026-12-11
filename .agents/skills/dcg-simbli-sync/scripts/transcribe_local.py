"""Generate a labeled WebVTT transcript from a verified local recording."""

import argparse
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media", type=Path, required=True)
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--video-id", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", args.video_id):
        parser.error("Supply the verified YouTube video ID.")
    if not args.output.name.endswith(f"-{args.video_id}.machine.en.vtt"):
        parser.error("Use an output name ending in -VIDEO_ID.machine.en.vtt.")
    if args.output.exists():
        parser.error("Output exists. Review or reuse the saved transcript.")
    with TemporaryDirectory(prefix="dcg-transcript-") as temp:
        work = Path(temp)
        audio = work / "recording.wav"
        raw = work / "transcript"
        subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-i", str(args.media), "-vn",
             "-ac", "1", "-ar", "16000", "-c:a", "pcm_s16le", str(audio)],
            check=True,
        )
        subprocess.run(
            ["whisper-cli", "--no-gpu", "--no-prints", "-m", str(args.model),
             "-f", str(audio), "-l", "en", "-ovtt", "-of", str(raw)],
            check=True,
        )
        header, _, cues = raw.with_suffix(".vtt").read_text().partition("\n")
        if header.strip() != "WEBVTT" or not re.search(
            r"^\d\d:\d\d:\d\d\.\d+ --> ", cues, re.MULTILINE
        ):
            raise SystemExit("No valid timestamped transcript was generated.")
        note = (
            "NOTE Machine transcript generated from a matching local recording. "
            "Check wording and speaker attribution against the recording.\n"
            f"Source: https://www.youtube.com/watch?v={args.video_id}"
        )
        with args.output.open("x", encoding="utf-8") as output:
            output.write(f"WEBVTT\n\n{note}\n\n{cues.lstrip()}")


if __name__ == "__main__":
    main()
