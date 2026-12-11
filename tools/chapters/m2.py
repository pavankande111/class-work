"""Shared helpers for Mathematics Part 2 (Geometry, Std 10) question banks."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qbank import Paper, ROOT
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Arc, Polygon, Wedge
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]
T = tempfile.mkdtemp()
SUBJ = "MATHEMATICS – II"
INK = "#222"

def new(chapter): return Paper(SUBJ, chapter)

def done(P, folder, title):
    print(P.save(os.path.join(ROOT, folder, folder + "_Question_Bank.docx"), title + " – Question Bank"))

def canvas(w, h):
    f, ax = plt.subplots(figsize=(w, h), dpi=200); ax.set_aspect("equal"); ax.axis("off"); return f, ax

def save(f, name):
    p = f"{T}/{name}.png"; f.savefig(p, bbox_inches="tight", pad_inches=0.06); plt.close(f); return p

def seg(ax, p, q, lw=1.6, ls="-", c=INK): ax.plot([p[0], q[0]], [p[1], q[1]], lw=lw, ls=ls, color=c, solid_capstyle="round")

def pts(ax, d, off=None, fs=12, ctr=None):
    """Mark points (dict name->xy) with a dot and a label pushed away from ctr (or custom offsets)."""
    off = off or {}
    ctr = np.mean([np.array(v) for v in d.values()], axis=0) if ctr is None else np.array(ctr)
    for k, v in d.items():
        v = np.array(v, float); ax.plot(*v, "o", ms=3, color=INK)
        if k in off: dx, dy = off[k]
        else:
            u = v - ctr; n = np.hypot(*u) or 1; dx, dy = u / n * 0.28
        ax.text(v[0] + dx, v[1] + dy, k, fontsize=fs, fontweight="bold", ha="center", va="center")

def txt(ax, xy, s, fs=10, **kw): ax.text(xy[0], xy[1], s, fontsize=fs, ha="center", va="center", **kw)

def mid(p, q, t=0.5): return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

def perp_label(ax, p, q, s, side=1, d=0.42, fs=10):
    m = np.array(mid(p, q)); u = np.array(q, float) - np.array(p, float); n = np.array([-u[1], u[0]]) / np.hypot(*u) * side
    ax.text(*(m + n * d), s, fontsize=fs, ha="center", va="center")

def rt_mark(ax, vertex, a, b, s=0.28):
    v, a, b = (np.array(x, float) for x in (vertex, a, b)); ua = (a - v) / np.hypot(*(a - v)); ub = (b - v) / np.hypot(*(b - v))
    p1, p2, p3 = v + ua * s, v + (ua + ub) * s, v + ub * s
    ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], lw=1, color=INK)

def tri_sides(a, b, c):
    """Return A,B,C with BC=a, CA=b, AB=c; B at origin, C on +x axis."""
    B = (0.0, 0.0); C = (a, 0.0); x = (c * c + a * a - b * b) / (2 * a); y = math.sqrt(max(c * c - x * x, 0)); return (x, y), B, C

def tick(ax, p, q, n=1, size=0.11, gap=0.09):
    m = np.array(mid(p, q)); u = np.array(q, float) - np.array(p, float); u /= np.hypot(*u); nrm = np.array([-u[1], u[0]])
    for i in range(n):
        c = m + u * (i - (n - 1) / 2) * gap
        a, b = c + nrm * size, c - nrm * size; ax.plot([a[0], b[0]], [a[1], b[1]], lw=1.3, color=INK)
