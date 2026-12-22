"""Figures: Biology XI Ch 7 Cell Division"""
from bf import *
R1, B1 = "#D9474A", "#3B6FA8"; CY = "#FFF6DF"; NU = "#EAE0F5"


def rot(p, a, c): t = np.radians(a); x, y = p; return (c[0] + x * np.cos(t) - y * np.sin(t), c[1] + x * np.sin(t) + y * np.cos(t))


def X_(ax, c, h, col, a=0, w=.17, tip=(None, None), z=6, up=.5):
    """two-chromatid chromosome; tip = colours of the lower ends (recombined segment)"""
    for i, s in enumerate((-1, 1)):
        U = [(s * .09, 0), (s * .14, h * up * .5), (s * .24, h * up)]; D = [(s * .09, 0), (s * .14, -h * (1 - up) * .5), (s * .24, -h * (1 - up))]
        for P in (U, D): tube(ax, [rot(p, a, c) for p in P], w, fc=col, z=z, lw=.9)
        if tip[i]: tube(ax, [rot((s * (.09 + .15 * t), -h * (1 - up) * t), a, c) for t in (.55, .78, 1)], w, fc=tip[i], z=z + .1, lw=.9)
    circ(ax, c, .1, fc="black", z=z + .3)


def V_(ax, c, h, col, up=True, w=.16, z=6, tip=None, sp=.2):
    """single chromatid pulled by its centromere; up = moving up"""
    s = -1 if up else 1
    for k in (-1, 1): tube(ax, [c, (c[0] + k * sp * .7, c[1] + s * h * .4), (c[0] + k * sp, c[1] + s * h)], w, fc=(tip if tip and k == 1 else col), z=z, lw=.9)
    circ(ax, c, .09, fc="black", z=z + .3)


def aster(ax, c, r=.35, z=7):
    [L(ax, c, pt(c, r, a), c=GREY, lw=.8, z=z - .5) for a in range(0, 360, 30)]; rect(ax, c[0] - .16, c[1] - .05, .32, .1, fc="#F2A65A", ang=0, z=z, lw=.8); rect(ax, c[0] - .05, c[1] - .16, .1, .32, fc="#F2A65A", z=z, lw=.8)


def spindle(ax, c, h, xs, w=1.1, ends=None):
    """fibres from both poles to the points xs (kinetochore) + polar fibres"""
    for k in (-w, w): wire(ax, [(c[0], c[1] + h), (c[0] + k, c[1]), (c[0], c[1] - h)], "#8A8A8A", 1, z=3)
    for x, yu, yd in ends or [(x, c[1], c[1]) for x in xs]: L(ax, (c[0], c[1] + h), (x, yu), c="#5E7FB1", lw=1.1, z=3.5); L(ax, (c[0], c[1] - h), (x, yd), c="#5E7FB1", lw=1.1, z=3.5)


def cell(ax, c, rx, ry, fc=CY): ell(ax, c, 2 * rx, 2 * ry, 0, fc=fc, lw=1.8, z=1)


def cycle(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 8.2)); c = (6.2, 4.1); from matplotlib.patches import Wedge
    A = [("G$_1$", 90, -90, "#CFE3F5"), ("S", -90, -200, "#F6DDBE"), ("G$_2$", -200, -250, "#DDEFCF"), ("M", -250, -270, "#F4B9B9")]
    for s, a, b, f in A: ax.add_patch(Wedge(c, 3.1, b, a, width=1.5, fc=f, ec=INK, lw=1.6, zorder=3)); T(ax, *pt(c, 2.35, (a + b) / 2), s, INK, 15 if s != "M" else 12, zorder=6)
    V(ax, pt(c, 3.4, 80), pt(c, 3.4, 35), INK, 2, rad=-.2); T(ax, *c, "CELL\nCYCLE", BLUE, 13)
    lab(ax, "Gap 1: 8 hours or more.\nRNA, proteins, membranes and\norganelles made. DNA stays 2C", pt(c, 3.05, 5), (9.9, 5.2)); lab(ax, "Synthesis: 6–8 hours.\nDNA doubles 2C to 4C;\nhistones made; centriole copied", pt(c, 3.05, -115), (9.0, .6)); lab(ax, "Gap 2: 2–5 hours.\nProteins for division;\nnucleus grows", pt(c, 3.05, 133), (2.6, 6.6)); lab(ax, "M phase: 1–3 hours.\nKaryokinesis + cytokinesis", pt(c, 3.05, 98), (4.2, 8.0))
    V(ax, pt(c, 3.15, 84), (8.9, 7.7), RED, 2); circ(ax, (9.5, 7.75), .5, fc=LR); T(ax, 9.5, 7.75, "G$_0$", RED, 12); T(ax, 10.2, 7.75, "resting stage: cell leaves the cycle\n(nerve cell, heart muscle cell)", INK, 10, b=False, ha="left"); return save(fig, p)


