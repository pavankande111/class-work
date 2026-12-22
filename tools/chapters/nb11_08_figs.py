"""Figures: Biology XI Ch 8 Plant Tissues and Anatomy"""
from bf import *
XY, PH, CAMB, SCL, PAR, COL = "#E58A7B", "#8FB8E0", "#F4C24B", "#C97B63", "#E6F2D3", "#A9D08E"; XE, SE = "#8E2F22", "#5B2C1E"


def ves(ax, c, r, z=6): circ(ax, c, r, fc="white", ec=XE, lw=2.2, z=z)


def loc(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 6.2)); 
    pack(ax, lambda x, y: ((x - 2.2) / 2.0)**2 + ((y - 3.5) / 1.9)**2 < 1, (0, 5, 1, 6), .95, fc="#F4E3C8", ec=INK, lw=1.3, rnd=False, shrink=.99, jit=.1, thick=(.52, "#8E6FB5")); T(ax, 2.2, .9, "MERISTEM CELLS", RED, 11); T(ax, 2.2, .35, "thin wall, dense cytoplasm,\nbig nucleus, no gaps" if 0 else "", INK, 9); lab(ax, "large\nnucleus", (3.1, 4.2), (4.6, 5.2)); lab(ax, "thin wall,\nno gaps", (3.75, 3.1), (4.9, 1.9))
    x = 8.8; blob(ax, [(x - .55, 1), (x - .5, 3.4), (x - .45, 5.0), (x, 5.8), (x + .45, 5.0), (x + .5, 3.4), (x + .55, 1)], fc="#CFE5B5"); blob(ax, [(x - .4, 5.1), (x, 5.75), (x + .4, 5.1), (x, 5.0)], fc=RED, z=4)
    for y in (4.3, 2.9): leaf(ax, (x + .5, y), 35, 1.7, .6); leaf(ax, (x - .5, y), 145, 1.7, .6); rect(ax, x - .48, y - .3, .96, .2, fc=PURPLE, z=4)
    for s in (-1, 1): rect(ax, x + s * .38 - .06, 1.1, .12, 1.4, fc=BLUE, z=4)
    lab(ax, "apical meristem\n(length)", (x + .2, 5.4), (10.2, 5.7)); lab(ax, "intercalary meristem\n(base of node; grasses)", (x + .4, 2.7), (10.4, 2.5)); lab(ax, "lateral meristem\n(girth)", (x + .4, 1.5), (10.4, 1.3)); T(ax, x, .5, "SHOOT", RED, 11)
    x = 14.8; blob(ax, [(x - .55, 5.6), (x - .5, 3.4), (x - .45, 2.0), (x, 1.15), (x + .45, 2.0), (x + .5, 3.4), (x + .55, 5.6)], fc="#F3E6C6"); blob(ax, [(x - .5, 2.0), (x, 1.85), (x + .5, 2.0), (x + .3, 1.3), (x, 1.0), (x - .3, 1.3)], fc="#C9A66B", z=5); blob(ax, [(x - .36, 2.0), (x, 2.45), (x + .36, 2.0), (x, 1.75)], fc=RED, z=4)
    [wire(ax, [(x + s * .5, y), (x + s * 1.0, y + .08), (x + s * 1.3, y - .05)], "#9C8350", 1) for s in (-1, 1) for y in (3.2, 3.5, 3.8, 4.1)]; lab(ax, "root apical\nmeristem (behind\nthe cap)", (x + .2, 2.2), (15.7, 2.6)); lab(ax, "root cap", (x + .2, 1.4), (15.7, 1.2)); T(ax, x, .5, "ROOT", RED, 11); return save(fig, p)


def simple(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.6)); I = lambda cx: (lambda x, y: ((x - cx) / 1.7)**2 + ((y - 4.6) / 1.5)**2 < 1)
    pack(ax, I(2.2), (0, 4.5, 2.9, 6.3), .85, fc="#DDF0C5", ec="#4E7A2E", lw=1.2, shrink=.98, jit=.14, thick=(.86, "#F4FAE8")); [circ(ax, c, .1, fc=PURPLE, z=6) for c in ((1.9, 4.8), (2.8, 4.1), (2.7, 5.4), (1.3, 4.0))]
    for x, c in ((8.0, 1),): pack(ax, I(x), (5.8, 10.2, 2.9, 6.3), .85, fc="#5E9A3E", ec="#3C6B24", lw=1.2, shrink=1.0, jit=.12, rnd=False, thick=(.0, "white")); 
    from scipy.spatial import Voronoi
    P = pack(ax, I(8.0), (5.8, 10.2, 2.9, 6.3), .85, fc="#F4FAE8", ec="#3C6B24", lw=.8, shrink=.95, jit=.12, rnd=True, z=5); [circ(ax, (a + .1, b), .1, fc=PURPLE, z=6) for a, b in P[::3]]
    pack(ax, I(13.6), (11.6, 15.6, 2.9, 6.3), .8, fc="#D98A74", ec=SE, lw=1.1, shrink=1.0, jit=.12, rnd=False, thick=(.34, "white"))
    for x, y in ((16.6, 3.2),): blob(ax, [(x - .28, y - .0), (x - .22, y + 1.5), (x, y + 3.0), (x + .22, y + 1.5), (x + .28, y), (x, y - .15)], fc="#D98A74") if 0 else None
    tube(ax, [(16.4, 3.1), (16.45, 4.6), (16.4, 6.2)], .34, fc="#D98A74", taper=(.08, .08)) if 0 else poly(ax, [(16.4, 2.9), (16.65, 4.0), (16.65, 5.2), (16.4, 6.3), (16.15, 5.2), (16.15, 4.0)], fc="#D98A74"); L(ax, (16.4, 3.3), (16.4, 5.9), c="white", lw=2, z=6)
    pack(ax, lambda x, y: (x - 17.6)**2 + (y - 4.6)**2 < .28, (17, 18.2, 4, 5.3), 1.0, fc="#D98A74", ec=SE, shrink=1.0, rnd=False, thick=(.25, "white"))
    lab(ax, "air space", (2.62, 4.62), (3.4, 2.75)); lab(ax, "thick corner", (8.86, 3.62), (9.3, 2.75)); lab(ax, "small lumen", (13.3, 4.5), (12.9, 2.75), ha="center"); T(ax, 16.4, 2.6, "fibre", INK, 10, b=False); T(ax, 17.6, 3.7, "sclereid", INK, 10, b=False)
    for x, a, b in ((2.2, "PARENCHYMA", "living; thin wall;\nair spaces; food store,\nphotosynthesis"), (8.0, "COLLENCHYMA", "living; corners thick;\nstrong but bends;\nyoung stem, petiole"), (14.8, "SCLERENCHYMA", "dead; lignin all round;\nhard support;\nfibres and sclereids")): T(ax, x, 1.95, a, RED, 11.5); T(ax, x, .9, b, "#333", 10, b=False)
    return save(fig, p)


