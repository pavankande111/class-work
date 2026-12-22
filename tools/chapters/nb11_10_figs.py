"""Figures: Biology XI Ch 10 Animal Tissue"""
from bf import *
CYT, NUC, BM, CT = "#F6C9C9", "#7A4B9A", "#E3B93A", "#F6E7C6"


def cell(ax, x, y, w, h, fc=CYT, n=None, nr=(.2, .2)):
    poly(ax, [(x, y), (x + w, y), (x + w, y + h - .08), (x + w - .08, y + h), (x + .08, y + h), (x, y + h - .08)], fc=fc, lw=1.3)
    if n: ell(ax, (x + w / 2, y + n), 2 * nr[0], 2 * nr[1], 0, fc=NUC, z=6)


def base(ax, x0, x1, y): rect(ax, x0, y - .16, x1 - x0, .16, fc=BM, lw=1); rect(ax, x0, y - .5, x1 - x0, .34, fc=CT, lw=.6)


def simple(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 4.9)); y = 1.5
    base(ax, .3, 4.3, y); [(blob(ax, [(x, y + .12), (x + .5, y + .5), (x + 1.0, y + .12), (x + .98, y), (x + .02, y)], fc=CYT, lw=1.3), ell(ax, (x + .5, y + .26), .34, .2, 0, fc=NUC, z=6)) for x in (.3, 1.3, 2.3, 3.3)]
    pack(ax, lambda a, b: .5 < a < 4.1 and 3.1 < b < 4.6, (.4, 4.2, 3.0, 4.7), .75, fc=CYT, ec=INK, lw=1.1, jit=.25, shrink=1, rnd=False, dots=(NUC, .11, 1)); T(ax, 2.3, 2.3, "top view (above), side view (below)", "#444", 9, b=False)
    base(ax, 5.1, 9.1, y); [cell(ax, 5.1 + k, y, 1, 1.05, CYT, .5, (.24, .24)) for k in range(4)]
    base(ax, 9.9, 13.9, y)
    for k in range(5):
        x = 9.9 + .8 * k
        if k == 2: blob(ax, [(x + .22, y), (x + .58, y), (x + .6, y + .9), (x + .78, y + 1.5), (x + .7, y + 2.2), (x + .1, y + 2.2), (x + .02, y + 1.5), (x + .2, y + .9)], fc="#BFE3EE", lw=1.3); ell(ax, (x + .4, y + .5), .26, .44, 0, fc=NUC, z=6); [circ(ax, (x + a, y + b), .09, fc="white", z=6, lw=.6) for a, b in ((.25, 1.5), (.45, 1.4), (.6, 1.6), (.3, 1.8), (.52, 1.85), (.4, 2.05))]
        else: cell(ax, x, y, .8, 2.2, CYT, .55, (.17, .27)); [L(ax, (x + .08 + .08 * j, y + 2.2), (x + .08 + .08 * j, y + 2.36), lw=1.1) for j in range(9)]
    lab(ax, "microvilli", (10.3, y + 2.3), (10.3, 4.6), ha="center"); lab(ax, "goblet cell\n(mucus)", (11.9, y + 1.7), (12.7, 4.55), ha="center")
    base(ax, 14.7, 18.7, y)
    for k in range(5): x = 14.7 + .8 * k; cell(ax, x, y, .8, 1.7, CYT, .5, (.17, .25)); [wire(ax, [(x + .1 + .15 * j, y + 1.7), (x + .13 + .15 * j, y + 1.95), (x + .2 + .15 * j, y + 2.2)], "#7A3B3B", 1.3, z=5) for j in range(5)]
    lab(ax, "cilia", (16.5, y + 2.1), (16.7, 4.5), ha="center"); lab(ax, "nucleus", (6.6, y + .5), (6.7, 3.5), ha="center"); lab(ax, "basement\nmembrane", (8.7, y - .08), (8.5, 3.6), ha="center")
    ax.set_ylim(-.3, 5); [(T(ax, a, .55, s, RED, 11), T(ax, a, .02, t, "#333", 10, b=False)) for a, s, t in ((2.3, "SQUAMOUS", "blood vessels, alveoli"), (7.1, "CUBOIDAL", "kidney tubules, ducts"), (11.9, "COLUMNAR", "stomach, intestine"), (16.7, "CILIATED", "bronchioles, oviduct"))]; return save(fig, p)


