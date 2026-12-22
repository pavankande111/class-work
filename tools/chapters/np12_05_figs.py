"""Diagrams for Notes - Physics XII, Ch 5 Oscillations."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W, WAT, HG = 7.2, "#CFE3F5", "#B8BCC4"
sn, cs, PI = (lambda d: np.sin(np.radians(d))), (lambda d: np.cos(np.radians(d))), np.pi
def P2(p, r, a): return (p[0] + r * cs(a), p[1] + r * sn(a))
def blk(ax, x, y, w, h, s): block(ax, x + w / 2, y + h / 2, w, h, s)
def dash(ax, *p, c=GREY, lw=1.0, z=1): L(ax, *p, c=c, ls="--", lw=lw, z=z)


def springs3(path):
    fig, ax = canvas(6.6, None, (0, 13.2), (-1.4, 8.0)); O, d = 7.0, 2.6
    for y, x, n in ((5.6, d, "(a) stretched"), (2.8, 0, "(b) relaxed"), (0, -d, "(c) compressed")):
        hatch(ax, (.8, y - .1), (.8, y + 1.5), 1, 7, .25) if 0 else rect(ax, .5, y - .1, .3, 1.6, fc=GREY); L(ax, (.8, y), (12.6, y), lw=2); X = O + x; spring(ax, (.8, y + .5), (X - .55, y + .5), 14, .32); blk(ax, X - .55, y + .02, 1.1, 1.0, "m"); T(ax, 2.0, y - .4, n, fs=10.5)
    dash(ax, (O, -.9), (O, 7.5)); dash(ax, (O + d, -.9), (O + d, 5.6)); dash(ax, (O - d, -.9), (O - d, 0)); V(ax, (O + d, 7.1), (O + .5, 7.1), RED, 3); T(ax, O + 1.5, 7.55, "f = – kx", RED); V(ax, (O - d, 1.55), (O - .5, 1.55), RED, 3); T(ax, O - 1.7, 1.95, "f = – kx", RED); T(ax, O + 2.0, 3.35, "f = 0", RED); T(ax, 11.6, 5.95, "frictionless surface", GREY, 9.5) if 0 else None
    dim(ax, (O, -.75), (O + d, -.75), "+x"); dim(ax, (O - d, -.75), (O, -.75), "–x"); T(ax, O - 1.6, 7.3, "mean position", BLUE, 10); T(ax, 11.4, .4, "smooth surface", GREY, 9.5); return save(fig, path)


def floats(path):
    fig, ax = canvas(6.0, None, (0, 12.0), (-1.2, 5.2)); rect(ax, .9, 0, 3.0, 3.0, fc=WAT, ec="none", z=0); L(ax, (.9, 4.0), (.9, 0), (3.9, 0), (3.9, 4.0), lw=2.4); L(ax, (.9, 3.0), (3.9, 3.0), c=BLUE, lw=1.4); rect(ax, 2.27, 2.0, .26, 2.6, fc="white", lw=1.5, z=3); ell(ax, (2.4, 1.6), .75, 1.2, fc="white"); circ(ax, (2.4, .85), .24, fc=INK, z=4)
    for y in np.arange(2.6, 4.5, .25): L(ax, (2.3, y), (2.42, y), lw=.9, z=5)
    V(ax, (4.5, 2.3), (4.5, 3.8), RED, 2.6, style="<|-|>"); T(ax, 5.5, 3.05, "bobs up\nand down", RED, 9.5); V(ax, (4.4, 4.6), (2.65, 4.35), INK, 1.2, ms=9); T(ax, 5.4, 4.65, "hydrometer", fs=10); T(ax, 2.6, -.75, "(a) hydrometer in water", fs=10.5)
    x, r = 9.0, 1.1; t = np.radians(np.linspace(180, 360, 60)); o, i = 1.45, .85; yb = 1.5
    ax.fill(np.r_[x - o, x + o * np.cos(t), x + o, x + i, x + i * np.cos(t[::-1]), x - i], np.r_[2.4, yb + o * np.sin(t), 3.2, 3.2, yb + i * np.sin(t[::-1]), 2.4], color=HG, zorder=0)
    L(ax, (x - o, 4.4), (x - o, yb), *zip(x + o * np.cos(t), yb + o * np.sin(t)), (x + o, 4.4), lw=2.2); L(ax, (x - i, 4.4), (x - i, yb), *zip(x + i * np.cos(t), yb + i * np.sin(t)), (x + i, 4.4), lw=2.2); dash(ax, (x - 1.9, 2.8), (x + 2.1, 2.8), c=RED); T(ax, x - 1.15, 2.6, "x", RED, 11); T(ax, x + 1.15, 3.0, "x", RED, 11); V(ax, (x + 2.4, 1.2), (x + 1.35, 1.0), INK, 1.2, ms=9); T(ax, x + 2.3, 1.55, "mercury", fs=10); T(ax, x, -.75, "(b) mercury in a U-tube", fs=10.5); return save(fig, path)


def line(path):
    fig, ax = canvas(6.4, None, (0, 12.8), (-3.0, 2.4)); N, M, O = 1.6, 11.2, 6.4; L(ax, (N, 0), (M, 0), lw=2.4)
    for x, s, sub in ((N, "N", "x = – A"), (O, "O", "x = 0"), (M, "M", "x = + A")): L(ax, (x, -.18), (x, .18), lw=2.4); T(ax, x, .5, s); T(ax, x, -.5, sub, BLUE, 10.5)
    P = (9.0, 0); dot(ax, P, c=RED, r=8); T(ax, 9.0, .5, "P", RED); dim(ax, (O, 1.15), (P[0], 1.15), "x"); V(ax, (P[0], 1.7), (P[0] - 1.8, 1.7), RED, 2.6); T(ax, 8.1, 2.1, "f, a towards O", RED, 10)
    for y, s, a, b, c in ((-1.3, "speed", "0", "Aω (max)", GREEN), (-1.9, "|acceleration|", "Aω² (max)", "0", ORANGE), (-2.5, "energy", "all P.E.", "all K.E.", PURPLE)):
        T(ax, N, y, a, c, 10); T(ax, O, y, b, c, 10); T(ax, M, y, a, c, 10); T(ax, 3.9, y, s, GREY, 9.5) 
    return save(fig, path)


def vxax(path):
    fig, ax = canvas(6.4, None, (0, 12.8), (-3.2, 2.9))
    for x, yl, s in ((3.1, "v", "(a) v–x graph: ellipse"), (9.5, "a", "(b) a–x graph: straight line")):
        V(ax, (x - 2.7, 0), (x + 2.8, 0), INK, 1.8, ms=12); V(ax, (x, -2.2), (x, 2.4), INK, 1.8, ms=12); T(ax, x + 2.75, -.35, "x"); T(ax, x + .3, 2.4, yl); T(ax, x, -2.8, s, fs=10.5)
    ell(ax, (3.1, 0), 4.0, 3.2, ec=RED, lw=2.4); T(ax, 5.3, .3, "+A", fs=10.5); T(ax, .85, .3, "–A", fs=10.5); T(ax, 3.55, 1.85, "Aω", fs=10.5); T(ax, 3.65, -1.85, "–Aω", fs=10.5)
    L(ax, (7.5, 1.7), (11.5, -1.7), c=RED, lw=2.4); dash(ax, (7.5, 0), (7.5, 1.7), (9.5, 1.7)); dash(ax, (11.5, 0), (11.5, -1.7), (9.5, -1.7)); T(ax, 7.4, -.35, "–A", fs=10.5); T(ax, 11.5, .35, "+A", fs=10.5); T(ax, 10.05, 1.7, "Aω²", fs=10.5); T(ax, 8.85, -1.7, "–Aω²", fs=10.5); T(ax, 11.3, 1.4, "slope = –ω²", RED, 10.5); return save(fig, path)


def vspring(ax, x, y1, y2, n=8, w=.26): spring(ax, (x, y1), (x, y2), n, w)
def combos(path):
    fig, ax = canvas(W, None, (0, 15.0), (-1.4, 6.6)); T0 = 6.0
    def sup(x1, x2, y=T0): hatch(ax, (x1, y), (x2, y), 1, max(4, int((x2 - x1) / .3)), .22)
    sup(.7, 2.1); vspring(ax, 1.4, T0, 4.0); dot(ax, (1.4, 4.0), r=4); vspring(ax, 1.4, 4.0, 2.0); blk(ax, .9, 1.0, 1.0, 1.0, "m"); T(ax, .75, 5.0, "$k_1$", BLUE, 13); T(ax, .75, 3.0, "$k_2$", BLUE, 13); T(ax, 1.6, -.4, "(a) series", fs=10.5); V(ax, (1.4, 1.0), (1.4, .1), RED, 2.6); T(ax, 1.75, .45, "f", RED)
    x = 3.6; T(ax, 3.9, 3.5, "≡", fs=22); sup(4.7, 6.1); vspring(ax, 5.4, T0, 2.0, 14); blk(ax, 4.9, 1.0, 1.0, 1.0, "m"); T(ax, 6.05, 4.0, "$k_s$", BLUE, 13); T(ax, 5.1, .2, "$e=e_1+e_2$", RED, 11.5) if 0 else T(ax, 5.4, -.4, "$e=e_1+e_2$", RED, 12)
    sup(7.4, 10.0); vspring(ax, 8.0, T0, 3.0, 11); vspring(ax, 9.4, T0, 3.0, 11); L(ax, (7.7, 3.0), (9.7, 3.0), lw=3); L(ax, (8.7, 3.0), (8.7, 2.0), lw=1.8); blk(ax, 8.2, 1.0, 1.0, 1.0, "m"); T(ax, 7.35, 4.4, "$k_1$", BLUE, 13); T(ax, 10.05, 4.4, "$k_2$", BLUE, 13); V(ax, (8.7, 1.0), (8.7, .1), RED, 2.6); T(ax, 9.05, .45, "f", RED); T(ax, 8.7, -.4, "(b) parallel", fs=10.5)
    sup(12.0, 13.6); vspring(ax, 12.8, T0, 4.2, 7); blk(ax, 12.3, 3.2, 1.0, 1.0, "m"); vspring(ax, 12.8, 3.2, 1.2, 7); hatch(ax, (12.0, 1.2), (13.6, 1.2), -1, 6, .22); T(ax, 12.15, 5.1, "$k_1$", BLUE, 13); T(ax, 12.15, 2.2, "$k_2$", BLUE, 13); T(ax, 12.8, -.4, "(c) also parallel", fs=10.5); T(ax, 11.0, -1.05, "same extension e, forces add", GREY, 9.5); T(ax, 3.4, -1.05, "same force f, extensions add", GREY, 9.5); return save(fig, path)


def shadow(path):
    fig, ax = canvas(5.4, None, (-5.0, 5.4), (-3.3, 3.5)); V(ax, (-2.9, 0), (3.2, 0), INK, 1.6, ms=11); V(ax, (0, -2.8), (0, 3.1), INK, 1.6, ms=11); T(ax, 3.1, -.35, "x"); T(ax, .32, 3.1, "y"); circ(ax, (0, 0), 2.3, ec=GREY, lw=1.3); p = P2((0, 0), 2.3, 50); L(ax, (0, 0), p, c="#8A5A2B", lw=7, z=4); L(ax, (0, 0), (0, p[1]), c=RED, lw=5, z=5); dash(ax, p, (0, p[1])); ang(ax, (0, 0), .8, 0, 50, "θ", 1.5, RED, 13); T(ax, 1.25, .95, "rod", "#8A5A2B", 10) if 0 else T(ax, 1.7, 1.15, "rod", "#8A5A2B", 10.5); V(ax, (-1.7, 2.7), (-.15, 1.2), INK, 1.2, ms=9); T(ax, -2.5, 3.05, "shadow (projection)", RED, 10)
    for y in (-1.8, -1.0, -.4, .5, 1.1, 1.8): V(ax, (5.2, y), (3.6, y), ORANGE, 1.8, ms=11)
    T(ax, 4.5, 2.4, "parallel light", ORANGE, 10); t = np.radians(np.linspace(100, 150, 20)); V(ax, P2((0, 0), 2.6, 62), P2((0, 0), 2.6, 88), BLUE, 2, rad=.15); T(ax, 1.05, 2.85, "ω", BLUE, 13); T(ax, 0, -3.1, "tip of the shadow moves up and down on the y-axis", fs=10); return save(fig, path)


def ucm(path):
    fig, ax = canvas(W, None, (-3.0, 12.4), (-3.4, 3.7)); r = 2.3
    for x in (0, 7.9):
        V(ax, (x - 2.7, 0), (x + 3.0, 0), INK, 1.6, ms=11); V(ax, (x, -2.7), (x, 3.2 if x < 1 else 3.3), INK, 1.6, ms=11); circ(ax, (x, 0), r, ec=INK, lw=1.8); T(ax, x + 3.1, -.35, "x"); T(ax, x + .3, 3.35 if x < 1 else 3.4, "y")
    p0, p = P2((0, 0), r, 18), P2((0, 0), r, 55); V(ax, (0, 0), p0, BLUE, 2, ms=12); V(ax, (0, 0), p, RED, 2.6, ms=14); dash(ax, p, (0, p[1]), c=RED, lw=1.4); L(ax, (0, 0), (0, p[1]), c=GREEN, lw=4.5, z=4); dot(ax, p0, p, (0, p[1])); T(ax, p0[0] + .4, p0[1] + .15, "$P_0$", fs=12); T(ax, p[0] + .3, p[1] + .25, "P"); T(ax, -.35, p[1] + .05, "M"); T(ax, -.35, .95, "y", GREEN); ang(ax, (0, 0), .95, 0, 18, "φ", 1.45, BLUE, 12); ang(ax, (0, 0), .7, 18, 55, "ωt", 1.5, RED, 11.5); T(ax, .55, 1.35, "r", RED) 
    for a, s, o in ((0, "E", (.3, .3)), (90, "F", (-.32, .25)), (180, "G", (-.3, .3)), (270, "H", (.32, -.22))): q = P2((0, 0), r, a); T(ax, q[0] + o[0], q[1] + o[1], s, fs=11)
    T(ax, 0, -3.15, "(a) y = r sin (ωt + φ)", fs=10.5); x = 7.9; p = P2((x, 0), r, 50); L(ax, (x, 0), p, c=GREY, lw=1.6); dot(ax, p); T(ax, p[0] + .35, p[1] - .05, "P"); ang(ax, (x, 0), .7, 0, 50, "θ", 1.45, INK, 12); v = (p[0] - 1.9 * sn(50), p[1] + 1.9 * cs(50)); V(ax, p, v, BLUE, 2.6, ms=14); T(ax, v[0] - .75, v[1] + .15, "v = rω", BLUE, 11); V(ax, p, (p[0], v[1]), GREEN, 2.6, ms=14); dash(ax, v, (p[0], v[1])); T(ax, p[0] + 1.25, v[1] - .2, "$v_y$ = rω cos θ", GREEN, 10.5)
    q = P2((x, 0), r - 1.5, 50); V(ax, p, q, RED, 2.8, ms=14); T(ax, x + .45, 1.05, "a = rω²", RED, 10.5, bg="white") if 0 else T(ax, x - 1.0, .55, "a = rω²", RED, 11); L(ax, (x - .3, .62), (q[0] + .1, q[1] + .2), c=RED, lw=.9); V(ax, p, (p[0], q[1]), ORANGE, 2.6, ms=14); dash(ax, q, (p[0], q[1])); T(ax, p[0] + 1.95, .75, "$a_y$ = – rω² sin θ", ORANGE, 10.5); T(ax, x + .4, -3.15, "(b) projections of velocity and acceleration", fs=10.5); return save(fig, path)


def phase(path):
    fig, ax = canvas(6.4, None, (-3.2, 9.4), (-3.2, 3.2)); r = 1.9; circ(ax, (0, 0), r, ec=INK, lw=1.8); dash(ax, (-r, 0), (r, 0)); dash(ax, (0, -r), (0, r))
    for a, s, o in ((0, "θ = 0", (.75, 0)), (90, "θ = π/2", (0, .4)), (180, "θ = π", (-.7, 0)), (270, "θ = 3π/2", (0, -.4))): q = P2((0, 0), r, a); dot(ax, q, c=RED, r=6); T(ax, q[0] + o[0], q[1] + o[1], s, fs=11, bg="white"); V(ax, P2((0, 0), r, a + 28), P2((0, 0), r, a + 46), BLUE, 1.6, rad=.05)
    X = 5.0; L(ax, (X, -r), (X, r), lw=2.6)
    for y in (r, 0, -r): dash(ax, (.1 if y else r, y), (X, y)); L(ax, (X - .15, y), (X + .15, y), lw=2.4)
    T(ax, X + 1.9, r, "+A: turning point", fs=10.5); T(ax, X + 1.9, -r, "–A: turning point", fs=10.5); V(ax, (X - .35, -.55), (X - .35, .6), GREEN, 2.6, ms=14); V(ax, (X + .35, .6), (X + .35, -.55), ORANGE, 2.6, ms=14); T(ax, X - 1.2, .4, "θ = 0", GREEN, 10.5); T(ax, X + 1.0, .4, "θ = π", ORANGE, 10.5); T(ax, X + 2.0, -.3, "mean position", GREY, 10); T(ax, 0, -2.95, "reference circle", fs=10.5); T(ax, X, -2.95, "S.H.M.", fs=10.5); return save(fig, path)


def graphs(ax, x0, f, lab, title, w=5.6):
    t = np.linspace(0, 1.25, 200); k = w / 1.4
    for i, (n, c, yl, a) in enumerate((("x", BLUE, "A", 0), ("v", GREEN, "Aω", 1), ("a", RED, "Aω²", 2))):
        y0 = 8.0 - 3.0 * i; V(ax, (x0, y0 - 1.35), (x0, y0 + 1.5), INK, 1.6, ms=10); V(ax, (x0, y0), (x0 + w + .3, y0), INK, 1.6, ms=10); L(ax, *zip(x0 + k * t, y0 + f(2 * PI * t, a)), c=c, lw=2.6, z=4); T(ax, x0 - .4, y0 + 1.45, n, c); T(ax, x0 + w + .3, y0 - .35, "t", fs=11)
        for s, y in (("+" + yl, 1), ("–" + yl, -1)): T(ax, x0 - .62, y0 + y, s, fs=9.5); dash(ax, (x0, y0 + y), (x0 + k * 1.25, y0 + y), lw=.7)
        for j in range(1, 6): dash(ax, (x0 + k * j / 4, y0 - 1.0), (x0 + k * j / 4, y0 + 1.0), lw=.7)
        T(ax, x0 - .3, y0, "0", fs=9.5)
        for j, s in enumerate(("T/4", "T/2", "3T/4", "T", "5T/4"), 1): v = f(2 * PI * j / 4 + .35, a); T(ax, x0 + k * j / 4 + .27, y0 + (-.27 if v > 0 else .27), s, fs=8.2)
    T(ax, x0 + w / 2, 0, title, fs=10.5)
def shmgraphs(path):
    fig, ax = canvas(W, None, (-1.3, 14.4), (-.5, 9.9)); graphs(ax, 0, lambda u, a: (np.sin(u), np.cos(u), -np.sin(u))[a], "", "(a) starting from the mean position"); graphs(ax, 8.0, lambda u, a: (np.cos(u), -np.sin(u), -np.cos(u))[a], "", "(b) starting from the positive extreme"); return save(fig, path)


def compose(path):
    fig, ax = canvas(W, None, (-.6, 15.6), (-1.6, 4.9)); O = (0, 0); V(ax, O, (5.6, 0), GREY, 1.3, ms=9); p, q = P2(O, 3.0, 18), P2(O, 2.5, 72); R = (p[0] + q[0], p[1] + q[1]); d = np.degrees(np.arctan2(R[1], R[0])); V(ax, O, p, BLUE, 2.8); V(ax, O, q, GREEN, 2.8); V(ax, O, R, RED, 3.2); dash(ax, p, R); dash(ax, q, R); T(ax, 2.3, .4, "$A_1$", BLUE, 13); T(ax, .2, 1.7, "$A_2$", GREEN, 13); T(ax, 2.0, 2.45, "R", RED, 14); ang(ax, O, 1.75, 0, 18, "$φ_1$", 1.2, BLUE, 12) if 0 else ang(ax, O, 3.4, 0, 0.1, "", 1, BLUE, 10); ang(ax, O, 1.0, 0, d, "δ", 1.3, RED, 13); T(ax, 4.0, .55, "$\\varphi_1$", BLUE, 12); ang(ax, O, 3.6, 0, 18, "", 1, BLUE, 10); T(ax, 2.2, -1.2, "(a) amplitudes add like vectors", fs=10.5)
    t = np.linspace(0, 2, 200); k = 1.55
    for x, ph, s, r in ((6.4, 0, "in phase", "$R=A_1+A_2$"), (9.6, 90, "90° apart", "$R=\\sqrt{A_1^2+A_2^2}$"), (12.8, 180, "180° apart", "$R=|A_1-A_2|$")):
        y0 = 1.9; V(ax, (x, y0), (x + 2.8, y0), INK, 1.3, ms=9); L(ax, (x, y0 - 2.0), (x, y0 + 2.0), lw=1.3); a, b = 1.1 * np.sin(2 * PI * t / 1.6), .75 * np.sin(2 * PI * t / 1.6 + np.radians(ph)); X = x + 1.25 * t; L(ax, *zip(X, y0 + a), c=BLUE, lw=1.6, ls="--"); L(ax, *zip(X, y0 + b), c=GREEN, lw=1.6, ls="--"); L(ax, *zip(X, y0 + a + b), c=RED, lw=2.6); T(ax, x + 1.4, -.55, s, fs=10.5); T(ax, x + 1.4, -1.2, r, RED, 11.5)
    T(ax, 11.0, 4.5, "(b) blue + green = red (resultant)", fs=10.5); return save(fig, path)


def bob(ax, p, q, r=.3, fc=LB, c=INK): L(ax, p, q, lw=1.7, z=2); circ(ax, q, r, fc=fc, ec=c, lw=1.8, z=5)
def three(path):
    fig, ax = canvas(5.4, None, (0, 10.8), (-.9, 4.8)); L(ax, (.6, -.2), (.6, 4.4), lw=5); L(ax, (10.2, -.2), (10.2, 4.4), lw=5); L(ax, (.6, 4.0), (10.2, 4.0), c=BLUE, lw=2.4)
    for x, l, s in ((2.6, 2.4, "A"), (5.4, 1.9, "C"), (8.2, 2.4, "B")): bob(ax, (x, 4.0), (x, 4.0 - l)); T(ax, x + .6, 4.0 - l, s); 
    T(ax, 5.4, 4.45, "horizontal string", BLUE, 10); T(ax, 5.4, .55, "A and B oscillate in and out of the page;\nC starts oscillating with the same period", fs=10); return save(fig, path)


def energy(path):
    fig, ax = canvas(W, None, (-4.2, 11.4), (-1.6, 4.4)); A, E = 3.0, 3.0; x = np.linspace(-A, A, 120); V(ax, (-3.6, 0), (3.9, 0), INK, 1.8, ms=12); V(ax, (0, 0), (0, 4.0), INK, 1.8, ms=12); L(ax, *zip(x, E * x**2 / A**2), c=BLUE, lw=2.6); L(ax, *zip(x, E - E * x**2 / A**2), c=RED, lw=2.6); L(ax, (-A, E), (A, E), c=GREEN, lw=2.6); h = A / 2**.5
    for s in (-1, 1): dash(ax, (s * h, 0), (s * h, E / 2)); dash(ax, (s * A, 0), (s * A, E)); dot(ax, (s * h, E / 2))
    dash(ax, (-h, E / 2), (h, E / 2)); T(ax, .4, 1.72, "E/2", fs=10.5); T(ax, .6, 4.0, "energy", fs=10.5); T(ax, 2.0, 3.3, "total energy E", GREEN, 10); T(ax, .95, 2.25, "K.E.", RED, 11); T(ax, .75, .5, "P.E.", BLUE, 11)
    for v, s in ((-A, "–A"), (A, "+A"), (-h, "–A/√2"), (h, "A/√2"), (0, "O")): T(ax, v, -.38, s, fs=10)
    T(ax, 3.8, .35, "x"); T(ax, 0, -1.2, "(a) energy against displacement", fs=10.5); O = 5.6; t = np.linspace(0, 1, 160); k = 4.8; V(ax, (O, 0), (O + 5.4, 0), INK, 1.8, ms=12); V(ax, (O, 0), (O, 4.0), INK, 1.8, ms=12); L(ax, *zip(O + k * t, E * np.cos(2 * PI * t)**2), c=RED, lw=2.6); L(ax, *zip(O + k * t, E * np.sin(2 * PI * t)**2), c=BLUE, lw=2.6); L(ax, (O, E), (O + k, E), c=GREEN, lw=2.6)
    for j, s in enumerate(("T/4", "T/2", "3T/4", "T"), 1): dash(ax, (O + k * j / 4, 0), (O + k * j / 4, E), lw=.8); T(ax, O + k * j / 4, -.38, s, fs=10)
    T(ax, O + 5.3, .35, "t"); T(ax, O + .65, 4.0, "energy", fs=10.5); T(ax, O + 2.6, 3.3, "total energy E", GREEN, 10); T(ax, O - .35, E, "E", fs=11); T(ax, O + .33, 1.9, "K.E.", RED, 10, bg="white"); T(ax, O + 1.2, 1.6, "P.E.", BLUE, 10, bg="white"); T(ax, O + 2.5, -1.2, "(b) energy against time (start at mean)", fs=10.5); return save(fig, path)


def pend(path):
    fig, ax = canvas(5.6, None, (-4.0, 6.0), (-8.2, .9)); hatch(ax, (-1.3, 0), (1.3, 0), 1, 9, .25); T(ax, 2.7, .3, "rigid support", fs=10); l, a = 5.4, 25; A, B, C = (0, -l), (l * sn(a), -l * cs(a)), (-l * sn(a), -l * cs(a)); T(ax, -.35, -.35, "O"); dash(ax, (0, 0), (0, -l)); bob(ax, (0, 0), B, .26); L(ax, (0, 0), C, c=GREY, ls="--", lw=1.2); circ(ax, A, .26, fc="white", ec=GREY, z=4); circ(ax, C, .26, fc="white", ec=GREY, z=4); t = np.linspace(270 - a, 270 + a, 40); dash(ax, *[P2((0, 0), l, k) for k in t]); ang(ax, (0, 0), 1.3, 270, 270 + a, "θ", 1.35, RED, 13); T(ax, .85, -3.3, "L", fs=13) if 0 else T(ax, 1.05, -3.0, "L", fs=13)
    mg = 2.3; V(ax, B, (B[0], B[1] - mg), INK, 2.8, z=6); u, w = np.array([sn(a), -cs(a)]), np.array([-cs(a), -sn(a)]); e = np.array(B) + mg * cs(a) * u; f = np.array(B) + mg * sn(a) * w; V(ax, B, tuple(e), BLUE, 2.6, z=6); V(ax, B, tuple(f), RED, 2.8, z=6); dash(ax, tuple(e), (B[0], B[1] - mg), tuple(f)); g = np.array(B) - 1.7 * u; V(ax, B, tuple(g), GREEN, 2.8, z=6); T(ax, B[0] - .1, B[1] - mg - .35, "mg"); T(ax, e[0] + .95, e[1] - .05, "mg cos θ", BLUE, 11); T(ax, f[0] + .2, f[1] - .6, "mg sin θ", RED, 11, bg="white"); T(ax, g[0] + .55, g[1] + .2, "T′", GREEN, 13); T(ax, B[0] + .55, B[1] + .15, "B"); T(ax, -.1, -l - .65, "A"); T(ax, C[0] - .5, C[1], "C"); ang(ax, B, 1.0, 270, 270 + a, "θ", 1.35, INK, 11); T(ax, .95, -l + .4, "x", RED, 13); T(ax, 4.3, -2.6, "mg sin θ\nis the\nrestoring force", RED, 10); return save(fig, path)


def twop(path):
    fig, ax = canvas(5.8, None, (-2.8, 9.0), (-6.2, .7)); hatch(ax, (-.9, 0), (.9, 0), 1, 6, .25); B = (1.9, -4.0); dash(ax, (0, 0), (0, -4.0)); bob(ax, (0, 0), B, .25); L(ax, (0, 0), (-1.9, -4.0), c=GREY, ls="--", lw=1.1); ell(ax, (0, -4.0), 3.8, .95, ec=BLUE, lw=1.6); ang(ax, (0, 0), 1.2, 270, 295, "θ", 1.35, RED, 12); V(ax, B, (.75, -4.0), RED, 2.6, z=6); T(ax, .85, -3.65, "mv²/r", RED, 9.5) if 0 else T(ax, .35, -4.95, "horizontal circle", BLUE, 10); T(ax, 0, -5.7, "(a) conical pendulum", fs=10.5); X = 6.2; hatch(ax, (X - .9, 0), (X + .9, 0), 1, 6, .25); dash(ax, (X, 0), (X, -4.4)); bob(ax, (X, 0), P2((X, 0), 4.4, 295), .25); L(ax, (X, 0), P2((X, 0), 4.4, 245), c=GREY, ls="--", lw=1.1); circ(ax, P2((X, 0), 4.4, 245), .25, fc="white", ec=GREY); L(ax, *[P2((X, 0), 4.4, k) for k in np.linspace(248.5, 291.5, 40)], c=BLUE, lw=1.6); T(ax, X, -4.95, "arc in a vertical plane", BLUE, 10); T(ax, X, -5.7, "(b) simple pendulum", fs=10.5); return save(fig, path)


def torsion(path):
    fig, ax = canvas(W, None, (-3.4, 11.6), (-3.2, 4.4)); hatch(ax, (-1.2, 3.4), (1.2, 3.4), 1, 8, .28); L(ax, (0, 3.4), (0, 0), lw=2.4); T(ax, .9, 2.0, "wire", fs=10.5); y = -.5; ax.fill_between(np.linspace(-1.9, 1.9, 60), y - .5 * np.sqrt(1 - (np.linspace(-1, 1, 60))**2), 0 - .0 * np.linspace(-1, 1, 60), color=LGR, zorder=1); ell(ax, (0, 0), 3.8, 1.0, fc=LGR, lw=2); t = np.radians(np.linspace(180, 360, 60)); L(ax, *zip(1.9 * np.cos(t), y + .5 * np.sin(t)), lw=2); L(ax, (-1.9, 0), (-1.9, y), lw=2); L(ax, (1.9, 0), (1.9, y), lw=2); L(ax, (0, 0), (1.35, -.35), c=GREY, ls="--", lw=1.4, z=6); L(ax, (0, 0), (1.85, .1), c=RED, lw=2, z=6); T(ax, 1.15, -.1, "θ", RED, 11) ; T(ax, -2.1, .95, "metallic disc", fs=10.5); V(ax, (1.2, -1.25), (2.35, -.55), RED, 2.2, rad=.35); V(ax, (-1.2, -1.25), (-2.35, -.55), RED, 2.2, rad=-.35); T(ax, 0, -1.6, "twists to and fro", RED, 10); T(ax, 0, -2.8, "(a) torsional oscillations", fs=10.5)
    C = np.array([7.6, .8]); 
    for x in (4.6, 5.8, 7.0, 8.2, 9.4, 10.6): V(ax, (x, -2.0), (x, 3.8), BLUE, 1.5, ms=11)
    T(ax, 11.0, 3.7, "B", BLUE, 14); a = 35; u, w = np.array([sn(a), cs(a)]), np.array([cs(a), -sn(a)]); h, b = 2.1, .3; c4 = [C + h * u + b * w, C + h * u - b * w, C - h * u - b * w, C - h * u + b * w]; poly(ax, [tuple(p) for p in (c4[0], c4[1], C - b * w, C + b * w)], fc=LR, z=4); poly(ax, [tuple(p) for p in (C - b * w, C + b * w, c4[3], c4[2])], fc=LB, z=4); N, Sx = C + (h - .35) * u, C - (h - .35) * u; T(ax, *N, "N", zorder=9); T(ax, *Sx, "S", zorder=9); dash(ax, tuple(C - (0, 1.6)), tuple(C + (0, 2.6)), c=INK, lw=1.3); ang(ax, tuple(C), 1.0, 90 - a, 90, "θ", 1.35, RED, 13); p, q = C + h * u, C - h * u; V(ax, tuple(p), (p[0], p[1] + 1.1), RED, 3, z=7); V(ax, tuple(q), (q[0], q[1] - 1.1), RED, 3, z=7); T(ax, p[0] + .6, p[1] + .8, "$q_mB$", RED, 12); T(ax, q[0] - .65, q[1] - .8, "$q_mB$", RED, 12); T(ax, 7.6, -2.8, "(b) magnet in a uniform magnetic field", fs=10.5); return save(fig, path)


def damped(path):
    fig, ax = canvas(W, None, (0, 15.2), (-1.5, 6.4)); hatch(ax, (1.2, 6.0), (3.4, 6.0), 1, 7, .25); vspring(ax, 2.3, 6.0, 4.3, 8, .28); blk(ax, 1.7, 3.3, 1.2, 1.0, "m"); rect(ax, .8, 0, 3.0, 1.5, fc=WAT, ec="none", z=0); L(ax, (.8, 2.1), (.8, 0), (3.8, 0), (3.8, 2.1), lw=2.4); L(ax, (.8, 1.5), (3.8, 1.5), c=BLUE, lw=1.3); L(ax, (2.3, 3.3), (2.3, .75), lw=4, c=GREY); L(ax, (1.4, .75), (3.2, .75), lw=6, c=GREY)
    for y, s, x in ((5.2, "spring", 2.65), (3.8, "block", 2.95), (.75, "vane", 3.3), (.25, "liquid", 3.5)): L(ax, (x, y), (4.2, y), lw=.9); T(ax, 4.75, y, s, fs=10)
    T(ax, 2.6, -1.0, "(a) damped oscillator", fs=10.5); O = (7.0, 2.7); V(ax, (7.0, -.1), (7.0, 5.9), INK, 1.8, ms=12); V(ax, O, (14.8, 2.7), INK, 1.8, ms=12); t = np.linspace(0, 7.0, 700); e = 2.4 * np.exp(-t / 3.4); L(ax, *zip(7 + t, 2.7 + e * np.cos(2 * PI * t / .95)), c=BLUE, lw=2.2); L(ax, *zip(7 + t, 2.7 + e), c=RED, ls="--", lw=1.8); L(ax, *zip(7 + t, 2.7 - e), c=RED, ls="--", lw=1.8); T(ax, 6.6, 5.1, "+A", fs=11); T(ax, 6.6, .3, "–A", fs=11); T(ax, 6.75, 2.7, "0", fs=10.5); T(ax, 7.4, 5.95, "x"); T(ax, 14.7, 2.3, "t"); T(ax, 11.2, 4.7, "amplitude $Ae^{-bt/2m}$", RED, 12); V(ax, (10.2, 4.4), (9.4, 4.0), RED, 1.2, ms=9); T(ax, 10.8, -1.0, "(b) amplitude falls exponentially", fs=10.5); return save(fig, path)


def forced(path):
    fig, ax = canvas(W, None, (0, 15.4), (-1.5, 6.2)); 
    for x in (.5, 8.1): L(ax, (x, 4.3), (x, 6.0), lw=5)
    P = [(.5, 5.6), (1.9, 5.0), (3.5, 4.8), (5.1, 4.8), (6.7, 5.0), (8.1, 5.6)]; L(ax, *P, c=BLUE, lw=2.2)
    for p, l, s, fc in zip(P[1:5], (3.0, 2.0, 3.0, 4.0), "ABCD", (INK, "white", "white", "white")): q = (p[0], 5.0 - l if s in "AD" else 4.8 - l); q = (p[0], p[1] - l); bob(ax, p, q, .28, fc); T(ax, q[0] - .55, q[1], s)
    T(ax, 1.6, 1.15, "driver", fs=9.5); T(ax, 5.1, 1.15, "resonates", RED, 9.5); V(ax, (4.35, 1.45), (5.85, 1.45), RED, 2, style="<|-|>", ms=11) if 0 else None; T(ax, 4.0, -.2, "A and C: equal length", fs=9.8); T(ax, 4.2, -1.0, "(a) forced oscillations", fs=10.5)
    O = (9.6, .6); axes(ax, O, 5.4, 4.9, "", ""); T(ax, 9.25, 5.6, "A²", fs=12); f = np.linspace(.35, 1.75, 200)
    for g, c, w in ((.2, RED, 2.6), (.42, GREEN, 2.0)): y = 1 / ((f**2 - 1)**2 + (g * f)**2) / 25 * 4.4; L(ax, *zip(9.6 + 2.8 * f, .6 + y), c=c, lw=w)
    dash(ax, (12.4, .6), (12.4, 5.1)); T(ax, 12.4, .22, "$f_r$", fs=13); T(ax, 14.3, .2, "forced frequency f", fs=9.2); T(ax, 14.0, 4.2, "small\ndamping", RED, 9.5); T(ax, 13.9, 2.2, "more damping", GREEN, 9.5); L(ax, (13.3, 1.95), (12.75, 1.45), c=GREEN, lw=.9); L(ax, (13.3, 4.1), (12.65, 3.9), c=RED, lw=.9); T(ax, 12.2, -1.0, "(b) resonance curve", fs=10.5); return save(fig, path)


def exg(path):
    fig, ax = canvas(5.0, None, (-.6, 9.6), (-1.7, 2.0)); V(ax, (0, -1.5), (0, 1.8), INK, 1.8, ms=12); V(ax, (0, 0), (9.2, 0), INK, 1.8, ms=12); t = np.linspace(0, 1.5, 200); L(ax, *zip(5.6 * t, 1.2 * np.sin(2 * PI * t)), c=BLUE, lw=2.6); T(ax, -.35, 1.6, "x"); T(ax, 9.1, -.35, "t"); T(ax, -.3, 0, "0", fs=10.5)
    for j, s in ((1, "T/4"), (2, "T/2"), (3, "3T/4"), (4, "T")): x = 5.6 * j / 4; T(ax, x + (.35 if j == 2 else -.25 if j == 4 else 0), -.32 if j == 1 else .32, s, fs=10); (dash(ax, (x, 0), (x, 1.2 * np.sin(PI * j / 2))) if j in (1, 3) else None)
    return save(fig, path)


def piston(path):
    fig, ax = canvas(5.0, None, (0, 10.0), (-1.1, 4.6)); L(ax, (1.0, 0), (1.0, 2.6), lw=2.4); L(ax, (3.6, 0), (3.6, 2.6), lw=2.4); rect(ax, 1.05, 2.0, 2.5, .4, fc=GREY); rect(ax, 2.1, .1, .4, 1.9, fc=GREY); blk(ax, 1.7, 2.4, 1.2, .9, "m"); V(ax, (4.2, 1.4), (4.2, 3.2), RED, 2.6, style="<|-|>"); T(ax, 5.0, 2.3, "S.H.M.", RED, 10); T(ax, 2.5, -.7, "block on a vibrating piston", fs=10); C = (7.9, 2.2); blk(ax, 7.4, 1.8, 1.0, .8, "m"); V(ax, (7.9, 1.8), (7.9, .5), INK, 2.8); T(ax, 8.4, .8, "mg"); V(ax, (7.9, 2.6), (7.9, 3.6), GREEN, 2.8); T(ax, 8.3, 3.4, "N", GREEN); V(ax, (6.9, 2.7), (6.9, 1.6), RED, 2.4); T(ax, 6.55, 2.2, "a", RED); T(ax, 7.9, -.7, "at the top: mg – N = mω²A", fs=10); return save(fig, path)


ALL = {k: globals()[k] for k in "springs3 floats line vxax combos shadow ucm phase shmgraphs compose three energy pend twop torsion damped forced exg piston".split()}
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