def xylem(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7)); W = "#F6D9A8"
    x = 1.6; poly(ax, [(x, 1.4), (x + .45, 2.3), (x + .45, 5.3), (x, 6.2), (x - .45, 5.3), (x - .45, 2.3)], fc=W); [circ(ax, (x + a, y), .11, fc="white", lw=1, z=5) for y in np.arange(2.4, 5.4, .4) for a in (-.2, .2)]
    x = 4.6; rect(ax, x - .6, 1.4, 1.2, 4.8, fc=W); [ell(ax, (x, y), 1.2, .32, 0, fc="white", z=5) for y in (6.2, 3.8, 1.4)]; [L(ax, (x - .6, y), (x + .6, y), c=XE, lw=1.4, z=4) for y in np.arange(1.8, 6.0, .28) if abs(y - 3.8) > .2]
    x = 7.6; poly(ax, [(x, 1.2), (x + .2, 2.6), (x + .2, 5.0), (x, 6.4), (x - .2, 5.0), (x - .2, 2.6)], fc=SCL); L(ax, (x, 1.9), (x, 5.7), c="white", lw=1.6, z=5)
    x = 10.4; [(rect(ax, x - .5, y, 1.0, 1.1, fc=PAR), circ(ax, (x + .1, y + .55), .17, fc=PURPLE, z=5)) for y in (1.6, 2.7, 3.8, 4.9)]
    for x, a, b in ((1.6, "TRACHEID", "dead; pointed ends;\nno holes at the ends"), (4.6, "VESSEL", "dead; open pipe;\nperforated ends"), (7.6, "FIBRE", "dead;\nsupport"), (10.4, "PARENCHYMA", "only living part;\nstores food")): T(ax, x, .75 if "\n" not in a else .75, a, RED, 10.5); T(ax, x, -.15, b, "#333", 9.5, b=False)
    X = [12.8, 14.15, 15.5, 16.85, 18.2]; ax.set_ylim(-.8, 7)
    for x, s in zip(X, ("annular", "spiral", "scalari-\nform", "reticu-\nlate", "pitted")): rect(ax, x - .36, 2.0, .72, 3.6, fc=W, lw=1.2); T(ax, x, 1.45, s, INK, 9.5)
    [ell(ax, (X[0], y), .72, .16, 0, fc="none", ec=XE, lw=2, z=5) for y in np.arange(2.3, 5.5, .5)]; t = np.linspace(0, 7 * 2 * np.pi, 300); ax.plot(X[1] + .34 * np.sin(t), 2.05 + t / t[-1] * 3.5, color=XE, lw=1.8, zorder=5); [L(ax, (X[2] - .32, y), (X[2] + .32, y), c=XE, lw=2.6, z=5) for y in np.arange(2.2, 5.6, .24)]
    rs = np.random.RandomState(2); pack(ax, lambda x, y: X[3] - .2 < x < X[3] + .2 and 2.1 < y < 5.5, (X[3] - .3, X[3] + .3, 2.1, 5.5), .3, fc="#FFF3DC", ec=XE, lw=1.6, shrink=.95, z=5); [circ(ax, (X[4] + a, y), .1, fc="white", ec=XE, lw=1.3, z=5) for y in np.arange(2.25, 5.5, .32) for a in (-.2, .05, .26) if a < .3]
    T(ax, 15.5, 6.5, "THICKENING OF THE WALL", BLUE, 11); T(ax, 13.5, 5.95, "protoxylem", GREEN, 10); T(ax, 17.4, 5.95, "metaxylem", GREEN, 10); T(ax, 15.5, .3, "pitted = most advanced", "#333", 10, b=False); return save(fig, p)


def phloem(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 6.8)); x = 3.4
    for y0, y1 in ((.7, 3.4), (3.4, 6.1)): rect(ax, x - .8, y0, 1.6, y1 - y0, fc="#FFF6DF", lw=1.8); wire(ax, [(x - .7, y0 + .15), (x - .55, (y0 + y1) / 2), (x - .7, y1 - .15)], ORANGE, 3); wire(ax, [(x + .7, y0 + .15), (x + .55, (y0 + y1) / 2), (x + .7, y1 - .15)], ORANGE, 3)
    for y in (.7, 3.4, 6.1): [rect(ax, x - .8 + k * .32, y - .1, .2, .2, fc=BRN, lw=.6, z=6) for k in range(5)]
    for y0, y1 in ((.8, 3.3), (3.5, 6.0)): poly(ax, [(x + .8, y0), (x + 1.5, y0 + .35), (x + 1.5, y1 - .35), (x + .8, y1)], fc="#F3C9C9"); ell(ax, (x + 1.15, (y0 + y1) / 2), .4, .7, 0, fc=PURPLE, z=5)
    [(rect(ax, x - 1.9, y, 1.1, 1.75, fc=PAR), circ(ax, (x - 1.3, y + .9), .2, fc=PURPLE, z=5)) for y in (.75, 2.5, 4.25)]
    V(ax, (x, 5.5), (x, 4.1), BLUE, 2.4); V(ax, (x, 2.9), (x, 1.4), BLUE, 2.4); T(ax, x + .02, 4.9, "", BLUE)
    lab(ax, "sieve plate (pores)", (x + .5, 3.4), (5.7, 3.4)); lab(ax, "sieve tube element: living,\nbut NO nucleus when mature", (x + .3, 5.6), (5.7, 5.9)); lab(ax, "companion cell: dense\ncytoplasm + nucleus;\ncontrols the sieve tube", (x + 1.3, 4.4), (5.7, 4.65)); lab(ax, "phloem parenchyma:\nstores food, latex, resin", (x - 1.3, 1.3), (5.7, .7), ha="left") ; T(ax, x, .15, "LONG SECTION", RED, 11)
    c = (14.2, 3.7); I = lambda a, b: ((a - 14.2) / 2.3)**2 + ((b - 3.7) / 2.0)**2 < 1; pack(ax, I, (11.8, 16.6, 1.6, 5.8), .95, fc="#FFF6DF", ec=INK, lw=1.3, rnd=False, shrink=1, jit=.12, seed=5)
    for q in ((13.5, 3.9), (15.0, 3.2), (14.4, 4.95)): circ(ax, q, .5, fc="#FFF6DF", z=5, lw=1.4); [circ(ax, (q[0] + a, q[1] + b), .07, fc=BRN, lw=.4, z=6) for a in (-.24, 0, .24) for b in (-.24, 0, .24)]; poly(ax, [(q[0] + .42, q[1] + .3), (q[0] + .8, q[1] + .35), (q[0] + .75, q[1] - .1), (q[0] + .5, q[1])], fc="#F3C9C9", z=6); circ(ax, (q[0] + .64, q[1] + .17), .09, fc=PURPLE, z=7)
    T(ax, 14.2, .95, "CROSS SECTION", RED, 11); return save(fig, p)


