"""Add a mood-following music score under a rendered video, ducked under the voice.

    python score_mix.py VIDEO.mp4 MARKS.json AUDIO_DIR OUT.mp4 [--prefix music_andalus_] [--level 0.32]

MARKS.json: [[time_s, mood], ...] written by the scene (moods: calm, grand, tense, sad, outro, end).
AUDIO_DIR holds <prefix><mood>.wav beds (from audio_fx.py). Beds are looped to fit each
segment and crossfaded; the outro reuses the 'calm' bed. The video's own audio (narration
and sound effects) drives a sidechain compressor, so the music dips whenever someone speaks.
"""
import argparse
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

SR = 44100


def read_wav(p):
    with wave.open(str(p)) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype="<i2").astype(np.float64) / 32768
        return x.reshape(-1, w.getnchannels())


def write_wav(p, x):
    x = np.clip(x, -1, 1)
    with wave.open(str(p), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def build_score(marks, audio_dir, prefix, total, xfade=2.0):
    beds = {}
    out = np.zeros((int(total * SR) + SR, 2))
    segs = [(t, m) for t, m in marks if m != "end"]
    ends = [t for t, _ in segs[1:]] + [total]
    for (t0, mood), t1 in zip(segs, ends):
        mood = "calm" if mood == "outro" else mood
        if mood not in beds:
            beds[mood] = read_wav(Path(audio_dir) / f"{prefix}{mood}.wav")
        bed = beds[mood]
        n = int((t1 - t0 + xfade) * SR)
        reps = int(np.ceil(n / len(bed))) + 1
        seg = np.tile(bed, (reps, 1))[:n]
        fade = np.ones(n)
        k = int(xfade * SR)
        fade[:k] = np.linspace(0, 1, k)
        fade[-k:] = np.minimum(fade[-k:], np.linspace(1, 0, k))
        i0 = int(t0 * SR)
        seg = seg * fade[:, None]
        out[i0:i0 + len(seg)] += seg[:max(0, len(out) - i0)]
    tail = int(3 * SR)
    out[int(total * SR) - tail:int(total * SR)] *= np.linspace(1, 0, tail)[:, None]
    return out[:int(total * SR)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("marks"); ap.add_argument("audio_dir"); ap.add_argument("out")
    ap.add_argument("--prefix", default="music_andalus_")
    ap.add_argument("--level", type=float, default=0.16, help="music level before ducking")
    a = ap.parse_args()
    total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", a.video],
                                 capture_output=True, text=True, check=True).stdout)
    marks = json.loads(Path(a.marks).read_text())
    score = build_score(marks, a.audio_dir, a.prefix, total)
    tmp = Path(a.out).with_suffix(".score.wav")
    write_wav(tmp, score)
    fc = (f"[0:a]apad=whole_dur={total:.3f},asplit=2[voice][key];[1:a]volume={a.level}[mus];"
          f"[mus][key]sidechaincompress=threshold=0.015:ratio=12:attack=30:release=800[duck];"
          f"[voice][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[aout]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-i", str(tmp), "-filter_complex", fc,
                    "-map", "0:v", "-map", "[aout]", "-t", f"{total:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", a.out], check=True)
    tmp.unlink()
    print("wrote", a.out)


if __name__ == "__main__":
    main()
