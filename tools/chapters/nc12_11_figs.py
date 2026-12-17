"""Diagrams for Notes - Chemistry XII, Ch 11 Alcohols, Phenols and Ethers."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def classify(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.9)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.9)
    box(ax, 5.25, 3.55, 4.4, 0.55, "Hydroxy compounds and ethers", "#DDEBF7", 9.5, True)
    cols = [(1.3, "1° alcohol\nR–CH₂–OH\nCH₃CH₂OH", "#E2EFDA"), (3.2, "2° alcohol\nR₂CH–OH\n(CH₃)₂CHOH", "#E2EFDA"), (5.1, "3° alcohol\nR₃C–OH\n(CH₃)₃COH", "#E2EFDA"),
            (7.0, "Phenol\nOH on sp² C\nof benzene ring", "#FCE4D6"), (9.0, "Ether R–O–R′\nsymmetric CH₃OCH₃\nmixed CH₃OC₂H₅", "#FFF2CC")]
    for x, s, c in cols:
        box(ax, x, 1.9, 1.75, 1.5, s, c, 8.2); arr(ax, (5.25, 3.27), (x, 2.67), INK, 1.1)
    ax.text(5.25, 0.75, "by number of –OH: mono (ethanol) – di (ethane-1,2-diol, glycol) – tri (propane-1,2,3-triol, glycerol) – polyhydric", ha="center", fontsize=8.5, color=GREY)
    ax.text(5.25, 0.3, "Allylic / benzylic alcohols: the sp³ C–OH carbon is attached to C=C / benzene ring.  Vinylic alcohol: –OH on C=C.", ha="center", fontsize=8.5, color=GREY)
    fig.tight_layout(); return save(fig, path)


def bp(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
    ax = axs[0]; n = ["n-butyl", "isobutyl", "sec-butyl", "tert-butyl"]; v = [118, 108, 99.5, 83]
    ax.bar(n, v, color=BLUE); ax.set_title("Butanols b.p. (°C): branching ↓", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 2, str(y), ha="center", fontsize=8)
    ax.set_ylim(0, 140); ax.tick_params(axis="x", labelsize=8)
    ax = axs[1]; n = ["n-heptane\n(alkane)", "methyl n-pentyl\nether", "n-hexyl\nalcohol"]; v = [371, 373, 430]
    ax.bar(n, v, color=[GREY, ORANGE, GREEN]); ax.set_title("M ≈ 100–102: b.p. (K)", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 5, str(y), ha="center", fontsize=8)
    ax.set_ylim(0, 500); ax.tick_params(axis="x", labelsize=7.5)
    ax = axs[2]; n = ["o-nitro-\nphenol", "p-nitro-\nphenol"]; v = [0.2, 1.7]
    ax.bar(n, v, color=[ORANGE, PURPLE]); ax.set_title("Solubility in water (g/100 g)", fontsize=9.5, fontweight="bold")
    for i, y in enumerate(v): ax.text(i, y + 0.04, str(y), ha="center", fontsize=8)
    ax.text(0.5, 1.95, "o: intramolecular H-bond\np: H-bonds with water", ha="center", fontsize=7.5, color=GREY); ax.set_ylim(0, 2.4)
    for a in axs: a.spines[["top", "right"]].set_visible(False); a.tick_params(labelsize=8.5)
    fig.tight_layout(); return save(fig, path)


def hub(path, centre, outs, size=(10.5, 4.6)):
    fig, ax = plt.subplots(figsize=size); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(-0.1, 4.7)
    for x, y, s in outs: ax.plot([5.25, x], [2.3, y], color=INK, lw=1.2, zorder=0)
    for x, y, s in outs: box(ax, x, y, 2.0, 0.78, s, "#E2EFDA", 7.8)
    box(ax, 5.25, 2.3, 1.5, 0.7, centre, "#FFF2CC", 11, True)
    fig.tight_layout(); return save(fig, path)


def alcmap(path):
    return hub(path, "R–OH", [(1.2, 4.1, "alkoxide + H₂\nNa / K"), (3.6, 4.2, "R–X\nHX / PCl₅ / SOCl₂"), (6.9, 4.2, "alkene\nconc. H₂SO₄, 443 K"), (9.3, 4.1, "ether R–O–R\nconc. H₂SO₄, 413 K"),
                              (1.0, 2.3, "ester\nR′COOH / H⁺"), (9.5, 2.3, "aldehyde (1°)\nPCC or Cu, 573 K"),
                              (1.2, 0.5, "ketone (2°)\nCrO₃ or Cu, 573 K"), (3.8, 0.4, "carboxylic acid (1°)\nKMnO₄ / K₂Cr₂O₇"), (6.9, 0.4, "3°: dehydrates with Cu;\nC–C cleavage, strong [O]"), (9.3, 0.5, "R–OCOR′\nacid chloride / anhydride")])


def phenmap(path):
    return hub(path, "Phenol", [(1.2, 4.1, "phenoxide\nNaOH (not NaHCO₃)"), (3.6, 4.2, "2,4,6-tribromophenol\nBr₂ / H₂O"), (6.9, 4.2, "o- + p-nitrophenol\ndil. HNO₃, low T"), (9.3, 4.1, "picric acid\nconc. HNO₃ / H₂SO₄"),
                                (1.0, 2.3, "ester\nacid chloride / anhydride"), (9.5, 2.3, "salicylaldehyde\nCHCl₃, aq. NaOH (Reimer–Tiemann)"),
                                (1.2, 0.5, "benzene\nZn dust, Δ"), (3.8, 0.4, "cyclohexanol\nH₂ / Ni, 433 K"), (6.9, 0.4, "p-benzoquinone\nCrO₃ or Na₂Cr₂O₇/H₂SO₄"), (9.3, 0.5, "salicylic acid\nCO₂, 398 K, 6 atm (Kolbe)")])


def acid(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.2)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.2)
    names = ["(CH₃)₃C–OH", "CH₃CH₂–OH", "C₆H₅–OH", "p-NO₂C₆H₄–OH"]; cols = ["#EDEDED", "#E2EFDA", "#FFF2CC", "#FCE4D6"]
    notes = ["three +I groups\ndestabilise RO⁻", "one +I group\ndestabilises RO⁻", "phenoxide: charge\ndelocalised (5 structures)", "6 structures; charge on\nnitro O as well"]
    for i, (n, c, t) in enumerate(zip(names, cols, notes)):
        x = 1.5 + i * 2.5; box(ax, x, 1.7, 2.1, 0.7, n, c, 10, True); ax.text(x, 0.85, t, ha="center", va="center", fontsize=8, color=GREY)
        if i < 3: arr(ax, (x + 1.1, 1.7), (x + 1.4, 1.7), RED, 1.6)
    ax.text(5.25, 2.85, "Acid strength increases →", ha="center", fontsize=10, fontweight="bold", color=RED)
    fig.tight_layout(); return save(fig, path)


ALL = dict(classify=classify, bp=bp, acid=acid, alcmap=alcmap, phenmap=phenmap)