def dnac(p):
    fig, ax = canvas(9, None, (0, 18), (0, 4.8))
    for x0, w, t in ((1.0, 7, "MITOSIS"), (9.6, 7.9, "MEIOSIS")):
        V(ax, (x0, .9), (x0, 4.3), INK, 1.4); V(ax, (x0, .9), (x0 + w, .9), INK, 1.4); T(ax, x0 + w / 2, 4.55, t, RED, 11.5); [(T(ax, x0 - .1, y, s, INK, 10, ha="right"), L(ax, (x0, y), (x0 + w, y), c="#DDD", lw=.8, z=1)) for y, s in ((3.7, "4C"), (2.3, "2C"), (1.6, "C"))]
    P = [(0, 2.3), (1.8, 2.3), (3.3, 3.7), (5.4, 3.7), (5.4, 2.3), (6.6, 2.3)]; ax.plot([1 + a for a, _ in P], [b for _, b in P], color=BLUE, lw=2.8, zorder=5); [T(ax, 1 + a, .5, s, INK, 10) for a, s in ((.9, "G$_1$"), (2.55, "S"), (4.0, "G$_2$"), (5.1, "M"), (6.1, "G$_1$"))]
    P = [(0, 2.3), (1.2, 2.3), (2.5, 3.7), (4.4, 3.7), (4.4, 2.3), (6.0, 2.3), (6.0, 1.6), (7.4, 1.6)]; ax.plot([9.6 + a for a, _ in P], [b for _, b in P], color=RED, lw=2.8, zorder=5); [T(ax, 9.6 + a, .5, s, INK, 10) for a, s in ((.6, "G$_1$"), (1.85, "S"), (3.6, "meiosis I"), (5.4, "meiosis II"), (6.9, "gametes"))]
    return save(fig, p)


def chrom(p):
    fig, ax = canvas(8, None, (0, 16), (0, 5.4))
    for k in (-1, 1): tube(ax, [(3.6 + k * .62, 4.7), (3.6 + k * .5, 3.9), (3.6 + k * .24, 3.0), (3.6 + k * .5, 2.1), (3.6 + k * .62, 1.3)], .42, fc=R1, lw=1.1, z=5); ell(ax, (3.6 + k * .42, 3.0), .16, .5, 0, fc=YEL, z=7)
    circ(ax, (3.6, 3.0), .2, fc="black", z=8)
    lab(ax, "centromere", (3.6, 3.0), (5.2, 3.1)); lab(ax, "sister chromatids\n(identical DNA copies)", (4.2, 4.4), (5.2, 4.5)); lab(ax, "kinetochore: protein\ndisc where fibres attach", (3.18, 2.95), (2.6, 2.0)); T(ax, 3.9, .45, "one chromosome after S phase", RED, 11)
    tube(ax, [(11.2, 4.7), (11.3, 3.0), (11.2, 1.3)], .34, fc=R1, lw=1); tube(ax, [(12.0, 4.7), (11.9, 3.0), (12.0, 1.3)], .34, fc=B1, lw=1); T(ax, 11.6, .45, "homologous pair", RED, 11); lab(ax, "from mother", (11.2, 4.1), (10.4, 4.0)); lab(ax, "from father", (12.0, 4.1), (12.9, 4.4)); T(ax, 14.2, 2.6, "same length,\nsame genes,\nmaybe different\nalleles", "#333", 10, b=False); return save(fig, p)


