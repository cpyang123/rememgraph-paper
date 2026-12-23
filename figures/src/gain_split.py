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

INK, SOFT, HAIR, OURS, BAND, REST = "#1c2126", "#56606b", "#d9dee3", "#2563c9", "#eaf1fb", "#7b8590"
ROWS = ["ReMemGraph", "CoReMem", "A-MEM", "Graphiti"]
LEFT, RIGHT, XLIM = 0.292, 0.872, (-7.2, 15.2)
d = json.loads((HERE / "gain_split.json").read_text())

fig, axes = plt.subplots(2, 1, figsize=(3.25, 2.72), sharex=True)
fig.subplots_adjust(left=LEFT, right=RIGHT, top=0.918, bottom=0.155, hspace=0.36)
for ax, group, title in zip(axes, ("linked", "other"), ("Graded again on an earlier bug’s tests", "Other later bugs")):
    fig.text(0.0, ax.get_position().y1 + 0.022, title, fontweight="bold", color=INK, va="bottom")
    fig.text(1.0, ax.get_position().y1 + 0.022, f"{d[group]['n']} bugs", color=SOFT, va="bottom", ha="right")
    # the band behind our row runs from the name to the value
    x0, x1 = (0 - LEFT) / (RIGHT - LEFT), (1 - LEFT) / (RIGHT - LEFT)
    ax.add_patch(plt.Rectangle((x0, -0.46), x1 - x0, 0.92, transform=ax.get_yaxis_transform(), color=BAND, lw=0,
                               clip_on=False, zorder=0))
    for x in (-5, 5, 10, 15):
        ax.axvline(x, color=HAIR, lw=0.6, zorder=1)
    ax.axvline(0, color=INK, lw=0.9, zorder=2)
    for i, r in enumerate(ROWS):
        m, lo, hi = d[group][r]
        ours = r == "ReMemGraph"
        c, weight = (OURS, "bold") if ours else (REST, "normal")
        ax.plot([lo, hi], [i, i], color=c, lw=2, solid_capstyle="round", zorder=3)
        ax.plot([m], [i], "o", ms=7, color=c, mec=BAND if ours else "white", mew=1, zorder=4)
        ax.text(x0 + 0.018, i, r, transform=ax.get_yaxis_transform(), va="center_baseline", color=INK, fontweight=weight)
        ax.text(x1 - 0.018, i, f"{m:+.1f}".replace("-", "\u2212"), transform=ax.get_yaxis_transform(), ha="right",
                va="center_baseline", color=INK, fontweight=weight)
    ax.set_ylim(3.5, -0.5)
    ax.set_xlim(*XLIM)
    ax.set_yticks([])
    ax.tick_params(axis="x", length=0, labelcolor=INK, pad=3)
    for s in ("top", "right", "left", "bottom"):
        ax.spines[s].set_visible(False)
axes[1].set_xticks([-5, 0, 5, 10, 15], ["\u22125", "0", "+5", "+10", "+15"])
fig.text((LEFT + RIGHT) / 2, 0.012, "Gain over no memory (points)", color=INK, ha="center", va="bottom")
fig.savefig(HERE.parent / "gain_split.pdf")
if len(sys.argv) > 1:                              # a .png to look at
    fig.savefig(sys.argv[1], dpi=300)
