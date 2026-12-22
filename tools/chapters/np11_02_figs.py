"""Diagrams for Notes - Physics XI, Ch 2 Mathematical Methods."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2


def types(path):
    fig, ax = canvas(W, None, (0, 12), (-.6, 4.0))
    V(ax, (.4, 3.2), (2.9, 3.2), BLUE); V(ax, (2.9, 2.4), (.4, 2.4), RED); T(ax, 1.65, 3.55, r"$\vec{A}$", BLUE, 14); T(ax, 1.65, 2.75, r"$\vec{B}=-\vec{A}$", RED, 13); T(ax, 1.65, 1.85, "(a) Negative vector", fs=10.5)
    V(ax, (.4, .8), (2.9, .8), BLUE); V(ax, (.4, .15), (2.9, .15), RED); T(ax, 3.2, .8, r"$\vec{A}$", BLUE, 14); T(ax, 3.2, .15, r"$\vec{B}$", RED, 14); T(ax, 1.65, -.35, "(b) Equal vectors", fs=10.5)
    O = (4.6, .5); axes(ax, O, 3.0, 2.9, "x", "y"); P = (7.0, 2.6); V(ax, O, P, RED, 2.4); T(ax, 7.2, 2.8, "P (x, y)"); T(ax, 5.6, 1.85, r"$\vec{r}$", RED, 15); L(ax, P, (7.0, .5), ls=":", c=GREY); L(ax, P, (4.6, 2.6), ls=":", c=GREY); T(ax, 6.0, -.35, "(c) Position vector", fs=10.5)
    O = (9.6, 1.3); V(ax, O, (11.8, 1.3), INK, 1.3); V(ax, O, (9.6, 3.6), INK, 1.3); V(ax, O, (8.5, .2), INK, 1.3)
    V(ax, O, (10.6, 1.3), RED, 2.8); V(ax, O, (9.6, 2.3), GREEN, 2.8); V(ax, O, (9.02, .72), BLUE, 2.8)
    T(ax, 10.4, 1.65, r"$\hat{i}$", RED, 15); T(ax, 9.9, 2.2, r"$\hat{j}$", GREEN, 15); T(ax, 9.45, .65, r"$\hat{k}$", BLUE, 15); T(ax, 11.7, 1.05, "x"); T(ax, 9.35, 3.5, "y"); T(ax, 8.65, .0, "z"); T(ax, 10.2, -.35, "(d) Unit vectors", fs=10.5)
    return save(fig, path)


def parallel(path):
    fig, ax = canvas(W, None, (0, 12), (-.5, 2.5)); k = .43
    for y, a, b, s, c in ((2.1, 0, 5, "5 cm", BLUE), (1.35, 0, 7, "7 cm", RED), (.6, 0, 12, "12 cm (resultant)", GREEN)): V(ax, (.4 + a * k, y), (.4 + b * k, y), c); T(ax, .4 + (a + b) / 2 * k, y + .24, s, c, 10.5)
    T(ax, 3.0, -.2, "(a) Parallel: magnitudes add", fs=10.5)
    k = .43
    for y, a, b, s, c in ((2.1, 0, 11, "11 N", BLUE), (1.35, 11, 6, "5 N", RED), (.6, 0, 6, "6 N (resultant)", GREEN)): V(ax, (6.9 + a * k, y), (6.9 + b * k, y), c); T(ax, 6.9 + (a + b) / 2 * k, y + .24, s, c, 10.5)
    T(ax, 9.3, -.2, "(b) Anti-parallel: magnitudes subtract", fs=10.5)
    return save(fig, path)


def triangle(path):
    fig, ax = canvas(W, None, (0, 12), (-.7, 3.6))
    V(ax, (.4, .3), (2.2, .3), BLUE, 2.2); V(ax, (.7, .9), (1.6, 2.9), RED, 2.2); T(ax, 1.3, .0, r"$\vec{A}$", BLUE, 14); T(ax, .85, 2.1, r"$\vec{B}$", RED, 14); T(ax, 1.35, -.5, "(a) Given vectors", fs=10.5)
    P, Q, S = (3.5, .3), (5.3, .3), (6.2, 2.3); V(ax, P, Q, BLUE, 2.2); V(ax, Q, S, RED, 2.2); V(ax, P, S, GREEN, 2.6); T(ax, 4.4, 0, r"$\vec{A}$", BLUE, 14); T(ax, 6.1, 1.2, r"$\vec{B}$", RED, 14); T(ax, 4.25, 1.65, r"$\vec{C}=\vec{A}+\vec{B}$", GREEN, 13); T(ax, 4.9, -.5, "(b) Triangle law", fs=10.5)
    P, Q, S = (9.0, .6), (10.8, .6), (11.7, 2.6); V(ax, P, Q, BLUE, 2.2); V(ax, Q, S, RED, 2.0, ls="--"); f = (9.9, 2.6); V(ax, P, f, RED, 2.2); V(ax, f, Q, GREEN, 2.6); T(ax, 9.9, .28, r"$\vec{A}$", BLUE, 14); T(ax, 9.1, 1.8, r"$\vec{B}$", RED, 14); T(ax, 9.75, 3.05, r"$\vec{A}-\vec{B}$", GREEN, 13); V(ax, (10.0, 2.85), (10.25, 1.95), GREEN, 1); T(ax, 9.95, -.5, "(c) Subtraction: tip of B to tip of A", fs=10.5)
    return save(fig, path)


def laws(path):
    fig, ax = canvas(W, None, (0, 12), (-.7, 3.5))
    O, A, B, C = (.6, .3), (3.4, .3), (4.4, 2.7), (1.6, 2.7)
    for p, q, c in ((O, A, BLUE), (A, B, RED), (O, C, RED), (C, B, BLUE), (O, B, GREEN)): V(ax, p, q, c, 2.2)
    for x, y, s, c in ((2.0, 0, r"$\vec{P}$", BLUE), (4.25, 1.4, r"$\vec{Q}$", RED), (.75, 1.6, r"$\vec{Q}$", RED), (3.0, 3.02, r"$\vec{P}$", BLUE), (2.15, 1.8, r"$\vec{R}$", GREEN)): T(ax, x, y, s, c, 14)
    for p, s in ((( .35, .2), "O"), ((3.65, .2), "A"), ((4.65, 2.8), "B"), ((1.35, 2.8), "C")): T(ax, *p, s, fs=10.5)
    T(ax, 2.5, -.5, "(a) Commutative law", fs=10.5)
    O, P, Q, R = (6.6, .3), (7.4, 2.7), (10.2, 2.7), (11.4, .3)
    for p, q, c in ((O, P, BLUE), (P, Q, RED), (Q, R, ORANGE), (O, R, GREEN), (O, Q, GREY), (P, R, GREY)): V(ax, p, q, c, 2.2)
    for x, y, s, c in ((6.7, 1.6, r"$\vec{A}$", BLUE), (8.8, 3.02, r"$\vec{B}$", RED), (11.15, 1.6, r"$\vec{C}$", ORANGE), (9.0, -.02, r"$\vec{R}$", GREEN)): T(ax, x, y, s, c, 14)
    T(ax, 7.95, 1.38, r"$\vec{A}+\vec{B}$", GREY, 11, rot=33, bg="white"); T(ax, 10.05, 1.38, r"$\vec{B}+\vec{C}$", GREY, 11, rot=-31, bg="white")
    for p, s in (((6.35, .2), "O"), ((7.2, 2.95), "P"), ((10.45, 2.9), "Q"), ((11.7, .2), "R")): T(ax, *p, s, fs=10.5)
    T(ax, 9, -.5, "(b) Associative law", fs=10.5)
    return save(fig, path)


def polygon(path):
    fig, ax = canvas(5.6, None, (0, 8), (-.4, 4.4)); P = [(.8, .3), (4.4, .3), (6.6, 1.6), (5.2, 3.7), (1.8, 3.2)]; n = "OABCD"; col = [BLUE, RED, ORANGE, PURPLE]
    for i in range(4): V(ax, P[i], P[i + 1], col[i], 2.2)
    V(ax, P[0], P[4], GREEN, 2.8); V(ax, P[0], P[2], GREY, 1.4, ls="--"); V(ax, P[0], P[3], GREY, 1.4, ls="--")
    for (x, y), s in zip(((.55, .2), (4.5, .0), (6.9, 1.6), (5.4, 3.95), (1.55, 3.4)), n): T(ax, x, y, s)
    for x, y, s, c in ((2.6, 0, r"$\vec{A_1}$", BLUE), (5.8, .7, r"$\vec{A_2}$", RED), (6.3, 2.8, r"$\vec{A_3}$", ORANGE), (3.4, 3.75, r"$\vec{A_4}$", PURPLE), (.9, 1.9, r"$\vec{A_5}$", GREEN)): T(ax, x, y, s, c, 14)
    T(ax, 3.9, 1.35, r"$\vec{A_1}+\vec{A_2}$", GREY, 11, bg="white"); T(ax, 3.45, 2.3, r"$\vec{A_1}+\vec{A_2}+\vec{A_3}$", GREY, 11, bg="white")
    return save(fig, path)


def parallelogram(path):
    fig, ax = canvas(5.8, None, (0, 8.4), (-.6, 3.6)); O, A, B = (.6, .3), (4.4, .3), (2.2, 2.9); C = (6.0, 2.9); D = (6.0, .3)
    V(ax, O, A, BLUE, 2.4); V(ax, O, B, RED, 2.4); V(ax, O, C, GREEN, 2.8); L(ax, B, C, ls="--"); L(ax, A, C, ls="--"); L(ax, A, (6.6, .3), ls=":"); L(ax, C, D, ls=":"); right(ax, D, C, A)
    ang(ax, O, .75, 0, 58.4, None); T(ax, 1.55, .95, "θ"); ang(ax, O, 1.75, 0, 25.7, "α", 1.13); ang(ax, A, .5, 0, 58.4, "θ", 1.5); ang(ax, O, 1.3, 25.7, 58.4, "β", 1.2)
    for p, s in (((.35, .2), "O"), ((4.4, .02), "A"), ((2.0, 3.1), "B"), ((6.25, 3.1), "C"), ((6.0, .0), "D")): T(ax, *p, s)
    T(ax, 2.6, 0, r"$\vec{P}$", BLUE, 15); T(ax, 1.1, 1.9, r"$\vec{Q}$", RED, 15); T(ax, 3.9, 2.25, r"$\vec{R}$", GREEN, 15); T(ax, 4.85, 1.85, "Q", RED); T(ax, 6.75, 1.6, "Q sin θ", RED); T(ax, 5.3, -.3, "Q cos θ", RED)
    return save(fig, path)


def boat(path):
    fig, ax = canvas(4.6, None, (-1.6, 5.4), (-.5, 4.9)); ax.fill_between([-1.4, 5.2], 0, 4.3, color="#D6ECF5", zorder=0); L(ax, (-1.4, 0), (5.2, 0), lw=2); L(ax, (-1.4, 4.3), (5.2, 4.3), lw=2)
    O, A, B = (1.2, 0), (1.2, 4.0), (2.2, 4.0); V(ax, O, A, BLUE, 2.4); V(ax, A, B, RED, 2.4); V(ax, O, B, GREEN, 2.8); ang(ax, O, 1.6, 76, 90, None); T(ax, 1.37, 1.95, "α")
    T(ax, .2, 2.0, "boat\n20 km/h", BLUE, 10.5); T(ax, 1.8, 4.6, "stream 5 km/h", RED, 10.5); T(ax, 3.2, 2.0, "R = 20.6 km/h", GREEN, 10.5)
    T(ax, 1.2, -.25, "O"); T(ax, .95, 3.85, "A"); T(ax, 2.4, 3.8, "B"); V(ax, (4.4, 2.8), (4.4, 3.6), INK, 1.4); T(ax, 4.4, 3.85, "N", fs=10); V(ax, (4.4, 2.8), (5.0, 2.8), INK, 1.4); T(ax, 5.12, 3.02, "E", fs=10)
    return save(fig, path)


def resolve(path):
    fig, ax = canvas(W, None, (0, 12), (-.8, 4.3)); O = (.9, .4); axes(ax, O, 4.4, 3.6, "x", "y"); C = (4.3, 3.2)
    V(ax, O, C, GREEN, 2.8); V(ax, O, (4.3, .4), BLUE, 2.4); V(ax, O, (.9, 3.2), RED, 2.4); L(ax, C, (4.3, .4), ls="--", c=GREY); L(ax, C, (.9, 3.2), ls="--", c=GREY); ang(ax, O, .9, 0, 39.5, "θ", 1.3)
    T(ax, 4.55, 3.35, "C"); T(ax, 4.3, .12, "A"); T(ax, .62, 3.2, "B"); T(ax, 2.4, 2.1, r"$\vec{R}$", GREEN, 15); T(ax, 2.4, .02, r"$R_x=R\,\cos\theta$", BLUE, 12); T(ax, .3, 1.75, r"$R_y=R\,\sin\theta$", RED, 12, rot=90); T(ax, 3.0, -.55, "(a) Two dimensions", fs=10.5)
    # 3D box
    O = np.array([7.9, 1.2]); i, j, k = np.array([2.6, 0]), np.array([0, 2.1]), np.array([-.95, -.95])
    for a, s, d in ((i, "x", (.2, -.2)), (j, "y", (-.25, .1)), (k, "z", (-.2, -.1))): e = O + a * 1.35; V(ax, O, e, INK, 1.3); T(ax, *(e + np.array(d)), s)
    c = O + i + j + k
    for a, b in ((i, j), (i, k), (j, i), (j, k), (k, i), (k, j)): L(ax, O + a, O + a + b, c=GREY, lw=1, ls="--")
    for a, b in ((i + j, k), (i + k, j), (j + k, i)): L(ax, O + a, O + a + b, c=GREY, lw=1, ls="--")
    V(ax, O, c, GREEN, 2.8); V(ax, O, O + i, BLUE, 2.4); V(ax, O, O + j, RED, 2.4); V(ax, O, O + k, ORANGE, 2.4)
    T(ax, 10.05, .97, r"$R_x\hat{i}$", BLUE, 12.5); T(ax, 7.35, 2.85, r"$R_y\hat{j}$", RED, 12.5); T(ax, 7.75, .42, r"$R_z\hat{k}$", ORANGE, 12.5); T(ax, 8.55, 1.95, r"$\vec{R}$", GREEN, 15); T(ax, 9.3, -.55, "(b) Three dimensions", fs=10.5)
    return save(fig, path)


def dotp(path):
    fig, ax = canvas(W, None, (0, 12), (-.8, 3.6)); O = (.6, .4); P, Q = (5.0, .4), (3.4, 3.0)
    V(ax, O, P, BLUE, 2.4); V(ax, O, Q, RED, 2.4); L(ax, Q, (3.4, .4), ls="--", c=GREY); right(ax, (3.4, .4), Q, P); ang(ax, O, .8, 0, 42.9, "θ", 1.3); T(ax, .35, .3, "O"); T(ax, 5.2, .45, r"$\vec{P}$", BLUE, 15); T(ax, 3.5, 3.25, r"$\vec{Q}$", RED, 15); dim(ax, (.6, -.05), (3.4, -.05), "Q cos θ"); T(ax, 2.8, -.6, "(a) Projection of Q on P", fs=10.5)
    L(ax, (6.4, .3), (11.8, .3), lw=2); rect(ax, 6.7, .55, 1.5, .6, fc=LR); circ(ax, (7.05, .5), .19, fc="#555"); circ(ax, (7.85, .5), .19, fc="#555"); V(ax, (8.2, .85), (10.0, 2.45), RED, 2.6); V(ax, (8.2, .85), (10.0, .85), BLUE, 1.8, ls="--"); L(ax, (10.0, 2.45), (10.0, .85), ls=":", c=GREY); ang(ax, (8.2, .85), .6, 0, 41.6, "θ", 1.35)
    T(ax, 10.2, 2.65, r"$\vec{F}$", RED, 15); T(ax, 10.65, .85, "F cos θ", BLUE); V(ax, (6.8, -.05), (11.4, -.05), GREEN, 2); T(ax, 9.1, -.27, r"displacement  $\vec{S}$", GREEN, 11) ; T(ax, 9.1, -.65, r"(b) Work  W = $\vec{F}\cdot\vec{S}$ = F S cos θ", fs=10.5)
    return save(fig, path)


def crossp(path):
    fig, ax = canvas(W, None, (0, 12), (-1.2, 4.6))
    def f(x, sgn, s, t):
        O = np.array([x, 1.9]); poly(ax, [O + (-.5, -.15), O + (2.0, -.9), O + (3.0, .2), O + (.5, .95)], fc=LB, ec="none", z=0)
        V(ax, O, O + (2.1, -.55), BLUE, 2.2); V(ax, O, O + (2.1, .5), RED, 2.2); V(ax, O, O + (0, 2.2 * sgn), GREEN, 2.8); T(ax, x + 2.35, 1.35, r"$\vec{P}$", BLUE, 14); T(ax, x + 2.35, 2.5, r"$\vec{Q}$", RED, 14); T(ax, x - (.15 if sgn > 0 else .6), 1.9 + (2.45 if sgn > 0 else 1.9) * sgn, s, GREEN, 14)
        a = np.radians(np.linspace(-14, 13, 20) if sgn > 0 else np.linspace(13, -14, 20)); X, Y = x + 1.15 * np.cos(a), 1.9 + 1.15 * np.sin(a); curve(ax, X, Y, INK, 1.4); V(ax, (X[-3], Y[-3]), (X[-1], Y[-1]), INK, 1.4, ms=11); T(ax, x + 1.4, 1.88, "θ")
        T(ax, x + 1.2, -.95, t, fs=10.5); right(ax, O, O + (0, sgn), O + (2.1, -.55 if sgn < 0 else .5), .22)
    f(.9, 1, r"$\vec{P}\times\vec{Q}$", "(a) turn P to Q: up"); f(4.9, -1, r"$\vec{Q}\times\vec{P}$", "(b) turn Q to P: down")
    c = (10.2, 2.2); r = 1.15
    for i, (s, col) in enumerate(((r"$\hat{i}$", RED), (r"$\hat{j}$", GREEN), (r"$\hat{k}$", BLUE))):
        a = 90 - 120 * i; T(ax, *pt(c, r, a), s, col, 17); t = np.radians(np.linspace(a - 22, a - 98, 25)); X, Y = c[0] + r * np.cos(t), c[1] + r * np.sin(t); curve(ax, X, Y, INK, 1.6); V(ax, (X[-3], Y[-3]), (X[-1], Y[-1]), INK, 1.6)
    T(ax, 10.2, -.95, "(c) cyclic order: +", fs=10.5)
    return save(fig, path)


def area(path):
    fig, ax = canvas(4.8, None, (0, 7), (-.5, 3.4)); O, A, B, C = (.6, .3), (4.4, .3), (2.0, 2.8), (5.8, 2.8); poly(ax, [O, A, C, B], fc=LY); V(ax, O, A, BLUE, 2.4); V(ax, O, B, RED, 2.4); L(ax, B, (2.0, .3), ls="--"); right(ax, (2.0, .3), B, A); ang(ax, O, .6, 0, 60.8, "θ", 1.45)
    for p, s in (((.35, .2), "O"), ((4.55, .1), "A"), ((1.8, 3.0), "B"), ((6.0, 3.0), "C"), ((2.0, .02), "D")): T(ax, *p, s)
    T(ax, 3.1, 0, r"$\vec{P}$", BLUE, 14); T(ax, .95, 1.75, r"$\vec{Q}$", RED, 14); T(ax, 2.9, 1.5, "h = Q sin θ"); return save(fig, path)


def deriv(path):
    fig, ax = canvas(W, None, (0, 12), (-.7, 4.2)); f = lambda x: .35 + .16 * x**2
    for ox, m in ((.7, 0), (6.9, 1)):
        axes(ax, (ox, .3), 4.6, 3.6, "x", "y"); x = np.linspace(.3, 4.2, 80); curve(ax, ox + x, .3 + f(x), BLUE, 2.2); a, b = 1.7, 3.5; A, B = (ox + a, .3 + f(a)), (ox + b, .3 + f(b)); dot(ax, A, c=RED); T(ax, A[0] - .15, A[1] + .3, "A")
        L(ax, A, (A[0], .3), ls=":", c=GREY); T(ax, A[0], .05, "x₀", fs=10.5)
        if not m:
            dot(ax, B, c=RED); s = (B[1] - A[1]) / (b - a); L(ax, (A[0] - .7, A[1] - .7 * s), (B[0] + .4, B[1] + .4 * s), c=RED, lw=1.6); L(ax, A, (B[0], A[1]), B, ls="--", c=GREY); T(ax, B[0] - .2, B[1] + .25, "B"); L(ax, B, (B[0], .3), ls=":", c=GREY); T(ax, B[0], .05, "x₀ + Δx", fs=10.5); T(ax, (A[0] + B[0]) / 2, A[1] - .22, "Δx"); T(ax, B[0] + .32, (A[1] + B[1]) / 2, "Δy"); ang(ax, A, .6, 0, np.degrees(np.arctan(s)), "θ", 1.35)
        else:
            s = .32 * a; L(ax, (A[0] - 1.3, A[1] - 1.3 * s), (A[0] + 2.4, A[1] + 2.4 * s), c=RED, lw=1.8); T(ax, A[0] - .95, A[1] - 1.3 * s - .05, "P"); T(ax, A[0] + 2.6, A[1] + 2.4 * s, "Q"); T(ax, ox + 2.1, 2.7, "tangent:\nslope = dy/dx", RED, 10.5)
        T(ax, ox + 2.2, -.45, "(b) Δx → 0: rate at x₀" if m else "(a) Average rate = Δy/Δx = tan θ", fs=10.5)
    return save(fig, path)


def integ(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 4.2)); ox = .9; axes(ax, (ox, .3), 4.4, 3.6, "x", "y"); a, b = 1.4, 3.2; g = lambda x: .85 * x
    poly(ax, [(ox + a, .3), (ox + b, .3), (ox + b, .3 + g(a)), (ox + a, .3 + g(a))], fc=LB, ec="none", z=1); poly(ax, [(ox + a, .3 + g(a)), (ox + b, .3 + g(a)), (ox + b, .3 + g(b))], fc=LR, ec="none", z=1); L(ax, (ox, .3), (ox + 4.0, .3 + g(4.0)), c=BLUE, lw=2.2)
    L(ax, (ox + a, .3), (ox + a, .3 + g(a)), (ox + b, .3 + g(a)), lw=1.2); L(ax, (ox + b, .3), (ox + b, .3 + g(b)), lw=1.2)
    for y, s in ((g(a), "f(a)"), (g(b), "f(b)")): L(ax, (ox, .3 + y), (ox + (a if y == g(a) else b), .3 + y), ls=":", c=GREY); T(ax, ox - .4, .3 + y, s, fs=10)
    for p, s in (((ox + a - .1, .3 + g(a) + .28), "A"), ((ox + b - .15, .3 + g(b) + .25), "B"), ((ox + b + .22, .3 + g(a)), "C"), ((ox + a, .06), "a"), ((ox + b, .06), "b")): T(ax, *p, s)
    T(ax, 3.0, -.65, "(a) Straight line: rectangle + triangle", fs=10.5)
    ox = 7.0; axes(ax, (ox, .3), 4.6, 3.6, "x", "y"); h = lambda x: 1.1 + 1.0 / (1 + np.exp(-2.4 * (x - 2.1))) + .22 * x; x = np.linspace(.3, 4.2, 100); curve(ax, ox + x, .3 + h(x), BLUE, 2.2); a, b, n = .9, 3.7, 12; w = (b - a) / n
    for i in range(n): xi = a + i * w; rect(ax, ox + xi, .3, w, h(xi + w / 2), fc=LY if i != 7 else LR, lw=.8)
    T(ax, ox + a, .06, "a"); T(ax, ox + b, .06, "b"); i = 7; T(ax, ox + 1.5, 3.4, "strip area\n= f(xᵢ) Δx", RED, 10.5); V(ax, (ox + 1.9, 3.05), (ox + a + 7.5 * w, 1.9), RED, 1.2); T(ax, 9.2, -.65, "(b) Any curve: sum of thin strips", fs=10.5)
    return save(fig, path)


ALL = dict(types=types, parallel=parallel, triangle=triangle, laws=laws, polygon=polygon, parallelogram=parallelogram, boat=boat, resolve=resolve, dotp=dotp, crossp=crossp, area=area, deriv=deriv, integ=integ)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
