"""Figures: Biology XI Ch 2 Systematics of Living Organisms"""
from bf import *


def domains(p):
    fig, ax = canvas(7.6, None, (0, 15.2), (0, 7.6)); L(ax, (7.6, .9), (7.6, 2.3), lw=3)
    L(ax, (7.6, 2.3), (3, 5.6), lw=3, c=BLUE); L(ax, (7.6, 2.3), (9.8, 3.7), lw=3); L(ax, (9.8, 3.7), (7.8, 5.6), lw=3, c=ORANGE); L(ax, (9.8, 3.7), (12.8, 5.6), lw=3, c=GREEN)
    block(ax, 7.6, .55, 4.4, .8, "Common ancestor", LGR, 11.5)
    for x, s, t, c in ((2.6, "BACTERIA", "prokaryotic\ncell wall of peptidoglycan", LB), (7.6, "ARCHAEA", "prokaryotic, extreme places\nno peptidoglycan", "#FBE5D6"), (12.7, "EUKARYA", "eukaryotic cells\nprotists, fungi, plants, animals", LG)): block(ax, x, 6.55, 4.75, 1.7, "", c); T(ax, x, 7.0, s, INK, 12); T(ax, x, 6.3, t, "#333", 9.6, b=False)
    return save(fig, p)


def ladder(p):
    fig, ax = canvas(9, None, (0, 18), (0, 9)); R = [("Kingdom", "Plantae", "Animalia"), ("Division / Phylum", "Angiospermae", "Chordata"), ("Class", "Dicotyledonae", "Reptilia"), ("Order", "Malvales", "Squamata"), ("Family", "Malvaceae", "Elapidae"), ("Genus", "Hibiscus", "Naja"), ("Species", "rosa-sinensis", "naja")]
    for i, (a, b, c) in enumerate(R):
        y = 7.7 - i * 1.08; w = 7.6 - i * .75; poly(ax, [(4.6 - w / 2, y + .5), (4.6 + w / 2, y + .5), (4.6 + w / 2 - .37, y - .5), (4.6 - w / 2 + .37, y - .5)], [LP, LB, LB, LG, LG, LY, LR][i]); T(ax, 4.6, y, a, INK, 12); T(ax, 12.2, y, b, GREEN, 11.5, b=False); T(ax, 15.7, y, c, BLUE, 11.5, b=False)
    T(ax, 12.2, 8.6, "China rose", GREEN, 12); T(ax, 15.7, 8.6, "Cobra", BLUE, 12); V(ax, (9.35, 1.0), (9.35, 7.9), RED, 1.8); T(ax, 9.85, 4.5, "number of organisms increases", RED, 10, rot=90); V(ax, (.35, 7.9), (.35, 1.0), PURPLE, 1.8); T(ax, .85, 3.3, "common characters increase", PURPLE, 10, rot=90, zorder=9)
    return save(fig, p)


def shapes(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 4.6)); C = "#7FB3E0"
    circ(ax, (1.4, 2.8), .55, fc=C); circ(ax, (1.05, 2.8), 0); T(ax, 1.4, 1.2, "Coccus\n(sphere)", fs=11)
    ell(ax, (4.2, 2.8), 1.5, 1.0, 0, fc="#F4A582"); T(ax, 4.2, 1.2, "Coccobacillus\n(short oval)", fs=11)
    tube(ax, [(6.4, 2.8), (7.3, 2.8), (8.2, 2.8)], .75, fc="#F6C66B"); T(ax, 7.3, 1.2, "Bacillus\n(rod)", fs=11)
    q = tube(ax, [(9.6, 2.3), (10.1, 3.1), (11.0, 3.2)], .62, fc="#9CCB86"); wire(ax, [(11.3, 3.25), (11.8, 3.6), (12.2, 3.2), (12.6, 3.5)], INK, 1.2); T(ax, 10.6, 1.2, "Vibrio\n(comma)", fs=11)
    x = np.linspace(12.9, 14.9, 5); tube(ax, [(a, 2.8 + .32 * (-1)**i) for i, a in enumerate(x)], .38, fc="#C6A5D8"); T(ax, 13.9, 1.2, "Spirillum\n(spiral)", fs=11)
    x = np.linspace(15.9, 18.4, 12); tube(ax, [(a, 2.8 + .26 * (-1)**i) for i, a in enumerate(x)], .16, fc="#EFA7B4"); T(ax, 17, 1.2, "Spirochete\n(fine, flexible)", fs=11); return save(fig, p)


