"""Diagrams for Notes - Chemistry XII, Ch 12 Aldehydes, Ketones and Carboxylic Acids."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)
def atom(ax, x, y, s, fc, r=0.3, fs=9, bold=False):
    ax.add_patch(plt.Circle((x, y), r, fc=fc, ec=INK, lw=1, zorder=3)); ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", zorder=4)
def bond(ax, p, q, **k): ax.plot([p[0], q[0]], [p[1], q[1]], color=k.get("c", INK), lw=k.get("lw", 1.6), zorder=1, ls=k.get("ls", "-"))


def bp(path):
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.5), gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axs[0]; n = ["butane", "ethyl methyl\nether", "propanal", "propanone", "propan-1-ol", "acetic\nacid"]; v = [272, 281, 322, 329, 370, 391]
    ax.bar(n, v, color=[GREY, GREY, BLUE, BLUE, ORANGE, GREEN]); ax.set_title("M ≈ 58–60: b.p. (K) rises with intermolecular force", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 5, str(y), ha="center", fontsize=8)
    ax.set_ylim(0, 450); ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
    ax = axs[1]; ax.axis("off"); ax.set_xlim(-0.6, 6.6); ax.set_ylim(0, 3.5); ax.set_aspect("equal")
    ax.set_title("Dimer of acetic acid (two H-bonds)", fontsize=9.5, fontweight="bold")
    for (cx, sgn) in [(1.0, 1), (5.0, -1)]:
        atom(ax, cx, 1.75, "C", "#EDEDED", 0.28)
        atom(ax, cx + sgn * 0.9, 2.7, "O", "#FCE4D6", 0.3); atom(ax, cx + sgn * 0.9, 0.8, "O", "#DDEBF7", 0.3)
        bond(ax, (cx, 1.75), (cx + sgn * 0.9, 2.7)); bond(ax, (cx, 1.75), (cx + sgn * 0.9, 0.8))
        atom(ax, cx - sgn * 0.8, 1.75, "CH₃", "#FFF2CC", 0.36, 7.5); bond(ax, (cx, 1.75), (cx - sgn * 0.8, 1.75))
    ax.text(3.0, 2.95, "O···H–O", ha="center", fontsize=8, color=RED); ax.text(3.0, 0.45, "O–H···O", ha="center", fontsize=8, color=RED)
    ax.plot([1.9, 4.1], [2.7, 2.7], color=RED, ls="--", lw=1.5); ax.plot([1.9, 4.1], [0.8, 0.8], color=RED, ls="--", lw=1.5)
    fig.tight_layout(); return save(fig, path)


def carbonyl(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.4)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.4)
    ax.text(0.2, 3.1, "Carbonyl group: C δ⁺ = O δ⁻  (electrophilic carbon)", fontsize=9.5, fontweight="bold")
    atom(ax, 1.8, 1.6, "C", "#EDEDED", 0.3, 10, True); atom(ax, 1.8, 2.5, "O", "#FCE4D6", 0.3, 10, True)
    ax.plot([1.74, 1.74], [1.9, 2.2], color=INK, lw=1.5); ax.plot([1.86, 1.86], [1.9, 2.2], color=INK, lw=1.5)
    atom(ax, 1.0, 1.1, "R", "#FFF2CC", 0.25); atom(ax, 2.6, 1.1, "R′/H", "#FFF2CC", 0.3, 7.5)
    bond(ax, (1.8, 1.6), (1.0, 1.1)); bond(ax, (1.8, 1.6), (2.6, 1.1))
    ax.text(2.25, 2.55, "δ⁻", color=RED, fontsize=9); ax.text(2.1, 1.7, "δ⁺", color=BLUE, fontsize=9)
    ax.annotate("Nu⁻", xy=(1.55, 1.75), xytext=(0.2, 2.5), fontsize=10, color=RED, arrowprops=dict(arrowstyle="->", color=RED, lw=1.6))
    arr(ax, (3.2, 1.7), (4.0, 1.7), INK, 1.5)
    atom(ax, 5.2, 1.6, "C", "#EDEDED", 0.3, 10, True); atom(ax, 5.2, 2.5, "O⁻", "#FCE4D6", 0.32, 8.5, True)
    bond(ax, (5.2, 1.6), (5.2, 2.5)); atom(ax, 4.4, 1.1, "R", "#FFF2CC", 0.25); atom(ax, 6.0, 1.1, "R′/H", "#FFF2CC", 0.3, 7.5); atom(ax, 5.2, 0.7, "Nu", "#E2EFDA", 0.3, 8)
    bond(ax, (5.2, 1.6), (4.4, 1.1)); bond(ax, (5.2, 1.6), (6.0, 1.1)); bond(ax, (5.2, 1.6), (5.2, 0.7))
    ax.text(5.2, 0.15, "tetrahedral sp³ alkoxide", ha="center", fontsize=8, color=GREY)
    arr(ax, (6.6, 1.7), (7.3, 1.7), INK, 1.5); ax.text(6.95, 1.95, "H⁺", ha="center", fontsize=8.5)
    ax.text(8.5, 1.7, "R–C(OH)(R′)–Nu\nproduct", ha="center", va="center", fontsize=9.5, bbox=dict(boxstyle="round", fc="#E2EFDA", ec=INK))
    ax.text(5.25, 3.1, "", fontsize=8)
    ax.text(10.4, 0.35, "Aldehydes > ketones: less +I donation, less steric hindrance", ha="right", fontsize=8.5, color=PURPLE)
    fig.tight_layout(); return save(fig, path)


def pka(path):
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.4))
    ax = axs[0]; n = ["alcohol\nR–OH", "phenol\nAr–OH", "carboxylic\nacid"]; v = [16, 10, 4.5]
    ax.bar(n, v, color=[GREY, ORANGE, GREEN]); ax.set_title("pKa: lower = stronger acid", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 0.3, str(y), ha="center", fontsize=8.5)
    ax.set_ylim(0, 19)
    ax = axs[1]; n = ["CH₃COOH", "ICH₂COOH", "BrCH₂COOH", "ClCH₂COOH", "FCH₂COOH", "Cl₂CHCOOH", "Cl₃CCOOH"]; v = [4.76, 3.18, 2.90, 2.86, 2.56, 1.26, 0.6]
    ax.bar(n, v, color=[GREY] + [BLUE] * 4 + [PURPLE] * 2); ax.set_title("pKa: –I effect strengthens the acid", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 0.1, str(y), ha="center", fontsize=8)
    ax.set_ylim(0, 5.6); ax.tick_params(axis="x", labelsize=7, rotation=30)
    for a in axs: a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def hub(path, centre, outs):
    fig, ax = plt.subplots(figsize=(10.5, 4.6)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(-0.1, 4.7)
    for x, y, s in outs: ax.plot([5.25, x], [2.3, y], color=INK, lw=1.2, zorder=0)
    for x, y, s in outs: box(ax, x, y, 2.0, 0.78, s, "#E2EFDA", 7.6)
    box(ax, 5.25, 2.3, 1.8, 0.7, centre, "#FFF2CC", 10.5, True)
    fig.tight_layout(); return save(fig, path)


def aldmap(path):
    return hub(path, "R–CO–R′ / R–CHO", [(1.2, 4.1, "cyanohydrin\nHCN"), (3.6, 4.2, "bisulfite adduct\nNaHSO₃"), (6.9, 4.2, "hemiacetal → acetal\nR″OH, dry HCl"), (9.3, 4.1, "alcohol\nGrignard / H₂ / LiAlH₄"),
        (1.0, 2.3, "oxime, hydrazone, 2,4-DNP\nNH₂–Z, –H₂O"), (9.5, 2.3, "aldol (α-H)\ndil. NaOH"),
        (1.2, 0.5, "CH₂ (alkane)\nZn–Hg/HCl or N₂H₄/KOH"), (3.8, 0.4, "Cannizzaro (no α-H)\nconc. NaOH"), (6.9, 0.4, "haloform: CH₃CO–\nI₂ / NaOH → CHI₃"), (9.3, 0.5, "acid (CHO only)\nTollens, Fehling, K₂Cr₂O₇")])


def acidmap(path):
    return hub(path, "R–COOH", [(1.2, 4.1, "salt + H₂\nNa / NaOH / NaHCO₃ (CO₂)"), (3.6, 4.2, "acyl chloride\nSOCl₂ / PCl₅ / PCl₃"), (6.9, 4.2, "ester\nR′OH, H⁺"), (9.3, 4.1, "amide\nNH₃, then Δ"),
        (1.0, 2.3, "anhydride\nP₂O₅, Δ"), (9.5, 2.3, "R–CH₂OH\nLiAlH₄ or B₂H₆"),
        (1.2, 0.5, "R–H (–1 C)\nsoda lime, Δ"), (4.5, 0.4, "acid chloride + RCOONa\n→ anhydride"), (8.0, 0.4, "ammonium salt\nNH₃ (cold)")])


ALL = dict(bp=bp, carbonyl=carbonyl, pka=pka, aldmap=aldmap, acidmap=acidmap)