def amit(p):
    fig, ax = canvas(7.6, None, (0, 15.2), (0, 2.6)); 
    ell(ax, (1.7, 1.5), 2.4, 1.7, 0, fc=CY); circ(ax, (1.7, 1.5), .45, fc="#B79AD8"); V(ax, (3.1, 1.5), (3.8, 1.5), INK, 1.6); ell(ax, (5.2, 1.5), 2.6, 1.7, 0, fc=CY); blob(ax, [(4.4, 1.5), (4.7, 1.9), (5.2, 1.62), (5.7, 1.9), (6.0, 1.5), (5.7, 1.1), (5.2, 1.38), (4.7, 1.1)], fc="#B79AD8"); V(ax, (6.7, 1.5), (7.4, 1.5), INK, 1.6)
    blob(ax, [(7.7, 1.5), (8.3, 2.25), (9.3, 1.75), (10.3, 2.25), (10.9, 1.5), (10.3, .75), (9.3, 1.25), (8.3, .75)], fc=CY); [circ(ax, (x, 1.5), .35, fc="#B79AD8") for x in (8.4, 10.2)]; V(ax, (11.1, 1.5), (11.8, 1.5), INK, 1.6); [(circ(ax, (x, 1.5), .75, fc=CY), circ(ax, (x, 1.5), .32, fc="#B79AD8")) for x in (12.8, 14.4)]
    [T(ax, x, .2, s, "#333", 10, b=False) for x, s in ((1.7, "parent cell"), (5.2, "nucleus constricts"), (9.3, "cytoplasm constricts"), (13.6, "two daughter cells"))]; return save(fig, p)


