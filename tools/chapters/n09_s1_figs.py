"""Diagrams for Notes – Std 10 Science 1, Ch 9 Carbon Compounds.
Electron-dot and structural formulae are drawn from an atom/bond list; every structure is
checked so that each atom's bonds + lone pairs give its valency/octet (asserted)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
from matplotlib.patches import Circle, Rectangle, Polygon, FancyBboxPatch, Ellipse
import numpy as np

VAL = {"H": 1, "C": 4, "N": 3, "O": 2, "Cl": 1, "S": 2, "Br": 1, "F": 1}
VE = {"H": 1, "C": 4, "N": 5, "O": 6, "Cl": 7, "S": 6, "Br": 7, "F": 7}
RED, BLUE, GREEN = "#C00000", "#2F75B5", "#548235"


def check_valency(atoms, bonds):
    deg = {k: 0 for k in atoms}
    for a, b, o in bonds: deg[a] += o; deg[b] += o
    for k, (x, y, s) in atoms.items(): assert deg[k] == VAL[s], (k, s, deg[k])
    return deg


def struct(ax, atoms, bonds, fs=13, gap=0.07, color=INK):
    check_valency(atoms, bonds)
    for a, b, o in bonds:
        (x1, y1, _), (x2, y2, _) = atoms[a], atoms[b]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); px, py = -dy / L, dx / L
        sh = 0.24 / L
        xa, ya, xb, yb = x1 + dx * sh, y1 + dy * sh, x2 - dx * sh, y2 - dy * sh
        for k in range(o):
            off = (k - (o - 1) / 2) * gap * 1.6
            ax.plot([xa + px * off, xb + px * off], [ya + py * off, yb + py * off], color=color, lw=1.4)
    for k, (x, y, s) in atoms.items(): ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold", color=color)


def dots(ax, atoms, bonds, lone=None, fs=13, colors=None):
    """Electron-dot structure (without circles). Shared pairs between atoms; lone pairs at given angles.
    Electrons of the first atom of each bond are dots, of the second are crosses (as in the textbook)."""
    deg = check_valency(atoms, bonds); lone = lone or {}
    for k, (x, y, s) in atoms.items():   # octet / duplet check
        nl = len(lone.get(k, []))
        assert deg[k] + nl * 2 == VE[s] if s != "H" else deg[k] == 1, (k, s, deg[k], nl)
        assert (2 * deg[k] + 2 * nl == 8) or s == "H"
    for a, b, o in bonds:
        (x1, y1, _), (x2, y2, _) = atoms[a], atoms[b]
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; px, py = -uy, ux
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        for k in range(o):
            off = (k - (o - 1) / 2) * 0.17
            ax.text(mx - ux * 0.09 + px * off, my - uy * 0.09 + py * off, "•", ha="center", va="center", fontsize=fs - 3, color=RED)
            ax.text(mx + ux * 0.09 + px * off, my + uy * 0.09 + py * off, "×", ha="center", va="center", fontsize=fs - 4, color=BLUE)
    for k, angs in lone.items():
        x, y, s = atoms[k]
        for a in angs:
            r = 0.34; cx, cy = x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))
            px, py = -math.sin(math.radians(a)), math.cos(math.radians(a))
            for t in (-0.07, 0.07): ax.text(cx + px * t, cy + py * t, "•", ha="center", va="center", fontsize=fs - 3, color=RED)
    for k, (x, y, s) in atoms.items(): ax.text(x, y, s, ha="center", va="center", fontsize=fs, fontweight="bold")


def panel(ax, xl, yl, title=None):
    ax.set_xlim(*xl); ax.set_ylim(*yl); ax.set_aspect("equal"); ax.axis("off")
    if title: ax.set_title(title, fontsize=9)


def simple(path):
    fig, axs = plt.subplots(2, 4, figsize=(7.4, 3.4))
    mols = [("H₂ (single bond)", {"a": (0, 0, "H"), "b": (1, 0, "H")}, [("a", "b", 1)], {}),
            ("Cl₂ (single bond)", {"a": (0, 0, "Cl"), "b": (1, 0, "Cl")}, [("a", "b", 1)], {"a": [90, 180, 270], "b": [90, 0, 270]}),
            ("O₂ (double bond)", {"a": (0, 0, "O"), "b": (1, 0, "O")}, [("a", "b", 2)], {"a": [135, 225], "b": [45, 315]}),
            ("N₂ (triple bond)", {"a": (0, 0, "N"), "b": (1, 0, "N")}, [("a", "b", 3)], {"a": [180], "b": [0]})]
    for j, (t, at, bd, lp) in enumerate(mols):
        dots(axs[0, j], at, bd, lp); panel(axs[0, j], (-0.7, 1.7), (-0.7, 0.7), t)
        struct(axs[1, j], at, bd); panel(axs[1, j], (-0.7, 1.7), (-0.5, 0.5))
    fig.tight_layout()
    return save(fig, path)


def molecules(path):
    fig, axs = plt.subplots(2, 4, figsize=(7.4, 3.8))
    h2o = ({"o": (0, 0, "O"), "h1": (-0.8, -0.6, "H"), "h2": (0.8, -0.6, "H")}, [("o", "h1", 1), ("o", "h2", 1)], {"o": [60, 120]})
    nh3 = ({"n": (0, 0, "N"), "h1": (-0.9, -0.3, "H"), "h2": (0.9, -0.3, "H"), "h3": (0, -1.0, "H")}, [("n", "h1", 1), ("n", "h2", 1), ("n", "h3", 1)], {"n": [90]})
    ch4 = ({"c": (0, 0, "C"), "h1": (-1, 0, "H"), "h2": (1, 0, "H"), "h3": (0, 1, "H"), "h4": (0, -1, "H")}, [("c", "h1", 1), ("c", "h2", 1), ("c", "h3", 1), ("c", "h4", 1)], {})
    co2 = ({"o1": (-1, 0, "O"), "c": (0, 0, "C"), "o2": (1, 0, "O")}, [("c", "o1", 2), ("c", "o2", 2)], {"o1": [135, 225], "o2": [45, 315]})
    for j, (t, (at, bd, lp)) in enumerate([("Water H₂O", h2o), ("Ammonia NH₃", nh3), ("Methane CH₄", ch4), ("Carbon dioxide CO₂", co2)]):
        dots(axs[0, j], at, bd, lp); panel(axs[0, j], (-1.5, 1.5), (-1.4, 1.4), t)
        struct(axs[1, j], at, bd); panel(axs[1, j], (-1.5, 1.5), (-1.4, 1.4))
    fig.tight_layout()
    return save(fig, path)


def chain(n, double=None, triple=None, y0=0.0, branch=None):
    at, bd = {}, []
    for i in range(n): at[f"c{i}"] = (i * 1.0, y0, "C")
    for i in range(n - 1):
        o = 2 if double == i else 3 if triple == i else 1
        bd.append((f"c{i}", f"c{i + 1}", o))
    return at, bd


def add_h(at, bd, dirs=None):
    """Fill hydrogens around each carbon in free directions (up/down/left/right)."""
    deg = {k: 0 for k in at}
    for a, b, o in bd: deg[a] += o; deg[b] += o
    occupied = {k: [] for k in at}
    for a, b, o in bd:
        (x1, y1, _), (x2, y2, _) = at[a], at[b]
        occupied[a].append((round(x2 - x1), round(y2 - y1))); occupied[b].append((round(x1 - x2), round(y1 - y2)))
    n = 0
    for k in list(at):
        x, y, s = at[k]
        if s != "C": continue
        need = 4 - deg[k]
        order = [(0, 1), (0, -1), (-1, 0), (1, 0)]
        if need == 1 and occupied[k]:
            o0 = occupied[k][0]; order = [(-o0[0], -o0[1])] + order
        for d in order:
            if need == 0: break
            if d in occupied[k]: continue
            hk = f"h{n}"; n += 1; at[hk] = (x + d[0] * 0.85, y + d[1] * 0.85, "H"); bd.append((k, hk, 1)); need -= 1; occupied[k].append(d)
        assert need == 0
    return at, bd


def two_carbon(path):
    fig, axs = plt.subplots(2, 3, figsize=(7.4, 3.6))
    for j, (name, kw) in enumerate([("Ethane C₂H₆ (single bond)", {}), ("Ethene C₂H₄ (double bond)", {"double": 0}), ("Ethyne C₂H₂ (triple bond)", {"triple": 0})]):
        at, bd = add_h(*chain(2, **kw))
        struct(axs[0, j], at, bd); panel(axs[0, j], (-1.2, 2.2), (-1.2, 1.2), name)
        dots(axs[1, j], at, bd); panel(axs[1, j], (-1.2, 2.2), (-1.2, 1.2))
    fig.tight_layout()
    return save(fig, path)


def condensed(ax, nodes, bonds, fs=10):
    """nodes: key -> (x, y, label like CH3/CH2/CH/C); bonds single. Checks tetravalency."""
    deg = {k: 0 for k in nodes}
    for a, b in bonds: deg[a] += 1; deg[b] += 1
    for k, (x, y, lab) in nodes.items():
        h = 0 if lab == "C" else (1 if lab == "CH" else int(lab[2:]))
        assert deg[k] + h == 4, (k, lab)
    for a, b in bonds:
        (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]; dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy)
        sx = 0.5 if dy == 0 else 0.0; sy = 0.0 if dy == 0 else 0.25
        ax.plot([x1 + dx / L * (sx + sy), x2 - dx / L * (sx + sy)], [y1 + dy / L * (sx + sy), y2 - dy / L * (sx + sy)], color=INK, lw=1.3)
    for k, (x, y, lab) in nodes.items():
        txt = lab.replace("H3", "H$_3$").replace("H2", "H$_2$")
        ax.text(x, y, txt, ha="center", va="center", fontsize=fs, fontweight="bold")
    nC = len(nodes); nH = sum(0 if l == "C" else (1 if l == "CH" else int(l[2:])) for _, _, l in nodes.values())
    return nC, nH


def isomers_c(path):
    fig, A = plt.subplots(2, 3, figsize=(7.4, 3.6)); g = 1.75; A[0, 2].axis("off"); axs = [A[0, 0], A[0, 1], A[1, 0], A[1, 1], A[1, 2]]
    sets = [("n-butane", {"a": (0, 0, "CH3"), "b": (g, 0, "CH2"), "c": (2 * g, 0, "CH2"), "d": (3 * g, 0, "CH3")}, [("a", "b"), ("b", "c"), ("c", "d")]),
            ("isobutane", {"a": (0, 0, "CH3"), "b": (g, 0, "CH"), "c": (2 * g, 0, "CH3"), "d": (g, 1, "CH3")}, [("a", "b"), ("b", "c"), ("b", "d")]),
            ("n-pentane", {"a": (0, 0, "CH3"), "b": (g, 0, "CH2"), "c": (2 * g, 0, "CH2"), "d": (3 * g, 0, "CH2"), "e": (4 * g, 0, "CH3")}, [("a", "b"), ("b", "c"), ("c", "d"), ("d", "e")]),
            ("isopentane", {"a": (0, 0, "CH3"), "b": (g, 0, "CH"), "c": (2 * g, 0, "CH2"), "d": (3 * g, 0, "CH3"), "e": (g, 1, "CH3")}, [("a", "b"), ("b", "c"), ("c", "d"), ("b", "e")]),
            ("neopentane", {"a": (0, 0, "CH3"), "b": (g, 0, "C"), "c": (2 * g, 0, "CH3"), "d": (g, 1, "CH3"), "e": (g, -1, "CH3")}, [("a", "b"), ("b", "c"), ("b", "d"), ("b", "e")])]
    for ax, (t, nd, bd) in zip(axs, sets):
        nC, nH = condensed(ax, nd, bd, fs=8.5); assert nH == 2 * nC + 2
        xs = [v[0] for v in nd.values()]; panel(ax, (min(xs) - 0.6, max(xs) + 0.6), (-1.4, 1.4), f"{t}  C$_{nC}$H$_{{{nH}}}$")
    fig.tight_layout()
    return save(fig, path)


def isomers(path):
    fig, axs = plt.subplots(1, 5, figsize=(7.6, 2.3))
    def nbutane():
        return add_h(*chain(4))
    def isobutane():
        at, bd = chain(3); at["c3"] = (1.0, 1.0, "C"); bd.append(("c1", "c3", 1)); return add_h(at, bd)
    def npentane(): return add_h(*chain(5))
    def isopentane():
        at, bd = chain(4); at["c4"] = (1.0, 1.0, "C"); bd.append(("c1", "c4", 1)); return add_h(at, bd)
    def neopentane():
        at, bd = chain(3); at["c3"] = (1.0, 1.0, "C"); at["c4"] = (1.0, -1.0, "C"); bd += [("c1", "c3", 1), ("c1", "c4", 1)]; return add_h(at, bd)
    for ax, (t, f) in zip(axs, [("n-butane", nbutane), ("isobutane", isobutane), ("n-pentane", npentane), ("isopentane", isopentane), ("neopentane", neopentane)]):
        at, bd = f(); nC = sum(1 for v in at.values() if v[2] == "C"); nH = sum(1 for v in at.values() if v[2] == "H"); assert nH == 2 * nC + 2
        struct(ax, at, bd, fs=8.5, gap=0.06); xs = [v[0] for v in at.values()]; ys = [v[1] for v in at.values()]
        panel(ax, (min(xs) - 0.5, max(xs) + 0.5), (min(ys) - 0.5, max(ys) + 0.5), f"{t}\nC{nC}H{nH}")
    fig.tight_layout()
    return save(fig, path)


def ring_xy(n, r=1.0, rot=90):
    return [(r * math.cos(math.radians(rot + 360 * k / n)), r * math.sin(math.radians(rot + 360 * k / n))) for k in range(n)]


def rings(path):
    fig, axs = plt.subplots(1, 4, figsize=(7.4, 2.4))
    for ax, (t, n, dbl) in zip(axs, [("Cyclopentane C₅H₁₀", 5, []), ("Cyclohexane C₆H₁₂", 6, []), ("Cyclohexene C₆H₁₀", 6, [0]), ("Benzene C₆H₆", 6, [0, 2, 4])]):
        at, bd = {}, []
        for k, (x, y) in enumerate(ring_xy(n)): at[f"c{k}"] = (x, y, "C")
        for k in range(n): bd.append((f"c{k}", f"c{(k + 1) % n}", 2 if k in dbl else 1))
        deg = {f"c{k}": 0 for k in range(n)}
        for a, b, o in bd: deg[a] += o; deg[b] += o
        nh = 0
        for k, (x, y) in enumerate(ring_xy(n)):
            need = 4 - deg[f"c{k}"]; ang = math.atan2(y, x)
            for j in range(need):
                da = (j - (need - 1) / 2) * 0.55
                hk = f"h{nh}"; nh += 1; at[hk] = (1.75 * math.cos(ang + da), 1.75 * math.sin(ang + da), "H"); bd.append((f"c{k}", hk, 1))
        assert nh == {"Cyclopentane C₅H₁₀": 10, "Cyclohexane C₆H₁₂": 12, "Cyclohexene C₆H₁₀": 10, "Benzene C₆H₆": 6}[t]
        struct(ax, at, bd, fs=8.5, gap=0.07); panel(ax, (-2.1, 2.1), (-2.1, 2.1), t)
    fig.tight_layout()
    return save(fig, path)


def c3h4(path):
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.0))
    at, bd = add_h(*chain(3, triple=0)); struct(axs[0], at, bd, fs=10); panel(axs[0], (-1.0, 3.0), (-1.0, 1.0), "propyne CH≡C–CH₃")
    at, bd = chain(3); bd = [("c0", "c1", 2), ("c1", "c2", 2)]; at, bd = add_h(at, bd); struct(axs[1], at, bd, fs=10); panel(axs[1], (-1.2, 3.2), (-1.0, 1.0), "propadiene CH₂=C=CH₂")
    at = {"c0": (0, 0.8, "C"), "c1": (-0.6, -0.2, "C"), "c2": (0.6, -0.2, "C")}; bd = [("c1", "c2", 2), ("c0", "c1", 1), ("c0", "c2", 1)]
    at.update({"h0": (-0.6, 1.5, "H"), "h1": (0.6, 1.5, "H"), "h2": (-1.4, -0.6, "H"), "h3": (1.4, -0.6, "H")}); bd += [("c0", "h0", 1), ("c0", "h1", 1), ("c1", "h2", 1), ("c2", "h3", 1)]
    struct(axs[2], at, bd, fs=10); panel(axs[2], (-2.0, 2.0), (-1.0, 1.9), "cyclopropene")
    for ax in axs:
        pass
    fig.tight_layout()
    return save(fig, path)


def polymer(path):
    fig, ax = plt.subplots(figsize=(6.6, 1.8)); ax.set_xlim(0, 13); ax.set_ylim(-1.3, 1.3); ax.set_aspect("equal"); ax.axis("off")
    at, bd = add_h(*chain(2, double=0)); at = {k: (x + 1.2, y, s) for k, (x, y, s) in at.items()}
    struct(ax, at, bd, fs=11); ax.text(0.3, 0, "n", fontsize=13, va="center", style="italic")
    ax.annotate("", xy=(6.0, 0), xytext=(3.6, 0), arrowprops=dict(arrowstyle="-|>", lw=1.4)); ax.text(4.8, 0.2, "polymerisation", ha="center", fontsize=8.5)
    for x0 in (8.0, 9.0):
        ax.text(x0, 0, "C", ha="center", va="center", fontsize=11, fontweight="bold")
        for sgn in (1, -1): ax.text(x0, 0.85 * sgn, "H", ha="center", va="center", fontsize=11, fontweight="bold"); ax.plot([x0, x0], [0.22 * sgn, 0.63 * sgn], color=INK, lw=1.4)
    ax.plot([8.22, 8.78], [0, 0], color=INK, lw=1.4)
    ax.plot([7.25, 7.78], [0, 0], color=INK, lw=1.4); ax.plot([9.22, 9.75], [0, 0], color=INK, lw=1.4)
    ax.text(7.05, 0, "[", fontsize=34, va="center", ha="center"); ax.text(9.95, 0, "]", fontsize=34, va="center", ha="center")
    ax.text(10.25, -0.6, "n", fontsize=13, style="italic")
    ax.text(1.7, -1.25, "ethylene (monomer)", ha="center", fontsize=8.5); ax.text(8.5, -1.25, "polyethylene (polymer)", ha="center", fontsize=8.5)
    return save(fig, path)


def co2_test(path):
    fig, ax = plt.subplots(figsize=(5.6, 3.6)); ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.set_aspect("equal"); ax.axis("off")
    def tube(x, y, w, h, fill, fc):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=INK, lw=1.4))
        ax.add_patch(Rectangle((x + 0.05, y + 0.1), w - 0.1, fill, fc=fc, ec="none"))
    tube(1.5, 1.0, 1.6, 4.2, 1.3, "#F2F2F2")
    for i in range(14): ax.plot(1.7 + (i % 7) * 0.2, 1.2 + (i // 7) * 0.25, "o", ms=3, color="#BFBFBF")
    for i in range(10): ax.add_patch(Circle((1.8 + (i * 0.37) % 1.1, 1.8 + (i * 0.23) % 0.6), 0.06, fc="none", ec="#7F7F7F"))
    ax.add_patch(Rectangle((1.45, 5.0), 1.7, 0.45, fc="#7F6000", ec=INK))
    ax.plot([2.0, 2.0], [5.45, 6.4], color=INK, lw=1.2); ax.plot([2.0, 2.0], [2.6, 5.0], color=INK, lw=1.2)
    ax.add_patch(Polygon([[1.6, 6.9], [2.4, 6.9], [2.05, 6.4], [1.95, 6.4]], fc="white", ec=INK))
    ax.plot([2.7, 2.7, 6.9, 6.9], [5.45, 6.2, 6.2, 1.8], color=INK, lw=1.6)
    tube(6.2, 1.0, 1.4, 3.6, 2.4, "#F2F2F2")
    for i in range(8): ax.add_patch(Circle((6.9 + 0.12 * ((-1) ** i), 1.9 + 0.25 * i), 0.07, fc="none", ec="#7F7F7F"))
    lab = [((2.2, 6.7), (2.9, 6.75), "thistle funnel"), ((2.4, 1.4), (3.4, 0.6), "sodium carbonate"), ((2.3, 5.2), (3.6, 4.6), "cork"),
           ((5.2, 6.2), (4.4, 5.4), "gas delivery tube"), ((6.9, 2.5), (8.0, 2.2), "freshly prepared\nlime water (turns milky)"), ((1.6, 3.0), (0.0, 3.6), "big\ntest tube")]
    for p, q, s in lab: ax.annotate(s, xy=p, xytext=q, fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6, color="#7F7F7F"))
    ax.text(2.3, 2.2, "CO$_2$ effervescence", fontsize=7, color=RED); ax.text(0.0, 6.2, "acetic acid\npoured in", fontsize=7.5)
    return save(fig, path)


def ester(path):
    fig, ax = plt.subplots(figsize=(4.6, 3.6)); ax.set_xlim(0, 8); ax.set_ylim(0, 7); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1.5, 2.2), 4.0, 3.0, fc="#DDEBF7", ec=INK, lw=1.4)); ax.add_patch(Rectangle((1.5, 5.0), 4.0, 0.3, fc="white", ec="none"))
    ax.plot([1.5, 1.5, 5.5, 5.5], [5.3, 2.2, 2.2, 5.3], color=INK, lw=1.6)
    ax.add_patch(FancyBboxPatch((3.2, 2.6), 0.7, 3.8, boxstyle="round,pad=0,rounding_size=0.3", fc="white", ec=INK, lw=1.3))
    ax.add_patch(Rectangle((3.25, 2.7), 0.6, 1.2, fc="#FFF2CC", ec="none"))
    ax.plot([1.2, 5.8], [2.1, 2.1], color="#7F7F7F", lw=2.5); ax.plot([1.6, 1.2], [2.0, 0.6], color=INK, lw=1.5); ax.plot([5.4, 5.8], [2.0, 0.6], color=INK, lw=1.5)
    ax.add_patch(Polygon([[3.1, 0.6], [3.9, 0.6], [3.7, 1.3], [3.3, 1.3]], fc="#A6A6A6", ec=INK)); ax.add_patch(Polygon([[3.35, 1.35], [3.65, 1.35], [3.5, 1.95]], fc="#F4B183", ec=RED))
    lab = [((3.5, 3.3), (5.9, 4.4), "mixture of ethanoic acid,\nethanol and conc. H$_2$SO$_4$"), ((2.2, 3.0), (0.0, 4.6), "hot water\n(water bath)"),
           ((3.55, 6.2), (5.9, 6.3), "test tube"), ((5.5, 4.0), (6.3, 3.1), "beaker"), ((5.0, 2.1), (6.0, 1.7), "wire gauze"), ((5.6, 1.1), (6.3, 0.6), "tripod"), ((3.5, 1.0), (1.0, 0.2), "burner")]
    for p, q, s in lab: ax.annotate(s, xy=p, xytext=q, fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6, color="#7F7F7F"))
    return save(fig, path)


def flame(path):
    fig, axs = plt.subplots(1, 2, figsize=(5.4, 2.6))
    for ax, (t, outer, inner) in zip(axs, (("air hole open: blue flame\n(complete combustion)", "#9DC3E6", "#2F75B5"), ("air hole closed: yellow sooty flame\n(incomplete combustion)", "#FFD966", "#ED7D31"))):
        ax.set_xlim(-2, 2); ax.set_ylim(-0.5, 4.2); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((-0.25, -0.5), 0.5, 1.7, fc="#A6A6A6", ec=INK))
        ax.add_patch(Ellipse((0, 2.3), 1.0 if "blue" in t else 1.4, 2.4 if "blue" in t else 3.0, fc=outer, ec="none"))
        ax.add_patch(Ellipse((0, 1.8), 0.45, 1.2, fc=inner, ec="none"))
        if "yellow" in t:
            for i in range(9): ax.plot(-0.4 + 0.1 * i, 3.9 + 0.12 * (i % 3), "o", ms=3, color="#262626")
        ax.set_title(t, fontsize=8)
    fig.tight_layout()
    return save(fig, path)


ALL = dict(simple=simple, molecules=molecules, two_carbon=two_carbon, isomers=isomers_c, rings=rings, c3h4=c3h4, polymer=polymer,
           co2_test=co2_test, ester=ester, flame=flame)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
