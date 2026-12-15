"""Diagrams for Notes – Std 10 Science 1, Ch 8 Metallurgy."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, mt, INK
from matplotlib.patches import Rectangle, Polygon, Circle, Ellipse, FancyBboxPatch
import numpy as np

rng = np.random.default_rng(7)


def reactivity(path):
    metals = [("K", "Potassium"), ("Na", "Sodium"), ("Li", "Lithium"), ("Ca", "Calcium"), ("Mg", "Magnesium"), ("Al", "Aluminium"),
              ("Zn", "Zinc"), ("Fe", "Iron"), ("Sn", "Tin"), ("Pb", "Lead"), ("H", "[Hydrogen]"), ("Cu", "Copper"), ("Hg", "Mercury"),
              ("Ag", "Silver"), ("Au", "Gold")]
    n = len(metals); fig, ax = plt.subplots(figsize=(7.2, 5.0)); ax.set_xlim(0, 16); ax.set_ylim(-0.6, n + 0.6); ax.axis("off")
    for i, (s, name) in enumerate(metals):
        y = n - 1 - i
        c = "#EEEEEE" if s == "H" else plt.cm.RdYlGn_r(0.95 - 0.85 * i / (n - 1))
        ax.add_patch(Rectangle((2.2, y), 4.2, 0.9, fc=c, ec="#555", lw=0.9))
        ax.text(2.5, y + 0.45, s, fontsize=11.5, fontweight="bold", va="center")
        ax.text(3.6, y + 0.45, name, fontsize=11, va="center", style="italic" if s == "H" else "normal")
    arr(ax, (1.2, 0.2), (1.2, n - 0.2), lw=2.2, ms=18)
    ax.text(0.75, n / 2, "Reactivity increases", rotation=90, va="center", ha="center", fontsize=11, fontweight="bold")
    groups = [(0, 5, "Highly reactive", "Extraction: electrolysis of\nmolten chloride / oxide", "#C00000"),
              (6, 9, "Moderately reactive", "Roasting / calcination,\nthen reduction (C, Al)", "#E36C0A"),
              (11, 14, "Less reactive", "Found free or obtained\nby heating ore in air", "#2E7D32")]
    for a, b, t, how, c in groups:
        y1, y0 = n - 1 - a + 0.9, n - 1 - b
        ax.plot([6.6, 6.9, 6.9, 6.6], [y1 - 0.05, y1 - 0.05, y0 + 0.05, y0 + 0.05], color=c, lw=1.8)
        ym = (y0 + y1) / 2
        ax.text(7.2, ym + 0.45, t, fontsize=11.5, fontweight="bold", color=c, va="center")
        ax.text(7.2, ym - 0.55, how, fontsize=10, va="center")
    ax.text(7.2, n - 1 - 10 + 0.45, "← metals above H displace H$_2$ from dilute acids", fontsize=9.5, va="center", style="italic")
    return save(fig, path)


def flow(path):
    fig, ax = plt.subplots(figsize=(7.4, 2.5)); ax.set_xlim(0, 16.4); ax.set_ylim(-1.6, 3.0); ax.axis("off")
    st = [("ORE\n(mined)", "#DCE6F5", "ore + gangue"), ("1. Concentration", "#FFF2CC", "remove gangue"),
          ("2. Extraction", "#FCE4D6", "reduce compound\nto metal"), ("3. Refining", "#E2F0D9", "impure → pure\nmetal")]
    for i, (s, c, sub) in enumerate(st):
        x = i * 4.2; box(ax, x, 0.8, 3.4, 1.6, s, c, fs=12)
        ax.text(x + 1.7, 0.55, sub, ha="center", va="top", fontsize=9.8, style="italic")
        if i < 3: arr(ax, (x + 3.45, 1.6), (x + 4.15, 1.6), lw=1.8)
    return save(fig, path)


def wilfley(path):
    fig, ax = plt.subplots(figsize=(6.6, 3.4)); ax.set_xlim(-0.5, 13); ax.set_ylim(-1.2, 6.4); ax.set_aspect("equal"); ax.axis("off")
    A, B, C, D = np.array([1.0, 4.6]), np.array([10.0, 4.6]), np.array([11.5, 0.6]), np.array([2.5, 0.6])   # tilted table (top view)
    ax.add_patch(Polygon([A, B, C, D], fc="#E9D8B4", ec="#6B5B45", lw=1.5))
    for t in np.linspace(0.12, 0.92, 9):                               # riffles parallel to the long side
        p = A + (D - A) * t; q = A + (D - A) * t + (B - A) * (0.95 - 0.45 * t)
        ax.plot([p[0], q[0]], [p[1], q[1]], color="#6B4F2A", lw=1.6)
    for k in range(40):                                                 # heavy ore particles held behind riffles
        t = rng.uniform(0.15, 0.9); u = rng.uniform(0.05, 0.9 - 0.45 * t)
        pt = A + (D - A) * t + (B - A) * u; ax.add_patch(Circle(pt, 0.08, fc="#333", ec="none"))
    for k in range(25):                                                 # light gangue washing down
        pt = np.array([rng.uniform(3.5, 8.6), rng.uniform(-0.8, 0.4)]); ax.add_patch(Circle(pt, 0.07, fc="#C9A66B", ec="none"))
    arr(ax, (0.3, 6.1), (1.5, 4.8), lw=1.8); ax.text(0.0, 6.2, "powdered ore", fontsize=10.5, va="bottom")
    for x in (3.5, 5.5, 7.5): arr(ax, (x, 5.9), (x + 0.3, 4.75), c="#2F75B5", lw=1.5)
    ax.text(5.6, 6.0, "stream of water", fontsize=10.5, color="#2F75B5", va="bottom")
    arr(ax, (8.0, 1.0), (9.5, -0.3), c="#8B6B3A", lw=1.6); ax.text(9.7, -0.6, "lighter gangue\nwashed away", fontsize=10, va="center")
    arr(ax, (10.7, 3.0), (12.2, 3.8), lw=1.6); ax.text(11.2, 4.3, "concentrated\nore (heavy)", fontsize=10, va="bottom", ha="center")
    ax.annotate("", xy=(0.2, 2.2), xytext=(1.4, 2.2), arrowprops=dict(arrowstyle="<|-|>", lw=1.5)); ax.text(0.8, 1.6, "vibration", fontsize=9.5, ha="center")
    ax.text(5.6, 2.6, "riffles", fontsize=10, style="italic", ha="center", bbox=dict(fc="white", ec="none", pad=0.5))
    return save(fig, path)


def hydraulic(path):
    fig, ax = plt.subplots(figsize=(5.6, 4.2)); ax.set_xlim(-0.5, 11); ax.set_ylim(-1.5, 8.6); ax.set_aspect("equal"); ax.axis("off")
    tank = [[1.5, 6.5], [8.5, 6.5], [8.5, 4.0], [5.6, 0.6], [4.4, 0.6], [1.5, 4.0]]
    ax.add_patch(Polygon(tank, fc="#DDEBF7", ec="#333", lw=1.8))
    ax.add_patch(Polygon([[3.8, 8.3], [6.2, 8.3], [5.3, 6.9], [4.7, 6.9]], fc="#F2F2F2", ec="#333", lw=1.4))   # feed funnel
    ax.add_patch(Rectangle((4.7, 5.4), 0.6, 1.5, fc="#F2F2F2", ec="#333", lw=1.2))
    ax.text(5.0, 8.45, "powdered ore", ha="center", fontsize=10.5, va="bottom")
    ax.add_patch(Rectangle((8.5, 5.6), 1.8, 0.6, fc="#DDEBF7", ec="#333", lw=1.3)); arr(ax, (9.2, 5.9), (10.8, 5.9), c="#8B6B3A")
    ax.text(9.6, 6.45, "outlet: water\n+ light gangue", fontsize=9.8, ha="center", va="bottom")
    ax.add_patch(Rectangle((-0.4, 2.0), 3.45, 0.55, fc="#DDEBF7", ec="#333", lw=1.3))
    arr(ax, (-0.3, 2.27), (2.6, 2.27), c="#2F75B5", lw=1.8); ax.text(0.3, 1.55, "water jet\n(inlet)", fontsize=9.8, ha="center", va="top", color="#2F75B5")
    for x in (3.6, 5.0, 6.4): arr(ax, (x, 2.5), (x, 4.2), c="#2F75B5", lw=1.2, ms=10)
    for k in range(30): ax.add_patch(Circle((rng.uniform(2.5, 7.5), rng.uniform(4.4, 6.3)), 0.07, fc="#C9A66B", ec="none"))
    for k in range(26): ax.add_patch(Circle((rng.uniform(4.55, 5.45), rng.uniform(0.75, 1.9)), 0.08, fc="#333", ec="none"))
    ax.add_patch(Rectangle((4.4, -0.4), 1.2, 1.0, fc="#F2F2F2", ec="#333", lw=1.3)); arr(ax, (5.0, -0.4), (5.0, -1.3), lw=1.6)
    ax.text(5.8, -0.9, "concentrated (heavy) ore", fontsize=10, va="center")
    ax.plot([6.6, 8.4], [3.4, 3.4], color="#333", lw=0.8); ax.text(8.5, 3.4, "ore\nsuspension", fontsize=9.5, style="italic", va="center")
    return save(fig, path)


def magnetic(path):
    fig, ax = plt.subplots(figsize=(6.8, 3.6)); ax.set_xlim(-0.5, 14); ax.set_ylim(-3.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
    r = 1.0; L, R = (2.0, 2.0), (10.0, 2.0)
    ax.plot([L[0], R[0]], [L[1] + r + 0.1, R[1] + r + 0.1], color="#8B5A2B", lw=3); ax.plot([L[0], R[0]], [L[1] - r - 0.1, R[1] - r - 0.1], color="#8B5A2B", lw=3)
    ax.add_patch(Circle(L, r, fc="#D9D9D9", ec="#333", lw=1.5)); ax.add_patch(Circle(R, r, fc="#9DC3E6", ec="#1F4E79", lw=1.8))
    ax.text(L[0], L[1], "N", ha="center", va="center", fontsize=9); ax.text(R[0], R[1], "M", ha="center", va="center", fontsize=10, fontweight="bold")
    ax.text(L[0], L[1] - 1.6, "non-magnetic\nroller", ha="center", va="top", fontsize=9.5)
    ax.text(R[0] + 1.3, R[1] + 1.2, "magnetic roller\n(electromagnet)", fontsize=9.5, va="bottom")
    ax.text(6.0, 3.55, "conveyor belt (leather / brass)", ha="center", fontsize=9.5, va="bottom")
    ax.add_patch(Polygon([[1.4, 5.0], [3.2, 5.0], [2.5, 3.9], [2.1, 3.9]], fc="#F2F2F2", ec="#333", lw=1.2)); ax.text(3.4, 4.6, "powdered ore", fontsize=10)
    for k in range(18):
        x = rng.uniform(3.0, 9.6); ax.add_patch(Circle((x, 3.25), 0.11, fc="#333" if k % 2 else "#C9A66B", ec="none"))
    t = np.linspace(0, 1, 30); xs = R[0] + 0.3 + 3.2 * t; ys = R[1] + r + 0.25 - 4.6 * t ** 2           # non-magnetic thrown farther
    for d in (0, 0.25): ax.plot(xs + d, ys, ls=":", color="#8B6B3A", lw=1.4)
    for a in np.linspace(-20, -150, 6):                                    # magnetic sticks and drops near roller
        p = (R[0] + (r + 0.22) * math.cos(math.radians(a)), R[1] + (r + 0.22) * math.sin(math.radians(a))); ax.add_patch(Circle(p, 0.11, fc="#333", ec="none"))
    ax.plot([R[0] - 0.3, R[0] - 0.4], [R[1] - 1.4, -1.9], ls=":", color="#333", lw=1.4)
    for x0, lab in ((8.7, "magnetic\nparticles"), (12.0, "non-magnetic\nparticles")):
        ax.add_patch(Polygon([[x0, -2.0], [x0 + 1.9, -2.0], [x0 + 1.7, -3.2], [x0 + 0.2, -3.2]], fc="#F2F2F2", ec="#333", lw=1.3))
        ax.text(x0 + 0.95, -3.35, lab, ha="center", va="top", fontsize=9.5)
    return save(fig, path)


def froth(path):
    fig, ax = plt.subplots(figsize=(6.0, 4.2)); ax.set_xlim(-1.5, 12); ax.set_ylim(-1.0, 9.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0.5, 0), 8.0, 6.2, fc="#DDEBF7", ec="#333", lw=1.8))
    ax.add_patch(Rectangle((0.5, 5.2), 8.0, 1.0, fc="#FFF2CC", ec="none"))
    for k in range(70):
        ax.add_patch(Circle((rng.uniform(0.7, 8.3), rng.uniform(5.3, 6.6)), rng.uniform(0.12, 0.25), fc="white", ec="#999", lw=0.6))
    for k in range(30): ax.add_patch(Circle((rng.uniform(0.8, 8.2), rng.uniform(5.4, 6.3)), 0.08, fc="#333", ec="none"))
    for k in range(40): ax.add_patch(Circle((rng.uniform(0.7, 8.3), rng.uniform(0.1, 0.6)), 0.09, fc="#C9A66B", ec="none"))
    for k in range(20): ax.add_patch(Circle((rng.uniform(1.0, 8.0), rng.uniform(1.2, 4.9)), 0.1, fc="white", ec="#7F9FC4", lw=0.7))
    ax.add_patch(Rectangle((4.35, 1.2), 0.3, 7.6, fc="#A6A6A6", ec="#333", lw=1))              # agitator shaft
    for dx in (-1, 1): ax.add_patch(Rectangle((4.5 + (0 if dx > 0 else -1.3), 1.25), 1.3, 0.35, fc="#7F7F7F", ec="#333", lw=1))
    ax.plot([2.0, 2.0, 2.7], [8.8, 1.3, 1.3], color="#333", lw=2.2)                          # air pipe
    arr(ax, (1.2, 8.6), (1.9, 7.4), lw=1.5); ax.text(-1.3, 8.7, "air supply", fontsize=10, va="bottom")
    ax.text(4.5, 9.0, "agitator", ha="center", fontsize=10, va="bottom")
    ax.plot([8.5, 9.6, 9.6], [6.2, 6.2, 4.6], color="#333", lw=1.6)
    arr(ax, (8.6, 5.9), (10.4, 5.0), lw=1.6); ax.text(10.5, 4.6, "froth with\nconcentrated\nsulphide ore", fontsize=9.8, va="top")
    ax.text(-0.1, 5.7, "froth", fontsize=10, ha="right", va="center", fontweight="bold")
    ax.text(-0.1, 3.0, "water +\npine oil", fontsize=10, ha="right", va="center")
    ax.text(-0.1, 0.35, "gangue", fontsize=10, ha="right", va="center", fontweight="bold")
    ax.text(6.6, 3.2, "air bubbles", fontsize=9.5, style="italic")
    return save(fig, path)


def alumina_cell(path):
    fig, ax = plt.subplots(figsize=(6.4, 4.2)); ax.set_xlim(-2.5, 13.5); ax.set_ylim(-1.4, 9.0); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0, 0), 11, 6, fc="#7F7F7F", ec="#333", lw=1.5))                     # steel tank
    ax.add_patch(Rectangle((0.35, 0.35), 10.3, 5.65, fc="#262626", ec="none"))                   # graphite lining
    ax.add_patch(Rectangle((0.75, 0.75), 9.5, 5.0, fc="#F8CBAD", ec="none"))                     # electrolyte
    ax.add_patch(Rectangle((0.75, 0.75), 9.5, 1.0, fc="#BFBFBF", ec="none"))                     # molten Al
    ax.add_patch(Rectangle((11, 0.85), 1.4, 0.55, fc="#BFBFBF", ec="#333", lw=1)); arr(ax, (11.9, 1.1), (13.3, 1.1), lw=1.4)
    for x in (2.2, 4.6, 7.0):
        ax.add_patch(Rectangle((x, 2.6), 1.2, 5.4, fc="#404040", ec="#111", lw=1))
        for k in range(5): ax.add_patch(Circle((x + rng.uniform(-0.15, 1.35), rng.uniform(2.8, 5.4)), 0.1, fc="white", ec="#555", lw=0.6))
    ax.plot([2.8, 7.6], [8.0, 8.0], color="#C00000", lw=2.2); ax.plot([5.2, 5.2], [8.0, 8.6], color="#C00000", lw=2.2)
    ax.text(5.5, 8.6, "+", fontsize=16, color="#C00000", fontweight="bold", va="center")
    ax.plot([-0.0, -1.0, -1.0], [3.0, 3.0, 8.6], color="#1F4E79", lw=2.2); ax.text(-0.7, 8.6, "−", fontsize=16, color="#1F4E79", fontweight="bold", va="center")
    lab = [((8.4, 7.4), (12.2, 7.7), "Anode: graphite rods"), ((10.4, 4.4), (12.2, 5.0), "Cathode: graphite\nlining of tank"),
           ((9.0, 3.2), (12.2, 3.4), "Alumina + cryolite\n+ fluorspar (molten)"), ((5.5, 1.2), (5.5, -0.6), "Molten aluminium")]
    for p, q, s in lab:
        ax.plot([p[0], q[0]], [p[1], q[1]], color="#333", lw=0.8); ax.text(q[0] + (0.1 if q[0] > 11 else 0), q[1] - (0.15 if q[1] < 0 else 0), s, fontsize=9.5,
                                                                    ha="left" if q[0] > 11 else "center", va="top" if q[1] < 0 else "center")
    ax.text(-0.3, -0.6, "Steel tank", fontsize=9.5)
    ax.text(11.6, 0.5, "outlet", fontsize=9, va="top")
    ax.plot([8.4, 12.2], [5.0, 6.6], color="#333", lw=0.8); ax.text(12.3, 6.6, "O$_2$ at anode\n(burns anode → CO$_2$)", fontsize=9.5, va="center")
    return save(fig, path)


def bayer_hall(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.9)); ax.set_xlim(0, 16.6); ax.set_ylim(-0.3, 8.2); ax.axis("off")
    cols = [(0.2, "#DCE6F5", "Bayer’s process", "Bauxite + conc. NaOH\n140–150 °C, high pressure, 2–8 h",
             "NaAlO$_2$(aq); Fe$_2$O$_3$ filtered off;\ndilute and cool to 50 °C"),
            (9.0, "#FFF2CC", "Hall’s process", "Bauxite + aq. Na$_2$CO$_3$\nheated in digester",
             "NaAlO$_2$(aq); impurities filtered;\nwarm and pass CO$_2$")]
    for x, c, t, s1, s2 in cols:
        box(ax, x, 7.2, 7.4, 0.8, t, c, fs=11.5)
        box(ax, x, 5.2, 7.4, 1.4, s1, c, fs=10, bold=False); box(ax, x, 3.2, 7.4, 1.4, s2, c, fs=10, bold=False)
        arr(ax, (x + 3.7, 7.15), (x + 3.7, 6.65), lw=1.4, ms=12); arr(ax, (x + 3.7, 5.15), (x + 3.7, 4.65), lw=1.4, ms=12)
        arr(ax, (x + 3.7, 3.15), (8.3 + (x - 4.6) * 0.35, 2.65), lw=1.4, ms=12)
    box(ax, 2.3, 1.5, 12.0, 1.1, "Al(OH)$_3$ precipitate  —calcination at 1000 °C→  Al$_2$O$_3$ (alumina)", "#E2F0D9", fs=10.5)
    arr(ax, (8.3, 1.45), (8.3, 0.95), lw=1.4, ms=12)
    box(ax, 4.3, -0.1, 8.0, 1.0, "Electrolytic reduction of alumina → Al", "#FCE4D6", fs=10.5)
    return save(fig, path)


def refining(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.4))
    def cell(ax, title, an, cat, sol, mud, ions):
        ax.set_xlim(-0.5, 10.5); ax.set_ylim(-3.0, 9.4); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((1, 0), 8, 5.4, fc="#DDEBF7", ec="#333", lw=1.6)); ax.plot([1, 1, 9, 9], [6.3, 0, 0, 6.3], color="#333", lw=1.6)
        ax.add_patch(Rectangle((2.0, 1.2), 1.1, 5.6, fc="#C55A11" if mud else "#BFBFBF", ec="#333", lw=1))
        if cat == "spoon":
            ax.add_patch(Ellipse((7.4, 2.2), 1.3, 2.0, fc="#D9D9D9", ec="#333", lw=1)); ax.add_patch(Rectangle((7.25, 3.1), 0.3, 3.7, fc="#D9D9D9", ec="#333", lw=1))
        else: ax.add_patch(Rectangle((7.0, 1.2), 0.5, 5.6, fc="#E59866", ec="#333", lw=1))
        ax.plot([2.55, 2.55, 4.3], [6.8, 8.2, 8.2], color="#C00000", lw=1.8); ax.plot([7.3, 7.3, 5.7], [6.8, 8.2, 8.2], color="#1F4E79", lw=1.8)
        ax.add_patch(Rectangle((4.3, 7.75), 1.4, 0.9, fc="white", ec="#333", lw=1.2)); ax.plot([4.75, 4.75], [7.9, 8.5], color="#333", lw=2.5); ax.plot([5.15, 5.15], [8.05, 8.35], color="#333", lw=1.5)
        ax.text(3.9, 8.5, "+", fontsize=13, color="#C00000", fontweight="bold"); ax.text(5.9, 8.5, "−", fontsize=13, color="#1F4E79", fontweight="bold")
        ax.text(2.55, -0.35, an, ha="center", va="top", fontsize=9)
        ax.text(7.3, -0.35, cat if cat != "spoon" else "Cathode: spoon", ha="center", va="top", fontsize=9)
        ax.text(5.0, -1.75, "Electrolyte: " + sol, ha="center", va="top", fontsize=9, style="italic")
        arr(ax, (3.5, 2.9), (6.4, 2.9), c="#7030A0", lw=1.4, ms=11); ax.text(4.95, 3.15, ions, ha="center", fontsize=9.5, color="#7030A0")
        if mud:
            for k in range(25): ax.add_patch(Circle((rng.uniform(1.6, 3.6), rng.uniform(0.12, 0.45)), 0.09, fc="#7F6000", ec="none"))
            ax.text(5.0, 0.8, "anode mud", ha="left", fontsize=8.8); ax.plot([3.7, 4.95], [0.35, 0.85], color="#333", lw=0.7)
        ax.text(5.0, -2.95, title, ha="center", fontsize=11, fontweight="bold")
    cell(axs[0], "(a) Electrolytic refining of copper", "Anode:\nimpure Cu", "Cathode:\npure Cu", "CuSO$_4$ + dil. H$_2$SO$_4$", True, "Cu$^{2+}$")
    cell(axs[1], "(b) Electroplating (silver)", "Anode:\nsilver plate", "spoon", "solution of a silver salt", False, "Ag$^{+}$")
    fig.subplots_adjust(wspace=0.05)
    return save(fig, path)


def nacl(path):
    fig, ax = plt.subplots(figsize=(7.4, 2.9)); ax.set_xlim(0, 25); ax.set_ylim(-2.8, 5.2); ax.set_aspect("equal"); ax.axis("off")
    def atom(cx, sym, shells, col, extra=None, ring=False):
        for i, n in enumerate(shells):
            r = 0.9 + 0.75 * i; ax.add_patch(Circle((cx, 1.2), r, fc="none", ec="#888", lw=0.9))
            for k in range(n):
                a = math.radians(90 + 360 * k / n); c = "#C00000" if (extra is not None and i == len(shells) - 1 and k == extra) else col
                ax.add_patch(Circle((cx + r * math.cos(a), 1.2 + r * math.sin(a)), 0.16, fc=c, ec="none", zorder=3))
        ax.add_patch(Circle((cx, 1.2), 0.55, fc="#F2F2F2", ec="#333", lw=1)); ax.text(cx, 1.2, sym, ha="center", va="center", fontsize=11, fontweight="bold")
        if ring: ax.text(cx + 1.0 + 0.75 * (len(shells) - 1) + 0.1, 2.9, ring, fontsize=14, fontweight="bold")
    atom(2.6, "Na", [2, 8, 1], "#2F5597", extra=0); ax.text(2.6, -2.0, "Na (2, 8, 1)", ha="center", fontsize=10.5)
    atom(9.0, "Cl", [2, 8, 7], "#548235"); ax.text(9.0, -2.0, "Cl (2, 8, 7)", ha="center", fontsize=10.5)
    arr(ax, (2.6, 3.65), (8.3, 3.55), c="#C00000", rad=-0.3, lw=1.6); ax.text(5.6, 4.55, "1 e$^-$ transferred", ha="center", fontsize=10, color="#C00000")
    arr(ax, (12.2, 1.2), (13.8, 1.2), lw=2)
    atom(16.0, "Na", [2, 8], "#2F5597", ring="+"); ax.text(16.0, -2.0, "Na$^+$ (2, 8)", ha="center", fontsize=10.5)
    atom(22.0, "Cl", [2, 8, 8], "#548235", extra=7, ring="−"); ax.text(22.0, -2.0, "Cl$^-$ (2, 8, 8)", ha="center", fontsize=10.5)
    return save(fig, path)


def galvanizing(path):
    st = ["Caustic\ncleaning", "Rinsing", "Pickling (acid)", "Rinsing", "Flux solution", "Drying", "Zinc bath (molten Zn)", "Cooling", "Inspection"]
    fig, ax = plt.subplots(figsize=(7.4, 2.4)); ax.set_xlim(0, 24.4); ax.set_ylim(0, 6.2); ax.axis("off")
    pos = [(i * 5.0, 3.6) for i in range(5)] + [(20.0 - i * 5.0, 0.4) for i in range(4)]
    for i, (s_, (x, y)) in enumerate(zip(st, pos)):
        box(ax, x + 0.1, y, 4.1, 1.9, s_.replace(" (", "\n("), "#E2F0D9" if i == 6 else "#F2F2F2", fs=10.5)
        if i < 8:
            nx, ny = pos[i + 1]
            if ny == y: arr(ax, (x + (4.25 if nx > x else 0.05), y + 0.95), (nx + (0.05 if nx > x else 4.25), y + 0.95), lw=1.4, ms=12)
            else: arr(ax, (x + 2.15, y - 0.05), (nx + 2.15, ny + 1.95), lw=1.4, ms=12)
    return save(fig, path)


ALL = dict(reactivity=reactivity, flow=flow, wilfley=wilfley, hydraulic=hydraulic, magnetic=magnetic, froth=froth,
           cell=alumina_cell, bayer=bayer_hall, refining=refining, nacl=nacl, galv=galvanizing)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
