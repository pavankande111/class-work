"""Figures: Biology XI Ch 3 Kingdom Plantae"""
from bf import *


def chart(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 7)); block(ax, 9.6, 6.4, 5.4, .95, "KINGDOM PLANTAE", LY, 13)
    for x, s, t, c in ((4.9, "CRYPTOGAMAE", "spores, hidden sex organs", LG), (14.6, "PHANEROGAMAE", "seeds, visible reproductive parts", LB)): L(ax, (9.6, 5.9), (9.6, 5.6), (x, 5.6), (x, 5.2), c=GREY, lw=1.6); block(ax, x, 4.5, 6.6, 1.35, "", c); T(ax, x, 4.8, s, INK, 12.5); T(ax, x, 4.2, t, "#333", 10.5, False)
    for x, s, q, c in ((1.8, "Thallophyta", 4.9, "#D7ECD0"), (4.9, "Bryophyta", 4.9, "#D7ECD0"), (8.0, "Pteridophyta", 4.9, "#D7ECD0"), (12.4, "Gymnospermae", 14.6, "#CFE0F2"), (16.7, "Angiospermae", 14.6, "#CFE0F2")): L(ax, (q, 3.8), (q, 3.5), (x, 3.5), (x, 3.15), c=GREY, lw=1.5); block(ax, x, 2.7, 3.0 if x < 9 else 3.7, .9, s, c, 11.5)
    T(ax, 3.35, 1.85, "non-vascular", ORANGE, 10.5); T(ax, 8.0, 1.85, "vascular", ORANGE, 10.5); T(ax, 12.4, 1.85, "vascular, naked seed", ORANGE, 10.5)
    for x, s in ((14.9, "Dicotyledonae"), (18.0, "Monocot-\nyledonae") if 0 else (17.75, "Monocotyledonae")): L(ax, (16.7, 2.25), (16.7, 1.4), (x, 1.4), (x, 1.1), c=GREY, lw=1.4); T(ax, x, .7, s, INK, 10.5)
    return save(fig, p)


def chlamy(p):
    fig, ax = canvas(6, None, (0, 12), (0, 8)); q = [(6 + 2.3 * np.cos(t), 3.2 + 2.9 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 40)[:-1]]; blob(ax, q, fc="#F7FBEF", lw=2.4)
    blob(ax, [(4.0, 4.1), (4.05, 2.6), (4.9, 1.1), (6, .6), (7.1, 1.1), (7.95, 2.6), (8.0, 4.1), (7.4, 4.35), (7.1, 3.0), (6, 2.35), (4.9, 3.0), (4.6, 4.4)], fc="#7DBB5B", z=3); circ(ax, (6, 3.9), .75, fc="#C9B3E0", z=4); circ(ax, (6, 3.9), .25, fc=PURPLE, z=5); circ(ax, (6, 1.4), .48, fc="#EAF3C5", lw=1.4, z=5)
    for s in (-1, 1): wire(ax, [(6 + s * .25, 6.0), (6 + s * 1.0, 7.1), (6 + s * 2.0, 6.9), (6 + s * 2.8, 7.7)], INK, 1.8); circ(ax, (6 + s * .5, 5.45), .2, fc="white", lw=1.2, z=5)
    ell(ax, (4.35, 3.9), .45, .22, 80, fc=RED, z=6)
    lab(ax, "flagella (2)", (8.0, 6.92), (9.0, 7.2)); lab(ax, "contractile\nvacuole", (6.6, 5.4), (8.6, 5.7)); lab(ax, "nucleus", (6.6, 3.9), (9.0, 4.2)); lab(ax, "cup-shaped\nchloroplast", (7.6, 2.4), (9.0, 2.5)); lab(ax, "pyrenoid\n(starch)", (6.3, 1.3), (9.0, .9)); lab(ax, "eye spot", (4.3, 3.9), (3.0, 4.2)); lab(ax, "cell wall", (3.85, 2.2), (3.0, 1.8)); return save(fig, p)


