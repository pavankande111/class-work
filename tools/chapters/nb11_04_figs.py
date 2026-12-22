"""Figures: Biology XI Ch 4 Kingdom Animalia"""
from bf import *


def tree(p):
    fig, ax = canvas(9.8, None, (0, 19.6), (0, 9.4)); G = GREY
    def b(x, y, w, s, c, fs=10.5): block(ax, x, y, w, .72, s, c, fs)
    b(9.8, 8.9, 5.2, "KINGDOM ANIMALIA", LY, 12); b(3.2, 7.4, 5.2, "Cellular level: Porifera", LR); b(13.6, 7.4, 8.2, "Tissue / organ / organ-system level", LB); L(ax, (9.8, 8.5), (9.8, 8.15), (3.2, 8.15), (3.2, 7.78), c=G); L(ax, (9.8, 8.15), (13.6, 8.15), (13.6, 7.78), c=G)
    b(5.6, 5.9, 5.6, "Diploblastic, radial", LGR); b(15.0, 5.9, 5.6, "Triploblastic, bilateral*", LGR); L(ax, (13.6, 7.02), (13.6, 6.6), (5.6, 6.6), (5.6, 6.28), c=G); L(ax, (13.6, 6.6), (15, 6.6), (15, 6.28), c=G); T(ax, 5.6, 5.15, "Cnidaria, Ctenophora", INK, 10.5)
    for x, s, t in ((8.4, "Acoelomate", "Platyhelminthes"), (12.6, "Pseudocoelomate", "Aschelminthes"), (17.0, "Eucoelomate", "Annelida to Chordata")): L(ax, (15, 5.52), (15, 5.1), (x, 5.1), (x, 4.78), c=G); b(x, 4.4, 3.8, s, LP); T(ax, x, 3.7, t, INK, 10.5)
    for x, s, t in ((4.2, "No notochord", "Annelida, Arthropoda, Mollusca,\nEchinodermata, Hemichordata"), (13.6, "Notochord: CHORDATA", "")): L(ax, (17.0, 3.45), (17.0, 3.15), (x, 3.15), (x, 2.85), c=G); b(x, 2.48, 4.6, s, LR); T(ax, x, 1.55, t, INK, 10.5)
    for x, s in ((9.6, "Urochordata"), (13.3, "Cephalochordata"), (17.2, "Vertebrata")): L(ax, (13.6, 2.1), (13.6, 1.8), (x, 1.8), (x, 1.5), c=G); b(x, 1.13, 3.3, s, LY)
    T(ax, 9.8, .3, "* adult echinoderms are radial; their larvae are bilateral", "#444", 10, b=False); return save(fig, p)


def sym(p):
    fig, ax = canvas(9, None, (0, 18), (-.3, 6.2)); blob(ax, [(2, 1.3), (3.6, 1.2), (4.2, 2.2), (4.4, 3.4), (4.0, 4.6), (3.5, 4.4), (3.4, 3.3), (3.0, 2.9), (2.7, 3.6), (2.4, 5.2), (1.8, 5.2), (1.6, 3.8), (1.5, 2.2)], fc="#F0B58A")
    rs = np.random.RandomState(3); [circ(ax, q, .06, fc="#8C4A22", lw=.2, z=5) for q in ((2, 2), (2.6, 1.9), (3.3, 1.9), (3.8, 2.6), (2, 3), (2.1, 4), (3.9, 3.7), (2.1, 4.7), (2.6, 2.6), (3.6, 1.5))]
    c = (9, 3.4); circ(ax, c, 1.7, fc="#D5E8F7"); circ(ax, c, .55, fc="#F6D0D8"); [L(ax, pt(c, .55, a), pt(c, 1.7, a), c="#6C9CC4", lw=1.2) for a in range(0, 360, 45)]
    for a in (22, 67, 112, 157): L(ax, pt(c, 2.25, a), pt(c, 2.25, a + 180), c=RED, lw=1.2, ls="--")
    ell(ax, (15.3, 3.6), .9, .7, 0, fc="#8D5B3A"); ell(ax, (15.3, 2.35), 1.05, 2.1, 0, fc="#B07B4F")
    for s in (-1, 1):
        blob(ax, [(15.3 + s * .3, 3.2), (15.3 + s * 1.9, 4.5), (15.3 + s * 2.1, 3.5), (15.3 + s * 1.2, 2.5), (15.3 + s * .35, 2.5)], fc="#CFE3EE", z=4); wire(ax, [(15.3 + s * .15, 3.9), (15.3 + s * .5, 4.6), (15.3 + s * 1.0, 4.9)], INK, 1.4); circ(ax, (15.3 + s * .33, 3.75), .12, fc=RED, z=6)
    L(ax, (15.3, .9), (15.3, 5.4), c=RED, lw=1.4, ls="--")
    for x, s, t in ((3, "ASYMMETRY", "no plane gives equal halves\nmost sponges"), (9, "RADIAL", "any plane through the central axis\nCnidaria, Ctenophora"), (15.3, "BILATERAL", "only one plane: left and right\nflatworms to vertebrates")): T(ax, x, 5.9, s, RED, 12); T(ax, x, .35, t, "#333", 10, b=False)
    return save(fig, p)


def coelom(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (-.5, 6.6)); E, M, N = "#5B9BD5", "#E06666", "#8CC152"; from matplotlib.patches import Wedge
    X = (2.4, 7.2, 12.0, 16.8); y = 4.1
    for x in X: circ(ax, (x, y), 1.85, fc=E)
    circ(ax, (X[0], y), 1.55, fc="#E9E9E9"); circ(ax, (X[0], y), 1.1, fc=N); circ(ax, (X[0], y), .75, fc="white"); lab(ax, "mesogloea", (X[0] + 1.0, y - .9), (X[0] + 1.6, 1.6), ha="center", fs=9.5)
    circ(ax, (X[1], y), 1.55, fc=M); circ(ax, (X[1], y), .95, fc=N); circ(ax, (X[1], y), .6, fc="white"); lab(ax, "solid mesoderm", (X[1] + 1.0, y - .85), (X[1] + 1.3, 1.6), ha="center", fs=9.5)
    circ(ax, (X[2], y), 1.55, fc=M); circ(ax, (X[2], y), 1.25, fc="#FFF9DC"); circ(ax, (X[2], y), .8, fc=N); circ(ax, (X[2], y), .5, fc="white"); lab(ax, "pseudocoelom", (X[2] + .75, y - .7), (X[2] + 1.0, 1.6), ha="center", fs=9.5)
    circ(ax, (X[3], y), 1.55, fc=M); circ(ax, (X[3], y), 1.25, fc="#FFF9DC"); circ(ax, (X[3], y), .85, fc=M); circ(ax, (X[3], y), .65, fc=N); circ(ax, (X[3], y), .4, fc="white"); lab(ax, "true coelom", (X[3] + .75, y - .72), (X[3] + .9, 1.6), ha="center", fs=9.5)
    for x, s, t in zip(X, ("Diploblastic", "Acoelomate", "Pseudocoelomate", "Eucoelomate"), ("Hydra", "flatworms", "roundworms", "earthworm, human")): T(ax, x, 6.3, s, INK, 12); T(ax, x, .72, t, "#333", 10.5, b=False)
    for x, c, s in ((4.2, E, "ectoderm"), (8.6, M, "mesoderm"), (13.0, N, "endoderm")): rect(ax, x, -.4, .5, .38, fc=c, lw=1); T(ax, x + .7, -.21, s, INK, 10.5, False, ha="left")
    return save(fig, p)


