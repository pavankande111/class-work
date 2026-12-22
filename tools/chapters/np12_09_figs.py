"""Diagrams for Notes - Physics XII, Ch 9 Current Electricity."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2


def arr(ax, p, q, s=None, off=(0, .3), c=RED, at=.5, fs=11):
    """current arrow head on the wire p-q, with label"""
    p, q = np.array(p, float), np.array(q, float); u = (q - p) / np.hypot(*(q - p)); m = p + at * (q - p); V(ax, m - .12 * u, m + .14 * u, c, 2.2, ms=14, z=6)
    if s: T(ax, m[0] + off[0], m[1] + off[1], s, c, fs)


def plug(ax, p, q, s="K", off=.45):
    """plug key: dot in brackets"""
    p, q = np.array(p, float), np.array(q, float); u = (q - p) / np.hypot(*(q - p)); m = (p + q) / 2; L(ax, p, m - .2 * u, lw=1.6); L(ax, m + .2 * u, q, lw=1.6); circ(ax, m, .2, fc="white", lw=1.5, z=4); dot(ax, m, r=4, z=6); v = np.array((-u[1], u[0])); T(ax, *(m + off * v), s)


def rheo(ax, p, q, s=None, off=-.45, size=1.1): resistor(ax, p, q, None, size, .14); p, q = np.array(p, float), np.array(q, float); m = (p + q) / 2; u = (q - p) / np.hypot(*(q - p)); v = np.array((-u[1], u[0])); V(ax, m - .32 * v - .35 * u, m + .38 * v + .35 * u, INK, 1.4, ms=10); s and T(ax, *(m + off * v), s)


def network(path):
    fig, ax = canvas(5.6, None, (-1.1, 7.1), (-.7, 3.7)); resistor(ax, (0, 3), (3, 3), "R"); resistor(ax, (3, 3), (6, 3), "R"); cell(ax, (0, 3), (0, 0), r"$\varepsilon_1$", -.55); L(ax, (0, 0), (0, 0)); resistor(ax, (0, 0), (3, 0), "R", off=-.35); L(ax, (3, 0), (6, 0)); cell(ax, (6, 3), (6, 0), r"$\varepsilon_2$", .55); resistor(ax, (3, 3), (3, 1.5), "R", .7, off=.38); L(ax, (3, 1.5), (3, 0)); dot(ax, (3, 3), (3, 0)); T(ax, 3, 3.4, "a", RED, 13); T(ax, 3, -.4, "b", RED, 13)
    for x, s in ((1.4, "1"), (2.6, "2"), (4.7, "3")): circ(ax, (x, .9 if s != "2" else .8), .24, fc=LY, lw=1.1); T(ax, x, .9 if s != "2" else .8, s, BLUE)
    return save(fig, path)


def junction(path):
    fig, ax = canvas(4.6, None, (-3, 3.2), (-2.6, 2.6)); dot(ax, (0, 0), r=8); T(ax, -.5, .02, "P", fs=12)
    for i, (t, d) in enumerate(((-100, 1), (-20, 0), (25, 1), (70, 1), (125, 0), (205, 0)), 1):
        a, b = np.array(pt((0, 0), 2.0, t)), np.array((0., 0)); L(ax, a, b); k = .5; c = GREEN if d else RED; arr(ax, *((a, b) if d else (b, a)), None, c=c, at=.5 if d else .6); T(ax, *pt((0, 0), 2.35, t), f"$I_{i}$", c, 13)
    T(ax, -1.9, -2.3, "green: arriving (+)", GREEN, 9.5); T(ax, 1.7, -2.3, "red: leaving (–)", RED, 9.5)
    return save(fig, path)


def network2(path):
    fig, ax = canvas(6.2, None, (-1.1, 8.1), (-.9, 4)); resistor(ax, (0, 3), (3.5, 3), r"$R_1$"); resistor(ax, (3.5, 3), (7, 3), r"$R_2$"); cell(ax, (0, 3), (0, 0), r"$\varepsilon_1$", -.55); resistor(ax, (0, 0), (3.5, 0), r"$R_3$", off=-.38); resistor(ax, (3.5, 0), (7, 0), r"$R_4$", off=-.38); cell(ax, (7, 3), (7, 0), r"$\varepsilon_2$", .55); resistor(ax, (3.5, 3), (3.5, 0), r"$R_5$", off=.45); dot(ax, (3.5, 3), (3.5, 0))
    for s, x, y in (("A", -.2, 3.3), ("B", 3.5, 3.4), ("C", 7.2, 3.3), ("D", 7.2, -.35), ("F", 3.5, -.4), ("G", -.2, -.35)): T(ax, x, y, s, fs=12)
    arr(ax, (0, 3), (1.2, 3), r"$I_1$"); arr(ax, (7, 3), (5.8, 3), r"$I_2$"); arr(ax, (3.5, 3), (3.5, 1.9), r"$I_3$", (-.4, .1)); arr(ax, (1.2, 0), (0, 0), r"$I_1$", (0, -.35)); arr(ax, (5.8, 0), (7, 0), r"$I_2$", (0, -.35))
    for x, a, b in ((1.6, 200, -100), (5.3, -20, 280)): t = np.radians(np.linspace(a, b, 60)); curve(ax, x + .6 * np.cos(t), 1.5 + .6 * np.sin(t), PURPLE, 1.6, arrow=.97)
    T(ax, 1.6, 1.5, "loop 1", PURPLE, 9.5); T(ax, 5.3, 1.5, "loop 2", PURPLE, 9.5)
    return save(fig, path)


def ex91(path):
    fig, ax = canvas(3.6, None, (-2.7, 3), (-.6, 5)); P = [(0, 4.6), (0, 3.4), (0, 2.2), (0, 1.1)]; [L(ax, a, b) for a, b in zip(P, P[1:])]; dot(ax, *P[1:])
    arr(ax, P[0], P[1], r"$I_1$ = 17 A", (.85, 0)); L(ax, P[1], (1.4, 3.4)); arr(ax, P[1], (1.4, 3.4), None, at=.7); T(ax, 2.05, 3.4, "3 A", RED); arr(ax, P[1], P[2], r"$I_3$", (-.4, 0)); L(ax, P[2], (1.4, 2.2)); arr(ax, (1.4, 2.2), P[2], None); T(ax, 2.05, 2.2, "2 A", RED); arr(ax, P[2], P[3], r"$I_5$", (-.4, 0)); L(ax, P[3], (-1.2, 0)); L(ax, P[3], (1.2, 0)); arr(ax, P[3], (-1.2, 0), None, at=.7); arr(ax, P[3], (1.2, 0), None, at=.7); T(ax, -1.5, -.25, r"X = $I_6$", RED); T(ax, 1.6, -.25, "9 A", RED)
    [T(ax, -.35, y + .12, s) for y, s in ((3.4, "B"), (2.2, "C"), (1.1, "D"))]
    return save(fig, path)


def ex92(path):
    fig, ax = canvas(5, None, (-.9, 6.9), (-.7, 4.3)); L(ax, (0, 3.4), (0, 0)); L(ax, (6, 3.4), (6, 0)); cell(ax, (0, 3.4), (6, 3.4), "7 V, 1 Ω", .55); cell(ax, (0, 1.9), (6, 1.9), "13 V, 2 Ω", .55); resistor(ax, (0, 0), (6, 0), "12 Ω", off=.4); dot(ax, (0, 1.9), (6, 1.9))
    arr(ax, (3, 3.4), (0, 3.4), r"$I_1$"); arr(ax, (3, 1.9), (0, 1.9), r"$I_2$"); arr(ax, (0, 1.9), (0, 0), r"$I_1+I_2$", (.8, 0)); arr(ax, (0, 0), (2.5, 0), None)
    for s, x, y in (("A", -.35, 3.4), ("B", 6.35, 3.4), ("C", -.35, 1.9), ("D", 6.35, 1.9), ("E", -.35, 0), ("F", 6.35, 0)): T(ax, x, y, s)
    return save(fig, path)


def ex93(path):
    fig, ax = canvas(5, None, (-1, 6.6), (-.9, 4)); cell(ax, (5.4, 3.2), (0, 3.2), "5 V", -.5); resistor(ax, (0, 1.6), (0, 3.2), "4 Ω", .8, off=.5); resistor(ax, (0, 1.6), (5.4, 1.6), "3 Ω", off=-.38); resistor(ax, (5.4, 1.6), (5.4, 0), "4 Ω", .8, off=.5); L(ax, (5.4, 3.2), (5.4, 1.6)); L(ax, (0, 1.6), (0, 0)); cell(ax, (0, 0), (5.4, 0), "10 V", -.5); dot(ax, (0, 1.6), (5.4, 1.6))
    arr(ax, (0, 0), (0, 1.6), r"$I_1$", (.35, 0)); arr(ax, (5.4, 1.6), (3.4, 1.6), r"$I_2$"); arr(ax, (.2, 3.2), (2, 3.2), r"$I_3$", (0, .33)); arr(ax, (5.4, 1.6), (5.4, 1.1), None)
    for s, x, y in (("A", -.3, 3.45), ("B", 5.7, 3.45), ("F", -.35, 1.6), ("C", 5.75, 1.6), ("E", -.3, -.3), ("D", 5.7, -.3)): T(ax, x, y, s)
    return save(fig, path)


def wheat(path):
    fig, ax = canvas(5.8, None, (-4.1, 4.3), (-4.3, 3)); A, B, C, D = (-2.4, 0), (0, 2.2), (2.4, 0), (0, -2.2); resistor(ax, A, B, "P", off=.45, fs=13); resistor(ax, B, C, "Q", off=.45, fs=13); resistor(ax, A, D, "S", off=-.45, fs=13); resistor(ax, D, C, "R", off=-.45, fs=13); meter(ax, B, D, "G", .32); dot(ax, A, B, C, D)
    L(ax, A, (-3.6, 0), (-3.6, -3.5), (-2.6, -3.5)); cell(ax, (-2.6, -3.5), (0, -3.5), r"$\varepsilon$", -.5); plug(ax, (0, -3.5), (2.2, -3.5), "K"); L(ax, (2.2, -3.5), (3.6, -3.5), (3.6, 0), C)
    T(ax, -2.75, .3, "A"); T(ax, 0, 2.6, "B"); T(ax, 2.35, .4, "C"); T(ax, 0, -2.65, "D"); arr(ax, A, B, r"$I_1$", (-.25, .35), at=.18); arr(ax, A, D, r"$I_2$", (-.4, -.1), at=.14); arr(ax, B, C, r"$I_1-I_g$", (.85, .15), at=.14); arr(ax, D, C, r"$I_2+I_g$", (.85, -.1), at=.14); arr(ax, B, (0, .3), r"$I_g$", (.38, 0), at=.55); arr(ax, (-3.6, -3), (-3.6, 0), "I", (-.3, 0)); arr(ax, (3.6, 0), (3.6, -3), "I", (.3, 0))
    return save(fig, path)


def ex94(path):
    fig, ax = canvas(4.8, None, (-4.9, 3), (-2.9, 2.9)); A, B, C, D = (0, 2.2), (-2, 0), (0, -2.2), (2, 0); resistor(ax, B, A, "1.36 kΩ", off=.75); resistor(ax, A, D, None); V(ax, (.6, .75), (1.45, 1.5), INK, 1.4, ms=10); T(ax, 1.5, 1.75, "Q"); resistor(ax, B, C, "300 Ω", off=-.7); resistor(ax, C, D, "4.4 kΩ", off=-.75); dot(ax, A, B, C, D); L(ax, B, (-.5, 0), lw=1.4); L(ax, (.5, 0), D, lw=1.4); circ(ax, (-.5, 0), .06, fc="white"); circ(ax, (.5, 0), .06, fc="white"); T(ax, 0, .3, r"$V_{out}$"); T(ax, -.5, -.3, "X", fs=9.5); T(ax, .5, -.3, "Y", fs=9.5)
    L(ax, A, (0, 2.7), (-3.6, 2.7)); cell(ax, (-3.6, 2.7), (-3.6, -2.7), "30 V", -.75); L(ax, (-3.6, -2.7), (0, -2.7), C); T(ax, .3, 2.4, "A"); T(ax, -2.05, .4, "B"); T(ax, .3, -2.4, "C"); T(ax, 2.3, 0, "D")
    return save(fig, path)


def _bridge(ax, left, right, jx, gal=True, lab=("ℓ_x", "ℓ_R")):
    """metre bridge body from x=0 to 10, wire at y=0"""
    for a, b, c in (((0, .0), (0, 1.9), (1.4, 1.9)), ((10, .0), (10, 1.9), (8.6, 1.9))): L(ax, a, b, c, lw=6, c="#B98A3E", z=1)
    L(ax, (3.6, 1.9), (6.4, 1.9), lw=6, c="#B98A3E", z=1); L(ax, (0, 0), (10, 0), lw=2.6, c=RED); rect(ax, 0, -.5, 10, .34, fc=LY, lw=1); [L(ax, (x, -.16), (x, -.3 if x % 5 else -.38), lw=.8) for x in range(0, 11)]; T(ax, 0, -.75, "0", fs=9); T(ax, 10, -.75, "100 cm", fs=9)
    T(ax, -.35, .15, "A"); T(ax, 10.35, .15, "B"); dot(ax, (5, 1.9)); T(ax, 5, 2.3, "C")


def metre(path):
    fig, ax = canvas(W, None, (-.9, 10.9), (-2.9, 3.4)); _bridge(ax, 0, 0, 4.4); block(ax, 2.5, 1.9, 1.1, .7, "X", fs=12); block(ax, 7.5, 1.9, 1.1, .7, "R", fc=LG, fs=12); [L(ax, a, b, lw=1.6) for a, b in (((1.4, 1.9), (1.95, 1.9)), ((3.05, 1.9), (3.6, 1.9)), ((6.4, 1.9), (6.95, 1.9)), ((8.05, 1.9), (8.6, 1.9)))]; T(ax, 2.5, 2.7, "unknown resistance\n(left gap)", fs=9.5); T(ax, 7.5, 2.7, "resistance box\n(right gap)", fs=9.5)
    L(ax, (5, 1.9), (5, 1.45)); circ(ax, (5, 1.15), .3, fc="white", z=4); T(ax, 5, 1.15, "G"); L(ax, (5, .85), (5, .7), (4.4, .7)); V(ax, (4.4, .72), (4.4, .04), INK, 1.8, ms=11); T(ax, 4.05, .55, "J"); T(ax, 4.4, -.85, "D"); dim(ax, (0, .35), (4.3, .35), r"$\ell_x$"); dim(ax, (4.5, .35), (10, .35), r"$\ell_R$")
    L(ax, (0, 0), (0, -.1)); L(ax, (-.0, 0), (-.0, 0)); L(ax, (0, 0), (-.6, 0), (-.6, -1.9), (1, -1.9)); cell(ax, (1, -1.9), (3.6, -1.9), r"$\varepsilon$", -.5); plug(ax, (3.6, -1.9), (6, -1.9), "K", -.45); rheo(ax, (6, -1.9), (9, -1.9), r"$R_h$", -.55); L(ax, (9, -1.9), (10.6, -1.9), (10.6, 0), (10, 0))
    return save(fig, path)


def ex95(path):
    fig, ax = canvas(5.6, None, (-1, 11), (-2.2, 2.9)); _bridge(ax, 0, 0, 4); resistor(ax, (1.4, 1.9), (3.6, 1.9), "2 Ω", 1.1, .16, .5); resistor(ax, (6.4, 1.9), (8.6, 1.9), "3 Ω", 1.1, .16, .5); L(ax, (5, 1.9), (5, 1.4)); circ(ax, (5, 1.1), .3, fc="white", z=4); T(ax, 5, 1.1, "G"); V(ax, (5, .8), (4.05, .05), INK, 1.8, ms=11); L(ax, (0, 0), (-.6, 0), (-.6, -1.5), (2, -1.5)); cell(ax, (2, -1.5), (8, -1.5), "2 V", -.5); L(ax, (8, -1.5), (10.6, -1.5), (10.6, 0), (10, 0))
    return save(fig, path)


def kelvin(path):
    fig, ax = canvas(W, None, (-.9, 10.9), (-2.7, 3.2)); _bridge(ax, 0, 0, 4.4); L(ax, (1.4, 1.9), (2.2, 1.9)); L(ax, (2.8, 1.9), (3.6, 1.9)); circ(ax, (2.5, 1.9), .32, fc=LB, z=4); T(ax, 2.5, 1.9, "G"); block(ax, 7.5, 1.9, 1.1, .7, "R", fc=LG, fs=12); L(ax, (6.4, 1.9), (6.95, 1.9)); L(ax, (8.05, 1.9), (8.6, 1.9)); T(ax, 2.5, 2.6, "galvanometer in the gap", fs=9.5); T(ax, 7.5, 2.6, "resistance box", fs=9.5)
    L(ax, (5, 1.9), (5, .9), (4.4, .9)); V(ax, (4.4, .92), (4.4, .04), INK, 1.8, ms=11); T(ax, 5.35, .95, "J"); T(ax, 4.4, -.85, "D"); dim(ax, (0, .35), (4.3, .35), r"$\ell_g$"); dim(ax, (4.5, .35), (10, .35), r"$\ell_r$"); L(ax, (0, 0), (-.6, 0), (-.6, -1.9), (1, -1.9)); cell(ax, (1, -1.9), (3.6, -1.9), "E", -.45); plug(ax, (3.6, -1.9), (6, -1.9), "K", -.45); rheo(ax, (6, -1.9), (9, -1.9), r"$R_h$", -.55); L(ax, (9, -1.9), (10.6, -1.9), (10.6, 0), (10, 0))
    return save(fig, path)


def pobox(path):
    fig, ax = canvas(5.8, None, (-2, 9), (-2.3, 4.2)); rect(ax, 0, -.2, 7, 3.8, fc="#FBF7EC", lw=1.4)
    def row(x0, x1, y): L(ax, (x0, y), (x1, y), lw=9, c="#C9A25A", z=2); [ax.plot([x], [y], "s", ms=6, color=INK, zorder=5) for x in np.linspace(x0 + .5, x1 - .5, 4)]
    row(.4, 3.4, 3.1); row(3.6, 6.6, 3.1); row(.4, 6.6, 1.7); row(.4, 6.6, .4); L(ax, (6.6, 1.7), (6.6, .4), lw=9, c="#C9A25A", z=1); L(ax, (.4, 3.1), (.4, 1.7), lw=1, c="none"); L(ax, (6.6, 3.1), (6.6, 1.7), lw=9, c="#C9A25A", z=1)
    T(ax, 1.9, 2.55, "P: 10, 100, 1000 Ω", fs=9.5); T(ax, 5.1, 2.55, "Q: 10, 100, 1000 Ω", fs=9.5); T(ax, 1.75, 1.08, "R: 1 Ω to 5000 Ω", fs=9.5); T(ax, .1, 3.9, "A"); T(ax, 3.5, 3.9, "B"); T(ax, 6.8, 3.9, "C"); T(ax, .75, -.02, "D")
    resistor(ax, (-1.1, 3.1), (-1.1, .4), None, 1.1); L(ax, (-1.1, 3.1), (.4, 3.1)); L(ax, (-1.1, .4), (.4, .4)); T(ax, -.65, 1.8, "X", RED, 13)
    L(ax, (.4, .4), (.4, -1.4), (.9, -1.4)); meter(ax, (.9, -1.4), (2.3, -1.4), "G", .3); key(ax, (2.3, -1.4), (3.5, -1.4), r"$K_1$", -.4); L(ax, (3.5, -1.4), (3.5, 3.1), ls="--", c=BLUE, lw=1.4, z=6); L(ax, (.4, 3.1), (.4, 3.65), (-1.7, 3.65), (-1.7, -2.0), (4.2, -2.0)); key(ax, (4.2, -2.0), (5.6, -2.0), r"$K_2$", .4); L(ax, (5.6, -2.0), (8.2, -2.0)); cell(ax, (8.2, 3.1), (8.2, -2.0), "E", .45); L(ax, (6.6, 3.1), (8.2, 3.1))
    return save(fig, path)


def strain(path):
    fig, ax = canvas(5.4, None, (-3.4, 5), (-3.6, 2.8)); A, B, C, D = (-2, 0), (2, 0), (0, 2.1), (0, -2.1); resistor(ax, A, C, r"$R_1$", off=.45); resistor(ax, C, B, None); V(ax, (.55, .7), (1.45, 1.45), INK, 1.4, ms=10); T(ax, 1.6, 1.65, r"$R_3$"); resistor(ax, A, D, r"$R_2$", off=-.45); L(ax, D, (.8, -1.25)); L(ax, (1.2, -.85), B); poly(ax, [(.6, -1.2), (1.05, -.7), (1.4, -1.0), (.95, -1.5)], fc=LG); T(ax, 2.6, -1.3, r"strain gauge $R_G$", GREEN, 10); dot(ax, A, B, C, D); meter(ax, A, B, "V", .3); T(ax, -2.3, .3, "A"); T(ax, 2.3, .3, "B"); T(ax, .3, 2.4, "C"); T(ax, .3, -2.4, "D")
    L(ax, C, (0, 2.6), (-3, 2.6)); L(ax, (-3, 2.6), (-3, -3.1)); cell(ax, (-3, -3.1), (0, -3.1), r"$V_{in}$", .5); L(ax, (0, -3.1), D)
    return save(fig, path)


def wire(ax, x0=0, x1=7, y=2.4, n=4, dy=.6):
    """snake wire of a potentiometer; returns end point"""
    P = [(x0, y)]
    for i in range(n): x = x1 if i % 2 == 0 else x0 + .5; P += [(x, y - i * dy), (x, y - (i + 1) * dy)] if i < n - 1 else [(x0, y - i * dy)]
    L(ax, *P, c="#B5531C", lw=2.8, z=3); return P[-1]


def aux(ax, xa, ya, yb, xl=-1.5):
    """auxiliary circuit: cell, key, rheostat on the left between A (top) and B"""
    L(ax, (xa, ya), (xl, ya)); cell(ax, (xl, ya), (xl, ya - 1.0), r"$\varepsilon$", -.5); y = ya - 1.0; h = ya - 1.0 - yb + .0
    plug(ax, (xl, y), (xl, y - .7), "K", -.45); rheo(ax, (xl, y - .7), (xl, y - 2.2), r"$R_h$", -.6); L(ax, (xl, y - 2.2), (xa, y - 2.2), (xa, yb))


def potprin(path):
    fig, ax = canvas(5.6, None, (-2.4, 7.8), (-1.2, 3.5)); e = wire(ax, 0, 7, 2.4, 4, .6); T(ax, -.0, 2.75, "A"); T(ax, -.3, .75, "B"); L(ax, (0, 2.4), (-1.5, 2.4)); cell(ax, (-1.5, 2.4), (-1.5, 1.0), r"$\varepsilon$", -.5); resistor(ax, (-1.5, 1.0), (-1.5, -.6), "r", .8, off=-.4); L(ax, (-1.5, -.6), (0, -.6), e); dot(ax, (4.2, 2.4), (0, 2.4), e); T(ax, 4.2, 2.05, "C"); dim(ax, (0, 3.05), (4.2, 3.05), r"$\ell$"); T(ax, 3.7, -.6, "wire AB: length L, resistance R", "#B5531C", 10); arr(ax, (-1.5, 2.4), (0, 2.4), "I", at=.4)
    return save(fig, path)


def potcomp(path):
    fig, ax = canvas(W, None, (-2.8, 9.6), (-1.8, 5.2)); e = wire(ax, 0, 7, 1.8, 4, .6); T(ax, -.3, 2.1, "A"); T(ax, .35, -.35, "B"); aux(ax, 0, 1.8, 0); dot(ax, (0, 1.8), e)
    L(ax, (0, 1.8), (0, 4.2), (.6, 4.2)); L(ax, (0, 3.0), (.6, 3.0)); cell(ax, (.6, 4.2), (3.4, 4.2), r"$\varepsilon_1$", .5); cell(ax, (.6, 3.0), (3.4, 3.0), r"$\varepsilon_2$", -.5); L(ax, (3.4, 4.2), (4.4, 4.2)); L(ax, (3.4, 3.0), (4.4, 3.0)); circ(ax, (4.9, 4.2), .3, fc=LGR); T(ax, 4.9, 4.2, r"$K_1$", fs=9.5); circ(ax, (4.9, 3.0), .3, fc=LGR); T(ax, 4.9, 3.0, r"$K_2$", fs=9.5); L(ax, (4.4, 4.2), (4.6, 4.2)); L(ax, (4.4, 3.0), (4.6, 3.0)); L(ax, (5.2, 4.2), (6, 4.2), (6, 3.0), (5.2, 3.0)); L(ax, (6, 3.6), (6.6, 3.6)); meter(ax, (6.6, 3.6), (8.2, 3.6), "G", .3); L(ax, (8.2, 3.6), (8.8, 3.6), (8.8, 2.4), (5.2, 2.4)); V(ax, (5.2, 2.42), (5.2, 1.84), INK, 1.8, ms=11); T(ax, 4.8, 2.3, "J"); T(ax, 4.9, 4.8, "two-way key", GREY, 9.5)
    dim(ax, (0, 1.5), (5.2, 1.5), r"$\ell_1$ or $\ell_2$")
    return save(fig, path)


def sumdiff(path):
    fig, ax = canvas(W, None, (-.4, 13), (-1.4, 1.3))
    for o, s, f in ((0, "(a) sum method: emf = $\\varepsilon_1+\\varepsilon_2$", 0), (7, "(b) difference method: emf = $\\varepsilon_1-\\varepsilon_2$", 1)): cell(ax, (o, 0), (o + 2.8, 0), r"$\varepsilon_1$", .6); cell(ax, *(((o + 2.8, 0), (o + 5.6, 0)) if not f else ((o + 5.6, 0), (o + 2.8, 0))), r"$\varepsilon_2$", .6 if not f else -.6); T(ax, o + 2.8, -1.0, s, fs=10)
    return save(fig, path)


def sumckt(path):
    fig, ax = canvas(W, None, (-2.8, 10), (-1.8, 5.5)); e = wire(ax, 0, 7.6, 1.5, 4, .55); T(ax, -.3, 1.8, "A"); T(ax, .35, -.5, "B"); aux(ax, 0, 1.5, 1.5 - 1.65); dot(ax, (0, 1.5), e); L(ax, (0, 1.5), (0, 4.0), (.4, 4.0)); cell(ax, (.4, 4.0), (2.6, 4.0), r"$\varepsilon_1$", .5); L(ax, (2.6, 4.0), (3.3, 4.0))
    # four-way (reversing) key
    c = [(3.6, 4.0), (5.2, 4.0), (5.2, 2.7), (3.6, 2.7)]; lab = ("1", "2", "3", "4")
    # studs: left-top a (from e1), right-top b, right-bottom c, left-bottom d
    circ(ax, (4.4, 3.35), 1.25, fc="#FBF7EC", z=1, lw=1.2); S_ = {"L": (3.55, 3.35), "R": (5.25, 3.35), "U": (4.4, 4.2), "D": (4.4, 2.5)}; [circ(ax, p, .1, fc=INK, z=6) for p in S_.values()]
    for a, b, n, o in (("L", "U", "1", (-.18, .2)), ("U", "R", "2", (.18, .2)), ("R", "D", "3", (.18, -.2)), ("D", "L", "4", (-.18, -.2))): p, q = np.array(S_[a]), np.array(S_[b]); m = (p + q) / 2; L(ax, p, q, c=GREY, ls=":", lw=1.6); circ(ax, m, .15, fc="white", z=5, lw=1.2); T(ax, *(m + 1.45 * np.array(o)), n, RED, 10)
    L(ax, (3.3, 4.0), (3.3, 3.35), S_["L"]); L(ax, S_["U"], (4.4, 5.0), (6.0, 5.0)); cell(ax, (6.0, 5.0), (8.0, 5.0), r"$\varepsilon_2$", -.5); L(ax, (8.0, 5.0), (8.6, 5.0), (8.6, 2.15), (4.4, 2.15), S_["D"]); L(ax, S_["R"], (5.9, 3.35)); meter(ax, (5.9, 3.35), (7.3, 3.35), "G", .3); L(ax, (7.3, 3.35), (7.9, 3.35)); L(ax, (7.9, 3.35), (7.9, 2.3)); L(ax, (7.9, 2.0), (7.9, 1.85), (6.2, 1.85)); V(ax, (6.2, 1.87), (6.2, 1.53), INK, 1.8, ms=10); T(ax, 5.9, 1.8, "J"); a = np.radians(np.linspace(90, -90, 20)); L(ax, *[(7.9 + .15 * np.cos(t), 2.15 + .15 * np.sin(t)) for t in a])
    return save(fig, path)


def internal(path):
    fig, ax = canvas(W, None, (-2.8, 9.6), (-1.8, 5.4)); e = wire(ax, 0, 7, 1.8, 4, .6); T(ax, -.3, 2.1, "A"); T(ax, .35, -.35, "B"); aux(ax, 0, 1.8, 0); dot(ax, (0, 1.8), e); L(ax, (0, 1.8), (0, 4.4), (1.2, 4.4)); cell(ax, (1.2, 4.4), (3.0, 4.4), r"$\varepsilon_1$", .5); resistor(ax, (3.0, 4.4), (4.8, 4.4), "r", .8); L(ax, (1.2, 4.4), (1.2, 3.1)); plug(ax, (1.2, 3.1), (2.8, 3.1), r"$K_2$", -.45); resistor(ax, (2.8, 3.1), (4.8, 3.1), "R", .9, off=-.4); L(ax, (4.8, 3.1), (4.8, 4.4)); dot(ax, (1.2, 4.4), (4.8, 4.4)); L(ax, (4.8, 4.4), (6, 4.4)); meter(ax, (6, 4.4), (7.8, 4.4), "G", .3); L(ax, (7.8, 4.4), (8.6, 4.4), (8.6, 2.4), (5.2, 2.4)); V(ax, (5.2, 2.42), (5.2, 1.84), INK, 1.8, ms=11); T(ax, 4.8, 2.3, "J"); dim(ax, (0, 1.5), (5.2, 1.5), r"$\ell_1$ or $\ell_2$")
    for s, x, y in (("P", 1.2, 4.75), ("Q", 4.8, 4.75), ("S", 5.1, 3.1), ("T", .9, 3.1)): T(ax, x, y, s, BLUE)
    return save(fig, path)


def divider(path):
    fig, ax = canvas(5.6, None, (-.9, 8.4), (-2.5, 3.4)); L(ax, (0, .4), (0, 2.6)); cell(ax, (0, 2.6), (3.6, 2.6), r"$\varepsilon$", .5); resistor(ax, (3.6, 2.6), (7.4, 2.6), "R"); L(ax, (7.4, 2.6), (7.4, .4)); L(ax, (0, .4), (7.4, .4), c="#B5531C", lw=3); T(ax, -.35, .4, "A"); T(ax, 7.75, .4, "B"); dim(ax, (0, 1.6), (7.4, 1.6), "V"); dim(ax, (0, .95), (3.2, .95), r"$\ell_1$"); dim(ax, (3.2, .95), (7.4, .95), r"$\ell_2$"); L(ax, (0, .4), (0, -1.3), (.9, -1.3)); ell(ax, (1.7, -1.3), 1.6, .8, fc=LG); T(ax, 1.7, -1.3, "device", fs=10); L(ax, (2.5, -1.3), (3.2, -1.3), (3.2, -.2)); V(ax, (3.2, -.3), (3.2, .36), INK, 1.8, ms=11); T(ax, 3.55, .05, "P"); T(ax, 5.2, -1.3, r"$V_1=\dfrac{V}{L}\,\ell_1$", RED, 12); dim(ax, (0, -2.1), (3.2, -2.1), r"$V_1$")
    return save(fig, path)


def galv(path):
    fig, ax = canvas(5.6, None, (-4.6, 4.8), (-2.7, 4)); 
    for s, c, n in ((-1, LR, "N"), (1, LB, "S")):
        t = np.radians(np.linspace(-55, 55, 40)); P = [(s * 1.55 * np.cos(a), 1.55 * np.sin(a)) for a in t]; poly(ax, P + [(s * 3.3, 1.6), (s * 3.3, -1.6)], fc=c); T(ax, s * 2.5, 0, n, fs=16)
        L(ax, (s * 3.3, 1.6), (s * 3.3, -1.6))
    circ(ax, (0, 0), .85, fc=LGR); T(ax, 0, -.42, "iron\ncore", fs=9); R_ = lambda a: np.array((np.cos(np.radians(a)), np.sin(np.radians(a)))); u = R_(25); L(ax, -1.15 * u, 1.15 * u, c="#B5531C", lw=6, z=4); V(ax, (0, 0), 3.0 * R_(115), INK, 2.2); dot(ax, (0, 0), r=7)
    for t in range(-40, 41, 20):
        for s in (-1, 1): a = R_(t); V(ax, *((-1.5 * a, -.9 * a) if s < 0 else (.9 * a, 1.5 * a)), GREEN, 1.1, ms=8)
    t = np.linspace(50, 130, 60); curve(ax, 3.2 * np.cos(np.radians(t)), 3.2 * np.sin(np.radians(t)), INK, 1.6)
    for i, a in enumerate(range(50, 131, 20)): L(ax, 3.2 * R_(a), 3.4 * R_(a), lw=1.4)
    for a, s in ((130, "30"), (90, "0"), (50, "30")): T(ax, *(3.65 * R_(a)), s, fs=9.5)
    T(ax, 3.4, 3.0, "scale"); T(ax, -2.6, 2.2, "pointer"); T(ax, 3.4, -2.2, "coil", "#B5531C"); L(ax, (3.0, -2.1), (.95, .35), lw=1, c=GREY); T(ax, -2.6, -2.2, "radial field", GREEN); L(ax, (-1.7, -2.0), (-1.05, -.65), lw=1, c=GREY)
    return save(fig, path)


def ammeter(path):
    fig, ax = canvas(5.8, None, (-.6, 8.6), (-1.5, 1.6)); resistor(ax, (0, 0), (2.8, 0), "R"); rect(ax, 2.9, -1.3, 4.0, 2.4, fc="#FBF7EC", ls="--", lw=1.3, z=1); L(ax, (2.8, 0), (3.5, 0)); meter(ax, (3.5, 0), (6.3, 0), "G", .3); L(ax, (6.3, 0), (8, 0)); L(ax, (3.5, 0), (3.5, -.9)); resistor(ax, (3.5, -.9), (6.3, -.9), "S", off=.32); L(ax, (6.3, -.9), (6.3, 0)); dot(ax, (3.5, 0), (6.3, 0)); arr(ax, (0, 0), (.8, 0), "I"); arr(ax, (3.5, 0), (4.5, 0), r"$I_g$"); arr(ax, (3.5, 0), (3.5, -.9), r"$I_s$", (-.35, 0)); arr(ax, (6.9, 0), (8, 0), "I"); T(ax, 5.0, 1.35, "ammeter", BLUE, 10)
    return save(fig, path)


def voltmeter(path):
    fig, ax = canvas(4.8, None, (-1, 6.4), (-.5, 3.6)); L(ax, (0, 3), (4.4, 3)); L(ax, (0, 0), (4.4, 0)); resistor(ax, (1.7, 3), (1.7, 0), "R", off=.4); rect(ax, 3.5, .2, 1.8, 2.6, fc="#FBF7EC", ls="--", lw=1.3, z=1); resistor(ax, (4.4, 3), (4.4, 1.4), "X", .8, off=.4); meter(ax, (4.4, 1.6), (4.4, 0), "G", .3); dim(ax, (.3, 0), (.3, 3), "V"); circ(ax, (0, 3), .06, fc="white"); circ(ax, (0, 0), .06, fc="white"); arr(ax, (2.4, 3), (3.4, 3), r"$I_g$"); T(ax, 4.4, 3.35, "voltmeter", BLUE, 10); dot(ax, (1.7, 3), (1.7, 0))
    return save(fig, path)


def thermo(path):
    fig, ax = canvas(W, None, (-.4, 13.4), (-3.0, 3.3))
    for o, m1, m2, d in ((0, "Sb", "Bi", 1), (7, "Fe", "Cu", 1)):
        for x, s, c in ((1.2, "hot", LR), (4.8, "cold", LB)): rect(ax, o + x - .55, -1.4, 1.1, 1.5, fc=c); T(ax, o + x, -1.0, "ice" if s == "cold" else "", fs=9.5); T(ax, o + x + (.0), -1.75, s + " junction", fs=9.5)
        [V(ax, (o + x, -2.75), (o + x, -2.05), ORANGE, 1.8, ms=10) for x in (.9, 1.2, 1.5)]; T(ax, o + 2.5, -2.5, "heating", ORANGE, 10)
        h, k = np.array((o + 1.2, -.3)), np.array((o + 4.8, -.3)); L(ax, h, (o + .5, 1.2), (o + .5, 2.4), (o + 2.7, 2.4), c=PURPLE, lw=2.6); L(ax, (o + 3.3, 2.4), (o + 5.5, 2.4), (o + 5.5, 1.2), k, c=PURPLE, lw=2.6); circ(ax, (o + 3, 2.4), .3, fc="white"); T(ax, o + 3, 2.4, "G"); t = np.linspace(0, 1, 40); curve(ax, h[0] + 3.6 * t, -.3 + 4 * 1.35 * t * (1 - t), TEAL, 2.6, arrow=None); dot(ax, h, k, c=RED); T(ax, o + .15, 1.7, m1, PURPLE, 12); T(ax, o + 5.85, 1.7, m1, PURPLE, 12); T(ax, o + 3, 1.4, m2, TEAL, 12)
        if m1 == "Sb": arr(ax, (o + 3.5, .98), (o + 2.6, 1.04), None); arr(ax, (o + 5.5, 1.5), (o + 5.5, 1.2), None, at=.5) if 0 else arr(ax, (o + 1.0, 2.4), (o + 2.2, 2.4), None); arr(ax, (o + 3.7, 2.4), (o + 5, 2.4), None)
        else: arr(ax, (o + 3.5, .98), (o + 2.6, 1.04), None); arr(ax, (o + 1.0, 2.4), (o + 2.2, 2.4), None); arr(ax, (o + 3.7, 2.4), (o + 5, 2.4), None)
    T(ax, 3, 3.05, "(a) antimony–bismuth", fs=10); T(ax, 10, 3.05, "(b) copper–iron", fs=10)
    return save(fig, path)


def ladder(path):
    fig, ax = canvas(5.8, None, (-.6, 8.4), (-.6, 2.4)); 
    for i in range(3): resistor(ax, (2 * i, 1.8), (2 * i + 2, 1.8), "1 Ω", .8); resistor(ax, (2 * i + 2, 1.8), (2 * i + 2, 0), "2 Ω", .8, off=.45); dot(ax, (2 * i + 2, 1.8), (2 * i + 2, 0))
    L(ax, (0, 0), (6, 0)); L(ax, (6, 1.8), (7.4, 1.8), ls="--"); L(ax, (6, 0), (7.4, 0), ls="--"); T(ax, 7.9, 1.8, "to ∞"); T(ax, 7.9, 0, "to ∞"); T(ax, -.3, 1.8, "A"); T(ax, -.3, 0, "B")
    return save(fig, path)


def q19(path):
    fig, ax = canvas(4.4, None, (-1.0, 5.4), (-1.6, 4.5)); 
    for y in (0, 1.8, 3.6): resistor(ax, (0, y), (3.2, y), None)
    for x in (0, 3.2):
        for y in (0, 1.8): resistor(ax, (x, y), (x, y + 1.8), None, .8)
    L(ax, (3.2, 3.6), (4.8, 3.6), (4.8, -1.1)); L(ax, (0, 0), (0, -1.1)); cell(ax, (0, -1.1), (4.8, -1.1), "battery", -.4); dot(ax, *[(x, y) for x in (0, 3.2) for y in (0, 1.8, 3.6)]); arr(ax, (0, -1.1), (0, 0), "I", (.3, 0))
    for s, x, y in (("A", -.35, 3.7), ("B", 3.2, 3.95), ("C", 5.1, 3.7), ("G", -.4, 1.8), ("H", 3.6, 1.8), ("F", -.4, .0), ("E", -.3, -1.2), ("D", 5.1, -1.2)): T(ax, x, y, s)
    T(ax, 1.6, 2.7, "each 10 Ω", GREY, 10)
    return save(fig, path)


ALL = dict(network=network, junction=junction, network2=network2, ex91=ex91, ex92=ex92, ex93=ex93, wheat=wheat, ex94=ex94, metre=metre, ex95=ex95, kelvin=kelvin, pobox=pobox, strain=strain, potprin=potprin, potcomp=potcomp, sumdiff=sumdiff, sumckt=sumckt, internal=internal, divider=divider, galv=galv, ammeter=ammeter, voltmeter=voltmeter, thermo=thermo, ladder=ladder, q19=q19)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
