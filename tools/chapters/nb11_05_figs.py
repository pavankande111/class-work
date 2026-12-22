"""Figures: Biology XI Ch 5 Cell Structure and Organization"""
from bf import *


def _mito(ax, c, w, h, a=0, z=5, fc="#F2A65A", n=5):
    ell(ax, c, w, h, a, fc=fc, z=z, lw=1.2); u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); v = np.array([-u[1], u[0]])
    t = np.linspace(-.8, .8, 60); q = np.array(c) + np.outer(t * w / 2, u) + np.outer(.3 * h * np.sin(n * np.pi * t) * np.sqrt(1 - t**2), v); ax.plot(q[:, 0], q[:, 1], color="#8C3B0A", lw=1.3, zorder=z + .1)


def _chl(ax, c, w, h, a=0, z=5):
    ell(ax, c, w, h, a, fc="#6DB04B", z=z, lw=1.2); u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); v = np.array([-u[1], u[0]])
    for k in (-.5, 0, .5):
        for j in (-.16, 0, .16): p = np.array(c) + k * w / 2 * u + j * h * v; L(ax, tuple(p - .1 * w * u), tuple(p + .1 * w * u), c="#1F5C17", lw=1.8, z=z + .1)


def _golgi(ax, c, s=1, z=5):
    for i in range(4):
        t = np.linspace(-1, 1, 20) * (1 - .1 * i) * s; ax.plot(c[0] + t, c[1] + .24 * i * s + .28 * s * (t / s)**2, color="#C2477F", lw=3.6 * s**.5, zorder=z, solid_capstyle="round")
    for d in ((-1.05, 1.15), (0, 1.05), (.95, 1.1)): circ(ax, (c[0] + d[0] * s, c[1] + d[1] * s), .13 * s, fc="#E79ABF", lw=.8, z=z)


def _nuc(ax, c, r, z=5):
    circ(ax, c, r, fc="#CDB7E6", z=z, lw=2); circ(ax, c, r * .9, fc="#DCCBF0", z=z + .05, lw=.8); circ(ax, (c[0] + r * .2, c[1] - r * .1), r * .3, fc=PURPLE, z=z + .2)
    for k in range(5): wire(ax, [pt(c, r * .75, 72 * k + 10), pt(c, r * .5, 72 * k + 35), pt(c, r * .72, 72 * k + 60)], "#7E57C2", 1.2, z=z + .1)


def _er(ax, c, r, a0, a1, rough=True, z=4, n=3):
    for i in range(n):
        rr = r + .28 * i; t = np.radians(np.linspace(a0 + 6 * i, a1 - 6 * i, 40)); ax.plot(c[0] + rr * np.cos(t), c[1] + rr * np.sin(t), color="#4A7FB8", lw=4, zorder=z, solid_capstyle="round"); ax.plot(c[0] + rr * np.cos(t), c[1] + rr * np.sin(t), color="#BFD8F0", lw=2, zorder=z + .05, solid_capstyle="round")
        if rough: [dot(ax, (c[0] + (rr + .12) * np.cos(k), c[1] + (rr + .12) * np.sin(k)), c=INK, r=1.4, z=z + .2) if 0 else ax.plot(c[0] + (rr + .12) * np.cos(k), c[1] + (rr + .12) * np.sin(k), "o", ms=2, color=INK, zorder=z + .2) for k in t[2::5]]


def size(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 4.8)); rect(ax, .8, 1.6, 17.6, .5, fc="#F6C28B", lw=1.2); M = ["0.1 nm", "1 nm", "10 nm", "100 nm", "1 µm", "10 µm", "100 µm", "1 mm"]
    X = np.linspace(1.4, 17.8, 8); [(L(ax, (x, 1.5), (x, 2.2), lw=1.6, z=5), T(ax, x, 1.05, m, INK, 10)) for x, m in zip(X, M)]
    for k, s, c, r in ((0, "atom", GREY, .1), (.75, "lipid,\nprotein", BLUE, .14), (2.6, "virus", RED, .2), (3.5, "Mycoplasma\n0.3 µm", ORANGE, .22), (4.55, "bacteria\n3–5 µm", GREEN, .27), (5.2, "RBC\n7 µm", "#D9575A", .3), (5.75, "animal\ncell", "#F4C6CE", .34), (6.25, "plant\ncell", "#8CC152", .38), (7.05, "frog egg", "#5B4632", .42)): x = X[0] + k * (X[1] - X[0]); circ(ax, (x, 2.75 if r < .3 else 2.85), r, fc=c, z=5); T(ax, x, 3.75, s, INK, 9.5, b=False)
    V(ax, (X[3] + .35, .4), (X[7], .4), GREEN, 2, style="<|-|>"); T(ax, (X[3] + X[7]) / 2, .05, "light microscope (below 0.2 µm an electron microscope is needed)", GREEN, 10); return save(fig, p)


