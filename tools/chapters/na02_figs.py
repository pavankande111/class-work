"""Diagrams for Notes - Std 10 Algebra, Ch 2 Quadratic Equations."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def graph(path):
    fig, ax = plt.subplots(figsize=(6.2, 5.0))
    xs = np.linspace(-3.2, 3.2, 200); ax.plot(xs, xs ** 2, color=BLUE, lw=2, label="y = x²")
    xl = np.linspace(-3.2, 3.2, 10); ax.plot(xl, 2 * xl + 3, color=RED, lw=2, label="y = 2x + 3")
    for p in [(-1, 1), (3, 9)]:
        ax.plot(*p, "o", color=INK, ms=7, zorder=5); ax.annotate(f"({p[0]}, {p[1]})", p, textcoords="offset points", xytext=(8, -14 if p[0] < 0 else 6), fontsize=9, fontweight="bold")
    for p in [(0, 0), (1, 1), (2, 4), (-2, 4), (-3, 9)]: ax.plot(*p, ".", color=BLUE, ms=6)
    ax.set_xlim(-4, 4); ax.set_ylim(-2, 10.5); ax.grid(True, color="#d9d9d9", lw=0.6); ax.axhline(0, color=INK, lw=1); ax.axvline(0, color=INK, lw=1)
    ax.set_title("Solving x² − 2x − 3 = 0 graphically: x = −1 or x = 3", fontsize=9.5, fontweight="bold"); ax.legend(fontsize=8.5, loc="upper center")
    ax.set_xlabel("X"); ax.set_ylabel("Y"); fig.tight_layout(); return save(fig, path)


def nature(path):
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.2))
    xs = np.linspace(-3, 3, 200)
    cases = [("Δ > 0 : real and unequal roots", xs ** 2 - 2, "x² − 2  (cuts X-axis twice)", BLUE), ("Δ = 0 : real and equal roots", xs ** 2, "x²  (touches X-axis once)", GREEN), ("Δ < 0 : roots not real", xs ** 2 + 2, "x² + 2  (does not meet X-axis)", RED)]
    for ax, (t, y, s, c) in zip(axs, cases):
        ax.plot(xs, y, color=c, lw=2); ax.axhline(0, color=INK, lw=1); ax.axvline(0, color=GREY, lw=0.6)
        ax.set_ylim(-3, 6); ax.set_xlim(-3, 3); ax.set_title(t, fontsize=9.5, fontweight="bold"); ax.set_xlabel(s, fontsize=8.5)
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    axs[0].plot([-2 ** 0.5, 2 ** 0.5], [0, 0], "o", color=INK); axs[1].plot([0], [0], "o", color=INK)
    fig.tight_layout(); return save(fig, path)


def methods(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.7)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(-0.5, 3.7)
    box(ax, 5.25, 3.35, 3.4, 0.55, "ax² + bx + c = 0   (a ≠ 0)", "#FFF2CC", 10.5, True)
    items = [(1.3, "Factorisation", "split the middle term\nsum = b, product = ac\n(x − α)(x − β) = 0", "#E2EFDA"),
             (3.95, "Completing the square", "make a = 1, add (b/2)²\nboth sides, then take\nsquare root (± both)", "#DDEBF7"),
             (6.6, "Formula", "x = (−b ± √(b² − 4ac)) / 2a\nalways works", "#FCE4D6"),
             (9.15, "Graph", "intersection of y = x²\nwith a straight line", "#EDEDED")]
    for x, t, d, c in items:
        ax.plot([5.25, x], [3.07, 2.45], color=INK, lw=1.1, zorder=0); box(ax, x, 2.15, 2.4, 0.55, t, c, 9, True); box(ax, x, 1.05, 2.4, 1.5, d, c, 8.1)
    ax.text(5.25, -0.25, "Check: Δ = b² − 4ac decides the nature of roots before solving;  α + β = −b/a,  αβ = c/a", ha="center", fontsize=8.8, color=RED)
    fig.tight_layout(); return save(fig, path)


ALL = dict(graph=graph, nature=nature, methods=methods)
