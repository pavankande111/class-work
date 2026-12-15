"""Diagrams for Notes – Chemistry XI, Ch 6 Redox Reactions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def concepts(path):
    fig, ax = new(10, 4.2)
    box(ax, 3.2, 3.4, 3.6, 0.6, "REDOX = Oxidation + Reduction", Y, 10.5, True)
    cols = [("Classical", ["+ O / − H", "+ electronegative el.", "− electropositive el."], ["− O / + H", "− electronegative el.", "+ electropositive el."], B),
            ("Electronic", ["loss of electrons"], ["gain of electrons"], G),
            ("Oxidation number", ["increase in O.N."], ["decrease in O.N."], O)]
    for i, (h, ox, rd, c) in enumerate(cols):
        x = 0.2 + i * 3.35
        box(ax, x, 2.35, 3.0, 0.5, h, c, 10, True)
        arr(ax, (5.0, 3.4), (x + 1.5, 2.85), GREY, 1)
        ax.text(x + 0.05, 1.95, "Oxidation:", color=RED, fontsize=9, weight="bold")
        for k, s in enumerate(ox): ax.text(x + 0.15, 1.65 - 0.28 * k, "• " + s, fontsize=8.5)
        ax.text(x + 0.05, 0.7, "Reduction:", color=BLUE, fontsize=9, weight="bold")
        for k, s in enumerate(rd): ax.text(x + 0.15, 0.4 - 0.28 * k, "• " + s, fontsize=8.5)
    ax.set_xlim(0, 10.3); ax.set_ylim(-0.35, 4.1); return save(fig, path)


def etransfer(path):
    fig, ax = new(9, 2.6)
    ax.text(0.5, 1.0, "Mg(s)", fontsize=14, weight="bold", ha="center", va="center")
    ax.text(1.4, 1.0, "+", fontsize=14, ha="center", va="center")
    ax.text(2.4, 1.0, "½ O₂(g)", fontsize=14, weight="bold", ha="center", va="center")
    ax.annotate("", (4.5, 1.0), (3.3, 1.0), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=INK))
    ax.text(5.6, 1.0, "Mg²⁺", fontsize=14, weight="bold", ha="center", va="center")
    ax.text(6.5, 1.0, "+", fontsize=14, ha="center", va="center")
    ax.text(7.4, 1.0, "O²⁻", fontsize=14, weight="bold", ha="center", va="center")
    ax.annotate("", (5.6, 1.35), (0.5, 1.35), arrowprops=dict(arrowstyle="-|>", lw=1.4, color=RED, connectionstyle="arc3,rad=-0.25"))
    ax.text(3.05, 2.25, "loses 2e⁻ : OXIDATION (O.N. 0 → +2)", color=RED, ha="center", fontsize=10)
    ax.annotate("", (7.4, 0.65), (2.4, 0.65), arrowprops=dict(arrowstyle="-|>", lw=1.4, color=BLUE, connectionstyle="arc3,rad=0.25"))
    ax.text(4.9, -0.25, "gains 2e⁻ : REDUCTION (O.N. 0 → −2)", color=BLUE, ha="center", fontsize=10)
    ax.text(8.1, 1.65, "Mg = reductant\nO₂ = oxidant", fontsize=9, va="center")
    ax.set_xlim(-0.1, 9.2); ax.set_ylim(-0.5, 2.5); return save(fig, path)


def onscale(path):
    fig, ax = new(10, 3.2)
    xs = np.arange(-3, 6)
    ax.plot([-3.3, 5.3], [1, 1], color=INK, lw=1.5)
    sp = {-3: "NH₃", -2: "N₂H₄", -1: "NH₂OH", 0: "N₂", 1: "N₂O", 2: "NO", 3: "HNO₂\nNO₂⁻", 4: "NO₂", 5: "HNO₃\nNO₃⁻"}
    for x in xs:
        ax.plot([x, x], [0.92, 1.08], color=INK, lw=1.3)
        ax.text(x, 1.3, f"{x:+d}" if x else "0", ha="center", fontsize=11, weight="bold")
        ax.text(x, 0.7, sp[x], ha="center", va="top", fontsize=9.5, color=PURPLE)
    ax.annotate("", (5.2, 2.0), (-3.2, 2.0), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=RED))
    ax.text(1, 2.15, "OXIDATION – O.N. increases (loss of e⁻)", color=RED, ha="center", fontsize=10)
    ax.annotate("", (-3.2, -0.45), (5.2, -0.45), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=BLUE))
    ax.text(1, -0.75, "REDUCTION – O.N. decreases (gain of e⁻)", color=BLUE, ha="center", fontsize=10)
    ax.text(-3.4, 1.55, "O.N. of N", fontsize=9, ha="right")
    ax.set_xlim(-4.3, 5.6); ax.set_ylim(-0.95, 2.45); return save(fig, path)


def daniell(path):
    fig, ax = new(9, 6)
    for cx, col, lab, ion, met in [(2.0, "#BFBFBF", "Zn", "ZnSO₄(aq)\nZn²⁺", "#9E9E9E"), (7.0, "#9DC3E6", "Cu", "CuSO₄(aq)\nCu²⁺", "#C55A11")]:
        ax.add_patch(Rectangle((cx - 1.3, 0.3), 2.6, 2.4, fc=col, ec="none", alpha=0.55))
        ax.plot([cx - 1.3, cx - 1.3, cx + 1.3, cx + 1.3], [3.3, 0.3, 0.3, 3.3], color=INK, lw=2)
        ax.add_patch(Rectangle((cx - 0.75, 0.9), 0.35, 3.3, fc=met, ec=INK, lw=1.2, zorder=3))
        ax.text(cx - 0.57, 4.35, lab, ha="center", fontsize=11, weight="bold")
        ax.text(cx + 0.45, 1.2, ion, ha="center", fontsize=9)
    # salt bridge
    ax.add_patch(Rectangle((2.6, 3.7), 3.8, 0.45, fc="#FFF2CC", ec=INK, lw=1.2))
    ax.add_patch(Rectangle((2.6, 1.8), 0.45, 1.9, fc="#FFF2CC", ec=INK, lw=1.2))
    ax.add_patch(Rectangle((5.95, 1.8), 0.45, 1.9, fc="#FFF2CC", ec=INK, lw=1.2))
    ax.text(4.5, 3.92, "salt bridge (KCl / NH₄NO₃ in agar)", ha="center", va="center", fontsize=8)
    # wire & voltmeter
    ax.plot([1.43, 1.43, 3.95], [4.2, 5.4, 5.4], color=INK, lw=1.4); ax.plot([5.05, 6.43, 6.43], [5.4, 5.4, 4.2], color=INK, lw=1.4)
    ax.add_patch(Circle((4.5, 5.4), 0.55, fc="white", ec=INK, lw=1.5)); ax.text(4.5, 5.4, "V", ha="center", va="center", fontsize=14, weight="bold")
    arr(ax, (2.0, 5.65), (3.5, 5.65), RED, 1.4); arr(ax, (5.5, 5.65), (7.0, 5.65), RED, 1.4)
    ax.text(2.75, 5.85, "e⁻ flow", color=RED, ha="center", fontsize=9); ax.text(6.25, 5.85, "e⁻ flow", color=RED, ha="center", fontsize=9)
    ax.text(0.55, 3.0, "ANODE (−)\noxidation", fontsize=9, color=RED, ha="right", weight="bold")
    ax.text(8.45, 3.0, "CATHODE (+)\nreduction", fontsize=9, color=BLUE, ha="left", weight="bold")
    ax.text(2.0, -0.15, "Zn(s) → Zn²⁺(aq) + 2e⁻", ha="center", fontsize=10, color=RED)
    ax.text(7.0, -0.15, "Cu²⁺(aq) + 2e⁻ → Cu(s)", ha="center", fontsize=10, color=BLUE)
    ax.set_xlim(-1.2, 10.2); ax.set_ylim(-0.45, 6.15); return save(fig, path)


def eseries(path):
    data = [("F₂/F⁻", 2.87), ("MnO₄⁻/Mn²⁺", 1.51), ("Cl₂/Cl⁻", 1.36), ("Cr₂O₇²⁻/Cr³⁺", 1.33), ("Br₂/Br⁻", 1.09), ("Fe³⁺/Fe²⁺", 0.77),
            ("I₂/I⁻", 0.54), ("H⁺/H₂", 0.00), ("Zn²⁺/Zn", -0.76), ("Al³⁺/Al", -1.66), ("Mg²⁺/Mg", -2.36), ("Na⁺/Na", -2.71), ("K⁺/K", -2.93), ("Li⁺/Li", -3.05)]
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ys = np.arange(len(data))[::-1]
    ax.barh(ys, [v for _, v in data], color=[RED if v > 0 else (GREY if v == 0 else BLUE) for _, v in data], height=0.65)
    ax.set_yticks(ys); ax.set_yticklabels([n for n, _ in data], fontsize=9)
    for y, (_, v) in zip(ys, data): ax.text(v + (0.06 if v >= 0 else -0.06), y, f"{v:+.2f}", va="center", ha="left" if v >= 0 else "right", fontsize=8)
    ax.axvline(0, color=INK, lw=1); ax.set_xlim(-3.9, 3.7); ax.set_xlabel("Standard reduction potential E° / V (298 K)")
    ax.text(1.9, 13.4, "stronger OXIDISING agents ↑", color=RED, fontsize=9, ha="center")
    ax.text(1.6, 1.0, "stronger REDUCING agents ↓", color=BLUE, fontsize=9, ha="center")
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    return save(fig, path)


ALL = dict(concepts=concepts, etransfer=etransfer, onscale=onscale, daniell=daniell, eseries=eseries)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