def plans(p):
    fig, ax = canvas(9, None, (0, 18), (-.7, 6.4))
    q = [(1.6, 1.1), (3.8, 1.1), (4.3, 2.8), (3.7, 5.0), (3.2, 5.0), (3.4, 2.9), (3.1, 1.8), (2.3, 1.8), (2.0, 2.9), (2.2, 5.0), (1.7, 5.0), (1.1, 2.8)]; poly(ax, q, "#F2C58F"); 
    for y in (2.2, 3.1, 4.0): V(ax, (.3, y), (1.75, y), BLUE, 1.6); V(ax, (5.1, y), (3.7, y), BLUE, 1.6)
    V(ax, (2.7, 3.2), (2.7, 6.0), BLUE, 2.4)
    outer = [(7.6, 1.1), (10.2, 1.1), (10.4, 3.2), (9.7, 4.6), (8.1, 4.6), (7.4, 3.2)]; blob(ax, outer, fc="#F4C6CE"); blob(ax, [(8.2, 1.7), (9.6, 1.7), (9.8, 3.2), (9.2, 4.35), (8.6, 4.35), (8.0, 3.2)], fc="white", z=3); rect(ax, 8.55, 4.2, .7, .75, fc="white", ec="white", z=4)
    for s in (-1, 1): [wire(ax, [(8.9 + s * .6, 4.55), (8.9 + s * k, 5.3), (8.9 + s * (k + .45), 5.7)], "#C6566E", 2.6) for k in (.9, 1.35)]
    V(ax, (8.72, 5.9), (8.72, 3.6), GREEN, 2); V(ax, (9.12, 3.6), (9.12, 5.9), ORANGE, 2)
    blob(ax, [(12.6, 3.0), (13.2, 4.2), (15.2, 4.5), (17.0, 4.1), (17.6, 3.0), (17.0, 1.9), (15.2, 1.5), (13.2, 1.8)], fc="#CDE0F2"); tube(ax, [(12.5, 3.0), (14, 3.1), (15.5, 2.9), (17.7, 3.0)], .8, fc="#FCE8B2", z=4)
    V(ax, (11.7, 3.0), (13.0, 3.05), GREEN, 2); V(ax, (17.2, 3.0), (17.95, 3.0), ORANGE, 2); T(ax, 12.2, 3.6, "mouth", GREEN, 10); T(ax, 17.4, 4.3, "anus", ORANGE, 10); T(ax, 15.2, 3.0, "gut", INK, 10, zorder=8); T(ax, 15.2, 4.0, "body cavity", INK, 10)
    lab(ax, "osculum", (3.0, 5.2), (4.3, 5.7), fs=9.5); T(ax, .9, 4.6, "water\nin", BLUE, 10); lab(ax, "one opening", (9.2, 4.9), (10.9, 4.6), fs=9.5)
    for x, s in ((2.7, "Cell aggregate plan\nPorifera"), (8.9, "Blind sac plan\nCnidaria, flatworms"), (15.2, "Tube within tube plan\nroundworms onwards")): T(ax, x, .05, s, RED, 11)
    return save(fig, p)


def sponge(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 7.4)); poly(ax, np.vstack([[(2.4, .9), (4.6, .9)], [(5.5 + .12 * (-1)**i, y) for i, y in enumerate(np.linspace(1.8, 5.8, 11))], [(4.5, 6.4), (4.2, 6.2)], [(4.35, y) for y in np.linspace(5.6, 2.2, 5)], [(3.5, 1.7)], [(2.65, y) for y in np.linspace(2.2, 5.6, 5)], [(2.8, 6.2), (2.5, 6.4)], [(1.5 + .12 * (-1)**i, y) for i, y in enumerate(np.linspace(5.8, 1.8, 11))]]), "#F2C58F")
    for y in np.linspace(2.3, 5.5, 6):
        for x0, x1 in ((1.6, 2.65), (5.4, 4.35)): L(ax, (x0, y), (x1, y), c="white", lw=4.5, z=4); L(ax, (x0, y), (x1, y), c="#8FB8DE", lw=2.2, z=4.1)
    for x in (2.6, 2.95, 3.3, 3.7, 4.05, 4.4): L(ax, (x, 6.2), (x + (x - 3.5) * .3, 6.95), c=GREY, lw=1.6)
    V(ax, (.4, 3.55), (1.7, 3.58), BLUE, 2); V(ax, (3.5, 3.6), (3.5, 5.7), BLUE, 2.4)
    lab(ax, "osculum\n(water out)", (3.7, 6.3), (6.2, 6.8)); lab(ax, "ostia\n(water in)", (5.45, 4.86), (6.5, 5.1)); lab(ax, "spongocoel", (3.8, 3.3), (6.5, 3.6)); lab(ax, "body wall lined\nby choanocytes", (4.4, 2.6), (6.5, 2.2)); T(ax, 3.5, .35, "Sycon (section)", RED, 11.5)
    blob(ax, [(12.2, 1.8), (13.4, 1.4), (14.6, 1.8), (14.8, 3.0), (14.2, 3.9), (12.6, 3.9), (12.0, 3.0)], fc="#CFE3F5"); circ(ax, (13.4, 2.5), .5, fc="#C9B3E0", z=4); poly(ax, [(12.8, 3.9), (12.4, 5.5), (14.4, 5.5), (14.0, 3.9)], "#EAF3FB"); [L(ax, (12.8 + .3 * i, 3.9), (12.4 + .5 * i, 5.5), c=GREY, lw=.9, z=4) for i in range(5)]
    wire(ax, [(13.4, 3.7), (13.6, 4.9), (13.1, 5.9), (13.7, 6.9)], RED, 2.4); lab(ax, "flagellum", (13.4, 6.4), (15.0, 6.6)); lab(ax, "collar", (14.2, 4.9), (15.2, 5.0)); lab(ax, "nucleus", (13.6, 2.5), (15.4, 2.6)); T(ax, 13.4, .7, "Choanocyte (collar cell)", RED, 11.5); return save(fig, p)


def _polyp(ax, x, y, h=3.0, w=1.1):
    blob(ax, [(x - w * .6, y), (x + w * .6, y), (x + w * .55, y + h * .6), (x + w * .42, y + h), (x - w * .42, y + h), (x - w * .55, y + h * .6)], fc="#F4C6CE"); blob(ax, [(x - .3 * w, y + .4), (x + .3 * w, y + .4), (x + .26 * w, y + h * .85), (x - .26 * w, y + h * .85)], fc="white", z=3)
    for a in (35, 60, 90, 120, 145): wire(ax, [(x + .42 * w * np.cos(np.radians(a)), y + h), pt((x, y + h), w * .9, a), pt((x, y + h), w * 1.6, a + 8)], "#C6566E", 2.6)