def stoma(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (-.7, 6.6)); 
    pack(ax, lambda x, y: ((x - 3.2) / 3.0)**2 + ((y - 3.4) / 2.3)**2 < 1 and ((x - 3.2) / 1.1)**2 + ((y - 3.4) / 1.35)**2 > 1, (0, 6.4, 1, 5.8), 1.3, fc="#EFF6E1", ec="#4E6B3A", lw=1.3, rnd=False, shrink=.99, jit=.2)
    c = (3.2, 3.4); ell(ax, c, 2.7, 3.1, 0, fc="#D5E8B8", z=3.5); ell(ax, c, .5, 1.5, 0, fc="#333", z=6)
    for s in (-1, 1): blob(ax, [(3.2, 4.7), (3.2 + s * .75, 4.3), (3.2 + s * .95, 3.4), (3.2 + s * .75, 2.5), (3.2, 2.1), (3.2 + s * .18, 2.7), (3.2 + s * .3, 3.4), (3.2 + s * .18, 4.1)], fc="#7DB454", z=5); wire(ax, [(3.2 + s * .06, 4.35), (3.2 + s * .28, 3.4), (3.2 + s * .06, 2.45)], DG, 4, z=7); [circ(ax, (3.2 + s * a, y), .11, fc=DG, lw=.5, z=7) for a, y in ((.6, 4.1), (.72, 3.75), (.55, 2.75), (.72, 3.05))]; circ(ax, (3.2 + s * .62, 3.4), .14, fc=PURPLE, z=7)
    lab(ax, "thick inner wall", (3.45, 3.7), (6.3, 4.7)); lab(ax, "guard cell with\nchloroplasts", (4.0, 3.0), (6.3, 2.0)); lab(ax, "subsidiary cell", (4.45, 3.5), (6.4, 3.4)); lab(ax, "pore (stoma)", (3.2, 3.2), (5.6, .7)); T(ax, 3.4, -.3, "DICOT: kidney (bean) shaped", RED, 11)
    pack(ax, lambda x, y: ((x - 11.8) / 2.6)**2 + ((y - 3.4) / 2.3)**2 < 1 and not (abs(x - 11.8) < 1.0 and abs(y - 3.4) < 1.5), (9, 14.6, 1, 5.8), 1.3, fc="#EFF6E1", ec="#4E6B3A", lw=1.3, rnd=False, shrink=.99, jit=.1, seed=8); x = 11.8
    poly(ax, [(x, 5.0), (x + 1.1, 4.0), (x + 1.1, 2.8), (x, 1.8), (x - 1.1, 2.8), (x - 1.1, 4.0)], fc="#D5E8B8", z=4); ell(ax, (x, 3.4), .3, 1.3, 0, fc="#333", z=6)
    for s in (-1, 1): blob(ax, [(x, 4.9), (x + s * .5, 4.8), (x + s * .5, 4.3), (x + s * .3, 3.9), (x + s * .3, 2.9), (x + s * .5, 2.5), (x + s * .5, 2.0), (x, 1.9), (x + s * .05, 2.5), (x + s * .12, 3.4), (x + s * .05, 4.3)], fc="#7DB454", z=5); L(ax, (x + s * .15, 2.8), (x + s * .15, 4.0), c=DG, lw=3.5, z=7); [circ(ax, (x + s * .28, y), .1, fc=DG, lw=.5, z=7) for y in (4.6, 2.2)]
    lab(ax, "guard cell", (x + .4, 4.5), (14.0, 5.3)); lab(ax, "subsidiary cell", (x + .9, 3.4), (15.0, 3.6)); T(ax, 11.8, -.3, "GRASS: dumb-bell shaped", RED, 11); return save(fig, p)


def bundles(p):
    from matplotlib.patches import Wedge
    fig, ax = canvas(9, None, (0, 18), (-.4, 7.9)); W = lambda c, r, a, b, f, w=None, z=3: ax.add_patch(Wedge(c, r, a, b, width=w, fc=f, ec=INK, lw=1.3, zorder=z))
    def coll(cx, cy, op, bi=False):
        poly(ax, [(cx - .75, cy), (cx + .75, cy), (cx + .3, cy - 1.3), (cx - .3, cy - 1.3)], fc=XY); [ves(ax, (cx + a, cy - b), r) for a, b, r in ((-.4, .32, .18), (.4, .32, .18), (0, .75, .12), (0, 1.08, .09))]
        y = cy
        if op: rect(ax, cx - .78, cy, 1.56, .24, fc=CAMB); y += .24
        blob(ax, [(cx - .78, y), (cx - .6, y + .7), (cx, y + .95), (cx + .6, y + .7), (cx + .78, y), (cx, y - .02)], fc=PH, z=4)
        if bi: rect(ax, cx - .34, cy - 1.54, .68, .24, fc=CAMB); blob(ax, [(cx - .36, cy - 1.54), (cx + .36, cy - 1.54), (cx + .25, cy - 2.1), (cx - .25, cy - 2.1)], fc=PH, z=4)
    circ(ax, (1.7, 5.6), 1.35, fc="#F7F3E3"); 
    for k in range(4): a = 90 * k; W((1.7, 5.6), 1.15, a - 17, a + 17, XY); circ(ax, pt((1.7, 5.6), .92, a), .1, fc="white", ec=XE, lw=1.6, z=6); circ(ax, pt((1.7, 5.6), .55, a), .15, fc="white", ec=XE, lw=1.6, z=6); circ(ax, pt((1.7, 5.6), .85, a + 45), .28, fc=PH, z=4)
    coll(5.6, 5.4, False); coll(9.4, 5.4, True); coll(13.2, 6.0, True, True)
    for x, a, b in ((3.6, PH, XY), (9.4, XY, PH)): circ(ax, (x, 1.45), 1.0, fc=a); circ(ax, (x, 1.45), .55, fc=b, z=4)
    [ves(ax, pt((3.6, 1.45), .28, a), .12) for a in (0, 120, 240)]; [ves(ax, pt((9.4, 1.45), .77, a), .12) for a in range(0, 360, 60)]
    for x, y, s, t in ((1.7, 3.7, "RADIAL", "roots"), (5.6, 3.4, "COLLATERAL\nCLOSED", "monocot stem"), (9.4, 3.4, "COLLATERAL\nOPEN", "dicot stem"), (13.2, 3.1, "BICOLLATERAL\nOPEN", "Cucurbita family"), (3.6, .1, "HADROCENTRIC (amphicribral)", "phloem round xylem; ferns"), (9.4, .1, "LEPTOCENTRIC (amphivasal)", "xylem round phloem; Dracaena")): T(ax, x, y, s, RED, 10.5); T(ax, x, y - (.75 if "\n" in s else .45), t, "#333", 10, b=False)
    for y, f, s in ((2.6, XY, "xylem"), (1.9, PH, "phloem"), (1.2, CAMB, "cambium")): rect(ax, 14.0, y - .98, .5, .36, fc=f); T(ax, 14.8, y - .8, s, INK, 11, ha="left")
    lab(ax, "phloem", (13.5, 6.7), (15.0, 7.1)); lab(ax, "xylem", (13.6, 5.6), (15.0, 5.7)); lab(ax, "inner phloem", (13.3, 4.2), (15.0, 4.6)); return save(fig, p)


