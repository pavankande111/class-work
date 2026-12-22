"""Diagrams for Notes - Physics XII, Ch 3 Kinetic Theory of Gases and Radiation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2
sn, cs = (lambda d: np.sin(np.radians(d))), (lambda d: np.cos(np.radians(d)))
def P2(p, r, a): return np.array(p, float) + r * np.array([cs(a), sn(a)])
def wave(ax, p, q, c=ORANGE, a=.1, n=5, lw=1.7, ms=11):
    """wavy heat ray p -> q"""
    p, q = np.array(p, float), np.array(q, float); l = np.hypot(*(q - p)); u = (q - p) / l; v = np.array([-u[1], u[0]]); t = np.linspace(0, l - .3, 120); X = p + np.outer(t, u) + np.outer(a * np.sin(2 * np.pi * n * t / (l - .3)), v); ax.plot(X[:, 0], X[:, 1], color=c, lw=lw, zorder=4); V(ax, tuple(p + (l - .32) * u), tuple(q), c, lw, ms=ms)


def gaslaws(path):
    fig, ax = canvas(W, None, (0, 17.4), (-1.9, 3.8)); x = np.linspace(.75, 3.1, 80)
    axes(ax, (.6, 0), 3.4, 3.0, "V", "P"); curve(ax, .6 + x, 2.0 / x); curve(ax, .6 + x[15:], 3.2 / x[15:], RED); T(ax, 3.7, 1.55, "$T_2$", RED, 12); T(ax, 3.5, .4, "$T_1$", BLUE, 12); T(ax, 2.2, -.95, "(a) Boyle’s law", fs=10); T(ax, 2.2, -1.55, "T constant", GREY, 9.5)
    axes(ax, (5.0, 0), 3.2, 3.0, "T (K)", "V"); L(ax, (5.0, 0), (7.8, 2.5), c=BLUE, lw=2.2); T(ax, 6.5, -.95, "(b) Charles’ law", fs=10); T(ax, 6.5, -1.55, "P constant", GREY, 9.5)
    axes(ax, (9.3, 0), 3.2, 3.0, "T (K)", "P"); L(ax, (9.3, 0), (12.1, 2.5), c=BLUE, lw=2.2); T(ax, 10.8, -.95, "(c) Gay-Lussac’s law", fs=10); T(ax, 10.8, -1.55, "V constant", GREY, 9.5)
    axes(ax, (13.7, 0), 3.5, 3.0, "P", "PV/nRT"); L(ax, (13.7, 1.4), (16.9, 1.4), c=INK, lw=2.2, ls="--"); t = np.linspace(0, 3, 60); curve(ax, 13.7 + t, 1.4 - .75 * t * np.exp(-1.1 * t) + .13 * t**2, RED); curve(ax, 13.7 + t, 1.4 - .16 * t * np.exp(-.6 * t) + .04 * t**2, ORANGE); T(ax, 13.45, 1.4, "1", fs=10); T(ax, 16.55, 1.15, "ideal", fs=9.5); T(ax, 15.5, 2.65, "low T", RED, 9.5); T(ax, 14.75, 1.65, "high T", ORANGE, 9.5); T(ax, 15.4, -.95, "(d) ideal and real gas", fs=10); return save(fig, path)


def gas(path):
    fig, ax = canvas(6.6, None, (0, 13.2), (-1.0, 5.0)); rng = np.random.default_rng(4); rect(ax, .4, .2, 5.4, 4.4, fc="white", lw=2)
    P = []
    while len(P) < 60:
        p = rng.uniform((.6, .4), (5.6, 4.4))
        if all(np.hypot(*(p - q)) > .42 for q in P): P.append(p)
    for p in P: dot(ax, tuple(p), c=BLUE, r=4)
    T(ax, 3.1, -.5, "(a) molecules spread in the container", fs=10.5); rect(ax, 7.2, .2, 5.4, 4.4, fc="white", lw=2)
    Q = [(7.9, 1.0), (9.0, 3.4), (10.4, 2.0), (9.6, .8), (11.4, 1.3), (10.6, 3.9), (12.1, 3.2)]
    for a, b in zip(Q, Q[1:]): ray(ax, a, b, RED, 1.8)
    for q in Q[1:-1]: circ(ax, (q[0] + .12, q[1] + (.16 if q[1] > 2.2 else -.16)), .13, fc=LB, ec=BLUE, lw=1.2)
    dot(ax, Q[0], c=RED, r=7); T(ax, 8.1, 2.4, r"$\lambda_1$", RED, 13); T(ax, 10.1, 2.8, r"$\lambda_2$", RED, 13); T(ax, 9.7, 1.6, r"$\lambda_3$", RED, 13); T(ax, 9.9, -.5, "(b) zig-zag path of one molecule", fs=10.5); return save(fig, path)


def mfp(path):
    fig, ax = canvas(6.4, None, (0, 12), (-.9, 3.9)); rect(ax, 1.4, .6, 9.0, 2.0, fc=LB, ec="none", z=0); L(ax, (1.4, 2.6), (10.4, 2.6), c=BLUE, ls="--"); L(ax, (1.4, .6), (10.4, .6), c=BLUE, ls="--"); ell(ax, (10.4, 1.6), .6, 2.0, fc="#BBD7EE", ec=BLUE); ell(ax, (1.4, 1.6), .6, 2.0, fc="#BBD7EE", ec=BLUE)
    circ(ax, (1.4, 1.6), .5, fc=LR, ec=RED, z=4); V(ax, (1.9, 1.6), (3.6, 1.6), RED, 2.4); T(ax, 2.8, 1.95, "v", RED)
    circ(ax, (5.2, 2.3), .5, fc=LGR); circ(ax, (7.8, .9), .5, fc=LGR); circ(ax, (6.5, 3.2), .5, fc="white", ec=GREY); T(ax, 7.6, 3.25, "missed", GREY, 10); T(ax, 5.2, 1.45, "hit", fs=10); T(ax, 7.8, 1.7, "hit", fs=10); dim(ax, (11.05, .6), (11.05, 2.6), "2d", (.0, 0)); dim(ax, (1.4, .1), (10.4, .1), "vt"); T(ax, 6, -.6, "molecules with centres inside this cylinder are hit", fs=10.5); return save(fig, path)


def box(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.5, 5.6)); a, b = np.array([1.5, .7]), 3.0; k = np.array([1.2, 1.1]); F = lambda x, y, z: tuple(a + np.array([x * b, z * b]) + y * k)
    poly(ax, [F(1, 0, 0), F(1, 1, 0), F(1, 1, 1), F(1, 0, 1)], fc="#B9B9B9", z=1); [L(ax, *q) for q in ([F(0, 0, 0), F(1, 0, 0), F(1, 0, 1), F(0, 0, 1), F(0, 0, 0)], [F(0, 0, 1), F(0, 1, 1), F(1, 1, 1), F(1, 0, 1)], [F(1, 0, 0), F(1, 1, 0), F(1, 1, 1)])]; [L(ax, *q, ls="--", lw=1.2) for q in ([F(0, 0, 0), F(0, 1, 0), F(1, 1, 0)], [F(0, 1, 0), F(0, 1, 1)])]
    V(ax, F(0, 0, 0), (6.6, .7), INK, 1.4, ms=11); V(ax, F(0, 0, 0), (1.5, 5.0), INK, 1.4, ms=11); V(ax, F(1, 1, 0), tuple(np.array(F(1, 1, 0)) + (.0001, 0)), INK, .1, ms=1); T(ax, 6.7, .4, "x"); T(ax, 1.2, 5.0, "z"); V(ax, F(0, 1, 1), tuple(np.array(F(0, 1, 1)) + .6 * k), INK, 1.4, ms=11); T(ax, 3.6, 5.45, "y"); T(ax, 1.25, .45, "O", fs=10); dim(ax, (1.5, .25), (4.5, .25), "L"); T(ax, 5.35, .95, "L", fs=11)
    dot(ax, (2.6, 2.4), c=RED, r=8); V(ax, (2.6, 2.4), (4.0, 2.75), RED, 2.4); T(ax, 3.2, 2.95, r"$\vec{v}$", RED, 13); T(ax, 2.5, 2.0, "m", RED, 11); T(ax, 5.1, 2.6, "area\n$L^2$", fs=10); T(ax, 3.8, -.9, "(a) gas in a cubical box", fs=10.5)
    hatch(ax, (12.6, .3), (12.6, 4.7), -1, 16, .25); T(ax, 13.45, 2.5, "wall", fs=10); o = np.array([12.6, 2.5]); p, q = o + (-3.4, -1.7), o + (-3.4, 1.7); ray(ax, tuple(p), tuple(o), RED, 2.0, .7); ray(ax, tuple(o), tuple(q), RED, 2.0, .6); L(ax, (8.6, 2.5), (12.6, 2.5), c=GREY, ls="--", lw=1.1); dot(ax, tuple(p), c=RED, r=7); dot(ax, tuple(q), c=RED, r=7)
    V(ax, tuple(p), tuple(p + (1.2, 0)), BLUE, 2.0); T(ax, *(p + (1.55, -.1)), "$v_x$", BLUE, 12); V(ax, tuple(p), tuple(p + (0, .8)), GREEN, 2.0); T(ax, *(p + (-.35, .6)), "$v_y$", GREEN, 12); V(ax, tuple(q), tuple(q + (-1.2, 0)), BLUE, 2.0); T(ax, *(q + (-1.6, -.05)), "$-v_x$", BLUE, 12); V(ax, tuple(q), tuple(q + (0, .8)), GREEN, 2.0); T(ax, *(q + (.4, .6)), "$v_y$", GREEN, 12); T(ax, 10.9, -.9, "(b) only $v_x$ is reversed at the wall", fs=10.5); return save(fig, path)


def maxwell(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.7, 4.6)); f = lambda v, a: v * v * np.exp(-(v / a)**2) / a**3; a = 1.75; s = 3.6 / f(a, a) ; x = np.linspace(0, 6.2, 200); axes(ax, (.8, 0), 6.4, 3.9, "speed v", "$n_v$"); curve(ax, .8 + x, s * f(x, a), BLUE, 2.4); m = (x > 3.2) & (x < 3.5); ax.fill_between(.8 + x[m], 0, s * f(x[m], a), color="#8FB8DE", zorder=1); T(ax, 5.35, 1.6, "area $n_v\\,dv$", BLUE, 11); V(ax, (4.9, 1.4), (4.2, .8), BLUE, 1.2, ms=9); dim(ax, (4.0, -.25), (4.3, -.25), "") if 0 else T(ax, 4.15, -.3, "dv", BLUE, 10)
    for k, n, c in ((1, "$v_p$", RED), (1.128, "$v_{av}$", GREEN), (1.2247, "$v_{rms}$", ORANGE)): L(ax, (.8 + a * k, 0), (.8 + a * k, s * f(a * k, a)), c=c, lw=1.5, ls="--")
    V(ax, (1.7, 4.2), (2.53, 3.62), RED, 1.2, ms=9); T(ax, 1.5, 4.35, "$v_p$", RED, 12); V(ax, (2.95, 4.25), (2.79, 3.55), GREEN, 1.2, ms=9); T(ax, 3.05, 4.45, "$v_{av}$", GREEN, 12); V(ax, (3.9, 3.9), (2.98, 3.4), ORANGE, 1.2, ms=9); T(ax, 4.35, 4.0, "$v_{rms}$", ORANGE, 12); T(ax, 3.9, -1.1, "(a) distribution of speeds at temperature T", fs=10.5)
    axes(ax, (8.4, 0), 6.0, 3.9, "speed v", "$n_v$"); x = np.linspace(0, 5.7, 200)
    for a, c, n, q in ((1.2, BLUE, "$T_1$", (9.0, 3.3)), (1.75, ORANGE, "$T_2$", (11.2, 2.4)), (2.4, RED, "$T_3$", (12.7, 1.5))): curve(ax, 8.4 + x, 2.45 * f(x, a) / f(1.2, 1.2) * 1.4 / 1.0 if 0 else 3.5 * f(x, a) / f(1.2, 1.2), c, 2.2); T(ax, *q, n, c, 13)
    T(ax, 12.8, 3.6, "$T_3>T_2>T_1$", fs=12); T(ax, 11.4, -1.1, "(b) effect of temperature", fs=10.5); return save(fig, path)


def dof(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.7, 4.0)); O = (2.2, 1.3)
    for d, n in (((1.9, 0), "x"), ((0, 1.9), "z"), ((1.1, 1.1), "y")): V(ax, O, (O[0] + d[0], O[1] + d[1]), GREY, 1.6, ms=11); T(ax, O[0] + 1.14 * d[0] + .08, O[1] + 1.12 * d[1], n, GREY)
    circ(ax, O, .38, fc=LR, ec=RED, z=5); T(ax, 2.3, -.5, "(a) monatomic: He", fs=10.5); T(ax, 2.3, -1.2, "3 translational = 3", RED, 10.5)
    O = (7.6, 1.3)
    for d, n in (((2.1, 0), "x"), ((0, 2.0), "z"), ((1.2, 1.2), "y")): L(ax, (O[0] - .55 * d[0], O[1] - .55 * d[1]), O, c=GREY, lw=1.2, ls="--"); V(ax, O, (O[0] + d[0], O[1] + d[1]), GREY, 1.6, ms=11); T(ax, O[0] + 1.1 * d[0] + .08, O[1] + 1.1 * d[1], n, GREY)
    L(ax, (6.7, 1.3), (8.5, 1.3), lw=4, z=3); [circ(ax, (x, 1.3), .34, fc=LB, ec=BLUE, z=5) for x in (6.7, 8.5)]; T(ax, 6.7, 1.3, "O", BLUE, 10); T(ax, 8.5, 1.3, "O", BLUE, 10)
    t = np.radians(np.linspace(200, 500, 60)); curve(ax, 7.6 + .42 * np.cos(t), 2.75 + .16 * np.sin(t), RED, 1.8, arrow=.96); T(ax, 7.05, 3.05, r"$\omega_z$", RED, 13); q = np.array([8.4, 2.1]); curve(ax, q[0] + .3 * np.cos(t + .5) * .7 + .1, q[1] + .3 * np.sin(t + .5), RED, 1.8, arrow=.96); T(ax, 9.05, 1.95, r"$\omega_y$", RED, 13)
    T(ax, 7.6, -.5, "(b) rigid diatomic: O$_2$, N$_2$", fs=10.5); T(ax, 7.6, -1.2, "3 translational + 2 rotational = 5", RED, 10.5)
    spring(ax, (12.0, 1.3), (14.2, 1.3), 6, .2); [circ(ax, (x, 1.3), .36, fc=LG, ec=GREEN, z=5) for x in (12.0, 14.2)]; V(ax, (11.6, 2.0), (12.4, 2.0), RED, 1.8, style="<|-|>", ms=11); V(ax, (13.8, 2.0), (14.6, 2.0), RED, 1.8, style="<|-|>", ms=11); dim(ax, (12.0, .5), (14.2, .5), "r"); T(ax, 13.1, 2.75, "vibration along the axis", RED, 10.5); T(ax, 13.1, -.5, "(c) vibrating diatomic", fs=10.5); T(ax, 13.1, -1.2, "extra energy terms: KE + PE = 2", RED, 10.5); return save(fig, path)


def mayer(path):
    fig, ax = canvas(6.8, None, (0, 13.6), (-2.4, 4.6))
    for x, up in ((1.0, 0), (7.8, 1)):
        h = 2.4; L(ax, (x, 4.0), (x, 0), (x + 3.0, 0), (x + 3.0, 4.0), lw=2.4); rect(ax, x + .04, 0, 2.92, h + .8 * up, fc=LB, ec="none", z=0); rect(ax, x + .04, h + .8 * up, 2.92, .3, fc=GREY, z=3); L(ax, (x + 1.5, h + .3 + .8 * up), (x + 1.5, 4.3), lw=4, c=GREY)
        if up: L(ax, (x, h), (x + 3.0, h), c=RED, ls="--"); dim(ax, (x + 3.45, h), (x + 3.45, h + .8), "dV", (.5, 0)); V(ax, (x + .7, h + .3), (x + .7, h + .78), RED, 2.0, ms=10)
        else: [poly(ax, [(x + (0 if s < 0 else 3.0), h + .3), (x + (.35 if s < 0 else 2.65), h + .3), (x + (.35 if s < 0 else 2.65), h + .55), (x + (0 if s < 0 else 3.0), h + .55)], fc=INK, z=4) for s in (-1, 1)]; T(ax, x + 3.95, h + .45, "piston\nfixed", fs=10)
        T(ax, x + 1.5, 1.5, "1 mole", BLUE, 11); T(ax, x + 1.5, .8, "T → T + dT", BLUE, 11)
        for k in (.6, 1.5, 2.4): V(ax, (x + k, -.85), (x + k, -.08), ORANGE, 2.4)
    T(ax, 2.5, -1.25, "$dQ_1$", ORANGE, 13); T(ax, 9.3, -1.25, "$dQ_2$", ORANGE, 13); T(ax, 2.9, -2.0, "(a) constant volume: $dQ_1=dE=C_V\\,dT$", fs=11); T(ax, 9.9, -2.0, "(b) constant pressure: $dQ_2=dE+P\\,dV=C_P\\,dT$", fs=11); return save(fig, path)


def art(path):
    fig, ax = canvas(6.2, None, (0, 12.4), (-.4, 5.0)); rect(ax, 5.0, .2, 2.2, 4.4, fc=LB, lw=2); wave(ax, (.8, 4.2), (5.0, 2.6), RED, .12, 7, 2.2); wave(ax, (5.0, 2.4), (1.2, .8), ORANGE, .11, 6, 1.8); wave(ax, (7.2, 2.3), (11.2, .9), GREEN, .1, 6, 1.6); T(ax, 1.7, 4.55, "incident, Q", RED, 11.5); T(ax, 1.6, .35, "reflected, $Q_r$", ORANGE, 11.5); T(ax, 10.3, 2.1, "transmitted, $Q_t$", GREEN, 11.5); T(ax, 6.1, 3.2, "absorbed\n$Q_a$", BLUE, 11.5); [dot(ax, p, c=ORANGE, r=3) for p in ((5.5, 1.4), (6.1, 1.7), (6.6, 1.2), (5.9, .9), (6.7, 2.2), (5.5, 2.1))]; return save(fig, path)


def ferry(path):
    fig, ax = canvas(W, None, (0, 15.4), (-.2, 6.2)); c = np.array([4.9, 3.0]); g = 5; t = np.radians(np.linspace(g, 360 - g, 200))
    for r, col, lw in ((2.75, GREY, 5), (2.25, INK, 6)): ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), color=col, lw=lw, zorder=3, solid_capstyle="butt")
    for s in (1, -1): L(ax, P2(c, 2.2, s * g), P2(c, 2.8, s * g), lw=4)
    poly(ax, [P2(c, 2.2, 166), c + (-1.35, 0), P2(c, 2.2, 194)], fc=INK, z=3)
    a = c + (3.4, .0); R = [a, c + (-1.62, .12), P2(c, 2.17, 60), P2(c, 2.17, 250), P2(c, 2.17, 140), P2(c, 2.17, 312), P2(c, 2.17, 100), P2(c, 2.17, 215)]
    for i, (p, q) in enumerate(zip(R, R[1:])): ray(ax, tuple(p), tuple(q), RED, 2.0 - .2 * i, .45)
    V(ax, tuple(c + (4.3, 0)), tuple(c + (2.9, 0)), RED, 2.4)
    def lab(p, q, s, ha="left"): L(ax, p, q, c=INK, lw=1); dot(ax, q, r=2.5); T(ax, p[0] + (.12 if ha == "left" else -.12), p[1], s, fs=10, ha=ha)
    lab((7.6, 4.0), tuple(P2(c, 2.5, 5)), "small hole (aperture)"); lab((7.2, 5.4), tuple(P2(c, 2.75, 40)), "outer surface silvered"); lab((7.4, .9), tuple(P2(c, 2.22, 328)), "inside coated with lamp black"); lab((2.0, .3), tuple(P2(c, 2.5, 225)), "vacuum", "right"); lab((1.9, 5.0), tuple(c + (-1.8, .2)), "conical\nprojection", "right"); T(ax, 9.3, 3.0, "incident radiation", RED, 10, ha="left")
    b = (12.9, 2.6) if 0 else None; return save(fig, path)


def cavity(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 4.6)); rect(ax, .8, .2, 4.6, 3.9, fc="#D9D9D9", lw=2); t = np.linspace(0, 2 * np.pi, 100); ax.fill(2.8 + 1.45 * np.cos(t) + .1 * np.cos(3 * t), 2.1 + 1.35 * np.sin(t), color="white", ec=INK, lw=1.8, zorder=2); rect(ax, 4.15, 2.0, 1.4, .22, fc="white", ec="white", z=3); L(ax, (4.2, 2.22), (5.4, 2.22), lw=1.4, z=4); L(ax, (4.2, 2.0), (5.4, 2.0), lw=1.4, z=4); Q = [(7.0, 2.13), (1.5, 1.85), (3.4, 3.35), (2.2, .82), (1.9, 3.15), (3.8, 1.2)]
    for i, (p, q) in enumerate(zip(Q, Q[1:])): ray(ax, p, q, RED, 2.0 - .22 * i, .4 if i else .25)
    T(ax, 6.7, 2.5, "ray", RED, 10); T(ax, 3.4, -.7, "(a) cavity as a blackbody (absorber)", fs=10.5)
    x = 8.4; rect(ax, x, .2, 4.0, 3.9, fc="#F2B8A0", lw=2); ax.fill(x + 1.9 + 1.4 * np.cos(t), 2.1 + 1.35 * np.sin(t), color="#FFF2CC", ec=INK, lw=1.8, zorder=2); rect(ax, x + 3.2, 1.98, .9, .26, fc="#FFF2CC", ec="#FFF2CC", z=3); T(ax, x + 1.9, 2.1, "hot walls,\ntemperature T", fs=10)
    for k in (-.8, 0, .8): wave(ax, (x + 4.05, 2.1 + .1 * k), (x + 5.8, 2.1 + k), ORANGE, .07, 4, 1.6)
    T(ax, 10.9, -.7, "(b) hot cavity radiator (emitter)", fs=10.5); return save(fig, path)


def surf(path):
    fig, ax = canvas(6.6, None, (0, 13.2), (-1.5, 4.2))
    for x, fc, n, a, b in ((3.2, "#F4F4F4", "(a) polished surface", 1.0, 2.4), (9.8, "#4A4A4A", "(b) black surface", 2.4, 1.0)):
        rect(ax, x - 1.3, .2, 2.6, 1.6, fc=fc, lw=2); T(ax, x, 1.0, "T", "white" if a > 2 else INK, 13); wave(ax, (x - 2.4, 3.6), (x - .7, 1.85), RED, .1, 5, 2.4); T(ax, x - 2.5, 3.95, "incident", RED, 10); wave(ax, (x - .4, 1.85), (x + .2, 3.7), ORANGE, .08, 4, b); T(ax, x + .3, 3.95, "reflected", ORANGE, 10); wave(ax, (x + .8, 1.85), (x + 2.3, 3.2), GREEN, .08, 4, a); T(ax, x + 2.4, 3.5, "emitted", GREEN, 10); T(ax, x, -.45, n, fs=10.5)
    T(ax, 3.2, -1.1, "poor absorber, poor emitter", RED, 10); T(ax, 9.8, -1.1, "good absorber, good emitter", RED, 10); return save(fig, path)


def prevost(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.6, 4.4))
    for x, n, s, fc, o, i, col in ((2.5, "hot tea", "(a) emits more than it absorbs: cools", "#D9A066", 2.6, 1.2, RED), (7.9, "ice", "(b) absorbs more: warms", "#CDE6F7", 1.2, 2.6, BLUE), (13.0, "room temp.", "(c) equal rates: T constant", LGR, 1.9, 1.9, GREEN)):
        poly(ax, [(x - .9, 0), (x + .9, 0), (x + 1.15, 1.6), (x - 1.15, 1.6)], fc=fc, lw=2, z=3); T(ax, x, .8, n, fs=10)
        for a in (35, 90, 145): u = np.array([cs(a), sn(a)]); p = np.array([x, 1.0]) + 1.15 * np.array([1.1, .9]) * u; v = np.array([-u[1], u[0]]) * .22; wave(ax, tuple(p + v), tuple(p + v + 1.4 * u), ORANGE, .07, 4, o); wave(ax, tuple(p - v + 1.4 * u), tuple(p - v), BLUE, .07, 4, i)
        T(ax, x, -.5, s, col, 9.2)
    wave(ax, (3.4, -1.25), (4.6, -1.25), ORANGE, .07, 4, 2); T(ax, 5.6, -1.25, "emitted", ORANGE, 10); wave(ax, (8.6, -1.25), (9.8, -1.25), BLUE, .07, 4, 2); T(ax, 10.9, -1.25, "absorbed", BLUE, 10); return save(fig, path)


def kirch(path):
    fig, ax = canvas(6.2, None, (0, 12.4), (-.3, 5.4)); rect(ax, .3, .2, 11.8, 4.9, fc="#FFF2CC", lw=5, ec=GREY); T(ax, 6.2, 4.65, "enclosure at temperature T", fs=11)
    for x, fc, n, tc in ((3.2, "#CFCFCF", "A", INK), (9.0, "#333333", "B", "white")):
        circ(ax, (x, 2.4), .85, fc=fc, lw=2, z=3); T(ax, x, 2.4, n, tc, 14)
    wave(ax, (1.0, 3.9), (2.6, 3.05), RED, .08, 5, 2.4); T(ax, 1.15, 4.2, "Q", RED); T(ax, 2.2, 1.0, "absorbs $aQ$", BLUE, 11.5); wave(ax, (4.05, 2.5), (5.6, 3.1), GREEN, .08, 5, 1.8); T(ax, 5.3, 3.55, "emits R", GREEN, 11); wave(ax, (6.8, 3.9), (8.4, 3.05), RED, .08, 5, 2.4); T(ax, 7.0, 4.2, "Q", RED); T(ax, 8.0, 1.0, "absorbs all Q", BLUE, 11); wave(ax, (9.85, 2.5), (11.5, 3.1), GREEN, .08, 5, 2.6); T(ax, 11.0, 3.55, "emits $R_B$", GREEN, 11.5); T(ax, 4.5, 1.6, "ordinary\nbody", fs=9.5); T(ax, 10.6, 1.5, "perfect\nblackbody", fs=9.5); return save(fig, path)


hP, c0, kB = 6.626e-34, 2.998e8, 1.381e-23
planck = lambda l, T: 2 * np.pi * hP * c0**2 / l**5 / (np.exp(np.minimum(hP * c0 / (l * kB * T), 600)) - 1)
def spectrum(path):
    fig = plt.figure(figsize=(6.4, 3.9)); ax = fig.add_axes([.09, .15, .88, .80]); l = np.linspace(60, 3000, 700); m = []
    ax.axvspan(400, 700, color="#FFF2CC", zorder=0)
    for T0, c in ((6000, RED), (5000, ORANGE), (4000, GREEN), (3000, BLUE)):
        y = planck(l * 1e-9, T0) / 1e13; ax.plot(l, y, color=c, lw=2.3); k = 2.898e6 / T0; v = planck(k * 1e-9, T0) / 1e13; m.append((k, v)); ax.plot([k], [v], "o", color=c, ms=5); ax.text(k + 90, v, f"{T0} K", color=c, fontsize=11, fontweight="bold") if T0 > 4500 else ax.annotate(f"{T0} K", ({4000: 1350, 3000: 1800}[T0], planck({4000: 1350, 3000: 1800}[T0] * 1e-9, T0) / 1e13), {4000: (1950, 3.0), 3000: (2350, 2.0)}[T0], color=c, fontsize=11, fontweight="bold", arrowprops=dict(arrowstyle="-", color=c))
    q = np.array(m); ax.plot(q[:, 0], q[:, 1], "--", color=INK, lw=1.3); ax.annotate("$\\lambda_{max}$ shifts to the left\nas T increases", (724.5, planck(724.5e-9, 4000) / 1e13), (1350, 5.4), fontsize=10.5, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=INK)); ax.text(410, 10.6, "visible", fontsize=10, fontweight="bold", color=GREY)
    ax.set_xlim(0, 3000); ax.set_ylim(0, 11.4); ax.set_yticks([]); ax.set_xlabel("wavelength λ (nm)", fontsize=11, fontweight="bold"); ax.set_ylabel("radiant power per unit wavelength", fontsize=10.5, fontweight="bold"); [ax.spines[s].set_visible(False) for s in ("top", "right")]; return save(fig, path)


def theories(path):
    fig = plt.figure(figsize=(5.4, 3.3)); ax = fig.add_axes([.10, .16, .86, .78]); l = np.linspace(100, 6000, 800); Tm = 2000; x = l * 1e-9; p = planck(x, Tm); s = p.max(); w = 2 * np.pi * hP * c0**2 / x**5 * np.exp(-np.minimum(hP * c0 / (x * kB * Tm), 600)); r = 2 * np.pi * c0 * kB * Tm / x**4
    ax.plot(l[::16], p[::16] / s, "o", color=INK, ms=4, zorder=5); ax.plot(l, p / s, color=RED, lw=2.4); ax.plot(l, w / s, "--", color=BLUE, lw=1.9); ax.plot(l, r / s, "--", color=GREEN, lw=1.9); ax.set_xlim(0, 6000); ax.set_ylim(0, 1.5)
    ax.text(3350, 1.22, "Rayleigh–Jeans: tends to\ninfinity at short λ", color=GREEN, fontsize=10, fontweight="bold"); ax.text(2100, .80, "Planck: fits\neverywhere", color=RED, fontsize=10, fontweight="bold"); ax.annotate("Wien: fails at long λ", (3300, float(np.interp(3300, l, w / s))), (1300, .10), color=BLUE, fontsize=9.5, fontweight="bold", arrowprops=dict(arrowstyle="-|>", color=BLUE)); ax.text(4300, .45, "● experiment", fontsize=10, fontweight="bold")
    ax.set_yticks([]); ax.set_xticks([]); ax.set_xlabel("wavelength λ", fontsize=11, fontweight="bold"); ax.set_ylabel("radiant power", fontsize=10.5, fontweight="bold"); [ax.spines[s].set_visible(False) for s in ("top", "right")]; return save(fig, path)


def stefan(path):
    fig, ax = canvas(6.6, None, (0, 13.2), (-1.2, 4.8)); rect(ax, .3, .1, 5.8, 4.4, fc=LB, ec=GREY, lw=3); circ(ax, (3.2, 2.2), .9, fc="#F2A07B", lw=2, z=3); T(ax, 3.2, 2.2, "T", fs=14); T(ax, 1.35, 4.1, "surroundings $T_0$", BLUE, 11.5, ha="left")
    for a in (30, 150, 270): wave(ax, tuple(P2((3.2, 2.2), .95, a)), tuple(P2((3.2, 2.2), 2.1, a)), RED, .08, 4, 2.4)
    for a in (90, 210, 330): wave(ax, tuple(P2((3.2, 2.2), 1.75, a)), tuple(P2((3.2, 2.2), .95, a)), BLUE, .06, 3, 1.4)
    T(ax, 5.3, 2.75, r"$e\sigma T^4$", RED, 13); T(ax, 5.3, .8, r"$e\sigma T_0^4$", BLUE, 13); T(ax, 3.2, -.6, "(a) net loss = $e\\sigma(T^4-T_0^4)$", fs=11)
    axes(ax, (8.0, .1), 4.7, 4.0, "T", "R"); t = np.linspace(0, 1, 60); curve(ax, 8.0 + 4.0 * t, .1 + 3.6 * t**4, RED, 2.6); L(ax, (10.0, .1), (10.0, .1 + 3.6 / 16), (8.0, .1 + 3.6 / 16), c=GREY, ls="--", lw=1.1); L(ax, (12.0, .1), (12.0, 3.7), (8.0, 3.7), c=GREY, ls="--", lw=1.1); T(ax, 10.0, -.2, "T", fs=11); T(ax, 12.0, -.2, "2T", fs=11); T(ax, 7.65, .4, "R", fs=11) if 0 else T(ax, 7.6, .42, "$R_1$", fs=11); T(ax, 7.4, 3.7, "$16R_1$", fs=11); T(ax, 10.3, -.75, "(b) $R\\propto T^4$", fs=11); return save(fig, path)


ALL = {k: globals()[k] for k in "gaslaws gas mfp box maxwell dof mayer art ferry cavity surf prevost kirch spectrum theories stefan".split()}
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