def bact(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 7.8)); a = tube(ax, [(5, 3.9), (8.4, 3.9), (11.8, 3.9)], 4.1, fc="#CFE3F5", lw=1.4); tube(ax, [(5, 3.9), (8.4, 3.9), (11.8, 3.9)], 3.7, fc="#F4D58D", lw=1.4); tube(ax, [(5, 3.9), (8.4, 3.9), (11.8, 3.9)], 3.2, fc="#FFF8E3", lw=1.2)
    g = np.random.default_rng(3)
    for _ in range(70):
        x, y = g.uniform(4.2, 12.6), g.uniform(2.6, 5.2)
        if ((x - 7.6) / 2.5)**2 + ((y - 3.95) / .95)**2 > 1.1 and ((x - 11.2) / .7)**2 + ((y - 4.4) / .7)**2 > 1: dot(ax, (x, y), c=PURPLE, r=2.6)
    t = np.linspace(0, 2 * np.pi, 14)[:-1]; wire(ax, [(7.6 + (2.1 + .3 * (-1)**i) * np.cos(z), 3.95 + (.62 + .2 * (-1)**i) * np.sin(z)) for i, z in enumerate(t)] + [(9.7 + .2, 3.95)], RED, 2.2); wire(ax, [(6.2, 4.0), (7.0, 4.3), (7.7, 3.6), (8.4, 4.25), (9.1, 3.8)], RED, 2.2)
    circ(ax, (11.2, 4.4), .36, ec=RED, lw=2, z=4); wire(ax, [(13.7, 3.9), (14.4, 4.7), (15.1, 3.4), (15.9, 4.3), (16.5, 3.7)], INK, 2.2)
    for x in (4.6, 5.8, 7.0, 8.2, 9.4, 10.6, 11.8): L(ax, (x, 1.85), (x - .1, 1.3), c=INK, lw=1); 
    lab(ax, "capsule or slime layer", (6.0, 5.87), (5.2, 6.9)); lab(ax, "cell wall (peptidoglycan)", (8.6, 5.62), (8.8, 7.4)); lab(ax, "plasma membrane", (11.6, 5.5), (12.6, 6.8)); lab(ax, "nucleoid: circular dsDNA", (6.4, 3.35), (4.4, .75), ha="center"); lab(ax, "70S ribosomes", (10.2, 3.0), (9.6, .75), ha="center"); lab(ax, "plasmid", (11.45, 4.1), (13.4, .75), ha="center"); lab(ax, "flagellum", (15.1, 3.42), (15.3, 2.3)); lab(ax, "pili", (4.55, 1.55), (2.6, 1.5)); return save(fig, p)


def nostoc(p):
    fig, ax = canvas(7, None, (0, 14), (0, 5.6)); q = spl([(1.6, 1.8), (3.0, 3.4), (5.0, 3.6), (6.6, 2.2), (8.6, 1.7), (10.4, 2.9), (12.2, 3.9)], closed=False, n=400); tube(ax, q[::20], 1.5, fc="#E9F5EC", ec="#6FA287", z=2)
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; k = 0
    for d in np.arange(.1, s[-1], .56):
        i = np.searchsorted(s, d); big = k in (6, 15); circ(ax, tuple(q[min(i, 399)]), .33 if big else .27, fc="#F7E9A0" if big else "#5FA777", lw=1.2, z=4); H = tuple(q[min(i, 399)]) if k == 6 else H if k > 6 else None; G = tuple(q[min(i, 399)]) if k == 10 else G if k > 10 else None; k += 1
    lab(ax, "heterocyst (fixes N_2)".replace("N_2", "N$_2$"), H, (5.6, 5.1), ha="center"); lab(ax, "photosynthetic cell", G, (9.6, .5), ha="center"); lab(ax, "mucilaginous sheath", (2.35, 3.35), (2.2, 5.0), ha="center"); return save(fig, p)


