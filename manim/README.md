# Manim animations (3Blue1Brown-style)

Animated scenes made with [Manim Community](https://www.manim.community/), the
community edition of the engine 3Blue1Brown created. `manim.cfg` matches the
channel's shorts: **1080×1920, 30 fps, vertical**.

## Setup (Debian/Ubuntu)

```bash
sudo apt-get install -y libpango1.0-dev libcairo2-dev pkg-config ffmpeg
python3 -m venv .venv && .venv/bin/pip install -U pip setuptools wheel
.venv/bin/pip install -r requirements.txt
```

LaTeX is optional; scenes here use `Text` (Inter font) rather than `MathTex`.

## Render

Run from this folder so `manim.cfg` is picked up. Don't pass `-qh`/`-qm`;
those override the vertical resolution.

```bash
.venv/bin/manim sky_blue.py SkyBlue          # final, 1080x1920
.venv/bin/manim -ql sky_blue.py SkyBlue      # quick low-res preview (landscape)
```

Output lands in `media/videos/<file>/1920p30/`. Add voice-over with ffmpeg, then
copy the result into `../videos/`.

## Scenes

| File | Scene | Topic |
|---|---|---|
| `sky_blue.py` | `SkyBlue` | Rayleigh scattering, 1/λ⁴ |
