"""Diagrams for Notes - Physics XI, Ch 1 Units and Measurements."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *


def angles(path):
    fig, ax = canvas(8.2, None, (0, 10.4), (-0.7, 3.9))
    O = (0.5, 0.8); r = 3.4; A, B = pt(O, r, 28), pt(O, r, 0)
    L(ax, O, A); L(ax, O, B); ang(ax, O, r, 0, 28, col=RED, lw=2.6); ang(ax, O, 0.95, 0, 28, "dθ", 1.38)
    T(ax, 0.25, 0.7, "O"); T(ax, B[0] + .2, 0.65, "B"); T(ax, A[0] + .1, A[1] + .25, "A"); T(ax, 4.15, 1.75, "ds", RED); T(ax, 2.2, 0.5, "r"); T(ax, 1.7, 1.75, "r")
    T(ax, 2.2, -0.3, "(a) Plane angle  dθ = ds / r  (radian)", BLUE)
    # solid angle: cone from O to a patch of a sphere
    O2 = (6.0, 0.5); c = np.array(pt(O2, 2.75, 45)); th = np.linspace(0, 2 * np.pi, 80); u, v = np.array(pt((0, 0), 1, 45)), np.array(pt((0, 0), 1, 135))
    P = [c + 0.28 * np.cos(t) * u + 0.85 * np.sin(t) * v for t in th]; ax.fill([p[0] for p in P], [p[1] for p in P], color=BLUE, alpha=.55, zorder=3); L(ax, *P, c=BLUE, lw=1.6, z=4)
    e1, e2 = c + 0.85 * v, c - 0.85 * v; poly(ax, [O2, e1, e2], fc=LB, ec="none", z=1); L(ax, O2, e1); L(ax, O2, e2)
    ang(ax, O2, 0.95, 28, 62, "dΩ", 1.45); T(ax, c[0], c[1], "dA", "white", 12); T(ax, 5.75, 0.42, "O"); T(ax, 7.75, 1.25, "r"); T(ax, 7.9, -0.3, "(b) Solid angle  dΩ = dA / r²  (steradian)", BLUE)
    return save(fig, path)


def parallax(path):
    fig, ax = canvas(8.4, None, (0, 12.0), (-1.0, 4.4))
    P, E1, E2 = (1.8, 4.0), (0.5, 0.3), (3.1, 0.3); L(ax, E1, P); L(ax, E2, P); L(ax, E1, E2); L(ax, P, (1.8, 0.3), ls="--", c=GREY)
    ang(ax, P, 0.8, -109.4, -70.6, "θ", 0.72); T(ax, 2.1, 4.1, "P"); T(ax, 0.3, 0.05, "E₁"); T(ax, 3.35, 0.05, "E₂"); T(ax, 1.8, 0.02, "O"); dim(ax, (0.5, -0.3), (3.1, -0.3), "eye separation b")
    T(ax, 1.8, -0.8, "(a) Two-eye parallax", BLUE)
    S = (11.4, 2.2); A, B = (6.0, 3.7), (6.0, 0.7); circ(ax, (6.0, 2.2), 1.5, fc=LB); L(ax, A, S); L(ax, B, S); L(ax, A, B, c=RED, lw=2.4); L(ax, (6.0, 2.2), S, c=GREY, ls="--", lw=1.2)
    ang(ax, S, 1.5, 164.5, 195.5, "θ", 1.18); T(ax, 6.0, 3.98, "A"); T(ax, 6.0, 0.4, "B"); T(ax, 11.7, 2.2, "S"); T(ax, 5.65, 2.55, "b", RED); T(ax, 5.2, 1.8, "Earth", fs=10); T(ax, 8.8, 3.25, "D"); T(ax, 8.8, 1.15, "D")
    dot(ax, S, c=ORANGE, r=9); T(ax, 8.4, -0.8, "(b) Distance of a planet:  D = b / θ", BLUE)
    return save(fig, path)


def planet_star(path):
    fig, ax = canvas(8.4, None, (0, 12.0), (-1.0, 4.9))
    E = (1.9, 0.4); ell(ax, (1.9, 4.2), 1.9, .8, fc=LY); L(ax, E, (0.95, 4.2)); L(ax, E, (2.85, 4.2)); dim(ax, (0.98, 4.2), (2.82, 4.2), "d", (0, 0)); ang(ax, E, 1.4, 76, 104, "α", 1.22); T(ax, 2.7, 2.4, "D"); L(ax, *[pt((1.9, -2.6), 3.0, a) for a in range(62, 119, 4)]); T(ax, 0.75, -0.15, "Earth", fs=10); T(ax, 0.35, 4.2, "planet", fs=10, rot=90)
    T(ax, 1.9, -0.75, "(a) Size:  d = αD", BLUE)
    s = (6.0, 4.6); ell(ax, (6.0, 0.5), 3.0, .8); L(ax, s, (4.5, .5)); L(ax, s, (7.5, .5)); L(ax, s, (6.0, .5), ls="--", c=GREY); L(ax, (4.5, .5), (7.5, .5), c=RED); dot(ax, (6.0, .5), c=ORANGE, r=9); dot(ax, s, c=PURPLE, r=7)
    T(ax, 6.35, 4.65, "star"); T(ax, 4.25, .45, "A"); T(ax, 7.75, .45, "B"); T(ax, 5.25, .68, "1 AU", fs=9.5); T(ax, 6.75, .68, "1 AU", fs=9.5); T(ax, 6.0, 0.24, "Sun", fs=9); ang(ax, s, 1.1, -110.1, -69.9, "θ", 0.72)
    T(ax, 6.0, -0.75, "(b) Star parallax:  θ = 2 AU / D", BLUE)
    a = (10.2, 4.6); ell(ax, (10.2, .5), 2.6, .6); L(ax, a, (10.2, .5)); L(ax, a, (11.5, .5)); L(ax, (10.2, .5), (11.5, .5), c=RED); dot(ax, (10.2, .5), c=ORANGE, r=8); ang(ax, a, 1.3, -90, -72.4, "1″", 1.28); T(ax, 9.75, 2.5, "1 pc"); T(ax, 10.85, .02, "1 AU", fs=9.5); T(ax, 9.75, .32, "Sun", fs=9)
    T(ax, 10.2, -0.75, "(c) Parsec", BLUE)
    return save(fig, path)


def target(path):
    fig, ax = canvas(8.4, None, (0, 12.4), (-0.95, 2.9))
    rng = np.random.default_rng(4)
    for i, (t, off, sp) in enumerate([("accurate and precise", 0, .1), ("precise, not accurate", .75, .1), ("accurate (on average),\nnot precise", 0, .55), ("neither", .7, .5)]):
        c = (1.55 + 3.1 * i, 1.5)
        for r, f in ((1.3, "white"), (.9, LB), (.5, LY), (.17, LR)): circ(ax, c, r, fc=f, lw=1.1)
        th = np.arange(6) * np.pi / 3 + .3; P = np.c_[np.cos(th), np.sin(th)] * sp * rng.uniform(.6, 1.1, 6)[:, None]; P += np.array([off, off * .55]) + np.array(c)
        ax.scatter(P[:, 0], P[:, 1], s=26, color=RED, zorder=5, edgecolor="k", lw=.5); T(ax, c[0], -0.35, t, BLUE, 10.5)
    return save(fig, path)


def errors(path):
    fig, ax = canvas(8.4, None, (0, 12), (0, 4.9))
    block(ax, 6, 4.5, 4.2, .6, "Errors in measurement", LY, 12)
    block(ax, 3.1, 3.3, 5.2, .72, "Systematic errors\n(one direction, a definite cause)", LB, 10.5); block(ax, 9.3, 3.3, 5.0, .72, "Random errors\n(+ or –, changing conditions)", LR, 10.5)
    V(ax, (5, 4.2), (3.4, 3.68), INK, 1.4); V(ax, (7, 4.2), (8.9, 3.68), INK, 1.4)
    for x, s in ((1.05, "Instrumental\n(zero error, bad\ncalibration)"), (3.1, "Imperfect\ntechnique\n(tilted cylinder)"), (5.15, "Personal\n(parallax, bias,\ncarelessness)")): block(ax, x, 1.75, 1.95, 1.05, s, "white", 9.5); V(ax, (3.1 + (x - 3.1) * .6, 2.93), (x, 2.3), INK, 1.2)
    block(ax, 9.3, 1.75, 4.6, 1.05, "temperature, pressure, voltage …\nfluctuate during the experiment", "white", 10); V(ax, (9.3, 2.93), (9.3, 2.3), INK, 1.2)
    T(ax, 3.1, .7, "Reduce by: correct instrument, proper\nprocedure, removing personal error", GREEN, 10.5); T(ax, 9.3, .7, "Reduce by: many readings\nand taking their mean", GREEN, 10.5)
    return save(fig, path)


def si(path):
    fig, ax = canvas(8.4, None, (-.5, 14.0), (-1.0, 6.3))
    def net(x0, title, consts, deps, pos):
        col = {"s": "#F4B183", "m": "#F4B183", "kg": "#E57373", "A": "#81C784", "mol": "#BA68C8", "K": "#64B5F6", "cd": "#9575CD"}
        P = {k: (x0 + v[0], v[1]) for k, v in pos.items()}
        def link(a, b, c=GREY):
            a, b = np.array(a), np.array(b); u = (b - a) / np.hypot(*(b - a)); V(ax, a + .4 * u, b - .42 * u, c, 1.2, ms=10)
        for a, b in deps: link(P[a], P[b])
        for k, (s, p) in consts.items(): q = (x0 + p[0], p[1]); link(q, P[k], RED); circ(ax, q, .4, fc="white", ec=RED, lw=1.2, z=3); T(ax, *q, s, RED, 9.5)
        for k, p in P.items(): circ(ax, p, .4, fc=col[k], lw=1.2, z=3); T(ax, *p, k, INK, 11.5)
        T(ax, x0 + 3.0, -.7, title, BLUE)
    pos = {"s": (3, 4.6), "m": (1.5, 3.7), "kg": (4.5, 3.7), "A": (1.2, 2.2), "mol": (4.9, 2.2), "K": (2.1, .95), "cd": (3.9, .95)}
    net(0, "(a) New SI (since 20 May 2019)", {"s": ("Δν", (3, 5.8)), "m": ("c", (.4, 4.7)), "kg": ("h", (5.6, 4.7)), "A": ("e", (0, 2.2)), "mol": ("N$_A$", (6.0, 2.2)), "K": ("k", (1.3, -.1)), "cd": ("K$_{cd}$", (4.7, -.1))},
        [("s", "m"), ("s", "kg"), ("m", "kg"), ("s", "A"), ("s", "K"), ("m", "K"), ("kg", "K"), ("s", "cd"), ("m", "cd"), ("kg", "cd")], pos)
    net(7.4, "(b) Old SI", {"s": ("Δν", (3, 5.8)), "m": ("c", (.4, 4.7)), "kg": ("M$_{IPK}$", (5.6, 4.7)), "A": ("μ$_0$", (0, 2.2)), "mol": ("m($^{12}$C)", (6.0, 2.2)), "K": ("T$_{TPW}$", (1.3, -.1)), "cd": ("K$_{cd}$", (4.7, -.1))},
        [("s", "m"), ("s", "A"), ("m", "A"), ("kg", "A"), ("kg", "mol"), ("s", "cd"), ("m", "cd"), ("kg", "cd")], pos)
    return save(fig, path)


def tape(path):
    """reading a metre scale: certain digits + one doubtful digit; parallax in reading"""
    fig, ax = canvas(8.2, None, (0, 12), (-.5, 4.2))
    rect(ax, .6, 1.0, 10.6, .8, fc=LY)
    X = lambda cm: 1.0 + (cm - 13) * 3.2
    for i in range(0, 31):
        cm = 13 + i / 10; h = .42 if i % 10 == 0 else .3 if i % 5 == 0 else .18; L(ax, (X(cm), 1.8), (X(cm), 1.8 - h), lw=1.1)
        if i % 10 == 0: T(ax, X(cm), 1.2, f"{cm:.0f}", fs=11)
    e = X(15.43); rect(ax, .2, 1.86, e - .2, .5, fc="#B4C7E7"); T(ax, 4.2, 2.11, "metal rod"); L(ax, (e, 2.36), (e, 1.45), c=RED, lw=1.3)
    V(ax, (e, 3.7), (e, 2.5), GREEN, 1.8); T(ax, e, 3.95, "eye vertically above: 15.4 cm", GREEN, 10.5); V(ax, (e + 2.0, 3.35), (e + .12, 1.95), RED, 1.4, ls="--"); T(ax, e + 1.75, 2.45, "slanting eye:\nparallax error", RED, 9.5)
    T(ax, 6, .45, "Reading 15.4 cm:  1 and 5 are certain, 4 is doubtful  →  3 significant figures  (least count 0.1 cm)", BLUE, 10.5)
    return save(fig, path)


ALL = dict(angles=angles, parallax=parallax, planet_star=planet_star, target=target, errors=errors, tape=tape, si=si)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
