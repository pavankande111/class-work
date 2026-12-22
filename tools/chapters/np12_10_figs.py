"""Diagrams for Notes - Physics XII, Ch 10 Magnetic Fields due to Electric Current."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2
B_ = r"$\vec{B}$"; v_ = r"$\vec{v}$"; Fm = r"$\vec{F}_m$"


def fin(ax, x, y, r=.13, c=BLUE): circ(ax, (x, y), r, fc="white", ec=c, lw=1.2, z=3); s = r * .62; L(ax, (x - s, y - s), (x + s, y + s), c=c, lw=1.2, z=4); L(ax, (x - s, y + s), (x + s, y - s), c=c, lw=1.2, z=4)
def fout(ax, x, y, r=.13, c=BLUE): circ(ax, (x, y), r, fc="white", ec=c, lw=1.2, z=3); ax.plot([x], [y], "o", color=c, ms=3.2, zorder=4)
def grid(ax, xs, ys, f, r=.12):
    for x in xs:
        for y in ys: f(ax, x, y, r)
def arr(ax, p, q, s=None, off=(0, .3), c=RED, at=.5, fs=11):
    p, q = np.array(p, float), np.array(q, float); u = (q - p) / np.hypot(*(q - p)); m = p + at * (q - p); V(ax, m - .12 * u, m + .14 * u, c, 2.2, ms=14, z=6)
    if s: T(ax, m[0] + off[0], m[1] + off[1], s, c, fs)


def trywires(path):
    fig, ax = canvas(5.6, None, (-1.6, 7.6), (-.9, 4.1))
    for o, s, t, ds in ((0, -1, "(a) opposite currents: repel", (1, -1)), (4.6, 1, "(b) same direction: attract", (1, 1))):
        y = np.linspace(0, 3.5, 60); b = .38 * np.sin(np.pi * y / 3.5)
        for k, (x0, sg) in enumerate(((o, -1), (o + 1.4, 1))): L(ax, (x0, 0), (x0, 3.5), c=GREY, ls=":", lw=1.2); x = x0 + (-s) * sg * b * (1); ax.plot(x, y, color="#B5531C", lw=2.6); i = 34 if ds[k] > 0 else 26; j = i + ds[k] * 2; V(ax, (x[i], y[i]), (x[j], y[j]), RED, 2.2, ms=14, z=6)
        hatch(ax, (o - .5, 3.5), (o + 1.9, 3.5), 1, 12); T(ax, o + .7, -.55, t, fs=10)
        for sg, xx in ((-1, o), (1, o + 1.4)): c0 = xx + (-s) * sg * .38; V(ax, (c0 + (.12 if -s * sg > 0 else -.12), 1.75), (c0 + (.75 if -s * sg > 0 else -.75) * (.38 if s > 0 else 1), 1.75), GREEN, 1.8, ms=11)
    return save(fig, path)


def thumb(path):
    fig, ax = canvas(5.6, None, (-2.6, 7.4), (-2.2, 2.6)); L(ax, (0, -1.7), (0, 2.1), c="#B5531C", lw=4, z=2); V(ax, (.35, 1.2), (.35, 2.3), RED, 2.2); T(ax, .65, 1.9, "I", RED, 13)
    for r in (.8, 1.45, 2.1): t = np.linspace(np.pi, 2 * np.pi, 60); curve(ax, r * np.cos(t), .38 * r * np.sin(t), BLUE, 1.8, arrow=.55, z=4); t = np.linspace(0, np.pi, 60); curve(ax, r * np.cos(t), .38 * r * np.sin(t), BLUE, 1.8, z=1)
    T(ax, 2.3, -.65, B_, BLUE, 13); T(ax, 0, -2.0 + .15, "", fs=9)
    circ(ax, (5.2, .3), .22, fc="white", lw=2); ax.plot([5.2], [.3], "o", color=RED, ms=5, zorder=6)
    for r in (.7, 1.2, 1.75): t = np.linspace(0, 2 * np.pi, 120); curve(ax, 5.2 + r * np.cos(t), .3 + r * np.sin(t), BLUE, 1.6, arrow=(.12, .62))
    T(ax, 5.2, -1.75, "view from the top: current\ntowards you, field anticlockwise", fs=9)
    return save(fig, path)


def twowire(path):
    fig, ax = canvas(4.4, None, (-1.3, 5), (-.5, 4.4))
    for x, s in ((0, "wire 1"), (3, "wire 2")): L(ax, (x, 0), (x, 3.8), c="#B5531C", lw=4); arr(ax, (x, 3), (x, 3.7)); T(ax, x + .3, 3.5, "I", RED, 12); T(ax, x, -.3, s, fs=10)
    [fin(ax, x, y) for x in (1.0, 2.0, 3.9) for y in (.6, 1.5, 2.9)]; V(ax, (2.9, 2.1), (1.6, 2.1), GREEN, 2.4); T(ax, 1.5, 2.42, r"$\vec{F}$", GREEN, 14); T(ax, 4.4, 1.5, r"$\vec{B}$ in", BLUE, 11); dot(ax, (3, 1.1), c=BLUE, r=6); V(ax, (3, 1.0), (3, .3), PURPLE, 1.8, ms=11); T(ax, 3.33, .8, "e", fs=11); T(ax, 3.35, .4, v_, PURPLE, 12)
    return save(fig, path)


def cross(path):
    fig, ax = canvas(3.6, None, (-2.4, 2.5), (-1.5, 2.6)); V(ax, (0, 0), (-1.8, -1.0), RED, 2.4); V(ax, (0, 0), (1.8, -1.0), BLUE, 2.4); V(ax, (0, 0), (0, 2.1), GREEN, 2.4); ang(ax, (0, 0), .6, 209, 331, r"$\theta$", 1.4); T(ax, -2.05, -1.1, v_, RED, 14); T(ax, 2.05, -1.1, B_, BLUE, 14); T(ax, .0, 2.4, r"$\vec{v}\times\vec{B}$", GREEN, 13)
    return save(fig, path)


def ex101(path):
    fig, ax = canvas(W, None, (-1.6, 10.2), (-2.3, 2))
    d = {"x": (1, 0), "-x": (-1, 0), "z": (0, 1), "-z": (0, -1), "y": (.68, .68)}
    for o, vv, bb, t in ((0, "-x", "-z", "(a)"), (4.1, "-z", "y", "(b)"), (8.2, "-x", "x", "(c)")):
        for k in ("x", "y", "z"): V(ax, (o, 0), (o + 1.45 * d[k][0], 1.45 * d[k][1]), INK, 1.2, ms=10); T(ax, o + 1.65 * d[k][0], 1.65 * d[k][1], k, fs=11)
        V(ax, (o, 0), (o + 1.15 * d[vv][0], 1.15 * d[vv][1]), RED, 2.8, z=5); V(ax, (o, 0), (o + .95 * d[bb][0], .95 * d[bb][1]), BLUE, 2.8, z=5); T(ax, o + 1.3 * d[vv][0] + (.3 if vv == "-z" else 0), 1.15 * d[vv][1] + (.32 if vv == "-x" else 0), v_, RED, 13); T(ax, o + {"-z": .32, "y": .3, "x": .75}[bb], {"-z": -.8, "y": .85, "x": -.35}[bb], B_, BLUE, 13); T(ax, o, -2.0, t)
    return save(fig, path)


def circpath(path):
    fig, ax = canvas(4.4, None, (-2.7, 3), (-2.6, 2.7)); [fin(ax, x, y, .11) for x in np.arange(-2.3, 2.5, .92) for y in np.arange(-2.2, 2.4, .88) if abs(np.hypot(x, y) - 1.6) > .2]; t = np.linspace(0, 2 * np.pi, 200); curve(ax, 1.6 * np.cos(t), 1.6 * np.sin(t), PURPLE, 2, arrow=(.35, .85)); dot(ax, (0, 0)); L(ax, (0, 0), (-1.13, 1.13), ls="--", lw=1.2); T(ax, -.4, .75, "R", fs=13, bg="white"); circ(ax, (1.6, 0), .16, fc=RED, ec=RED, z=6); T(ax, 1.6, 0, "+", "white", 10); V(ax, (1.6, .16), (1.6, 1.4), RED, 2.4); T(ax, 1.9, 1.3, v_, RED, 14, bg="white"); V(ax, (1.44, 0), (.5, 0), GREEN, 2.4); T(ax, .8, -.35, Fm, GREEN, 13, bg="white"); T(ax, 2.6, -2.45, r"$\vec{B}$ into paper", BLUE, 10, ha="right", bg="white")
    return save(fig, path)


def cyclo(path):
    fig, ax = canvas(5.4, None, (-4.2, 5), (-3.7, 3.7)); g = .22
    for s in (1, -1): t = np.linspace(0, np.pi, 80); P = [(3.0 * np.cos(a), s * (g + 3.0 * np.sin(a))) for a in t]; poly(ax, P, fc=LG, lw=1.8)
    r0, y, x, up = .45, 0, 0, 1; X, Yv = [0], [0]; cx = 0; pos = 0.0
    # spiral of semicircles whose radius grows at each gap crossing
    pos = -.35; s = 1; R = [.55, .95, 1.27, 1.53, 1.76, 1.96, 2.14, 2.3, 2.45]
    X, Yv = [pos], [0]
    for k, r in enumerate(R):
        c = pos + r if s > 0 else pos - r; a = np.linspace(np.pi, 0, 60) if s > 0 else np.linspace(0, -np.pi, 60); X += list(c + r * np.cos(a)); Yv += list((g if s > 0 else -g) + r * np.sin(a)); pos = X[-1]; s = -s
    X.append(X[-1]); Yv.append(-.9 if s < 0 else .3); L(ax, *zip(X, Yv), c=RED, lw=1.6, z=4)
    for i in range(30, len(X) - 5, 60): V(ax, (X[i], Yv[i]), (X[i + 2], Yv[i + 2]), RED, 1.6, ms=10, z=5)
    dot(ax, (-.35, 0), c=PURPLE, r=6); T(ax, -.75, 0, "P", PURPLE, 11); T(ax, -2.6, 2.6, r"$D_1$", fs=13); T(ax, -2.6, -2.7, r"$D_2$", fs=13); L(ax, (3.0, .5), (4.1, .5)); L(ax, (3.0, -.5), (4.1, -.5)); from pf import ac as _ac
    _ac(ax, (4.1, .5), (4.1, -.5), "") if 0 else None; L(ax, (4.1, .5), (4.1, .3)); L(ax, (4.1, -.5), (4.1, -.3)); circ(ax, (4.1, 0), .32, fc="white"); t = np.linspace(-1, 1, 30); ax.plot(4.1 + .2 * t, .12 * np.sin(np.pi * t), color=INK, lw=1.4, zorder=6); T(ax, 4.25, .85, "high frequency\nAC", fs=9.5)
    T(ax, 3.7, 3.1, "spiral path of ion", RED, 10); T(ax, -3.35, .75, "gap: E accelerates", GREEN, 9.5) if 0 else None; [fout(ax, *p, .1) for p in ((1.3, 2.75), (0, 2.95), (-1.4, 2.7), (1.3, -2.75), (0, -2.98), (-1.4, -2.7))]; T(ax, 3.6, -3.2, r"$\vec{B}$ out of paper", BLUE, 10)
    e = (X[-1], Yv[-1]); return save(fig, path)


def helix(path):
    fig, ax = canvas(5.8, None, (-1.4, 8.4), (-2, 2.4)); t = np.linspace(0, 10 * np.pi, 600); V(ax, (-.6, 0), (7.9, 0), BLUE, 1.6); T(ax, 8.1, .0, B_, BLUE, 14); curve(ax, .88 + .19 * t + .38 * (1 - np.cos(t)), 1.1 * np.sin(t), PURPLE, 2.0, arrow=(.33, .66, .97), z=4); V(ax, (0, 0), (0, 2.0), INK, 1.3); V(ax, (0, 0), (-.9, -.9), INK, 1.3); T(ax, 0, 2.2, "y"); T(ax, -1.05, -1.1, "z"); T(ax, 7.6, -.35, "x"); p = (.88, 0)
    V(ax, p, (1.7, 0), GREEN, 2.4, z=6); V(ax, p, (.88, 1.5), ORANGE, 2.4, z=6); V(ax, p, (1.7, 1.5), RED, 2.4, z=6); T(ax, 1.75, -.38, r"$v_{\parallel}$", GREEN, 12, bg="white"); T(ax, .5, 1.6, r"$v_{\perp}$", ORANGE, 12); T(ax, 1.95, 1.65, v_, RED, 13)
    return save(fig, path)


def wireF(path):
    fig, ax = canvas(5.6, None, (-1.6, 7.2), (-1.9, 2.4)); grid(ax, np.arange(0, 6.1, 1), (-1.4, 1.5), fout); rect(ax, -.4, -.55, 6.6, 1.1, fc="#F6D9C4", lw=1.6); ell(ax, (6.2, 0), .35, 1.1, fc="#EFC4A6"); V(ax, (-.5, 0), (-1.3, 0), RED, 2.4); T(ax, -1.0, .35, "I", RED, 13); dim(ax, (1, .85), (5, .85), "L"); L(ax, (1, -.55), (1, .55), ls="--", lw=1.1); L(ax, (5, -.55), (5, .55), ls="--", lw=1.1); circ(ax, (2.6, -.1), .16, fc=BLUE, ec=BLUE, z=6); T(ax, 2.6, -.1, "–", "white", 11); V(ax, (2.76, -.1), (3.8, -.1), PURPLE, 2.2); T(ax, 4.2, -.1, r"$\vec{v}_d$", PURPLE, 13); V(ax, (2.6, .06), (2.6, 1.6), GREEN, 2.6); T(ax, 2.6, 1.95, Fm, GREEN, 14); T(ax, 6.9, 1.5, r"$\vec{B}$ out", BLUE, 11); T(ax, 5.6, -1.25, "p", fs=10); L(ax, (5.6, -1.1), (5.6, 1.1), ls=":", lw=1.2); T(ax, 5.6, 1.25, "p", fs=10)
    return save(fig, path)


def arbwire(path):
    fig, ax = canvas(4.4, None, (-.4, 6), (-1.6, 3.2)); x = np.linspace(0, 5, 100); y = pchip([0, 1, 2, 3, 4, 5], [0, 1.3, .9, .5, 1.6, 2.6])(x); ax.plot(x, y, color="#B5531C", lw=4.5, zorder=2); [fout(ax, a, b) for a, b in ((.6, 2.3), (2, 2.3), (3.2, 2.3), (1.6, -.9), (4.4, .3), (5.4, 1.0), (.8, -.6))]; i = 58; V(ax, (x[i], y[i]), (x[i + 14], y[i + 14]), RED, 3, z=6); T(ax, 3.75, .55, r"$d\vec{\ell}$", RED, 13); V(ax, (3.05, .5), (3.95, -.7), GREEN, 2.4); T(ax, 4.45, -.8, r"$d\vec{F}_m$", GREEN, 13); arr(ax, (x[88], y[88]), (x[97], y[97])); T(ax, 5.1, 2.9, "I", RED, 13); T(ax, 5.4, 1.45, B_, BLUE, 12)
    return save(fig, path)


def ex102(path):
    fig, ax = canvas(4.8, None, (-1.6, 5.4), (-1.2, 3.4)); grid(ax, np.arange(.5, 4, 1), (-.6, .55, 1.5, 2.5), fout); V(ax, (-1.4, 0), (5, 0), INK, 1.3); V(ax, (0, -.9), (0, 3.1), INK, 1.3, ls="--"); L(ax, (4, -.9), (4, 3), ls="--", lw=1.2); x = np.linspace(0, 4, 50); curve(ax, x, .125 * x**2, PURPLE, 2.4, arrow=(.5, .97)); circ(ax, (-1.1, 0), .15, fc=ORANGE, z=6); V(ax, (-.95, 0), (-.25, 0), RED, 2.4, z=6); T(ax, -.6, .32, v_, RED, 13); T(ax, -1.1, -.35, "q"); dim(ax, (0, -.95), (4, -.95), "L"); dim(ax, (4.35, 0), (4.35, 2), "s"); T(ax, 5.1, -.25, "x"); T(ax, -.2, 3.2, "y"); T(ax, 4.2, 3.2, r"$\vec{B}$ out", BLUE, 10)
    return save(fig, path)


def ex103(path):
    fig, ax = canvas(4.0, None, (-1.2, 4.2), (-1.4, 3.9)); rect(ax, -.6, 1.7, 4, 1.8, fc=LB, ec="none", z=0); grid(ax, np.arange(-.2, 3.4, .85), (2.0, 3.2), fout); L(ax, (1.05, 0), (0, 0), (0, 2.6), (2.8, 2.6), (2.8, 0), (1.75, 0), c="#B5531C", lw=3); circ(ax, (1.4, 0), .36, fc=LY); T(ax, 1.4, 0, "m", fs=12); V(ax, (1.4, -.36), (1.4, -1.1), PURPLE, 2.2); T(ax, 1.8, -1.0, "mg", PURPLE, 12); V(ax, (1.4, 2.65), (1.4, 3.7), GREEN, 2.6); T(ax, 1.95, 3.6, Fm, GREEN, 13); dim(ax, (0, 2.25), (2.8, 2.25), "a"); arr(ax, (2.2, 2.6), (1.7, 2.6)); arr(ax, (0, 1.4), (0, .7), "I", (-.3, 0)); T(ax, 3.55, 2.6, B_, BLUE, 13)
    return save(fig, path)


def motor(path):
    fig, ax = canvas(5.6, None, (-4.4, 4.6), (-2.6, 2.9)); 
    for x, s, c in ((-4.1, "N", "#F2A6A0"), (2.7, "S", "#A9C9EC")): poly(ax, [(x, -1.2), (x + 1.2, -1.2), (x + 1.2, 1.2), (x, 1.2)], fc=c); poly(ax, [(x, 1.2), (x + .5, 1.7), (x + 1.7, 1.7), (x + 1.2, 1.2)], fc=c); T(ax, x + .6, 0, s, "white", 18)
    for y in (-.8, 0, .8): V(ax, (-2.8, y), (2.6, y), GREEN, 1.1, ms=9, z=0)
    a, b, c, d = (-1.7, -.7), (-.7, .9), (1.7, .7), (.7, -.9); 
    L(ax, a, b, c, d, a, c="#B5531C", lw=3.4, z=4); arr(ax, b, a, None); arr(ax, d, c, None); arr(ax, a, d, None); L(ax, (-1.2, -2.0), (1.0, 2.2), ls="--", c=GREY, lw=1.4, z=5); T(ax, 1.5, 2.4, "axis", GREY, 10)
    m1, m2 = (-1.2, .1), (1.2, -.1); V(ax, m1, (-1.2, 1.9), RED, 2.6, z=6); V(ax, m2, (1.2, -1.9), RED, 2.6, z=6); T(ax, -1.2, 2.2, Fm, RED, 13); T(ax, 1.3, -2.25, Fm, RED, 13)
    for s, p in (("a", (-1.95, -.8)), ("b", (-.65, 1.2)), ("c", (1.95, .85)), ("d", (.65, -1.2))): T(ax, *p, s, fs=12)
    T(ax, 0, .3, "I", fs=9) if 0 else None; return save(fig, path)


def coila(path):
    fig, ax = canvas(4.8, None, (-1.9, 6.4), (-2.2, 4.2)); grid(ax, np.arange(-1.2, 6.2, 1.05), (-1.5, -.45, .6, 1.65, 2.7, 3.7), fout, .11); L(ax, (0, 0), (4.2, 0), (4.2, 2.1), (0, 2.1), (0, 0), c="#B5531C", lw=3.2, z=5)
    for p, q, s, o in (((2.1, 2.1), (2.1, 3.6), r"$F_1$", (.4, 0)), ((0, 1.05), (-1.5, 1.05), r"$F_2$", (0, .33)), ((2.1, 0), (2.1, -1.5), r"$F_3$", (.4, 0)), ((4.2, 1.05), (5.7, 1.05), r"$F_4$", (0, .33))): V(ax, p, q, GREEN, 2.4, z=6); T(ax, q[0] + o[0], q[1] + o[1] - (0 if o[1] else 0), s, GREEN, 13, bg="white")
    for s, p in (("a", (-.25, -.25)), ("b", (4.45, -.25)), ("c", (4.45, 2.35)), ("d", (-.25, 2.35))): T(ax, *p, s, RED, 12, bg="white")
    for s, p in (("1", (1.3, 1.85)), ("2", (.25, .75)), ("3", (1.3, .25)), ("4", (3.95, .75))): T(ax, *p, s, fs=10, bg="white")
    # outward forces with B out of the paper need an anticlockwise current
    arr(ax, (3.5, 2.1), (2.9, 2.1)); arr(ax, (2.9, 0), (3.5, 0)); dim(ax, (0, -1.95), (4.2, -1.95), r"$\ell_1$"); dim(ax, (5.05, 0), (5.05, 2.1), r"$\ell_2$", bg="white"); T(ax, 3.2, 1.75, "I", RED, 12, bg="white")
    return save(fig, path)


def coilb(path):
    fig, ax = canvas(5.0, None, (-3.4, 3.9), (-2.9, 3.1)); [V(ax, (-3.1, y), (3.4, y), GREEN, 1.1, ms=9, z=0) for y in np.arange(-2.2, 2.4, .73)]; T(ax, 3.65, 2.2, B_, GREEN, 13); th = 35; n = np.array(pt((0, 0), 1, th)); u = np.array(pt((0, 0), 1, th + 90)); P, Q = 1.7 * u, -1.7 * u; L(ax, P, Q, c="#B5531C", lw=5, z=4); fout(ax, *P, .22, RED); fin(ax, *Q, .22, RED); V(ax, (0, 0), 1.7 * n, PURPLE, 2.4, z=5); T(ax, *(1.95 * n), r"$\vec{\mu},\ \hat{n}$", PURPLE, 13, bg="white"); L(ax, (0, 0), (1.6, 0), ls="--", lw=1.1); ang(ax, (0, 0), .75, 0, th, r"$\theta$", 1.35)
    V(ax, P + [0, .22], P + [0, 1.35], RED, 2.6); V(ax, Q - [0, .22], Q - [0, 1.35], RED, 2.6); T(ax, P[0] - .45, P[1] + 1.2, r"$\vec{F}$", RED, 14); T(ax, Q[0] + .5, Q[1] - 1.2, r"$\vec{F}$", RED, 14); t = np.radians(np.linspace(118, 75, 20)); curve(ax, 2.5 * np.cos(t), 2.3 * np.sin(t), BLUE, 1.8, arrow=.95); T(ax, .75, 2.65, "rotation", BLUE, 10); T(ax, -.95, .1, r"$\ell_2$", fs=13, bg="white")
    return save(fig, path)


def galvf(path):
    fig, ax = canvas(5.0, None, (-3.8, 4.2), (-3.6, 4.4)); hatch(ax, (-.6, 4.0), (.6, 4.0), 1, 8); L(ax, (0, 4.0), (0, 1.7), lw=1.4); circ(ax, (0, 2.7), .34, fc=LB, z=4); T(ax, 0, 2.7, "M", fs=9)
    for x, s, c in ((-3.4, "N", "#F2A6A0"), (1.5, "S", "#A9C9EC")): rect(ax, x, -1.2, 1.9, 2.4, fc=c); T(ax, x + .95, 0, s, "white", 20)
    rect(ax, -.62, -.95, 1.24, 1.9, fc=LGR, lw=1.4, z=3); [rect(ax, -1.0 + .09 * i, -1.5 + .09 * i, 2.0 - .18 * i, 3.0 - .18 * i, fc="none", ec="#B5531C", lw=1.6, z=4) for i in range(3)]; T(ax, 0, 0, "iron\ncore", fs=9.5); L(ax, (0, 1.5), (0, 1.75)); y = np.linspace(-1.5, -2.9, 200); ax.plot(.18 * np.sin((y + 1.5) * 2 * np.pi * 5 / 1.4), y, color=INK, lw=1.5); L(ax, (-.3, -2.95), (.3, -2.95), lw=2)
    for s, p, q in (("suspension wire", (2.2, 3.5), (.05, 3.4)), ("mirror", (1.8, 2.7), (.35, 2.7)), ("moving coil", (-2.4, 2.2), (-.8, 1.45)), ("spring (gives\nthe restoring torque)", (2.4, -2.6), (.22, -2.3))): T(ax, *p, s, fs=9.5); L(ax, (p[0] + (-1.0 if p[0] > 0 else .8) * (1.2 if len(s) > 14 else .55 if s == "mirror" else 1), p[1] - (.18 if s == "moving coil" else 0)), q, lw=.9, c=GREY)
    return save(fig, path)


def umin(path):
    fig, ax = canvas(5.0, None, (-.8, 7.6), (-1.2, 2.6))
    for o, s, t in ((.6, 1, "(i) parallel: U = –µB\nminimum, stable"), (4.8, -1, "(ii) antiparallel: U = +µB\nmaximum, unstable")): V(ax, (o, 1 - .75 * s), (o, 1 + .75 * s), PURPLE, 3); V(ax, (o + 1, 0), (o + 1, 2.2), GREEN, 2.2); T(ax, o - .35, 1, r"$\vec{\mu}$", PURPLE, 14); T(ax, o + 1.35, 1.2, B_, GREEN, 14); T(ax, o + .5, -.75, t, fs=10)
    return save(fig, path)


def biot(path):
    fig, ax = canvas(4.6, None, (-.6, 6), (-.6, 3.4)); x = np.linspace(0, 3.4, 80); y = pchip([0, 1, 2, 3, 3.4], [0, .45, 1.1, 2.4, 3.1])(x); ax.plot(x, y, color="#B5531C", lw=5, zorder=2); i = 44; p = np.array((x[i], y[i])); q = np.array((x[i + 9], y[i + 9])); u = (q - p) / np.hypot(*(q - p)); V(ax, p, p + 1.15 * u, RED, 3, z=6); T(ax, 2.35, 2.5, r"$d\vec{\ell}$", RED, 14); P = np.array((5.0, 1.0)); V(ax, p, P - (.2, 0), BLUE, 2.0); T(ax, 3.7, .85, r"$\vec{r}$", BLUE, 14); fin(ax, *P, .17); T(ax, 5.0, .55, "P"); T(ax, 5.3, 1.4, r"$d\vec{B}$ (into paper)", BLUE, 11); a = np.degrees(np.arctan2(*(u[::-1]))); ang(ax, p, .75, np.degrees(np.arctan2(*((P - p)[::-1]))), a, r"$\theta$", 1.3); arr(ax, (x[12], y[12]), (x[20], y[20])); T(ax, .7, .85, "I", RED, 13)
    return save(fig, path)


def longwire(path):
    fig, ax = canvas(4.2, None, (-1.6, 4.2), (-1.7, 4.2)); L(ax, (0, -1.5), (0, 4), c="#B5531C", lw=5, z=2); P = np.array((3., 0)); e = np.array((0, 2.2)); V(ax, e - (0, .25), e + (0, .75), RED, 3.2, z=6); T(ax, -.5, 2.5, r"$I\,d\vec{\ell}$", RED, 13); V(ax, e, P - (.13, -.1), BLUE, 2); T(ax, 1.75, 1.35, r"$\vec{r}$", BLUE, 14); dim(ax, (0, 0), (2.8, 0), "R"); fin(ax, *P, .17); T(ax, 3.45, .05, "P"); T(ax, 3.1, -.5, r"$d\vec{B}$ in", BLUE, 11); ang(ax, e, .6, -36, 90, r"$\theta$", 1.35); dim(ax, (-.45, 0), (-.45, 2.1), r"$\ell$"); arr(ax, (0, -1), (0, -.4), "I", (.3, 0))
    return save(fig, path)


def parallel(path):
    fig, ax = canvas(4.8, None, (-.6, 6.9), (-.9, 3.4))
    for o, s, t in ((0, 1, "parallel: attract"), (4, -1, "antiparallel: repel")):
        for x, k, n in ((o, 1, r"$I_1$"), (o + 1.6, s, r"$I_2$")): L(ax, (x, 0), (x, 3), c="#B5531C", lw=4); arr(ax, (x, 2.4 if k > 0 else 2.9), (x, 2.9 if k > 0 else 2.4)); T(ax, x, 3.2, n, RED, 12)
        dim(ax, (o + .08, .4), (o + 1.52, .4), "d"); d = 1 if s > 0 else -1; V(ax, (o, 1.4), (o + .62 * d, 1.4), GREEN, 2.4); V(ax, (o + 1.6, 1.4), (o + 1.6 - .62 * d, 1.4), GREEN, 2.4); T(ax, o + .35 * d, 1.75, r"$F_{12}$", GREEN, 11); T(ax, o + 1.6 - .35 * d + (.05 if d > 0 else 0), 1.75 if s < 0 else 1.05, r"$F_{21}$", GREEN, 11); T(ax, o + .8, -.55, t, fs=10)
    return save(fig, path)


def arc(path):
    fig, ax = canvas(3.6, None, (-2.6, 2.8), (-.6, 3.6)); a1, a2 = 50, 130; t = np.linspace(a2, a1, 60); X = 2.8 * np.cos(np.radians(t)); Yv = 2.8 * np.sin(np.radians(t)); ax.plot(X, Yv, color="#B5531C", lw=4.5); L(ax, (0, 0), (X[0], Yv[0]), ls="--", lw=1.2); L(ax, (0, 0), (X[-1], Yv[-1]), ls="--", lw=1.2); ang(ax, (0, 0), .6, a1, a2, r"$\theta$", 1.4); V(ax, (X[8], Yv[8]), (X[20], Yv[20]), RED, 3, z=6); T(ax, -1.25, 3.0, r"$d\vec{\ell}$", RED, 13); T(ax, -1.2, 1.0, "r", fs=13); arr(ax, (X[38], Yv[38]), (X[46], Yv[46])); T(ax, 1.05, 3.05, "I", RED, 13); T(ax, -2.05, 2.05, "A"); T(ax, 2.05, 2.05, "B"); fin(ax, 0, 0, .16); T(ax, .4, -.2, "O"); T(ax, 1.3, .25, r"$\vec{B}$ into paper", BLUE, 10)
    return save(fig, path)


def ex105(path):
    fig, ax = canvas(5.0, None, (-4, 4), (-.8, 2.2)); t = np.linspace(180, 0, 60); X = 1.5 * np.cos(np.radians(t)); Yv = 1.5 * np.sin(np.radians(t)); L(ax, (-3.6, 0), (-1.5, 0), c="#B5531C", lw=3.4); L(ax, (1.5, 0), (3.6, 0), c="#B5531C", lw=3.4); ax.plot(X, Yv, color="#B5531C", lw=3.4); arr(ax, (-3.0, 0), (-2.2, 0), "I"); arr(ax, (2.2, 0), (3.0, 0), "I"); arr(ax, (X[27], Yv[27]), (X[33], Yv[33])); V(ax, (0, 0), pt((0, 0), 1.45, 50), INK, 1.4); T(ax, .3, .8, "R", fs=12); dot(ax, (0, 0)); T(ax, 0, -.35, "O"); T(ax, -2.6, -.45, "(i)"); T(ax, 0, 1.9, "(ii)"); T(ax, 2.6, -.45, "(iii)")
    return save(fig, path)


def axial(path):
    fig, ax = canvas(4.8, None, (-3.4, 4.2), (-1.7, 5.2)); t = np.linspace(0, 2 * np.pi, 200); ax.plot(2.3 * np.cos(t), .75 * np.sin(t), color="#B5531C", lw=3.4, zorder=3); curve(ax, 2.3 * np.cos(t[130:160]), .75 * np.sin(t[130:160]), RED, 2.4, arrow=.9, z=5); T(ax, .3, -1.1, "I", RED, 13); V(ax, (0, 0), (0, 4.9), INK, 1.3); T(ax, .3, 4.9, "z"); V(ax, (0, 0), (3.6, -.6), INK, 1.2); T(ax, 3.8, -.7, "y"); V(ax, (0, 0), (-2.3, -1.4), INK, 1.2); T(ax, -2.5, -1.45, "x"); P = np.array((0, 3.2)); e = np.array((2.26, -.13)); dot(ax, P, (0, 0)); T(ax, -.35, 3.2, "P"); T(ax, -.3, .15, "O"); V(ax, e, P + .06 * (e - P), BLUE, 1.8); T(ax, 1.55, 1.6, r"$\vec{r}$", BLUE, 14); T(ax, 1.15, .15, "R", fs=12); T(ax, -.3, 1.7, "z", fs=12); V(ax, (2.3, -.1), (2.12, .42), RED, 3, z=6); T(ax, 2.75, .2, r"$d\vec{\ell}$", RED, 13); 
    d = np.array((3.33, 2.26)); d = d / np.hypot(*d) * 1.6; V(ax, P, P + d, GREEN, 2.4); T(ax, *(P + d + (.35, .1)), r"$d\vec{B}$", GREEN, 13); V(ax, P, P + (d[0], 0), PURPLE, 1.8); V(ax, P, P + (0, d[1]), PURPLE, 2.2); L(ax, P + d, P + (d[0], 0), ls=":", lw=1.1); L(ax, P + d, P + (0, d[1]), ls=":", lw=1.1); T(ax, 1.75, 2.9, r"$dB_{\perp}$", PURPLE, 12); T(ax, -.5, 4.05, r"$dB_z$", PURPLE, 12); ang(ax, P, .5, 34, 90, r"$\theta$", 1.45); ang(ax, e, .5, 124, 177, r"$\theta$", 1.5)
    return save(fig, path)


def _psi(X, Z, loops, R=1.0):
    """stream function rho*A_phi of coaxial loops at heights z0 (signed rho = X)"""
    ph = np.linspace(0, np.pi, 160); dp = ph[1] - ph[0]; r = np.abs(X); S = np.zeros_like(X)
    for z0 in loops:
        for p in ph: S += R * np.cos(p) / np.sqrt(r**2 + R**2 + (Z - z0)**2 - 2 * r * R * np.cos(p) + 2e-3) * dp
    return r * S


def loopline(path):
    fig, ax = canvas(5.2, None, (-3.4, 3.4), (-2.6, 2.6)); X, Z = np.meshgrid(np.linspace(-3.4, 3.4, 300), np.linspace(-2.6, 2.6, 240)); S = _psi(X, Z, [0]); ax.contour(X, Z, S, levels=[.02, .08, .19, .36, .62, 1.0, 1.6], colors=BLUE, linewidths=1.6, linestyles="solid"); V(ax, (0, -2.5), (0, 2.5), BLUE, 1.8)
    for x in (-.32, .32, -.58, .58): V(ax, (x, -.12), (x, .2), BLUE, 1.6, ms=10)
    for x in (-1.85, 1.85): V(ax, (x, .2), (x, -.15), BLUE, 1.6, ms=10)
    t = np.linspace(0, 2 * np.pi, 100); ax.plot(np.cos(t), .17 * np.sin(t), color="#B5531C", lw=3.2, zorder=5); fout(ax, -1, 0, .14, RED) if 0 else None; V(ax, (-.1, -.17), (.14, -.17), RED, 2.2, ms=14, z=6); T(ax, .45, -.42, "I", RED, 13, bg="white"); T(ax, .4, 2.3, "N face", RED, 11, bg="white"); T(ax, .4, -2.3, "S face", GREEN, 11, bg="white")
    return save(fig, path)


def amploop(path):
    fig, ax = canvas(4.8, None, (-3.4, 4), (-2.4, 2.5)); t = np.linspace(0, 2 * np.pi, 200); x = 2.1 * np.cos(t) + .15 * np.cos(2 * t); y = 1.6 * np.sin(t) + .1 * np.sin(3 * t); curve(ax, x, y, PURPLE, 2.4, arrow=(.33, .7)); fout(ax, -.7, .5, .2, RED); fout(ax, .3, .7, .2, RED); fin(ax, .4, -.6, .2, GREEN); fin(ax, -2.9, 1.2, .2, GREEN); T(ax, -.35, .2, r"$I_1$", RED, 12); T(ax, .72, .8, r"$I_2$", RED, 12); T(ax, .85, -.65, r"$I_3$", GREEN, 12); T(ax, -2.9, 1.65, r"$I_4$", GREEN, 12); i = 192; p = np.array((x[i], y[i])); u = np.array((x[i + 3] - x[i], y[i + 3] - y[i])); u = u / np.hypot(*u); V(ax, p, p + 1.1 * u, INK, 2.2); T(ax, 2.6, 1.15, r"$d\vec{\ell}$", fs=13); a = np.degrees(np.arctan2(u[1], u[0])) - 45; q = p + 1.4 * np.array((np.cos(np.radians(a)), np.sin(np.radians(a)))); V(ax, p, q, BLUE, 2.2); T(ax, q[0] + .3, q[1], B_, BLUE, 13); ang(ax, p, .55, a, a + 45, r"$\theta$", 1.45); T(ax, 0, -2.15, "Amperian loop, traced anticlockwise", PURPLE, 10)
    return save(fig, path)


def ampwire(path):
    fig, ax = canvas(4.2, None, (-3, 3.4), (-2, 2.8)); L(ax, (0, -1.8), (0, 2.5), c="#B5531C", lw=4.5, z=3); arr(ax, (0, 1.7), (0, 2.3), "I", (.3, 0)); t = np.linspace(0, 2 * np.pi, 200); curve(ax, 2.1 * np.cos(t), .8 * np.sin(t), BLUE, 2.2, arrow=(.75, .3), z=4); i, j = 170, 184; O = (0, 0); L(ax, O, (2.1 * np.cos(t[i]), .8 * np.sin(t[i])), ls="--", lw=1.2, z=5); L(ax, O, (2.1 * np.cos(t[j]), .8 * np.sin(t[j])), ls="--", lw=1.2, z=5); T(ax, .75, -.65, "r", fs=13); T(ax, 1.0, -.22, r"$d\theta$", fs=11); p = np.array((2.1 * np.cos(t[j]), .8 * np.sin(t[j]))); V(ax, p, p + (.65, .85), BLUE, 2.4, z=6); T(ax, 2.95, .75, r"$\vec{B},\ d\vec{\ell}$", BLUE, 13); T(ax, -2.0, -1.3, "Amperian loop", BLUE, 10)
    return save(fig, path)


def coax(path):
    fig, ax = canvas(3.8, None, (-2.6, 3.2), (-2.6, 2.6)); ring = lambda r, **k: circ(ax, (0, 0), r, **k); ring(2.1, fc="#F3D3BC", lw=1.6, z=1); ring(1.8, fc="white", lw=1.6, z=1); ring(.55, fc="#E8B08C", lw=1.6, z=2); fout(ax, 0, 0, .18, RED); [fin(ax, *pt((0, 0), 1.95, a), .12, GREEN) for a in (60, 150, 240, 330)]; ring(1.2, fc="none", ec=BLUE, ls="--", lw=1.6, z=3); ring(2.45, fc="none", ec=GREY, ls="--", lw=1.4, z=3); V(ax, (0, 0), pt((0, 0), .55, 135), INK, 1.3, ms=9, z=5); T(ax, -.62, .72, "a", fs=11); V(ax, (0, 0), (0, -1.8), INK, 1.3, ms=9, z=5); T(ax, .2, -1.5, "b", fs=11); V(ax, (0, 0), (1.2, 0), BLUE, 1.5, ms=9, z=5); T(ax, .9, .25, "r", BLUE, 12)
    return save(fig, path)


def solen(path):
    fig, ax = canvas(5.8, None, (-4.2, 4.2), (-2.6, 2.6)); X, Z = np.meshgrid(np.linspace(-2.6, 2.6, 220), np.linspace(-4.2, 4.2, 330)); lo = np.linspace(-2.1, 2.1, 9); S = _psi(X, Z, lo); ax.contour(Z, X, S, levels=[.12, .5, 1.1, 1.9, 2.8], colors=BLUE, linewidths=1.5, linestyles="solid"); V(ax, (-4.1, 0), (4.1, 0), BLUE, 1.8)
    for z in lo: fout(ax, z, 1.0, .15, RED); fin(ax, z, -1.0, .15, GREEN)
    for y in (-.3, .3, .62, -.62): V(ax, (.25, y), (-.05, y), BLUE, 1.6, ms=10) if 0 else V(ax, (-.05, y), (.25, y), BLUE, 1.6, ms=10)
    return save(fig, path)


def solamp(path):
    fig, ax = canvas(5.8, None, (-.6, 9.4), (-1.0, 4.2)); rect(ax, 0, 1.6, 8.6, .3, fc=LY, lw=1.2); rect(ax, 0, -.4, 8.6, .3, fc=LY, lw=1.2); [ax.plot([x], [1.75], "o", color=RED, ms=3.6, zorder=5) for x in np.arange(.2, 8.6, .4)]; [T(ax, x, -.26, "×", GREEN, 10) for x in np.arange(.2, 8.6, .4)]; [V(ax, (-.3, y), (9.0, y), BLUE, 1.3, ms=10, z=1) for y in (.15, .5, .85, 1.2)]; T(ax, 1.0, .68, B_, BLUE, 13, bg="white")
    a, b, c, d = (2.6, .68), (6.0, .68), (6.0, 3.3), (2.6, 3.3); L(ax, a, b, c, d, a, c=PURPLE, lw=2.4, z=6); 
    for p, q in ((a, b), (b, c), (c, d), (d, a)): arr(ax, p, q, c=PURPLE, at=.62)
    for s, p in (("a", (2.35, .42)), ("b", (6.25, .42)), ("c", (6.25, 3.4)), ("d", (2.35, 3.4))): T(ax, *p, s, PURPLE, 12, bg="white" if s in "ab" else None)
    dim(ax, (2.6, 3.75), (6, 3.75), "L"); T(ax, 7.9, 2.9, "outside: B = 0", fs=10); T(ax, 7.6, 2.25, "current out of paper", RED, 9.5); T(ax, 7.6, -.75, "current into paper", GREEN, 9.5)
    return save(fig, path)


def toroid(path):
    fig, ax = canvas(4.4, None, (-3.2, 3.2), (-3.2, 3.2)); circ(ax, (0, 0), 2.6, fc=LY, lw=1.6, z=1); circ(ax, (0, 0), 1.4, fc="white", lw=1.6, z=1)
    for a in range(0, 360, 20): fout(ax, *pt((0, 0), 2.82, a), .14, RED); fin(ax, *pt((0, 0), 1.18, a), .11, GREEN)
    t = np.linspace(2 * np.pi, 0, 200); [curve(ax, r * np.cos(t), r * np.sin(t), BLUE, w, ls=l, arrow=(.2, .7)) for r, w, l in ((1.65, 1.1, "-"), (2.0, 2.2, "--"), (2.35, 1.1, "-"))]; V(ax, (0, 0), pt((0, 0), 2.0, 40), INK, 1.4, z=6); T(ax, .55, .8, "R", fs=13, bg="white"); dot(ax, (0, 0)); T(ax, -.35, -.35, B_, BLUE, 13) if 0 else None
    return save(fig, path)


def q1ii(path):
    fig, ax = canvas(5.6, None, (-.6, 9.2), (-1.4, 2.8))
    for o, s in ((0, "a"), (5, "b")):
        x = np.linspace(0, 3.8, 80); y = pchip([0, 1, 2, 3, 3.8], [.2, .45, 1.1, 1.95, 2.4])(x) + (0 if s == "a" else .25); c = (o + 1.9, .75) if s == "a" else (o + 2.6, 0); r = 1.0; t = np.linspace(0, 2 * np.pi, 200) + np.radians(30); t = t if s == "a" else t[::-1]; X = c[0] + r * np.cos(t); Yv = c[1] + r * np.sin(t); curve(ax, X, Yv, PURPLE, 2, arrow=.32 if s == "a" else .55, z=2)
        ax.plot(o + x, y, color="white", lw=8, zorder=3); ax.plot(o + x, y, color="#B5531C", lw=4, zorder=4)
        if s == "a": k = np.linspace(8, 80, 40); X2 = c[0] + np.cos(np.radians(k)); w = k[8:-8]; ax.plot(c[0] + np.cos(np.radians(w)), c[1] + np.sin(np.radians(w)), color="white", lw=5, zorder=5); ax.plot(X2, c[1] + np.sin(np.radians(k)), color=PURPLE, lw=2, zorder=6)
        arr(ax, (o + .1, y[2]), (o + .7, y[14]), "I", (-.05, .35)); T(ax, o + 3.6, .6 if s == "a" else .9, f"({s})")
    return save(fig, path)


def q6(path):
    fig, ax = canvas(3.4, None, (-1.0, 3.6), (-.4, 4.6)); L(ax, (0, 0), (0, 1.2), (.9, 1.2), (.9, 3), (0, 3), (0, 4.2), c="#B5531C", lw=3.4); L(ax, (2.0, 0), (2.0, 4.2), c="#B5531C", lw=3.4); arr(ax, (0, 3.4), (0, 4), "I", (-.3, 0)); arr(ax, (2, 4), (2, 3.4), "I", (.3, 0)); T(ax, .6, 1.4, "A"); T(ax, .6, 2.8, "B"); T(ax, 0, 4.4, "1"); T(ax, 2, 4.4, "2"); dim(ax, (.95, 2.4), (1.95, 2.4), "d"); V(ax, (.9, 1.9), (-.4, 1.9), GREEN, 2.6); T(ax, -.5, 2.25, r"$\vec{F}$", GREEN, 13); fin(ax, 1.4, 1.5); T(ax, 1.4, 1.1, B_, BLUE, 12); dim(ax, (2.6, 1.2), (2.6, 3), "S")
    return save(fig, path)


def q18(path):
    fig, ax = canvas(3.6, None, (-2.6, 2.8), (-2.2, 2.3)); t = np.radians(np.linspace(225, -45, 150)); X, Yv = 1.8 * np.cos(t), 1.8 * np.sin(t); curve(ax, X, Yv, "#B5531C", 3.4); L(ax, (X[0], Yv[0]), (X[-1], Yv[-1]), c="#B5531C", lw=3.4); arr(ax, (X[72], Yv[72]), (X[78], Yv[78]), "I", (0, .32)); arr(ax, (.6, Yv[0]), (-.4, Yv[0])); L(ax, (0, 0), (X[0], Yv[0]), ls="--", lw=1.2); L(ax, (0, 0), (X[-1], Yv[-1]), ls="--", lw=1.2); L(ax, (0, 0), (0, Yv[0]), ls=":", lw=1.4); ang(ax, (0, 0), .4, 225, 315, None); T(ax, .38, -.62, "90°", fs=9.5); T(ax, -.85, -.5, "R", fs=12); T(ax, .42, -1.02, r"$R/\sqrt{2}$", fs=10); dot(ax, (0, 0)); T(ax, .3, .2, "P"); T(ax, 2.35, .3, "270°", fs=10)
    return save(fig, path)


def q19(path):
    fig, ax = canvas(4.2, None, (-2.8, 3.6), (-.9, 3.6)); a = 48; h = 2 * np.tan(np.radians(a)); P = np.array((0, h)); L(ax, (-2, 0), P, ls="--", lw=1.3); L(ax, (2, 0), P, ls="--", lw=1.3); L(ax, (-2, 0), (2, 0), lw=1.2); fin(ax, -2, 0, .2, RED); fin(ax, 2, 0, .2, RED); dim(ax, (-2, -.5), (2, -.5), "R"); ang(ax, (-2, 0), .6, 0, a, r"$\theta$", 1.4); ang(ax, (2, 0), .6, 180 - a, 180, r"$\theta$", 1.4); dot(ax, P); T(ax, -.35, h + .15, "P")
    for g, s in ((a - 90, r"$B_1$"), (90 - a, r"$B_2$")): q = np.array(pt(P, 1.3, g)); V(ax, P, q, BLUE, 2.2); T(ax, *np.array(pt(P, 1.6, g)), s, BLUE, 12)
    V(ax, P, P + (2 * 1.3 * np.sin(np.radians(a)), 0), GREEN, 2.6); T(ax, 2.35, h, B_, GREEN, 14); T(ax, -1.35, 1.35, "r", fs=12)
    return save(fig, path)


def q20(path):
    fig, ax = canvas(4.6, None, (-1.6, 6), (-1.5, 1.7)); rect(ax, 0, -1.2, 5, 2.4, fc="#F3D3BC", lw=0, ec="none"); L(ax, (0, 1.2), (5, 1.2)); L(ax, (0, -1.2), (5, -1.2)); ell(ax, (5, 0), .9, 2.4, fc="#F3D3BC"); ell(ax, (0, 0), .9, 2.4, fc="#FBEDE2"); ell(ax, (0, 0), .45, 1.2, fc="none", ec=BLUE, ls="--"); L(ax, (0, 0), (.22, 1.05), lw=1.3); T(ax, -.08, .85, "a", fs=11); L(ax, (0, 0), (0, -.6), lw=1.3, c=BLUE); T(ax, -.75, -.3, "r", BLUE, 12); L(ax, (-.65, -.3), (-.05, -.35), lw=.9, c=BLUE); V(ax, (1.6, 0), (3.6, 0), RED, 2.4); T(ax, 2.6, .35, "I", RED, 13)
    return save(fig, path)


ALL = dict(trywires=trywires, thumb=thumb, twowire=twowire, cross=cross, ex101=ex101, circpath=circpath, cyclo=cyclo, helix=helix, wireF=wireF, arbwire=arbwire, ex102=ex102, ex103=ex103, motor=motor, coila=coila, coilb=coilb, galvf=galvf, umin=umin, biot=biot, longwire=longwire, parallel=parallel, arc=arc, ex105=ex105, axial=axial, loopline=loopline, amploop=amploop, ampwire=ampwire, coax=coax, solen=solen, solamp=solamp, toroid=toroid, q1ii=q1ii, q6=q6, q18=q18, q19=q19, q20=q20)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