def _medusa(ax, x, y, r=1.6):
    t = np.linspace(0, np.pi, 40); poly(ax, np.vstack([np.c_[x + r * np.cos(t), y + r * .8 * np.sin(t)], [(x - r * .5, y - .12), (x + r * .5, y - .12)]]), "#D5E8F7"); [wire(ax, [(x + k * r, y), (x + k * r * 1.1, y - .7), (x + k * r * .95, y - 1.5)], "#6C9CC4", 1.8) for k in (-.95, -.7, .7, .95)]
    [wire(ax, [(x + k, y), (x + k * 1.4, y - 1.0), (x + k * 1.1, y - 1.9)], "#C6566E", 3.2) for k in (-.32, .32)]


def cnid(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 7)); _polyp(ax, 2.4, 1.6); lab(ax, "tentacles with\ncnidoblasts", (3.6, 5.6), (4.5, 6.2)); lab(ax, "coelenteron", (2.5, 3.0), (4.4, 3.2)); lab(ax, "basal disc", (2.8, 1.65), (4.4, 1.7)); T(ax, 2.6, .8, "POLYP (Hydra)", RED, 11.5)
    _medusa(ax, 9.0, 3.9); lab(ax, "umbrella", (9.6, 4.8), (10.8, 5.7)); lab(ax, "marginal\ntentacles", (10.6, 3.0), (11.4, 3.0)); lab(ax, "oral arms", (8.65, 2.7), (7.2, 1.9), ha="center"); T(ax, 9.0, .8, "MEDUSA (Aurelia)", RED, 11.5)
    block(ax, 15.4, 5.9, 3.6, .9, "POLYPS (2n)", "#F9DDE2", 11); block(ax, 15.4, 2.3, 3.6, .9, "MEDUSAE (2n)", "#D5E8F7", 11); V(ax, (17.0, 5.4), (17.0, 2.8), BLUE, 2.2); V(ax, (13.8, 2.8), (13.8, 5.4), RED, 2.2); T(ax, 16.7, 4.1, "asexual\n(budding)", BLUE, 10, ha="right"); T(ax, 13.5, 4.1, "sexual:\ngametes", RED, 10, ha="right") if 0 else T(ax, 14.0, 3.35, "sexual", RED, 10, ha="left"); T(ax, 15.4, .8, "Metagenesis (Obelia)", RED, 11.5); return save(fig, p)


def cnido(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7)); blob(ax, [(2, 1.3), (3.6, 1.0), (5.2, 1.3), (5.7, 3.2), (4.9, 5.2), (2.4, 5.2), (1.5, 3.2)], fc="#E7F2DC"); blob(ax, [(2.6, 2.6), (3.6, 2.2), (4.6, 2.6), (4.8, 4.0), (4.2, 4.9), (3.0, 4.9), (2.4, 4.0)], fc="#FBE3C8", z=3)
    t = np.linspace(0, 6 * np.pi, 200); ax.plot(3.6 + (.55 + .02 * t) * np.cos(t), 2.75 + .058 * t + .16 * np.sin(t), color=RED, lw=1.8, zorder=5); L(ax, (3.6, 3.95), (3.6, 4.85), c=RED, lw=3, z=5); ell(ax, (3.6, 5.15), 1.5, .35, 0, fc="#C98B4B", z=5); L(ax, (5.15, 5.0), (5.6, 5.9), c=INK, lw=2.2); ell(ax, (3.6, 1.65), 1.1, .5, 0, fc="#C9B3E0", z=4)
    lab(ax, "operculum (lid)", (3.2, 5.25), (2.4, 6.3), ha="center"); lab(ax, "cnidocil\n(trigger)", (5.5, 5.7), (6.4, 6.1)); lab(ax, "coiled thread tube", (4.2, 3.4), (6.3, 4.0)); lab(ax, "nematocyst\ncapsule", (4.6, 2.8), (6.3, 2.6)); lab(ax, "nucleus", (3.9, 1.6), (6.3, 1.3)); T(ax, 3.6, .4, "Before discharge", RED, 11.5)
    blob(ax, [(11, 1.3), (12.6, 1.0), (14.2, 1.3), (14.7, 2.6), (14.0, 3.8), (11.2, 3.8), (10.5, 2.6)], fc="#E7F2DC"); blob(ax, [(11.9, 2.1), (13.3, 2.1), (13.4, 3.0), (13.0, 3.7), (12.2, 3.7), (11.8, 3.0)], fc="#FBE3C8", z=3); ell(ax, (12.6, 1.55), 1.1, .45, 0, fc="#C9B3E0", z=4); poly(ax, [(12.25, 3.7), (12.95, 3.7), (12.8, 4.9), (12.4, 4.9)], "#F1B8A0", z=5)
    for s in (-1, 1): L(ax, (12.6 + s * .25, 4.0), (12.6 + s * .85, 4.45), lw=2, z=6); L(ax, (12.6 + s * .2, 4.45), (12.6 + s * .7, 4.85), lw=2, z=6)
    wire(ax, [(12.6, 4.9), (12.9, 5.8), (14.2, 6.3), (15.6, 6.0), (16.6, 6.4)], RED, 2.4); lab(ax, "thread tube shot out\n(injects toxin)", (15.2, 6.05), (15.6, 5.0), ha="center"); lab(ax, "spines and stylets", (13.3, 4.4), (15.0, 3.7)); T(ax, 12.6, .4, "After discharge", RED, 11.5); return save(fig, p)


def cteno(p):
    fig, ax = canvas(6.6, None, (0, 13.2), (0, 6.9)); ell(ax, (3.6, 3.9), 3.4, 4.2, 0, fc="#DDEBFA")
    for k in (-1.3, -.75, -.2, .35, .9, 1.4):
        t = np.linspace(-1, 1, 12); X = 3.6 + k * np.sqrt(np.clip(1 - (t * .85)**2, 0, 1)); Y = 3.9 + 1.75 * t; ax.plot(X, Y, color="#3B82C4", lw=1.2, zorder=4); [L(ax, (x - .13, y), (x + .13, y), c="#3B82C4", lw=1.8, z=5) for x, y in zip(X[1:-1], Y[1:-1])]
    for s in (-1, 1): wire(ax, [(3.6 + s * 1.2, 3.0), (3.6 + s * 1.9, 1.6), (3.6 + s * 1.6, .7)], "#C6566E", 2); [L(ax, (3.6 + s * (1.75 + .02 * i), 1.95 - .22 * i), (3.6 + s * (2.15 + .02 * i), 1.8 - .22 * i), c="#C6566E", lw=1) for i in range(5)]
    lab(ax, "comb plates\n(8 rows of cilia)", (4.5, 4.7), (6.0, 5.6)); lab(ax, "tentacle with\ncolloblasts", (5.4, 1.4), (6.4, 2.0)); T(ax, 3.6, .3, "Pleurobrachia", RED, 11.5)
    c = (10.9, 4.6); ell(ax, c, 2.0, 1.5, 0, fc="#F9E7B8"); [circ(ax, pt(c, .85 if abs(np.sin(np.radians(a))) < .5 else .7, a), .16, fc="#F2B84B", lw=.8, z=5) for a in range(0, 360, 24)]; t = np.linspace(0, 5 * np.pi, 160); ax.plot(10.9 + .28 * np.cos(t), 3.85 - .16 * t, color=RED, lw=1.8, zorder=4); L(ax, (10.9, 3.9), (10.9, 1.2), c=PURPLE, lw=1.6)
    lab(ax, "sticky\ngranules", (11.5, 5.1), (12.0, 6.1), ha="center", fs=9.5); lab(ax, "spiral\nfilament", (11.15, 2.4), (11.7, 2.4), fs=9.5); T(ax, 10.9, .5, "Colloblast (lasso cell)", RED, 11.5); return save(fig, p)