def mitosis(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 9.8)); C = [(2.6, 7.2), (8.6, 7.2), (14.6, 7.2), (2.6, 2.2), (8.6, 2.2), (14.6, 2.2)]
    [cell(ax, c, 1.75, 1.95) for c in C[:4]]
    c = C[0]; circ(ax, c, 1.2, fc=NU, lw=1.6, z=2); circ(ax, (c[0] + .5, c[1] - .4), .28, fc=PURPLE, z=3)
    for f, q in ((R1, [(-.8, .3), (-.3, .7), (.1, .35), (.5, .8)]), (B1, [(-.7, -.4), (-.2, -.1), (.2, .1), (.8, .3)]), (R1, [(-.5, -.8), (0, -.5), (.1, -.9)]), (B1, [(-.95, 0), (-.5, .15), (-.35, -.3)])): wire(ax, [(c[0] + a, c[1] + b) for a, b in q], f, 2.6, z=4)
    aster(ax, (c[0] - .5, c[1] + 1.55), .3); aster(ax, (c[0] + .2, c[1] + 1.6), .3); lab(ax, "centrioles", (c[0] + .3, c[1] + 1.6), (4.4, 9.3)); lab(ax, "nucleolus", (c[0] + .55, c[1] - .45), (4.6, 5.9)); lab(ax, "chromatin\nthreads", (c[0] + .7, c[1] + .3), (4.6, 7.4))
    c = C[1]; circ(ax, c, 1.25, fc=NU, lw=1.6, z=2, ls=":"); aster(ax, (c[0], c[1] + 1.6), .32); aster(ax, (c[0], c[1] - 1.6), .32); X_(ax, (c[0] - .55, c[1] + .45), .95, R1, 30); X_(ax, (c[0] + .5, c[1] + .4), .95, B1, -35); X_(ax, (c[0] - .45, c[1] - .55), .65, B1, -60); X_(ax, (c[0] + .5, c[1] - .5), .65, R1, 50); lab(ax, "membrane\nbreaks up", (c[0] + 1.2, c[1] + .3), (10.6, 8.6)); lab(ax, "condensed\nchromosome", (c[0] + .6, c[1] - .55), (10.6, 6.2))
    c = C[2]; xs = [c[0] - .95, c[0] - .3, c[0] + .35, c[0] + 1.0]; spindle(ax, c, 1.6, xs, 1.45); aster(ax, (c[0], c[1] + 1.6), .32); aster(ax, (c[0], c[1] - 1.6), .32); [X_(ax, (x, c[1]), h, f, 90) for x, h, f in zip(xs, (.55, .6, .6, .5), (R1, B1, R1, B1))]; L(ax, (c[0] - 1.9, c[1]), (c[0] + 1.9, c[1]), c=GREEN, lw=1, ls="--", z=2); lab(ax, "metaphase\nplate", (c[0] + 1.85, c[1]), (17.0, 7.2)); lab(ax, "spindle fibre", (c[0] + .5, c[1] + .8), (16.9, 8.6))
    c = C[3]; xs = [-.8, -.27, .27, .8]; E = [(c[0] + x, c[1] + .75, c[1] - .75) for x in xs]; spindle(ax, c, 1.6, [], 1.45, ends=E); aster(ax, (c[0], c[1] + 1.6), .32); aster(ax, (c[0], c[1] - 1.6), .32); [(V_(ax, (e[0], e[1]), .5, f, True, sp=.16), V_(ax, (e[0], e[2]), .5, f, False, sp=.16)) for e, f in zip(E, (R1, B1, R1, B1))]; lab(ax, "daughter\nchromosomes\n(centromere\nhas split)", (c[0] + .9, c[1] + .5), (4.7, 2.7))
    c = C[4]; blob(ax, [(c[0] - 1.35, c[1] + 1.0), (c[0], c[1] + 2.0), (c[0] + 1.35, c[1] + 1.0), (c[0] + 1.0, c[1]), (c[0] + 1.35, c[1] - 1.0), (c[0], c[1] - 2.0), (c[0] - 1.35, c[1] - 1.0), (c[0] - 1.0, c[1])], fc=CY, z=1, lw=1.8)
    for s in (1, -1): q = (c[0], c[1] + s * 1.05); circ(ax, q, .72, fc=NU, lw=1.6, z=2); circ(ax, (q[0] + .35, q[1] - .25), .16, fc=PURPLE, z=3); [wire(ax, [(q[0] + a, q[1] + b), (q[0] + a + .2, q[1] + b + .22), (q[0] + a + .45, q[1] + b)], f, 2, z=4) for a, b, f in ((-.5, .2, R1), (-.1, .3, B1), (-.5, -.2, B1), (-.2, -.45, R1))]
    lab(ax, "nuclear membrane\nand nucleolus\nreappear", (c[0] + .7, c[1] + 1.1), (10.5, 3.4)); lab(ax, "furrow", (c[0] + 1.0, c[1]), (10.5, 1.8))
    c = C[5]
    for s in (1, -1): q = (c[0], c[1] + s * 1.1); circ(ax, q, 1.0, fc=CY, z=1, lw=1.8); circ(ax, q, .55, fc=NU, z=2, lw=1.4); circ(ax, (q[0] + .2, q[1] - .1), .15, fc=PURPLE, z=3)
    lab(ax, "two identical\n2n cells", (c[0] + .9, c[1] + 1.1), (16.6, 2.2))
    for c, s in zip(C, ("1. EARLY PROPHASE", "LATE PROPHASE", "2. METAPHASE", "3. ANAPHASE", "4. TELOPHASE", "CYTOKINESIS")): T(ax, c[0], c[1] - 2.35, s, RED, 11.5)
    return save(fig, p)