def spiro(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (-.2, 6)); rect(ax, .6, .9, 15.4, 3.6, fc="#DDF0E4", ec="#7FB79A", lw=1.2); rect(ax, .6, 1.2, 15.4, 3.0, fc="#F8FCF2", lw=2.2)
    for x in (3.4, 12.9): L(ax, (x, 1.2), (x, 4.2), lw=2.2)
    for x0, x1, n in ((3.6, 12.7, 2.5), (.6, 3.2, .8), (13.1, 16, .8)):
        for ph in (0, np.pi):
            t = np.linspace(0, 1, 260); x = x0 + (x1 - x0) * t; y = 2.7 + 1.18 * np.sin(2 * np.pi * n * t + ph); ax.plot(x, y, color="#4E9A3A", lw=5.5, zorder=3); ax.plot(x, y, color="#7CC05E", lw=3.4, zorder=3.1)
            for i in range(12, 250, 26 if n > 1 else 80): dot(ax, (x[i], y[i]), c="#F4F2C0", r=4, z=4); ax.plot(x[i], y[i], "o", ms=4, mfc="#F4F2C0", mec=INK, mew=.6, zorder=4)
    circ(ax, (8.15, 2.7), .42, fc="#C9B3E0", z=6)
    for a in (25, 80, 155, 205, 280, 335): L(ax, pt((8.15, 2.7), .42, a), pt((8.15, 2.7), 1.45, a), c=GREY, lw=1.3)
    lab(ax, "mucilage sheath", (2.4, 4.35), (2.6, 5.4), ha="center"); lab(ax, "cell wall", (4.6, 4.2), (5.2, 5.4)); lab(ax, "spiral chloroplast", (9.0, 3.8) if 0 else (6.55, 3.55), (8.6, 5.4)); lab(ax, "pyrenoid", (11.2, 2.4) if 0 else (3.6 + 9.1 * 194 / 259, 2.7 + 1.18 * np.sin(5 * np.pi * 194 / 259)), (13.0, 5.4)); lab(ax, "nucleus", (8.2, 2.4), (7.0, .35), ha="center"); lab(ax, "cytoplasmic strand", (9.1, 2.35), (11.0, .35), ha="center"); lab(ax, "vacuole", (5.0, 2.0), (4.2, .35), ha="center"); return save(fig, p)


def green(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7)); circ(ax, (2.5, 3.9), 1.9, fc="#EDF7E6")
    for r, n in ((1.72, 22), (1.2, 15), (.65, 8), (0, 1)):
        for a in np.linspace(0, 360, n, endpoint=False): circ(ax, pt((2.5, 3.9), r, a), .13, fc="#5FA744", lw=.6, z=4)
    for c in ((1.9, 3.3), (3.2, 4.4)):
        circ(ax, c, .42, fc="#D8EDC9", z=5); [circ(ax, pt(c, .24, a), .07, fc=GREEN, lw=.3, z=6) for a in range(0, 360, 60)]
    lab(ax, "daughter\ncolony", (3.2, 4.6), (4.2, 6.1), ha="center", fs=9.5); T(ax, 2.5, .8, "Volvox\n(colonial)", RED, 11)
    for i in range(7):
        y = 1.5 + i * .68; rect(ax, 6.4, y, 1.1, .68, fc="#F4FAEE", lw=1.3)
        if i: wire(ax, [(6.55, y + .1), (6.62, y + .5), (6.95, y + .58), (7.28, y + .5), (7.35, y + .1)], "#4E9A3A", 3.6)
    lab(ax, "girdle-shaped\nchloroplast", (7.3, 4.4), (8.0, 5.6), fs=9.5); lab(ax, "holdfast", (6.8, 1.65), (5.6, 2.5), fs=9.5); T(ax, 7.0, .8, "Ulothrix\n(filament)", RED, 11)
    circ(ax, (10.9, 3.9), .95, fc="#F4FAEE"); blob(ax, [(10.15, 4.2), (10.2, 3.3), (10.9, 3.05), (11.6, 3.3), (11.65, 4.2), (11.3, 4.0), (10.9, 3.55), (10.5, 4.0)], fc="#7CC05E", z=4); circ(ax, (10.95, 4.35), .22, fc="#C9B3E0", z=4); T(ax, 10.9, .8, "Chlorella\n(unicellular, non-motile)", RED, 11)
    L(ax, (15.6, 1.4), (15.6, 6.4), c="#4E9A3A", lw=4)
    for y in (2.4, 3.8, 5.2):
        for s in (-1, 1):
            for a, l in ((25, 1.7), (50, 1.4)): wire(ax, [(15.6, y), pt((15.6, y), l * .5, 90 - s * (90 - a) if 0 else (a if s > 0 else 180 - a)), pt((15.6, y), l, (a + 12) if s > 0 else 168 - a)], "#6BB04E", 3)
    ell(ax, (16.45, 4.55), .36, .62, -20, fc="#E9C46A", z=6); circ(ax, (16.5, 3.92), .19, fc="#E76F51", z=6); lab(ax, "oogonium\n(above)", (16.6, 4.65), (17.0, 5.7), fs=9.5); lab(ax, "antheridium\n(below)", (16.65, 3.88), (17.0, 2.6), fs=9.5); T(ax, 15.6, .8, "Chara\n(monoecious)", RED, 11); return save(fig, p)


