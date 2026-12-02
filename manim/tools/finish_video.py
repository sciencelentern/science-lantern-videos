"""Post-production with MoviePy: join clips, add voice-over / music / SFX,
burn in big shorts-style captions from an .srt.

Examples
    # Manim render + voice-over + captions
    python finish_video.py out.mp4 --clips scene.mp4 --voice voice.mp3 --srt voice.srt

    # Several scenes back to back, quiet background music, a "boing" at 3.2 s
    python finish_video.py out.mp4 --clips a.mp4 b.mp4 --music bg.mp3 --sfx boing.wav@3.2
"""
import argparse
from moviepy import (VideoFileClip, AudioFileClip, CompositeAudioClip, CompositeVideoClip,
                     TextClip, concatenate_videoclips, afx)

from matplotlib import font_manager
# Bold Inter if installed, else DejaVu Sans Bold. Pass --font path/to/any.ttf to override.
FONT = font_manager.findfont(font_manager.FontProperties(family=["Inter", "DejaVu Sans"], weight="bold"))


def parse_srt(path):
    def sec(t):
        h, m, s = t.replace(",", ".").split(":")
        return int(h) * 3600 + int(m) * 60 + float(s)
    out = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        lines = block.strip().splitlines()
        if len(lines) >= 3:
            a, b = lines[1].split(" --> ")
            out.append((sec(a), sec(b), " ".join(lines[2:])))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("output")
    ap.add_argument("--clips", nargs="+", required=True)
    ap.add_argument("--voice")
    ap.add_argument("--music")
    ap.add_argument("--music-volume", type=float, default=0.12)
    ap.add_argument("--sfx", nargs="*", default=[], help="file.wav@seconds")
    ap.add_argument("--srt")
    ap.add_argument("--font", default=FONT)
    ap.add_argument("--caption-bottom", type=float, default=0.955,
                    help="where the caption's bottom edge sits (0=top, 1=bottom); multi-line captions grow upward")
    ap.add_argument("--caption-size", type=float, default=0.075, help="font size as a fraction of video width")
    a = ap.parse_args()

    video = concatenate_videoclips([VideoFileClip(c) for c in a.clips], method="compose")
    W, H = video.size

    audio = [video.audio] if video.audio else []
    if a.voice:
        audio.append(AudioFileClip(a.voice))
    if a.music:
        m = AudioFileClip(a.music).with_effects([afx.AudioLoop(duration=video.duration),
                                                 afx.MultiplyVolume(a.music_volume),
                                                 afx.AudioFadeOut(1.5)])
        audio.append(m)
    for s in a.sfx:
        f, t = s.rsplit("@", 1)
        audio.append(AudioFileClip(f).with_start(float(t)))

    layers = [video]
    if a.srt:
        for start, end, text in parse_srt(a.srt):
            clip = TextClip(font=a.font, text=text, font_size=int(W * a.caption_size), color="white",
                            stroke_color="black", stroke_width=6, method="caption",
                            size=(int(W * 0.9), None), text_align="center", margin=(20, 60), interline=12)
            y = int(H * a.caption_bottom) - clip.h
            layers.append(clip.with_start(start).with_end(end).with_position(("center", y)))

    final = CompositeVideoClip(layers, size=(W, H))
    if audio:
        final = final.with_audio(CompositeAudioClip(audio))
    final.write_videofile(a.output, fps=video.fps, codec="libx264", audio_codec="aac")


if __name__ == "__main__":
    main()