def cyto(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.2)); T(ax, 4.2, 4.95, "ANIMAL CELL: furrow from outside to centre", BLUE, 11); T(ax, 13.6, 4.95, "PLANT CELL: plate from centre to outside", BLUE, 11)
    blob(ax, [(.6, 2.5), (1.4, 3.5), (2.3, 2.95), (3.2, 3.5), (4.0, 2.5), (3.2, 1.5), (2.3, 2.05), (1.4, 1.5)], fc=CY); [circ(ax, (x, 2.5), .42, fc="#C9B3E0") for x in (1.4, 3.2)]; L(ax, (2.3, 2.1), (2.3, 2.9), c=RED, lw=2.4, z=6); lab(ax, "contractile ring\nof microfilaments", (2.3, 2.3), (2.3, .7), ha="center"); lab(ax, "cleavage furrow", (2.3, 3.0), (2.6, 3.9), ha="center"); V(ax, (4.3, 2.5), (5.1, 2.5), INK, 1.8); [(circ(ax, (x, 2.5), .85, fc=CY), circ(ax, (x, 2.5), .38, fc="#C9B3E0")) for x in (6.1, 7.9)]; T(ax, 7.0, .9, "daughter cells", INK, 10, b=False)
    for x, k in ((10.0, 0), (13.6, 1)): rect(ax, x, 1.4, 2.8, 2.2, fc="#E6F4D9", lw=2.6, ec="#4E7A2E"); [circ(ax, (x + a, 2.5), .42, fc="#C9B3E0", z=5) for a in (.65, 2.15)]
    [circ(ax, (11.4, y), .1, fc="#F4C24B", lw=.7, z=6) for y in np.arange(1.95, 3.15, .24)]; L(ax, (15.0, 1.4), (15.0, 3.6), c="#4E7A2E", lw=2.6, z=6); L(ax, (15.0, 1.45), (15.0, 3.55), c="#F4C24B", lw=1, z=6.5); V(ax, (12.95, 2.5), (13.45, 2.5), INK, 1.8); lab(ax, "vesicles from Golgi\nform the cell plate", (11.4, 2.0), (11.3, .7), ha="center"); lab(ax, "cell plate = middle lamella,\nwith new wall on each side", (15.0, 1.7), (15.2, .7), ha="center"); L(ax, (9.0, .4), (9.0, 4.4), c=GREY, lw=.8, ls=":"); return save(fig, p)


def pro1(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (.7, 8.0)); X = [1.9, 5.7, 9.5, 13.3, 17.1]
    for x in X: circ(ax, (x, 5.7), 1.45, fc=NU, lw=1.8)
    x = X[0]; [wire(ax, [(x + a, 4.45 + .05), (x + b, 5.4), (x + d, 6.3), (x + e, 5.7)], f, 2, z=4) for a, b, d, e, f in ((-.1, -1.0, -.6, -.3, R1), (0, -.3, .1, .4, B1), (.1, .7, .8, .3, R1), (.2, 1.1, 1.0, .7, B1))]
    x = X[1]; wire(ax, [(x - 1, 5.4), (x - .3, 6.4), (x + .3, 5.6), (x + 1.1, 6.1)], R1, 2.6, z=4); wire(ax, [(x - 1, 5.2), (x - .28, 6.18), (x + .3, 5.36), (x + 1.1, 5.4)], B1, 2.6, z=4); [L(ax, (x + a, y), (x + a, y + .22), lw=1, z=5) for a, y in ((-.8, 5.45), (-.6, 5.8), (-.4, 6.05), (-.1, 6.0), (.1, 5.65), (.3, 5.36))]
    x = X[2]
    for o, f in ((-.27, R1), (-.1, R1), (.1, B1), (.27, B1)): tube(ax, [(x + o, 6.8), (x + o * .8, 5.7), (x + o, 4.6)], .15, fc=f, z=5, lw=.8)
    [circ(ax, (x, y), .12, fc="#F4C24B", z=8) for y in (6.3, 5.1)]
    def biv(x, y, s, cy): 
        tube(ax, [(x - .55, y + s), (x - .5, y), (x - .55, y - s)], .16, fc=R1, z=5, lw=.8); tube(ax, [(x + .55, y + s), (x + .5, y), (x + .55, y - s)], .16, fc=B1, z=5, lw=.8)
        P = [(x - .33, y + s), (x - .2, y + .3), (x, y + cy), (x + .2, y + cy - .35), (x + .33, y - s)]; Q = [(x + .33, y + s), (x + .2, y + .3), (x, y + cy), (x - .2, y + cy - .35), (x - .33, y - s)]; tube(ax, P[:3], .16, fc=R1, z=6, lw=.8); tube(ax, P[2:], .16, fc=B1, z=6, lw=.8) if 0 else tube(ax, P[2:], .16, fc=R1, z=6, lw=.8); tube(ax, Q[:3], .16, fc=B1, z=5.5, lw=.8); tube(ax, Q[2:], .16, fc=B1, z=5.5, lw=.8); circ(ax, (x - .45, y + .15), .09, fc="black", z=9); circ(ax, (x + .45, y + .15), .09, fc="black", z=9)
    biv(X[3], 5.7, 1.05, -.1); biv(X[4], 5.7, .85, -.55)
    lab(ax, "chiasma (X)", (X[3], 5.6), (14.0, 7.5), ha="center"); lab(ax, "chiasma moved\nto the end", (X[4], 5.15), (16.6, 7.45), ha="center"); lab(ax, "synaptonemal\ncomplex", (X[1] - .4, 6.15), (5.2, 7.5), ha="center"); lab(ax, "recombination\nnodule", (X[2], 6.3), (9.7, 7.5), ha="center")
    for x, a, b in zip(X, ("LEPTOTENE", "ZYGOTENE", "PACHYTENE", "DIPLOTENE", "DIAKINESIS"), ("chromosomes appear\nas long threads;\nbouquet stage", "SYNAPSIS: homologous\nchromosomes pair;\nbivalent forms", "four chromatids clear\n(tetrad);\nCROSSING OVER", "complex dissolves;\nhomologues repel;\nCHIASMATA seen", "TERMINALISATION;\nnucleolus and nuclear\nmembrane vanish")): T(ax, x, 3.8, a, RED, 11.5); T(ax, x, 2.75, b, "#333", 10, b=False)
    V(ax, (1, 1.6), (18, 1.6), INK, 1.8); T(ax, 9.5, 1.15, "order of the stages: Lazy Zebra Pushes Down Daisies", BLUE, 11); return save(fig, p)


