"""Figures: Biology XI Ch 1 Living World"""
from bf import *


def features(p):
    fig, ax = canvas(9, None, (0, 18), (0, 10)); circ(ax, (9, 5), 1.75, fc=LY); T(ax, 9, 5, "LIVING\nORGANISM", RED, 13)
    D = [("Metabolism", "energy and materials", 90, LG), ("Growth", "from inside", 35, LB), ("Ageing and death", "life span is limited", -35, LGR), ("Responsiveness", "irritability, consciousness", -90, LR), ("Reproduction", "continuity of the race", 215, LP), ("Cellular\norganisation", "", 145, LY)]
    for s, t, a, c in D:
        r = (3.6 if abs(a) == 90 else 6.0); x, y = 9 + (0 if abs(a) == 90 else 6 * np.sign(np.cos(np.radians(a)))), 5 + (3.9 if a == 90 else -3.9 if a == -90 else 2.0 * np.sign(np.sin(np.radians(a))))
        block(ax, x, y, 4.9, 1.7, "", c); T(ax, x, y + (.32 if t else 0), s, INK, 12)
        if t: T(ax, x, y - .38, t, "#444", 10, b=False)
        d = np.array([x - 9, y - 5]); u = d / np.hypot(*d); V(ax, tuple(np.array([9, 5]) + 1.8 * u), tuple(np.array([x, y]) - u * (.95 if abs(a) == 90 else 2.62)), GREY, 1.6)
    return save(fig, p)


def metab(p):
    fig, ax = canvas(8.4, None, (0, 17), (0, 6.4)); block(ax, 3, 3.2, 3.8, 1.6, "Complex\nmolecules", LB, 12); block(ax, 14, 3.2, 3.8, 1.6, "Simple\nmolecules", LG, 12)
    V(ax, (4, 4.1), (13, 4.1), RED, 2.4, rad=-.25); V(ax, (13, 2.3), (4, 2.3), BLUE, 2.4, rad=-.25)
    T(ax, 8.5, 5.9, "CATABOLISM – breaking", RED, 12); T(ax, 8.5, 4.35, "energy is released", "#444", 10.5, False); T(ax, 8.5, .45, "ANABOLISM – making", BLUE, 12); T(ax, 8.5, 2.0, "energy is used", "#444", 10.5, False)
    T(ax, 8.5, 3.2, "METABOLISM", INK, 13); return save(fig, p)


def growth(p):
    fig, ax = canvas(8.6, None, (0, 17.4), (0, 6.6))
    for x, r in ((1.0, .35), (2.7, .55), (4.9, .85)):
        poly(ax, [(x - 1.5 * r, 2), (x + 1.5 * r, 2), (x + .35 * r, 2 + 1.7 * r), (x - .35 * r, 2 + 1.7 * r)], "#E3C48F", BRN)
    V(ax, (1.55, 1.3), (6.0, 1.3), GREY, 1.6); V(ax, (6.9, 5.0), (5.5, 3.5), BLUE, 1.8); T(ax, 6.3, 5.5, "sand added from outside", BLUE, 10.5, b=False); T(ax, 3.5, .55, "Mound of sand: NOT living", INK, 11.5)
    L(ax, (8.6, .2), (8.6, 6.3), c=GREY, lw=1, ls=":")
    for x, h in ((9.9, .8), (12.0, 1.8), (14.9, 3.2)):
        wire(ax, [(x, 2), (x + .04, 2 + h / 2), (x, 2 + h)], DG, 2.4)
        for k in range(int(h * 1.5) + 1):
            y = 2 + h * (.35 + .6 * k / (int(h * 1.5) + 1)); leaf(ax, (x, y), 35, .55 + .2 * h, .32 + .05 * h, veins=2); leaf(ax, (x, y), 145, .55 + .2 * h, .32 + .05 * h, veins=2)
        for a in (-60, -90, -120): L(ax, (x, 2), pt((x, 2), .3 + .1 * h, a), c=BRN, lw=1.2)
    L(ax, (9, 2), (16.4, 2), c=BRN, lw=1.4); T(ax, 12.8, .55, "Plant: new cells from inside, LIVING", INK, 11.5); V(ax, (10.4, 1.15), (16.0, 1.15), GREY, 1.6)
    return save(fig, p)