def prok(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (-.2, 7.4)); from matplotlib.patches import FancyBboxPatch
    def cap(x, y, w, h, f, lw=1.4, z=2): ax.add_patch(FancyBboxPatch((x + h / 2, y), w - h, h, boxstyle=f"round,pad=0,rounding_size={h / 2 * .98}", fc=f, ec=INK, lw=lw, zorder=z)); 
    def cap(x, y, w, h, f, lw=1.4, z=2): ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={h / 2 * .95}", fc=f, ec=INK, lw=lw, zorder=z))
    cap(3.4, 1.5, 9.4, 4.4, "#DCEBF7"); cap(3.7, 1.8, 8.8, 3.8, "#E8B76A", z=2.2); cap(3.95, 2.05, 8.3, 3.3, "#8FB8DE", z=2.4); cap(4.1, 2.2, 8.0, 3.0, "#FFFBEA", z=2.6)
    t = np.linspace(0, 2 * np.pi, 400); ax.plot(7.6 + (1.5 + .35 * np.sin(7 * t)) * np.cos(t), 3.8 + (.65 + .25 * np.cos(9 * t)) * np.sin(t), color=RED, lw=2, zorder=5); circ(ax, (10.9, 4.3), .32, fc="none", ec=RED, lw=2, z=5)
    rs = np.random.RandomState(4); [ax.plot(rs.uniform(4.8, 11.6), rs.uniform(2.5, 4.9), "o", ms=3, color=PURPLE, zorder=4) for _ in range(45)]
    for k in range(3): wire(ax, [(9.3 + .3 * k, 5.2), (9.35 + .3 * k, 4.75), (9.55 + .3 * k, 4.75), (9.6 + .3 * k, 5.2)], "#3B6FA8", 2.6, z=5)
    circ(ax, (5.2, 3.0), .22, fc="#F4D35E", z=5); wire(ax, [(3.5, 3.6), (2.6, 4.2), (1.9, 3.2), (1.2, 4.2), (.5, 3.4)], INK, 2.4); [L(ax, (x, 5.85), (x + .1, 6.5), lw=1.2) for x in np.arange(5, 11.8, .5)]; [L(ax, (x, 1.55), (x + .1, 1.0), lw=1.2) for x in np.arange(5, 11.8, .5)]
    lab(ax, "flagellum", (1.5, 3.8), (1.6, 5.2), ha="center"); lab(ax, "pili / fimbriae", (6.1, 6.4), (5.0, 7.0), ha="center"); lab(ax, "mesosome", (9.6, 4.8), (9.8, 6.9), ha="center"); lab(ax, "capsule or slime layer\n(glycocalyx)", (12.65, 4.6), (13.4, 6.2)); lab(ax, "cell wall", (12.42, 4.0), (13.6, 4.7)); lab(ax, "plasma membrane", (12.15, 3.5), (13.6, 3.7)); lab(ax, "plasmid", (11.1, 4.1), (13.6, 2.7)); lab(ax, "70S ribosomes", (10.4, 2.7), (12.9, .8), ha="center"); lab(ax, "nucleoid (circular DNA)", (7.8, 3.3), (8.2, .4), ha="center"); lab(ax, "inclusion body\n(food granule)", (5.2, 2.95), (3.6, .8), ha="center"); return save(fig, p)


def plant(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 10.2)); from matplotlib.patches import FancyBboxPatch
    for d, f, l in ((0, "#A9C77C", 2), (.35, "#E9F3D8", 1.4)): ax.add_patch(FancyBboxPatch((4.0 + d, .6 + d), 8.8 - 2 * d, 9.0 - 2 * d, boxstyle="round,pad=0,rounding_size=1.0", fc=f, ec=INK, lw=l, zorder=2))
    blob(ax, [(7.6, 2.0), (10.4, 1.7), (11.4, 3.0), (11.2, 5.4), (9.8, 6.4), (8.2, 5.8), (7.4, 4.4)], fc="#CFE6F5", z=4); c = (6.4, 7.2); _nuc(ax, c, 1.15); _er(ax, c, 1.5, -80, 60, True); _er(ax, c, 1.55, 120, 195, False)
    for q, a in (((11.4, 7.9), 60), ((5.4, 2.2), 20), ((11.9, 2.0), 80), ((9.8, 8.8), 0)): _chl(ax, q, 1.5, .8, a)
    for q, a in (((5.4, 4.0), 70), ((10.0, 7.5), 20), ((8.7, 1.2), 5)): _mito(ax, q, 1.3, .6, a)
    _golgi(ax, (5.9, 4.7), .55); circ(ax, (11.7, 4.8), .38, fc="white", z=5); [circ(ax, (11.7, 4.8), r, fc="none", lw=.6, z=5.1) for r in (.12, .24)]
    [ax.plot(x, y, "o", ms=2.4, color=INK, zorder=5) for x, y in ((7.6, 1.8), (6.7, 3.2), (7.0, 4.9), (11.6, 6.4), (8.4, 6.9), (5.2, 8.9), (8.0, 9.0))]
    lab(ax, "cell wall", (12.65, 8.6), (13.6, 9.4)); lab(ax, "cell membrane", (12.45, 7.0), (13.6, 8.4)); lab(ax, "chloroplast", (11.6, 7.7), (13.6, 7.5)); lab(ax, "mitochondrion", (10.4, 7.35), (13.6, 6.5)); lab(ax, "amyloplast\n(starch grain)", (11.9, 4.8), (13.6, 5.2)); lab(ax, "large central\nvacuole (sap)", (10.4, 3.6), (13.6, 3.6)); lab(ax, "tonoplast", (11.3, 2.7), (13.6, 2.2)); lab(ax, "rough ER", (7.7, 8.1), (3.2, 9.6)); lab(ax, "smooth ER", (4.95, 7.6), (3.2, 8.3)); lab(ax, "nucleus", (5.6, 6.8), (3.2, 7.0)); lab(ax, "Golgi body\n(dictyosome)", (5.5, 4.9), (3.2, 5.4)); lab(ax, "ribosomes", (6.7, 3.2), (3.2, 3.4)); lab(ax, "cytoplasm", (6.7, 2.6), (3.2, 1.6)); return save(fig, p)