def cross(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.2)); X = (2.2, 6.8, 11.4, 16.0)
    def bar(x, y0, y1, f, z=5): rect(ax, x - .15, y0, .3, y1 - y0, fc=f, z=z, lw=.9)
    G = lambda x, y, s, c="white": T(ax, x, y, s, c, 9.5, zorder=9)
    for j, x in enumerate(X[:1] + X[3:]):
        for k, (o, f) in enumerate(((-.75, R1), (-.35, R1), (.35, B1), (.75, B1))):
            bar(x + o, 1.4, 4.6, f)
            if j and k in (1, 2): bar(x + o, 1.4, 2.3, B1 if k == 1 else R1, 6)
            cap = k < 2; G(x + o, 4.2, "A" if cap else "a"); G(x + o, 1.75, ("B" if cap else "b") if not (j and k in (1, 2)) else ("b" if cap else "B"))
        for o in (-.55, .55): circ(ax, (x + o, 3.4), .13, fc="black", z=9); L(ax, (x + o - .2, 3.4), (x + o + .2, 3.4), lw=2, z=8)
    x = X[1]
    for o, f in ((-.75, R1), (.75, B1)): bar(x + o, 1.4, 4.6, f)
    for o, f in ((-.35, R1), (.35, B1)): bar(x + o, 2.5, 4.6, f); bar(x + o, 1.4, 2.25, f)
    T(ax, x, 2.37, "✂", RED, 14) if 0 else L(ax, (x - .7, 2.37), (x + .7, 2.37), c=RED, lw=1.8, ls=":", z=9); x = X[2]
    for o, f in ((-.75, R1), (.75, B1)): bar(x + o, 1.4, 4.6, f)
    bar(x - .35, 2.6, 4.6, R1); bar(x + .35, 2.6, 4.6, B1); tube(ax, [(x - .35, 2.65), (x, 2.3), (x + .3, 1.4)], .3, fc=R1, z=6); tube(ax, [(x + .35, 2.65), (x, 2.3), (x - .3, 1.4)], .3, fc=B1, z=5.5)
    for a, s in zip(X, ("1. tetrad: 4 chromatids", "2. non-sister\nchromatids break", "3. pieces exchange\nand join (chiasma)", "4. two new\ncombinations: Ab, aB")): T(ax, a, .7, s, INK, 10.5)
    [V(ax, (a + 1.4, 3), (a + 2.9, 3), INK, 1.8) for a in (2.3, 6.9, 11.5)]; return save(fig, p)