def diatom(p):
    fig, ax = canvas(7.4, None, (0, 14.8), (0, 5.4)); circ(ax, (3, 2.9), 1.75, fc="#F3E3A1"); circ(ax, (3, 2.9), .5, fc="#FFF7D6", lw=1)
    for a in range(0, 360, 15): L(ax, pt((3, 2.9), .5, a), pt((3, 2.9), 1.72, a), c=BRN, lw=1)
    for r in (.9, 1.3): circ(ax, (3, 2.9), r, ec=BRN, lw=.8, ls=":")
    T(ax, 3, .55, "centric diatom\n(top view)", fs=10.5)
    rect(ax, 6.6, 2.4, 3.1, 1.0, fc="#F3E3A1"); rect(ax, 6.2, 3.0, 3.9, 1.0, fc="#E8CC6A"); T(ax, 8.15, .55, "side view: two halves fit\nlike a soap box", fs=10.5); lab(ax, "upper half", (9.9, 3.7), (9.6, 4.9), ha="center", fs=9.5); lab(ax, "lower half", (8.9, 2.6), (8.7, 1.7), ha="center", fs=9.5)
    blob(ax, [(12.6, .95), (13.2, 2.9), (12.6, 4.9), (12.0, 2.9)], fc="#F3E3A1"); L(ax, (12.6, 1.2), (12.6, 4.6), c=BRN, lw=1.4)
    for y in np.arange(1.6, 4.4, .3):
        w = .45 * np.cos((y - 2.95) / 2.1 * 1.45); L(ax, (12.6 - w, y), (12.6 - .1, y), c=BRN, lw=1); L(ax, (12.6 + .1, y), (12.6 + w, y), c=BRN, lw=1)
    T(ax, 12.6, .5, "pennate diatom", fs=10.5); return save(fig, p)


def param(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 8.2)); q = blob(ax, [(3.2, 3.6), (4.6, 5.4), (8, 6.2), (11.6, 6.0), (13.7, 4.6), (13.3, 3.2), (11.4, 2.3), (9.4, 2.5), (8.2, 2.1), (6, 2.1), (4.2, 2.4)], fc="#DCEFF7", lw=2); cilia(ax, q, .32, every=3)
    blob(ax, [(9.5, 2.45), (8.9, 3.3), (8.0, 3.9), (7.5, 3.6), (7.7, 3.0), (8.3, 2.12)], fc="#F3B8A8", z=3); ell(ax, (8.9, 4.75), 2.0, 1.0, 15, fc="#7D8FD1", z=4); circ(ax, (7.65, 4.9), .27, fc="#334A9E", z=5)
    for c in ((5.2, 3.9), (12.1, 4.3)):
        circ(ax, c, .33, fc="white", z=4)
        for a in range(0, 360, 45): L(ax, pt(c, .4, a), pt(c, .8, a), c=BLUE, lw=2, z=4)
    F = [(6.3, 2.9), (6.4, 4.9), (10.6, 3.4), (10.9, 5.2), (7.2, 5.6)]
    for c in F:
        circ(ax, c, .28, fc="#CDE8B5", z=4); dot(ax, c, (c[0] + .1, c[1] - .08), c=GREEN, r=2)
    for i in range(10, 240, 9): dot(ax, tuple(q[i] * .97 + np.array([8.4, 4.1]) * .03), c="#666", r=1.8)
    lab(ax, "macronucleus", (9.4, 4.9), (10.0, 7.7), ha="center"); lab(ax, "micronucleus", (7.65, 4.95), (6.4, 7.7), ha="center"); lab(ax, "contractile vacuole", (12.3, 4.5), (13.6, 7.0)); lab(ax, "food vacuole", (6.3, 2.95), (3.9, .7), ha="center"); lab(ax, "cilia", (3.9, 4.95), (2.3, 6.2)); lab(ax, "trichocyst", tuple(q[118] * .97 + np.array([8.4, 4.1]) * .03) if 0 else (4.35, 2.55), (2.3, 1.6)); lab(ax, "oral groove", (8.55, 2.35), (7.6, .7), ha="center"); lab(ax, "gullet", (8.0, 3.6), (10.6, .7), ha="center"); lab(ax, "cytopyge\n(anal pore)", (11.3, 2.3), (13.4, .9)); return save(fig, p)


