"""Diagrams for Notes - Physics XI, Ch 9 Optics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from opt import *
from np11_06_figs import rod
W = 7.2; GL = "#CFE6F7"; VI = "#6A3D9A"
rad, deg = np.radians, np.degrees


def signs(path):
    fig, ax = canvas(W, None, (-.2, 16), (-3.4, 3.2)); V(ax, (.1, 0), (5.9, 0), INK, 1.8); V(ax, (3, -2.5), (3, 2.6), INK, 1.8); T(ax, 3.25, -.3, "P"); T(ax, 5.8, -.35, "x"); T(ax, 3.3, 2.6, "y"); V(ax, (2.8, .45), (.7, .45), RED, 2); V(ax, (3.2, .45), (5.3, .45), GREEN, 2); T(ax, 1.5, .8, "– ve", RED); T(ax, 4.5, .8, "+ ve", GREEN); V(ax, (2.7, 1.1), (2.7, 2.4), GREEN, 2); V(ax, (2.7, -.4), (2.7, -2.2), RED, 2); T(ax, 1.9, 1.8, "+ ve", GREEN); T(ax, 1.9, -1.5, "– ve", RED); T(ax, 3, -3.0, "(a) Sign convention", fs=10.5)
    lens(ax, 9.4, .3, 1.7); O = (6.9, .3); L(ax, (6.5, .3), (10.4, .3), ls=":", c=GREY); [ray(ax, O, (9.4, .3 + v), ORANGE, 1.6) for v in (1.2, .6, -.6, -1.2)]; dot(ax, O); T(ax, 6.75, .75, "O"); dim(ax, (6.9, -1.9), (9.4, -1.9), "u (–)"); T(ax, 8.6, -3.0, "(b) Real object", fs=10.5)
    mirror(ax, 13.0, .3, 1.7, 5.0); O = (15.2, .3); L(ax, (11.2, .3), (15.7, .3), ls=":", c=GREY)
    for v in (1.2, .6, -.6, -1.2): q = np.array([13.0 + v * v / 10, .3 + v]); u = unit(np.array(O) - q); ray(ax, q - 1.7 * u, q, ORANGE, 1.6); L(ax, q, O, c=ORANGE, lw=1.2, ls="--")
    dot(ax, O); T(ax, 15.35, .75, "O"); dim(ax, (13.0, -1.9), (15.2, -1.9), "u (+)"); T(ax, 13.5, -3.0, "(c) Virtual object", fs=10.5); return save(fig, path)


def mirrors(path):
    fig, ax = canvas(W, None, (0, 15.2), (-3.2, 2.3)); P = 3.4; R = 4.4; mirror(ax, P, 0, 1.75, R, 1); L(ax, (.3, 0), (8.1, 0), ls="-.", c=GREY, lw=1.2)
    for v in (1.3, .7, -.7, -1.3): q = np.array([P + R - np.sqrt(R * R - v * v), v]); F = np.array([P + R / 2, 0]); u = unit(q - F); ray(ax, (.5, v), q, RED, 1.6); ray(ax, q, q + 2.0 * u, BLUE, 1.6); L(ax, q, F, c=BLUE, lw=1.1, ls="--")
    dot(ax, (P + R / 2, 0), (P + R, 0), (P, 0)); T(ax, P + R / 2, -.35, "F"); T(ax, P + R - .1, -.35, "C"); T(ax, P - .3, -.3, "P"); dim(ax, (P, -2.0), (P + R / 2, -2.0), "+ f"); dim(ax, (P, -2.45), (P + R, -2.45), "+ R"); T(ax, 3.6, -3.0, "(a) Convex mirror: f positive", fs=10.5)
    P = 14.0; mirror(ax, P, 0, 1.75, -R, 1); L(ax, (9.2, 0), (14.5, 0), ls="-.", c=GREY, lw=1.2); F = np.array([P - R / 2, 0])
    for v in (1.3, .7, -.7, -1.3): q = np.array([P - R + np.sqrt(R * R - v * v), v]); ray(ax, (8.9, v), q, RED, 1.6, .3); u = unit(F - q); ray(ax, q, F + 1.0 * u, BLUE, 1.6, .4)
    dot(ax, F, (P - R, 0), (P, 0)); T(ax, F[0], -.4, "F"); T(ax, P - R, -.35, "C"); T(ax, P + .3, -.3, "P"); dim(ax, (P - R / 2, -2.0), (P, -2.0), "– f"); dim(ax, (P - R, -2.45), (P, -2.45), "– R"); T(ax, 11.8, -3.0, "(b) Concave mirror: f negative", fs=10.5); return save(fig, path)


def concave(path):
    fig, ax = canvas(W, None, (-4.2, 8.6), (-8.1, 1.5)); G = [("(i) object at infinity: point image at F", None, 0), ("(ii) beyond C: smaller, between F and C", 3.0, .75), ("(iii) at C: same size, at C", 2.0, .75), ("(iv) between F and C: larger, beyond C", 1.45, .42), ("(v) at F: image at infinity", 1.0, .75), ("(vi) within F: virtual, erect, larger", .5, .5)]
    for k, (s, u, h) in enumerate(G):
        X = 0 + 6.5 * (k % 2); Y = 0 - 3.1 * (k // 2); mirror(ax, X, Y, 1.15, -6.0, 1, 12); L(ax, (X - 3.9, Y), (X + 1.3, Y), c=GREY, lw=1.1); dot(ax, (X - 1, Y), (X - 2, Y), r=4); T(ax, X - 1 + (.16 if u != 1.0 else .2), Y - .2, "F", fs=9.5); T(ax, X - 2 + .16, Y - .2, "C", fs=9.5); T(ax, X - 1.4, Y - 1.5, s, fs=9.5)
        if u is None:
            for v in (.7, -.7): ray(ax, (X - 3.6, Y + v), (X, Y + v), RED, 1.5); ray(ax, (X, Y + v), (X - 1.5, Y - .5 * v), BLUE, 1.5, .4)
            continue
        V(ax, (X - u, Y), (X - u, Y + h), INK, 2.4, ms=11); ray(ax, (X - u, Y + h), (X, Y + h), RED, 1.4); ray(ax, (X - u, Y + h), (X, Y), RED, 1.4)
        if u == 1.0:
            for y0 in (h, 0): ray(ax, (X, Y + y0), (X - 2.3, Y + y0 - 2.3 * h), BLUE, 1.4) if y0 else ray(ax, (X, Y), (X - 1.3, Y - 1.3 * h), BLUE, 1.4)
            continue
        v = u / (u - 1); m = -v / u; end = v if v > 0 else 1.4
        if v > 0:
            q = np.array([X - v, Y + m * h]); ray(ax, (X, Y + h), q, BLUE, 1.4); ray(ax, (X, Y), q, BLUE, 1.4); V(ax, (X - v, Y), q, GREEN, 2.4, ms=11)
        else:
            q = np.array([X - v, Y + m * h]); ray(ax, (X, Y + h), (X - 1.5, Y + h - 1.5 * h), BLUE, 1.4); ray(ax, (X, Y), (X - 1.0, Y - 1.0 * h / u * 1.0), BLUE, 1.4); L(ax, (X, Y + h), q, c=BLUE, ls="--", lw=1.1); L(ax, (X, Y), q, c=BLUE, ls="--", lw=1.1); V(ax, (X - v, Y), q, GREEN, 2.4, ms=11, ls="--")
    return save(fig, path)


def sphab(path):
    fig, ax = canvas(W, None, (0, 14.6), (-2.8, 2.9)); R = 3.2; P = 6.0; C = np.array([P - R, 0]); L(ax, (.3, 0), (6.8, 0), ls="-.", c=GREY, lw=1.1); t = np.linspace(-47, 47, 80); ax.plot(C[0] + R * np.cos(rad(t)), R * np.sin(rad(t)), color=INK, lw=2.6, zorder=4)
    for y, c in ((2.2, RED), (1.6, ORANGE), (.6, BLUE)):
        for s in (1, -1): q = C + R * np.array([np.sqrt(1 - (y / R)**2), s * y / R]); ray(ax, (.5, s * y), q, c, 1.5, .35); d = refl((1, 0), q - C); F = hit(q, d, (0, 0), (1, 0)); L(ax, q, F + .9 * unit(d), c=c, lw=1.5)
    FM = hit(C + R * np.array([np.sqrt(1 - (2.2 / R)**2), 2.2 / R]), refl((1, 0), (np.sqrt(1 - (2.2 / R)**2), 2.2 / R)), (0, 0), (1, 0)); FP = np.array([P - R / 2, 0]); dot(ax, FM, FP); T(ax, FM[0] + .1, -2.0, r"$F_M$", RED, 13); L(ax, FM, (FM[0] + .08, -1.7), c=RED, lw=.9, ls=":"); T(ax, FP[0] - .5, -2.0, r"$F_P$", BLUE, 13); L(ax, FP, (FP[0] - .42, -1.7), c=BLUE, lw=.9, ls=":"); T(ax, 3.2, -2.55, "(a) Spherical: marginal rays focus nearer the pole", fs=10)
    f = 1.7; P = 13.4; v = np.linspace(-2.2, 2.2, 60); ax.plot(P - v * v / (4 * f), v, color=INK, lw=2.6, zorder=4); F = np.array([P - f, 0]); L(ax, (8.6, 0), (14, 0), ls="-.", c=GREY, lw=1.1)
    for y in (2.0, 1.3, .6, -.6, -1.3, -2.0): q = np.array([P - y * y / (4 * f), y]); ray(ax, (8.8, y), q, BLUE, 1.5, .35); L(ax, q, F, c=BLUE, lw=1.5)
    dot(ax, F, c=RED, r=6); T(ax, F[0] - .4, -.35, "F", RED); T(ax, 11.4, -2.55, "(b) Parabolic: single focus", fs=10); return save(fig, path)


def parab(path):
    fig, ax = canvas(4.4, None, (-1.6, 5.2), (-3.0, 3.2)); f = 1.0; y = np.linspace(-2.6, 2.6, 60); ax.plot(y * y / (4 * f), y, color=INK, lw=2.6, zorder=4); L(ax, (-f, -2.7), (-f, 2.8), c=GREEN, lw=2.2); T(ax, -f, 3.0, "R", GREEN); T(ax, -f - .3, -2.6, "S", GREEN); L(ax, (-1.4, 0), (4.8, 0), ls="-.", c=GREY, lw=1.1); F = (f, 0)
    for v, n in ((2.2, "A"), (1.6, "B"), (1.0, "C")): q = (v * v / (4 * f), v); ray(ax, (4.4, v), q, RED, 1.6); L(ax, q, (-f, v), c=GREY, ls="--", lw=1.3); L(ax, q, F, c=RED, lw=1.6); T(ax, 4.75, v, n + "''", fs=10.5); T(ax, -f - .3, v, n + "'", fs=10.5); T(ax, q[0] - .14, v + .28, n, fs=10.5)
    dot(ax, F, c=BLUE, r=6); T(ax, 1.25, -.35, "F", BLUE); T(ax, .1, -2.6, "directrix", GREEN, 10.5, ha="center"); return save(fig, path)


def depth(path):
    fig, ax = canvas(W, None, (0, 14), (-1.2, 5.6)); rect(ax, .6, .2, 5.6, 3.4, fc=GL, ec="none"); L(ax, (.6, 3.6), (6.2, 3.6), c=BLUE, lw=2.2); O = np.array([2.6, .2]); A = np.array([2.6, 3.6]); B = np.array([3.9, 3.6]); x = 1.3; r = np.arctan(1.3 / 3.4); s = np.arcsin(np.sin(r) * 1.5); u = np.array([np.sin(s), np.cos(s)]); I = B - u * x / np.sin(s); I = np.array([2.6, 3.6 - x / np.tan(s)])
    ray(ax, O, A + np.array([0, 1.3]), RED, 1.8, .35); ray(ax, O, B, RED, 1.8); ray(ax, B, B + 1.9 * u, RED, 1.8); L(ax, B, I, c=RED, ls="--", lw=1.4); L(ax, (3.9, 1.7), (3.9, 5.1), ls=":", c=GREY); dot(ax, O, I); T(ax, 2.35, .45, "O"); T(ax, I[0] - .3, I[1], "I", BLUE); T(ax, 2.35, 3.9, "A"); T(ax, 4.25, 3.35, "B"); T(ax, B[0] + 1.9 * u[0] + .3, B[1] + 1.9 * u[1], "C"); ang(ax, B, .9, 90 - deg(s), 90, "r", 1.25); ang(ax, B, 1.2, 270 - deg(r), 270, "i", 1.15); dim(ax, (1.0, .2), (1.0, 3.6), "R"); dim(ax, (1.8, I[1]), (1.8, 3.6), "A"); dim(ax, (2.6, -.1), (3.9, -.1), "x"); T(ax, 5.6, 4.0, "air"); T(ax, 5.4, 1.0, "medium n"); T(ax, 3.4, -.8, "(a) Real depth R, apparent depth A", fs=10.5)
    rect(ax, 8.6, .4, 3.6, 2.9, fc=GL, ec="none"); L(ax, (8.6, 4.2), (8.6, .4), (12.2, .4), (12.2, 4.2), lw=2.2); L(ax, (8.6, 3.3), (12.2, 3.3), c=BLUE, lw=2); a, b, c, c2 = np.array([11.9, 5.0]), np.array([10.55, 3.3]), np.array([8.9, .7]), np.array([8.9, 1.6]); L(ax, a, b, c="#C55A11", lw=6); L(ax, b, c, c="#C55A11", lw=2, ls=":"); L(ax, b, c2, c="#C55A11", lw=6); T(ax, 10.9, 1.7, "appears\nraised", ORANGE, 10.5); T(ax, 10.4, -.8, "(b) A stick in water appears broken", fs=10.5); return save(fig, path)


def tirf(path):
    fig, ax = canvas(W, None, (-7.2, 7.4), (-4.2, 3.2)); rect(ax, -7, -3.8, 14.2, 3.8, fc=GL, ec="none"); L(ax, (-7, 0), (7.2, 0), c=BLUE, lw=2.2); O = np.array([-4.2, -3.4]); n = 1.5; ic = np.arcsin(1 / n)
    for i, c in ((14, RED), (30, ORANGE), (deg(ic), GREEN), (56, PURPLE)):
        p = np.array([O[0] + 3.4 * np.tan(rad(i)), 0]); ray(ax, O, p, c, 1.8, .6); L(ax, (p[0], -1.0 if i < 50 else -1.2), (p[0], 1.0), ls=":", c=GREY)
        if i < 40: r = np.arcsin(n * np.sin(rad(i))); ray(ax, p, p + 2.6 * np.array([np.sin(r), np.cos(r)]), c, 1.8); L(ax, p, p + 1.6 * np.array([np.sin(rad(i)), -np.cos(rad(i))]), c=c, lw=1, ls="--")
        elif i < 50: V(ax, p, (p[0] + 5.4, .0), c, 2.4); ang(ax, p, .55, 270 - i, 270, None); T(ax, p[0] - .32, -.85, r"$i_c$", c, 13)
        else: ray(ax, p, p + 4.6 * np.array([np.sin(rad(i)), -np.cos(rad(i))]), c, 2.2); ang(ax, p, .7, 270 - i, 270, None); ang(ax, p, .7, 270, 270 + i, None)
    dot(ax, O, r=6); T(ax, -4.55, -3.4, "O"); T(ax, 4.6, .4, "grazing ray (r = 90°)", GREEN, 10.5); T(ax, 4.6, -.85, "total internal\nreflection", PURPLE, 10.5); T(ax, -5.9, .5, "rarer"); T(ax, -5.9, -.5, "denser"); T(ax, -5.4, -1.7, "partial\nreflection", fs=10) if False else None; return save(fig, path)


def fibre(path):
    fig, ax = canvas(W, None, (0, 14), (-1.8, 5.2))
    for x, l, r, c in ((5.6, 4.0, 1.1, "#7F7F7F"), (4.2, 3, .85, "#F4B183"), (2.8, 3, .6, "#CFE6F7"), (1.2, 3, .32, "#FFF2CC")): pass
    for x, l, r, c in ((6.4, 4.6, 1.15, "#BFBFBF"), (4.8, 1.75, .9, "#F4B183"), (3.2, 1.75, .62, "#CFE6F7"), (1.3, 2.0, .3, "#FFF2CC")): rod(ax, x, 3.4, l, r, fc=c)
    for x, y0, s in ((2.0, 3.8, "core"), (4.0, 4.1, "cladding"), (5.6, 4.4, "buffer"), (8.9, 4.75, "jacket")): T(ax, x, y0 + .3, s)
    T(ax, 6.5, 1.8, "(a) Construction (total thickness less than half a mm)", fs=10.5); rect(ax, 1.4, -.7, 11.2, .3, fc="#9DC3E6", lw=1); rect(ax, 1.4, 1.0 - .0, 11.2, .3, fc="#9DC3E6", lw=1); rect(ax, 1.4, -.4, 11.2, 1.4, fc=LY, lw=1); pts = [(.4, .75), (1.4, .3), (2.9, -.4), (5.9, 1.0), (8.9, -.4), (11.9, 1.0), (12.6, .67), (13.6, 1.15 - .9)]; [ray(ax, a, b, RED, 2) for a, b in zip(pts, pts[1:]) if abs(b[0] - a[0]) > .8]; L(ax, pts[-3], pts[-2], c=RED, lw=2); T(ax, 5.9, .1, "core", fs=10); T(ax, 7.4, 1.15, "cladding", fs=9.5); T(ax, 7.0, -1.3, "(b) Working: repeated total internal reflections", fs=10.5); return save(fig, path)


def prisms(path):
    fig, ax = canvas(W, None, (-.2, 14.4), (-1.1, 6.2))
    for s in (1, -1):
        X = 3.6; a, b = X - s * 2.4, X - s * .95; rect(ax, a - .6, 3.4, 1.2, 1.9, fc=LGR); rect(ax, b - .5, .7, 1.0, 1.7, fc=LGR); L(ax, (a - s * .75, 3.4), (a - s * .75, 2.2), (b + (-s) * .55, 2.0), c=INK, lw=1.6); L(ax, (a + s * .6, 3.4), (b + s * .55, 3.4), (b + s * .55, 2.4), lw=1.6); tir(ax, (a, 2.9), .42, s, 1); tir(ax, (b, 2.9), .42, -s, -1); ray(ax, (a, 5.9), (a, 2.9), RED, 1.8, .4); L(ax, (a, 2.9), (b, 2.9), c=RED, lw=1.8); ray(ax, (b, 2.9), (b, .1), RED, 1.8, .6); eye(ax, b, -.1, .2, -1) if False else None
    dim(ax, (1.2, 5.75), (6.0, 5.75), "wider input"); dim(ax, (2.65, .3), (4.55, .3), "eyes"); T(ax, 3.6, -.7, "(a) Prism binoculars", fs=10.5)
    rect(ax, 7.8, -.2, 6.4, 2.5, fc=GL, ec="none"); L(ax, (7.8, 2.3), (14.2, 2.3), c=BLUE, lw=2); rect(ax, 10.2, .1, .9, 4.7, fc="white", lw=1.6); tir(ax, (10.65, 4.3), .42, 1, -1); tir(ax, (10.65, .6), .42, -1, 1); L(ax, (11.1, 3.95), (11.1, 4.6), c="white", lw=3); L(ax, (10.2, .3), (10.2, .95), c="white", lw=3); ray(ax, (13.0, 4.3), (10.65, 4.3), RED, 1.8, .4); ray(ax, (10.65, 4.3), (10.65, .6), RED, 1.8); ray(ax, (10.65, .6), (9.0, .6), RED, 1.8, .7); eye(ax, 8.6, .6, .28, 1); poly(ax, [(12.0, 2.45), (13.9, 2.45), (14.2, 2.95), (11.7, 2.95)], fc="#D9C5A6"); poly(ax, [(12.9, 2.95), (12.9, 4.9), (14.0, 3.2)], fc=LG); T(ax, 9.3, 1.25, "observer", fs=10); T(ax, 10.7, -.7, "(b) Periscope", fs=10.5); return save(fig, path)


def beaker(path):
    fig, ax = canvas(W, None, (0, 14), (-1.3, 5.4)); rect(ax, 1.4, .2, 4.2, 2.8, fc=GL, ec="none"); L(ax, (1.4, 3.0), (1.4, .2), (5.6, .2), (5.6, 3.0), lw=2.2); L(ax, (1.4, 3), (5.6, 3), c=BLUE, lw=2); O = np.array([3.5, .2]); e = np.array([5.6, 3.0]); ray(ax, O, e, RED, 2); V(ax, e, (7.2, 3.0), RED, 2); L(ax, (5.6, 1.6), (5.6, 4.4), ls=":", c=GREY); ray(ax, O, (4.4, 3.0), ORANGE, 1.5); L(ax, (4.4, 3), (4.4 + .85, 3 + 1.4), c=ORANGE, lw=1.5); dot(ax, O, c=RED, r=7); ang(ax, e, .8, 233, 270, None); T(ax, 5.2, 1.85, r"$i_C$", fs=13); right(ax, e, (5.6, 4), (6.5, 3), .2); dim(ax, (3.5, -.15), (5.6, -.15), "3 cm"); dim(ax, (1.0, .2), (1.0, 3.0), "4 cm"); T(ax, 3.5, -.95, "(a) Example 9.5", fs=10.5)
    x0, y0, k = 8.6, .4, .75; rect(ax, x0, y0, 6 * k, 3 * k, fc=GL); B = np.array([x0, y0]); P = B + k * np.array([4, 3]); Q = B + k * np.array([6, 1.5]); ray(ax, B, P, RED, 2); ray(ax, P, Q, RED, 2); L(ax, P + [0, -1.1], P + [0, .8], ls=":", c=GREY); dot(ax, B, c=GREEN, r=7); dot(ax, P, Q); [T(ax, *p, s) for p, s in (((x0 - .25, y0 + 3 * k), "A"), ((x0 - .25, y0 - .15), "B"), ((x0 + 6 * k + .25, y0 - .1), "C"), ((x0 + 6 * k + .25, y0 + 3 * k), "D"), (P + [.25, .3], "P"), (Q + [.3, 0], "Q"))]; dim(ax, (x0, y0 + 3 * k + .95), (P[0], y0 + 3 * k + .95), "4 cm"); dim(ax, (x0, y0 - .5), (x0 + 6 * k, y0 - .5), "6 cm"); T(ax, x0 + 1.55, y0 + .75, "5 cm", RED, 10); T(ax, 11.0, -.95, "(b) Exercise Q3 (vii)", fs=10.5); return save(fig, path)


def types(path):
    fig, ax = canvas(W, None, (0, 14.4), (-4.6, 2.0)); G = [("biconvex", .42, .42, 0, 1), ("plano-convex", 0, .5, .0, 1), ("concavo-convex", .7, -.3, .0, 1), ("biconcave", -.3, -.3, .9, 0), ("plano-concave", 0, -.4, .7, 0), ("convexo-concave", .25, -.6, .7, 0)]
    for k, (s, a, b, t, c) in enumerate(G): x = 1.2 + 2.4 * k; lens(ax, x, .6, 1.1, a, b, t); T(ax, x, -.85, s, BLUE if c else RED, 10)
    T(ax, 3.6, -1.35, "converging: thicker in the middle", BLUE, 10.5); T(ax, 10.8, -1.35, "diverging: thinner in the middle", RED, 10.5)
    y = -3.0; r = 1.15; c1, c2 = (3.0, y), (4.6, y); h = np.sqrt(r * r - .64); t1 = np.linspace(-np.arctan2(h, .8), np.arctan2(h, .8), 30); poly(ax, [(3.0 + r * np.cos(t), y + r * np.sin(t)) for t in t1] + [(4.6 - r * np.cos(t), y + r * np.sin(t)) for t in t1[::-1]], fc=GL, lw=1); circ(ax, c1, r, lw=1.4); circ(ax, c2, r, lw=1.4); dot(ax, c1, c2, r=3); T(ax, 3.8, -4.4, "convex: common part of two spheres", fs=10)
    c1, c2 = (9.5, y), (12.2, y); t1 = np.linspace(-.72, .72, 30); poly(ax, [(9.5 + r * np.cos(t), y + r * np.sin(t)) for t in t1] + [(12.2 - r * np.cos(t), y + r * np.sin(t)) for t in t1[::-1]], fc=GL, lw=1); circ(ax, c1, r, lw=1.4); circ(ax, c2, r, lw=1.4); dot(ax, c1, c2, r=3); T(ax, 10.85, -4.4, "concave: space between two spheres", fs=10); return save(fig, path)


def single(path):
    fig, ax = canvas(W, None, (-7, 9), (-3.1, 3.5)); R = 2.4; C = np.array([R, 0]); a = 38; t = np.linspace(180 - 75, 180 + 75, 80); X, Yy = R + R * np.cos(rad(t)), R * np.sin(rad(t)); ax.fill(list(X) + [8.8, 8.8], list(Yy) + [Yy[-1], Yy[0]], fc=GL, ec="none", zorder=0); ax.plot(X, Yy, color=INK, lw=2.6, zorder=4); L(ax, (-6.8, 0), (8.8, 0), c=GREY, lw=1.2); O, I = np.array([-6., 0]), np.array([8., 0]); A = np.array(pt(C, R, 180 - a)); ray(ax, O, A, RED, 2); ray(ax, A, I, RED, 2); u = unit(A - C); L(ax, C, A + 1.5 * u, ls="--", c=GREEN, lw=1.5); dot(ax, O, I, C, A, (0, 0)); T(ax, -6, -.4, "O"); T(ax, 8, -.4, "I"); T(ax, R, -.4, "C"); T(ax, -.35, -.35, "P"); T(ax, A[0] + .15, A[1] + .42, "A"); T(ax, *(A + 1.75 * u), "N", GREEN)
    ang(ax, O, 1.6, 0, deg(np.arctan2(A[1], A[0] + 6)), "α", 1.2); ang(ax, C, .8, 180 - a, 180, "β", 1.4); ang(ax, I, 2.0, 180 - deg(np.arctan2(A[1], 8 - A[0])), 180, "γ", 1.17); d = deg(np.arctan2(A[1], A[0] + 6)); ang(ax, A, .8, 180 - a, 180 + d, "i", 1.35); e = deg(np.arctan2(-A[1], 8 - A[0])); ang(ax, A, 1.0, 360 - a, 360 + e, "r", 1.3); dim(ax, (-6, -1.6), (0, -1.6), "u"); dim(ax, (0, -1.6), (R, -1.6), "R"); dim(ax, (0, -2.1), (8, -2.1), "v"); T(ax, -4.5, 2.2, r"rarer, $n_1$", fs=12); T(ax, 5.8, 1.9, r"denser, $n_2$", fs=12); return save(fig, path)


def maker(path):
    fig, ax = canvas(W, None, (-7, 10), (-3.0, 2.7)); lens(ax, 0, 0, 2.0, .5, .5); L(ax, (-6.8, 0), (9.8, 0), c=GREY, lw=1.2, z=4); O, I, I1 = np.array([-5.2, 0]), np.array([5.6, 0]), np.array([9.0, 0]); v = 1.25 / 2; A = np.array([-.5 * (1 - v * v), 1.25]); d = unit(I1 - A); B = np.array([.32, A[1] + d[1] / d[0] * (.32 - A[0])]); ray(ax, O, A, RED, 2); L(ax, A, B, c=RED, lw=2, z=5); ray(ax, B, I, RED, 2); L(ax, B, I1, c=BLUE, ls="--", lw=1.6); dot(ax, O, I, I1, (-3.6, 0), (3.6, 0)); dot(ax, (0, 0), r=4); T(ax, -5.2, -.4, "O"); T(ax, 5.6, -.4, "I", RED); T(ax, 9, -.4, r"$I_1$", BLUE, 13); T(ax, .18, -.4, "P"); T(ax, -.62, 1.5, "A"); T(ax, .75, 1.38, "B"); T(ax, -3.6, -.4, r"$C_2$", fs=13); T(ax, 3.6, -.4, r"$C_1$", fs=13); dim(ax, (-5.2, -1.5), (0, -1.5), "u"); dim(ax, (0, -1.5), (5.6, -1.5), "v"); dim(ax, (0, -2.3), (9, -2.3), r"$v_1$"); T(ax, 0, 2.35, "n", fs=12); return save(fig, path)


def bubble(path):
    fig, ax = canvas(5.4, None, (-3.8, 5.0), (-2.7, 2.2)); circ(ax, (0, 0), 1.8, fc=GL); k = .6; L(ax, (-2.2, 0), (3.6, 0), c=GREY, lw=1.1); O, P, I = (-1 * k, 0), (3 * k, 0), (3 * k - 4.8 * k, 0); dot(ax, O, c=RED); dot(ax, (0, 0), P, r=4); dot(ax, I, c=BLUE); T(ax, -.6, .35, "O", RED); T(ax, .05, .35, "C"); T(ax, 2.05, .3, "P"); T(ax, I[0] - .15, .35, "I", BLUE); eye(ax, 4.0, 0, .35); dim(ax, (O[0], -.65), (P[0], -.65), "4 cm"); dim(ax, (0, -1.1), (P[0], -1.1), "3 cm"); dim(ax, (I[0], -2.2), (P[0], -2.2), "4.8 cm"); return save(fig, path)


def disper(path):
    fig, ax = canvas(W, None, (0, 14.2), (-3.4, 3.1)); rect(ax, .3, -2.6, 5.4, 2.6, fc=GL, ec="none"); L(ax, (.3, 0), (5.7, 0), c=BLUE, lw=2); p = np.array([2.6, 0]); i = 60; ray(ax, p + 3.0 * np.array([-np.sin(rad(i)), np.cos(rad(i))]), p, GREY, 3); L(ax, (2.6, -2.2), (2.6, 1.6), ls=":", c=GREY)
    for n, c, s, o in ((1.35, RED, "red", (.35, .15)), (1.75, VI, "violet", (.1, -.25))): r = np.arcsin(np.sin(rad(i)) / n); q = p + 2.2 * np.array([np.sin(r), -np.cos(r)]); ray(ax, p, q, c, 2); T(ax, *(q + o), s, c, 10.5)
    a1, a2 = (270 + deg(np.arcsin(np.sin(rad(i)) / n)) for n in (1.75, 1.35)); ang(ax, p, 1.6, a1, a2); T(ax, 3.05, -1.75, r"$\delta_{VR}$", fs=13); T(ax, .95, 1.9, "white light", fs=10.5); T(ax, 4.6, .35, "vacuum"); T(ax, 1.4, -1.4, "medium"); T(ax, 3.0, -3.1, "(a) Angular dispersion", fs=10.5)
    rect(ax, 7.4, -1.4, 5.6, 2.2, fc=GL, ec="none"); L(ax, (7.4, .8), (13.0, .8), c=BLUE, lw=1.8); L(ax, (7.4, -1.4), (13.0, -1.4), c=BLUE, lw=1.8); A = np.array([8.9, .8]); u = np.array([np.sin(rad(i)), -np.cos(rad(i))]); ray(ax, A - 2.1 * u, A, GREY, 3); L(ax, A, A + 5.4 * u, ls="--", c=GREY, lw=1.3); L(ax, (8.9, -1.4), (8.9, 2.0), ls=":", c=GREY); T(ax, 9.15, 1.15, "A")
    for n, c, s in ((1.35, RED, "R"), (1.75, VI, "V")): r = np.arcsin(np.sin(rad(i)) / n); q = A + 2.2 * np.array([np.tan(r), -1]); ray(ax, A, q, c, 2); ray(ax, q, q + 2.1 * u, c, 2); T(ax, q[0] - (.0 if s == "R" else .25), -1.7, s, c, 10.5) if s == "V" else T(ax, q[0] + .35, -1.15, s, c, 10.5)
    T(ax, 10.6, -3.1, "(b) Lateral dispersion by a slab", fs=10.5); return save(fig, path)


def tri(ax, c, s, A=60, fc=GL):
    """isosceles prism, apex angle A, slant side s, apex at c -> (apex, left base, right base)"""
    a = np.array(c, float); l, r = a + s * np.array([-np.sin(rad(A / 2)), -np.cos(rad(A / 2))]), a + s * np.array([np.sin(rad(A / 2)), -np.cos(rad(A / 2))]); poly(ax, [a, l, r], fc=fc, z=1); return a, l, r
def through(a, l, r, f, i, n):
    """ray entering side a-l at fraction f, incidence i (from the base side) -> Q, R, d0, d1, d2"""
    Q = a + f * (l - a); nl = unit((-(a - l)[1], (a - l)[0])); th = rad(i); d0 = -(np.array([nl[0] * np.cos(th) - nl[1] * np.sin(th), nl[0] * np.sin(th) + nl[1] * np.cos(th)]))
    d1 = refr(d0, nl, 1 / n); Rr = hit(Q, d1, a, r); nr = unit(((a - r)[1], -(a - r)[0])); d2 = refr(d1, nr, n); return Q, Rr, d0, d1, d2


def prism1(path):
    fig, ax = canvas(W, None, (0, 14.6), (-1.0, 4.6)); a, b, c = np.array([1.9, 3.9]), np.array([.7, .4]), np.array([3.1, .2]); s = np.array([2.6, .55]); poly(ax, [a, a + s, c + s, c], fc="#B9DAF2"); poly(ax, [a, b, c], fc=GL); L(ax, b, b + s, c + s, ls="--", c=GREY, lw=1.2); L(ax, b + s, a + s, ls="--", c=GREY, lw=1.2); T(ax, 1.65, 4.05, "A"); T(ax, .4, .4, "B"); T(ax, 3.1, -.15, "C"); T(ax, 3.9, 2.5, "refracting\nsurface", fs=10); T(ax, 4.75, .1, "base", fs=10); T(ax, 1.9, 1.5, "principal\nsection", fs=10); T(ax, 3.0, -.7, "(a) A prism", fs=10.5)
    a, l, r = tri(ax, (10.6, 4.0), 3.7); 
    for n, c, s in ((1.42, RED, "red"), (1.62, VI, "violet")): Q, R, d0, d1, d2 = through(a, l, r, .55, 50, n); L(ax, Q, R, c=c, lw=1.8); ray(ax, R, R + 2.4 * d2, c, 2); T(ax, *(R + 2.4 * d2 + ([.35, .1] if s == "red" else [.2, -.3])), s, c, 10.5)
    ray(ax, Q - 2.4 * d0, Q, GREY, 3.4); L(ax, Q, Q + 3.6 * d0, ls="--", c=GREY, lw=1.2); T(ax, 7.9, 2.35, "white light", fs=10.5) ; T(ax, 10.6, -.7, "(b) Angular dispersion by a prism", fs=10.5); T(ax, 10.6, 4.3, "A"); T(ax, l[0] - .25, l[1], "B"); T(ax, r[0] + .25, r[1], "C"); return save(fig, path)


def prism2(path):
    fig, ax = canvas(W, None, (0, 13), (.4, 7.0)); a, l, r = tri(ax, (6.5, 6.4), 6.6); Q, R, d0, d1, d2 = through(a, l, r, .56, 52, 1.5); nl = unit((-(a - l)[1], (a - l)[0])); nr = unit(((a - r)[1], -(a - r)[0])); ray(ax, Q - 3.0 * d0, Q, RED, 2.2); ray(ax, Q, R, RED, 2.2); ray(ax, R, R + 3.2 * d2, RED, 2.2); X = cross(Q, Q + d0, R, R - d2); L(ax, Q, Q + 6.2 * d0, ls="--", c=BLUE, lw=1.4); L(ax, R, X, ls="--", c=BLUE, lw=1.4); N = cross(Q, Q + nl, R, R + nr); M, M2 = Q + 1.7 * nl, R + 1.7 * nr; L(ax, M, N, ls="-.", c=GREEN, lw=1.4); L(ax, M2, N, ls="-.", c=GREEN, lw=1.4)
    A_ = lambda v: deg(np.arctan2(v[1], v[0])); ang(ax, a, .8, 240, 300, "A", 1.4); ang(ax, Q, .8, A_(nl), A_(-d0) if A_(-d0) > 0 else A_(-d0) + 360, "i", 1.35); ang(ax, R, .8, A_(d2), A_(nr), "e", 1.35); ang(ax, Q, 1.0, A_(-nl), A_(d1), r"$r_1$", 1.32, fs=12); ang(ax, R, 1.0, A_(-d1) + 360, A_(-nr) + 360 if A_(-nr) < 0 else A_(-nr), r"$r_2$", 1.32, fs=12) if A_(-d1) < 0 else ang(ax, R, 1.0, A_(-d1), A_(-nr) + 360, r"$r_2$", 1.32, fs=12); ang(ax, X, .75, A_(d2), A_(d0), "δ", 1.4, BLUE)
    for p, s, o in ((a, "A", (0, .3)), (l, "B", (-.3, 0)), (r, "C", (.3, 0)), (Q, "Q", (-.1, .42)), (R, "R", (.12, .42)), (X, "X", (-.05, .35)), (N, "N", (0, -.35)), (M, "M", (-.25, .1)), (M2, "M'", (.3, .1)), (Q - 3.0 * d0, "P", (-.25, 0)), (R + 3.2 * d2, "S", (.25, -.1)), (Q + 6.2 * d0, "T", (.25, .1))): T(ax, *(p + np.array(o)), s, fs=11.5)
    T(ax, 6.5, 1.1, "n", fs=13); return save(fig, path)


def devcurve(path):
    fig, ax = canvas(W, None, (-1.2, 14.6), (-1.6, 5.4)); n = 1.5; A = rad(60); i = np.radians(np.linspace(27.95, 89.9, 300)); r1 = np.arcsin(np.sin(i) / n); e = np.arcsin(np.minimum(1, n * np.sin(A - r1))); d = deg(i + e - A); X = lambda q: (q - 20) * .092; Yy = lambda q: (q - 33) * .165; V(ax, (0, 0), (7.2, 0), INK, 1.8); V(ax, (0, 0), (0, 4.8), INK, 1.8); curve(ax, X(deg(i)), Yy(d), RED, 2.6); xm, ym = X(48.6), Yy(37.2); L(ax, (xm, 0), (xm, ym), (0, ym), ls=":", c=GREY); i1 = 35.; j = np.argmin(abs(deg(i) - i1)); e1 = deg(e[j]); L(ax, (X(i1), 0), (X(i1), Yy(d[j])), (0, Yy(d[j])), ls=":", c=GREY); L(ax, (X(i1), Yy(d[j])), (X(e1), Yy(d[j])), (X(e1), 0), ls=":", c=GREY); dot(ax, (xm, ym)); T(ax, -.45, ym, r"$\delta_m$", fs=13); T(ax, -.45, Yy(d[j]), "δ", fs=13); T(ax, xm, -.35, "i = e", fs=10.5); T(ax, X(i1), -.35, "i", fs=11.5); T(ax, X(e1), -.35, "e", fs=11.5); T(ax, 7.1, -.35, "i", fs=11.5); T(ax, .55, 5.0, "deviation δ", fs=10.5, ha="left") if False else T(ax, .9, 5.05, "deviation δ", fs=10.5); T(ax, 3.4, -1.2, "(a) Deviation curve", fs=10.5)
    a, l, r = tri(ax, (11.4, 4.9), 4.4); Q, R, d0, d1, d2 = through(a, l, r, .62, 27.93, 1.5); ray(ax, Q - 1.7 * d0, Q, RED, 2.2); ray(ax, Q, R, RED, 2.2); V(ax, R, R + 1.75 * unit(r - a), RED, 2.4); nl = unit((-(a - l)[1], (a - l)[0])); nr = unit(((a - r)[1], -(a - r)[0])); L(ax, Q + 1.0 * nl, Q - 1.0 * nl, ls="-.", c=GREEN, lw=1.3); L(ax, R + 1.0 * nr, R - 1.3 * nr, ls="-.", c=GREEN, lw=1.3); T(ax, *(Q - 1.0 * d0 + [.1, -.42]), r"$i_{min}$", fs=12); T(ax, R[0] + 1.0, R[1] - .45, "e = 90°", fs=10.5); T(ax, R[0] - 1.6, R[1] - .12, r"$r_2 = i_c$", fs=11.5); T(ax, 11.4, -1.2, "(b) Grazing emergence", fs=10.5); return save(fig, path)


def mirage(path):
    fig, ax = canvas(W, None, (0, 14), (-3.2, 3.6)); rect(ax, 0, -.12, 14, .12, fc="#8C8C8C", ec="none"); tree(ax, 1.4, 0, 3.0); tree(ax, 1.4, -.12, 3.0, -1, .45); x = np.linspace(1.6, 12.6, 200); m = 8.2; y = .06 + np.where(x < m, 2.75 * (np.abs(m - x) / 6.6)**1.8, 1.05 * (np.abs(x - m) / 4.4)**1.45); curve(ax, x, y, RED, 2.2, arrow=(.25, .85)); s = (y[-1] - y[-8]) / (x[-1] - x[-8]); L(ax, (12.6, y[-1]), (1.6, y[-1] - s * 11.0 * .99), ls="--", c=BLUE, lw=1.5); man = eye(ax, 13.0, 1.15, .35); T(ax, 12.9, 1.85, "observer"); T(ax, 7.4, 2.3, "cooler, denser air", BLUE, 10.5); T(ax, 4.3, .3, "hot, rarer air", RED, 10); T(ax, 10.4, -.6, "road"); T(ax, 5.3, -2.4, "inverted image:\nlooks like water", BLUE, 10.5); return save(fig, path)


def rainbow(path):
    fig, ax = canvas(W, None, (-3.6, 13.2), (-5.1, 3.0))
    for X, i, N, k in ((0, 59, ((1.31, RED), (1.365, VI)), 1), (10.4, 71.5, ((1.318, RED), (1.348, VI)), 2)):
        c = np.array([X, .4]); r = 2.0; circ(ax, c, r, fc="#EAF4FC"); s = 1 if k == 1 else -1; B = c + r * np.array([-np.cos(rad(i)), s * np.sin(rad(i))]); L(ax, (X - 3.4, B[1]), B, c=GREY, lw=3.2); V(ax, (X - 2.6, B[1]), (X - 2.2, B[1]), GREY, 3, ms=16); T(ax, *(B + [.0, .32 * s]), "B")
        for n, col in N:
            p, d = B, refr((1, 0), B - c, 1 / n)
            for q in range(k + 1): nx = hitc(p, d, c, r); ray(ax, p, nx, col, 1.8); p0, p = p, nx; d1 = d; d = refl(d, p - c); nm = ("R" if col == RED else "V") if q == 0 else (("R'" if col == RED else "V'") if q == k else "")
                # labels just outside the drop
            d = refr(d1, p - c, n); g = (-4.2 - p[1]) / d[1]; ray(ax, p, p + g * d, col, 2.2, .75)
        L(ax, (X - (3.4 if k == 1 else 7.0), -4.2), (X + 2.4, -4.2), lw=2); T(ax, X + .9, -4.75, "(a) Primary: one reflection" if k == 1 else "(b) Secondary: two reflections", fs=10.5)
        if k == 1: T(ax, X - 2.3, B[1] + .4, "sunlight", fs=10.5); T(ax, X + .4, -3.0, "red 43°\nviolet 41°", fs=10.5)
        else: T(ax, X - 2.7, B[1] - .4, "sunlight", fs=10.5); T(ax, X + .9, -3.0, "red 51°\nviolet 53°", fs=10.5)
    return save(fig, path)


def bow(path):
    fig, ax = canvas(W, None, (0, 14.6), (-2.7, 5.6)); P = np.array([.9, .4]); L(ax, (.2, .4), (6.6, .4), lw=2); e = -18; u = lambda t: np.array([np.cos(rad(t)), np.sin(rad(t))]); L(ax, P, P + 6.2 * u(e), ls="-.", c=GREY, lw=1.3); T(ax, *(P + 6.2 * u(e) + [.1, -.35]), "O (centre)", fs=10.5)
    for t, c, l in ((41, VI, 5.0), (43, RED, 5.0), (51, RED, 5.6), (53, VI, 5.6)): q = P + l * u(e + t); L(ax, P, q, c=c, lw=1.8); 
    for t, l in ((42, 5.0), (52, 5.6)): q = P + l * u(e + t); circ(ax, q, .16, fc=GL, z=5); V(ax, q - 1.7 * u(e), q - .2 * u(e), ORANGE, 2)
    ang(ax, P, 2.6, e, e + 42, "42°", 1.18, fs=10.5); dot(ax, P, r=6); T(ax, .8, 0, "P"); T(ax, 1.9, 4.6, "sunlight", ORANGE, 10.5) if False else T(ax, 2.6, 4.2, "sunlight", ORANGE, 10.5); T(ax, 6.9, 2.6, "primary", fs=10.5); T(ax, 5.4, 4.05, "secondary", fs=10.5); T(ax, 3.2, -2.3, "(a) Side view: cones about the line PO", fs=10.5)
    C = np.array([11.2, -.6]); y0 = .4
    for R, c in ((2.0, VI), (2.1, BLUE), (2.2, GREEN), (2.3, "#E0A800"), (2.4, RED), (3.0, RED), (3.1, "#E0A800"), (3.2, GREEN), (3.3, BLUE), (3.4, VI)): t0 = np.arcsin((y0 - C[1]) / R); t = np.linspace(t0, np.pi - t0, 80); ax.plot(C[0] + R * np.cos(t), C[1] + R * np.sin(t), color=c, lw=3.2, zorder=3)
    L(ax, (7.7, y0), (14.5, y0), lw=2); dot(ax, C); T(ax, 11.6, -.6, "O"); T(ax, 11.2, .9, "primary:\nred outside", fs=10); T(ax, 11.2, 3.35, "secondary: violet outside", fs=10); T(ax, 8.4, 0, "horizon", fs=10); T(ax, 11.2, -2.3, "(b) What the observer sees", fs=10.5); return save(fig, path)


def chroma(path):
    fig, ax = canvas(W, None, (0, 15), (-2.6, 5.2)); y = 3.6
    v = 1.2; poly(ax, [(1.2, y + v), (.85, y), (1.55, y)], fc=GL); poly(ax, [(1.2, y - v), (.85, y), (1.55, y)], fc=GL); T(ax, 2.2, y - .0, "convex:\nbase to base", fs=10, ha="left"); y = -.2; poly(ax, [(1.2, y), (.85, y + v), (1.55, y + v)], fc=GL); poly(ax, [(1.2, y), (.85, y - v), (1.55, y - v)], fc=GL); T(ax, 2.2, y, "concave:\nvertex to\nvertex", fs=10, ha="left")
    x, y = 6.4, 3.6; L(ax, (4.4, y), (14.4, y), ls="-.", c=GREY, lw=1.1); lens(ax, x, y, 1.35); h = .95
    for s in (1, -1):
        L(ax, (4.6, y + s * h), (x, y + s * h), c=GREY, lw=3)
        for F, c in ((10.0, VI), (11.8, RED)): g = 13.0; ray(ax, (x, y + s * h), (g, y + s * h * (F - g) / (F - x)), c, 1.8, .3)
    dot(ax, (10.0, y), c=VI); dot(ax, (11.8, y), c=RED); T(ax, 10.0, y - .8, r"$F_V$", VI, 13); T(ax, 11.8, y - .85, r"$F_R$", RED, 13); xc = 10.8; L(ax, (xc, y - .32), (xc, y + .32), c=INK, lw=2); T(ax, xc, y + .75, "circle of least\nconfusion", fs=9.5); T(ax, 9.2, 1.95, "(a) Convex lens", fs=10.5)
    x, y = 10.0, -.2; L(ax, (5.0, y), (14.4, y), ls="-.", c=GREY, lw=1.1); lens(ax, x, y, 1.35, -.18, -.18, .7)
    for s in (1, -1):
        L(ax, (7.7, y + s * .75), (x, y + s * .75), c=GREY, lw=3)
        for F, c in ((7.0, VI), (5.5, RED)): q = np.array([x, y + s * .75]); f = np.array([F, y]); u = unit(q - f); ray(ax, q, q + 3.2 * u, c, 1.8, .7); L(ax, q, f, c=c, lw=1.1, ls="--")
    dot(ax, (7.0, y), c=VI); dot(ax, (5.5, y), c=RED); T(ax, 7.0, y - .5, r"$F_V$", VI, 13); T(ax, 5.5, y - .5, r"$F_R$", RED, 13); T(ax, 9.2, -2.2, "(b) Concave lens", fs=10.5); return save(fig, path)


def sphlens(path):
    fig, ax = canvas(W, None, (0, 15), (-2.6, 2.2)); L(ax, (.3, 0), (7.4, 0), ls="-.", c=GREY, lw=1.1); lens(ax, 2.0, 0, 1.6)
    for h, F, c in ((1.3, 4.8, RED), (.5, 6.4, BLUE)):
        for s in (1, -1): ray(ax, (.3, s * h), (2, s * h), c, 1.8); g = 6.9; ray(ax, (2, s * h), (g, s * h * (F - g) / (F - 2)), c, 1.8, .35)
    dot(ax, (4.8, 0), c=RED); dot(ax, (6.4, 0), c=BLUE); T(ax, 4.55, -.65, r"$F_M$", RED, 13); T(ax, 6.4, -.5, r"$F_P$", BLUE, 13); T(ax, 3.6, -2.2, "(a) Convex lens", fs=10.5)
    x = 12.0; L(ax, (7.9, 0), (14.8, 0), ls="-.", c=GREY, lw=1.1); lens(ax, x, 0, 1.6, -.18, -.18, .7)
    for h, F, c in ((1.1, 10.0, RED), (.45, 8.5, BLUE)):
        for s in (1, -1): q = np.array([x, s * h]); f = np.array([F, 0]); u = unit(q - f); ray(ax, (10.2, s * h), q, c, 1.8, .4); ray(ax, q, q + 1.9 * u, c, 1.8, .7); L(ax, q, f, c=c, ls="--", lw=1.1)
    dot(ax, (10, 0), c=RED); dot(ax, (8.5, 0), c=BLUE); T(ax, 9.55, -.5, r"$F_M$", RED, 13); T(ax, 8.5, -.5, r"$F_P$", BLUE, 13); T(ax, 11.4, -2.2, "(b) Concave lens", fs=10.5); return save(fig, path)


def visual(path):
    fig, ax = canvas(W, None, (0, 15), (-1.7, 4.4)); h = .8; V(ax, (.6, .4), (.6, .4 + h), INK, 2.6); L(ax, (.6, .4), (5.0, .4), c=GREY, lw=1.2); L(ax, (.6, .4 + h), (5.0, .4), c=RED, lw=1.8); ang(ax, (5.0, .4), 1.7, 180 - deg(np.arctan(h / 4.4)), 180, "α", 1.2); eye(ax, 5.35, .4, .3); T(ax, .3, .4, "A"); T(ax, .3, 1.3, "B"); dim(ax, (.6, -.3), (5.0, -.3), "D"); T(ax, 2.9, -1.3, "(a) Object at D", fs=10.5)
    x = 12.6; u = 2.2; f = 3.2; v = u * f / (f - u); m = v / u; y = .4; L(ax, (x - v - .2, y), (14.6, y), c=GREY, lw=1.2) ; lens(ax, x, y, 1.35, .22, .22); hh = 1.0
    u, f = 2.2, 3.4; v = u * f / (f - u); m = v / u; V(ax, (x - u, y), (x - u, y + hh), INK, 2.6); q = np.array([x - v, y + m * hh]); V(ax, (x - v, y), q, GREEN, 2.6, ls="--"); ray(ax, (x - u, y + hh), (x, y + hh), RED, 1.6); g = 1.6; ray(ax, (x, y + hh), (x + g, y + hh - g * hh / f), RED, 1.6); L(ax, (x, y + hh), q, c=RED, ls="--", lw=1.2); s = hh / u; ray(ax, (x - u, y + hh), (x + .9, y - .9 * s), BLUE, 1.6, .4); L(ax, (x - u, y + hh), q, c=BLUE, ls="--", lw=1.2); dot(ax, (x + f - 1.4, y), r=0.1); ang(ax, (x, y), .95, 180 - deg(np.arctan(s)), 180, "β", 1.35); T(ax, x - u, y - .3, "A"); T(ax, x - u + .3, y + hh + .28, "B"); T(ax, x - v, y - .3, "A'", GREEN); T(ax, q[0] + .1, q[1] + .3, "B'", GREEN); dim(ax, (x - u, -.35), (x, -.35), "u"); dim(ax, (x - v, -.85), (x, -.85), "v"); eye(ax, 14.0, y + .35, .3); T(ax, 9.8, -1.4, "(b) Image formed by the lens", fs=10.5); return save(fig, path)


def micro(path):
    fig, ax = canvas(W, None, (-2.6, 9.6), (-4.0, 1.9)); fo, uo = 1.2, 1.6; vo = uo * fo / (uo - fo); fe, ue = 2.4, 1.65; ve = ue * fe / (fe - ue); E = vo + ue; h = .3; h1 = h * vo / uo; h2 = h1 * ve / ue; L(ax, (-2.4, 0), (9.3, 0), c=GREY, lw=1.2); lens(ax, 0, 0, .75, .14, .14); lens(ax, E, 0, 1.55, .2, .2); V(ax, (-uo, 0), (-uo, h), INK, 2.6, ms=11); q = np.array([vo, -h1]); V(ax, (vo, 0), q, GREEN, 2.6); q2 = np.array([E - ve, -h2]); V(ax, (E - ve, 0), q2, PURPLE, 2.8, ls="--")
    ray(ax, (-uo, h), (0, h), RED, 1.5); ray(ax, (0, h), q, RED, 1.5); ray(ax, (-uo, h), q, BLUE, 1.5, .55)
    yr = -h1; L(ax, q, (E, yr), c=RED, lw=1.5); sl = (yr - q2[1]) / (E - q2[0]); ray(ax, (E, yr), (E + 1.9, yr + 1.9 * sl), RED, 1.5); L(ax, (E, yr), q2, c=RED, ls="--", lw=1.1); L(ax, q, (E, 0), c=BLUE, lw=1.5); sl = h1 / ue; ray(ax, (E, 0), (E + 1.6, 1.6 * sl), BLUE, 1.5); L(ax, q, q2, c=BLUE, ls="--", lw=1.1); eye(ax, E + 2.3, .75, .32); ang(ax, (E, 0), 1.0, 180, 180 + deg(np.arctan(h1 / ue)), "β", 1.3)
    T(ax, -uo, -.28, "A"); T(ax, -uo - .25, h + .1, "B"); T(ax, vo + .05, .28, "A'", GREEN); T(ax, vo + .1, -h1 - .28, "B'", GREEN); T(ax, E - ve - .05, .3, "A''", PURPLE) if abs(E - ve + uo) > .5 else T(ax, E - ve - .45, -.4, "A''", PURPLE); T(ax, q2[0] - .4, q2[1], "B''", PURPLE); T(ax, .1, 1.05, "objective"); T(ax, E, 1.75, "eye lens"); dim(ax, (0, -1.75), (vo, -1.75), r"$v_o$"); dim(ax, (vo, -1.75), (E, -1.75), r"$u_e$"); dim(ax, (-uo, -.75), (0, -.75), r"$u_o$"); dim(ax, (E - ve, -3.55), (E, -3.55), r"$v_e$"); return save(fig, path)


def scope(path):
    fig, ax = canvas(W, None, (-3.4, 12.2), (-3.2, 3.2)); fo, fe = 7.0, 1.9; al = .1; E = fo + fe; q = np.array([fo, -al * fo]); L(ax, (-3.2, 0), (11.8, 0), c=GREY, lw=1.2); lens(ax, 0, 0, 2.1, .25, .25); lens(ax, E, 0, 1.15, .22, .22)
    for y in (1.2, 0, -1.0): ray(ax, (-3.0, y + 3.0 * al), (0, y), RED, 1.7); L(ax, (0, y), q, c=RED, lw=1.7); s = (q[1] - y) / fo; ye = q[1] + s * fe; L(ax, q, (E, ye), c=RED, lw=1.7); b = -q[1] / fe; ray(ax, (E, ye), (E + 2.3, ye + 2.3 * b), RED, 1.7, .7)
    V(ax, (fo, 0), q, GREEN, 2.8); L(ax, q, (E, 0), c=BLUE, ls="--", lw=1.3); L(ax, q, q - 2.6 * unit(np.array([E, 0]) - q), c=BLUE, ls="--", lw=1.3); T(ax, 3.9, -2.45, "final image at infinity", BLUE, 10.5); T(ax, fo + .1, .3, "A", GREEN); T(ax, fo + .1, q[1] - .32, "B", GREEN); ang(ax, (0, 0), 2.2, 180 - deg(np.arctan(al)), 180, "α", 1.15); ang(ax, (E, 0), 1.0, 180, 180 + deg(np.arctan(-q[1] / fe)), "β", 1.35); T(ax, 0, 2.5, "objective"); T(ax, E, 1.5, "eye lens"); dim(ax, (0, 1.35), (fo, 1.35), r"$f_o$"); dim(ax, (fo, 1.35), (E, 1.35), r"$f_e$") if False else dim(ax, (fo, .85), (E, .85), r"$f_e$"); T(ax, -.6, .4, r"$P_o$", fs=11.5); T(ax, E + .5, .32, r"$P_e$", fs=11.5); return save(fig, path)


ALL = dict(signs=signs, mirrors=mirrors, concave=concave, sphab=sphab, parab=parab, depth=depth, tirf=tirf, fibre=fibre, prisms=prisms, beaker=beaker, types=types, single=single, maker=maker, bubble=bubble, disper=disper, prism1=prism1, prism2=prism2, devcurve=devcurve, mirage=mirage, rainbow=rainbow, bow=bow, chroma=chroma, sphlens=sphlens, visual=visual, micro=micro, scope=scope)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