def animal(p):
    fig, ax = canvas(8.2, None, (0, 16.4), (0, 8.8)); blob(ax, [(4.2, 4.4), (4.6, 7.0), (7.2, 8.2), (10.2, 7.9), (12.2, 6.2), (12.3, 3.4), (10.6, 1.2), (7.4, .7), (4.9, 1.8)], fc="#FBE9D7", lw=2.4); c = (8.0, 4.9); _nuc(ax, c, 1.3); _er(ax, c, 1.68, 100, 250, True); _er(ax, c, 1.7, -60, 10, False, n=2)
    for q, a in (((10.6, 7.0), -30), ((5.6, 6.6), 40), ((6.4, 1.6), -15), ((11.4, 3.2), 80)): _mito(ax, q, 1.4, .65, a)
    _golgi(ax, (9.0, 1.9), .8); [circ(ax, q, .32, fc="#F28E8E", z=5) for q in ((11.4, 5.0), (7.6, 7.6), (10.7, 1.9))]
    for q, a in (((10.6, 5.6), 30), ((11.1, 5.95), 120)): rect(ax, q[0] - .32, q[1] - .13, .64, .26, fc="#7F8C8D", ang=a, z=6)
    [L(ax, (10.8, 5.7), pt((10.8, 5.7), 1.1, a), c="#7F8C8D", lw=1) for a in (0, 45, 90, 200, 250, 300)]
    blob(ax, [(12.0, 6.5), (11.5, 6.55), (11.55, 6.95), (11.75, 7.0)], fc="white", lw=1.2, z=5); [ax.plot(x, y, "o", ms=2.4, color=INK, zorder=5) for x, y in ((5.2, 3.2), (7.4, 2.6), (9.6, 3.4), (9.2, 7.3), (6.6, 7.5), (5.2, 5.4))]
    lab(ax, "pinocytic vesicle", (11.6, 6.8), (13.2, 7.8)); lab(ax, "centrioles\n(centrosome)", (11.2, 6.0), (13.2, 6.4)); lab(ax, "lysosome", (11.6, 5.0), (13.2, 5.0)); lab(ax, "mitochondrion", (11.5, 3.3), (13.2, 3.7)); lab(ax, "Golgi body", (9.8, 2.3), (13.2, 2.4)); lab(ax, "plasma membrane", (10.8, 1.35), (13.2, 1.0)); lab(ax, "nucleolus", (8.2, 4.8), (3.2, 7.6)); lab(ax, "nucleus", (7.1, 5.4), (3.2, 6.5)); lab(ax, "rough ER", (6.2, 4.9), (3.2, 5.2)); lab(ax, "ribosome", (5.2, 3.2), (3.2, 3.6)); lab(ax, "cytoplasm", (6.4, 2.4), (3.2, 2.2)); lab(ax, "smooth ER", (9.5, 4.0), (3.2, .7)); return save(fig, p)


def wall(p):
    fig, ax = canvas(8, None, (0, 16), (0, 5.2)); Y = [(.5, .9, "#CFE3F5", "Cell 1: cytoplasm"), (1.4, .2, "#4A7FB8", ""), (1.6, .45, "#C98B4B", ""), (2.05, .35, "#8CC152", ""), (2.4, .28, "#F4C24B", ""), (2.68, .35, "#8CC152", ""), (3.03, .45, "#C98B4B", ""), (3.48, .2, "#4A7FB8", ""), (3.68, .9, "#CFE3F5", "Cell 2: cytoplasm")]
    [rect(ax, 1.0, y, 8.6, h, fc=c, lw=1.2) for y, h, c, _ in Y]; rect(ax, 5.6, 1.4, .55, 2.28, fc="#CFE3F5", lw=0, ec="#CFE3F5", z=4); L(ax, (5.6, 1.42), (5.6, 3.66), lw=2, c="#4A7FB8", z=5); L(ax, (6.15, 1.42), (6.15, 3.66), lw=2, c="#4A7FB8", z=5); tube(ax, [(5.87, .8), (5.87, 4.3)], .16, fc="white", z=6, lw=1); T(ax, 2.6, .95, "cell 1", INK, 10.5); T(ax, 2.6, 4.12, "cell 2", INK, 10.5)
    lab(ax, "plasma membrane", (9.4, 3.58), (10.6, 4.5)); lab(ax, "secondary wall (inner, laid last)", (9.4, 3.25), (10.6, 3.7)); lab(ax, "primary wall (can grow)", (9.4, 2.85), (10.6, 3.0)); lab(ax, "middle lamella: Ca and Mg pectate", (9.4, 2.54), (10.6, 2.3)); lab(ax, "plasmodesma (cytoplasmic bridge)", (5.95, 1.0), (10.6, 1.2)); return save(fig, p)


