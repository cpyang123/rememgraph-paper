"""Writes overview.html (the graph and the two channels). Coordinates are printed points; 486 x 206 pt."""
from pathlib import Path
W, H = 486, 206
INK, SOFT, LINE = "#191919", "#555555", "#6e6e6e"
C = {"step": ("#257de0", "#e6f0fc"), "state": ("#f47230", "#fdebe1"), "env": ("#00b894", "#dff6f0"), "task": (LINE, "#ffffff")}
o = []


def text(x, y, s, bold=False, anchor="start", fill=INK, style=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" style="{"font-weight:bold;" if bold else ""}{style}">{s}</text>')


def node(kind, x, y, on=True, label=None, w=52):
    dark, pale = C[kind]
    fill, sw = (dark if on else "#ffffff"), 1.3
    if kind == "step":
        o.append(f'<circle cx="{x}" cy="{y}" r="6.2" fill="{fill}" stroke="{dark}" stroke-width="{sw}"/>')
    elif kind == "task":
        o.append(f'<path d="M{x} {y-7.4}L{x+7.4} {y}L{x} {y+7.4}L{x-7.4} {y}Z" fill="{pale}" stroke="{dark}" stroke-width="{sw}"/>')
    elif kind == "state":
        h = 14 if label else 11
        ww = w if label else 13
        o.append(f'<rect x="{x-ww/2}" y="{y-h/2}" width="{ww}" height="{h}" rx="2.5" fill="{pale if label else fill}" stroke="{dark}" stroke-width="{sw}"/>')
        if label:
            text(x, y + 3.5, label, anchor="middle")
    else:
        ww = w if label else 16
        h = 14 if label else 10
        o.append(f'<rect x="{x-ww/2}" y="{y-h/2}" width="{ww}" height="{h}" rx="{h/2}" fill="{pale if label else fill}" stroke="{dark}" stroke-width="{sw}"/>')
        if label:
            text(x, y + 3.5, label, anchor="middle")


def edge(d, color=LINE, w=1.1, dash="", head="g"):
    o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}"{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""} marker-end="url(#{head})"/>')


# ---------------------------------------------------------------- left: what is written (also the legend)
text(0, 9, "After a task: write", bold=True)
y = 30
for kind, name, l1, l2 in (("step", "Step", "reasoning, command", "and output of a turn"),
                           ("state", "Work state", "own diff, own test", "results, how it ended"),
                           ("env", "Environment", "how tests run here,", "what is unavailable"),
                           ("task", "Task", "the issue text", "")):
    node(kind, 9, y)
    text(23, y + 3.6, name, bold=True)
    text(23, y + 15.6, l1)
    if l2:
        text(23, y + 27.6, l2)
    y += 44
text(0, 202.5, "Never: the grader’s verdict", fill=SOFT, style="font-style:italic")

# ---------------------------------------------------------------- middle: the graph
gx = 138
o.append(f'<rect x="{gx}" y="16" width="186" height="189" rx="6" fill="#ffffff" stroke="{LINE}" stroke-width="0.8"/>')
text(gx, 9, "Evidence graph of the repository", bold=True)
node("env", gx + 94, 32, label="environment", w=70)
rows = [(70, "Task 1", (0, 1, 0)), (118, "Task 2", (0, 0, 0)), (166, "Task 3", (1, 1, 0))]
tx, sx, wx = gx + 18, (gx + 50, gx + 74, gx + 98), gx + 151
for i, (yy, name, on) in enumerate(rows):
    if i:
        edge(f"M{tx} {rows[i-1][0]+8.5}V{yy-10.5}")
    edge(f"M{sx[1]-7.6} {yy}H{sx[0]+9.2}")
    edge(f"M{sx[2]-7.6} {yy}H{sx[1]+9.2}")
    edge(f"M{sx[2]+7.6} {yy}H{wx-29.5}")
    edge(f"M{wx} {yy-8}C{wx-14} {yy-25} {tx+26} {yy-25} {tx+4.5} {yy-8.4}", dash="2.6 2")
    node("task", tx, yy)
    for x, f in zip(sx, on):
        node("step", x, yy, on=bool(f))
    node("state", wx, yy, label="work state", w=54)
text(gx + 62, 86, "builds on", anchor="middle", fill=SOFT)
text(gx + 113, 86, "leaves", anchor="middle", fill=SOFT)
o.append(f'<rect x="{gx+73}" y="45" width="42" height="11" fill="#ffffff"/>')
text(gx + 94, 53.6, "works on", anchor="middle", fill=SOFT)
text(gx + 23, 96.6, "next", fill=SOFT)
for yy, name, _ in rows:
    pass
text(gx + 94, 195, "filled: recalled for the next task", anchor="middle", fill=SOFT, style="font-style:italic")

# ---------------------------------------------------------------- right: the two channels
rx = 352
text(rx, 9, "Before the next: read", bold=True)


def panel(y, h, title, color):
    o.append(f'<rect x="{rx}" y="{y}" width="133" height="{h}" rx="5" fill="#ffffff" stroke="{color}" stroke-width="1.3"/>')
    text(rx + 8, y + 13.5, title, bold=True)


panel(16, 88, "In the prompt", INK)
text(rx + 8, 43.5, "the new issue")
node("env", rx + 45, 57, label="environment", w=74)
node("state", rx + 45, 75, label="work states", w=74)
text(rx + 8, 97.5, "what is true now", fill=SOFT, style="font-style:italic")
panel(116, 89, "In the thinking", INK)
for k in range(3):
    node("step", rx + 15 + k * 17, 142)
text(rx + 66, 145.6, "past steps")
o.append(f'<path d="M{rx+15} 151V163" stroke="{C["step"][0]}" stroke-width="1.3" marker-end="url(#b)"/>')
text(rx + 8, 178, "the model goes on")
text(rx + 8, 190, "from here …")
text(rx + 8, 0, "")
# channel arrows
edge(f"M{gx-19} 110H{gx-3.5}", INK, 1.8, head="k")
edge(f"M{gx+186} 60H{rx-4}", C["state"][0], 1.8, head="o")
edge(f"M{gx+186} 160H{rx-4}", C["step"][0], 1.8, head="b2")
heads = "".join(f'<marker id="{i}" viewBox="0 0 6 6" refX="4.6" refY="3" markerWidth="{s}" markerHeight="{s}" markerUnits="userSpaceOnUse" orient="auto"><path d="M0 0L6 3L0 6Z" fill="{c}"/></marker>'
                for i, c, s in (("g", LINE, 5.5), ("o", C["state"][0], 8), ("b2", C["step"][0], 8), ("b", C["step"][0], 6), ("k", INK, 8)))
html = f'''<!doctype html><html data-size="{round(W*4/3)} {round(H*4/3)}"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css">
<style>@page{{size:{W}pt {H}pt;margin:0}} body{{width:{W}pt;height:{H}pt;overflow:hidden}} text{{font:10px NS}}</style></head><body>
<svg width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}" style="display:block"><defs>{heads}</defs>{"".join(o)}</svg></body></html>'''
Path(__file__).with_name("overview.html").write_text(html)