def brown(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7.4)); C = "#A9793A"
    for dx, a in ((-.55, 12), (.55, -12)):
        t = np.linspace(0, 1, 40); w = .55 * np.sin(np.pi * t**.7) * (1 + .1 * np.sin(24 * t)); u = np.array([np.sin(np.radians(-a)), np.cos(np.radians(a))]); n = np.array([u[1], -u[0]]); P = np.array([3, 2.4]) + np.outer(t * 4.5, u); poly(ax, np.vstack([P + np.outer(w, n), (P - np.outer(w, n))[::-1]]), fc="#C79A55", ec="#6E4A1E")
    L(ax, (3, 1.3), (3, 2.45), c="#6E4A1E", lw=5)
    for a in (200, 225, 250, 275, 300, 335): wire(ax, [(3, 1.35), pt((3, 1.35), .45, a), pt((3, 1.3), .85, a + 5)], "#6E4A1E", 2)
    lab(ax, "frond\n(lamina)", (3.9, 5.4), (5.2, 5.6)); lab(ax, "stipe", (3.05, 1.9), (4.6, 2.3)); lab(ax, "holdfast", (3.5, .85), (4.6, .95)); T(ax, 1.0, 5.0, "Laminaria", RED, 12)
    def br(x, y, a, l, d):
        q = pt((x, y), l, a); L(ax, (x, y), q, c="#6E4A1E", lw=7.5 - d); L(ax, (x, y), q, c="#C79A55", lw=5.5 - d)
        if d < 3: br(*q, a + 24, l * .82, d + 1); br(*q, a - 24, l * .82, d + 1)
        else: ell(ax, pt(q, .18, a), .62, .34, a, fc="#E0B96B", ec="#6E4A1E", z=5)
        if d == 1:
            m = pt((x, y), l * .55, a); [circ(ax, pt(m, .22, a + s * 90), .17, fc="#F1D9A0", ec="#6E4A1E", lw=1, z=5) for s in (-1, 1)]
    br(9.6, 1.4, 90, 1.7, 0); ell(ax, (9.6, 1.25), 1.0, .35, 0, fc="#6E4A1E"); lab(ax, "receptacle", (11.05, 6.15), (12.0, 6.9), ha="left"); lab(ax, "air bladder", (9.3, 4.25) if 0 else (10.1, 3.75), (11.7, 3.4)); T(ax, 9.6, .6, "Fucus", RED, 12)
    L(ax, (15.4, 1.2), (15.4, 6.4), c="#6E4A1E", lw=2.4)
    for i, y in enumerate(np.arange(1.9, 6.2, .55)):
        s = 1 if i % 2 else -1; wire(ax, [(15.4, y), (15.4 + s * .6, y + .5), (15.4 + s * 1.2, y + .7)], "#8A5E2A", 1.7); wire(ax, [(15.4 + s * .6, y + .5), (15.4 + s * .8, y + .9)], "#8A5E2A", 1.3)
    T(ax, 15.4, .6, "Ectocarpus\n(branched filament)", RED, 11); return save(fig, p)


def liver(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.6)); G = "#79B45A"
    def th(x, y, a, l, d, w):
        q = pt((x, y), l, a); tube(ax, [(x, y), pt((x, y), l / 2, a), q], w, fc=G, ec=DG, lw=1.2, z=3 + d * .1); L(ax, (x, y), q, c=DG, lw=.9, z=6)
        if d: th(*q, a + 32, l * .75, d - 1, w * .9); th(*q, a - 32, l * .75, d - 1, w * .9)
    for a in (30, 90, 150): th(2.9, 2.6, a, .95, 1, .75)
    for x in (2.2, 2.6, 3.0, 3.4): wire(ax, [(x, 2.4), (x + .08, 1.9), (x - .05, 1.5)], BRN, 1.1)
    lab(ax, "thallus", (4.2, 3.5), (4.6, 4.6), fs=9.5); lab(ax, "rhizoids\n(unicellular)", (3.4, 1.7), (4.3, 1.7), fs=9.5); T(ax, 2.9, .6, "Riccia", RED, 11.5)
    tube(ax, [(6.7, 2.3), (8.2, 2.5), (9.7, 2.4), (11.2, 2.7)], .75, fc=G, ec=DG); L(ax, (9.0, 2.5), (9.0, 5.2), c=DG, lw=3.2)
    for a in range(-10, 191, 25): L(ax, (9.0, 5.2), pt((9.0, 5.15), .95, a), c=DG, lw=3)
    L(ax, (10.7, 2.7), (10.7, 4.6), c=DG, lw=3.2); blob(ax, [(9.95, 4.7), (10.7, 4.55), (11.45, 4.7), (11.3, 4.95), (10.7, 5.0), (10.1, 4.95)], fc="#A7D08B", ec=DG, z=5)
    poly(ax, [(7.45, 2.75), (8.25, 2.75), (8.1, 2.5), (7.6, 2.5)], "#BFE3A5", lw=1.2, z=7); [circ(ax, (7.65 + .2 * i, 2.8), .09, fc=GREEN, lw=.4, z=8) for i in range(3)]
    for x in (7.2, 8.2, 9.4, 10.6): wire(ax, [(x, 2.15), (x + .08, 1.7), (x - .05, 1.35)], BRN, 1.1)
    lab(ax, "archegoniophore\n(female)", (8.6, 5.9), (7.4, 6.1), fs=9.5); lab(ax, "antheridiophore\n(male)", (11.2, 4.85), (11.7, 5.8), fs=9.5, ha="left"); lab(ax, "gemma cup", (7.6, 2.85), (6.9, 3.8), fs=9.5, ha="center"); T(ax, 9, .6, "Marchantia (male and female plants are separate)", RED, 11.5)
    blob(ax, [(13.9, 2.3), (14.8, 2.9), (16.0, 2.7), (17.4, 2.9), (18.2, 2.3), (17.2, 1.9), (16, 2.0), (14.8, 1.8)], fc=G, ec=DG)
    for x, h in ((15.0, 2.6), (16.0, 3.1), (17.0, 2.4)): poly(ax, [(x - .16, 2.45), (x + .16, 2.45), (x + .04, 2.45 + h), (x - .04, 2.45 + h)], "#5B8E3E", ec=DG, lw=1.2, z=5)
    lab(ax, "horn-like\nsporophyte", (16.95, 4.3), (17.4, 5.6), fs=9.5, ha="center"); T(ax, 16, .6, "Anthoceros (hornwort)", RED, 11.5); return save(fig, p)


