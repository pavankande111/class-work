"""Diagrams for Notes – Chemistry XI, Ch 5 Chemical Bonding."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon, Ellipse
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"
LB, LR = "#BDD7EE", "#F8CBAD"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


# ---------- Lewis helpers ----------
def atom(ax, x, y, s, fs=13, c=INK):
    ax.text(x, y, s, ha="center", va="center", fontsize=fs, color=c, weight="bold", zorder=5,
            bbox=dict(fc="white", ec="none", pad=0.5))


def bond(ax, a, b, n=1, sh=0.24, gap=0.07, c=INK):
    a, b = np.array(a, float), np.array(b, float); d = b - a; L = np.hypot(*d); u = d / L; nn = np.array([-u[1], u[0]])
    for k in range(n):
        off = (k - (n - 1) / 2) * gap
        p, q = a + u * sh + nn * off, b - u * sh + nn * off
        ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=1.6, zorder=3)


def lp(ax, x, y, ang, r=0.27, c=BLUE):
    a = np.radians(ang); cx, cy = x + r * np.cos(a), y + r * np.sin(a); t = np.array([-np.sin(a), np.cos(a)]) * 0.055
    for s in (1, -1): ax.plot(cx + s * t[0], cy + s * t[1], "o", color=c, ms=2.6, zorder=6)


def nacl(path):
    fig, ax = new(10, 3.6)
    def shells(cx, cy, cfg, sym, col):
        for i, n in enumerate(cfg):
            r = 0.35 + i * 0.28; ax.add_patch(Circle((cx, cy), r, fc="none", ec=GREY, lw=0.8))
            for k in range(n):
                a = 2 * np.pi * k / n + 0.3; ax.plot(cx + r * np.cos(a), cy + r * np.sin(a), "o", color=col, ms=3.5)
        ax.text(cx, cy, sym, ha="center", va="center", fontsize=10, weight="bold")
    shells(0.9, 1.7, [2, 8, 1], "Na", BLUE); shells(3.2, 1.7, [2, 8, 7], "Cl", GREEN)
    ax.annotate("", xy=(2.45, 1.9), xytext=(1.75, 1.9), arrowprops=dict(arrowstyle="->", color=RED, lw=1.5, connectionstyle="arc3,rad=-0.4"))
    ax.text(2.05, 2.55, "e⁻", color=RED, fontsize=10)
    ax.text(0.9, 0.55, "2, 8, 1", ha="center", fontsize=9); ax.text(3.2, 0.55, "2, 8, 7", ha="center", fontsize=9)
    arr(ax, (4.3, 1.7), (5.0, 1.7), lw=2)
    shells(5.9, 1.7, [2, 8], "Na⁺", BLUE); shells(8.3, 1.7, [2, 8, 8], "Cl⁻", GREEN)
    ax.text(5.9, 0.55, "2, 8 (Ne)", ha="center", fontsize=9); ax.text(8.3, 0.55, "2, 8, 8 (Ar)", ha="center", fontsize=9)
    ax.text(7.1, 1.7, "+", fontsize=16, ha="center", va="center")
    ax.text(5, 0.0, "electron transfer → ions held by strong electrostatic attraction = ionic (electrovalent) bond", ha="center", fontsize=9, style="italic")
    ax.set_xlim(-0.1, 9.6); ax.set_ylim(-0.2, 2.9); return save(fig, path)


def lattice(path):
    fig = plt.figure(figsize=(4.2, 3.8)); ax = fig.add_subplot(projection="3d")
    for i in range(3):
        for j in range(3):
            for k in range(3):
                na = (i + j + k) % 2 == 0
                ax.scatter(i, j, k, s=120 if not na else 55, color=GREEN if not na else "#7F7F7F", edgecolors=INK, depthshade=False)
    for a in range(3):
        for b in range(3):
            ax.plot([0, 2], [a, a], [b, b], color=GREY, lw=0.6); ax.plot([a, a], [0, 2], [b, b], color=GREY, lw=0.6); ax.plot([a, a], [b, b], [0, 2], color=GREY, lw=0.6)
    ax.set_axis_off(); ax.view_init(18, 30)
    ax.text2D(0.05, 0.02, "● Cl⁻ (green, large)   ● Na⁺ (grey, small)\neach ion has 6 neighbours of opposite charge", transform=ax.transAxes, fontsize=8)
    return save(fig, path)


def lewis(path):
    fig, ax = new(10, 4.6)
    # H2O
    atom(ax, 1.0, 3.6, "O"); atom(ax, 0.3, 3.0, "H"); atom(ax, 1.7, 3.0, "H"); bond(ax, (1.0, 3.6), (0.3, 3.0)); bond(ax, (1.0, 3.6), (1.7, 3.0))
    lp(ax, 1.0, 3.6, 60); lp(ax, 1.0, 3.6, 120); ax.text(1.0, 2.5, "H₂O", ha="center", fontsize=9)
    # CCl4
    cx, cy = 3.6, 3.3; atom(ax, cx, cy, "C")
    for dx, dy, a in [(0, 0.75, 90), (0, -0.75, 270), (-0.8, 0, 180), (0.8, 0, 0)]:
        atom(ax, cx + dx, cy + dy, "Cl", 11); bond(ax, (cx, cy), (cx + dx, cy + dy), sh=0.26)
        for e in (a - 90, a, a + 90): lp(ax, cx + dx, cy + dy, e, r=0.32)
    ax.text(cx, 2.05, "CCl₄", ha="center", fontsize=9)
    # N2
    atom(ax, 5.6, 3.3, "N"); atom(ax, 6.4, 3.3, "N"); bond(ax, (5.6, 3.3), (6.4, 3.3), 3); lp(ax, 5.6, 3.3, 180); lp(ax, 6.4, 3.3, 0); ax.text(6.0, 2.7, "N₂ (triple)", ha="center", fontsize=9)
    # CO2
    atom(ax, 7.6, 3.3, "O"); atom(ax, 8.4, 3.3, "C"); atom(ax, 9.2, 3.3, "O"); bond(ax, (7.6, 3.3), (8.4, 3.3), 2); bond(ax, (8.4, 3.3), (9.2, 3.3), 2)
    lp(ax, 7.6, 3.3, 135); lp(ax, 7.6, 3.3, 225); lp(ax, 9.2, 3.3, 45); lp(ax, 9.2, 3.3, -45); ax.text(8.4, 2.7, "CO₂ (two double)", ha="center", fontsize=9)
    # C2H2
    xs = [0.2, 1.0, 1.8, 2.6]; ss = ["H", "C", "C", "H"]
    for x, s in zip(xs, ss): atom(ax, x, 1.2, s)
    bond(ax, (0.2, 1.2), (1.0, 1.2)); bond(ax, (1.0, 1.2), (1.8, 1.2), 3); bond(ax, (1.8, 1.2), (2.6, 1.2)); ax.text(1.4, 0.6, "C₂H₂ (H–C≡C–H)", ha="center", fontsize=9)
    # O3 with formal charges
    atom(ax, 4.4, 1.6, "O"); atom(ax, 3.7, 1.0, "O"); atom(ax, 5.1, 1.0, "O"); bond(ax, (4.4, 1.6), (3.7, 1.0), 2); bond(ax, (4.4, 1.6), (5.1, 1.0))
    lp(ax, 4.4, 1.6, 90); lp(ax, 3.7, 1.0, 180); lp(ax, 3.7, 1.0, 270); lp(ax, 5.1, 1.0, 0); lp(ax, 5.1, 1.0, 270); lp(ax, 5.1, 1.0, 60)
    ax.text(4.65, 1.85, "+", color=RED, fontsize=11); ax.text(5.35, 1.25, "−", color=RED, fontsize=12); ax.text(4.4, 0.4, "O₃ with formal charges", ha="center", fontsize=9)
    # NO2-
    atom(ax, 7.0, 1.5, "N"); atom(ax, 6.3, 0.95, "O"); atom(ax, 7.7, 0.95, "O"); bond(ax, (7.0, 1.5), (6.3, 0.95), 2); bond(ax, (7.0, 1.5), (7.7, 0.95))
    lp(ax, 7.0, 1.5, 90); lp(ax, 6.3, 0.95, 180); lp(ax, 6.3, 0.95, 270); lp(ax, 7.7, 0.95, 0); lp(ax, 7.7, 0.95, 270); lp(ax, 7.7, 0.95, 60)
    ax.text(6.0, 1.75, "[", fontsize=26, va="center"); ax.text(8.0, 1.75, "]⁻", fontsize=22, va="center"); ax.text(7.0, 0.4, "NO₂⁻ (18 e)", ha="center", fontsize=9)
    # CO
    atom(ax, 8.9, 1.2, "C"); atom(ax, 9.7, 1.2, "O"); bond(ax, (8.9, 1.2), (9.7, 1.2), 3); lp(ax, 8.9, 1.2, 180); lp(ax, 9.7, 1.2, 0); ax.text(9.3, 0.6, "CO (10 e)", ha="center", fontsize=9)
    ax.text(5, 0.0, "line = shared pair (bond); blue dot pairs = lone pairs", ha="center", fontsize=8.5, style="italic")
    ax.set_xlim(-0.2, 10.1); ax.set_ylim(-0.2, 4.1); return save(fig, path)


def stick(ax, cx, cy, pts, lone=(), lab="", ang="", center="A", lig="B", fs=8.5):
    for (x, y, kind) in pts:
        if kind == "w":   # wedge (towards viewer)
            d = np.array([x, y]); u = d / np.hypot(*d); n = np.array([-u[1], u[0]]) * 0.09
            ax.add_patch(Polygon([(cx, cy), (cx + x + n[0], cy + y + n[1]), (cx + x - n[0], cy + y - n[1])], fc=INK, ec=INK))
        elif kind == "h":  # hashed (away)
            for t in np.linspace(0.15, 1, 7):
                d = np.array([x, y]) * t; u = np.array([-y, x]) / np.hypot(x, y) * 0.08 * t
                ax.plot([cx + d[0] - u[0], cx + d[0] + u[0]], [cy + d[1] - u[1], cy + d[1] + u[1]], color=INK, lw=1)
        else:
            ax.plot([cx, cx + x], [cy, cy + y], color=INK, lw=1.8)
        ax.add_patch(Circle((cx + x, cy + y), 0.14, fc=LB, ec=INK, zorder=4))
    for (x, y) in lone:
        ax.add_patch(Ellipse((cx + x * 0.6, cy + y * 0.6), 0.32, 0.5, angle=np.degrees(np.arctan2(y, x)) + 90, fc=Y, ec=ORANGE, zorder=2))
        ax.plot([cx + x * 0.55 - 0.05, cx + x * 0.55 + 0.05], [cy + y * 0.55, cy + y * 0.55], "o", color=ORANGE, ms=2, zorder=3)
    ax.add_patch(Circle((cx, cy), 0.18, fc=LR, ec=INK, zorder=5))
    ax.text(cx, cy - 1.15, lab, ha="center", fontsize=fs, weight="bold"); ax.text(cx, cy - 1.42, ang, ha="center", fontsize=fs - 0.5)


def vsepr(path):
    fig, ax = new(10, 5.6)
    r = 0.75
    stick(ax, 0.9, 4.2, [(-r, 0, "l"), (r, 0, "l")], lab="2: linear", ang="180° BeCl₂, CO₂")
    stick(ax, 3.0, 4.2, [(0, r, "l"), (r * np.cos(np.radians(-30)), r * np.sin(np.radians(-30)), "l"), (-r * np.cos(np.radians(30)), -r * 0.5, "l")], lab="3: trigonal planar", ang="120° BF₃, BCl₃")
    stick(ax, 5.1, 4.2, [(0, r, "l"), (-0.7, -0.35, "l"), (0.45, -0.5, "w"), (0.3, -0.15, "h")], lab="4: tetrahedral", ang="109°28′ CH₄, NH₄⁺")
    stick(ax, 7.2, 4.2, [(0, r, "l"), (0, -r, "l"), (-r, 0, "l"), (0.5, -0.35, "w"), (0.45, 0.25, "h")], lab="5: trigonal bipyramidal", ang="120°, 90° PCl₅")
    stick(ax, 9.2, 4.2, [(0, r, "l"), (0, -r, "l"), (-r, 0, "l"), (r, 0, "l"), (0.4, -0.4, "w"), (-0.4, 0.4, "h")], lab="6: octahedral", ang="90° SF₆")
    stick(ax, 0.9, 1.4, [(0.7 * np.cos(np.radians(210)), 0.7 * np.sin(np.radians(210)), "l"), (0.7 * np.cos(np.radians(-30)), 0.7 * np.sin(np.radians(-30)), "l")], lone=[(0, 0.75)], lab="AB₂E bent", ang="119.3° SO₂, O₃")
    stick(ax, 3.0, 1.4, [(-0.7, -0.35, "l"), (0.45, -0.5, "w"), (0.35, -0.12, "h")], lone=[(0, 0.75)], lab="AB₃E pyramidal", ang="107° NH₃")
    stick(ax, 5.1, 1.4, [(-0.6, -0.45, "l"), (0.6, -0.45, "l")], lone=[(-0.45, 0.6), (0.45, 0.6)], lab="AB₂E₂ bent", ang="104.5° H₂O")
    stick(ax, 7.2, 1.4, [(0, r, "l"), (0, -r, "l"), (r * 0.95, 0, "l")], lone=[(-0.6, 0.4), (-0.6, -0.4)], lab="AB₃E₂ T-shape", ang="ClF₃")
    stick(ax, 9.2, 1.4, [(0, r, "l"), (0, -r, "l"), (-r, 0, "l"), (r, 0, "l")], lone=[(0.45, 0.5), (-0.45, -0.5)], lab="AB₄E₂ sq. planar", ang="XeF₄")
    ax.text(5, -0.5, "red = central atom A, blue = bonded atom B, yellow lobe = lone pair E;  repulsion LP–LP > LP–BP > BP–BP", ha="center", fontsize=8.6, style="italic")
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.7, 5.2); return save(fig, path)


def pecurve(path):
    fig, ax = plt.subplots(figsize=(6.0, 3.4))
    r = np.linspace(40, 300, 400); De, re, a = 436, 74, 0.0195
    E = De * (1 - np.exp(-a * (r - re))) ** 2 - De
    ax.plot(r, E, color=BLUE, lw=2); ax.axhline(0, color=GREY, lw=0.8)
    ax.annotate("", xy=(re, -436), xytext=(re, 0), arrowprops=dict(arrowstyle="<->", color=RED)); ax.text(re + 4, -230, "436 kJ mol⁻¹\nreleased", color=RED, fontsize=8)
    ax.axvline(re, color=GREY, ls=":", lw=0.8); ax.text(re + 3, 120, "74 pm\n(bond length)", fontsize=8)
    ax.text(200, 40, "atoms far apart: E = 0", fontsize=8); ax.text(42, 250, "repulsion\ndominates", fontsize=8, color=RED)
    ax.set_xlim(40, 300); ax.set_ylim(-500, 400); ax.set_xlabel("internuclear distance (pm)", fontsize=9); ax.set_ylabel("potential energy (kJ mol⁻¹)", fontsize=9)
    ax.set_title("Potential energy curve for formation of H₂", fontsize=9.5); ax.tick_params(labelsize=8)
    fig.tight_layout(); return save(fig, path)


def plobe(ax, cx, cy, ang, L=0.8, W=0.33, c=LB, ec=BLUE, small=None):
    th = np.linspace(-np.pi / 2, np.pi / 2, 200); rr = L * np.cos(th) ** 2
    px, py = rr * np.cos(th), rr * np.sin(th) * W / 0.5
    a = np.radians(ang); X = px * np.cos(a) - py * np.sin(a); Yy = px * np.sin(a) + py * np.cos(a)
    ax.fill(cx + X, cy + Yy, color=c, ec=ec, lw=1.1, alpha=0.9)


def overlap(path):
    fig, ax = new(10, 3.8)
    # s-s
    ax.add_patch(Circle((0.6, 2.8), 0.4, fc=LB, ec=BLUE, alpha=0.8)); ax.add_patch(Circle((1.2, 2.8), 0.4, fc=LB, ec=BLUE, alpha=0.8))
    ax.text(0.9, 2.1, "s–s σ (H₂)", ha="center", fontsize=9)
    # s-p
    ax.add_patch(Circle((3.0, 2.8), 0.38, fc=LR, ec=RED, alpha=0.8)); plobe(ax, 3.35, 2.8, 0); plobe(ax, 3.35, 2.8, 180, c="white", ec=BLUE)
    ax.text(3.4, 2.1, "s–p σ (HF)", ha="center", fontsize=9)
    # p-p sigma
    plobe(ax, 5.6, 2.8, 0); plobe(ax, 5.6, 2.8, 180, c="white"); plobe(ax, 6.2, 2.8, 180); plobe(ax, 6.2, 2.8, 0, c="white")
    ax.text(5.9, 2.1, "p–p σ end-on (F₂)", ha="center", fontsize=9)
    # pi
    for x in (8.3, 8.85):
        plobe(ax, x, 2.8, 90, c=LB); plobe(ax, x, 2.8, 270, c="white")
    ax.plot([7.6, 9.6], [2.8, 2.8], color=GREY, ls="--", lw=0.8); ax.text(8.6, 1.75, "p–p π sideways\n(lateral)", ha="center", fontsize=9)
    ax.add_patch(Ellipse((8.575, 3.4), 0.9, 0.35, fc="none", ec=RED, ls="--")); ax.add_patch(Ellipse((8.575, 2.2), 0.9, 0.35, fc="none", ec=RED, ls="--"))
    ax.text(5, 1.0, "σ bond: overlap ALONG the internuclear axis – large overlap, strong, free rotation, exists alone", ha="center", fontsize=9)
    ax.text(5, 0.55, "π bond: SIDEWAYS overlap above & below the axis – smaller overlap, weaker, formed only after a σ bond", ha="center", fontsize=9)
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(0.3, 3.8); return save(fig, path)


def hybrid(path):
    fig, ax = new(10, 3.6)
    def hlobe(cx, cy, ang, L=0.85):
        plobe(ax, cx, cy, ang, L=L, W=0.38, c=LB); plobe(ax, cx, cy, ang + 180, L=0.25, W=0.2, c=LR, ec=RED)
    for a in (180, 0): hlobe(1.3, 2.0, a)
    ax.text(1.3, 0.8, "sp: 2 orbitals, 180°\nlinear (BeCl₂, C₂H₂)", ha="center", fontsize=9)
    for a in (90, 210, 330): hlobe(4.3, 2.0, a)
    ax.text(4.3, 0.8, "sp²: 3 orbitals, 120°\ntrigonal planar (BF₃, C₂H₄)", ha="center", fontsize=9)
    for a, L in ((90, 0.85), (200, 0.8), (330, 0.8), (250, 0.55)): hlobe(7.4, 2.0, a, L)
    ax.text(7.4, 0.8, "sp³: 4 orbitals, 109°28′\ntetrahedral (CH₄, NH₃, H₂O)", ha="center", fontsize=9)
    ax.text(5, 0.1, "each hybrid orbital: one big lobe (used for bonding → better overlap) and one small lobe", ha="center", fontsize=8.5, style="italic")
    ax.set_xlim(-0.1, 9.6); ax.set_ylim(-0.1, 3.1); return save(fig, path)


def boxes(ax, x, y, groups, lab):
    ax.text(x - 0.15, y + 0.2, lab, ha="right", va="center", fontsize=9)
    cx = x
    for gname, elec in groups:
        for e in elec:
            ax.add_patch(Rectangle((cx, y), 0.42, 0.42, fc="white", ec=INK))
            ax.text(cx + 0.21, y + 0.21, {"u": "↑", "ud": "↑↓", "": ""}[e], ha="center", va="center", fontsize=11, color=BLUE)
            cx += 0.42
        ax.text(cx - 0.21 * len(elec), y - 0.17, gname, ha="center", va="top", fontsize=8)
        cx += 0.25


def hyb_boxes(path):
    fig, ax = new(10, 3.4)
    boxes(ax, 2.0, 2.4, [("1s", ["ud"]), ("2s", ["ud"]), ("2p", ["u", "u", ""])], "C ground state")
    boxes(ax, 2.0, 1.4, [("1s", ["ud"]), ("2s", ["u"]), ("2p", ["u", "u", "u"])], "excited state")
    boxes(ax, 2.0, 0.4, [("1s", ["ud"]), ("four sp³", ["u", "u", "u", "u"])], "sp³ hybridised")
    arr(ax, (4.7, 2.3), (4.7, 1.95), lw=1.2); arr(ax, (4.7, 1.3), (4.7, 0.95), lw=1.2)
    ax.text(4.9, 2.1, "promote one 2s e⁻", fontsize=8.5); ax.text(4.9, 1.1, "mix & recast 2s + 3 × 2p", fontsize=8.5)
    ax.text(7.0, 2.5, "sp²: 2s + 2p + 2p → 3 sp²,\n one pure p left (forms π)", fontsize=9, va="top")
    ax.text(7.0, 1.5, "sp: 2s + 2p → 2 sp,\n two pure p left (two π)", fontsize=9, va="top")
    ax.text(7.0, 0.6, "Be (BeCl₂) → sp;  B (BF₃) → sp²", fontsize=9, va="top")
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(0.0, 3.0); return save(fig, path)


def molecules(path):
    fig, ax = new(10, 3.8)
    # CH4
    c = (1.3, 2.0)
    for a, L in ((90, 0.85), (200, 0.8), (330, 0.8), (255, 0.55)):
        plobe(ax, *c, a, L=L, W=0.36)
        ax.add_patch(Circle((c[0] + (L + 0.12) * np.cos(np.radians(a)), c[1] + (L + 0.12) * np.sin(np.radians(a))), 0.17, fc=LR, ec=RED, alpha=0.9))
    ax.text(c[0], 0.55, "CH₄: 4 sp³–s σ bonds\ntetrahedral 109°28′", ha="center", fontsize=8.8)
    # C2H4
    c1, c2 = (3.8, 2.0), (4.75, 2.0)
    for cc, angs in ((c1, (180 - 60, 180 + 60)), (c2, (60, -60))):
        for a in angs:
            plobe(ax, *cc, a, L=0.6, W=0.32); ax.add_patch(Circle((cc[0] + 0.7 * np.cos(np.radians(a)), cc[1] + 0.7 * np.sin(np.radians(a))), 0.15, fc=LR, ec=RED))
        plobe(ax, *cc, 90, L=0.55, W=0.25, c="#E2EFDA", ec=GREEN); plobe(ax, *cc, 270, L=0.55, W=0.25, c="#E2EFDA", ec=GREEN)
    ax.plot([c1[0] + 0.15, c2[0] - 0.15], [2.0, 2.0], color=INK, lw=3)
    ax.add_patch(Ellipse((4.275, 2.5), 1.3, 0.3, fc="none", ec=GREEN, ls="--")); ax.add_patch(Ellipse((4.275, 1.5), 1.3, 0.3, fc="none", ec=GREEN, ls="--"))
    ax.text(4.275, 0.55, "C₂H₄: 1 σ(sp²–sp²) + 1 π(p–p)\n+ 4 σ(sp²–s); planar 120°", ha="center", fontsize=8.8)
    # C2H2
    xs = [6.4, 7.2, 8.2, 9.0]
    ax.plot([6.4, 9.0], [2.0, 2.0], color=INK, lw=2.5)
    for x in (7.2, 8.2): ax.add_patch(Circle((x, 2.0), 0.12, fc=GREY))
    for x in (6.4, 9.0): ax.add_patch(Circle((x, 2.0), 0.15, fc=LR, ec=RED))
    ax.add_patch(Ellipse((7.7, 2.45), 1.3, 0.35, fc="#E2EFDA", ec=GREEN, alpha=0.8)); ax.add_patch(Ellipse((7.7, 1.55), 1.3, 0.35, fc="#E2EFDA", ec=GREEN, alpha=0.8))
    ax.add_patch(Ellipse((7.7, 2.0), 1.3, 0.35, fc="#FFF2CC", ec=ORANGE, alpha=0.7))
    ax.text(7.7, 0.55, "C₂H₂: 1 σ(sp–sp) + 2 π (⊥ planes)\n+ 2 σ(sp–s); linear 180°", ha="center", fontsize=8.8)
    ax.set_xlim(0.0, 9.6); ax.set_ylim(0.2, 3.2); return save(fig, path)


def mo_form(path):
    fig, ax = new(10, 3.4)
    for x, s in ((0.6, "1s"), (1.6, "1s")): ax.add_patch(Circle((x, 2.2), 0.35, fc=LB, ec=BLUE, alpha=0.8)); ax.text(x, 2.7, s, ha="center", fontsize=9)
    ax.text(1.1, 1.4, "two H atoms", ha="center", fontsize=9)
    ax.add_patch(Ellipse((4.0, 2.7), 1.4, 0.65, fc=LB, ec=BLUE)); ax.text(5.0, 2.7, "σ1s bonding\n(ψA + ψB): electron\ndensity BETWEEN nuclei", fontsize=8.5, va="center")
    for x in (3.65, 4.35): ax.plot(x, 2.7, "o", color=INK, ms=3)
    ax.add_patch(Circle((3.5, 1.2), 0.32, fc=LB, ec=BLUE)); ax.add_patch(Circle((4.5, 1.2), 0.32, fc=LR, ec=RED))
    ax.plot([4.0, 4.0], [0.8, 1.6], color=INK, ls="--"); ax.text(4.0, 0.6, "node", ha="center", fontsize=8)
    for x in (3.5, 4.5): ax.plot(x, 1.2, "o", color=INK, ms=3)
    ax.text(5.0, 1.2, "σ*1s antibonding\n(ψA − ψB): density ≈ 0\nbetween nuclei", fontsize=8.5, va="center")
    arr(ax, (2.1, 2.3), (3.1, 2.65)); arr(ax, (2.1, 2.1), (3.0, 1.35))
    ax.text(7.6, 2.6, "Conditions for LCAO:\n• comparable energies\n• same symmetry about the\n  molecular (z) axis\n• maximum overlap", fontsize=9, va="top", bbox=dict(fc=Y, ec=GREY))
    ax.set_xlim(0.0, 10.0); ax.set_ylim(0.3, 3.2); return save(fig, path)


def modiag(path):
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 4.6))
    def diag(ax, title, nelec, o2=False):
        ax.axis("off"); ax.set_title(title, fontsize=10)
        if o2:
            levels = [("σ2s", 0), ("σ*2s", 1), ("σ2pz", 2.2), ("π2p", 3.0), ("π*2p", 4.0), ("σ*2pz", 5.0)]
        else:
            levels = [("σ2s", 0), ("σ*2s", 1), ("π2p", 2.2), ("σ2pz", 3.0), ("π*2p", 4.0), ("σ*2pz", 5.0)]
        cap = {"σ2s": 2, "σ*2s": 2, "σ2pz": 2, "π2p": 4, "π*2p": 4, "σ*2pz": 2}
        left = nelec
        for name, y in levels:
            n_orb = 2 if "π" in name else 1
            put = min(cap[name], left); left -= put
            xs = [1.1, 1.9] if n_orb == 2 else [1.5]
            per = [0] * n_orb
            for k in range(put): per[k % n_orb] += 1   # Hund: one each first
            for x, e in zip(xs, per):
                ax.plot([x - 0.3, x + 0.3], [y, y], color=RED if "*" in name else BLUE, lw=2)
                ax.text(x, y + 0.13, "↑↓" if e == 2 else ("↑" if e == 1 else ""), ha="center", fontsize=10)
            ax.text(2.5, y, name, fontsize=8.5, va="center", color=RED if "*" in name else BLUE)
        ax.set_xlim(0.4, 3.3); ax.set_ylim(-0.5, 5.6)
    diag(axs[0], "N₂ (10 valence e⁻)\nB.O. = (8 − 2)/2 = 3, diamagnetic", 10)
    diag(axs[1], "O₂ (12 valence e⁻)\nB.O. = (8 − 4)/2 = 2, PARAmagnetic", 12, True)
    diag(axs[2], "F₂ (14 valence e⁻)\nB.O. = (8 − 6)/2 = 1, diamagnetic", 14, True)
    fig.text(0.5, 0.01, "σ1s² σ*1s² (inner) not shown;  bond order = (Nb − Na)/2 counted over all electrons gives the same value", ha="center", fontsize=8.5, style="italic")
    fig.tight_layout(rect=(0, 0.04, 1, 1)); return save(fig, path)


def h2mo(path):
    fig, ax = new(8, 3.0)
    for x, lab_ in ((0.8, "H 1s"), (5.2, "H 1s")):
        ax.plot([x - 0.4, x + 0.4], [1.5, 1.5], color=INK, lw=2); ax.text(x, 1.65, "↑", ha="center", fontsize=11); ax.text(x, 1.15, lab_, ha="center", fontsize=9)
    ax.plot([2.6, 3.4], [2.5, 2.5], color=RED, lw=2); ax.text(3.6, 2.5, "σ*1s", va="center", fontsize=9, color=RED)
    ax.plot([2.6, 3.4], [0.5, 0.5], color=BLUE, lw=2); ax.text(3.0, 0.62, "↑↓", ha="center", fontsize=11); ax.text(3.6, 0.5, "σ1s", va="center", fontsize=9, color=BLUE)
    for x1, x2 in ((1.2, 2.6), (4.8, 3.4)):
        ax.plot([x1, x2], [1.5, 2.5], color=GREY, ls="--", lw=0.8); ax.plot([x1, x2], [1.5, 0.5], color=GREY, ls="--", lw=0.8)
    ax.text(6.3, 1.5, "H₂: σ1s²\nB.O. = (2 − 0)/2 = 1\n74 pm, 438 kJ mol⁻¹\ndiamagnetic\n\nHe₂: σ1s² σ*1s²\nB.O. = 0 → does not exist", fontsize=8.8, va="center")
    ax.set_xlim(0.2, 8.4); ax.set_ylim(0.2, 2.9); return save(fig, path)


def dipole(path):
    fig, ax = new(10, 3.4)
    def darrow(p, q, c=PURPLE):
        ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=c, lw=1.6))
    atom(ax, 0.3, 2.3, "F", 12); atom(ax, 1.0, 2.3, "Be", 12); atom(ax, 1.7, 2.3, "F", 12)
    darrow((0.8, 2.6), (0.4, 2.6)); darrow((1.2, 2.6), (1.6, 2.6)); ax.text(1.0, 1.6, "BeF₂ linear\nμ = 0", ha="center", fontsize=9)
    bx, by = 3.6, 2.2; atom(ax, bx, by, "B", 12)
    for a in (90, 210, 330):
        x, y = bx + 0.7 * np.cos(np.radians(a)), by + 0.7 * np.sin(np.radians(a)); atom(ax, x, y, "F", 11); bond(ax, (bx, by), (x, y), sh=0.2)
    ax.text(bx, 1.05, "BF₃ planar\nμ = 0 (dipoles cancel)", ha="center", fontsize=9)
    for k, (cx, sub, lab_, up) in enumerate([(6.1, "H", "NH₃  μ = 1.47 D\n(4.90 × 10⁻³⁰ C m)", True), (8.6, "F", "NF₃  μ = 0.23 D\n(0.80 × 10⁻³⁰ C m)", False)]):
        cy = 2.3; atom(ax, cx, cy, "N", 12); lp(ax, cx, cy, 90, r=0.32)
        for a in (210, 270, 330):
            x, y = cx + 0.75 * np.cos(np.radians(a)), cy + 0.75 * np.sin(np.radians(a)); atom(ax, x, y, sub, 11); bond(ax, (cx, cy), (x, y), sh=0.22)
        darrow((cx + 0.55, cy + 0.6), (cx + 0.55, cy + 0.95), c=ORANGE); ax.text(cx + 0.65, cy + 0.8, "lone pair", fontsize=7.5, color=ORANGE)
        if up: darrow((cx - 0.55, cy - 0.4), (cx - 0.55, cy + 0.2))
        else: darrow((cx - 0.55, cy + 0.2), (cx - 0.55, cy - 0.4))
        ax.text(cx - 0.65, cy - 0.1, "bonds", fontsize=7.5, color=PURPLE, ha="right")
        ax.text(cx, 1.05, lab_, ha="center", fontsize=9)
    ax.text(5, 0.25, "μ = Q × r (Debye, 1 D = 3.33564 × 10⁻³⁰ C m); arrow from + to −; molecular μ = vector sum of bond and lone-pair moments", ha="center", fontsize=8.5, style="italic")
    ax.set_xlim(-0.2, 10.0); ax.set_ylim(0.0, 3.5); return save(fig, path)


def resonance(path):
    fig, ax = new(10, 2.6)
    def o3(cx, d1, d2, hybrid=False):
        atom(ax, cx, 1.6, "O"); atom(ax, cx - 0.7, 1.0, "O"); atom(ax, cx + 0.7, 1.0, "O")
        if hybrid:
            for s in (-1, 1):
                bond(ax, (cx, 1.6), (cx + s * 0.7, 1.0)); a = np.array([cx, 1.6]); b = np.array([cx + s * 0.7, 1.0]); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]) * 0.08 * (-s)
                p, q = a + u * 0.24 + n, b - u * 0.24 + n; ax.plot([p[0], q[0]], [p[1], q[1]], color=INK, lw=1.4, ls=":")
            ax.text(cx - 0.55, 1.45, "128 pm", fontsize=7.5, ha="right"); ax.text(cx + 0.55, 1.45, "128 pm", fontsize=7.5)
        else:
            bond(ax, (cx, 1.6), (cx - 0.7, 1.0), d1); bond(ax, (cx, 1.6), (cx + 0.7, 1.0), d2)
            ax.text(cx - 0.5, 1.5, "121" if d1 == 2 else "148", fontsize=7.5, ha="right"); ax.text(cx + 0.5, 1.5, "121" if d2 == 2 else "148", fontsize=7.5)
            ax.text(cx + 0.2, 1.85, "+", color=RED, fontsize=11); ax.text(cx + (0.95 if d2 == 1 else -1.05), 1.1, "−", color=RED, fontsize=12)
    o3(1.2, 2, 1); ax.text(1.2, 0.35, "I", ha="center", fontsize=10)
    ax.text(2.55, 1.3, "⟷", fontsize=20, ha="center", va="center")
    o3(3.9, 1, 2); ax.text(3.9, 0.35, "II", ha="center", fontsize=10)
    ax.text(5.4, 1.3, "≡", fontsize=20, ha="center", va="center")
    o3(7.0, 1, 1, True); ax.text(7.0, 0.35, "III resonance hybrid", ha="center", fontsize=10)
    ax.text(8.4, 1.3, "both O–O bonds equal\n(between 148 single\nand 121 double)", fontsize=8.5, va="center")
    ax.set_xlim(0.2, 10.0); ax.set_ylim(0.15, 2.2); return save(fig, path)


ALL = dict(nacl=nacl, lattice=lattice, lewis=lewis, vsepr=vsepr, pecurve=pecurve, overlap=overlap, hybrid=hybrid, hyb_boxes=hyb_boxes,
           molecules=molecules, mo_form=mo_form, h2mo=h2mo, modiag=modiag, dipole=dipole, resonance=resonance)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
