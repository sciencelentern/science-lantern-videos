# Animation & video toolkit

Code-driven animation for The Science Lantern, built on
[Manim Community](https://www.manim.community/), the community edition of the
engine 3Blue1Brown created. Every `manim.cfg` here renders the channel's
shorts format: **1080×1920, 30 fps, vertical**.

```
manim/
├── manim.cfg, sky_blue.py     first demo (Rayleigh scattering)
├── examples/                  one starter scene per video style
├── scenes/                    full narrated videos (published to ../videos/)
└── tools/                     post-production scripts (captions, audio, subtitles)
```

## What to use for which kind of video

| Video type | Tool | Starter |
|---|---|---|
| Math lecture, equations | Manim `MathTex` + `TransformMatchingTex` (needs LaTeX) | `examples/math_lecture.py` |
| Lecture you click through live | **manim-slides** (separate env, see below) | `from manim_slides import Slide`, then `self.next_slide()` between steps |
| Physics (real simulation, fields, waves, optics) | **manim-physics** | `examples/physics_demo.py` |
| Chemistry (atoms, molecules, periodic table) | **manim-chemistry** | `examples/chemistry_demo.py` |
| History (timelines, maps) | Manim + **geopandas** for map outlines | `examples/history_timeline.py` |
| Funny / meme shorts | Manim easing (squash & stretch, `Wiggle`, `Flash`) + SFX | `examples/funny_meme.py` |
| Narration in sync with animation | **manim-voiceover** (ElevenLabs, gTTS, Azure, OpenAI, offline) | `examples/voiceover_demo.py` |
| Recurring mascot (Lantern) | `tools/lantern_mascot.py`: 6 expressions, talk, blink, bounce, glow | `scenes/what_if_moon.py` |
| Free offline narration voice | **Kokoro** TTS, plugged into manim-voiceover | `tools/kokoro_service.py` |
| Auto-subtitles from a voice-over | **faster-whisper** | `tools/transcribe.py` |
| Final edit: join clips, music, SFX, burned-in captions | **MoviePy** | `tools/finish_video.py` |

## Setup (Debian/Ubuntu)

```bash
sudo apt-get install -y libpango1.0-dev libcairo2-dev pkg-config ffmpeg espeak-ng
# LaTeX for equations (MathTex):
sudo apt-get install -y --no-install-recommends texlive-latex-base texlive-latex-recommended \
  texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm cm-super
python3 -m venv .venv && .venv/bin/pip install -U pip setuptools wheel
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install --no-deps manim-physics
```

On macOS: `brew install py3cairo pango ffmpeg` and MacTeX instead of the apt lines.

**Slides (optional, separate environment):** manim-slides doesn't work with Manim 0.22 yet,
so give it its own environment on Manim 0.21:

```bash
python3 -m venv .venv-slides && .venv-slides/bin/pip install -r requirements-slides.txt
.venv-slides/bin/manim-slides render my_lecture.py Lecture   # scene class inherits from Slide
.venv-slides/bin/manim-slides Lecture                        # present full-screen, arrow keys to advance
.venv-slides/bin/manim-slides convert Lecture lecture.html   # or a shareable HTML deck
```

## Typical workflow

```bash
cd examples
manim funny_meme.py Atom                                 # 1. animate (no -qh/-qm: they force landscape)
python ../tools/transcribe.py voice.mp3 --lang en        # 2. voice.srt from your voice-over
python ../tools/finish_video.py final.mp4 \
    --clips media/videos/funny_meme/1920p30/Atom.mp4 \
    --voice voice.mp3 --srt voice.srt --music bg.mp3 --sfx boing.wav@5.3   # 3. finish
cp final.mp4 ../../videos/2026-12-10_atoms-joke_EN.mp4   # 4. publish
```

Or skip steps 2–3 for narration by using `VoiceoverScene` (see `voiceover_demo.py`):
the animation automatically lasts as long as each spoken sentence.

`manim -ql file.py Scene` gives a fast low-res preview, in landscape.

## Finished videos

| Scene | Output | Voice |
|---|---|---|
| `scenes/birthday_paradox.py` | `videos/2026-12-07_birthday-paradox_EN.mp4` (56 s) | Kokoro `af_heart` |
| `scenes/what_if_moon.py`: *What If…?* ep. 1 | `videos/2026-12-08_what-if-moon-disappeared_EN.mp4` (58 s) | narrator `af_heart`, Lantern `am_puck` |
| `scenes/what_if_moon.py` → `WhatIfMoonAR` | `videos/2026-12-08_what-if-moon-disappeared_AR.mp4` (66 s) | Edge `ar-SA-ZariyahNeural`, Lantern `ar-EG-ShakirNeural` (pitched up) |
| `scenes/resonance_bridge.py` | `videos/2026-12-09_bridge-resonance_EN.mp4` (76 s) | Kokoro `af_heart` |
| `scenes/resonance_bridge.py` → `ResonanceBridgeAR` | `videos/2026-12-09_bridge-resonance_AR.mp4` (89 s) | Edge `ar-SA-HamedNeural` |

Rebuild:
```bash
cd scenes
manim birthday_paradox.py BirthdayParadox
python ../tools/finish_video.py ../../videos/2026-12-07_birthday-paradox_EN.mp4 \
  --clips media/videos/birthday_paradox/1920p30/BirthdayParadox.mp4 \
  --srt  media/videos/birthday_paradox/1920p30/BirthdayParadox.srt
```
manim-voiceover writes the `.srt` itself from each block's `subcaption=`.

## Arabic versions

- Put every on-screen word and narration line in a strings file (see
  `scenes/what_if_moon_strings.py`) and subclass the scene with `LANG = "ar"`
  and Arabic voices. The animation is shared, so both languages stay in sync.
- Voices: `tools/edge_service.py` (free Microsoft neural voices, 30+ Arabic
  voices and dialects; needs `speech.platform.bing.com`). Kokoro has no Arabic;
  ElevenLabs `eleven_multilingual_v2` is the paid alternative.
- Fonts: the channel's Arabic font is **Tajawal** (Google Fonts, OFL). Install it with
  ```bash
  mkdir -p ~/.local/share/fonts && cd ~/.local/share/fonts
  for w in Medium Bold ExtraBold; do curl -LO https://raw.githubusercontent.com/google/fonts/main/ofl/tajawal/Tajawal-$w.ttf; done
  fc-cache -f
  ```
  and burn captions with `--font ~/.local/share/fonts/Tajawal-Bold.ttf --caption-size 0.068`.
  Alternatives that also work well: Almarai, IBM Plex Sans Arabic, Cairo.
- Use `MarkupText`, not `Text`, for Arabic: Manim's `Text` silently drops some short
  Arabic words (e.g. "رنين" renders empty). See `T()` in `scenes/resonance_bridge.py`.
- Mixed text like "الميل: 23°" can render as "°23": build label and number as
  separate `Text` objects and place them right-to-left (see `tilt_label()`).

## Branding, music and finishing (current workflow)

- Every video ends with `self.outro()` (logo, name, sources). Scenes derive from
  `tools/lecture_kit.LectureScene` and set `SOURCES`.
- Music & sound effects: `tools/audio_fx.py` synthesizes original, royalty-free SFX and
  maqam-style music beds; scenes place SFX with `add_sound()` and record chapter moods;
  `tools/score_mix.py` lays the mood-following score under the video, ducked under the voice.
- Captions + watermark, English: `finish_video.py OUT --clips X --srt X.srt --fast --watermark ../branding/watermark.png`.
- Captions + watermark, Arabic: run `finish_video.py` **without** `--fast` (libass garbles some
  Arabic letters), then overlay `branding/watermark.png` with ffmpeg `overlay=W-w-42:42`.
- Thumbnails: `thumbnails/render_all.sh` → `../thumbnails/<video-name>.png`.

## The Lantern mascot

```python
from lantern_mascot import Lantern
lan = Lantern(height=2.6).move_to(RIGHT * 2.85 + DOWN * 4.15)  # bottom-right, above captions
self.add_foreground_mobject(lan)        # always drawn on top of scenery
self.play(lan.enter())
self.play(lan.face("wide", "o"))         # eyes: normal wide happy dizzy half | mouth: smile laugh o frown flat
self.play(lan.talk(t.duration))          # inside a voiceover block for the mascot's own lines
self.play(lan.bounce()); self.play(lan.blink()); self.play(lan.shake())
self.play(lan.glow_to(0.4, scale=1.45))  # glow brighter (halo flickers by itself)
```

Give the mascot its own voice by switching speech service per line; see
`narr()` / `lan_says()` in `scenes/what_if_moon.py`. Play face changes and
bounces one after another, not in the same `self.play`.

## Other tools worth knowing (not installed here)

- **Blender**: 3D scenes (planets, molecules, historical buildings); scriptable in Python.
- **Motion Canvas** / **Remotion**: code-driven animation in TypeScript, good for
  kinetic typography and UI-style explainers.
- **Rive** / **Lottie**: character animation for comedy; export and overlay.
- **DaVinci Resolve** (free) or **CapCut**: manual final edit and colour.
- **Free assets**: Wikimedia Commons (public-domain historical art and maps),
  Natural Earth (map shapefiles for geopandas), Freesound (SFX),
  YouTube Audio Library (music), Unsplash (photos).
