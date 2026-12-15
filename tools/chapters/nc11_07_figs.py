"""Diagrams for Notes – Chemistry XI, Ch 7 Modern Periodic Table."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
SYM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe "
       "Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr "
       "Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()
assert len(SYM) == 118
BC = {"s": "#F8CBAD", "p": "#C6E0B4", "d": "#BDD7EE", "f": "#FFE699"}


def position(z):
    """(period, group or None, f-row index or None) for atomic number z."""
    starts = [1, 3, 11, 19, 37, 55, 87, 119]
    p = max(i for i in range(7) if starts[i] <= z) + 1; k = z - starts[p - 1]
    if p == 1: return p, (1 if z == 1 else 18), None
    if p in (2, 3): return p, (k + 1 if k < 2 else k + 11), None
    if p in (4, 5): return p, k + 1, None
    if k < 3: return p, k + 1, None                        # Cs, Ba, La / Fr, Ra, Ac
    if k < 17: return p, None, k - 2                       # Ce..Lu / Th..Lr  (1..14)
    return p, k - 13, None


def block(z):
    p, g, f = position(z)
    if f: return "f"
    if g in (1, 2) or z == 2: return "s" if z != 2 else "p"
    return "d" if 3 <= g <= 12 else "p"


def ptable(path):
    fig, ax = plt.subplots(figsize=(12, 7.4)); ax.set_aspect("equal"); ax.axis("off")
    for z in range(1, 119):
        p, g, f = position(z)
        x, y = ((g - 1), -p) if g else (2 + f, -p - 2.6)
        ax.add_patch(Rectangle((x, y), 0.95, 0.95, fc=BC[block(z)], ec="#555", lw=0.6))
        ax.text(x + 0.06, y + 0.8, str(z), fontsize=5.5, va="top")
        ax.text(x + 0.475, y + 0.33, SYM[z - 1], fontsize=8.5, ha="center", va="center", weight="bold")
    for g in range(1, 19):
        ytop = -1 if g in (1, 18) else (-2 if g in (2, 13, 14, 15, 16, 17) else -4)
        ax.text(g - 0.525, ytop + 1.1, str(g), ha="center", fontsize=9, color=BLUE, weight="bold")
    for p in range(1, 8): ax.text(-0.35, -p + 0.47, str(p), ha="center", va="center", fontsize=9, color=RED, weight="bold")
    ax.text(-0.9, -4, "Period", rotation=90, color=RED, fontsize=10, va="center")
    ax.text(9, 1.0, "Group", color=BLUE, fontsize=10, ha="center")
    ax.text(1.9, -8.15, "Lanthanoids (4f)", ha="right", fontsize=8.5, va="center"); ax.text(1.9, -9.15, "Actinoids (5f)", ha="right", fontsize=8.5, va="center")
    # metalloid zig-zag (B-Si-As-Te-At boundary)
    zz = [(12, -1), (13, -1), (13, -2), (14, -2), (14, -3), (15, -3), (15, -4), (16, -4), (16, -5), (17, -5), (17, -6)]
    ax.plot([a for a, _ in zz], [b + 0.0 for _, b in zz], color=INK, lw=2.2)
    for k, (b, lab) in enumerate([("s", "s-block  ns¹⁻²"), ("p", "p-block  ns²np¹⁻⁶"), ("d", "d-block  (n−1)d¹⁻¹⁰ns⁰⁻²"), ("f", "f-block  (n−2)f¹⁻¹⁴(n−1)d⁰⁻¹ns²")]):
        ax.add_patch(Rectangle((2.6 + k * 3.85, -10.9), 0.5, 0.5, fc=BC[b], ec="#555")); ax.text(3.2 + k * 3.85, -10.65, lab, fontsize=8.5, va="center")
    ax.text(9.0, -2.0, "thick staircase line: metal / non-metal border", fontsize=8, ha="center")
    ax.set_xlim(-1.2, 18.2); ax.set_ylim(-11.2, 1.4); return save(fig, path)


def radius(path):
    fig, ax = plt.subplots(figsize=(10, 3.8)); ax.set_aspect("equal"); ax.axis("off")
    for i in range(3):
        for j in range(3): ax.add_patch(Circle((0.6 + 1.12 * i, 0.6 + 1.12 * j), 0.56, fc="#BDD7EE", ec=INK, lw=1)); ax.text(0.6 + 1.12 * i, 0.6 + 1.12 * j, "Be", ha="center", va="center", fontsize=9)
    ax.annotate("", (1.72, 3.55), (0.6, 3.55), arrowprops=dict(arrowstyle="<->", lw=1.2, color=RED)); ax.text(1.16, 3.7, "224 pm", color=RED, ha="center", fontsize=9)
    ax.text(1.72, -0.4, "Metallic radius of Be = 224/2 = 112 pm", ha="center", fontsize=10)
    ax.add_patch(Circle((6.0, 1.6), 0.99, fc="#C6E0B4", ec=INK, lw=1)); ax.add_patch(Circle((7.4, 1.6), 0.99, fc="#C6E0B4", ec=INK, lw=1, alpha=0.85))
    ax.plot([6.0], [1.6], "k.", ms=6); ax.plot([7.4], [1.6], "k.", ms=6); ax.text(6.0, 1.3, "Cl", ha="center"); ax.text(7.4, 1.3, "Cl", ha="center")
    ax.annotate("", (7.4, 2.85), (6.0, 2.85), arrowprops=dict(arrowstyle="<->", lw=1.2, color=RED)); ax.text(6.7, 3.0, "198 pm (bond length)", color=RED, ha="center", fontsize=9)
    ax.text(6.7, -0.4, "Covalent radius of Cl = 198/2 = 99 pm", ha="center", fontsize=10)
    ax.set_xlim(-0.2, 9.2); ax.set_ylim(-0.7, 3.9); return save(fig, path)


def ie_graph(path):
    el = ["Li", "Be", "B", "C", "N", "O", "F", "Ne"]; v = [520, 899, 801, 1086, 1402, 1314, 1681, 2080]
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ax.plot(range(8), v, "o-", color=BLUE, lw=2, ms=7)
    for i, (e, y) in enumerate(zip(el, v)): ax.text(i, y + 70, str(y), ha="center", fontsize=8.5)
    ax.set_xticks(range(8)); ax.set_xticklabels([f"{e}\n{z}" for e, z in zip(el, range(3, 11))])
    ax.set_ylabel("ΔᵢH₁ / kJ mol⁻¹"); ax.set_ylim(300, 2300); ax.set_title("First ionization enthalpy across period 2 (textbook Table 7.4)", fontsize=10)
    ax.annotate("B < Be\n(2p less penetrating than 2s)", (2, 801), (2.5, 400), fontsize=8.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    ax.annotate("O < N\n(paired 2p electron repelled)", (5, 1314), (5.3, 800), fontsize=8.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    return save(fig, path)


def trends(path):
    fig, ax = plt.subplots(figsize=(10, 5.2)); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1.5, 0.8), 6, 3.6, fc="#F2F2F2", ec=INK, lw=1.2))
    ax.text(4.5, 2.6, "PERIODIC\nTABLE", ha="center", va="center", fontsize=16, color=GREY, weight="bold")
    ax.annotate("", (7.5, 4.75), (1.5, 4.75), arrowprops=dict(arrowstyle="-|>", lw=2, color=RED))
    ax.text(4.5, 4.95, "Across a period (left → right):  Zeff ↑", ha="center", fontsize=10, color=RED, weight="bold")
    across = ["atomic radius ↓", "ionization enthalpy ↑", "electron gain enthalpy more negative", "electronegativity ↑", "metallic character ↓ ; non-metallic ↑"]
    for k, s in enumerate(across): ax.text(7.9, 4.2 - 0.48 * k, "• " + s, fontsize=9.5, color=RED)
    ax.annotate("", (1.1, 0.8), (1.1, 4.4), arrowprops=dict(arrowstyle="-|>", lw=2, color=BLUE))
    ax.text(0.85, 2.6, "Down a group:\nnew shell, shielding ↑, Zeff ↓", ha="right", va="center", fontsize=10, color=BLUE, weight="bold")
    down = ["atomic radius ↑", "ionization enthalpy ↓", "electron gain enthalpy less negative", "electronegativity ↓", "metallic character ↑"]
    for k, s in enumerate(down): ax.text(1.6, 0.45 - 0.42 * k, "• " + s, fontsize=9.5, color=BLUE)
    ax.set_xlim(-3.2, 12.8); ax.set_ylim(-1.8, 5.3); return save(fig, path)


def ions(path):
    fig, ax = plt.subplots(figsize=(10, 3.2)); ax.set_aspect("equal"); ax.axis("off")
    data = [("Na", 1.86, 0.8, "#BDD7EE"), ("Na⁺", 0.98, 3.4, "#BDD7EE"), ("F⁻", 1.33, 6.0, "#C6E0B4"), ("Na⁺", 0.98, 8.3, "#BDD7EE"), ("Mg²⁺", 0.65, 10.1, "#BDD7EE")]
    for s, r, x, c in data:
        ax.add_patch(Circle((x, 1.2), r * 0.6, fc=c, ec=INK)); ax.text(x, 1.2, s, ha="center", va="center", fontsize=10, weight="bold")
    ax.text(0.8, -0.1, "186 pm", ha="center", fontsize=8.5); ax.text(3.4, -0.1, "98 pm", ha="center", fontsize=8.5)
    ax.text(6.0, -0.1, "133 pm (Z = 9)", ha="center", fontsize=8.5); ax.text(8.3, -0.1, "98 pm (Z = 11)", ha="center", fontsize=8.5); ax.text(10.1, -0.1, "Mg²⁺ (Z = 12)", ha="center", fontsize=8.5)
    ax.text(2.1, 2.55, "cation < parent atom", ha="center", fontsize=9.5, color=RED)
    ax.text(8.1, 2.55, "isoelectronic (10 e⁻): larger Z → smaller size", ha="center", fontsize=9.5, color=RED)
    ax.plot([4.8, 4.8], [-0.3, 2.7], color=GREY, ls="--")
    ax.set_xlim(-0.6, 11.2); ax.set_ylim(-0.4, 2.8); return save(fig, path)


ALL = dict(ptable=ptable, radius=radius, ie_graph=ie_graph, trends=trends, ions=ions)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
