"""Diagrams for Notes - Physics XI, Ch 5 Gravitation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np11_04_figs import man
W = 7.2
def ellpts(c, a, b, n=200): t = np.linspace(0, 2 * np.pi, n); return c[0] + a * np.cos(t), c[1] + b * np.sin(t)
def conic(F0, r0, e, peri=True, lim=6.5, n=400):
    """curve with focus F0; projection point directly above F0 at distance r0"""
    t = np.linspace(-np.pi, np.pi, n); s = 1 if peri else -1; d = 1 + s * e * np.cos(t); r = np.where(d > .02, r0 * (1 + s * e) / np.where(d > .02, d, 1), np.nan); r[r > lim] = np.nan
    return F0[0] + r * np.sin(t), F0[1] + r * np.cos(t)


def orbit(path):
    fig, ax = canvas(W, None, (0, 13), (-1.5, 4.6)); c = np.array([3.4, 2.0]); a, b = 2.6, 1.75; f = (a * a - b * b)**.5; curve(ax, *ellpts(c, a, b), BLUE, 2.4); L(ax, c - (3.0, 0), c + (3.0, 0), c=GREY, lw=1.2); L(ax, c - (0, 2.0), c + (0, 2.0), c=GREY, lw=1.2)
    circ(ax, c - (f, 0), .2, fc=ORANGE, z=5); dot(ax, c + (f, 0), c, c - (a, 0), c + (a, 0), c + (0, b), c - (0, b)); 
    for p, s, d in ((c - (f, 0), "S (Sun)", (.15, -.42)), (c + (f, 0), "S′", (0, -.32)), (c, "O", (.22, -.28)), (c - (a, 0), "P", (-.25, .25)), (c + (a, 0), "A", (.25, .25)), (c + (0, b), "M", (.28, .22)), (c - (0, b), "N", (.28, -.2))): T(ax, *(p + d), s)
    dim(ax, (c[0] - a, -.35), (c[0] + a, -.35), "2a"); dim(ax, (6.65, c[1] - b), (6.65, c[1] + b), "2b"); T(ax, 3.4, -1.1, "(a) P: perihelion   A: aphelion", fs=10.5)
    c = np.array([10.0, 2.0]); curve(ax, *ellpts(c, a, b), BLUE, 1.8, "--"); A, B = c - (f, 0), c + (f, 0); q = c + (a * np.cos(1.0), b * np.sin(1.0)); L(ax, A, q, B, A, c=ORANGE, lw=1.8); dot(ax, A, B, r=7); V(ax, q + (.75, 1.0), q, RED, 5, ms=8); T(ax, q[0] + .95, q[1] + .55, "pencil", RED, 10); T(ax, A[0], A[1] - .32, "pin A"); T(ax, B[0], B[1] - .32, "pin B"); T(ax, 9.1, 3.05, "thread", ORANGE, 10); T(ax, 10.0, -1.1, "(b) Drawing an ellipse: QA + QB constant", fs=10.5); T(ax, q[0] - .05, q[1] + .3, "Q"); return save(fig, path)


def areas(path):
    fig, ax = canvas(6.4, None, (-4.3, 4.6), (-3.1, 3.2)); a, e = 3.6, .62; b = a * (1 - e * e)**.5; c = np.array([0., 0.]); S = np.array([-a * e, 0]); curve(ax, *ellpts(c, a, b), BLUE, 2.4)
    def E_(M):
        E = M
        for _ in range(60): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
        return E
    pos = lambda M: np.array([-a * np.cos(E_(M)), b * np.sin(E_(M))]); dM = .42
    for M0, lab, off in ((-dM / 2, "", 0), (np.pi - dM / 2, "", 0)):
        P = [pos(m) for m in np.linspace(M0, M0 + dM, 30)]; poly(ax, [S] + P, fc=LY); 
    # sanity: equal areas
    ar = lambda M0: .5 * abs(sum((lambda p, q: (p[0] - S[0]) * (q[1] - S[1]) - (q[0] - S[0]) * (p[1] - S[1]))(pos(m), pos(m + dM / 400)) for m in np.linspace(M0, M0 + dM, 400, endpoint=False))); assert abs(ar(-dM / 2) / ar(np.pi - dM / 2) - 1) < 1e-3
    circ(ax, S, .22, fc=ORANGE, z=6); T(ax, S[0] + .1, S[1] - .55, "Sun S"); p = pos(np.pi + dM / 2); q = pos(np.pi - dM / 2); circ(ax, q, .13, fc=GREEN, z=6); T(ax, q[0] + .45, q[1] + .1, "P"); T(ax, 1.2, .02, "area A", fs=10.5); T(ax, -4.0, .75, "", fs=10); V(ax, (-3.75, 1.7), (-3.1, 2.35) if False else (-3.2, 2.2), RED, 0.01, ms=1) if False else None
    T(ax, -3.35, -2.35, "near the Sun:\nfaster", RED, 10.5); T(ax, 3.75, 2.2, "far from the Sun:\nslower", GREEN, 10.5); T(ax, -3.05, .95 - .5 + .35, "A", fs=10.5); V(ax, q, q + np.array([-.35, .95]), RED, 2.2); T(ax, q[0] - .65, q[1] + .75, "v", RED); T(ax, 1.6, .5, r"$\vec{r}$", fs=14); return save(fig, path)


def moon(path):
    fig, ax = canvas(W, None, (0, 12), (-.5, 4.3)); E = np.array([2.6, 2.0]); circ(ax, E, .75, fc=LB); T(ax, *E, "Earth", fs=10.5); t = np.radians(np.linspace(-62, 50, 80)); curve(ax, E[0] + 6.2 * np.cos(t * .33), E[1] + 6.2 * np.sin(t * .33), GREY, 1.5, "--"); M = E + (6.2, 0); circ(ax, M, .24, fc="#DDD", z=5); V(ax, M, M - (1.5, 0), RED, 2.6); T(ax, 7.4, 2.35, "a = 0.0027 m/s²", RED, 10.5); V(ax, M, M + (0, 1.5), GREEN, 2.4); T(ax, 9.15, 3.3, "v", GREEN); T(ax, 9.45, 1.75, "Moon"); circ(ax, (2.6, 3.35), .14, fc=RED); V(ax, (2.6, 3.2), (2.6, 2.8), RED, 2.4); T(ax, 3.95, 3.45, "object: 9.8 m/s²", RED, 10.5); dim(ax, (2.6, .75), (8.8, .75), "60 R"); dim(ax, (1.85, 0.75), (2.6, 0.75), "R"); L(ax, (8.8, 1.7), (8.8, .6), ls=":", c=GREY); L(ax, (2.6, 1.2), (2.6, .6), ls=":", c=GREY); T(ax, 6, -.2, "distance 60 times → acceleration 1/3600", fs=10.5); return save(fig, path)


def vecs(path):
    fig, ax = canvas(W, None, (0, 12), (-1.2, 4.3)); O = np.array([1.7, .6]); V(ax, O, O + (3.8, 0), GREY, 1.3); V(ax, O, O + (0, 3.4), GREY, 1.3); V(ax, O, O - (1.2, .8), GREY, 1.3); T(ax, 5.6, .35, "y"); T(ax, 1.45, 3.95, "z"); T(ax, .35, -.35, "x"); T(ax, 1.95, .35, "O"); a, b = O + (1.0, 2.6), O + (3.6, 1.5)
    V(ax, O, a, BLUE, 2.2); V(ax, O, b, BLUE, 2.2); V(ax, a, b, GREEN, 2.2); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]]) * .2; V(ax, a + n + .1 * u, a + n + 1.0 * u, RED, 2.6); V(ax, b + n - .1 * u, b + n - 1.0 * u, RED, 2.6); circ(ax, a, .14, fc=ORANGE, z=6); circ(ax, b, .17, fc=ORANGE, z=6); T(ax, a[0] - .4, a[1] + .15, "m₁"); T(ax, b[0] + .4, b[1], "m₂"); T(ax, 1.85, 2.0, r"$\vec{r_1}$", BLUE, 14); T(ax, 3.7, 1.15, r"$\vec{r_2}$", BLUE, 14); T(ax, 3.75, 2.2, r"$\vec{r_{21}}$", GREEN, 14); T(ax, 3.45, 3.5, r"$\vec{F_{12}}$", RED, 14); T(ax, 5.15, 2.8, r"$\vec{F_{21}}$", RED, 14); T(ax, 3.0, -.9, "(a) Forces in vector form", fs=10.5)
    c = np.array([9.2, 1.7]); 
    for p, s, l, off, m in (((9.7, 3.7), "m₂", r"$\vec{F_{12}}$", (.45, .0), 1), ((7.0, 1.3), "m₃", r"$\vec{F_{13}}$", (0, .38), 1), ((11.2, .5), "m₄", r"$\vec{F_{14}}$", (.15, .4), 1)): p = np.array(p); circ(ax, p, .15, fc=ORANGE); V(ax, c, c + .62 * (p - c), RED, 2.6); L(ax, c, p, c=GREY, lw=1, ls=":"); T(ax, *(p + (.35 if s != "m₃" else -.05, .1 if s != "m₃" else -.38)), s); T(ax, *(c + .5 * (p - c) + off), l, RED, 14)
    circ(ax, c, .17, fc=BLUE, z=6); T(ax, 9.0, 1.3, "m₁"); T(ax, 9.2, -.9, "(b) Force on m₁ = vector sum", fs=10.5); return save(fig, path)


def shell(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 3.9))
    for x, s in ((1.9, "(a) A at the centre: force 0"), (5.9, "(b) A anywhere inside: force 0")):
        circ(ax, (x, 1.9), 1.5, fc="#DDE6EE"); circ(ax, (x, 1.9), 1.32, fc="white"); A = np.array([x, 1.9]) if x < 3 else np.array([x + .65, 2.2]); T(ax, x, -.65, s, fs=10.5)
        if x < 3:
            for a in (25, 80, 135): V(ax, A, pt(A, .85, a), RED, 1.8); V(ax, A, pt(A, .85, a + 180), RED, 1.8)
        else:
            for a, h, l in ((25, 14, .4), (205, 14, .4)):
                # cones from A meeting the shell
                R = 1.41; P = []
                for d in (a - h, a + h):
                    u = np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]); r = A - (x, 1.9); k = -r @ u + np.sqrt((r @ u)**2 - r @ r + R * R); P.append(A + k * u)
                L(ax, P[0], A, P[1], c=GREY, lw=1); ang0 = [np.degrees(np.arctan2(*(p - (x, 1.9))[::-1])) for p in P]; aa = np.radians(np.linspace(ang0[0], ang0[1] if ang0[1] > ang0[0] else ang0[1] + 360, 30)); curve(ax, x + R * np.cos(aa), 1.9 + R * np.sin(aa), RED, 5)
            T(ax, 7.0, 3.75, "near part: small mass", RED, 10); T(ax, 4.75, .2, "far part:\nlarge mass", RED, 10)
        dot(ax, A, c=BLUE, r=7); T(ax, *(A + ((.05, -.28) if x > 3 else (.28, -.06))), "A", BLUE)
    c = np.array([9.2, 1.9]); circ(ax, c, 1.0, fc="#DDE6EE"); dot(ax, c, r=6); T(ax, 9.1, 1.6, "O"); P = np.array([11.6, 1.9]); L(ax, c, P, ls="--", c=GREY); V(ax, P, P - (1.1, 0), RED, 2.6); dot(ax, P, c=BLUE, r=7); T(ax, 11.6, 2.25, "A", BLUE); T(ax, 9.2, 2.35, "M", fs=11); T(ax, 9.9, -.65, "(c) A outside: as if M is at O", fs=10.5); return save(fig, path)


def exD(path):
    fig, ax = canvas(5.0, None, (-3, 3), (-1.0, 3.3)); A, B, C, D = map(np.array, ((-2.2, 0.), (0, 0.), (2.2, 0.), (0, 2.2))); L(ax, A, C, lw=1.6); L(ax, A, D, C, ls="--", c=GREY); L(ax, B, D, ls="--", c=GREY)
    for p in (A, B, C, D): circ(ax, p, .13, fc=ORANGE, z=6)
    V(ax, D, D + .33 * (A - D), RED, 2.6); V(ax, D, D + .33 * (C - D), RED, 2.6); V(ax, D, D + (0, -1.45), BLUE, 2.8); T(ax, -2.5, -.05, "A"); T(ax, 0, -.32, "B"); T(ax, 2.5, -.05, "C"); T(ax, 0, 2.52, "D"); T(ax, -1.2, -.25, "l"); T(ax, 1.2, -.25, "l"); T(ax, -.2, .4, "l"); T(ax, -1.65, 1.0, "√2 l", fs=10.5); T(ax, 1.65, 1.0, "√2 l", fs=10.5); T(ax, -1.15, 1.85, "Gm²/2l²", RED, 10.5); T(ax, 1.15, 1.85, "Gm²/2l²", RED, 10.5); T(ax, .5, .95, "Gm²/l²", BLUE, 10.5); return save(fig, path)


def cavendish(path):
    fig, ax = canvas(W, None, (0, 12), (-1.1, 6.2)); hatch(ax, (2.3, 5.8), (3.7, 5.8), side=1, n=8); L(ax, (3, 5.8), (3, 1.6), c=PURPLE, lw=1.6); L(ax, (1.0, 1.0), (5.0, 2.2), lw=4, c="#8A6D3B"); 
    for p, r, s, fc, d in (((1.0, 1.0), .2, "s₁, m", ORANGE, (.15, -.42)), ((5.0, 2.2), .2, "s₂, m", ORANGE, (.1, .42)), ((.95, 1.95), .48, "L₁, M", "#AFC3D6", (-.02, .72)), ((5.1, 1.2), .48, "L₂, M", "#AFC3D6", (.05, -.75))): circ(ax, p, r, fc=fc, z=5); T(ax, p[0] + d[0], p[1] + d[1], s)
    rect(ax, 2.85, 3.7, .3, .42, fc=LB); T(ax, 2.35, 3.9, "mirror"); T(ax, 3.75, 4.9, "fine fibre", PURPLE, 10); circ(ax, (5.6, 4.7), .17, fc=YEL if "YEL" in globals() else "#FFD54A"); T(ax, 5.6, 5.1, "lamp", fs=10); ray(ax, (5.45, 4.65), (3.15, 3.95), ORANGE, 1.6); ray(ax, (3.15, 3.9), (5.6, 3.3), ORANGE, 1.6); L(ax, (5.5, 2.95), (5.8, 3.75), lw=3); T(ax, 6.1, 3.2, "scale", fs=10); T(ax, 3, -.75, "(a) The balance", fs=10.5)
    # top view
    c = np.array([9.5, 2.6]); u = np.array([1., 0]); L(ax, c - (1.9, 0), c + (1.9, 0), lw=2, ls="--", c=GREY); th = np.radians(12); w = np.array([np.cos(th), np.sin(th)]); L(ax, c - 1.9 * w, c + 1.9 * w, lw=4, c="#8A6D3B"); dot(ax, c, r=6); circ(ax, c - 1.9 * w, .18, fc=ORANGE, z=5); circ(ax, c + 1.9 * w, .18, fc=ORANGE, z=5)
    circ(ax, c + (1.95, 1.55), .48, fc="#AFC3D6"); circ(ax, c - (1.95, 1.55), .48, fc="#AFC3D6"); T(ax, *(c + (1.95, 1.55)), "M"); T(ax, *(c - (1.95, 1.55)), "M"); V(ax, c + 1.9 * w + (0, .15), c + 1.9 * w + (0, .62), RED, 2.6); V(ax, c - 1.9 * w - (0, .15), c - 1.9 * w - (0, .62), RED, 2.6); T(ax, 11.05, 3.4, "F", RED); T(ax, 7.95, 1.8, "F", RED); ang(ax, c, 1.2, 0, 12, None); T(ax, 10.95, 2.35 + .02, "", fs=10); T(ax, 10.6, 2.38, "θ"); dim(ax, (7.6, 4.7), (11.4, 4.7), "L"); T(ax, 9.5, -.75, "(b) Top view: rod turns through θ", fs=10.5); return save(fig, path)


def hd(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 5.2)); c = np.array([2.9, 1.8]); circ(ax, c, 1.7, fc=LB); dot(ax, c); P = c + (0, 3.0); L(ax, c, P, lw=1.4); circ(ax, P, .14, fc=RED); T(ax, c[0] - .3, c[1] - .05, "O"); T(ax, c[0] - .3, 2.8, "R"); T(ax, c[0] - .3, 4.1, "h"); T(ax, 3.35, 4.85, "m", RED); L(ax, c + (0, 1.7), c + (1.0, 1.7), ls=":", c=GREY); V(ax, P - (0, .15), P - (0, .95), RED, 2.4); T(ax, 3.35, 4.15, r"$mg_h$", RED); T(ax, 2.9, -.55, "(a) At height h: r = R + h", fs=10.5)
    c = np.array([9.1, 1.8]); circ(ax, c, 1.7, fc="#9EC3E3"); circ(ax, c, 1.05, fc="white", ls="--"); dot(ax, c); P = c + (0, 1.05); circ(ax, P, .12, fc=RED, z=6); L(ax, c, c + (0, 1.7), lw=1.4); T(ax, 8.8, 1.75, "O"); T(ax, 9.4, 2.85, "P"); T(ax, 8.72, 3.18, "d"); T(ax, 9.5, 2.25, "R – d", fs=10.5); T(ax, 11.55, 3.75, "outer shell:\nno net force", GREY, 10); V(ax, (11.2, 3.4), (10.35, 2.55), GREY, 1.2); T(ax, 9.1, 1.2, "M′", fs=11); T(ax, 9.1, -.55, "(b) At depth d: only the inner sphere pulls", fs=10.5); return save(fig, path)


def ggraph(path):
    fig, ax = canvas(6.2, None, (-1.0, 9.6), (-1.2, 4.4)); axes(ax, (0, 0), 9.0, 4.0, "r", "g"); r = np.linspace(2.4, 8.4, 100); curve(ax, [0, 2.4], [0, 3.0], BLUE, 2.8); curve(ax, r, 3.0 * (2.4 / r)**2, RED, 2.8); L(ax, (2.4, 0), (2.4, 3.0), ls="--", c=GREY); L(ax, (0, 3.0), (2.4, 3.0), ls=":", c=GREY); T(ax, 2.55, 3.28, "A"); T(ax, -.55, 3.0, r"$g_{max}$", fs=10.5); T(ax, .75, 2.15, "g ∝ r", BLUE); T(ax, 5.3, 1.5, "g ∝ 1/r²", RED); T(ax, 1.25, -.7, "depth", fs=10.5); T(ax, 5.6, -.7, "altitude", fs=10.5); T(ax, 2.4, -.32, "r = R", fs=10.5); V(ax, (.75, -.7), (.05, -.7), GREY, 1.2); V(ax, (6.4, -.7), (7.4, -.7), GREY, 1.2); T(ax, 1.62, .5, "inside", GREY, 10); T(ax, 3.4, .5, "outside", GREY, 10); return save(fig, path)


def latitude(path):
    fig, ax = canvas(5.6, None, (-3.6, 4.0), (-3.0, 3.5)); R = 2.4; circ(ax, (0, 0), R, fc=LB); ell(ax, (0, 0), 2 * R, .9, ls="--"); L(ax, (0, -2.8), (0, 3.1), ls="-.", c=GREY); th = np.radians(48); P = R * np.array([np.cos(th), np.sin(th)]); ell(ax, (0, P[1]), 2 * P[0], .55, ls="--"); L(ax, (0, 0), P, lw=1.8); L(ax, (0, P[1]), P, lw=1.8, c=GREEN); L(ax, (0, 0), (R, 0), lw=1.8); dot(ax, (0, 0), (0, P[1])); circ(ax, P, .12, fc=RED, z=6); T(ax, -.25, -.25, "O"); T(ax, -.35, P[1] + .1, "O′"); T(ax, P[0] + .3, P[1] + .15, "P"); T(ax, R + .25, 0, "E"); T(ax, .8, P[1] + .22, "r", GREEN); T(ax, 1.05, .7, "R"); ang(ax, (0, 0), .6, 0, 48, "θ", 1.35); ang(ax, P, .5, 180, 228, "θ", 1.45); T(ax, .35, 2.62, "N"); T(ax, .3, -2.65, "S"); V(ax, (-.55, 3.25), (.55, 3.25), RED, 2.2, rad=.35); T(ax, .95, 3.3, "ω", RED); T(ax, -2.9, -2.4, "axis", GREY, 10) if False else None; T(ax, 3.35, -.45, "equator", GREY, 10); return save(fig, path)


def pe(path):
    fig, ax = canvas(W, None, (0, 12), (-1.2, 3.9)); c = np.array([1.2, 2.0]); circ(ax, c, .85, fc=LB); T(ax, *c, "M"); L(ax, c + (.85, 0), (5.6, 2.0), ls=":", c=GREY); a, b = np.array([3.0, 2.0]), np.array([5.0, 2.0]); circ(ax, a, .14, fc=RED); circ(ax, b, .14, fc="white", ls="--"); V(ax, a + (.15, 0), a + (.95, 0), GREEN, 2.4); T(ax, 3.7, 2.32, "dr", GREEN); V(ax, a - (.15, 0), a - (.8, 0), RED, 2.4); T(ax, 2.6, 2.35, "F", RED); T(ax, 3.0, 1.65, "m"); dim(ax, (1.2, .85), (3.0, .85), "$r_i$"); dim(ax, (1.2, .25), (5.0, .25), "$r_f$"); L(ax, b, (5.0, .2), ls=":", c=GREY); L(ax, a - (0, .5), (3.0, .75), ls=":", c=GREY); T(ax, 3.0, -.85, "(a) Work done against gravity", fs=10.5)
    o = (6.9, 3.2); V(ax, (6.9, -.3), (6.9, 3.8), INK, 1.8); V(ax, (6.7, 3.2), (11.7, 3.2), INK, 1.8); T(ax, 11.8, 3.45, "r"); T(ax, 6.6, 3.75, "U"); r = np.linspace(.75, 4.6, 80); curve(ax, 6.9 + r, 3.2 - 2.3 / r, RED, 2.6); L(ax, (7.65, 3.2), (7.65, .13), ls=":", c=GREY); T(ax, 7.65, 3.45, "R"); T(ax, 9.6, 1.4, "U = –GMm/r", RED); T(ax, 8.55, .2, "–GMm/R", fs=10.5); T(ax, 6.65, 3.0, "0"); T(ax, 10.9, 3.5, "U → 0", GREY, 10); T(ax, 9.3, -.85, "(b) P.E. rises to zero at infinity", fs=10.5); return save(fig, path)


def orbits(path):
    fig, ax = canvas(6.8, None, (-5.4, 5.4), (-5.0, 3.3)); F0 = np.array([0., 0.]); r0 = 2.0; circ(ax, F0, .85, fc=LB, z=4); T(ax, 0, 0, "Earth", fs=10.5)
    curve(ax, *conic(F0, r0, .3, False), PURPLE, 2.2); curve(ax, *conic(F0, r0, 0), GREEN, 2.6); curve(ax, *conic(F0, r0, .4), BLUE, 2.2)
    for e, c in ((1.0, ORANGE), (1.9, RED)): x, y = conic(F0, r0, e, lim=20); m = (np.abs(x) < 5.1) & (y > -4.6); x[~m] = np.nan; curve(ax, x, y, c, 2.2)
    P = np.array([0, r0]); circ(ax, P, .13, fc=RED, z=6); V(ax, P, P + (-1.6, 0), INK, 2.6); T(ax, -1.15, 2.35, r"$v_h$", fs=14); T(ax, .1, 2.65, "P, point of projection", fs=10.5)
    T(ax, -.05, -1.28, "I", PURPLE, bg="white"); T(ax, 1.42, -1.42, "II", GREEN, bg="white"); T(ax, 0, -4.35, "III", BLUE); T(ax, 4.25, .0, "IV", ORANGE); T(ax, 4.6, 1.35, "V", RED); T(ax, -4.55, 1.5, "hyperbola", RED, 10.5); T(ax, -4.45, -2.2, "parabola", ORANGE, 10.5); T(ax, 2.9, -3.6, "ellipse,\nP is perigee", BLUE, 10.5); T(ax, 2.95, -.45 - .0, "", fs=9); return save(fig, path)


def launch(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 4.7)); a = np.radians(np.linspace(52, 128, 60)); R = 7.6; c = np.array([4.0, -6.6]); poly(ax, [(c[0] + R * np.cos(t), c[1] + R * np.sin(t)) for t in a] + [(-.7, -.6), (8.7, -.6)], fc=LB, ec="none"); curve(ax, c[0] + R * np.cos(a), c[1] + R * np.sin(a), BLUE, 2.2); T(ax, 4.0, .2, "Earth")
    a = np.radians(np.linspace(63, 90, 40)); curve(ax, c[0] + 10.4 * np.cos(a), c[1] + 10.4 * np.sin(a), GREEN, 1.8, "--")
    def rocket(x, y, two=True, rot=0):
        q = np.radians(rot); M = np.array([[np.cos(q), -np.sin(q)], [np.sin(q), np.cos(q)]]); g = lambda *P: [tuple(np.array([x, y]) + M @ np.array(p)) for p in P]
        if two: poly(ax, g((-.16, 0), (.16, 0), (.16, .6), (-.16, .6)), fc="#F3C9A0")
        poly(ax, g((-.13, .6), (.13, .6), (.13, 1.05), (-.13, 1.05)), fc="#CFE3C6"); poly(ax, g((-.13, 1.05), (.13, 1.05), (0, 1.35)), fc=RED)
    rocket(4.0, 1.0); V(ax, (4.45, 1.3), (4.45, 2.4), RED, 2.4); T(ax, 5.35, 1.8, "stage 1 burns:\nrises vertically", RED, 10); L(ax, (4.0, 2.4), (4.0, 3.5), ls=":", c=GREY); rocket(5.05, 3.72, False, -90) if False else None
    poly(ax, [(4.0, 3.67), (4.0, 3.93), (4.45, 3.93), (4.45, 3.67)], fc="#CFE3C6"); poly(ax, [(4.45, 3.67), (4.45, 3.93), (4.75, 3.8)], fc=RED); V(ax, (4.85, 3.8), (6.2, 3.8), GREEN, 2.6); T(ax, 7.9, 3.95, "stage 2 gives horizontal\nvelocity v꜀".replace("v꜀", "= critical velocity"), GREEN, 10); poly(ax, [(2.9, 2.75), (3.2, 2.75), (3.2, 3.3), (2.9, 3.3)], fc="#F3C9A0"); T(ax, 1.75, 3.0, "stage 1\ndetached", fs=10); T(ax, 3.3, 4.3, "launcher turned through 90°", fs=10); T(ax, 9.6, 1.9, "circular orbit", GREEN, 10); return save(fig, path)


def lifts(path):
    fig, ax = canvas(W, None, (0, 13), (-1.0, 3.9))
    for i, (n, s, f, d) in enumerate(((1.25, "a = 0", "N = mg", 0), (1.65, "a upward", "N = mg + ma", 1), (.75, "a downward", "N = mg – ma", -1), (0, "free fall, a = g", "N = 0", -2))):
        x = .3 + 3.2 * i; rect(ax, x, .3, 1.9, 2.5, fc="#F4F6F8"); man(ax, x + .95, .3 if d > -2 else .7, 1.5)
        if d > -2: L(ax, (x + .95, 2.8), (x + .95, 3.6), lw=2)
        else: L(ax, (x + .95, 2.8), (x + .95, 3.05), (x + 1.05, 3.12), lw=2); L(ax, (x + .95, 3.6), (x + .95, 3.35), (x + .85, 3.28), lw=2)
        V(ax, (x + .3, 1.6), (x + .3, .4), RED, 2.4); T(ax, x + .32, 1.85, "mg", RED, 10)
        if n: V(ax, (x + 1.6, .35), (x + 1.6, .35 + n), BLUE, 2.4); T(ax, x + 1.6, .6 + n, "N", BLUE, 10)
        if d: V(ax, (x + 2.2, 1.6 - .55 * np.sign(d)), (x + 2.2, 1.6 + .55 * np.sign(d)), GREEN, 2.6)
        T(ax, x + .95, -.1, f); T(ax, x + .95, -.6, s, GREY, 10.5)
    return save(fig, path)


def sats(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 4.3)); c = np.array([3.6, 1.8]); circ(ax, c, .8, fc=LB, z=3); L(ax, c - (0, 1.5), c + (0, 1.7), ls="-.", c=GREY); ell(ax, c, 6.0, 2.3, ec=RED, z=2); th = np.radians(np.linspace(0, 180, 60)); curve(ax, c[0] + .8 * np.cos(th), c[1] + .8 * np.sin(th), INK, 2); circ(ax, c, .8, fc=LB, z=2.5, ec="none"); t2 = np.radians(np.linspace(180, 360, 80)); curve(ax, c[0] + 3 * np.cos(t2), c[1] + 1.15 * np.sin(t2), RED, 2.4); ell(ax, c, 1.6, .45, ls=":"); s = c + (3 * np.cos(np.radians(-35)), 1.15 * np.sin(np.radians(-35))); rect(ax, s[0] - .14, s[1] - .1, .28, .2, fc="#FFD54A"); T(ax, 4.55, 3.75, "axis", GREY, 10); T(ax, 3.6, 1.95, "Earth", fs=10.5); T(ax, 6.5, .75, "24 h", RED, 10.5); T(ax, 3.6, -.65, "(a) Geostationary: equatorial plane, 24 h", fs=10.5); V(ax, (3.2, 3.55), (4.0, 3.55), INK, 1.8, rad=.4)
    c = np.array([9.7, 1.8]); circ(ax, c, 1.15, fc=LB); L(ax, c - (0, 1.9), c + (0, 1.95), ls="-.", c=GREY); ell(ax, c, .9, 2.9, ec=GREEN, z=5); ell(ax, c, 2.3, .55, ls=":"); s = c + (.45 * np.cos(.9), 1.45 * np.sin(.9)); rect(ax, s[0] - .12, s[1] - .1, .28, .2, fc="#FFD54A", z=6); T(ax, 9.45, 3.65, "N"); T(ax, 9.45, .0, "S"); T(ax, 11.35, 3.0, "500–800 km\nhigh", GREEN, 10); T(ax, 9.7, -.65, "(b) Polar: passes over both poles", fs=10.5); return save(fig, path)


def energy(path):
    fig, ax = canvas(5.8, None, (-.9, 7.2), (-3.6, 2.6)); V(ax, (0, -3.4), (0, 2.4), INK, 1.8); V(ax, (0, 0), (6.8, 0), INK, 1.8); T(ax, 7.0, 0, "r"); T(ax, -.45, 2.3, "energy"[:1].upper()); r = np.linspace(1.15, 6.4, 100)
    for k, s, c, p in ((1.7, "K.E. = GMm/2r", GREEN, (3.6, 1.15)), (-1.7, "T.E. = –GMm/2r", BLUE, (3.2, -.3)), (-3.4, "P.E. = –GMm/r", RED, (3.9, -1.75))): curve(ax, r, k / r, c, 2.6); T(ax, *p, s, c, 10.5)
    T(ax, -.25, 0, "0"); return save(fig, path)


ALL = dict(orbit=orbit, areas=areas, moon=moon, vecs=vecs, shell=shell, exD=exD, cavendish=cavendish, hd=hd, ggraph=ggraph, latitude=latitude, pe=pe, orbits=orbits, launch=launch, lifts=lifts, sats=sats, energy=energy)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