def mei1(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7.1)); C = [(2.6, 3.2), (8.4, 3.2), (14.6, 3.2)]; [cell(ax, c, 1.9, 2.1) for c in C[:2]]
    c = C[0]; E = [(c[0] + x, c[1] + .38, c[1] - .38) for x in (-.65, .75)]; spindle(ax, c, 1.75, [], 1.6, ends=E); aster(ax, (c[0], c[1] + 1.75), .32); aster(ax, (c[0], c[1] - 1.75), .32); L(ax, (c[0] - 2.0, c[1]), (c[0] + 2.0, c[1]), c=GREEN, lw=1, ls="--", z=2)
    X_(ax, (c[0] - .65, c[1] + .38), 1.1, R1, 90, tip=(B1, None)); X_(ax, (c[0] - .65, c[1] - .38), 1.1, B1, 90, tip=(None, R1)); X_(ax, (c[0] + .75, c[1] + .38), .8, B1, 90); X_(ax, (c[0] + .75, c[1] - .38), .8, R1, 90); lab(ax, "bivalents (tetrads) in\nTWO rows on the plate", (c[0] + 1.1, c[1] + .4), (2.9, 6.1), ha="center")
    c = C[1]; E = [(c[0] + x, c[1] + .95, c[1] - .95) for x in (-.6, .65)]; spindle(ax, c, 1.75, [], 1.6, ends=E); aster(ax, (c[0], c[1] + 1.75), .32); aster(ax, (c[0], c[1] - 1.75), .32)
    X_(ax, (c[0] - .6, c[1] + .95), 1.0, R1, 90, tip=(B1, None)); X_(ax, (c[0] - .6, c[1] - .95), 1.0, B1, 90, tip=(None, R1)); X_(ax, (c[0] + .65, c[1] + .95), .75, B1, 90); X_(ax, (c[0] + .65, c[1] - .95), .75, R1, 90); lab(ax, "whole chromosomes\nseparate; sister chromatids\nstay together", (c[0] + 1.0, c[1] + .95), (8.9, 6.3), ha="center"); lab(ax, "centromere\ndoes not split", (c[0] + .65, c[1] - .95), (10.6, 1.9))
    c = C[2]
    for s, (f1, t1, f2) in ((1, (R1, (B1, None), B1)), (-1, (B1, (None, R1), R1))): q = (c[0], c[1] + s * 1.1); circ(ax, q, 1.02, fc=CY, z=1, lw=1.8); circ(ax, q, .72, fc=NU, z=2, lw=1.4); X_(ax, (q[0] - .25, q[1] + .05), .85, f1, 60, w=.13, tip=t1); X_(ax, (q[0] + .3, q[1] - .1), .55, f2, 100, w=.13)
    lab(ax, "two haploid cells (n);\neach chromosome still\nhas two chromatids", (c[0] + .9, c[1] + .9), (16.3, 3.2)); [T(ax, a[0], .5, s, RED, 11.5) for a, s in zip(C, ("METAPHASE I", "ANAPHASE I", "TELOPHASE I + CYTOKINESIS"))]; return save(fig, p)


