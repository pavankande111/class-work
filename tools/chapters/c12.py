"""Shared helpers for Std XII Chemistry question banks."""
from c11 import *
import c11 as _c11

def new(chapter): return Paper("CHEMISTRY", chapter, class_label="12")
def done(P, folder, title):
    print(P.save(os.path.join(ROOT, folder, folder + "_Question_Bank.docx"), title + " – Question Bank"))

def mol(ax, atoms, bonds, fs=12, trim=0.24, lw=1.6, gap=0.06):
    """atoms: {id:(x,y,text|None)}; bonds: [(a,b,order)] or (a,b,'wedge'|'dash')."""
    for b in bonds:
        a1, a2, o = b[0], b[1], b[2]
        x1, y1, t1 = atoms[a1]; x2, y2, t2 = atoms[a2]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; nx, ny = -uy, ux
        s = trim if t1 else 0; e = trim if t2 else 0
        p, q = (x1 + ux * s, y1 + uy * s), (x2 - ux * e, y2 - uy * e)
        if o == "wedge":
            ax.add_patch(Polygon([p, (q[0] + nx * 0.1, q[1] + ny * 0.1), (q[0] - nx * 0.1, q[1] - ny * 0.1)], fc=INK, ec=INK)); continue
        if o == "dash":
            for k in range(1, 7):
                f = k / 7; w = 0.1 * f; c = (p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)
                ax.plot([c[0] - nx * w, c[0] + nx * w], [c[1] - ny * w, c[1] + ny * w], color=INK, lw=1.2)
            continue
        offs = {1: [0], 2: [-gap, gap], 3: [-2 * gap, 0, 2 * gap]}[o]
        for d in offs: line(ax, (p[0] + nx * d, p[1] + ny * d), (q[0] + nx * d, q[1] + ny * d), lw=lw)
    for k, (x, y, t) in atoms.items():
        if t: ax.text(x, y, t, fontsize=fs, ha="center", va="center", fontweight="bold")

def hexring(cx, cy, r=0.7, start=90):
    return [(cx + r * math.cos(math.radians(start + 60 * i)), cy + r * math.sin(math.radians(start + 60 * i))) for i in range(6)]

def scheme(name, nodes, reagents, w=7.0, h=1.5, fs=11, rfs=8, step=2.2):
    """nodes: list of strings ('A' style blanks given as '(A) ____'); reagents: list of (above, below) per arrow."""
    f, ax = plt.subplots(figsize=(w, h), dpi=200); ax.axis("off")
    n = len(nodes); ax.set_xlim(-0.8, step * (n - 1) + 0.8); ax.set_ylim(-1, 1)
    for i, s in enumerate(nodes): ax.text(i * step, 0, s, fontsize=fs, ha="center", va="center", fontweight="bold")
    for i, (a, b) in enumerate(reagents):
        x0, x1 = i * step + 0.62, (i + 1) * step - 0.62
        arrow(ax, (x0, 0), (x1, 0)); ax.text((x0 + x1) / 2, 0.18, a, fontsize=rfs, ha="center", va="bottom")
        if b: ax.text((x0 + x1) / 2, -0.16, b, fontsize=rfs, ha="center", va="top")
    return save(f, name)

def lonepair(ax, c, ang, r=0.5, d=0.12):
    a = math.radians(ang); cx, cy = c[0] + r * math.cos(a), c[1] + r * math.sin(a); nx, ny = -math.sin(a) * d, math.cos(a) * d
    ax.plot([cx + nx, cx - nx], [cy + ny, cy - ny], "o", ms=3.0, color="#C00000")

def clean(ax):
    for s in ("top", "right"): ax.spines[s].set_visible(False)
