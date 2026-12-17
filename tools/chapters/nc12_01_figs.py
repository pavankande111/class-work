"""Diagrams for Notes – Chemistry XII, Ch 1 Solid State."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Polygon, Rectangle
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def _cube(a, ox=0, oy=0, s=1.6, dx=0.6, dy=0.45):
    """Draw cube with front-face origin (ox,oy); return dict of corner coordinates."""
    P = {}
    for i, (x, y, z) in enumerate([(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)]):
        P[(x, y, z)] = (ox + x * s + z * dx, oy + y * s + z * dy)
    edges = [((0, 0, 0), (1, 0, 0)), ((1, 0, 0), (1, 1, 0)), ((1, 1, 0), (0, 1, 0)), ((0, 1, 0), (0, 0, 0)), ((0, 0, 1), (1, 0, 1)), ((1, 0, 1), (1, 1, 1)), ((1, 1, 1), (0, 1, 1)), ((0, 1, 1), (0, 0, 1)),
             ((0, 0, 0), (0, 0, 1)), ((1, 0, 0), (1, 0, 1)), ((1, 1, 0), (1, 1, 1)), ((0, 1, 0), (0, 1, 1))]
    for p, q in edges:
        hidden = (0, 0, 1) in (p, q) and (p == (0, 0, 1) or q == (0, 0, 1)) and (p in [(0, 0, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1)] and q in [(0, 0, 0), (0, 0, 1), (1, 0, 1), (0, 1, 1)])
        a.plot([P[p][0], P[q][0]], [P[p][1], P[q][1]], color=INK, lw=1.4)
    return P


def unitcells(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
    titles = ["Simple cubic (sc)\n8 corners × 1/8 = 1 atom", "Body-centred cubic (bcc)\n8 × 1/8 + 1 = 2 atoms", "Face-centred cubic (fcc)\n8 × 1/8 + 6 × 1/2 = 4 atoms"]
    for k, a in enumerate(axs):
        a.set_aspect("equal"); a.axis("off"); a.set_xlim(-0.3, 2.8); a.set_ylim(-0.5, 2.6)
        P = _cube(a)
        for (x, y, z), (px, py) in P.items(): a.add_patch(Circle((px, py), 0.17, fc="#9DC3E6", ec=INK, zorder=3))
        if k == 1:
            cx = sum(p[0] for p in P.values()) / 8; cy = sum(p[1] for p in P.values()) / 8; a.add_patch(Circle((cx, cy), 0.2, fc=RED, ec=INK, zorder=4))
        if k == 2:
            for face in ((0.5, 0.5, 0), (0.5, 0.5, 1), (0, 0.5, 0.5), (1, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 1, 0.5)):
                x, y, z = face; px, py = x * 1.6 + z * 0.6, y * 1.6 + z * 0.45; a.add_patch(Circle((px, py), 0.17, fc="#F4B183", ec=INK, zorder=4))
        a.set_title(titles[k], fontsize=9)
    fig.tight_layout(); return save(fig, path)


def packing2d(path):
    fig, axs = plt.subplots(1, 2, figsize=(9, 3.3))
    for a in axs: a.set_aspect("equal"); a.axis("off")
    a = axs[0]; a.set_xlim(-0.2, 4.2); a.set_ylim(-0.2, 4.2)
    for i in range(4):
        for j in range(4): a.add_patch(Circle((0.5 + i, 0.5 + j), 0.5, fc="#BDD7EE", ec=INK))
    a.plot([0.5, 1.5, 1.5, 0.5, 0.5], [0.5, 0.5, 1.5, 1.5, 0.5], color=RED, lw=1.5); a.set_title("Square close packing (AAAA…)\n2-D coordination number = 4", fontsize=9)
    a = axs[1]; a.set_xlim(-0.2, 5.0); a.set_ylim(-0.4, 3.8)
    for j in range(4):
        for i in range(4): a.add_patch(Circle((0.5 + i + 0.5 * (j % 2), 0.5 + j * 0.866), 0.5, fc="#C5E0B4" if j % 2 == 0 else "#FFE699", ec=INK))
    c = (2.0, 0.5 + 0.866); r = [(c[0] + np.cos(np.radians(60 * k)), c[1] + np.sin(np.radians(60 * k))) for k in range(6)]
    a.add_patch(Polygon(r, fc="none", ec=RED, lw=1.5)); a.text(0.05, -0.12, "rows A, B, A, B …", fontsize=8, color=GREY)
    a.set_title("Hexagonal close packing (ABAB…)\n2-D coordination number = 6", fontsize=9)
    fig.tight_layout(); return save(fig, path)


def stacking(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.3))
    for a, (title, seq, cols) in zip(axs, (("hcp : ABAB… (A over A)", "ABAB", ("#9DC3E6", "#F4B183")), ("ccp / fcc : ABCABC…", "ABCA", ("#9DC3E6", "#F4B183", "#C5E0B4")))):
        a.set_aspect("equal"); a.axis("off"); a.set_xlim(-0.3, 6.2); a.set_ylim(-0.3, 4.4)
        off = {"A": 0.0, "B": 0.5, "C": 1.0}
        for L, ch in enumerate(seq):
            y = 0.5 + L * 0.95
            for i in range(4):
                x = 0.7 + i * 1.1 + off[ch] * 0.73
                a.add_patch(Circle((x, y), 0.55, fc={"A": "#9DC3E6", "B": "#F4B183", "C": "#C5E0B4"}[ch], ec=INK))
            a.text(5.9, y, ch, fontsize=13, weight="bold", va="center", color=RED)
        a.set_title(title, fontsize=9.5)
    fig.tight_layout(); return save(fig, path)


def voids(path):
    fig, axs = plt.subplots(1, 3, figsize=(10, 3.2))
    for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-1.8, 1.8); a.set_ylim(-1.6, 1.8)
    a = axs[0]
    for (x, y) in ((-0.5, -0.5), (0.5, -0.5), (0, 0.4)): a.add_patch(Circle((x, y), 0.5, fc="#9DC3E6", ec=INK))
    a.add_patch(Polygon([(-0.5, -0.5), (0.5, -0.5), (0, 0.4)], fc="none", ec=RED, lw=1.5, ls="--"))
    a.add_patch(Circle((0, 0.1), 0.5, fc="#F4B183", ec=INK, alpha=0.5)); a.set_title("Layer A (blue) and layer B sphere above a\ntriangular void → tetrahedral void (4 spheres)", fontsize=8.5)
    a = axs[1]
    ang = [90, 210, 330]
    for t in ang: a.add_patch(Circle((0.75 * np.cos(np.radians(t)), 0.75 * np.sin(np.radians(t)) - 0.1), 0.5, fc="#9DC3E6", ec=INK))
    for t in [270, 30, 150]: a.add_patch(Circle((0.75 * np.cos(np.radians(t)), 0.75 * np.sin(np.radians(t)) - 0.1), 0.5, fc="#F4B183", ec=INK, alpha=0.7))
    a.set_title("Overlapping triangular voids of layers A and B\n→ octahedral void (6 spheres)", fontsize=8.5)
    a = axs[2]; a.axis("off")
    a.text(0, 1.1, "N spheres", ha="center", fontsize=11, weight="bold"); a.text(0, 0.45, "tetrahedral voids = 2N", ha="center", fontsize=10.5, color=RED); a.text(0, -0.15, "octahedral voids = N", ha="center", fontsize=10.5, color=BLUE)
    a.text(0, -0.9, "e.g. 0.4 mol hcp: N = 2.41×10²³\nocta 2.41×10²³, tetra 4.82×10²³", ha="center", fontsize=8.5, color=GREY)
    fig.tight_layout(); return save(fig, path)


def geometry(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.4))
    for a in axs: a.set_aspect("equal"); a.axis("off")
    a = axs[0]; a.set_xlim(-0.3, 3.4); a.set_ylim(-0.3, 2.6)
    for (x, y) in ((0.5, 0.5), (1.5, 0.5), (0.5, 1.5), (1.5, 1.5)): a.add_patch(Circle((x, y), 0.5, fc="#BDD7EE", ec=INK))
    a.plot([0, 2], [-0.12, -0.12], color=RED); a.text(1, -0.3, "a = 2r", ha="center", color=RED, fontsize=10); a.text(1.0, 2.35, "sc: atoms touch along the edge\nPE = π/6 × 100 = 52.36 %", ha="center", fontsize=8.5)
    a = axs[1]; a.set_xlim(-0.8, 2.6); a.set_ylim(-0.8, 2.9)
    a.add_patch(Rectangle((0, 0), 1.8, 1.8, fc="none", ec=INK, lw=1.4)); a.plot([0, 1.8], [0, 1.8], color=RED, lw=1.6, ls="--"); a.text(0.8, 1.15, "√2 a", rotation=45, color=RED, fontsize=9)
    a.add_patch(Circle((0.0, 0.0), 0.45, fc="#BDD7EE", ec=INK)); a.add_patch(Circle((0.9, 0.9), 0.45, fc="#F4B183", ec=INK)); a.add_patch(Circle((1.8, 1.8), 0.45, fc="#BDD7EE", ec=INK))
    a.text(0.9, 2.55, "fcc face diagonal: √2 a = 4r\nr = a/(2√2) = 0.3535 a; PE = 74 %", ha="center", fontsize=8.5)
    a = axs[2]; a.set_xlim(-0.8, 2.6); a.set_ylim(-0.8, 2.9)
    a.add_patch(Rectangle((0, 0), 1.8, 1.8, fc="none", ec=INK, lw=1.4)); a.plot([0, 1.8], [0, 1.8], color=RED, lw=1.6, ls="--"); a.text(0.55, 1.15, "√3 a", rotation=45, color=RED, fontsize=9)
    a.add_patch(Circle((0, 0), 0.4, fc="#BDD7EE", ec=INK)); a.add_patch(Circle((0.9, 0.9), 0.5, fc="#F4B183", ec=INK)); a.add_patch(Circle((1.8, 1.8), 0.4, fc="#BDD7EE", ec=INK))
    a.text(1.1, 2.55, "bcc body diagonal: √3 a = 4r\nr = √3 a/4 = 0.433 a; PE = 68 %", ha="center", fontsize=8.5)
    fig.tight_layout(); return save(fig, path)


def defects(path):
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.3))
    def grid(a, kind):
        a.set_aspect("equal"); a.axis("off"); a.set_xlim(-0.6, 4.6); a.set_ylim(-0.6, 4.6)
        for i in range(5):
            for j in range(5):
                cat = (i + j) % 2 == 0
                skip = False
                if kind == "vac" and (i, j) == (2, 2): skip = True
                if kind == "sch" and (i, j) in ((1, 1), (2, 1)): skip = True
                if kind == "fre" and (i, j) == (2, 2): skip = True
                if not skip: a.add_patch(Circle((i, j), 0.32 if cat else 0.42, fc="#F4B183" if cat else "#BDD7EE", ec=INK))
        if kind in ("vac", "sch", "fre"):
            for (i, j) in {"vac": [(2, 2)], "sch": [(1, 1), (2, 1)], "fre": [(2, 2)]}[kind]: a.add_patch(Circle((i, j), 0.42, fc="none", ec=RED, ls="--"))
        if kind == "fre": a.add_patch(Circle((2.5, 2.5), 0.3, fc="#F4B183", ec=RED, lw=2))
    for a, k, t in zip(axs, ("vac", "sch", "fre", "int"), ("Vacancy defect\n(density ↓)", "Schottky defect: cation + anion missing\n(density ↓; NaCl, KCl, AgBr)", "Frenkel defect: cation in interstitial site\n(density unchanged; AgCl, ZnS)", "Self-interstitial defect\n(density ↑)")):
        grid(a, k if k != "int" else "x")
        if k == "int":
            a.add_patch(Circle((0.5, 0.5), 0.3, fc="#F4B183", ec=RED, lw=2))
        a.set_title(t, fontsize=8.5)
    fig.tight_layout(); return save(fig, path)


def bands(path):
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.4))
    def base(a, title):
        a.set_xlim(0, 3); a.set_ylim(-0.2, 5.4); a.set_xticks([]); a.set_yticks([]); a.set_title(title, fontsize=9); a.spines[["top", "right", "bottom"]].set_visible(False); a.set_ylabel("energy", fontsize=8)
    def band(a, y0, y1, fill, label, x0=0.4, x1=2.6):
        a.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fc="#9DC3E6" if fill == 1 else ("white" if fill == 0 else "#9DC3E6"), ec=INK, hatch="" if fill != 2 else "//")); a.text((x0 + x1) / 2, (y0 + y1) / 2, label, ha="center", va="center", fontsize=8)
    a = axs[0]; base(a, "Metal (Na): partly filled band"); a.add_patch(Rectangle((0.4, 1.0), 2.2, 1.3, fc="#9DC3E6", ec=INK)); a.add_patch(Rectangle((0.4, 2.3), 2.2, 1.3, fc="white", ec=INK)); a.text(1.5, 1.65, "filled (BMO)", ha="center", fontsize=8); a.text(1.5, 2.95, "empty (AMO)", ha="center", fontsize=8); a.text(1.5, 4.2, "conduction band\n(no gap)", ha="center", fontsize=8, color=RED)
    a = axs[1]; base(a, "Metal (Mg): overlapping bands"); a.add_patch(Rectangle((0.4, 0.8), 2.2, 1.9, fc="#9DC3E6", ec=INK)); a.add_patch(Rectangle((0.4, 2.2), 2.2, 1.9, fc="white", ec=INK, alpha=0.8)); a.text(1.5, 1.3, "3s filled", ha="center", fontsize=8); a.text(1.5, 3.5, "3p vacant", ha="center", fontsize=8); a.text(1.5, 2.45, "overlap", ha="center", fontsize=8, color=RED)
    a = axs[2]; base(a, "Insulator: large gap"); a.add_patch(Rectangle((0.4, 0.3), 2.2, 1.4, fc="#9DC3E6", ec=INK)); a.add_patch(Rectangle((0.4, 3.6), 2.2, 1.4, fc="white", ec=INK)); a.text(1.5, 1.0, "valence band\n(full)", ha="center", fontsize=8); a.text(1.5, 4.3, "conduction band\n(empty)", ha="center", fontsize=8); a.text(1.5, 2.65, "forbidden zone\n(large gap)", ha="center", fontsize=8, color=RED); a.annotate("", (2.8, 3.6), (2.8, 1.7), arrowprops=dict(arrowstyle="<->", color=RED))
    a = axs[3]; base(a, "Semiconductor: small gap"); a.add_patch(Rectangle((0.4, 0.3), 2.2, 1.9, fc="#9DC3E6", ec=INK)); a.add_patch(Rectangle((0.4, 2.9), 2.2, 1.9, fc="white", ec=INK)); a.text(1.5, 1.25, "valence band", ha="center", fontsize=8); a.text(1.5, 3.85, "conduction band", ha="center", fontsize=8); a.text(1.5, 2.55, "small gap", ha="center", fontsize=8, color=RED); a.annotate("", (2.8, 2.9), (2.8, 2.2), arrowprops=dict(arrowstyle="<->", color=RED))
    fig.tight_layout(); return save(fig, path)


def doping(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.6))
    for a, sym, lab, col, extra in ((axs[0], "P", "n-type: Si doped with group-15 (P, As, Sb, Bi)\n5th valence electron → free electron", "#F4B183", "e⁻"), (axs[1], "B", "p-type: Si doped with group-13 (B, Ga, In)\nonly 3 valence electrons → hole (+)", "#C5E0B4", "hole")):
        a.set_aspect("equal"); a.axis("off"); a.set_xlim(-0.6, 5.2); a.set_ylim(-0.6, 4.6)
        for i in range(5):
            for j in range(5):
                if i < 4: a.plot([i, i + 1], [j, j], color=GREY, lw=1)
                if j < 4: a.plot([i, i], [j, j + 1], color=GREY, lw=1)
        for i in range(5):
            for j in range(5):
                d = (i, j) == (2, 2); a.add_patch(Circle((i, j), 0.28, fc=col if d else "#BDD7EE", ec=INK, zorder=3)); a.text(i, j, sym if d else "Si", ha="center", va="center", fontsize=7.5 if not d else 9, zorder=4, weight="bold" if d else "normal")
        if extra == "e⁻": a.add_patch(Circle((2.55, 2.55), 0.14, fc=RED, ec=INK, zorder=5)); a.text(3.3, 2.5, "free e⁻", color=RED, fontsize=10, weight="bold")
        else: a.add_patch(Circle((2.55, 2.5), 0.17, fc="white", ec=RED, lw=2, zorder=5)); a.text(3.2, 2.5, "hole", color=RED, fontsize=9, weight="bold")
        a.set_title(lab, fontsize=8.8)
    fig.tight_layout(); return save(fig, path)


def magnetic(path):
    fig, axs = plt.subplots(1, 3, figsize=(10, 2.7))
    for a, (t, arrows) in zip(axs, (("Diamagnetic\nall paired; weakly repelled", [(1, 0), (-1, 0)] * 3), ("Paramagnetic\nunpaired; weakly attracted (only in field)", [(1, 0), (-1, 1), (1, 0), (1, 1), (-1, 0), (1, 0)]), ("Ferromagnetic\nstrongly attracted; permanent magnet", [(1, 0)] * 6))):
        a.axis("off"); a.set_xlim(0, 6.6); a.set_ylim(-0.4, 2.4); a.set_title(t, fontsize=9)
        for k, (d, _) in enumerate(arrows):
            x = 0.7 + k * 1.0; a.annotate("", (x, 1.7 if d > 0 else 0.3), (x, 0.3 if d > 0 else 1.7), arrowprops=dict(arrowstyle="-|>", color=RED if d > 0 else BLUE, lw=2.2))
            if t.startswith("Diamagnetic") and k % 2 == 1: pass
        if t.startswith("Paramagnetic"):
            a.text(3.3, -0.3, "random orientations; align under external field", ha="center", fontsize=7.5, color=GREY)
        if t.startswith("Ferromagnetic"): a.text(3.3, -0.3, "domains aligned: Fe, Co, Ni, Gd, CrO₂", ha="center", fontsize=7.5, color=GREY)
    fig.tight_layout(); return save(fig, path)


ALL = dict(unitcells=unitcells, packing2d=packing2d, stacking=stacking, voids=voids, geometry=geometry, defects=defects, bands=bands, doping=doping, magnetic=magnetic)
if __name__ == "__main__":
    for k, f in ALL.items(): print(f(os.path.join(sys.argv[1], k + ".png")))
