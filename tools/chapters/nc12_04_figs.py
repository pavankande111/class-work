"""Diagrams for Notes – Chemistry XII, Ch 4 Chemical Thermodynamics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
from matplotlib.patches import Rectangle, Polygon
import numpy as np


def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def systems(path):
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.2))
    for a, (title, mat, en, col) in zip(axs, (("Open system", True, True, "#DEEBF7"), ("Closed system", False, True, "#E2EFDA"), ("Isolated system", False, False, "#FCE4D6"))):
        a.set_xlim(0, 6); a.set_ylim(0, 5); a.axis("off"); a.set_title(title, fontsize=10, fontweight="bold")
        a.add_patch(Rectangle((1.8, 1.2), 2.4, 2.0, fc=col, ec=INK, lw=2.2 if not en else 1.6, ls="-" if (en or mat) else "-"))
        if not mat: a.add_patch(Rectangle((1.7, 3.2), 2.6, 0.18, fc="#BFBFBF", ec=INK))
        if not en: a.add_patch(Rectangle((1.55, 0.95), 2.9, 2.6, fc="none", ec=GREY, lw=4))
        a.text(3, 2.2, "system", ha="center", fontsize=9)
        if en: arr(a, (4.3, 2.4), (5.6, 2.4), c=RED); arr(a, (5.6, 1.9), (4.3, 1.9), c=RED); a.text(5.0, 2.7, "heat", fontsize=8, color=RED, ha="center")
        if mat: arr(a, (3, 3.3), (3, 4.5), c=BLUE); a.text(3.1, 4.7, "matter", fontsize=8, color=BLUE, ha="center")
        a.text(3, 0.35, ("energy + matter" if mat else "energy only" if en else "neither"), ha="center", fontsize=9, color=GREY)
    fig.tight_layout(); return save(fig, path)


def pvwork(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
    V = np.linspace(1, 3, 100)
    a = axs[0]; a.plot(V, 3 / V, color=BLUE, lw=2); a.axhline(1.0, xmin=0.0, color=RED, ls="--")
    a.fill_between([1, 3], 0, 1.0, color="#FCE4D6", label="work against constant P$_{ext}$")
    a.plot([1, 1], [3, 1.0], color=GREY, ls=":"); a.plot([3, 3], [1, 1.0], color=GREY, ls=":")
    a.set_title("Single-step expansion:\n|W| = P$_{ext}$ΔV  (small)", fontsize=9.5)
    a = axs[1]; a.plot(V, 3 / V, color=BLUE, lw=2); a.fill_between(V, 0, 3 / V, color="#DEEBF7")
    a.set_title("Reversible isothermal expansion:\n|W$_{max}$| = nRT ln(V₂/V₁)  (maximum)", fontsize=9.5)
    a = axs[2]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 6)
    a.text(0.1, 5.3, "W = −P$_{ext}$ΔV", fontsize=12, color=RED); a.text(0.1, 4.3, "expansion:  ΔV > 0  ⇒  W < 0", fontsize=10); a.text(0.1, 3.5, "compression: ΔV < 0  ⇒  W > 0", fontsize=10)
    a.text(0.1, 2.5, "free expansion (P$_{ext}$ = 0): W = 0", fontsize=10); a.text(0.1, 1.5, "1 dm³ bar = 100 J", fontsize=10, color=GREEN)
    for a in axs[:2]: a.set_xlabel("volume V", fontsize=9); a.set_ylabel("pressure P", fontsize=9); a.set_xticks([1, 3]); a.set_xticklabels(["V₁", "V₂"]); a.set_yticks([]); a.set_ylim(0, 3.2); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def enthalpy(path):
    fig, axs = plt.subplots(1, 3, figsize=(11.5, 3.8))
    a = axs[0]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 6)
    a.plot([0.5, 2.5], [4.5, 4.5], color=INK, lw=2.5); a.plot([3.5, 5.5], [1.5, 1.5], color=INK, lw=2.5); arr(a, (3, 4.4), (3, 1.6), c=RED)
    a.text(1.5, 4.8, "reactants", ha="center", fontsize=9); a.text(4.5, 1.1, "products", ha="center", fontsize=9); a.text(3.2, 3.0, "ΔH < 0", fontsize=10, color=RED); a.text(3, 5.6, "Exothermic (heat released)", ha="center", fontsize=9.5, fontweight="bold"); a.text(0.3, 5.3, "H", fontsize=11, color=GREY)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 6)
    a.plot([0.5, 2.5], [1.5, 1.5], color=INK, lw=2.5); a.plot([3.5, 5.5], [4.5, 4.5], color=INK, lw=2.5); arr(a, (3, 1.6), (3, 4.4), c=BLUE)
    a.text(1.5, 1.0, "reactants", ha="center", fontsize=9); a.text(4.5, 4.8, "products", ha="center", fontsize=9); a.text(3.2, 3.0, "ΔH > 0", fontsize=10, color=BLUE); a.text(3, 5.6, "Endothermic (heat absorbed)", ha="center", fontsize=9.5, fontweight="bold")
    a = axs[2]; a.axis("off"); a.set_xlim(0, 8.5); a.set_ylim(0, 6.3)
    a.set_title("ΔsubH = ΔfusH + ΔvapH  (H₂O, kJ mol⁻¹)", fontsize=9.5)
    for y, t in ((0.7, "Solid  H₂O(s)"), (2.9, "Liquid  H₂O(l)"), (5.1, "Gas  H₂O(g)")): a.plot([1.8, 5.2], [y, y], color=INK, lw=2.5); a.text(3.5, y + 0.25, t, ha="center", fontsize=8.5)
    arr(a, (2.2, 0.75), (2.2, 2.85), c=GREEN); a.text(2.1, 1.8, "fusion\n+6.01", ha="right", fontsize=8.5, color=GREEN)
    arr(a, (2.9, 2.95), (2.9, 5.05), c=ORANGE); a.text(3.0, 4.0, "", ha="left"); a.text(2.8, 3.95, "vaporisation\n+45.07 (0 °C)", ha="right", fontsize=8, color=ORANGE)
    arr(a, (4.7, 0.75), (4.7, 5.05), c=RED, rad=0.0); a.text(4.85, 4.2, "sublimation\n+51.08", ha="left", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


def bondenth(path):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.8))
    a = axs[0]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    levels = [(0.8, "H₂O(g)", 0), (3.0, "OH(g) + H(g)", 499), (5.2, "O(g) + 2H(g)", 927)]
    for y, t, v in levels: a.plot([1, 4], [y, y], color=INK, lw=2.5); a.text(4.2, y, t, fontsize=9, va="center")
    arr(a, (2.2, 0.9), (2.2, 2.9), c=RED); a.text(2.0, 1.9, "+499", ha="right", fontsize=9, color=RED); arr(a, (3.2, 3.1), (3.2, 5.1), c=BLUE); a.text(3.4, 4.1, "+428", fontsize=9, color=BLUE)
    a.text(0.2, 6.3, "O–H bond breaking in H₂O (kJ)", fontsize=9.5, fontweight="bold"); a.text(0.2, 0.0, "average ΔH(O–H) = 927/2 = 463.5 kJ mol⁻¹", fontsize=9, color=GREEN)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    a.text(0.2, 6.3, "Reaction enthalpy from bond enthalpies", fontsize=9.5, fontweight="bold")
    a.text(0.2, 5.0, "ΔrH° = Σ ΔH°(bonds broken, reactants)\n        − Σ ΔH°(bonds formed, products)", fontsize=10, color=RED)
    a.text(0.2, 3.2, "bonds broken: energy absorbed (+)", fontsize=9, color=BLUE); a.text(0.2, 2.5, "bonds formed: energy released (−)", fontsize=9, color=ORANGE)
    a.text(0.2, 1.2, "exact for diatomic species;\napproximate (average values) for polyatomic molecules", fontsize=8.5, color=GREY)
    fig.tight_layout(); return save(fig, path)


def gibbs(path):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 4.4))
    a = axs[0]; T = np.linspace(0, 1000, 50)
    for dH, dS, col, lab in ((-100, 0.1, GREEN, "ΔH<0, ΔS>0: always spontaneous"), (100, -0.1, RED, "ΔH>0, ΔS<0: never spontaneous"), (-100, -0.1, BLUE, "ΔH<0, ΔS<0: spontaneous at low T"), (100, 0.1, ORANGE, "ΔH>0, ΔS>0: spontaneous at high T")):
        a.plot(T, dH - T * dS, color=col, lw=2, label=lab)
    a.axhline(0, color=INK, lw=1); a.set_xlabel("T (K)", fontsize=9); a.set_ylabel("ΔG = ΔH − TΔS  (kJ)", fontsize=9); a.legend(fontsize=7.5, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, frameon=False); a.set_ylim(-200, 200); a.set_xlim(0, 1000); a.spines[["top", "right"]].set_visible(False)
    a.set_title("Effect of temperature on ΔG", fontsize=9.5)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    for x, y, t, c in ((1.3, 5.5, "Solid", "#DEEBF7"), (4.0, 5.5, "Liquid", "#E2EFDA"), (6.7, 5.5, "Gas", "#FCE4D6")): box(a, x, y, 2.0, 0.9, t, c, 10)
    arr(a, (2.4, 5.5), (3.0, 5.5), c=INK); arr(a, (5.1, 5.5), (5.7, 5.5), c=INK); a.text(4.0, 6.5, "entropy S increases →", ha="center", fontsize=9.5, color=RED)
    a.text(0.1, 4.2, "ΔS = q$_{rev}$/T  (J K$^{-1}$),  a state function", fontsize=9.5)
    a.text(0.1, 3.3, "ΔS$_{total}$ = ΔS$_{sys}$ + ΔS$_{surr}$ > 0  (spontaneous)", fontsize=9.5)
    a.text(0.1, 2.4, "ΔS$_{surr}$ = −ΔH/T", fontsize=9.5); a.text(0.1, 1.5, "ΔG = −TΔS$_{total}$;  ΔG < 0 spontaneous", fontsize=9.5, color=GREEN)
    a.text(0.1, 0.6, "ΔG° = −RT ln K = −2.303 RT log K", fontsize=9.5, color=BLUE)
    fig.tight_layout(); return save(fig, path)


ALL = dict(systems=systems, pvwork=pvwork, enthalpy=enthalpy, bondenth=bondenth, gibbs=gibbs)
