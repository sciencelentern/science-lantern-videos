"""Original, royalty-free music and sound effects, synthesized with numpy.

    python audio_fx.py OUT_DIR            # writes every SFX + the music cues as 44.1 kHz WAV

SFX:   whoosh, waves, sword, gallop, fire, page, gong, ding, wind, crowd, boom, sparkle
Music: andalus_calm, andalus_grand, andalus_tense, andalus_sad  (Hijaz-style maqam on D:
       oud-like Karplus-Strong plucks, a drone, a frame-drum pattern, a breathy ney line)
"""
import sys
import wave
from pathlib import Path

import numpy as np

SR = 44100
rng = np.random.default_rng(42)


# ------------------------------------------------------------------ basics
def write(path, x, sr=SR):
    x = np.asarray(x, dtype=np.float64)
    if x.ndim == 1:
        x = np.stack([x, x], axis=1)
    peak = np.max(np.abs(x)) or 1.0
    x = x / peak * 0.89
    data = (x * 32767).astype("<i2")
    with wave.open(str(path), "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes(data.tobytes())


def t_(dur):
    return np.arange(int(dur * SR)) / SR


def env(n, a=0.01, r=0.3, total=None):
    """Attack / exponential release envelope of n samples."""
    e = np.ones(n)
    na = max(1, int(a * SR))
    e[:na] = np.linspace(0, 1, na)
    tail = np.arange(n - na) / SR
    e[na:] = np.exp(-tail / max(r, 1e-3))
    return e


def lowpass(x, cutoff):
    """One-pole low-pass (cutoff may be an array)."""
    cutoff = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    y = np.zeros_like(x)
    acc = 0.0
    k = 1 - np.exp(-2 * np.pi * cutoff / SR)
    for i in range(len(x)):
        acc += k[i] * (x[i] - acc)
        y[i] = acc
    return y


def lowpass_fast(x, cutoff):
    a = 1 - np.exp(-2 * np.pi * cutoff / SR)
    from scipy.signal import lfilter
    return lfilter([a], [1, a - 1], x)


def bandpass(x, lo, hi):
    from scipy.signal import butter, sosfilt
    sos = butter(2, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x)


def reverb(x, mix=0.25, decay=1.6):
    """Cheap stereo reverb: a few decaying comb taps."""
    out = np.zeros((len(x) + int(decay * SR), 2))
    out[:len(x), 0] += x; out[:len(x), 1] += x
    for d, g, ch in ((0.031, 0.5, 0), (0.037, 0.5, 1), (0.053, 0.4, 0), (0.061, 0.4, 1), (0.089, 0.3, 0), (0.097, 0.3, 1)):
        n = int(d * SR)
        y = np.zeros(len(out))
        y[:len(x)] = x
        acc = np.zeros(len(out))
        k = 0
        gain = g
        while k * n < len(out) and gain > 0.01:
            acc[k * n:] += gain * y[:len(out) - k * n]
            k += 1
            gain *= np.exp(-d * k / decay) * 0.8
        out[:, ch] += mix * acc
    return out


# ------------------------------------------------------------------ SFX
def whoosh(dur=0.9):
    n = int(dur * SR)
    noise = rng.normal(0, 1, n)
    sweep = np.linspace(300, 5000, n) * np.sin(np.linspace(0, np.pi, n)) + 200
    y = bandpass(noise, 200, 6000)
    y = lowpass_fast(y, 2500) * np.sin(np.linspace(0, np.pi, n)) ** 2
    return reverb(y * (0.6 + 0.4 * sweep / sweep.max()), 0.2, 0.8)


def waves(dur=6.0):
    t = t_(dur)
    noise = rng.normal(0, 1, len(t))
    swell = 0.55 + 0.45 * np.sin(2 * np.pi * t / 3.2) ** 2
    y = lowpass_fast(lowpass_fast(noise, 700), 900) * swell + 0.05 * lowpass_fast(rng.normal(0, 1, len(t)), 1600) * swell ** 3
    fade = np.minimum(1, np.minimum(t / 0.8, (dur - t) / 1.2))
    return reverb(y * fade, 0.15, 1.2)


def sword(dur=1.6):
    t = t_(dur)
    partials = [(1250, 1.0), (2117, 0.7), (3301, 0.5), (4489, 0.35), (5873, 0.25), (7011, 0.15)]
    y = sum(a * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * (2.5 + f / 2000)) for f, a in partials)
    click = rng.normal(0, 1, len(t)) * np.exp(-t * 60)
    return reverb(y * 0.6 + click * 0.6, 0.3, 1.0)