def fluid(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.6))
    bad = lambda x: 4.6 < x < 6.4 or 9.5 < x < 11.3
    for x in np.arange(1.0, 15.6, .36):
        if bad(x): continue
        for y, s in ((4.3, -1), (2.1, 1)): [wire(ax, [(x + d, y + s * .15), (x + d * 1.4, y + s * .55), (x + d, y + s * .98)], "#B98B2E", 1.2) for d in (-.08, .08)]; circ(ax, (x, y), .17, fc="#E9725B", lw=.8, z=5)
    blob(ax, [(4.8, 1.6), (5.5, 1.4), (6.3, 1.7), (6.2, 3.2), (6.35, 4.7), (5.5, 5.0), (4.75, 4.7), (4.9, 3.2)], fc="#7FA8DC", z=6)
    for s in (-1, 1): blob(ax, [(10.4 + s * .15, 1.6), (10.4 + s * .75, 1.5), (10.4 + s * .8, 3.2), (10.4 + s * .75, 4.8), (10.4 + s * .15, 4.7), (10.4 + s * .25, 3.2)], fc="#8CC152", z=6)
    ell(ax, (7.9, 1.65), 1.2, .65, 0, fc="#C9B3E0", z=6); ell(ax, (13.2, 4.75), 1.1, .6, 0, fc="#C9B3E0", z=6); [poly(ax, [(x - .1, 3.9), (x + .1, 3.9), (x + .06, 3.35), (x - .06, 3.35)], "#F4D35E", lw=.8, z=6) for x in (3.4, 8.45, 12.3)]
    for x in (5.5, 2.4):
        for k, q in enumerate(((0, .35), (-.25, .65), (.25, .65), (0, .95), (-.3, 1.2))): poly(ax, [pt((x + q[0], (5.0 if x > 3 else 4.45) + q[1]), .14, a) for a in range(0, 360, 60)], "#F0A35E", lw=.7, z=6)
    V(ax, (10.4, 5.5), (10.4, 1.0), BLUE, 1.6, z=8)
    lab(ax, "glycoprotein", (5.7, 5.7), (6.6, 6.2)); lab(ax, "glycolipid", (2.6, 5.4), (3.2, 6.2)); lab(ax, "peripheral\n(extrinsic) protein", (13.5, 4.9), (14.4, 5.8)); lab(ax, "channel protein\n(water, ions)", (11.1, 4.6), (10.9, 5.9), ha="left"); lab(ax, "polar head", (15.35, 4.3), (16.0, 4.6)); lab(ax, "non-polar\ntails", (15.3, 3.5), (16.0, 3.4)); lab(ax, "cholesterol", (12.3, 3.5), (12.9, .7), ha="center"); lab(ax, "integral\n(transmembrane)\nprotein", (5.4, 1.5), (4.4, 1.0), ha="center"); lab(ax, "peripheral protein", (8.0, 1.4), (8.2, .6), ha="center"); T(ax, .1, 5.0, "outside", GREY, 10, ha="left"); T(ax, .1, 1.3, "inside", GREY, 10, ha="left"); return save(fig, p)


def trans(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.6)); rect(ax, .6, 2.4, 16.8, .8, fc="#F6DDBE", lw=1.4)
    X = (2.4, 6.6, 11.0, 15.4); rs = np.random.RandomState(2)
    for x, n1, n2 in zip(X, (12, 12, 12, 3), (3, 3, 3, 12)): [circ(ax, (x + rs.uniform(-1.4, 1.4), rs.uniform(3.45, 4.3)), .11, fc=RED if x != X[2] else BLUE, lw=.4, z=4) for _ in range(n1)]; [circ(ax, (x + rs.uniform(-1.4, 1.4), rs.uniform(1.3, 2.15)), .11, fc=RED if x != X[2] else BLUE, lw=.4, z=4) for _ in range(n2)]
    V(ax, (X[0], 4.0), (X[0], 1.5), INK, 2.2)
    for x, f in ((X[1], "#8CC152"), (X[3], "#7FA8DC")): [blob(ax, [(x + s * .2, 2.2), (x + s * .65, 2.15), (x + s * .7, 2.8), (x + s * .65, 3.4), (x + s * .2, 3.35), (x + s * .28, 2.8)], fc=f, z=5) for s in (-1, 1)]
    V(ax, (X[1], 4.0), (X[1], 1.5), INK, 2.2, z=8); V(ax, (X[2], 4.0), (X[2], 1.5), BLUE, 2.2); V(ax, (X[3], 1.5), (X[3], 4.0), RED, 2.4, z=8); blob(ax, [(16.4, 2.0), (17.2, 1.8), (17.4, 1.2), (16.7, 1.0), (16.2, 1.4)], fc=YEL, z=6); T(ax, 16.8, 1.5, "ATP", INK, 10.5)
    for x, s, t in zip(X, ("Simple diffusion", "Facilitated diffusion", "Osmosis", "Active transport"), ("small, neutral\nmolecules", "carrier or channel\nprotein; no ATP", "water only", "low to high; carrier\n+ ATP (Na+/K+ pump)")): T(ax, x, 4.9, s, RED if x == X[3] else BLUE, 11.5); T(ax, x, .55, t, "#333", 10, b=False)
    return save(fig, p)


