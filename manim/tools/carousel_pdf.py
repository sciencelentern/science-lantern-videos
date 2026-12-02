"""Build a LinkedIn PDF carousel from a rendered step video.

    python carousel_pdf.py VIDEO.mp4 MARKS.json COVER.png OUT.pdf [--slides DIR]

One slide per step: the last fully built frame of that step (diagram + caption),
taken just before the stage clears or the next caption appears. Slide 1 is COVER.
MARKS.json is written by the scene: [["cover", t], ["start", t], ["end", t], ...].
"""
import argparse
import json
import shutil
import subprocess
from pathlib import Path

import img2pdf

CAPTION_SWAP = 0.45 + 0.25      # caption cross-fade + step-bar fill, before a "start" mark


def frame(video, t, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("marks"); ap.add_argument("cover"); ap.add_argument("out")
    ap.add_argument("--slides", help="also keep the slide PNGs here")
    ap.add_argument("--title", default="The Science Lantern")
    a = ap.parse_args()
    marks = json.loads(Path(a.marks).read_text())
    tmp = Path(a.out).with_suffix(".slides")
    tmp.mkdir(parents=True, exist_ok=True)
    pages = [tmp / "00.png"]
    from PIL import Image
    Image.open(a.cover).convert("RGB").save(pages[0])
    n = 0
    for i, (kind, t0) in enumerate(marks):
        if kind != "start":
            continue
        nk, t1 = marks[i + 1] if i + 1 < len(marks) else ("end", t0 + 5)
        t = t1 - 0.08 if nk == "end" else t1 - CAPTION_SWAP - 0.08
        n += 1
        p = tmp / f"{n:02d}.png"
        frame(a.video, t, p)
        pages.append(p)
    Path(a.out).write_bytes(img2pdf.convert([str(p) for p in pages], title=a.title, author="O. Dabou, PhD"))
    if a.slides:
        dst = Path(a.slides)
        dst.mkdir(parents=True, exist_ok=True)
        for p in pages:
            shutil.copy(p, dst / p.name)
    shutil.rmtree(tmp)
    print(f"{a.out}: {len(pages)} pages, {Path(a.out).stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