def funaria(p):
    fig, ax = canvas(7.4, None, (0, 14.8), (0, 9.4)); x = 7; L(ax, (x, 1.8), (x, 5.0), c=DG, lw=4)
    for i in range(13):
        y = 2.1 + i * .24
        for s in (1, -1): leaf(ax, (x, y), 48 if s > 0 else 132, .95, .3, veins=0, z=4 + i * .02, lw=.8)
    L(ax, (x, 5.0), (x + .1, 7.6), c="#A5562A", lw=2.6); blob(ax, [(7.1, 7.55), (7.5, 7.8), (8.1, 7.7), (8.6, 7.25), (8.3, 6.95), (7.7, 7.1), (7.25, 7.3)], fc="#D9A441", ec="#7A4A12", z=6); poly(ax, [(8.5, 7.35), (8.32, 6.95), (8.75, 6.9)], "#8C3B1B", z=7)
    for a in (-115, -100, -85, -65): wire(ax, [(x, 1.85), pt((x, 1.85), .7, a), pt((x, 1.85), 1.4, a + 8)], BRN, 1.4)
    lab(ax, "capsule (spores\nby meiosis)", (7.9, 7.75), (8.9, 8.6)); lab(ax, "operculum (lid)", (8.7, 7.05), (9.5, 7.0)); lab(ax, "seta", (7.08, 6.4), (8.8, 6.0)); lab(ax, "foot (inside the\nleafy shoot)", (7.02, 5.0), (9.0, 4.9)); lab(ax, "leaf-like phylloid", (7.65, 3.6), (9.0, 3.6)); lab(ax, "stem-like cauloid", (7.0, 2.3), (9.0, 2.4)); lab(ax, "rhizoids (multicellular,\nbranched)", (7.5, .8), (9.0, 1.0))
    for a, b, s, c in ((5.0, 8.1, "SPOROPHYTE\n(2n)", ORANGE), (.6, 4.9, "GAMETOPHYTE\n(n)", GREEN)): V(ax, (5.4, a), (5.4, b), c, 1.6, style="<|-|>", ms=9); T(ax, 3.3, (a + b) / 2, s, c, 11.5)
    return save(fig, p)


def fern(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 8.6)); tube(ax, [(3.4, 1.7), (4.6, 1.75), (5.8, 1.6)], .55, fc="#A87B4B", ec=BRN)
    for x0, pts in ((4.2, [(4.2, 1.9), (3.7, 4.2), (2.2, 7.4)]), (4.7, [(4.7, 1.9), (4.9, 4.6), (5.4, 8.0)]), (5.1, [(5.1, 1.9), (6.2, 4.0), (8.0, 6.4)])):
        q = wire(ax, pts, "#6B4A22", 2); d = np.gradient(q, axis=0)
        for i in range(60, 236, 8):
            a = np.degrees(np.arctan2(d[i, 1], d[i, 0])); l = 1.05 * np.sin(np.pi * ((i - 40) / 215)**.8) + .12
            for s in (1, -1): leaf(ax, tuple(q[i]), a + s * 68, l, .24, veins=0, z=4, lw=.6)
    wire(ax, [(5.6, 1.8), (6.4, 2.7), (6.9, 3.0), (7.2, 2.7), (6.95, 2.5), (6.8, 2.7)], DG, 3)
    for x in np.arange(3.6, 5.8, .3): wire(ax, [(x, 1.5), (x + .1, 1.0), (x - .06, .5)], BRN, 1.1)
    lab(ax, "frond (pinnate\ncompound leaf)", (6.0, 7.2) if 0 else (5.9, 6.9), (7.6, 7.9)); lab(ax, "rhizome", (5.7, 1.6), (7.4, 1.5)); lab(ax, "adventitious roots", (5.2, .8), (7.4, .6)); lab(ax, "young leaf coiled\n(circinate)", (7.15, 2.9), (8.3, 3.0))
    leaf(ax, (13.4, 1.6), 90, 5.6, 2.1, fc="#9CCB78", veins=8)
    for i in range(8):
        for s in (-1, 1): ell(ax, (13.4 + s * (.45 + .1 * np.sin(i)), 2.5 + i * .5), .3, .22, 0, fc="#8B4513", z=6)
    lab(ax, "sori: groups of\nsporangia", (13.95, 4.5), (15.0, 5.0)); T(ax, 13.4, .8, "Lower side of a pinna", RED, 11); return save(fig, p)


