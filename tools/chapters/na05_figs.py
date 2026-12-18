"""Diagrams for Notes - Std 10 Algebra, Ch 5 Probability."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
from matplotlib.patches import Rectangle

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)
PRIMES = {2, 3, 5, 7, 11}


def dice(path):
    fig, ax = plt.subplots(figsize=(6.2, 5.0)); ax.set_xlim(0.4, 6.6); ax.set_ylim(0.4, 6.6); ax.set_aspect("equal")
    for a in range(1, 7):
        for b in range(1, 7):
            hit = a + b in PRIMES
            ax.add_patch(Rectangle((b - 0.5, 7 - a - 0.5), 1, 1, fc="#FCE4D6" if hit else "white", ec="#888", lw=0.8))
            ax.text(b, 7 - a, f"{a},{b}", ha="center", va="center", fontsize=9, color=RED if hit else INK, fontweight="bold" if hit else "normal")
    ax.set_xticks(range(1, 7)); ax.set_yticks(range(1, 7)); ax.set_yticklabels(range(6, 0, -1))
    ax.set_xlabel("number on the second die"); ax.set_ylabel("number on the first die")
    ax.set_title("Sample space of two dice: n(S) = 36\nshaded: sum is prime (2, 3, 5, 7, 11) → n(E) = 15", fontsize=10, fontweight="bold")
    return save(fig, path)


def scale(path):
    fig, ax = plt.subplots(figsize=(10.5, 2.6)); ax.axis("off"); ax.set_xlim(-0.6, 11); ax.set_ylim(0, 2.6)
    ax.plot([0, 10], [1.4, 1.4], color=INK, lw=2.5)
    for v, lab, w in [(0, "0  (0 %)", "impossible event"), (2.5, "1/4  (25 %)", "unlikely"), (5, "1/2  (50 %)", "equally likely\nas not"), (7.5, "3/4  (75 %)", "likely"), (10, "1  (100 %)", "sure event")]:
        ax.plot([v, v], [1.25, 1.55], color=INK, lw=2); ax.text(v, 1.85, lab, ha="center", fontsize=10.5, fontweight="bold", color=BLUE)
        ax.text(v, 0.7, w, ha="center", va="center", fontsize=9.5, color=ORANGE)
    ax.set_title("Probability lies between 0 and 1:   0 ≤ P(E) ≤ 1", fontsize=11, fontweight="bold")
    return save(fig, path)


def cards(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.6)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.6)
    box(ax, 5.25, 3.2, 2.8, 0.55, "Pack of 52 cards", "#BDD7EE", fs=12)
    for x, t, c in [(2.6, "26 red cards", "#F4B6B6"), (7.9, "26 black cards", "#D9D9D9")]:
        arr(ax, (5.25, 2.92), (x, 2.4), c=GREY); box(ax, x, 2.1, 2.6, 0.55, t, c, fs=11)
    for x, t, c, p in [(1.3, "13 hearts ♥", "#F4B6B6", 2.6), (3.9, "13 diamonds ♦", "#F4B6B6", 2.6), (6.5, "13 clubs ♣", "#D9D9D9", 7.9), (9.1, "13 spades ♠", "#D9D9D9", 7.9)]:
        arr(ax, (p, 1.82), (x, 1.3), c=GREY); box(ax, x, 1.0, 2.3, 0.55, t, c, fs=10.5)
    ax.text(5.25, 0.3, "each suit: A, 2, 3, … 10, J, Q, K     face cards (K, Q, J) = 3 × 4 = 12     aces = 4", ha="center", fontsize=10, color=GREEN, fontweight="bold")
    return save(fig, path)


ALL = dict(dice=dice, scale=scale, cards=cards)
