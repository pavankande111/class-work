"""Diagrams for Notes - Physics XI, Ch 11 Electric Current Through Conductors."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np11_10_figs import q
W = 7.2
BAND = dict(black="#111111", brown="#7B3F00", red="#D00000", orange="#FF8C00", yellow="#FFD800", green="#2E9E3E", blue="#1F4FD0", violet="#8A2BE2", gray="#8C8C8C", white="#FFFFFF", gold="#CFAE3A", silver="#C4C8CC")


def cur(ax, p, u, s="I", c=RED, o=(0, .3), l=.5, fs=12):
    """current arrow of length l at p along u"""
    p, u = np.array(p, float), np.array(u, float); V(ax, p, p + l * u, c, 2.2, ms=15); T(ax, p[0] + l * u[0] / 2 + o[0], p[1] + l * u[1] / 2 + o[1], s, c, fs)


def flow(path):
    fig, ax = canvas(6.4, None, (-.2, 10.2), (-1.2, 4.6)); rect(ax, 0, 0, 10, 3.8, fc="#FAFAFA"); L(ax, (5, -.3), (5, 4.3), ls="--", c=PURPLE, lw=2); T(ax, 5.35, 4.3, "P", PURPLE); rng = np.random.default_rng(3)
    for i in range(20):
        x, y = .75 + (i % 10) * .95, .75 + (i // 10) * 1.0 + .95 * (i % 2) + .15 * rng.normal(); s = "+" if rng.random() > .5 else "-"; a = np.radians(rng.uniform(-60, 60) if rng.random() > .3 else rng.uniform(120, 240)); q(ax, (x, y), s, .17, fs=10); u = np.array([np.cos(a), np.sin(a)]); V(ax, np.array([x, y]) + .17 * u, np.array([x, y]) + .62 * u, GREY, 1.4, ms=10)
    V(ax, (6.4, -.45), (8.6, -.45), GREEN, 2.4); T(ax, 7.5, -.9, "forward direction", GREEN, 10.5); T(ax, 2.6, -.75, r"net charge  q = q$^+$ – q$^-$", fs=11); return save(fig, path)


def drift(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 4.6)); rng = np.random.default_rng(7)
    for x0, f in ((.4, 0), (7.6, 1)):
        rect(ax, x0 + .4, .4, 5.4, 2.8, fc="#F4EBDD", ec="none"); L(ax, (x0 + .4, .4), (x0 + 5.8, .4)); L(ax, (x0 + .4, 3.2), (x0 + 5.8, 3.2)); ell(ax, (x0 + 5.8, 1.8), .8, 2.8, fc="#EAD9BF"); ell(ax, (x0 + .4, 1.8), .8, 2.8, fc="#F4EBDD")
        if not f:
            for i in range(12): p = np.array([x0 + 1.2 + 1.2 * (i % 4), .95 + .85 * (i // 4)]); a = rng.uniform(0, 2 * np.pi); q(ax, p, "-", .17, fs=10); V(ax, p + .17 * np.array([np.cos(a), np.sin(a)]), p + .5 * np.array([np.cos(a), np.sin(a)]), BLUE, 1.5, ms=10)
        else:
            [circ(ax, (x0 + 1.1 + 1.0 * i, .85 + .95 * j), .2, fc="#D9A441", ec="#9C6B00") for i in range(5) for j in range(3)]; P = [(5.3, 1.25), (4.45, 2.35), (4.2, 1.35), (3.3, 2.2), (3.45, 1.3), (2.45, 2.3), (2.3, 1.2), (1.3, 1.9), (.9, 1.35)]; P = [(x0 + a, b) for a, b in P]; [ray(ax, a, b, BLUE, 1.7, .6) for a, b in zip(P, P[1:])]; q(ax, P[0], "-", .17, fs=10); V(ax, (x0 + 1.4, 3.65), (x0 + 4.8, 3.65), GREEN, 2.4); T(ax, x0 + 5.15, 3.72, r"$\vec{E}$", GREEN, 14); V(ax, (x0 + 4.2, -.05), (x0 + 2.0, -.05), RED, 2.4); T(ax, x0 + 4.8, -.05, r"$\vec{V}_d$", RED, 14)
    T(ax, 3.5, -.9, "(a) No field: random motion, no net flow", fs=10.5); T(ax, 10.8, -.9, "(b) With field: slow drift opposite to E", fs=10.5); return save(fig, path)


def wire(path):
    fig, ax = canvas(6.6, None, (-.6, 10.6), (-2.2, 3.7)); rect(ax, .6, 0, 8.6, 2.2, fc="#F4EBDD", ec="none"); L(ax, (.6, 0), (9.2, 0)); L(ax, (.6, 2.2), (9.2, 2.2)); ell(ax, (9.2, 1.1), .8, 2.2, fc="#EAD9BF"); ell(ax, (.6, 1.1), .8, 2.2, fc="#F4EBDD")
    for i in range(7):
        for j in range(2): p = np.array([1.9 + 1.05 * i + .4 * (j % 2), .65 + .9 * j]); q(ax, p, "-", .17, fs=10); V(ax, p - (.17, 0), p - (.62, 0), BLUE, 1.5, ms=10)
    dim(ax, (.6, 2.75), (9.2, 2.75), "L"); T(ax, 10.0, 1.1, "A", fs=13); V(ax, (3.4, -.45), (6.2, -.45), GREEN, 2.4); T(ax, 6.65, -.42, r"$\vec{E}$", GREEN, 14); V(ax, (6.2, -1.05), (3.4, -1.05), BLUE, 2.4); T(ax, 6.65, -1.05, r"$\vec{V}_d$", BLUE, 14); V(ax, (3.4, -1.65), (6.2, -1.65), RED, 2.4); T(ax, 6.65, -1.65, "I", RED, 13); T(ax, 1.8, -1.05, "electrons", BLUE, 10.5); T(ax, 1.5, -1.65, "conventional\ncurrent", RED, 10); T(ax, 5, 3.35, "number of free electrons = n × AL", fs=11); return save(fig, path)


def iv(path):
    fig, ax = canvas(W, None, (-.8, 14), (-1.6, 4.8)); axes(ax, (0, 0), 5.6, 4.1, "I", "V"); L(ax, (0, 0), (4.6, 3.45), c=BLUE, lw=2.6, ls="--"); x = np.linspace(0, 3.6, 60); curve(ax, x, .75 * x + .028 * x**3, RED, 2.8); T(ax, 4.9, 2.7, "ideal Ohm’s law", BLUE, 10); T(ax, 1.9, 3.2, "good\nconductor", RED, 10); T(ax, 2.6, -1.2, "(a) Conductor (it heats up, so\nR rises a little at large I)", fs=10)
    axes(ax, (8, 0), 5.4, 4.1, "V", "I"); f = pchip([0, .8, 1.6, 2.4, 3.3, 4.6], [0, .25, 1.4, 2.7, 3.3, 3.45]); x = np.linspace(0, 4.6, 100); curve(ax, 8 + x, f(x), PURPLE, 2.8); T(ax, 12.6, 2.6, "vacuum tube", PURPLE, 10.5); T(ax, 10.6, -1.0, "(b) Non-ohmic device", fs=10); return save(fig, path)


def simple(path):
    fig, ax = canvas(5.2, None, (-.7, 6.2), (-.9, 4.2)); resistor(ax, (.5, 3), (5, 3), None, 1.5, .2); T(ax, 1.4, 3.35, "A"); T(ax, 4.1, 3.35, "B"); dim(ax, (1.9, 2.5), (3.6, 2.5), "V"); L(ax, (.5, 3), (.5, .4)); L(ax, (5, 3), (5, .4)); cell(ax, (.5, .4), (5, .4), None, big=.42, small=.2); cur(ax, (.5, 1.3), (0, 1), "I", o=(-.35, 0), l=.6); cur(ax, (.75, 3), (1, 0), "I", o=(0, .35), l=.5); T(ax, 2.75, 3.6, "R", fs=13); T(ax, 2.75, -.35, "cell", fs=11); return save(fig, path)


def carbon(path):
    fig, ax = canvas(6.8, None, (-.4, 12.4), (-1.6, 3.4)); L(ax, (0, 1.4), (12, 1.4), lw=3, c="#999"); ax.add_patch(FancyBboxPatch((2.2, .6), 7.6, 1.6, boxstyle="round,pad=0,rounding_size=0.6", fc="#EBD3A6", ec=INK, lw=1.6, zorder=3))
    for x, c, n, r_ in ((3.2, "yellow", "yellow\n4", "1st digit"), (4.5, "violet", "violet\n7", "2nd digit"), (5.8, "orange", "orange\n× 10³", "multiplier"), (8.4, "gold", "gold\n± 5%", "tolerance")): rect(ax, x - .22, .6, .44, 1.6, fc=BAND[c], lw=1, z=4); T(ax, x, 2.75, n, fs=10.5); T(ax, x, .15, r_, fs=9.5)
    T(ax, 6, -.85, "4 7 × 10³ Ω ± 5%  =  47 kΩ ± 5%", RED, 13); return save(fig, path)


def rheo(path):
    fig, ax = canvas(6.6, None, (-.9, 11), (-1.3, 4.3)); rect(ax, 1.2, .4, 7.4, 1.3, fc="#E4DCCB", lw=1.4)
    for x in np.linspace(1.4, 8.4, 36): L(ax, (x, .3), (x + .12, 1.8), c="#8A5A2B", lw=1.6, z=3)
    [L(ax, (x, -.4), (x, 2.75), lw=6, c="#555") for x in (1.0, 8.8)]; L(ax, (.7, 2.6), (9.1, 2.6), lw=5, c="#B0B0B0"); rect(ax, 4.5, 1.85, .9, 1.0, fc="#E0A030", z=5); T(ax, 4.95, 3.35, "sliding contact", fs=10.5); V(ax, (5.6, 3.0), (6.7, 3.0), RED, 2); V(ax, (4.3, 3.0), (3.2, 3.0), RED, 2)
    for p, n, o in (((.55, .6), "terminal A", (-.45, -.7)), ((9.25, .6), "terminal B", (.35, -.7)), ((.55, 2.6), "terminal C", (.1, .6))): dot(ax, p, r=8, c="#B08000"); L(ax, p, ((1.35 if p[0] < 5 else 8.45) if p[1] < 1 else 1.0, p[1]), lw=2.4, z=6, c="#B08000"); T(ax, p[0] + o[0] + .15, p[1] + o[1], n, fs=10.5)
    T(ax, 4.9, -.35, "coil of resistance wire on an insulating tube", fs=10.5); T(ax, 4.9, -.95, "Using A and C, only the length of wire from A to the slider carries current", GREY, 9.5); return save(fig, path)


def comb(path):
    fig, ax = canvas(W, None, (-.3, 14.6), (-1.5, 4.6)); L(ax, (.4, 3), (.4, .4)); L(ax, (6.2, 3), (6.2, .4)); resistor(ax, (.4, 3), (3.3, 3), r"$R_1$", 1.2, .2, .5, fs=13); resistor(ax, (3.3, 3), (6.2, 3), r"$R_2$", 1.2, .2, .5, fs=13); dim(ax, (1.2, 2.45), (2.6, 2.45), r"$V_1$"); dim(ax, (4.05, 2.45), (5.45, 2.45), r"$V_2$"); cell(ax, (.4, .4), (6.2, .4), "V", -.6, big=.42, small=.2); cur(ax, (.4, 1.4), (0, 1), "I", o=(-.35, 0), l=.6); T(ax, 3.3, -1.1, "(a) Series: same I, V divides", fs=10.5)
    A, B = (8.3, 2.5), (14.0, 2.5); L(ax, A, (9.2, 3.5)); L(ax, A, (9.2, 1.7)); L(ax, B, (13.1, 3.5)); L(ax, B, (13.1, 1.7)); resistor(ax, (9.2, 3.5), (13.1, 3.5), r"$R_1$", 1.3, .2, .5, fs=13); resistor(ax, (9.2, 1.7), (13.1, 1.7), r"$R_2$", 1.3, .2, .5, fs=13); L(ax, A, (8.3, .4)); L(ax, B, (14, .4)); cell(ax, (8.3, .4), (14, .4), "V", -.6, big=.42, small=.2); dot(ax, A, B); cur(ax, (8.3, 1.1), (0, 1), "I", o=(-.35, 0), l=.6); cur(ax, (12.0, 3.5), (1, 0), r"$I_1$", o=(.1, .4), l=.6); cur(ax, (12.0, 1.7), (1, 0), r"$I_2$", o=(.1, .4), l=.6); T(ax, 11.1, -1.1, "(b) Parallel: same V, I divides", fs=10.5); return save(fig, path)


def ex5(path):
    fig, ax = canvas(5.8, None, (-.6, 8.2), (-.8, 4.5)); A, B = (1.0, 2.8), (4.2, 2.8); L(ax, (.3, 2.8), A); L(ax, (1, 2.1), (1, 3.5)); L(ax, (4.2, 2.1), (4.2, 3.5)); resistor(ax, (1, 3.5), (4.2, 3.5), "3 Ω", 1.2, .18, .45); resistor(ax, (1, 2.1), (4.2, 2.1), "6 Ω", 1.2, .18, -.45); resistor(ax, B, (7.6, 2.8), "5 Ω", 1.2, .18, .45); L(ax, (.3, 2.8), (.3, .3)); L(ax, (7.6, 2.8), (7.6, .3)); cell(ax, (.3, .3), (7.6, .3), "14 V", -.65, big=.42, small=.2); cur(ax, (.3, 1.1), (0, 1), "I", o=(-.35, 0), l=.6); dot(ax, A, B); return save(fig, path)


def resT(path):
    fig, ax = canvas(W, None, (-1.6, 14.4), (-1.9, 4.9)); k = 5 / 1200; axes(ax, (0, 0), 5.9, 4.3, "", ""); f = pchip([0, 40, 80, 150, 293, 600, 900, 1200], [.04, .06, .25, .7, 1.7, 3.7, 5.8, 8.0]); t = np.linspace(0, 1200, 200); sy = .5; curve(ax, k * t, sy * f(t), RED, 2.8); [L(ax, (k * v, -.07), (k * v, .07), lw=1.2) for v in range(200, 1201, 200)]; [T(ax, k * v, -.32, str(v), fs=9.5) for v in range(200, 1201, 200)]; [T(ax, -.3, sy * v, str(v), fs=9.5) for v in (2, 4, 6, 8)]; [L(ax, (-.07, sy * v), (.07, sy * v), lw=1.2) for v in (2, 4, 6, 8)]; L(ax, (k * 293, 0), (k * 293, sy * 1.7), ls=":", c=GREY); dot(ax, (k * 293, sy * 1.7)); T(ax, 1.75, .45, "room\ntemp.", GREY, 9); T(ax, 2.9, -.85, "temperature (K)", fs=10.5); T(ax, -1.1, 2.0, r"resistivity  ($10^{-8}$ Ω m)", fs=10.5, rot=90); T(ax, 2.9, -1.5, "(a) Copper", fs=10.5)
    axes(ax, (8.8, 0), 5.2, 4.3, "", ""); L(ax, (8.8, .03), (10.9, .03), c=BLUE, lw=3.4); L(ax, (10.9, .03), (10.98, 1.6), c=BLUE, lw=2.8); x = np.linspace(10.98, 13.5, 40); curve(ax, x, 1.6 + .55 * (x - 10.98) + .05 * (x - 10.98)**2, BLUE, 2.8); T(ax, 10.95, -.38, r"$T_c$ = 4.2 K", BLUE, 11); T(ax, 9.75, .75, "R = 0", BLUE, 11); T(ax, 8.4, 2.0, "resistance", fs=10.5, rot=90); T(ax, 11.4, -.85, "temperature", fs=10.5); T(ax, 11.4, -1.5, "(b) Mercury: superconductor", fs=10.5); return save(fig, path)


def emf(path):
    fig, ax = canvas(W, None, (-.4, 14.4), (-1.8, 4.6)); resistor(ax, (.6, 3.4), (5.8, 3.4), "R", 1.3, .2, .5, fs=13); L(ax, (.6, 3.4), (.6, .7)); L(ax, (5.8, 3.4), (5.8, .7)); rect(ax, 1.4, .05, 3.6, 1.3, fc="#F6F1FA", ls="--", ec=PURPLE); cell(ax, (.6, .7), (3.4, .7), None, big=.4, small=.2); resistor(ax, (3.4, .7), (5.8, .7), "r", .8, .16, .38, fs=12); V(ax, (2.6, -.3), (1.5, -.3), PURPLE, 2.2); T(ax, 2.95, -.3, "ε", PURPLE, 14); cur(ax, (.6, 1.8), (0, 1), "I", o=(-.35, 0), l=.6); cur(ax, (5.8, 2.6), (0, -1), "I", o=(.35, 0), l=.6); dot(ax, (1.4, .7), (5.0, .7), c=PURPLE); T(ax, 4.15, -.3, "emf device", PURPLE, 10.5); T(ax, 3.2, -1.3, "(a) Cell of emf ε and internal resistance r", fs=10.5)
    axes(ax, (8.8, 0), 5.2, 4.0, "I", "V"); L(ax, (8.8, 3.2), (13.2, 0), c=RED, lw=2.8); T(ax, 8.45, 3.2, "ε", RED, 14); T(ax, 13.0, -.42, "ε/r", RED, 13); T(ax, 12.0, 2.2, "V = ε – Ir\nslope = –r", RED, 11.5); T(ax, 11.4, -1.3, "(b) Terminal voltage falls with current", fs=10.5); return save(fig, path)


def cells(path):
    fig, ax = canvas(W, None, (-.2, 14.4), (-1.5, 3.8)); cell(ax, (.4, 1.6), (3.2, 1.6), "1.5 V", -.75, big=.5, small=.25); cell(ax, (3.2, 1.6), (6.0, 1.6), "1.5 V", -.75, big=.5, small=.25); dim(ax, (.5, 2.75), (5.9, 2.75), "3.0 V"); T(ax, 3.2, -1.1, "(a) Series: + of one to – of the next", fs=10.5); A, B = (8.4, 1.6), (13.4, 1.6)
    for y, n in ((2.7, 1), (.5, 2)): L(ax, A, (9.4, y)); L(ax, B, (12.4, y)); cell(ax, (9.4, y), (12.4, y), rf"$\varepsilon_{n},\ r_{n}$", .72 if n == 1 else -.72, big=.4, small=.2, fs=13); cur(ax, (10.1, y), (-1, 0), rf"$I_{n}$", o=(0, .38), l=.5)
    L(ax, (7.7, 1.6), A); L(ax, B, (14.1, 1.6)); dot(ax, A, B); T(ax, 8.2, 2.1, r"$B_1$", fs=13); T(ax, 13.65, 2.1, r"$B_2$", fs=13); cur(ax, (8.25, 1.6), (-1, 0), "I", o=(0, -.4), l=.5); T(ax, 7.6, 2.05, "+", RED, 13); T(ax, 14.15, 2.05, "–", BLUE, 14); T(ax, 10.9, -1.1, "(b) Parallel: + ends together, – ends together", fs=10.5); return save(fig, path)


def ex8(path):
    fig, ax = canvas(7.0, None, (-.6, 12.4), (-1.1, 4.7)); y = 2.8
    def par(x1, x2, s):
        for d, o in ((.7, .42), (-.7, -.42)): resistor(ax, (x1, y + d), (x2, y + d), s, 1.1, .17, o); L(ax, (x1, y), (x1, y + d)); L(ax, (x2, y), (x2, y + d))
    L(ax, (.3, y), (1.2, y)); par(1.2, 4.2, "4 Ω"); resistor(ax, (4.2, y), (7.2, y), "1 Ω", 1.1, .17, .42); par(7.2, 10.4, "6 Ω"); L(ax, (10.4, y), (11.6, y), (11.6, .3)); L(ax, (.3, y), (.3, .3)); cell(ax, (.3, .3), (5.0, .3), "15 V", -.7, big=.42, small=.2); resistor(ax, (5.0, .3), (11.6, .3), "r = 1 Ω", 1.1, .17, -.5); [dot(ax, (x, y)) for x in (1.2, 4.2, 7.2, 10.4)]; [T(ax, x + d, y + .35, n) for x, n, d in ((1.2, "A", -.3), (4.2, "B", .3), (7.2, "C", -.3), (10.4, "D", .35))]; cur(ax, (.3, 1.2), (0, 1), "I", o=(-.35, 0), l=.6); cur(ax, (11.6, 2.0), (0, -1), "I", o=(.35, 0), l=.6); return save(fig, path)


def exer(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.4, 4.2)); y = 2.0
    for i in range(5): x = 1.2 + 1.1 * i; V5 = SGN[i]; a, b = (.38, .19) if V5 > 0 else (.19, .38); L(ax, (x - .08, y - a), (x - .08, y + a), lw=1.8 if V5 > 0 else 3.2); L(ax, (x + .08, y - b), (x + .08, y + b), lw=3.2 if V5 > 0 else 1.8); T(ax, x - .3, y + .6, "+" if V5 > 0 else "–", RED if V5 > 0 else BLUE, 12); T(ax, x + .3, y + .6, "–" if V5 > 0 else "+", BLUE if V5 > 0 else RED, 12); L(ax, (x + .08, y), (x + 1.02 if i < 4 else x + .9, y))
    L(ax, (.3, y), (1.12, y)); T(ax, 3.4, .9, "each cell 1.5 V", fs=10.5); T(ax, 3.4, -1.0, "(a) Q1 (viii)", fs=10.5)
    resistor(ax, (8.4, 3), (11.0, 3), "8 Ω", 1.1, .18, .45); resistor(ax, (11.0, 3), (13.8, 3), "6 Ω", 1.1, .18, .45); resistor(ax, (11.4, 2.0), (13.4, 2.0), None, 1.0, .16, c=RED); L(ax, (11.4, 2.0), (11.4, 3), c=RED, ls="--"); L(ax, (13.4, 2.0), (13.4, 3), c=RED, ls="--"); T(ax, 12.4, 1.55, "third resistor", RED, 10); L(ax, (8.4, 3), (8.4, .2)); L(ax, (13.8, 3), (13.8, .2)); cell(ax, (8.4, .2), (13.8, .2), "5 V", -.65, big=.4, small=.2); cur(ax, (8.4, 1.2), (0, 1), "I", o=(-.35, 0), l=.6); T(ax, 11.1, -1.0, "(b) Q2 (i)", fs=10.5); return save(fig, path)


SGN = (1, 1, -1, 1, 1)
ALL = dict(flow=flow, drift=drift, wire=wire, iv=iv, simple=simple, carbon=carbon, rheo=rheo, comb=comb, ex5=ex5, resT=resT, emf=emf, cells=cells, ex8=ex8, exer=exer)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
