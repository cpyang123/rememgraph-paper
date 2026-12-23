"""Writes overview.html (the graph and the two channels). Coordinates are printed points; 486 x 202 pt."""
from pathlib import Path
W, H = 486, 202
INK, SOFT, LINE, HAIR = "#1c2126", "#56606b", "#8a949f", "#c9d0d7"
C = {"step": ("#2563c9", "#eaf1fb"), "state": ("#e0632a", "#fdf0e9"), "env": ("#0e9f7e", "#e6f6f1"), "task": (INK, "#ffffff")}
o = []


def text(x, y, s, bold=False, anchor="start", fill=INK, style=""):
    o.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{fill}" style="{"font-weight:bold;" if bold else ""}{style}">{s}</text>')


def rect(x, y, w, h, r, fill="#ffffff", stroke=LINE, sw=0.8):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def step(x, y, on=True):
    """Filled: recalled. Pale: in the graph, not recalled for this task."""
    dark, pale = C["step"]
    o.append(f'<circle cx="{x}" cy="{y}" r="5.9" fill="{dark if on else pale}" stroke="{dark if on else "#9dbbe9"}" stroke-width="1.1"/>')


def task(x, y):
    o.append(f'<path d="M{x} {y-7.2}L{x+7.2} {y}L{x} {y+7.2}L{x-7.2} {y}Z" fill="#ffffff" stroke="{INK}" stroke-width="1.1" stroke-linejoin="round"/>')


def chip(kind, x, y, w, label, h=16, round_=False, anchor="middle"):
    dark, pale = C[kind]
    rect(x, y, w, h, h / 2 if round_ else 3, fill=pale, stroke=dark, sw=1.1)
    text(x + w / 2 if anchor == "middle" else x + 9, y + h / 2 + 3.6, label, anchor=anchor)


def edge(d, color=LINE, w=1.0, dash="", head="g"):
    o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round"'
             f'{f" stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""} marker-end="url(#{head})"/>')


def title(n, x, s):
    o.append(f'<circle cx="{x+6.5}" cy="6.8" r="6.5" fill="{INK}"/>')
    text(x + 6.5, 10.4, n, bold=True, anchor="middle", fill="#ffffff")
    text(x + 17, 10.4, s, bold=True)


# ---------------------------------------------------------------- 1: what is written (also the legend)
title(1, 0, "Write after a task")
y = 34
for kind, name, l1, l2 in (("step", "Step", "reasoning, command", "and output of a turn"),
                           ("state", "Work state", "own diff, own test", "results, how it ended"),
                           ("env", "Environment", "how tests run here,", "what is unavailable"),
                           ("task", "Task", "the issue text", "")):
    if kind == "step":
        step(8, y)
    elif kind == "task":
        task(8, y)
    else:
        rect(1, y - 5.5, 14, 11, 2.5 if kind == "state" else 5.5, fill=C[kind][1], stroke=C[kind][0], sw=1.1)
    text(22, y + 3.6, name, bold=True)
    text(22, y + 15.6, l1, fill=SOFT)
    if l2:
        text(22, y + 27.6, l2, fill=SOFT)
    y += 43.5
o.append(f'<circle cx="8" cy="{H-7}" r="5.4" fill="none" stroke="{SOFT}" stroke-width="1.1"/><path d="M4.2 {H-3.2}L11.8 {H-10.8}" stroke="{SOFT}" stroke-width="1.1"/>')
text(22, H - 3.4, "no grader’s verdict", fill=SOFT)

