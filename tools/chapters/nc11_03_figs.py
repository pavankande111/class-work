"""Diagrams for Notes – Chemistry XI, Ch 3 Some Analytical Techniques."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon, Ellipse, FancyBboxPatch, Wedge
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"
WATER, SAND = "#BDD7EE", "#E4C590"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def lab(ax, x, y, tx, ty, s, ha="left"):
    ax.annotate(s, xy=(x, y), xytext=(tx, ty), fontsize=8.5, ha=ha, va="center",
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))


def overview(path):
    fig, ax = new(10, 4.2)
    box(ax, 3.3, 3.55, 3.4, 0.55, "Purification & separation", P, 11)
    heads = [(0.0, "Solids", B), (2.55, "Liquids", G), (5.1, "Solute in water", O), (7.65, "Mixtures (any)", L)]
    subs = [["Filtration", "Crystallization", "Fractional\ncrystallization"],
            ["Simple distillation", "Fractional\ndistillation", "Reduced-pressure\ndistillation"],
            ["Solvent extraction", "Continuous\n(Soxhlet) extraction"],
            ["Column chrom.", "TLC", "Paper chrom."]]
    for (x, h, c), ss in zip(heads, subs):
        box(ax, x, 2.45, 2.3, 0.5, h, c, 10); arr(ax, (5.0, 3.55), (x + 1.15, 2.95), lw=1)
        for j, s in enumerate(ss):
            box(ax, x + 0.15, 1.55 - j * 0.72, 2.0, 0.58, s, "white", 8.3, bold=False, ec=GREY)
    ax.text(5.0, -0.75, "basis of every method: a difference in a PHYSICAL property – solubility, boiling point, adsorption or partition",
            ha="center", fontsize=8.5, style="italic")
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(-0.95, 4.2); return save(fig, path)


def funnel(ax, cx, top, w=1.0, h=0.9, stem=0.9, paper=True):
    ax.add_patch(Polygon([(cx - w / 2, top), (cx + w / 2, top), (cx + 0.06, top - h), (cx - 0.06, top - h)], fc="white", ec=INK, lw=1.3))
    if paper:
        ax.add_patch(Polygon([(cx - w / 2 + 0.08, top - 0.04), (cx + w / 2 - 0.08, top - 0.04), (cx, top - h + 0.08)], fc="#F7F7F7", ec=GREY, lw=0.8))
    ax.add_patch(Rectangle((cx - 0.06, top - h - stem), 0.12, stem, fc="white", ec=INK, lw=1.2))


def beaker(ax, x, y, w, h, fill=0.0, fc=WATER):
    if fill: ax.add_patch(Rectangle((x, y), w, h * fill, fc=fc, ec="none"))
    ax.plot([x, x, x + w, x + w], [y + h, y, y, y + h], color=INK, lw=1.4)


def filtration(path):
    fig, ax = new(10, 4.4)
    # simple filtration
    ax.plot([0.2, 0.2], [0.0, 4.0], color=INK, lw=2); ax.plot([0.2, 1.25], [3.0, 3.0], color=INK, lw=2)
    funnel(ax, 1.5, 3.4); ax.add_patch(Polygon([(1.15, 3.1), (1.85, 3.1), (1.5, 2.65)], fc=SAND, ec="none"))
    for k in range(4): ax.plot([1.5], [1.45 - k * 0.12], "o", color=BLUE, ms=3)
    beaker(ax, 1.0, 0.0, 1.0, 1.0, 0.45)
    ax.add_patch(Rectangle((2.6, 3.7), 0.5, 0.6, fc=WATER, ec=INK, lw=1)); ax.add_patch(Rectangle((2.6, 3.7), 0.5, 0.15, fc=SAND, ec="none"))
    ax.annotate("", xy=(1.8, 3.5), xytext=(2.6, 3.9), arrowprops=dict(arrowstyle="->", color=BLUE))
    lab(ax, 3.1, 3.95, 3.4, 3.95, "mixture of\nsand + water"); lab(ax, 1.65, 2.9, 2.6, 2.9, "residue (sand)\non filter paper")
    lab(ax, 1.9, 3.2, 2.6, 3.35, "filter paper cone"); lab(ax, 1.56, 2.0, 2.6, 2.1, "funnel stem"); lab(ax, 1.9, 0.3, 2.6, 0.5, "filtrate (water)")
    ax.text(2.0, -0.45, "(a) Simple filtration", ha="center", fontsize=10, weight="bold")
    # suction
    x0 = 5.6
    ax.add_patch(Polygon([(x0, 0), (x0 + 1.6, 0), (x0 + 1.0, 1.7), (x0 + 1.0, 2.3), (x0 + 0.6, 2.3), (x0 + 0.6, 1.7)], fc="white", ec=INK, lw=1.8))
    ax.add_patch(Polygon([(x0 + 0.05, 0.05), (x0 + 1.55, 0.05), (x0 + 1.4, 0.45), (x0 + 0.2, 0.45)], fc=WATER, ec="none"))
    ax.add_patch(Rectangle((x0 + 0.55, 2.2), 0.5, 0.25, fc="#8B5A2B", ec=INK))           # cork
    ax.add_patch(Polygon([(x0 + 0.2, 3.5), (x0 + 1.4, 3.5), (x0 + 1.3, 2.9), (x0 + 0.3, 2.9)], fc="white", ec=INK, lw=1.4))   # Buchner
    ax.plot([x0 + 0.32, x0 + 1.28], [2.98, 2.98], color=INK, lw=2.2, ls=(0, (1, 1)))
    ax.add_patch(Rectangle((x0 + 0.33, 2.99), 0.94, 0.12, fc="#9DC3E6", ec="none"))
    ax.add_patch(Rectangle((x0 + 0.72, 2.3), 0.16, 0.6, fc="white", ec=INK))
    ax.plot([x0 + 1.0, x0 + 2.2], [1.95, 1.95], color=INK, lw=3)                         # side arm & tube
    ax.add_patch(Rectangle((x0 + 2.2, 0.6), 0.8, 1.6, fc="white", ec=INK, lw=1.4))       # safety bottle
    ax.plot([x0 + 3.0, x0 + 3.5], [1.95, 1.95], color=INK, lw=3)
    box(ax, x0 + 3.5, 1.6, 0.9, 0.7, "pump", O, 8.5)
    lab(ax, x0 + 1.3, 3.35, x0 + 2.1, 3.85, "Buchner funnel (porous base)"); lab(ax, x0 + 1.2, 3.05, x0 + 2.1, 3.25, "filter paper + crystals")
    lab(ax, x0 + 0.55, 2.32, x0 - 0.6, 2.4, "rubber cork", "right"); ax.text(x0 + 2.6, 0.4, "safety bottle", ha="center", va="top", fontsize=8.5)
    lab(ax, x0 + 0.4, 1.0, x0 - 0.6, 1.4, "thick-wall flask\nwith side arm", "right"); lab(ax, x0 + 0.8, 0.25, x0 - 0.6, 0.35, "filtrate", "right")
    ax.text(x0 + 2.2, -0.45, "(b) Filtration under suction", ha="center", fontsize=10, weight="bold")
    ax.set_xlim(-0.1, 10.2); ax.set_ylim(-0.65, 4.4); return save(fig, path)


def crystal(path):
    fig, ax = new(10, 3.2)
    st = [("(i) Saturated\nsolution", "boil crude solid in\nminimum hot solvent", P),
          ("(ii) Hot\nfiltration", "removes INSOLUBLE\nimpurities (residue)", B),
          ("(iii) Cooling", "solubility falls → solution\nsupersaturated → crystals", G),
          ("(iv) Filtration", "crystals collected;\nmother liquor keeps\nSOLUBLE impurities", O)]
    for i, (h, d, c) in enumerate(st):
        x = i * 2.55
        box(ax, x, 1.75, 2.15, 0.75, h, c, 9.5)
        ax.text(x + 1.07, 1.05, d, ha="center", va="center", fontsize=8.3)
        if i: arr(ax, (x - 0.38, 2.12), (x, 2.12), lw=1.6, ms=11)
    ax.text(5.0, 0.15, "Good solvent: compound sparingly soluble cold but highly soluble hot • unreactive • volatile  (water, ethanol, methanol, acetone, ether)",
            ha="center", fontsize=8.3, style="italic")
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(-0.05, 2.65); return save(fig, path)


def solubility(path):
    fig, ax = plt.subplots(figsize=(5.4, 3.4))
    t = np.linspace(20, 90, 50)
    ax.plot(t, 10 + 0.012 * (t - 20) ** 2, color=BLUE, lw=2, label="A (less soluble)")
    ax.plot(t, 45 + 0.9 * (t - 20), color=RED, lw=2, label="B (more soluble)")
    ax.axvline(25, color=GREY, ls="--"); ax.text(26, 85, "on cooling A\ncrystallises first", fontsize=8)
    ax.set_xlabel("temperature (°C)", fontsize=9); ax.set_ylabel("solubility (g / 100 g water)", fontsize=9)
    ax.legend(fontsize=8, loc="lower right"); ax.tick_params(labelsize=8); ax.set_title("Fractional crystallization – idea", fontsize=9.5)
    fig.tight_layout(); return save(fig, path)


def condenser(ax, x1, y1, x2, y2, label=True):
    v = np.array([x2 - x1, y2 - y1]); n = np.array([-v[1], v[0]]) / np.hypot(*v)
    a, b = np.array([x1, y1]), np.array([x2, y2])
    ax.add_patch(Polygon([a + 0.22 * n, b + 0.22 * n, b - 0.22 * n, a - 0.22 * n], fc="#DEEBF7", ec=INK, lw=1.3))
    ax.plot(*zip(a + 0.06 * n - 0.4 * v / np.hypot(*v), b + 0.06 * n + 0.3 * v / np.hypot(*v)), color=INK, lw=1)
    ax.plot(*zip(a - 0.06 * n - 0.4 * v / np.hypot(*v), b - 0.06 * n + 0.3 * v / np.hypot(*v)), color=INK, lw=1)
    lo = b - 0.15 * v - 0.22 * n; hi = a + 0.15 * v + 0.22 * n
    ax.plot([lo[0], lo[0]], [lo[1], lo[1] - 0.45], color=INK, lw=2.5); ax.plot([hi[0], hi[0]], [hi[1], hi[1] + 0.45], color=INK, lw=2.5)
    if label:
        ax.text(lo[0] - 0.1, lo[1] - 0.55, "water in ↑", fontsize=8.5, color=BLUE, ha="right", va="center")
        ax.text(hi[0] + 0.1, hi[1] + 0.4, "↑ water out", fontsize=8.5, color=BLUE, ha="left", va="center")
    return b


def flask(ax, cx, cy, r, liq=0.45):
    ax.add_patch(Circle((cx, cy), r, fc="none", ec=INK, lw=1.5, zorder=3))
    th = np.linspace(0, 2 * np.pi, 300); xs, ys = cx + (r - 0.03) * np.cos(th), cy + (r - 0.03) * np.sin(th)
    ax.fill(xs, np.minimum(ys, cy - 0.15), color=WATER, zorder=0)


def distil(path, frac=False):
    fig, ax = new(10, 5.4 if frac else 4.6)
    cx, cy, r = 1.6, 1.2, 0.75
    flask(ax, cx, cy, r)
    neck = 1.3 if not frac else 2.6
    ax.add_patch(Rectangle((cx - 0.15, cy + r - 0.05), 0.3, neck, fc="white", ec=INK, lw=1.4))
    if frac:
        for k in range(7):
            ax.add_patch(Circle((cx, cy + r + 0.3 + k * 0.32), 0.1, fc="#F2F2F2", ec=GREY, lw=0.8))
        lab(ax, cx - 0.15, cy + r + 1.2, cx - 0.9, cy + r + 1.2, "fractionating\ncolumn (beads,\nlarge surface)", "right")
    top = cy + r + neck
    ax.plot([cx, cx], [top + 0.4, top - 0.35], color=RED, lw=1.6); ax.plot([cx], [top - 0.35], "o", color=RED, ms=5)
    ax.add_patch(Rectangle((cx - 0.17, top - 0.05), 0.34, 0.15, fc="#8B5A2B", ec=INK))
    lab(ax, cx, top + 0.35, cx - 0.9, top + 0.55, "thermometer", "right"); lab(ax, cx + 0.05, top - 0.35, cx - 0.9, top - 0.3, "bulb just below\nside arm", "right")
    sa = (cx + 0.15, top - 0.25)
    end = condenser(ax, sa[0] + 0.4, sa[1] - 0.2, sa[0] + 4.0, sa[1] - 1.9)
    ax.plot([sa[0], sa[0] + 0.45], [sa[1], sa[1] - 0.22], color=INK, lw=3)
    ax.add_patch(Polygon([(end[0] - 0.05, end[1] - 0.4), (end[0] + 0.85, end[1] - 0.4), (end[0] + 0.7, end[1] - 1.9), (end[0] + 0.1, end[1] - 1.9)], fc="white", ec=INK, lw=1.3))
    ax.add_patch(Polygon([(end[0] + 0.14, end[1] - 1.4), (end[0] + 0.66, end[1] - 1.4), (end[0] + 0.7, end[1] - 1.88), (end[0] + 0.1, end[1] - 1.88)], fc="#E2F0D9", ec="none"))
    for k in range(3): ax.plot([end[0] + 0.12], [end[1] - 0.15 - k * 0.3], "o", color=GREEN, ms=3)
    lab(ax, end[0] + 0.75, end[1] - 1.2, end[0] + 1.3, end[1] - 1.0, "receiver\n(distillate)")
    lab(ax, sa[0] + 2.0, sa[1] - 1.0, sa[0] + 2.4, sa[1] + 0.3, "Liebig condenser")
    lab(ax, cx - 0.5, cy - 0.3, cx - 1.4, cy - 0.1, "liquid\nmixture", "right")
    ax.add_patch(Rectangle((cx - 1.0, cy - r - 0.35), 2.0, 0.3, fc="#F4B183", ec=INK, lw=1)); ax.text(cx, cy - r - 0.2, "water / oil bath", ha="center", va="center", fontsize=7.5)
    ax.plot([cx - 0.5, cx - 0.5, cx + 0.5, cx + 0.5], [cy - r - 0.35, cy - r - 0.9, cy - r - 0.9, cy - r - 0.35], color=INK, lw=1.4)
    ax.add_patch(Polygon([(cx - 0.12, cy - r - 0.85), (cx + 0.12, cy - r - 0.85), (cx, cy - r - 0.5)], fc=ORANGE, ec="none"))
    ax.text(cx, cy - r - 1.1, "burner", ha="center", fontsize=7.5)
    if frac:
        ax.text(7.6, top + 0.2, "Vapour rising: richer in more volatile A\nLiquid falling back: richer in B\nRepeated condense–evaporate on beads\n= many simple distillations in one column",
                fontsize=8.5, va="top", bbox=dict(fc=Y, ec=GREY))
    ax.set_xlim(-0.3, 10.0); ax.set_ylim(cy - r - 1.3, top + 0.8); return save(fig, path)


def simple(path): return distil(path, False)
def fractional(path): return distil(path, True)


def extraction(path):
    fig, ax = new(8, 4.4)
    cx = 2.0
    ax.add_patch(Ellipse((cx, 2.4), 1.5, 2.4, fc="white", ec=INK, lw=1.5))
    ax.add_patch(Rectangle((cx - 0.12, 3.55), 0.24, 0.45, fc="white", ec=INK)); ax.add_patch(Rectangle((cx - 0.17, 3.95), 0.34, 0.15, fc=GREY, ec=INK))
    th = np.linspace(0, 2 * np.pi, 200); xs = cx + 0.73 * np.cos(th); ys = 2.4 + 1.18 * np.sin(th)
    ax.fill(np.clip(xs, None, None), np.where(ys > 2.5, 2.5, ys), color="#FFE699", zorder=1)
    ax.fill(xs, np.where(ys > 1.9, 1.9, ys), color=WATER, zorder=2)
    ax.plot([cx - 0.5, cx + 0.5], [2.5, 2.5], color=INK, lw=0.7, zorder=3); ax.plot([cx - 0.72, cx + 0.72], [1.9, 1.9], color=INK, lw=0.7, zorder=3)
    ax.add_patch(Ellipse((cx, 2.4), 1.5, 2.4, fc="none", ec=INK, lw=1.5, zorder=4))
    ax.add_patch(Rectangle((cx - 0.07, 0.1), 0.14, 1.15, fc="white", ec=INK, zorder=4))
    ax.add_patch(Rectangle((cx - 0.25, 0.65), 0.5, 0.14, fc=GREY, ec=INK, zorder=5))
    for x, y in [(1.7, 2.25), (2.2, 2.1), (2.0, 2.35), (1.85, 2.05), (2.3, 2.3)]: ax.plot(x, y, "o", color=RED, ms=4, zorder=6)
    for x, y in [(1.8, 1.5), (2.2, 1.7)]: ax.plot(x, y, "o", color=RED, ms=4, zorder=6)
    lab(ax, cx + 0.5, 2.2, 3.2, 2.9, "upper layer (depends on density):\norganic solvent – solute MORE soluble")
    lab(ax, cx + 0.55, 1.6, 3.2, 1.6, "aqueous layer – solute LESS soluble")
    lab(ax, cx + 0.25, 0.72, 3.2, 0.72, "stopcock – lower layer run off")
    lab(ax, cx + 0.17, 4.02, 3.2, 3.95, "stopper (shake, release pressure)")
    ax.text(4.0, -0.25, "solute distributes between two IMMISCIBLE liquids; repeat with small portions; distil off organic solvent",
            ha="center", fontsize=8.3, style="italic")
    ax.set_xlim(-0.2, 8.2); ax.set_ylim(-0.45, 4.3); return save(fig, path)


def column(path):
    fig, ax = new(9, 4.6)
    bands = [[], [(2.9, 3.2, "#C9A0DC")], [(2.3, 2.6, RED), (2.95, 3.25, BLUE)], [(1.1, 1.4, RED), (2.4, 2.7, BLUE)], [(1.8, 2.1, BLUE)]]
    titles = ["load mixture", "add mobile phase", "bands separate", "weakly adsorbed\nelutes first", "strongly adsorbed\nelutes later"]
    for i, (bd, t) in enumerate(zip(bands, titles)):
        x = 0.4 + i * 1.75
        ax.add_patch(Rectangle((x, 0.9), 0.5, 3.0, fc="white", ec=INK, lw=1.3))
        ax.add_patch(Rectangle((x + 0.02, 0.95), 0.46, 2.55, fc="#F2F2F2", ec="none"))
        ax.add_patch(Rectangle((x + 0.02, 0.95), 0.46, 0.18, fc="#D9D9D9", ec="none"))
        if i == 0: ax.add_patch(Rectangle((x + 0.02, 3.3), 0.46, 0.2, fc="#C9A0DC", ec="none"))
        else: ax.add_patch(Rectangle((x + 0.02, 3.5), 0.46, 0.3, fc="#FFF2CC", ec="none"))
        for y0, y1, c in bd: ax.add_patch(Rectangle((x + 0.02, y0), 0.46, y1 - y0, fc=c, ec="none"))
        ax.plot([x + 0.25, x + 0.25], [0.9, 0.45], color=INK, lw=2.5)
        ax.add_patch(Rectangle((x + 0.13, 0.6), 0.24, 0.1, fc=GREY, ec=INK))
        beaker(ax, x - 0.05, -0.25, 0.6, 0.5, 0.5 if i == 3 else (0.5 if i == 4 else 0), RED if i == 3 else BLUE)
        ax.text(x + 0.25, 4.15, t, ha="center", fontsize=8, va="bottom")
        ax.text(0.15, 2.2, "silica gel /\nalumina\n(stationary)", fontsize=7.5, ha="right", va="center")
    ax.text(0.15, 1.0, "glass wool\nplug", fontsize=7.5, ha="right", va="center")
    ax.text(4.6, -0.6, "mobile phase (solvent) poured on top; components move down at different rates by DIFFERENTIAL ADSORPTION",
            ha="center", fontsize=8.3, style="italic")
    ax.set_xlim(-1.1, 9.2); ax.set_ylim(-0.8, 4.8); return save(fig, path)


def tlc(path):
    fig, ax = new(10, 4.4)
    # jar with plate
    def jar(x, solv_front, spots):
        ax.add_patch(Rectangle((x, 0), 1.8, 3.4, fc="white", ec=INK, lw=1.4))
        ax.add_patch(Rectangle((x - 0.1, 3.4), 2.0, 0.15, fc=GREY, ec=INK))
        ax.add_patch(Rectangle((x + 0.02, 0.02), 1.76, 0.4, fc=WATER, ec="none"))
        ax.add_patch(Rectangle((x + 0.5, 0.15), 0.8, 3.1, fc="#FAFAFA", ec=INK, lw=1))
        ax.add_patch(Rectangle((x + 0.5, 0.15), 0.8, solv_front - 0.15, fc="#EAF3FB", ec="none"))
        ax.plot([x + 0.5, x + 1.3], [0.75, 0.75], color=GREY, lw=0.8, ls="--")
        for y, c in spots: ax.add_patch(Circle((x + 0.9, y), 0.09, fc=c, ec="none"))
        if solv_front > 0.5: ax.plot([x + 0.5, x + 1.3], [solv_front, solv_front], color=BLUE, lw=1)
    jar(0.2, 0.42, [(0.75, "#7F3F98")]); ax.text(1.1, -0.35, "start: spot ~2 cm\nabove solvent", ha="center", fontsize=8, va="top")
    jar(2.6, 1.8, [(1.05, RED), (1.4, BLUE)]); ax.text(3.5, -0.35, "solvent rises\n(capillary action)", ha="center", fontsize=8, va="top")
    jar(5.0, 3.0, [(1.55, RED), (2.45, BLUE)]); ax.text(5.9, -0.35, "developed\nchromatogram", ha="center", fontsize=8, va="top")
    # Rf measurement
    x = 8.0; ax.add_patch(Rectangle((x, 0.15), 0.9, 3.1, fc="#EAF3FB", ec=INK))
    ax.plot([x, x + 0.9], [0.75, 0.75], color=GREY, ls="--"); ax.plot([x, x + 0.9], [3.0, 3.0], color=BLUE)
    ax.add_patch(Circle((x + 0.45, 2.45), 0.09, fc=BLUE)); ax.add_patch(Circle((x + 0.45, 1.55), 0.09, fc=RED))
    ax.annotate("", xy=(x + 1.15, 3.0), xytext=(x + 1.15, 0.75), arrowprops=dict(arrowstyle="<->", color=BLUE))
    ax.annotate("", xy=(x - 0.15, 2.45), xytext=(x - 0.15, 0.75), arrowprops=dict(arrowstyle="<->", color=INK))
    ax.text(x + 1.25, 1.9, "solvent\n9.0 cm", fontsize=8, color=BLUE, va="center")
    ax.text(x - 0.25, 1.6, "solute\n6.8 cm", fontsize=8, ha="right", va="center")
    ax.text(x + 0.45, 3.32, "solvent front", fontsize=7.5, ha="center", color=BLUE, va="bottom"); ax.text(x + 0.45, 0.6, "base line", fontsize=7.5, ha="center", va="top")
    ax.text(x + 0.45, -0.35, "Rf = 6.8/9.0 = 0.76\n(blue)", ha="center", fontsize=8, va="top")
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-1.0, 3.7); return save(fig, path)


ALL = dict(overview=overview, filtration=filtration, crystal=crystal, solubility=solubility, simple=simple, fractional=fractional,
           extraction=extraction, column=column, tlc=tlc)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
