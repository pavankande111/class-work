"""Diagrams for Notes - Physics XII, Ch 2 Mechanical Properties of Fluids."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W, WAT, HG = 7.2, "#CDE6F7", "#C3CCD6"
sn, cs = (lambda d: np.sin(np.radians(d))), (lambda d: np.cos(np.radians(d)))
def P2(p, r, a): return np.array(p, float) + r * np.array([cs(a), sn(a)])


def tank(ax, x, y, w, h, lev, fc=WAT): rect(ax, x, y, w, lev, fc=fc, ec="none", z=0); L(ax, (x, y + h), (x, y), (x + w, y), (x + w, y + h), lw=2.2); L(ax, (x, y + lev), (x + w, y + lev), c=BLUE, lw=1.2)
def cyl(ax, x, y1, y2, w=1.4, h=.36, fc="none"): ell(ax, (x, y2), w, h, fc=fc); ell(ax, (x, y1), w, h, fc=fc); L(ax, (x - w / 2, y1), (x - w / 2, y2), lw=1.4); L(ax, (x + w / 2, y1), (x + w / 2, y2), lw=1.4)


def stress(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.2, 3.6)); poly(ax, [(.6, 0), (2.9, 0), (2.9, 2.3), (.6, 2.3)], fc=LGR); poly(ax, [(.6, 0), (2.9, 0), (3.5, 2.3), (1.2, 2.3)], fc="none", ls="--", ec=RED); V(ax, (1.4, 2.7), (3.3, 2.7), RED, 2.6); T(ax, 2.3, 3.1, "F", RED); ang(ax, (.6, 0), 1.2, 75.4, 90, "θ", 1.3); V(ax, (2.6, -.25), (.9, -.25), GREY, 1.8); T(ax, 2.0, -.9, "(a) shear stress", fs=10.5)
    for x, s, n in ((6.6, -1, "(b) compressive"), (11.6, 1, "(c) tensile")):
        rect(ax, x - .8, .6, 1.6, 1.2, fc=LGR)
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)): d = np.array(d, float); c = np.array([x, 1.2]); e = c + d * np.array([.85, .65]); f = e + d * .8; V(ax, tuple(f if s < 0 else e), tuple(e if s < 0 else f), RED, 2.4); T(ax, *(f + d * .28), "F", RED, 11)
        T(ax, x, -.9, n, fs=10.5)
    return save(fig, path)


def pforce(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 3.2)); tank(ax, .4, -.6, 3.8, 3.4, 2.8); poly(ax, [(2.0, .2), (2.5, .6), (2.5, 1.9), (2.0, 1.5)], fc="white", z=3); V(ax, (.8, 1.05), (2.05, 1.05), RED, 2.4, z=5); V(ax, (3.8, 1.05), (2.45, 1.05), RED, 2.4, z=5); T(ax, 1.2, 1.4, "dF", RED); T(ax, 3.4, 1.4, "dF", RED); T(ax, 2.75, 2.1, "dA", fs=11); T(ax, 2.3, -1.2, "(a) inside the fluid: forces balance", fs=10)
    poly(ax, [(6.8, .0), (7.5, .5), (7.5, 2.4), (6.8, 1.9)], fc=LB); V(ax, (5.3, 1.2), (7.0, 1.2), RED, 2.6, z=5); T(ax, 5.8, 1.55, "F", RED); T(ax, 7.8, 2.3, "A", fs=11); T(ax, 7.0, -1.2, "(b) vertical surface", fs=10); poly(ax, [(10.4, .7), (12.8, .7), (13.6, 1.5), (11.2, 1.5)], fc=LB); V(ax, (12, 2.9), (12, 1.2), RED, 2.6, z=5); T(ax, 12.35, 2.6, "F", RED); T(ax, 13.4, .8, "A", fs=11); T(ax, 12, -1.2, "(c) horizontal surface", fs=10); return save(fig, path)


def column(path):
    fig, ax = canvas(W, None, (0, 15.0), (-1.5, 4.4))
    tank(ax, .4, 0, 4.0, 3.9, 3.3); cyl(ax, 2.4, .7, 3.3); dim(ax, (3.5, .7), (3.5, 3.3), "h"); V(ax, (2.4, 1.9), (2.4, .8), BLUE, 2.4); T(ax, 2.0, 1.7, "mg", BLUE, 11); T(ax, 1.4, .65, "A", fs=11); T(ax, 2.4, -.6, "(a) liquid column", fs=10.5); T(ax, 1.0, 3.7, "air", GREY, 10); T(ax, 1.0, 2.9, "liquid", BLUE, 10)
    tank(ax, 5.4, 0, 4.0, 3.9, 3.7); cyl(ax, 7.4, 1.1, 2.7); V(ax, (7.4, 3.6), (7.4, 2.72), RED, 2.6); T(ax, 7.8, 3.3, "$F_1$", RED, 12); V(ax, (7.4, .15), (7.4, 1.08), RED, 2.6); T(ax, 7.8, .45, "$F_2$", RED, 12); V(ax, (7.4, 2.3), (7.4, 1.5), BLUE, 2.4); T(ax, 7.85, 1.9, "mg", BLUE, 11); T(ax, 6.1, 2.7, "$x_1$, $p_1$", fs=12); T(ax, 6.1, 1.1, "$x_2$, $p_2$", fs=12); T(ax, 7.4, -.6, "(b) forces on a cylinder", fs=10.5)
    tank(ax, 10.4, 0, 4.0, 3.9, 2.6); cyl(ax, 11.6, .8, 2.6, 1.2, .3); dim(ax, (12.55, .8), (12.55, 2.6), "h"); T(ax, 11.6, .3, r"$p_0+h\rho g$", RED, 11); L(ax, (13.5, 2.6), (13.5, 3.7), c=ORANGE, lw=1.4); V(ax, (13.5, 2.7), (13.5, 3.7), ORANGE, 1.6, style="<|-|>", ms=10); T(ax, 13.85, 3.2, "d", ORANGE); T(ax, 12.4, 3.75, r"$p_0-d\rho_{air}g$", ORANGE, 11); T(ax, 11.6, 2.95, "$p_0$", RED, 12); T(ax, 12.4, -.6, "(c) below and above the surface", fs=10.5)
    T(ax, 7.4, -1.2, "", fs=9); return save(fig, path)


def paradox(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 3.8)); lv = 2.4; poly(ax, [(.4, 0), (6.7, 0), (6.7, .35), (.4, .35)], fc=WAT, ec="none")
    A, B, C, D = [(.6, .35), (.6, 3.0), (1.3, 3.0), (1.3, .35)], [(1.9, .35), (1.9, 3.0), (2.3, 3.0), (2.3, .35)], [(3.4, .35), (2.8, 3.0), (5.0, 3.0), (4.4, .35)], [(5.9, .35), (5.9, 1.0), (5.5, 1.0), (5.5, 1.9), (5.9, 1.9), (5.9, 3.0), (6.3, 3.0), (6.3, 1.9), (6.6, 1.9), (6.6, 1.0), (6.3, 1.0), (6.3, .35)]
    for q in (A, B): poly(ax, [q[0], (q[1][0], lv), (q[2][0], lv), q[3]], fc=WAT, ec="none")
    k = (lv - .35) / 2.65; poly(ax, [(3.4, .35), (3.4 - .6 * k, lv), (4.4 + .6 * k, lv), (4.4, .35)], fc=WAT, ec="none"); poly(ax, D[:5] + [(5.9, lv), (6.3, lv)] + D[7:], fc=WAT, ec="none")
    L(ax, (.4, .35), (.6, .35), (.6, 3.0)); [L(ax, *q) for q in ([(1.3, 3.0), (1.3, .35), (1.9, .35), (1.9, 3.0)], [(2.3, 3.0), (2.3, .35), (3.4, .35), (2.8, 3.0)], [(5.0, 3.0), (4.4, .35), (5.9, .35), (5.9, 1.0), (5.5, 1.0), (5.5, 1.9), (5.9, 1.9), (5.9, 3.0)], [(6.3, 3.0), (6.3, 1.9), (6.6, 1.9), (6.6, 1.0), (6.3, 1.0), (6.3, .35), (6.7, .35), (6.7, 0), (.4, 0), (.4, .35)])]; L(ax, (.2, lv), (6.9, lv), c=RED, ls="--", lw=1.1, z=6)
    for x, n in ((.95, "A"), (2.1, "B"), (3.9, "C"), (6.1, "D")): T(ax, x, 3.3, n)
    T(ax, 3.5, -.8, "(a) same level in all vessels", fs=10.5)
    q = [(9.9, 0), (8.6, 2.6), (12.4, 2.6), (11.1, 0)]; poly(ax, q, fc=WAT, ec="none"); L(ax, (8.4, 3.0), (9.9, 0), (11.1, 0), (12.6, 3.0), lw=2.2); L(ax, (9.9, 0), (9.9, 2.6), ls="--"); L(ax, (11.1, 0), (11.1, 2.6), ls="--"); T(ax, 10.5, 1.4, "B"); T(ax, 9.4, 2.0, "A"); T(ax, 11.6, 2.0, "C")
    for t in (.2, .5, .8):
        for s in (1, -1): p = np.array([10.5 + s * (.6 + 1.3 * t), 2.6 * t]); n = np.array([s * 2.6, -1.3]) / 2.907; V(ax, tuple(p + .8 * n), tuple(p), RED, 1.8, ms=10)
    V(ax, (10.2, -.45), (10.2, 0), RED, 1.8, ms=10); V(ax, (10.8, -.45), (10.8, 0), RED, 1.8, ms=10); T(ax, 10.5, -1.0, "(b) slanting walls push the liquid up", fs=10.5); return save(fig, path)


def pascal(path):
    fig, ax = canvas(5.6, None, (-4.6, 4.8), (-3.6, 3.4)); circ(ax, (0, 0), 1.55, fc=WAT, z=1)
    for a, w, n, f, ar in ((90, .5, "A", "F", "a"), (0, .8, "B", "2F", "2a"), (270, 1.1, "C", "3F", "3a"), (180, .3, "D", "F/2", "a/2")):
        u, v = np.array([cs(a), sn(a)]), np.array([-sn(a), cs(a)]); r0 = np.sqrt(2.4025 - w * w); poly(ax, [(r0 - .15) * u + w * v, 2.0 * u + w * v, 2.0 * u - w * v, (r0 - .15) * u - w * v], fc=WAT, ec="none", z=2); L(ax, tuple(r0 * u + w * v), tuple(2.4 * u + w * v), z=3); L(ax, tuple(r0 * u - w * v), tuple(2.4 * u - w * v), z=3); poly(ax, [1.8 * u + w * v, 2.1 * u + w * v, 2.1 * u - w * v, 1.8 * u - w * v], fc=GREY, z=4); V(ax, tuple(3.1 * u), tuple(2.12 * u), RED, 2.6, z=6); q = 3.1 * u + .5 * v if abs(u[1]) > .5 else 3.1 * u + (.35 * u[0] + .25 * u[0], .35); T(ax, q[0] - (0 if a != 0 else .5), q[1], f, RED); q = 1.95 * u + (w + .4) * v * (1 if a != 90 else 1); T(ax, *q, n, fs=12); T(ax, *(1.05 * u), ar, BLUE, 11)
    T(ax, 0, 0, "p = F/a", fs=11); return save(fig, path)


def lift(path):
    fig, ax = canvas(6.4, None, (-.6, 9.6), (-1.6, 4.6)); q = [(.4, 2.2), (.4, 0), (7.6, 0), (7.6, 2.2), (4.2, 2.2), (4.2, .6), (1.4, .6), (1.4, 2.2)]; poly(ax, q, fc="#F6E3B0", ec="none"); L(ax, (.4, 3.0), (.4, 0), (7.6, 0), (7.6, 3.0), lw=2.2); L(ax, (1.4, 3.0), (1.4, .6), (4.2, .6), (4.2, 3.0), lw=2.2); rect(ax, .4, 2.2, 1.0, .3, fc=GREY); rect(ax, 4.2, 2.2, 3.4, .3, fc=GREY); V(ax, (.9, 4.1), (.9, 2.5), RED, 2.6); T(ax, .9, 4.35, "$F_1$ (small)", RED, 12); rect(ax, 5.0, 2.5, 1.8, .9, fc=LB); T(ax, 5.9, 2.95, "load", fs=11); V(ax, (5.9, 1.1), (5.9, 2.18), RED, 3.4); T(ax, 7.0, 1.6, "$F_2$ (large)", RED, 12); T(ax, -.1, 2.35, "$S_1$", fs=12); T(ax, 8.0, 2.35, "$S_2$", fs=12); T(ax, .9, 1.9, "$A_1$", BLUE, 12); T(ax, 4.75, 1.9, "$A_2$", BLUE, 12); T(ax, 2.8, .3, "liquid: same pressure p everywhere", fs=9.5); T(ax, 4.0, -.8, "$p=F_1/A_1=F_2/A_2$", fs=13); return save(fig, path)


def brake(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 4.4)); OIL = "#E8CE8A"; L(ax, (1.0, 4.0), (1.0, 2.6), (2.2, 1.4), lw=4); circ(ax, (1.0, 4.0), .12, fc=GREY); T(ax, 1.0, .85, "brake pedal", fs=10); V(ax, (3.4, 1.4), (2.35, 1.4), RED, 2.6) if 0 else V(ax, (.7, 1.6), (1.6, 1.6), RED, 2.6); T(ax, .5, 2.0, "$F_1$", RED, 13); L(ax, (2.2, 2.0), (3.2, 2.0), lw=4, c=GREY); L(ax, (1.55, 2.05), (2.2, 2.0), lw=3, c=GREY); rect(ax, 3.0, 1.5, 2.8, 1.0, fc=OIL); rect(ax, 3.2, 1.5, .35, 1.0, fc=GREY); T(ax, 4.6, 2.85, "master cylinder", fs=10); T(ax, 4.6, 2.0, "$A_1$, p", BLUE, 12); L(ax, (5.8, 2.0), (7.6, 2.0), lw=8, c=OIL); L(ax, (7.6, 3.4), (7.6, .6), lw=8, c=OIL); L(ax, (7.6, 3.4), (9.0, 3.4), lw=8, c=OIL); L(ax, (7.6, .6), (9.0, .6), lw=8, c=OIL); T(ax, 6.7, 1.35, "brake fluid", fs=10)
    for y in (3.4, .6): rect(ax, 9.0, y - .8, 1.6, 1.6, fc=OIL); rect(ax, 10.3, y - .8, .4, 1.6, fc=GREY); rect(ax, 10.7, y - .5, .5, 1.0, fc=RED); V(ax, (9.3, y), (10.25, y), RED, 3, z=6); T(ax, 9.7, y + .42, "$A_2$", BLUE, 12)
    rect(ax, 11.25, -.6, .4, 5.0, fc="#999"); T(ax, 12.0, 2.0, "rotating\ndisc of\nthe wheel", fs=10, ha="left"); T(ax, 9.8, -.65, "slave cylinder", fs=10); T(ax, 12.0, .6, "friction pad", RED, 10, ha="left"); L(ax, (11.95, .6), (11.0, .6), c=RED, lw=1, z=7); T(ax, 7.0, -1.25, "$F_2=F_1(A_2/A_1)$", RED, 13); return save(fig, path)


def meters(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 5.2)); rect(ax, .8, 0, 4.4, 1.0, fc=HG, ec="none", z=0); L(ax, (.8, 1.6), (.8, 0), (5.2, 0), (5.2, 1.6), lw=2.2); L(ax, (.8, 1.0), (2.65, 1.0), lw=1.2); L(ax, (3.35, 1.0), (5.2, 1.0), lw=1.2); rect(ax, 2.7, .45, .6, 3.05, fc=HG, ec="none", z=1); L(ax, (2.65, .4), (2.65, 4.5), lw=2); L(ax, (3.35, .4), (3.35, 4.5), lw=2); t = np.radians(np.linspace(0, 180, 30)); ax.plot(3 + .35 * np.cos(t), 4.5 + .35 * np.sin(t), color=INK, lw=2); L(ax, (2.7, 3.5), (3.3, 3.5)); dot(ax, (3, 3.42), (3, 1.0), (1.5, 1.0), z=6); T(ax, 3.12, 3.1, "A"); T(ax, 3.0, .7, "B"); T(ax, 1.5, .65, "C"); dim(ax, (3.8, 1.0), (3.8, 3.5), "h"); T(ax, 4.55, 4.5, "Torricelli’s\nvacuum", fs=10); V(ax, (1.5, 2.3), (1.5, 1.2), RED, 2.2); T(ax, 1.5, 2.55, "$p_0$", RED, 13); T(ax, 3, -.6, "(a) mercury barometer:  $p_0=h\\rho g$", fs=10.5)
    r1, r2 = .3, .3; xl, xr, yb = 8.4, 10.4, .9
    def U(w, c, z):
        t = np.radians(np.linspace(180, 360, 60)); ax.plot(np.r_[xl, 9.4 + 1.0 * np.cos(t), xr], np.r_[4.4, yb + 1.0 * np.sin(t), 3.9], color=c, lw=w, zorder=z, solid_capstyle="butt")
    U(19, INK, 1); U(15, "white", 2); t = np.radians(np.linspace(180, 360, 60)); ax.plot(np.r_[xl, 9.4 + np.cos(t), xr], np.r_[3.6, yb + np.sin(t), 1.9], color="#9CC8E8", lw=15, zorder=3, solid_capstyle="butt"); ax.plot([xr, xr, 11.4], [3.7, 3.9, 3.9], color=INK, lw=19, zorder=1, solid_joinstyle="round"); circ(ax, (12.2, 3.9), 1.05, fc=LY, z=1); ax.plot([xr, xr, 11.5], [3.6, 3.9, 3.9], color="white", lw=15, zorder=2, solid_joinstyle="round"); T(ax, 12.2, 3.9, "D\ngas, p", fs=11); dot(ax, (xl, 3.6), (xl, 1.9), (xr, 1.9), z=6); T(ax, 7.95, 3.6, "A"); T(ax, 7.95, 1.9, "B"); T(ax, 10.9, 1.9, "C"); L(ax, (xl, 1.9), (xr, 1.9), ls=":", c=RED, z=5); dim(ax, (7.5, 1.9), (7.5, 3.6), "h"); V(ax, (xl, 5.1), (xl, 4.5), RED, 2.2); T(ax, 8.85, 4.95, "$p_0$", RED, 13); T(ax, 10.4, -.6, "(b) open tube manometer:  $p-p_0=h\\rho g$", fs=10.5); T(ax, 7, -1.3, "", fs=9); return save(fig, path)


def influence(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 4.6)); circ(ax, (1.9, 1.8), 1.2, fc=LB, ls="--"); [V(ax, (1.9, 1.8), tuple(P2((1.9, 1.8), 1.1, a)), BLUE, 1.6, ms=10) for a in range(0, 360, 45)]; dot(ax, (1.9, 1.8), c=RED, r=9, z=8); T(ax, 1.9, -.8, "(a) sphere of influence", fs=10.5); tank(ax, 4.6, -.2, 9.4, 4.2, 3.4); L(ax, (4.6, 2.2), (14.0, 2.2), ls="--", c=BLUE); rect(ax, 4.6, 2.2, 9.4, 1.0, fc="#A9D3EF", ec="none", z=0); T(ax, 4.25, 3.2, "X"); T(ax, 14.35, 3.2, "Y"); T(ax, 4.2, 2.2, "X′"); T(ax, 14.4, 2.2, "Y′")
    for c, n, dn in (((6.2, .9), "A", 0), ((9.0, 2.75), "B", 1.2), ((11.8, 3.2), "C", 1.7)):
        circ(ax, c, .95, ls="--", lw=1.3, z=4); dot(ax, c, c=RED, r=9, z=8); T(ax, c[0] - .3, c[1] + .25, n)
        if dn: V(ax, c, (c[0], c[1] - dn), RED, 2.8, z=7)
        else: [V(ax, c, tuple(P2(c, .75, a)), BLUE, 1.4, ms=9) for a in (0, 60, 180, 240, 300)]
    T(ax, 7.3, .35, "net force zero", BLUE, 9.5, ha="left"); T(ax, 10.6, 1.1, "net force into the liquid", RED, 10); T(ax, 6.2, 2.7, "surface film", fs=10); T(ax, 6.6, 3.5, "free surface XY", fs=10); T(ax, 9.3, -.8, "(b) molecules inside and in the surface film", fs=10.5); return save(fig, path)


def tension(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 3.6)); circ(ax, (2.6, 1.3), 1.9, fc=WAT); L(ax, (2.6, .0), (2.6, 2.6), c=RED, lw=2.4); T(ax, 2.9, 2.75, "P"); T(ax, 2.9, -.1, "Q")
    for y in (.4, 1.0, 1.6, 2.2): V(ax, (2.6, y), (1.6, y), BLUE, 2, ms=11); V(ax, (2.6, y), (3.6, y), BLUE, 2, ms=11)
    T(ax, 1.25, 1.3, "F", BLUE); T(ax, 3.95, 1.3, "F", BLUE); T(ax, 2.6, -1.2, "(a) T = F/L on each side of line PQ", fs=10.5); poly(ax, [(6.4, 0), (7.6, 2.4), (10.8, 2.4), (9.6, 0)], fc=WAT, ec="none"); poly(ax, [(9.6, 0), (10.8, 2.4), (12.0, 2.4), (10.8, 0)], fc="#E7F3FB", ec="none"); L(ax, (13.4, 2.4), (7.6, 2.4), (6.4, 0), (12.4, 0), lw=2.6); L(ax, (9.6, 0), (10.8, 2.4), c=RED, lw=3); L(ax, (10.8, 0), (12.0, 2.4), c=RED, lw=2, ls="--"); V(ax, (10.2, 1.2), (8.9, 1.2), BLUE, 2.6); T(ax, 8.6, 1.5, "F = 2TL", BLUE, 11); V(ax, (10.2, 1.2), (11.3, 1.2), GREEN, 2.6); T(ax, 11.85, 1.55, "F′", GREEN); [T(ax, x, y, s) for x, y, s in ((7.5, 2.75, "P"), (10.8, 2.75, "Q"), (12.0, 2.75, "Q′"), (6.2, -.35, "S"), (9.6, -.35, "R"), (10.8, -.35, "R′"))]; dim(ax, (9.75, -.75), (10.95, -.75), "dx", fs=10); T(ax, 9.9, .55, "", fs=9); T(ax, 9.6, -1.35, "(b) soap film on a frame: dW = T dA", fs=10.5); return save(fig, path)


def ring(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.0, 3.6))
    for x, k in ((2.6, 0), (7.2, 1), (11.8, 2)):
        c = (x, 1.6); circ(ax, c, 1.55, fc="white" if k == 2 else WAT, lw=3); y = np.linspace(-1.55, 1.55, 60)
        if k == 2: b = .75; xx = -b * np.cos(y / 1.55 * np.pi / 2); t = np.linspace(-np.pi / 2, np.pi / 2, 60); ax.fill(np.r_[x + 0 * y - np.sqrt(np.maximum(1.55**2 - y**2, 0)), (x + xx)[::-1]], np.r_[1.6 + y, (1.6 + y)[::-1]], color=WAT, zorder=2)
        else: xx = .18 * np.sin(y * 3)
        circ(ax, c, 1.55, lw=3, z=4); ax.plot(x + (xx if k else .18 * np.sin(y * 3)), 1.6 + y, color=RED, lw=2, zorder=5)
        T(ax, x, -.6, ("(a) film on both sides", "(b) one side is broken", "(c) thread becomes an arc")[k], fs=10.5)
    T(ax, 8.0, 1.6, "break\nhere", GREY, 10); V(ax, (11.05, 1.6), (10.45, 1.6), BLUE, 2.2, z=7); return save(fig, path)


def arcmen(ax, x, y, r, th, z=3, fc=WAT, up=1, base=None, c=INK):
    """meniscus in a tube of half width r at contact height y; contact angle th (deg)"""
    R = r / cs(th); a = np.radians(np.linspace(-90 - (90 - th), -90 + (90 - th), 50)) if th < 90 else np.radians(np.linspace(90 + (th - 90) + 0, 90 - (th - 90), 50)); yc = y + abs(R) * sn(th) if th < 90 else y - abs(R) * sn(th); X, Y = x + abs(R) * np.cos(a), yc + abs(R) * np.sin(a)
    if th > 90: h = np.degrees(np.arcsin(r / abs(R))); a = np.radians(np.linspace(90 + h, 90 - h, 50)); X, Y = x + abs(R) * np.cos(a), y - abs(R) * cs(h) + abs(R) * np.sin(a)
    if base is not None: ax.fill(np.r_[x - r, X, x + r], np.r_[base, Y, base], color=fc, zorder=z - 1)
    ax.plot(X, Y, color=c, lw=1.8, zorder=z); return X, Y


def meniscus(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.2, 4.8))
    for x, th, fc, h, s in ((3.4, 35, WAT, 3.2, "(a) water: concave, θ acute"), (10.6, 140, HG, .7, "(b) mercury: convex, θ obtuse")):
        tank(ax, x - 2.6, 0, 5.2, 2.4, 1.6, fc=fc); rect(ax, x - .7, .5, 1.4, 1.2 if th < 90 else 1.4, fc="white" if th > 90 else fc, ec="none", z=1); X, Y = arcmen(ax, x, h if th < 90 else 1.0, .7, th, fc=fc, base=.45, z=4); L(ax, (x - .7, .45), (x - .7, 4.4), lw=2.4, z=5); L(ax, (x + .7, .45), (x + .7, 4.4), lw=2.4, z=5); p = np.array([x + .7, h if th < 90 else 1.0])
        if th < 90: d = np.array([-sn(th), -cs(th)]); L(ax, tuple(p + .5 * -d), tuple(p + 1.5 * d), c=RED, lw=1.8, z=7); L(ax, tuple(p), (p[0], p[1] - 1.4), c=RED, lw=1.8, z=7); ang(ax, tuple(p), .8, 270 - th, 270, "θ", 1.35, col=RED)
        else: d = np.array([-sn(th), -cs(th)]); L(ax, tuple(p), tuple(p + 1.5 * d), c=RED, lw=1.8, z=7); L(ax, tuple(p), (p[0], p[1] - .8), c=RED, lw=1.8, z=7); ang(ax, tuple(p), .4, 270 - th, 270, "θ", 1.6, col=RED)
        T(ax, x, -.75, s, fs=10.5)
    return save(fig, path)


def contact(path):
    fig, ax = canvas(W, None, (0, 14.8), (-3.4, 6.6))
    for (x, y), P, l, s, nm in (((2.6, 4.4), 2.6, .5, "(a) acute: AR into the solid", "AP > AC/√2"), ((10.0, 4.4), .3, .9, "(b) obtuse: AR into the liquid", "AP < AC/√2"), ((2.6, -.6), 1.6, 0, "(c) zero: only adhesion", "AC ≈ 0"), ((10.0, -.6), .7071, 9, "(d) 90°: AR along the wall", "AP = AC/√2")):
        A = np.array([x, y]); rect(ax, x - 2.2, y - 2.0, 2.2, 3.0, fc="#D5D5D5", ec="none", z=0); C = np.array([.7071, -.7071]) * (0 if l == 0 else 1); R = np.array([-P, 0]) + C; th = np.degrees(np.arctan2(R[1], R[0])) + 90; X = np.linspace(0, 4.0, 200); m = np.tan(np.radians(th)) if l not in (0, 9) else 0; Y = m * l * (1 - np.exp(-X / l)) if l not in (0, 9) else 0 * X
        if l == 0: Y = -.75 * (1 - np.exp(-X / .08))
        ax.fill_between(x + X, y - 2.0, y + Y, color=WAT if P > .5 or l == 0 else HG, zorder=0); ax.plot(x + X, y + Y, color=INK, lw=1.8, zorder=3); L(ax, (x, y - 2.0), (x, y + 1.0), lw=2.2); circ(ax, tuple(A), .75, ls="--", lw=1.1, z=4); k = .75 if P > 2 else 1.3; V(ax, tuple(A), (x - P * k, y), GREEN, 2.4, z=6); T(ax, x - P * k - .1, y + .32, "P", GREEN)
        if l: V(ax, tuple(A), tuple(A + 1.3 * C), BLUE, 2.4, z=6); T(ax, *(A + 1.3 * C + (.25, -.2)), "C", BLUE)
        kk = k if l else 1.3
        if l: V(ax, tuple(A), tuple(A + kk * R), RED, 2.8, z=7); T(ax, *(A + kk * R + (-.3 if l == 9 else -.05, -.32 if l != 9 else -.1)), "R", RED)
        else: T(ax, x - 1.2, y - .35, "R = P", RED)
        t = np.array([cs(th), sn(th)]); V(ax, tuple(A), tuple(A + 1.75 * t), ORANGE, 2.2, z=6); q = A + 1.95 * t + ((.1, .35) if l == 9 else (.25, .1) if l else (.3, .2)); T(ax, *q, "T", ORANGE)
        tt = (th - 270) % 360
        if l: (ang(ax, tuple(A), .55, 270, 270 + tt), T(ax, x + .95, y - (.1 if l == .9 else .42), "θ")) if tt > 40 else (ang(ax, tuple(A), 1.0, 270, 270 + tt), T(ax, x + .25, y - 1.3, "θ"))
        T(ax, x - .25, y + .3, "A") if l != 9 else T(ax, x - .25, y + .35, "A"); T(ax, x - 1.7, y - 1.75, "solid", GREY, 10); T(ax, x + 3.3, y - 1.75, "liquid", BLUE, 10); T(ax, x + 3.3, y + .85 if l != .9 else y + .95, "air", GREY, 10); T(ax, x + .9, y - 2.35, s + ";  " + nm, fs=10)
    return save(fig, path)


def drops(path):
    fig, ax = canvas(W, None, (0, 14.4), (-2.0, 3.4))
    for x, th, fc, s in ((3.5, 50, WAT, "(a) θ acute: $T_2>T_1$, liquid wets"), (10.9, 130, HG, "(b) θ obtuse: $T_2<T_1$, does not wet")):
        rect(ax, x - 3.0, -1.0, 6.0, 1.0, fc="#D5D5D5"); R = 1.35 / sn(th); a = np.radians(np.linspace(90 - th, 90 + th, 80)); X, Y = x + R * np.cos(a), -R * cs(th) + R * np.sin(a); ax.fill(X, Y, fc=fc, ec=INK, lw=1.8, zorder=3); p = (x - 1.35, 0); dot(ax, p, c=RED, z=8); V(ax, p, (p[0] - 1.3, 0), GREEN, 2.6, z=7); T(ax, p[0] - 1.3, .35, "$T_2$", GREEN, 13); V(ax, p, (p[0] + 1.2, 0), BLUE, 2.6, z=7); T(ax, p[0] + 1.3, -.4, "$T_1$", BLUE, 13); q = P2(p, 1.7, th); V(ax, p, tuple(q), ORANGE, 2.6, z=7); T(ax, q[0] - .1, q[1] + .3, "$T_3$", ORANGE, 13); ang(ax, p, .5, 0, th, "θ", 1.6); T(ax, x + 1.9, -.7, "solid", GREY, 10); T(ax, x + 2.2, 2.2, "air", GREY, 10); T(ax, x, -1.6, s, fs=10.5)
    return save(fig, path)


def surfaces(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.9, 3.6))
    for x, k, s, r in ((2.4, 0, "(a) plane", "$p_B=p_A$"), (7.2, 1, "(b) convex (mercury)", "$p_B>p_A$"), (12.0, -1, "(c) concave (water)", "$p_B<p_A$")):
        X = np.linspace(-1.7, 1.7, 80); Y = 1.4 + k * (.8 - .28 * X * X); ax.fill_between(x + X, 0, Y, color=HG if k > 0 else WAT, zorder=0); ax.plot(x + X, Y, color=INK, lw=2); L(ax, (x - 1.7, 3.0), (x - 1.7, 0), (x + 1.7, 0), (x + 1.7, 3.0), lw=2.2); y = 1.4 + .8 * k; dot(ax, (x, y + .16), (x, y - .16), c=RED, r=7, z=8); T(ax, x - .35, y + .32, "A"); T(ax, x - .35, y - .4, "B"); V(ax, (x + .02, y + 1.15), (x + .02, y + .25), GREEN, 2.4, z=6); T(ax, x + .45, y + .95, "$f_A$", GREEN, 13)
        if k > 0: V(ax, (x, y - .2), (x, y - 1.1), RED, 2.4, z=6); T(ax, x + .45, y - .85, "$f_T$", RED, 13)
        elif k < 0: V(ax, (x + .75, y - .2), (x + .75, y + .7), RED, 2.4, z=6); T(ax, x + 1.15, y - .1, "$f_T$", RED, 13)
        else: V(ax, (x, y), (x - 1.2, y), RED, 2.2, z=6); V(ax, (x, y), (x + 1.2, y), RED, 2.2, z=6); T(ax, x + 1.0, y - .4, "$f_T$", RED, 13)
        T(ax, x, -.6, s, fs=10.5); T(ax, x, -1.35, r, RED, 13)
    return save(fig, path)


def drop(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.5, 4.0)); c = (3.4, 1.7); circ(ax, c, 2.0, ls="--", ec=GREY); circ(ax, c, 1.5, fc=WAT); [V(ax, tuple(P2(c, .75, a)), tuple(P2(c, 1.4, a)), RED, 1.8, ms=10) for a in range(20, 380, 60)]; T(ax, 3.4, 1.7, "$p_i$", RED, 15); T(ax, 5.7, 3.2, "$p_0$", fs=15); V(ax, tuple(P2(c, 1.5, -10)), tuple(P2(c, 2.0, -10)), GREEN, 2, ms=10); T(ax, 5.75, 1.3, "Δr", GREEN); V(ax, c, tuple(P2(c, 1.5, 230)), INK, 1.5, ms=10); T(ax, 2.55, .95, "r"); T(ax, 3.4, -1.1, "(a) drop: one surface,  $p_i-p_0=2T/r$", fs=10.5)
    c = (10.8, 1.7); circ(ax, c, 1.8, fc=WAT); circ(ax, c, 1.55, fc="white", z=3); T(ax, 10.8, 1.7, "$p_i$\nair", RED, 13); T(ax, 13.2, 3.2, "$p_0$", fs=15); T(ax, 13.4, 1.2, "outer\nsurface", fs=9.5); T(ax, 8.1, 1.2, "inner\nsurface", fs=9.5); L(ax, (8.6, 1.3), (9.28, 1.6), c=GREY, lw=1, z=6); L(ax, (13.0, 1.3), (12.6, 1.6), c=GREY, lw=1, z=6); T(ax, 10.8, -1.1, "(b) bubble: two surfaces,  $p_i-p_0=4T/r$", fs=10.5); return save(fig, path)


def capil(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.6, 4.2))
    for i, (th, fc, h, s) in enumerate(((140, HG, 1.9, "(a) mercury, before"), (140, HG, .95, "(b) mercury, level falls"), (30, WAT, 1.9, "(c) water, before"), (30, WAT, 3.2, "(d) water, level rises"))):
        x = 1.8 + 3.75 * i; tank(ax, x - 1.6, 0, 3.2, 2.7, 1.9, fc=fc); rect(ax, x - .4, .4, .8, 1.52, fc="white", ec="none", z=1); arcmen(ax, x, h, .4, th, fc=fc, base=.35, z=3); L(ax, (x - .4, .35), (x - .4, 3.9), z=4); L(ax, (x + .4, .35), (x + .4, 3.9), z=4); b = h + (.12 if th > 90 else -.2); dot(ax, (x, b + .2), (x, b - .2), (x - 1.0, 2.1), (x - 1.0, 1.7), r=6, z=8); T(ax, x + .19, b + .42, "A", fs=10.5); T(ax, x + .2, b - .32, "B", fs=10.5); T(ax, x - 1.25, 2.25, "C", fs=10.5); T(ax, x - 1.25, 1.5, "D", fs=10.5); T(ax, x, -.5, s, fs=10)
        if i in (1, 3): dim(ax, (x + .8, 1.9), (x + .8, h), "h", off=(.0, 0), fs=10)
        T(ax, x, -1.15, ("$p_B>p_D$", "$p_B=p_D$", "$p_B<p_D$", "$p_B=p_D$")[i], RED, 12)
    return save(fig, path)


def capforce(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.5, 5.0)); th = 30; x, r = 3.0, 1.3; R = r / cs(th); y = 2.6; arcmen(ax, x, y, r, th, base=0, z=3); L(ax, (x - r, 0), (x - r, 4.8), lw=2.4); L(ax, (x + r, 0), (x + r, 4.8), lw=2.4); c = np.array([x, y + R * sn(th)]); p = np.array([x + r, y]); dot(ax, tuple(c), z=7); L(ax, tuple(c), tuple(p), c=GREEN, lw=2, z=6); L(ax, tuple(c), (x + r, c[1]), c=INK, ls="--", lw=1.4); T(ax, x + .65, c[1] + .25, "r"); T(ax, x + .45, c[1] - .6, "R", GREEN); ang(ax, tuple(c), .55, -30, 0); T(ax, x + .8, c[1] - .2, "θ", fs=10.5); d = np.array([-sn(th), -cs(th)]); L(ax, tuple(p), tuple(p + 1.5 * d), c=RED, lw=1.8, z=7); ang(ax, tuple(p), .9, 240, 270, "θ", 1.3, col=RED); T(ax, 3.0, -.8, "(a) R = r/cos θ", fs=10.5)
    x = 10.4; r = 1.5; y = 2.4; arcmen(ax, x, y, r, th, base=0, z=3); L(ax, (x - r, 0), (x - r, 3.2), lw=2.4); L(ax, (x + r, 0), (x + r, 3.2), lw=2.4)
    for s in (1, -1): p = np.array([x + s * r, y]); u = np.array([s * sn(th), cs(th)]); q = p + 2.2 * u; V(ax, tuple(p), tuple(q), RED, 2.8, z=7); V(ax, tuple(p), (p[0], q[1]), GREEN, 2.2, z=6); T(ax, q[0] + s * .3, q[1] + .1, "$f_T$", RED, 13); T(ax, p[0] - s * .85, q[1] - .1, "$f_T$ cos θ", GREEN, 11); ang(ax, tuple(p), 1.1, 60 if s > 0 else 90, 90 if s > 0 else 120, "θ", 1.3)
    V(ax, (x, 1.5), (x, .2), BLUE, 3, z=7); T(ax, x + .5, .6, "mg", BLUE); T(ax, 13.1, 1.0, "liquid column\nof height h", fs=10); T(ax, x, -.8, "(b) weight = upward pull of surface tension", fs=10.5); return save(fig, path)


def flows(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.4, 3.6)); xx = np.linspace(0, 1, 60)
    for k in np.linspace(-1, 1, 7): X, Y = .9 + 4.0 * xx, .9 + 1.3 * xx + .3 * np.sin(3 * xx) + k * (1.0 - .5 * xx); ax.plot(X, Y, color=INK if abs(k) == 1 else BLUE, lw=2 if abs(k) == 1 else 1.3); V(ax, (X[28], Y[28]), (X[31], Y[31]), BLUE, 1.3, ms=11) if abs(k) < 1 else None
    ell(ax, (.9, .9), .5, 2.0, fc=LB, z=4); ell(ax, (4.9, 2.24), .3, 1.0, fc=LB, z=4); T(ax, .35, 2.1, "area A", fs=9.5); T(ax, 2.3, 3.1, "flow line", BLUE, 10); T(ax, 2.7, -.95, "(a) flow tube: a bundle of flow lines", fs=10.5)
    rect(ax, 5.9, 0, 3.6, 2.6, fc=WAT); [V(ax, (6.1, .3 + .5 * i), (7.0 + .55 * i, .3 + .5 * i), BLUE, 2, ms=11) for i in range(5)]; T(ax, 7.7, -.95, "(b) streamline flow", fs=10.5); X = np.linspace(10.1, 14.1, 100); ax.fill_between(X, 0, 2.5 + .15 * np.sin(4 * X), color=WAT); ax.plot(X, 2.5 + .15 * np.sin(4 * X), color=INK, lw=1.8); L(ax, (10.1, 2.5), (10.1, 0), (14.1, 0), (14.1, 2.5))
    rng = np.random.default_rng(4)
    for (cx, cy), r, a0, d in (((10.8, 1.8), .35, 20, 1), ((11.9, 1.9), .3, 200, -1), ((13.1, 1.7), .4, 90, 1), ((11.0, .7), .32, 150, -1), ((12.2, .85), .4, 300, 1), ((13.4, .6), .3, 40, -1)): t = np.radians(np.linspace(a0, a0 + d * 280, 40)); rr = np.linspace(r, r * .55, 40); xq, yq = cx + rr * np.cos(t), cy + rr * np.sin(t); ax.plot(xq, yq, color=BLUE, lw=1.6); V(ax, (xq[-3], yq[-3]), (xq[-1], yq[-1]), BLUE, 1.6, ms=11)
    V(ax, (10.2, 1.25), (11.4, 1.3), BLUE, 1.6, rad=.3, ms=11); V(ax, (12.5, 1.35), (13.9, 1.15), BLUE, 1.6, rad=-.3, ms=11); T(ax, 12.1, -.95, "(c) turbulent flow", fs=10.5); return save(fig, path)


def visc(path):
    fig, ax = canvas(W, None, (0, 15.0), (-1.4, 4.0))
    for x, k, s in ((.4, 1, "(a) viscous flow in a pipe"), (5.4, 0, "(b) non-viscous flow")):
        rect(ax, x, .2, 4.2, 2.8, fc="#FBE0E4"); L(ax, (x, .2), (x + 4.2, .2), lw=3); L(ax, (x, 3.0), (x + 4.2, 3.0), lw=3); ys = np.linspace(.45, 2.75, 7); [V(ax, (x + .2, y), (x + .2 + (3.4 * (1 - ((y - 1.6) / 1.4)**2) if k else 2.9) + .05, y), BLUE, 2.1, ms=11) for y in ys]; T(ax, x + 2.1, -.45, s, fs=10.5)
    x = 10.6; rect(ax, x, .0, 4.0, .2, fc="#666"); T(ax, x + 2.0, -.45, "(c) velocity gradient", fs=10.5); T(ax, x + 2.7, .5, "stationary layer", GREY, 9.5); [V(ax, (x + .9, .2 + .5 * i), (x + .9 + .42 * i, .2 + .5 * i), BLUE, 2.1, ms=11) for i in range(1, 7)]; T(ax, x + 3.75, 3.2, "v + dv", fs=10); T(ax, x + 3.25, 2.7, "v", fs=11); dim(ax, (x + .55, .2), (x + .55, 2.7), "x", fs=10); T(ax, x - .1, 2.95, "dx", RED, 10); L(ax, (x + .2, 2.7), (x + .95, 2.7), c=RED, lw=1); L(ax, (x + .2, 3.2), (x + .95, 3.2), c=RED, lw=1); L(ax, (x + .9, .2), (x + .9, 3.3), c=GREY, lw=1); return save(fig, path)


def plates(path):
    fig, ax = canvas(5.8, None, (0, 10), (-.6, 4.2)); pl = lambda y, c, w=5.0, x=1.6: poly(ax, [(x, y), (x + w, y), (x + w + 1.0, y + .7), (x + 1.0, y + .7)], fc=c); pl(0, "#AAAAAA"); pl(3.1, "#AAAAAA"); T(ax, 4.6, .33, "plate X (at rest)", fs=10); T(ax, 4.4, 3.45, "plate Y", fs=10); V(ax, (7.3, 3.45), (9.3, 3.45), RED, 2.6); T(ax, 8.8, 3.8, "$v_0$", RED, 13)
    for i, (n, v) in enumerate((("a", "v – dv"), ("b", "v"), ("c", "v + dv"))): y = 1.15 + .6 * i; pl(y, WAT, 3.2, 2.3); T(ax, 2.0, y + .2, n, fs=11); V(ax, (6.3, y + .3), (7.2 + .35 * i, y + .3), BLUE, 2, ms=11); T(ax, 8.4 + .1 * i, y + .3, v, BLUE, 10.5)
    V(ax, (4.0, 2.65), (4.3, 1.9), ORANGE, 1.8, z=8, ms=11); V(ax, (4.9, 1.95), (4.7, 2.7), ORANGE, 1.8, z=8, ms=11); return save(fig, path)


def stokes(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.5, 4.6)); c = (2.2, 1.8); rect(ax, .2, -.2, 4.0, 4.2, fc=WAT, ec="none", z=0); xx, yy = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-2, 2.2, 200)); r = np.hypot(xx, yy) + 1e-9; a = .75; ps = (xx / r)**2 * (r**2 / 2 - 3 * a * r / 4 + a**3 / (4 * r)); ps = np.where(r < a, np.nan, ps) * np.sign(xx); lv = [v for x0 in (.3, .65, 1.05, 1.5, 1.9) for v in [x0**2 / 8]]; lv = sorted([-v * 2.2 for v in lv] + [v * 2.2 for v in lv]); ax.contour(c[0] + xx, c[1] + yy, ps, levels=lv, colors=BLUE, linewidths=1.3, linestyles="solid"); circ(ax, c, a, fc="#F2B8C0", z=4); V(ax, c, (2.2, .4), INK, 2.6, z=6); T(ax, 2.55, .75, "v", fs=12, bg=WAT); V(ax, (2.2, 2.5), (2.2, 3.7), RED, 2.6, z=6); T(ax, 2.75, 3.5, r"$F_v=6\pi\eta rv$", RED, 11, bg=WAT); T(ax, 2.2, -.75, "(a) Stokes’ law", fs=10.5)
    tank(ax, 5.4, -.2, 3.6, 4.6, 4.2); c = (7.2, 1.9); circ(ax, c, .55, fc="#F2B8C0", z=4); V(ax, (7.2, 2.45), (7.2, 3.3), RED, 2.6, z=6); V(ax, (7.0, 2.4), (7.0, 3.75), GREEN, 2.6, z=6) if 0 else V(ax, (7.2, 3.3), (7.2, 3.85), GREEN, 2.6, z=6); T(ax, 7.75, 2.85, "$F_v$", RED, 13); T(ax, 7.75, 3.65, "$F_u$", GREEN, 13); V(ax, c, (7.2, .2), BLUE, 2.8, z=6); T(ax, 7.8, .5, "mg", BLUE); T(ax, 6.0, .3, "σ, η", fs=11); T(ax, 7.2, 1.9, "ρ", fs=11, zorder=9) if 0 else T(ax, 6.35, 1.9, "ρ"); T(ax, 7.2, -.75, "(b) at terminal velocity", fs=10.5)
    axes(ax, (10.4, 0), 3.8, 3.8, "t", "v"); t = np.linspace(0, 3.5, 80); curve(ax, 10.4 + t, 3.0 * (1 - np.exp(-1.5 * t)), RED, 2.6); L(ax, (10.4, 3.0), (14.0, 3.0), ls="--", c=GREY); T(ax, 12.6, 3.35, "terminal velocity", GREY, 10); T(ax, 12.3, -.75, "(c) speed against time", fs=10.5); return save(fig, path)


def pipe(ax, X, Y, Wd, fc=WAT, z=1):
    """pipe along the centre line (X, Y) with width Wd"""
    X, Y, Wd = map(np.asarray, (X, Y, Wd)); dx, dy = np.gradient(X), np.gradient(Y); n = np.hypot(dx, dy); nx, ny = -dy / n, dx / n; U, D = (X + nx * Wd / 2, Y + ny * Wd / 2), (X - nx * Wd / 2, Y - ny * Wd / 2); ax.fill(np.r_[U[0], D[0][::-1]], np.r_[U[1], D[1][::-1]], color=fc, zorder=z); ax.plot(*U, color=INK, lw=2.2, zorder=z + 1); ax.plot(*D, color=INK, lw=2.2, zorder=z + 1); return nx, ny


def contin(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.5, 3.8)); t = np.linspace(0, 1, 200); X = .7 + 6.8 * t; Y = 1.0 + 1.6 * t**1.5; Wd = 1.9 - 1.15 / (1 + np.exp(-(t - .5) * 12)); nx, ny = pipe(ax, X, Y, Wd)
    def cut(i, c, lw=1.6): ang_ = np.degrees(np.arctan2(ny[i], nx[i])) - 90; ell(ax, (X[i], Y[i]), .28 * Wd[i], Wd[i], ang=ang_, fc=c, lw=lw, z=4)
    k1, k2, k3, k4 = 16, 40, 130, 178; [cut(i, LB) for i in (k1, k2, k3, k4)]; 
    T(ax, 1.2, 2.35, "$A_1$", BLUE, 13); T(ax, 5.2, 3.0, "$A_2$", BLUE, 13); V(ax, (X[k1], Y[k1]), (X[k2] + .0, Y[k2]), RED, 2.4, z=7); T(ax, 1.75, -.25, "$v_1\\Delta t$", RED, 13); V(ax, (X[k3], Y[k3]), (X[k4], Y[k4]), RED, 2.4, z=7); T(ax, 6.3, 1.3, "$v_2\\Delta t$", RED, 13); T(ax, 3.9, -1.1, "(a) $A_1v_1=A_2v_2$: narrow part, faster flow", fs=10.5)
    x0 = 9.0; tt = np.linspace(0, 1, 100); Xp = x0 + 1.9 + 2.9 * tt; w = 2.0 - 1.5 * (3 * tt**2 - 2 * tt**3); ax.fill_between(np.r_[x0 + .6, Xp], np.r_[.7, 1.7 - w / 2], np.r_[2.7, 1.7 + w / 2], color=WAT); ax.plot(np.r_[x0, Xp], np.r_[2.7, 1.7 + w / 2], color=INK, lw=2.2); ax.plot(np.r_[x0, Xp], np.r_[.7, 1.7 - w / 2], color=INK, lw=2.2); rect(ax, x0 + .3, .7, .35, 2.0, fc=GREY); L(ax, (x0 - .6, 1.7), (x0 + .3, 1.7), lw=5, c=GREY)
    for f in (-.7, -.35, 0, .35, .7): ax.plot(np.r_[x0 + .8, Xp, x0 + 5.1], 1.7 + f * np.r_[1.0, w / 2, .25] * 1.0, color=BLUE, lw=1.2); V(ax, (x0 + 5.0, 1.7 + f * .25), (x0 + 5.25, 1.7 + f * .25), BLUE, 1.2, ms=8)
    T(ax, x0 + .3, 3.05, "piston, 2 cm²", fs=10); T(ax, x0 + 4.4, 2.35, "outlet,\n40 mm²", fs=10); T(ax, 11.6, -1.1, "(b) piston pushing a liquid", fs=10.5); return save(fig, path)


def bern(path):
    fig, ax = canvas(6.2, None, (0, 10.4), (-1.0, 6.0)); t = np.linspace(0, 1, 200); X = 1.0 + 7.4 * t; Y = 1.2 + 3.2 / (1 + np.exp(-(t - .5) * 9)); Wd = 1.5 - .75 / (1 + np.exp(-(t - .5) * 10)); nx, ny = pipe(ax, X, Y, Wd)
    def cut(i): a = np.degrees(np.arctan2(ny[i], nx[i])) - 90; ell(ax, (X[i], Y[i]), .26 * Wd[i], Wd[i], ang=a, fc=LB, lw=1.5, z=4)
    k = (14, 42, 168, 194); [cut(i) for i in k]; L(ax, (0, -.4), (10, -.4), lw=2.4); T(ax, 9.0, -.75, "reference level", GREY, 10)
    for i, n, d in zip(k, "PQRS", ((-.1, 1.05), (.1, 1.1), (-.05, .7), (.1, .7))): T(ax, X[i] + d[0], Y[i] + d[1], n)
    V(ax, (.0, Y[k[0]]), (X[k[0]], Y[k[0]]), RED, 2.8, z=7); T(ax, .55, 1.65, "$p_1A_1$", RED, 12); V(ax, (10.1, Y[k[3]]), (X[k[3]], Y[k[3]]), RED, 2.8, z=7); T(ax, 9.7, 4.8, "$p_2A_2$", RED, 12); V(ax, (X[k[0]], Y[k[0]]), (X[k[1]], Y[k[1]]), BLUE, 2, ms=11, z=7); V(ax, (X[k[2]], Y[k[2]]), (X[k[3]], Y[k[3]]), BLUE, 2, ms=11, z=7); T(ax, 2.1, .25, "$v_1$, $d_1$", BLUE, 12); T(ax, 7.75, 3.65, "$v_2$, $d_2$", BLUE, 12); dim(ax, (1.2, -.4), (1.2, Y[14] - .75), "$h_1$", fs=11); L(ax, (6.6, 4.05), (6.6, 4.4), c=GREY, lw=1); dim(ax, (6.6, -.4), (6.6, 4.0), "$h_2$", fs=12); V(ax, (X[88], Y[88]), (X[112], Y[112]), BLUE, 2.4); T(ax, 3.6, 3.3, "flow", BLUE, 11); return save(fig, path)


def efflux(path):
    fig, ax = canvas(5.2, None, (-.4, 8.0), (-1.9, 5.2)); rect(ax, 1.2, .4, 4.6, 3.8, fc=WAT, ec="none", z=0); L(ax, (3.2, .4), (1.2, .4), (1.2, 4.9), lw=3); L(ax, (3.8, .4), (5.8, .4), (5.8, 4.9), lw=3); L(ax, (1.2, 4.2), (5.8, 4.2), c=BLUE, lw=1.4); rect(ax, 3.22, -1.5, .56, 1.95, fc=WAT, ec="none", z=0)
    for x in (-1, -.5, 0, .5, 1): y = np.linspace(4.0, .4, 60); X = 3.5 + x * (1.9 * (1 - np.exp(-(y - .4) * 1.1)) + .22); ax.plot(X, y, color=BLUE, lw=1.2); ax.plot([3.5 + x * .22] * 2, [.4, -1.4], color=BLUE, lw=1.2); V(ax, (X[10], y[10]), (X[13], y[13]), BLUE, 1.2, ms=9)
    V(ax, (3.5, -.9), (3.5, -1.7), RED, 2.8); T(ax, 4.3, -1.4, r"$v_2=\sqrt{2gh}$", RED, 13, ha="left"); V(ax, (2.6, 3.2), (2.6, 2.6), RED, 0.01, ms=1) if 0 else None; T(ax, 2.6, 4.55, "$p_0$,  $A_1$,  $v_1$", fs=12); T(ax, 2.6, 0, "$A_2$", fs=12); T(ax, 4.6, -.1, "$p_0$", fs=12); dim(ax, (6.6, .4), (6.6, 4.2), "h"); return save(fig, path)


def venturi(path):
    fig, ax = canvas(W, None, (0, 15.0), (-2.7, 4.4)); t = np.linspace(0, 1, 200); X = .4 + 6.4 * t; w = 1.9 - 1.25 * np.exp(-((t - .62) / .16)**4)
    for f in (-.75, -.4, 0, .4, .75): ax.plot(X, 1 + f * w / 2, color=BLUE, lw=1.1, zorder=3); V(ax, (X[40], 1 + f * w[40] / 2), (X[45], 1 + f * w[45] / 2), BLUE, 1.1, ms=9)
    pipe(ax, X, 1 + 0 * t, w)
    for x, h, y in ((1.7, 3.5, 1.95), (4.37, 2.4, 1.33)): rect(ax, x - .2, y - .1, .4, h - y + .1, fc=WAT, ec="none", z=4); L(ax, (x - .2, y), (x - .2, 4.1), z=5); L(ax, (x + .2, y), (x + .2, 4.1), z=5); L(ax, (x - .2, h), (x + .2, h), c=BLUE, z=5)
    L(ax, (1.9, 3.5), (5.6, 3.5), ls=":", c=GREY); L(ax, (4.6, 2.4), (5.6, 2.4), ls=":", c=GREY); dim(ax, (5.4, 2.4), (5.4, 3.5), "h"); T(ax, 1.7, -.4, "$A_1$, $v_1$, $p_1$", fs=12); T(ax, 4.4, .1, "$A_2$, $v_2$, $p_2$", fs=12); T(ax, 3.6, -1.6, "(a) Venturi tube", fs=10.5)
    X = 8.2 + 6.4 * t; w = 1.5 - .75 * np.exp(-((t - .68) / .17)**4); pipe(ax, X, 2.6 + 0 * t, w); xa, xb = 9.6, 12.55
    for x, y, lo in ((xa, 1.85, -.4), (xb, 2.25, .7)): rect(ax, x - .2, -1.0, .4, y + 1.1, fc=WAT, ec="none", z=4); L(ax, (x - .2, y), (x - .2, -1.0 if x == xb else -1.4), z=6); L(ax, (x + .2, y), (x + .2, -1.0 if x == xa else -1.4), z=6); rect(ax, x - .2, -1.4, .4, lo + 1.4, fc="#8E9BA8", ec="none", z=5)
    rect(ax, xa, -1.4, xb - xa, .4, fc="#8E9BA8", ec="none", z=5); L(ax, (xa - .2, -1.4), (xb + .2, -1.4), z=6); L(ax, (xa + .2, -1.0), (xb - .2, -1.0), z=6); L(ax, (xa + .2, -.4), (13.9, -.4), ls=":", c=GREY); L(ax, (xb + .2, .7), (13.9, .7), ls=":", c=GREY); dim(ax, (13.6, -.4), (13.6, .7), "h"); T(ax, xa, 2.6, "A  2 m/s", fs=11); T(ax, xb + .1, 2.6, "B  5 m/s", fs=11); T(ax, 11.1, -.65, "mercury", GREY, 10); T(ax, 11.3, -2.2, "(b) pipe with a mercury U-tube", fs=10.5); return save(fig, path)


def aero(path):
    fig, ax = canvas(6.8, None, (-4.2, 4.2), (-2.3, 2.6)); mu = -.1 + .12j; R = abs(1 - mu); al = np.radians(5); be = np.arcsin(mu.imag / R); r = R * np.exp(np.linspace(0, 1.9, 260)); th = np.linspace(-np.pi + 1e-3, np.pi + 1e-3, 721); rr, tt = np.meshgrid(r, th); G = 4 * np.pi * R * np.sin(al + be); z = rr * np.exp(1j * tt); ze = z + mu; w = z * np.exp(-1j * al) + R**2 / z * np.exp(1j * al) + 1j * G / (2 * np.pi) * np.log(rr / R) - G / (2 * np.pi) * tt; Zp = (ze + 1 / ze) * np.exp(-1j * al); psi = w.imag; ax.contour(Zp.real, Zp.imag, psi, levels=np.arange(-2.4, 3.6, .24), colors=BLUE, linewidths=1.2, linestyles="solid"); b = R * np.exp(1j * np.linspace(0, 2 * np.pi, 400)) + mu; b = (b + 1 / b) * np.exp(-1j * al); ax.fill(b.real, b.imag, fc="#BBBBBB", ec=INK, lw=1.8, zorder=4)
    V(ax, (.0, .45), (.0, 1.75), RED, 3.4, z=7); T(ax, .9, 1.6, "dynamic lift", RED, 11, bg="white"); T(ax, 0, 2.35, "air crowded, faster: LOW pressure", fs=10.5, bg="white"); T(ax, 0, -1.75, "air slower: HIGH pressure", fs=10.5, bg="white"); T(ax, -3.3, 1.35, "wind", BLUE, 10, bg="white"); V(ax, (-4.0, 1.05), (-2.9, 1.1), BLUE, 2.2); return save(fig, path)


def atom(path):
    fig, ax = canvas(W, None, (0, 14.8), (-2.4, 3.8)); rect(ax, 1.4, 1.4, 4.4, 1.0, fc="#F4F9FD"); rect(ax, .3, 1.2, .2, 1.4, fc=GREY); rect(ax, .5, 1.78, 2.6, .24, fc=GREY); rect(ax, 3.1, 1.4, .3, 1.0, fc=GREY); T(ax, 3.25, 2.75, "P"); T(ax, 4.7, 2.75, "C"); V(ax, (3.6, 1.9), (5.5, 1.9), BLUE, 2.4); L(ax, (5.8, 2.05), (6.3, 1.98)); L(ax, (5.8, 1.75), (6.3, 1.82)); tank(ax, 5.6, -1.5, 1.9, 1.7, 1.1); L(ax, (6.45, 1.75), (6.45, -1.2), lw=1.8); L(ax, (6.65, 1.75), (6.65, -1.2), lw=1.8); rect(ax, 6.46, -1.2, .18, 2.9, fc="#7FB7E0", ec="none", z=2); rng = np.random.default_rng(2)
    for _ in range(60): q = rng.uniform(.15, 1.7); ax.plot(6.6 + q, 1.95 + rng.uniform(-.38, .38) * q, ".", color=BLUE, ms=3)
    T(ax, 5.25, -.7, "T"); T(ax, 7.4, 3.1, "low pressure\nover the tube", RED, 10); L(ax, (6.9, 2.7), (6.6, 2.05), c=RED, lw=1); T(ax, 4.0, -2.0, "(a) atomizer", fs=10.5)
    x = 12.2; L(ax, (x - 1.6, -1.5), (x - 1.6, 1.2), lw=2.4); L(ax, (x + 1.6, -1.5), (x + 1.6, 1.2), lw=2.4); L(ax, (x - 2.0, -1.5), (x + 2.0, -1.5), lw=2.4); L(ax, (x - 2.0, .9), (x, 2.3), (x + 2.0, .9), lw=3, c=ORANGE); rect(ax, x - .4, -1.5, .8, 1.3, fc="white")
    for k in range(4): X = np.linspace(-3.2, 2.0, 80); Y = 1.35 + .22 * k + (1.25 - .06 * k) * np.exp(-(X / 1.35)**2); ax.plot(x + X, Y + .1 + .0 * k, color=BLUE, lw=1.4); V(ax, (x + X[24], Y[24] + .1), (x + X[27], Y[27] + .1), BLUE, 1.4, ms=10)
    V(ax, (x, .2), (x, 1.7), RED, 3.2, z=7); T(ax, x + .5, .6, "$p_0$", RED, 14); T(ax, x + 1.7, 3.35, "p (low)", RED, 11); T(ax, x - 2.2, 3.35, "storm wind", BLUE, 10); T(ax, x, -2.0, "(b) roof lifted by wind", fs=10.5); return save(fig, path)


def shapes(path):
    fig, ax = canvas(6.4, None, (0, 11), (-1.2, 3.6)); O_ = "#F6E3B0"; tank(ax, .6, 0, 2.2, 3.0, 2.4, fc=O_); poly(ax, [(4.0, 0), (5.0, 0), (6.5, 2.4), (5.5, 2.4)], fc=O_, ec="none"); L(ax, (5.88, 3.0), (4.0, 0), (5.0, 0), (6.88, 3.0), lw=2.2); poly(ax, [(7.9, 0), (10.3, 0), (10.3, .6), (9.6, .6), (9.6, 2.4), (8.6, 2.4), (8.6, .6), (7.9, .6)], fc=O_, ec="none"); L(ax, (8.6, 3.0), (8.6, .6), (7.9, .6), (7.9, 0), (10.3, 0), (10.3, .6), (9.6, .6), (9.6, 3.0), lw=2.2); L(ax, (.3, 0.25), (10.6, .25), c=RED, ls="--"); T(ax, 7.2, .5, "reference line", RED, 9.5); L(ax, (.3, 2.4), (10.6, 2.4), c=GREY, ls=":"); [T(ax, x, -.6, s) for x, s in ((1.7, "(a)"), (4.5, "(b)"), (9.1, "(c)"))]; dim(ax, (3.3, .25), (3.3, 2.4), "h"); return save(fig, path)


ALL = dict(stress=stress, pforce=pforce, column=column, shapes=shapes, paradox=paradox, pascal=pascal, lift=lift, brake=brake, meters=meters, influence=influence, tension=tension, ring=ring, meniscus=meniscus, contact=contact, drops=drops, surfaces=surfaces, drop=drop, capil=capil, capforce=capforce, flows=flows, visc=visc, plates=plates, stokes=stokes, contin=contin, bern=bern, efflux=efflux, venturi=venturi, aero=aero, atom=atom)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