def euglena(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 7)); q = blob(ax, [(5.0, 3.9), (6.4, 4.7), (9, 5.1), (11.6, 4.7), (13.4, 3.7), (15.1, 3.1), (13.2, 2.9), (11.2, 2.4), (8.6, 2.3), (6.4, 2.8), (5.1, 3.4)], fc="#E3F2D5", lw=2)
    for i in range(4): wire(ax, [(6.4 + 1.7 * i, 4.6 + .1 * min(i, 1)), (7.0 + 1.7 * i, 3.7), (7.2 + 1.7 * i, 2.5)], "#9CBF80", .8)
    blob(ax, [(4.98, 3.65), (5.9, 4.0), (6.4, 3.6), (5.9, 3.25)], fc="white", z=4); wire(ax, [(6.2, 3.6), (5.0, 3.65), (3.9, 4.6), (2.6, 3.4), (1.2, 4.4)], INK, 2.2, 5); wire(ax, [(6.2, 3.45), (5.7, 3.5), (5.35, 3.62)], INK, 1.6, 5); ell(ax, (5.75, 4.08), .5, .26, 20, fc=RED, z=6)
    circ(ax, (6.95, 3.35), .3, fc="#CFE6F8", z=5); circ(ax, (10.6, 3.65), .72, fc="#B99AD1", z=5); circ(ax, (10.6, 3.65), .25, fc=PURPLE, z=6)
    for x, y, a in ((8.0, 4.4, 20), (9.0, 2.9, -10), (8.6, 3.6, 60), (12.2, 4.0, -30), (12.0, 3.0, 20), (7.6, 2.95, 30), (9.6, 4.6, 0)): ell(ax, (x, y), .95, .36, a, fc="#5B9B3B", z=5)
    for x, y in ((13.3, 3.3), (11.2, 2.75), (9.9, 2.75), (11.4, 4.5)): ell(ax, (x, y), .4, .22, 20, fc="white", z=5)
    lab(ax, "long flagellum", (2.6, 3.4), (2.6, 2.2), ha="center"); lab(ax, "short flagellum", (5.6, 3.52), (4.4, 1.2), ha="center"); lab(ax, "eye spot\n(photoreceptor)", (5.75, 4.15), (5.4, 5.8), ha="center"); lab(ax, "contractile vacuole", (6.95, 3.2), (7.6, .9), ha="center"); lab(ax, "chloroplast", (8.1, 4.45), (8.3, 6.1), ha="center"); lab(ax, "nucleus", (10.7, 4.1), (11.0, 6.1), ha="center"); lab(ax, "stored food\n(paramylum)", (13.3, 3.3), (14.2, 5.4)); lab(ax, "protein pellicle", (12.6, 2.75), (12.6, 1.1), ha="center"); lab(ax, "reservoir", (5.9, 3.85), (3.2, 5.6)); return save(fig, p)


def gonyau(p):
    fig, ax = canvas(5.6, None, (0, 11.2), (0, 7.8)); poly(ax, [(5.4, 7.2), (5.9, 6.0), (7.1, 4.9), (7.4, 4.2), (3.4, 4.2), (3.7, 4.9), (4.9, 6.0)], "#E8958B"); poly(ax, [(3.4, 3.7), (7.4, 3.7), (7.2, 2.6), (6.7, 1.0), (5.9, 2.0), (4.9, 2.0), (4.1, 1.0), (3.6, 2.6)], "#D97468"); rect(ax, 3.3, 3.7, 4.2, .5, fc="#FAD5CE")
    for a in [((5.4, 7.2), (5.4, 4.2)), ((4.9, 6.0), (5.9, 6.0)), ((3.9, 5.05), (6.95, 5.05)), ((5.0, 3.7), (5.0, 2.0)), ((5.8, 3.7), (5.8, 2.0)), ((3.6, 2.7), (5.0, 2.7)), ((5.8, 2.7), (7.2, 2.7))]: L(ax, *a, lw=1)
    rect(ax, 5.0, 2.0, .8, 1.7, fc="#FAD5CE", z=3); wire(ax, [(5.4, 3.7), (5.45, 2.6), (5.2, 1.6), (5.5, .6)], INK, 2, 5); wire(ax, [(5.4, 3.8), (6.4, 3.95), (7.2, 3.85), (7.9, 4.0)], INK, 2, 5)
    lab(ax, "apical horn", (5.4, 7.1), (7.2, 7.1), fs=9.5); lab(ax, "epitheca", (6.5, 5.3), (8.0, 5.6), fs=9.5); lab(ax, "cellulose plate", (4.5, 4.7), (2.9, 5.7), fs=9.5); lab(ax, "cingulum (girdle)", (3.4, 3.95), (2.9, 3.95), fs=9.5); lab(ax, "transverse\nflagellum", (7.8, 3.98), (8.3, 4.1), fs=9.5); lab(ax, "sulcus", (5.1, 2.3), (2.9, 2.6), fs=9.5); lab(ax, "hypotheca", (6.9, 2.4), (8.0, 2.4), fs=9.5); lab(ax, "longitudinal\nflagellum", (5.35, .9), (2.9, .8), fs=9.5); return save(fig, p)