def roots(p, mono=False):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 9.4)); c = (5.0, 4.7); R = 3.9; st = 1.75 if mono else 1.45
    for a in range(0, 360, 12): q = pt(c, R, a); e = pt(c, R + .55 + .12 * (a % 5), a + 2); tube(ax, [q, pt(c, R + .3, a + 1), e], .13, fc="#F3E6C6", lw=.8, z=2)
    ringc(ax, c, R - .24, R, 0, 360, 64, fc="#F3E6C6", ec="#7A5A1E"); ringc(ax, c, R - .5, R - .24, 0, 360, 56, fc="#D9C48F", ec="#7A5A1E")
    pack(ax, lambda x, y: st + .42 < np.hypot(x - c[0], y - c[1]) < R - .5, (c[0] - R, c[0] + R, c[1] - R, c[1] + R), .42, fc=["#F7F1DD", "#FBF6E8"], ec="#8A7A50", lw=.8, shrink=.97, jit=.16)
    E = ringc(ax, c, st, st + .27, 0, 360, 44 if not mono else 52, fc="#F1B27A", ec="#7A3E12", lw=1.0, z=4); n = 44 if not mono else 52
    [L(ax, pt(c, st + .04, 360 / n * k), pt(c, st + .23, 360 / n * k), c="#7A1F12", lw=2.6, z=5) for k in range(n)]
    ringc(ax, c, st - .2, st, 0, 360, 36 if not mono else 44, fc="#DDEBC4", z=4); pack(ax, lambda x, y: np.hypot(x - c[0], y - c[1]) < st - .26, (c[0] - st, c[0] + st, c[1] - st, c[1] + st), .2, fc="#F4F0DA", ec="#9C9168", lw=.6, shrink=.98, z=3)
    m = 10 if mono else 4; pr = st - .36
    for k in range(m):
        a = 90 + 360 / m * k
        if mono: circ(ax, pt(c, pr + .02, a), .09, fc="white", ec=XE, lw=1.6, z=7); circ(ax, pt(c, pr - .17, a), .11, fc="white", ec=XE, lw=1.6, z=7); circ(ax, pt(c, pr - .48, a), .19, fc="white", ec=XE, lw=1.9, z=7); circ(ax, pt(c, pr - .08, a + 18), .13, fc=PH, z=7, lw=1)
        else:
            [circ(ax, pt(c, r, a + d), s, fc="white", ec=XE, lw=1.7, z=7) for r, s, d in ((pr + .03, .07, 5), (pr + .03, .07, -5), (pr - .17, .1, 0), (pr - .43, .15, 0), (pr - .76, .19, 0))]; blob(ax, [pt(c, pr + .02, a + 30), pt(c, pr + .08, a + 45), pt(c, pr + .02, a + 60), pt(c, pr - .28, a + 55), pt(c, pr - .28, a + 35)], fc=PH, z=7, lw=1)
    X = 10.6; q = lambda r, a: pt(c, r, a); a0 = 90 + 36 * 9 if mono else 0
    items = [("root hair (one cell long outgrowth)", q(R + .45, 49), 9.0), ("epiblema: single layer, no cuticle", q(R - .12, 40), 8.2), ("exodermis: cutinised outer cortex", q(R - .37, 32), 7.4), ("cortex: parenchyma, many layers", q(R - 1.2, 24), 6.6), ("endodermis with Casparian strips", q(st + .13, 27), 5.8), ("pericycle: one layer; lateral roots start here", q(st - .1, 14), 5.0)]
    if mono: items += [("protoxylem (outside = exarch)", q(pr + .02, 90 - 72 - 0), 4.2), ("metaxylem", q(pr - .48, -18 + 0), 3.4), ("phloem", q(pr - .08, -36), 2.6), ("PITH: large", (c[0] + .15, c[1] - .2), 1.8), ("more than 6 bundles: POLYARCH", None, .9)]
    else: items += [("protoxylem (outside = exarch)", q(pr + .03, 4), 4.2), ("metaxylem", q(pr - .43, 0), 3.4), ("phloem (alternate with xylem)", q(pr - .1, -42), 2.6), ("pith: small or absent", (c[0] + .02, c[1] - .02), 1.8), ("2 to 6 bundles: here 4 = TETRARCH", None, .9)]
    for s, t, y in items: lab(ax, s, t, (X, y), fs=10.5) if t is not None else T(ax, X, y, s, BLUE, 11, ha="left")
    return save(fig, p)


def monoroot(p): return roots(p, True)


