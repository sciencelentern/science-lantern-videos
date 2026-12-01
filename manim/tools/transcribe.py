"""Auto-subtitles: turn a voice-over (mp3/wav/mp4) into an .srt file.

    python transcribe.py voice.mp3            -> voice.srt
    python transcribe.py voice.mp3 --lang ar  (Arabic, etc.)

Uses faster-whisper. First run downloads the model from Hugging Face.
"""
import argparse
from pathlib import Path
from faster_whisper import WhisperModel


def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int((s % 1) * 1000):03}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("audio")
    ap.add_argument("--lang", default=None, help="e.g. en, ar, fr (auto if omitted)")
    ap.add_argument("--model", default="small", help="tiny/base/small/medium/large-v3")
    ap.add_argument("--max-words", type=int, default=4, help="words per caption (short = punchy shorts)")
    a = ap.parse_args()

    model = WhisperModel(a.model, compute_type="int8")
    segs, _ = model.transcribe(a.audio, language=a.lang, word_timestamps=True)
    words = [w for s in segs for w in s.words]
    lines = []
    for i in range(0, len(words), a.max_words):
        chunk = words[i:i + a.max_words]
        lines.append((chunk[0].start, chunk[-1].end, "".join(w.word for w in chunk).strip()))
    out = Path(a.audio).with_suffix(".srt")
    out.write_text("\n".join(f"{i}\n{ts(s)} --> {ts(e)}\n{t}\n" for i, (s, e, t) in enumerate(lines, 1)), encoding="utf-8")
    print(f"wrote {out} ({len(lines)} captions)")


if __name__ == "__main__":
    main()
