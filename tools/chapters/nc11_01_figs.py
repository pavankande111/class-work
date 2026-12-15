"""Diagrams for Notes – Chemistry XI, Ch 1 Some Basic Concepts of Chemistry."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Polygon, Ellipse, Circle, FancyBboxPatch
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def matter(path):
    fig, ax = new(10, 4.6)
    box(ax, 4.1, 3.9, 1.8, 0.55, "Matter", P, 11)
    box(ax, 1.3, 2.75, 2.6, 0.55, "Pure substances", B, 10); box(ax, 6.1, 2.75, 2.6, 0.55, "Mixtures", O, 10)
    arr(ax, (5.0, 3.9), (2.6, 3.3)); arr(ax, (5.0, 3.9), (7.4, 3.3))
    box(ax, 0.3, 1.6, 1.9, 0.55, "Elements", B, 9.5); box(ax, 2.9, 1.6, 1.9, 0.55, "Compounds", B, 9.5)
    arr(ax, (2.6, 2.75), (1.25, 2.15)); arr(ax, (2.6, 2.75), (3.85, 2.15))
    box(ax, 5.4, 1.6, 2.0, 0.55, "Homogeneous", O, 9.5); box(ax, 7.8, 1.6, 2.1, 0.55, "Heterogeneous", O, 9.5)
    arr(ax, (7.4, 2.75), (6.4, 2.15)); arr(ax, (7.4, 2.75), (8.85, 2.15))
    for i, t in enumerate(["Metals", "Non-metals", "Metalloids"]):
        x = -0.35 + i * 1.12; box(ax, x, 0.55, 1.05, 0.45, t, "white", 8, ec=GREY); arr(ax, (1.25, 1.6), (x + 0.52, 1.0), lw=1, ms=9)
    notes = [(0.0, 0.05, "Cu, Fe, Hg | I₂, N₂, C | Si, Ge, As"), (2.9, 0.75, "H₂O, NaCl, CO₂\nfixed ratio; broken\nchemically"),
             (5.4, 0.75, "uniform: solutions,\nair, sea water"), (7.8, 0.75, "non-uniform: sand +\nwater, concrete")]
    for x, y, t in notes: ax.text(x + (0.95 if x > 1 else 1.6), y + 0.2, t, ha="center", va="center", fontsize=7.6, color=GREY)
    ax.text(5.0, -0.25, "pure: definite composition & properties • mixture: no fixed composition, separated by physical methods", ha="center", fontsize=8.3, style="italic")
    ax.set_xlim(-0.45, 10.0); ax.set_ylim(-0.45, 4.55); return save(fig, path)


def litre(path):
    fig, ax = new(8, 3.6)
    # big cube 10 cm (oblique)
    def cube(x0, y0, s, d, fc, lab):
        f = [(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)]
        t = [(x0, y0 + s), (x0 + s, y0 + s), (x0 + s + d, y0 + s + d), (x0 + d, y0 + s + d)]
        r = [(x0 + s, y0), (x0 + s + d, y0 + d), (x0 + s + d, y0 + s + d), (x0 + s, y0 + s)]
        for pts, a in ((f, 1.0), (t, 0.7), (r, 0.5)): ax.add_patch(Polygon(pts, fc=fc, ec=INK, lw=1.2, alpha=a))
        ax.text(x0 + s / 2, y0 + s / 2, lab, ha="center", va="center", fontsize=9, fontweight="bold")
    cube(0.3, 0.3, 2.6, 0.9, B, "1 L = 1 dm³\n= 1000 cm³\n= 1000 mL")
    ax.annotate("", (0.3, 0.05), (2.9, 0.05), arrowprops=dict(arrowstyle="<->", lw=1)); ax.text(1.6, -0.2, "10 cm = 1 dm", ha="center", fontsize=8.5)
    cube(4.6, 0.3, 0.55, 0.2, Y, ""); ax.text(5.5, 0.55, "1 cm³ = 1 mL", fontsize=9, va="center")
    ax.text(5.4, 2.6, "1 m³ = 1000 dm³ = 10⁶ cm³\n(SI unit of volume = m³)", fontsize=9.5, ha="left", color=RED)
    ax.set_xlim(0, 8); ax.set_ylim(-0.4, 3.9); return save(fig, path)


def glassware(path):
    fig, ax = new(9, 4.4)
    # graduated cylinder
    ax.add_patch(Rectangle((0.5, 0.4), 0.7, 3.2, fc="#EAF2FB", ec=INK, lw=1.3)); ax.add_patch(Rectangle((0.5, 0.4), 0.7, 1.9, fc="#9DC3E6", ec="none"))
    ax.add_patch(Polygon([(0.2, 0.4), (1.5, 0.4), (1.5, 0.25), (0.2, 0.25)], fc="#ddd", ec=INK))
    for i in range(11): ax.plot([0.5, 0.5 + (0.3 if i % 5 == 0 else 0.15)], [0.6 + i * 0.28] * 2, color=INK, lw=0.7)
    ax.text(0.85, -0.15, "Graduated\ncylinder", ha="center", va="top", fontsize=8.5)
    # pipette
    ax.plot([2.6, 2.6], [0.4, 1.4], color=INK, lw=1.2); ax.plot([2.7, 2.7], [0.4, 1.4], color=INK, lw=1.2)
    ax.add_patch(Ellipse((2.65, 1.9), 0.5, 1.0, fc="#EAF2FB", ec=INK, lw=1.3))
    ax.plot([2.6, 2.6], [2.4, 3.8], color=INK, lw=1.2); ax.plot([2.7, 2.7], [2.4, 3.8], color=INK, lw=1.2); ax.plot([2.5, 2.8], [3.3, 3.3], color=RED, lw=1.4)
    ax.text(2.95, 3.3, "mark", fontsize=7.5, color=RED, va="center"); ax.text(2.65, -0.15, "Pipette\n(fixed volume)", ha="center", va="top", fontsize=8.5)
    # burette
    ax.add_patch(Rectangle((4.4, 1.0), 0.35, 2.8, fc="#EAF2FB", ec=INK, lw=1.3)); ax.add_patch(Rectangle((4.4, 1.0), 0.35, 2.0, fc="#9DC3E6", ec="none"))
    for i in range(10): ax.plot([4.4, 4.55], [3.6 - i * 0.26] * 2, color=INK, lw=0.7)
    ax.add_patch(Rectangle((4.33, 0.75), 0.5, 0.18, fc="#555", ec=INK)); ax.text(4.95, 0.84, "stopcock", fontsize=7.5, va="center")
    ax.plot([4.575, 4.575], [0.75, 0.35], color=INK, lw=1.5); ax.text(4.575, -0.15, "Burette\n(variable volume)", ha="center", va="top", fontsize=8.5)
    # volumetric flask
    ax.add_patch(Ellipse((7.2, 1.2), 1.8, 1.5, fc="#9DC3E6", ec=INK, lw=1.3)); ax.add_patch(Rectangle((7.05, 1.9), 0.3, 1.8, fc="#EAF2FB", ec=INK, lw=1.3))
    ax.add_patch(Rectangle((7.07, 1.9), 0.26, 0.9, fc="#9DC3E6", ec="none")); ax.plot([6.95, 7.45], [2.8, 2.8], color=RED, lw=1.4)
    ax.text(7.55, 2.8, "calibration\nmark (250 mL)", fontsize=7.5, color=RED, va="center"); ax.text(7.2, -0.15, "Volumetric flask\n(prepares solution)", ha="center", va="top", fontsize=8.5)
    ax.set_xlim(0, 9); ax.set_ylim(-0.8, 4.0); return save(fig, path)


def thermo(path):
    fig, ax = new(8, 4.6)
    scales = [("Kelvin (K)", 0.8, 273.15, 373.15, 0), ("Celsius (°C)", 3.4, 0, 100, -273.15), ("Fahrenheit (°F)", 6.0, 32, 212, -459.67)]
    for name, x, fp, bp, az in scales:
        ax.add_patch(FancyBboxPatch((x - 0.15, 0.3), 0.3, 3.4, boxstyle="round,pad=0.02,rounding_size=0.15", fc="white", ec=INK, lw=1.3))
        ax.add_patch(Circle((x, 0.25), 0.28, fc=RED, ec=INK, lw=1.2)); ax.add_patch(Rectangle((x - 0.07, 0.3), 0.14, 2.6, fc=RED, ec="none"))
        for y, v in ((3.3, bp), (2.0, fp), (0.7, az)):
            ax.plot([x + 0.15, x + 0.45], [y, y], color=INK, lw=1); ax.text(x + 0.5, y, f"{v:g}", fontsize=9, va="center")
        ax.text(x, 3.95, name, ha="center", fontsize=9.5, fontweight="bold")
    for y, t in ((3.3, "boiling point of water"), (2.0, "freezing point of water"), (0.7, "absolute zero")):
        ax.plot([0.3, 7.6], [y, y], color=GREY, lw=0.6, ls=":"); ax.text(7.65, y, t, fontsize=8, va="center", color=GREY)
    ax.text(3.9, -0.45, "°F = (9/5)°C + 32        K = °C + 273.15", ha="center", fontsize=10.5, color=BLUE, fontweight="bold")
    ax.set_xlim(0, 9.6); ax.set_ylim(-0.7, 4.2); return save(fig, path)


def gaylussac(path):
    fig, ax = new(9, 3.3)
    def jar(x, n, lab, c, mol):
        for i in range(n):
            ax.add_patch(Rectangle((x + i * 0.95, 0.8), 0.85, 1.3, fc=c, ec=INK, lw=1.2))
            for dx, dy in ((0.25, 0.4), (0.6, 0.85)):
                cx, cy = x + i * 0.95 + dx, 0.8 + dy
                if mol == "H2": ax.add_patch(Circle((cx - 0.06, cy), 0.07, fc="white", ec=INK)); ax.add_patch(Circle((cx + 0.06, cy), 0.07, fc="white", ec=INK))
                elif mol == "O2": ax.add_patch(Circle((cx - 0.08, cy), 0.09, fc=RED, ec=INK)); ax.add_patch(Circle((cx + 0.08, cy), 0.09, fc=RED, ec=INK))
                else:
                    ax.add_patch(Circle((cx, cy), 0.1, fc=RED, ec=INK)); ax.add_patch(Circle((cx - 0.13, cy + 0.08), 0.06, fc="white", ec=INK)); ax.add_patch(Circle((cx + 0.13, cy + 0.08), 0.06, fc="white", ec=INK))
        ax.text(x + n * 0.95 / 2 - 0.05, 0.45, lab, ha="center", fontsize=8.8)
    jar(0.0, 2, "2 vol hydrogen\n(2n molecules)", "#F2F2F2", "H2"); ax.text(2.15, 1.45, "+", fontsize=18, ha="center", va="center")
    jar(2.5, 1, "1 vol oxygen\n(n molecules)", "#FBE5D6", "O2"); arr(ax, (3.55, 1.45), (4.45, 1.45), lw=2)
    jar(4.6, 2, "2 vol water vapour\n(2n molecules)", "#DDEBF7", "W")
    ax.text(7.2, 1.7, "2 : 1 : 2\n(simple ratio by volume\nat same T and P)", fontsize=9.5, color=RED, va="center")
    ax.text(3.4, 2.5, "2H₂(g) + O₂(g) → 2H₂O(g)", ha="center", fontsize=11, fontweight="bold")
    ax.set_xlim(-0.1, 9.3); ax.set_ylim(0.0, 2.8); return save(fig, path)


def molemap(path):
    fig, ax = new(10, 4.4)
    box(ax, 0.0, 2.4, 2.6, 0.8, "Mass\n(g)", B, 10.5)
    ax.add_patch(Circle((5.0, 2.8), 0.8, fc=Y, ec=ORANGE, lw=2)); ax.text(5.0, 2.8, "MOLES\n(n)", ha="center", va="center", fontsize=12, fontweight="bold")
    box(ax, 7.4, 2.4, 2.6, 0.8, "Number of\nparticles", G, 10.5)
    box(ax, 3.7, 0.0, 2.6, 0.8, "Volume of gas\nat STP (dm³)", O, 10.5)
    def pair(p, q, top, bot, vertical=False):
        if vertical:
            arr(ax, (p[0] - 0.18, p[1]), (q[0] - 0.18, q[1]), c=GREEN, lw=1.8); arr(ax, (q[0] + 0.18, q[1]), (p[0] + 0.18, p[1]), c=RED, lw=1.8)
            ax.text(p[0] - 0.3, (p[1] + q[1]) / 2, top, ha="right", va="center", fontsize=9.5, color=GREEN, fontweight="bold")
            ax.text(p[0] + 0.3, (p[1] + q[1]) / 2, bot, ha="left", va="center", fontsize=9.5, color=RED, fontweight="bold")
        else:
            arr(ax, (p[0], p[1] + 0.15), (q[0], q[1] + 0.15), c=GREEN, lw=1.8); arr(ax, (q[0], q[1] - 0.15), (p[0], p[1] - 0.15), c=RED, lw=1.8)
            ax.text((p[0] + q[0]) / 2, p[1] + 0.4, top, ha="center", fontsize=9.5, color=GREEN, fontweight="bold")
            ax.text((p[0] + q[0]) / 2, p[1] - 0.6, bot, ha="center", fontsize=9.5, color=RED, fontweight="bold")
    pair((2.7, 2.8), (4.15, 2.8), "÷ molar mass", "× molar mass")
    pair((5.85, 2.8), (7.3, 2.8), "× 6.022×10²³", "÷ 6.022×10²³")
    pair((5.0, 1.95), (5.0, 0.9), "× 22.4", "÷ 22.4", vertical=True)
    ax.text(5.0, 3.95, "green arrows: going right / down     red arrows: coming back", ha="center", fontsize=8.5, style="italic")
    ax.text(8.7, 1.2, "atoms = molecules\n× atomicity\n(e.g. 1 mol O₂ has\n2 mol O atoms)", ha="center", fontsize=8.8, bbox=dict(fc=P, ec=GREY))
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(-0.15, 4.2); return save(fig, path)


def isotopes(path):
    fig, ax = plt.subplots(figsize=(7, 3.0))
    names = ["²⁰Ne\n19.9924 u", "²¹Ne\n20.9940 u", "²²Ne\n21.9914 u"]; ab = [90.92, 0.26, 8.82]
    bars = ax.bar(names, ab, color=["#2F75B5", "#C55A11", "#548235"], width=0.55)
    for b_, v in zip(bars, ab): ax.text(b_.get_x() + b_.get_width() / 2, v + 2, f"{v}%", ha="center", fontsize=9, fontweight="bold")
    ax.set_ylabel("abundance (%)", fontsize=9); ax.set_ylim(0, 105); ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=8.5)
    ax.text(2.45, 70, "average atomic mass\n= Σ (mass × %) / 100\n= 20.17 u\n(close to 20 because ²⁰Ne\nis most abundant)", fontsize=9, ha="right", color=RED,
            bbox=dict(fc="#FFF2CC", ec="none"))
    return save(fig, path)


ALL = dict(matter=matter, litre=litre, glassware=glassware, thermo=thermo, gaylussac=gaylussac, isotopes=isotopes, molemap=molemap)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
