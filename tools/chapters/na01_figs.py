"""Graphs for Notes – Std 10 Algebra (Maths Part 1), Ch 1 Linear Equations in Two Variables."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
from fractions import Fraction as Fr
import numpy as np

COL = ["#2F75B5", "#C00000", "#548235", "#7030A0"]


def on_line(e, p):
    a, b, c = e; return a * p[0] + b * p[1] == c


def grid(ax, xr, yr, step=1):
    ax.set_xlim(xr[0] - 0.5, xr[1] + 0.5); ax.set_ylim(yr[0] - 0.5, yr[1] + 0.5); ax.set_aspect("equal")
    ax.set_xticks(range(xr[0], xr[1] + 1, step)); ax.set_yticks(range(yr[0], yr[1] + 1, step))
    ax.grid(True, color="#d9d9d9", lw=0.6); ax.tick_params(labelsize=7, length=0)
    ax.axhline(0, color=INK, lw=1.1); ax.axvline(0, color=INK, lw=1.1)
    for s in ax.spines.values(): s.set_visible(False)
    ax.text(xr[1] + 0.45, 0.15, "X", fontsize=8, fontweight="bold"); ax.text(0.15, yr[1] + 0.2, "Y", fontsize=8, fontweight="bold")


def line(ax, e, xr, yr, c, lab, pts=(), lab_at=None):
    a, b, k = e
    if b == 0:
        x = k / a; ax.plot([x, x], [yr[0] - 0.5, yr[1] + 0.5], color=c, lw=1.8)
    else:
        xs = np.linspace(xr[0] - 0.5, xr[1] + 0.5, 200); ys = (k - a * xs) / b
        m = (ys >= yr[0] - 0.5) & (ys <= yr[1] + 0.5); ax.plot(xs[m], ys[m], color=c, lw=1.8)
    for p in pts:
        assert on_line(e, p), (e, p)
        ax.plot(*p, "o", color=c, ms=3.5)
    if lab_at: ax.text(*lab_at, lab, color=c, fontsize=8.5, fontweight="bold", bbox=dict(fc="white", ec="none", pad=0.5))


def sol(ax, e1, e2, p, off=(0.25, 0.3)):
    assert on_line(e1, p) and on_line(e2, p), (e1, e2, p)
    ax.plot(*p, "o", color="black", ms=5.5, zorder=5)
    ax.annotate(f"({fmt(p[0])}, {fmt(p[1])})", p, xytext=(p[0] + off[0], p[1] + off[1]), fontsize=8.5, fontweight="bold", bbox=dict(fc="#FFF2CC", ec="none", pad=0.6))


def fmt(v):
    v = Fr(v).limit_denominator(100); return str(v.numerator) if v.denominator == 1 else f"{float(v):g}"


def g_2xy4(path):
    fig, ax = plt.subplots(figsize=(4.4, 4.4)); grid(ax, (-3, 5), (-7, 3))
    line(ax, (2, -1, 4), (-3, 5), (-7, 3), COL[0], "2x − y = 4", [(0, -4), (2, 0), (3, 2), (-1, -6)], (3.3, 1.2))
    for p in [(0, -4), (2, 0), (3, 2), (-1, -6)]: ax.annotate(f"({p[0]}, {p[1]})", p, xytext=(p[0] + 0.25, p[1] - 0.15), fontsize=7.5)
    return save(fig, path)


def g_axes(path):
    fig, ax = plt.subplots(figsize=(4.6, 3.8)); grid(ax, (-4, 5), (-3, 4))
    line(ax, (0, 1, 2), (-4, 5), (-3, 4), COL[0], "y = 2 (parallel to X-axis)", [(1, 2), (4, 2), (-3, 2)], (-3.9, 2.35))
    line(ax, (1, 0, 2), (-4, 5), (-3, 4), COL[1], "x = 2 (parallel\nto Y-axis)", [(2, 3), (2, 1), (2, -1), (2, -3)], (2.2, -2.2))
    return save(fig, path)


def g_intersect(path):
    fig, ax = plt.subplots(figsize=(4.4, 4.4)); grid(ax, (-2, 6), (-4, 5))
    e1, e2 = (1, 1, 4), (2, -1, 2)
    line(ax, e1, (-2, 6), (-4, 5), COL[0], "x + y = 4", [(-1, 5), (4, 0), (1, 3), (6, -2)], (4.3, -1.0))
    line(ax, e2, (-2, 6), (-4, 5), COL[1], "2x − y = 2", [(0, -2), (1, 0), (3, 4), (-1, -4)], (3.2, 3.0))
    sol(ax, e1, e2, (2, 2)); return save(fig, path)


def g_three(path):
    """Unique / infinite / no solution side by side."""
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.6))
    ax = axs[0]; grid(ax, (-2, 6), (-4, 5)); line(ax, (1, 1, 4), (-2, 6), (-4, 5), COL[0], "x + y = 4", (), (3.6, -0.9)); line(ax, (2, -1, 2), (-2, 6), (-4, 5), COL[1], "2x − y = 2", (), (2.9, 3.4)); sol(ax, (1, 1, 4), (2, -1, 2), (2, 2))
    ax.set_title("Intersecting lines\nunique solution", fontsize=9.5, fontweight="bold")
    ax = axs[1]; grid(ax, (-4, 8), (-3, 5))
    line(ax, (1, 2, 4), (-4, 8), (-3, 5), COL[0], "x + 2y = 4", [(-2, 3), (0, 2), (2, 1)], (-3.8, 4.2))
    line(ax, (3, 6, 12), (-4, 8), (-3, 5), COL[1], "3x + 6y = 12", [(-4, 4), (1, Fr(3, 2)), (8, -2)], (3.5, -1.4))
    ax.plot([-4, 8], [4, -2], color=COL[1], lw=1.2, ls="--")
    ax.set_title("Coincident lines\ninfinitely many solutions", fontsize=9.5, fontweight="bold")
    ax = axs[2]; grid(ax, (-2, 8), (-4, 3))
    line(ax, (1, -2, 4), (-2, 8), (-4, 3), COL[0], "x − 2y = 4", [(0, -2), (4, 0), (6, 1)], (5.0, -0.5))
    line(ax, (2, -4, 12), (-2, 8), (-4, 3), COL[1], "2x − 4y = 12", [(0, -3), (6, 0), (8, 1)], (0.3, -3.7))
    ax.set_title("Parallel lines\nno solution", fontsize=9.5, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def g_grid(path, items, ncol=3, size=3.3):
    n = len(items); nrow = (n + ncol - 1) // ncol
    fig, axs = plt.subplots(nrow, ncol, figsize=(size * ncol, size * nrow)); axs = np.array(axs).reshape(-1)
    for ax, (t, e1, e2, p, xr, yr, P1, P2) in zip(axs, items):
        grid(ax, xr, yr)
        line(ax, e1, xr, yr, COL[0], "", P1); line(ax, e2, xr, yr, COL[1], "", P2); sol(ax, e1, e2, p)
        ax.set_title(t, fontsize=9, fontweight="bold")
    for ax in axs[n:]: ax.axis("off")
    fig.tight_layout(); return save(fig, path)


PS12 = [("(1) x + y = 6;  x − y = 4", (1, 1, 6), (1, -1, 4), (5, 1), (-1, 7), (-3, 7), [(0, 6), (6, 0)], [(4, 0), (0, -4)]),
        ("(2) x + y = 5;  x − y = 3", (1, 1, 5), (1, -1, 3), (4, 1), (-1, 6), (-4, 6), [(0, 5), (5, 0)], [(3, 0), (0, -3)]),
        ("(3) x + y = 0;  2x − y = 9", (1, 1, 0), (2, -1, 9), (3, -3), (-2, 6), (-6, 3), [(0, 0), (-2, 2)], [(4, -1), (5, 1)]),
        ("(4) 3x − y = 2;  2x − y = 3", (3, -1, 2), (2, -1, 3), (-1, -5), (-3, 3), (-7, 4), [(0, -2), (1, 1)], [(0, -3), (2, 1)]),
        ("(5) 3x − 4y = −7;  5x − 2y = 0", (3, -4, -7), (5, -2, 0), (1, Fr(5, 2)), (-3, 4), (-3, 5), [(-1, 1), (3, 4)], [(0, 0), (2, 5)]),
        ("(6) 2x − 3y = 4;  3y − x = 4", (2, -3, 4), (-1, 3, 4), (8, 4), (-2, 9), (-3, 6), [(2, 0), (5, 2)], [(2, 2), (5, 3)])]
PS1 = [("(1) 2x + 3y = 12;  x − y = 1", (2, 3, 12), (1, -1, 1), (3, 2), (-1, 7), (-2, 5), [(0, 4), (6, 0)], [(1, 0), (0, -1)]),
       ("(2) x − 3y = 1;  3x − 2y = −4", (1, -3, 1), (3, -2, -4), (-2, -1), (-5, 4), (-4, 3), [(1, 0), (4, 1)], [(0, 2), (-4, -4)]),
       ("(3) 5x − 6y = −30;  5x + 4y = 20", (5, -6, -30), (5, 4, 20), (0, 5), (-6, 4), (-1, 7), [(-6, 0), (6, 10)], [(4, 0), (-4, 10)]),
       ("(4) 3x − y = 2;  2x + y = 8", (3, -1, 2), (2, 1, 8), (2, 4), (-1, 5), (-3, 8), [(0, -2), (1, 1)], [(4, 0), (0, 8)]),
       ("(5) 3x + y = 10;  x − y = 2", (3, 1, 10), (1, -1, 2), (3, 1), (-1, 5), (-3, 7), [(2, 4), (4, -2)], [(2, 0), (0, -2)])]


def g_ps12(path): return g_grid(path, PS12)
def g_ps1(path): return g_grid(path, PS1)


def g_act(path):
    fig, ax = plt.subplots(figsize=(4.4, 4.6)); grid(ax, (-5, 6), (-8, 9), 1)
    e1, e2 = (1, -1, 1), (5, -3, 1)
    line(ax, e1, (-5, 6), (-8, 9), COL[0], "x − y = 1", [(0, -1), (1, 0), (3, 2), (-2, -3)], (3.3, 1.2))
    line(ax, e2, (-5, 6), (-8, 9), COL[1], "5x − 3y = 1", [(2, 3), (5, 8), (-4, -7), (-1, -2)], (3.6, 6.4))
    sol(ax, e1, e2, (-1, -2), off=(-3.6, 0.6)); ax.tick_params(labelsize=6)
    return save(fig, path)


ALL = dict(g_2xy4=g_2xy4, g_axes=g_axes, g_intersect=g_intersect, g_three=g_three, g_act=g_act, g_ps12=g_ps12, g_ps1=g_ps1)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
