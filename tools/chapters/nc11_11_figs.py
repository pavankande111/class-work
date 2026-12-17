"""Diagrams for Notes – Chemistry XI, Ch 11 Adsorption and Colloids."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon, Ellipse
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
rng = np.random.default_rng(5)


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def surface(path):
    fig, ax = new(8, 3.6)
    ax.add_patch(Rectangle((0.3, 0.4), 3.6, 2.4, fc="#DDEBF7", ec=INK)); ax.plot([0.3, 3.9], [2.8, 2.8], color=INK, lw=2.5)
    for p, nm in (((1.3, 1.5), "A"), ((2.9, 2.7), "B")):
        for a in range(0, 360, 60):
            if p[1] > 2 and 0 < a < 180: continue
            ax.annotate("", (p[0] + 0.55 * np.cos(np.radians(a)), p[1] + 0.55 * np.sin(np.radians(a))), p, arrowprops=dict(arrowstyle="<-", color=RED, lw=1.2), zorder=1)
        ax.add_patch(Circle(p, 0.14, fc=BLUE, ec=INK, zorder=3)); ax.text(p[0] + 0.2, p[1] + 0.2, nm, fontsize=11, weight="bold", zorder=4)
    ax.text(2.1, 3.1, "A – bulk molecule (forces balanced)   B – surface molecule (unbalanced)", ha="center", fontsize=8.5)
    # adsorption on solid
    ax.add_patch(Rectangle((4.6, 0.4), 3.2, 1.0, fc="#D9D9D9", ec=INK)); ax.text(6.2, 0.9, "ADSORBENT (solid)", ha="center", fontsize=9, weight="bold")
    for x, y in zip(rng.uniform(4.8, 7.6, 9), rng.uniform(2.0, 2.8, 9)): ax.add_patch(Circle((x, y), 0.12, fc=ORANGE, ec=INK))
    for x in np.linspace(4.9, 7.5, 7): ax.add_patch(Circle((x, 1.55), 0.12, fc=ORANGE, ec=INK))
    ax.text(6.2, 3.1, "adsorbate molecules (gas): free above,\naccumulated ON the surface", ha="center", fontsize=8.5)
    ax.set_xlim(0, 8); ax.set_ylim(0.2, 3.6); return save(fig, path)


def freundlich(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.2))
    P = np.linspace(0, 10, 100)
    for T, c, k in ((195, BLUE, 2.0), (244, GREEN, 1.3), (273, RED, 0.8)):
        axs[0].plot(P, k * P ** 0.5 / (1 + 0.08 * P ** 0.5) * 1, color=c, label=f"{T} K")
    axs[0].set_xlabel("P"); axs[0].set_ylabel("x/m"); axs[0].set_title("Adsorption vs P at 3 temperatures (Fig. 11.2)", fontsize=8.5); axs[0].legend(fontsize=7)
    axs[1].plot(P, 1.5 * P / (1 + 0.5 * P), color=BLUE); axs[1].axhline(3, color=GREY, ls=":"); axs[1].set_xlabel("P"); axs[1].set_ylabel("x/m")
    axs[1].set_title("Isotherm: saturates at high P (Fig. 11.3)", fontsize=8.5); axs[1].text(5.5, 3.1, "saturation", fontsize=8, color=GREY)
    lp = np.linspace(0, 2, 20); axs[2].plot(lp, 0.4 + 0.5 * lp, color=RED)
    axs[2].plot([0], [0.4], "o", color=INK); axs[2].set_xlabel("log P  (or log C)"); axs[2].set_ylabel("log (x/m)"); axs[2].set_ylim(0, 1.6)
    axs[2].text(1.0, 0.75, "slope = 1/n", color=RED, fontsize=9, rotation=14); axs[2].text(0.05, 0.12, "intercept = log k", fontsize=8.5)
    axs[2].set_title("Freundlich plot (Fig. 11.4)", fontsize=8.5)
    for a in axs:
        for s in ("top", "right"): a.spines[s].set_visible(False)
        a.tick_params(labelsize=7)
    fig.tight_layout(); return save(fig, path)


def catalysis(path):
    fig, ax = new(10, 3.0)
    steps = ["1 Diffusion of\nreactants to\nsurface", "2 Adsorption\non the\ncatalyst", "3 Surface reaction\n→ intermediate", "4 Formation of\nproducts", "5 Desorption of\nproducts"]
    cols = ["#DDEBF7", "#E2EFDA", "#FFF2CC", "#FCE4EC", "#FBE5D6"]
    for i, (s, c) in enumerate(zip(steps, cols)):
        x = 0.2 + i * 2.0; box(ax, x, 0.9, 1.7, 1.4, s, c, 8.5, False)
        if i: arr(ax, (x - 0.3, 1.6), (x, 1.6), INK, 1.5)
    ax.add_patch(Rectangle((0.2, 0.35), 9.7, 0.3, fc="#BFBFBF", ec=INK)); ax.text(5.05, 0.5, "solid catalyst surface", ha="center", va="center", fontsize=8.5)
    ax.text(5.05, 2.65, "Mechanism of heterogeneous catalysis (adsorption theory)", ha="center", fontsize=10, weight="bold")
    ax.set_xlim(0, 10.1); ax.set_ylim(0.2, 2.9); return save(fig, path)


def micelle(path):
    fig, ax = new(5.2, 4.6)
    n = 16
    for k in range(n):
        a = 2 * np.pi * k / n; hx, hy = 2.0 * np.cos(a), 2.0 * np.sin(a); tx, ty = 0.7 * np.cos(a), 0.7 * np.sin(a)
        ax.plot([hx, tx], [hy, ty], color=ORANGE, lw=2.2); ax.add_patch(Circle((hx, hy), 0.17, fc=BLUE, ec=INK))
    ax.text(0, 0, "hydrophobic\ntails inside", ha="center", va="center", fontsize=8.5, color=ORANGE)
    ax.text(0, -2.7, "blue heads (–COO⁻) face water; hydrocarbon tails (orange) point to the centre", ha="center", fontsize=8)
    ax.text(0, 2.65, "Soap micelle in water", ha="center", fontsize=10, weight="bold")
    ax.set_xlim(-3, 3); ax.set_ylim(-3, 3); return save(fig, path)


def tyndall(path):
    fig, ax = new(9, 3.2)
    for k, (y, ttl) in enumerate(((1.8, "True solution (NaCl): path invisible"), (0.0, "Colloidal sol: scattered light – Tyndall cone"))):
        ax.add_patch(Rectangle((2.5, y - 0.6), 3.0, 1.2, fc="#F2F2F2", ec=INK)); ax.text(4.0, y + 0.8, ttl, ha="center", fontsize=8.5)
        ax.annotate("", (2.5, y), (0.4, y), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.5)); ax.text(0.5, y + 0.15, "light", fontsize=8)
        if k == 0: ax.annotate("", (7.2, y), (5.5, y), arrowprops=dict(arrowstyle="-|>", color=ORANGE, lw=2.5))
        else:
            ax.add_patch(Polygon([(2.5, y - 0.05), (5.4, y - 0.4), (5.4, y + 0.4), (2.5, y + 0.05)], fc="#FFE699", ec=ORANGE, alpha=0.8))
            for x, yy in zip(rng.uniform(2.7, 5.3, 14), rng.uniform(y - 0.45, y + 0.45, 14)): ax.add_patch(Circle((x, yy), 0.045, fc=INK))
            ax.annotate("", (4.0, y - 1.15), (4.0, y - 0.55), arrowprops=dict(arrowstyle="-|>", color=GREY)); ax.text(4.2, y - 1.15, "observer at right angles", fontsize=8)
    ax.set_xlim(0, 7.5); ax.set_ylim(-1.5, 3.0); return save(fig, path)


def dialysis(path):
    fig, ax = new(8, 3.8)
    ax.add_patch(Rectangle((1.5, 0.3), 3.6, 2.8, fc="#DDEBF7", ec=INK, lw=1.5)); ax.text(3.3, 3.3, "vessel with flowing fresh water", ha="center", fontsize=8.5)
    ax.add_patch(Rectangle((2.3, 0.8), 2.0, 1.8, fc="#FFF2CC", ec=ORANGE, lw=2.2)); ax.text(3.3, 1.7, "bag of dialysing\nmembrane\n+ colloid + electrolyte", ha="center", va="center", fontsize=8)
    for y in (1.2, 2.2): ax.annotate("", (1.7, y), (2.3, y), arrowprops=dict(arrowstyle="-|>", color=RED)); ax.annotate("", (4.9, y), (4.3, y), arrowprops=dict(arrowstyle="-|>", color=RED))
    ax.text(0.0, 1.5, "ions / small\nmolecules\ndiffuse out", fontsize=8, color=RED); ax.text(5.3, 2.0, "colloidal particles\nare too large:\nretained", fontsize=8, color=GREEN)
    ax.annotate("", (1.5, 2.9), (0.5, 2.9), arrowprops=dict(arrowstyle="-|>", color=BLUE)); ax.text(0.0, 3.05, "water in", fontsize=8); ax.annotate("", (6.6, 0.55), (5.1, 0.55), arrowprops=dict(arrowstyle="-|>", color=BLUE)); ax.text(5.3, 0.2, "water out", fontsize=8)
    ax.set_xlim(-0.2, 7.6); ax.set_ylim(0, 3.7); return save(fig, path)


def bredig(path):
    fig, ax = new(7, 3.6)
    ax.add_patch(Rectangle((1.5, 0.4), 4.0, 2.0, fc="#DDEBF7", ec=INK, lw=1.5)); ax.text(3.5, 0.65, "dispersion medium (water) in ice bath", ha="center", fontsize=8)
    ax.add_patch(Rectangle((1.9, 0.2), 3.2, 0.35, fc="#F2F2F2", ec=INK, alpha=0.0))
    for x in (2.7, 4.3): ax.plot([x, x], [3.2, 1.4], color=INK, lw=5); ax.plot([x, x], [1.4, 1.2], color=ORANGE, lw=2)
    ax.plot([2.7, 4.3], [3.2, 3.2], color=INK, lw=1.5); ax.text(3.5, 3.4, "high-voltage supply", ha="center", fontsize=8.5)
    ax.plot([3.1, 3.5, 3.4, 3.9], [1.4, 1.6, 1.3, 1.4], color="#FFC000", lw=2.5); ax.text(3.5, 1.95, "arc", ha="center", fontsize=8.5, color=ORANGE)
    for x, y in zip(rng.uniform(2.2, 4.8, 12), rng.uniform(0.8, 1.2, 12)): ax.add_patch(Circle((x, y), 0.05, fc=INK))
    ax.text(5.7, 1.6, "metal electrodes\nvaporise →\ncondense as\ncolloidal particles", fontsize=8.5)
    ax.set_xlim(0.8, 8); ax.set_ylim(0.1, 3.7); return save(fig, path)


def brownian(path):
    fig, ax = new(8, 3.2)
    ax.add_patch(Rectangle((0.2, 0.2), 3.4, 2.8, fc="white", ec=INK))
    x, y = 1.9, 1.6; rng2 = np.random.default_rng(11); xs, ys = [x], [y]
    for _ in range(45):
        x = float(np.clip(x + rng2.normal(0, 0.3), 0.5, 3.3)); y = float(np.clip(y + rng2.normal(0, 0.3), 0.5, 2.7)); xs.append(x); ys.append(y)
    ax.plot(xs, ys, color=BLUE, lw=1.2); ax.add_patch(Circle((xs[0], ys[0]), 0.1, fc=RED))
    ax.text(1.9, 3.15, "zig-zag path of a colloidal particle", ha="center", fontsize=8.5)
    # electrophoresis U tube
    ax.plot([4.6, 4.6, 5.6, 6.6, 6.6], [3.0, 0.5, 0.2, 0.5, 3.0], color=INK, lw=2); ax.plot([5.0, 5.0, 5.6, 6.2, 6.2], [3.0, 0.8, 0.55, 0.8, 3.0], color=INK, lw=2)
    ax.plot([4.8, 4.8], [3.2, 1.6], color=RED, lw=4); ax.plot([6.4, 6.4], [3.2, 1.6], color=BLUE, lw=4)
    ax.text(4.8, 3.4, "anode (+)", ha="center", fontsize=8, color=RED); ax.text(6.4, 3.4, "cathode (−)", ha="center", fontsize=8, color=BLUE)
    ax.text(5.6, 1.25, "sol", ha="center", fontsize=8); ax.annotate("", (4.9, 0.95), (6.3, 0.95), arrowprops=dict(arrowstyle="-|>", color=ORANGE)); ax.text(5.6, 1.55, "−ve particles\nmove to anode", ha="center", fontsize=7.5, color=ORANGE)
    ax.text(5.6, -0.2, "electrophoresis (U-tube, Pt electrodes)", ha="center", fontsize=8.5)
    ax.set_xlim(0, 7.4); ax.set_ylim(-0.4, 3.7); return save(fig, path)


def emulsion(path):
    fig, ax = new(8, 3.2)
    for k, (cdisp, cmed, t) in enumerate((("#FFE699", "#9DC3E6", "oil in water (o/w): oil droplets dispersed"), ("#9DC3E6", "#FFE699", "water in oil (w/o): water droplets dispersed"))):
        x0 = 0.2 + k * 4.0; ax.add_patch(Rectangle((x0, 0.4), 3.5, 2.4, fc=cmed, ec=INK))
        for x, y in zip(rng.uniform(x0 + 0.3, x0 + 3.2, 10), rng.uniform(0.7, 2.5, 10)): ax.add_patch(Circle((x, y), 0.2, fc=cdisp, ec=INK))
        ax.text(x0 + 1.75, 3.0, t, ha="center", fontsize=8.5)
    ax.set_xlim(0, 7.9); ax.set_ylim(0.2, 3.3); return save(fig, path)


ALL = dict(surface=surface, freundlich=freundlich, catalysis=catalysis, micelle=micelle, tyndall=tyndall, dialysis=dialysis, bredig=bredig, brownian=brownian, emulsion=emulsion)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
