"""Diagrams for Notes - Chemistry XII, Ch 14 Biomolecules."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def classify(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.9)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.9)
    box(ax, 5.25, 3.5, 3.4, 0.55, "Carbohydrates  Cₓ(H₂O)ᵧ", "#FFF2CC", 10, True)
    cols = [(1.7, "Monosaccharides\n(1 unit, no hydrolysis)\naldoses: glucose, galactose\nketoses: fructose", "#E2EFDA"),
            (5.25, "Oligosaccharides\n(2–10 units)\ndisaccharides: sucrose,\nmaltose, lactose", "#DDEBF7"),
            (8.8, "Polysaccharides\n(many units)\nstarch, cellulose,\nglycogen", "#FCE4D6")]
    for x, s, c in cols:
        ax.plot([5.25, x], [3.22, 2.55], color=INK, lw=1.2, zorder=0); box(ax, x, 1.85, 3.1, 1.4, s, c, 8.8)
    ax.text(5.25, 0.75, "Hydrolysis:  sucrose → glucose + fructose     maltose → 2 glucose     lactose → galactose + glucose     starch / cellulose → many glucose", ha="center", fontsize=8, color=GREY)
    ax.text(5.25, 0.3, "Reducing sugars (free hemiacetal –OH at C-1): glucose, fructose, maltose, lactose.   Non-reducing: sucrose, starch.", ha="center", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


def _ring(ax, cx, cy, labels, title, anomer_up):
    # pyranose Haworth: O at back right, C1 right, C2 front right, C3 front left, C4 left, C5 back left
    pts = {"O": (cx + 0.55, cy + 0.45), "C1": (cx + 1.05, cy), "C2": (cx + 0.55, cy - 0.5), "C3": (cx - 0.55, cy - 0.5), "C4": (cx - 1.05, cy), "C5": (cx - 0.55, cy + 0.45)}
    order = ["O", "C1", "C2", "C3", "C4", "C5"]
    xs = [pts[k][0] for k in order] + [pts["O"][0]]; ys = [pts[k][1] for k in order] + [pts["O"][1]]
    ax.plot(xs, ys, color=INK, lw=1.8, zorder=2)
    ax.plot([cx - 0.55, cx + 0.55], [cy - 0.5, cy - 0.5], color=INK, lw=4.0, zorder=2, solid_capstyle="butt")   # bold front edge
    ax.text(*pts["O"], "O", ha="center", va="center", fontsize=9, fontweight="bold", bbox=dict(fc="white", ec="none", pad=0.5), zorder=3)
    for k, (x, y) in pts.items():
        if k != "O": ax.text(x + (0.17 if k == "C1" else -0.17 if k in ("C4",) else 0), y + (0.0 if k in ("C1", "C4") else 0.0), "", fontsize=6)
    for k, (up, s) in labels.items():
        x, y = pts[k]; d = 0.62 if up else -0.62
        ax.plot([x, x], [y, y + d * 0.8], color=INK, lw=1.2, zorder=1)
        ax.text(x, y + d, s, ha="center", va="center", fontsize=8.6, color=RED if s.startswith("OH") and k == "C1" else INK, fontweight="bold" if k == "C1" else "normal")
    for k in ["C1", "C2", "C3", "C4", "C5"]:
        x, y = pts[k]; dx = 0.2 if k == "C1" else -0.2 if k == "C4" else 0.0
        ax.text(x + dx * 0.9 + (0.16 if k in ('C2','C5') else 0), y - (0.18 if k in ("C2", "C3") else 0) + (0.18 if k == "C5" else 0), k[1], fontsize=6.5, color=GREY, ha="center", va="center")
    ax.text(cx, cy + 1.95, title, ha="center", fontsize=9.5, fontweight="bold")


def haworth(path):
    fig, ax = plt.subplots(figsize=(10.5, 4.3)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 4.3); ax.set_aspect("equal")
    base = {"C2": (False, "OH"), "C3": (True, "OH"), "C4": (False, "OH"), "C5": (True, "CH₂OH")}
    _ring(ax, 1.7, 1.9, {**base, "C1": (False, "OH")}, "α-D-(+)-glucopyranose", False)
    _ring(ax, 5.2, 1.9, {**base, "C1": (True, "OH")}, "β-D-(+)-glucopyranose", True)
    ax.text(8.55, 3.3, "α : C-1 OH is trans to CH₂OH\n(down in Haworth)", ha="center", fontsize=8.5, color=BLUE)
    ax.text(8.55, 2.5, "β : C-1 OH is cis to CH₂OH\n(up in Haworth)", ha="center", fontsize=8.5, color=GREEN)
    ax.text(8.55, 1.3, "α ⇌ β through the open-chain\naldehyde: mutarotation\n(+112° and +19° → +52.7°)", ha="center", fontsize=8.5, color=RED)
    ax.text(3.45, 0.2, "same configuration at C-2…C-5; the two forms (anomers) differ only at the anomeric carbon C-1", ha="center", fontsize=8, color=GREY)
    fig.tight_layout(); return save(fig, path)


def zwitter(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.2)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.2)
    box(ax, 1.6, 1.7, 2.8, 1.5, "CH₃–CH–COOH\n        |\n      NH₃⁺\nCation (acidic, pH < 2)", "#FCE4D6", 9)
    box(ax, 5.25, 1.7, 2.8, 1.5, "CH₃–CH–COO⁻\n        |\n      NH₃⁺\nZwitter ion (pH ≈ 6)", "#E2EFDA", 9, True)
    box(ax, 8.9, 1.7, 2.8, 1.5, "CH₃–CH–COO⁻\n        |\n      NH₂\nAnion (basic, pH > 10)", "#DDEBF7", 9)
    arr(ax, (3.05, 1.95), (3.8, 1.95), BLUE, 1.5); arr(ax, (3.8, 1.5), (3.05, 1.5), RED, 1.5)
    arr(ax, (6.7, 1.95), (7.45, 1.95), BLUE, 1.5); arr(ax, (7.45, 1.5), (6.7, 1.5), RED, 1.5)
    ax.text(3.42, 2.2, "OH⁻", ha="center", fontsize=8.5, color=BLUE); ax.text(3.42, 1.2, "H⁺", ha="center", fontsize=8.5, color=RED)
    ax.text(7.07, 2.2, "OH⁻", ha="center", fontsize=8.5, color=BLUE); ax.text(7.07, 1.2, "H⁺", ha="center", fontsize=8.5, color=RED)
    ax.text(5.25, 0.45, "At the isoelectric point the amino acid is neutral overall (net charge zero) and least soluble; it migrates to neither electrode.", ha="center", fontsize=8.5, color=GREY)
    ax.text(5.25, 2.85, "Alanine in aqueous solution", ha="center", fontsize=10, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def levels(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.9)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.9)
    items = [("Primary", "sequence of α-amino\nacids joined by\npeptide bonds\n(Ala–Gly–Ser–…)", "covalent\namide bond", "#FCE4D6"),
             ("Secondary", "α-helix or\nβ-pleated sheet", "H-bonds N–H···O=C\nbetween backbone", "#FFF2CC"),
             ("Tertiary", "3-D folding of the\nwhole chain\n(globular / fibrous)", "H-bond, ionic, London,\ndipole; –S–S– (covalent)", "#E2EFDA"),
             ("Quaternary", "two or more chains\n(subunits) together\ne.g. haemoglobin", "same non-covalent\nforces between subunits", "#DDEBF7")]
    for i, (t, d, f, c) in enumerate(items):
        x = 1.3 + i * 2.65
        box(ax, x, 3.45, 2.3, 0.5, t, c, 10, True); box(ax, x, 2.2, 2.3, 1.6, d, c, 8.6); box(ax, x, 0.7, 2.3, 0.95, "stabilised by:\n" + f, "white", 7.8)
        if i < 3: arr(ax, (x + 1.2, 3.45), (x + 1.45, 3.45), INK, 1.4)
    fig.tight_layout(); return save(fig, path)


def pairs(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.6)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.6)
    def pair(x0, a, b, n, col, title):
        box(ax, x0, 2.1, 1.1, 0.9, a, col[0], 12, True); box(ax, x0 + 3.0, 2.1, 1.1, 0.9, b, col[1], 12, True)
        ys = np.linspace(1.85, 2.35, n)
        for y in ys: ax.plot([x0 + 0.55, x0 + 2.45], [y, y], color=RED, lw=1.8, ls=(0, (2, 2)), zorder=1)
        ax.text(x0 + 1.5, 2.85, f"{n} H-bonds", ha="center", fontsize=9, color=RED, fontweight="bold")
        ax.text(x0 + 1.5, 1.1, title, ha="center", fontsize=8.7)
    pair(1.2, "A", "T", 2, ("#DDEBF7", "#FCE4D6"), "Adenine (purine) = Thymine (pyrimidine)")
    pair(6.0, "G", "C", 3, ("#DDEBF7", "#FCE4D6"), "Guanine (purine) ≡ Cytosine (pyrimidine)")
    ax.text(5.25, 3.35, "Complementary base pairing in DNA – always one purine with one pyrimidine", ha="center", fontsize=10, fontweight="bold")
    ax.text(5.25, 0.5, "In RNA thymine is replaced by uracil, so A pairs with U.   Strands run antiparallel: 5′→3′ against 3′→5′.   5′-ACGTAC-3′ pairs with 3′-TGCATG-5′.", ha="center", fontsize=8.2, color=GREY)
    fig.tight_layout(); return save(fig, path)


def nucleo(path):
    fig, ax = plt.subplots(figsize=(10.5, 2.6)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 2.6)
    box(ax, 1.0, 1.5, 1.8, 0.95, "Sugar\nD-ribose (RNA)\n2-deoxy-D-ribose (DNA)", "#FFF2CC", 7.6)
    box(ax, 3.3, 1.5, 1.8, 0.95, "Base\nA, G (purines)\nC, T, U (pyrimidines)", "#DDEBF7", 7.6)
    box(ax, 5.7, 1.5, 1.7, 0.95, "NUCLEOSIDE\nsugar + base", "#E2EFDA", 8.5, True)
    box(ax, 7.6, 1.5, 1.4, 0.95, "Phosphate\nH₃PO₄", "#FCE4D6", 8.5)
    box(ax, 9.7, 1.5, 1.7, 0.95, "NUCLEOTIDE\nAMP, dCMP", "#E2EFDA", 8.5, True)
    ax.text(2.15, 1.5, "+", fontsize=16, ha="center", va="center"); ax.text(4.52, 1.5, "→", fontsize=16, ha="center", va="center")
    ax.text(6.7, 1.5, "+", fontsize=16, ha="center", va="center"); ax.text(8.5, 1.5, "→", fontsize=16, ha="center", va="center")
    ax.text(4.52, 2.15, "N-glycosidic bond\nC-1′ to N", ha="center", fontsize=7.5, color=BLUE)
    ax.text(8.5, 2.15, "ester at 5′-OH", ha="center", fontsize=7.5, color=BLUE)
    ax.text(5.25, 0.45, "Polynucleotide: 3′–OH of one nucleotide + 5′-phosphate of the next = phosphodiester link;  one end 5′ (free phosphate), other end 3′ (free –OH).", ha="center", fontsize=8, color=RED)
    fig.tight_layout(); return save(fig, path)


ALL = dict(classify=classify, haworth=haworth, zwitter=zwitter, levels=levels, pairs=pairs, nucleo=nucleo)