def gallop(dur=3.0, bpm=210):
    t = t_(dur)
    y = np.zeros(len(t))
    beat = 60 / bpm
    hit_t = t_(0.12)
    hit = np.sin(2 * np.pi * 90 * hit_t * np.exp(-hit_t * 8)) * np.exp(-hit_t * 30) + 0.4 * rng.normal(0, 1, len(hit_t)) * np.exp(-hit_t * 80)
    k = 0.0
    pattern = [0, 0.18, 0.32]  # three-beat canter
    while k < dur:
        for p in pattern:
            i = int((k + p * beat * 2) * SR)
            if i + len(hit) < len(y):
                y[i:i + len(hit)] += hit * rng.uniform(0.7, 1.0)
        k += beat * 2
    fade = np.minimum(1, np.minimum(t / 0.6, (dur - t) / 0.8))
    return reverb(lowpass_fast(y, 1800) * fade, 0.2, 0.9)


def fire(dur=5.0):
    t = t_(dur)
    rumble = lowpass_fast(rng.normal(0, 1, len(t)), 300) * 0.6
    crackle = np.zeros(len(t))
    for _ in range(int(dur * 25)):
        i = rng.integers(0, len(t) - 400)
        crackle[i:i + 400] += rng.normal(0, 1, 400) * np.exp(-np.arange(400) / 40) * rng.uniform(0.3, 1.0)
    fade = np.minimum(1, np.minimum(t / 0.8, (dur - t) / 1.0))
    return reverb((rumble + bandpass(crackle, 800, 7000)) * fade, 0.1, 0.6)


def page(dur=0.6):
    t = t_(dur)
    y = bandpass(rng.normal(0, 1, len(t)), 1500, 9000) * (np.sin(np.pi * np.minimum(t / dur, 1)) ** 3)
    return reverb(y, 0.1, 0.4)


def gong(dur=4.0, f=110):
    t = t_(dur)
    y = sum(a * np.sin(2 * np.pi * f * m * t * (1 + 0.002 * np.sin(2 * np.pi * 3 * t))) * np.exp(-t * d)
            for m, a, d in ((1, 1, 0.9), (2.01, 0.5, 1.3), (2.76, 0.4, 1.6), (3.9, 0.25, 2.2), (5.3, 0.15, 3)))
    return reverb(y * (1 - np.exp(-t * 60)), 0.35, 2.5)


def ding(f=1320, dur=1.5):
    t = t_(dur)
    y = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 3) * (1 - np.exp(-t * 400))
    return reverb(y, 0.3, 1.2)


def wind(dur=5.0):
    t = t_(dur)
    noise = rng.normal(0, 1, len(t))
    cutoff = 500 + 400 * np.sin(2 * np.pi * t / 2.3) + 200 * np.sin(2 * np.pi * t / 0.9)
    y = bandpass(noise, 150, 2500)
    y = lowpass(y, np.clip(cutoff, 100, None)) if len(t) < 50000 else lowpass_fast(y, 700)
    swell = 0.5 + 0.5 * np.sin(2 * np.pi * t / 2.3) ** 2
    fade = np.minimum(1, np.minimum(t / 1.0, (dur - t) / 1.2))
    return reverb(y * swell * fade, 0.2, 1.0)


def crowd(dur=4.0):
    t = t_(dur)
    voices = sum(bandpass(rng.normal(0, 1, len(t)), lo, lo * 2.2) * (0.6 + 0.4 * np.sin(2 * np.pi * rng.uniform(0.3, 1.2) * t + rng.uniform(0, 6)))
                 for lo in (250, 400, 650, 900))
    fade = np.minimum(1, np.minimum(t / 0.8, (dur - t) / 1.0))
    return reverb(voices * fade, 0.25, 1.2)


def boom(dur=2.5):
    t = t_(dur)
    y = np.sin(2 * np.pi * 55 * t * np.exp(-t * 1.2)) * np.exp(-t * 2.2) + 0.5 * lowpass_fast(rng.normal(0, 1, len(t)), 200) * np.exp(-t * 3)
    return reverb(y, 0.3, 1.8)


