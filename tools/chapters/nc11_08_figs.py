"""Diagrams for Notes – Chemistry XI, Ch 8 Elements of Groups 1 and 2."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def isotopes(path):
    fig, ax = new(10, 3.4)
    for i, (nm, sym, nn) in enumerate([("Protium", "¹₁H", 0), ("Deuterium", "²₁H (D)", 1), ("Tritium", "³₁H (T)", 2)]):
        cx = 1.6 + 3.4 * i
        ax.add_patch(Circle((cx, 1.7), 1.1, fc="none", ec=GREY, ls="--"))
        pts = [(0, 0)] if nn == 0 else ([(-0.16, 0), (0.16, 0)] if nn == 1 else [(-0.16, -0.1), (0.16, -0.1), (0, 0.18)])
        for k, (dx, dy) in enumerate(pts):
            isp = k == 0
            ax.add_patch(Circle((cx + dx, 1.7 + dy), 0.16, fc=RED if isp else GREY, ec=INK, lw=0.6, zorder=3))
            ax.text(cx + dx, 1.7 + dy, "p" if isp else "n", ha="center", va="center", fontsize=7, color="white", zorder=4)
        ax.add_patch(Circle((cx + 1.1 * np.cos(0.8), 1.7 + 1.1 * np.sin(0.8)), 0.1, fc=BLUE, ec=INK, zorder=3))
        ax.text(cx + 1.1 * np.cos(0.8) + 0.2, 1.7 + 1.1 * np.sin(0.8) + 0.1, "e⁻", fontsize=8, color=BLUE)
        ax.text(cx, 0.3, f"{nm}  {sym}", ha="center", fontsize=10, weight="bold")
        ax.text(cx, -0.05, f"1 p, 1 e⁻, {nn} n", ha="center", fontsize=9)
    ax.text(8.4, 3.05, "radioactive", fontsize=8.5, color=RED, ha="center")
    ax.set_xlim(0.2, 9.8); ax.set_ylim(-0.3, 3.2); return save(fig, path)


def trends(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
    g1 = ["Li", "Na", "K", "Rb", "Cs"]; r1 = [152, 186, 227, 248, 265]; ie1 = [520, 496, 419, 403, 376]
    g2 = ["Be", "Mg", "Ca", "Sr", "Ba"]; r2 = [111, 160, 197, 215, 222]; ie2 = [899, 737, 590, 549, 503]
    x = np.arange(5)
    axs[0].plot(x, r1, "o-", color=RED, label="Group 1"); axs[0].plot(x, r2, "s-", color=BLUE, label="Group 2")
    axs[0].set_title("Atomic radius / pm", fontsize=10); axs[0].set_xticks(x); axs[0].set_xticklabels([f"{a}/{b}" for a, b in zip(g1, g2)], fontsize=8.5); axs[0].legend(fontsize=8)
    axs[1].plot(x, ie1, "o-", color=RED, label="Group 1"); axs[1].plot(x, ie2, "s-", color=BLUE, label="Group 2")
    axs[1].set_title("First ionization enthalpy / kJ mol⁻¹", fontsize=10); axs[1].set_xticks(x); axs[1].set_xticklabels([f"{a}/{b}" for a, b in zip(g1, g2)], fontsize=8.5); axs[1].legend(fontsize=8)
    for a in axs:
        for s in ("top", "right"): a.spines[s].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def hydrogen(path):
    fig, ax = new(10, 2.9)
    box(ax, 0.0, 1.0, 1.9, 0.9, "CH₄ / coke\n+ steam", B, 9)
    box(ax, 2.6, 1.0, 2.0, 0.9, "water-gas (syngas)\nCO + H₂", Y, 9, True)
    box(ax, 5.3, 1.0, 2.0, 0.9, "CO₂ + H₂", G, 9)
    box(ax, 8.0, 1.0, 1.6, 0.9, "pure H₂", O, 10, True)
    arr(ax, (1.9, 1.45), (2.6, 1.45)); arr(ax, (4.6, 1.45), (5.3, 1.45)); arr(ax, (7.3, 1.45), (8.0, 1.45))
    ax.text(2.25, 2.1, "Stage 1\n1270 K, Ni", ha="center", fontsize=8.5)
    ax.text(4.95, 2.1, "Stage 2: shift\n+ H₂O, 673 K\niron chromate", ha="center", fontsize=8.5)
    ax.text(7.65, 2.1, "Stage 3\nscrub CO₂ with\nsodium arsenite", ha="center", fontsize=8.5)
    ax.set_xlim(-0.1, 9.7); ax.set_ylim(0.8, 2.9); return save(fig, path)


def solvay(path):
    fig, ax = new(10, 4.4)
    box(ax, 0.0, 3.0, 2.6, 0.9, "conc. NaCl (brine)\nsaturated with NH₃", B, 9)
    box(ax, 3.4, 3.0, 2.6, 0.9, "carbonating tower\n+ CO₂", Y, 9, True)
    box(ax, 6.8, 3.0, 2.8, 0.9, "NaHCO₃ crystals\n(low solubility)", G, 9)
    box(ax, 6.8, 1.2, 2.8, 0.9, "heat: Na₂CO₃\n+ H₂O + CO₂", O, 9, True)
    box(ax, 3.4, 1.2, 2.6, 0.9, "filtrate NH₄Cl\n+ Ca(OH)₂", B, 9)
    box(ax, 0.0, 1.2, 2.6, 0.9, "NH₃ recovered\n(by-product CaCl₂)", P, 9)
    arr(ax, (2.6, 3.45), (3.4, 3.45)); arr(ax, (6.0, 3.45), (6.8, 3.45)); arr(ax, (8.2, 3.0), (8.2, 2.1))
    arr(ax, (4.7, 3.0), (4.7, 2.1)); arr(ax, (3.4, 1.65), (2.6, 1.65)); arr(ax, (1.3, 2.1), (1.3, 3.0), GREEN, 1.4, "--")
    arr(ax, (6.8, 1.45), (6.0, 2.8), GREEN, 1.2, "--"); ax.text(6.55, 2.1, "CO₂\nrecycled", fontsize=8, color=GREEN, ha="center")
    ax.text(1.4, 2.45, "recycle", fontsize=8, color=GREEN, ha="left")
    ax.set_xlim(-0.1, 9.7); ax.set_ylim(1.0, 4.1); return save(fig, path)


def castner(path):
    fig, ax = new(9, 4.6)
    ax.plot([0.5, 0.5, 8.5, 8.5], [3.6, 0.6, 0.6, 3.6], color=INK, lw=2)
    ax.add_patch(Rectangle((0.5, 0.6), 8.0, 0.35, fc="#A6A6A6", ec="none")); ax.text(4.5, 0.77, "mercury (cathode)", ha="center", va="center", fontsize=9, color="white", weight="bold")
    ax.add_patch(Rectangle((0.5, 0.95), 8.0, 2.0, fc="#DDEBF7", ec="none", alpha=0.7)); ax.text(7.2, 2.2, "brine\nNaCl(aq)", ha="center", fontsize=9)
    for x in (2.2, 3.7, 5.2):
        ax.add_patch(Rectangle((x, 1.6), 0.35, 2.6, fc="#404040", ec=INK)); ax.text(x + 0.17, 4.35, "C", ha="center", fontsize=9, weight="bold")
    ax.text(3.9, 4.75, "graphite anodes (+)", ha="center", fontsize=9)
    for x, y in [(2.75, 2.0), (2.85, 2.5), (4.25, 2.2), (4.3, 2.7), (5.75, 2.1)]: ax.add_patch(Circle((x, y), 0.07, fc="#C6E0B4", ec=GREEN))
    ax.annotate("Cl₂ ↑", (1.0, 4.3), (1.0, 3.3), fontsize=10, color=GREEN, arrowprops=dict(arrowstyle="-|>", color=GREEN))
    ax.text(4.5, 0.15, "Cathode: Na⁺ + e⁻ → Na (forms Na–Hg amalgam)      Anode: Cl⁻ → ½Cl₂ + e⁻", ha="center", fontsize=9)
    ax.text(4.5, -0.3, "Amalgam + water:  2Na–Hg + 2H₂O → 2NaOH + 2Hg + H₂", ha="center", fontsize=9, color=RED)
    ax.set_xlim(0, 9); ax.set_ylim(-0.55, 5.0); return save(fig, path)


def bridges(path):
    fig, ax = new(10, 3.2)
    xs = [0.6, 2.0, 3.4, 4.8]
    for k, x in enumerate(xs):
        ax.text(x, 1.2, "Be", ha="center", va="center", fontsize=11, weight="bold", bbox=dict(fc="white", ec="none"))
        if k < 3:
            m = x + 0.7
            for y in (2.0, 0.4):
                ax.text(m, y, "Cl", ha="center", va="center", fontsize=10, color=GREEN, weight="bold")
                ax.plot([x + 0.18, m - 0.15], [1.2 + (0.15 if y > 1 else -0.15), y - (0.15 if y > 1 else -0.15)], color=INK, lw=1.3)
                ax.plot([m + 0.15, xs[k + 1] - 0.18], [y - (0.15 if y > 1 else -0.15), 1.2 + (0.15 if y > 1 else -0.15)], color=INK, lw=1.3)
    ax.text(0.0, 1.2, "…", fontsize=14, va="center"); ax.text(5.2, 1.2, "…", fontsize=14, va="center")
    ax.text(2.7, -0.3, "BeCl₂ (solid): polymeric chain with Cl bridges", ha="center", fontsize=9.5)
    # Al2Cl6
    c1, c2 = (7.3, 1.2), (8.9, 1.2)
    for c in (c1, c2): ax.text(*c, "Al", ha="center", va="center", fontsize=11, weight="bold")
    for y in (2.0, 0.4):
        ax.text(8.1, y, "Cl", ha="center", va="center", fontsize=10, color=GREEN, weight="bold")
        ax.plot([7.45, 7.95], [1.2 + (0.15 if y > 1 else -0.15), y - (0.15 if y > 1 else -0.15)], color=INK, lw=1.3)
        ax.plot([8.25, 8.75], [y - (0.15 if y > 1 else -0.15), 1.2 + (0.15 if y > 1 else -0.15)], color=INK, lw=1.3)
    for c, s in ((c1, -1), (c2, 1)):
        for dy in (0.55, -0.55):
            ax.text(c[0] + s * 0.75, c[1] + dy, "Cl", ha="center", va="center", fontsize=10, color=GREEN, weight="bold")
            ax.plot([c[0] + s * 0.17, c[0] + s * 0.58], [c[1] + dy * 0.25, c[1] + dy * 0.8], color=INK, lw=1.3)
    ax.text(8.1, -0.3, "Al₂Cl₆: dimer with Cl bridges", ha="center", fontsize=9.5)
    ax.set_xlim(-0.2, 9.9); ax.set_ylim(-0.55, 2.3); return save(fig, path)


def anthra(path):
    fig, ax = new(9, 2.8)
    box(ax, 0.2, 0.8, 3.0, 1.0, "2-ethylanthraquinol\n(reduced form, –OH)", B, 9.5, True)
    box(ax, 5.8, 0.8, 3.0, 1.0, "2-ethylanthraquinone\n(oxidised form, C=O)", G, 9.5, True)
    ax.annotate("", (5.8, 1.6), (3.2, 1.6), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=RED, connectionstyle="arc3,rad=-0.25"))
    ax.text(4.5, 2.35, "air (O₂) oxidation → H₂O₂", ha="center", fontsize=10, color=RED)
    ax.annotate("", (3.2, 1.0), (5.8, 1.0), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=BLUE, connectionstyle="arc3,rad=-0.25"))
    ax.text(4.5, 0.15, "H₂ / Pd, Δ (regeneration)", ha="center", fontsize=10, color=BLUE)
    ax.set_xlim(0, 9); ax.set_ylim(0, 2.7); return save(fig, path)


ALL = dict(isotopes=isotopes, hydrogen=hydrogen, trends=trends, solvay=solvay, castner=castner, bridges=bridges, anthra=anthra)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