def dstem(p):
    from matplotlib.patches import Wedge
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 9.6)); c = (3.0, 6.3); circ(ax, c, 2.5, fc="#DCEBC2", lw=2); circ(ax, c, 2.28, fc="#EFF6E1", lw=.8); circ(ax, c, 1.05, fc="#F9F6E6", lw=0)
    for k in range(10): a = 36 * k; [ax.add_patch(Wedge(c, r1, a - 11, a + 11, width=r1 - r0, fc=f, ec=INK, lw=.8, zorder=4)) for r0, r1, f in ((1.05, 1.5, XY), (1.5, 1.58, CAMB), (1.58, 1.82, PH), (1.82, 2.0, SCL))]
    T(ax, 3.0, 3.3, "whole section:\nbundles in a RING", BLUE, 11); [L(ax, c, pt(c, 2.6, a), c=RED, lw=1.3, ls="--", z=8) for a in (72, 108)]; T(ax, *c, "pith", INK, 10, zorder=9)
    o = (9.3, -4.6); a0, a1 = 76, 104; R = 13.6; sp = a1 - a0; al = lambda x, y: np.degrees(np.arctan2(y - o[1], x - o[0])); rr = lambda x, y: np.hypot(x - o[0], y - o[1]); box = (5.6, 13.0, 0, 10)
    reg = lambda r0, r1: (lambda x, y: r0 < rr(x, y) < r1 and a0 < al(x, y) < a1)
    for a in (80, 88, 95, 101): tube(ax, [pt(o, R, a), pt(o, R + .3, a + .2), pt(o, R + .62, a + .1)], .16, fc="#EFF6E1", taper=(.2, .04), lw=.9, z=2); [L(ax, pt(o, R + .1 + .16 * k, a - .3), pt(o, R + .1 + .16 * k, a + .5), lw=.7, z=6) for k in (1, 2)]
    ringc(ax, o, R - .3, R, a0, a1, 24, fc="#F3F8E6"); [ax.add_patch(Wedge(o, R + .08, a0, a1, width=.08, fc="#C9A227", ec="none", zorder=5))]
    pack(ax, reg(R - 1.3, R - .4), box, .4, fc="#6FA24C", ec="#3C6B24", rnd=False, shrink=1.0, jit=.1); pack(ax, reg(R - 1.3, R - .4), box, .4, fc="#F1F8E4", ec="#3C6B24", lw=.4, shrink=.92, jit=.1, z=4)
    pack(ax, reg(R - 2.5, R - 1.25), box, .46, fc=["#E6F2D3", "#DCECC4"], shrink=.98); E = ringc(ax, o, R - 2.82, R - 2.55, a0, a1, 18, fc="#FBE7C2", z=4, ec="#7A5A1E"); [circ(ax, (e[0] + d, e[1] + .02), .05, fc=PURPLE, lw=0, z=6) for e in E for d in (-.12, 0, .12)]
    r1 = R - 2.86; pack(ax, reg(R - 8.9, r1 - .02), box, .5, fc="#F9F6E6", ec="#9C9168", shrink=.98, z=2.5, jit=.15)
    for m in (80.6, 90, 99.4):
        w = 3.3; bl = lambda r0, r1_, d=w: (lambda x, y: r0 < rr(x, y) < r1_ and abs(al(x, y) - m) < d)
        q = [pt(o, r1 - .02, m - w), pt(o, r1 - .02, m + w), pt(o, r1 - 4.2, m + w * .75), pt(o, r1 - 4.2, m - w * .75)]; ax.add_patch(Polygon(q, closed=True, fc="#FBF8EA", ec="none", zorder=3))
        pack(ax, bl(r1 - .85, r1), box, .2, fc=SCL, ec=SE, lw=.6, rnd=False, shrink=1, z=4, thick=(.3, "white")); pack(ax, bl(r1 - 1.55, r1 - .88), box, .23, fc=PH, ec="#234E7A", lw=.6, rnd=False, shrink=1, z=4); [ringc(ax, o, r1 - 1.72 - .13 * k, r1 - 1.6 - .13 * k, m - w, m + w, 9, fc=CAMB, ec="#7A5A1E", lw=.6, z=4.5) for k in range(2)]
        pack(ax, bl(r1 - 4.0, r1 - 1.9, w * .85), box, .2, fc="#F7CFC4", ec=XE, lw=.5, rnd=False, shrink=1, z=4)
        for j in (-1.9, 0, 1.9): [ves(ax, pt(o, r1 - rad, m + j * (1 - (rad - 2) * .1)), s) for rad, s in ((2.2, .15), (2.6, .135), (3.0, .115), (3.35, .095), (3.65, .075), (3.9, .06))]
    X = 14.0; g = lambda r, a: pt(o, r, a)
    for s, t, y in (("trichome (many cells)", g(R + .4, 80), 9.3), ("cuticle + epidermis", g(R - .1, 77.5), 8.65), ("hypodermis:\ncollenchyma", g(R - .8, 77), 7.85), ("general cortex", g(R - 1.9, 77), 7.05), ("endodermis =\nstarch sheath", g(R - 2.7, 77.5), 6.3), ("pericycle: hard bast", g(r1 - .4, 79), 5.55), ("phloem", g(r1 - 1.2, 79), 4.95), ("cambium", g(r1 - 1.7, 78.5), 4.35), ("metaxylem", g(r1 - 2.25, 79), 3.75), ("protoxylem (inner\nside = endarch)", g(r1 - 3.85, 80.0), 2.9), ("medullary ray", g(r1 - 2.6, 85.4), 1.95), ("pith", g(r1 - 4.9, 86), 1.2)): lab(ax, s, t, (X, y), fs=10.5)
    ax.set_xlim(0, 18.4); T(ax, 3.2, 1.2, "right: the part between\nthe dotted lines, enlarged", RED, 11); return save(fig, p)


def vb(ax, c, s, det=True):
    """maize bundle; phloem to the top"""
    x, y = c; ell(ax, (x, y), 2.0 * s, 2.7 * s, 0, fc=SCL, lw=1.2, z=4)
    if det: pack(ax, lambda a, b: ((a - x) / (1.0 * s))**2 + ((b - y) / (1.35 * s))**2 < .97, (x - s, x + s, y - 1.4 * s, y + 1.4 * s), .2 * s, fc=SCL, ec=SE, lw=.6, rnd=False, shrink=1, z=4.2, thick=(.35, "white"))
    ell(ax, (x, y), 1.55 * s, 2.15 * s, 0, fc="#FBEFE2", lw=.8, z=5); blob(ax, [(x - .5 * s, y + .3 * s), (x - .45 * s, y + .8 * s), (x, y + 1.0 * s), (x + .45 * s, y + .8 * s), (x + .5 * s, y + .3 * s), (x, y + .22 * s)], fc=PH, z=6, lw=1)
    if det: pack(ax, lambda a, b: ((a - x) / (.42 * s))**2 + ((b - y - .6 * s) / (.32 * s))**2 < 1, (x - s, x + s, y, y + s), .2 * s, fc="#CFE0F3", ec="#234E7A", lw=.6, rnd=False, shrink=1, z=6.5)
    for k in (-1, 1): circ(ax, (x + k * .45 * s, y - .05 * s), .27 * s, fc="white", ec=XE, lw=2.4 if det else 1.2, z=7)
    circ(ax, (x, y - .33 * s), .13 * s, fc="white", ec=XE, lw=1.8 if det else .8, z=7)
    if det: circ(ax, (x, y - .58 * s), .1 * s, fc="white", ec=XE, lw=1.6, z=7); blob(ax, [(x - .3 * s, y - .8 * s), (x, y - .68 * s), (x + .3 * s, y - .8 * s), (x, y - 1.03 * s)], fc="#DFF1F7", z=6)


