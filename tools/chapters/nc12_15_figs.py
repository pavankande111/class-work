"""Diagrams for Notes - Chemistry XII, Ch 15 Introduction to Polymer Chemistry."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def chains(path):
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.3))
    rng = np.random.RandomState(3)
    def wav(ax, x0, y, x1, c=BLUE, amp=0.07, n=60):
        x = np.linspace(x0, x1, n); ax.plot(x, y + amp * np.sin(x * 7), color=c, lw=1.5)
    ax = axs[0]; ax.axis("off"); ax.set_xlim(0, 4); ax.set_ylim(0, 4)
    for y in (0.7, 1.5, 2.3, 3.1): wav(ax, 0.2, y, 3.8)
    ax.set_title("(a) Linear\nPVC, HDPE, nylon", fontsize=9.5, fontweight="bold")
    ax = axs[1]; ax.axis("off"); ax.set_xlim(0, 4); ax.set_ylim(0, 4)
    ax.plot([0.2, 3.8], [2.0, 2.0], color=BLUE, lw=2)
    for x, up in [(0.7, 1), (1.3, -1), (1.9, 1), (2.5, -1), (3.1, 1)]:
        ax.plot([x, x + 0.25, x + 0.5], [2.0, 2.0 + up * 0.55, 2.0 + up * 1.1], color=ORANGE, lw=1.5)
        if x in (1.9,): ax.plot([x + 0.25, x + 0.6], [2.0 + up * 0.55, 2.0 + up * 0.35], color=ORANGE, lw=1.2)
    ax.set_title("(b) Branched\nLDPE", fontsize=9.5, fontweight="bold")
    ax = axs[2]; ax.axis("off"); ax.set_xlim(0, 4); ax.set_ylim(0, 4)
    ys = [0.7, 1.5, 2.3, 3.1]
    for y in ys: ax.plot([0.2, 3.8], [y, y], color=BLUE, lw=1.5)
    for x in (0.7, 1.6, 2.5, 3.3):
        for a, b in zip(ys[:-1], ys[1:]):
            if rng.rand() > 0.35: ax.plot([x, x], [a, b], color=RED, lw=1.8); ax.plot([x, x], [a, b], "o", color=RED, ms=3)
    ax.set_title("(c) Cross-linked / network\nbakelite, melamine, vulcanised rubber", fontsize=9.5, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def tree(path):
    fig, ax = plt.subplots(figsize=(10.5, 4.2)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(-0.1, 4.2)
    box(ax, 5.25, 3.85, 1.8, 0.5, "POLYMERS", "#FFF2CC", 10.5, True)
    cols = [(1.0, "Source", "Natural\nSynthetic\nSemisynthetic\n(rayon)"), (3.05, "Structure", "Linear\nBranched\nCross-linked"), (5.1, "Intermolecular\nforces", "Elastomers\nFibres\nThermoplastic\nThermosetting"),
            (7.15, "Mode of\npolymerisation", "Addition\nCondensation\nRing opening"), (9.2, "Monomers", "Homopolymer\nCopolymer"), (10.2, "", "")]
    for x, t, d in cols[:5]:
        ax.plot([5.25, x], [3.6, 3.05], color=INK, lw=1.1, zorder=0)
        box(ax, x, 2.75, 1.7, 0.6, t, "#DDEBF7", 8.2, True); box(ax, x, 1.45, 1.7, 1.8, d, "#E2EFDA", 8.3)
    ax.text(5.25, 0.2, "also classified by biodegradability: biodegradable (PHBV, nylon 2–nylon 6) / non-biodegradable (most synthetic polymers)", ha="center", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


def radical(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.3)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.3)
    box(ax, 1.6, 2.2, 3.0, 1.35, "1. INITIATION\ninitiator (benzoyl / acetyl peroxide)\n→ 2 R•\nR• + CH₂=CHY → R–CH₂–C•HY", "#FCE4D6", 8.3)
    box(ax, 5.25, 2.2, 3.0, 1.35, "2. PROPAGATION\nR–CH₂–C•HY + n CH₂=CHY\n→ R–(CH₂–CHY)ₙ–CH₂–C•HY\n(very rapid, long radical chain)", "#FFF2CC", 8.3)
    box(ax, 8.9, 2.2, 3.0, 1.35, "3. TERMINATION\nby combination of two radicals\n2 R(CH₂CHY)ₙCH₂C•HY\n→ R(CH₂CHY)ₙ₊₁(CHYCH₂)ₙ₊₁R", "#E2EFDA", 8.3)
    arr(ax, (3.15, 2.2), (3.7, 2.2), INK, 1.5); arr(ax, (6.8, 2.2), (7.35, 2.2), INK, 1.5)
    ax.text(5.25, 0.95, "Free-radical addition (chain-growth) polymerisation of vinyl monomers  –  Flory: initiation, propagation, termination", ha="center", fontsize=9, fontweight="bold")
    ax.text(5.25, 0.45, "Y = H (polythene), Cl (PVC), CN (acrilan), C₆H₅ (polystyrene); no small molecule is lost, so the repeat unit has the same composition as the monomer.", ha="center", fontsize=8.2, color=GREY)
    fig.tight_layout(); return save(fig, path)


def forces(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.2)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.2)
    items = [("Elastomers", "weak van der Waals\n+ a few cross-links\nstretch and recoil", "vulcanised rubber,\nBuna-S, Buna-N,\nneoprene", "#E2EFDA"),
             ("Fibres", "strong H-bonds /\ndipole–dipole; crystalline\nhigh tensile strength", "nylon 6,6,\nterylene, orlon", "#DDEBF7"),
             ("Thermoplastics", "intermediate forces;\nsoften on heating,\nharden on cooling (re-mouldable)", "polythene, polystyrene,\nPVC, PET", "#FFF2CC"),
             ("Thermosetting", "extensive covalent\ncross-links; set once,\ninfusible, cannot be remoulded", "bakelite, melamine\nand urea–formaldehyde\nresins", "#FCE4D6")]
    for i, (t, d, e, c) in enumerate(items):
        x = 1.35 + i * 2.65
        box(ax, x, 2.8, 2.35, 0.5, t, c, 10, True); box(ax, x, 1.75, 2.35, 1.35, d, c, 8.2); box(ax, x, 0.55, 2.35, 0.9, "e.g. " + e, "white", 7.6)
    fig.tight_layout(); return save(fig, path)


ALL = dict(chains=chains, tree=tree, radical=radical, forces=forces)