def gland(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.6)); x, y = 1.6, 1.4
    blob(ax, [(x - .3, y), (x + .3, y), (x + .35, y + 1.2), (x + .8, y + 2.1), (x + .5, y + 3.1), (x - .5, y + 3.1), (x - .8, y + 2.1), (x - .35, y + 1.2)], fc="#BFE3EE"); ell(ax, (x, y + .6), .4, .6, 0, fc=NUC, z=6); [circ(ax, (x + a, y + b), .15, fc="white", z=6, lw=.7) for a, b in ((-.35, 2.0), (.05, 1.8), (.4, 2.1), (-.15, 2.35), (.25, 2.5), (-.3, 2.8), (.1, 2.9))]; lab(ax, "mucus", (x + .4, y + 2.1), (3.1, 4.4)); lab(ax, "nucleus", (x + .1, y + .6), (2.7, 2.0))
    x, y = 6.6, 2.6; poly(ax, [(x - .28, y + .6), (x - .28, y + 2.3), (x + .28, y + 2.3), (x + .28, y + .6)], fc="#EAF6FB", lw=1.4); ringc(ax, (x, y), .42, 1.25, 112, 428, 10, "#F6C9C9", INK, 1.2, 4); circ(ax, (x, y), .4, fc="#EAF6FB", z=5, lw=.8); rect(ax, x - .26, y + .3, .52, .8, fc="#EAF6FB", lw=0, z=5.5); [circ(ax, pt((x, y), .95, a), .13, fc=NUC, z=6, lw=.8) for a in np.linspace(112, 428, 11)[:-1] + 15.8]; V(ax, (x, y + .2), (x, y + 2.9), BLUE, 2.4, z=7); lab(ax, "duct", (x + .28, y + 1.9), (8.1, 4.8)); lab(ax, "secretory cells", (x + 1.0, y - .3), (8.3, 1.6), ha="center")
    x, y = 11.4, 2.7; pack(ax, lambda a, b: (a - x) ** 2 + (b - y) ** 2 < 1.1, (x - 1.2, x + 1.2, y - 1.2, y + 1.2), .62, fc="#F6C9C9", ec=INK, lw=1, jit=.2, shrink=.94, dots=(NUC, .11, 1)); tube(ax, [(x + 1.5, y - 1.5), (x + 1.3, y), (x + 1.5, y + 1.6)], .42, fc="#E57373"); [V(ax, (x + .7, y + d), (x + 1.25, y + d), BLUE, 2, z=8) for d in (-.5, 0, .5)]; lab(ax, "blood capillary\ntakes the hormone", (x + 1.45, y + 1.3), (11.7, 5.0), ha="center")
    x0, y = 15.0, 1.5; base(ax, x0, x0 + 2.8, y)
    for k in range(4):
        x = x0 + .7 * k
        if k in (1, 3): blob(ax, [(x + .28, y), (x + .42, y), (x + .52, y + .9), (x + .42, y + 2.2), (x + .28, y + 2.2), (x + .18, y + .9)], fc="#FFE08A", lw=1.2, z=4); ell(ax, (x + .35, y + .9), .2, .36, 0, fc=NUC, z=6); [wire(ax, [(x + .35, y + 2.2), (x + .35 + d, y + 2.55), (x + .35 + 1.8 * d, y + 2.8)], INK, 1.2) for d in (-.1, 0, .1)]; wire(ax, [(x + .35, y), (x + .3, y - .6), (x + .2, y - 1.0)], "#C98A1E", 2)
        else: cell(ax, x - (.05 if k else 0), y, .75, 2.1, CYT, .6, (.16, .25))
    lab(ax, "sensory hairs", (x0 + 1.05, y + 2.7), (16.2, 5.1), ha="center"); lab(ax, "nerve\nfibre", (x0 + .97, y - .5), (14.0, 1.1), ha="center")
    ax.set_ylim(-.8, 5.8); [(T(ax, a, .15 if a != 16.4 else .05, s, RED, 10.5), T(ax, a, -.35 if a != 16.4 else -.45, t, "#333", 10, b=False)) for a, s, t in ((1.9, "UNICELLULAR", "goblet cell"), (6.7, "EXOCRINE", "has duct: salivary gland"), (11.6, "ENDOCRINE", "no duct: thyroid"), (16.4, "SENSORY", "nose, ear, eye"))]; return save(fig, p)


def compound(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 5)); y = 1.3; base(ax, .5, 5.7, y)
    rowc(ax, .5, 5.7, y, y + .75, 11, "#F2A9A9", INK, 1); [ell(ax, (.5 + 5.2 * (k + .5) / 11, y + .35), .2, .34, 0, fc=NUC, z=6, lw=.7) for k in range(11)]
    pack(ax, lambda a, b: .5 < a < 5.7 and y + .78 < b < y + 1.75, (.4, 5.8, y + .7, y + 1.8), .46, fc="#F6C9C9", ec=INK, lw=.8, jit=.2, shrink=.97, dots=(NUC, .08, 1))
    for j in range(5): rowc(ax, .5 + (.3 if j % 2 else 0), 5.7, y + 1.78 + .2 * j, y + 1.97 + .2 * j, 6, "#FBE3CF", INK, .8)
    lab(ax, "stratum corneum:\nflat, dead, no nucleus", (5.3, y + 2.4), (6.2, 4.5)); lab(ax, "stratum germinativum:\ndividing cells", (5.4, y + .3), (6.2, 2.5)); lab(ax, "basement membrane", (5.2, y - .08), (6.2, 1.1))
    for x0, h, w, nm in ((10.6, 1, 3.1, "empty (relaxed)"), (14.2, .5, 3.2, "full (stretched)")):
        base(ax, x0, x0 + w, y); n = 5 if h == 1 else 4; rowc(ax, x0, x0 + w, y, y + .55 * h, 7 if h == 1 else 5, "#F2A9A9", INK, 1); rowc(ax, x0, x0 + w, y + .55 * h, y + 1.2 * h, 6 if h == 1 else 4, "#F6C9C9", INK, 1)
        for k in range(n):
            a = x0 + w * k / n; b = w / n; H = y + 1.2 * h; blob(ax, [(a, H), (a + b, H), (a + b, H + .5 * h), (a + b / 2, H + (.95 if h == 1 else .62 * h)), (a, H + .5 * h)], fc="#FBD9D9", lw=1.1); ell(ax, (a + b / 2, H + .4 * h), .22 if h == 1 else .4, .26 * h, 0, fc=NUC, z=6, lw=.7)
        T(ax, x0 + w / 2, y + 3.0, nm, BLUE, 10.5)
    V(ax, (13.55, 3.6), (14.35, 3.6), BLUE, 2, style="<|-|>")
    ax.set_ylim(-.3, 5); [(T(ax, a, .35, s, RED, 11), T(ax, a, -.08, t, "#333", 10, b=False)) for a, s, t in ((3.1, "STRATIFIED", "skin, oesophagus, vagina"), (14.0, "TRANSITIONAL", "urinary bladder, ureter"))]; return save(fig, p)