def pter(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 7)); L(ax, (2.6, 1.6), (2.6, 5.4), c="#7BA05B", lw=6)
    for y in np.arange(1.9, 5.4, .75):
        poly(ax, [(2.35, y), (2.85, y), (2.9, y + .22), (2.3, y + .22)], "#6B4A22", lw=1, z=5)
        for a in (20, 40, 60): 
            for s in (a, 180 - a): L(ax, (2.6, y + .1), pt((2.6, y + .1), 1.25, s), c="#5E8A3E", lw=1.5)
    ell(ax, (2.6, 5.95), .55, 1.15, 0, fc="#D9A441"); [L(ax, (2.35, y), (2.85, y), lw=.8, z=6) for y in np.arange(5.55, 6.4, .2)]
    lab(ax, "strobilus\n(cone)", (2.85, 6.0), (4.0, 6.2), fs=9.5); lab(ax, "whorl of scale\nleaves at node", (2.85, 4.2) if 0 else (2.8, 4.2), (4.4, 3.9), fs=9.5); T(ax, 2.6, .7, "Equisetum (horsetail)", RED, 11)
    def sel(x, y, a, l, d):
        q = pt((x, y), l, a); L(ax, (x, y), q, c=DG, lw=2)
        for k in np.linspace(.15, .95, 6): 
            for s in (55, -55): leaf(ax, (x + (q[0] - x) * k, y + (q[1] - y) * k), a + s, .3, .17, veins=0, z=5, lw=.5)
        if d: sel(*q, a + 28, l * .8, d - 1); sel(*q, a - 28, l * .8, d - 1)
        else: ell(ax, pt(q, .22, a), .55, .24, a, fc="#D9A441", z=6)
    sel(9, 2.4, 90, 1.2, 2); L(ax, (9, 2.4), (8.6, 1.4), c=BRN, lw=2); L(ax, (9, 2.4), (9.5, 1.4), c=BRN, lw=2)
    lab(ax, "microphylls", (9.15, 3.2), (10.6, 2.9), fs=9.5); lab(ax, "strobilus", (9.0, 5.7) if 0 else (10.03, 4.95), (11.0, 6.0), fs=9.5); lab(ax, "rhizophore", (9.4, 1.6), (10.6, 1.7), fs=9.5); T(ax, 9, .7, "Selaginella (heterosporous)", RED, 11)
    q = blob(ax, [(15.4, 2.4), (14.0, 3.2), (13.7, 4.5), (14.6, 5.4), (15.4, 4.9), (16.2, 5.4), (17.1, 4.5), (16.8, 3.2)], fc="#B9DE9C", ec=DG)
    for i in range(4): circ(ax, (15.1 + .22 * i, 4.55 - .08 * abs(i - 1.5)), .12, fc=RED, lw=.7, z=5)
    for i in range(5): circ(ax, (14.8 + .3 * i, 3.0 + .15 * (i % 2)), .11, fc=ORANGE, lw=.7, z=5)
    for x in np.arange(14.7, 16.3, .3): wire(ax, [(x, 2.75), (x + .06, 2.2), (x - .05, 1.6)], BRN, 1)
    lab(ax, "archegonia", (15.5, 4.5), (15.4, 6.3), fs=9.5, ha="center"); lab(ax, "antheridia", (16.0, 3.05), (17.0, 1.7), fs=9.5, ha="center"); T(ax, 15.4, .7, "Prothallus of fern (n)", RED, 11); return save(fig, p)


