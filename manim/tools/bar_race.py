"""Bar-chart race renderer (no narration): ranked bars that grow and swap places over time.

    python bar_race.py DATA.csv OUT.mp4 --title "..." --subtitle "..." --note "..." \
        [--portrait] [--top 10] [--sec-per-step 1.5] [--events events.json]

DATA.csv columns: id, code (ISO2 for flags), name, year, value.
Flags are read from assets/flags/<ISO2>.png (Twemoji, CC-BY 4.0). Frames are piped to ffmpeg.
events.json: [[year, "text"], ...]  shown for ~2.5 s from that year.
"""
import argparse
import csv
import json
import math
import subprocess
from collections import defaultdict
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
FLAGS = ROOT / "assets" / "flags"
for f in Path("/usr/share/fonts/opentype/inter").glob("Inter-*.otf"):
    font_manager.fontManager.addfont(str(f))
for f in Path("/usr/local/share/fonts/arabic").glob("Tajawal-*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams["font.family"] = "Inter"

BG = "#0E1117"
GOLD = "#F2C14E"
PALETTE = ["#4FC3F7", "#FF6B6B", "#FFD166", "#06D6A0", "#B388FF", "#FF9F43", "#F78FB3", "#7BED9F",
           "#70A1FF", "#ECCC68", "#FF7F50", "#2ED573", "#A29BFE", "#FD79A8", "#55E6C1", "#E17055",
           "#81ECEC", "#FDCB6E", "#74B9FF", "#E84393", "#00CEC9"]
SHORT = {"United States": "United States", "Russian Federation": "Russia", "Korea, Rep.": "South Korea",
         "Iran, Islamic Rep.": "Iran", "United Kingdom": "United Kingdom",
         "Egypt, Arab Rep.": "Egypt", "Viet Nam": "Vietnam"}
SHORT_P = {"United States": "USA", "United Kingdom": "UK", "Russian Federation": "Russia",
           "Korea, Rep.": "S. Korea", "Iran, Islamic Rep.": "Iran", "Saudi Arabia": "Saudi Arabia",
           "Netherlands": "Netherlands", "Switzerland": "Switzerland",
           "Egypt, Arab Rep.": "Egypt", "Viet Nam": "Vietnam", "Bangladesh": "Bangladesh"}


def money(v):
    if v >= 1e12 and abs(v / 1e12 - round(v / 1e12)) < 1e-9:
        return f"${v / 1e12:.0f}T"
    if v >= 1e12:
        return f"${v / 1e12:.1f}T" if v < 1e13 else f"${v / 1e12:.0f}T"
    return f"${v / 1e9:.0f}B"


NAMES_AR = {"US": "الولايات المتحدة", "CN": "الصين", "JP": "اليابان", "DE": "ألمانيا", "FR": "فرنسا",
            "GB": "المملكة المتحدة", "IT": "إيطاليا", "BR": "البرازيل", "CA": "كندا", "IN": "الهند", "RU": "روسيا",
            "ES": "إسبانيا", "MX": "المكسيك", "KR": "كوريا الجنوبية", "AU": "أستراليا", "NL": "هولندا",
            "SA": "السعودية", "CH": "سويسرا", "SE": "السويد", "AR": "الأرجنتين", "IR": "إيران", "ID": "إندونيسيا",
            "PK": "باكستان", "NG": "نيجيريا", "BD": "بنغلاديش", "ET": "إثيوبيا", "EG": "مصر", "PH": "الفلبين",
            "VN": "فيتنام", "TR": "تركيا"}
NAMES_AR_P = dict(NAMES_AR, US="أمريكا", GB="بريطانيا", KR="كوريا ج.")


def ar(s):
    """Matplotlib >= 3.11 lays out Arabic itself (joining + right-to-left); no reshaping needed."""
    return s


def _num(x):
    return f"{x:.0f}" if abs(x - round(x)) < 1e-9 or x >= 10 else f"{x:.1f}"


def money_ar(v):
    if v >= 1e12:
        return ar(f"{_num(v / 1e12)} تريليون $")
    return ar(f"{v / 1e9:.0f} مليار $")


def count_ar(v):
    if v >= 1e9:
        x = v / 1e9
        return ar(f"{x:.0f} مليار" if abs(x - round(x)) < 1e-9 else f"{x:.2f} مليار")
    return ar(f"{v / 1e6:.0f} مليون")


def count(v):
    if v >= 1e9:
        if abs(v / 1e9 - round(v / 1e9)) < 1e-9:
            return f"{v / 1e9:.0f}B"
        return f"{v / 1e9:.2f}B"
    return f"{v / 1e6:.0f}M"


FORMATS = {"money": money, "count": count}
FORMATS_AR = {"money": money_ar, "count": count_ar}


def make_audio(path, seconds, tick_times, event_times, sr=44100, seed=7):
    """Halal sound bed: no music, only a soft clock tick each year and an air whoosh per event."""
    import wave
    import numpy as np
    rng = np.random.default_rng(seed)
    x = np.zeros(int(seconds * sr) + sr)
    n = int(0.012 * sr)
    t = np.arange(n) / sr
    tick = np.diff(rng.standard_normal(n + 1)) * np.exp(-t / 0.0025) * 0.10
    for tt in tick_times:
        i = int(tt * sr)
        x[i:i + n] += tick[:len(x[i:i + n])]
    m = int(0.9 * sr)
    w = rng.standard_normal(m)
    k = 60
    w = np.convolve(w, np.ones(k) / k, mode="same")          # soft, airy noise
    env = np.sin(np.linspace(0, np.pi, m)) ** 2
    whoosh = w * env * 0.55
    for tt in event_times:
        i = max(0, int((tt - 0.35) * sr))
        x[i:i + m] += whoosh[:len(x[i:i + m])]
    x = x[:int(seconds * sr)]
    st = (np.clip(np.stack([x, x], 1), -1, 1) * 32767).astype("<i2")
    with wave.open(str(path), "wb") as f:
        f.setnchannels(2); f.setsampwidth(2); f.setframerate(sr); f.writeframes(st.tobytes())


def sticky_order(prev, cur, margin=1.005):
    """Rank by value, but a country only overtakes the one above it when it leads by more than `margin`,
    so near-ties don't flicker."""
    order = [c for c in prev if c in cur] + sorted([c for c in cur if c not in prev], key=lambda c: -cur[c])
    changed = True
    while changed:
        changed = False
        for i in range(len(order) - 1):
            hi, lo = order[i], order[i + 1]
            if cur[lo] > cur[hi] * margin or (hi not in prev and cur[lo] > cur[hi]):
                order[i], order[i + 1] = lo, hi
                changed = True
    return order


def nice_step(maxv, n=4):
    raw = maxv / n
    mag = 10 ** math.floor(math.log10(raw))
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag:
            return m * mag
    return 10 * mag


def load(path):
    vals = defaultdict(dict)
    meta = {}
    for r in csv.DictReader(open(path)):
        vals[r["id"]][int(r["year"])] = float(r["value"])
        meta[r["id"]] = (r["code"], r["name"])
    return vals, meta


def value_at(series, t):
    y0 = math.floor(t)
    a, b = series.get(y0), series.get(y0 + 1)
    if a is None:
        return None
    if b is None:
        return a
    f = t - y0
    return math.exp(math.log(a) * (1 - f) + math.log(b) * f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("out")
    ap.add_argument("--title", required=True)
    ap.add_argument("--subtitle", default="")
    ap.add_argument("--note", default="")
    ap.add_argument("--portrait", action="store_true")
    ap.add_argument("--top", type=int, default=10)
    ap.add_argument("--sec-per-step", type=float, default=1.5)
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--events")
    ap.add_argument("--hold-start", type=float, default=2.0)
    ap.add_argument("--hold-end", type=float, default=4.0)
    ap.add_argument("--fmt", choices=list(FORMATS), default="money")
    ap.add_argument("--no-audio", action="store_true")
    ap.add_argument("--lang", choices=["en", "ar"], default="en")
    ap.add_argument("--color", action="append", default=[], help="ISO2=#hex, e.g. CN=#FF5A5F (repeatable)")
    a = ap.parse_args()

    fmt = (FORMATS_AR if a.lang == "ar" else FORMATS)[a.fmt]
    if a.lang == "ar":
        plt.rcParams["font.family"] = "Tajawal"
        a.title, a.subtitle, a.note = ar(a.title), ar(a.subtitle), ar(a.note)
    vals, meta = load(a.data)
    years = sorted({y for s in vals.values() for y in s})
    y_first, y_last = years[0], years[-1]
    ids = sorted(vals)
    color = {c: PALETTE[i % len(PALETTE)] for i, c in enumerate(ids)}
    fixed = dict(kv.split("=", 1) for kv in a.color)
    for c in ids:
        if meta[c][0] in fixed:
            color[c] = fixed[meta[c][0]]
    events = json.load(open(a.events)) if a.events else []
    if a.lang == "ar":
        events = [[y, ar(t)] for y, t in events]
    flags = {}
    for c in ids:
        p = FLAGS / f"{meta[c][0]}.png"
        flags[c] = plt.imread(str(p)) if p.exists() else None

    W, H = (1080, 1920) if a.portrait else (1920, 1080)
    if a.portrait:
        L = dict(x0=300, xmax=900, top=420, bottom=1400, name_x=285, name_fs=27, val_fs=26, flag=46,
                 title=(540, 250, "center", 54), sub=(540, 318, "center", 28), year=(540, 1800, "center", 190),
                 event=(540, 1470, "center", 36), note=(540, 1862, "center", 19), tick_fs=20)
        short = SHORT_P
    else:
        L = dict(x0=430, xmax=1600, top=205, bottom=965, name_x=410, name_fs=30, val_fs=28, flag=50,
                 title=(80, 78, "left", 50), sub=(80, 132, "left", 27), year=(1850, 985, "right", 150),
                 event=(1850, 735, "right", 34), note=(80, 1045, "left", 19), tick_fs=20)
        short = SHORT
    if a.lang == "ar":                      # Arabic value labels are longer
        L["xmax"] -= 170 if not a.portrait else 150
        if not a.portrait:                  # Tajawal is taller: lift title/subtitle clear of the tick labels
            L["title"], L["sub"] = (80, 62, "left", 50), (80, 114, "left", 26)
    n = a.top
    row = (L["bottom"] - L["top"]) / n
    bar_h = row * 0.74

    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1])

    steps = int(round((y_last - y_first) * a.sec_per_step * a.fps))
    n_start, n_end = int(a.hold_start * a.fps), int(a.hold_end * a.fps)
    total = n_start + steps + 1 + n_end
    pos = {}
    shown_max = None
    prev_order = []
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                           "-r", str(a.fps), "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                           "-preset", "medium", a.out + ".v.mp4"], stdin=subprocess.PIPE)
    for k in range(total):
        i = min(max(k - n_start, 0), steps)
        t = y_first + (y_last - y_first) * i / steps
        cur = {c: value_at(vals[c], t) for c in ids}
        cur = {c: v for c, v in cur.items() if v}
        # hysteresis while moving; exact ranking once the last year is reached
        order = sticky_order(prev_order, cur) if i < steps else sorted(cur, key=lambda c: -cur[c])
        prev_order = order
        target = {c: r for r, c in enumerate(order)}
        for c in list(pos):
            if c not in cur:
                del pos[c]
        for c in cur:
            if c not in pos:
                pos[c] = n + 1.0 if target[c] >= n else target[c] + 0.0
            pos[c] += (target[c] - pos[c]) * (1.0 if k == 0 else 0.22)
        lead = cur[order[0]]
        shown_max = lead if shown_max is None else shown_max + (lead - shown_max) * 0.2
        scale = (L["xmax"] - L["x0"]) / shown_max

        ax.clear()
        ax.set_xlim(0, W)
        ax.set_ylim(H, 0)
        ax.axis("off")
        ax.set_facecolor(BG)
        # grid
        step = nice_step(shown_max)
        g = step
        while g < shown_max * 1.02:
            x = L["x0"] + g * scale
            ax.plot([x, x], [L["top"] - 18, L["bottom"]], color="#2A3140", lw=1.5, zorder=0)
            ax.text(x, L["top"] - 26, fmt(g), color="#6B7589", fontsize=L["tick_fs"], ha="center", va="bottom")
            g += step
        # bars
        for c in sorted(cur, key=lambda c: -pos[c]):
            p = pos[c]
            alpha = max(0.0, min(1.0, n - 0.15 - p))
            if alpha <= 0:
                continue
            yc = L["top"] + row * (p + 0.5)
            w = max(cur[c] * scale, 2)
            ax.add_patch(FancyBboxPatch((L["x0"], yc - bar_h / 2), w, bar_h, boxstyle="round,pad=0,rounding_size=8",
                                        fc=color[c], ec="none", alpha=alpha, zorder=2))
            if a.lang == "ar":
                name = ar((NAMES_AR_P if a.portrait else NAMES_AR).get(meta[c][0], meta[c][1]))
            else:
                name = short.get(meta[c][1], meta[c][1])
            ax.text(L["name_x"], yc, name, color="white", fontsize=L["name_fs"], fontweight="bold", ha="right",
                    va="center", alpha=alpha, zorder=3)
            fx = L["x0"] + w + 12
            fl = L["flag"]
            if flags[c] is not None:
                ax.imshow(flags[c], extent=(fx, fx + fl, yc + fl / 2, yc - fl / 2), alpha=alpha, zorder=3)
                fx += fl + 10
            ax.text(fx, yc, fmt(cur[c]), color="#DCE3EE", fontsize=L["val_fs"], fontweight="bold", ha="left",
                    va="center", alpha=alpha, zorder=3)
        # text
        tx, ty, ha, fs = L["title"]
        ax.text(tx, ty, a.title, color="white", fontsize=fs, fontweight="heavy", ha=ha, va="center")
        tx, ty, ha, fs = L["sub"]
        ax.text(tx, ty, a.subtitle, color="#9AA5B8", fontsize=fs, ha=ha, va="center")
        tx, ty, ha, fs = L["year"]
        ax.text(tx, ty, str(int(round(t)) if i == steps else int(math.floor(t))), color=GOLD, fontsize=fs,
                fontweight="heavy", ha=ha, va="bottom", alpha=0.85)
        tx, ty, ha, fs = L["note"]
        ax.text(tx, ty, a.note, color="#6B7589", fontsize=fs, ha=ha, va="center")
        for j, (ey, txt) in enumerate(events):
            d = t - ey
            dur = min(1.8, events[j + 1][0] - ey) if j + 1 < len(events) else 1.8
            if 0 <= d < dur and i < steps:
                al = min(1.0, d / 0.15, (dur - d) / 0.3)
                tx, ty, ha, fs = L["event"]
                ax.text(tx, ty, txt, color=BG, fontsize=fs, fontweight="bold", ha=ha, va="center", alpha=al,
                        bbox=dict(boxstyle="round,pad=0.45", fc=GOLD, ec="none", alpha=al))
        fig.canvas.draw()
        ff.stdin.write(bytes(fig.canvas.buffer_rgba()))
    ff.stdin.close()
    ff.wait()
    dur = total / a.fps
    v = a.out + ".v.mp4"
    if a.no_audio:
        Path(v).rename(a.out)
    else:
        t0 = a.hold_start
        ticks = [t0 + (y - y_first) * a.sec_per_step for y in range(y_first + 1, y_last + 1)]
        evs = [t0 + (ey - y_first) * a.sec_per_step for ey, _ in events]
        wav = a.out + ".wav"
        make_audio(wav, dur, ticks, evs)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                        "-shortest", a.out], check=True)
        Path(v).unlink(); Path(wav).unlink()
    print("wrote", a.out, dur, "s")


if __name__ == "__main__":
    main()