def endo(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 7)); c = (2.0, 3.4); _nuc(ax, c, 1.3); _er(ax, c, 1.75, -62, 62, True, n=4)
    for y in (1.2, .75): wire(ax, [(3.0, y + .6), (4.0, y), (5.0, y + .1), (5.6, y - .2)], "#4A7FB8", 5); wire(ax, [(3.0, y + .6), (4.0, y), (5.0, y + .1), (5.6, y - .2)], "#BFD8F0", 2.6, z=3.1)
    for q in ((5.6, 4.2), (6.3, 3.2), (5.9, 3.7)): circ(ax, q, .22, fc="#BFD8F0", z=5); circ(ax, q, .08, fc=RED, lw=.3, z=6)
    for i in range(5):
        t = np.linspace(-1.6, 1.6, 30) * (1 - .06 * i); X = 7.7 + .42 * i + .22 * (t / 1.6)**2; ax.plot(X, 3.6 + t, color=["#8FB8DE", "#A98CD0", "#C07FC0", "#CF6BA6", "#D9477F"][i], lw=7, zorder=5, solid_capstyle="round")
    for q in ((10.4, 5.0), (10.6, 3.6), (10.4, 2.2)): circ(ax, q, .25, fc="#F2A9C6", z=5); circ(ax, q, .09, fc=RED, lw=.3, z=6)
    V(ax, (4.6, 3.9), (5.3, 4.1), INK, 1.6); V(ax, (6.6, 3.4), (7.3, 3.5), INK, 1.6); V(ax, (10.8, 5.2), (13.0, 5.9), INK, 1.6); V(ax, (10.8, 2.0), (12.4, 1.4), INK, 1.6); V(ax, (10.95, 3.6), (12.6, 3.6), INK, 1.6)
    L(ax, (15.2, 6.7), (15.2, 4.75), lw=4, c="#C98B4B"); circ(ax, (13.6, 6.0), .28, fc="#F2A9C6", z=5); [circ(ax, (15.7 + .3 * i, 5.8 + .2 * (i % 2)), .09, fc=RED, lw=.3) for i in range(4)]; V(ax, (14.0, 6.0), (15.0, 5.95), INK, 1.6); T(ax, 17.2, 4.95, "secretion\noutside the cell", RED, 10.5); T(ax, 15.2, 4.4, "plasma membrane", INK, 10, b=False)
    circ(ax, (13.4, 3.6), .5, fc="#F28E8E", z=5); T(ax, 15.4, 3.6, "vacuole / other organelles", INK, 10, b=False) if 0 else T(ax, 14.2, 3.6, "membrane and other organelles", INK, 10, b=False, ha="left"); circ(ax, (13.3, 1.2), .6, fc="#F28E8E", z=5); T(ax, 14.2, 1.2, "LYSOSOME", RED, 11, ha="left")
    lab(ax, "transport vesicle", (5.7, 4.35), (5.9, 5.8), ha="center"); T(ax, 7.4, 1.35, "cis\n(forming)\nface", BLUE, 10); T(ax, 9.7, 1.0, "trans\n(maturing)\nface", RED, 10); T(ax, 8.7, 5.9, "GOLGI", INK, 11.5); T(ax, 2.0, 5.3, "NUCLEUS", INK, 11.5); T(ax, 4.6, 6.4, "ROUGH ER", INK, 11.5) if 0 else lab(ax, "rough ER", (3.9, 4.6), (4.2, 6.4), ha="center", b=True, fs=11); lab(ax, "smooth ER", (5.2, .75), (6.0, .2), b=True, fs=11); return save(fig, p)