def cycas(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 8)); rect(ax, 3.3, 1.5, 1.2, 2.7, fc="#8B6B45")
    for y in np.arange(1.7, 4.2, .35):
        for x in np.arange(3.45, 4.5, .3): poly(ax, [(x - .15, y), (x, y + .15), (x + .15, y), (x, y - .15)], "#A5845C", lw=.6)
    for a, l in ((8, 2.9), (35, 3.2), (62, 3.3), (90, 3.3), (118, 3.3), (145, 3.2), (172, 2.9)):
        c = np.cos(np.radians(a)); q = wire(ax, [(3.9, 4.2), pt((3.9, 4.2), l * .55, a), (pt((3.9, 4.2), l, a)[0], pt((3.9, 4.2), l, a)[1] - .55 * abs(c))], DG, 1.6); d = np.gradient(q, axis=0)
        for i in range(30, 238, 7):
            t = np.degrees(np.arctan2(d[i, 1], d[i, 0]))
            for s in (55, -55): L(ax, tuple(q[i]), pt(tuple(q[i]), .42, t + s), c="#4E8A36", lw=1)
    for x, a in ((3.5, -120), (3.9, -90), (4.3, -60)): wire(ax, [(x, 1.5), pt((x, 1.5), .5, a), pt((x, 1.5), 1.0, a + 10)], BRN, 1.8)
    lab(ax, "pinnate foliage\nleaves", (6.0, 5.9), (7.3, 7.2)); lab(ax, "unbranched stem", (4.5, 2.8), (5.7, 2.6)); T(ax, 1.4, 7.6, "Cycas", RED, 12.5)
    c = (10.8, 4.6)
    for r, f in ((1.75, "#D7B98C"), (1.6, "#F6ECD6"), (1.12, "#6BB38A"), (.92, "#F6ECD6"), (.42, "#E9D7F0")): circ(ax, c, r, fc=f, lw=1.2, z=3)
    for a in range(0, 360, 14): circ(ax, pt(c, 1.02, a), .1, fc="#2E7D5B", lw=.3, z=5)
    for a in (90, 210, 330): L(ax, c, pt(c, .36, a), c=RED, lw=3, z=6)
    lab(ax, "algal zone\n(Nostoc, Anabaena)", (11.75, 5.0), (11.9, 7.1), ha="center", fs=9.5); lab(ax, "cortex", (10.8, 3.3), (9.6, 2.4), fs=9.5, ha="center"); lab(ax, "stele", (11.0, 4.5), (12.0, 2.4), fs=9.5, ha="center"); T(ax, 10.8, 1.4, "T.S. of coralloid root", RED, 11)
    L(ax, (15.7, 1.9), (15.7, 4.6), c="#A5653A", lw=6)
    for a in range(20, 161, 14): wire(ax, [(15.7, 4.5), pt((15.7, 4.5), 1.1, a), pt((15.7, 4.5), 2.0, a + (6 if a < 90 else -6))], "#C98B4B", 2.4)
    for i, y in enumerate((2.6, 3.4, 4.2)):
        for s in (-1, 1): ell(ax, (15.7 + s * .55, y), .75, .62, 0, fc="#E9725B", z=5)
    lab(ax, "naked ovules\n(red)", (16.55, 3.4), (17.2, 3.3), fs=9.5); lab(ax, "leafy tip", (16.6, 5.8), (17.3, 6.4), fs=9.5); T(ax, 15.7, 1.4, "Megasporophyll", RED, 11); return save(fig, p)


def pinus(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 7.6)); L(ax, (3.2, .9), (3.2, 6.7), c=BRN, lw=5)
    for i, y in enumerate(np.linspace(1.9, 6.4, 7)):
        w = 2.5 * (1 - i / 8)
        for s in (-1, 1): poly(ax, [(3.2, y + .4), (3.2 + s * w, y - .45), (3.2 + s * w * .75, y - .25), (3.2 + s * w * .5, y - .5), (3.2, y - .15)], "#4E8A4A", ec=DG, lw=1)
    T(ax, 3.2, .4, "Pinus: conical tree", RED, 11); L(ax, (7.0, 1.6), (7.6, 2.6), c=BRN, lw=5)
    for a in (75, 60): wire(ax, [(7.6, 2.6), pt((7.6, 2.6), 2, a), pt((7.6, 2.6), 3.9, a - 4)], DG, 2.4)
    lab(ax, "needle leaves\non a dwarf shoot", (8.6, 5.0), (7.6, 6.8), ha="center"); rect(ax, 7.45, 2.35, .4, .55, fc="#A5845C", ang=-30, z=5); lab(ax, "scale leaves", (7.55, 2.7), (6.4, 3.4), ha="center")
    for x0, y0, n, w, f, s in ((11.6, 1.9, 7, .6, "#E8C468", "male cone\n(small)"), (15.0, 1.8, 7, 1.15, "#A5703A", "female cone\n(large, woody)")):
        for i in range(n):
            k = w * np.sin(np.pi * (i + 1) / (n + 1.0))**.7; y = y0 + i * (.36 if w < 1 else .56)
            for j in np.linspace(-k, k, 5 if w > 1 else 4): blob(ax, [(x0 + j - .3 * w, y + .1), (x0 + j, y + .42 * (w + .3)), (x0 + j + .3 * w, y + .1), (x0 + j, y - .16)], fc=f, lw=.9, z=6 - i * .1)
        T(ax, x0, .8, s, RED, 11)
    circ(ax, (12.0, 5.8), .38, fc=YEL, z=5); ell(ax, (11.45, 6.0), .75, .55, 25, fc="#FFF5D0", z=4); ell(ax, (12.55, 6.0), .75, .55, -25, fc="#FFF5D0", z=4); lab(ax, "winged pollen grain", (12.6, 6.1), (13.2, 6.7)); return save(fig, p)


