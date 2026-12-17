"""Diagrams for Notes - Chemistry XII, Ch 13 Amines."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def classify(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.6)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.6)
    box(ax, 5.25, 3.25, 3.0, 0.55, "NH₃ → replace H by R / Ar", "#DDEBF7", 9.5, True)
    cols = [(1.6, "Primary 1°\nR–NH₂\nC₂H₅NH₂, C₆H₅NH₂\ngroup: amino", "#E2EFDA"), (4.4, "Secondary 2°\nR₂NH\n(CH₃)₂NH\ngroup: imino", "#FFF2CC"), (7.2, "Tertiary 3°\nR₃N\n(CH₃)₃N\ntertiary nitrogen", "#FCE4D6"), (9.4, "Quaternary\nsalt R₄N⁺X⁻", "#EDEDED")]
    for x, s, c in cols:
        w = 2.4 if x < 9 else 1.7
        box(ax, x, 1.7, w, 1.7, s, c, 8.5); arr(ax, (5.25, 2.97), (x, 2.55), INK, 1.1)
    ax.text(5.25, 0.5, "simple / symmetrical: groups on N same   |   mixed / unsymmetrical: groups different   |   aliphatic or aromatic (aryl on N)", ha="center", fontsize=8.5, color=GREY)
    ax.text(5.25, 0.15, "Amines are classified by the number of groups on N – isopropylamine is a 1° amine but isopropyl alcohol is a 2° alcohol.", ha="center", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


def basic(path):
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.5))
    ax = axs[0]
    n = ["NH₃", "CH₃NH₂", "(CH₃)₂NH", "(CH₃)₃N", "C₆H₅NH₂\n(aniline)"]; v = [4.75, 3.38, 3.27, 4.22, 9.38]
    ax.bar(n, v, color=[GREY, BLUE, BLUE, BLUE, ORANGE]); ax.set_title("pKb (lower = stronger base)", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 0.15, str(y), ha="center", fontsize=8.5)
    ax.set_ylim(0, 11); ax.tick_params(axis="x", labelsize=8)
    ax = axs[1]
    n = ["n-butylamine\n(1°, 350.8)", "diethylamine\n(2°, 329.3)", "ethyldimethylamine\n(3°, 310.5)", "n-butanol\n(390.3)", "propionic acid\n(414.4)"]; v = [350.8, 329.3, 310.5, 390.3, 414.4]
    ax.bar(n, v, color=[BLUE, BLUE, BLUE, ORANGE, GREEN]); ax.set_title("b.p. (K), M ≈ 73–74", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 4, str(y), ha="center", fontsize=8)
    ax.set_ylim(250, 440); ax.tick_params(axis="x", labelsize=6.8)
    for a in axs: a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def hub(path, centre, outs):
    fig, ax = plt.subplots(figsize=(10.5, 4.6)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(-0.1, 4.7)
    for x, y, s in outs: ax.plot([5.25, x], [2.3, y], color=INK, lw=1.2, zorder=0)
    for x, y, s in outs: box(ax, x, y, 2.0, 0.78, s, "#E2EFDA", 7.6)
    box(ax, 5.25, 2.3, 1.8, 0.7, centre, "#FFF2CC", 10.5, True)
    fig.tight_layout(); return save(fig, path)


def prep(path):
    return hub(path, "R–NH₂ (1°)", [(1.2, 4.1, "R–X + NH₃ (excess)\nammonolysis"), (3.6, 4.2, "R–NO₂\nSn/HCl or H₂/Ni"), (6.9, 4.2, "R–C≡N\nNa/C₂H₅OH (Mendius)"), (9.3, 4.1, "R–CONH₂\nLiAlH₄  (same C)"),
        (1.0, 2.3, "phthalimide + KOH,\nR–X, NaOH(aq) (Gabriel)"), (9.5, 2.3, "R–CONH₂ + Br₂ + KOH\nHofmann: one C less"),
        (2.5, 0.5, "Ar–NO₂ → Ar–NH₂\nSn/HCl"), (7.8, 0.5, "step up: RBr → RCN → RCH₂NH₂\nstep down: Hofmann")])


def diazo(path):
    return hub(path, "Ar–N₂⁺Cl⁻", [(1.2, 4.1, "Ar–Cl / Ar–Br\nCuCl/HCl, CuBr/HBr (Sandmeyer)"), (3.6, 4.2, "Ar–CN\nCuCN/KCN"), (6.9, 4.2, "Ar–I\nKI"), (9.3, 4.1, "Ar–F\nHBF₄, then Δ"),
        (1.0, 2.3, "Ar–H\nH₃PO₂ or C₂H₅OH"), (9.5, 2.3, "Ar–NO₂\nNaNO₂ / Cu, Δ"),
        (2.5, 0.5, "Ar–OH\nH₂O, 283 K"), (7.8, 0.5, "azo dye Ar–N=N–Ar′OH/NH₂\ncoupling (phenol, aniline)")])


ALL = dict(classify=classify, basic=basic, prep=prep, diazo=diazo)