def mei2(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 7.4)); X = (1.9, 6.0, 10.1, 14.5)
    for row, (f1, t1, f2) in ((5.4, (R1, (B1, None), B1)), (2.2, (B1, (None, R1), R1))):
        g1 = B1 if t1[0] else R1
        for x in X[:3]: cell(ax, (x, row), 1.25, 1.4); aster(ax, (x, row + 1.15), .26); aster(ax, (x, row - 1.15), .26)
        x = X[0]; circ(ax, (x, row), .82, fc=NU, z=2, ls=":", lw=1.4); X_(ax, (x - .3, row + .05), .9, f1, 20, w=.14, tip=t1); X_(ax, (x + .35, row), .6, f2, -30, w=.14)
        x = X[1]; spindle(ax, (x, row), 1.15, [x - .45, x + .55], .95); X_(ax, (x - .45, row), .85, f1, 90, w=.14, tip=t1); X_(ax, (x + .55, row), .6, f2, 90, w=.14); L(ax, (x - 1.3, row), (x + 1.3, row), c=GREEN, lw=1, ls="--", z=2)
        x = X[2]; spindle(ax, (x, row), 1.15, [], .95, ends=[(x - .4, row + .55, row - .55), (x + .4, row + .55, row - .55)]); a, b = (g1, None) if t1[0] else (None, g1); V_(ax, (x - .4, row + .55), .48, f1, True, tip=a, sp=.17); V_(ax, (x - .4, row - .55), .48, f1, False, tip=b, sp=.17); V_(ax, (x + .4, row + .55), .36, f2, True, sp=.14); V_(ax, (x + .4, row - .55), .36, f2, False, sp=.14)
        x = X[3]
        for s, tp in ((1, a), (-1, b)): q = (x, row + s * .77); circ(ax, q, .74, fc=CY, z=1, lw=1.6); circ(ax, q, .52, fc=NU, z=2, lw=1.2); V_(ax, (q[0] - .18, q[1] + .28), .5, f1, True, w=.12, tip=tp, sp=.13); V_(ax, (q[0] + .22, q[1] + .22), .34, f2, True, w=.12, sp=.11)
        [V(ax, (x + 1.45, row), (x + 2.6, row), INK, 1.7) for x in X[:2]]; V(ax, (X[2] + 1.45, row), (X[3] - 1.0, row), INK, 1.7)
    T(ax, 17.3, 3.8, "FOUR haploid\ncells, all\ngenetically\ndifferent", BLUE, 11); [T(ax, x, .4, s, RED, 11.5) for x, s in zip(X, ("PROPHASE II", "METAPHASE II", "ANAPHASE II", "TELOPHASE II"))]; lab(ax, "single row", (X[1] + 1.2, 5.4), (8.1, 7.1), ha="center"); lab(ax, "centromere splits", (X[2] + .4, 5.95), (12.4, 7.1), ha="center"); return save(fig, p)


def comp(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 6.6)); B = lambda x, y, s, f, r=.62: (circ(ax, (x, y), r, fc=f), T(ax, x, y, s, INK, 12))
    T(ax, 3.8, 6.3, "MITOSIS", RED, 13); B(3.8, 5.0, "2n", LB, .75); [(V(ax, (3.8 + s * .4, 4.3), (3.8 + s * 1.5, 2.9), INK, 1.8), B(3.8 + s * 1.7, 2.2, "2n", LB, .7)) for s in (-1, 1)]; T(ax, 3.8, .7, "1 division: 2 cells, same as the parent\n(growth, repair, asexual reproduction)", INK, 10.5)
    T(ax, 12.6, 6.3, "MEIOSIS", RED, 13); B(12.6, 5.3, "2n", LB, .7)
    for s in (-1, 1): V(ax, (12.6 + s * .4, 4.7), (12.6 + s * 1.7, 4.1), INK, 1.8); B(12.6 + s * 2.1, 3.7, "n", LY, .58); [(V(ax, (12.6 + s * 2.1 + t * .25, 3.1), (12.6 + s * 2.1 + t * .8, 2.45), INK, 1.8), B(12.6 + s * 2.1 + t * .95, 1.95, "n", LY, .5)) for t in (-1, 1)]
    T(ax, 16.2, 4.9, "meiosis I\n(reduction)", BLUE, 10.5); T(ax, 16.6, 3.0, "meiosis II\n(equational)", BLUE, 10.5); T(ax, 12.6, .7, "2 divisions: 4 cells, half the number, all different\n(gametes, spores)", INK, 10.5); L(ax, (7.8, .4), (7.8, 6.4), c=GREY, lw=.8, ls=":"); return save(fig, p)


ALL = dict(cycle=cycle, dnac=dnac, chrom=chrom, amit=amit, mitosis=mitosis, cyto=cyto, pro1=pro1, cross=cross, mei1=mei1, mei2=mei2, comp=comp)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
