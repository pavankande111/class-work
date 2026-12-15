"""Diagrams for Notes – Std 10 Science 1, Ch 3 Chemical Reactions and Equations."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK, mt
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch, Ellipse, Arc, Wedge
import numpy as np


def tube(ax, x, y, w, h, fill=None, fill_h=0, ec=INK, lw=1.4):
    """Test tube with round bottom; (x, y) = bottom-left of the straight part."""
    r = w / 2
    if fill:
        ax.add_patch(Rectangle((x, y), w, fill_h, fc=fill, ec="none"))
        ax.add_patch(Wedge((x + r, y), r, 180, 360, fc=fill, ec="none"))
    ax.plot([x, x], [y, y + h], color=ec, lw=lw); ax.plot([x + w, x + w], [y, y + h], color=ec, lw=lw)
    ax.add_patch(Arc((x + r, y), w, w, theta1=180, theta2=360, color=ec, lw=lw))


def burner(ax, cx, top):
    ax.add_patch(Rectangle((cx - 0.18, top - 1.3), 0.36, 1.3, fc="#BFBFBF", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((cx - 0.55, top - 1.45), 1.1, 0.18, fc="#7F7F7F", ec=INK, lw=1.1))
    ax.add_patch(Polygon([[cx - 0.17, top], [cx, top + 0.95], [cx + 0.17, top]], fc="#5B9BD5", ec="#2F5597", lw=0.8))
    ax.add_patch(Polygon([[cx - 0.09, top], [cx, top + 0.5], [cx + 0.09, top]], fc="#BDD7EE", ec="none"))


def limestone(path):
    fig, ax = plt.subplots(figsize=(6.4, 3.8)); ax.set_xlim(0, 11); ax.set_ylim(-2.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
    # tilted heating tube: draw in a rotated frame
    ang = np.radians(-20); R = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]])
    def tr(pts, ox=2.5, oy=1.6): return [tuple(R @ np.array(p) + np.array([ox, oy])) for p in pts]
    w = 0.7
    body = tr([(0, 0), (3.2, 0)]); body2 = tr([(0, w), (3.2, w)])
    ax.plot(*zip(*body), color=INK, lw=1.4); ax.plot(*zip(*body2), color=INK, lw=1.4)
    th = np.linspace(np.pi / 2, 3 * np.pi / 2, 30); cap = tr([(w / 2 * np.cos(t), w / 2 + w / 2 * np.sin(t)) for t in th])
    ax.plot(*zip(*cap), color=INK, lw=1.4)
    powder = tr([(-0.33, 0.2), (1.1, 0.02), (1.1, 0.0), (0, 0), (-0.3, 0.1)])
    ax.add_patch(Polygon(tr([(-0.25, 0.08), (1.2, 0.02), (1.2, 0.3), (-0.25, 0.32)]), fc="#F2F2F2", ec="#7F7F7F", lw=0.8, hatch="...."))
    cork = tr([(3.2, -0.05), (3.6, -0.05), (3.6, w + 0.05), (3.2, w + 0.05)]); ax.add_patch(Polygon(cork, fc="#C55A11", ec=INK, lw=1))
    s = tr([(3.6, w / 2)])[0]
    # delivery tube
    ax.plot([s[0], 7.4, 7.4], [s[1], s[1], -0.6], color="#404040", lw=2.2)
    tube(ax, 6.9, -1.0, 1.0, 3.2, fill="#DDEBF7", fill_h=1.6)
    for k in range(6): ax.add_patch(Circle((7.4 + 0.15 * np.sin(k * 2), -0.5 + 0.3 * k), 0.06, fc="white", ec="#2F5597", lw=0.6))
    # stand rod & clamp
    ax.plot([0.6, 0.6], [-1.6, 4.4], color="#7F7F7F", lw=3); ax.plot([0.6, 1.9], [3.0, 2.1], color="#7F7F7F", lw=2.5)
    ax.add_patch(Rectangle((0.0, -1.75), 1.8, 0.18, fc="#7F7F7F", ec=INK))
    burner(ax, 2.95, 0.15)
    ax.text(1.3, 3.6, "calcium carbonate\n(lime stone powder)", fontsize=9, ha="left"); arr(ax, (2.3, 3.45), (2.75, 2.2), lw=1)
    ax.text(4.6, -0.5, "heat strongly", fontsize=9, ha="center"); ax.text(8.15, 1.0, "lime water\nturns milky\n(CO$_2$ gas)", fontsize=9, ha="left")
    ax.text(5.3, 3.0, "delivery tube", fontsize=9); ax.text(4.95, 1.55, "cork", fontsize=8.5)
    ax.text(5.5, -2.35, r"CaCO$_3$ $\rightarrow$ CaO + CO$_2$;   Ca(OH)$_2$ + CO$_2$ $\rightarrow$ CaCO$_3\downarrow$ + H$_2$O", fontsize=9.5, ha="center")
    return save(fig, path)


def conservation(path):
    fig, ax = plt.subplots(figsize=(5.6, 3.8)); ax.set_xlim(0, 10); ax.set_ylim(-0.6, 7.2); ax.set_aspect("equal"); ax.axis("off")
    # balance
    ax.add_patch(Rectangle((1.5, 0), 7, 0.9, fc="#D9D9D9", ec=INK)); ax.add_patch(Rectangle((2.5, 0.9), 5, 0.18, fc="#7F7F7F", ec=INK))
    ax.add_patch(Rectangle((6.6, 0.25), 1.5, 0.45, fc="#E2F0D9", ec=INK, lw=0.8)); ax.text(7.35, 0.47, "0.00 g", ha="center", va="center", fontsize=8, family="monospace")
    # conical flask
    fl = [[3.2, 1.08], [6.8, 1.08], [5.55, 4.4], [5.55, 5.6], [4.45, 5.6], [4.45, 4.4]]
    ax.add_patch(Polygon([[3.45, 1.08], [6.55, 1.08], [6.0, 2.4], [4.0, 2.4]], fc="#DDEBF7", ec="none"))
    ax.add_patch(Polygon(fl, fc="none", ec=INK, lw=1.5))
    ax.add_patch(Rectangle((4.35, 5.6), 1.3, 0.55, fc="#404040", ec=INK))
    ax.plot([4.85, 4.85], [5.6, 4.6], color="#7F7F7F", lw=0.9)
    tube(ax, 4.6, 2.9, 0.5, 1.7, fill="#FBE5D6", fill_h=0.9)
    ax.text(0.1, 2.0, "sodium chloride\nsolution", fontsize=9); arr(ax, (1.9, 1.95), (3.9, 1.7), lw=1)
    ax.text(6.9, 3.6, "test tube with\nsilver nitrate\nsolution", fontsize=9); arr(ax, (6.85, 3.85), (5.2, 3.5), lw=1)
    ax.text(6.0, 5.9, "rubber cork, thread", fontsize=9)
    ax.text(0.1, 0.4, "balance", fontsize=9)
    ax.text(5, -0.45, "Mass before mixing = mass after mixing (white ppt of AgCl forms)", ha="center", fontsize=9, style="italic")
    return save(fig, path)


def types(path):
    fig, ax = plt.subplots(figsize=(7.0, 3.6)); ax.set_xlim(0, 14); ax.set_ylim(0, 8.2); ax.axis("off")
    C = {"A": "#C00000", "B": "#2F75B5", "C": "#548235", "D": "#BF9000"}
    def mol(x, y, s):
        for i, ch in enumerate(s):
            ax.add_patch(Circle((x + i * 0.55, y), 0.27, fc=C[ch], ec=INK, lw=0.8)); ax.text(x + i * 0.55, y, ch, ha="center", va="center", color="white", fontsize=8, fontweight="bold")
        return x + (len(s) - 1) * 0.55 + 0.27
    rows = [("1. Combination", [["A"], ["B"]], [["A", "B"]], "A + B → AB"),
            ("2. Decomposition", [["A", "B"]], [["A"], ["B"]], "AB → A + B"),
            ("3. Displacement", [["A"], ["B", "C"]], [["A", "C"], ["B"]], "A + BC → AC + B"),
            ("4. Double displacement", [["A", "B"], ["C", "D"]], [["A", "D"], ["C", "B"]], "AB + CD → AD + CB")]
    for i, (name, L, Rr, eq) in enumerate(rows):
        y = 7.2 - i * 1.95
        ax.text(0.1, y, name, fontsize=10, fontweight="bold", va="center")
        x = 4.6
        for j, m in enumerate(L):
            x = mol(x, y, "".join(m))
            if j < len(L) - 1: ax.text(x + 0.3, y, "+", fontsize=12, va="center", ha="center"); x += 0.87
        arr(ax, (7.4, y), (8.3, y), lw=1.6)
        x = 8.7
        for j, m in enumerate(Rr):
            x = mol(x, y, "".join(m))
            if j < len(Rr) - 1: ax.text(x + 0.3, y, "+", fontsize=12, va="center", ha="center"); x += 0.87
        ax.text(11.6, y, eq, fontsize=9.5, va="center", style="italic")
    return save(fig, path)


def bottles(path):
    fig, ax = plt.subplots(figsize=(5.8, 3.2)); ax.set_xlim(0, 11); ax.set_ylim(-1.2, 6); ax.set_aspect("equal"); ax.axis("off")
    for cx, lab, t, col, note in ((2.6, r"KNO$_3$ + water", "temp. falls", "#BDD7EE", "ENDOTHERMIC\n(heat absorbed)"),
                                  (8.2, "NaOH + water", "temp. rises", "#F8CBAD", "EXOTHERMIC\n(heat given out)")):
        ax.add_patch(FancyBboxPatch((cx - 1.2, 0), 2.4, 3.2, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=INK, lw=1.4))
        ax.add_patch(Rectangle((cx - 1.15, 0.05), 2.3, 1.9, fc=col, ec="none"))
        ax.add_patch(Rectangle((cx - 0.5, 3.2), 1.0, 0.5, fc="white", ec=INK, lw=1.2))
        # thermometer
        ax.add_patch(Rectangle((cx + 0.05, 0.6), 0.16, 4.6, fc="white", ec=INK, lw=0.9)); ax.add_patch(Circle((cx + 0.13, 0.55), 0.18, fc="#C00000", ec=INK, lw=0.9))
        lvl = 1.6 if "falls" in t else 3.8
        ax.add_patch(Rectangle((cx + 0.09, 0.6), 0.08, lvl, fc="#C00000", ec="none"))
        ax.text(cx, -0.45, lab, ha="center", fontsize=9.5); ax.text(cx, -1.0, note, ha="center", fontsize=8.5, fontweight="bold", va="top")
        ax.text(cx + 0.45, lvl + 0.6, t, fontsize=8.5, color="#C00000")
    return save(fig, path)


def rate_tile(path):
    fig, ax = plt.subplots(figsize=(5.4, 3.0)); ax.set_xlim(0, 10); ax.set_ylim(-1.4, 5.2); ax.set_aspect("equal"); ax.axis("off")
    rng = np.random.default_rng(3)
    for cx, lab, big in ((2.5, "pieces of Shahabad tile\n→ slow effervescence", True), (7.5, "powder of Shahabad tile\n→ fast effervescence", False)):
        tube(ax, cx - 0.6, 0.6, 1.2, 4.0, fill="#E2F0D9", fill_h=2.2)
        if big:
            for (dx, dy) in ((-0.25, 0.1), (0.2, 0.3), (-0.1, 0.65)): ax.add_patch(Polygon([[cx + dx - 0.2, 0.3 + dy], [cx + dx + 0.2, 0.25 + dy], [cx + dx + 0.15, 0.55 + dy], [cx + dx - 0.18, 0.6 + dy]], fc="#A6A6A6", ec=INK, lw=0.6))
            nb = 5
        else:
            for _ in range(70): ax.add_patch(Circle((cx + rng.uniform(-0.5, 0.5), rng.uniform(0.05, 0.35)), 0.03, fc="#7F7F7F", ec="none"))
            nb = 22
        for _ in range(nb): ax.add_patch(Circle((cx + rng.uniform(-0.45, 0.45), rng.uniform(0.6, 2.7)), 0.07, fc="white", ec="#548235", lw=0.6))
        ax.text(cx, -0.9, lab, ha="center", fontsize=9)
    ax.text(5, 4.9, "same mass, 10 mL dilute HCl in each", ha="center", fontsize=9, style="italic")
    return save(fig, path)


def rusting(path):
    fig, ax = plt.subplots(figsize=(7.0, 3.6)); ax.set_xlim(0, 14); ax.set_ylim(-2.0, 6.0); ax.set_aspect("equal"); ax.axis("off")
    data = [("Oil layer on\nboiled water", "#DDEBF7", 2.4, False, "no rust\n(no air)"), ("Salt solution", "#E2F0D9", 2.4, True, "heavy rust\n(fast)"),
            ("Air only\n(moist air)", None, 0, True, "rusts\n(air + moisture)"), ("Air + anhydrous\nCaCl$_2$ (dry)", None, 0, False, "no rust\n(no moisture)")]
    for i, (lab, col, fh, rust, res) in enumerate(data):
        cx = 1.8 + i * 3.4
        tube(ax, cx - 0.7, 0.4, 1.4, 4.2, fill=col, fill_h=fh)
        if i == 0: ax.add_patch(Rectangle((cx - 0.7, 0.4 + fh), 1.4, 0.35, fc="#FFE699", ec="none"))
        if i == 3:
            for k in range(25): ax.add_patch(Circle((cx + (k % 5 - 2) * 0.24, 0.15 + (k // 5) * 0.12), 0.08, fc="white", ec="#7F7F7F", lw=0.5))
            ax.add_patch(Rectangle((cx - 0.8, 4.6), 1.6, 0.5, fc="#404040", ec=INK))
        nail_c = "#C55A11" if rust else "#7F7F7F"
        ax.plot([cx, cx], [0.5 if i != 3 else 1.0, 3.3], color=nail_c, lw=3.2, solid_capstyle="butt"); ax.plot([cx - 0.25, cx + 0.25], [3.3, 3.3], color=nail_c, lw=3.2)
        if rust:
            for k in range(5): ax.add_patch(Circle((cx + (0.12 if k % 2 else -0.12), 0.9 + k * 0.45), 0.08, fc="#843C0C", ec="none"))
        ax.text(cx, 5.4, str(i + 1), ha="center", fontsize=11, fontweight="bold")
        ax.text(cx, -0.25, lab, ha="center", va="top", fontsize=8.5); ax.text(cx, -1.25, res, ha="center", va="top", fontsize=8.5, color="#C00000" if rust else "#2F5597", fontweight="bold")
    return save(fig, path)


def rust_cell(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.3)); ax.set_xlim(-1.6, 14); ax.set_ylim(-1.2, 5.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0.3, -0.8), 13.4, 1.4, fc="#BFBFBF", ec=INK, lw=1.2)); ax.text(12.9, -0.45, "Iron", fontsize=10, fontweight="bold")
    ax.add_patch(Wedge((7.6, 0.6), 3.8, 0, 180, fc="#DDEBF7", ec="#2F5597", lw=1.2))
    ax.text(7.6, 3.4, "water drop", ha="center", fontsize=9, color="#2F5597")
    # anode under the drop centre (less O2), cathode at edge (more O2)
    ax.add_patch(Polygon([[7.0, 0.6], [8.2, 0.6], [7.9, 0.0], [7.3, 0.0]], fc="#808080", ec=INK, lw=0.8))
    ax.text(7.6, -0.65, "ANODE", ha="center", fontsize=9, fontweight="bold", color="#C00000")
    ax.text(7.6, 1.35, r"Fe $\rightarrow$ Fe$^{2+}$ + 2e$^-$", ha="center", fontsize=9.5)
    ax.text(7.6, 0.85, "(oxidation)", ha="center", fontsize=8)
    ax.text(3.1, -0.5, "CATHODE", ha="center", fontsize=9, fontweight="bold", color="#2F5597")
    ax.text(1.0, 2.5, r"O$_2$ + 4H$^+$ + 4e$^-$ $\rightarrow$ 2H$_2$O", ha="center", fontsize=9.5); ax.text(1.0, 2.05, "(reduction, at the edge where O$_2$ is more)", ha="center", fontsize=8)
    arr(ax, (1.6, 1.85), (3.9, 0.75), lw=1.1)
    arr(ax, (7.0, 0.25), (4.1, 0.25), c="#C00000", lw=1.3); ax.text(5.6, 0.32, "e$^-$ flow through iron", fontsize=8, color="#C00000", ha="center", va="bottom")
    # rust at surface of drop edge
    for k in range(9): ax.add_patch(Circle((10.6 + 0.25 * (k % 3), 0.75 + 0.18 * (k // 3)), 0.12, fc="#843C0C", ec="none"))
    ax.text(12.0, 2.6, "rust collects\n" + r"Fe$_2$O$_3$·xH$_2$O", ha="center", fontsize=9); arr(ax, (11.8, 2.2), (11.0, 1.3), lw=1.1)
    ax.text(10.5, 4.6, r"Fe$^{2+}$ $\rightarrow$ Fe$^{3+}$ (air oxidation);  2Fe$^{3+}$ + 4H$_2$O $\rightarrow$ Fe$_2$O$_3$·H$_2$O + 6H$^+$", ha="center", fontsize=8.8)
    return save(fig, path)


def redox(path):
    fig, ax = plt.subplots(figsize=(6.0, 2.4)); ax.set_xlim(0, 12); ax.set_ylim(-1.8, 2.6); ax.axis("off")
    xs = {"CuO": 1.6, "+1": 3.0, "H2": 4.2, "ar": 5.8, "Cu": 7.6, "+2": 8.7, "H2O": 10.0}
    ax.text(xs["CuO"], 0, "CuO", ha="center", va="center", fontsize=16, fontweight="bold"); ax.text(xs["+1"], 0, "+", ha="center", va="center", fontsize=16)
    ax.text(xs["H2"], 0, r"H$_2$", ha="center", va="center", fontsize=16, fontweight="bold"); arr(ax, (5.1, 0), (6.6, 0), lw=2)
    ax.text(5.85, 0.25, "heat", ha="center", fontsize=9)
    ax.text(xs["Cu"], 0, "Cu", ha="center", va="center", fontsize=16, fontweight="bold"); ax.text(xs["+2"], 0, "+", ha="center", va="center", fontsize=16)
    ax.text(xs["H2O"], 0, r"H$_2$O", ha="center", va="center", fontsize=16, fontweight="bold")
    arr(ax, (1.6, 0.45), (7.6, 0.45), c="#2F75B5", lw=1.6, rad=-0.28); ax.text(4.6, 2.05, "Reduction (CuO loses oxygen)", ha="center", color="#2F75B5", fontsize=10, fontweight="bold")
    arr(ax, (4.2, -0.45), (10.0, -0.45), c="#C00000", lw=1.6, rad=0.28); ax.text(7.1, -1.7, "Oxidation (H$_2$ gains oxygen)", ha="center", color="#C00000", fontsize=10, fontweight="bold")
    ax.text(0.1, -1.3, "CuO = oxidant\nH$_2$ = reductant", fontsize=8.5, va="center")
    return save(fig, path)


ALL = dict(limestone=limestone, conservation=conservation, types=types, bottles=bottles, rate=rate_tile, rusting=rusting, rust_cell=rust_cell, redox=redox)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