def angio(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 8.6)); T(ax, 4.6, 8.2, "DICOT: sunflower", RED, 12.5); T(ax, 14.0, 8.2, "MONOCOT: maize", RED, 12.5); L(ax, (9.4, .2), (9.4, 8.2), c=GREY, lw=1, ls=":")
    L(ax, (3.2, 2.2), (3.2, 6.4), c=DG, lw=4)
    for a in range(0, 360, 20): ell(ax, pt((3.2, 6.9), .82, a), .62, .26, a, fc="#F7C531", ec="#B8860B", lw=.8, z=5)
    circ(ax, (3.2, 6.9), .55, fc="#6B4423", z=6)
    for y, a in ((3.0, 20), (3.6, 160), (4.3, 22), (5.0, 158)): leaf(ax, (3.2, y), a, 1.55, .85, veins=4)
    L(ax, (3.2, 2.2), (3.2, .3), c=BRN, lw=3); [L(ax, (3.2, y), (3.2 + s * .85, y - .45), c=BRN, lw=1.4) for y in (1.9, 1.5, 1.1, .8) for s in (-1, 1)]
    lab(ax, "disc florets", (3.4, 6.9), (5.2, 7.4)); lab(ax, "ray florets", (4.05, 6.7), (5.2, 6.4)); lab(ax, "reticulate\nvenation", (4.2, 4.75), (5.6, 5.0)); lab(ax, "branched or\nunbranched stem" if 0 else "stem", (3.25, 2.5), (5.2, 2.7)); lab(ax, "tap root", (3.25, .8), (5.2, .9))
    x = 12.4; L(ax, (x, 1.9), (x, 7.0), c="#6FA84F", lw=5)
    for y, s in ((2.6, 1), (3.5, -1), (4.5, 1), (5.4, -1)):
        t = np.linspace(0, 1, 40); X = x + s * (2.4 * t); Y = y + 1.4 * np.sin(np.pi * t * .62) - .25 * t; w = .2 * np.sin(np.pi * (t * .92 + .06)); poly(ax, np.vstack([np.c_[X, Y + w], np.c_[X, Y - w][::-1]]), "#8FC46B", ec=DG, lw=1, z=4); ax.plot(X, Y, color=DG, lw=.7, zorder=5); ax.plot(X, Y + w * .5, color=DG, lw=.4, zorder=5); ax.plot(X, Y - w * .5, color=DG, lw=.4, zorder=5)
    for a in (50, 70, 90, 110, 130): L(ax, (x, 7.0), pt((x, 7.0), .85, a), c="#C9A227", lw=2)
    ell(ax, (x + .35, 4.35), .5, 1.3, -14, fc="#CFE3A0", z=6); [wire(ax, [(x + .5, 4.95), (x + .6 + .1 * k, 5.3), (x + .8 + .1 * k, 5.45)], "#B5651D", 1) for k in range(3)]
    for a in range(200, 341, 18): wire(ax, [(x, 1.9), pt((x, 1.9), .7, a), pt((x, 1.9), 1.5, a + (270 - a) * .3)], BRN, 1.5)
    lab(ax, "tassel (male)", (x + .5, 7.6), (14.4, 7.5)); lab(ax, "silks (styles)", (x + .85, 5.45), (14.9, 6.2)); lab(ax, "ear or cob (female)", (x + .5, 4.4), (14.9, 4.0) if 0 else (15.2, 4.6)); lab(ax, "parallel venation,\nsheathing base", (14.0, 3.65), (15.2, 3.0)); lab(ax, "adventitious (fibrous)\nroots", (13.2, 1.0), (14.6, 1.0)); return save(fig, p)


