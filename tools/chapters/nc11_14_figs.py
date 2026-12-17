"""Diagrams for Notes – Chemistry XI, Ch 14 Basic Principles of Organic Chemistry."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Polygon, FancyArrowPatch
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def classify(path):
    fig, ax = plt.subplots(figsize=(10, 4.2)); ax.axis("off"); ax.set_xlim(0, 10.8); ax.set_ylim(0, 4.2)
    def b(x, y, w, s, fc): ax.add_patch(plt.Rectangle((x - w / 2, y - 0.25), w, 0.5, fc=fc, ec=INK, lw=1.2)); ax.text(x, y, s, ha="center", va="center", fontsize=8)
    def l(x1, y1, x2, y2): ax.plot([x1, x2], [y1 - 0.25, y2 + 0.25], color=INK, lw=1)
    b(5, 3.9, 2.4, "Organic compounds", "#DDEBF7")
    b(2.3, 3.0, 2.6, "Acyclic / aliphatic\n(open chain)", "#E2EFDA"); b(7.2, 3.0, 2.6, "Cyclic (closed chain)", "#E2EFDA"); l(5, 3.9, 2.3, 3.0); l(5, 3.9, 7.2, 3.0)
    b(5.6, 2.1, 2.2, "Homocyclic\n(carbocyclic)", "#FFF2CC"); b(8.9, 2.1, 1.9, "Heterocyclic", "#FFF2CC"); l(7.2, 3.0, 5.6, 2.1); l(7.2, 3.0, 8.9, 2.1)
    b(4.2, 1.2, 1.5, "Alicyclic", "#FCE4EC"); b(6.3, 1.2, 1.5, "Aromatic", "#FCE4EC"); l(5.6, 2.1, 4.2, 1.2); l(5.6, 2.1, 6.3, 1.2)
    b(8.2, 1.2, 1.6, "Aromatic\n(furan, pyridine)", "#FBE5D6"); b(9.95, 1.2, 1.4, "Non-aromatic\n(THF)", "#FBE5D6"); l(8.9, 2.1, 8.2, 1.2); l(8.9, 2.1, 9.95, 1.2)
    b(5.4, 0.35, 1.7, "benzenoid", "#F2F2F2"); b(7.3, 0.35, 1.9, "non-benzenoid", "#F2F2F2"); l(6.3, 1.2, 5.4, 0.35); l(6.3, 1.2, 7.3, 0.35)
    ax.text(2.3, 2.2, "straight chain:\nCH₃CH₂CH₃\nbranched: isobutane", ha="center", fontsize=8, color=GREY)
    return save(fig, path)


def projections(path):
    fig, axs = plt.subplots(1, 4, figsize=(11, 2.9))
    for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-1.8, 1.8); a.set_ylim(-1.8, 2.0)
    # wedge formula of CH(Cl)(Br)F-like (CHBrClF)
    a = axs[0]; a.text(0, 0, "C", ha="center", va="center", fontsize=12, weight="bold")
    a.plot([0, 0], [0.2, 1.0], color=INK, lw=2); a.text(0, 1.2, "Br", ha="center", fontsize=10)
    a.plot([0, -0.9], [-0.2, -0.6], color=INK, lw=2); a.text(-1.15, -0.7, "H", ha="center", fontsize=10)
    a.add_patch(Polygon([(0.15, -0.05), (1.0, 0.3), (1.0, -0.1)], fc=INK)); a.text(1.3, 0.1, "Cl", ha="center", fontsize=10)
    for i in range(6): a.plot([0.1 - 0.12 * 0 + (-0.1 + 0.07 * i) * 0, 0], [0, 0], alpha=0)
    for i in range(1, 6): a.plot([0.05 - 0.12 * i / 2 * 0 + 0.0, 0.0], [-0.3 - 0.0, -0.3], alpha=0)
    a.plot([0.1, 0.7], [-0.2, -0.9], color=INK, lw=2, ls=(0, (1, 1))); a.text(0.9, -1.1, "F", ha="center", fontsize=10); a.set_title("Wedge formula\n(solid = toward viewer,\ndashed = away)", fontsize=8)
    # Fischer
    a = axs[1]; a.plot([-0.9, 0.9], [0, 0], color=INK, lw=2); a.plot([0, 0], [-1.1, 1.1], color=INK, lw=2)
    for (x, y, t) in ((0, 1.3, "COOH"), (0, -1.35, "CH₃"), (-1.15, 0, "H"), (1.2, 0, "OH")): a.text(x, y, t, ha="center", va="center", fontsize=10)
    a.set_title("Fischer projection\n(horizontal: toward viewer,\nvertical: away)", fontsize=8)
    # Newman
    a = axs[2]; a.add_patch(Circle((0, 0), 0.7, fc="none", ec=INK, lw=2))
    for ang in (90, 210, 330): c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang)); a.plot([0, 0.7 * c * 0], [0, 0], alpha=0); a.plot([0, 0.7 * c], [0, 0.7 * s], color=INK, lw=2); a.text(1.0 * c * 1.0, 1.0 * s, "H", ha="center", va="center", fontsize=9)
    for ang in (30, 150, 270): c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang)); a.plot([0.7 * c, 1.15 * c], [0.7 * s, 1.15 * s], color=INK, lw=2); a.text(1.35 * c, 1.35 * s, "H", ha="center", va="center", fontsize=9)
    a.set_title("Newman projection of ethane\n(front C = centre point,\nrear C = circle)", fontsize=8)
    # Sawhorse
    a = axs[3]; a.plot([-0.5, 0.5], [-0.7, 0.7], color=INK, lw=2.5)
    for (x0, y0, dx, dy) in ((-0.5, -0.7, -0.8, -0.2), (-0.5, -0.7, 0.8, -0.3), (-0.5, -0.7, -0.1, -0.9), (0.5, 0.7, -0.8, 0.2), (0.5, 0.7, 0.8, 0.3), (0.5, 0.7, 0.1, 0.9)):
        a.plot([x0, x0 + dx], [y0, y0 + dy], color=INK, lw=1.5); a.text(x0 + dx * 1.25, y0 + dy * 1.25, "H", ha="center", va="center", fontsize=9)
    a.set_title("Sawhorse formula of ethane\n(lower end = front C)", fontsize=8)
    fig.tight_layout(); return save(fig, path)


def isomers(path):
    fig, ax = plt.subplots(figsize=(10, 3.4)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-0.3, 3.4)
    def b(x, y, w, s, fc): ax.add_patch(plt.Rectangle((x - w / 2, y - 0.3), w, 0.6, fc=fc, ec=INK)); ax.text(x, y, s, ha="center", va="center", fontsize=8)
    def l(x1, y1, x2, y2): ax.plot([x1, x2], [y1 - 0.3, y2 + 0.3], color=INK, lw=1)
    b(5, 3.0, 4.2, "ISOMERISM – same molecular formula", "#DDEBF7"); b(3.4, 2.0, 3.2, "Structural isomerism\n(different structural formula)", "#E2EFDA"); b(8.1, 2.0, 3.0, "Stereoisomerism\n(different arrangement in space)", "#FFF2CC"); l(5, 3.0, 3.4, 2.0); l(5, 3.0, 8.1, 2.0)
    for i, (t, ex) in enumerate((("Chain", "butane / 2-methylpropane"), ("Position", "but-1-ene / but-2-ene"), ("Functional\ngroup", "C₂H₅OH / CH₃OCH₃"), ("Metamerism", "C₂H₅OC₂H₅ / CH₃OC₃H₇"), ("Tautomerism", "keto ⇌ enol"))):
        x = 0.75 + i * 1.35; b(x, 0.9, 1.25, t, "#FCE4EC"); l(3.4, 2.0, x, 0.9); ax.text(x, 0.3 - (0.0 if i % 2 == 0 else 0.0), ex.replace(" / ", "\n"), ha="center", va="top", fontsize=6, color=GREY)
    b(7.5, 0.9, 1.4, "Geometrical", "#FBE5D6"); b(9.2, 0.9, 1.4, "Optical", "#FBE5D6"); l(8.1, 2.0, 7.5, 0.9); l(8.1, 2.0, 9.2, 0.9)
    return save(fig, path)


def fission(path):
    fig, ax = plt.subplots(figsize=(10, 3.4)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.4)
    ax.text(2.4, 3.15, "Homolytic cleavage (half arrows)", ha="center", fontsize=9.5, weight="bold", color=BLUE); ax.text(7.6, 3.15, "Heterolytic cleavage (full arrow)", ha="center", fontsize=9.5, weight="bold", color=RED)
    ax.text(1.0, 2.2, "A", fontsize=16, ha="center", va="center"); ax.plot([1.2, 1.9], [2.2, 2.2], color=INK, lw=2.5); ax.text(2.1, 2.2, "B", fontsize=16, ha="center", va="center")
    ax.add_patch(FancyArrowPatch((1.4, 2.35), (1.0, 2.45), connectionstyle="arc3,rad=0.6", arrowstyle="-", lw=0)); ax.annotate("", (1.05, 2.5), (1.55, 2.4), arrowprops=dict(arrowstyle="-|>", color=BLUE, connectionstyle="arc3,rad=0.5", lw=1.2)); ax.annotate("", (2.05, 2.5), (1.55, 2.4), arrowprops=dict(arrowstyle="-|>", color=BLUE, connectionstyle="arc3,rad=-0.5", lw=1.2))
    ax.text(3.3, 2.2, "A• + •B", fontsize=15, va="center"); ax.text(2.4, 1.5, "two free radicals\n(neutral, one unpaired e⁻)", ha="center", fontsize=8.5)
    ax.text(1.0, 0.7, "UV light / peroxide / high T,  non-polar solvent:\nH₃C–Cl → H₃C• + Cl•", fontsize=8.5, color=GREY)
    ax.text(6.4, 2.2, "A", fontsize=16, ha="center", va="center"); ax.plot([6.6, 7.3], [2.2, 2.2], color=INK, lw=2.5); ax.text(7.5, 2.2, "B", fontsize=16, ha="center", va="center")
    ax.annotate("", (7.5, 2.6), (6.7, 2.4), arrowprops=dict(arrowstyle="-|>", color=RED, connectionstyle="arc3,rad=-0.6", lw=1.5)); ax.text(8.6, 2.2, "A⁺ + :B⁻", fontsize=15, va="center"); ax.text(8.0, 1.5, "carbocation + anion (B more electronegative)\nor carbanion + cation (A more electronegative)", ha="center", fontsize=8.5)
    ax.text(5.7, 0.7, "polar solvent:  H₃C–Br → H₃C⁺ + Br⁻\nH₃C–Z → H₃C:⁻ + Z⁺ (Z electropositive)", fontsize=8.5, color=GREY)
    return save(fig, path)


def stability(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.1))
    a = axs[0]; a.axis("off"); a.set_xlim(0, 4); a.set_ylim(-0.3, 4.9)
    for i, (t, c) in enumerate((("(CH₃)₃C⁺  tertiary", GREEN), ("(CH₃)₂CH⁺  secondary", BLUE), ("CH₃CH₂⁺  primary", ORANGE), ("CH₃⁺  methyl", RED))):
        w = 3.4 - 0.7 * i; a.add_patch(plt.Rectangle((0.2, 3.5 - i * 1.0), w, 0.7, fc=c, alpha=0.3, ec=INK)); a.text(0.3, 3.85 - i * 1.0, t, va="center", fontsize=8.5)
    a.text(2, 4.6, "Stability of carbocations / free radicals ↓", ha="center", fontsize=8.5, weight="bold")
    a = axs[1]; a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2, 2); a.set_ylim(-2, 2)
    a.add_patch(Circle((0, 0), 0.25, fc="#FFE699", ec=INK)); a.text(0, 0, "C⁺", ha="center", va="center", fontsize=8)
    for ang in (150, 210, 0): c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang)); a.plot([0.25 * c, 1.0 * c], [0.25 * s, 1.0 * s], color=INK, lw=2); a.text(1.2 * c, 1.2 * s, "H", ha="center", va="center", fontsize=9)
    a.add_patch(plt.matplotlib.patches.Ellipse((0, 0.95), 0.5, 1.4, fc="none", ec=RED, lw=1.5, ls="--")); a.text(0, 1.85, "empty p orbital", ha="center", fontsize=8.5, color=RED)
    a.text(0, -1.7, "carbocation: sp², planar, 120°", ha="center", fontsize=8.5)
    a = axs[2]; a.axis("off"); a.set_xlim(0, 4); a.set_ylim(0, 4)
    a.text(2, 3.5, "Hyperconjugation (no-bond resonance)", ha="center", fontsize=8.5, weight="bold")
    a.text(2, 2.6, "H–CH₂–CH₂⁺  ⟷  H⁺ CH₂=CH₂", ha="center", fontsize=10)
    a.text(2, 1.7, "σ(C–H) electrons delocalise into the\nempty p orbital of the adjacent C⁺\n→ more α-hydrogens, more stability", ha="center", fontsize=8.5)
    a.text(2, 0.5, "α-H: 9 (t-butyl) > 6 (isopropyl) > 3 (ethyl) > 0", ha="center", fontsize=8.5, color=GREEN)
    fig.tight_layout(); return save(fig, path)


def effects(path):
    fig, ax = plt.subplots(figsize=(10, 3.3)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.3)
    ax.text(5, 3.05, "Inductive effect in 1-chlorobutane: decreases rapidly along the σ-chain", ha="center", fontsize=9.5, weight="bold")
    xs = [1.0, 2.6, 4.2, 5.8, 7.4]; lab = ["CH₃", "CH₂", "CH₂", "CH₂", "Cl"]; dl = ["δδδ+", "δδ+", "δ+", "δ+", "δ−"]
    dl = ["δ⁴⁺", "δ³⁺", "δ²⁺", "δ⁺", "δ⁻"]
    for x, t, d in zip(xs, lab, dl): ax.text(x, 2.0, t, ha="center", fontsize=12); ax.text(x, 1.4, d, ha="center", fontsize=10, color=RED if "−" in d or "⁻" in d else BLUE)
    for x in xs[:-1]: ax.annotate("", (x + 1.35, 2.35), (x + 0.45, 2.35), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=1.6)); 
    ax.text(5, 0.7, "–I (electron-withdrawing): –NO₂, –CN, –COOH, –COOR, –F > –Cl > –Br > –I, –OAr          +I (electron-releasing): alkyl groups, e.g. –CH₃, –C₂H₅", ha="center", fontsize=8.5)
    ax.text(5, 0.2, "effect becomes negligible beyond three C–C bonds", ha="center", fontsize=8.5, color=GREY)
    return save(fig, path)


def resonance(path):
    fig, ax = plt.subplots(figsize=(10, 3.2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.2)
    for cx in (1.3, 3.6):
        hexa = [(cx + 0.7 * np.cos(np.radians(90 + 60 * k)), 2.0 + 0.7 * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
        ax.add_patch(Polygon(hexa, fc="none", ec=INK, lw=1.5))
        for k in range(3):
            i = (2 * k + (0 if cx < 2 else 1)) % 6; j = (i + 1) % 6; ax.plot([hexa[i][0] * 0.82 + cx * 0.18, hexa[j][0] * 0.82 + cx * 0.18], [hexa[i][1] * 0.82 + 2.0 * 0.18, hexa[j][1] * 0.82 + 2.0 * 0.18], color=INK, lw=1.5)
    ax.text(2.45, 2.0, "⟷", fontsize=20, ha="center", va="center"); ax.text(2.45, 0.8, "benzene: all C–C bonds 138 pm\n(single 154, double 133)", ha="center", fontsize=8.5)
    ax.add_patch(Circle((6.4, 2.0), 0.0, fc="none")); hexb = [(6.4 + 0.7 * np.cos(np.radians(90 + 60 * k)), 2.0 + 0.7 * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
    ax.add_patch(Polygon(hexb, fc="none", ec=INK, lw=1.5)); ax.add_patch(Circle((6.4, 2.0), 0.45, fc="none", ec=INK, lw=1.2, ls="--")); ax.text(6.4, 0.8, "resonance hybrid", ha="center", fontsize=8.5)
    ax.text(8.6, 2.4, "HCOO⁻:", fontsize=9, ha="center"); ax.text(8.6, 1.9, "H–C(=O)–O⁻ ⟷ H–C(–O⁻)=O", fontsize=8.5, ha="center"); ax.text(8.6, 1.2, "two equivalent forms →\nhighly stabilised", fontsize=8.5, ha="center", color=GREEN)
    return save(fig, path)


ALL = dict(classify=classify, projections=projections, isomers=isomers, fission=fission, stability=stability, effects=effects, resonance=resonance)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
