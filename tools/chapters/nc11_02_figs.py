"""Diagrams for Notes – Chemistry XI, Ch 2 Introduction to Analytical Chemistry."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def analysis(path):
    fig, ax = new(10, 4.4)
    box(ax, 3.4, 3.7, 3.2, 0.55, "Chemical analysis", P, 11)
    box(ax, 0.6, 2.55, 3.4, 0.6, "Qualitative – WHAT is present?", B, 9.5)
    box(ax, 6.0, 2.55, 3.4, 0.6, "Quantitative – HOW MUCH?", O, 9.5)
    arr(ax, (5.0, 3.7), (2.3, 3.15)); arr(ax, (5.0, 3.7), (7.7, 3.15))
    box(ax, -0.2, 1.35, 2.1, 0.65, "Dry method\n(solid, preliminary)", "white", 8.5, ec=BLUE)
    box(ax, 2.2, 1.35, 2.1, 0.65, "Wet method\n(sample dissolved)", "white", 8.5, ec=BLUE)
    arr(ax, (2.3, 2.55), (0.85, 2.0)); arr(ax, (2.3, 2.55), (3.25, 2.0))
    box(ax, 5.3, 1.35, 2.2, 0.65, "Gravimetric\n(decomposition, mass)", "white", 8.5, ec=ORANGE)
    box(ax, 7.8, 1.35, 2.2, 0.65, "Volumetric / titrimetric\n(volume, burette)", "white", 8.5, ec=ORANGE)
    arr(ax, (7.7, 2.55), (6.4, 2.0)); arr(ax, (7.7, 2.55), (8.9, 2.0))
    ax.text(2.05, 0.75, "organic: detect C, H, O, N, S, X, P; functional group, m.p./b.p.\ninorganic: cations & anions (basic & acidic radicals)",
            ha="center", fontsize=7.8, color=GREY, va="center")
    ax.text(7.65, 0.75, "organic: % of each element, concentration\ninorganic: gravimetric & titrimetric",
            ha="center", fontsize=7.8, color=GREY, va="center")
    ax.text(5.0, 0.1, "Classical (wet chemical) methods + modern instrumental methods  •  semi-micro scale: a few grams of sample",
            ha="center", fontsize=8.3, style="italic")
    ax.set_xlim(-0.4, 10.2); ax.set_ylim(-0.15, 4.4); return save(fig, path)


def burette(path):
    """Three possible true levels that are all read as 10.2 mL (least count 0.1 mL)."""
    fig, ax = new(8, 4.2)
    levels = [10.13, 10.2, 10.27]
    for i, lv in enumerate(levels):
        x0 = 0.6 + i * 2.6
        top, sc = 3.7, 2.4   # y of 10.0 mark, cm per mL
        ax.add_patch(Rectangle((x0, 0.3), 0.7, 3.6, fc="white", ec=INK, lw=1.3))
        yl = top - (lv - 10.0) * sc
        ax.add_patch(Rectangle((x0, 0.3), 0.7, yl - 0.3, fc="#BDD7EE", ec="none"))
        ax.plot([x0, x0 + 0.7], [yl, yl], color=BLUE, lw=1.5)
        for k in range(0, 15):
            v = 10.0 + k * 0.1; y = top - k * 0.1 * sc
            if y < 0.35: break
            L = 0.3 if k % 5 == 0 else 0.18
            ax.plot([x0 + 0.7 - L, x0 + 0.7], [y, y], color=INK, lw=0.9)
            ax.text(x0 + 0.78, y, f"{v:.1f}", fontsize=7.5, va="center")
        ax.annotate("", xy=(x0, yl), xytext=(x0 - 0.45, yl), arrowprops=dict(arrowstyle="->", color=RED))
        ax.text(x0 + 0.35, -0.05, f"true ≈ {lv:.2f} mL", ha="center", fontsize=8.5, color=RED)
    ax.text(4.0, -0.5, "All three are recorded as 10.2 mL → written 10.2 ± 0.1 mL (least count 0.1 mL)", ha="center", fontsize=9, style="italic")
    ax.set_xlim(-0.1, 8.4); ax.set_ylim(-0.75, 4.1); return save(fig, path)


def target(path):
    fig, axs = plt.subplots(1, 4, figsize=(10, 3.0))
    rng = np.random.default_rng(3)
    cases = [("High accuracy\nHigh precision", (0, 0), 0.12), ("Low accuracy\nHigh precision", (0.55, 0.45), 0.12),
             ("High accuracy (mean)\nLow precision", (0, 0), 0.55), ("Low accuracy\nLow precision", (0.4, -0.35), 0.5)]
    for ax, (t, c, s) in zip(axs, cases):
        ax.set_aspect("equal"); ax.axis("off")
        for r, fc in zip([1.0, 0.7, 0.4, 0.15], ["white", B, "white", RED]):
            ax.add_patch(Circle((0, 0), r, fc=fc, ec=INK, lw=1))
        if s > 0.3:
            ang = np.linspace(0, 2 * np.pi, 7)[:-1] + 0.4; pts = np.c_[c[0] + s * np.cos(ang), c[1] + s * np.sin(ang)]
        else:
            pts = np.array(c) + rng.normal(0, s / 2, (6, 2))
        ax.plot(pts[:, 0], pts[:, 1], "x", color=INK, ms=8, mew=2)
        ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.15, 1.1); ax.set_title(t, fontsize=9)
    fig.text(0.5, 0.01, "centre = true value  •  accuracy: closeness to true value  •  precision: closeness of readings to each other",
             ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def sigfig(path):
    fig, ax = new(10, 4.0)
    rows = [("1. Non-zero digits", "always significant", "127.34 g → 5"),
            ("2. Zeros between non-zeros", "significant", "120.007 m → 6"),
            ("3. Leading zeros (left)", "NOT significant – only fix decimal", "0.025 → 2; 0.005 → 1"),
            ("4. Trailing zeros after decimal", "significant", "0.400 g → 3"),
            ("   Trailing zeros, no decimal", "NOT significant", "400 g → 1"),
            ("5. Scientific notation", "all digits of N significant", "4.00 × 10² g → 3")]
    for i, (a, b, c) in enumerate(rows):
        y = 3.4 - i * 0.62
        box(ax, 0.0, y, 3.4, 0.5, a, B, 9, bold=False)
        box(ax, 3.6, y, 3.2, 0.5, b, G if "NOT" not in b else P, 9, bold=False)
        box(ax, 7.0, y, 2.9, 0.5, c, "white", 9, bold=False, ec=GREY)
    for x, t in [(1.7, "Rule"), (5.2, "Decision"), (8.45, "Example")]:
        ax.text(x, 4.05, t, ha="center", fontsize=10, weight="bold")
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(0.2, 4.3); return save(fig, path)


def empirical(path):
    fig, ax = new(10, 3.4)
    steps = ["% composition\n(sum = 100?\nelse rest = O)", "Take 100 g\n→ % = grams", "÷ atomic mass\n= moles", "÷ smallest\n= simple ratio",
             "whole numbers\n→ empirical\nformula", "r = M ÷ EF mass\nMF = r × EF"]
    cols = [P, B, B, G, G, O]
    for i, (s, c) in enumerate(zip(steps, cols)):
        x = i * 1.68; box(ax, x, 1.2, 1.45, 1.1, s, c, 8.6, bold=False)
        if i: arr(ax, (x - 0.23, 1.75), (x, 1.75), lw=1.4, ms=11)
    ax.text(5.0, 0.55, "Example (Problem 2.9): H 4.07, C 24.27, Cl 71.65 % → 4.04 : 2.02 : 2.02 = 2 : 1 : 1 → CH₂Cl (49.48) ; M = 98.96 → r = 2 → C₂H₄Cl₂",
            ha="center", fontsize=8.6, style="italic")
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(0.3, 2.5); return save(fig, path)


def limiting(path):
    fig, ax = new(10, 3.4)
    def mol(x, y, kind):
        if kind == "NO":
            ax.add_patch(Circle((x - 0.11, y), 0.13, fc="#4472C4", ec=INK, lw=0.6)); ax.add_patch(Circle((x + 0.11, y), 0.13, fc=RED, ec=INK, lw=0.6))
        elif kind == "O2":
            ax.add_patch(Circle((x - 0.11, y), 0.13, fc=RED, ec=INK, lw=0.6)); ax.add_patch(Circle((x + 0.11, y), 0.13, fc=RED, ec=INK, lw=0.6))
        else:
            ax.add_patch(Circle((x, y), 0.13, fc="#4472C4", ec=INK, lw=0.6))
            ax.add_patch(Circle((x - 0.2, y + 0.14), 0.12, fc=RED, ec=INK, lw=0.6)); ax.add_patch(Circle((x + 0.2, y + 0.14), 0.12, fc=RED, ec=INK, lw=0.6))
    ax.add_patch(Rectangle((0, 0.4), 4.0, 2.2, fc="white", ec=GREY))
    for i in range(8): mol(0.45 + (i % 4) * 0.55, 2.15 - (i // 4) * 0.5, "NO")
    for i in range(7): mol(0.45 + (i % 4) * 0.55, 1.15 - (i // 4) * 0.5, "O2")
    ax.text(3.3, 1.9, "8 NO", fontsize=9); ax.text(3.3, 0.95, "7 O₂", fontsize=9)
    arr(ax, (4.2, 1.5), (5.4, 1.5), lw=2); ax.text(4.8, 1.75, "2NO + O₂ → 2NO₂", ha="center", fontsize=8.5)
    ax.add_patch(Rectangle((5.6, 0.4), 4.3, 2.2, fc="white", ec=GREY))
    for i in range(8): mol(6.0 + (i % 4) * 0.68, 2.05 - (i // 4) * 0.6, "NO2")
    for i in range(3): mol(6.1 + i * 0.6, 0.75, "O2")
    ax.text(8.6, 1.85, "8 NO₂\nformed", fontsize=9); ax.text(8.0, 0.68, "3 O₂ left\n(excess)", fontsize=9)
    ax.text(5.0, 0.05, "NO is used up first → NO is the LIMITING reagent; O₂ is in excess", ha="center", fontsize=9, style="italic", color=RED)
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(-0.1, 2.75); return save(fig, path)


def conc(path):
    fig, ax = new(10, 3.6)
    items = [("Mass percent", "mass of solute\nmass of solution", "× 100 (%)", "T-independent", B),
             ("Mole fraction", "nA\nnA + nB", "no unit; xA + xB = 1", "T-independent", G),
             ("Molarity (M)", "moles solute\nvolume solution (L)", "mol L⁻¹", "changes with T\n(volume expands)", P),
             ("Molality (m)", "moles solute\nmass solvent (kg)", "mol kg⁻¹", "T-independent", O)]
    for i, (n, f, u, t, c) in enumerate(items):
        x = i * 2.55
        box(ax, x, 2.6, 2.3, 0.55, n, c, 10)
        box(ax, x, 1.45, 2.3, 0.95, f, "white", 9, bold=False, ec=GREY)
        ax.plot([x + 0.35, x + 1.95], [1.92, 1.92], color=INK, lw=0.8)
        ax.text(x + 1.15, 1.15, u, ha="center", fontsize=8.5)
        ax.text(x + 1.15, 0.6, t, ha="center", fontsize=8.5, color=RED if "changes" in t else GREEN, va="center")
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(0.2, 3.25); return save(fig, path)


def graph(path):
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.2))
    T = np.array([250, 270, 290, 310, 330, 350, 370]); rng = [0.6, -0.5, 0.4, -0.7, 0.5, -0.3, 0.2]
    V = 0.08 * T + np.array(rng)
    m, c = np.polyfit(T, V, 1)
    titles = ["(a) plotted points", "(b) joined directly – zig-zag", "(c)/(d) average straight line"]
    for k, ax in enumerate(axs):
        ax.plot(T, V, "o", color=INK, ms=5)
        if k == 1: ax.plot(T, V, color=GREY)
        if k == 2:
            ax.plot(T, m * T + c, color=GREEN, lw=1.8)
            for t, v in zip(T, V):
                ax.plot([t, t], [v, m * t + c], color=RED if v > m * t + c else BLUE, lw=1.4)
        ax.set_title(titles[k], fontsize=9); ax.set_xlabel("T (K)", fontsize=8); ax.set_ylabel("V", fontsize=8); ax.tick_params(labelsize=7)
    fig.text(0.5, 0.0, "best line: sum of positive (red) deviations ≈ sum of negative (blue) deviations → V ∝ T", ha="center", fontsize=8.5, style="italic")
    fig.tight_layout(rect=(0, 0.05, 1, 1)); return save(fig, path)


ALL = dict(analysis=analysis, burette=burette, target=target, sigfig=sigfig, empirical=empirical, limiting=limiting, conc=conc, graph=graph)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
