"""Cut a rendered LinkedIn video into one looping GIF per step (for multi-image posts).

    python step_gifs.py VIDEO.mp4 MARKS.json OUT_DIR [--width 720] [--fps 12] [--hold 2.0]

MARKS.json is written by the scene: [["cover", t], ["start", t], ["end", t], ...].
Each step runs from its "start" to the next mark; the last frame is held for --hold
seconds so the caption can be read before the loop restarts. The cover is saved as a PNG.
"""
import argparse
import json
import subprocess
from pathlib import Path


def gif(video, t0, t1, out, width, fps, hold, colors):
    vf = (f"fps={fps},scale={width}:-1:flags=lanczos,tpad=stop_mode=clone:stop_duration={hold},"
          f"split[a][b];[a]palettegen=max_colors={colors}:stats_mode=diff[p];"
          f"[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-t", f"{t1 - t0:.3f}", "-i", str(video),
                    "-vf", vf, "-loop", "0", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("marks"); ap.add_argument("out")
    ap.add_argument("--width", type=int, default=720)
    ap.add_argument("--fps", type=int, default=12)
    ap.add_argument("--hold", type=float, default=2.0)
    ap.add_argument("--colors", type=int, default=128)
    a = ap.parse_args()
    marks = json.loads(Path(a.marks).read_text())
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.3", "-i", a.video, "-frames:v", "1", str(out / "00_cover.png")], check=True)
    n = 0
    for i, (kind, t0) in enumerate(marks):
        if kind != "start":
            continue
        t1 = marks[i + 1][1] if i + 1 < len(marks) else t0 + 5
        n += 1
        p = out / f"{n:02d}_step.gif"
        gif(a.video, t0, t1, p, a.width, a.fps, a.hold, a.colors)
        print(f"{p.name}: {t1 - t0:.1f} s, {p.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