def mstem(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 8.6)); c = (2.7, 5.6); circ(ax, c, 2.4, fc="#8E5A40", lw=1.6); circ(ax, c, 2.24, fc="#F9F3D8", lw=.8); rs = np.random.RandomState(4); P = []
    for r, n, s in ((2.02, 26, .13), (1.68, 17, .17), (1.28, 11, .21), (.85, 6, .24), (.35, 2, .27)):
        for k in range(n): q = pt(c, r, 360 / n * k + r * 40); ell(ax, q, s, s * 1.3, 360 / n * k + r * 40 - 90, fc=XY, lw=.6, z=4)
    T(ax, 2.7, 2.6, "whole section:\nbundles SCATTERED", BLUE, 11)
    x0, x1 = 5.9, 11.0; rowc(ax, x0, x1, 7.75, 8.05, 15, fc="#F3F8E6"); rect(ax, x0, 8.05, x1 - x0, .08, fc="#C9A227", lw=0, z=5); I = lambda a, b: x0 + .1 < a < x1 - .1 and 6.95 < b < 7.7; pack(ax, I, (x0, x1, 6.9, 7.7), .28, fc=SCL, ec=SE, lw=.6, rnd=False, shrink=1, thick=(.35, "white"))
    B_ = [(6.6, 6.2, .42), (7.9, 6.25, .42), (9.2, 6.2, .42), (10.4, 6.25, .42), (7.2, 4.8, .52), (9.0, 4.7, .52), (10.5, 4.9, .48), (6.7, 3.0, .6), (8.4, 2.7, .66), (10.2, 3.0, .6)]
    pack(ax, lambda a, b: x0 < a < x1 and 1.5 < b < 6.9 and all(((a - u) / (s * 1.05))**2 + ((b - v) / (s * 1.42))**2 > 1 for u, v, s in B_), (x0, x1, 1.5, 6.9), .42, fc=["#FBF6DC", "#F6EFC9"], ec="#9C8B4A", shrink=.98); [vb(ax, (u, v), s, False) for u, v, s in B_]
    vb(ax, (14.0, 4.5), 1.75); T(ax, 14.8, 1.5, "one bundle: conjoint,\ncollateral, CLOSED (no cambium)", BLUE, 11)
    lab(ax, "epidermis: cuticle,\nno trichomes", (x1 - .3, 7.95), (12.0, 8.1)); lab(ax, "hypodermis: sclerenchyma", (x1 - .3, 7.3), (12.0, 7.3)); lab(ax, "ground tissue:\nno cortex, no pith", (6.1, 4.1), (4.9, 1.5), ha="center"); T(ax, 8.5, 1.0, "part enlarged", RED, 11)
    lab(ax, "phloem", (14.2, 5.7), (16.4, 6.6)); lab(ax, "sclerenchyma\nsheath", (15.6, 5.0), (16.4, 5.7)); lab(ax, "metaxylem\n(two, large)", (14.9, 4.4), (16.4, 4.4)); lab(ax, "protoxylem", (14.1, 3.9), (16.4, 3.4)); lab(ax, "water cavity\n(lysigenous)", (14.2, 2.95), (16.4, 2.6)); return save(fig, p)


def dleaf(p):
    fig, ax = canvas(9, None, (0, 18), (0, 8)); x0, x1 = .6, 11.6; EP = "#F3F8E6"; CH = "#3F8A2B"
    rowc(ax, x0, x1, 6.9, 7.35, 17, fc=EP); rect(ax, x0, 7.36, x1 - x0, .1, fc="#C9A227", lw=0, z=5)
    rs = np.random.RandomState(3); ov = lambda x, y: ((x - 5.9) / 1.35)**2 + ((y - 3.9) / 1.3)**2 < 1
    for row, (a, b) in enumerate(((5.5, 6.85), (4.25, 5.45))):
        for x in np.arange(x0 + .2, x1 - .1, .4):
            if ov(x, a + .3) and row: continue
            blob(ax, [(x - .17, a), (x - .19, (a + b) / 2), (x - .17, b), (x + .17, b), (x + .19, (a + b) / 2), (x + .17, a)], fc="#D5EBB9", ec=DG, lw=.8); [circ(ax, (x + s * .1, y), .055, fc=CH, lw=0, z=5) for s in (-1, 1) for y in np.arange(a + .15, b, .22)]
    st = lambda x, y: any(abs(x - s) < .55 and y < 1.95 for s in (3.0, 9.0)); C = pack(ax, lambda x, y: x0 + .1 < x < x1 - .1 and 1.35 < y < 4.1 and not ov(x, y) and not st(x, y), (x0, x1, 1.3, 4.2), .66, fc="#D5EBB9", ec=DG, shrink=.82, jit=.27, seed=11, dots=(CH, .055, 6))
    E = []; [rowc(ax, a, b, .85, 1.25, n, fc=EP, seed=n) for a, b, n in ((x0, 2.68, 3), (3.32, 8.68, 8), (9.32, x1, 3))]; [rect(ax, a, .74, b - a, .08, fc="#C9A227", lw=0, z=5) for a, b in ((x0, 2.68), (3.32, 8.68), (9.32, x1))]
    for s in (3.0, 9.0): [ell(ax, (s + k * .2, 1.05), .24, .42, 0, fc="#7DB454", z=6) for k in (-1, 1)]
    c = (5.9, 3.9); ringc(ax, c, 1.0, 1.28, 0, 360, 18, fc="#EAF3D8", z=4); circ(ax, c, 1.0, fc="#FBEFE2", z=4); [ves(ax, (c[0] + a, c[1] + b), r) for a, b, r in ((-.45, .3, .16), (0, .42, .19), (.45, .3, .16), (-.25, .72, .1), (.22, .74, .1), (-.2, .08, .12), (.24, .08, .12))]; pack(ax, lambda x, y: ((x - c[0]) / .75)**2 + ((y - c[1] + .5) / .36)**2 < 1, (5, 7, 3, 4), .2, fc=PH, ec="#234E7A", lw=.6, rnd=False, shrink=1, z=6)
    X = 12.6
    for s, t, y in (("cuticle", (11.4, 7.41), 7.75), ("upper epidermis: no chloroplast,\nstomata few or none", (11.3, 7.1), 6.95), ("PALISADE: tall, close,\nmost chloroplasts", (11.2, 6.0), 5.9), ("xylem: towards the top", (6.5, 4.25), 4.95), ("phloem: towards the bottom", (6.5, 3.45), 4.2), ("bundle sheath", (6.95, 3.4), 3.5), ("SPONGY: loose cells,\nlarge air spaces", (11.1, 2.6), 2.65), ("sub-stomatal chamber", (9.0, 1.6), 1.8), ("stoma with guard cells", (9.2, 1.05), 1.15), ("lower epidermis", (11.2, 1.0), .5)): lab(ax, s, t, (X, y), fs=10.5)
    T(ax, 6.0, .3, "DICOT (dorsiventral) LEAF", RED, 11.5); return save(fig, p)