def lyso(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.2)); 
    wire(ax, [(.5, 5.6), (1.6, 5.6), (1.8, 4.9), (2.6, 4.6), (3.4, 4.9), (3.6, 5.6), (5.6, 5.6)], "#C98B4B", 4); circ(ax, (2.6, 5.3), .36, fc="#8CC152", z=5); T(ax, 2.6, 5.95, "food / microbe", INK, 10, b=False)
    circ(ax, (2.6, 3.4), .65, fc="white"); circ(ax, (2.6, 3.4), .36, fc="#8CC152", z=5); V(ax, (2.6, 4.5), (2.6, 4.1), INK, 1.6); T(ax, 1.85, 2.45, "food vacuole", INK, 10, b=False)
    def ly(x, y): circ(ax, (x, y), .5, fc="#F9C6C6"); [circ(ax, (x + a, y + b), .08, fc=RED, lw=.3, z=5) for a, b in ((-.2, .15), (.2, .1), (0, -.2), (-.1, .3), (.2, -.2))]
    ly(6.0, 4.6); T(ax, 5.3, 4.35, "primary\nlysosome", RED, 10.5, ha="right"); circ(ax, (8.6, 3.4), .95, fc="#F9C6C6"); circ(ax, (8.45, 3.4), .36, fc="#B9D68A", z=5, ls=":"); [circ(ax, pt((8.6, 3.4), .7, a), .08, fc=RED, lw=.3, z=5) for a in range(0, 360, 50)]; V(ax, (3.4, 3.4), (7.5, 3.4), INK, 1.8); V(ax, (6.3, 4.15), (7.7, 3.75), INK, 1.8); T(ax, 9.2, 4.85, "secondary lysosome\n(heterophagic vesicle)", RED, 10.5)
    circ(ax, (12.6, 3.4), .6, fc="#E7D9C9"); circ(ax, (12.6, 3.4), .2, fc="#7A5C3A", z=5); V(ax, (9.7, 3.4), (11.85, 3.4), INK, 1.8); T(ax, 12.6, 4.4, "residual body\n(undigested)", INK, 10.5, b=False); V(ax, (8.6, 2.35), (8.6, 1.6), GREEN, 1.8); T(ax, 8.6, 1.2, "useful products to cytosol", GREEN, 10.5)
    ell(ax, (16.6, 3.4), 2.3, 1.7, 0, fc="#F9C6C6"); _mito(ax, (16.6, 3.4), 1.3, .6, 20); [circ(ax, (16.6 + .95 * np.cos(np.radians(a)), 3.4 + .7 * np.sin(np.radians(a))), .08, fc=RED, lw=.3, z=5) for a in range(0, 360, 45)]; T(ax, 16.6, 4.9, "autophagic vesicle:\nold organelle digested", RED, 10.5)
    T(ax, 7.0, .4, "HETEROPHAGY: digesting food from outside", BLUE, 11); T(ax, 16.6, 1.9, "AUTOPHAGY: digesting\nthe cell’s own parts", BLUE, 11); L(ax, (14.3, .3), (14.3, 5.9), c=GREY, lw=1, ls=":"); return save(fig, p)


def mito(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.4)); ell(ax, (5.2, 3.3), 8.6, 4.6, 0, fc="#F6C28B", lw=2); t = np.linspace(0, 2 * np.pi, 900); r = 1 - .52 * np.clip(np.sin(11 * t + .5), 0, 1)**1.5; ax.fill(5.2 + 3.95 * r * np.cos(t), 3.3 + 1.98 * r * np.sin(t), fc="#FDF1DC", ec="#8C3B0A", lw=2, zorder=3)
    circ(ax, (4.8, 3.4), .33, fc="none", ec=RED, lw=1.8, z=5); [ax.plot(x, y, "o", ms=3, color=PURPLE, zorder=5) for x, y in ((5.8, 3.6), (6.2, 3.1), (3.9, 3.2), (5.4, 2.8), (4.3, 2.9))]
    lab(ax, "outer membrane", (8.6, 4.75), (9.3, 5.6)); lab(ax, "inner membrane", (8.95, 3.4), (10.0, 4.4)); lab(ax, "crista", (7.75, 2.65), (9.9, 2.7)); lab(ax, "matrix", (6.6, 3.5), (9.9, 3.6)) ; lab(ax, "outer chamber", (8.75, 2.3), (9.8, 1.6)); lab(ax, "70S ribosome", (5.4, 2.8), (5.6, .5), ha="center"); lab(ax, "circular DNA", (4.7, 3.7), (4.2, 6.0), ha="center")
    rect(ax, 13.2, 1.4, 4.4, .9, fc="#F6DDBE", z=2); L(ax, (13.2, 2.3), (17.6, 2.3), lw=1.6); L(ax, (13.2, 1.4), (17.6, 1.4), lw=1.6); poly(ax, [(14.9, 1.4), (15.9, 1.4), (15.75, 2.4), (15.05, 2.4)], "#8CC152", z=4); rect(ax, 15.25, 2.4, .3, .8, fc="#F4C24B", z=4); circ(ax, (15.4, 3.75), .65, fc="#F2A65A", z=5); V(ax, (15.4, .7), (15.4, 2.3), BLUE, 1.6, z=6); T(ax, 14.6, .8, "H+", BLUE, 10.5)
    lab(ax, "F1 head: ATP synthase", (15.6, 4.2), (15.6, 5.2), ha="center"); lab(ax, "stalk", (15.55, 2.8), (16.6, 3.0)); lab(ax, "F0 base:\nproton channel", (15.7, 1.7), (16.6, .7), ha="left"); T(ax, 13.9, 4.3, "matrix\nside", GREY, 10); T(ax, 13.9, 1.85, "inner\nmembrane", INK, 9); T(ax, 14.9, 6.25, "OXYSOME (F0–F1 particle)", RED, 11.5); return save(fig, p)