def flat(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 7.4)); blob(ax, [(2.5, 1.2), (3.6, 2.6), (3.9, 4.4), (3.2, 5.5), (2.9, 6.3), (2.5, 6.6), (2.1, 6.3), (1.8, 5.5), (1.1, 4.4), (1.4, 2.6)], fc="#E58A92"); circ(ax, (2.5, 6.15), .22, fc="white", z=5); circ(ax, (2.5, 5.2), .3, fc="white", z=5); circ(ax, (2.5, 5.2), .1, fc=INK, z=6)
    for s in (-1, 1): wire(ax, [(2.5 + s * .15, 5.75), (2.5 + s * .6, 4.6), (2.5 + s * .6, 2.6), (2.5 + s * .2, 1.8)], "#8E3B46", 1.5)
    lab(ax, "oral sucker\nwith mouth", (2.65, 6.2), (4.0, 6.7), fs=9.5); lab(ax, "ventral sucker", (2.75, 5.2), (4.3, 5.3), fs=9.5); lab(ax, "branched\nintestine", (3.1, 3.4), (4.4, 3.4), fs=9.5); T(ax, 2.5, .6, "Fasciola (liver fluke)", RED, 11)
    x, y = 8.2, 6.6; circ(ax, (x, y), .42, fc="#F7E9C8", z=5); [circ(ax, (x + s * .22, y - .1), .11, fc="white", z=6) for s in (-1, 1)]; [L(ax, pt((x, y + .42), .02, a), pt((x, y + .42), .25, a), lw=1.6) for a in (30, 60, 90, 120, 150)]
    yy = 6.15
    for i in range(16):
        w = .28 + .08 * i; h = .1 + .028 * i; rect(ax, x - w / 2, yy - h, w, h, fc="#F7E9C8", lw=1, z=4); yy -= h
        if i > 9: L(ax, (x, yy + .08), (x, yy + h - .06), c="#B5651D", lw=1.4, z=5)
    lab(ax, "scolex: 4 suckers\nand hooks", (8.5, 6.5), (9.5, 6.6), fs=9.5); lab(ax, "neck", (8.35, 6.05), (9.5, 5.7), fs=9.5); lab(ax, "immature\nproglottids", (8.5, 5.0), (9.8, 4.8), fs=9.5); lab(ax, "mature", (8.7, 3.6), (9.9, 3.5), fs=9.5); lab(ax, "gravid\n(full of eggs)", (8.9, 1.9), (10.0, 2.1), fs=9.5); T(ax, 8.4, .6, "Taenia (tapeworm)", RED, 11)
    blob(ax, [(14.9, 1.3), (15.5, 2.6), (15.6, 4.4), (15.8, 5.3), (15.35, 5.6), (14.9, 6.2), (14.45, 5.6), (14.0, 5.3), (14.2, 4.4), (14.3, 2.6)], fc="#B9A48C"); [(circ(ax, (14.9 + s * .22, 5.4), .13, fc="white", z=5), circ(ax, (14.9 + s * .18, 5.4), .06, fc=INK, z=6)) for s in (-1, 1)]
    wire(ax, [(14.9, 5.0), (14.9, 3.6)], "#5B4632", 2); [wire(ax, [(14.9, 3.5), (14.9 + s * .35, 2.8), (14.9 + s * .2, 1.9)], "#5B4632", 2) for s in (-1, 1)]; ell(ax, (14.9, 3.5), .3, .7, 0, fc="#F4D9C0", z=5)
    lab(ax, "eye spots", (15.1, 5.4), (16.2, 5.9), fs=9.5); lab(ax, "pharynx\nand mouth", (15.0, 3.4), (16.3, 3.6), fs=9.5); lab(ax, "gastrovascular\ncavity", (15.2, 2.6), (16.2, 2.1), fs=9.5); T(ax, 15.1, .6, "Planaria (free living)", RED, 11); return save(fig, p)


def ascaris(p):
    fig, ax = canvas(8, None, (0, 16), (0, 5.8)); tube(ax, [(1.0, 4.4), (4, 4.9), (8, 4.2), (12.4, 4.6), (14.2, 4.5)], .55, fc="#F1D3B3", taper=(.55, .25)); tube(ax, [(2.2, 2.4), (5, 2.9), (8, 2.3), (10.6, 2.6), (11.7, 2.3), (11.8, 1.6), (11.2, 1.4)], .4, fc="#F1D3B3", taper=(.4, .2))
    L(ax, (11.25, 1.35), (10.95, 1.0), lw=1.6); L(ax, (11.3, 1.3), (11.1, .95), lw=1.6)
    T(ax, 2.6, 5.35, "FEMALE", RED, 11.5); T(ax, 2.6, 1.7, "MALE", BLUE, 11.5); lab(ax, "longer and wider", (7.0, 4.4), (7.0, 5.3), ha="center"); lab(ax, "straight tail end", (13.9, 4.5), (13.6, 3.4), ha="center"); lab(ax, "curved tail end", (11.85, 1.9), (12.8, 2.2)); lab(ax, "penial setae", (11.1, 1.05), (12.2, .7)); lab(ax, "tough cuticle", (5.4, 2.85), (5.6, 1.3), ha="center"); lab(ax, "mouth with\n3 lips", (2.1, 2.3), (1.0, 1.5), ha="center"); return save(fig, p)


