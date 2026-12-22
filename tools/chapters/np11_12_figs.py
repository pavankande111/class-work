"""Diagrams for Notes - Physics XI, Ch 12 Magnetism."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np11_10_figs import trace, field
W = 7.2


def tr(ax, Q, p, box, inside, c=BLUE, lw=1.3, at=.5, stop=.1, sgn=1):
    """field line from p, hidden where inside(x, y)"""
    P = trace(p, Q, box, sgn, h=.02, stop=stop); P = P if sgn > 0 else P[::-1]; m = np.array([inside(*v) for v in P]); X = np.where(m, np.nan, P[:, 0]); Y = np.where(m, np.nan, P[:, 1]); ax.plot(X, Y, color=c, lw=lw, zorder=2); o = np.where(~m)[0]
    if len(o) > 30:
        for a in (at if isinstance(at, tuple) else (at,)): i = o[int(a * (len(o) - 3))]; V(ax, tuple(P[i]), tuple(P[min(i + 2, len(P) - 1)]), c, lw, ms=11)


def cut(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.0, 4.3)); magnet(ax, .6, 2.6, 4.4, .9, ("S", "N")); T(ax, 2.8, 4.0, "bar magnet: pole strength $q_m$, length 2l", fs=10); V(ax, (2.8, 2.45), (2.8, 1.65), GREY, 1.8); magnet(ax, .2, .6, 2.2, .9, ("S", "N")); magnet(ax, 3.2, .6, 2.2, .9, ("S", "N")); T(ax, 2.8, 0, "(a) cut across the length", fs=10.5); T(ax, 2.8, -.6, r"each: $q_m$, length l,  m/2", GREY, 10)
    magnet(ax, 8.6, 2.6, 4.4, .9, ("S", "N")); L(ax, (8.3, 3.05), (13.3, 3.05), ls="--", c=GREEN, lw=1.8, z=7); V(ax, (10.8, 2.45), (10.8, 1.75), GREY, 1.8); magnet(ax, 8.6, 1.15, 4.4, .45, ("S", "N"), fs=10); magnet(ax, 8.6, .45, 4.4, .45, ("S", "N"), fs=10); T(ax, 10.8, 0, "(b) cut along the length", fs=10.5); T(ax, 10.8, -.6, r"each: $q_m/2$, length 2l,  m/2", GREY, 10); return save(fig, path)


def lines3(path):
    fig, axs = plt.subplots(1, 3, figsize=(W, 4.3)); fig.subplots_adjust(0, 0, 1, 1, .02, 0); bx = (-2.6, 2.6, -3.2, 3.2)
    for ax in axs: ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-2.7, 2.7); ax.set_ylim(-4.4, 3.5)
    a, b, c = axs; l = 1.25; Q = [(0, l, 1), (0, -l, -1)]; body = lambda x, y: abs(x) < .38 and abs(y) < 1.5; dg = (12, 32, 55, 80, 105, 130)
    for ax in (a, b):
        for t in dg:
            for s in (1, -1): tr(ax, Q, pt((0, l), .12, 90 - s * t), bx, body, at=(.5,) if t > 50 else (.2,))
        for s in (12, 32):
            for k in (1, -1): tr(ax, Q, pt((0, -l), .12, -90 + k * s), bx, body, at=(.8,), sgn=-1)
    a.add_patch(Rectangle((-.38, 0), .76, 1.5, fc="#E06666", ec=INK, zorder=3)); a.add_patch(Rectangle((-.38, -1.5), .76, 1.5, fc="#6FA8DC", ec=INK, zorder=3)); T(a, 0, 1.15, "N", "white", 12); T(a, 0, -1.15, "S", "white", 12)
    for x in (-.2, .2): V(a, (x, -.75), (x, .75), "white", 1.6, ms=11)
    for y in np.linspace(-1.35, 1.35, 10): b.add_patch(Arc((0, y), .84, .26, theta1=170, theta2=370, color=ORANGE, lw=2.2, zorder=4)); b.add_patch(Arc((0, y), .84, .26, theta1=10, theta2=170, color="#E7B48A", lw=1.4, zorder=2))
    [V(b, (x, -1.3), (x, 1.3), BLUE, 1.3, ms=11, z=3) for x in (-.18, .18)]; T(b, .72, .95, "N", RED, bg="white"); T(b, .75, -1.05, "S", BLUE, bg="white"); L(b, (.4, -1.4), (1.3, -2.6), c=ORANGE, lw=2); V(b, (1.3, -2.6), (.85, -2.0), ORANGE, 2, ms=12); T(b, 1.5, -2.75, "I", ORANGE)
    for t in dg + (155,):
        for s in (1, -1): tr(c, Q, pt((0, l), .2, 90 - s * t), bx, lambda x, y: False, RED, at=(.5,) if t > 50 else (.3,), stop=.2)
    for s in (12, 32):
        for k in (1, -1): tr(c, Q, pt((0, -l), .2, -90 + k * s), bx, lambda x, y: False, RED, at=(.7,), sgn=-1, stop=.2)
    circ(c, (0, l), .2, fc=RED, ec=RED, z=5); circ(c, (0, -l), .2, fc=BLUE, ec=BLUE, z=5); T(c, 0, l, "+", "white"); T(c, 0, -l, "–", "white")
    for ax, e in ((a, (0, 1.6)), (b, (0, 1.6)), (c, (0, l))): ax.add_patch(Ellipse(e, 1.9, 1.35 if ax is not c else 1.2, fc="none", ec=GREEN, lw=1.8, ls="--", zorder=6)); T(ax, 1.25, e[1] + .55, "(ii)", GREEN, 10, bg="white"); ax.add_patch(Ellipse((-1.55, -1.7), .8, .6, fc="none", ec=PURPLE, lw=1.8, ls="--", zorder=6)); T(ax, -2.25, -2.1, "(i)", PURPLE, 10, bg="white")
    for ax, s in ((a, "(a) bar magnet:\nclosed loops"), (b, "(b) solenoid:\nclosed loops"), (c, "(c) electric dipole:\nlines start on +, end on –")): T(ax, 0, -3.9, s, fs=10)
    return save(fig, path)


def bar(path):
    fig, ax = canvas(7.0, None, (-1.0, 11.6), (-1.8, 4.3)); magnet(ax, 1.4, .6, 7.2, 1.4, ("S", "N"), fs=1); dot(ax, (2.0, 1.3), (8.0, 1.3), c="white", r=7, z=8); T(ax, 2.0, 1.72, "S", "white", 13, zorder=8); T(ax, 8.0, 1.72, "N", "white", 13, zorder=8); L(ax, (-.6, 1.3), (10.4, 1.3), ls="--", lw=1.5, z=7); T(ax, 11.0, 1.3, "axis"); L(ax, (5, -.9), (5, 3.6), ls="--", lw=1.5, z=7); T(ax, 5, 3.95, "equator"); dim(ax, (1.4, 2.5), (8.6, 2.5), "geometric length", off=(1.4, 0)); dim(ax, (2.0, .1), (8.0, .1), "magnetic length 2l", off=(1.4, 0)); dot(ax, (5, 1.3), c="white", r=5, z=8); T(ax, 5.3, .92, "O", "white", 11, zorder=8); T(ax, 2.0, -.45, r"$-q_m$", BLUE, 13); T(ax, 8.0, -.45, r"$+q_m$", RED, 13); V(ax, (3.8, -1.3), (6.2, -1.3), GREEN, 2.8); T(ax, 6.65, -1.3, r"$\vec{m}$", GREEN, 14); T(ax, 9.2, -1.3, "S to N inside the magnet", GREEN, 10); return save(fig, path)


def axeq(path):
    fig, ax = canvas(W, None, (0, 14.6), (-1.7, 5.0)); magnet(ax, .4, 1.4, 2.8, .8, ("S", "N")); dot(ax, (1.8, 1.8), r=5, z=8); dot(ax, (5.6, 1.8)); L(ax, (3.2, 1.8), (5.6, 1.8), ls="--", c=GREY); V(ax, (5.6, 1.8), (7.4, 1.8), RED, 3); T(ax, 5.55, 2.2, "P"); T(ax, 6.7, 2.35, r"$\vec{B}_a$", RED, 14); T(ax, 1.8, 1.15, "O"); dim(ax, (1.8, .7), (5.6, .7), "r"); V(ax, (1.0, 2.75), (2.6, 2.75), GREEN, 2.6); T(ax, 2.95, 2.8, r"$\vec{m}$", GREEN, 14); T(ax, 4.6, -.4, r"$B_a = \frac{\mu_0}{4\pi}\,\frac{2m}{r^3}$   along $\vec{m}$", RED, 13); T(ax, 4, -1.3, "(a) On the axis", fs=10.5)
    magnet(ax, 9.7, .9, 2.8, .8, ("S", "N")); O = (11.1, 1.3); P = (11.1, 4.2); dot(ax, O, z=8); L(ax, O, P, c=GREY, ls="--"); [L(ax, (x, 1.3), P, c=GREY, ls=":", lw=1.2) for x in (9.95, 12.25)]; dot(ax, P); T(ax, 11.4, 4.35, "P"); V(ax, P, (9.5, 4.2), RED, 3); T(ax, 9.9, 4.65, r"$\vec{B}_{eq}$", RED, 14); T(ax, 10.95, 2.9, "r", bg="white"); V(ax, (12.9, 1.3), (14.0, 1.3), GREEN, 2.6); T(ax, 14.3, 1.35, r"$\vec{m}$", GREEN, 14); T(ax, 11.1, -.4, r"$B_{eq} = \frac{\mu_0}{4\pi}\,\frac{m}{r^3}$   opposite to $\vec{m}$", RED, 13); T(ax, 11.1, -1.3, "(b) On the equator", fs=10.5); return save(fig, path)


def arbit(path):
    fig, ax = canvas(6.8, None, (-2.6, 9.4), (-2.2, 6.4)); th = np.radians(38); u = np.array([np.cos(th), np.sin(th)]); v = np.array([-u[1], u[0]]); O = np.zeros(2); rect(ax, -2.2, -.45, 2.2, .9, fc="#6FA8DC"); rect(ax, 0, -.45, 2.2, .9, fc="#E06666"); T(ax, -1.8, 0, "S", "white", 12, zorder=8); T(ax, 1.95, -.23, "N", "white", 12, zorder=8); dot(ax, O, z=8); T(ax, -.25, -.75, "O"); m = 3.6; V(ax, O, (m, 0), GREEN, 3, z=7); T(ax, 4.0, 0, r"$\vec{m}$", GREEN, 15); a = m * np.cos(th) * u; b = -m * np.sin(th) * v; V(ax, O, a, BLUE, 2.4, z=7); V(ax, O, b, ORANGE, 2.4, z=7); L(ax, a, (m, 0), b, ls=":", c=GREY); T(ax, 1.55, 2.05, "m cos θ", BLUE, 11, rot=38); T(ax, .55, -1.75, "m sin θ", ORANGE, 11); ang(ax, O, .95, 0, 38, "θ", 1.3)
    P = 6.4 * u; L(ax, O, P, c=GREY, lw=1.3); T(ax, *(4.4 * u + .35 * v), r"$\vec{r}$", fs=14); dot(ax, P); T(ax, P[0] + .15, P[1] - .5, "P"); k = .62; A = P + k * 2 * m * np.cos(th) * u * .55; Bq = P + k * m * np.sin(th) * v * .55 * 1.0; R = A + Bq - P; V(ax, P, A, BLUE, 2.6); V(ax, P, Bq, ORANGE, 2.6); V(ax, P, R, RED, 3); L(ax, A, R, Bq, ls=":", c=GREY); T(ax, A[0] + .35, A[1] - .1, r"$\vec{B}_a$", BLUE, 14); T(ax, Bq[0] - .45, Bq[1] + .1, r"$\vec{B}_{eq}$", ORANGE, 14); T(ax, R[0], R[1] + .35, r"$\vec{B}$", RED, 15); al = np.degrees(np.arctan(np.tan(th) / 2)); ang(ax, P, 1.1, 38, 38 + al, "α", 1.25); return save(fig, path)


def earth(path):
    fig, ax = canvas(6.4, None, (-5.4, 5.4), (-4.5, 4.7)); R = 1.75; circ(ax, (0, 0), R, fc="#DDEEFB", z=3); tilt = np.radians(15); rot = lambda x, y: (x * np.cos(tilt) - y * np.sin(tilt), x * np.sin(tilt) + y * np.cos(tilt))
    for L0 in (2.3, 3.1, 4.3, 7.5):
        t = np.linspace(.02, np.pi - .02, 600); r = L0 * np.sin(t)**2; k = r > R
        for s in (1, -1):
            x, y = rot(s * r[k] * np.sin(t[k]), r[k] * np.cos(t[k])); g = (np.abs(x) < 4.3) & (np.abs(y) < 3.9); x, y = np.where(g, x, np.nan)[::-1], np.where(g, y, np.nan)[::-1]; ax.plot(x, y, color=BLUE, lw=1.4, zorder=2); idx = np.where(~np.isnan(x))[0]
            for a in ((.5,) if L0 < 5 else (.12, .88)): i = idx[int(a * (len(idx) - 2))]; V(ax, (x[i], y[i]), (x[i + 1], y[i + 1]), BLUE, 1.4, ms=12)
    c = [rot(*p) for p in ((-.25, 0), (.25, 0), (.25, 1.05), (-.25, 1.05))]; poly(ax, c, fc="#6FA8DC", z=4); c = [rot(*p) for p in ((-.25, 0), (.25, 0), (.25, -1.05), (-.25, -1.05))]; poly(ax, c, fc="#E06666", z=4); T(ax, *rot(0, .75), "S", "white"); T(ax, *rot(0, -.75), "N", "white")
    L(ax, (0, -3.6), (0, 3.6), c=GREEN, ls="--", lw=1.6, z=5); L(ax, rot(0, -3.7), rot(0, 3.7), c=RED, ls="--", lw=1.6, z=5); L(ax, rot(-3.7, 0), rot(3.7, 0), c=PURPLE, ls="--", lw=1.6, z=5); T(ax, *rot(-3.95, 0), "A", PURPLE); T(ax, *rot(3.95, 0), "A'", PURPLE); T(ax, .55, 3.75, "geographic\naxis", GREEN, 10, ha="left"); T(ax, -1.2, 3.95, "M", RED); T(ax, 1.25, -3.85, "M'", RED); T(ax, 2.7, -3.85, "magnetic axis", RED, 10); T(ax, 3.8, 1.75, "magnetic\nequator", PURPLE, 10, bg="white"); T(ax, -3.9, 3.2, "S pole of the magnet\nbelow north Canada", BLUE, 9.5, bg="white"); V(ax, (-2.8, 2.7), (-.45, 1.45), GREY, 1.1, ms=9); T(ax, -3.3, -3.8, "N pole of the magnet\nbelow Antarctica", RED, 9.5, bg="white"); V(ax, (-1.6, -3.4), (.2, -1.35), GREY, 1.1, ms=9); return save(fig, path)


def decl(path):
    fig, ax = canvas(W, None, (0, 15), (-1.5, 6.2)); O = np.array([1.2, 4.2]); w, h = 4.6, 4.2; poly(ax, [O, O + (w, 0), O + (w, -h), O + (0, -h)], fc="#E9F2FB"); G = np.array([4.2, 1.15]); poly(ax, [O, O + G, O + G + (0, -h), O + (0, -h)], fc="#FBE9D5", ls="--", lw=1.2, z=1, alpha=.8); L(ax, O, O + G, lw=1.8); V(ax, O, O + (3.0, 0), BLUE, 2.8); T(ax, 3.3, 3.8, r"$B_H$", BLUE, 13); V(ax, O, O + (3.0, -2.2), RED, 3); T(ax, 2.7, 2.7, r"$\vec{B}$", RED, 14); V(ax, O, O + (0, -2.2), GREEN, 2.8); T(ax, .75, 2.2, r"$B_V$", GREEN, 13); L(ax, O + (3, 0), O + (3, -2.2), O + (0, -2.2), ls=":", c=GREY); ang(ax, O, .95, -36, 0, "φ", 1.35, RED); ang(ax, O, 2.3, 0, 15.3, "α", 1.13, PURPLE); T(ax, 2.6, 5.8, "geographic meridian", ORANGE, 10); T(ax, 6.7, 2.3, "magnetic\nmeridian", BLUE, 10); T(ax, 3.5, -.6, "(a) Declination α and dip φ", fs=10.5)
    C = np.array([10.4, 3.6]); L(ax, C, C + (3.6, 0), ls="--", c=GREY); T(ax, 13.7, 4.0, "horizontal", GREY, 10); poly(ax, [(9.4, .1), (11.4, .1), (11.0, .5), (9.8, .5)], fc=GREY); L(ax, (10.4, .5), C, lw=6, c="#9A9A9A", z=3); u = np.array([np.cos(np.radians(-40)), np.sin(np.radians(-40))]); n = np.array([-u[1], u[0]]); poly(ax, [C + .16 * n, C + 2.4 * u, C - .16 * n], fc="#D9534F", z=5); poly(ax, [C + .16 * n, C - 2.4 * u, C - .16 * n], fc="#6FA8DC", z=5); dot(ax, C, c="white", r=5, z=7); T(ax, *(C + 2.65 * u), "N", RED); T(ax, *(C - 2.7 * u), "S", BLUE); t = np.radians(np.linspace(-90, 0, 50)); ax.plot(C[0] + 3.0 * np.cos(t), C[1] + 3.0 * np.sin(t), color=GREY, lw=1.4)
    for d in range(-90, 1, 10): L(ax, pt(C, 3.0, d), pt(C, 3.15, d), c=GREY, lw=1.1)
    ang(ax, C, 1.35, -40, 0, "φ", 1.25, RED); L(ax, C + 2.9 * u, C + 3.9 * u, c=RED, ls="--"); T(ax, 14.0, .7, "direction\nof B", RED, 10); T(ax, 11.2, -.6, "(b) Dip needle, free in a vertical plane", fs=10.5); return save(fig, path)


def dips(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.5, 3.4))
    for x, a, s, w in ((1.6, 0, "magnetic equator", "φ = 0°\nB = $B_H$, $B_V$ = 0"), (5.4, -30, "India (north side)", "φ small\nN pole dips down"), (9.2, -60, "higher latitude", "φ large\n$B_V > B_H$"), (12.8, -90, "pole in north Canada", "φ = 90°\nB = $B_V$, $B_H$ = 0")):
        C = np.array([x, 2.0]); L(ax, C - (1.4, 0), C + (1.4, 0), ls="--", c=GREY, lw=1.2); u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); n = np.array([-u[1], u[0]]) * .13; poly(ax, [C + n, C + 1.15 * u, C - n], fc="#D9534F", z=4); poly(ax, [C + n, C - 1.15 * u, C - n], fc="#6FA8DC", z=4); dot(ax, C, c="white", r=4, z=6)
        if a: ang(ax, C, .65, a, 0, "φ", 1.5, RED, 11)
        T(ax, x, .3, s, fs=10.5); T(ax, x, -.65, w, RED if a in (0, -90) else INK, 10)
    return save(fig, path)


def ex3(path):
    fig, ax = canvas(6.4, None, (-4.6, 5.2), (-4.0, 4.0)); L(ax, (-4, 0), (4, 0), ls=":", c=GREY); L(ax, (0, -3.5), (0, 3.5), ls=":", c=GREY); T(ax, 4.3, 0, "E", GREY); T(ax, -4.3, 0, "W", GREY); T(ax, 0, 3.75, "N", GREY); T(ax, 0, -3.75, "S", GREY); magnet(ax, -.8, -.22, 1.6, .44, ("S", "N"), fs=10); V(ax, (1.4, .5), (2.6, .5), GREEN, 2.6); T(ax, 2.95, .55, r"$\vec{m}$", GREEN, 14); th = 54.74
    for s in (1, -1):
        t = np.linspace(.12, np.pi - .12, 200); r = 4.0 * np.sin(t)**2; x, y = r * np.cos(t), s * r * np.sin(t); g = r > .8; curve(ax, x[g], y[g], "#9DB9D9", 1.3, arrow=.45)
    for a, n in ((180 - th, "P"), (-th, "Q")):
        P = np.array(pt((0, 0), 4 * np.sin(np.radians(th))**2, a)); L(ax, (0, 0), P, c=INK, lw=1.4); dot(ax, P, r=6); V(ax, P + (.0, 0), P + (0, 1.15), RED, 2.8); V(ax, P, P - (0, 1.15), BLUE, 2.8); T(ax, P[0] - .35, P[1] + .15, n) if n == "P" else T(ax, P[0] - .35, P[1] - .1, n); T(ax, P[0] + (-.55 if n == "P" else .55), P[1] + .95, r"$\vec{B}_H$", RED, 13); T(ax, P[0] + (-.95 if n == "P" else 1.05), P[1] - .95, r"$\vec{B}_{magnet}$", BLUE, 13)
    ang(ax, (0, 0), 1.15, 0, 180 - th, "125° 16'", 1.65, PURPLE, 10); ang(ax, (0, 0), 1.0, -th, 0, "54° 44'", 1.75, PURPLE, 10); return save(fig, path)


def exer(path):
    fig, axs = plt.subplots(1, 2, figsize=(W, 3.4), gridspec_kw=dict(width_ratios=(1, 1.5))); fig.subplots_adjust(0, 0, 1, 1, .02, 0); a, b = axs
    for ax, x, y in ((a, 2.7, (-3.4, 2.7)), (b, 4.05, (-3.4, 2.7))): ax.axis("off"); ax.set_aspect("equal"); ax.set_xlim(-x, x); ax.set_ylim(*y)
    circ(a, (0, 0), 2.2, fc="#6FA8DC"); circ(a, (0, 0), 1.65, fc="white"); circ(a, (0, 0), .55, fc="#E06666"); T(a, 0, 0, "N", "white", 14); T(a, 0, 1.92, "S", "white", 12); T(a, 0, -1.92, "S", "white", 12); [ray(a, pt((0, 0), .55, t), pt((0, 0), 1.65, t), GREEN, 1.6) for t in range(0, 360, 30)]; T(a, 0, -2.95, "(a) radial lines in the gap", fs=10)
    Q = [(-2.0, 0, -1), (2.0, 0, -1)]
    for q_, s in ((-2.0, 1), (2.0, -1)):
        for t in np.arange(0, 360, 22.5) + 11.25: tr(b, Q, pt((q_, 0), .95, t), (-3.95, 3.95, -2.4, 2.5), lambda x, y: False, GREEN, sgn=-1, at=.55, stop=.3)
        circ(b, (q_, 0), .95, fc="#6FA8DC", z=4); circ(b, (q_, 0), .68, fc="white", z=4); circ(b, (q_, 0), .28, fc="#E06666", z=5); T(b, q_, 0, "N", "white", 9); T(b, q_, .82, "S", "white", 9)
    dot(b, (0, 0), c=RED, r=7); T(b, 0, -2.95, "(b) between two S rims: repulsion;\nneutral point (red) midway", fs=10); return save(fig, path)


def facing(path):
    fig, ax = canvas(W, None, (-7, 7), (-4.0, 3.5)); Q = [(-1.9, 0, 1), (1.9, 0, 1), (-5.1, 0, -1), (5.1, 0, -1)]; body = lambda x, y: abs(y) < .4 and 1.6 < abs(x) < 5.4; bx = (-6.9, 6.9, -3.1, 3.3)
    for s in (-1, 1):
        for t in (8, 30, 55, 80, 105, 130, 155): [tr(ax, Q, pt((s * 1.9, 0), .15, a), bx, body, at=.4) for a in ((t, -t) if s < 0 else (180 - t, 180 + t))]
        for t in (15, 50): [tr(ax, Q, pt((s * 5.1, 0), .15, a), bx, body, at=.6, sgn=-1) for a in ((180 - t, 180 + t) if s < 0 else (t, -t))]
    magnet(ax, -5.4, -.4, 3.8, .8, ("S", "N")); magnet(ax, 1.6, -.4, 3.8, .8, ("N", "S")); ax.plot(0, 0, "x", color=RED, ms=12, mew=3, zorder=7); T(ax, 0, -3.65, "× : neutral point, midway between the two equal N poles", RED, 10.5); return save(fig, path)


ALL = dict(cut=cut, lines3=lines3, bar=bar, axeq=axeq, arbit=arbit, earth=earth, decl=decl, dips=dips, ex3=ex3, exer=exer, facing=facing)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
