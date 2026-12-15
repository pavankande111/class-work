"""Diagrams for Notes – Std 10 Science 2, Ch 3 Life Processes in Living Organisms Part 2 (reproduction)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle, FancyBboxPatch, PathPatch, Wedge
from matplotlib.path import Path
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"
CYT, NUC = "#EAF4E0", "#B4A7D6"


def blob(ax, cx, cy, r, k=7, amp=0.18, seed=0, fc=CYT):
    rng = np.random.default_rng(seed); th = np.linspace(0, 2 * np.pi, 200)
    rr = r * (1 + sum(amp / (j + 1) * np.sin((j + 2) * th + rng.uniform(0, 6)) for j in range(3)))
    ax.fill(cx + rr * np.cos(th), cy + rr * np.sin(th), fc=fc, ec=INK, lw=1.1)


def lab(ax, t, p, q, fs=8):
    ax.annotate(t, xy=p, xytext=q, fontsize=fs, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))


def fission(path):
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.3))
    for ax, t in zip(axs, ["(a) Simple binary fission – Amoeba\n(any plane)", "(b) Transverse binary fission – Paramecium", "(c) Longitudinal binary fission – Euglena"]):
        ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=9)
    ax = axs[0]; ax.set_xlim(0, 10); ax.set_ylim(-1.5, 4.5)
    blob(ax, 1.6, 1.5, 1.2, seed=1); ax.add_patch(Circle((1.6, 1.5), 0.35, fc=NUC, ec=INK))
    blob(ax, 4.9, 1.5, 1.0, seed=2); ax.add_patch(Ellipse((4.9, 1.5), 1.6, 1.3, fc=CYT, ec=INK, lw=1.1))
    ax.add_patch(Ellipse((4.9, 1.5), 1.6, 1.3, fc=CYT, ec="none")); ax.add_patch(Circle((4.45, 1.5), 0.25, fc=NUC, ec=INK)); ax.add_patch(Circle((5.35, 1.5), 0.25, fc=NUC, ec=INK))
    for s in (1, -1): blob(ax, 8.2, 1.5 + s * 1.4, 0.8, seed=3 + s); ax.add_patch(Circle((8.2, 1.5 + s * 1.4), 0.25, fc=NUC, ec=INK))
    arr(ax, (3.0, 1.5), (3.8, 1.5)); arr(ax, (6.0, 1.5), (7.2, 1.5))
    ax.text(1.6, -0.2, "parent", ha="center", fontsize=8); ax.text(4.9, -0.2, "nucleus\ndivides", ha="center", va="top", fontsize=8); ax.text(9.1, 1.5, "2 daughter\namoebae", fontsize=8, va="center")
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(-1.5, 4.5)
    def param(cx, cy, L, ang=0, nuc=1):
        e = Ellipse((cx, cy), L, L * 0.38, angle=ang, fc="#FFF2CC", ec=INK, lw=1.1); ax.add_patch(e)
        th = np.linspace(0, 2 * np.pi, 40)
        for t in th: ax.plot([cx + (L / 2) * math.cos(t) * math.cos(math.radians(ang)) - (L * 0.19) * math.sin(t) * math.sin(math.radians(ang))],
                             [cy + (L / 2) * math.cos(t) * math.sin(math.radians(ang)) + (L * 0.19) * math.sin(t) * math.cos(math.radians(ang))], ".", color=GREY, ms=1.5)
        for k in range(nuc): ax.add_patch(Ellipse((cx + (k - (nuc - 1) / 2) * L * 0.35 * math.cos(math.radians(ang)), cy + (k - (nuc - 1) / 2) * L * 0.35 * math.sin(math.radians(ang))), L * 0.16, L * 0.1, angle=ang, fc=NUC, ec=INK, lw=0.8))
    param(1.8, 1.5, 3.2); arr(ax, (3.5, 1.5), (4.2, 1.5))
    param(6.0, 2.3, 2.6, nuc=2); ax.plot([6.0, 6.0], [1.75, 2.85], color=RED, lw=1.4, ls="--"); ax.text(6.0, 3.0, "transverse\nconstriction", ha="center", fontsize=7.5, color=RED)
    param(5.2, -0.2, 1.5); param(7.0, -0.2, 1.5); arr(ax, (6.0, 1.6), (6.0, 0.4))
    ax.text(8.0, -0.25, "2 daughter\nparamecia", fontsize=8, va="center"); ax.text(1.8, 0.6, "parent (cilia)", ha="center", fontsize=8)
    ax = axs[2]; ax.set_xlim(0, 10); ax.set_ylim(-1.5, 4.5)
    def eug(cx, cy, L, half=0):
        pts = [(cx, cy + L / 2), (cx + L * 0.18, cy + L * 0.2), (cx + L * 0.15, cy - L * 0.25), (cx, cy - L / 2), (cx - L * 0.15, cy - L * 0.25), (cx - L * 0.18, cy + L * 0.2)]
        ax.add_patch(Polygon(pts, closed=True, fc="#C5E0B4", ec=INK, lw=1.1)); ax.add_patch(Circle((cx, cy - L * 0.05), L * 0.07, fc=NUC, ec=INK, lw=0.7))
        ax.plot(cx, cy + L * 0.33, "o", color=RED, ms=3)
        tt = np.linspace(0, 1, 30); ax.plot(cx + 0.15 * np.sin(tt * 12), cy + L / 2 + tt * L * 0.45, color=INK, lw=0.8)
    eug(1.7, 1.3, 2.4); arr(ax, (2.8, 1.3), (3.8, 1.3))
    eug(4.9, 1.3, 2.4); ax.plot([4.9, 4.9], [0.1, 2.5], color=RED, ls="--", lw=1.3); ax.text(4.9, -0.5, "longitudinal\nsplit", ha="center", fontsize=7.5, color=RED)
    arr(ax, (6.1, 1.3), (6.9, 1.3)); eug(7.7, 1.3, 2.0); eug(9.2, 1.3, 2.0)
    ax.text(0.2, 3.8, "flagellum", fontsize=7.5); ax.text(2.4, 1.9, "eye spot", fontsize=7.5, color=RED)
    return save(fig, path)


def multiple(path):
    fig, ax = plt.subplots(figsize=(8.4, 2.6)); ax.set_xlim(0, 17); ax.set_ylim(-0.8, 3.8); ax.set_aspect("equal"); ax.axis("off")
    blob(ax, 1.4, 1.6, 1.1, seed=5); ax.add_patch(Circle((1.4, 1.6), 0.3, fc=NUC, ec=INK)); ax.text(1.4, -0.3, "parent Amoeba\n(adverse conditions)", ha="center", va="top", fontsize=8)
    for i, (cx, n) in enumerate([(5.0, 1), (8.4, 8), (11.8, 8)]):
        ax.add_patch(Circle((cx, 1.6), 1.15, fc="#FFE699", ec=INK, lw=2.4)); ax.add_patch(Circle((cx, 1.6), 1.0, fc=CYT, ec=INK, lw=0.8))
        if n == 1: ax.add_patch(Circle((cx, 1.6), 0.3, fc=NUC, ec=INK))
        else:
            for k in range(n):
                a = 2 * math.pi * k / n; ax.add_patch(Circle((cx + 0.55 * math.cos(a), 1.6 + 0.55 * math.sin(a)), 0.13, fc=NUC, ec=INK, lw=0.6))
                if i == 2: ax.plot([cx, cx + 1.0 * math.cos(a + math.pi / n)], [1.6, 1.6 + 1.0 * math.sin(a + math.pi / n)], color=INK, lw=0.6)
    ax.text(5.0, -0.3, "cyst (protective\ncovering)", ha="center", va="top", fontsize=8); ax.text(8.4, -0.3, "repeated nuclear\ndivisions", ha="center", va="top", fontsize=8)
    ax.text(11.8, -0.3, "cytoplasm divides\n→ amoebulae", ha="center", va="top", fontsize=8)
    for k in range(6):
        a = 2 * math.pi * k / 6; blob(ax, 15.2 + 1.1 * math.cos(a), 1.6 + 1.1 * math.sin(a), 0.33, seed=10 + k); ax.add_patch(Circle((15.2 + 1.1 * math.cos(a), 1.6 + 1.1 * math.sin(a)), 0.1, fc=NUC, ec=INK, lw=0.5))
    ax.text(15.2, 1.6, "cyst\nbursts", ha="center", va="center", fontsize=7.5); ax.text(15.2, -0.3, "many amoebulae released\n(favourable conditions)", ha="center", va="top", fontsize=8)
    for a, b in [(2.6, 3.7), (6.3, 7.1), (9.7, 10.5), (13.1, 13.8)]: arr(ax, (a, 1.6), (b, 1.6))
    return save(fig, path)


def yeast(path):
    fig, ax = plt.subplots(figsize=(7.6, 2.5)); ax.set_xlim(0, 16); ax.set_ylim(-1.2, 3.6); ax.set_aspect("equal"); ax.axis("off")
    def cell(cx, cy, r, nuc=((0, 0),)):
        ax.add_patch(Ellipse((cx, cy), 2 * r, 1.7 * r, fc="#FFF2CC", ec=INK, lw=1.1))
        for dx, dy in nuc: ax.add_patch(Circle((cx + dx, cy + dy), 0.22 * r / 0.9, fc=NUC, ec=INK, lw=0.7))
    cell(1.4, 1.4, 1.0); ax.text(1.4, -0.3, "parent cell", ha="center", fontsize=8)
    cell(5.0, 1.4, 1.0, ((-0.3, 0), (0.3, 0))); ax.text(5.0, 3.1, "nucleus divides (mitosis)", ha="center", fontsize=8)
    cell(8.6, 1.3, 1.0, ((-0.3, -0.1),)); ax.add_patch(Circle((9.15, 2.25), 0.42, fc="#FFF2CC", ec=INK, lw=1.1)); ax.add_patch(Circle((9.15, 2.25), 0.13, fc=NUC, ec=INK, lw=0.6))
    ax.text(8.6, -0.3, "bulge = bud; one nucleus enters", ha="center", fontsize=8)
    cell(12.2, 1.2, 1.0, ((0, -0.1),)); ax.add_patch(Circle((12.9, 2.4), 0.6, fc="#FFF2CC", ec=INK, lw=1.1)); ax.add_patch(Circle((12.9, 2.4), 0.16, fc=NUC, ec=INK, lw=0.6))
    ax.add_patch(Circle((14.9, 2.6), 0.42, fc="#FFF2CC", ec=INK, lw=1.0)); ax.add_patch(Circle((15.55, 3.15), 0.25, fc="#FFF2CC", ec=INK, lw=1.0))
    ax.text(13.4, -0.3, "bud grows, separates\n(may form chain)", va="top", ha="center", fontsize=8)
    for a, b in [(2.6, 3.8), (6.2, 7.4), (9.8, 11.0)]: arr(ax, (a, 1.4), (b, 1.4))
    return save(fig, path)


def frag_regen(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.0))
    ax = axs[0]; ax.set_xlim(0, 10); ax.set_ylim(-0.5, 4); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(a) Fragmentation – Spirogyra", fontsize=9.5)
    def fil(x0, y, n, w=0.75, gap=None):
        for k in range(n):
            x = x0 + k * w; ax.add_patch(Rectangle((x, y), w, 0.5, fc="#E2EFDA", ec=GREEN, lw=1))
            t = np.linspace(0, 1, 30); ax.plot(x + t * w, y + 0.25 + 0.17 * np.sin(t * 2 * np.pi * 1.5), color=GREEN, lw=1.4)
    fil(0.3, 3.0, 12); ax.text(9.6, 3.1, "filament", fontsize=8)
    arr(ax, (4.8, 2.9), (4.8, 2.1)); ax.text(5.0, 2.4, "breaks (plenty of water, nutrients)", fontsize=7.5)
    for x0, n in [(0.3, 3), (2.9, 4), (6.3, 3)]: fil(x0, 1.2, n)
    arr(ax, (4.8, 1.1), (4.8, 0.4)); ax.text(4.8, -0.1, "each fragment grows into a new filament (also Sycon)", ha="center", fontsize=7.5)
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(-0.5, 4); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(b) Regeneration – Planaria", fontsize=9.5)
    def plan(x, y, L, top=True, bot=True, cut=None):
        th = np.linspace(-math.pi / 2, math.pi / 2, 60)
        xs = list(x + 0.35 * np.cos(th) * (1 + 0.2 * np.sin(3 * th))); ys = list(y + L / 2 * np.sin(th))
        pts = list(zip(xs, ys)) + list(zip([2 * x - v for v in xs[::-1]], ys[::-1]))
        ax.add_patch(Polygon(pts, fc="#F8CBAD", ec=INK, lw=1.1))
        if top: ax.plot([x - 0.12, x + 0.12], [y + L * 0.36, y + L * 0.36], "o", color=INK, ms=2.5)
    plan(1.2, 2.0, 3.0); ax.plot([0.6, 1.8], [2.0, 2.0], color=RED, ls="--", lw=1.3); ax.text(1.9, 2.05, "cut", fontsize=7.5, color=RED)
    arr(ax, (2.2, 2.0), (3.2, 2.0))
    plan(4.0, 3.0, 1.4); plan(4.0, 1.0, 1.4, top=False)
    ax.text(4.6, 3.0, "head part", fontsize=7.5); ax.text(4.6, 1.0, "tail part", fontsize=7.5)
    arr(ax, (5.6, 2.0), (6.6, 2.0)); plan(7.4, 2.0, 3.0); plan(8.8, 2.0, 3.0)
    ax.text(8.1, 0.1, "2 complete Planaria", ha="center", fontsize=8)
    return save(fig, path)


def hydra(path):
    fig, ax = plt.subplots(figsize=(4.4, 3.4)); ax.set_xlim(-3, 4.2); ax.set_ylim(-0.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
    def body(x0, y0, h, w, ang=0, s=1.0):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        def T(px, py): return (x0 + (px * c - py * sn) * s, y0 + (px * sn + py * c) * s)
        outline = [T(-w / 2, 0), T(-w * 0.45, h), T(w * 0.45, h), T(w / 2, 0)]
        ax.add_patch(Polygon(outline, fc="#C5E0B4", ec=INK, lw=1.1))
        inner = [T(-w * 0.25, 0.25), T(-w * 0.22, h - 0.1), T(w * 0.22, h - 0.1), T(w * 0.25, 0.25)]
        ax.add_patch(Polygon(inner, fc="#FFF2CC", ec=INK, lw=0.6))
        for k, a in enumerate((-60, -30, 0, 30, 60)):
            r = math.radians(a + 90); tt = np.linspace(0, 1, 20)
            pts = [T(w * 0.35 * math.cos(r) + 1.2 * t * math.cos(r), h + 1.2 * t * math.sin(r) + 0.12 * math.sin(t * 9)) for t in tt]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color=GREEN, lw=1.4)
    body(0, 0, 3.0, 1.1)
    body(0.5, 1.4, 1.4, 0.55, ang=-55, s=1.0)
    lab(ax, "Parent Hydra", (-0.5, 1.0), (-3.0, 0.6)); lab(ax, "Bud (from regenerative\ncells of body wall)", (1.4, 1.9), (1.6, 0.2)); lab(ax, "Tentacles", (-0.9, 4.0), (-3.0, 4.6))
    ax.text(2.0, 4.8, "digestive cavity continuous\nwith parent; parent nourishes bud", fontsize=7.5, ha="center")
    return save(fig, path)


def vegetative(path):
    fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.0))
    for ax, t in zip(axs, ["(a) Potato tuber – ‘eyes’", "(b) Bryophyllum – buds on leaf margin", "(c) Sugarcane – buds at nodes"]):
        ax.set_xlim(0, 6); ax.set_ylim(0, 4.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(t, fontsize=9)
    ax = axs[0]; ax.add_patch(Ellipse((3, 2.0), 4.4, 2.6, angle=10, fc="#E2C79F", ec=INK, lw=1.2))
    for x, y in [(1.6, 2.3), (2.8, 3.0), (3.9, 2.4), (2.6, 1.3), (4.1, 1.5)]:
        ax.add_patch(Ellipse((x, y), 0.3, 0.14, fc="#7F6000")); ax.plot([x, x + 0.1, x + 0.05], [y + 0.05, y + 0.4, y + 0.6], color=GREEN, lw=1.2)
    lab(ax, "eye (bud) → new shoot", (2.85, 3.5), (3.2, 4.1))
    ax = axs[1]
    th = np.linspace(0, 2 * np.pi, 200); xs = 3 + 2.4 * np.cos(th); ys = 2.2 + 1.3 * np.sin(th)
    ax.fill(xs, ys, fc="#A9D18E", ec=INK, lw=1.2); ax.plot([0.6, 5.4], [2.2, 2.2], color=GREEN, lw=1)
    for a in np.linspace(0.3, 2 * np.pi - 0.3, 9):
        if abs(math.cos(a)) > 0.95: continue
        x, y = 3 + 2.4 * math.cos(a), 2.2 + 1.3 * math.sin(a)
        ax.plot(x, y, "o", color=RED, ms=3.5); ax.plot([x, x], [y, y + 0.35 * np.sign(math.sin(a))], color=GREEN, lw=1)
        ax.plot([x - 0.12, x, x + 0.12], [y + 0.45 * np.sign(math.sin(a)), y + 0.35 * np.sign(math.sin(a)), y + 0.45 * np.sign(math.sin(a))], color=GREEN, lw=1)
    lab(ax, "adventitious buds → plantlets", (3 + 2.4 * math.cos(1.0), 2.2 + 1.3 * math.sin(1.0)), (1.6, 4.25))
    ax = axs[2]
    for k in range(4):
        y0 = 0.2 + k * 1.05; ax.add_patch(Rectangle((2.6, y0), 0.8, 0.95, fc="#E2EFDA", ec=INK, lw=1))
        ax.add_patch(Rectangle((2.5, y0 + 0.95), 1.0, 0.12, fc="#A9D18E", ec=INK, lw=0.8))
        ax.add_patch(Ellipse((3.55, y0 + 1.05), 0.22, 0.32, fc="#C55A11", ec=INK, lw=0.6))
    lab(ax, "node with bud", (3.6, 2.15), (4.1, 2.9)); lab(ax, "internode", (2.65, 1.7), (0.4, 1.9))
    return save(fig, path)


def mucor(path):
    fig, ax = plt.subplots(figsize=(4.6, 3.6)); ax.set_xlim(-0.2, 7.5); ax.set_ylim(-0.4, 5.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 5.6, 0.7, fc="#E2C79F", ec=INK, lw=1.1)); ax.text(2.8, 0.3, "piece of bread", ha="center", fontsize=8)
    ax.plot(np.linspace(0.2, 5.4, 50), 0.85 + 0.08 * np.sin(np.linspace(0, 20, 50)), color=GREY, lw=1.2)
    for x in (0.9, 2.1, 3.3, 4.5):
        ax.plot([x, x + 0.05, x], [0.85, 2.6, 3.6], color=INK, lw=1.0)
        ax.add_patch(Circle((x, 3.95), 0.38, fc="#404040" if x != 3.3 else "none", ec=INK, lw=1))
        for k in range(3): ax.plot([x - 0.15 + 0.15 * k, x - 0.25 + 0.25 * k], [0.7, 0.35], color="#7F6000", lw=0.7)
    for k in range(14): a = 2 * math.pi * k / 14; ax.plot(3.3 + 0.55 * math.cos(a) + 0.2 * math.cos(3 * a), 3.95 + 0.55 * math.sin(a) + 0.2 * math.sin(2 * a), "o", color=INK, ms=2)
    lab(ax, "Sporangium", (4.85, 4.05), (5.4, 4.8)); lab(ax, "Spores released\n(sporangium bursts)", (3.9, 4.2), (5.2, 3.3)); lab(ax, "Hyphae\n(sporangiophore)", (4.55, 2.3), (5.4, 1.8))
    lab(ax, "Rhizoids", (4.75, 0.4), (5.8, 0.3)); lab(ax, "fungal mycelium", (1.5, 0.9), (-0.2, 1.6))
    return save(fig, path)


def flower(path):
    fig, ax = plt.subplots(figsize=(5.2, 5.4)); ax.set_xlim(-5, 5.2); ax.set_ylim(-5.8, 4.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((-0.25, -4.5), 0.5, 2.0, fc="#A9D18E", ec=INK, lw=1))
    ax.add_patch(Wedge((0, -2.4), 1.4, 0, 180, fc="#A9D18E", ec=INK, lw=1))   # thalamus
    for s in (-1, 1):
        ax.add_patch(Polygon([(s * 0.8, -2.2), (s * 3.0, -1.6), (s * 2.7, -0.9), (s * 0.9, -1.6)], fc="#70AD47", ec=INK, lw=1))     # sepal
        ax.add_patch(Ellipse((s * 2.2, 0.9), 1.7, 4.6, angle=s * -35, fc="#F4B6C2", ec=INK, lw=1, zorder=0))  # petal
        for dx in (0.6, 1.1):   # stamens
            x = s * dx; ax.plot([x, x * 1.35], [-1.4, 1.9], color="#BF9000", lw=1.3)
            ax.add_patch(Ellipse((x * 1.35, 2.15), 0.35, 0.6, fc="#FFC000", ec=INK, lw=0.8))
    ax.add_patch(Ellipse((0, -1.1), 1.0, 1.3, fc="#C5E0B4", ec=INK, lw=1.1))      # ovary
    for y in (-1.4, -1.0, -0.7): ax.add_patch(Circle((0, y), 0.1, fc="white", ec=INK, lw=0.6))
    ax.add_patch(Rectangle((-0.1, -0.45), 0.2, 2.9, fc="#C5E0B4", ec=INK, lw=1))   # style
    ax.add_patch(Ellipse((0, 2.6), 0.75, 0.38, fc="#548235", ec=INK, lw=1))         # stigma
    L = [("Stigma", (0.35, 2.65), (1.0, 4.3)), ("Style", (0.1, 1.3), (-4.8, 4.2)), ("Ovary", (0.45, -1.1), (2.6, -2.4)), ("Ovule", (0.08, -1.0), (-4.8, 0.4)),
         ("Anther", (1.55, 2.2), (2.6, 3.95)), ("Filament", (-1.25, 0.7), (-4.8, 1.6)), ("Petal (corolla)", (-3.5, 2.6), (-4.8, 3.4)), ("Sepal (calyx)", (-2.6, -1.4), (-4.8, -1.0)),
         ("Thalamus", (-1.0, -2.2), (-4.8, -2.6)), ("Pedicel", (-0.25, -3.6), (-4.8, -3.8))]
    for t, p, q in L: lab(ax, t, p, q, 8.5)
    ax.text(-2.6, -5.4, "Stamen = anther + filament (androecium ♂)", fontsize=8, color="#BF9000", ha="center")
    ax.text(2.6, -5.0, "Carpel = stigma + style + ovary\n(gynoecium ♀)", fontsize=8, color=GREEN, ha="center", va="top")
    return save(fig, path)


def double_fert(path):
    fig, ax = plt.subplots(figsize=(5.6, 4.8)); ax.set_xlim(-4.6, 5.4); ax.set_ylim(-5.0, 4.9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Ellipse((0, -1.0), 5.2, 5.4, fc="#E2EFDA", ec=INK, lw=1.3))     # ovule
    ax.add_patch(Ellipse((0, -1.0), 2.6, 4.2, fc="#FFF8E7", ec=INK, lw=1.1))     # embryo sac
    ax.plot([-0.35, -0.2], [1.65, 1.0], color=INK, lw=0.8); ax.plot([0.35, 0.2], [1.65, 1.0], color=INK, lw=0.8)  # micropyle edges
    # egg apparatus at micropylar (top) end
    ax.add_patch(Ellipse((0, 0.2), 0.75, 0.95, fc="#F4B6C2", ec=INK, lw=1)); ax.add_patch(Circle((0, 0.1), 0.17, fc=PURPLE))
    for s in (-1, 1): ax.add_patch(Ellipse((s * 0.6, 0.55), 0.5, 0.8, fc="#FCE4EC", ec=INK, lw=0.9)); ax.add_patch(Circle((s * 0.6, 0.6), 0.1, fc=GREY))
    for s in (-1, 1): ax.add_patch(Circle((s * 0.22, -1.1), 0.17, fc=ORANGE, ec=INK, lw=0.8))   # polar nuclei
    for x, y in [(-0.45, -2.5), (0.45, -2.5), (0, -2.85)]: ax.add_patch(Circle((x, y), 0.27, fc="#DDEBF7", ec=INK, lw=0.8)); ax.add_patch(Circle((x, y), 0.08, fc=GREY))
    # pollen tube from stigma above
    tt = np.linspace(0, 1, 60); xs = -2.8 + 2.8 * tt ** 1.5 + 0.2 * np.sin(tt * 8); ys = 4.4 - 3.7 * tt
    ax.plot(xs, ys, color="#BF9000", lw=3); ax.add_patch(Circle((-2.8, 4.4), 0.35, fc="#FFC000", ec=INK))
    ax.plot(0.2, 1.0, "o", color=BLUE, ms=6); ax.plot(-0.15, 0.95, "o", color=BLUE, ms=6)
    arr(ax, (-0.15, 0.85), (-0.02, 0.32), c=BLUE, lw=1.2, ms=10); arr(ax, (0.2, 0.9), (0.2, -0.95), c=BLUE, lw=1.2, ms=10, rad=-0.3)
    L = [("Pollen grain (on stigma)", (-2.6, 4.5), (-4.6, 3.7)), ("Pollen tube", (-1.2, 2.7), (-4.6, 2.6)), ("2 male gametes", (0.2, 1.05), (1.6, 2.4)),
         ("Egg cell", (-0.25, 0.0), (-4.6, 0.4)), ("Synergids", (0.8, 0.6), (2.9, 1.2)), ("Polar nuclei (2)", (0.35, -1.1), (2.9, -0.6)),
         ("Antipodals", (0.65, -2.5), (2.9, -2.4)), ("Embryo sac", (-1.25, -1.6), (-4.6, -1.6)), ("Ovule", (-2.4, -2.8), (-4.6, -3.3))]
    for t, p, q in L: lab(ax, t, p, q, 8.5)
    ax.text(1.4, -4.55, "♂ + egg → zygote (2n)\n♂ + 2 polar nuclei → endosperm (3n)", fontsize=8, color=BLUE, ha="center")
    return save(fig, path)


def male(path):
    fig, ax = plt.subplots(figsize=(5.6, 5.8)); ax.set_xlim(-5, 5.4); ax.set_ylim(-5.4, 4.9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Ellipse((0, 2.8), 2.6, 2.2, fc="#FFE699", ec=INK, lw=1.2)); ax.text(0, 2.9, "Urinary\nbladder", ha="center", va="center", fontsize=8)
    for s in (-1, 1):
        ax.add_patch(Ellipse((s * 1.25, 1.55), 0.55, 1.4, angle=s * -25, fc="#C5E0B4", ec=INK, lw=1))    # seminal vesicle
    ax.add_patch(Ellipse((0, 1.1), 1.3, 0.9, fc="#F4B183", ec=INK, lw=1.1))                              # prostate
    ax.add_patch(Rectangle((-0.13, -2.4), 0.26, 3.3, fc="#FFF2CC", ec=INK, lw=0.9))                         # urethra
    for s in (-1, 1): ax.add_patch(Circle((s * 0.45, 0.1), 0.22, fc="#9DC3E6", ec=INK, lw=0.9))            # Cowper's
    ax.add_patch(FancyBboxPatch((-0.45, -4.2), 0.9, 2.6, boxstyle="round,pad=0,rounding_size=0.4", fc="#F8CBAD", ec=INK, lw=1.1, zorder=0))  # penis
    ax.add_patch(Rectangle((-0.13, -4.1), 0.26, 2.6, fc="#FFF2CC", ec=INK, lw=0.6))
    ax.add_patch(Ellipse((0, -3.0), 4.6, 2.4, fc="#FBE5D6", ec=INK, lw=1.1, ls="--", zorder=-1))           # scrotum
    for s in (-1, 1):
        cx = s * 1.45; ax.add_patch(Ellipse((cx, -3.1), 1.0, 1.5, fc="#F4CCCC", ec=INK, lw=1.1))            # testis
        for k in range(4): ax.plot(cx - 0.3 + 0.2 * k + 0.05 * np.sin(np.linspace(0, 12, 20)), np.linspace(-3.6, -2.6, 20), color=RED, lw=0.5)
        ax.add_patch(Ellipse((cx + s * 0.62, -2.9), 0.32, 1.5, fc="#D9D2E9", ec=INK, lw=0.9))               # epididymis
        t = np.linspace(0, 1, 80)[:, None]    # vas deferens: epididymis -> up and over bladder -> ejaculatory duct
        P = np.array([[cx + s * 0.62, -2.2], [s * 3.3, 2.6], [s * 1.7, 4.7], [s * 0.4, 1.45]])
        C = (1 - t) ** 3 * P[0] + 3 * (1 - t) ** 2 * t * P[1] + 3 * (1 - t) * t ** 2 * P[2] + t ** 3 * P[3]; xs, ys = C[:, 0], C[:, 1]
        ax.plot(xs, ys, color=BLUE, lw=1.6)
    L = [("Seminal vesicle", (1.4, 1.9), (2.8, 2.0)), ("Prostate gland", (0.6, 1.0), (2.8, 0.9)), ("Cowper’s gland", (0.6, 0.1), (2.8, -0.1)),
         ("Vas deferens", (-2.55, 2.5), (-5.0, 3.8)), ("Urethra (urinogenital duct)", (-0.1, -0.8), (-5.0, -0.8)), ("Penis", (-0.4, -3.9), (-2.4, -5.2)),
         ("Testis", (1.6, -3.4), (3.0, -4.6)), ("Epididymis", (2.2, -2.6), (3.0, -1.6)), ("Scrotum", (-2.2, -3.6), (-5.0, -3.4)), ("Ejaculatory duct", (-0.35, 1.45), (-5.0, 1.6))]
    for t, p, q in L: lab(ax, t, p, q, 8.5)
    return save(fig, path)


def female(path):
    fig, ax = plt.subplots(figsize=(6.4, 4.6)); ax.set_xlim(-6, 6); ax.set_ylim(-4.6, 3.8); ax.set_aspect("equal"); ax.axis("off")
    # uterus: inverted pear
    th = np.linspace(0, np.pi, 80)
    top = [(1.6 * math.cos(t), 1.0 + 0.9 * math.sin(t)) for t in th]
    body = top + [(-1.6, 1.0), (-0.55, -1.4), (0.55, -1.4), (1.6, 1.0)]
    ax.add_patch(Polygon([(1.6, 1.0)] + top[1:] + [(-1.6, 1.0), (-0.55, -1.4), (0.55, -1.4)], fc="#F4B6C2", ec=INK, lw=1.3))
    inner = [(1.0 * math.cos(t), 1.0 + 0.5 * math.sin(t)) for t in th]
    ax.add_patch(Polygon([(1.0, 1.0)] + inner[1:] + [(-1.0, 1.0), (-0.15, -1.2), (0.15, -1.2)], fc="#FCE4EC", ec=INK, lw=0.8))
    ax.add_patch(Rectangle((-0.55, -2.2), 1.1, 0.8, fc="#F4B6C2", ec=INK, lw=1.1))     # cervix
    ax.add_patch(Rectangle((-0.12, -2.2), 0.24, 0.8, fc="#FCE4EC", ec=INK, lw=0.6))
    ax.add_patch(Polygon([(-0.6, -2.2), (0.6, -2.2), (0.75, -4.3), (-0.75, -4.3)], fc="#F8CBAD", ec=INK, lw=1.1))   # vagina
    for s in (-1, 1):
        t = np.linspace(0, 1, 60); xs = s * (1.5 + 3.2 * t); ys = 1.6 + 0.9 * np.sin(np.pi * t) - 0.5 * t
        ax.plot(xs, ys, color="#C00000", lw=5, solid_capstyle="butt"); ax.plot(xs, ys, color="#FCE4EC", lw=1.6)
        ex, ey = xs[-1], ys[-1]
        for k in range(6):
            a = math.radians(-100 + k * 22); ax.plot([ex, ex + s * 0.6 * math.cos(a) * -1 * -1], [ey, ey + 0.6 * math.sin(a)], color="#C00000", lw=1.3)
        ax.add_patch(Ellipse((s * 3.4, 0.4), 1.5, 0.95, fc="#FFE699", ec=INK, lw=1.1))
        for (dx, dy, r) in [(-0.3, 0.1, 0.13), (0.25, -0.1, 0.2), (0.0, 0.25, 0.09)]: ax.add_patch(Circle((s * 3.4 + dx, 0.4 + dy), r, fc="white", ec=INK, lw=0.6))
        ax.plot([s * 1.5, s * 2.7], [0.9, 0.45], color=INK, lw=0.8)      # ovarian ligament
    ax.add_patch(Circle((3.2, 2.0), 0.12, fc="white", ec=INK)); ax.plot(3.2, 2.0, ".", color=PURPLE)
    L = [("Oviduct (Fallopian tube)", (-3.0, 2.35), (-6.0, 3.4)), ("Funnel with cilia\n(fimbriae)", (-4.9, 0.9), (-6.0, -0.4)), ("Ovary", (-3.6, 0.1), (-5.0, -1.5)),
         ("Uterus (endometrium lining)", (1.2, 1.7), (2.2, 3.4)), ("Cervix", (0.55, -1.8), (2.4, -1.8)), ("Vagina", (0.6, -3.4), (2.4, -3.6)),
         ("Ovum entering oviduct", (3.3, 2.0), (3.6, 2.9))]
    for t, p, q in L: lab(ax, t, p, q, 8.5)
    return save(fig, path)


def sexdet(path):
    fig, ax = plt.subplots(figsize=(6.0, 3.9)); ax.set_xlim(0, 12); ax.set_ylim(-0.9, 7.2); ax.axis("off")
    box(ax, 0.6, 5.8, 4.4, 1.0, "Father 44 + XY", B, 10); box(ax, 7.0, 5.8, 4.4, 1.0, "Mother 44 + XX", P, 10)
    ax.text(6.0, 6.25, "×", fontsize=16, ha="center", va="center")
    for x, t in [(0.4, "22 + X"), (2.9, "22 + Y")]: box(ax, x, 3.6, 2.2, 0.9, t, B, 9.5)
    box(ax, 7.6, 3.6, 3.2, 0.9, "22 + X (only)", P, 9.5)
    ax.text(5.0, 5.15, "sperms (2 types)", fontsize=8, ha="left"); ax.text(9.4, 5.15, "ova (1 type)", fontsize=8, ha="left")
    arr(ax, (2.0, 5.8), (1.5, 4.5)); arr(ax, (3.6, 5.8), (4.0, 4.5)); arr(ax, (9.2, 5.8), (9.2, 4.5))
    box(ax, 1.0, 0.6, 4.0, 1.1, "Girl\n44 + XX", P, 10); box(ax, 7.0, 0.6, 4.0, 1.1, "Boy\n44 + XY", B, 10)
    arr(ax, (1.5, 3.6), (2.6, 1.7)); arr(ax, (8.4, 3.6), (3.6, 1.7), c=GREY); arr(ax, (4.0, 3.6), (8.2, 1.7)); arr(ax, (9.6, 3.6), (9.4, 1.7), c=GREY)
    ax.text(6.0, -0.35, "Sex of child depends on the sperm (X or Y) from father", fontsize=8.5, ha="center", color=RED,
            bbox=dict(fc="white", ec=RED, boxstyle="round,pad=0.25"))
    return save(fig, path)


def menstrual(path):
    fig, axs = plt.subplots(3, 1, figsize=(7.6, 6.4), sharex=True, gridspec_kw=dict(height_ratios=[1.2, 1.0, 0.9]))
    d = np.linspace(0, 28, 400); g = lambda m, s: np.exp(-((d - m) / s) ** 2)
    FSH = 0.35 + 0.25 * g(3, 4) + 0.45 * g(14, 0.9); LH = 0.15 + 1.4 * g(14, 0.9); EST = 0.2 + 0.95 * g(12.5, 2.2) + 0.45 * g(21, 3.0)
    PRO = 0.08 + 1.1 * g(21, 3.4)
    ax = axs[0]; ax.set_title("(a) Pituitary and ovarian hormones (blood level, relative)", fontsize=9, loc="left")
    for y, c, t in [(FSH, BLUE, "FSH"), (LH, RED, "LH"), (EST, GREEN, "Estrogen"), (PRO, PURPLE, "Progesterone")]: ax.plot(d, y, color=c, lw=1.8, label=t)
    ax.legend(fontsize=7.5, ncol=4, loc="upper left", frameon=False); ax.set_yticks([]); ax.set_ylim(0, 2.0)
    ax.annotate("LH surge →\novulation (day 14)", xy=(14, 1.52), xytext=(17.5, 1.55), fontsize=7.5, arrowprops=dict(arrowstyle="->", lw=0.7))
    ax = axs[1]; ax.set_title("(b) Ovary", fontsize=9, loc="left"); ax.set_ylim(-1, 1); ax.set_yticks([]); ax.set_aspect("auto")
    for x, r in [(1.5, 0.18), (5, 0.28), (9, 0.42), (12.6, 0.6)]:
        ax.add_patch(Ellipse((x, 0), r * 2.2, r * 1.6, fc="#FFF2CC", ec=INK, lw=1)); ax.add_patch(Circle((x - r * 0.3, 0.05), r * 0.3, fc="#F4B6C2", ec=INK, lw=0.6))
    ax.add_patch(Ellipse((14.5, 0), 1.3, 1.0, fc="none", ec=INK, lw=1, ls="--")); ax.add_patch(Circle((15.6, 0.55), 0.22, fc="#F4B6C2", ec=INK)); ax.text(15.9, 0.6, "ovum", fontsize=7)
    ax.add_patch(Ellipse((20, 0), 2.2, 1.3, fc="#FFD966", ec=INK, lw=1)); ax.add_patch(Ellipse((25.8, 0), 1.2, 0.8, fc="#EDEDED", ec=INK, lw=1))
    for x, t in [(5, "follicle grows (FSH),\nsecretes estrogen"), (14.5, "ovulation"), (20, "corpus luteum\n(progesterone)"), (25.8, "corpus\nalbicans")]:
        ax.text(x, -0.95, t, ha="center", va="bottom", fontsize=7.2)
    ax = axs[2]; ax.set_title("(c) Uterus – endometrium", fontsize=9, loc="left"); ax.set_yticks([])
    th = np.where(d < 5, 0.9 - 0.14 * d, np.where(d < 14, 0.2 + 0.07 * (d - 5), np.minimum(0.83 + 0.045 * (d - 14), 1.35)))
    ax.fill_between(d, 0, th, color="#F4B6C2", ec=INK, lw=0.8); ax.fill_between(d[d < 5], 0, th[d < 5], color="#C00000", alpha=0.6)
    ax.set_ylim(0, 2.0)
    for x, t in [(2.5, "menstruation\n(~5 days)"), (9.5, "regeneration\n(estrogen)"), (21.5, "secretory phase – glands active,\nready for implantation (progesterone)")]:
        ax.text(x, 1.95, t, ha="center", va="top", fontsize=7.2)
    ax.set_xticks([0, 5, 14, 21, 28]); ax.set_xlabel("Day of cycle (28-day cycle)", fontsize=8.5); ax.tick_params(labelsize=8)
    for a in axs:
        for s in ("top", "right"): a.spines[s].set_visible(False)
        a.axvline(14, color=GREY, lw=0.7, ls=":")
    fig.tight_layout(); return save(fig, path)


def ivf(path):
    fig, axs = plt.subplots(1, 2, figsize=(10.0, 3.2))
    ax = axs[0]; ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off"); ax.set_title("(a) IVF – In Vitro Fertilisation", fontsize=9.5)
    box(ax, 0.2, 4.2, 3.4, 1.1, "Ovum from\nwoman’s ovary", P, 7.5); box(ax, 0.2, 1.4, 3.4, 1.1, "Sperms from husband\n(or sperm bank)", B, 7.5)
    box(ax, 4.6, 2.7, 3.2, 1.3, "Fertilisation in\ntest tube / dish", Y, 7.5); box(ax, 8.7, 2.7, 3.1, 1.3, "Embryo implanted\nin her uterus", G, 7.5)
    arr(ax, (3.6, 4.6), (4.6, 3.6)); arr(ax, (3.6, 1.9), (4.6, 3.1)); arr(ax, (7.8, 3.35), (8.7, 3.35))
    ax.text(6.0, 0.6, "for low sperm count, blocked oviduct", ha="center", fontsize=8, style="italic")
    ax = axs[1]; ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off"); ax.set_title("(b) Surrogacy", fontsize=9.5)
    box(ax, 0.2, 4.2, 3.4, 1.1, "Ovum of woman\n(cannot carry baby)", P, 7.5); box(ax, 0.2, 1.4, 3.4, 1.1, "Sperms of\nher husband", B, 7.5)
    box(ax, 4.6, 2.7, 3.0, 1.3, "IVF in\ntest tube", Y, 7.5); box(ax, 8.5, 2.7, 3.3, 1.3, "Embryo in uterus of\nsurrogate mother", O, 7.5)
    arr(ax, (3.6, 4.6), (4.6, 3.6)); arr(ax, (3.6, 1.9), (4.6, 3.1)); arr(ax, (7.6, 3.35), (8.5, 3.35))
    ax.text(6.0, 0.6, "for problems of implantation in uterus", ha="center", fontsize=8, style="italic")
    return save(fig, path)


def twins(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.6, 3.6))
    def egg(ax, x, y, r=0.45, c="#F4B6C2"): ax.add_patch(Circle((x, y), r, fc=c, ec=INK, lw=1)); ax.add_patch(Circle((x, y), r * 0.3, fc=PURPLE))
    def sperm(ax, x, y):
        ax.add_patch(Ellipse((x, y), 0.3, 0.18, fc=BLUE, ec=INK, lw=0.5)); t = np.linspace(0, 1, 20); ax.plot(x - 0.15 - 0.8 * t, y + 0.08 * np.sin(t * 18), color=BLUE, lw=0.8)
    ax = axs[0]; ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(a) Monozygotic (identical) twins", fontsize=9.5)
    egg(ax, 2.0, 5.6); sperm(ax, 1.2, 5.9); ax.text(3.0, 5.6, "1 ovum + 1 sperm", fontsize=8, va="center")
    arr(ax, (2.0, 5.0), (2.0, 4.2)); egg(ax, 2.0, 3.6, 0.5, "#FFE699"); ax.text(3.0, 3.6, "1 zygote → embryo", fontsize=8, va="center")
    arr(ax, (1.8, 3.0), (1.0, 2.0)); arr(ax, (2.2, 3.0), (3.0, 2.0)); ax.text(3.6, 2.6, "cells separate into 2 groups\n(within 8 days)", fontsize=7.5)
    for x in (0.8, 3.2): ax.add_patch(Circle((x, 1.4), 0.5, fc="#C5E0B4", ec=INK))
    ax.text(2.0, 0.3, "same genes, same sex, look alike\n(after 8 days → risk of conjoined twins)", ha="center", fontsize=7.5)
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(b) Dizygotic (fraternal) twins", fontsize=9.5)
    for x in (2.0, 5.0): egg(ax, x, 5.6); sperm(ax, x - 0.8, 5.9); arr(ax, (x, 5.0), (x, 4.2)); egg(ax, x, 3.6, 0.5, "#FFE699"); arr(ax, (x, 3.0), (x, 2.0))
    ax.add_patch(Circle((2.0, 1.4), 0.5, fc="#C5E0B4", ec=INK)); ax.add_patch(Circle((5.0, 1.4), 0.5, fc="#BDD7EE", ec=INK))
    ax.text(6.2, 5.6, "2 ova + 2 sperms", fontsize=8, va="center"); ax.text(6.2, 3.6, "2 zygotes", fontsize=8, va="center"); ax.text(6.2, 1.4, "2 embryos,\nimplanted separately", fontsize=8, va="center")
    ax.text(3.5, 0.3, "genetically different; same or different sex", ha="center", fontsize=7.5)
    return save(fig, path)


POP = [(1901, 238396327), (1911, 252093390), (1921, 251321213), (1931, 278977238), (1941, 318660580), (1951, 358142161),
       (1961, 439234771), (1971, 548159652), (1981, 683329097), (1991, 846421039), (2001, 1028610328), (2011, 1210854977)]


def population(path):
    fig, ax = plt.subplots(figsize=(6.6, 3.2))
    yrs = [a for a, b in POP]; v = [b / 1e7 for a, b in POP]
    bars = ax.bar(yrs, v, width=6.5, color=["#9DC3E6"] * 5 + [BLUE] * 7, ec=INK, lw=0.6)
    for x, y in zip(yrs, v): ax.text(x, y + 2, f"{y:.1f}", ha="center", fontsize=7)
    ax.set_ylabel("Population (crore)", fontsize=8.5); ax.set_xticks(yrs); ax.tick_params(labelsize=7.5); ax.set_ylim(0, 135)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.text(1903, 110, "India’s population (textbook data)\n1921: only decade with a fall", fontsize=8)
    return save(fig, path)


ALL = dict(fission=fission, multiple=multiple, yeast=yeast, frag_regen=frag_regen, hydra=hydra, vegetative=vegetative, mucor=mucor, flower=flower,
           double_fert=double_fert, male=male, female=female, sexdet=sexdet, menstrual=menstrual, ivf=ivf, twins=twins, population=population)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