def anne(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.6))
    def seg(P, w, c, z=4):
        q = spl(P, 200) if 0 else np.array(wire(ax, P, c, .1)); return q
    q = seg([(1.2, 5.4), (2.6, 4.6), (2.9, 3.2), (2.3, 1.9), (3.2, 1.2)], 1, "#E07A5F"); d = np.gradient(q, axis=0)
    for i in range(6, len(q) - 4, 8):
        n = np.array([-d[i, 1], d[i, 0]]); n = n / np.hypot(*n); a = tuple(q[i])
        for s in (-1, 1): L(ax, a, tuple(q[i] + s * .62 * n), c="#8C3B2A", lw=1.5, z=3)
        ell(ax, a, .5, .7, np.degrees(np.arctan2(d[i, 1], d[i, 0])), fc="#E88C74", lw=.9, z=4)
    for a in (110, 140, 170, 200): L(ax, (1.2, 5.45), pt((1.2, 5.45), .6, a), c=INK, lw=1.4)
    lab(ax, "tentacles", (.8, 5.8), (2.0, 6.1), fs=9.5); lab(ax, "parapodia", (3.4, 3.4), (4.2, 3.9), fs=9.5); T(ax, 2.9, .5, "Nereis (dioecious)", RED, 11)
    q = seg([(7.6, 5.6), (8.6, 4.4), (8.2, 3.0), (9.2, 1.8), (10.3, 1.4)], 1, "#C98D7B"); d = np.gradient(q, axis=0)
    for i in range(4, len(q) - 2, 5): ell(ax, tuple(q[i]), .34, .62, np.degrees(np.arctan2(d[i, 1], d[i, 0])), fc="#F3D6A2" if 50 < i < 78 else "#C98D7B", lw=.8, z=4)
    lab(ax, "clitellum", (8.75, 4.45), (9.6, 4.9), fs=9.5); lab(ax, "ring-like segments\n(metameres) with setae", (8.5, 2.7), (9.5, 3.2), fs=9.5); T(ax, 9.0, .5, "Pheretima (earthworm)", RED, 11)
    blob(ax, [(13.6, 5.0), (14.6, 4.6), (15.8, 3.4), (16.4, 2.2), (16.2, 1.5), (15.4, 1.6), (14.4, 2.6), (13.6, 3.8), (13.2, 4.7)], fc="#6E6B3D"); [L(ax, (13.75 + .27 * i - .28, 4.35 - .33 * i - .24), (13.75 + .27 * i + .45, 4.35 - .33 * i + .32), c="#3F3D1E", lw=1, z=4) for i in range(8)]
    circ(ax, (13.4, 5.0), .33, fc="#A9A56B", z=5); circ(ax, (16.25, 1.6), .45, fc="#A9A56B", z=5); lab(ax, "anterior sucker", (13.5, 5.1), (14.4, 5.8), fs=9.5); lab(ax, "posterior\nsucker", (16.4, 1.8), (16.5, 2.9), fs=9.5); T(ax, 14.9, .5, "Hirudinaria (leech)", RED, 11); return save(fig, p)


def arthro(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.8)); C = "#A5622E"
    for s in (-1, 1):
        wire(ax, [(3 + s * .15, 5.3), (3 + s * .9, 6.1), (3 + s * 1.9, 6.2)], INK, 1.3)
        for y, dx, dy in ((4.5, 1.5, .5), (3.9, 1.8, -.2), (3.4, 1.9, -1.4)): L(ax, (3 + s * .4, y), (3 + s * (.4 + dx * .55), y + .15), (3 + s * (.4 + dx), y + dy), lw=2, c=INK)
        blob(ax, [(3 + s * .05, 4.3), (3 + s * .85, 3.9), (3 + s * .75, 2.2), (3 + s * .25, 1.2), (3 + s * .03, 1.6)], fc="#C98046", z=5)
    ell(ax, (3, 4.65), 1.5, 1.0, 0, fc=C, z=6); ell(ax, (3, 5.25), .7, .55, 0, fc="#7C431A", z=5)
    lab(ax, "antenna", (4.6, 6.2), (5.2, 5.6), fs=9.5); lab(ax, "jointed leg", (4.5, 4.03), (5.3, 4.4), fs=9.5); lab(ax, "wing", (3.5, 2.6), (5.2, 2.3), fs=9.5); T(ax, 3, .55, "Cockroach: 3 pairs of legs", RED, 11)
    x = 10; ell(ax, (x, 4.0), 1.3, 1.5, 0, fc="#8C6A3F", z=4)
    for i in range(5): rect(ax, x - .5 + .04 * i, 3.1 - .32 * i, 1.0 - .08 * i, .32, fc="#A9834F", lw=1, z=4)
    q = [(x, 1.6), (x + .9, 1.25), (x + 1.7, 1.6), (x + 2.0, 2.4), (x + 1.7, 3.1)]
    wire(ax, q, INK, 11); wire(ax, q, "#A9834F", 8.5); [L(ax, pt(c, .2, a), pt(c, .2, a + 180), lw=1.2, z=6) for c, a in zip(q[1:4], (80, 140, 0))]
    poly(ax, [(x + 1.55, 3.25), (x + 1.85, 3.25), (x + 1.35, 3.7)], INK, z=6)
    for s in (-1, 1):
        for y, e in ((4.3, .5), (4.0, .1), (3.7, -.4), (3.45, -.9)): L(ax, (x + s * .55, y), (x + s * 1.15, y + .2), (x + s * 1.6, y + e), lw=1.8)
        L(ax, (x + s * .4, 4.6), (x + s * 1.1, 5.2), (x + s * .9, 5.8), lw=3.4, c="#8C6A3F"); ell(ax, (x + s * .85, 5.95), .45, .75, s * 10, fc="#A9834F", z=5); L(ax, (x + s * .85, 6.0), (x + s * .85, 6.4), lw=1.4, z=6)
    lab(ax, "pincer\n(pedipalp)", (x - .95, 5.9), (x - 2.2, 6.2), ha="center", fs=9.5); lab(ax, "sting", (x + 1.42, 3.62), (x + 1.7, 4.6), fs=9.5); T(ax, x + .1, .55, "Scorpion: 4 pairs of legs", RED, 11)
    q = np.array(wire(ax, [(14.0, 4.9), (15.2, 5.3), (16.6, 4.8), (16.9, 3.6), (16.0, 2.7), (15.0, 2.2)], "#5B3A22", .1)); d = np.gradient(q, axis=0)
    for i in range(3, len(q) - 2, 9):
        n = np.array([-d[i, 1], d[i, 0]]); n = n / np.hypot(*n); [L(ax, tuple(q[i]), tuple(q[i] + s * .55 * n), c=INK, lw=1, z=3) for s in (-1, 1)]; ell(ax, tuple(q[i]), .34, .62, np.degrees(np.arctan2(d[i, 1], d[i, 0])), fc="#6B4428", lw=.9, z=4)
    lab(ax, "many similar\nsegments", (16.0, 5.25), (15.0, 6.3), ha="center", fs=9.5); T(ax, 15.6, .55, "Millipede: 2 pairs per segment", RED, 11); return save(fig, p)