def levels(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 5.6)); S = ["Molecules", "Organelle", "Cell", "Tissue", "Organ", "Organ\nsystem", "Organism"]
    for i, s in enumerate(S):
        x = 1.35 + i * 2.6; y = .75 + i * .52; block(ax, x, y, 2.3, 1.0, s, [LGR, LGR, LG, LB, LB, LP, LR][i], 11)
        if i: V(ax, (x - 1.75, y - .05), (x - 1.18, y + .1), RED, 1.6, ms=10)
    T(ax, 4.6, 5.0, "Each level shows new properties that its parts do not have (emergent properties)", INK, 11, ha="left", b=False) if 0 else T(ax, 6.6, 4.6, "New properties appear at every level", RED, 12)
    L(ax, (3.9 + 1.32, .1), (3.9 + 1.32, 3.6), c=GREY, lw=1.2, ls="--"); T(ax, 2.6, 3.2, "not living by itself", GREY, 10.5); T(ax, 8.6, .25, "life starts at the level of the cell", GREEN, 10.5); return save(fig, p)


def herb(p):
    fig, ax = canvas(7.6, None, (-1.2, 14), (0, 14.4)); rect(ax, 2.6, .4, 8.4, 13.6, fc="#FCFAF3", lw=2)
    wire(ax, [(5.6, 2.6), (6.2, 5.4), (6.3, 8.4), (7.0, 12.0)], "#6B7F3A", 3)
    for (x, y, a, l) in [(6.0, 4.6, 150, 2.0), (6.2, 5.6, 25, 2.2), (6.25, 6.9, 155, 2.2), (6.3, 7.9, 25, 2.2), (6.45, 9.2, 150, 2.1), (6.6, 10, 30, 2.1), (6.85, 11.2, 140, 1.6)]: leaf(ax, (x, y), a, l, l * .5, fc="#A9B86B", ec="#5C6B2A")
    for a in range(0, 360, 60): ell(ax, pt((7.15, 12.5), .42, a), .75, .4, a, fc="#B58AC9", ec=PURPLE, lw=1)
    circ(ax, (7.15, 12.5), .2, fc=YEL, lw=1, z=4)
    for q in [[(5.6, 2.6), (5.0, 1.9), (4.7, 1.2)], [(5.6, 2.6), (5.7, 1.8), (5.6, 1.0)], [(5.6, 2.6), (6.1, 2.0), (6.5, 1.5)]]: wire(ax, q, BRN, 1.6)
    for x, y, a in ((6.15, 5.05, 10), (6.3, 8.55, 0), (5.6, 3.0, 15)): rect(ax, x - .45, y - .08, .9, .17, fc="white", lw=.8, z=5)
    rect(ax, 7.3, .7, 3.4, 3.2, fc="white", lw=1.4)
    for i, s in enumerate(["LABEL", "Scientific name :", "Family :", "Local name :", "Place, habitat :", "Date :", "Collected by :"]): T(ax, 7.5, 3.6 - i * .43, s, RED if i == 0 else INK, 8.2, b=i == 0, ha="left")
    lab(ax, "standard sheet\n(about 29 × 42 cm)", (2.6, 11.5), (2.0, 11.5), fs=9); lab(ax, "dried, pressed\nspecimen", (4.4, 7.6), (1.9, 7.4), fs=9.5); lab(ax, "gummed\nstrip", (5.75, 5.05), (1.9, 4.6), fs=9.5); lab(ax, "root", (4.75, 1.3), (1.9, 1.6), fs=9.5); lab(ax, "label at the lower\nright corner", (10.7, 2.4), (11.2, 2.4), fs=9.5); lab(ax, "flower", (7.5, 12.6), (11.2, 12.6), fs=9.5)
    return save(fig, p)


def steps(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 2.6)); flow(ax, ["Collect\nwhole plant", "Press between\nblotting papers", "Dry (change\npapers daily)", "Treat with\nfungicide", "Mount on\nthe sheet", "Label and\nstore"], 1.3, .1, 2.6, 1.7, .6, fs=10, fcs=[LG, LB, LY, LR, LP, LGR]); return save(fig, p)