def chlo(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 6.6)); ell(ax, (6, 3.3), 10.6, 5.2, 0, fc="#BFE0A5", lw=2); ell(ax, (6, 3.3), 10.0, 4.7, 0, fc="#E6F4D9", lw=1.6)
    for x, y, n in ((2.8, 2.6, 6), (5.3, 3.2, 7), (7.8, 2.4, 6), (6.4, 1.4, 4), (9.2, 3.6, 5), (4.2, 1.5, 3)):
        for i in range(n): tube(ax, [(x - .5, y + .22 * i), (x + .5, y + .22 * i)], .2, fc="#4E9A3A", lw=.8, z=5)
    for a, b in (((3.3, 3.0), (4.8, 3.65)), ((5.8, 3.4), (7.3, 3.0)), ((8.3, 3.3), (8.7, 3.8)), ((5.8, 3.2), (5.95, 1.8)), ((6.9, 1.6), (7.3, 2.4)), ((3.3, 2.6), (3.8, 1.75))): L(ax, a, b, c="#4E9A3A", lw=3, z=4)
    circ(ax, (4.0, 4.6), .3, fc="none", ec=RED, lw=1.8, z=5); circ(ax, (7.2, 4.8), .2, fc="#F4D35E", z=5); ell(ax, (8.6, 1.9), .7, .4, 10, fc="white", z=5); [ax.plot(x, y, "o", ms=2.6, color=PURPLE, zorder=5) for x, y in ((3.3, 4.2), (5.8, 5.0), (8.2, 4.4), (5.0, 2.0), (9.4, 2.8))]
    lab(ax, "outer membrane", (10.6, 4.6), (11.8, 5.9)); lab(ax, "inner membrane", (10.75, 4.05), (11.8, 5.1)); lab(ax, "granum: stack of thylakoids", (9.65, 4.2), (11.8, 4.3)); lab(ax, "stroma (dark reaction)", (9.9, 3.0), (11.8, 3.4)); lab(ax, "stroma lamella", (7.1, 2.0), (11.8, 2.5)); lab(ax, "starch grain", (8.8, 1.85), (11.8, 1.6)); lab(ax, "thylakoid (light reaction)", (6.8, 1.45), (11.8, .7)); lab(ax, "circular DNA", (3.9, 4.8), (2.6, 6.1), ha="center"); lab(ax, "plastoglobule", (7.2, 4.95), (6.8, 6.2), ha="center"); lab(ax, "70S ribosome", (3.3, 4.2), (.9, 5.4), ha="center"); return save(fig, p)


def ribo(p):
    fig, ax = canvas(7.6, None, (0, 15.2), (0, 5.6))
    for x, a, b, c, d, e, k in ((3.4, "70S", "50S", "30S", "23S + 5S rRNA\n34 proteins", "16S rRNA\n21 proteins", .9), (10.6, "80S", "60S", "40S", "28S + 5.8S + 5S rRNA\n50 proteins", "18S rRNA\n33 proteins", 1.05)):
        ell(ax, (x, 2.0), 2.8 * k, 2.0 * k, 0, fc="#7FA8DC"); ell(ax, (x, 3.45 * k**.4), 2.1 * k, 1.1 * k, 0, fc="#F2A65A", z=3); T(ax, x, 2.0, b, INK, 12.5); T(ax, x, 3.5 * k**.4, c, INK, 12.5); lab(ax, d, (x + 1.3 * k, 1.8), (x + 1.75, 1.5), fs=9.8); lab(ax, e, (x + .95 * k, 3.6), (x + 1.6, 4.0), fs=9.8); T(ax, x, 5.1, a + (": prokaryotes,\nmitochondria, plastids" if a == "70S" else ": cytoplasm\nof eukaryotes"), RED, 11)
    return save(fig, p)


def nucleus(p):
    fig, ax = canvas(8, None, (0, 16), (0, 6.6)); c = (6, 3.3); circ(ax, c, 2.8, fc="#B7D3EC", lw=2); circ(ax, c, 2.5, fc="#F3ECFA", lw=2); circ(ax, (6.6, 3.7), .75, fc="#8E6BC0", z=5)
    for a in range(0, 360, 40): q = pt(c, 2.65, a); L(ax, pt(c, 2.42, a), pt(c, 2.9, a), c="white", lw=7, z=4); [L(ax, pt(c, 2.5, a + s), pt(c, 2.8, a + s), lw=2, z=5) for s in (-3.4, 3.4)]
    rs = np.random.RandomState(5)
    for i in range(9): a = 40 * i + 15; q = [pt(c, r, a + d) for r, d in ((2.1, 0), (1.5, 18), (1.75, 34), (1.2, 48))]; wire(ax, q, "#C2477F", 1.6)
    for a in (60, 140, 205, 290, 340): blob(ax, [pt(c, 2.42, a - 12), pt(c, 2.42, a + 12), pt(c, 2.05, a + 8), pt(c, 2.05, a - 8)], fc="#6A1B4D", z=4, lw=.8)
    [ax.plot(*pt(c, 2.92, a), "o", ms=3, color=INK, zorder=6) for a in (100, 107, 114, 121, 128, 168, 175, 182)]
    lab(ax, "outer nuclear membrane\n(with ribosomes)", pt(c, 2.8, 52), (9.7, 6.0)); lab(ax, "inner membrane\nwith nuclear lamina", pt(c, 2.5, 28), (9.9, 4.9)); lab(ax, "perinuclear space (10–50 nm)", pt(c, 2.65, 12), (9.9, 4.0)); lab(ax, "nuclear pore", pt(c, 2.65, 0), (9.9, 3.2)); lab(ax, "heterochromatin (inert, dark)", pt(c, 2.2, 340), (9.9, 2.4)); lab(ax, "euchromatin threads (active)", (7.2, 2.0), (9.9, 1.6)); lab(ax, "nucleoplasm", (6.2, 1.6), (9.9, .8)); lab(ax, "nucleolus\n(makes ribosomes;\nno membrane)", (6.2, 4.2), (2.4, 5.6)); return save(fig, p)


