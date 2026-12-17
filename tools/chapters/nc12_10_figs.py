"""Diagrams for Notes - Chemistry XII, Ch 10 Halogen Derivatives."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def trends(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
    X = ["F", "Cl", "Br", "I"]
    ax = axs[0]; ax.bar(X, [139, 178, 193, 214], color=[BLUE] * 4); ax.set_title("C–X bond length (pm)", fontsize=9.5, fontweight="bold")
    for i, v in enumerate([139, 178, 193, 214]): ax.text(i, v + 3, str(v), ha="center", fontsize=8)
    ax.set_ylim(0, 250)
    ax = axs[1]; ax.bar(X, [452, 351, 293, 234], color=[ORANGE] * 4); ax.set_title("C–X bond enthalpy (kJ/mol)", fontsize=9.5, fontweight="bold")
    for i, v in enumerate([452, 351, 293, 234]): ax.text(i, v + 8, str(v), ha="center", fontsize=8)
    ax.set_ylim(0, 520)
    ax = axs[2]; bp = [194.6, 248.8, 276.6, 315.4]; ax.bar(X, bp, color=[GREEN] * 4); ax.set_title("b.p. of CH₃X (K)", fontsize=9.5, fontweight="bold")
    for i, v in enumerate(bp): ax.text(i, v + 5, str(v), ha="center", fontsize=8)
    ax.set_ylim(0, 380)
    for a in axs: a.spines[["top", "right"]].set_visible(False); a.tick_params(labelsize=9)
    fig.tight_layout(); return save(fig, path)


def sn2(path):
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
    # reactant
    ax.text(0.5, 2.0, "HO⁻", fontsize=11, ha="center", va="center", color=RED, fontweight="bold")
    ax.text(1.55, 2.0, "H₃C–Br", fontsize=11, ha="left", va="center")
    ax.annotate("", xy=(1.55, 2.0), xytext=(0.95, 2.0), arrowprops=dict(arrowstyle="->", color=RED, lw=1.8))
    ax.text(0.5, 1.45, "back-side attack", fontsize=7.5, color=GREY, ha="center")
    arr(ax, (3.5, 2.0), (4.2, 2.0), INK, 1.5)
    ax.text(5.4, 2.0, "[HO···CH₃···Br]⁻", fontsize=11, ha="center", va="center", bbox=dict(boxstyle="round", fc="#FFF2CC", ec=INK))
    ax.text(5.4, 1.35, "transition state: 5-coordinate C,\nthree H in one plane (120°)", fontsize=7.5, ha="center", color=GREY)
    arr(ax, (6.9, 2.0), (7.6, 2.0), INK, 1.5)
    ax.text(8.9, 2.0, "HO–CH₃ + Br⁻", fontsize=11, ha="center", va="center")
    ax.text(5.0, 3.4, "SN2: one step, rate = k[CH₃Br][OH⁻]; inversion of configuration (Walden)", fontsize=9, ha="center", fontweight="bold")
    # umbrella
    ax.text(1.5, 0.55, "configuration inverted, like an umbrella turned inside out", fontsize=8, ha="left", color=PURPLE)
    ax = axs[1]; x = np.linspace(0, 10, 300)
    y = 1 + 3.2 * np.exp(-((x - 5) ** 2) / 1.2) - 0.0 * x
    y = y - 0.4 * (x > 5) * (1 - np.exp(-(x - 5) / 1.5))
    ax.plot(x, y, color=BLUE, lw=2.2); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("reaction coordinate", fontsize=8.5); ax.set_ylabel("energy", fontsize=8.5)
    ax.text(5, 4.35, "T.S.", ha="center", fontsize=8.5, color=RED); ax.text(1, 1.35, "R–X + Nu⁻", fontsize=8); ax.text(8.3, 0.95, "R–Nu + X⁻", fontsize=8, ha="center")
    ax.set_ylim(0, 5); ax.spines[["top", "right"]].set_visible(False); ax.set_title("single peak", fontsize=9)
    fig.tight_layout(); return save(fig, path)


def sn1(path):
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.6), gridspec_kw={"width_ratios": [1.5, 1]})
    ax = axs[0]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
    ax.text(0.2, 2.5, "(CH₃)₃C–Br", fontsize=11, va="center")
    arr(ax, (2.0, 2.5), (3.0, 2.5), INK, 1.5); ax.text(2.5, 2.8, "slow", ha="center", fontsize=8, color=RED)
    ax.text(4.3, 2.5, "(CH₃)₃C⁺ + Br⁻", fontsize=11, va="center", bbox=dict(boxstyle="round", fc="#FFF2CC", ec=INK))
    ax.text(4.3, 1.8, "planar carbocation (sp²)", fontsize=7.5, color=GREY)
    arr(ax, (6.7, 2.5), (7.6, 2.5), INK, 1.5); ax.text(7.15, 2.8, "fast", ha="center", fontsize=8, color=GREEN)
    ax.text(7.8, 2.5, "+ OH⁻ → (CH₃)₃C–OH", fontsize=11, va="center")
    ax.text(5.0, 3.6, "SN1: two steps, rate = k[(CH₃)₃CBr]; racemisation", fontsize=9, ha="center", fontweight="bold")
    ax.text(0.2, 0.8, "Nu⁻ attacks planar C⁺ from either face → both enantiomers (≈ 50 : 50)", fontsize=8.5, color=PURPLE)
    ax = axs[1]; x = np.linspace(0, 10, 400)
    y = 1 + 3.0 * np.exp(-((x - 2.5) ** 2) / 0.7) + 1.2 * (1 / (1 + np.exp(-(x - 3.5) * 4))) * (1 / (1 + np.exp((x - 6.5) * 4))) + 1.4 * np.exp(-((x - 6.5) ** 2) / 0.6) - 0.8 * (1 / (1 + np.exp(-(x - 7.5) * 3)))
    ax.plot(x, y, color=BLUE, lw=2.2); ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel("reaction coordinate", fontsize=8.5); ax.set_ylabel("energy", fontsize=8.5)
    ax.text(2.5, 4.2, "T.S.₁ (slow)", ha="center", fontsize=8, color=RED); ax.text(5, 2.5, "R⁺", ha="center", fontsize=9, color=ORANGE)
    ax.set_ylim(0, 5.2); ax.spines[["top", "right"]].set_visible(False); ax.set_title("two peaks, carbocation valley", fontsize=9)
    fig.tight_layout(); return save(fig, path)


def chiral(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4), gridspec_kw={"width_ratios": [1, 1, 1.2]})
    def tet(ax, flip, title):
        ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.axis("off"); ax.set_aspect("equal")
        s = -1 if flip else 1
        pos = {"CH₃CH₂": (-1.2 * s, -0.9), "CH₃": (1.2 * s, -0.9), "Cl": (0, 1.3), "H": (0.0, -1.5)}
        ax.plot([0, -1.2 * s], [0, -0.9], color=INK, lw=2); ax.plot([0, 1.2 * s], [0, -0.9], color=INK, lw=2)
        ax.plot([0, 0], [0, 1.3], color=INK, lw=2)
        ax.fill([0, -0.1, 0.1], [0, -1.4, -1.4], color=INK)   # wedge to H
        ax.text(0, 0.0, "C*", ha="center", va="center", fontsize=11, fontweight="bold", bbox=dict(boxstyle="circle", fc="#FFF2CC", ec=INK))
        for k, (x, y) in pos.items(): ax.text(x * 1.12, y * 1.12 + (0.1 if k == "Cl" else 0), k, ha="center", va="center", fontsize=9.5, color=RED if k == "Cl" else INK)
        ax.set_title(title, fontsize=9.5, fontweight="bold")
    tet(axs[0], False, "enantiomer 1"); tet(axs[1], True, "enantiomer 2 (mirror image)")
    ax = axs[2]; ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 6)
    ax.text(0.2, 5.0, "Chiral centre: C bonded to four different\ngroups (H, Cl, CH₃, C₂H₅)", fontsize=8.5, va="top")
    ax.text(0.2, 3.3, "d / (+) and l / (–) rotate plane-polarised\nlight equally, in opposite directions", fontsize=8.5, va="top")
    ax.text(0.2, 1.7, "d + l (1 : 1) = racemic mixture (±),\noptically inactive", fontsize=8.5, va="top", color=PURPLE)
    fig.tight_layout(); return save(fig, path)


def classify(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.9)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.9)
    box(ax, 5.25, 3.5, 3.4, 0.55, "Halogen derivatives (R–X, Ar–X)", "#DDEBF7", 9.5, True)
    cols = [(1.7, "Alkyl halide\nsp³ C–X\n1° 2° 3°\nCH₃CH₂Br", "#E2EFDA"), (4.1, "Allylic\nC=C–C–X\nCH₂=CH–CH₂Br", "#FFF2CC"), (6.2, "Benzylic\nAr–C–X\nC₆H₅CH₂Cl", "#FCE4D6"), (8.3, "Vinylic / Aryl\nsp² C–X\nCH₂=CHCl, C₆H₅Cl", "#EDEDED")]
    for x, s, c in cols:
        box(ax, x, 1.55, 1.9, 1.5, s, c, 8.2); arr(ax, (5.25, 3.22), (x, 2.32), INK, 1.1)
    ax.text(5.25, 0.45, "by number of X:  mono (CH₃Cl) – di (CH₂Cl₂) – tri (CHCl₃) – tetra / poly (CCl₄)", ha="center", fontsize=9, color=GREY)
    ax.text(5.25, 0.1, "SN1/SN2 easy: alkyl, allylic, benzylic  |  difficult: vinyl and aryl (resonance, sp² carbon)", ha="center", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


def summary(path):
    fig, ax = plt.subplots(figsize=(10.5, 4.6)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.6)
    box(ax, 5.25, 2.3, 1.2, 0.6, "R–X", "#FFF2CC", 12, True)
    outs = [(1.4, 4.0, "R–OH\naq. KOH / Ag₂O"), (3.6, 4.2, "R–CN\nalc. KCN"), (5.9, 4.2, "R–NC\nAgCN"), (8.8, 4.0, "R–NH₂\nNH₃ (excess)"), (1.0, 2.3, "R–OR′\nR′ONa"), (9.4, 2.3, "alkene\nalc. KOH, Δ"),
            (1.4, 0.55, "R–MgX\nMg, dry ether"), (3.7, 0.4, "R–R\nNa, dry ether"), (6.2, 0.4, "R–H\nZn–Cu / alcohol"), (8.8, 0.55, "R–NO₂\nAgNO₂")]
    for x, y, s in outs: ax.plot([5.25, x], [2.3, y], color=INK, lw=1.2, zorder=0)
    for x, y, s in outs: box(ax, x, y, 1.9, 0.7, s, "#E2EFDA", 8)
    box(ax, 5.25, 2.3, 1.2, 0.6, "R–X", "#FFF2CC", 12, True)
    fig.tight_layout(); return save(fig, path)


ALL = dict(classify=classify, trends=trends, chiral=chiral, sn2=sn2, sn1=sn1, summary=summary)
