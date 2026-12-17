"""Diagrams for Notes - Chemistry XII, Ch 16 Green Chemistry and Nanochemistry."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def principles(path):
    fig, ax = plt.subplots(figsize=(10.5, 4.4)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 4.4)
    P = ["1  Prevention\nof waste", "2  Atom\neconomy", "3  Less hazardous\nsynthesis", "4  Designing\nsafer chemicals", "5  Safer solvents\nand auxiliaries", "6  Design for\nenergy efficiency",
         "7  Renewable\nfeedstocks", "8  Reduce\nderivatives", "9  Catalysis", "10  Design for\ndegradation", "11  Real-time\nanalysis", "12  Accident\nprevention"]
    cols = ["#E2EFDA", "#DDEBF7", "#FFF2CC", "#FCE4D6"]
    for i, s in enumerate(P):
        r, c = divmod(i, 4); box(ax, 1.3 + c * 2.65, 3.15 - r * 1.25, 2.4, 0.95, s, cols[(r + c) % 4], 9)
    ax.text(5.25, 4.25, "Twelve principles of green chemistry (Paul T. Anastas)", ha="center", fontsize=10.5, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def scale(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.4))
    items = [("atom", 0.1), ("DNA width", 2), ("carbon nanotube", 2), ("virus", 100), ("bacterium", 2000), ("red blood cell", 5000), ("human hair", 50000), ("ant", 5e6)]
    items = sorted(items, key=lambda t: t[1]); names = [a for a, _ in items]; vals = [v for _, v in items]
    ax.barh(range(len(vals)), np.log10(vals) + 1.5, color=[BLUE if 1 <= v <= 100 else GREY for v in vals]); ax.set_yticks(range(len(vals))); ax.set_yticklabels(names, fontsize=8.5)
    ax.set_xticks(np.log10([0.1, 1, 10, 100, 1e3, 1e4, 1e5, 1e6, 1e7]) + 1.5); ax.set_xticklabels(["0.1 nm", "1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm", "1 cm"], fontsize=8)
    ax.axvspan(np.log10(1) + 1.5, np.log10(100) + 1.5, color=ORANGE, alpha=0.18); ax.text(np.log10(10) + 1.5, 7.55, "nanoscale 1–100 nm", ha="center", fontsize=9, color=ORANGE, fontweight="bold")
    ax.set_title("Size scale (logarithmic): 1 nm = 10⁻⁹ m", fontsize=10, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); ax.set_ylim(-0.6, 8.0)
    fig.tight_layout(); return save(fig, path)


def surface(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.9)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.9); ax.set_aspect("equal")
    def cube(x, y, s, n):
        d = s * 0.35; ax.add_patch(plt.Rectangle((x, y), s, s, fc="#DDEBF7", ec=INK, lw=1.3))
        ax.add_patch(plt.Polygon([(x, y + s), (x + d, y + s + d), (x + s + d, y + s + d), (x + s, y + s)], fc="#E2EFDA", ec=INK, lw=1.3))
        ax.add_patch(plt.Polygon([(x + s, y), (x + s + d, y + d), (x + s + d, y + s + d), (x + s, y + s)], fc="#FCE4D6", ec=INK, lw=1.3))
        for k in range(1, n):
            f = k / n; ax.plot([x + f * s, x + f * s], [y, y + s], color=GREY, lw=0.6); ax.plot([x, x + s], [y + f * s, y + f * s], color=GREY, lw=0.6)
            ax.plot([x + f * s, x + f * s + d], [y + s, y + s + d], color=GREY, lw=0.6) if False else None
    cube(0.6, 0.8, 1.6, 1); cube(3.7, 0.8, 1.6, 2); cube(6.8, 0.8, 1.6, 3)
    for x, t in [(1.7, "1 cube of side 1 m\nS = 6 × 1² = 6 m²"), (4.8, "8 cubes of side ½ m\nS = 8 × 6 × (½)² = 12 m²"), (7.9, "27 cubes of side ⅓ m\nS = 27 × 6 × (⅓)² = 18 m²")]:
        ax.text(x, 0.3, t, ha="center", va="center", fontsize=8.8)
    ax.text(5.25, 3.7, "Volume stays 1 m³ but total surface area rises as the particles get smaller (n cubes: S = 6n)", ha="center", fontsize=9.5, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def synth(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.7)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.7)
    box(ax, 1.3, 3.2, 2.3, 0.5, "Top-down", "#FCE4D6", 10, True); box(ax, 1.3, 2.3, 2.3, 0.9, "bulk material\nbroken into finer pieces\n(milling, grinding)", "white", 8.3)
    arr(ax, (1.3, 2.8), (1.3, 2.78), INK, 0.1)
    box(ax, 1.3, 1.2, 2.3, 0.7, "nanoparticles", "#E2EFDA", 9, True); arr(ax, (1.3, 1.85), (1.3, 1.57), INK, 1.5)
    box(ax, 1.3, 0.45, 2.3, 0.55, "Bottom-up: atoms → clusters\n→ nanoparticles (colloids)", "#DDEBF7", 7.8)
    steps = ["1 Precursor solution\nmetal alkoxide M–OR", "2 Hydrolysis\nMOR + H₂O → MOH + ROH", "3 Condensation / gelation\nMOH + ROM → M–O–M + ROH", "4 Ageing\ngel → solid mass", "5 Drying\nremove water, volatiles", "6 Heating to 800 °C\ndehydration → oxide nanoparticles"]
    for i, s in enumerate(steps):
        r, c = divmod(i, 3); x = 4.0 + c * 2.35; y = 2.6 - r * 1.45
        box(ax, x, y, 2.1, 1.0, s, "#FFF2CC" if r == 0 else "#E2EFDA", 7.6)
        if c < 2: arr(ax, (x + 1.07, y), (x + 1.28, y), INK, 1.3)
    ax.text(6.35, 3.45, "Sol–gel process (wet chemical route to oxide nanoparticles)", ha="center", fontsize=9.5, fontweight="bold")
    ax.text(6.35, 0.45, "Sol = colloidal particles (1–100 nm) in a liquid;  gel = rigid, interconnected porous network.", ha="center", fontsize=8.3, color=GREY)
    fig.tight_layout(); return save(fig, path)


ALL = dict(principles=principles, scale=scale, surface=surface, synth=synth)
