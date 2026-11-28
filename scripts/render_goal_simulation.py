"""Scroll the full Codex transcript and saved documents in a silent video."""
import argparse
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from textwrap import fill

FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"


def draw_thread(turns, image, header):
    body = []
    document = header.startswith("FILES")
    page_color = "#FFFFFF" if document else "#161820"
    panel_color = "#F3F6FA" if document else "#262A38"
    text_color = "#16243B" if document else "#FFFFFF"
    y = 92

    def panel(label, message, color):
        nonlocal y
        lines = "\n".join(fill(line, width=66) for line in message.strip().splitlines())
        height = 75 + 30 * len(lines.splitlines())
        body.extend(["-fill", panel_color, "-draw", f"roundrectangle 43,{y} 917,{y+height} 15,15",
                     "-fill", color, "-pointsize", "20", "-annotate", f"+64+{y+13}", label,
                     "-fill", text_color, "-pointsize", "23", "-interline-spacing", "2",
                     "-annotate", f"+64+{y+49}", lines.replace("%", "%%")])
        y += height + 16

    for role, message in turns:
        if role == "Codex":
            panel("Codex", message, "#ADCFFF")
        elif document:
            panel(role, message, "#164777")
        else:
            panel(f"You · {role}", message, "#C9ECB6")
    height = max(740, y + 28)
    subprocess.run(
        ["magick", "-size", f"960x{height}", f"xc:{page_color}", "-font", FONT,
         "-gravity", "northwest", "-fill", text_color, "-pointsize", "20",
         "-annotate", "+48+29", header,
         *body, str(image)], check=True,
    )
    return height


def render(script, destination):
    messages = re.split(r"^## (.+)$", script.read_text(), flags=re.M)[1:]
    turns = list(zip(messages[::2], messages[1::2]))
    if not turns or len(turns) % 2:
        raise ValueError("Add a complete input and response pair.")
    for typed, reply in zip(turns[::2], turns[1::2]):
        if typed[0] == "Codex" or reply[0] != "Codex":
            raise ValueError("Each input must be followed by a Codex response.")

    destination.mkdir(parents=True, exist_ok=True)
    video = destination / "goal-helper-simulation.mp4"
    chapters = [("CODEX CHAT  /  DCG GOAL HELPER  /  FICTIONAL PRACTICE", turns)]
    outputs = ("socratic-board-vision-drafts.md", "socratic-reading-goal.md")
    for number, filename in enumerate(outputs, 1):
        document = script.with_name(filename).read_text()
        sections = re.split(r"^#{1,3} (.+)$", document, flags=re.M)[1:]
        sections = [
            (heading, re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", content).replace("**", ""))
            for heading, content in zip(sections[::2], sections[1::2])
        ]
        chapters.append((f"FILES  /  DOCUMENT {number} OF {len(outputs)}  /  FICTIONAL PRACTICE",
                         [("Folder and filename", f"analysis/examples/{filename}"), *sections]))

    with TemporaryDirectory() as work:
        folder = Path(work)
        clips = []
        for index, (header, content) in enumerate(chapters):
            image = folder / f"thread-{index}.png"
            clip = folder / f"chapter-{index}.mp4"
            height = draw_thread(content, image, header)
            viewport, fps, speed = 740, 12, 22
            travel = max(0, height - viewport)
            duration = 3 + travel / speed + 6
            # Cache the image and scroll a viewport with a hold at each chapter boundary.
            scroll = (f"loop=loop=-1:size=1:start=0,setpts=N/({fps}*TB),"
                      f"crop=960:{viewport}:0:'max(0,min({travel},(n/{fps}-3)*{speed}))'")
            subprocess.run(
                ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps),
                 "-i", str(image), "-vf", scroll, "-t", f"{duration:.3f}", "-an",
                 "-c:v", "libx264", "-pix_fmt", "yuv420p", str(clip)], check=True,
            )
            clips.append(f"file '{clip.name}'")
        playlist = folder / "chapters.txt"
        playlist.write_text("\n".join(clips) + "\n")
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0",
             "-i", str(playlist), "-c", "copy", "-movflags", "+faststart", str(video)],
            check=True,
        )
    render_readme_loop(video, destination / "goal-helper-loop.webp")


def render_readme_loop(video, output):
    with TemporaryDirectory() as work:
        frames = Path(work)
        subprocess.run(
            ["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf", "fps=3,scale=640:-1",
             str(frames / "frame-%05d.png")], check=True,
        )
        subprocess.run(
            ["img2webp", "-loop", "0", "-lossy", "-q", "62", "-d", "333",
             *map(str, sorted(frames.glob("frame-*.png"))), "-o", str(output)], check=True,
        )



if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("script", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    render(args.script, args.destination)