def moll(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (-.2, 6.4)); blob(ax, [(1.0, 1.5), (4.9, 1.5), (5.3, 2.1), (4.7, 2.5), (1.6, 2.4)], fc="#CDB38B"); circ(ax, (3.0, 3.5), 1.35, fc="#C98046", z=4); t = np.linspace(.6, 5 * np.pi, 260); r = 1.33 * (t / t[-1]); ax.plot(3.0 + r * np.cos(t - .3), 3.5 + r * np.sin(t - .3), color="#6B3A16", lw=2, zorder=5)
    for dx, h in ((.0, 1.0), (.35, .8)): wire(ax, [(4.7 + dx, 2.3), (5.0 + dx, 2.3 + h * .6), (5.2 + dx, 2.3 + h)], "#A58A5E", 2.4)
    lab(ax, "shell", (3.6, 4.6), (4.6, 5.4), fs=9.5); lab(ax, "tentacle", (5.35, 2.95), (5.9, 3.7), fs=9.5, ha="center"); lab(ax, "muscular foot", (2.4, 1.6), (1.6, .85), ha="center", fs=9.5); T(ax, 3.4, .1, "Pila (apple snail)", RED, 11)
    ell(ax, (9.6, 4.5), 1.9, 2.5, 0, fc="#D98E73", z=5); [(circ(ax, (9.6 + s * .45, 3.75), .2, fc="white", z=6), circ(ax, (9.6 + s * .45, 3.75), .09, fc=INK, z=7)) for s in (-1, 1)]
    for k, e in zip(np.linspace(-1, 1, 8), (-2.6, -2.0, -1.2, -.5, .5, 1.2, 2.0, 2.6)): wire(ax, [(9.6 + k * .7, 3.4), (9.6 + e * .65, 2.3), (9.6 + e, 1.5 + .25 * abs(k)), (9.6 + e * 1.12, 1.9)], "#C06B4E", 4)
    lab(ax, "8 arms with\nsuckers", (11.3, 2.0), (12.0, 3.0), ha="left", fs=9.5); T(ax, 9.6, .35, "Octopus: no shell", RED, 11)
    ell(ax, (15.6, 3.6), 1.9, 3.1, 0, fc="#8FA58C", z=4); [L(ax, (14.85, 2.65 + .3 * i), (15.6, 2.45 + .3 * i), (16.35, 2.65 + .3 * i), lw=1.5, z=6) for i in range(8)]; ell(ax, (15.6, 3.6), 2.6, 3.8, 0, fc="#CFC19B", z=3); lab(ax, "8 shell plates", (15.9, 4.2), (17.0, 5.8), fs=9.5, ha="center"); T(ax, 15.6, .35, "Chaetopleura (chiton)", RED, 11); return save(fig, p)


def echino(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.6))
    def star(c, f, R=2.1, r=.75): 
        P = [pt(c, R if i % 2 == 0 else r, 90 + 36 * i) for i in range(10)]; poly(ax, P, f, lw=2)
    c = (2.8, 3.7); star(c, "#EFA15A"); circ(ax, (3.15, 3.35), .17, fc="white", z=6); [circ(ax, pt(c, k, 90 + 72 * i), .07, fc="#8C4A16", lw=.3, z=5) for i in range(5) for k in (.4, .8, 1.2, 1.6)]
    lab(ax, "madreporite", (3.2, 3.3), (4.6, 2.2), ha="center", fs=9.5); lab(ax, "arm with\nspines", (2.6, 5.0), (1.2, 5.7), fs=9.5); T(ax, 2.8, .9, "Asterias: aboral side", RED, 11)
    c = (8.2, 3.7); star(c, "#F6CFA0"); circ(ax, c, .2, fc=INK, z=7)
    for i in range(5):
        a = 90 + 72 * i; L(ax, c, pt(c, 1.9, a), c="#B5651D", lw=1.6, z=5); [circ(ax, pt(pt(c, k, a), .13, a + s * 90), .075, fc="#6FB7E9", lw=.5, z=6) for k in np.arange(.4, 1.8, .2) for s in (-1, 1)]
    lab(ax, "mouth", c, (6.4, 5.9), fs=9.5); lab(ax, "tube feet in\nambulacral groove", (9.55, 4.05), (10.0, 5.6), fs=9.5); T(ax, 8.2, .9, "Asterias: oral side", RED, 11)
    c = (13.0, 3.3); circ(ax, c, .5, fc="#D9575A", z=5); [wire(ax, [pt(c, .4, a), pt(c, 1.2, a + 14), pt(c, 2.1, a - 6)], "#D9575A", 3) for a in range(18, 378, 72)]; T(ax, 13.0, .9, "Ophiothrix", RED, 11); T(ax, 13.0, .4, "(brittle star)", RED, 11)
    blob(ax, [(16.2, 1.8), (17.2, 1.9), (17.5, 3.4), (17.2, 4.8), (16.2, 4.8), (15.9, 3.4)], fc="#D98E45"); [circ(ax, (16.3 + .4 * j, 2.2 + .36 * i), .08, fc="#7A4A12", lw=.3, z=5) for i in range(7) for j in range(3)]; [wire(ax, [(16.7, 4.75), pt((16.7, 4.75), .5, a), pt((16.7, 4.75), 1.0, a + 8)], "#B5651D", 2.2) for a in (40, 65, 90, 115, 140)]
    T(ax, 16.7, .9, "Cucumaria", RED, 11); T(ax, 16.7, .4, "(sea cucumber)", RED, 11); return save(fig, p)


def bala(p):
    fig, ax = canvas(8, None, (0, 16), (0, 4.6)); tube(ax, [(5.0, 2.4), (8, 2.6), (11, 2.2), (14.4, 2.5)], .95, fc="#F0CBA0", taper=(.95, .5)); rect(ax, 3.7, 1.75, 1.3, 1.25, fc="#E3A25F", z=5); blob(ax, [(3.7, 1.95), (2.6, 1.75), (1.6, 2.35), (2.6, 2.95), (3.7, 2.8)], fc="#F6DDBE", z=4)
    [L(ax, (5.4 + .26 * i, 2.75), (5.5 + .26 * i, 2.45), lw=1.8, c="#8C4A16", z=6) for i in range(9)]; [L(ax, (9.8 + .32 * i, 2.75 - .03 * i), (9.9 + .32 * i, 2.25), lw=2.6, c="#6B8E4E", z=6) for i in range(5)]
    lab(ax, "proboscis", (2.4, 2.4), (1.8, 3.9), ha="center"); lab(ax, "collar", (4.3, 2.8), (4.3, 4.0), ha="center"); lab(ax, "gill slits\n(branchial region)", (6.4, 2.7), (6.9, 4.0), ha="center"); lab(ax, "genital region", (8.6, 2.4), (8.6, 1.0), ha="center"); lab(ax, "hepatic region", (10.6, 2.6), (10.8, 3.9), ha="center"); lab(ax, "anus", (14.3, 2.5), (14.6, 3.6), ha="center"); L(ax, (5.0, 1.35), (5.0, 1.2), (14.4, 1.2), (14.4, 1.5), c=GREY, lw=1.2); T(ax, 11.8, .75, "trunk", INK, 11); return save(fig, p)