def altern(p):
    fig, ax = canvas(7, None, (0, 14), (0, 9)); c = (7, 4.5); from matplotlib.patches import Wedge
    ax.add_patch(Wedge(c, 2.7, 0, 180, fc="#DCEAF7", ec="none")); ax.add_patch(Wedge(c, 2.7, 180, 360, fc="#FBE5D6", ec="none")); L(ax, (3.4, 4.5), (10.6, 4.5), c=GREY, ls="--", lw=1.2)
    P = [(7, 7.6), (11.2, 5.4), (11.0, 3.0), (7, 1.2), (3.0, 3.0), (2.8, 5.6)]; S = ["SPOROPHYTE\n(2n)", "Spore mother\ncell (2n)", "Spores (n)", "GAMETOPHYTE\n(n)", "Gametes (n)", "Zygote (2n)"]; F = [LB, LB, "#FBE5D6", "#FBE5D6", "#FBE5D6", LB]
    for i, (q, s, f) in enumerate(zip(P, S, F)): block(ax, *q, 3.3, 1.2, s, f, 10.5)
    A = [((8.6, 7.4), (10.8, 6.1), RED, -.2), ((11.2, 4.75), (11.1, 3.65), RED, 0), ((10.6, 2.35), (8.6, 1.4), BLUE, -.2), ((5.4, 1.4), (3.4, 2.35), BLUE, -.2), ((2.9, 3.65), (2.8, 4.95), GREEN, 0), ((3.2, 6.25), (5.4, 7.4), BLUE, -.2)]
    for a, b, k, r in A: V(ax, a, b, k, 2.2, rad=r)
    T(ax, 10.3, 7.4, "mitosis", BLUE, 10) if 0 else None; T(ax, 12.55, 4.15, "MEIOSIS", RED, 11.5); T(ax, 10.6, 1.35, "mitosis", BLUE, 10.5); T(ax, 3.4, 1.35, "mitosis", BLUE, 10.5); T(ax, 1.2, 4.3, "FERTI-\nLISATION", GREEN, 11); T(ax, 3.2, 7.4, "mitosis", BLUE, 10.5); T(ax, 7, 5.5, "diploid phase", "#1F5FA8", 12); T(ax, 7, 3.4, "haploid phase", ORANGE, 12); return save(fig, p)


def cycles(p):
    fig, ax = canvas(9.8, None, (0, 19.6), (-.3, 7.2)); rect(ax, 1.2, 3.6, 18.3, 2.9, fc="#EAF4E2", ec="none", lw=0); rect(ax, 1.2, .7, 18.3, 2.9, fc="#FBE7DD", ec="none", lw=0); T(ax, .6, 5.0, "n", RED, 15); T(ax, .6, 2.1, "2n", BLUE, 15)
    for x, s, n, d, e in ((4.2, "HAPLONTIC", 1, 0, "Volvox, Spirogyra,\nsome Chlamydomonas"), (10.4, "DIPLONTIC", 0, 1, "all seed plants, Fucus"), (16.5, "HAPLO-DIPLONTIC", 1, 1, "bryophytes, pteridophytes,\nEctocarpus, Polysiphonia, kelps")):
        t = np.linspace(0, 180, 60); [ax.plot(x + 1.5 * np.cos(np.radians(u)), 3.6 + 1.5 * np.sin(np.radians(u)), color=k, lw=2.6, zorder=3) for u, k in ((t, RED), (t + 180, BLUE))]
        circ(ax, (x, 5.1), .5 if n else .16, fc=RED, ec="#7a0000", z=5); circ(ax, (x, 2.1), .5 if d else .16, fc=BLUE, ec="#0a3a6a", z=5)
        T(ax, x, 6.05, "multicellular\nn plant" if n else "gametes only", INK, 9.8, b=False) if 0 else T(ax, x, 5.95, "multicellular n body" if n else "gametes only", INK, 10, b=False); T(ax, x, 1.25, "multicellular 2n body" if d else "zygote only", INK, 10, b=False)
        T(ax, x - 1.0, 3.6, "fertilisation" if 0 else "F", GREEN, 13, bg="white"); T(ax, x + 1.0, 3.6, "M", PURPLE, 13, bg="white"); T(ax, x, 6.85, s, INK, 12); T(ax, x, .2, e.replace("\n", " ") if 0 else e, "#333", 9.6, b=False, va="center")
    return save(fig, p)


def trend(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 5.4)); X = [2.6, 5.6, 8.6, 11.6, 14.6]; poly(ax, [(1.2, .9), (1.2, 4.0), (16, .98)], "#CBE4B8"); poly(ax, [(1.2, 4.0), (16, .98), (16, 4.0)], "#BBD5EE")
    T(ax, 3.6, 1.8, "GAMETOPHYTE (n)", GREEN, 12); T(ax, 12.4, 3.2, "SPOROPHYTE (2n)", BLUE, 12)
    for x, s in zip(X, ("Algae", "Bryophytes", "Pteridophytes", "Gymnosperms", "Angiosperms")): T(ax, x, .4, s, INK, 11)
    V(ax, (3, 4.5), (14.6, 4.5), RED, 2); T(ax, 8.8, 5.0, "adaptation to life on land increases", RED, 11.5); return save(fig, p)


ALL = dict(chart=chart, chlamy=chlamy, spiro=spiro, green=green, brown=brown, liver=liver, funaria=funaria, fern=fern, pter=pter, cycas=cycas, pinus=pinus, angio=angio, altern=altern, cycles=cycles, trend=trend)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
