"""Race thumbnails (1280x720).   python race_thumb.py [gdp|pop]"""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[2]
for f in Path("/usr/share/fonts/opentype/inter").glob("Inter-*.otf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams["font.family"] = "Inter"
BG, GOLD = "#0E1117", "#F2C14E"
KIND = sys.argv[1] if len(sys.argv) > 1 else "gdp"
CFG = {
    "gdp": dict(csv="race_gdp_top10.csv", lines=["WHO RULES", "THE WORLD", "ECONOMY?"],
                sub="Top 10 GDP race · World Bank data", out="2026-12-04_race-01_top10-economies_EN.png"),
    "pop": dict(csv="race_pop_top10.csv", lines=["WHO HAS", "THE MOST", "PEOPLE?"],
                sub="Population race · World Bank data", out="2026-12-05_race-02_most-populous_EN.png"),
}[KIND]
v = {}
for r in csv.DictReader(open(ROOT / "data" / CFG["csv"])):
    if r["year"] == "2025":
        v[r["code"]] = float(r["value"])
top = sorted(v, key=lambda c: -v[c])[:5]
cols = {"US": "#00CEC9", "CN": "#FF9F43", "DE": "#F78FB3", "JP": "#FD79A8", "IN": "#FF7F50", "GB": "#ECCC68"}
W, H = 1280, 720
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100, facecolor=BG)
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
for k, line in enumerate(CFG["lines"]):
    ax.text(60, 120 + 95 * k, line, color="white", fontsize=62, fontweight="heavy", va="center")
ax.text(60, 450, "1960", color=GOLD, fontsize=74, fontweight="heavy", va="center")
ax.text(288, 450, "→", color="white", fontsize=60, fontweight="heavy", va="center")
ax.text(370, 450, "2025", color=GOLD, fontsize=74, fontweight="heavy", va="center")
ax.text(60, 590, CFG["sub"], color="#9AA5B8", fontsize=24, va="center")
if KIND == "pop":
    cols = {"CN": "#FF5A5F", "IN": "#FF9F43", "US": "#4FC3F7", "ID": "#E84393", "PK": "#2ED573"}
x0, xm, y0, rh = 820, 1140, 110, 104
for i, c in enumerate(top):
    yc = y0 + i * rh + rh / 2
    w = (xm - x0) * v[c] / v[top[0]]
    ax.add_patch(FancyBboxPatch((x0, yc - 34), w, 68, boxstyle="round,pad=0,rounding_size=10", fc=cols.get(c, GOLD), ec="none"))
    fl = plt.imread(str(ROOT / f"assets/flags/{c}.png"))
    fx = x0 + w + 14
    ax.imshow(fl, extent=(fx, fx + 66, yc + 33, yc - 33), zorder=3)
    ax.text(x0 - 14, yc, f"#{i + 1}", color="white", fontsize=30, fontweight="heavy", ha="right", va="center")
out = ROOT / "thumbnails" / CFG["out"]
fig.savefig(out, dpi=100, facecolor=BG)
print(out)
