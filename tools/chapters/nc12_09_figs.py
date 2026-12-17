"""Diagrams for Notes – Chemistry XII, Ch 9 Coordination Compounds."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"


def atom(ax, x, y, s, fc, r=0.3, fs=8.5, bold=False):
    ax.add_patch(plt.Circle((x, y), r, fc=fc, ec=INK, lw=1, zorder=3)); ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal", zorder=4)


def bond(ax, p, q, **k): ax.plot([p[0], q[0]], [p[1], q[1]], color=k.get("c", INK), lw=k.get("lw", 1.6), zorder=1, ls=k.get("ls", "-"))


def ligands(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.6)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 3.6); ax.set_aspect("equal")
    ax.text(1.5, 3.35, "Monodentate", ha="center", fontsize=9.5, fontweight="bold")
    for i, (s, n) in enumerate([("NH₃", "N"), ("Cl⁻", "Cl"), ("CN⁻", "C")]): atom(ax, 0.55 + i * 0.95, 2.6, s, "#DDEBF7", 0.34, 7.5)
    ax.text(1.5, 1.95, "one donor atom\nM ← :L", ha="center", fontsize=8, color=GREY)
    ax.text(5.0, 3.35, "Bidentate: ethylenediamine (en)", ha="center", fontsize=9.5, fontweight="bold")
    atom(ax, 3.9, 2.4, "M", "#FFF2CC", 0.38, 9, True); atom(ax, 3.4, 1.25, "N", "#DDEBF7"); atom(ax, 4.4, 1.25, "N", "#DDEBF7"); atom(ax, 3.45, 0.55 + 0.0, "CH₂", "#EDEDED", 0.3, 7); atom(ax, 4.35, 0.55, "CH₂", "#EDEDED", 0.3, 7)
    bond(ax, (3.9, 2.4), (3.4, 1.25), c=RED, ls="--"); bond(ax, (3.9, 2.4), (4.4, 1.25), c=RED, ls="--"); bond(ax, (3.4, 1.25), (3.45, 0.55)); bond(ax, (4.4, 1.25), (4.35, 0.55)); bond(ax, (3.45, 0.55), (4.35, 0.55))
    ax.text(5.9, 1.75, "oxalate (ox)\n2 O donors\nO–C–C–O", fontsize=8, color=GREY, va="center")
    ax.text(8.9, 3.35, "Hexadentate: EDTA⁴⁻", ha="center", fontsize=9.5, fontweight="bold")
    atom(ax, 8.9, 1.9, "M", "#FFF2CC", 0.42, 10, True)
    for (dx, dy, s) in [(-1.0, 0.9, "O"), (1.0, 0.9, "O"), (-1.0, -0.9, "O"), (1.0, -0.9, "O")]:
        atom(ax, 8.9 + dx, 1.9 + dy, s, "#FCE4D6", 0.26); bond(ax, (8.9, 1.9), (8.9 + dx, 1.9 + dy), c=RED, ls="--")
    atom(ax, 8.35, 1.9, "N", "#DDEBF7", 0.26); atom(ax, 9.45, 1.9, "N", "#DDEBF7", 0.26); bond(ax, (8.9, 1.9), (8.35, 1.9), c=RED, ls="--"); bond(ax, (8.9, 1.9), (9.45, 1.9), c=RED, ls="--")
    ax.text(8.9, 0.35, "4 O + 2 N donors → C.N. 6", ha="center", fontsize=8, color=GREY)
    fig.tight_layout(); return save(fig, path)


def isomers(path):
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.1))
    def sq(ax, M, pos, title, sub):
        ax.set_xlim(-1.8, 1.8); ax.set_ylim(-2.2, 1.9); ax.set_aspect("equal"); ax.axis("off")
        for (x, y, s, c) in pos: bond(ax, (0, 0), (x, y)); atom(ax, x, y, s, c, 0.33, 8)
        atom(ax, 0, 0, M, "#FFF2CC", 0.38, 9, True); ax.set_title(title, fontsize=9, fontweight="bold"); ax.text(0, -2.0, sub, ha="center", fontsize=8, color=GREY)
    L = "#DDEBF7"; C = "#E2EFDA"
    sq(axs[0], "Pt", [(-1.1, 0.9, "Cl", C), (-1.1, -0.9, "Cl", C), (1.1, 0.9, "NH₃", L), (1.1, -0.9, "NH₃", L)], "cis-[Pt(NH₃)₂Cl₂]", "cisplatin: polar, anticancer")
    sq(axs[1], "Pt", [(-1.1, 0.9, "Cl", C), (1.1, -0.9, "Cl", C), (1.1, 0.9, "NH₃", L), (-1.1, -0.9, "NH₃", L)], "trans-[Pt(NH₃)₂Cl₂]", "μ = 0, inactive")
    def octa(ax, M, cl, title, sub):
        ax.set_xlim(-1.9, 1.9); ax.set_ylim(-2.2, 1.9); ax.set_aspect("equal"); ax.axis("off")
        pos = {"t": (0, 1.2), "b": (0, -1.2), "l": (-1.2, 0.0), "r": (1.2, 0.0), "f": (-0.65, -0.7), "k": (0.65, 0.7)}
        for k, (x, y) in pos.items():
            isc = k in cl; bond(ax, (0, 0), (x, y), lw=2.2 if k == "f" else 1.6); atom(ax, x, y, "Cl" if isc else "NH₃", "#E2EFDA" if isc else "#DDEBF7", 0.3, 7.5)
        atom(ax, 0, 0, M, "#FFF2CC", 0.36, 9, True); ax.set_title(title, fontsize=9, fontweight="bold"); ax.text(0, -2.0, sub, ha="center", fontsize=8, color=GREY)
    octa(axs[2], "Co", ("t", "l"), "cis-[Co(NH₃)₄Cl₂]⁺", "Cl groups adjacent (90°)")
    octa(axs[3], "Co", ("t", "b"), "trans-[Co(NH₃)₄Cl₂]⁺", "Cl groups opposite (180°)")
    fig.tight_layout(); return save(fig, path)


def enant(path):
    fig, ax = plt.subplots(figsize=(10, 3.4)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-0.6, 3.4); ax.set_aspect("equal")
    def tris(cx, flip):
        atom(ax, cx, 1.7, "Co", "#FFF2CC", 0.4, 9, True)
        pts = [(-0.9, 1.1), (0.9, 1.1), (0.0, -1.3)]
        for k, (dx, dy) in enumerate(pts):
            x0 = cx + (dx if not flip else -dx); y0 = 1.7 + dy
            ax.plot([cx, x0], [1.7, y0], color=BLUE, lw=3 if k != 2 else 3, zorder=1)
        # bidentate arcs
        th = np.linspace(0, 1, 20)
        s = -1 if flip else 1
        for (a, b, col) in [((-0.9 * s, 1.1), (0.9 * s, 1.1), RED), ((0.9 * s, 1.1), (0.0, -1.3), GREEN), ((0.0, -1.3), (-0.9 * s, 1.1), ORANGE)]:
            ax.plot([cx + a[0], cx + b[0]], [1.7 + a[1], 1.7 + b[1]], color=col, lw=1.6)
        for (dx, dy) in pts: atom(ax, cx + dx * (-1 if flip else 1), 1.7 + dy, "N", "#DDEBF7", 0.24, 7)
        ax.text(cx, -0.45, "[Co(en)₃]³⁺ " + ("(l)" if flip else "(d)"), ha="center", fontsize=9, fontweight="bold")
    tris(2.2, False); tris(7.8, True)
    ax.plot([5, 5], [0.0, 3.0], color=GREY, ls="--"); ax.text(5, 3.15, "mirror", ha="center", fontsize=9, color=GREY)
    ax.text(5, 1.55, "non-superimposable\nmirror images\n(enantiomers)", ha="center", va="center", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


def cft(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.8))
    def lvl(ax, x, y, w=0.6, c=INK, lw=2): ax.plot([x - w / 2, x + w / 2], [y, y], color=c, lw=lw)
    a = axs[0]; a.set_xlim(0, 6); a.set_ylim(-0.8, 1.2); a.axis("off"); a.set_title("Octahedral splitting", fontsize=10, fontweight="bold")
    lvl(a, 0.8, 0.0, 0.9, GREY, 1.5); a.text(0.8, 0.12, "free ion", ha="center", fontsize=7.5, color=GREY)
    for dx in (-0.5, 0, 0.5): pass
    for x in (3.9, 4.5): lvl(a, x, 0.6); a.text(5.3, 0.6, "e$_g$ (d$_{z^2}$, d$_{x^2-y^2}$)", fontsize=8, va="center", ha="left")
    for x in (3.6, 4.2, 4.8): lvl(a, x, -0.4)
    a.text(5.4, -0.4, "t$_{2g}$", fontsize=8.5, va="center")
    a.plot([1.3, 3.2], [0.0, 0.0], color=GREY, ls=":"); a.text(1.6, -0.1, "barycentre", fontsize=7, color=GREY, ha="center")
    a.annotate("", (3.0, 0.6), (3.0, -0.4), arrowprops=dict(arrowstyle="<->", color=RED)); a.text(2.35, 0.1, "Δ$_o$ =10Dq", fontsize=8.5, color=RED, ha="center")
    a.text(4.2, 0.95, "+0.6 Δ$_o$ (+6 Dq)", fontsize=8, ha="center", color=BLUE); a.text(4.2, -0.65, "−0.4 Δ$_o$ (−4 Dq)", fontsize=8, ha="center", color=GREEN)
    a = axs[1]; a.set_xlim(0, 6); a.set_ylim(-0.8, 1.2); a.axis("off"); a.set_title("Tetrahedral splitting", fontsize=10, fontweight="bold")
    lvl(a, 0.8, 0.0, 0.9, GREY, 1.5)
    for x in (3.6, 4.2, 4.8): lvl(a, x, 0.35)
    for x in (3.9, 4.5): lvl(a, x, -0.35)
    a.text(5.4, 0.35, "t$_2$", fontsize=8.5, va="center"); a.text(5.4, -0.35, "e", fontsize=8.5, va="center")
    a.annotate("", (3.0, 0.35), (3.0, -0.35), arrowprops=dict(arrowstyle="<->", color=RED)); a.text(2.3, 0.0, "Δ$_t$ ≈ 4/9 Δ$_o$", fontsize=8.5, color=RED, ha="center")
    a.text(3, -0.7, "small Δ$_t$ → always high spin", fontsize=8, ha="center", color=GREY)
    a = axs[2]; a.set_xlim(0, 10); a.set_ylim(0, 7.6); a.axis("off"); a.set_title("High spin vs low spin (octahedral)", fontsize=10, fontweight="bold")
    def conf(x0, nt, ne, title, y0=0.4):
        for i in range(3): a.add_patch(plt.Rectangle((x0 + i * 0.7, y0), 0.6, 0.45, fc="white", ec=INK))
        for i in range(2): a.add_patch(plt.Rectangle((x0 + 0.35 + i * 0.7, y0 + 1.6), 0.6, 0.45, fc="white", ec=INK))
        def put(i, up, dn, y): 
            xx = x0 + i * 0.7 if y == y0 else x0 + 0.35 + i * 0.7
            if up: a.text(xx + 0.18, y + 0.1, "↑", fontsize=10, color=BLUE)
            if dn: a.text(xx + 0.32, y + 0.1, "↓", fontsize=10, color=RED)
        for i in range(3):
            put(i, nt > i, nt > 3 + i, y0)
        for i in range(2):
            put(i, ne > i, ne > 2 + i, y0 + 1.6)
        a.text(x0 + 1.0, y0 - 0.35, title, fontsize=8, ha="center")
    conf(0.3, 3, 1, "d⁴ high spin"); conf(5.3, 3, 1, ""); a.texts[-1].set_text("")
    for i in range(3): pass
    # replace: draw explicit four systems in 2 rows
    a.clear(); a.axis("off"); a.set_xlim(0, 10); a.set_ylim(-0.3, 9.4); a.set_title("High spin vs low spin (octahedral)", fontsize=10, fontweight="bold")
    def draw(x0, y0, t, e, label):
        for i in range(3): a.add_patch(plt.Rectangle((x0 + i * 0.7, y0), 0.6, 0.45, fc="white", ec=INK))
        for i in range(2): a.add_patch(plt.Rectangle((x0 + 0.35 + i * 0.7, y0 + 1.5), 0.6, 0.45, fc="white", ec=INK))
        for i in range(3):
            if t[i] >= 1: a.text(x0 + i * 0.7 + 0.12, y0 + 0.05, "↑", fontsize=10, color=BLUE)
            if t[i] == 2: a.text(x0 + i * 0.7 + 0.32, y0 + 0.05, "↓", fontsize=10, color=RED)
        for i in range(2):
            if e[i] >= 1: a.text(x0 + 0.35 + i * 0.7 + 0.12, y0 + 1.55, "↑", fontsize=10, color=BLUE)
            if e[i] == 2: a.text(x0 + 0.35 + i * 0.7 + 0.32, y0 + 1.55, "↓", fontsize=10, color=RED)
        a.text(x0 + 1.0, y0 - 0.5, label, fontsize=7.5, ha="center")
    draw(0.5, 6.4, [1, 1, 1], [1, 0], "d⁴ high spin (4 unp.)"); draw(5.5, 6.4, [2, 1, 1], [0, 0], "d⁴ low spin (2 unp.)")
    draw(0.5, 3.5, [1, 1, 1], [1, 1], "d⁵ high spin (5 unp.)"); draw(5.5, 3.5, [2, 2, 1], [0, 0], "d⁵ low spin (1 unp.)")
    draw(0.5, 0.6, [2, 1, 1], [1, 1], "d⁶ high spin (4 unp.)"); draw(5.5, 0.6, [2, 2, 2], [0, 0], "d⁶ low spin (0 unp.)")
    a.text(5, 9.0, "weak-field ligand: Δ$_o$ < P      strong-field: Δ$_o$ > P", ha="center", fontsize=8, color=RED)
    fig.tight_layout(); return save(fig, path)


def vbt(path):
    fig, ax = plt.subplots(figsize=(10.5, 5.4)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 8)
    def row(y, title, d, extra, hyb, note, cols):
        ax.text(0.1, y + 0.45, title, fontsize=8.8, fontweight="bold", va="center")
        x = 2.9
        for i in range(5):
            c = "#FCE4D6" if cols.get("d", [0] * 5)[i] == 2 else "white"
            ax.add_patch(plt.Rectangle((x + i * 0.42, y), 0.38, 0.42, fc=c, ec=INK, lw=0.8))
            s = d[i]
            if s >= 1: ax.text(x + i * 0.42 + 0.06, y + 0.03, "↑", fontsize=9, color=BLUE)
            if s == 2: ax.text(x + i * 0.42 + 0.22, y + 0.03, "↓", fontsize=9, color=RED)
        x2 = x + 5 * 0.42 + 0.25
        ax.add_patch(plt.Rectangle((x2, y), 0.38, 0.42, fc="white", ec=INK, lw=0.8)); ax.text(x2 + 0.06, y + 0.03, "↑↓" if extra[0] == 2 else "", fontsize=8)
        for i in range(3): ax.add_patch(plt.Rectangle((x2 + 0.62 + i * 0.42, y), 0.38, 0.42, fc="white", ec=INK, lw=0.8))
        ax.text(x + 1.05, y + 0.65, "3d", fontsize=7, ha="center", color=GREY); ax.text(x2 + 0.19, y + 0.65, "4s", fontsize=7, ha="center", color=GREY); ax.text(x2 + 1.25, y + 0.65, "4p", fontsize=7, ha="center", color=GREY)
        ax.text(x2 + 2.2, y + 0.2, hyb, fontsize=8.5, color=GREEN, fontweight="bold", va="center"); ax.text(x2 + 3.3, y + 0.2, note, fontsize=8, va="center")
    row(6.6, "[Co(NH₃)₆]³⁺  Co³⁺ d⁶", [2, 2, 2, 0, 0], (0,), "d²sp³", "octahedral, inner orbital, low spin, diamagnetic", {})
    row(5.0, "[CoF₆]³⁻  Co³⁺ d⁶", [2, 1, 1, 1, 1], (0,), "sp³d²", "octahedral, outer (4d), high spin, 4 unpaired", {})
    row(3.4, "[NiCl₄]²⁻  Ni²⁺ d⁸", [2, 2, 2, 1, 1], (0,), "sp³", "tetrahedral, 2 unpaired – paramagnetic", {})
    row(1.8, "[Ni(CN)₄]²⁻  Ni²⁺ d⁸", [2, 2, 2, 2, 0], (0,), "dsp²", "square planar, 0 unpaired – diamagnetic", {})
    ax.text(0.1, 0.5, "Pairing before hybridisation (strong-field ligand) → inner orbital (n–1)d; no pairing (weak-field) → outer orbital nd.", fontsize=8.5, color=RED)
    fig.tight_layout(); return save(fig, path)


ALL = dict(ligands=ligands, isomers=isomers, enant=enant, vbt=vbt, cft=cft)