def protoz(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.2)); q = blob(ax, [(1.2, 3.2), (1.6, 4.8), (2.4, 3.9), (3.4, 5.2), (3.8, 3.9), (5.0, 3.6), (4.2, 2.7), (3.6, 1.7), (2.6, 2.4), (1.7, 1.8)], fc="#DDEBF6"); circ(ax, (2.8, 3.3), .33, fc="#7D8FD1", z=4); circ(ax, (3.8, 3.2), .22, fc="white", z=4); circ(ax, (2.1, 3.1), .2, fc="#CDE8B5", z=4); lab(ax, "pseudopodium", (3.4, 5.0), (3.4, 5.7), ha="center", fs=9.5); T(ax, 3, .8, "Amoeboid\nAmoeba, Entamoeba", fs=10.5)
    blob(ax, [(6.0, 2.6), (6.7, 3.5), (7.5, 3.3), (8.3, 4.3), (9.1, 4.6), (8.7, 3.8), (8.0, 2.8), (7.1, 2.6)], fc="#FCE4D6"); circ(ax, (7.4, 3.05), .22, fc="#7D8FD1", z=4); wire(ax, [(6.1, 2.75), (6.6, 3.8), (7.4, 3.7), (8.1, 4.6), (9.0, 4.85), (9.6, 5.2)], INK, 1.8); lab(ax, "undulating\nmembrane", (7.0, 3.75), (6.7, 5.1), ha="center", fs=9.5); lab(ax, "flagellum", (9.4, 5.08), (9.6, 5.7), ha="center", fs=9.5); T(ax, 7.7, .8, "Flagellated\nTrypanosoma", fs=10.5)
    q = blob(ax, [(10.9, 2.7), (11.0, 4.0), (12.0, 4.9), (12.9, 4.4), (12.6, 3.4), (12.9, 2.5), (11.9, 1.9)], fc="#DCEFF7"); cilia(ax, q, .22, every=5); ell(ax, (11.9, 3.7), .8, .5, 60, fc="#7D8FD1", z=4); circ(ax, (12.3, 4.1), .13, fc="#334A9E", z=5); lab(ax, "cilia", (12.95, 4.6), (13.5, 5.3), fs=9.5); T(ax, 12, .8, "Ciliated\nParamoecium", fs=10.5)
    circ(ax, (16.2, 3.5), 1.35, fc="#F6B9AE"); blob(ax, [(15.6, 3.0), (15.5, 3.9), (16.2, 4.4), (16.9, 3.9), (16.6, 3.2)], fc="#E7DAF2", z=3); circ(ax, (16.2, 3.8), .3, fc="white", lw=1, z=4); dot(ax, (15.75, 3.4), c=PURPLE, r=6); lab(ax, "red blood cell", (17.2, 4.4), (17.0, 5.5), ha="center", fs=9.5); lab(ax, "parasite", (15.7, 3.2), (14.9, 1.95), ha="center", fs=9.5); T(ax, 16.2, .8, "Sporozoan\nPlasmodium", fs=10.5); return save(fig, p)


def mucor(p):
    fig, ax = canvas(5.6, None, (0, 11.2), (0, 7.6)); L(ax, (.6, 1.6), (10.6, 1.6), c=GREY, lw=1, ls=":")
    wire(ax, [(1.0, 1.9), (3.6, 1.8), (6.0, 2.0), (9.0, 1.8)], BRN, 5); wire(ax, [(1.0, 1.9), (3.6, 1.8), (6.0, 2.0), (9.0, 1.8)], "#F2E2C4", 3)
    for x in (3.6, 6.0):
        for a in (-60, -90, -120, -75): wire(ax, [(x, 1.8), pt((x, 1.8), .7, a - 5), pt((x, 1.8), 1.3, a)], BRN, 1.5)
    for x, h, r in ((3.6, 5.9, .72), (6.0, 4.7, .55), (7.6, 3.4, .35)):
        b = 1.85; wire(ax, [(x, b), (x + .1, (b + h) / 2), (x, h)], BRN, 5); wire(ax, [(x, b), (x + .1, (b + h) / 2), (x, h)], "#F2E2C4", 3); circ(ax, (x, h + r * .8), r, fc="#5A5A5A", z=4); circ(ax, (x, h + r * .8), r * .82, fc="#D8D8D8", lw=.8, z=5); circ(ax, (x, h + r * .45), r * .42, fc="#F2E2C4", lw=1, z=6)
        t = np.linspace(0, 2 * np.pi, 13); [dot(ax, (x + r * .66 * np.cos(z), h + r * .85 + r * .6 * np.sin(z)), c=INK, r=2.2, z=7) for z in t if np.sin(z) > -.5]
    lab(ax, "sporangium", (4.2, 6.8), (6.4, 7.1), fs=10); lab(ax, "spores", (3.2, 6.85), (1.9, 7.0), fs=10); lab(ax, "sporangiophore", (3.68, 4.0), (2.8, 4.4), fs=10); lab(ax, "hypha (aseptate,\ncoenocytic)", (8.4, 1.85), (8.3, 3.0), fs=10, ha="left"); lab(ax, "rhizoids", (6.3, .8), (7.4, .7), fs=10); return save(fig, p)