def mleaf(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7)); x0, x1 = .6, 11.6; EP = "#F3F8E6"; CH = "#3F8A2B"
    for a, b, n in ((x0, 2.58, 4), (3.22, 5.0, 3), (7.2, 9.0, 3), (9.62, x1, 4)): rowc(ax, a, b, 5.85, 6.2, n, fc=EP, seed=n)
    for a, b, n in ((x0, 3.68, 6), (4.32, 8.08, 7), (8.72, x1, 6)): rowc(ax, a, b, .95, 1.3, n, fc=EP, seed=n)
    [ell(ax, (s + k * .2, y), .24, .38, 0, fc="#7DB454", z=6) for s, y in ((2.9, 6.02), (9.3, 6.02), (4.0, 1.12), (8.4, 1.12)) for k in (-1, 1)]
    for x, h in ((5.3, .8), (5.8, 1.15), (6.35, 1.3), (6.9, .9)): blob(ax, [(x - .27, 6.2), (x, 6.26), (x + .27, 6.2), (x + .3, 6.2 - h * .6), (x, 6.2 - h), (x - .3, 6.2 - h * .6)], fc="#CFE9F5", ec=BLUE, z=5)
    V_ = [(2.4, 3.6, .95), (6.2, 3.35, .72), (10.0, 3.6, .95)]; pack(ax, lambda x, y: x0 + .1 < x < x1 - .1 and 1.45 < y < 5.75 and all(np.hypot(x - a, y - b) > r + .2 for a, b, r in V_) and not (5.0 < x < 7.3 and y > 5.0) and not any(abs(x - s) < .4 and abs(y - q) < .55 for s, q in ((2.9, 5.8), (9.3, 5.8), (4, 1.4), (8.4, 1.4))), (x0, x1, 1.4, 5.8), .56, fc="#D5EBB9", ec=DG, shrink=.9, jit=.22, seed=6, dots=(CH, .055, 5))
    for a, b, r in V_:
        ringc(ax, (a, b), r - .28, r, 0, 360, 12, fc="#BFE09A", z=4, ec=DG); circ(ax, (a, b), r - .28, fc="#FBEFE2", z=4); [ves(ax, (a + k * .26 * r, b + .2 * r), .17 * r) for k in (-1, 1)]; ves(ax, (a, b + .45 * r), .1 * r); pack(ax, lambda x, y: ((x - a) / (.4 * r))**2 + ((y - b + .32 * r) / (.24 * r))**2 < 1, (a - r, a + r, b - r, b), .18 * r, fc=PH, ec="#234E7A", lw=.6, rnd=False, shrink=1, z=6)
    X = 12.6
    for s, t, y in (("stomata on BOTH surfaces", (9.5, 6.05), 6.6), ("BULLIFORM cells: big, empty;\nroll the leaf when it is dry", (6.95, 5.75), 5.7), ("mesophyll: all cells alike,\nno palisade or spongy", (11.2, 4.9), 4.6), ("xylem", (10.3, 3.85), 3.7), ("phloem", (10.2, 3.3), 3.0), ("bundle sheath", (10.8, 3.2), 2.3), ("lower epidermis", (11.2, 1.1), 1.3)): lab(ax, s, t, (X, y), fs=10.5)
    T(ax, 6.0, .4, "MONOCOT (isobilateral) LEAF", RED, 11.5); return save(fig, p)


def second(p):
    from matplotlib.patches import Wedge
    fig, ax = canvas(9.4, None, (0, 21), (0, 7.2)); C = [(2.6, 3.7), (8.6, 3.7), (16.6, 3.7)]; W = lambda c, r1, r0, a, b, f, z=4: ax.add_patch(Wedge(c, r1, a, b, width=r1 - r0, fc=f, ec=INK, lw=.8, zorder=z))
    for i, c in enumerate(C[:2]):
        circ(ax, c, 2.2, fc="#DCEBC2", lw=2); circ(ax, c, 2.0, fc="#F4F8E8", lw=.6)
        if i: circ(ax, c, 1.38, fc=CAMB, lw=1, z=4); circ(ax, c, 1.24, fc="#F4F8E8", lw=1, z=4)
        for k in range(8): a = 45 * k; W(c, 1.25, .75, a - 11, a + 11, XY, 5); W(c, 1.37, 1.25, a - 11, a + 11, "#E8A21E", 5); W(c, 1.7, 1.37, a - 11, a + 11, PH, 5)
    c = C[2]; circ(ax, c, 2.45, fc="#8B6B4A", lw=2); circ(ax, c, 2.28, fc="#C8DFA6", lw=.8); circ(ax, c, 2.1, fc=PH, lw=.8); circ(ax, c, 1.82, fc=CAMB, lw=.8); circ(ax, c, 1.72, fc="#F2B8A2", lw=.8); circ(ax, c, 1.25, fc="#C96F58", lw=0); circ(ax, c, 1.16, fc="#F2B8A2", lw=0); circ(ax, c, .72, fc="#C96F58", lw=0); circ(ax, c, .63, fc="#FBF8EA", lw=.8, z=5)
    [W(c, 2.1, 1.98, 45 * k - 10, 45 * k + 10, "#4F7FB5", 5) for k in range(8)]; [W(c, .8, .63, 45 * k - 10, 45 * k + 10, XE, 5) for k in range(8)]; [L(ax, pt(c, .65, a), pt(c, 2.05, a), c="white", lw=1, z=4.5) for a in range(10, 360, 20)]
    lab(ax, "fascicular\ncambium", pt(C[0], 1.31, 45), (4.4, 6.5)); lab(ax, "medullary ray", pt(C[0], 1.2, -22), (3.6, 1.0)); lab(ax, "interfascicular\ncambium", pt(C[1], 1.31, 67), (8.2, 6.6), ha="center"); lab(ax, "complete ring", pt(C[1], 1.31, -22), (9.8, 1.0))
    for s, t, q in (("cork (phellem)", pt(c, 2.38, 130), (13.9, 6.4)), ("secondary\nphloem", pt(c, 1.92, 160), (13.6, 5.2)), ("cambium", pt(c, 1.77, 180), (13.6, 3.7)), ("secondary xylem\nwith annual rings", pt(c, 1.5, 215), (13.9, 1.4)), ("primary\nxylem", pt(c, .72, 0), (19.4, 3.4)), ("primary\nphloem", pt(c, 2.05, 45), (19.0, 6.0)), ("pith", pt(c, .2, -60), (19.2, 1.2))): lab(ax, s, t, q)
    [V(ax, (a, 3.7), (b, 3.7), INK, 2) for a, b in ((5.1, 6.2),)]; V(ax, (11.05, 3.7), (11.9, 3.7), INK, 2); [T(ax, a[0], .3, s, RED, 11) for a, s in zip(C, ("1. young dicot stem", "2. cambium ring completes", "3. after a few years"))]; return save(fig, p)


