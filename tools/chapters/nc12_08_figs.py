"""Diagrams for Notes – Chemistry XII, Ch 8 Transition and Inner Transition Elements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np


def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
EL = ["Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"]


def ptable(path):
    fig, ax = plt.subplots(figsize=(10, 4.6)); ax.axis("off"); ax.set_xlim(0, 18.4); ax.set_ylim(-3.4, 8)
    for g in range(1, 19):
        for r in range(1, 8):
            if g == 1 and r <= 7 or (g == 2 and r >= 2) or (g >= 13 and r >= 1) or (3 <= g <= 12 and r >= 4):
                pass
    def cell(g, r, fc):
        ax.add_patch(plt.Rectangle((g - 1, 7 - r), 0.95, 0.9, fc=fc, ec=INK, lw=0.6))
    for r in range(1, 8):
        for g in range(1, 19):
            if r == 1 and g not in (1, 18): continue
            if r in (2, 3) and 3 <= g <= 12: continue
            if g <= 2: fc = "#DDEBF7"
            elif g <= 12: fc = "#FCE4D6"
            else: fc = "#E2EFDA"
            cell(g, r, fc)
    ax.text(0.5, 7.0 - 0.0, "", fontsize=1)
    for r, s in zip(range(4, 8), ["3d", "4d", "5d", "6d"]):
        ax.text(7.5, 7 - r + 0.43, s + " series", ha="center", va="center", fontsize=8, color=RED, fontweight="bold", bbox=dict(fc="white", ec="none", pad=1.5))
    for g in range(1, 19): ax.text(g - 0.5, 7.95, str(g), ha="center", fontsize=7.5, color=GREY)
    for r in range(1, 8): ax.text(-0.35, 7 - r + 0.45, str(r), ha="center", va="center", fontsize=7.5, color=GREY)
    ax.text(1.0, 7.5, "s-block", ha="center", fontsize=8, color=BLUE, fontweight="bold"); ax.text(15.5, 6.0, "p-block", ha="center", fontsize=9, color=GREEN, fontweight="bold")
    ax.text(7.5, 5.45 + 0.0, "d-block (groups 3–12)", ha="center", fontsize=9, color=ORANGE, fontweight="bold")
    # f block rows
    for i in range(14):
        ax.add_patch(plt.Rectangle((2.6 + i, -0.9), 0.95, 0.9, fc="#FFF2CC", ec=INK, lw=0.6)); ax.add_patch(plt.Rectangle((2.6 + i, -1.9), 0.95, 0.9, fc="#EDEDED", ec=INK, lw=0.6))
    ax.text(1.6, -0.45, "4f  Ce–Lu\nlanthanoids", ha="center", va="center", fontsize=7.5); ax.text(1.6, -1.45, "5f  Th–Lr\nactinoids", ha="center", va="center", fontsize=7.5)
    ax.text(10, -2.6, "f-block (inner transition): (n–2)f orbitals fill — periods 6 and 7", ha="center", fontsize=9, color=PURPLE, fontweight="bold")
    ax.set_aspect("equal"); fig.tight_layout(); return save(fig, path)


def trends(path):
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.3))
    rad = [164, 147, 135, 129, 127, 126, 125, 125, 128, 137]; ie1 = [631, 656, 650, 653, 717, 762, 758, 736, 745, 906]
    a = axs[0]; a.plot(EL, rad, "o-", color=BLUE, lw=2); a.set_title("Atomic radius (pm), 3d series", fontsize=9); a.set_ylim(115, 175)
    a = axs[1]; a.plot(EL, ie1, "s-", color=RED, lw=2); a.set_title("First ionisation enthalpy (kJ/mol)", fontsize=9)
    a = axs[2]; m2 = [None, None, 79, 82, 82, 77, 74, 70, 73, 75]; xs = [i for i, v in enumerate(m2) if v]; a.plot(xs, [m2[i] for i in xs], "^-", color=GREEN, lw=2, label="M²⁺"); m3 = [73, 67, 64, 62, 65, 65, 61, 60]; a.plot(range(8), m3, "v--", color=ORANGE, lw=2, label="M³⁺"); a.set_xticks(range(10)); a.set_xticklabels(EL); a.legend(fontsize=8); a.set_title("Ionic radius (pm)", fontsize=9)
    for a in axs: a.tick_params(labelsize=8); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def magnetic(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    a = axs[0]; n = np.arange(0, 8); mu = np.sqrt(n * (n + 2)); a.bar(n, mu, color=BLUE)
    for i, v in zip(n, mu): a.text(i, v + 0.15, f"{v:.2f}", ha="center", fontsize=8)
    a.set_xlabel("number of unpaired electrons n", fontsize=9); a.set_ylabel("μ (BM)", fontsize=9); a.set_title("Spin-only formula μ = √[n(n+2)]", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    a = axs[1]; ions = ["Sc³⁺", "Ti³⁺", "V³⁺", "Cr³⁺", "Cr²⁺", "Mn²⁺", "Fe²⁺", "Co²⁺", "Ni²⁺", "Cu²⁺", "Zn²⁺"]; ndn = [0, 1, 2, 3, 4, 5, 4, 3, 2, 1, 0]
    a.bar(ions, ndn, color=ORANGE); a.set_title("Unpaired electrons in 3d ions (Table 8.7)", fontsize=9.5)
    for i, v in enumerate(ndn): a.text(i, v + 0.1, str(v), ha="center", fontsize=8)
    a.tick_params(axis="x", labelsize=8, rotation=45); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def blast(path):
    fig, ax = plt.subplots(figsize=(10, 5.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 8.2)
    # furnace outline: stack, bosh, hearth
    xs = [3.3, 3.0, 2.6, 2.6, 3.0, 3.3, 5.7, 6.0, 6.4, 6.4, 6.0, 5.7]
    ax.fill([2.9, 3.4, 3.4, 5.6, 5.6, 6.1, 6.1, 5.7, 5.7, 3.3, 3.3, 2.9], [0.3, 0.3, 0.9, 0.9, 0.3, 0.3, 1.9, 3.0, 6.6, 6.6, 3.0, 1.9], "#F8CBAD", ec=INK, lw=1.4, alpha=0.0)
    ax.plot([3.1, 2.7, 2.7, 3.0, 3.0], [0.3, 1.6, 3.0, 6.7, 6.7], color=INK, lw=2); ax.plot([5.9, 6.3, 6.3, 6.0, 6.0], [0.3, 1.6, 3.0, 6.7, 6.7], color=INK, lw=2); ax.plot([3.1, 5.9], [0.3, 0.3], color=INK, lw=2)
    ax.fill_between([3.1, 5.9], 0.3, 0.9, color="#FF7F50", alpha=0.7)
    zones = [(6.45, "Top  500 K\nmoisture lost", "#DDEBF7"), (5.3, "Reduction zone  ~900 K\nFe₂O₃ + 3CO → 2Fe + 3CO₂", "#E2EFDA"), (3.9, "Slag zone  ~1200 K\nCaCO₃ → CaO + CO₂;  CaO + SiO₂ → CaSiO₃", "#FFF2CC"), (2.6, "Fusion  ~1500 K\nFe₂O₃ + 3C → 2Fe + 3CO", "#FCE4D6"), (1.5, "Combustion  ~2000 K\nC + ½O₂ → CO; CO₂ + C → 2CO", "#F4B183")]
    for y, s, c in zones: ax.add_patch(plt.Rectangle((3.05, y - 0.55 if y > 1.6 else y - 0.55), 2.9, 1.0, fc=c, ec="none", alpha=0.55)); ax.text(4.5, y, s, ha="center", va="center", fontsize=6.6, zorder=3)
    arr(ax, (4.5, 7.7), (4.5, 6.8), INK, 2); ax.text(4.5, 7.95, "charge: ore + coke + limestone", ha="center", fontsize=8.5, fontweight="bold")
    arr(ax, (1.6, 1.6), (2.65, 1.6), RED, 2); ax.text(1.6, 1.9, "hot blast of air\n(tuyères)", ha="center", fontsize=8, color=RED)
    arr(ax, (6.0, 6.9), (7.6, 7.4), GREY, 1.6); ax.text(7.7, 7.45, "waste gases N₂, CO, CO₂ (preheat the blast)", fontsize=8, color=GREY, va="center")
    arr(ax, (5.9, 0.75), (7.6, 0.75), INK, 1.6); ax.text(7.7, 0.75, "molten iron (pig iron, ~4 % C)", fontsize=8, va="center")
    arr(ax, (5.9, 1.05), (7.6, 1.35), ORANGE, 1.6); ax.text(7.7, 1.35, "molten slag (CaSiO₃, floats)", fontsize=8, va="center", color=ORANGE)
    ax.text(6.55, 5.2, "↑ gas rises\n↓ charge descends\n(counter-current)", fontsize=8, color=BLUE, va="center")
    fig.tight_layout(); return save(fig, path)


def lncontr(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    ln = ["La", "Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm", "Yb", "Lu"]
    r3 = [103, 102, 99, 98.3, 97, 95.8, 94.7, 93.8, 92.3, 91.2, 90.1, 89, 88, 86.8, 86.1]
    a = axs[0]; a.plot(ln, r3, "o-", color=BLUE, lw=2); a.set_title("Lanthanoid contraction: Ln³⁺ radius (pm, CN 6)", fontsize=9.5); a.tick_params(labelsize=8); a.spines[["top", "right"]].set_visible(False)
    a.text(7, 101, "poor shielding by 4f electrons\n→ Zeff rises → size falls", fontsize=8.5, color=RED, ha="center")
    a = axs[1]; ac = ["Ac", "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es", "Fm", "Md", "No", "Lr"]
    r = [126, 118, 118, 116, 115, 114, 112, 110, 109, 98, 91, 90, 95, 88]; a.plot(ac, r, "s-", color=ORANGE, lw=2); a.set_title("Actinoid contraction: Ac³⁺ series radius (pm, Table 8.14)", fontsize=9.5); a.tick_params(labelsize=8); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


ALL = dict(ptable=ptable, trends=trends, magnetic=magnetic, blast=blast, lncontr=lncontr)
