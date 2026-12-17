"""Diagrams for Notes – Chemistry XII, Ch 5 Electrochemistry."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon
import numpy as np


def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def lambdac(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    c = np.linspace(0, 0.6, 100); a = axs[0]
    a.plot(c, 150 - 60 * c, color=BLUE, lw=2, label="strong electrolyte  Λ = Λ° − A√c")
    cc = np.linspace(0.02, 0.6, 100); a.plot(cc, 30 + 270 * np.exp(-9 * cc) * 0.9 + 3, color=RED, lw=2, label="weak electrolyte (not linear)")
    a.plot([0], [150], "o", color=BLUE); a.text(0.02, 156, "Λ° (extrapolation)", fontsize=8, color=BLUE)
    a.set_xlabel("√c", fontsize=9); a.set_ylabel("molar conductivity Λ", fontsize=9); a.legend(fontsize=7.5, loc="upper right"); a.set_ylim(0, 320); a.spines[["top", "right"]].set_visible(False)
    a.set_title("Variation of Λ with √c (textbook fig. 5.1)", fontsize=9.5)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    a.text(0.1, 6.3, "Conductance relations", fontsize=10.5, fontweight="bold")
    for y, t, col in ((5.3, "G = 1/R ;  κ = G·(l/a) = cell constant / R", INK), (4.4, "Λ = κ/c = 1000 κ / c   (κ in Ω⁻¹ cm⁻¹, c in mol L⁻¹)", INK), (3.5, "Λ = Λ° − A√c   (strong electrolytes)", BLUE), (2.6, "Λ° = ν₊λ°₊ + ν₋λ°₋   (Kohlrausch)", GREEN), (1.7, "α = Λc/Λ°  ;  Ka = α²c/(1 − α)", RED)):
        a.text(0.1, y, t, fontsize=9.5, color=col)
    a.text(0.1, 0.6, "dilution: κ falls, Λ rises", fontsize=9.5, color=ORANGE)
    fig.tight_layout(); return save(fig, path)


def galvanic(path):
    fig, ax = plt.subplots(figsize=(9.5, 4.4)); ax.set_xlim(0, 12); ax.set_ylim(0, 7.3); ax.axis("off")
    ax.add_patch(Rectangle((0.8, 0.5), 3.6, 3.0, fc="#DEEBF7", ec=INK, lw=1.6)); ax.add_patch(Rectangle((7.6, 0.5), 3.6, 3.0, fc="#FCE4D6", ec=INK, lw=1.6))
    ax.add_patch(Rectangle((2.2, 0.8), 0.5, 3.3, fc="#A6A6A6", ec=INK)); ax.add_patch(Rectangle((9.2, 0.8), 0.5, 3.3, fc="#C55A11", ec=INK))
    ax.text(0.9, 4.35, "Zn anode (−)", ha="left", fontsize=9, fontweight="bold"); ax.text(9.75, 4.35, "Cu cathode (+)", ha="left", fontsize=9, fontweight="bold")
    ax.text(2.6, 0.15, "ZnSO₄ (1 M)", ha="center", fontsize=8.5); ax.text(9.4, 0.15, "CuSO₄ (1 M)", ha="center", fontsize=8.5)
    # salt bridge
    ax.plot([3.2, 3.2, 8.8, 8.8], [3.3, 5.0, 5.0, 3.3], color=GREEN, lw=9, solid_capstyle="butt", alpha=0.6); ax.text(3.3, 5.45, "salt bridge (KCl / agar gel)", ha="center", fontsize=9, color=GREEN)
    # wire
    ax.plot([2.45, 2.45, 4.7], [4.1, 6.0, 6.0], color=INK, lw=1.6); ax.plot([7.3, 9.45, 9.45], [6.0, 6.0, 4.1], color=INK, lw=1.6)
    ax.add_patch(Circle((6, 6.0), 0.65, fc="white", ec=INK, lw=1.6)); ax.text(6, 6.0, "V", ha="center", va="center", fontsize=12)
    ax.plot([4.7, 5.35], [6, 6], color=INK, lw=1.6); ax.plot([6.65, 7.3], [6, 6], color=INK, lw=1.6)
    arr(ax, (3.2, 6.35), (4.4, 6.35), c=RED); ax.text(3.8, 6.55, "e⁻", fontsize=9, color=RED, ha="center")
    ax.text(0.9, 2.8, "Zn → Zn²⁺ + 2e⁻\n(oxidation)", fontsize=8.5, color=RED); ax.text(7.7, 2.8, "Cu²⁺ + 2e⁻ → Cu\n(reduction)", fontsize=8.5, color=BLUE)
    ax.text(5.1, 2.3, "anions →", fontsize=8.5, ha="center", color=GREEN); ax.text(6.9, 2.3, "← cations", fontsize=8.5, ha="center", color=GREEN)
    ax.text(6, 1.3, "Zn(s) | Zn²⁺(1 M) || Cu²⁺(1 M) | Cu(s)", ha="center", fontsize=10, bbox=dict(fc="white", ec=GREY))
    fig.tight_layout(); return save(fig, path)


def electrolytic(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.9))
    a = axs[0]; a.set_xlim(0, 8); a.set_ylim(0, 6.3); a.axis("off"); a.set_title("Electrolysis of fused NaCl (textbook fig. 5.4)", fontsize=9.5)
    a.add_patch(Rectangle((1.2, 0.5), 5.6, 2.6, fc="#FFF2CC", ec=INK, lw=1.6)); a.text(4, 0.8, "fused NaCl", ha="center", fontsize=9)
    a.add_patch(Rectangle((2.0, 0.9), 0.5, 3.3, fc="#404040", ec=INK)); a.add_patch(Rectangle((5.5, 0.9), 0.5, 3.3, fc="#404040", ec=INK))
    a.text(2.25, 4.4, "anode (+)", ha="center", fontsize=8.5, fontweight="bold"); a.text(5.75, 4.4, "cathode (−)", ha="center", fontsize=8.5, fontweight="bold")
    a.plot([2.25, 2.25, 3.4], [4.2, 5.6, 5.6], color=INK); a.plot([4.6, 5.75, 5.75], [5.6, 5.6, 4.2], color=INK); a.plot([3.4, 3.4], [5.3, 5.9], color=INK, lw=3); a.plot([4.6, 4.6], [5.1, 6.1], color=INK, lw=2); a.text(4.0, 5.85, "battery", ha="center", fontsize=8.5)
    a.text(0.1, 2.3, "2Cl⁻ → Cl₂ + 2e⁻\n(oxidation)", fontsize=8.5, color=RED); a.text(6.4, 2.3, "Na⁺ + e⁻ → Na\n(reduction)", fontsize=8.5, color=BLUE, ha="left")
    a.text(2.25, 3.4, "Cl₂↑", ha="center", fontsize=9, color=GREEN)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    a.text(0.1, 6.4, "Aqueous NaCl (inert electrodes)", fontsize=10, fontweight="bold")
    for y, t, c in ((5.4, "cathode: 2H₂O + 2e⁻ → H₂ + 2OH⁻   (E° = −0.83 V; Na⁺ −2.71 V)", BLUE), (4.5, "anode: 2Cl⁻ → Cl₂ + 2e⁻   (O₂ not formed – overvoltage)", RED), (3.6, "net: 2Cl⁻ + 2H₂O → Cl₂ + H₂ + 2OH⁻", GREEN)):
        a.text(0.1, y, t, fontsize=8.8, color=c)
    a.text(0.1, 2.5, "Na⁺ is left unreacted and OH⁻ accumulates,\nso the solution becomes NaOH.", fontsize=9)
    a.text(0.1, 1.1, "Quantity of electricity: Q = I × t ;  1 F = 96500 C mol⁻¹\nmoles of product = (It/96500) × (mole ratio)", fontsize=9, color=ORANGE)
    fig.tight_layout(); return save(fig, path)


def she(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.2))
    a = axs[0]; a.set_xlim(0, 8.5); a.set_ylim(0, 8); a.axis("off"); a.set_title("Standard hydrogen electrode (fig. 5.6)", fontsize=9.5)
    a.add_patch(Rectangle((1.2, 0.5), 4.6, 3.6, fc="#DEEBF7", ec=INK, lw=1.6)); a.text(3.5, 0.8, "1 M H⁺ solution", ha="center", fontsize=9)
    a.add_patch(Rectangle((2.9, 1.2), 0.9, 1.5, fc="#808080", ec=INK)); a.text(4.0, 1.9, "Pt plate\n(Pt black)", fontsize=8.5, va="center")
    a.add_patch(Rectangle((3.15, 2.7), 0.4, 4.0, fc="#FFFFFF", ec=INK)); a.plot([3.35, 3.35], [2.7, 7.4], color="#C55A11", lw=2); a.text(3.9, 7.4, "Cu wire / Hg contact", fontsize=8, color="#C55A11")
    arr(a, (1.2, 6.0), (2.4, 3.3), c=GREEN); a.text(0.2, 6.4, "pure H₂, 1 atm", fontsize=9, color=GREEN)
    a.text(3.9, 5.3, "H⁺(1 M) | H₂(g, 1 atm) | Pt\nE° = 0.000 V", ha="left", fontsize=8.5, color=RED)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    a.text(0.1, 6.4, "Measuring E° of Zn²⁺/Zn against SHE", fontsize=10, fontweight="bold")
    a.text(0.1, 5.3, "Zn | Zn²⁺(1 M) || H⁺(1 M) | H₂(g, 1 atm) | Pt", fontsize=9.5, color=BLUE)
    a.text(0.1, 4.3, "E°cell = E°(H₂) − E°(Zn) = − E°(Zn)   (E°(H₂) = 0)", fontsize=9.5)
    a.text(0.1, 3.3, "measured emf = +0.76 V  ⇒  E°(Zn²⁺/Zn) = −0.76 V", fontsize=9.5, color=RED)
    a.text(0.1, 2.0, "Reference electrode: potential arbitrarily zero or exactly known.\nSecondary: calomel, Ag–AgCl, glass electrodes.", fontsize=8.8, color=GREY)
    fig.tight_layout(); return save(fig, path)


def series(path):
    fig, ax = plt.subplots(figsize=(9, 3.9))
    data = [("Li", -3.045), ("K", -2.925), ("Ca", -2.866), ("Na", -2.714), ("Mg", -2.37), ("Al", -1.66), ("Zn", -0.763), ("Fe", -0.44), ("Cd", -0.403), ("Ni", -0.257), ("Sn", -0.136), ("Pb", -0.126), ("H₂", 0.0), ("Cu", 0.337), ("Ag", 0.799), ("Br₂", 1.08), ("Cl₂", 1.36), ("F₂", 2.87)]
    cols = [RED if v < 0 else (GREY if v == 0 else BLUE) for _, v in data]
    ax.bar([d[0] for d in data], [d[1] for d in data], color=cols); ax.axhline(0, color=INK, lw=1)
    ax.set_ylabel("E° (V) for reduction", fontsize=9); ax.set_title("Electrochemical series (selected, Table 5.1): oxidising power increases →", fontsize=9.5)
    ax.text(0.0, 1.2, "strong reducing agents\n(active metals, left)", fontsize=8.5, color=RED); ax.text(11.5, 2.3, "strong oxidising agents", fontsize=8.5, color=BLUE)
    ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=8.5)
    fig.tight_layout(); return save(fig, path)


def cells(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.0))
    a = axs[0]; a.set_xlim(0, 8); a.set_ylim(0, 7); a.axis("off"); a.set_title("Hydrogen–oxygen fuel cell (fig. 5.10)", fontsize=9.5)
    a.add_patch(Rectangle((1.0, 1.0), 6, 3.6, fc="#E2EFDA", ec=INK, lw=1.6)); a.text(4, 2.2, "hot aqueous KOH", ha="center", fontsize=9)
    a.add_patch(Rectangle((2.1, 0.9), 0.6, 4.0, fc="#404040", ec=INK)); a.add_patch(Rectangle((5.3, 0.9), 0.6, 4.0, fc="#404040", ec=INK))
    a.text(2.4, 5.2, "anode (−)", ha="center", fontsize=8.5, fontweight="bold"); a.text(5.6, 5.2, "cathode (+)", ha="center", fontsize=8.5, fontweight="bold")
    arr(a, (0.3, 3.8), (2.0, 3.8), c=BLUE); a.text(0.05, 4.2, "H₂(g)", fontsize=9, color=BLUE); arr(a, (7.9, 3.8), (6.0, 3.8), c=RED); a.text(7.1, 4.2, "O₂(g)", fontsize=9, color=RED)
    a.text(0.1, 6.5, "2H₂ + 4OH⁻ → 4H₂O + 4e⁻", fontsize=8.5, color=BLUE); a.text(0.1, 5.9, "O₂ + 2H₂O + 4e⁻ → 4OH⁻", fontsize=8.5, color=RED); a.text(4.3, 0.35, "2H₂ + O₂ → 2H₂O   E° = 1.23 V", ha="center", fontsize=9, color=GREEN)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 9); a.set_ylim(0, 7); a.set_title("Lead accumulator (discharge ⇄ recharge)", fontsize=9.5)
    a.text(0.1, 6.2, "Anode (−): Pb + SO₄²⁻ → PbSO₄ + 2e⁻", fontsize=9, color=BLUE); a.text(0.1, 5.3, "Cathode (+): PbO₂ + 4H⁺ + SO₄²⁻ + 2e⁻ → PbSO₄ + 2H₂O", fontsize=9, color=RED)
    box(a, 4.5, 3.7, 8.2, 0.9, "Pb + PbO₂ + 2H₂SO₄  ⇄  2PbSO₄ + 2H₂O", "#FFF2CC", 9.5)
    a.text(0.1, 2.5, "discharge (forward): galvanic, E ≈ 2 V, H₂SO₄ used up (density falls)", fontsize=8.6, color=GREEN); a.text(0.1, 1.7, "recharge (reverse): electrolytic, needs applied potential > 2 V;\nPbO₂ electrode becomes anode (+), Pb electrode cathode (−)", fontsize=8.6, color=ORANGE)
    a.text(0.1, 0.4, "12 V battery = six 2 V cells in series; electrolyte 38 % H₂SO₄ (1.2 g/mL)", fontsize=8.6, color=GREY)
    fig.tight_layout(); return save(fig, path)


ALL = dict(lambdac=lambdac, galvanic=galvanic, electrolytic=electrolytic, she=she, series=series, cells=cells)