def junc(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 7.2))
    for x in (4.4, 7.0): poly(ax, [(x, 1.6), (x + .1, 1.5), (x + 2.3, 1.5), (x + 2.4, 1.6), (x + 2.4, 6.0), (x + 2.3, 6.1), (x + .1, 6.1), (x, 6.0)], fc="#FBE3E3", lw=1.6); ell(ax, (x + (.8 if x < 5 else 1.6), 3.4), .8, 1.1, 0, fc=NUC, z=5); [L(ax, (x + .2 + .16 * j, 6.1), (x + .2 + .16 * j, 6.35), lw=1.2) for j in range(13)]
    rect(ax, 3.6, 1.05, 6.6, .22, fc=BM, lw=1); T(ax, 6.9, .7, "basement membrane", "#8a6a12", 10.5); gx = 6.9
    [L(ax, (6.8, y), (7.0, y), c="#1F5FA8", lw=4, z=7) for y in (5.75, 5.6, 5.45)]; [ell(ax, (x, 4.75), .16, .5, 0, fc="#2E8B57", z=7) for x in (6.68, 7.12)]; [L(ax, (6.76, y), (7.04, y), c="#2E8B57", lw=1.6, z=7) for y in (4.6, 4.75, 4.9)]; [[L(ax, (x, 4.75 + d), (x + s * .7, 4.75 + 2 * d), c="#2E8B57", lw=1, z=6) for d in (-.15, 0, .15)] for x, s in ((6.6, -1), (7.2, 1))]
    [ell(ax, (x, 3.6), .2, .7, 0, fc="#C0392B", z=7) for x in (6.66, 7.14)]; [L(ax, (6.74, 3.35 + .12 * k), (7.06, 3.35 + .12 * k), c="#C0392B", lw=1.3, z=7) for k in range(5)]; [[wire(ax, [(x, 3.6 + d), (x + s * .4, 3.6 + 1.6 * d), (x + s * .75, 3.6 + 1.9 * d)], "#C0392B", 1.1, z=6) for d in (-.25, -.08, .08, .25)] for x, s in ((6.56, -1), (7.24, 1))]
    [rect(ax, 6.66, y, .48, .13, fc="#F4C24B", lw=.9, z=7) for y in (2.0, 2.2, 2.4)]; [V(ax, (6.45, y), (7.4, y), BLUE, 1, z=8) for y in (2.065, 2.465)]
    ell(ax, (8.9, 1.52), .8, .16, 0, fc="#8E44AD", z=7); [L(ax, (8.6 + .15 * k, 1.44), (8.6 + .15 * k, 1.2), c="#8E44AD", lw=1.6, z=7) for k in range(5)]
    for s, t, q, c in (("TIGHT JUNCTION\nstops leakage between cells", (6.85, 5.6), (3.6, 5.8), "#1F5FA8"), ("ADHERENS JUNCTION\nholds cells; signalling", (7.1, 4.75), (10.2, 5.4), "#2E8B57"), ("DESMOSOME\nstrong “button”: heart, skin", (6.66, 3.6), (3.6, 3.7), "#C0392B"), ("GAP JUNCTION\npores: ions pass cell to cell", (7.1, 2.25), (10.2, 3.3), "#B8860B"), ("HEMIDESMOSOME\nfixes cell to the basement\nmembrane (integrin)", (9.1, 1.5), (10.9, 1.6), "#8E44AD")): lab(ax, s, t, q)
    T(ax, 6.9, 6.8, "free (apical) surface", "#444", 10.5, b=False); return save(fig, p)


def ctree(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.4)); block(ax, 9, 4.9, 5.4, .7, "CONNECTIVE TISSUE", LB, 11)
    for x, s, f in ((3.4, "PROPER", LG), (10.2, "SUPPORTING", LY), (15.4, "FLUID", LR)): block(ax, x, 3.5, 3.4, .7, s, f, 11); wire(ax, [(9, 4.55), (9, 4.2), (x, 4.2), (x, 3.87)], INK, 1.3) if 0 else (L(ax, (9, 4.55), (9, 4.2)), L(ax, (9, 4.2), (x, 4.2)), V(ax, (x, 4.2), (x, 3.87), INK, 1.2))
    for x, X, s, f in ((3.4, 1.7, "Loose", LG), (3.4, 5.2, "Dense", LG), (10.2, 8.8, "Cartilage", LY), (10.2, 11.7, "Bone", LY), (15.4, 14.2, "Blood", LR), (15.4, 16.7, "Lymph", LR)): block(ax, X, 2.1, 2.2, .65, s, f, 11); L(ax, (x, 3.15), (x, 2.8)); L(ax, (x, 2.8), (X, 2.8)); V(ax, (X, 2.8), (X, 2.43), INK, 1.2)
    [T(ax, x, .95, s, "#333", 10, b=False) for x, s in ((1.7, "areolar\nadipose"), (5.2, "regular: tendon,\nligament\nirregular: dermis"), (8.8, "hyaline, elastic,\nfibrous, calcified"), (11.7, "compact\nspongy"), (14.2, "plasma is\nthe matrix"), (16.7, "no RBC"))]; return save(fig, p)