def asper(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (-.3, 7.4))
    L(ax, (3.6, .6), (3.6, 4.1), c=BRN, lw=6); L(ax, (3.6, .6), (3.6, 4.1), c="#F2E2C4", lw=3.5); circ(ax, (3.6, 4.7), .72, fc="#F2E2C4", ec=BRN, z=4)
    for a in range(-50, 231, 20):
        L(ax, pt((3.6, 4.7), .72, a), pt((3.6, 4.7), 1.02, a), c=BRN, lw=3)
        for k in range(4): circ(ax, pt((3.6, 4.7), 1.16 + .24 * k, a), .115, fc="#4F8A8B", lw=.7, z=4)
    lab(ax, "conidia in\nchains", (4.6, 5.88), (6.0, 6.5), fs=10); lab(ax, "vesicle", (3.9, 4.6), (6.0, 4.1), fs=10); lab(ax, "conidiophore", (3.66, 2.3), (4.7, 2.3), fs=10); T(ax, 3.4, .12, "Aspergillus", RED, 11.5)
    x0 = 11.4; L(ax, (x0, .6), (x0, 3.4), c=BRN, lw=6); L(ax, (x0, .6), (x0, 3.4), c="#F2E2C4", lw=3.5); L(ax, (x0 - .08, 1.6), (x0 + .08, 1.6), lw=1.2)
    for a, l in ((60, 1.1), (90, 1.3), (120, 1.1)):
        q = pt((x0, 3.4), l, a); L(ax, (x0, 3.4), q, c=BRN, lw=4)
        for b in (-18, 0, 18):
            r = pt(q, .6, a + b); L(ax, q, r, c=BRN, lw=2.6)
            for k in range(4): circ(ax, pt(r, .16 + .25 * k, a + b * .5), .12, fc="#6BA368", lw=.7, z=4)
    lab(ax, "conidia", (11.75, 6.1), (14.2, 6.3), fs=10); lab(ax, "branched\nconidiophore", (11.9, 4.4), (14.2, 4.2), fs=10); lab(ax, "septum", (x0 + .1, 1.6), (12.6, 1.6), fs=10); T(ax, x0, .12, "Penicillium (brush-like)", RED, 11.5); return save(fig, p)


def spores(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 6)); tube(ax, [(3, 1.4), (3, 3.2), (3, 5.0)], 1.25, fc="#FFF3D6")
    for k in range(8): ell(ax, (3 + .12 * (-1)**k, 1.35 + k * .52), .62, .42, 12 * (-1)**k, fc="#8E6BB0", z=4)
    lab(ax, "ascus (sac)", (3.6, 4.4), (4.6, 4.9)); lab(ax, "8 ascospores\n(formed inside)", (3.3, 2.4), (4.6, 2.4)); T(ax, 3.4, .25, "Ascomycetes: endogenous spores", RED, 11.5)
    blob(ax, [(11.6, 1.0), (12.0, 1.0), (12.35, 3.0), (12.3, 4.1), (11.3, 4.1), (11.25, 3.0)], fc="#FFF3D6")
    for x, t in ((11.35, 10.9), (11.65, 11.5), (11.95, 12.1), (12.25, 12.7)): L(ax, (x, 4.12), (t, 4.8), lw=1.4); ell(ax, (t, 5.05), .42, .56, 0, fc="#C77B3B", z=4)
    lab(ax, "4 basidiospores\n(formed outside)", (12.9, 5.1), (13.8, 5.0)); lab(ax, "sterigma", (12.5, 4.5), (13.8, 3.9)); lab(ax, "basidium (club)", (12.25, 2.8), (13.8, 2.7)); T(ax, 12.8, .25, "Basidiomycetes: exogenous spores", RED, 11.5); return save(fig, p)