def wood(p):
    from matplotlib.patches import Wedge
    fig, ax = canvas(9, None, (0, 18), (0, 6.4)); c = (3.4, 3.4); circ(ax, c, 2.75, fc="#7A5230", lw=2); circ(ax, c, 2.45, fc="#F6DDB0", lw=1); circ(ax, c, 1.5, fc="#A9643C", lw=0)
    for r in (2.2, 1.95, 1.72, 1.5, 1.22, .95, .68, .4): circ(ax, c, r, fc="none", ec="#6B3A1E", lw=1.5, z=4)
    lab(ax, "bark", pt(c, 2.6, 40), (6.2, 5.8)); lab(ax, "SAPWOOD (alburnum):\nouter, light, carries sap", pt(c, 2.05, 12), (6.4, 4.4)); lab(ax, "HEARTWOOD (duramen):\ninner, dark, plugged,\nonly support", pt(c, .9, -15), (6.4, 2.6)); lab(ax, "annual ring", pt(c, 1.95, -60), (5.8, .8)); T(ax, 3.4, .3, "cut trunk", RED, 11)
    x0, x1 = 12.4, 15.0; rs = np.random.RandomState(1)
    for y0, y1, r, f in ((.9, 2.9, .3, "#F9E7C6"), (2.9, 3.6, .11, "#C98F62"), (3.6, 5.6, .3, "#F9E7C6"), (5.6, 6.2, .11, "#C98F62")): rect(ax, x0, y0, x1 - x0, y1 - y0, fc=f, lw=0, z=2); pack(ax, lambda x, y: x0 + r < x < x1 - r * .5 and y0 + r * .7 < y < y1 - r * .5, (x0, x1, y0, y1), r * 2.1, fc="white", ec=XE, lw=1.6 if r > .2 else 1.3, shrink=.92, seed=5)
    rect(ax, x0, .9, x1 - x0, 5.3, fc="none", z=8); lab(ax, "autumn (late) wood:\nnarrow, thick walls, dark", (14.8, 3.25), (15.5, 3.3)); lab(ax, "spring (early) wood:\nwide vessels, light", (14.8, 1.9), (15.5, 1.7)); V(ax, (12.1, .9), (12.1, 3.6), RED, 1.8, style="<|-|>"); T(ax, 11.95, 2.2, "one year", RED, 10.5, ha="right") if 0 else T(ax, 11.8, 2.2, "one\nyear", RED, 10, ha="right"); T(ax, 13.7, .4, "wood under the microscope", RED, 11); return save(fig, p)


def cork(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 5.8)); x0, x1 = .6, 9.6
    for k in range(3): rowc(ax, x0, 3.4, 4.35 - .42 * k, 4.75 - .42 * k, 7, fc="#C79A66", ec="#5B3A1A", seed=k + 1); rowc(ax, 6.8, x1, 4.35 - .42 * k, 4.75 - .42 * k, 7, fc="#C79A66", ec="#5B3A1A", seed=k + 4)
    [rect(ax, a, 4.75, b - a, .22, fc="#D9D2A8", lw=.8) for a, b in ((x0, 3.1), (7.1, x1))]
    ax.add_patch(Polygon([(3.4, 3.3), (3.4, 5.0), (6.8, 5.0), (6.8, 3.3), (5.1, 2.4)], closed=True, fc="#F4EAD2", ec="none", zorder=1))
    pack(ax, lambda x, y: 3.5 < x < 6.7 and 3.05 - .75 * np.cos((x - 5.1) / 1.7 * np.pi / 2) < y < 4.75 + .5 * np.cos((x - 5.1) / 1.7 * np.pi / 2), (3.4, 6.8, 2.2, 5.5), .36, fc="#F6E3BE", ec="#5B3A1A", shrink=.8, jit=.25, seed=2)
    f = lambda x: 3.1 - (.75 * np.cos((x - 5.1) / 1.75 * np.pi / 2) if abs(x - 5.1) < 1.75 else 0)
    for d, col, h in ((0, CAMB, .3), (-.42, "#CFE5B5", .38), (-.82, "#CFE5B5", .38)):
        for x in np.arange(x0, x1 - .1, .43): poly(ax, [(x, f(x) + d), (x + .41, f(x + .41) + d), (x + .41, f(x + .41) + d + h), (x, f(x) + d + h)], fc=col, lw=.8)
    pack(ax, lambda x, y: x0 + .1 < x < x1 - .1 and .7 < y < f(x) - 1.05, (x0, x1, .6, 2.3), .5, fc="#E6F2D3", shrink=.97)
    for s, t, y in (("dead epidermis", (9.3, 4.86), 5.4), ("LENTICEL: loose complementary cells;\ngases pass", (5.4, 4.6), 4.7), ("PHELLEM (cork): dead, suberin,\nwater-proof", (9.4, 4.1), 3.75), ("PHELLOGEN (cork cambium)", (9.4, 3.25), 2.9), ("PHELLODERM (secondary cortex): living", (9.4, 2.6), 2.2), ("cortex", (9.2, 1.4), 1.3)): lab(ax, s, t, (10.2, y), ha="left")
    T(ax, 10.2, .55, "PERIDERM = the three together", BLUE, 11, ha="left"); return save(fig, p)


ALL = dict(loc=loc, simple=simple, xylem=xylem, phloem=phloem, stoma=stoma, bundles=bundles, second=second, wood=wood, cork=cork, droot=roots, mroot=monoroot, dstem=dstem, mstem=mstem, dleaf=dleaf, mleaf=mleaf)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