def compare(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 7.6))
    blob(ax, [(1.6, 5.6), (3, 6.5), (8, 6.7), (12.4, 6.5), (13.8, 5.6), (12.4, 4.7), (8, 4.5), (3, 4.7)], fc="#F7EBD6"); tube(ax, [(1.6, 5.55), (8, 5.6), (13.7, 5.55)], .6, fc="#FCE8B2", z=4); L(ax, (2.6, 6.2), (12.8, 6.2), c=RED, lw=5, z=5); L(ax, (2.6, 4.95), (12.8, 4.95), c="#8A6BB8", lw=3, z=5); [circ(ax, (3.2 + i, 4.95), .13, fc="#8A6BB8", lw=.6, z=6) for i in range(10)]
    T(ax, .2, 7.3, "NON-CHORDATE", RED, 12, ha="left"); lab(ax, "heart (if present) dorsal", (9, 6.2), (9.5, 7.2), ha="center"); lab(ax, "gut", (13.0, 5.6), (14.6, 5.9)); lab(ax, "nerve cord ventral,\nsolid, double", (12.6, 4.95), (14.2, 4.6))
    blob(ax, [(1.6, 2.0), (3, 2.9), (8, 3.1), (12.4, 2.7), (15.8, 2.3), (12.4, 1.3), (8, .9), (3, 1.1)], fc="#E3EEF9"); L(ax, (2.4, 2.65), (14.2, 2.45), c="#8A6BB8", lw=4, z=5); tube(ax, [(2.2, 2.3), (8, 2.35), (14.2, 2.2)], .2, fc="#F4C24B", z=5); tube(ax, [(1.6, 1.85), (6, 1.85), (12.0, 1.7)], .42, fc="#FCE8B2", z=4); [L(ax, (3.0 + .3 * i, 2.02), (3.1 + .3 * i, 1.68), c=INK, lw=1.8, z=6) for i in range(6)]; ell(ax, (6.2, 1.33), .75, .36, 0, fc=RED, z=6)
    T(ax, .2, 3.6, "CHORDATE", BLUE, 12, ha="left"); lab(ax, "nerve cord dorsal, hollow, single", (7.0, 2.6), (7.8, 3.6), ha="center"); lab(ax, "notochord", (11.6, 2.3), (12.6, 3.5), ha="center"); lab(ax, "post-anal tail", (15.0, 2.25), (15.2, 1.2), ha="center"); lab(ax, "gill slits in pharynx", (3.9, 1.75), (3.0, .45), ha="center"); lab(ax, "heart ventral", (6.3, 1.25), (7.0, .4), ha="center"); lab(ax, "anus", (12.0, 1.6), (12.2, .5), ha="center"); return save(fig, p)


def proto(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 7)); blob(ax, [(1.2, 1.4), (3.6, 1.3), (4.2, 3.0), (4.4, 4.6), (4.0, 5.4), (3.5, 4.9), (3.0, 5.2), (2.6, 6.3), (1.8, 6.3), (1.6, 5.0), (.9, 3.4)], fc="#E58A92"); V(ax, (2.2, 6.9), (2.2, 5.9), BLUE, 1.8); V(ax, (4.0, 5.2), (4.7, 5.9), BLUE, 1.8); ell(ax, (2.2, 3.5), 1.4, 2.4, 0, fc="#F9DDE2", z=4); [L(ax, (1.8 + .2 * j, 2.8 + .35 * i), (1.8 + .2 * j, 3.0 + .35 * i), lw=1.4, z=5) for i in range(5) for j in range(5)]
    lab(ax, "branchial\naperture (in)", (2.5, 6.2), (3.5, 6.6), fs=9.5); lab(ax, "atrial\naperture (out)", (4.2, 5.1), (5.1, 4.8), fs=9.5); lab(ax, "pharynx with\ngill slits", (2.6, 3.0), (4.9, 3.4), fs=9.5); lab(ax, "test (tunic)", (3.7, 1.8), (4.9, 2.0), fs=9.5); T(ax, 2.8, .6, "Herdmania (adult)", RED, 11)
    blob(ax, [(7.8, 3.6), (9.0, 4.9), (12.4, 5.2), (15.6, 4.5), (17.9, 3.7), (15.6, 2.7), (12.4, 2.3), (9.2, 2.5)], fc="#FBE4E0"); L(ax, (8.6, 4.35), (12.4, 4.72), (16.6, 3.98), c="#8A6BB8", lw=3.4, z=5); L(ax, (8.2, 4.0), (12.4, 4.38), (17.2, 3.72), c="#F4C24B", lw=6, z=5)
    tube(ax, [(8.6, 3.4), (11.2, 3.45), (15.8, 3.3)], .75, fc="#F7B7B0", z=4, taper=(.75, .3)); [L(ax, (9.0 + .24 * i, 3.75), (9.12 + .24 * i, 3.1), lw=1.3, z=6) for i in range(12)]; [L(ax, (8.0, 3.3), pt((8.0, 3.3), .65, a), lw=1.2) for a in (190, 215, 240, 265)]; [L(ax, (12.6 + .4 * i, 4.95 - .1 * i), (12.85 + .4 * i, 4.75 - .1 * i), (12.6 + .4 * i, 4.6 - .1 * i), c=GREY, lw=1, z=4) for i in range(9)]
    lab(ax, "dorsal hollow nerve cord", (11.0, 4.6), (10.4, 6.2), ha="center", fs=9.5); lab(ax, "notochord\n(whole length)", (14.2, 4.1), (14.6, 6.1), ha="center", fs=9.5); lab(ax, "myotomes", (15.2, 4.3), (16.9, 5.4), ha="center", fs=9.5); lab(ax, "oral cirri", (7.6, 2.95), (7.4, 1.8), ha="center", fs=9.5); lab(ax, "pharynx,\ngill slits", (10.2, 3.2), (9.9, 1.75), ha="center", fs=9.5); lab(ax, "gut", (13.4, 3.4), (12.6, 1.6), ha="center", fs=9.5); lab(ax, "anus", (15.7, 3.05), (15.0, 1.7), ha="center", fs=9.5); lab(ax, "caudal fin", (17.4, 3.6), (17.2, 2.2), ha="center", fs=9.5); T(ax, 13.2, .5, "Branchiostoma (Amphioxus)", RED, 11); return save(fig, p)


def lamp(p):
    fig, ax = canvas(8, None, (0, 16), (0, 4.4)); tube(ax, [(.8, 2.4), (4, 2.7), (8, 2.2), (11.4, 2.5)], .95, fc="#9FA88B", taper=(.95, .55)); poly(ax, [(6.2, 2.75), (7.2, 3.35), (8.0, 2.6)], "#B9C0A6"); poly(ax, [(8.6, 2.6), (10.0, 3.3), (11.4, 2.6), (11.3, 2.2), (10.0, 1.75), (9.0, 2.0)], "#B9C0A6", z=2); circ(ax, (1.7, 2.7), .14, fc="white", z=6); [circ(ax, (2.3 + .38 * i, 2.62), .09, fc=INK, z=6) for i in range(7)]; poly(ax, [(.75, 2.8), (.95, 1.95), (1.3, 1.95)], "#F3B6A8", z=5)
    lab(ax, "7 pairs of gill slits", (3.4, 2.65), (3.6, 3.9), ha="center"); lab(ax, "median fins only", (9.8, 3.1), (9.8, 3.9), ha="center"); lab(ax, "jawless sucking mouth", (1.0, 2.1), (2.4, .9), ha="center"); lab(ax, "skin without scales", (6.4, 2.1), (7.2, .9), ha="center")
    c = (14.0, 2.4); circ(ax, c, 1.35, fc="#F3B6A8"); [poly(ax, [pt(pt(c, r, a), .13, a + 90), pt(pt(c, r, a), .13, a - 90), pt(c, r - .3, a)], "#F6D77A", lw=.7, z=5) for r, n in ((1.15, 16), (.75, 10)) for a in np.arange(0, 360, 360 / n)]; circ(ax, c, .3, fc="#7A1F1F", z=6); T(ax, 14.0, .5, "mouth with horny teeth", RED, 10.5); return save(fig, p)


