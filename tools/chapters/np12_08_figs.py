"""Diagrams for Notes - Physics XII, Ch 8 Electrostatics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np11_10_figs import q, trace, lines
W = 7.2


def earth(ax, *pts): L(ax, *pts); ground(ax, pts[-1], .28)


def gsphere(path):
    fig, ax = canvas(W, None, (-3.6, 11.6), (-3.4, 3.4)); circ(ax, (0, 0), 1.2, fc=LR); circ(ax, (0, 0), 2.2, ec=BLUE, ls="--")
    for t in range(0, 360, 45): V(ax, pt((0, 0), 1.25, t), pt((0, 0), 3.1, t), GREEN, 1.6); T(ax, *pt((0, 0), 1.0, t + 22), "+", RED, 12)
    L(ax, (0, 0), pt((0, 0), 1.2, 155), lw=1.3); T(ax, -.45, .5, "R"); L(ax, (0, 0), pt((0, 0), 2.2, -68), lw=1.3); T(ax, .15, -.8, "r"); T(ax, -.22, -.2, "O"); dot(ax, (0, 0), (2.2, 0)); T(ax, 2.0, .32, "P"); T(ax, 3.3, .3, r"$\vec{E}$", GREEN, 12)
    T(ax, 2.5, -2.9, "Gaussian surface", BLUE, 10); L(ax, (1.3, -2.65), (1.0, -1.98), c=BLUE, lw=1)
    O = (6, -2.2); axes(ax, O, 5, 4.6, "r", "E"); L(ax, O, (7.4, -2.2), c=RED, lw=3.4); x = np.linspace(7.4, 10.8, 80); curve(ax, x, -2.2 + 3.5 * ((7.4 - 6) / (x - 6))**2, RED, 2.2); L(ax, (7.4, -2.2), (7.4, 1.3), ls="--", c=GREY, lw=1.1); T(ax, 7.4, -2.6, "R"); T(ax, 6.7, -1.8, "E = 0", RED, 10)
    T(ax, 9.4, .2, r"$E\propto 1/r^2$", RED, 12); T(ax, 8.1, 1.65, r"$\sigma/\varepsilon_0$", INK, 11)
    return save(fig, path)


def gwire(path):
    fig, ax = canvas(W, None, (-3.4, 11.8), (-3.6, 3.6)); rect(ax, -.4, -3.2, .8, 6.4, fc=LR); [T(ax, x, y, "+", RED, 12) for x in (-.2, .2) for y in np.arange(-2.8, 3, .7)]
    ell(ax, (0, 1.5), 4, .9, ec=BLUE, ls="--"); ell(ax, (0, -1.5), 4, .9, ec=BLUE, ls="--"); L(ax, (-2, 1.5), (-2, -1.5), c=BLUE, ls="--"); L(ax, (2, 1.5), (2, -1.5), c=BLUE, ls="--")
    dim(ax, (-2.5, -1.5), (-2.5, 1.5), "l"); L(ax, (0, 0), (2, 0), lw=1.3); T(ax, 1.2, .3, "r"); dot(ax, (2, 0)); T(ax, 1.75, -.35, "P"); V(ax, (2, 0), (3.7, 0), GREEN); T(ax, 3.8, .4, r"$\vec{E}$", GREEN, 12); T(ax, 3.2, -2.9, "Gaussian surface\n(coaxial cylinder)", BLUE, 10); L(ax, (2.6, -2.4), (1.8, -1.8), c=BLUE, lw=1)
    for x, s, k in ((6.6, "+", 1), (10, "–", -1)):
        rect(ax, x - .35, -2.4, .7, 4.8, fc=LR if k > 0 else LB); [T(ax, x, y, s, RED if k > 0 else BLUE, 13) for y in np.arange(-2, 2.3, .8)]
        for y in (-1.5, 0, 1.5):
            for g in (-1, 1): a, b = (x + g * .4, y), (x + g * 1.35, y); V(ax, *((a, b) if k > 0 else (b, a)), GREEN, 1.8)
        T(ax, x, -3.0, r"$\lambda$ positive: outward" if k > 0 else r"$\lambda$ negative: inward", fs=9.5)
    return save(fig, path)


def gsheet(path):
    fig, ax = canvas(W, None, (-5.4, 5.6), (-3, 3.1)); poly(ax, [(-.9, -2.6), (.9, -1.4), (.9, 2.7), (-.9, 1.5)], fc=LR); [T(ax, x, y + .66 * x, "+", RED, 12) for x in (-.6, 0, .6) for y in np.arange(-1.6, 2.1, .6)]
    for k in (-1, 1):
        rect(ax, min(0, k * 3), -.5, 3, 1.0, fc="#D6E8F799", ec="none", z=3 if k > 0 else 1); L(ax, (k * (.0 if k > 0 else .9), .5), (k * 3, .5), c=BLUE); L(ax, (k * (.0 if k > 0 else .9), -.5), (k * 3, -.5), c=BLUE); ell(ax, (k * 3, 0), .45, 1.0, fc=LB, ec=BLUE, z=4); V(ax, (k * 3, 0), (k * 4.6, 0), GREEN, z=6); T(ax, k * 4.75, .4, r"$\vec{E}$", GREEN, 12); dot(ax, (k * 3, 0))
    T(ax, 3.0, .85, "P", bg="white"); T(ax, -3.0, .85, "P′", bg="white"); ell(ax, (0, 0), .45, 1.0, ec=BLUE, ls="--", z=5); dim(ax, (0, -1.0), (3, -1.0), "r"); dim(ax, (-3, -1.0), (0, -1.0), "r"); T(ax, 3.6, -1.7, "Gaussian cylinder,\narea of end cap = A", BLUE, 10); T(ax, -2.9, 2.2, "infinite sheet,\ncharge density σ", RED, 10)
    return save(fig, path)


def work(path):
    fig, ax = canvas(W, None, (-.6, 10.8), (-1.6, 1.4)); L(ax, (0, 0), (9, 0), lw=1.3); q(ax, (0, 0)); q(ax, (7.4, 0), "+", .16); T(ax, 0, .5, "+Q"); T(ax, 7.4, .5, r"$+q_0$"); V(ax, (7.6, 0), (9.6, 0), GREEN); T(ax, 9.9, .35, r"$\vec{F}_E$", GREEN, 12); dot(ax, (3.6, 0)); T(ax, 3.6, .4, "B"); T(ax, 7.75, -.32, "A"); T(ax, -.1, -.45, "O")
    V(ax, (7.2, .85), (5.9, .85), RED); T(ax, 6.5, 1.15, r"displacement $d\vec{r}$", RED, 10); dim(ax, (0, -.75), (3.6, -.75), r"$r_2$"); dim(ax, (0, -1.25), (7.4, -1.25), r"$r_1$")
    return save(fig, path)


def pointpot(path):
    fig, ax = canvas(W, None, (-.6, 11), (-1.6, 1.3)); L(ax, (0, 0), (10, 0), lw=1.3); q(ax, (0, 0)); T(ax, 0, .5, "+q"); T(ax, -.1, -.45, "O"); dot(ax, (4, 0), (6.6, 0), (7.6, 0)); T(ax, 4, .4, "A"); T(ax, 6.6, .4, "N"); T(ax, 7.6, .4, "M"); T(ax, 10.3, 0, "to ∞"); dim(ax, (6.6, -.45), (7.6, -.45), "dx")
    V(ax, (8.0, .75), (9.4, .75), GREEN); T(ax, 9.7, .8, "F", GREEN); V(ax, (7.5, .85), (6.7, .85), RED); T(ax, 5.3, .95, "displacement", RED, 10); dim(ax, (0, -.75), (4, -.75), "r"); dim(ax, (0, -1.25), (7.6, -1.25), "x")
    return save(fig, path)


def evgraph(path):
    fig, ax = canvas(4.6, None, (-1.3, 7.6), (-.9, 5.4)); axes(ax, (0, 0), 7, 5, "distance r", ""); x = np.linspace(.99, 6.6, 120); curve(ax, x, 4.5 / x, BLUE, 2.2, "--"); curve(ax, x, 4.5 / x**2, RED, 2.2); T(ax, 4.0, 1.75, r"$V\propto 1/r$", BLUE, 12); T(ax, 4.6, .65, r"$E\propto 1/r^2$", RED, 12, bg="white"); T(ax, -.7, 4.4, "V, E")
    return save(fig, path)


def dipole(path):
    fig, ax = canvas(W, None, (-3.8, 5.2), (-1.7, 4.6)); A, B, C = np.array((-2., 0)), np.array((2., 0)), np.array((-1.7, 4.0)); u = C / np.hypot(*C); L(ax, (-3.3, 0), (3.6, 0), lw=1, ls="-.", c=GREY); L(ax, A, C, B); L(ax, (0, 0), C, c=RED); fa, fb = u * (A @ u), u * (B @ u); L(ax, A, fa, c=GREY, ls="--", lw=1.3); L(ax, (0, 0), fb, B, c=GREY, ls="--", lw=1.3)
    q(ax, A); q(ax, B, "-"); dot(ax, C, (0, 0)); T(ax, -2.2, -.5, "A (+q)", RED); T(ax, 2.5, -.5, "B (–q)", BLUE); T(ax, *(C + (0, .3)), "C"); T(ax, .3, .28, "O"); T(ax, -2.15, 2.2, r"$r_1$"); T(ax, .6, 2.2, r"$r_2$"); T(ax, -.65, 2.2, "r", RED); T(ax, -1.05, .25, "ℓ"); T(ax, 1.1, .25, "ℓ"); ang(ax, (0, 0), .55, 113, 180, r"$\theta$", 1.5)
    V(ax, (.7, -1.15), (-.9, -1.15), GREEN); T(ax, -.1, -1.45, r"$\vec{p}$ (from –q to +q)", GREEN, 10); T(ax, 4.0, 2.4, "θ measured from\nthe dipole axis OA", GREY, 9.5)
    return save(fig, path)


def system(path):
    fig, ax = canvas(4.6, None, (-3.8, 4.2), (-3.0, 3.3)); P = [((1.1, 2.6), "1", "+"), ((3.3, 1.2), "2", "-"), ((1.6, -2.2), "3", "+"), ((-3, .9), "n", "+")]; dot(ax, (0, 0)); T(ax, -.3, -.35, "P")
    for p, n, s in P: L(ax, (0, 0), p, lw=1.4); q(ax, p, s); m = np.array(p) * .55; o = np.array((-p[1], p[0])) / np.hypot(*p) * .32; T(ax, *(m + o), f"$r_{n}$"); T(ax, *(np.array(p) * 1.15), f"$q_{n}$", fs=12)
    T(ax, -1.4, -1.4, "· · ·", GREY, 16)
    return save(fig, path)


def zeropot(path):
    fig, ax = canvas(W, None, (-.8, 12.2), (-1.7, 1.2)); u = 4.4
    L(ax, (0, 0), (11, 0), lw=1.3); q(ax, (0, 0)); q(ax, (u, 0), "-"); T(ax, .2, .55, r"$5\times10^{-8}$ C", RED, 10); T(ax, u, .55, r"$-3\times10^{-8}$ C", BLUE, 10); a, b = .625 * u, 2.5 * u; dot(ax, (a, 0), (b, 0), c=GREEN); T(ax, a, .45, r"$P_1$", GREEN); T(ax, b, .45, r"$P_2$", GREEN); T(ax, 0, -.45, "O"); T(ax, u, -.45, "A"); dim(ax, (0, -.75), (a, -.75), "10 cm"); dim(ax, (0, -1.3), (b, -1.3), "40 cm"); dim(ax, (a, -.75), (u, -.75), "6 cm")
    return save(fig, path)


def equi1(path):
    fig, ax = canvas(W, None, (-3.4, 11), (-3.5, 3.1))
    for r in (.7, 1.05, 1.6, 2.5): circ(ax, (0, 0), r, ec=BLUE, ls="--", lw=1.6)
    for t in range(0, 360, 45): V(ax, pt((0, 0), .2, t), pt((0, 0), 2.95, t), GREEN, 1.5)
    q(ax, (0, 0)); T(ax, 0, -3.25, "(a) point charge: concentric spheres", fs=10)
    for y in (-1.6, -.5, .6, 1.7): V(ax, (4.4, y), (10.2, y), GREEN, 1.6)
    for x in (5.2, 7.0, 8.8): poly(ax, [(x - .35, -2.3), (x + .35, -1.5), (x + .35, 2.5), (x - .35, 1.7)], fc="#D6E8F7AA", ec=BLUE, z=3)
    T(ax, 10.55, .6, r"$\vec{E}$", GREEN, 12); T(ax, 7.3, -3.25, "(b) uniform field: parallel planes", fs=10); T(ax, 7.2, 2.85, "equipotential surfaces", BLUE, 10)
    return save(fig, path)


def equi2(path):
    fig, ax = canvas(W, None, (-3.3, 10.1), (-3.2, 2.6)); X, Y = np.meshgrid(np.linspace(-3.1, 3.1, 320), np.linspace(-2.4, 2.4, 260))
    for ox, s, lv in ((0, -1, [-1.6, -.9, -.5, -.25, 0, .25, .5, .9, 1.6]), (6.8, 1, [.75, .95, 1.2, 1.5, 1.8, 2.0, 2.4, 3.2])):
        P = 1 / np.hypot(X + 1, Y) * s + 1 / np.hypot(X - 1, Y); ax.contour(X + ox, Y, P, levels=lv, colors=BLUE, linestyles="--", linewidths=1.5, zorder=2); Q = [(ox - 1, 0, s), (ox + 1, 0, 1)]; bx = (ox - 3.1, ox + 3.1, -2.4, 2.4)
        lines(ax, Q, (ox + 1, 0), bx, 12, 15, at=.4, lw=1.2)
        if s > 0: lines(ax, Q, (ox - 1, 0), bx, 12, 15, at=.4, lw=1.2)
        else: [lines(ax, Q, (ox - 1, 0), bx, 1, o, sgn=-1, at=.5, lw=1.2) for o in (135, 165, 195, 225)]
        q(ax, (ox - 1, 0), "+" if s > 0 else "-"); q(ax, (ox + 1, 0))
    T(ax, 0, -2.85, "(a) electric dipole", fs=10); T(ax, 6.8, -2.85, "(b) two equal positive charges", fs=10)
    return save(fig, path)


def equi3(path):
    fig, ax = canvas(W, None, (-.6, 13), (-2.6, 2.7)); rect(ax, .5, -1.6, .2, 3.2, fc=LR); rect(ax, 4.3, -1.6, .2, 3.2, fc=LB)
    for x in np.linspace(1.2, 3.8, 7): L(ax, (x, -1.5), (x, 1.5), c=BLUE, ls="--", lw=1.4)
    for y in (-.9, .1, 1.1): V(ax, (.75, y), (4.25, y), GREEN, 1.3)
    T(ax, .2, 1.9, "+", RED, 13); T(ax, 4.7, 1.9, "–", BLUE, 14); T(ax, 2.4, -2.3, "(a) two parallel plates", fs=10); T(ax, 2.5, 1.95, "equipotentials", BLUE, 9.5)
    # sphere + earthed plate by image charge
    rect(ax, 11.6, -2.0, .2, 4.0, fc=LGR); d = 3.2; X, Y = np.meshgrid(np.linspace(7.2, 11.6, 300), np.linspace(-1.95, 1.95, 200)); P = 1 / np.hypot(X - 11.6 + d, Y) - 1 / np.hypot(X - 11.6 - d, Y); P[np.hypot(X - 8.4, Y) < .72] = np.nan
    ax.contour(X, Y, P, levels=[.05, .11, .18, .27, .4, .6, .85], colors=BLUE, linestyles="--", linewidths=1.4); circ(ax, (8.4, 0), .7, fc=LR); T(ax, 8.4, 0, "+ V", RED); T(ax, 12.35, 0, "plate"); T(ax, 9.6, -2.3, "(b) charged sphere and a plate", fs=10)
    return save(fig, path)


def perp(path):
    fig, ax = canvas(4.6, None, (-.5, 8), (-2.3, 2.6)); dot(ax, (0, 0)); T(ax, -.2, .35, "P")
    for t in np.linspace(-16, 16, 5): L(ax, (0, 0), pt((0, 0), 5, t), lw=1.1, c=GREY, ls="--")
    a = np.radians(np.linspace(-18, 18, 40)); curve(ax, 5 * np.cos(a), 5 * np.sin(a), BLUE, 2.4); V(ax, (5, 0), (7, 0), GREEN); T(ax, 7.3, .3, r"$\vec{E}$", GREEN, 12); V(ax, (5, 0), (5, 1.15), RED); T(ax, 5.5, 1.1, r"$d\vec{x}$", RED, 12); right(ax, (5, 0), (6, 0), (5, 1), .25); T(ax, 4.6, -2.0, "equipotential surface", BLUE, 10)
    return save(fig, path)


def twoch(path):
    fig, ax = canvas(4.8, None, (-2.4, 5.2), (-1.8, 4)); [V(ax, (0, 0), p, INK, 1.3) for p in ((4.6, 0), (0, 3.6), (-1.6, -1.3))]; T(ax, 4.8, .25, "x"); T(ax, -.25, 3.6, "y"); T(ax, -1.9, -1.4, "z"); T(ax, .15, -.35, "O"); A, B = (1.1, 2.7), (3.8, 2.2); V(ax, (0, 0), A, BLUE); V(ax, (0, 0), B, BLUE); L(ax, A, B, c=RED, ls="--"); q(ax, A); q(ax, B); T(ax, 1.1, 3.2, r"A ($q_1$)"); T(ax, 4.3, 2.75, r"B ($q_2$)"); T(ax, .3, 1.7, r"$\vec{r}_1$", BLUE, 12); T(ax, 2.5, 1.05, r"$\vec{r}_2$", BLUE, 12); T(ax, 2.5, 2.8, r"$r_{12}$", RED, 12)
    return save(fig, path)


def square(path):
    fig, ax = canvas(3.6, None, (-1, 4), (-.9, 4)); P = [(0, 3), (3, 3), (3, 0), (0, 0)]; L(ax, *P, P[0]); L(ax, P[0], P[2], c=GREY, ls="--"); L(ax, P[1], P[3], c=GREY, ls="--"); S = "++--"
    for p, s in zip(P, S): q(ax, p, s, .24); T(ax, p[0] + (-.55 if p[0] < 1 else .6), p[1] + (.3 if p[1] > 1 else -.3), ("+" if s == "+" else "–") + "q", RED if s == "+" else BLUE)
    T(ax, 1.5, 3.3, "r"); T(ax, 3.35, 1.5, "r"); T(ax, 2.35, 1.85, r"$r\sqrt{2}$")
    return save(fig, path)


def couple(path):
    fig, ax = canvas(W, None, (-.6, 9.6), (-2.6, 2.7))
    for y in (-1.9, -.65, .6, 1.85): V(ax, (0, y), (8.4, y), GREEN, 1.2)
    T(ax, 8.8, 1.9, r"$\vec{E}$", GREEN, 13); c = np.array((4, -.05)); A, B = np.array(pt(c, 1.7, 40)), np.array(pt(c, 1.7, 220)); L(ax, B, A, lw=2.6); V(ax, c - (.0, .0), pt(c, 1.0, 40), PURPLE, 3); T(ax, 4.95, .2, r"$\vec{p}$", PURPLE, 13); q(ax, A, r=.22); q(ax, B, "-", .22); V(ax, A + (.2, 0), A + (1.6, 0), RED); T(ax, *(A + (2.0, .25)), "qE", RED); V(ax, B - (.2, 0), B - (1.6, 0), RED); T(ax, *(B - (1.9, .3)), "–qE", RED)
    L(ax, B, B + (1.9, 0), ls="--", c=GREY, lw=1.2); ang(ax, B, .75, 0, 40, r"$\theta$", 1.35); T(ax, 3.4, .75, "2ℓ"); T(ax, *(A + (.05, .45)), "+q", RED); T(ax, *(B + (0, -.5)), "–q", BLUE)
    return save(fig, path)


def shield(path):
    fig, ax = canvas(W, None, (-.6, 13), (-3.0, 2.8)); c = (2.8, 0); circ(ax, c, 1.3, fc=LGR); circ(ax, c, .95, fc="white")
    for y in (-2.1, 2.1): V(ax, (0, y), (5.7, y), GREEN, 1.4)
    for y in (-.55, .55, 0):
        k = np.sqrt(1.3**2 - (1.1 * y)**2) if y else 1.3; V(ax, (0, y * 1.1), (2.8 - k, y * 1.1), GREEN, 1.4); V(ax, (2.8 + k, y * 1.1), (5.7, y * 1.1), GREEN, 1.4); T(ax, 2.8 - k + .2, y * 1.1, "–", BLUE, 12); T(ax, 2.8 + k - .19, y * 1.1, "+", RED, 11)
    T(ax, 2.8, 0, "E = 0"); T(ax, 2.8, -2.65, "(a) hollow conductor in a field", fs=10)
    x = np.linspace(7.8, 11, 60); a = np.linspace(0, 2 * np.pi, 200); r = 1.25 + .45 * np.cos(a) + .15 * np.cos(2 * a); X, Y = 9.4 + 1.15 * r * np.cos(a), r * np.sin(a) * .95; poly(ax, list(zip(X, Y)), fc=LGR); g = lambda t: np.interp(t, a, X), 
    for t in np.radians([0, 25, 50, 80, 115, 150, 180, 210, 245, 280, 310, 335]):
        i = int(t / (2 * np.pi) * 199); p = np.array((X[i], Y[i])); e = np.array((X[(i + 2) % 199] - X[i - 2], Y[(i + 2) % 199] - Y[i - 2])); n = np.array((e[1], -e[0])) / np.hypot(*e); V(ax, p, p + n * .85, GREEN, 1.4, ms=10); T(ax, *(p - n * .2), "+", RED, 11)
    T(ax, 9.4, .1, "E = 0,\nV constant", fs=10); T(ax, 9.6, -2.65, "(b) charged conductor: E normal to surface", fs=10)
    return save(fig, path)


def mol(ax, c, a=0, w=1.0, h=.5, s=.24): ell(ax, c, w, h, a, fc=LY); u = np.array((np.cos(np.radians(a)), np.sin(np.radians(a)))) * s; T(ax, *(np.array(c) - u), "–", BLUE, 12); T(ax, *(np.array(c) + u), "+", RED, 11)


def molecules(path):
    fig, ax = canvas(W, None, (-.4, 13.6), (-5.6, 2.5)); T(ax, 0, 2.2, "Polar", RED, 12, ha="left"); T(ax, 0, -1.9, "Non-polar", BLUE, 12, ha="left")
    ell(ax, (1.8, .4), 3.2, 1.5, fc=LB); q(ax, (2.5, .4), r=.26); q(ax, (1.2, .4), "-", .26); T(ax, 1.8, -.9, "centres of + and –\nare separate", fs=9.5)
    circ(ax, (5.7, .2), .95, fc=LG); circ(ax, (6.7, .75), .5, fc="white"); T(ax, 5.6, .2, "Cl", fs=12); T(ax, 6.75, .8, "H", fs=12); T(ax, 6.1, -1.1, "HCl", fs=10); V(ax, (6.5, -.55), (7.5, 0), PURPLE); T(ax, 7.6, -.4, r"$\vec{p}$", PURPLE, 12)
    O = np.array((10.6, .7)); circ(ax, O, .8, fc=LR); h = [O + 1.15 * np.array((np.cos(np.radians(t)), np.sin(np.radians(t)))) for t in (-90 - 52.5, -90 + 52.5)]; [circ(ax, p, .48, fc="white", z=3) for p in h]; [T(ax, *p, "H", fs=12, zorder=6) for p in h]; T(ax, *(O + (0, .15)), "O", fs=12); T(ax, 10.6, -1.1, r"H$_2$O (bond angle about 105°)", fs=10); V(ax, (12.4, 1.2), (12.4, -.2), PURPLE); T(ax, 12.8, .5, r"$\vec{p}$", PURPLE, 12)
    circ(ax, (1.8, -3.3), .95, fc=LB); T(ax, 1.8, -3.3, "±", RED, 16); T(ax, 1.8, -5.0, "centres of + and –\ncoincide", fs=9.5)
    for x in (5.6, 6.8): circ(ax, (x, -3.3), .75, fc="white"); T(ax, x, -3.3, "H", fs=12)
    T(ax, 6.2, -4.8, r"H$_2$", fs=10); circ(ax, (10.6, -3.3), .7, fc=LGR, z=3); [circ(ax, (x, -3.3), .75, fc=LR) for x in (9.5, 11.7)]; T(ax, 10.6, -3.3, "C", fs=12, zorder=6); T(ax, 9.3, -3.3, "O", fs=12); T(ax, 11.9, -3.3, "O", fs=12); T(ax, 10.6, -4.8, r"CO$_2$ (straight, p = 0)", fs=10)
    return save(fig, path)


def polarise(path):
    fig, ax = canvas(W, None, (-.3, 14.5), (-1.7, 4)); G = [(x, y) for x in (.55, 1.6, 2.65) for y in (.5, 1.5, 2.5)]
    for i, (o, lab) in enumerate(((0, "(a) non-polar,\nno field"), (3.75, "(b) non-polar,\nin a field"), (7.5, "(c) polar,\nno field"), (11.2, "(d) polar,\nin a field"))):
        rect(ax, o, 0, 3.2, 3, fc="#FBFBFF"); T(ax, o + 1.6, -1.15, lab, fs=9.5)
        for j, (x, y) in enumerate(G):
            if i == 0: circ(ax, (o + x, y), .36, fc=LY, lw=1.3); T(ax, o + x, y, "±", RED, 12)
            elif i == 1: mol(ax, (o + x, y), 0, .92, .5, .2)
            else: mol(ax, (o + x, y), (0 if i == 3 else (35, 140, 260, 80, 200, 320, 170, 290, 20)[j]) + (0 if i == 2 else (4, -6, 3, -3, 6, -4, 5, -5, 2)[j]), .95, .46, .24)
        if i % 2: V(ax, (o + .6, 3.4), (o + 2.3, 3.4), GREEN); T(ax, o + 2.7, 3.5, r"$\vec{E}_0$", GREEN, 11)
        else: T(ax, o + 1.6, 3.4, r"$E_0=0$", GREEN, 11)
    return save(fig, path)


def reduce(path):
    fig, ax = canvas(W, None, (-.4, 14.2), (-1.7, 3.7))
    for i, (o, lab) in enumerate(((0, "(a) molecules align"), (5, "(b) induced surface charges\nmake a field $E_0$"), (10, "(c) net field $E'=E-E_0$"))):
        rect(ax, o, 0, .22, 3, fc=LR); rect(ax, o + 3.6, 0, .22, 3, fc=LB); rect(ax, o + .7, .1, 2.4, 2.8, fc=LY); [T(ax, o - .2, y, "+", RED, 12) for y in np.arange(.3, 3, .6)]; [T(ax, o + 4.02, y, "–", BLUE, 13) for y in np.arange(.3, 3, .6)]; T(ax, o + 1.9, -1.1, lab, fs=9.5); V(ax, (o + .9, 3.3), (o + 2.7, 3.3), GREEN); T(ax, o + 3.1, 3.4, r"$\vec{E}$", GREEN, 12)
        if i == 0: [mol(ax, (o + x, y), 0, .98, .44, .24) for x in (1.32, 2.46) for y in (.5, 1.1, 1.7, 2.3)]
        if i == 1: [T(ax, o + .92, y, "–", BLUE, 13) for y in np.arange(.4, 2.9, .55)]; [T(ax, o + 2.88, y, "+", RED, 12) for y in np.arange(.4, 2.9, .55)]; V(ax, (o + 2.5, 1.5), (o + 1.3, 1.5), PURPLE); T(ax, o + 1.9, 1.95, r"$\vec{E}_0$", PURPLE, 12)
        if i == 2: V(ax, (o + 1.4, 1.5), (o + 2.3, 1.5), RED); T(ax, o + 1.9, 2.0, r"$\vec{E}\,'$", RED, 12)
    return save(fig, path)


def capprin(path):
    fig, ax = canvas(W, None, (-.8, 13.2), (-1.8, 3.8)); Y = np.arange(.3, 3, .55)
    def pl(x, l=None, r=None, n=""): rect(ax, x, 0, .2, 3, fc=LGR); [T(ax, x - .22, y, l, RED if l == "+" else BLUE, 12) for y in Y if l]; [T(ax, x + .42, y, r, RED if r == "+" else BLUE, 12) for y in Y if r]; T(ax, x + .1, 3.4, n)
    pl(.4, None, "+", r"$P_1$"); T(ax, .8, -1.0, "potential V\n" + r"$C_1=Q/V$", fs=10)
    pl(4.2, None, "+", r"$P_1$"); pl(6.0, "–", "+", r"$P_2$"); T(ax, 5.3, -1.0, "(a) charges induced on $P_2$", fs=10)
    pl(9.4, None, "+", r"$P_1$"); pl(11.2, "–", None, r"$P_2$"); earth(ax, (11.4, .7), (12.2, .7), (12.2, .1)); T(ax, 10.6, -1.0, r"(b) $P_2$ earthed: $C_2=\dfrac{Q}{V-V_1}$", fs=10)
    return save(fig, path)


def series(path):
    fig, ax = canvas(W, None, (-.8, 13.8), (-2.3, 2.2)); xs = (1.4, 4.0, 6.6); L(ax, (0, 0), (xs[0] - .15, 0)); L(ax, (xs[0] + .15, 0), (xs[1] - .15, 0)); L(ax, (xs[1] + .15, 0), (xs[2] - .15, 0)); earth(ax, (xs[2] + .15, 0), (8, 0), (8, -.6)); dot(ax, (0, 0))
    for i, x in enumerate(xs):
        for g in (-1, 1): L(ax, (x + g * .15, -.7), (x + g * .15, .7), lw=3); T(ax, x + g * .5, .45, "+Q" if g < 0 else "–Q", RED if g < 0 else BLUE, 10)
        T(ax, x, 1.05, f"$C_{i + 1}$", fs=12); dim(ax, (x - .65, -1.05), (x + .65, -1.05), f"$V_{i + 1}$")
    dim(ax, (0, -1.8), (8, -1.8), "V"); T(ax, 9.3, 0, "≡", fs=22); L(ax, (10.2, 0), (11.35, 0)); earth(ax, (11.65, 0), (13, 0), (13, -.6)); [L(ax, (11.5 + g * .15, -.7), (11.5 + g * .15, .7), lw=3) for g in (-1, 1)]; T(ax, 11.5, 1.05, r"$C_s$", fs=12); T(ax, 11.0, .45, "+Q", RED, 10); T(ax, 12.0, .45, "–Q", BLUE, 10); dim(ax, (10.2, -1.8), (13, -1.8), "V")
    return save(fig, path)


def parallel(path):
    fig, ax = canvas(5.6, None, (-1, 8.2), (-2.6, 2.5)); L(ax, (0, 0), (1.4, 0)); dot(ax, (1.4, 0), (5.6, 0)); T(ax, 1.05, .35, "A"); T(ax, 5.95, .35, "B"); earth(ax, (5.6, 0), (7.2, 0), (7.2, -.5))
    for i, y in enumerate((1.6, 0, -1.6)):
        L(ax, (1.4, 0), (1.4, y), (3.35, y)); L(ax, (3.65, y), (5.6, y), (5.6, 0)); [L(ax, (3.5 + g * .15, y - .45), (3.5 + g * .15, y + .45), lw=3) for g in (-1, 1)]; T(ax, 3.5, y + .72, f"$C_{i + 1}$", fs=12); T(ax, 2.7, y + .3, f"$+Q_{i + 1}$", RED, 10); T(ax, 4.35, y + .3, f"$-Q_{i + 1}$", BLUE, 10)
    dim(ax, (1.4, -2.35), (5.6, -2.35), "V")
    return save(fig, path)


def ex816(path):
    fig, ax = canvas(5.6, None, (-1, 8), (-3.6, 1.0)); dot(ax, (0, 0), (2, 0), (0, -3.2), (4.4, 0), (2, -3.2)); T(ax, -.35, 0, "A"); T(ax, -.35, -3.2, "B"); capacitor(ax, (0, 0), (2, 0), "C"); capacitor(ax, (2, 0), (4.4, 0), r"$C_3$ = 1"); capacitor(ax, (2, 0), (2, -1.6), r"$C_1$ = 8", off=-.85); capacitor(ax, (2, -1.6), (2, -3.2), r"$C_2$ = 4", off=-.85); L(ax, (4.4, 0), (6.4, 0)); capacitor(ax, (4.4, 0), (4.4, -3.2), r"$C_4$ = 4", off=-.85); capacitor(ax, (6.4, 0), (6.4, -3.2), r"$C_5$ = 4", off=-.85); L(ax, (0, -3.2), (6.4, -3.2))
    return save(fig, path)


def ppcap(path):
    fig, ax = canvas(5.6, None, (-2.4, 7), (-1.7, 3.8)); rect(ax, 0, 0, .2, 3, fc=LR); rect(ax, 4, 0, .2, 3, fc=LB); earth(ax, (4.2, .5), (5.2, .5), (5.2, -.2))
    for y in np.arange(.3, 3, .6): T(ax, .45, y, "+", RED, 12); T(ax, 3.75, y, "–", BLUE, 13); V(ax, (.7, y), (3.5, y), GREEN, 1.6)
    T(ax, .1, 3.4, "+σ", RED); T(ax, 4.1, 3.4, "–σ", BLUE); T(ax, 2.1, 3.35, r"$E=\sigma/\varepsilon_0$", GREEN, 11); T(ax, -1.2, 1.5, "E = 0", GREEN); T(ax, 5.7, 1.8, "E = 0", GREEN); dim(ax, (.2, -.6), (4, -.6), "d"); T(ax, 2.1, -1.35, "area of each plate = A", fs=10)
    return save(fig, path)


def slab(path):
    fig, ax = canvas(5.6, None, (-1.6, 8.4), (-1.9, 3.9)); rect(ax, 0, 0, .2, 3, fc=LR); rect(ax, 5, 0, .2, 3, fc=LB); rect(ax, 1.3, .05, 2.6, 2.9, fc=LY); earth(ax, (5.2, .4), (6, .4), (6, -.3))
    for y in np.arange(.3, 3, .6): T(ax, .45, y, "+", RED, 12); T(ax, 4.75, y, "–", BLUE, 13); T(ax, 1.52, y, "–", BLUE, 12); T(ax, 3.68, y, "+", RED, 12)
    T(ax, .1, 3.4, "+Q", RED); T(ax, 5.1, 3.4, "–Q", BLUE); T(ax, 1.5, 3.4, r"$-Q_p$", BLUE); T(ax, 3.7, 3.4, r"$+Q_p$", RED); V(ax, (1.9, 2.0), (3.3, 2.0), GREEN); T(ax, 2.6, 2.4, r"$\vec{E}_0$", GREEN, 12); V(ax, (3.0, .9), (2.2, .9), PURPLE); T(ax, 2.6, 1.3, r"$\vec{E}_p$", PURPLE, 12); dim(ax, (1.3, -.45), (3.9, -.45), "t"); dim(ax, (.2, -1.2), (5, -1.2), "d"); T(ax, 7.1, 2.3, "dielectric slab,\nconstant k", fs=10); L(ax, (5.95, 2.1), (3.95, 1.6), lw=1, c=GREY)
    return save(fig, path)


def nslab(path):
    fig, ax = canvas(W, None, (-.6, 12.4), (-2.6, 4.2)); y = 3
    L(ax, (2, 3.8), (2, 3.2)); L(ax, (2, -1.4), (2, -.8)); rect(ax, .4, 3, 3.2, .2, fc=LGR); rect(ax, .4, -.8, 3.2, .2, fc=LGR); T(ax, 2.35, 3.8, "A"); T(ax, 2.35, -1.4, "B")
    for a, b, k, c in ((3, 1.9, "1", LY), (1.9, .7, "2", LB), (.3, -.6, "n", LG)): rect(ax, .4, b, 3.2, a - b, fc=c); T(ax, 2, (a + b) / 2, f"$k_{k}$", fs=13); dim(ax, (4.0, b), (4.0, a), f"$t_{k}$", off=(.35, 0))
    T(ax, 2, .5, "· · ·", fs=12); T(ax, 2, -2.2, "(a) one above the other:\ncapacitors in series", fs=10)
    L(ax, (9, 3.0), (9, 2.4)); L(ax, (9, -.8), (9, -.2)); rect(ax, 6.6, 2.2, 4.8, .2, fc=LGR); rect(ax, 6.6, -.2, 4.8, .2, fc=LGR)
    for i, (k, c) in enumerate((("1", LY), ("2", LB), ("n", LG))): rect(ax, 6.6 + 1.6 * i, 0, 1.6, 2.2, fc=c); T(ax, 7.4 + 1.6 * i, 1.1, f"$k_{k}$", fs=13); T(ax, 7.4 + 1.6 * i, 1.9, f"$A_{k}$", fs=10.5)
    dim(ax, (11.8, 0), (11.8, 2.2), "d", off=(.3, 0)); T(ax, 9, -2.2, "(b) side by side:\ncapacitors in parallel", fs=10)
    return save(fig, path)


def displ(path):
    fig, ax = canvas(5.8, None, (-2.2, 8.6), (-1.1, 4.2)); L(ax, (2.55, 3), (0, 3), (0, 0)); L(ax, (3.85, 3), (6.4, 3), (6.4, 0)); cell(ax, (0, 0), (3.2, 0), "DC source", off=-.6); key(ax, (3.2, 0), (6.4, 0), "key"); rect(ax, 2.7, 2.3, 1.0, 1.4, fc=LY); L(ax, (2.6, 2.3), (2.6, 3.7), lw=3.4); L(ax, (3.8, 2.3), (3.8, 3.7), lw=3.4); [V(ax, (2.8, y), (3.6, y), PURPLE, 1.7, ms=10) for y in (2.6, 3.0, 3.4)]
    T(ax, 2.25, 3.35, "+q", RED); T(ax, 4.2, 3.35, "–q", BLUE); T(ax, 3.2, 1.7, r"displacement current $i_d$", PURPLE, 10); V(ax, (0, 1.0), (0, 2.0), RED); T(ax, -.4, 1.5, r"$i_c$", RED, 12); V(ax, (6.4, 2.0), (6.4, 1.0), RED); T(ax, 7.5, 1.5, "conduction\ncurrent $i_c$", RED, 10)
    return save(fig, path)


def energy(path):
    fig, ax = canvas(W, None, (-.8, 11.8), (-1.3, 3.8)); L(ax, (1.85, 2.6), (0, 2.6), (0, 0)); L(ax, (2.15, 2.6), (4, 2.6), (4, 0)); [L(ax, (x, 2.1), (x, 3.1), lw=3) for x in (1.85, 2.15)]; cell(ax, (0, 0), (4, 0), "V", off=-.5); T(ax, 2, 3.45, "C"); T(ax, 1.45, 2.95, "+Q", RED, 10); T(ax, 2.6, 2.95, "–Q", BLUE, 10)
    O = (6.4, -.2); axes(ax, O, 4.6, 3.6, "q", "V"); poly(ax, [O, (10.2, -.2), (10.2, 2.7)], fc=LG, ec="none", z=1); L(ax, O, (10.2, 2.7), c=RED, lw=2.4); L(ax, (10.2, -.2), (10.2, 2.7), c=GREY, ls="--"); rect(ax, 8.3, -.2, .25, 1.55, fc=LY, z=3, lw=1.2); T(ax, 8.45, -.6, "dq", fs=10); T(ax, 10.2, -.6, "Q"); T(ax, 9.5, .7, "area\n= ½QV", GREEN, 10)
    return save(fig, path)


def vdg(path):
    fig, ax = canvas(5.6, None, (-4.6, 6.4), (-1.6, 9.6)); t = np.radians(np.linspace(0, 180, 60))
    for r, b, y0, y1, c, fc in ((3.4, 3.2, -1, 5.4, INK, "#F7FAFD"), (2.4, 2.3, 4.6, 5.6, RED, LR)): poly(ax, [(.4 + r, y0)] + [(.4 + r * np.cos(a), y1 + b * np.sin(a)) for a in t] + [(.4 - r, y0)], fc=fc, ec=c, lw=2.4)
    for a in range(10, 180, 20): T(ax, .4 + 2.15 * np.cos(np.radians(a)), 5.6 + 2.02 * np.sin(np.radians(a)), "+", RED, 12)
    for y in (6.0, 0.6): circ(ax, (-.6, y), .42, fc=LGR, z=5)
    L(ax, (-1.02, .6), (-1.02, 6.0), c="#8B5A2B", lw=4); L(ax, (-.18, .6), (-.18, 6.0), c="#8B5A2B", lw=4); T(ax, -.6, 6.0, r"$P_2$", fs=9.5, zorder=8); T(ax, -.6, .6, r"$P_1$", fs=9.5, zorder=8); [T(ax, -1.28, y, "+", RED, 11) for y in (2.4, 3.0, 3.6, 4.2, 4.9)]; V(ax, (-.75, 2.9), (-.75, 4.1), BLUE); T(ax, -.45, 3.5, "B", BLUE)
    for k in (-.12, .0, .12): L(ax, (-1.75, 1.5 + k), (-1.12, 1.5 + k * .6), lw=1.3); L(ax, (-1.7, 5.9 + k), (-1.12, 5.9 + k * .6), lw=1.3)
    T(ax, -1.75, 1.92, "A"); T(ax, -1.62, 6.3, "C"); L(ax, (-1.7, 5.9), (-1.98, 5.9), lw=1.6)
    L(ax, (-1.75, 1.5), (-3.9, 1.5), (-3.9, .9)); block(ax, -3.9, .5, .9, .8, "P", fc=LY); earth(ax, (-3.9, .1), (-3.9, -.5)); T(ax, -3.75, 2.35, "50 kV\nDC supply", fs=9.5); L(ax, (.25, 1.0), (.25, 2.0), lw=4, c=TEAL); T(ax, .3, 2.35, "M", TEAL); L(ax, (.25, 1.4), (.95, 1.4), (.95, -.55), (3.8, -.55), lw=1.3, c=TEAL)
    rect(ax, 1.35, -.2, .9, 6.0, fc="white", lw=2, z=4); circ(ax, (1.8, 6.05), .3, fc=LY, z=6); T(ax, 1.8, 6.05, "I", zorder=8); [V(ax, (1.8, y), (1.8, y - 1.0), PURPLE, z=7) for y in (5.2, 3.6, 2.0)]; T(ax, 1.55, 3.0, "E", zorder=8); T(ax, .3, 7.3, "D", RED, 13); T(ax, -2.1, 8.0, "S"); earth(ax, (3.8, 1), (4.6, 1), (4.6, .3)); block(ax, 1.8, -.75, 1.0, .35, "target", fc=LGR, fs=9)
    T(ax, 5.1, 3.6, "nitrogen at\nhigh pressure\nfills S", GREY, 9.5)
    return save(fig, path)


def q13(path):
    fig, ax = canvas(5.4, None, (-.8, 9), (-1.7, 4)); L(ax, (1.4, 3.7), (1.4, 3)); L(ax, (1.4, 0), (1.4, -.7)); T(ax, 1.75, 3.7, "P"); T(ax, 1.75, -.7, "Q"); L(ax, (6.6, 3.7), (6.6, 3)); L(ax, (6.6, 0), (6.6, -.7)); T(ax, 6.95, 3.7, "P"); T(ax, 6.95, -.7, "Q")
    for i, (k, c) in enumerate((("$k_1$ = 1", "white"), ("$k_2$ = 3", LY), ("$k_3$ = 6", LB))): rect(ax, 0, 2 - i, 2.8, 1, fc=c); T(ax, 1.4, 2.5 - i, k); T(ax, 3.2, 2.5 - i, "d/3", GREY, 10)
    rect(ax, 5, 0, 1.6, 3, fc=LG); T(ax, 5.8, 1.5, "$k_1$ = 4"); rect(ax, 6.6, 1.5, 1.6, 1.5, fc=LY); rect(ax, 6.6, 0, 1.6, 1.5, fc=LB); T(ax, 7.4, 2.25, "$k_2$ = 3"); T(ax, 7.4, .75, "$k_3$ = 6"); T(ax, 8.6, 2.25, "d/2", GREY, 10); T(ax, 8.6, .75, "d/2", GREY, 10); T(ax, 5.7, 3.35, "A/2", GREY, 10); T(ax, 7.6, 3.35, "A/2", GREY, 10); T(ax, 1.4, -1.35, "(a)"); T(ax, 6.6, -1.35, "(b)"); T(ax, 4.6, 1.5, "d", GREY)
    for x, w in ((0, 2.8), (5, 3.2)): [L(ax, (x, y), (x + w, y), lw=3.6, z=5) for y in (0, 3)]
    return save(fig, path)


ALL = dict(gsphere=gsphere, gwire=gwire, gsheet=gsheet, work=work, pointpot=pointpot, evgraph=evgraph, dipole=dipole, system=system, zeropot=zeropot, equi1=equi1, equi2=equi2, equi3=equi3, perp=perp, twoch=twoch, square=square, couple=couple, shield=shield, molecules=molecules, polarise=polarise, reduce=reduce, capprin=capprin, series=series, parallel=parallel, ex816=ex816, ppcap=ppcap, slab=slab, nslab=nslab, displ=displ, energy=energy, vdg=vdg, q13=q13)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