def sparkle(dur=1.5):
    t = t_(dur)
    y = np.zeros(len(t))
    for k, f in enumerate((1760, 2093, 2637, 3136, 3520)):
        i = int(k * 0.07 * SR)
        tt = t[:len(t) - i]
        y[i:] += np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6) * 0.5
    return reverb(y, 0.4, 1.0)


# ------------------------------------------------------------------ music (Hijaz on D)
D3 = 146.83
HIJAZ = [0, 1, 4, 5, 7, 8, 10, 12, 13, 16, 17, 19]  # semitones: D Eb F# G A Bb C D ...


def note_hz(step, base=D3):
    octave, idx = divmod(step, 7)
    return base * 2 ** ((HIJAZ[idx] + 12 * octave) / 12)


def oud(f, dur, vel=0.7):
    """Karplus-Strong plucked string (as an IIR filter) with a slightly nasal body."""
    from scipy.signal import lfilter
    n = int(dur * SR)
    P = max(2, int(SR / f))
    exc = np.zeros(n)
    exc[:P] = rng.uniform(-1, 1, P) * vel
    a_coef = np.zeros(P + 2)
    a_coef[0] = 1.0
    a_coef[P] = -0.497
    a_coef[P + 1] = -0.497
    out = lfilter([1.0], a_coef, exc)
    body = bandpass(out, 180, 3500)
    return body * (1 - np.exp(-np.arange(n) / 30))


def ney(f, dur, vel=0.4):
    t = t_(dur)
    vib = 1 + 0.006 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.6)
    tone = np.sin(2 * np.pi * f * np.cumsum(vib) / SR) + 0.25 * np.sin(4 * np.pi * f * np.cumsum(vib) / SR)
    breath = bandpass(rng.normal(0, 1, len(t)), f * 0.8, f * 3) * 0.35
    shape = np.minimum(1, t / 0.25) * np.minimum(1, (dur - t) / 0.4)
    return (tone + breath) * shape * vel


def drone(dur, f=D3 / 2, vel=0.25):
    t = t_(dur)
    y = sum(a * np.sin(2 * np.pi * f * m * t + 0.3 * np.sin(2 * np.pi * 0.1 * t)) for m, a in ((1, 1), (1.5, 0.45), (2, 0.35), (3, 0.12)))
    return lowpass_fast(y, 1200) * vel


def drum(kind):
    t = t_(0.35)
    if kind == "doum":
        return np.sin(2 * np.pi * 70 * t * np.exp(-t * 4)) * np.exp(-t * 9) + 0.2 * lowpass_fast(rng.normal(0, 1, len(t)), 400) * np.exp(-t * 20)
    return bandpass(rng.normal(0, 1, len(t)), 2000, 9000) * np.exp(-t * 45) * 0.6 + np.sin(2 * np.pi * 420 * t) * np.exp(-t * 40) * 0.4


def music(mood, dur, bpm, seed=1):
    rng_m = np.random.default_rng(seed)
    n = int(dur * SR)
    mix = np.zeros(n)
    mix += drone(dur, vel=0.22 if mood != "sad" else 0.18)
    beat = 60 / bpm
    # frame-drum pattern (maqsum-like): D - T T - D - T -
    if mood in ("grand", "tense", "calm"):
        pat = {"grand": "D.TT.D.T", "tense": "D.D.TDT.", "calm": "D...T..."}[mood]
        step = beat / 2
        k = 0
        while k * step < dur - 0.4:
            ch = pat[k % len(pat)]
            if ch in "DT":
                h = drum("doum" if ch == "D" else "tek") * (0.55 if mood == "calm" else 0.8)
                i = int(k * step * SR)
                mix[i:i + len(h)] += h[:max(0, n - i)]
            k += 1
    # oud melody: wandering through the maqam, phrase by phrase
    pos, step_idx = 0.0, 3
    phrase_len = {"calm": 1.0, "grand": 0.5, "tense": 0.5, "sad": 1.5}[mood]
    while pos < dur - 1.5:
        for _ in range(rng_m.integers(4, 8)):
            step_idx = int(np.clip(step_idx + rng_m.choice([-2, -1, -1, 1, 1, 2]), 0, 10))
            d = beat * phrase_len * rng_m.choice([1, 1, 2])
            if pos + d > dur - 0.5:
                break
            if rng_m.random() < 0.88:
                s = oud(note_hz(step_idx), min(d * 2.5, 3.0), 0.55 if mood == "sad" else 0.7)
                i = int(pos * SR)
                mix[i:i + len(s)] += s[:max(0, n - i)] * 0.5
            pos += d
        pos += beat * phrase_len * 2
        if mood in ("sad", "calm") and pos < dur - 4 and rng_m.random() < 0.6:
            f = note_hz(int(np.clip(step_idx + 7, 0, 13)))
            s = ney(f, 3.5, 0.18)
            i = int(pos * SR)
            mix[i:i + len(s)] += s[:max(0, n - i)]
    fade = np.minimum(1, np.minimum(t_(dur) / 2.0, (dur - t_(dur)) / 3.0))
    return reverb(mix * fade, 0.3, 2.2)