# ---------------------------------------------------------------- 2: the graph
gx, gw = 138, 188
title(2, gx, "One graph per repository")
rect(gx, 18, gw, H - 18.5, 6)
chip("env", gx + 8, 25, gw - 16, "environment", round_=True)
rows = [(76, (0, 1, 0)), (121, (0, 0, 0)), (166, (1, 1, 0))]
tx, sx, wx, ww = gx + 18, (gx + 50, gx + 74, gx + 98), gx + 151, 58
for i, (yy, on) in enumerate(rows):
    if i:
        edge(f"M{tx} {rows[i-1][0]+8.6}V{yy-10}")
    edge(f"M{sx[1]-7.4} {yy}H{sx[0]+8.6}")
    edge(f"M{sx[2]-7.4} {yy}H{sx[1]+8.6}")
    edge(f"M{sx[2]+7.4} {yy}H{wx-ww/2-2.8}")
    edge(f"M{wx} {yy-9}V{yy-14}Q{wx} {yy-20} {wx-6} {yy-20}H{tx+17}Q{tx+8.5} {yy-20} {tx+5.6} {yy-8.6}")
    task(tx, yy)
    for x, f in zip(sx, on):
        step(x, yy, bool(f))
    chip("state", wx - ww / 2, yy - 8, ww, "work state")
o.append(f'<rect x="{gx+72}" y="50" width="44" height="11" fill="#ffffff"/>')
text(gx + 94, 59.6, "works on", anchor="middle", fill=SOFT)
text(gx + 62, 93, "builds on", anchor="middle", fill=SOFT)
text(gx + 113, 93, "leaves", anchor="middle", fill=SOFT)
text(gx + 23, 140.5, "next", fill=SOFT)
step(gx + 28, H - 11.4)
text(gx + 38, H - 7.8, "recalled for the next task", fill=SOFT)

# ---------------------------------------------------------------- 3: the two channels
rx, rw = 354, 131.5
title(3, rx, "Read before the next")


def panel(y, h, name, what):
    rect(rx, y, rw, h, 6)
    o.append(f'<text x="{rx+8}" y="{y+14}" fill="{INK}"><tspan style="font-weight:bold">{name}</tspan><tspan dx="5" fill="{SOFT}">{what}</tspan></text>')


panel(18, 87, "Prompt", "what is true now")
rect(rx + 8, 38, rw - 16, 16, 3, stroke=INK, sw=1.1)
text(rx + rw / 2, 49.6, "the new issue", anchor="middle")
chip("env", rx + 8, 58, rw - 16, "environment", round_=True)
chip("state", rx + 8, 78, rw - 16, "work states")
panel(115, H - 115.5, "Thinking", "how I got there")
rect(rx + 8, 136, rw - 16, 18, 3, fill=C["step"][1], stroke="#9dbbe9", sw=0.8)
for k in range(3):
    step(rx + 19 + k * 15, 145)
text(rx + 63, 148.6, "past steps")
o.append(f'<rect x="{rx+8}" y="164" width="2" height="25" fill="{C["step"][0]}"/>')
text(rx + 15, 174, "the model goes on")
text(rx + 15, 186, "from here …")
# from part to part
edge(f"M{gx-15} 100H{gx-4.5}", INK, 1.6, head="k")
edge(f"M{gx+gw+3} 61H{rx-4.5}", C["state"][0], 1.6, head="o")
edge(f"M{gx+gw+3} 145H{rx-4.5}", C["step"][0], 1.6, head="b")
heads = "".join(f'<marker id="{i}" viewBox="0 0 6 6" refX="4.4" refY="3" markerWidth="{s}" markerHeight="{s}" markerUnits="userSpaceOnUse" orient="auto"><path d="M0.4 0.4L5.6 3L0.4 5.6Z" fill="{c}" stroke="{c}" stroke-width="0.6" stroke-linejoin="round"/></marker>'
                for i, c, s in (("g", LINE, 5.2), ("o", C["state"][0], 7.5), ("b", C["step"][0], 7.5), ("k", INK, 7.5)))
html = f'''<!doctype html><html data-size="{round(W*4/3)} {round(H*4/3)}"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css">
<style>@page{{size:{W}pt {H}pt;margin:0}} body{{width:{W}pt;height:{H}pt;overflow:hidden}} text{{font:10px NS}}</style></head><body>
<svg width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}" style="display:block"><defs>{heads}</defs>{"".join(o)}</svg></body></html>'''
Path(__file__).with_name("overview.html").write_text(html)
