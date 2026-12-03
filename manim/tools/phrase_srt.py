"""Re-time a manim-voiceover .srt phrase by phrase, using the pauses in each voice file.

    python phrase_srt.py SCENE.srt OUT.srt --sections "text1" a1.wav "text2" a2.wav ... [--max-chars 45]

manim-voiceover spreads each beat's caption evenly over the beat. Here every beat is split at
its punctuation into phrases, the speech chunks in the beat's audio are found with silencedetect,
and when the counts match each phrase gets its real start and end. Beat start times come from SCENE.srt.
"""
import argparse
import re
import subprocess

PUNCT = r"(?<=[،,.؟?!…:])\s+"


def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int(round((s % 1) * 1000)) % 1000:03}"


def parse_srt(path):
    out = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        lines = block.strip().split("\n")
        a, b = lines[1].split(" --> ")
        f = lambda x: (lambda h, m, s: int(h) * 3600 + int(m) * 60 + float(s.replace(",", ".")))(*x.split(":"))
        out.append((f(a), f(b), " ".join(lines[2:])))
    return out


def chunks(wav, noise=-38, d=0.2):
    log = subprocess.run(["ffmpeg", "-v", "info", "-i", wav, "-af", f"silencedetect=noise={noise}dB:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav],
                               capture_output=True, text=True).stdout)
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    speech, cur = [], 0.0
    for s, e in zip(st, en + [dur] * (len(st) - len(en))):
        if s > cur + 0.05:
            speech.append((cur, s))
        cur = e
    if cur < dur - 0.05:
        speech.append((cur, dur))
    return speech


def norm(s):
    return re.sub(r"\s+", "", s)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("srt"); ap.add_argument("out")
    ap.add_argument("--sections", nargs="+", required=True)
    ap.add_argument("--max-chars", type=int, default=45)
    a = ap.parse_args()
    entries = parse_srt(a.srt)
    pairs = list(zip(a.sections[::2], a.sections[1::2]))
    caps, k = [], 0
    for text, wav in pairs:
        start, acc = entries[k][0], ""
        while k < len(entries) and norm(acc) != norm(text):      # consume this beat's entries
            acc += " " + entries[k][2]; k += 1
        phrases = [p for p in re.split(PUNCT, text.strip()) if p]
        sp = chunks(wav)
        if len(sp) != len(phrases):                                # fallback: spread by length
            tot = sp[-1][1] - sp[0][0]; L = sum(len(p) for p in phrases); t = sp[0][0]; sp = []
            for p in phrases:
                d = tot * len(p) / L; sp.append((t, t + d)); t += d
        group, g0 = [], None
        for p, (s, e) in zip(phrases, sp):
            if group and len(" ".join(group + [p])) > a.max_chars:
                caps.append((start + g0, start + ge, " ".join(group))); group = []
            if not group:
                g0 = s
            group.append(p); ge = e
        if group:
            caps.append((start + g0, start + ge, " ".join(group)))
    with open(a.out, "w", encoding="utf-8") as f:
        for i, (s, e, t) in enumerate(caps, 1):
            f.write(f"{i}\n{ts(s)} --> {ts(e + 0.15)}\n{t}\n\n")
    print(f"{a.out}: {len(caps)} captions")


if __name__ == "__main__":
    main()
