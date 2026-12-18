"""Diagrams for Notes - Std 10 Algebra, Ch 3 Arithmetic Progression."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def growth(path):
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    m = np.arange(1, 10); tara = 100 * m; meera = 10 * 2 ** (m - 1)
    ax.plot(m, tara, "o-", color=BLUE, lw=2, label="Tara: 100, 200, 300, … (A.P., d = 100)"); ax.plot(m, meera, "s-", color=RED, lw=2, label="Meera: 10, 20, 40, … (G.P., ratio 2)")
    for x, y in zip(m, meera):
        if x in (3, 8, 9): ax.annotate(str(y), (x, y), textcoords="offset points", xytext=(-4, 7), fontsize=8, color=RED)
    for x, y in zip(m, tara):
        if x in (3, 8, 9): ax.annotate(str(y), (x, y), textcoords="offset points", xytext=(-4, -13), fontsize=8, color=BLUE)
    ax.set_xlabel("month"); ax.set_ylabel("salary (gold coins)"); ax.grid(True, color="#d9d9d9", lw=0.6); ax.legend(fontsize=8.5, loc="upper left")
    ax.set_title("Linear growth (A.P.) is overtaken by multiplication (G.P.) after the 6th month", fontsize=9.5, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def gauss(path):
    fig, ax = plt.subplots(figsize=(10.5, 2.9)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 2.9)
    top = ["1", "2", "3", "4", "…", "99", "100"]; bot = ["100", "99", "98", "97", "…", "2", "1"]
    for i, (t, b) in enumerate(zip(top, bot)):
        x = 0.9 + i * 1.45
        box(ax, x, 2.2, 0.95, 0.5, t, "#DDEBF7", 10); box(ax, x, 1.4, 0.95, 0.5, b, "#FCE4D6", 10)
        if t != "…": ax.text(x, 0.75, "101", ha="center", fontsize=10, fontweight="bold", color=RED)
        else: ax.text(x, 0.75, "…", ha="center", fontsize=10, color=RED)
    ax.text(0.0, 2.2, "", fontsize=1)
    ax.text(5.25, 0.2, "Each pair adds to 101, there are 100 pairs, so 2 S = 100 × 101 and S = 5050   (Gauss)   —   same idea gives Sₙ = n/2 (first + last)", ha="center", fontsize=8.8, color=GREY)
    fig.tight_layout(); return save(fig, path)


def spiral(path):
    fig, ax = plt.subplots(figsize=(6.2, 4.4)); ax.set_aspect("equal"); ax.axis("off")
    cx = {0: 0.0, 1: 0.5}                                        # centres A (0) and B (0.5)
    # book: radii 0.5, 1, 1.5, 2 ... centres alternate A, B ; semicircles alternate above / below
    for n in range(1, 7):
        r = 0.5 * n; c = 0.0 if n % 2 == 0 else 0.5
        c = 0.5 if n % 2 == 0 else 0.0
        t = np.linspace(0, np.pi, 100)
        sgn = 1 if n % 2 == 1 else -1
        ax.plot(c + r * np.cos(t), sgn * r * np.sin(t), color=[BLUE, RED][n % 2], lw=2)
        ax.text(c + r * 0.0, sgn * (r + 0.12), f"P{n}", ha="center", va="center", fontsize=8.5)
    ax.plot([-3.2, 3.8], [0, 0], color=INK, lw=1); ax.plot([0, 0.5], [0, 0], "o", color=INK, ms=5)
    ax.text(-0.05, -0.15, "A", ha="right", fontsize=9, fontweight="bold"); ax.text(0.55, -0.15, "B", fontsize=9, fontweight="bold")
    ax.set_title("Spiral of semicircles: lengths  π/2, π, 3π/2, … are in A.P.", fontsize=9.5, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


ALL = dict(growth=growth, gauss=gauss, spiral=spiral)