def fishes(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 10.8)); y = 8.5; blob(ax, [(1.2, y + .1), (3.0, y + .8), (6, y + 1.0), (10, y + .6), (13, y + .25), (13, y - .15), (10, y - .45), (6, y - .7), (3.0, y - .45)], fc="#9DB2BF"); poly(ax, [(12.8, y + .1), (15.6, y + 1.7), (14.4, y + .2), (14.6, y - .7), (13, y - .1)], "#9DB2BF"); poly(ax, [(6.4, y + .95), (7.6, y + 2.0), (8.0, y + .8)], "#8399A8"); poly(ax, [(10.6, y + .5), (11.2, y + .95), (11.4, y + .4)], "#8399A8"); poly(ax, [(5.0, y - .6), (6.4, y - 1.7), (6.4, y - .65)], "#8399A8"); poly(ax, [(8.6, y - .55), (9.4, y - 1.15), (9.6, y - .48)], "#8399A8")
    circ(ax, (2.3, y + .32), .13, fc="white", z=6); [L(ax, (4.0 + .24 * i, y + .3), (3.95 + .24 * i, y - .25), lw=1.8, z=5) for i in range(5)]; L(ax, (2.3, y - .32), (3.0, y - .22), lw=2.2, z=6); ax.plot([5.4, 13], [y + .35, y + .1], color=INK, lw=1, ls="--", zorder=5)
    lab(ax, "ventral mouth", (2.6, y - .3), (1.8, y - 1.5), ha="center"); lab(ax, "5 to 7 gill slits,\nno operculum", (4.5, y - .2), (3.9, y - 2.0) if 0 else (4.2, y + 1.75), ha="center"); lab(ax, "lateral line", (9.4, y + .23), (10.0, y + 1.7), ha="center"); lab(ax, "heterocercal tail\n(unequal lobes)", (14.6, y + .9), (16.0, y + 1.3)); lab(ax, "clasper near pelvic\nfin (male)", (9.3, y - .95), (10.4, y - 1.5)); T(ax, 6.8, y - 2.3, "CHONDRICHTHYES: Scoliodon (dogfish)", RED, 12)
    y = 2.4; blob(ax, [(2.6, y), (4.0, y + 1.0), (6.6, y + 1.45), (9.6, y + .8), (11.4, y + .3), (11.4, y - .3), (9.6, y - .75), (6.6, y - 1.25), (4.0, y - .9)], fc="#B8C6A0"); poly(ax, [(11.2, y), (13.4, y + 1.3), (12.5, y), (13.4, y - 1.3)], "#9AAA80"); poly(ax, [(5.6, y + 1.35), (6.6, y + 2.2), (8.4, y + 1.1)], "#9AAA80"); poly(ax, [(5.0, y - .35), (6.2, y - .9), (6.0, y - .2)], "#9AAA80", z=6); poly(ax, [(7.0, y - 1.2), (7.8, y - 1.75), (8.2, y - 1.05)], "#9AAA80"); circ(ax, (3.6, y + .25), .17, fc="white", z=6); wire(ax, [(4.6, y + .95), (5.1, y + .1), (4.7, y - .85)], INK, 2.2)
    [wire(ax, [(5.8 + .55 * i, y + .8 - .1 * i - .4 * j), (6.05 + .55 * i, y + .6 - .1 * i - .4 * j), (5.8 + .55 * i, y + .4 - .1 * i - .4 * j)], "#71805A", 1) for i in range(8) for j in range(4 if i < 4 else 2)]
    lab(ax, "terminal mouth", (2.65, y), (1.5, y - 1.3), ha="center"); lab(ax, "operculum", (4.7, y + .5), (3.6, y + 2.2), ha="center"); lab(ax, "cycloid or\nctenoid scales", (8.6, y + .5), (10.2, y + 2.1), ha="center"); lab(ax, "homocercal tail\n(equal lobes)", (13.1, y + .8), (14.4, y + 1.0)); T(ax, 7, .25, "OSTEICHTHYES: Catla", RED, 12); return save(fig, p)


def hearts(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6)); R, U, M = "#E57373", "#7FA8DC", "#B98CC4"
    def bx(x, y, w, h, c, s): rect(ax, x, y, w, h, fc=c, lw=2); T(ax, x + w / 2, y + h / 2, s, INK, 11)
    bx(1.4, 3.5, 1.8, 1.2, U, "A"); bx(1.4, 1.8, 1.8, 1.7, U, "V"); bx(5.2, 3.5, 1.5, 1.2, U, "RA"); bx(6.7, 3.5, 1.5, 1.2, R, "LA"); bx(5.2, 1.8, 3.0, 1.7, M, "V")
    bx(10.0, 3.5, 1.5, 1.2, U, "RA"); bx(11.5, 3.5, 1.5, 1.2, R, "LA"); rect(ax, 10.0, 1.8, 3.0, 1.7, fc=M, lw=2); L(ax, (11.5, 1.8), (11.5, 2.75), lw=3, z=6); T(ax, 10.7, 2.3, "V", INK, 11); T(ax, 12.3, 2.3, "V", INK, 11)
    bx(14.8, 3.5, 1.5, 1.2, U, "RA"); bx(16.3, 3.5, 1.5, 1.2, R, "LA"); bx(14.8, 1.8, 1.5, 1.7, U, "RV"); bx(16.3, 1.8, 1.5, 1.7, R, "LV")
    for x, s, t in ((2.3, "FISHES: 2", "venous heart,\nsingle circulation"), (6.7, "AMPHIBIANS: 3", "mixed blood in\nthe ventricle"), (11.5, "REPTILES: 3", "partly divided ventricle\n(crocodile: 4)"), (16.3, "BIRDS, MAMMALS: 4", "no mixing,\ndouble circulation")): T(ax, x, 5.3, s, RED, 11.5); T(ax, x, 1.1, t, "#333", 10, b=False)
    for x, c, s in ((3.4, U, "deoxygenated"), (8.2, R, "oxygenated"), (12.6, M, "mixed")): rect(ax, x, .05, .5, .36, fc=c, lw=1); T(ax, x + .7, .23, s, INK, 10, False, ha="left")
    return save(fig, p)


ALL = dict(tree=tree, sym=sym, coelom=coelom, plans=plans, sponge=sponge, cnid=cnid, cnido=cnido, cteno=cteno, flat=flat, ascaris=ascaris, anne=anne, arthro=arthro, moll=moll, echino=echino, bala=bala, compare=compare, proto=proto, lamp=lamp, fishes=fishes, hearts=hearts)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
