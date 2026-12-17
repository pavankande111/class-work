"""Diagrams for Notes – Chemistry XI, Ch 15 Hydrocarbons."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Polygon
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def classify(path):
    fig, ax = plt.subplots(figsize=(10, 3.9)); ax.axis("off"); ax.set_xlim(0, 11.0); ax.set_ylim(0, 4)
    def b(x, y, w, s, fc): ax.add_patch(plt.Rectangle((x - w / 2, y - 0.25), w, 0.5, fc=fc, ec=INK, lw=1.2)); ax.text(x, y, s, ha="center", va="center", fontsize=8)
    def l(x1, y1, x2, y2): ax.plot([x1, x2], [y1 - 0.25, y2 + 0.25], color=INK, lw=1)
    b(5.3, 3.7, 2.4, "Hydrocarbons (C and H only)", "#DDEBF7")
    b(2.6, 2.75, 3.0, "Open chain (aliphatic)", "#E2EFDA"); b(8.0, 2.75, 2.6, "Cyclic", "#E2EFDA"); l(5.3, 3.7, 2.6, 2.75); l(5.3, 3.7, 8.0, 2.75)
    b(1.2, 1.75, 2.2, "Saturated\n(alkanes, CₙH₂ₙ₊₂)", "#FFF2CC"); b(4.0, 1.75, 2.8, "Unsaturated\n(alkenes CₙH₂ₙ, alkynes CₙH₂ₙ₋₂)", "#FFF2CC"); l(2.6, 2.75, 1.2, 1.75); l(2.6, 2.75, 4.0, 1.75)
    b(6.7, 1.75, 2.0, "Saturated\n(alicyclic)", "#FFF2CC"); b(9.2, 1.75, 2.0, "Unsaturated", "#FFF2CC"); l(8.0, 2.75, 6.7, 1.75); l(8.0, 2.75, 9.2, 1.75)
    b(8.4, 0.75, 1.5, "Aromatic\n(arenes)", "#FCE4EC"); b(10.0, 0.75, 1.5, "Non-aromatic", "#FCE4EC"); l(9.2, 1.75, 8.4, 0.75); l(9.2, 1.75, 10.0, 0.75)
    ax.text(1.2, 0.8, "straight / branched\nchain", ha="center", fontsize=7, color=GREY); ax.text(4.0, 0.8, "straight / branched\nchain", ha="center", fontsize=7, color=GREY)
    return save(fig, path)


def _newman(a, stag, title):
    a.set_aspect("equal"); a.axis("off"); a.set_xlim(-1.9, 1.9); a.set_ylim(-1.9, 1.9)
    a.add_patch(Circle((0, 0), 0.8, fc="none", ec=INK, lw=2))
    front = (90, 210, 330); rear = (30, 150, 270) if stag else (90, 210, 330)
    for ang in front:
        c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang)); a.plot([0, 0.95 * c], [0, 0.95 * s], color=RED, lw=2.2); a.text(1.2 * c, 1.2 * s, "H", ha="center", va="center", fontsize=10, color=RED)
    for ang in rear:
        c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang)); off = 0 if stag else 0.22
        # eclipsed: rear bonds drawn slightly offset so they stay visible behind the front ones
        x0, y0 = 0.8 * c, 0.8 * s; x1, y1 = 1.55 * c, 1.55 * s
        if not stag: x0 += -s * off; y0 += c * off; x1 += -s * off; y1 += c * off
        a.plot([x0, x1], [y0, y1], color=BLUE, lw=2.2); a.text(x1 + 0.32 * c, y1 + 0.32 * s, "H", ha="center", va="center", fontsize=10, color=BLUE)
    a.set_title(title, fontsize=10)


def conformations(path):
    fig = plt.figure(figsize=(11, 3.4)); axs = [fig.add_axes([0.0, 0.0, 0.22, 0.88]), fig.add_axes([0.24, 0.0, 0.22, 0.88]), fig.add_axes([0.52, 0.12, 0.46, 0.76])]
    _newman(axs[0], True, "Staggered (Newman)"); _newman(axs[1], False, "Eclipsed (Newman)")
    a = axs[2]; t = np.linspace(0, 2 * np.pi, 300); y = (1 + np.cos(3 * t)) / 2
    a.plot(np.degrees(t), y, color=INK, lw=2); a.set_xlim(0, 360); a.set_ylim(-0.25, 1.35)
    a.set_xticks([0, 60, 120, 180, 240, 300, 360]); a.set_yticks([0, 1]); a.set_yticklabels(["low", "high"])
    a.set_xlabel("angle of rotation about C–C bond (degrees)", fontsize=9); a.set_ylabel("potential energy (qualitative)", fontsize=9)
    for x in (0, 120, 240, 360): a.text(x, 1.12, "eclipsed", ha="center", fontsize=7.5, color=BLUE)
    for x in (60, 180, 300): a.text(x, -0.13, "staggered", ha="center", fontsize=7.5, color=RED)
    a.set_title("Energy changes during rotation of ethane", fontsize=10); a.spines[["top", "right"]].set_visible(False)
    return save(fig, path)


def surface(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.3), gridspec_kw={"width_ratios": [1, 1.25]})
    a = axs[0]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 3)
    a.add_patch(plt.Rectangle((0.2, 1.9), 2.8, 0.5, fc="#E2EFDA", ec=INK)); a.text(1.6, 2.15, "n-pentane: long chain", ha="center", va="center", fontsize=8)
    a.text(1.6, 1.6, "large surface area\nstronger van der Waals forces", ha="center", va="top", fontsize=8, color=GREEN)
    a.add_patch(Circle((4.7, 2.15), 0.42, fc="#FCE4EC", ec=INK)); a.text(4.7, 2.15, "neo-\npentane", ha="center", va="center", fontsize=7.5)
    a.text(4.7, 1.55, "compact sphere,\nsmall surface area\nweaker forces", ha="center", va="top", fontsize=8, color=RED); a.set_title("Shape and surface area (textbook fig. 15.4)", fontsize=9)
    a = axs[1]; names = ["n-Pentane", "2-Methylbutane", "2,2-Dimethylpropane"]; bp = [309.1, 300.9, 282.5]
    bars = a.bar(names, bp, color=["#2F75B5", "#9DC3E6", "#DEEBF7"], ec=INK)
    for r, v in zip(bars, bp): a.text(r.get_x() + r.get_width() / 2, v + 1.5, f"{v} K", ha="center", fontsize=8)
    a.set_ylim(250, 320); a.set_ylabel("boiling point (K)", fontsize=9); a.tick_params(labelsize=7.5); a.set_title("C₅H₁₂ isomers: more branching, lower b.p.", fontsize=9); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def chain(path):
    fig, ax = plt.subplots(figsize=(10, 3.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.6)
    box(ax, 0.2, 2.5, 9.6, 0.85, "INITIATION    Cl–Cl  —UV light, homolysis→  Cl•  +  Cl•", "#FFF2CC", 10.5)
    box(ax, 0.2, 1.25, 9.6, 1.0, "PROPAGATION    (1)  CH₃–H + Cl•  →  CH₃• + H–Cl          (2)  CH₃• + Cl–Cl  →  CH₃–Cl + Cl•", "#E2EFDA", 10.5)
    box(ax, 0.2, 0.1, 9.6, 0.85, "TERMINATION    Cl• + Cl• → Cl₂      CH₃• + Cl• → CH₃Cl      CH₃• + CH₃• → CH₃–CH₃", "#FCE4EC", 10.5)
    arr(ax, (5, 2.5), (5, 2.27), lw=1.5); arr(ax, (5, 1.25), (5, 0.97), lw=1.5)
    ax.annotate("", xy=(9.9, 1.75), xytext=(9.9, 1.75)); ax.text(5, 3.5, "Free-radical chain mechanism of halogenation", ha="center", fontsize=10.5, weight="bold")
    return save(fig, path)


def markov(path):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.4))
    a = axs[0]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 3.4)
    a.text(0.1, 3.1, "CH₃–CH=CH₂ + H–Br", fontsize=10, weight="bold"); a.text(0.1, 2.75, "(propene)", fontsize=8, color=GREY)
    arr(a, (1.2, 2.55), (0.5, 1.75), lw=1.4); arr(a, (2.2, 2.55), (3.9, 1.75), lw=1.4, c=RED)
    a.text(0.0, 1.5, "No peroxide: Markovnikov\nH adds to C having more H;\nBr to C having fewer H", fontsize=8, va="top", color=BLUE)
    a.text(0.0, 0.5, "CH₃–CHBr–CH₃\n2-bromopropane (major)", fontsize=9, weight="bold", color=BLUE)
    a.text(3.0, 1.5, "Peroxide: anti-Markovnikov\n(Kharasch–Mayo effect)", fontsize=8, va="top", color=RED)
    a.text(3.0, 0.5, "CH₃–CH₂–CH₂Br\n1-bromopropane", fontsize=9, weight="bold", color=RED)
    a.set_title("Orientation of HBr addition", fontsize=9.5)
    a = axs[1]; x = np.linspace(0, 10, 400)
    def hill(c, h): return h * np.exp(-((x - c) ** 2) / 1.2)
    a.plot(x, 4.2 - 2.2 * (x > 6) * 0 + hill(3, 2.3) * 1.0 - 0.6 * (x > 5.5) + hill(7.5, 0.8) * 0, alpha=0)
    xs = np.linspace(0, 10, 500)
    def prof(h1, h2):
        y = 2 * np.ones_like(xs) * 0.0
        y += 3.0 * (1 / (1 + np.exp(-3 * (xs - 6.5)))) * -1
        return y
    # simple two-path energy diagram: reactants -> TS -> carbocation intermediate
    xr = np.linspace(0, 4, 100); a.plot(xr, 0.2 + 2.4 * np.sin(np.pi * xr / 4) ** 2 * (xr / 4) ** 0.5 + 1.1 * (xr / 4), color=BLUE, lw=2)
    a.plot(xr, 0.2 + 3.1 * np.sin(np.pi * xr / 4) ** 2 * (xr / 4) ** 0.5 + 1.9 * (xr / 4), color=RED, lw=2)
    a.text(4.1, 1.35, "2° carbocation CH₃–C⁺H–CH₃\n(more stable, forms faster)", fontsize=7.5, color=BLUE, va="center")
    a.text(4.1, 2.35, "1° carbocation CH₃CH₂C⁺H₂\n(less stable)", fontsize=7.5, color=RED, va="center")
    a.set_xlim(0, 7.6); a.set_ylim(0, 4.6); a.set_xlabel("reaction coordinate", fontsize=9); a.set_ylabel("energy (qualitative)", fontsize=9); a.set_xticks([]); a.set_yticks([])
    a.set_title("Why 2-bromopropane is major", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def alkene_map(path):
    fig, ax = plt.subplots(figsize=(10.5, 5.0)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 5.3)
    box(ax, 4.0, 2.1, 2.5, 0.8, "Alkene  C=C", "#DDEBF7", 12)
    items = [(0.1, 4.0, "H₂, Pt/Pd or Ni\n→ alkane"), (3.7, 4.2, "X₂ in CCl₄\n→ vicinal dihalide"), (7.3, 4.0, "HX\n→ alkyl halide"),
             (0.1, 2.15, "conc. H₂SO₄, then H₂O\n→ alcohol (Markovnikov)"), (7.3, 2.15, "O₃, then Zn/H₂O\n→ aldehydes / ketones"),
             (0.1, 0.35, "B₂H₆/THF; H₂O₂, NaOH\n→ 1° alcohol (anti-Markovnikov)"), (3.7, 0.2, "cold dil. alk. KMnO₄\n→ glycol (diol)"), (7.3, 0.35, "acidic KMnO₄ / K₂Cr₂O₇\n→ ketones / acids"), ]
    for x, y, s in items:
        box(ax, x, y, 3.1, 0.85, s, "#FFF2CC", 8.2, bold=False)
        sx = x + (1.55 if abs(x - 3.7) < 0.1 else (3.1 if x < 3 else 0)); sy = y + (0 if y > 2.5 else (0.85 if y < 1 else 0.42))
        tx = 5.25 + (0 if abs(x - 3.7) < 0.1 else (-1.25 if x < 3 else 1.25)); ty = 2.5 + (0.4 if y > 2.5 else (-0.4 if y < 1 else 0))
        if abs(x - 3.7) < 0.1: sx = x + 1.55; sy = y + (0 if y > 2.5 else 0.85); tx = 5.25; ty = 2.9 if y > 2.5 else 2.1
        arr(ax, (sx, sy), (tx, ty), c=GREY, lw=1.3)
    ax.text(5.25, 1.55, "+ polymerisation → polymers", ha="center", fontsize=8.5, color=GREEN, style="italic")
    return save(fig, path)


def benzene_orbitals(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.3))
    a = axs[0]; a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.3, 2.3); a.set_ylim(-2.3, 2.3)
    pts = [(1.0 * np.cos(np.radians(90 + 60 * k)), 1.0 * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
    a.add_patch(Polygon(pts, fc="none", ec=INK, lw=2))
    for (x, y) in pts: a.plot([x, 1.65 * x], [y, 1.65 * y], color=INK, lw=1.5); a.text(1.95 * x, 1.95 * y, "H", ha="center", va="center", fontsize=10)
    a.text(0, 0, "120°", ha="center", fontsize=9, color=RED); a.set_title("σ framework: planar, sp² carbons\nall angles 120°", fontsize=9)
    a = axs[1]; a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.3, 2.3); a.set_ylim(-2.3, 2.3)
    for (x, y) in pts:
        a.add_patch(plt.matplotlib.patches.Ellipse((x, y), 0.42, 1.5, fc="#BDD7EE", ec=BLUE, alpha=0.75))
    a.add_patch(Polygon(pts, fc="none", ec=INK, lw=1.2)); a.set_title("p orbitals on each C\n(perpendicular to ring plane)", fontsize=9)
    a = axs[2]; a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.3, 2.3); a.set_ylim(-2.3, 2.3)
    a.add_patch(Polygon(pts, fc="none", ec=INK, lw=1.5))
    a.add_patch(Circle((0, 0), 1.45, fc="#DEEBF7", ec=BLUE, alpha=0.6, lw=0)); a.add_patch(Circle((0, 0), 0.62, fc="white", ec=BLUE, lw=1.5, ls="--"))
    a.text(0, 0, "6 π e⁻\ndelocalised", ha="center", va="center", fontsize=8); a.set_title("π cloud above and below ring\nC–C 139 pm everywhere", fontsize=9)
    fig.tight_layout(); return save(fig, path)


def huckel(path):
    fig, axs = plt.subplots(1, 4, figsize=(11, 3.2))
    def hexa(a, cx=0.0, cy=0.0, r=0.8, circle=False, sp3=None, N=None):
        p = [(cx + r * np.cos(np.radians(90 + 60 * k)), cy + r * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
        a.add_patch(Polygon(p, fc="none", ec=INK, lw=2))
        if circle: a.add_patch(Circle((cx, cy), 0.45, fc="none", ec=INK, lw=1.4))
        return p
    for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.2, 2.2); a.set_ylim(-1.7, 1.7)
    a = axs[0]; hexa(a, circle=True); a.set_title("Benzene\n6 π e⁻: 4n+2, n = 1\nAROMATIC", fontsize=9, color=GREEN)
    a = axs[1]; hexa(a, -0.7, 0, 0.8); hexa(a, 0.7, 0, 0.8); a.set_xlim(-2.4, 2.4); a.set_title("Naphthalene\n10 π e⁻: 4n+2, n = 2\nAROMATIC", fontsize=9, color=GREEN)
    a = axs[2]; p = hexa(a, circle=True); a.text(p[0][0], p[0][1], "N", ha="center", va="center", fontsize=11, weight="bold", bbox=dict(fc="white", ec="none", pad=0.5)); a.text(p[0][0], p[0][1] + 0.38, "lone pair\n(in plane)", ha="center", fontsize=6.5, color=RED)
    a.set_title("Pyridine\n6 π e⁻: 4n+2, n = 1\nAROMATIC", fontsize=9, color=GREEN)
    a = axs[3]; p = hexa(a); a.text(p[0][0], p[0][1], "CH₂", ha="center", va="center", fontsize=8.5, bbox=dict(fc="white", ec="none", pad=0.5)); a.text(p[0][0], p[0][1] + 0.45, "sp³: no p orbital", ha="center", fontsize=7, color=RED)
    a.set_title("Cycloheptatriene\nring is broken by sp³ C\nNON-AROMATIC", fontsize=9, color=RED)
    fig.tight_layout(); return save(fig, path)


def eas(path):
    fig, ax = plt.subplots(figsize=(10.5, 5.0)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 5)
    box(ax, 4.2, 2.1, 2.1, 0.8, "Benzene  C₆H₆", "#DDEBF7", 11.5)
    items = [(0.1, 3.95, "Halogenation\nX₂ + FeX₃ (Fe) → C₆H₅X\nelectrophile X⁺"), (3.6, 4.0, "Nitration\nconc. HNO₃ + conc. H₂SO₄, 313–333 K\n→ nitrobenzene; NO₂⁺"), (7.1, 3.95, "Sulphonation\nfuming H₂SO₄, 373 K\n→ benzenesulphonic acid; SO₃"),
             (0.1, 0.2, "Friedel–Crafts alkylation\nR–Cl + anhyd. AlCl₃\n→ alkylbenzene; R⁺"), (3.6, 0.2, "Friedel–Crafts acylation\nRCOCl or (RCO)₂O + AlCl₃\n→ acylbenzene; RC⁺=O"), (7.1, 0.2, "Addition (special conditions)\n3H₂/Ni 453–473 K → cyclohexane\n3Cl₂/UV → BHC;  3O₃ → triozonide")]
    for x, y, s in items:
        box(ax, x, y, 3.3, 1.0, s, "#FFF2CC" if y > 2 else ("#E2EFDA" if x < 7 else "#FCE4EC"), 7.8, bold=False)
        up = y > 2; sx = x + 1.65; sy = y if up else y + 1.0
        arr(ax, (sx, sy), (5.25 + (sx - 5.25) * 0.35, 2.9 if up else 2.1), c=GREY, lw=1.3)
    return save(fig, path)


def directing(path):
    fig, axs = plt.subplots(1, 2, figsize=(10.5, 3.6))
    def ring(a, sub, o, m, p, col, title):
        a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.4, 2.4); a.set_ylim(-2.0, 2.0)
        pts = [(0.9 * np.cos(np.radians(90 + 60 * k)), 0.9 * np.sin(np.radians(90 + 60 * k))) for k in range(6)]
        a.add_patch(Polygon(pts, fc="none", ec=INK, lw=2)); a.add_patch(Circle((0, 0), 0.5, fc="none", ec=INK, lw=1.2))
        a.plot([0, 0], [0.9, 1.45], color=INK, lw=2); a.text(0, 1.7, sub, ha="center", va="center", fontsize=11, weight="bold")
        # positions: 2,6 ortho (upper right, upper left), 3,5 meta, 4 para
        a.text(pts[1][0] + 0.2, pts[1][1] + 0.3, o, ha="left", va="center", fontsize=10, color=col, weight="bold"); a.text(pts[5][0] - 0.2, pts[5][1] + 0.3, o, ha="right", va="center", fontsize=10, color=col, weight="bold")
        a.text(pts[2][0] + 0.25, pts[2][1] - 0.05, m, ha="left", va="center", fontsize=10, color=col, weight="bold"); a.text(pts[4][0] - 0.25, pts[4][1] - 0.05, m, ha="right", va="center", fontsize=10, color=col, weight="bold")
        a.text(0, -1.3, p, ha="center", va="center", fontsize=10, color=col, weight="bold"); a.set_title(title, fontsize=9.5)
    ring(axs[0], "–OH", "δ⁻", "", "δ⁻", GREEN, "Phenol: +R (lone pair) → o/p rich\nactivating, o/p-directing")
    ring(axs[1], "–NO₂", "δ⁺", "", "δ⁺", RED, "Nitrobenzene: –R, –I → o/p poor\ndeactivating, m-directing")
    fig.tight_layout(); return save(fig, path)


ALL = dict(classify=classify, conformations=conformations, surface=surface, chain=chain, markov=markov, alkene_map=alkene_map, benzene_orbitals=benzene_orbitals, huckel=huckel, eas=eas, directing=directing)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
