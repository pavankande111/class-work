"""Diagrams for Notes – Std 10 Science 1, Ch 2 Periodic Classification of Elements."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon
import numpy as np

SYM = ("H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd "
       "In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu "
       "Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()
assert len(SYM) == 118
METALLOIDS = {"B", "Si", "Ge", "As", "Sb", "Te", "Po"}
NONMETALS = {"H", "He", "C", "N", "O", "F", "Ne", "P", "S", "Cl", "Ar", "Se", "Br", "Kr", "I", "Xe", "Rn", "At", "Ts", "Og"}


def position(z):
    """(period, group) for main table; f-block returns ('f', row, col)."""
    if z == 1: return 1, 1
    if z == 2: return 1, 18
    starts = [(3, 2), (11, 3), (19, 4), (37, 5), (55, 6), (87, 7)]
    for s, p in reversed(starts):
        if z >= s: break
    k = z - s
    if p in (2, 3):
        return (p, 1 + k) if k < 2 else (p, 11 + k)
    if p in (4, 5):
        return p, 1 + k
    # periods 6, 7: k=0,1 groups 1-2; k=2..16 f-block (La..Lu / Ac..Lr); then groups 4..18
    if k < 2: return p, 1 + k
    if k < 17: return ("f", p, k - 2)
    return p, k - 13


def config(z):
    """K, L, M, N shell populations for Z <= 20 (as taught in Std 10)."""
    caps, out, left = [2, 8, 8, 2], [], z
    for c in caps:
        if left <= 0: break
        out.append(min(c, left)); left -= min(c, left)
    return out


def valency(z):
    v = config(z)[-1]
    if z in (2, 10, 18): return 0
    return v if v <= 4 else 8 - v


assert config(11) == [2, 8, 1] and config(20) == [2, 8, 8, 2] and valency(8) == 2 and valency(17) == 1 and valency(6) == 4 and valency(18) == 0
assert position(26) == (4, 8) and position(57) == ("f", 6, 0) and position(72) == (6, 4) and position(118) == (7, 18) and position(13) == (3, 13)


def modern_table(path):
    fig, ax = plt.subplots(figsize=(7.6, 4.9)); ax.set_xlim(-0.9, 18.2); ax.set_ylim(-12.0, 1.6); ax.set_aspect("equal"); ax.axis("off")
    col = {"s": "#F8CBAD", "p": "#C5E0B4", "d": "#BDD7EE", "f": "#FFE699"}
    def cell(x, y, z, blk):
        s = SYM[z - 1]
        ec = "#C00000" if s in METALLOIDS else "#555"
        ax.add_patch(Rectangle((x, y), 0.96, 0.96, fc=col[blk], ec=ec, lw=1.6 if s in METALLOIDS else 0.6))
        ax.text(x + 0.48, y + 0.62, s, ha="center", va="center", fontsize=7.6, fontweight="bold", color="#1F3864" if s in NONMETALS else INK)
        ax.text(x + 0.48, y + 0.2, str(z), ha="center", va="center", fontsize=4.8)
    for z in range(1, 119):
        p = position(z)
        if p[0] == "f":
            _, per, k = p; cell(2.6 + k, -9.0 - (per - 6) * 1.05, z, "f")
        else:
            per, g = p; blk = "s" if g <= 2 or z == 2 else ("d" if 3 <= g <= 12 else "p")
            cell(g - 1, -per, z, blk)
    for per, lab in ((6, "57–71"), (7, "89–103")):
        ax.add_patch(Rectangle((2, -per), 0.96, 0.96, fc=col["f"], ec="#555", lw=0.6)); ax.text(2.48, -per + 0.5, lab + ("\n*" if per == 6 else "\n#"), ha="center", va="center", fontsize=4.6)
    ax.text(1.6, -8.5, "* Lanthanides", fontsize=7.5, ha="right", va="center"); ax.text(1.6, -9.55, "# Actinides", fontsize=7.5, ha="right", va="center")
    for g in range(1, 19): ax.text(g - 0.52, 1.1 if g in (1, 18) else (0.1 if g in (2, 13, 14, 15, 16, 17) else -2.9), str(g), ha="center", fontsize=7, color="#7F7F7F")
    for per in range(1, 8): ax.text(-0.55, -per + 0.48, str(per), ha="center", va="center", fontsize=7.5, color="#7F7F7F")
    ax.text(-0.55, 1.1, "Period ↓", fontsize=6.5, ha="center", color="#7F7F7F"); ax.text(9.0, 1.1, "Group →", fontsize=7, color="#7F7F7F", ha="center")
    zz = [(12, -1.0), (12, -2.0), (13, -2.0), (13, -4.0), (14, -4.0), (14, -5.0), (15, -5.0), (15, -6.0), (16, -6.0), (16, -7.0)]
    ax.plot([p[0] for p in zz], [p[1] for p in zz], color="#C00000", lw=2.4)
    for x, t in ((0.5, "s-block"), (7.0, "d-block (transition elements)"), (14.5, "p-block")):
        ax.text(x + 0.5, -7.75, t, ha="center", fontsize=8, fontweight="bold")
    ax.text(10.1, -10.95, "f-block (inner transition elements)", ha="center", fontsize=8, fontweight="bold")
    ax.text(8.6, -11.7, "Red border = metalloid  |  dark-blue symbol = non-metal  |  red zig-zag line: metals on left, non-metals on right", fontsize=7, ha="center", va="center", color="#C00000")
    return save(fig, path)


def triads(path):
    data = [("Li, Na, K", 6.9, 23.0, 39.1), ("Ca, Sr, Ba", 40.1, 87.6, 137.3), ("Cl, Br, I", 35.5, 79.9, 126.9)]
    fig, ax = plt.subplots(figsize=(6.8, 3.0)); ax.set_xlim(-28, 150); ax.set_ylim(-0.9, 3.0); ax.axis("off")
    for i, (n, a, b, c) in enumerate(data):
        y = 2.3 - i * 1.05; mean = (a + c) / 2
        ax.plot([a, c], [y, y], color="#888", lw=1.2, zorder=1)
        for m, s, cc in ((a, n.split(", ")[0], "#2F75B5"), (b, n.split(", ")[1], "#C00000"), (c, n.split(", ")[2], "#2F75B5")):
            ax.plot([m], [y], "o", ms=9, color=cc, zorder=3); ax.text(m, y + 0.12, f"{s} ({m})", ha="center", va="bottom", fontsize=8.5)
        ax.plot([mean], [y], "v", ms=7, color="#C00000", zorder=4)
        ax.text(mean, y - 0.12, f"mean of 1st & 3rd = {mean:.1f}", ha="center", va="top", fontsize=7.5, color="#C00000")
        ax.text(-27, y, n, fontsize=9, fontweight="bold", va="center")
    ax.text(60, -0.75, "atomic mass →   (middle element ≈ mean of the other two)", ha="center", fontsize=9, style="italic")
    return save(fig, path)


def octaves(path):
    notes = ["Do (Sa)", "Re (Re)", "Mi (Ga)", "Fa (Ma)", "So (Pa)", "La (Dha)", "Ti (Ni)"]
    rows = [["H", "Li", "Be", "B", "C", "N", "O"], ["F", "Na", "Mg", "Al", "Si", "P", "S"], ["Cl", "K", "Ca", "Cr", "Ti", "Mn", "Fe"],
            ["Co & Ni", "Cu", "Zn", "Y", "In", "As", "Se"], ["Br", "Rb", "Sr", "Ce & La", "Zr", "", ""]]
    fig, ax = plt.subplots(figsize=(6.8, 2.6)); ax.set_xlim(0, 7.2); ax.set_ylim(-5.4, 1.1); ax.axis("off")
    hi = {(0, 1): "#F8CBAD", (1, 1): "#F8CBAD", (0, 2): "#C5E0B4", (1, 2): "#C5E0B4", (1, 0): "#BDD7EE", (2, 0): "#BDD7EE", (3, 0): "#FF9999"}
    for j, n in enumerate(notes):
        ax.add_patch(Rectangle((j + 0.1, 0.1), 1.0, 0.8, fc="#D9D9D9", ec="#555")); ax.text(j + 0.6, 0.5, n, ha="center", va="center", fontsize=8, fontweight="bold")
    for i, r in enumerate(rows):
        for j, s in enumerate(r):
            ax.add_patch(Rectangle((j + 0.1, -i - 0.9), 1.0, 0.8, fc=hi.get((i, j), "white"), ec="#555", lw=0.8))
            ax.text(j + 0.6, -i - 0.5, s, ha="center", va="center", fontsize=9)
    return save(fig, path)


def radius(path):
    p2 = [("Li", 152), ("Be", 111), ("B", 88), ("C", 77), ("N", 74), ("O", 66)]
    g1 = [("Li", 152), ("Na", 186), ("K", 231), ("Rb", 244), ("Cs", 262)]
    assert all(a[1] > b[1] for a, b in zip(p2, p2[1:])) and all(a[1] < b[1] for a, b in zip(g1, g1[1:]))
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.7))
    for ax, d, t, c in ((axs[0], p2, "Period 2: radius decreases →", "#2F75B5"), (axs[1], g1, "Group 1: radius increases ↓", "#C55A11")):
        ax.bar([s for s, _ in d], [r for _, r in d], color=c, width=0.6)
        for i, (_, r) in enumerate(d): ax.text(i, r + 4, str(r), ha="center", fontsize=8.5)
        ax.set_title(t, fontsize=10); ax.set_ylabel("atomic radius (pm)", fontsize=9); ax.spines[["top", "right"]].set_visible(False); ax.set_ylim(0, 290)
    fig.tight_layout()
    return save(fig, path)


def trends(path):
    fig, ax = plt.subplots(figsize=(7.0, 3.4)); ax.set_xlim(-0.5, 14); ax.set_ylim(-1.6, 7.0); ax.axis("off")
    ax.add_patch(Rectangle((3.0, 0.5), 7.0, 4.6, fc="#F2F2F2", ec="#555"))
    ax.add_patch(Polygon([[3.0, 0.5], [3.0, 5.1], [6.0, 5.1], [8.0, 0.5]], fc="#BDD7EE", ec="none"))
    ax.add_patch(Polygon([[7.2, 5.1], [10, 5.1], [10, 0.5], [9.2, 0.5]], fc="#C5E0B4", ec="none"))
    ax.text(4.5, 2.8, "Metals", fontsize=12, fontweight="bold", ha="center"); ax.text(9.1, 3.6, "Non-\nmetals", fontsize=11, fontweight="bold", ha="center")
    ax.text(7.25, 2.4, "Metalloids", fontsize=9.5, rotation=-66, ha="center", va="center", color="#C00000")
    arr(ax, (3.0, 5.6), (10.0, 5.6), lw=2); ax.text(6.5, 5.85, "Across a period (left → right)", ha="center", fontsize=10, fontweight="bold")
    ax.text(6.5, 6.25, "", ha="center")
    ax.text(10.3, 5.8, "1. atomic radius decreases\n2. electronegativity & non-metallic character increase\n3. electropositivity & metallic character decrease",
            fontsize=8.6, va="top")
    arr(ax, (2.4, 5.1), (2.4, 0.5), lw=2); ax.text(2.1, 2.8, "Down a group", rotation=90, ha="center", va="center", fontsize=10, fontweight="bold")
    ax.text(-0.4, -0.2, "1. atomic radius increases   2. electronegativity & non-metallic character decrease   3. electropositivity & metallic character increase",
            fontsize=8.6, va="top")
    return save(fig, path)


def shells(path):
    fig, ax = plt.subplots(figsize=(6.6, 2.8)); ax.set_xlim(0, 14.5); ax.set_ylim(-3.6, 3.4); ax.set_aspect("equal"); ax.axis("off")
    def atom(cx, sym, sh, col):
        for i, n in enumerate(sh):
            r = 0.8 + 0.62 * i; ax.add_patch(Circle((cx, 0), r, fc="none", ec="#888", lw=0.9))
            for k in range(n):
                a = math.radians(90 + 360 * k / n); ax.add_patch(Circle((cx + r * math.cos(a), r * math.sin(a)), 0.13, fc=col if i < len(sh) - 1 or sym == "Ar" else "#C00000", ec="none", zorder=3))
        ax.add_patch(Circle((cx, 0), 0.5, fc="#F2F2F2", ec="#333")); ax.text(cx, 0, sym, ha="center", va="center", fontsize=10, fontweight="bold")
    atom(3.2, "Ar", [2, 8, 8], "#548235"); ax.text(3.2, -3.3, "Argon (18): 2, 8, 8\nperiod 3 ends – octet complete", ha="center", fontsize=9.5)
    atom(10.6, "K", [2, 8, 8, 1], "#2F5597"); ax.text(10.6, -3.3, "Potassium (19): 2, 8, 8, 1\nnew shell (N) → period 4 begins", ha="center", fontsize=9.5)
    arr(ax, (5.8, 0), (7.3, 0), lw=2)
    return save(fig, path)


ALL = dict(table=modern_table, triads=triads, octaves=octaves, radius=radius, trends=trends, shells=shells)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