def areolar(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.4)); rect(ax, .5, .8, 9, 4.8, fc="#FFF6EE", lw=1.4, z=1)
    for pts in ([(.6, 1.6), (3, 2.2), (6, 1.8), (9.4, 2.6)], [(.6, 4.9), (3.5, 4.3), (6.5, 5.0), (9.4, 4.4)], [(2.2, .9), (3.0, 2.6), (2.6, 4.2), (3.4, 5.5)]): [wire(ax, [(x + (.09 * k if pts[0][0] > 1 else 0), y + (0 if pts[0][0] > 1 else .09 * k)) for x, y in pts], "#D98C8C", 1.4, z=2) for k in range(4)]
    for pts in ([(.6, 3.2), (3.4, 3.4), (5.2, 2.7), (9.4, 3.6)], [(6.8, .9), (6.4, 2.6), (7.2, 4.0), (6.8, 5.5)], [(5.2, 2.7), (4.8, 4.2), (5.4, 5.5)]): wire(ax, pts, "#E0A800", 2, z=2.5)
    x, y = 4.2, 3.3; blob(ax, [(x - 1.4, y + .1), (x - .4, y + .25), (x + .1, y + .9), (x + .3, y + .25), (x + 1.4, y + .2), (x + .4, y - .15), (x + .2, y - .9), (x - .3, y - .2)], fc="#F28FA8", z=5); ell(ax, (x, y + .04), .42, .26, 0, fc=NUC, z=6)
    x, y = 8.2, 4.1; blob(ax, [(x - .6, y), (x - .45, y + .5), (x - .1, y + .35), (x + .2, y + .65), (x + .55, y + .3), (x + .5, y - .3), (x + .1, y - .5), (x - .25, y - .35), (x - .6, y - .45)], fc="#BFD8F0", z=5); blob(ax, [(x - .2, y + .15), (x + .05, y + .02), (x + .25, y + .18), (x + .1, y - .15), (x - .15, y - .12)], fc=NUC, z=6)
    x, y = 8.0, 1.7; ell(ax, (x, y), 1.2, .85, 10, fc="#E9D5F2", z=5); circ(ax, (x, y), .17, fc=NUC, z=7); [circ(ax, (x + a, y + b), .06, fc="#5B2C83", ec="none", z=6) for a in np.arange(-.45, .5, .15) for b in (-.22, -.08, .1, .24) if a * a / .3 + b * b / .12 < 1]
    x, y = 1.6, 2.5; circ(ax, (x, y), .5, fc="#FFF3B0", z=5); ell(ax, (x - .4, y + .1), .16, .36, 15, fc=NUC, z=6); lab(ax, "FIBROBLAST: makes fibres", (4.4, 3.4), (3.9, 6.05), ha="center"); lab(ax, "MACROPHAGE:\neats germs", (8.2, 4.4), (10.0, 5.0)); lab(ax, "MAST CELL:\nheparin,\nhistamine", (8.3, 1.7), (10.0, 1.6)); lab(ax, "fat cell", (1.6, 2.4), (1.8, .4), ha="center"); lab(ax, "white fibre\n(collagen)", (9.0, 2.6), (10.0, 2.75)); lab(ax, "yellow fibre\n(elastin)", (9.0, 3.5), (10.0, 3.85))
    c = [(14.0, 4.6), (15.6, 4.7), (17.1, 4.4), (13.4, 3.2), (15.0, 3.2), (16.5, 3.0), (14.1, 1.8), (15.8, 1.7), (17.3, 1.9)]; [(circ(ax, q, .72, fc="#FFF3B0", lw=1.5), circ(ax, q, .6, fc="#FFFBE0", lw=.7), ell(ax, pt(q, .62, 60 + 47 * k), .16, .4, 60 + 47 * k, fc=NUC, z=6)) for k, q in enumerate(c)]; tube(ax, [(12.9, 2.3), (14.8, 2.45), (16.4, 2.32), (18.1, 2.6)], .16, fc="#E57373", z=3); lab(ax, "fat globule", (15.6, 4.8), (15.2, 6.0), ha="center"); lab(ax, "nucleus pushed\nto the side", tuple(pt(c[2], .62, 154)), (17.2, 5.95), ha="center")
    ax.set_ylim(-.3, 6.4); T(ax, 5.6, .0, "AREOLAR TISSUE", RED, 11.5); T(ax, 15.4, .5, "ADIPOSE TISSUE", RED, 11.5); return save(fig, p)