def mush(p):
    fig, ax = canvas(5, None, (0, 10), (0, 7.6)); L(ax, (.6, 1.6), (9.4, 1.6), c=BRN, lw=1.6); poly(ax, [(4.45, 1.5), (5.55, 1.5), (5.35, 5.2), (4.65, 5.2)], "#F7EEDD"); blob(ax, [(2.2, 5.0), (2.8, 6.3), (5, 7.1), (7.2, 6.3), (7.8, 5.0), (5, 4.75)], fc="#D9A066", z=3)
    q = [(2.35, 5.0), (3.4, 4.65), (5, 4.55), (6.6, 4.65), (7.65, 5.0)]; blob(ax, q + [(5, 5.35)], fc="#A86B3C", z=4)
    for x in np.linspace(2.9, 7.1, 15): L(ax, (x, 4.78 + .1 * abs(x - 5) / 2), (5 + (x - 5) * .55, 5.22), lw=.8, c="#5C3314", z=5)
    ell(ax, (5, 3.7), 1.5, .35, 0, fc="#EADCC2", z=5); 
    for x in (3.6, 4.4, 5.2, 6.1): wire(ax, [(5, 1.5), ((x + 5) / 2, 1.0), (x, .5), (x - .5, .25)], "#8C7A5B", 1.2)
    lab(ax, "pileus (cap)", (6.8, 6.3), (7.6, 6.9)); lab(ax, "gills (bear\nbasidia)", (6.2, 4.9), (7.8, 3.9)); lab(ax, "annulus\n(ring)", (4.4, 3.7), (2.8, 3.6)); lab(ax, "stipe\n(stalk)", (5.4, 2.5), (6.6, 2.5)); lab(ax, "mycelium", (4.2, .75), (2.6, .9)); return save(fig, p)


def lichen(p):
    fig, ax = canvas(7, None, (0, 14), (0, 5.6)); rect(ax, .8, .7, 8.6, 4.2, fc="#FBF7EC"); g = np.random.default_rng(5)
    for yy, n in ((4.55, 1), (4.2, 1), (1.05, 1)):
        for x in np.arange(1.1, 9.3, .55): ell(ax, (x + g.uniform(-.08, .08), yy), .56, .36, 0, fc="#E9D3A8", ec=BRN, lw=.9)
    for i in range(26): x, y = g.uniform(1, 8.4), g.uniform(1.5, 3.8); wire(ax, [(x, y), (x + .5, y + g.uniform(-.4, .4)), (x + 1.0, y + g.uniform(-.3, .3))], "#B98F54", 1.6)
    for i in range(24): circ(ax, (g.uniform(1.2, 9.1), g.uniform(3.15, 3.85)), .17, fc="#4FA35B", lw=.7, z=5)
    for x in (2.4, 5, 7.4): wire(ax, [(x, .85), (x + .1, .4), (x, .05)], BRN, 1.8)
    lab(ax, "upper cortex (fungus)", (9.1, 4.5), (9.8, 4.8)); lab(ax, "algal layer: phycobiont", (9.0, 3.5), (9.8, 3.7)); lab(ax, "fungal hyphae: mycobiont", (9.0, 2.2), (9.8, 2.5)); lab(ax, "lower cortex", (9.1, 1.05), (9.8, 1.35)); lab(ax, "rhizine", (7.45, .35), (9.8, .35)); return save(fig, p)


def tmv(p):
    fig, ax = canvas(6.6, None, (0, 13.2), (0, 7.2)); X0, X1 = 4.2, 7.2
    for i in range(13):
        y = .8 + i * .42
        for j in range(7): x = X0 + .2 + j * .43; ell(ax, (x, y + .06 * j), .46, .36, 15, fc="#A5CF7E", ec=DG, lw=.9, z=3 + i * .05)
    cx = 5.7; t = np.linspace(0, 6 * np.pi, 200); ax.plot(cx + .55 * np.cos(t), 5.9 + t / (6 * np.pi) * 1.05 + .12 * np.sin(t), color=RED, lw=2.4, zorder=8); ell(ax, (cx, 6.05), 1.1, .3, 5, fc="white", lw=1, z=7)
    V(ax, (3.6, .8), (3.6, 6.2), GREY, 1.2, style="<|-|>", ms=9); T(ax, 2.0, 3.5, "rod-shaped\nabout 300 nm\nlong", fs=10, b=False); lab(ax, "ssRNA (helical)", (6.25, 6.7), (8.2, 6.8)); lab(ax, "hollow core", (5.7, 6.05), (8.2, 5.7)); lab(ax, "capsomere\n(protein unit)", (7.0, 4.0), (8.2, 4.0)); lab(ax, "capsid = all the\ncapsomeres", (6.9, 2.3), (8.2, 2.1)); return save(fig, p)


