"""Diagrams for Notes - Physics XI, Ch 10 Electrostatics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2


def q(ax, p, s="+", r=.2, c=None, fs=12):
    """charged ball: + red, - blue"""
    c = c or (RED if s[0] == "+" else BLUE); circ(ax, p, r, fc=c, ec=c, z=5); T(ax, p[0], p[1], "+" if s[0] == "+" else "–", "white", fs)


def field(p, Q):
    e = np.zeros(2)
    for x, y, k in Q: d = np.array([p[0] - x, p[1] - y]); e += k * d / np.hypot(*d)**3
    return e


def trace(p, Q, box, sgn=1, h=.02, stop=.16, n=6000):
    """field line from p along sgn*E till it leaves the box or meets a charge"""
    P = [np.array(p, float)]; u = lambda v: (lambda e: sgn * e / (np.hypot(*e) + 1e-12))(field(v, Q))
    for _ in range(n):
        a = P[-1]; k1 = u(a); k2 = u(a + h / 2 * k1); k3 = u(a + h / 2 * k2); k4 = u(a + h * k3); b = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4); P.append(b)
        if not (box[0] < b[0] < box[1] and box[2] < b[1] < box[3]) or min(np.hypot(b[0] - x, b[1] - y) for x, y, _ in Q) < stop: break
    return np.array(P)


def lines(ax, Q, src, box, n=12, off=0, sgn=1, at=.45, c=GREEN, lw=1.4, stop=.16):
    for t in np.linspace(0, 360, n, endpoint=False) + off:
        P = trace(pt(src, .2, t), Q, box, sgn, stop=stop); P = P if sgn > 0 else P[::-1]
        if len(P) > 20: curve(ax, P[:, 0], P[:, 1], c, lw, arrow=at)


def rod(ax, x, y, s="+", l=2.0, a=18):
    u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); v = np.array([-u[1], u[0]]); p = np.array([x, y]); poly(ax, [p, p + l * u, p + l * u + .34 * v, p + .34 * v], fc="#F5C9A8" if s == "+" else "#C9DDF2")
    for k in np.linspace(.12, .88, 5): m = p + k * l * u + .17 * v; T(ax, m[0], m[1], "+" if s == "+" else "–", RED if s == "+" else BLUE, 11)


def induct(path):
    fig, ax = canvas(W, None, (-.2, 14.4), (-1.9, 3.7)); r = .95
    for i, s in enumerate(("(a) charges separate", "(b) earthed", "(c) earth removed", "(d) rod removed")):
        x = 1.5 + 3.6 * i; circ(ax, (x, .6), r, fc=LGR)
        if i < 3: rod(ax, x - 1.0, 2.0)
        if i < 3: [T(ax, *pt((x, .6), .72, t), "–", BLUE, 14) for t in (60, 80, 100, 120)]
        else: [T(ax, *pt((x, .6), .75, t), "–", BLUE, 14) for t in range(0, 360, 60)]
        if i == 0: [T(ax, *pt((x, .6), .72, t), "+", RED, 13) for t in (240, 260, 280, 300)]
        if i == 1: L(ax, (x + .95, .6), (x + 1.5, .6), (x + 1.5, -.75)); ground(ax, (x + 1.5, -.75), .3); V(ax, (x + 1.72, -.5), (x + 1.72, .5), BLUE, 1.6); T(ax, x + 1.78, .85, r"e$^-$", BLUE, 11)
        L(ax, (x, .6 - r), (x, -1.0), lw=4, c="#A67C52"); L(ax, (x - .5, -1.0), (x + .5, -1.0), lw=3, c="#A67C52"); T(ax, x, -1.55, s, fs=10)
    return save(fig, path)


def scope(path):
    fig, ax = canvas(W, None, (-.3, 14), (-1.4, 5.8))
    def es(x, a, ch, lab, rod_=None, earth=False):
        rect(ax, x - 1.2, 0, 2.4, 2.7, fc="#F3F8FC"); rect(ax, x - .3, 2.55, .6, .4, fc="#E0B080"); L(ax, (x, .7), (x, 3.9), lw=4, c="#A08020"); ell(ax, (x, 3.95), 1.7, .3, fc="#D8C060"); t = np.radians(270 - a); L(ax, (x + .03, 1.95), (x + .03 - 1.25 * np.cos(t), 1.95 + 1.25 * np.sin(t)), c="#E6A800", lw=4)
        if ch:
            c = RED if ch == "+" else BLUE; [T(ax, x - .17 if a else x - .2, y, ch if ch == "+" else "–", c, 11) for y in (1.0, 1.4)]; [T(ax, x + .55 + .15 * k, 1.55 - .42 * k, ch if ch == "+" else "–", c, 11) for k in (0, 1)]
        T(ax, x, -.65, lab, fs=10)
    es(1.7, 0, None, "(a) uncharged: leaf falls"); es(6.6, 38, "+", "(b) charged by contact:\nsame charge as the rod"); es(11.4, 38, "–", "(c) charged by induction:\nopposite charge")
    rod(ax, 5.6, 4.35, "+", 2.2, 12); T(ax, 12.9, 4.9, "+ rod brought near,\ndisc earthed for a moment,\nearth, then rod removed", fs=9.5)
    for s, p, e in (("metal disc", (3.9, 4.6), (2.45, 4.02)), ("insulation", (3.8, 3.3), (2.05, 2.8)), ("metal rod\nand plate", (.2, 3.25), (1.62, 3.25)), ("gold leaf", (3.75, 1.2), (1.8, 1.2))): T(ax, *p, s, fs=10); L(ax, (p[0] - .65 if p[0] > 2 else p[0] + .62, p[1]), e, c=GREY, lw=1)
    return save(fig, path)


def forces(path):
    fig, ax = canvas(W, None, (0, 14.2), (-.4, 4.3))
    for i, (a, b, s, lab) in enumerate((("-", "+", -1, "attraction"), ("+", "+", 1, "repulsion"), ("-", "-", 1, "repulsion"))):
        y = 3.6 - 1.5 * i; q(ax, (4, y), a, .27); q(ax, (9, y), b, .27); dim(ax, (4.35, y), (8.65, y), "r")
        for x, k in ((4, -1), (9, 1)): d = k * s; x0 = x + (.35 * d); yy = y - (.55 if s < 0 else 0); V(ax, (x0, yy), (x0 + 1.5 * d, yy), GREEN, 2.6); T(ax, x0 + 1.5 * d + .25 * d, yy, "F", GREEN)
        T(ax, .8, y, ("–q₁" if a == "-" else "+q₁") + ",  " + ("–q₂" if b == "-" else "+q₂"), fs=11); T(ax, 12.7, y, lab, RED if s < 0 else BLUE, 11)
    return save(fig, path)


def vector(path):
    fig, ax = canvas(6.4, None, (-1.6, 9.2), (-.7, 5.1)); O, A, B = (0, 0), (1.5, 3.4), (6.6, 3.4); q(ax, A); q(ax, B); L(ax, (0, 3), (0, 0), (4, 0), c=GREY, lw=1.2); V(ax, O, (1.42, 3.2), INK, 1.8); V(ax, O, (6.42, 3.3), INK, 1.8); T(ax, -.3, -.3, "O"); T(ax, 1.25, 1.75, r"$\vec{r}_1$", fs=14); T(ax, 3.7, 1.35, r"$\vec{r}_2$", fs=14); L(ax, A, B, c=GREY, ls="--", lw=1.2)
    V(ax, (6.85, 3.4), (8.4, 3.4), RED, 2.8); V(ax, (1.25, 3.4), (-.3, 3.4), BLUE, 2.8); T(ax, 7.9, 3.85, r"$\vec{F}_{21}$", RED, 14); T(ax, 0.2, 3.85, r"$\vec{F}_{12}$", BLUE, 14); T(ax, 1.5, 3.95, r"A  $+q_1$", fs=12); T(ax, 6.6, 3.95, r"B  $+q_2$", fs=12); V(ax, (2.2, 3.05), (3.4, 3.05), GREEN, 2.2); T(ax, 2.95, 2.65, r"$\hat{r}_{21}$", GREEN, 14); V(ax, (5.7, 3.68), (4.5, 3.68), GREEN, 2.2); T(ax, 5.1, 4.08, r"$\hat{r}_{12}$", GREEN, 14); dim(ax, (1.5, 4.75), (6.6, 4.75), "r"); return save(fig, path)


def superp(path):
    fig, ax = canvas(6.2, None, (-4.6, 5.0), (-3.6, 3.6)); O = np.array([0, 0.]); q(ax, O, "+", .24); T(ax, .25, -.5, r"$q_1$", fs=13)
    for k, (a, d, f, s) in enumerate(((180, 3.4, 2.0, "–"), (228, 3.4, 1.6, "–"), (272, 2.9, 2.3, "–"), (318, 3.3, 1.8, "–"))):
        p = np.array(pt(O, d, a)); L(ax, p, O, c=GREY, ls="--", lw=1.2); q(ax, p, "+", .2); m = np.array(pt(O, d + .55, a)); T(ax, m[0], m[1] - .02, rf"$q_{k + 2}$", fs=13); e = np.array(pt(O, f, a + 180)); u = e / np.hypot(*e); V(ax, .27 * u, e, BLUE, 2.4); m = e + .42 * u; T(ax, m[0], m[1], rf"$\vec{{F}}_{{1{k + 2}}}$", BLUE, 13)
    T(ax, 0, -4.1 + .75, "", fs=10); return save(fig, path)


def ex4(path):
    fig, ax = canvas(W, None, (-1.0, 13.6), (-3.9, 2.3)); k = 1.05; A, B, C = np.array([.6, .9]), np.array([.6 + 4 * k, .9]), np.array([.6 + 4 * k, .9 - 3 * k]); poly(ax, [A, B, C]); right(ax, B, A, C, .3); q(ax, A); q(ax, B); q(ax, C); T(ax, .4, 1.4, "A  2 µC"); T(ax, B[0], 1.4, "B  3 µC"); T(ax, C[0] + .1, C[1] - .5, "C  4 µC"); T(ax, 2.7, 1.25, "4 cm", fs=10.5); T(ax, B[0] + .7, -.7, "3 cm", fs=10.5); T(ax, 2.2, -1.1, "5 cm", fs=10.5); ang(ax, A, 1.0, -37, 0, "θ", 1.3); T(ax, 2.6, -3.5, "(a) Position of charges", fs=10.5)
    P = np.array([12.4, -1.2]); s = .075; f1 = np.array([-33.75, 0]) * s; f2 = 28.8 * s * np.array([-.8, .6]); q(ax, P); V(ax, P, P + f1, BLUE, 2.8); V(ax, P, P + f2, GREEN, 2.8); V(ax, P, P + f1 + f2, RED, 3); L(ax, P + f1, P + f1 + f2, P + f2, ls=":", c=GREY); V(ax, P, P + (0, 2.7), GREY, 1.2); T(ax, P[0], P[1] + 3.0, "N", GREY); T(ax, 12.75, -1.65, "A"); T(ax, 10.7, -1.65, r"$F_{AB}$ = 33.7 N", BLUE, 11); T(ax, 10.7, 0.6, r"$F_{AC}$ = 28.8 N", GREEN, 11); T(ax, 7.6, .55, "F = 59.3 N", RED, 11); ang(ax, P, 1.45, 163.1, 180, None); T(ax, 10.3, -.9, "16.9°", fs=9); T(ax, 7.7, -1.65, "W", GREY); L(ax, P + f1, (7.9, -1.2), c=GREY, lw=1.1); T(ax, 10.2, -3.5, "(b) Forces on charge A", fs=10.5); return save(fig, path)


def pointE(path):
    fig, ax = canvas(W, None, (-.4, 14), (-1.1, 5.0)); c = (2.6, 2.4); circ(ax, c, 1.7, ls="--", ec=GREY); q(ax, c, "+", .28)
    for t in range(0, 360, 45): V(ax, pt(c, 1.7, t), pt(c, 2.45, t), GREEN, 2.2)
    L(ax, pt(c, .3, 22), pt(c, 1.7, 22), lw=1.2); T(ax, 3.55, 3.12, "r"); T(ax, 2.45, 1.8, "+Q", RED); T(ax, 5.35, 3.6, r"$\vec{E}$", GREEN, 14); T(ax, 2.6, -.75, "(a) Field of a point charge: same size\nat all points of the sphere", fs=10)
    axes(ax, (8.6, .6), 4.8, 3.8, "r", "F or E"); x = np.linspace(.62, 4.3, 100); curve(ax, 8.6 + x, .6 + 1.35 / x**2, RED, 2.8); T(ax, 11.3, 2.6, r"$F \propto \frac{1}{r^2}$,   $E \propto \frac{1}{r^2}$", RED, 14); T(ax, 11, -.75, "(b) Inverse square variation", fs=10); return save(fig, path)


def fields(path):
    fig, ax = canvas(W, None, (0, 14.2), (-1.1, 4.4)); rect(ax, .6, .2, .2, 3.6, fc=RED, ec=RED); rect(ax, 3.4, .2, .2, 3.6, fc=BLUE, ec=BLUE); [ray(ax, (.8, y), (3.4, y), GREEN, 1.8) for y in np.linspace(.5, 3.5, 6)]; T(ax, .7, 4.1, "+", RED, 14); T(ax, 3.5, 4.1, "–", BLUE, 14); T(ax, 2.1, -.7, "(a) Uniform field", fs=10.5)
    c = (7.0, 2.0); [ray(ax, pt(c, .2, t), pt(c, 1.9, t), GREEN, 1.8, .6) for t in range(0, 360, 45)]; q(ax, c); T(ax, 7.0, -.7, "(b) Non uniform field", fs=10.5)
    rect(ax, 10.4, .2, .2, 3.4, fc=RED, ec=RED); rect(ax, 13.4, .2, .2, 3.4, fc=BLUE, ec=BLUE); dim(ax, (10.6, 3.2), (13.4, 3.2), "d"); T(ax, 10.05, 3.3, "A"); T(ax, 13.95, 3.3, "B"); q(ax, (11.6, 1.5)); T(ax, 11.6, 1.05, "+q"); V(ax, (11.85, 1.5), (12.9, 1.5), GREEN, 2.6); T(ax, 12.45, 1.85, "F = qE", GREEN, 10.5); T(ax, 10.05, .4, "+", RED, 14); T(ax, 13.95, .4, "–", BLUE, 14); T(ax, 12.0, -.7, "(c) E = V/d", fs=10.5); return save(fig, path)


def ex6(path):
    fig, ax = canvas(W, None, (-.8, 13.6), (-1.6, 5.2)); B, A, C = (.8, .6), (4.8, .6), (.8, 4.6); P = np.array([2.8, 2.6]); poly(ax, [A, B, C]); right(ax, B, A, C, .3); L(ax, B, P, ls="--", c=GREY)
    for p, s, o in ((A, "A  +10 µC", (.2, -.5)), (B, "B  +2 µC", (.1, -.5)), (C, "C  +10 µC", (.9, .35))): q(ax, p); T(ax, p[0] + o[0], p[1] + o[1], s, fs=11)
    d = .7071; dot(ax, P); T(ax, 2.72, 2.12, "P"); V(ax, P, P + 1.35 * np.array([-d, d]) + (.12, .12), BLUE, 2.4); V(ax, P, P + 1.35 * np.array([d, -d]) + (.12, .12), GREEN, 2.4); V(ax, P, P + 1.5 * np.array([d, d]), RED, 2.6); T(ax, 2.3, 3.85, r"$E_A$", BLUE, 13); T(ax, 4.2, 1.95, r"$E_C$", GREEN, 13); T(ax, 4.2, 3.8, r"$E_B$", RED, 13); T(ax, .3, 2.6, "5 cm", fs=10); T(ax, 3.1, .2, "5 cm", fs=10); T(ax, 2.9, -1.2, "(a) Charges and fields at P", fs=10.5)
    P = np.array([10, 2.0]); dot(ax, P); T(ax, 9.75, 1.55, "P"); V(ax, P, P + 2 * np.array([-d, d]), BLUE, 2.8); V(ax, P, P + 2 * np.array([d, -d]), GREEN, 2.8); V(ax, P, P + 2.6 * np.array([d, d]), RED, 3); T(ax, 8.3, 3.75, r"$E_A$", BLUE, 13); T(ax, 11.8, .5, r"$E_C$", GREEN, 13); T(ax, 12.2, 4.1, r"$E_B$", RED, 13); T(ax, 10, -1.2, r"(b) $E_A$ and $E_C$ cancel; only $E_B$ remains", fs=10.5); return save(fig, path)


def lof(path):
    fig, ax = canvas(W, None, (0, 14.2), (-1.1, 4.3)); f = lambda x: 3.0 - .22 * (x - 2.8)**2; x = np.linspace(.4, 5.4, 100); curve(ax, x, f(x), GREEN, 2.6, arrow=.55)
    for x0, s, dx in ((1.5, r"$E_A$", 1.3), (4.3, r"$E_B$", 1.3)): m = -.44 * (x0 - 2.8); u = np.array([1, m]) / np.hypot(1, m); p = np.array([x0, f(x0)]); dot(ax, p); L(ax, p - .8 * u, p, c=GREY, ls="--", lw=1.2); V(ax, p, p + 1.45 * u, RED, 2.6); e = p + 1.45 * u; T(ax, e[0] + (.1 if m > 0 else .35), e[1] + (.3 if m > 0 else .2), s, RED, 13); T(ax, p[0] - .1, p[1] - .4 if m > 0 else p[1] - .42, "A" if m > 0 else "B")
    T(ax, 2.9, -.7, "(a) Tangent gives the direction of E", fs=10.5)
    for y in np.linspace(-1, 1, 7): X = np.linspace(7.4, 13.6, 80); s = 1.55 - 1.0 / (1 + np.exp(-(X - 10.2) / .75)); curve(ax, X, 1.9 + y * s, GREEN, 1.8, arrow=(.25, .8))
    rect(ax, 8.2, .1, .14, 3.6, fc="#F8E0A0", z=5); rect(ax, 12.0, 1.1, .14, 1.6, fc="#F8E0A0", z=5); T(ax, 8.27, 4.0, "A", fs=12); T(ax, 12.07, 3.05, "B", fs=12); T(ax, 8.6, -.2, "low field", BLUE, 10.5); T(ax, 12.1, .7, "high field", RED, 10.5); T(ax, 10.6, -.7, "(b) Density of lines gives the strength", fs=10.5); return save(fig, path)


def patterns(path):
    fig, axs = plt.subplots(2, 3, figsize=(W, 4.1)); fig.subplots_adjust(0, 0, 1, 1, .03, .03)
    for ax in axs.flat: ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-3.3, 3.3); ax.set_ylim(-3.1, 2.4)
    bx = (-3.1, 3.1, -2.2, 2.2); a, b, c, d, e, f = axs.flat
    for ax, s in ((a, "+"), (b, "-")):
        for t in range(0, 360, 30): p, r_ = pt((0, 0), .22, t), pt((0, 0), 2.1, t); ray(ax, *((p, r_) if s == "+" else (r_, p)), GREEN, 1.6, .55)
        q(ax, (0, 0), s, .26)
    T(a, 0, -2.75, "(a) positive charge", fs=10.5); T(b, 0, -2.75, "(b) negative charge", fs=10.5)
    Q = [(-1.3, 0, 1), (1.3, 0, -1)]; lines(c, Q, (-1.3, 0), bx, 16, 0, 1, .5, stop=.2); lines(c, Q, (1.3, 0), bx, 16, 0, -1, .5, stop=.2); q(c, (-1.3, 0)); q(c, (1.3, 0), "-"); T(c, 0, -2.75, "(c) opposite charges", fs=10.5)
    Q = [(-1.3, 0, 1), (1.3, 0, 1)]; lines(d, Q, (-1.3, 0), bx, 16, 11.25, 1, .45); lines(d, Q, (1.3, 0), bx, 16, 11.25, 1, .45); q(d, (-1.3, 0)); q(d, (1.3, 0)); dot(d, (0, 0), c=GREY, r=4); T(d, 0, -2.75, "(d) like charges", fs=10.5); 
    rect(e, -.75, -1.9, 1.5, 3.8, fc=LGR); T(e, 0, .4, "E = 0")
    for y in np.linspace(-1.6, 1.6, 5): ray(e, (-3, y), (-.75, y), GREEN, 1.6); ray(e, (.75, y), (3, y), GREEN, 1.6); T(e, -.52, y, "–", BLUE, 12); T(e, .55, y, "+", RED, 11)
    T(e, 0, -2.75, "(e) conductor", fs=10.5); O = (-2.7, 0); q(f, O)
    for t in np.linspace(-22, 22, 9): ray(f, pt(O, .22, t), pt(O, 5.5, t), GREEN, 1.4, .3)
    for r_, k, s in ((2.0, .5, "A"), (4.4, .5, "B")): L(f, (O[0] + r_, -k), (O[0] + r_, k), c=RED, lw=4); T(f, O[0] + r_, -k - .32 - .1 * (r_ > 3), s, RED, 12, bg="white")
    T(f, 0, -2.75, "(f) more lines through A than B", fs=10.5); return save(fig, path)


def flux(path):
    fig, ax = canvas(W, None, (0, 15.0), (-1.3, 4.8))
    for y in np.linspace(.5, 3.6, 6): ray(ax, (.2, y), (2.6, y), GREEN, 1.6, .5); L(ax, (2.6, y), (3.4, y), c=GREEN, lw=1.4, ls=":"); L(ax, (3.5, y), (6.3, y), c=GREEN, lw=1.4)
    poly(ax, [(2.3, .1), (3.7, .6), (3.7, 4.3), (2.3, 3.6)], fc="#CFE6F7", z=3, alpha=.9); O = np.array([3.05, 2.05]); dot(ax, O); V(ax, O, O + (2.9, 0), RED, 2.6, z=6); V(ax, O, O + 2.6 * np.array([np.cos(.6), np.sin(.6)]), BLUE, 2.6, z=6); ang(ax, O, 1.1, 0, 34, "θ", 1.3); T(ax, 6.2, 1.75, r"$\vec{E}$", RED, 14, bg="white"); T(ax, 5.75, 3.72, r"$d\vec{S}$", BLUE, 14); T(ax, 3.2, -.9, "(a) Flux dφ = E dS cos θ", fs=10.5)
    t = np.linspace(0, 2 * np.pi, 200); r_ = 2.25 + .3 * np.sin(3 * t + .5) + .18 * np.cos(2 * t); c = np.array([10.4, 1.95]); poly(ax, np.c_[c[0] + 1.18 * r_ * np.cos(t), c[1] + .85 * r_ * np.sin(t)], fc=LG); O = np.array([9.3, 1.7]); q(ax, O); T(ax, 9.1, 1.2, "+q  O"); i = 14; P = np.array([c[0] + 1.18 * r_[i] * np.cos(t[i]), c[1] + .85 * r_[i] * np.sin(t[i])]); tn = np.array([1.18 * r_[i + 1] * np.cos(t[i + 1]) - 1.18 * r_[i - 1] * np.cos(t[i - 1]), .85 * r_[i + 1] * np.sin(t[i + 1]) - .85 * r_[i - 1] * np.sin(t[i - 1])]); tn /= np.hypot(*tn); nr = np.array([tn[1], -tn[0]]); L(ax, P - .4 * tn, P + .4 * tn, c=RED, lw=5, z=4); L(ax, O, P - .4 * tn, c=GREY, lw=1.1); L(ax, O, P + .4 * tn, c=GREY, lw=1.1); L(ax, O, P, ls="--", lw=1.3); u = (P - O) / np.hypot(*(P - O)); V(ax, P, P + 1.3 * u, RED, 2.4); V(ax, P, P + 1.3 * nr, BLUE, 2.4)
    global _chk; _chk = np.degrees(np.arccos(u @ nr)); e = P + 1.3 * u; T(ax, e[0] + .3, e[1] + .1, r"$\vec{E}$", RED, 14); e = P + 1.3 * nr; T(ax, e[0] + .2, e[1] - .3 if nr[1] < u[1] else e[1] + .3, "normal", BLUE, 10.5); T(ax, P[0] - .1, P[1] + .75, "dS", RED); T(ax, 11.0, 2.55, "r"); T(ax, 10.6, 1.65, "dω", PURPLE, 11); T(ax, 10.6, -.9, "(b) Closed surface around +q", fs=10.5); return save(fig, path)


def gauss(path):
    fig, ax = canvas(W, None, (0, 15.4), (-1.4, 4.2)); t = np.linspace(0, 2 * np.pi, 120); blob = lambda c, k=1: np.c_[c[0] + k * (1.05 + .16 * np.sin(3 * t)) * np.cos(t), c[1] + k * (.95 + .12 * np.cos(2 * t + 1)) * np.sin(t)]
    c = (1.9, 1.9); poly(ax, blob(c), fc=LR); [V(ax, pt(c, .3, a), pt(c, 1.75, a), GREEN, 1.8) for a in range(0, 360, 45)]; q(ax, c); T(ax, 1.9, -.9, "(a) +q inside:\nflux outward", fs=10); c = (5.8, 1.9); poly(ax, blob(c), fc=LB); [V(ax, pt(c, 1.75, a), pt(c, .3, a), GREEN, 1.8) for a in range(0, 360, 45)]; q(ax, c, "-"); T(ax, 5.8, -.9, "(b) –q inside:\nflux inward", fs=10)
    O = (8.05, 1.0); poly(ax, blob((10.0, 2.0), .95), fc=LG); [ray(ax, pt(O, .2, a), pt(O, 3.6, a), GREEN, 1.6, .9) for a in (8, 18, 28, 38, 48)]; q(ax, O); T(ax, 9.8, -.9, "(c) charge outside:\nnet flux zero", fs=10); c = (13.4, 1.9); [circ(ax, c, r_, ec=GREY, ls="--", lw=1.4) for r_ in (.65, 1.25)]; [V(ax, pt(c, .25, a), pt(c, 1.75, a), GREEN, 1.8) for a in range(0, 360, 45)]; q(ax, c); T(ax, 13.4, -.9, "(d) same lines cross\nboth spheres", fs=10); return save(fig, path)


def dipole(path):
    fig, ax = canvas(W, None, (0, 14.2), (-1.5, 4.0)); y = 1.6; L(ax, (.3, y), (7.5, y), ls="--", c=GREY); L(ax, (3.9, -.4), (3.9, 3.6), ls="--", c=GREY); q(ax, (2.3, y), "-", .28); q(ax, (5.5, y), "+", .28); L(ax, (2.6, y), (5.2, y), lw=2.4); T(ax, 2.3, 2.15, "A   –q", BLUE, 11); T(ax, 5.5, 2.15, "B   +q", RED, 11); dim(ax, (2.3, .95), (5.5, .95), "2l"); V(ax, (3.2, 2.6), (4.7, 2.6), GREEN, 3); T(ax, 4.95, 2.75, r"$\vec{p}$", GREEN, 14); T(ax, 7.2, 1.25, "axial line", GREY, 10); T(ax, 5.2, 3.5, "equatorial line", GREY, 10); T(ax, 4.1, 1.3, "C", fs=10); T(ax, 3.9, -1.1, "(a) Electric dipole", fs=10.5)
    O = (11.4, 1.0); H = [pt(O, 1.75, 90 + s * 52.5) for s in (1, -1)]; [L(ax, O, h, lw=5, c="#999") for h in H]; circ(ax, O, .75, fc="#F2B0A8"); [circ(ax, h, .48, fc="#CFE0F5") for h in H]; T(ax, *O, "O"); [T(ax, *h, "H") for h in H]; ang(ax, O, 1.05, 37.5, 142.5, "105°", 1.25); T(ax, 11.4, -.1, "– side", BLUE, 11); T(ax, 11.4, 3.4, "+ side", RED, 11); V(ax, (13.6, .5), (13.6, 2.4), GREEN, 3); T(ax, 13.95, 1.5, r"$\vec{p}$", GREEN, 14); T(ax, 11.4, -1.1, "(b) Water: a natural dipole", fs=10.5); return save(fig, path)


def torque(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 4.6))
    for x0, full in ((0, 0), (7.2, 1)):
        for y in ((.4, 1.2, 2.8, 3.6) if not full else ()): ray(ax, (x0 + .2, y), (x0 + 6.4, y), "#A9C99A", 1.3, .15)
        C = np.array([x0 + 3.2, 2.0]); u = np.array([np.cos(np.radians(32)), np.sin(np.radians(32))]); A, B = C - 1.9 * u, C + 1.9 * u; L(ax, A, B, lw=2.6); V(ax, (x0 + .2, 2.0), (x0 + 6.4, 2.0), GREEN, 1.8); T(ax, x0 + 6.6, 2.35, r"$\vec{E}$", GREEN, 14); q(ax, A, "-", .24); q(ax, B, "+", .24); ang(ax, C, 1.0, 0, 32, "θ", 1.3)
        if full:
            V(ax, B, B + (1.5, 0), RED, 2.8); V(ax, A, A - (1.3, 0), BLUE, 2.8); T(ax, B[0] + 1.0, B[1] + .35, "+qE", RED); T(ax, A[0] - .7, A[1] - .4, "–qE", BLUE); L(ax, B, (B[0], A[1]), ls="--", c=GREY); L(ax, A, (B[0] + .4, A[1]), ls=":", c=GREY); right(ax, (B[0], A[1]), A, B, .22); T(ax, B[0] + .85, 1.42, "2l sin θ", PURPLE, 10.5); T(ax, B[0] - .1, B[1] + .5, "B"); T(ax, A[0] + .1, A[1] - .5, "A"); T(ax, B[0] + .25, A[1] - .35, "P")
        else: T(ax, A[0] - .1, A[1] - .5, "A  –q", BLUE, 11, bg="white"); T(ax, B[0] + .2, B[1] + .5, "B  +q", RED, 11, bg="white"); T(ax, C[0] - .7, C[1] + .75, r"$\vec{p}=q(2\vec{l})$", fs=12, bg="white")
    T(ax, 3.4, -.9, "(a) Dipole in a uniform field", fs=10.5); T(ax, 10.6, -.9, "(b) The couple acting on it", fs=10.5); return save(fig, path)


def axial(path):
    fig, ax = canvas(W, None, (0, 14.2), (-1.4, 3.2)); y = 1.2; A, B, C, P = 1.2, 4.2, 2.7, 9.4; L(ax, (.3, y), (13.6, y), ls="--", c=GREY); L(ax, (A, y), (B, y), lw=2.6); q(ax, (A, y), "-", .26); q(ax, (B, y), "+", .26); dot(ax, (C, y), (P, y)); T(ax, A, y + .55, "A  –q", BLUE, 11); T(ax, B, y + .55, "B  +q", RED, 11); T(ax, C, y + .4, "C"); T(ax, P, y - .4, "P"); dim(ax, (A, .45), (C, .45), "l"); dim(ax, (C, .45), (B, .45), "l"); dim(ax, (C, -.15), (P, -.15), "r"); dim(ax, (B, 2.35), (P, 2.35), "r – l"); dim(ax, (A, 2.85), (P, 2.85), "r + l"); V(ax, (P, y), (P + 2.9, y), RED, 3); V(ax, (P, y), (P - 1.6, y), BLUE, 3); T(ax, P + 2.8, y + .45, r"$\vec{E}_B$ (larger)", RED, 12); T(ax, P - 1.7, y + .42, r"$\vec{E}_A$", BLUE, 13); V(ax, (2.0, -.85), (3.6, -.85), GREEN, 2.8); T(ax, 3.95, -.85, r"$\vec{p}$", GREEN, 14); V(ax, (P + .3, -.85), (P + 1.8, -.85), PURPLE, 3); T(ax, P + 2.9, -.85, r"$\vec{E}_a$ along $\vec{p}$", PURPLE, 12); return save(fig, path)


def equat(path):
    fig, ax = canvas(W, None, (-.4, 14.4), (-1.5, 6.6)); A, B, C, P = np.array([.8, .6]), np.array([5.6, .6]), np.array([3.2, .6]), np.array([3.2, 4.4]); L(ax, A, B, lw=2.6); [L(ax, X, P, ls="--", c=GREY) for X in (A, B, C)]; q(ax, A, "-", .25); q(ax, B, "+", .25); dot(ax, C, P); T(ax, .7, .05, "A  –q", BLUE, 11); T(ax, 5.7, .05, "B  +q", RED, 11); T(ax, 3.45, .95, "C"); T(ax, 3.62, 4.55, "P"); T(ax, 3.0, 2.3, "r", bg="white"); dim(ax, A - (0, .95), C - (0, .95), "l"); dim(ax, C - (0, .95), B - (0, .95), "l"); T(ax, 1.2, 2.05, r"$\sqrt{r^2+l^2}$", GREY, 11, rot=58); ang(ax, B, .75, 122.3, 180, "θ", 1.4); right(ax, C, P, A, .25)
    u = (P - B) / np.hypot(*(P - B)); w = (A - P) / np.hypot(*(A - P)); f = 1.9; V(ax, P, P + f * u, RED, 2.8); V(ax, P, P + f * w, BLUE, 2.8); R = P + f * (u + w); V(ax, P, R, PURPLE, 3); T(ax, 2.35, 6.3, r"$\vec{E}_B$", RED, 13); T(ax, 1.85, 3.35, r"$\vec{E}_A$", BLUE, 13); T(ax, .75, 4.4, r"$\vec{E}_{eq}$", PURPLE, 14); T(ax, 3.2, -1.1, "(a) Point on the equator", fs=10.5)
    P = np.array([10.6, 3.6]); V(ax, (P[0] - 3.0, P[1]), (P[0] + 2.4, P[1]), GREY, 1.2); V(ax, (P[0], .7), (P[0], 6.2), GREY, 1.2); T(ax, 13.3, 3.6, "x", GREY); T(ax, P[0], 6.4, "y", GREY); f = 2.9; V(ax, P, P + f * u, RED, 2.8); V(ax, P, P + f * w, BLUE, 2.8); a, b = P + f * u, P + f * w; V(ax, P, (a[0], P[1]), PURPLE, 3); V(ax, P, (P[0], a[1]), ORANGE, 2.4); V(ax, P, (P[0], b[1]), ORANGE, 2.4); L(ax, a, (a[0], b[1]), ls=":", c=GREY); L(ax, a, (P[0], a[1]), ls=":", c=GREY); L(ax, b, (P[0], b[1]), ls=":", c=GREY); T(ax, a[0] - .35, a[1] + .2, r"$E_B$", RED, 13); T(ax, b[0] - .35, b[1] - .2, r"$E_A$", BLUE, 13); T(ax, 11.6, 5.6, r"$E_B$ sin θ", ORANGE, 11); T(ax, 11.6, 1.4, r"$E_A$ sin θ", ORANGE, 11); T(ax, 7.4, 4.05, r"$E_A$ cos θ" + "\n+ " + r"$E_B$ cos θ", PURPLE, 11); ang(ax, P, .7, 122.3, 180, "θ", 1.4); ang(ax, P, .7, 180, 237.7, "θ", 1.4); T(ax, 10.85, 3.3, "P"); T(ax, 10.6, -1.1, "(b) sin components cancel", fs=10.5); return save(fig, path)


def distr(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.1, 3.4)); rect(ax, .3, 1.3, 4.2, .28, fc="#888"); [T(ax, x, 1.85, "+", RED, 13) for x in np.linspace(.6, 4.2, 8)]; dim(ax, (.3, .8), (4.5, .8), "l"); T(ax, 2.4, -.65, "(a) Linear: λ = q/l  (C/m)", fs=10.5); t = np.linspace(0, 2 * np.pi, 120); r_ = 1.35 + .16 * np.sin(3 * t) + .1 * np.cos(2 * t); poly(ax, np.c_[7.2 + 1.3 * r_ * np.cos(t), 1.6 + .85 * r_ * np.sin(t)], fc=LY); [T(ax, 7.2 + x, 1.6 + y, "+", RED, 13) for x, y in ((-1.1, .1), (-.6, .6), (-.5, -.4), (0, .1), (.1, .6), (.25, -.65), (.7, .4), (.8, -.25), (1.25, .15))]; T(ax, 7.2, -.65, "(b) Surface: σ = q/A  (C/m²)", fs=10.5)
    rect(ax, 10.6, .6, 2.8, 2.0, fc="#E3EEF9", ec="none"); ell(ax, (13.4, 1.6), .7, 2.0, fc="#E3EEF9"); L(ax, (10.6, .6), (13.4, .6)); L(ax, (10.6, 2.6), (13.4, 2.6)); ell(ax, (10.6, 1.6), .7, 2.0, fc="#C9D6E3"); [T(ax, x, y, "+", RED, 13) for x in (11.4, 12.05, 12.7) for y in (1.0, 1.6, 2.2)]; T(ax, 12.0, -.65, "(c) Volume: ρ = q/V  (C/m³)", fs=10.5); return save(fig, path)


def exer(path):
    fig, ax = canvas(W, None, (-1.0, 14), (-2.2, 5.6)); a = 2.6; O = np.array([1.2, .4]); S = [O, O + (a, 0), O + (a, a), O + (0, a)]; poly(ax, S); L(ax, S[0], S[2], ls=":", c=GREY); P = S[2]; f = 1.35; d = .7071
    V(ax, P, P + (f, 0), BLUE, 2.4); V(ax, P, P + (0, f), GREEN, 2.4); V(ax, P, P + (f / 2 * d, f / 2 * d), ORANGE, 2.4); k = f * (2**.5 + .5); V(ax, P, P + k * np.array([d, d]), RED, 2.0, z=3); [q(ax, p) for p in S]; T(ax, 2.5, 0, "3 cm", fs=10); T(ax, 5.75, 5.2, "F", RED); T(ax, 5.45, 2.65, "3.6 × 10⁻² N", BLUE, 9.5); T(ax, 2.6, 4.2, "3.6 × 10⁻² N", GREEN, 9.5); T(ax, 2.5, -1.7, "(a) Q3 (iii): force along the diagonal, outward", fs=10)
    A = np.array([9.6, 1.0]); B, C = A + (0, 2.4), A + (3.2, 0); poly(ax, [A, B, C]); right(ax, A, B, C, .28); V(ax, A, A - (0, 1.6), BLUE, 2.6); V(ax, A, A - (.9, 0), GREEN, 2.6); V(ax, A, A - (.9, 1.6), RED, 2.8); L(ax, A - (0, 1.6), A - (.9, 1.6), A - (.9, 0), ls=":", c=GREY); [q(ax, p) for p in (A, B, C)]; T(ax, 9.05, 2.2, "15 cm", fs=10); T(ax, 11.3, .6, "20 cm", fs=10); T(ax, 11.7, 2.6, "25 cm", fs=10); T(ax, 11.1, -.4, "4 × 10⁻³ N", BLUE, 9.5); T(ax, 7.6, 1.25, "2.25 × 10⁻³ N", GREEN, 9.5); T(ax, 7.7, -.8, "4.59 × 10⁻³ N", RED, 9.5); T(ax, 10.3, -1.7, "(b) Q3 (v)", fs=10); return save(fig, path)


ALL = dict(induct=induct, scope=scope, forces=forces, vector=vector, superp=superp, ex4=ex4, pointE=pointE, fields=fields, ex6=ex6, lof=lof, patterns=patterns, flux=flux, gauss=gauss, dipole=dipole, torque=torque, axial=axial, equat=equat, distr=distr, exer=exer)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