def render_all(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    sfx = dict(whoosh=whoosh(), waves=waves(), sword=sword(), gallop=gallop(), fire=fire(), page=page(),
               gong=gong(), ding=ding(), wind=wind(), crowd=crowd(), boom=boom(), sparkle=sparkle())
    for k, v in sfx.items():
        write(out / f"sfx_{k}.wav", v)
        print("sfx", k)
    for mood, bpm in (("calm", 76), ("grand", 96), ("tense", 112), ("sad", 60)):
        write(out / f"music_andalus_{mood}.wav", music(mood, 75.0, bpm, seed={"calm": 3, "grand": 5, "tense": 7, "sad": 11}[mood]))
        print("music", mood)


if __name__ == "__main__":
    render_all(sys.argv[1] if len(sys.argv) > 1 else "audio")


# ------------------------------------------------------------------ extra SFX for silent (text-only) videos; no music
def tick(dur=0.12):
    t = t_(dur)
    return bandpass(rng.normal(0, 1, len(t)), 2500, 8000) * np.exp(-t * 90) + 0.4 * np.sin(2 * np.pi * 1800 * t) * np.exp(-t * 70)


def beep(f=1200, dur=0.18):
    t = t_(dur)
    return np.sin(2 * np.pi * f * t) * np.minimum(1, t / 0.005) * np.minimum(1, (dur - t) / 0.03) * 0.6


def scan(dur=2.0):
    t = t_(dur)
    noise = bandpass(rng.normal(0, 1, len(t)), 300, 6000)
    gate = (np.sin(2 * np.pi * 14 * t) > 0.6).astype(float)  # line-by-line raster ticks
    sweep = np.sin(2 * np.pi * (400 * t + 300 * t ** 2)) * 0.15
    fade = np.minimum(1, np.minimum(t / 0.15, (dur - t) / 0.3))
    return (noise * (0.15 + 0.5 * gate) + sweep) * fade


def shutter(dur=0.35):
    t = t_(dur)
    y = np.zeros(len(t))
    for d in (0.0, 0.09):
        i = int(d * SR)
        tt = t[:len(t) - i]
        y[i:] += bandpass(rng.normal(0, 1, len(tt)), 1000, 7000) * np.exp(-tt * 60)
    return y


def zap(dur=0.6):
    t = t_(dur)
    f = 3000 * np.exp(-t * 6) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 5) * 0.6 + bandpass(rng.normal(0, 1, len(t)), 3000, 9000) * np.exp(-t * 25) * 0.3


def room_tone(dur=95.0):
    """Very soft, steady background texture (filtered noise, slowly breathing). Not music."""
    t = t_(dur)
    pink = lowpass_fast(rng.normal(0, 1, len(t)), 500) + 0.3 * lowpass_fast(rng.normal(0, 1, len(t)), 2500)
    breath = 0.8 + 0.2 * np.sin(2 * np.pi * t / 9.0)
    fade = np.minimum(1, np.minimum(t / 2.0, (dur - t) / 2.0))
    return pink * breath * fade


def render_silent_kit(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    kit = dict(whoosh=whoosh(), tick=tick(), beep=beep(), scan=scan(), shutter=shutter(), zap=zap(), sparkle=sparkle(),
               ding=ding(), page=page(), room=room_tone())
    for k, v in kit.items():
        write(out / f"sfx_{k}.wav", v)
    print("silent kit ->", out)
