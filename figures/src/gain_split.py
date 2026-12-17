"""Figure: gain over no memory on ChainSWE, split by whether a bug is graded again on an earlier bug's tests.

    python gain_split.py [out.png]      reads gain_split.json, writes ../gain_split.pdf (and <out.png>, if given)
"""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

HERE = Path(__file__).resolve().parent
for f in (HERE / "fonts").glob("*.ttf"):
    fm.fontManager.addfont(str(f))
plt.rcParams.update({"font.family": "Nimbus Sans", "font.size": 10, "pdf.fonttype": 42, "axes.linewidth": 0.6})

INK, SOFT, GRID, OURS, REST = "#191919", "#555555", "#dddddd", "#257de0", "#8a8a8a"
ROWS = ["ReMemGraph", "CoReMem", "A-MEM", "Graphiti"]
d = json.loads((HERE / "gain_split.json").read_text())

fig, ax = plt.subplots(figsize=(3.25, 2.72))
fig.subplots_adjust(left=0.295, right=0.985, top=0.985, bottom=0.165)
y, ticks, names = 0.0, [], []
for group, title in (("linked", f"Graded again on an earlier bug's tests ({d['linked']['n']} bugs)"),
                     ("other", f"Other later bugs ({d['other']['n']} bugs)")):
    ax.text(-0.425, y, title, transform=ax.get_yaxis_transform(), ha="left", va="center", color=INK,
            fontweight="bold", fontsize=10, zorder=6, bbox={"fc": "white", "ec": "none", "pad": 1.2})
    y -= 1
    for r in ROWS:
        m, lo, hi = d[group][r]
        c = OURS if r == "ReMemGraph" else REST
        ax.plot([lo, hi], [y, y], color=c, lw=2, solid_capstyle="round", zorder=3)
        ax.plot([m], [y], "o", ms=7, color=c, mec="white", mew=1.2, zorder=4)
        ax.text(19.6, y, f"{m:+.1f}".replace("-", "\u2212"), ha="right", va="center", color=INK,
                fontweight="bold" if r == "ReMemGraph" else "normal")
        ticks.append(y)
        names.append(r)
        y -= 1
    y -= 0.35
ax.axvline(0, color=INK, lw=0.8, zorder=2)
ax.set_yticks(ticks, names)
for t in ax.get_yticklabels():
    t.set_color(INK)
    if t.get_text() == "ReMemGraph":
        t.set_fontweight("bold")
ax.set_xlim(-7.5, 20)
ax.set_xticks([-5, 0, 5, 10, 15], ["\u22125", "0", "+5", "+10", "+15"])
ax.set_ylim(y + 0.75, 0.6)
ax.set_xlabel("Gain over no memory (points)", color=INK, x=0.45, labelpad=3)
ax.tick_params(axis="y", length=0, pad=4)
ax.tick_params(axis="x", length=2.5, color=SOFT, labelcolor=INK)
ax.grid(axis="x", color=GRID, lw=0.5, zorder=0)
ax.set_axisbelow(True)
for s in ("top", "right", "left"):
    ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(SOFT)
fig.savefig(HERE.parent / "gain_split.pdf")
if len(sys.argv) > 1:                              # a .png to look at
    fig.savefig(sys.argv[1], dpi=300)
