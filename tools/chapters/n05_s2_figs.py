"""Diagrams for Notes – Std 10 Science 2, Ch 5 Towards Green Energy."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, FancyBboxPatch, Wedge
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"


def lab(ax, t, p, q, fs=8.5):
    ax.annotate(t, xy=p, xytext=q, fontsize=fs, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))


def emi(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6), gridspec_kw=dict(width_ratios=[1, 1.15]))
    ax = axs[0]; ax.set_xlim(-3, 3.4); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(a) Electromagnetic induction – rotating magnet, fixed coil", fontsize=9)
    ax.add_patch(Rectangle((-0.35, -1.2), 0.7, 1.2, fc=BLUE, ec=INK)); ax.add_patch(Rectangle((-0.35, 0), 0.7, 1.2, fc=RED, ec=INK))
    ax.text(0, 0.6, "N", ha="center", va="center", color="white", fontweight="bold"); ax.text(0, -0.6, "S", ha="center", va="center", color="white", fontweight="bold")
    ax.add_patch(matplotlib_arc := Wedge((0, 0), 1.55, 20, 70, width=0.02, fc=INK)); arr(ax, (1.1, 1.05), (0.55, 1.45), rad=0.2, lw=1.2)
    ax.text(1.2, 1.45, "rotating", fontsize=8)
    for k in range(5): ax.add_patch(Ellipse((2.0 + k * 0.12, 0), 0.35, 1.6, fc="none", ec=ORANGE, lw=1.6))
    ax.plot([2.0, 2.0, 3.0], [0.8, 2.1, 2.1], color=INK, lw=1); ax.plot([2.5, 2.5, 3.0], [-0.8, -2.1, -2.1], color=INK, lw=1)
    ax.add_patch(Circle((3.0, 0), 0.38, fc="white", ec=INK)); ax.text(3.0, 0, "V", ha="center", va="center", fontsize=10, fontweight="bold")
    ax.plot([3.0, 3.0], [2.1, 0.38], color=INK, lw=1); ax.plot([3.0, 3.0], [-2.1, -0.38], color=INK, lw=1)
    for a in np.linspace(-0.9, 0.9, 5): ax.plot([0.4, 1.8], [a * 0.9, a * 0.5], color=GREY, lw=0.6, ls="--")
    lab(ax, "coil (conductor)", (2.2, -0.75), (0.6, -2.4)); ax.text(3.45, 0.5, "induced\nemf", fontsize=7.5, ha="left")
    ax.text(-2.9, -2.4, "changing magnetic field → potential\ndifference across the conductor", fontsize=7.5)
    ax = axs[1]; ax.set_xlim(0, 12); ax.set_ylim(0, 4.6); ax.axis("off"); ax.set_title("(b) General flow chart of electricity generation (Fig. 5.4)", fontsize=9)
    for i, (t, c) in enumerate([("Energy source\nto run turbine", O), ("Turbine", B), ("Generator", G), ("Electrical\nenergy", Y)]):
        box(ax, 0.1 + i * 3.0, 1.7, 2.5, 1.3, t, c, 9)
        if i: arr(ax, (0.1 + i * 3.0 - 0.5, 2.35), (0.1 + i * 3.0, 2.35))
    ax.text(6.0, 0.7, "Turbine rotates the magnet of the generator → EMI → electricity", ha="center", fontsize=8.3)
    return save(fig, path)


def turbine(path):
    fig, ax = plt.subplots(figsize=(4.6, 3.6)); ax.set_xlim(-3.2, 3.6); ax.set_ylim(-2.8, 2.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, 0), 1.0, fc="#D9D9D9", ec=INK, lw=1.2)); ax.add_patch(Circle((0, 0), 0.25, fc=GREY, ec=INK))
    for k in range(16):
        a = 2 * math.pi * k / 16; c, s = math.cos(a), math.sin(a)
        p = [(1.0 * c, 1.0 * s), (2.0 * c - 0.25 * s, 2.0 * s + 0.25 * c), (2.05 * c + 0.05 * s, 2.05 * s - 0.05 * c), (1.0 * c + 0.18 * s, 1.0 * s - 0.18 * c)]
        ax.add_patch(Polygon(p, fc="#9DC3E6", ec=INK, lw=0.8))
    ax.add_patch(Polygon([(3.5, 2.1), (2.2, 1.55), (2.2, 1.15), (3.5, 1.45)], fc=GREY, ec=INK))
    for dy in (1.25, 1.4, 1.55): arr(ax, (2.15, dy), (1.45, dy - 0.35), c=RED, lw=1.1, ms=9)
    ax.text(3.0, 2.35, "nozzle", fontsize=8.5); ax.text(1.0, 2.35, "high-velocity steam", fontsize=8.5, color=RED, ha="center")
    lab(ax, "blade", (-1.6, 1.1), (-3.2, 2.2)); lab(ax, "wheel", (-0.7, -0.6), (-3.2, -2.0)); lab(ax, "shaft (to generator)", (0.15, -0.15), (0.6, -2.6))
    arr(ax, (-1.6, -2.0), (-2.2, -1.2), rad=-0.3, lw=1.3); ax.text(-2.1, -2.4, "rotation", fontsize=8)
    return save(fig, path)


def _plant(ax, source, fuel_txt, stack=True, rods=False, gas=False):
    """Generic schematic: source -> steam/gas -> turbine -> generator; condenser + cooling tower."""
    if source == "boiler":
        ax.add_patch(Rectangle((0.6, 0.8), 2.4, 3.4, fc="#F4B183", ec=INK, lw=1.2)); ax.text(1.8, 2.5, "Boiler", ha="center", fontsize=9, fontweight="bold")
        for x in (1.1, 1.8, 2.5): ax.add_patch(Polygon([(x - 0.25, 1.0), (x, 1.7), (x + 0.25, 1.0)], fc=ORANGE, ec="none"))
        ax.text(1.8, 0.45, fuel_txt, ha="center", fontsize=8)
        if stack:
            ax.add_patch(Polygon([(2.2, 4.2), (2.8, 4.2), (2.65, 7.2), (2.35, 7.2)], fc="#BFBFBF", ec=INK)); ax.text(2.0, 7.4, "Stack (chimney)\ncombustion gases", fontsize=7.5)
    else:
        ax.add_patch(Rectangle((0.3, 0.8), 2.3, 3.4, fc="#C5E0B4", ec=INK, lw=1.2)); ax.text(1.45, 3.8, "Nuclear\nreactor", ha="center", fontsize=8.5, fontweight="bold", va="top")
        for x in (0.8, 1.45, 2.1): ax.add_patch(Rectangle((x - 0.08, 1.1), 0.16, 2.0, fc=GREY, ec=INK, lw=0.6))
        ax.text(1.45, 0.45, "U-235 / Pu fuel; control rods", ha="center", fontsize=7.5)
        ax.add_patch(Rectangle((3.0, 1.4), 1.3, 2.4, fc="#F4B183", ec=INK)); ax.text(3.65, 2.6, "steam\ngene-\nrator", ha="center", va="center", fontsize=7.5)
        ax.plot([2.6, 3.0], [3.4, 3.4], color=RED, lw=2); ax.plot([2.6, 3.0], [1.8, 1.8], color=BLUE, lw=2)
    sx = 3.0 if source == "boiler" else 4.3
    ax.plot([sx, 6.2], [3.8, 3.8], color=RED, lw=2.2); ax.text((sx + 6.2) / 2, 4.0, "high-pressure steam", ha="center", fontsize=7.5, color=RED)
    ax.add_patch(Polygon([(6.2, 4.3), (7.8, 4.8), (7.8, 2.6), (6.2, 3.1)], fc="#9DC3E6", ec=INK, lw=1.2)); ax.text(7.0, 3.7, "Turbine", ha="center", fontsize=8.5, fontweight="bold")
    ax.plot([7.8, 8.4], [3.7, 3.7], color=INK, lw=3)
    ax.add_patch(Rectangle((8.4, 3.0), 1.6, 1.4, fc="#A9D18E", ec=INK, lw=1.2)); ax.text(9.2, 3.7, "Gene-\nrator", ha="center", va="center", fontsize=8.5, fontweight="bold")
    arr(ax, (10.0, 3.7), (10.9, 3.7), c=ORANGE); ax.text(10.95, 3.7, "to grid", fontsize=8, va="center")
    ax.plot([7.0, 7.0], [2.7, 1.9], color=RED, lw=2)
    ax.add_patch(Rectangle((6.2, 0.6), 1.7, 1.3, fc="#DDEBF7", ec=INK, lw=1.2)); ax.text(7.05, 1.25, "Condenser", ha="center", va="center", fontsize=8)
    ax.plot([6.2, 3.0 if source == "boiler" else 3.65], [1.0, 1.0], color=BLUE, lw=2)
    if source != "boiler": ax.plot([3.65, 3.65], [1.0, 1.4], color=BLUE, lw=2); ax.text(4.8, 0.7, "water (pump) back", fontsize=7.5, color=BLUE, ha="center")
    ax.add_patch(Polygon([(9.0, 0.3), (11.0, 0.3), (10.6, 1.6), (10.75, 3.0) if False else (10.7, 2.6), (9.3, 2.6), (9.4, 1.6)], fc="#EDEDED", ec=INK, lw=1.2))
    ax.text(10.0, 1.4, "Cooling\ntower", ha="center", va="center", fontsize=8)
    for k in range(3): ax.plot(9.7 + k * 0.3 + 0.1 * np.sin(np.linspace(0, 6, 20)), np.linspace(2.7, 3.0 + 0.2 * k, 20) - 0.2, color=GREY, lw=0.8)
    ax.plot([7.9, 9.3], [1.5, 1.5], color=ORANGE, lw=1.6); ax.plot([7.9, 9.3], [0.9, 0.9], color=BLUE, lw=1.6)
    ax.text(8.6, 1.6, "warm", fontsize=7, ha="center", color=ORANGE); ax.text(8.6, 0.6, "cooled", fontsize=7, ha="center", color=BLUE)


def thermal(path):
    fig, ax = plt.subplots(figsize=(7.4, 4.0)); ax.set_xlim(0, 12); ax.set_ylim(0, 8); ax.axis("off")
    _plant(ax, "boiler", "fuel (coal) + air")
    return save(fig, path)


def nuclear(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.4)); ax.set_xlim(0, 12); ax.set_ylim(0, 5.2); ax.axis("off")
    _plant(ax, "reactor", "")
    return save(fig, path)


def fission(path):
    fig, ax = plt.subplots(figsize=(8.2, 3.6)); ax.set_xlim(0, 16); ax.set_ylim(-0.4, 7); ax.set_aspect("equal"); ax.axis("off")
    def nuc(x, y, r, c, t, fs=7.5):
        ax.add_patch(Circle((x, y), r, fc=c, ec=INK, lw=1)); ax.text(x, y, t, ha="center", va="center", fontsize=fs, fontweight="bold")
    def n(x, y): ax.add_patch(Circle((x, y), 0.17, fc="#BFBFBF", ec=INK, lw=0.7))
    n(0.5, 3.3); arr(ax, (0.75, 3.3), (1.5, 3.3), lw=1.2, ms=10); ax.text(0.5, 2.8, "neutron", ha="center", fontsize=7.5)
    nuc(2.4, 3.3, 0.8, "#A9D18E", "U\n235"); arr(ax, (3.3, 3.3), (4.2, 3.3)); nuc(5.1, 3.3, 0.85, "#FFD966", "U\n236"); ax.text(5.1, 2.1, "unstable", ha="center", fontsize=7.5)
    for (x, y, t) in [(7.5, 5.0, "Ba"), (7.5, 1.6, "Kr")]: arr(ax, (5.9, 3.3 + (0.6 if y > 3 else -0.6)), (x - 0.6, y)); nuc(x, y, 0.6, "#F4B6C2", t)
    for k, yy in enumerate((2.6, 3.3, 4.0)):
        n(7.9, yy); arr(ax, (8.1, yy), (9.4, 1.0 + 2.3 * k), lw=1.0, ms=9)
        nuc(10.2, 1.0 + 2.3 * k, 0.55, "#A9D18E", "U\n235", 6.5)
        for d in (-0.5, 0, 0.5): arr(ax, (10.8, 1.0 + 2.3 * k), (12.3, 1.0 + 2.3 * k + d * 1.3), lw=0.8, ms=7)
    ax.text(13.6, 3.3, "more neutrons\n→ chain\nreaction\n(controlled in\na reactor)", fontsize=8, va="center", ha="center")
    ax.text(6.6, 6.5, "+ 200 MeV energy", fontsize=9, color=RED, fontweight="bold", ha="center")
    ax.text(5.1, -0.2, "$^{235}_{92}$U + $^{1}_{0}$n → $^{236}_{92}$U → $^{141}_{56}$Ba + $^{92}_{36}$Kr + 3 $^{1}_{0}$n + 200 MeV", ha="center", fontsize=9.5)
    return save(fig, path)


def gas(path):
    fig, ax = plt.subplots(figsize=(7.4, 2.4)); ax.set_xlim(0, 14); ax.set_ylim(0, 4.4); ax.axis("off")
    box(ax, 0.2, 1.5, 2.6, 1.3, "Compressor\n(pressurised air)", B, 8.5); box(ax, 3.6, 1.5, 2.6, 1.3, "Combustion\nchamber", O, 8.5)
    ax.add_patch(Polygon([(7.0, 2.9), (9.0, 3.4), (9.0, 1.0), (7.0, 1.5)], fc="#9DC3E6", ec=INK, lw=1.2)); ax.text(8.0, 2.2, "Gas\nturbine", ha="center", va="center", fontsize=8.5, fontweight="bold")
    box(ax, 9.8, 1.5, 2.0, 1.3, "Generator", G, 8.5); ax.text(13.2, 2.15, "Electrical\nenergy", ha="center", va="center", fontsize=8.5)
    arr(ax, (2.8, 2.15), (3.6, 2.15)); arr(ax, (6.2, 2.15), (7.0, 2.15)); arr(ax, (9.0, 2.15), (9.8, 2.15)); arr(ax, (11.8, 2.15), (12.5, 2.15))
    arr(ax, (4.9, 0.3), (4.9, 1.5), c=ORANGE); ax.text(4.9, 0.05, "natural gas", ha="center", fontsize=8, color=ORANGE)
    arr(ax, (8.0, 3.3), (8.0, 4.2), c=GREY); ax.text(8.3, 3.9, "hot gases out", fontsize=7.5, color=GREY)
    ax.text(5.6, 3.3, "hot, high-pressure gas", fontsize=7.5, color=RED)
    return save(fig, path)


def hydro(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.8)); ax.set_xlim(0, 14); ax.set_ylim(0, 7.4); ax.axis("off")
    ax.add_patch(Polygon([(0, 1.0), (4.6, 1.0), (4.6, 6.0), (0, 6.0)], fc="#BDD7EE", ec="none")); ax.plot([0, 4.6], [6.0, 6.0], color=BLUE, lw=1.4)
    ax.text(2.0, 3.6, "Reservoir\n(potential\nenergy)", ha="center", fontsize=9, color=BLUE)
    ax.add_patch(Polygon([(4.6, 1.0), (4.6, 6.8), (5.4, 6.8), (7.0, 1.0)], fc="#BFBFBF", ec=INK, lw=1.2)); ax.text(5.3, 6.95, "dam wall", fontsize=8)
    for y, t in [(5.6, "A"), (3.6, "B"), (1.5, "C")]: ax.text(4.3, y, t, fontsize=10, fontweight="bold", color=RED)
    ax.add_patch(Rectangle((4.45, 3.4), 0.3, 0.4, fc=INK)); ax.text(3.3, 4.3, "sluice gate", fontsize=7.5)
    ax.plot([4.75, 7.6, 8.6], [3.6, 1.6, 1.6], color=BLUE, lw=5); ax.text(6.4, 2.95, "penstock", fontsize=8, rotation=-35)
    ax.add_patch(Rectangle((8.2, 1.0), 3.6, 3.0, fc="#FFF2CC", ec=INK, lw=1.2)); ax.text(10.0, 3.7, "Power house", ha="center", fontsize=8.5)
    ax.add_patch(Circle((9.0, 1.6), 0.45, fc="#9DC3E6", ec=INK)); ax.text(9.0, 1.0 - 0.3, "turbine", ha="center", fontsize=7.5)
    ax.plot([9.0, 9.0], [2.05, 2.6], color=INK, lw=3); ax.add_patch(Rectangle((8.5, 2.6), 1.0, 0.8, fc="#A9D18E", ec=INK)); ax.text(9.0, 3.0, "gen.", ha="center", va="center", fontsize=7.5)
    ax.plot([9.45, 12.5], [1.6, 1.6], color=BLUE, lw=3); arr(ax, (12.0, 1.6), (13.6, 1.6), c=BLUE); ax.text(12.8, 1.9, "river", fontsize=8, color=BLUE)
    arr(ax, (9.5, 3.0), (12.6, 4.6), c=ORANGE); ax.text(12.0, 4.8, "to grid", fontsize=8, color=ORANGE)
    ax.plot([0, 14], [1.0, 1.0], color="#7F6000", lw=1.5)
    return save(fig, path)


def wind(path):
    fig, ax = plt.subplots(figsize=(4.4, 4.6)); ax.set_xlim(-3.2, 4.6); ax.set_ylim(-4.5, 3.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Polygon([(0.05, 0.5), (0.45, 0.5), (0.65, -4.3), (-0.15, -4.3)], fc="#EDEDED", ec=INK))
    ax.add_patch(FancyBboxPatch((0.0, 0.35), 2.6, 0.9, boxstyle="round,pad=0.02,rounding_size=0.3", fc="#D9D9D9", ec=INK, lw=1.2))
    ax.add_patch(Rectangle((0.9, 0.5), 0.6, 0.6, fc="#FFD966", ec=INK, lw=0.8)); ax.add_patch(Rectangle((1.7, 0.5), 0.7, 0.6, fc="#A9D18E", ec=INK, lw=0.8))
    ax.plot([-0.1, 0.9], [0.8, 0.8], color=INK, lw=2); ax.plot([1.5, 1.7], [0.8, 0.8], color=INK, lw=2)
    ax.add_patch(Circle((-0.15, 0.8), 0.25, fc=GREY, ec=INK))
    for a in (90, 210, 330):
        r = math.radians(a); c, s = math.cos(r), math.sin(r)
        ax.add_patch(Polygon([(-0.15 + 0.2 * -s, 0.8 + 0.2 * c), (-0.15 + 2.6 * c, 0.8 + 2.6 * s), (-0.15 + 0.2 * s, 0.8 - 0.2 * c)], fc="white", ec=INK, lw=1))
    for y in (2.2, 1.2, 0.2, -0.8): arr(ax, (-3.1, y), (-2.2, y), c=BLUE, lw=1.1, ms=9)
    ax.text(-3.1, 2.6, "wind", fontsize=8.5, color=BLUE)
    lab(ax, "Blades", (-1.2, -0.9), (-3.0, -2.2)); lab(ax, "Gear box (increases rpm)", (1.2, 1.1), (0.4, 2.6)); lab(ax, "Generator", (2.1, 1.1), (2.8, 2.0))
    lab(ax, "Shaft", (0.5, 0.8), (2.6, -0.4)); lab(ax, "Support tower", (0.4, -2.5), (1.6, -3.0))
    return save(fig, path)


def _cell(ax, x, y, w=0.9, h=0.5, t=""):
    ax.plot([x, x], [y - 0.35, y + 0.35], color=INK, lw=2.4); ax.plot([x + 0.18, x + 0.18], [y - 0.18, y + 0.18], color=INK, lw=4)
    if t: ax.text(x + 0.09, y + 0.5, t, ha="center", fontsize=7.5)


def solarcells(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 2.8))
    ax = axs[0]; ax.set_xlim(0, 8); ax.set_ylim(0, 4); ax.axis("off"); ax.set_title("(a) Series: V = V$_1$ + V$_2$,  I = I$_1$ = I$_2$", fontsize=9.5)
    _cell(ax, 2.5, 2.4, t="cell 1"); _cell(ax, 4.5, 2.4, t="cell 2")
    ax.plot([0.8, 2.5], [2.4, 2.4], color=INK); ax.plot([2.68, 4.5], [2.4, 2.4], color=INK); ax.plot([4.68, 7.0], [2.4, 2.4], color=INK)
    ax.plot([0.8, 0.8, 7.0, 7.0], [2.4, 0.8, 0.8, 2.4], color=INK); ax.add_patch(Circle((3.9, 0.8), 0.32, fc="#FFF2CC", ec=INK)); ax.text(3.9, 0.8, "load", ha="center", va="center", fontsize=6.5)
    ax.text(3.9, 3.5, "2 × 0.5 V = 1.0 V;  current 30 mA (1 cm$^2$ cells)", ha="center", fontsize=8)
    ax = axs[1]; ax.set_xlim(0, 8); ax.set_ylim(0, 4); ax.axis("off"); ax.set_title("(b) Parallel: I = I$_1$ + I$_2$,  V = V$_1$ = V$_2$", fontsize=9.5)
    for y, t in [(3.0, "cell 1"), (1.9, "cell 2")]:
        _cell(ax, 3.6, y, t=t); ax.plot([1.5, 3.6], [y, y], color=INK); ax.plot([3.78, 5.9], [y, y], color=INK)
    ax.plot([1.5, 1.5], [1.9, 3.0], color=INK); ax.plot([5.9, 5.9], [1.9, 3.0], color=INK)
    ax.plot([1.5, 1.5, 5.9, 5.9], [1.9, 0.7, 0.7, 1.9], color=INK); ax.add_patch(Circle((3.7, 0.7), 0.32, fc="#FFF2CC", ec=INK)); ax.text(3.7, 0.7, "load", ha="center", va="center", fontsize=6.5)
    ax.text(6.1, 2.4, "0.5 V;\n2 × 30 mA\n= 60 mA", fontsize=8, va="center")
    return save(fig, path)


def array72(path):
    """Exercise Q14 b: panels of 18 V, 3 A -> 72 V, 9 A : 4 in series per string, 3 strings in parallel."""
    fig, ax = plt.subplots(figsize=(7.6, 3.8)); ax.set_xlim(-0.6, 13.4); ax.set_ylim(-1.2, 7.0); ax.axis("off")
    ys = [5.2, 3.2, 1.2]; xs = [2.0, 4.4, 6.8, 9.2]
    for y in ys:
        ax.plot([0.6, 2.0], [y, y], color=INK)
        for i, x in enumerate(xs):
            _cell(ax, x, y, t="18 V, 3 A" if y == ys[0] else "")
            ax.plot([x + 0.18, (xs[i + 1] if i < 3 else 10.8)], [y, y], color=INK)
        ax.text(11.0, y, "string: 72 V, 3 A", fontsize=8, va="center")
    ax.plot([0.6, 0.6], [ys[-1], ys[0]], color=INK, lw=1.6); ax.plot([10.8, 10.8], [ys[-1], ys[0]], color=INK, lw=1.6)
    ax.plot([0.6, 0.6, 10.8, 10.8], [ys[-1], 0.0, 0.0, ys[-1]], color=INK, lw=1.6)
    ax.add_patch(Circle((5.7, 0.0), 0.4, fc="#FFF2CC", ec=INK)); ax.text(5.7, 0.0, "load", ha="center", va="center", fontsize=7)
    ax.text(5.7, 6.5, "4 panels in series per string (4 × 18 V = 72 V);  3 strings in parallel (3 × 3 A = 9 A)", ha="center", fontsize=8.5, fontweight="bold")
    ax.text(5.7, -0.95, "Total: 12 panels → 72 V, 9 A (648 W)", ha="center", fontsize=8.5, color=RED)
    ax.text(-0.5, 3.2, "–", fontsize=14, va="center"); ax.text(11.0, 0.3, "+", fontsize=12)
    return save(fig, path)


def pvstation(path):
    fig, ax = plt.subplots(figsize=(9.0, 2.6)); ax.set_xlim(0, 18); ax.set_ylim(0, 4.6); ax.axis("off")
    seq = [("Solar cell\n(0.5 V)", Y), ("Module / panel\n(cells in series)", Y), ("String\n(panels in series)", Y), ("Array\n(strings in parallel)", Y),
           ("Inverter\nDC → AC", B), ("Transformer", B), ("Power grid", G)]
    for i, (t, c) in enumerate(seq):
        box(ax, 0.1 + i * 2.55, 1.8, 2.25, 1.3, t, c, 7.8)
        if i: arr(ax, (0.1 + i * 2.55 - 0.3, 2.45), (0.1 + i * 2.55, 2.45), ms=10)
    ax.text(5.1, 0.9, "DC power (only in daytime; store in battery)", ha="center", fontsize=8, color=ORANGE)
    ax.text(14.0, 0.9, "AC power for homes and industry", ha="center", fontsize=8, color=BLUE)
    ax.text(9.0, 4.0, "Sunlight → (photovoltaic effect) → DC electricity – no generator, no EMI, no fuel", ha="center", fontsize=8.5, fontweight="bold")
    return save(fig, path)


def solarthermal(path):
    fig, ax = plt.subplots(figsize=(7.6, 3.6)); ax.set_xlim(0, 14); ax.set_ylim(0, 7); ax.axis("off")
    ax.add_patch(Rectangle((2.6, 3.2), 0.5, 3.0, fc="#BFBFBF", ec=INK)); ax.add_patch(Rectangle((2.3, 5.8), 1.1, 0.8, fc="#C00000", ec=INK)); ax.text(2.85, 6.8, "absorber\n(receiver)", ha="center", fontsize=7.5)
    for k, x in enumerate((0.3, 1.1, 4.4, 5.2)):
        ax.add_patch(Polygon([(x - 0.3, 1.6), (x + 0.3, 2.0), (x + 0.32, 1.9), (x - 0.28, 1.5)], fc="#9DC3E6", ec=INK)); ax.plot([x, x], [1.0, 1.65], color=INK)
        ax.plot([x, 2.85], [1.85, 6.1], color="#FFC000", lw=0.9)
        ax.plot([x + 0.6, x], [6.8, 1.85], color="#FFC000", lw=0.9, ls="--")
    ax.text(0.2, 0.55, "reflectors (heliostats) concentrate sunlight", fontsize=7.5)
    ax.plot([3.4, 6.8], [6.2, 6.2], color=RED, lw=2.2); ax.text(5.0, 6.35, "hot fluid / steam", fontsize=7.5, color=RED, ha="center")
    ax.add_patch(Polygon([(6.8, 6.6), (8.2, 7.0), (8.2, 4.9), (6.8, 5.3)], fc="#9DC3E6", ec=INK)); ax.text(7.5, 5.95, "Turbine", ha="center", fontsize=8)
    ax.plot([8.2, 8.7], [5.95, 5.95], color=INK, lw=3); ax.add_patch(Rectangle((8.7, 5.3), 1.5, 1.3, fc="#A9D18E", ec=INK)); ax.text(9.45, 5.95, "Gene-\nrator", ha="center", va="center", fontsize=8)
    arr(ax, (10.2, 5.95), (11.6, 5.95), c=ORANGE); ax.text(11.7, 5.95, "power grid", fontsize=8, va="center")
    ax.plot([7.5, 7.5], [5.0, 3.6], color=RED, lw=1.8); ax.add_patch(Rectangle((6.7, 2.4), 1.6, 1.2, fc="#DDEBF7", ec=INK)); ax.text(7.5, 3.0, "Condenser", ha="center", va="center", fontsize=7.5)
    ax.plot([6.7, 3.1], [2.8, 2.8], color=BLUE, lw=1.8); ax.plot([3.1, 3.1], [2.8, 3.2], color=BLUE, lw=1.8); ax.text(4.9, 2.45, "water (pump)", fontsize=7.5, color=BLUE, ha="center")
    ax.add_patch(Polygon([(9.6, 1.2), (11.2, 1.2), (10.9, 2.3), (11.0, 3.2), (9.8, 3.2), (9.9, 2.3)], fc="#EDEDED", ec=INK)); ax.text(10.4, 2.2, "cooling\ntower", ha="center", va="center", fontsize=7.5)
    ax.plot([8.3, 9.85], [3.2, 2.9], color=ORANGE); ax.plot([8.3, 9.75], [2.6, 1.8], color=BLUE)
    return save(fig, path)


def share(path):
    fig, ax = plt.subplots(figsize=(6.8, 3.0))
    src = ["Coal", "Natural gas", "Hydro", "Nuclear", "Petroleum", "Renewable"]; W = [41, 22, 16, 11, 4, 6]; I = [60, 8, 14, 2, 0.3, 15.7]
    x = np.arange(len(src)); ax.bar(x - 0.2, W, 0.4, color="#9DC3E6", ec=INK, lw=0.6, label="World (%)"); ax.bar(x + 0.2, I, 0.4, color="#F4B183", ec=INK, lw=0.6, label="India (%)")
    for i in range(len(src)): ax.text(x[i] - 0.2, W[i] + 1, f"{W[i]}", ha="center", fontsize=7); ax.text(x[i] + 0.2, I[i] + 1, f"{I[i]:g}", ha="center", fontsize=7)
    ax.set_xticks(x); ax.set_xticklabels(src, fontsize=8); ax.set_ylabel("% of electricity", fontsize=8.5); ax.legend(fontsize=8, frameon=False); ax.set_ylim(0, 68)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.tick_params(labelsize=8)
    return save(fig, path)


ALL = dict(emi=emi, turbine=turbine, thermal=thermal, nuclear=nuclear, fission=fission, gas=gas, hydro=hydro, wind=wind,
           solarcells=solarcells, array72=array72, pvstation=pvstation, solarthermal=solarthermal, share=share)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
