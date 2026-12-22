"""Diagrams for Notes - Physics XII, Ch 1 Rotational Dynamics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2
sn, cs = (lambda d: np.sin(np.radians(d))), (lambda d: np.cos(np.radians(d)))


def spin(ax, p, w=.8, h=.28, c=PURPLE, ccw=True, z=6):
    """curved arrow round a vertical axis at p (seen slightly from above)"""
    t = np.radians(np.linspace(130, 410, 60)); x, y = p[0] + w / 2 * np.cos(t), p[1] + h / 2 * np.sin(t); x, y = (x, y) if ccw else (x[::-1], y[::-1]); ax.plot(x, y, color=c, lw=1.8, zorder=z); V(ax, (x[-4], y[-4]), (x[-1], y[-1]), c, 1.8, ms=12, z=z)


def vaxis(ax, x, a, b, c=GREY): L(ax, (x, a), (x, b), c=c, ls="--", lw=1.4, z=1)
def P2(p, r, a): return np.array(p) + r * np.array([cs(a), sn(a)])


def omega(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.7, 3.4))
    for x, up, acc, s in ((1.7, 1, 0, "anticlockwise\nfrom above"), (5.0, 0, 0, "clockwise\nfrom above"), (9.0, 1, 1, "speeding up:\nα along ω"), (12.7, 1, -1, "slowing down:\nα opposite to ω")):
        ell(ax, (x, 1.0), 2.6, .8, fc=LB); t = np.radians(np.array([250, 262]) if up else np.array([290, 278])); q = [(x + 1.3 * np.cos(k), 1.0 + .4 * np.sin(k)) for k in t]; V(ax, *q, INK, 2.2, ms=16); vaxis(ax, x, -.3, 2.4); V(ax, (x, 1.0), (x, 2.8) if up else (x, -.5), RED, 2.8); T(ax, x + .35, 2.6 if up else -.35, r"$\vec{\omega}$", RED, 15)
        if acc: V(ax, (x - .28, 1.0), (x - .28, 2.2 if acc > 0 else -.3), GREEN, 2.8); T(ax, x - .65, 2.0 if acc > 0 else -.2, r"$\vec{\alpha}$", GREEN, 15)
        T(ax, x, -1.2, s, fs=10.5)
    return save(fig, path)


def ucm(path):
    fig, ax = canvas(W, None, (-3.4, 11.0), (-3.4, 3.2))
    for x, s in ((0, "(a) Uniform circular motion"), (7.6, "(b) Non-uniform circular motion")):
        c = (x, 0); circ(ax, c, 2.3); p = P2(c, 2.3, 35); L(ax, c, p, c=GREY); dot(ax, c); dot(ax, p, c=RED, r=8); T(ax, x - .3, -.25, "C"); V(ax, p, P2(p, 1.6, 125), BLUE, 2.8); T(ax, *P2(p, 1.9, 125), r"$\vec{v}$", BLUE, 15); T(ax, *(P2(c, 1.0, 35) + (.25, -.3)), r"$\vec{r}$", fs=14); V(ax, p, P2(p, 1.2, 215), RED, 2.8); q = P2(p, 1.25, 215); T(ax, q[0] - .1, q[1] + .4, r"$\vec{a}_r$", RED, 15); T(ax, x, -3.0, s, fs=11)
        if x: V(ax, p, P2(p, .9, 305), GREEN, 2.8); V(ax, p, P2(p, 1.5, 215 + np.degrees(np.arctan(.75))), ORANGE, 2.4); T(ax, *P2(p, 1.2, 308), r"$\vec{a}_T$", GREEN, 15); T(ax, *P2(p, 1.85, 252), r"$\vec{a}$", ORANGE, 15); T(ax, x - .2, 2.75, "slowing down", GREEN, 10)
    return save(fig, path)


def car(ax, c, a=0, s=1.0, fc=LGR, ry=0):
    """back view of a car; c = middle of the tyre line, a = tilt"""
    u = np.array([cs(a), sn(a)]); n = np.array([-u[1], u[0]]); f = lambda x, y: np.array(c) + s * (x * u + y * n); poly(ax, [f(-.75, .25), f(.75, .25), f(.75, .7), f(-.75, .7)], fc=fc, z=4); poly(ax, [f(-.55, .7), f(.55, .7), f(.4, 1.1), f(-.4, 1.1)], fc="white", z=4)
    for x in (-.65, .4): poly(ax, [f(x, 0), f(x + .25, 0), f(x + .25, .3), f(x, .3)], fc="#444", z=4)
    return f


def flat(path):
    fig, ax = canvas(W, None, (-6.6, 4.4), (-2.2, 3.4)); L(ax, (-6.2, 0), (3.2, 0), lw=2.4); car(ax, (1.4, 0)); g = (1.4, .55); dot(ax, g, z=8); V(ax, g, (1.4, 2.8), GREEN, 2.8, z=7); T(ax, 1.75, 2.7, "N", GREEN, 13); V(ax, g, (1.4, -1.5), BLUE, 2.8, z=7); T(ax, 1.85, -1.3, "mg", BLUE, 12); V(ax, (.75, .08), (-1.5, .08), RED, 3, z=8); T(ax, -1.0, .5, r"$f_s$ (static friction)", RED, 12); dot(ax, (-5.4, 0)); T(ax, -5.4, .4, "C"); T(ax, -5.4, -.4, "centre", GREY, 10); dim(ax, (-5.4, -1.0), (1.4, -1.0), "r"); T(ax, 3.3, .9, "$mv^2/r$", PURPLE, 13); V(ax, g, (3.6, .55), PURPLE, 2.2, ls="--", z=7); T(ax, 3.35, -.55, "in the car’s\nframe only", PURPLE, 9.5); return save(fig, path)


def topple(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-2.0, 4.4)); L(ax, (-7, 0), (-.4, 0), lw=2.4); car(ax, (-3.8, 0), s=1.7); g = (-3.8, 1.25); dot(ax, g, z=8); V(ax, g, (-3.8, -.9), BLUE, 2.6, z=7); T(ax, -3.35, -.8, "mg", BLUE); V(ax, g, (-1.5, 1.25), PURPLE, 2.6, z=7, ls="--"); T(ax, -1.2, 1.65, "$mv^2/r$", PURPLE, 13); V(ax, (-2.9, 0), (-2.9, -.0 + 2.6), GREEN, 2.2, z=7); T(ax, -2.5, 2.7, "$N_1$", GREEN, 13); V(ax, (-4.7, 0), (-4.7, 1.1), GREEN, 2.2, z=7); T(ax, -4.3, 2.1, "$N_2$", GREEN, 13); L(ax, (-4.4, 1.85), (-4.65, 1.15), c=GREEN, lw=1); V(ax, (-2.9, .05), (-4.3, .05), RED, 2.4, z=8); T(ax, -5.75, .3, "$f_s$", RED, 13); dim(ax, (-6.2, 0), (-6.2, 1.25), "h"); dim(ax, (-4.7, -1.2), (-2.9, -1.2), "d"); dot(ax, (-2.9, 0), c=RED, z=9); T(ax, -2.0, -.35, "outer wheel", GREY, 9.5); T(ax, -3.8, 3.7, "centre of curve to the left", GREY, 10); T(ax, -3.8, -1.75, "(a) Four-wheeler", fs=10.5)
    L(ax, (1.0, 0), (7.0, 0), lw=2.4); A = np.array([5.0, 0]); th = 28; u = np.array([-sn(th), cs(th)]); G = A + 2.5 * u; n = np.array([u[1], -u[0]]); ell(ax, tuple(A + .62 * u), .24, 1.24, ang=th, fc="#555", z=4); poly(ax, [A + .9 * u - .13 * n, A + .9 * u + .13 * n, A + 1.9 * u + .2 * n, A + 1.9 * u - .2 * n], fc=LGR, z=3); poly(ax, [A + 1.9 * u - .3 * n, A + 1.9 * u + .3 * n, A + 3.0 * u + .26 * n, A + 3.0 * u - .26 * n], fc=LB, z=3); circ(ax, tuple(A + 3.35 * u), .3, fc=LY, z=4); vaxis(ax, 5.0, 0, 3.7); L(ax, A, A + 3.9 * u, ls=":", c=GREY); ang(ax, A, 1.75, 90, 90 + th, "θ", 1.15); dot(ax, tuple(G), z=8); V(ax, tuple(G), (G[0], .6), BLUE, 2.6, z=7); T(ax, G[0] - .4, .8, "mg", BLUE); V(ax, tuple(G), (G[0] + 1.6, G[1]), PURPLE, 2.6, ls="--", z=7); T(ax, G[0] + 2.4, G[1] + .1, "$mv^2/r$", PURPLE, 13); V(ax, (5, 0), (5, 1.5), GREEN, 2.6, z=7); T(ax, 5.35, 1.3, "N", GREEN); V(ax, (5, .06), (3.6, .06), RED, 2.6, z=8); T(ax, 3.35, .4, "$f_s$", RED, 13); T(ax, 4.2, -1.75, "(b) Two-wheeler leans inwards", fs=10.5); T(ax, 4.2, -.7, "tan θ = v²/rg", RED, 11); return save(fig, path)


def well(path):
    fig, ax = canvas(5.8, None, (-4.4, 5.6), (-3.2, 3.6)); x = 2.6
    for y, ls in ((2.4, "-"), (-2.2, "-"), (.1, "--")): ell(ax, (0, y), 2 * x, 1.3, ls=ls, lw=1.6 if ls == "-" else 1.2)
    L(ax, (-x, 2.4), (-x, -2.2)); L(ax, (x, 2.4), (x, -2.2)); dot(ax, (0, .1)); T(ax, -.3, .35, "C"); rect(ax, x - .5, -.1, .5, .4, fc=LGR, z=5); g = (x - .25, .1); V(ax, g, (.7, .1), GREEN, 2.8, z=7); T(ax, 1.0, .5, "N", GREEN, 13); V(ax, g, (g[0], 1.7), RED, 2.8, z=7); T(ax, g[0] - .4, 1.5, "$f_s$", RED, 14); V(ax, g, (g[0], -1.5), BLUE, 2.8, z=7); T(ax, g[0] - .5, -1.3, "mg", BLUE, 12); T(ax, 4.1, .9, "friction holds\nthe weight", RED, 10); T(ax, 4.1, -.6, "N is the\ncentripetal force", GREEN, 10); T(ax, 0, 3.4, "vertical cylindrical wall, radius r", GREY, 10); return save(fig, path)


def slope(ax, x0, th, w, lab=True): L(ax, (x0, 0), (x0 + w, 0), ls="--", c=GREY); L(ax, (x0, 0), (x0 + w, w * np.tan(np.radians(th))), lw=2.6); ang(ax, (x0, 0), 1.1, 0, th, "θ", 1.25)


def bank(path):
    fig, ax = canvas(6.6, None, (-4.2, 6.0), (-1.6, 5.6)); th = 28; slope(ax, -1.0, th, 6.4); u = np.array([cs(th), sn(th)]); p = np.array([-1.0, 0]) + 4.0 * u; f = car(ax, tuple(p), th); g = f(0, .55); dot(ax, tuple(g), z=8); n = np.array([-sn(th), cs(th)]); k = 2.9 / cs(th); V(ax, tuple(g), tuple(g + k * n), GREEN, 3, z=7); e = g + k * n; T(ax, e[0] - .3, e[1] + .2, "N", GREEN, 14); V(ax, tuple(g), (g[0], e[1]), GREEN, 1.8, ls="--", z=7); T(ax, g[0] + .75, e[1], "N cos θ", GREEN); V(ax, tuple(g), (e[0], g[1]), GREEN, 1.8, ls="--", z=7); T(ax, e[0] - .75, g[1], "N sin θ", GREEN); L(ax, (e[0], g[1]), tuple(e), (g[0], e[1]), ls=":", c=GREY, lw=1.1); V(ax, tuple(g), (g[0], g[1] - 2.9), BLUE, 3, z=7); T(ax, g[0] + .45, g[1] - 2.7, "mg", BLUE, 12); ang(ax, tuple(g), 1.1, 90, 90 + th, "θ", 1.25); V(ax, (-2.2, 4.6), (-3.8, 4.6), GREY, 2); T(ax, -2.6, 5.0, "to the centre of the curve", GREY, 10); T(ax, .9, -1.3, "vertical forces balance: N cos θ = mg;   N sin θ is centripetal", fs=10.5); return save(fig, path)


def limits(path):
    fig, ax = canvas(W, None, (0, 14.4), (-2.0, 4.9)); th = 28; u = np.array([cs(th), sn(th)]); n = np.array([-u[1], u[0]])
    for x0, s, t, w in ((.4, 1, "(a) slow: tends to slide down", "friction acts UP the slope"), (7.8, -1, "(b) fast: tends to skid up", "friction acts DOWN the slope")):
        slope(ax, x0, th, 6.0); p = np.array([x0, 0]) + 3.9 * u; f = car(ax, tuple(p), th, .85); g = f(0, .5); dot(ax, tuple(g), z=8); V(ax, tuple(g), tuple(g + 2.4 * n), GREEN, 2.8, z=7); q = g + 2.65 * n; T(ax, *q, "N", GREEN, 13); V(ax, tuple(g), (g[0], g[1] - 2.4), BLUE, 2.8, z=7); T(ax, g[0] + .45, g[1] - 2.3, "mg", BLUE); b = f(.85 if s > 0 else -.85, .1); e = b + s * 1.35 * u; V(ax, tuple(b), tuple(e), RED, 2.8, z=8); T(ax, e[0] + (.1 if s > 0 else -.35), e[1] + (.4 if s > 0 else .2), "$f_s$", RED, 14); T(ax, x0 + 3.0, -.85, t, fs=10.5); T(ax, x0 + 3.0, -1.5, w, RED, 10.5); V(ax, (x0 + 1.6, 4.1), (x0 + .3, 4.1), GREY, 1.8); T(ax, x0 + .95, 4.45, "to centre", GREY, 9.5)
    return save(fig, path)


def cone(path):
    fig, ax = canvas(W, None, (-3.4, 12.4), (-2.4, 5.0)); th = 34
    for x, s in ((0, "(a) Inertial frame (seen from the ground)"), (7.6, "(b) Frame of the bob")):
        A = np.array([x, 4.2]); Lh = 3.5; B = A + np.array([Lh * np.tan(np.radians(th)), -Lh]); C = np.array([x, A[1] - Lh]); L(ax, (x - .8, 4.2), (x + .8, 4.2), lw=3); [L(ax, (x - .7 + .28 * i, 4.2), (x - .55 + .28 * i, 4.42), lw=1.2) for i in range(6)]; ell(ax, tuple(C), 2 * (B[0] - x), 1.1, ls="--", lw=1.2); L(ax, tuple(A), tuple(C), ls="--", c=GREY); L(ax, tuple(C), tuple(B), ls="--", c=GREY); L(ax, tuple(A), tuple(B), lw=2); T(ax, x - .35, 3.9, "A"); T(ax, x - .3, C[1] + .1, "C"); T(ax, B[0] + .1, B[1] - .42, "B") if 0 else None; ang(ax, tuple(A), 1.0, 270, 270 + th, "θ", 1.3); T(ax, x + .75, 2.85 - .35, "L", fs=12); T(ax, x + 1.0, C[1] + .25, "r", fs=12); v = 1.9; h = v * np.tan(np.radians(th)); V(ax, tuple(B), (B[0] - h, B[1] + v), GREEN, 2.8, z=7); T(ax, B[0] - h + .5, B[1] + v + .15, "$T_0$", GREEN, 13); V(ax, tuple(B), (B[0], B[1] + v), GREEN, 1.8, ls="--"); T(ax, B[0] + .85, B[1] + v - .3, "$T_0$ cos θ", GREEN); V(ax, tuple(B), (B[0] - h, B[1]), GREEN, 1.8, ls="--"); T(ax, B[0] - h + .1, B[1] - .85, "$T_0$ sin θ", GREEN); V(ax, tuple(B), (B[0], B[1] - v), BLUE, 2.8); T(ax, B[0] + .45, B[1] - v + .15, "mg", BLUE); dot(ax, tuple(B), r=9, z=8)
        if x: V(ax, tuple(B), (B[0] + h, B[1]), PURPLE, 2.6, ls="--"); T(ax, B[0] + h - .35, B[1] + .4, "mrω²", PURPLE, 11)
        T(ax, x + .9, -2.0, s, fs=10.5)
    return save(fig, path)


def merry(path):
    fig, ax = canvas(W, None, (-6.0, 10.4), (-1.7, 4.8)); H, th = 2.1 * 1.3, 37; Vv = 1.5 * 1.7; rect(ax, -.12, -.6, .24, 4.6, fc=GREY); rect(ax, -1.2, -.8, 2.4, .25, fc=GREY); L(ax, (-H, 3.6), (H, 3.6), lw=3); spin(ax, (0, 4.3), 1.0, .3)
    for s in (1, -1): a = (s * H, 3.6); b = (s * (H + Vv * sn(th)), 3.6 - Vv * cs(th)); L(ax, a, b, lw=3, c=BLUE); L(ax, a, (a[0], a[1] - 1.7), ls=":", c=GREY); ell(ax, b, .8, .5, fc=ORANGE, z=5)
    ang(ax, (H, 3.6), .9, 270, 270 + th, "37°", 1.5, fs=10); T(ax, H / 2, 3.95, "2.1 m"); T(ax, H + 1.35, 3.0, "1.5 m", BLUE); ell(ax, (0, 1.55), 2 * (H + Vv * sn(th)), 1.0, ls="--", lw=1.2, z=1); L(ax, (.12, 1.55), (H + Vv * sn(th) - .4, 1.55), c=GREY, ls="--"); T(ax, 1.5, 1.8, "r = 3.0 m"); T(ax, 0, -1.35, "(a) Example 1.4", fs=10.5)
    X = 7.8; th = 37; h = 3.4; w = h * np.tan(np.radians(th)); L(ax, (X - w, h), (X, 0), (X + w, h), lw=2.4); ell(ax, (X, h), 2 * w, .6, lw=1.4); L(ax, (X, 0), (X, h + .6), ls="--", c=GREY); ang(ax, (X, 0), 1.0, 90 - th, 90, "37°", 1.35, fs=10); y = 2.5; b = np.array([X + (y - .1) * np.tan(np.radians(th)) - .15, y]); circ(ax, tuple(b), .15, fc=RED, z=6); n = np.array([-cs(th), sn(th)]); V(ax, tuple(b), tuple(b + 1.5 * n), GREEN, 2.6, z=7); T(ax, *(b + 1.75 * n), "N", GREEN); V(ax, tuple(b), (b[0], b[1] - 1.5), BLUE, 2.6, z=7); T(ax, b[0] + .45, b[1] - 1.45, "mg", BLUE); T(ax, X, -1.35, "(b) Example 1.5", fs=10.5); return save(fig, path)


def vertical(path):
    fig, ax = canvas(6.6, None, (-5.4, 6.4), (-5.0, 5.2)); R = 3.0; circ(ax, (0, 0), R); dot(ax, (0, 0)); T(ax, .3, -.3, "O")
    for a, n, d in ((90, "A", (.35, .35)), (270, "B", (.4, -.3)), (180, "C", (-.4, .35)), (0, "D", (.4, .35))): p = P2((0, 0), R, a); L(ax, (0, 0), tuple(p), c=GREY, lw=1.2); dot(ax, tuple(p), c=RED, r=9, z=8); T(ax, p[0] + d[0], p[1] + d[1], n, fs=12)
    for a, k, s, d in ((90, .8, "$T_A$", (-.4, -.6)), (270, 2.2, "$T_B$", (-.4, 1.9)), (180, 1.5, "$T_C$", (1.3, .35)), (0, 1.5, "$T_D$", (-1.3, .35))): p = P2((0, 0), R, a); V(ax, tuple(p), tuple(p + k * np.array([-cs(a), -sn(a)])), GREEN, 2.8, z=7); T(ax, p[0] + d[0], p[1] + d[1], s, GREEN, 13); x = p[0] + (.22 if a == 90 else 0); V(ax, (x, p[1]), (x, p[1] - 1.25), BLUE, 2.6, z=7); T(ax, x + .5, p[1] - 1.1, "mg", BLUE)
    a = 315; p = P2((0, 0), R, a); L(ax, (0, 0), tuple(p), c=GREY, ls="--"); dot(ax, tuple(p), r=8, z=8); V(ax, tuple(p), tuple(p + 1.4 * np.array([-cs(a), -sn(a)])), GREEN, 2.4, z=7); T(ax, 1.65, -1.1, "T", GREEN); V(ax, tuple(p), (p[0], p[1] - 1.5), BLUE, 2.4, z=7); T(ax, p[0] - .5, p[1] - 1.5, "mg", BLUE); q = 1.5 * cs(45); V(ax, tuple(p), tuple(P2(p, q, 315)), BLUE, 1.6, ls="--"); T(ax, p[0] + 1.6, p[1] - .75, "mg cos θ", BLUE, 10); V(ax, tuple(p), tuple(P2(p, q, 225)), BLUE, 1.6, ls="--"); T(ax, p[0] - .75, p[1] + .22, "mg sin θ", BLUE, 10); ang(ax, (0, 0), .9, 270, 315, "θ", 1.35)
    T(ax, 0, 4.55, "slowest: $v_A \\geq \\sqrt{rg}$", RED, 12); T(ax, -1.2, -4.75, "fastest: $v_B \\geq \\sqrt{5rg}$", RED, 12); T(ax, 5.0, .9, "$v_D \\geq \\sqrt{3rg}$", RED, 12); T(ax, -4.6, .9, "$v_C \\geq \\sqrt{3rg}$", RED, 12); V(ax, tuple(P2((0, 0), 3.35, 25)), tuple(P2((0, 0), 3.35, 52)), GREY, 1.8, rad=.12); T(ax, 4.2, 2.6, "going up:\nslows down", GREY, 10); V(ax, tuple(P2((0, 0), 3.35, 128)), tuple(P2((0, 0), 3.35, 155)), GREY, 1.8, rad=.12); T(ax, -4.2, 2.6, "coming down:\nspeeds up", GREY, 10); return save(fig, path)


def bridge(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-2.0, 4.6)); c = (-3.8, -1.2); t = np.radians(np.linspace(35, 145, 80)); ax.plot(c[0] + 3 * np.cos(t), c[1] + 3 * np.sin(t), color=INK, lw=3); dot(ax, c); T(ax, -3.5, -1.3, "C"); L(ax, c, (-3.8, 1.8), ls="--", c=GREY); T(ax, -3.5, -.3, "r"); car(ax, (-3.8, 1.85), s=.8, fc=LY); g = (-3.8, 2.3); dot(ax, g, z=8); V(ax, g, (-3.8, 4.0), GREEN, 2.8, z=7); T(ax, -3.4, 3.9, "N", GREEN, 13); V(ax, g, (-3.8, .3), BLUE, 2.8, z=7); T(ax, -3.35, .5, "mg", BLUE); T(ax, -3.8, -1.8, "(a) Convex over-bridge: mg – N = mv²/r", fs=10.5)
    c = (3.6, 1.2); circ(ax, c, 2.4, lw=3); dot(ax, c); [ell(ax, c, 4.8, h, lw=.9, ls=":", ec=GREY) for h in (1.6, 3.4)]; T(ax, 3.9, 1.0, "C"); dot(ax, (3.6, 3.45), c=RED, r=9); V(ax, (3.6, 3.45), (3.6, 2.5), GREEN, 2.6, z=7); T(ax, 3.25, 2.7, "N", GREEN); V(ax, (3.85, 3.4), (3.85, 2.2), BLUE, 2.6, z=7); T(ax, 4.3, 2.4, "mg", BLUE); dot(ax, (3.6, -1.05), c=RED, r=9); V(ax, (3.6, -1.05), (3.6, .8), GREEN, 2.6, z=7); T(ax, 3.25, .4, "N", GREEN); T(ax, 3.6, 4.2, "$v \\geq \\sqrt{rg}$", RED, 12); T(ax, 3.6, -1.8, "(b) Sphere of death: N in place of T", fs=10.5); return save(fig, path)


BX, BY = np.array([-2.6, -2.2, -.8, .9, 2.4, 2.9, 2.2, .8, -.9, -2.1, -2.6]), np.array([.2, 1.3, 1.5, 1.2, 1.5, .3, -1.1, -1.4, -1.1, -1.3, .2])
def blob(ax, c, s=1.0, fc=LB):
    t = np.linspace(0, 2 * np.pi, 240); r = 1 + .09 * np.sin(3 * t + .5) + .06 * np.cos(2 * t); ax.fill(c[0] + 2.9 * s * r * np.cos(t), c[1] + 1.55 * s * r * np.sin(t), fc=fc, ec=INK, lw=1.8, zorder=1)


def body(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-2.6, 3.0)); M = ((25, 1.5, "1"), (150, 1.6, "2"), (330, 1.9, "N"))
    for x, s in ((-3.6, "(a) constant ω: kinetic energy and L"), (3.6, "(b) angular acceleration α: torque")):
        blob(ax, (x, 0)); vaxis(ax, x, -2.0, 2.4); spin(ax, (x, 2.2), .9, .3); T(ax, x + .75, 2.3, "ω" if x < 0 else "α", PURPLE, 13); dot(ax, (x, 0))
        for a, r, n in M:
            p = np.array([x + r * cs(a) * 1.15, r * sn(a) * .85]); V(ax, (x, 0), tuple(p), GREY, 1.4, ms=9); circ(ax, tuple(p), .13, fc=RED, z=5); d = np.array([-(p[1]), p[0] - x]); d = d / np.hypot(*d); q = p + .85 * d; V(ax, tuple(p), tuple(q), BLUE if x < 0 else GREEN, 2.2, z=6); T(ax, *(q + .28 * d), f"$v_{n}$" if x < 0 else f"$f_{n}$", BLUE if x < 0 else GREEN, 12); m = (np.array([x, 0]) + p) / 2; T(ax, m[0] + .05, m[1] - .25, f"$r_{n}$", fs=11); o = p - .33 * d + .22 * (p - (x, 0)) / r; T(ax, *o, f"$m_{n}$", RED, 11)
        T(ax, x, -2.35, s, fs=10.5)
    return save(fig, path)


def ringdisc(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-2.3, 2.8)); ell(ax, (-3.7, 0), 5.2, 2.0, lw=5, ec=BLUE); vaxis(ax, -3.7, -1.6, 2.3); spin(ax, (-3.7, 1.9), .9, .3); dot(ax, (-3.7, 0)); V(ax, (-3.7, 0), (-1.15, 0), INK, 1.6); T(ax, -2.4, .3, "R"); T(ax, -3.7, -2.0, "(a) Ring: all the mass is at distance R", fs=10.5)
    ell(ax, (3.6, 0), 5.6, 2.2, fc=LB); ell(ax, (3.6, 0), 3.9, 1.5, fc=ORANGE, lw=1); ell(ax, (3.6, 0), 3.3, 1.25, fc=LB, lw=1); vaxis(ax, 3.6, -1.6, 2.3); spin(ax, (3.6, 1.9), .9, .3); dot(ax, (3.6, 0)); V(ax, (3.6, 0), (6.4, 0), INK, 1.6, ms=11); T(ax, 5.95, .25, "R"); V(ax, (3.6, 0), (3.6 - 1.8 * cs(20), -.7 * sn(20) - .0), INK, 1.4, ms=10); T(ax, 2.7, .12, "r"); T(ax, .8, 1.7, "ring of radius r,\nwidth dr, mass dm", ORANGE, 10); V(ax, (1.2, 1.25), (2.35, .55), ORANGE, 1.3, ms=10); T(ax, 3.6, -2.0, "(b) Disc: a set of thin rings", fs=10.5); return save(fig, path)


def par(path):
    fig, ax = canvas(5.8, None, (-4.4, 5.2), (-3.2, 3.6)); blob(ax, (.4, 0), 1.25)
    for x, n, m, s, c in ((-1.7, "M", "P", "$I_O$", RED), (.7, "A", "B", "$I_C$", BLUE)): vaxis(ax, x, -2.6, 2.9, c); T(ax, x, 3.2, n, c); T(ax, x, -2.95, m, c); spin(ax, (x, 2.5), .8, .28, c); T(ax, x + .8, 2.6, s, c, 13)
    O, C, D, N_ = (-1.7, 0), (.7, 0), (2.7, 1.1), (2.7, 0); L(ax, O, N_, c=INK, lw=1.4); L(ax, D, N_, ls="--", lw=1.4); L(ax, O, D, c=GREEN, lw=1.6); L(ax, C, D, c=ORANGE, lw=1.6); dot(ax, O, C, z=6); rect(ax, 2.6, 1.0, .22, .22, fc=RED, z=6); T(ax, 2.0, 1.4, "D (dm)", RED); T(ax, -2.0, -.3, "O"); T(ax, .4, -.3, "C"); T(ax, 2.95, -.2, "N"); dim(ax, (-1.7, -.8), (.7, -.8), "h"); L(ax, (2.5, 0), (2.5, .2), (2.7, .2), lw=1); T(ax, -3.3, 2.2, "any axis", RED, 10); T(ax, 3.7, 2.4, "parallel axis through\ncentre of mass", BLUE, 10); return save(fig, path)


def perp(path):
    fig, ax = canvas(W, None, (-7.2, 7.4), (-3.0, 3.6)); O = np.array([-3.6, -.2]); blob(ax, tuple(O), .95); ex, ey = np.array([-.75, -.5]), np.array([1.0, 0]); V(ax, tuple(O), (O[0], 3.0), RED, 2); T(ax, O[0] + .3, 3.1, "z", RED); V(ax, tuple(O), tuple(O + 3.0 * ex), BLUE, 2); T(ax, *(O + 3.25 * ex), "x", BLUE); V(ax, tuple(O), tuple(O + 3.4 * ey), GREEN, 2); T(ax, *(O + 3.65 * ey), "y", GREEN); P = O + 1.1 * ex + 2.1 * ey; Mx = O + 1.1 * ex; Ny = O + 2.1 * ey; L(ax, tuple(Mx), tuple(P), tuple(Ny), ls="--", c=GREY); L(ax, tuple(O), tuple(P), c=ORANGE, lw=1.6); dot(ax, tuple(P), c=RED, r=8); T(ax, P[0] + .55, P[1] - .15, "P (dm)", RED, 10); T(ax, Mx[0] - .3, Mx[1] + .15, "M"); T(ax, Ny[0], Ny[1] + .3, "N"); T(ax, (Mx[0] + P[0]) / 2, P[1] - .3, "y"); T(ax, (Ny[0] + P[0]) / 2 + .3, (Ny[1] + P[1]) / 2 + .05, "x"); T(ax, O[0] - .3, O[1] + .25, "O"); spin(ax, (O[0], 2.3), .8, .28, RED); T(ax, -3.6, -2.7, "(a) $I_z = I_x + I_y$ (flat body)", fs=11)
    C = np.array([3.5, 0]); ell(ax, tuple(C), 5.0, 2.2, fc=LB); V(ax, tuple(C), (3.5, 2.9), RED, 2); T(ax, 4.3, 2.75, "own axis", RED, 10); spin(ax, (3.5, 2.2), .8, .28, RED); L(ax, (.6, 0), (6.7, 0), c=GREEN, lw=1.8, ls="--"); T(ax, 6.6, .35, "diameter", GREEN, 10); L(ax, (3.5 + .9 * 1.05, 1.05 * .9), (3.5 - .9 * 1.05, -1.05 * .9), c=GREEN, lw=1.8, ls="--"); L(ax, (.9, -1.1), (6.3, -1.1), c=PURPLE, lw=2.4); T(ax, 5.5, -1.5, "tangent in the plane", PURPLE, 10); dim(ax, (3.5, 0), (3.5, -1.1), "R"); T(ax, 3.4, -2.7, r"(b) disc: diameter $\frac{1}{4}MR^2$;  tangent $\frac{5}{4}MR^2$", fs=11); return save(fig, path)


def gallery(path):
    fig, axs = plt.subplots(3, 5, figsize=(W, 6.3)); fig.subplots_adjust(.005, .005, .995, .995, .03, .03); A = axs.ravel()
    names = (("Thin ring or\nhollow cylinder", "$MR^2$"), ("Thin ring\n(diameter)", r"$\frac{1}{2}MR^2$"), ("Annular ring, thick\nhollow cylinder", r"$\frac{1}{2}M(r_1^2+r_2^2)$"), ("Disc or\nsolid cylinder", r"$\frac{1}{2}MR^2$"), ("Disc\n(diameter)", r"$\frac{1}{4}MR^2$"), ("Thin hollow\nsphere", r"$\frac{2}{3}MR^2$"), ("Solid\nsphere", r"$\frac{2}{5}MR^2$"), ("Thick spherical\nshell", r"$\frac{2}{5}M\frac{r_2^5-r_1^5}{r_2^3-r_1^3}$"), ("Rod\n(centre)", r"$\frac{1}{12}ML^2$"), ("Rod\n(one end)", r"$\frac{1}{3}ML^2$"), ("Plate or\nparallelepiped", r"$\frac{1}{12}M(L^2+b^2)$"), ("Solid\ncone", r"$\frac{3}{10}MR^2$"), ("Hollow\ncone", r"$\frac{1}{2}MR^2$"))
    for i, ax in enumerate(A):
        ax.set_xlim(-2, 2); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
        if i >= len(names): ax.axis("off"); continue
        [s.set_color("#BBBBBB") for s in ax.spines.values()]; n, f = names[i]; T(ax, 0, 2.1, n, fs=9); T(ax, 0, -2.1, f, RED, 13); x0 = -1.3 if i == 9 else 0; L(ax, (x0, -1.4), (x0, 1.45), ls="--", c=GREY, lw=1.2, z=7 if i in (3, 4, 6) else 1); spin(ax, (x0, 1.2), .6, .22)
        S_ = "#BBD6EE"
        if i in (0, 3): ell(ax, (0, -.7), 2.6, .8, fc=S_ if i else "none", z=2, ls="--", lw=1); rect(ax, -1.3, -.7, 2.6, 1.1, fc=S_, ec="none", z=2, alpha=1 if i else .35); L(ax, (-1.3, -.7), (-1.3, .4)); L(ax, (1.3, -.7), (1.3, .4)); ell(ax, (0, .4), 2.6, .8, fc=S_ if i else "white", z=3); V(ax, (0, .4), (1.3, .4), INK, 1.2, ms=8, z=8); T(ax, .6, .58, "R", fs=9, zorder=9)
        elif i in (1, 4, 5, 6): circ(ax, (0, -.2), 1.15, fc=S_ if i in (4, 6) else "none", lw=3 if i == 1 else 1.8); V(ax, (0, -.2), (1.15, -.2), INK, 1.2, ms=8, z=8); T(ax, .55, .02, "R", fs=9, zorder=9); [ell(ax, (0, -.2), 2.3, .6, ls=":", lw=1, z=5)] if i in (5, 6) else None
        elif i == 2: ell(ax, (0, -.2), 3.0, 1.3, fc=S_); ell(ax, (0, -.2), 1.4, .6, fc="white", z=3); V(ax, (0, -.2), (.7, -.2), INK, 1.1, ms=7, z=8); T(ax, .35, .0, "$r_1$", fs=9); V(ax, (0, -.2), (-1.4, -.35), INK, 1.1, ms=7, z=8); T(ax, -1.05, -.05, "$r_2$", fs=9)
        elif i == 7: circ(ax, (0, -.2), 1.2, fc=S_); circ(ax, (0, -.2), .6, fc="white", z=3); V(ax, (0, -.2), (.6, -.2), INK, 1.1, ms=7, z=8); T(ax, .3, .0, "$r_1$", fs=9); V(ax, (0, -.2), tuple(P2((0, -.2), 1.2, 215)), INK, 1.1, ms=7, z=8); T(ax, -.82, -.42, "$r_2$", fs=9)
        elif i in (8, 9): rect(ax, -1.3, -.3, 2.6, .25, fc=S_, z=3); dim(ax, (-1.3, -.75), (1.3, -.75), "L", fs=9)
        elif i == 10: poly(ax, [(-1.5, -.7), (.8, -.7), (1.4, 0), (-.9, 0)], fc=S_, z=2); poly(ax, [(-1.5, -.7), (.8, -.7), (.8, -1.0), (-1.5, -1.0)], fc="#94BFE0", z=2); poly(ax, [(.8, -.7), (1.4, 0), (1.4, -.3), (.8, -1.0)], fc="#94BFE0", z=2); T(ax, -.35, -1.25, "L", fs=9); T(ax, 1.3, -.8, "b", fs=9)
        else: poly(ax, [(-1.1, -1.0), (0, .9), (1.1, -1.0)], fc=S_ if i == 11 else "white", ec="none", z=2); ell(ax, (0, -1.0), 2.2, .55, fc=S_ if i == 11 else "white", z=3); L(ax, (-1.1, -1.0), (0, .9), (1.1, -1.0), z=4); V(ax, (0, -1.0), (1.1, -1.0), INK, 1.1, ms=7, z=8); T(ax, .5, -.82, "R", fs=9, zorder=9)
    return save(fig, path)


def ballet(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 4.4))
    def man(x, arms, leg):
        circ(ax, (x, 3.3), .28, fc=LY, z=4); L(ax, (x, 3.02), (x, 1.6), lw=4, c=BLUE); L(ax, (x, 1.6), (x, 0), lw=3.5, c=INK)
        if arms: L(ax, (x - 1.3, 2.85), (x, 2.7), (x + 1.3, 2.85), lw=3, c=BLUE); L(ax, (x, 1.6), (x + 1.3, 1.2), lw=3.5, c=INK)
        else: L(ax, (x, 2.7), (x - .4, 2.3), (x, 2.2), (x + .4, 2.3), (x, 2.7), lw=3, c=BLUE); L(ax, (x + .1, 1.6), (x + .12, 0), lw=3.5, c=INK)
        spin(ax, (x, .1), 1.5 if arms else 1.0, .35)
    man(2.0, 1, 1); man(5.9, 0, 0); T(ax, 2.0, -.55, "arms and leg out:\nI large, ω small", fs=10); T(ax, 5.9, -.55, "folded in:\nI small, ω large", RED, 10); T(ax, 4.0, -1.3, "(a) Ballet dancer / skater", fs=10.5); V(ax, (3.6, 2.2), (4.8, 2.2), GREY, 2)
    rect(ax, 8.2, 2.6, 1.7, .15, fc=GREY); rect(ax, 8.2, -.2, .25, 2.8, fc=GREY); L(ax, (9.5, 2.75), (9.5, 4.0), lw=3.5, c=BLUE); circ(ax, (9.5, 4.2), .17, fc=LY); rect(ax, 10.2, -.6, 4.0, .7, fc="#CFE8F7", ec="none"); t = np.linspace(0, 1, 40); curve(ax, 9.7 + 3.4 * t, 3.9 + 1.0 * t - 4.3 * t**2, GREY, 1.4, ls=":")
    for k, r in ((.35, 30), (.6, 200)): c = (9.7 + 3.4 * k, 3.9 + k - 4.3 * k * k); circ(ax, c, .3, fc=BLUE, ec=BLUE, z=4); circ(ax, tuple(P2(c, .38, r)), .15, fc=LY, z=5)
    L(ax, (12.95, 1.3), (13.35, .1), lw=3.5, c=BLUE); circ(ax, (13.4, -.08), .15, fc=LY); T(ax, 12.5, 3.6, "folded: turns fast", RED, 10); T(ax, 12.0, 1.0, "", fs=10); T(ax, 11.6, -.25, "stretched for\nsmooth entry", fs=9.5); T(ax, 11.4, -1.3, "(b) Diver", fs=10.5); return save(fig, path)


def roll(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.6, 3.4))
    for x, k, s in ((2.0, 0, "(a) translation"), (7.0, 1, "(b) rotation"), (12.0, 2, "(c) pure rolling")):
        c = (x, 1.0); circ(ax, c, 1.0, fc=LGR); dot(ax, c); L(ax, (x - 1.9, 0), (x + 1.9, 0), lw=2.2)
        for p, v in (((x, 2.0), (1, 1, 2)[k]), (c, (1, 0, 1)[k]), ((x, 0), (1, -1, 0)[k])):
            if v: V(ax, p, (p[0] + .95 * v, p[1]), BLUE if p != c else RED, 2.6, z=7); T(ax, p[0] + .95 * v + (.35 if v > 0 else -.35), p[1] + .1, "2v" if v == 2 else "v", BLUE if p != c else RED, 11)
            elif p != c: dot(ax, p, c=RED, r=8, z=8); T(ax, x, -.4, "at rest: v – Rω = 0", RED, 10)
        T(ax, x, -1.2, s, fs=10.5)
        if k: V(ax, tuple(P2(c, .62, 150)), tuple(P2(c, .62, 60)), PURPLE, 1.8, rad=-.45); T(ax, x - .3, 1.3, "ω", PURPLE, 11)
    T(ax, 4.5, 1.0, "+", fs=20); T(ax, 9.5, 1.0, "=", fs=20); return save(fig, path)


def incline(path):
    fig, ax = canvas(6.4, None, (-1.4, 8.4), (-1.0, 5.2)); th = 28; w = 7.4; h = w * np.tan(np.radians(th)); poly(ax, [(0, 0), (w, 0), (w, h)], fc=LGR); u = np.array([cs(th), sn(th)]); n = np.array([-u[1], u[0]]); r = .5
    for k, z in ((7.2, 0), (1.6, 1)):
        c = k * u + r * n; circ(ax, tuple(c), r, fc=LB, z=4); dot(ax, tuple(c), z=6)
        if z: V(ax, tuple(c), tuple(c - 1.5 * u), RED, 2.8, z=7); T(ax, *(c - 1.7 * u + .25 * n), "v", RED, 13); V(ax, tuple(k * u), tuple(k * u + 1.1 * u), GREEN, 2.4, z=8); T(ax, *(k * u + 1.2 * u - .4 * n), "$f_s$", GREEN, 13)
    V(ax, tuple(7.2 * u + r * n + .75 * n), tuple(1.6 * u + r * n + .75 * n), GREY, 1.2, style="<|-|>", ms=9); m = 4.4 * u + 1.5 * n; T(ax, *m, "s = h/sin θ", rot=th, bg="white"); q = 7.2 * u; p = 1.6 * u; L(ax, tuple(p), (w + .5, p[1]), ls=":", c=GREY); L(ax, tuple(q), (w + .5, q[1]), ls=":", c=GREY); dim(ax, (w + .35, p[1]), (w + .35, q[1]), "h"); ang(ax, (0, 0), 1.2, 0, th, "θ", 1.2) if 0 else T(ax, 1.7, .25, "θ"); ang(ax, (0, 0), 1.4, 0, th); T(ax, 7.0, 4.95, "starts from rest", GREY, 10); T(ax, 3.6, -.6, "potential energy mgh becomes kinetic energy of rolling", fs=10.5); return save(fig, path)


def dumb(path):
    fig, ax = canvas(5.6, None, (-4.6, 4.6), (-2.1, 2.2)); rect(ax, -1.5, -.12, 3.0, .24, fc=GREY); circ(ax, (-3.0, 0), 1.5, fc=LB); circ(ax, (3.0, 0), 1.5, fc=LB); dot(ax, (-3, 0), (3, 0)); vaxis(ax, 0, -1.2, 1.9, RED); spin(ax, (0, 1.4), .8, .28, RED); dim(ax, (0, -.55), (3.0, -.55), "h", fs=11); T(ax, 0, -1.8, "h = half the rod + radius of sphere = 10 + 10 = 20 cm", fs=10); T(ax, 3.4, .4, "50 g", BLUE, 10); T(ax, -3.4, .4, "50 g", BLUE, 10); T(ax, .75, .35, "60 g", fs=10); return save(fig, path)


ALL = dict(omega=omega, ucm=ucm, flat=flat, topple=topple, well=well, bank=bank, limits=limits, cone=cone, merry=merry, vertical=vertical, bridge=bridge, body=body, ringdisc=ringdisc, par=par, perp=perp, gallery=gallery, ballet=ballet, roll=roll, incline=incline, dumb=dumb)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