def phage(p):
    fig, ax = canvas(6.6, None, (0, 13.2), (0, 8.4)); c = (6, 6.6); H = [pt(c, 1.35, a) for a in (90, 30, -30, -90, -150, 150)]; poly(ax, H, "#F9D5C9", lw=2); poly(ax, [H[1], H[3], H[5]], "none", lw=1); [L(ax, H[i], q, lw=1) for i, q in ((0, H[1]), (0, H[5]), (2, H[3]))]
    wire(ax, [(5.4, 6.9), (6.4, 7.1), (5.6, 6.5), (6.5, 6.4), (5.7, 6.0), (6.1, 5.7)], RED, 1.8, 5); rect(ax, 5.35, 4.95, 1.3, .3, fc="#B7C7E0"); rect(ax, 5.55, 2.75, .9, 2.2, fc="#DCE7F5")
    for y in np.arange(2.95, 4.95, .22): L(ax, (5.55, y), (6.45, y + .08), lw=.9)
    rect(ax, 5.88, 2.75, .24, 2.2, fc="white", lw=1, z=3); rect(ax, 5.15, 2.4, 1.7, .35, fc="#B7C7E0")
    for s in (-1, 1):
        for a, b in ((1.6, 3.2), (2.4, 2.6), (1.0, 3.6)): wire(ax, [(6 + s * .75, 2.55), (6 + s * (a + .9), 4.0 - .3 * a), (6 + s * b, 1.0)], INK, 1.6) if 0 else L(ax, (6 + s * .75, 2.6), (6 + s * (a + .9), 4.3 - .5 * a), (6 + s * (a + 1.7), .9), lw=1.6)
        poly(ax, [(6 + s * .5, 2.4), (6 + s * .8, 2.4), (6 + s * .65, 1.9)], "#B7C7E0", lw=1)
    lab(ax, "head (capsid)", (7.1, 7.0), (8.4, 7.5)); lab(ax, "dsDNA (core)", (6.4, 6.4), (8.4, 6.3)); lab(ax, "collar", (6.6, 5.1), (8.4, 5.2)); lab(ax, "tail sheath", (5.6, 4.2), (3.4, 5.1)); lab(ax, "hollow core tube", (5.95, 3.6), (3.4, 6.1) if 0 else (3.2, 5.9)); lab(ax, "tail fibre", (9.72, 1.95), (10.3, 2.7)); lab(ax, "base plate with\ntail pins", (6, 2.5), (6, .9), ha="center"); return save(fig, p)


def five(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7.6)); block(ax, 9.4, 1.0, 9.0, 1.3, "MONERA : prokaryotic, unicellular", LB, 13); block(ax, 9.4, 3.4, 9.0, 1.3, "PROTISTA : eukaryotic, unicellular", LY, 13); V(ax, (9.4, 1.7), (9.4, 2.7), INK, 2)
    for x, s, t, c in ((3.2, "PLANTAE", "autotrophic\ncellulose wall", LG), (9.4, "FUNGI", "absorptive\nchitin wall", LR), (15.6, "ANIMALIA", "ingestive (holozoic)\nno cell wall", LP)): V(ax, (9.4 + (x - 9.4) * .4, 4.1), (x, 5.25), INK, 2); block(ax, x, 6.2, 5.4, 1.8, "", c); T(ax, x, 6.7, s, INK, 13); T(ax, x, 5.95, t, "#333", 10.5, False)
    T(ax, 1.9, 3.4, "multicellular\n↑\nunicellular", GREY, 10.5); T(ax, 16.6, 2.2, "eukaryotic\n↑\nprokaryotic", GREY, 10.5); return save(fig, p)


ALL = dict(domains=domains, ladder=ladder, five=five, shapes=shapes, bact=bact, nostoc=nostoc, diatom=diatom, gonyau=gonyau, euglena=euglena, protoz=protoz, param=param, mucor=mucor, spores=spores, asper=asper, mush=mush, lichen=lichen, tmv=tmv, phage=phage)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