def tendon(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.4))
    for x0, c, wav in ((.6, "#F2E3DC", 0), (5.0, "#F6DC82", 1)):
        rect(ax, x0, 1.2, 3.4, 3.6, fc=c, lw=1.4, z=1); [wire(ax, [(x0 + .15 + .31 * k + .05 * wav * np.sin(t * 2), 1.2 + t) for t in np.linspace(0, 3.6, 8)], "#B98A7A" if not wav else "#C99A1E", 2, z=2) for k in range(11)]; [ell(ax, (x0 + .3 + .62 * k, 1.8 + 1.1 * j + (.5 if k % 2 else 0)), .12, .5, 0, fc=NUC, z=4) for k in range(5) for j in range(3)]
    rect(ax, 9.4, 1.2, 3.2, 3.6, fc="#F9E6E0", lw=1.4, z=1); rs = np.random.RandomState(3)
    for k in range(26): a = rs.uniform(0, 180); q = (rs.uniform(9.9, 12.1), rs.uniform(1.7, 4.3)); wire(ax, [pt(q, .45, a), q, pt(q, .45, a + 170)], "#B98A7A", 2, z=2)
    [ell(ax, (rs.uniform(9.9, 12.1), rs.uniform(1.6, 4.4)), .14, .4, rs.uniform(0, 180), fc=NUC, z=4) for _ in range(8)]
    x = 15.2; blob(ax, [(x - .6, 5.3), (x + .6, 5.3), (x + .45, 4.2), (x + .8, 3.5), (x + .6, 3.15), (x - .6, 3.15), (x - .8, 3.5), (x - .45, 4.2)], fc="#F4EBD0"); blob(ax, [(x - .7, 2.75), (x + .7, 2.75), (x + .5, 2.1), (x + .35, 1.2), (x - .35, 1.2), (x - .5, 2.1)], fc="#F4EBD0"); [wire(ax, [(x + s * .8, 3.6), (x + s * .95, 2.95), (x + s * .68, 2.4)], "#E0A800", 6, z=5) for s in (-1, 1)]; blob(ax, [(x - 1.5, 5.3), (x - .8, 5.3), (x - 1.0, 4.2), (x - 1.35, 3.8), (x - 1.6, 4.4)], fc="#D9595B"); wire(ax, [(x - 1.3, 3.9), (x - 1.2, 2.9), (x - .5, 1.9)], "white", 5, z=6); wire(ax, [(x - 1.3, 3.9), (x - 1.2, 2.9), (x - .5, 1.9)], "#8a8a8a", 1, z=7)
    lab(ax, "ligament:\nbone\nto bone", (x + .92, 3.0), (16.75, 2.1), ha="center"); lab(ax, "tendon:\nmuscle\nto bone", (x - 1.18, 2.9), (13.55, 1.75), ha="center"); ax.set_ylim(-.2, 5.5); T(ax, 15.2, .2, "AT A JOINT", RED, 11); [(T(ax, a, .8, s, RED, 11), T(ax, a, .3, t, "#333", 10, b=False)) for a, s, t in ((2.3, "TENDON", "parallel white fibres"), (6.7, "LIGAMENT", "elastic yellow fibres"), (11.0, "IRREGULAR", "dermis of skin"), (15.2, "", ""))]; return save(fig, p)