def key(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 8.4)); block(ax, 8.8, 7.7, 5.2, 1.0, "Vertebrate animal", LY, 12)
    N = [((8.8, 7.2), (4.2, 6.0), "1a. Skin with hair", "MAMMAL", (4.2, 4.75), LR), ((8.8, 7.2), (12.6, 6.0), "1b. Skin without hair", None, None, None), ((12.6, 5.5), (9.0, 3.9), "2a. Feathers present", "BIRD", (9.0, 2.65), LB), ((12.6, 5.5), (15.0, 3.9), "2b. No feathers", None, None, None), ((15.0, 3.4), (12.4, 1.9), "3a. Dry scales", "REPTILE", (12.4, .6), LG), ((15.0, 3.4), (16.2, 1.9), "3b. Moist skin", "AMPHIBIAN", (16.1, .6), LP)]
    for a, b, s, r, q, c in N:
        L(ax, a, (a[0], (a[1] + b[1] + .5) / 2), (b[0], (a[1] + b[1] + .5) / 2), (b[0], b[1] + .4), c=GREY, lw=1.5); T(ax, *b, s, INK, 10.5, bg="white")
        if r: V(ax, (b[0], b[1] - .35), (q[0], q[1] + .5), GREY, 1.4, ms=10); block(ax, *q, 2.8, .95, r, c, 11)
    T(ax, 3.4, 1.6, "1a and 1b are a COUPLET.\nEach statement is a LEAD.\nAccept one, reject the other.", RED, 11); return save(fig, p)


def aids(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (1.0, 7.4)); block(ax, 9.2, 6.7, 5.6, 1.0, "TAXONOMICAL AIDS", LY, 13)
    for x, s, c, it in ((3.4, "Collections", LG, "Herbarium : dried plants\nMuseum : preserved animals, plants\nBotanical garden : living plants\nZoological park : living animals\nBiodiversity park : natural community"), (14.2, "Written records", LB, "Key : contrasting characters\nFlora : plants of one area\nManual : for names of species of an area\nMonograph : one group in full\nCatalogue : complete list of species")):
        L(ax, (9.2, 6.2), (9.2, 5.8), (x, 5.8), (x, 5.35), c=GREY, lw=1.6); block(ax, x, 4.9, 4.6, .9, s, c, 12); T(ax, x, 2.75, it, INK, 11, b=False, linespacing=1.6)
    return save(fig, p)


def situ(p):
    fig, ax = canvas(9, None, (0, 18), (1.2, 7.4)); block(ax, 9, 6.8, 9.0, .95, "CONSERVATION OF BIODIVERSITY", LY, 12.5)
    for x, s, t, c, it in ((4.4, "IN SITU", "in the natural habitat", LG, "National parks\nWildlife sanctuaries\nBiosphere reserves\nSacred groves (devrai)"), (13.6, "EX SITU", "away from the natural habitat", LB, "Botanical gardens\nZoological parks, safari parks\nSeed banks, gene banks\nCryopreservation, tissue culture")):
        V(ax, (9, 6.3), (x, 5.4), GREY, 1.7); block(ax, x, 4.75, 6.4, 1.2, "", c); T(ax, x, 5.0, s, INK, 13); T(ax, x, 4.48, t, "#444", 10.5, False); T(ax, x, 2.75, it, INK, 11.5, b=False, linespacing=1.6)
    return save(fig, p)


def jar(p):
    fig, ax = canvas(4.4, None, (0, 8.8), (0, 7.6)); rect(ax, 2.6, .5, 3.4, 5.6, fc="#EFF8FB", lw=2); rect(ax, 2.7, .6, 3.2, 4.8, fc="#D6EEF2", ec="none", lw=0); rect(ax, 2.4, 6.1, 3.8, .7, fc="#B7C4CC", lw=1.6)
    blob(ax, [(4.3, 1.4), (5.0, 2.2), (4.9, 3.6), (4.3, 4.6), (3.7, 3.6), (3.6, 2.2)], fc="#C9A27A", ec=BRN); wire(ax, [(4.3, 1.4), (4.5, .95), (4.9, .85)], BRN, 2)
    for y in (2.0, 3.4):
        for s in (-1, 1): wire(ax, [(4.3 + s * .55, y), (4.3 + s * 1.05, y + .25), (4.3 + s * 1.15, y - .15)], BRN, 1.8)
    for s in (-1, 1): dot(ax, (4.3 + s * .2, 4.15), r=3)
    lab(ax, "air-tight\nlid", (6.2, 6.45), (6.7, 6.45), fs=10); lab(ax, "10%–40%\nformalin", (5.6, 4.9), (6.7, 4.6), fs=10); lab(ax, "specimen", (3.7, 3), (2.2, 3), fs=10); rect(ax, 3.3, .62, 0, 0); return save(fig, p)


ALL = dict(features=features, metab=metab, growth=growth, levels=levels, herb=herb, steps=steps, key=key, aids=aids, situ=situ, jar=jar)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
