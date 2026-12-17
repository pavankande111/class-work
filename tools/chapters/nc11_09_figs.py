"""Diagrams for Notes – Chemistry XI, Ch 9 Elements of Groups 13, 14 and 15."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon, RegularPolygon
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def lab(ax, x, y, s, fs=11, c=INK):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=c, weight="bold", zorder=5, bbox=dict(fc="white", ec="none", pad=0.6))


def ln(ax, a, b, c=INK, lw=1.5, ls="-"):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=c, lw=lw, ls=ls, zorder=2)


def diamond(path):
    fig, ax = new(5, 4.4)
    c = (2.5, 2.2); nb = [(2.5, 3.9), (0.9, 1.1), (4.1, 1.1), (2.5, 0.2)]
    nb = [(2.5, 3.8), (0.8, 1.3), (4.2, 1.3), (2.5, 0.35)]
    for p in nb: ln(ax, c, p, lw=2)
    for p in nb: ax.add_patch(Circle(p, 0.2, fc="#BFBFBF", ec=INK, zorder=3))
    ax.add_patch(Circle(c, 0.25, fc="#404040", ec=INK, zorder=4)); ax.text(*c, "C", color="white", ha="center", va="center", fontsize=9, zorder=5)
    ax.text(3.35, 3.0, "sp³, 154 pm", fontsize=9, color=RED)
    ax.text(2.5, -0.35, "each C bonded tetrahedrally to 4 C", ha="center", fontsize=9)
    ax.set_xlim(0, 5); ax.set_ylim(-0.6, 4.2); return save(fig, path)


def graphite(path):
    fig, ax = new(8.5, 4.6)
    s = 0.62
    def layer(y0, dx):
        pts = []
        for i in range(5):
            for j in range(3):
                x = dx + i * s * 1.732 + (j % 2) * s * 0.866; y = y0 + j * s * 0.75
                pts.append((x, y))
        return pts
    # draw hexagon nets as flat parallelograms (perspective)
    for k, (y0, col) in enumerate([(2.6, "#DDEBF7"), (1.4, "#E2EFDA"), (0.2, "#FFF2CC")]):
        sk = 0.9
        poly = Polygon([(0.5 + sk, y0), (5.6 + sk, y0), (4.8, y0 + 1.0), (0.5, y0 + 1.0)], fc=col, ec=INK, lw=1.2, alpha=0.9)
        ax.add_patch(poly)
        for i in range(5):
            cx = 1.2 + i * 0.95 + 0.4; cy = y0 + 0.5
            hx = [(cx + 0.33 * np.cos(a), cy + 0.17 * np.sin(a)) for a in np.linspace(0, 2 * np.pi, 7)[:-1]]
            ax.add_patch(Polygon(hx, fc="none", ec=INK, lw=0.9))
    ax.annotate("", (6.7, 1.7), (6.7, 0.7), arrowprops=dict(arrowstyle="<->", lw=1.3, color=RED))
    ax.text(6.9, 1.2, "335 pm\n(van der Waals)", fontsize=9, va="center", color=RED)
    ax.text(3.2, 3.9, "layers of sp² carbon hexagons; C–C 141.5 pm; delocalised π electrons", ha="center", fontsize=9.5)
    ax.set_xlim(0, 8.6); ax.set_ylim(-0.1, 4.2); return save(fig, path)


def fullerene(path):
    fig, ax = new(5.2, 5.0)
    ax.add_patch(Circle((2.5, 2.5), 2.3, fc="#F2F2F2", ec=INK, lw=1.5))
    ax.add_patch(RegularPolygon((2.5, 2.5), 5, radius=0.55, orientation=np.pi / 2 * 0 + np.pi / 10 * 0, fc="#F8CBAD", ec=INK, lw=1.2))
    for k in range(5):
        a = np.pi / 2 + k * 2 * np.pi / 5 + np.pi / 5
        ax.add_patch(RegularPolygon((2.5 + 1.05 * np.cos(a), 2.5 + 1.05 * np.sin(a)), 6, radius=0.55, orientation=a, fc="#BDD7EE", ec=INK, lw=1.2))
    ax.text(2.5, 2.5, "5", ha="center", va="center", fontsize=11, weight="bold")
    ax.text(2.5, -0.35, "C₆₀: 12 pentagons + 20 hexagons\n(football pattern); C–C 143.5 / 138.3 pm", ha="center", fontsize=9)
    ax.text(2.5, 4.85, "Buckminsterfullerene", ha="center", fontsize=10.5, weight="bold")
    ax.set_xlim(-0.1, 5.1); ax.set_ylim(-0.8, 5.1); return save(fig, path)


def p4(path):
    fig, ax = new(8.5, 3.6)
    # white P4 tetrahedron
    pts = [(1.0, 0.7), (3.0, 0.7), (2.0, 2.8), (2.0, 1.4)]
    for i in range(4):
        for j in range(i + 1, 4):
            ln(ax, pts[i], pts[j], lw=1.6, ls="--" if 3 in (i, j) else "-")
    for p in pts: lab(ax, *p, "P", 10)
    ax.text(2.0, 0.05, "White P₄ : angle 60° (strained)", ha="center", fontsize=9.5)
    ax.text(0.85, 2.2, "60°", color=RED, fontsize=10)
    # red P chains
    xs = [5.2, 6.4, 7.6]
    for x in xs:
        ax.add_patch(Polygon([(x - 0.5, 0.9), (x + 0.5, 0.9), (x, 2.5)], fc="#F8CBAD", ec=INK, lw=1.2)); ax.text(x, 1.3, "P₄", ha="center", fontsize=9)
    for a, b in [(5.2, 6.4), (6.4, 7.6)]: ln(ax, (a + 0.45, 1.4), (b - 0.45, 1.4), RED, 2)
    ax.text(6.4, 0.05, "Red P : P₄ units linked in chains (polymeric)", ha="center", fontsize=9.5)
    ax.set_xlim(0, 8.6); ax.set_ylim(-0.3, 3.2); return save(fig, path)


def diborane(path):
    fig, ax = new(8, 4.4)
    b1, b2 = (2.8, 2.0), (5.2, 2.0)
    lab(ax, *b1, "B", 13); lab(ax, *b2, "B", 13)
    for p, q in [((1.2, 3.3), b1), ((1.2, 0.7), b1), ((6.8, 3.3), b2), ((6.8, 0.7), b2)]:
        ln(ax, p, q, lw=2); lab(ax, *p, "H", 11, BLUE)
    hu, hd = (4.0, 3.1), (4.0, 0.9)
    for h in (hu, hd):
        lab(ax, *h, "H", 11, RED)
        ln(ax, h, b1, RED, 1.6, "--"); ln(ax, h, b2, RED, 1.6, "--")
    ax.text(4.0, 3.75, "bridging H (3c–2e “banana” bonds)", ha="center", fontsize=9.5, color=RED)
    ax.text(1.0, 2.0, "terminal H\n(2c–2e)", fontsize=9, color=BLUE, ha="center")
    ax.text(4.0, 0.15, "B₂H₆ : each B is sp³; four terminal B–H in one plane, two bridging H above and below it", ha="center", fontsize=9)
    ax.set_xlim(0, 8); ax.set_ylim(-0.1, 4.1); return save(fig, path)


def halides(path):
    fig, ax = new(10, 3.6)
    # BCl3
    c = (1.5, 1.8); lab(ax, *c, "B", 13)
    for a in (90, 210, 330):
        p = (c[0] + 1.2 * np.cos(np.radians(a)), c[1] + 1.2 * np.sin(np.radians(a))); ln(ax, c, p, lw=2); lab(ax, *p, "Cl", 11, GREEN)
    ax.text(1.5, 0.15, "BCl₃  sp², trigonal planar 120°", ha="center", fontsize=9.5)
    # Al2Cl6
    a1, a2 = (5.2, 1.8), (6.8, 1.8)
    lab(ax, *a1, "Al", 12); lab(ax, *a2, "Al", 12)
    for y in (2.9, 0.7):
        lab(ax, 6.0, y, "Cl", 10, GREEN); ln(ax, a1, (6.0, y), RED, 1.4, "--"); ln(ax, a2, (6.0, y), RED, 1.4, "--")
    for s, a0 in ((a1, -1), (a2, 1)):
        for dy in (0.8, -0.8):
            p = (s[0] + a0 * 1.0, s[1] + dy); lab(ax, *p, "Cl", 10, GREEN); ln(ax, s, p, lw=1.8)
    ax.text(6.0, 0.15, "Al₂Cl₆ dimer (Cl bridges)", ha="center", fontsize=9.5)
    # boric acid
    c = (9.0, 1.8); lab(ax, *c, "B", 12)
    for a in (90, 210, 330):
        p = (c[0] + 1.0 * np.cos(np.radians(a)), c[1] + 1.0 * np.sin(np.radians(a))); ln(ax, c, p, lw=2); lab(ax, *p, "OH", 10, BLUE)
    ax.text(9.0, 0.15, "H₃BO₃ (planar units,\nH-bonded layers)", ha="center", fontsize=9.5)
    ax.set_xlim(0, 10.2); ax.set_ylim(-0.4, 3.3); return save(fig, path)


def hno3(path):
    fig, ax = new(10, 3.4)
    def dbl(p, q):
        p, q = np.array(p), np.array(q); d = q - p; u = d / np.hypot(*d); n = np.array([-u[1], u[0]]) * 0.06
        for k in (-1, 1): ln(ax, p + n * k, q + n * k, lw=1.6)
    def mol(cx, top_double):
        n = (cx, 1.7); lab(ax, *n, "N", 12); ax.text(cx + 0.22, 1.95, "+", color=RED, fontsize=11)
        lab(ax, cx - 1.3, 1.7, "O", 12); ln(ax, (cx - 1.05, 1.7), (cx - 0.25, 1.7), lw=1.8)
        lab(ax, cx - 2.3, 1.7, "H", 11, BLUE); ln(ax, (cx - 2.05, 1.7), (cx - 1.55, 1.7), lw=1.6)
        top, bot = (cx + 1.0, 2.7), (cx + 1.0, 0.7)
        lab(ax, *top, "O", 12); lab(ax, *bot, "O", 12)
        (dbl if top_double else (lambda p, q: ln(ax, p, q, lw=1.8)))((cx + 0.2, 1.85), (cx + 0.82, 2.55))
        ((lambda p, q: ln(ax, p, q, lw=1.8)) if top_double else dbl)((cx + 0.2, 1.55), (cx + 0.82, 0.85))
        ax.text(cx + 1.45, 0.65 if top_double else 2.65, "−", color=RED, fontsize=14)
    mol(2.4, True); mol(7.8, False)
    ax.text(4.9, 1.7, "\u27f7", fontsize=22, ha="center", va="center")
    ax.text(5.0, 0.0, "N is sp\u00b2, planar; the two terminal N\u2013O bonds are equal (resonance hybrid)", ha="center", fontsize=9.5)
    ax.set_xlim(-0.3, 10.0); ax.set_ylim(-0.3, 3.3); return save(fig, path)


def haber(path):
    fig, ax = new(10, 3.4)
    box(ax, 0.0, 1.2, 1.9, 1.0, "N₂ + 3H₂\n(1 : 3)", B, 10, True); box(ax, 2.7, 1.2, 3.2, 1.0, "converter\n200 atm, ~700 K\nFe + K₂O + Al₂O₃", Y, 9, True)
    box(ax, 6.7, 1.2, 1.7, 1.0, "cool / liquefy\nNH₃", G, 9.5, True); box(ax, 9.0, 1.2, 1.1, 1.0, "NH₃", O, 11, True)
    arr(ax, (1.9, 1.7), (2.7, 1.7)); arr(ax, (5.9, 1.7), (6.7, 1.7)); arr(ax, (8.4, 1.7), (9.0, 1.7))
    ax.annotate("", (1.0, 1.2), (7.5, 1.2), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4, connectionstyle="arc3,rad=0.35"))
    ax.text(4.3, 0.2, "unreacted N₂ + H₂ recycled", ha="center", fontsize=9, color=GREEN)
    ax.text(4.3, 2.8, "N₂ + 3H₂ ⇌ 2NH₃ ;  ΔfH° = −46.1 kJ mol⁻¹ (per mol NH₃, as printed)", ha="center", fontsize=9.5, color=RED)
    ax.set_xlim(-0.2, 10.3); ax.set_ylim(-0.2, 3.2); return save(fig, path)


def silicone(path):
    fig, ax = new(10, 2.8)
    box(ax, 0.0, 1.0, 1.8, 0.8, "(CH₃)₂SiCl₂", B, 10, True); box(ax, 2.7, 1.0, 2.2, 0.8, "(CH₃)₂Si(OH)₂", Y, 10, True)
    box(ax, 5.8, 1.0, 4.0, 0.8, "–[ O–Si(CH₃)₂ ]ₙ–   silicone", G, 10, True)
    arr(ax, (1.8, 1.4), (2.7, 1.4)); arr(ax, (4.9, 1.4), (5.8, 1.4))
    ax.text(2.25, 2.0, "+2H₂O\n−2HCl", ha="center", fontsize=8.5); ax.text(5.35, 2.0, "polymerisation\n−H₂O", ha="center", fontsize=8.5)
    ax.text(5.0, 0.35, "chain length controlled by end-capping with (CH₃)₃SiCl", ha="center", fontsize=9)
    ax.set_xlim(-0.2, 10.0); ax.set_ylim(0.1, 2.7); return save(fig, path)


def oxides(path):
    fig, ax = new(10, 3.4)
    rows = [("13", ["B₂O₃", "Al₂O₃", "Ga₂O₃", "In₂O₃", "Tl₂O₃"], ["acidic", "amphoteric", "amphoteric", "basic", "basic"]),
            ("14", ["CO₂", "SiO₂", "GeO₂", "SnO₂", "PbO₂"], ["acidic", "acidic", "acidic", "amphoteric", "amphoteric"]),
            ("15", ["N₂O₅", "P₂O₅", "As₄O₆", "Sb₂O₃", "Bi₂O₃"], ["acidic", "acidic", "amphoteric", "amphoteric", "basic"])]
    cm = {"acidic": "#F8CBAD", "amphoteric": "#FFE699", "basic": "#BDD7EE"}
    for r, (g, fs, ns) in enumerate(rows):
        y = 2.4 - r * 1.0
        ax.text(0.2, y + 0.3, f"Group {g}", fontsize=10, weight="bold", va="center")
        for k, (f, n) in enumerate(zip(fs, ns)):
            box(ax, 1.7 + k * 1.7, y, 1.55, 0.6, f"{f}\n{n}", cm[n], 8.5)
    ax.annotate("", (9.9, 0.15), (1.7, 0.15), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
    ax.text(5.8, -0.15, "metallic character increases down the group: acidic → amphoteric → basic", ha="center", fontsize=9.5, color=RED)
    ax.set_xlim(0, 10.2); ax.set_ylim(-0.4, 3.2); return save(fig, path)


ALL = dict(oxides=oxides, diamond=diamond, graphite=graphite, fullerene=fullerene, p4=p4, halides=halides, diborane=diborane, hno3=hno3, silicone=silicone, haber=haber)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