def cartil(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.6)); X = (.4, 6.4, 12.4); W = 5.0
    for i, x in enumerate(X):
        rect(ax, x, 1.2, W, 3.9, fc=("#DCEBF7", "#FBF3D2", "#F3E6EE")[i], lw=1.4, z=1); rs = np.random.RandomState(4 + i)
        if i < 2: rect(ax, x, 4.55, W, .55, fc="#F2A9BE", lw=1, z=2); [wire(ax, [(x, 4.65 + .13 * k), (x + W / 2, 4.7 + .13 * k), (x + W, 4.65 + .13 * k)], "#B5506E", 1, z=3) for k in range(3)]; [ell(ax, (x + .3 + .62 * k, 4.36), .34, .15, 0, fc="#C9A7DA", z=4, lw=.8) for k in range(8)]
        if i == 1:
            for k in range(46): a = rs.uniform(0, 180); q = (rs.uniform(x + .4, x + W - .4), rs.uniform(1.6, 3.9)); wire(ax, [pt(q, .36, a), q, pt(q, .36, a + 160)], "#D9A400", 1.3, z=2)
        if i == 2: [wire(ax, [(x + W * t, 1.35 + .19 * k + .1 * np.sin(6.28 * t + .4 * (k // 4))) for t in np.linspace(0, 1, 9)], "#C0798F", 1.6, z=2) for k in range(20) if k % 5 != 4]
        for q in {0: ((1.1, 3.4), (2.6, 3.5), (4.1, 3.3), (1.7, 2.2), (3.3, 2.3), (4.3, 1.8), (.7, 1.8)), 1: ((1.0, 3.4), (2.8, 3.2), (4.2, 2.6), (1.6, 2.0), (3.3, 1.8)), 2: ((1.0, 2.2), (2.5, 3.15), (3.9, 2.2), (4.1, 4.1), (1.3, 4.1))}[i]:
            c = (x + q[0], q[1]); ell(ax, c, .82 if i != 2 else .6, .62 if i != 2 else .36, 0, fc="white", z=4, lw=1.1); [(circ(ax, (c[0] + d, c[1] + e), .14, fc="#C9A7DA", z=5, lw=.8), circ(ax, (c[0] + d, c[1] + e), .05, fc=NUC, z=6, lw=0)) for d, e in (((-.17, .1), (.17, .1), (-.15, -.14), (.17, -.13)) if i == 0 else ((-.16, 0), (.16, 0)) if i == 1 else ((0, 0),))]
    lab(ax, "perichondrium", (3.9, 4.8), (4.6, 5.45), ha="center"); lab(ax, "chondroblast", (X[0] + 2.78, 4.36), (1.6, 5.45), ha="center"); lab(ax, "lacuna with\nchondrocytes", (X[0] + 4.2, 3.3), (5.9, 2.9), ha="center") if 0 else None
    T(ax, 5.9, 3.3, "", INK); lab(ax, "elastic fibres", (X[1] + 2.2, 2.7), (8.9, 5.45), ha="center"); lab(ax, "bundles of white fibres;\nno perichondrium", (X[2] + 2.0, 3.6), (14.9, 5.5), ha="center"); lab(ax, "lacuna with 2–8\nchondrocytes", (X[0] + 3.3, 2.1), (2.9, 1.45), ha="center") if 0 else None
    ax.set_ylim(-.2, 5.9); [(T(ax, x + W / 2, .75, s, RED, 11), T(ax, x + W / 2, .25, t, "#333", 10, b=False)) for x, s, t in zip(X, ("HYALINE", "ELASTIC", "FIBROCARTILAGE"), ("clear matrix: trachea, ribs", "ear pinna", "discs between vertebrae"))]; return save(fig, p)


def bone(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.6)); rect(ax, .4, .9, 9.0, 5.2, fc="#F3E3C0", lw=1.5, z=1)
    def ost(c, R, nr=4):
        circ(ax, c, R, fc="#F9EFD6", lw=1.5, z=3); [circ(ax, c, R * k / (nr + .6), fc="none", lw=.8, z=4) for k in range(2, nr + 1)]; circ(ax, c, R * .24, fc="white", lw=1.2, z=5)
        for k in range(1, nr + 1):
            r = R * (k + .55) / (nr + .6); n = 5 + 2 * k
            for j in range(n):
                a = 360 * j / n + 13 * k; q = pt(c, r, a); [L(ax, pt(q, .05, a + d), pt(q, R * .14, a + d), c="#6B4A2A", lw=.6, z=5) for d in (0, 40, -40, 180, 140, 220)]; ell(ax, q, .11, .26, a, fc="#3E2A18", lw=0, z=6)
        circ(ax, (c[0] - R * .08, c[1]), R * .07, fc=RED, z=7, lw=.6); circ(ax, (c[0] + R * .08, c[1] + .03), R * .07, fc=BLUE, z=7, lw=.6); circ(ax, (c[0], c[1] - R * .12), R * .045, fc="#F4C24B", z=7, lw=.6)
    ost((3.3, 3.6), 2.1); ost((7.4, 4.3), 1.55, 3); ost((7.0, 1.95), .95, 2); rect(ax, .4, 5.8, 9, .3, fc="#E8B48A", lw=1, z=8)
    for s, t, q in (("periosteum", (9.2, 5.95), (10.0, 6.0)), ("lamella", (8.72, 4.75), (10.0, 5.1)), ("lacuna (osteocyte)", tuple(pt((7.4, 4.3), 1.55 * 3.55 / 3.6, 0 + 39)), (10.0, 4.2))): lab(ax, s, t, q) if s != "lacuna (osteocyte)" else None
    q = pt((7.4, 4.3), 1.55 * 2.55 / 3.6, 26 - 40); lab(ax, "lacuna with osteocyte", pt((7.4, 4.3), 1.55 * 2.55 / 3.6, 26), (10.0, 4.25)); lab(ax, "canaliculi", pt((7.4, 4.3), 1.55 * 2.55 / 3.6 + .17, -14), (10.0, 3.5)); lab(ax, "Haversian canal: artery,\nvein, nerve", (7.4, 4.1), (10.0, 2.4)); lab(ax, "osteon =\nHaversian system", (7.6, 1.6), (10.0, 1.2))
    x, y = 15.6, 3.3; blob(ax, [(x - .9, 6.2), (x - .35, 6.5), (x, 6.3), (x + .35, 6.5), (x + .9, 6.2), (x + .75, 5.4), (x + .42, 4.6), (x + .42, 2.4), (x + .8, 1.5), (x + .7, .9), (x, .8), (x - .7, .9), (x - .8, 1.5), (x - .42, 2.4), (x - .42, 4.6), (x - .75, 5.4)], fc="#F3E3C0"); [pack(ax, lambda a, b, l=l, h=h: l < b < h and abs(a - x) < w, (x - .8, x + .8, l, h), .24, fc="#E57373", ec="#F3E3C0", lw=.6, jit=.25, shrink=.72, z=5) for l, h, w in ((5.45, 6.2, .6), (.95, 1.75, .5))]; rect(ax, x - .2, 2.4, .4, 2.5, fc="#FFE9A8", lw=1, z=5)
    lab(ax, "spongy bone:\ntrabeculae,\nred marrow", (x + .5, 5.8), (16.7, 4.9)); lab(ax, "compact\nbone", (x + .32, 3.4), (16.5, 3.3)); lab(ax, "marrow\ncavity", (x, 2.8), (16.5, 2.2))
    ax.set_ylim(-.1, 6.7); T(ax, 4.9, .4, "T.S. COMPACT BONE", RED, 11.5); T(ax, x, .35, "LONG BONE (L.S.)", RED, 11.5); return save(fig, p)


def skel(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.2)); y = 4.9; rect(ax, .6, y - .65, 7.4, 1.3, fc="#E99A9A", lw=1.6, z=2); [rect(ax, .75 + .5 * k, y - .63, .24, 1.26, fc="#A84444", lw=0, z=3) for k in range(15)]; [ell(ax, (x, y + s * .5), .7, .2, 0, fc=NUC, z=6) for x, s in ((1.8, 1), (3.6, -1), (5.4, 1), (7.0, -1))]; lab(ax, "many nuclei\nat the edge", (5.5, y + .5), (9.0, 5.7)); lab(ax, "striations", (7.55, y - .1), (9.0, 4.6)); T(ax, 4.3, 3.9, "ONE FIBRE (syncytial, cylindrical, unbranched)", RED, 10.5)
    L(ax, (3.2, 3.6), (1.0, 3.15), ls=":"); L(ax, (5.2, 3.6), (15.4, 3.15), ls=":"); x0, x1 = 1.2, 15.2; m = (x0 + x1) / 2; ys = (2.7, 2.2, 1.7); rect(ax, x0, 1.4, x1 - x0, 1.6, fc="#FFF7F2", lw=0, z=1); rect(ax, m - 4.2, 1.4, 8.4, 1.6, fc="#F3C7C7", lw=0, z=1.5); rect(ax, m - 1.2, 1.4, 2.4, 1.6, fc="#FBE6E6", lw=0, z=1.6)
    for x in (x0, x1): ax.plot([x + (.12 if k % 2 else -.12) for k in range(9)], np.linspace(1.35, 3.05, 9), color=BLUE, lw=3, zorder=6)
    for v in ys: L(ax, (m - 4.2, v), (m + 4.2, v), c="#A02828", lw=6, z=4)
    for v in (2.95, 2.45, 1.95, 1.45): L(ax, (x0, v), (m - 1.2, v), c="#2E7D32", lw=2.4, z=4); L(ax, (m + 1.2, v), (x1, v), c="#2E7D32", lw=2.4, z=4)
    L(ax, (m, 1.35), (m, 3.05), c=INK, lw=2, z=6); T(ax, x0, .95, "Z line", BLUE, 10.5); T(ax, x1, .95, "Z line", BLUE, 10.5); T(ax, m, 3.3, "M line", INK, 10)
    for a, b, h, s in ((m - 1.2, m + 1.2, 1.0, "H zone"), (m - 4.2, m + 4.2, .45, "A band (dark): myosin + actin"), (x0 + .15, m - 4.25, .45, "½ I band"), (m + 4.25, x1 - .15, .45, "½ I band"), (x0, x1, -.2, "SARCOMERE: Z line to Z line")): V(ax, (a, h + .2), (b, h + .2), GREY, 1.1, style="<|-|>"); ax.text((a + b) / 2, h - .02, s, fontsize=10.5, ha="center", va="center", fontweight="bold", color=INK, zorder=9, bbox=dict(fc="white", ec="none", pad=.6))
    lab(ax, "thick: myosin", (m + 3.6, 2.2), (15.9, 2.6)); lab(ax, "thin: actin\n(I band: only actin)", (m + 6.2, 1.95), (15.9, 1.7)); ax.set_ylim(-.6, 6.2); ax.set_xlim(0, 18.6); return save(fig, p)


def muscles(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 4.8))
    for j, (x, y) in enumerate(((.4, 4.0), (2.6, 3.45), (.6, 2.9), (2.7, 2.35), (.5, 1.8))): blob(ax, [(x, y), (x + 1.4, y + .22), (x + 2.6, y + .3), (x + 3.8, y + .22), (x + 5.2, y), (x + 3.8, y - .22), (x + 2.6, y - .3), (x + 1.4, y - .22)], fc="#F2A9A9"); ell(ax, (x + 2.6, y), .8, .26, 0, fc=NUC, z=6)
    lab(ax, "one central nucleus", (5.3, 3.45), (6.6, 4.5), ha="center"); lab(ax, "no striations;\nspindle shape", (7.2, 2.45), (8.6, 1.6), ha="center")
    F0 = "#E99A9A"
    for y in (4.0, 2.9, 1.8): tube(ax, [(10.0, y), (17.2, y)], .62, fc=F0, z=2)
    for x, a, b in ((11.6, 4.0, 2.9), (14.6, 2.9, 1.8), (15.2, 4.0, 2.9), (12.0, 2.9, 1.8)): tube(ax, [(x, a), (x + .35, (a + b) / 2), (x + .9, b)], .42, fc=F0, z=2, lw=1.2)
    for y in (4.0, 2.9, 1.8): rect(ax, 10.05, y - .27, 7.1, .54, fc=F0, lw=0, z=3); [L(ax, (10.2 + .2 * k, y - .27), (10.2 + .2 * k, y + .27), c="#B25555", lw=1.1, z=4) for k in range(35)]
    for x, y in ((11.2, 4.0), (13.6, 4.0), (16.2, 4.0), (12.6, 2.9), (14.4, 2.9), (16.6, 2.9), (11.0, 1.8), (13.4, 1.8), (16.0, 1.8)): ax.plot([x, x, x + .1, x + .1], [y + .31, y, y, y - .31], color="#1F3A8A", lw=3.2, zorder=7)
    [ell(ax, q, .5, .24, 0, fc=NUC, z=6) for q in ((12.4, 4.0), (15.0, 4.0), (11.3, 2.9), (13.5, 2.9), (15.5, 2.9), (12.2, 1.8), (14.7, 1.8))]; lab(ax, "intercalated disc", (13.65, 4.1), (13.4, 4.75), ha="center"); lab(ax, "branch", (11.9, 3.55), (9.3, 4.6), ha="center")
    ax.set_ylim(-.1, 4.95); [(T(ax, a, .9, s, RED, 11), T(ax, a, .35, t, "#333", 10, b=False)) for a, s, t in ((4.0, "SMOOTH MUSCLE", "gut, blood vessels, iris, uterus: involuntary"), (13.6, "CARDIAC MUSCLE", "heart only: striated but involuntary"))]; return save(fig, p)


def neuron(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 5.6)); c = (3.2, 3.0); N_ = "#F8D9A0"
    for a, l in ((60, 1.7), (100, 1.8), (145, 1.8), (190, 1.9), (235, 1.8), (285, 1.7)):
        e = pt(c, l, a); tube(ax, [pt(c, .5, a), e], .2, fc=N_, taper=(.42, .1), z=3); [wire(ax, [e, pt(e, .35, a + d), pt(e, .62, a + 1.5 * d)], "#8a5a1a", 1.7, z=3) for d in (-38, 0, 38)]
    tube(ax, [(3.7, 2.95), (5.2, 2.9), (14.6, 2.9)], .22, fc=N_, taper=(.5, .2), z=3); blob(ax, [pt(c, .98 + .1 * (k % 2), a) for k, a in enumerate(range(0, 360, 30))], fc=N_, z=4); circ(ax, c, .4, fc="#C9A7DA", z=6); circ(ax, c, .13, fc=NUC, z=7); rs = np.random.RandomState(2); [ell(ax, pt(c, rs.uniform(.55, .85), a), .16, .09, a, fc="#4A6FB5", z=6, lw=.4) for a in range(10, 360, 28)]
    for k in range(4): x = 5.5 + 2.25 * k; blob(ax, [(x, 2.9), (x + .15, 3.35), (x + .8, 3.45), (x + 1.8, 3.35), (x + 1.95, 2.9), (x + 1.8, 2.45), (x + .8, 2.35), (x + .15, 2.45)], fc="#BFE0F5", z=5); rect(ax, x + .02, 2.81, 1.92, .18, fc=N_, lw=.6, z=6); ell(ax, (x + 1.0, 3.42), .5, .18, 0, fc=NUC, z=7)
    for d in (-.9, -.3, .3, .9): wire(ax, [(14.6, 2.9), (15.5, 2.9 + d * .7), (16.4, 2.9 + d * 1.5)], "#8a5a1a", 2, z=3); circ(ax, (16.45, 2.9 + d * 1.55), .16, fc=N_, z=6)
    for s, t, q, h in (("dendrites", pt(c, 2.2, 100), (4.9, 5.2), "left"), ("cyton (cell body)", (3.7, 3.6), (5.4, 4.6), "left"), ("Nissl's granules (RNA)", pt(c, .7, 300), (4.6, .5), "left"), ("nucleus", c, (.9, .25), "center"), ("axon hillock", (4.3, 2.9), (5.3, 1.3), "left"), ("Schwann cell nucleus", (8.8, 3.42), (8.8, 4.9), "center"), ("myelin sheath", (10.6, 3.2), (11.9, 4.4), "center"), ("node of Ranvier", (9.88, 2.8), (9.4, 1.3), "center"), ("axon", (12.13, 2.9), (12.3, 1.3), "center"), ("telodendron\n(axon endings)", (16.0, 3.7), (16.2, 5.1), "center")): lab(ax, s, t, q, ha=h)
    V(ax, (6.5, .35), (14.5, .35), BLUE, 2.4) if 0 else V(ax, (13.2, 1.9), (16.0, 1.0), BLUE, 0) if 0 else None; V(ax, (9.6, .6), (15.6, .6), BLUE, 2.4); T(ax, 12.6, .2, "impulse travels: dendrite → cyton → axon", BLUE, 10.5); ax.set_ylim(-.1, 5.6); return save(fig, p)


def ntypes(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 5)); N_ = "#F8D9A0"; W = lambda pts, w=2: wire(ax, pts, "#8a5a1a", w, z=3); br = lambda q, a, l=.5, n=(-35, 0, 35): [W([q, pt(q, l, a + d)], 1.6) for d in n]; so = lambda q, r=.42: (circ(ax, q, r, fc=N_, z=5), circ(ax, q, r * .4, fc=NUC, z=6))
    y = 3.9; so((3.0, y + .75)); W([(3.0, y + .4), (3.0, y)], 3); W([(.9, y), (5.2, y)], 3); br((.9, y), 180); br((5.2, y), 0); y = 2.4; so((3.0, y)); W([(1.0, y), (2.6, y)], 3); W([(3.4, y), (5.2, y)], 3); br((1.0, y), 180); br((5.2, y), 0); y = .85; [(br(pt((2.4, y), .75, a), a, .3), W([(2.4, y), pt((2.4, y), .75, a)], 3)) for a in (60, 120, 180, 240, 300)]; so((2.4, y)); W([(2.8, y), (5.2, y)], 3); br((5.2, y), 0)
    for h, s, t in ((4.0, "UNIPOLAR", "dorsal root ganglion"), (2.5, "BIPOLAR", "retina, nose lining"), (.95, "MULTIPOLAR", "brain, spinal cord")): T(ax, 6.1, h + .2, s, RED, 11, ha="left"); T(ax, 6.1, h - .2, t, "#333", 10, b=False, ha="left")
    c = (13.2, 2.5); circ(ax, c, 2.2, fc="#F6E1B5", lw=2.4); F_ = [((12.3, 3.4), .85), ((14.1, 3.3), .8), ((12.4, 1.6), .85), ((14.1, 1.55), .75)]; [(circ(ax, q, r, fc="#FBF6E6", lw=2, ec="#8A5AA0", z=4), pack(ax, lambda a, b, q=q, r=r: (a - q[0]) ** 2 + (b - q[1]) ** 2 < (r - .12) ** 2, (q[0] - r, q[0] + r, q[1] - r, q[1] + r), .3, fc="#BFE0F5", ec=INK, lw=.8, jit=.15, shrink=.85, z=5, dots=("#C98A1E", .055, 1))) for q, r in F_]; circ(ax, (13.2, 2.5), .16, fc=RED, z=6); circ(ax, (13.2, .75), .16, fc=BLUE, z=6)
    lab(ax, "epineurium: whole nerve", (15.0, 3.75), (15.7, 4.6)); lab(ax, "perineurium: one bundle\n(fascicle)", (14.88, 3.1), (15.7, 3.3)); lab(ax, "endoneurium:\neach fibre", (14.3, 1.5), (15.7, 1.9)); lab(ax, "blood vessel", (13.3, .75), (15.7, .6)); T(ax, 13.2, -.05, "T.S. OF A NERVE", RED, 11.5); ax.set_ylim(-.35, 5.2); ax.set_xlim(0, 19.6); return save(fig, p)


ALL = dict(simple=simple, gland=gland, compound=compound, junc=junc, ctree=ctree, areolar=areolar, tendon=tendon, cartil=cartil, bone=bone, skel=skel, muscles=muscles, neuron=neuron, ntypes=ntypes)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
