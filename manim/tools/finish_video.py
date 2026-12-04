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
    ap.add_argument("--fast", action="store_true",
                    help="burn captions with ffmpeg/libass (much faster; single clip + --srt only, no music/sfx)")
    ap.add_argument("--font-name", default="Inter", help="font family for --fast mode")
    ap.add_argument("--watermark", help="PNG (transparent) burned into a corner, --fast mode only")
    ap.add_argument("--wm-pos", default="tr", choices=["tr", "tl", "br", "bl"], help="watermark corner")
    ap.add_argument("--wm-width", type=float, default=0.2, help="watermark width as a fraction of video width")
    ap.add_argument("--wm-opacity", type=float, default=0.85)
    a = ap.parse_args()

    if a.fast and a.font_name.lower() in ("tajawal", "noto sans arabic", "noto kufi arabic", "almarai", "cairo"):
        raise SystemExit("--fast (libass) garbles some Arabic letters; caption Arabic videos without --fast, "
                         "then overlay the watermark with ffmpeg (see README)")
    if a.fast:
        import subprocess
        if len(a.clips) != 1 or a.music or a.sfx or a.voice or not a.srt:
            raise SystemExit("--fast supports exactly one clip with --srt (no --voice/--music/--sfx)")
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=height",
                                "-of", "csv=p=0", a.clips[0]], capture_output=True, text=True, check=True)
        H = int(probe.stdout.strip())
        # libass sizes are relative to a 288-px-high script; scale to the requested fraction of video width
        W = H * 16 // 9 if H < 1500 else H * 9 // 16
        fs = round(a.caption_size * W * 288 / H / 1.0)
        mv = round((1 - a.caption_bottom) * 288)
        style = (f"FontName={a.font_name},FontSize={fs},Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
                 f"BorderStyle=1,Outline=2.2,Shadow=0,Alignment=2,MarginV={mv}")
        srt = a.srt.replace("\\", "/").replace(":", "\\:")
        sub = f"subtitles={srt}:force_style='{style}'"
        if a.watermark:
            Wv = H * 16 // 9 if H < 1500 else H * 9 // 16
            ww = int(Wv * a.wm_width)
            m = int(Wv * 0.022)
            pos = {"tr": f"W-w-{m}:{m}", "tl": f"{m}:{m}", "br": f"W-w-{m}:H-h-{m}", "bl": f"{m}:H-h-{m}"}[a.wm_pos]
            fc = (f"[0:v]{sub}[s];[1:v]scale={ww}:-1,format=rgba,colorchannelmixer=aa={a.wm_opacity}[w];"
                  f"[s][w]overlay={pos}[v]")
            cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.clips[0], "-i", a.watermark, "-filter_complex", fc,
                   "-map", "[v]", "-map", "0:a?"]
        else:
            cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.clips[0], "-vf", sub]
        subprocess.run(cmd + ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "192k", a.output], check=True)
        print("wrote", a.output)
        return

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