def cilia(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 7)); c = (4.6, 3.6); circ(ax, c, 2.8, fc="#EAF3FB", lw=2.4)
    for i in range(9):
        a = 90 + 40 * i; q = pt(c, 2.05, a); u = a + 100; circ(ax, pt(q, .24, u), .3, fc="#F2A65A", z=5); circ(ax, pt(q, .24, u + 180), .3, fc="#F4C24B", z=4.9); L(ax, pt(c, .85, a), pt(c, 1.75, a), c="#4A7FB8", lw=1.8, z=4); circ(ax, pt(c, 1.0, a), .09, fc="#4A7FB8", lw=.4, z=5); r = pt(q, .24, u); [L(ax, pt(r, .3, u + d), pt(r, .55, u + d - 10), lw=1.4, c=RED, z=6) for d in (-30, 40)]
    circ(ax, c, .8, fc="white", z=3, lw=1.4); [circ(ax, (c[0] + s * .33, c[1]), .27, fc="#8CC152", z=5) for s in (-1, 1)]; L(ax, (c[0] - .06, c[1]), (c[0] + .06, c[1]), lw=2, z=6)
    lab(ax, "plasma membrane (sheath)", pt(c, 2.8, 60), (6.8, 6.6)); lab(ax, "peripheral doublet\n(A + B tubules): 9", pt(c, 2.2, 13), (7.9, 5.3)); lab(ax, "dynein arms", pt(c, 2.05, 340), (7.9, 3.6)); lab(ax, "radial spoke", pt(c, 1.4, 330), (7.9, 2.5)); lab(ax, "central sheath", pt(c, .8, 300), (7.6, 1.4)); lab(ax, "2 single central tubules", (4.95, 3.5), (6.4, .4), ha="left"); T(ax, 3.4, .35, "CILIUM: 9 + 2", RED, 12)
    c = (14.4, 3.6); circ(ax, c, .5, fc="#CFE3F5", z=5); T(ax, *c, "hub", INK, 9, zorder=8)
    for i in range(9):
        a = 90 + 40 * i; L(ax, pt(c, .5, a), pt(c, 1.55, a), c="#4A7FB8", lw=2)
        for k in range(3): circ(ax, pt(pt(c, 1.75, a), .5 * k, a + 55), .26, fc=["#F2A65A", "#F4C24B", "#E9725B"][k], z=6 - .1 * k)
    lab(ax, "triplet of\nmicrotubules: 9", pt(c, 2.4, 40), (16.6, 6.1), ha="center"); lab(ax, "radial spoke", pt(c, 1.1, 330), (16.6, 1.4), ha="center"); T(ax, 14.4, .35, "CENTRIOLE: 9 + 0, cartwheel", RED, 12); return save(fig, p)


def chrom(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 5)); 
    for x, u, d, s, t in ((2, 1.3, 1.3, "Metacentric", "middle; V-shaped"), (6.2, .85, 1.75, "Sub-metacentric", "slightly away; L-shaped"), (10.6, .3, 2.3, "Acrocentric", "near the end; J-shaped"), (14.8, 0, 2.6, "Telocentric", "at the tip; I-shaped")):
        y = 4.35 - u
        for k in (-1, 1): 
            if u: tube(ax, [(x + k * .22, y + .12), (x + k * .28, y + u)], .34, fc="#7FA8DC")
            tube(ax, [(x + k * .22, y - .12), (x + k * .28, y - d)], .34, fc="#7FA8DC")
        circ(ax, (x, y), .24, fc=RED, z=6); T(ax, x, .9, s, RED, 11.5); T(ax, x, .4, t, "#333", 10, b=False)
    lab(ax, "centromere", (2.2, 3.05), (3.2, 3.4), fs=9.5); lab(ax, "p-arm", (6.5, 4.1), (7.4, 4.3), fs=9.5); lab(ax, "q-arm", (6.5, 2.6), (7.4, 2.5), fs=9.5); return save(fig, p)


ALL = dict(size=size, prok=prok, plant=plant, animal=animal, wall=wall, fluid=fluid, trans=trans, endo=endo, lyso=lyso, mito=mito, chlo=chlo, ribo=ribo, nucleus=nucleus, cilia=cilia, chrom=chrom)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
