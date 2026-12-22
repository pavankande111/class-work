"""Diagrams for Notes - Physics XII, Ch 7 Wave Optics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from opt import *
W, PI = 7.2, np.pi
_ang = ang
def ang(ax, c, r, a1, a2, s="", k=0, **kw): _ang(ax, c, r, a1, a2, s, (k or r) / r, **kw)   # k = distance of the label from c
def dash(ax, *p, c=GREY, lw=1.0, z=1): L(ax, *p, c=c, ls="--", lw=lw, z=z)
def pl(ax, x, y, c=BLUE, lw=2.2, ls="-", z=3): ax.plot(x, y, color=c, lw=lw, ls=ls, zorder=z)
def arc(ax, c, r, a1, a2, col=BLUE, lw=1.5, ls="-", z=2): t = np.radians(np.linspace(a1, a2, 80)); pl(ax, c[0] + r * np.cos(t), c[1] + r * np.sin(t), col, lw, ls, z)
def mid(ax, p, q, c=RED, at=.55, lw=1.8): p, q = np.array(p, float), np.array(q, float); ray(ax, tuple(p), tuple(q), c=c, lw=lw, at=at)
_t = np.linspace(0, PI, 400)
def J1(x): x = np.asarray(x, float); return np.trapezoid(np.cos(_t - x[..., None] * np.sin(_t)), _t, axis=-1) / PI
_r = np.linspace(1e-6, 40, 2000); _a = (2 * J1(_r) / _r)**2
def airy(r): return np.interp(np.abs(r), _r, _a)
def img(ax, Z, x0, x1, y0, y1, cmap="gray"): xl, yl = ax.get_xlim(), ax.get_ylim(); ax.imshow(Z, extent=(x0, x1, y0, y1), cmap=cmap, origin="lower", zorder=2, vmin=0, vmax=1, interpolation="bilinear"); ax.set_xlim(xl); ax.set_ylim(yl)


def wavefronts(path):
    fig, ax = canvas(W, None, (0, 16.4), (-2.9, 2.7)); O = (2.4, 0)
    for r in (.6, 1.1, 1.6): circ(ax, O, r, fc="none", ec=BLUE, lw=1.8)
    for a in range(0, 360, 45): V(ax, O, (O[0] + 2.15 * np.cos(np.radians(a)), 2.15 * np.sin(np.radians(a))), RED, 1.5, ms=9)
    dot(ax, O); T(ax, 2.0, -.28, "O", bg="white", fs=10); T(ax, 2.4, -2.6, "(a) spherical (diverging)", fs=10)
    for k in range(3): poly(ax, [(6.0 + 1.1 * k, -1.5), (6.9 + 1.1 * k, -.8), (6.9 + 1.1 * k, 1.7), (6.0 + 1.1 * k, 1.0)], fc=LB, ec=BLUE, lw=1.6, z=3 + k)
    for y in (-.7, .1, .9): L(ax, (5.2, y), (6.4, y), c=RED, lw=1.5); V(ax, (8.6, y), (10.2, y), RED, 1.5, ms=9, z=8)
    T(ax, 7.6, -2.6, "(b) plane (parallel beam)", fs=10); lens(ax, 12.0, 0, 1.5, .22, .22)
    for y in (-1.1, 0, 1.1): L(ax, (10.9, y), (12, y), c=RED, lw=1.5); mid(ax, (12, y), (15.6, 0), lw=1.5, at=.75)
    for r in (2.8, 2.0, 1.2): arc(ax, (15.6, 0), r, 180 - 17, 180 + 17, lw=1.8)
    dot(ax, (15.6, 0)); T(ax, 15.7, -.4, "F", fs=11); T(ax, 13.5, -2.6, "(c) spherical (converging)", fs=10); return save(fig, path)


def huygens(path):
    fig, ax = canvas(W, None, (0, 15.4), (-3.8, 3.0)); x = 2.6; R = .9; L(ax, (x, -2.4), (x, 2.4), c=BLUE, lw=2.4); L(ax, (x + R, -2.4), (x + R, 2.4), c=RED, lw=2.4)
    for y in np.linspace(-2, 2, 6): dot(ax, (x, y), r=4.5); arc(ax, (x, y), R, -90, 90, GREEN, 1.3)
    for y in (-1.6, 0, 1.6): V(ax, (x + R + .1, y), (x + R + 1.3, y), INK, 1.6, ms=10)
    for a, y in (("B", 2.7), ("A", -2.7)): T(ax, x, y, a); T(ax, x + R, y, a + "′")
    dim(ax, (x, -3.0), (x + R, -3.0), "", bg=None); T(ax, x + 1.5, -3.0, "vT", fs=11); T(ax, 1.2, 1.9, "wavefront\nat t = 0", BLUE, 10); T(ax, 5.0, 2.3, "wavefront\nafter time T", RED, 10); T(ax, 5.3, -.75, "secondary\nwavelets", GREEN, 10); T(ax, 3.0, -3.45, "(a) plane wavefront", fs=10.5) if 0 else None
    c = (10.6, -2.0); r = 2.7; arc(ax, c, r, 20, 160, BLUE, 2.4); arc(ax, c, r + R, 20, 160, RED, 2.4); dot(ax, c); T(ax, c[0], c[1] - .4, "source O", fs=10)
    for a in np.linspace(26, 154, 9): t = np.radians(a); p = (c[0] + r * np.cos(t), c[1] + r * np.sin(t)); dot(ax, p, r=4.5); arc(ax, p, R, a - 90, a + 90, GREEN, 1.3)
    for a in (55, 90, 125): t = np.radians(a); V(ax, (c[0] + .3 * np.cos(t), c[1] + .3 * np.sin(t)), (c[0] + 2.2 * np.cos(t), c[1] + 2.2 * np.sin(t)), INK, 1.6, ms=10)
    for a, s in ((14, "B"), (166, "A")): t = np.radians(a); T(ax, c[0] + r * np.cos(t), c[1] + r * np.sin(t), s); T(ax, c[0] + (r + R) * np.cos(t), c[1] + (r + R) * np.sin(t), s + "′")
    T(ax, 13.9, 1.6, "after\ntime T", RED, 10); T(ax, 2.9, -3.5, "(a) plane wavefront", fs=10.5); T(ax, 10.6, -3.5, "(b) spherical wavefront", fs=10.5); return save(fig, path)


def hw(ax, i, r, up):
    """common geometry: A at the origin, C on the surface; returns B, E, C"""
    c = 6.0; i, r = np.radians(i), np.radians(r); d = np.array([np.sin(i), -np.cos(i)]); C = np.array([c, 0]); B = C - c * np.sin(i) * d; e = np.array([np.sin(r), np.cos(r) if up else -np.cos(r)]); return d, B, c * np.sin(r) * e, C, e
def reflect(path):
    fig, ax = canvas(6.2, None, (-3.6, 9.6), (-1.0, 5.4)); i = 38; d, B, E, C, e = hw(ax, i, i, True); hatch(ax, (-3.0, 0), (8.6, 0), -1, 30, .25); A = np.array([0, 0.])
    mid(ax, A - 4.6 * d, A); mid(ax, B - 1.6 * d, B, at=.5); mid(ax, B, C, at=.5); L(ax, A, B, c=BLUE, lw=2.6); mid(ax, A, E, GREEN); mid(ax, E, E + 1.7 * e, GREEN); mid(ax, C, C + 3.4 * e, GREEN); L(ax, C, E, c=PURPLE, lw=2.6); arc(ax, A, np.hypot(*E), 12, 100, GREY, 1.3, "--"); dash(ax, A, (0, 4.6), c=INK)
    for q in (.3, .6): P = A + q * C; arc(ax, P, (1 - q) * np.hypot(*E), 12, 105, GREY, 1, "--")
    ang(ax, A, 1.3, 90, 90 + i, "i", 1.7); ang(ax, A, 1.0, 90 - i, 90, "r", 1.4); ang(ax, A, 1.5, 0, i, "i", 1.85, col=BLUE); ang(ax, C, 1.5, 180 - i, 180, "r", 1.85, col=PURPLE)
    for p, s in ((A + (-.2, -.5), "A"), (B + (.35, .2), "B"), (C + (.1, -.5), "C"), (E + (-.42, .3), "E"), ((-.3, 4.7), "P"), (A - 4.75 * d, "R"), (B - 1.85 * d, "Q"), (C + 3.65 * e, "F"), ((-3.3, .2), "M"), ((8.9, .2), "N")): T(ax, *p, s, fs=11)
    T(ax, 1.55, 1.75, "", fs=9); T(ax, 7.9, 3.9, "" , fs=9); T(ax, -2.6, 1.6, "AB: incident\nwavefront", BLUE, 9.8); T(ax, 8.0, 1.0, "EC: reflected\nwavefront", PURPLE, 9.8); T(ax, 5.55, 1.75, "vT", RED, 11, bg="white"); T(ax, 1.35, 2.35, "vT", GREEN, 11, bg="white") if 0 else None; return save(fig, path)


def refract(path):
    fig, ax = canvas(6.2, None, (-4.0, 9.4), (-4.3, 4.9)); i = 48; r = np.degrees(np.arcsin(np.sin(np.radians(i)) / 1.6)); d, B, E, C, e = hw(ax, i, r, False); rect(ax, -3.6, -3.9, 12.6, 3.9, fc="#D6E9F8", ec="none", z=0); L(ax, (-3.6, 0), (9.0, 0), lw=2.2); A = np.array([0, 0.])
    mid(ax, A - 4.2 * d, A); mid(ax, B - 1.6 * d, B, at=.5); mid(ax, B, C, at=.5); L(ax, A, B, c=BLUE, lw=2.6); mid(ax, A, E, GREEN); mid(ax, E, E + 1.2 * e, GREEN); mid(ax, C, C + 3.8 * e, GREEN); L(ax, C, E, c=PURPLE, lw=2.6); arc(ax, A, np.hypot(*E), -110, -15, GREY, 1.3, "--"); dash(ax, (0, 4.2), (0, -3.6), c=INK)
    for q in (.35, .65): P = A + q * C; arc(ax, P, (1 - q) * np.hypot(*E), -110, -15, GREY, 1, "--")
    ang(ax, A, 1.3, 90, 90 + i, "i", 1.7); ang(ax, A, 1.3, -90, -90 + r, "r", 1.7); ang(ax, A, 1.3, 0, i, "i", 1.65, col=BLUE); ang(ax, C, 1.8, 180, 180 + r, "r", 2.15, col=PURPLE)
    for p, s in ((A + (-.35, -.4), "A"), (B + (.4, .15), "B"), (C + (.35, .35), "C"), (E + (.05, -.5), "E"), ((-.35, 4.3), "P"), ((-.4, -3.6), "P′"), (A - 4.4 * d, "A′"), (B - 1.85 * d, "B′"), ((-3.3, .3), "M"), ((8.7, .3), "N")): T(ax, *p, s, fs=11)
    T(ax, -2.3, .85, "medium 1", fs=9.5); T(ax, -2.3, -.6, "medium 2 (denser)", fs=9.5); T(ax, *(B + C) / 2 + np.array((.75, .3)), "$v_1T$", RED, 12); T(ax, 1.75, -1.3, "$v_2T$", GREEN, 12); T(ax, 7.4, 3.2, "AB: incident\nwavefront", BLUE, 9.8); T(ax, 4.4, -2.7, "CE: refracted\nwavefront", PURPLE, 9.8); return save(fig, path)


def wlen(path):
    fig, ax = canvas(W, None, (0, 15.8), (-3.9, 3.6)); rect(ax, .6, -3.0, 5.6, 3.0, fc="#D6E9F8", ec="none", z=0); L(ax, (.3, 0), (6.5, 0), lw=2.2)
    for x in (2.2, 3.4, 4.6): V(ax, (x, 3.1), (x, -2.8), RED, 1.5, ms=10)
    for k in range(3): L(ax, (1.2, .7 + .85 * k), (5.6, .7 + .85 * k), c=BLUE, lw=2.4); L(ax, (1.2, -.45 - .55 * k), (5.6, -.45 - .55 * k), c=PURPLE, lw=2.4)
    dim(ax, (6.1, .7), (6.1, 1.55), "", bg=None); T(ax, 6.6, 1.12, "$\\lambda_1$", fs=13); dim(ax, (6.1, -.45), (6.1, -1.0), "", bg=None); T(ax, 6.6, -.72, "$\\lambda_2$", fs=13); T(ax, .4, .35, "P", fs=10.5); T(ax, 6.5, .35, "Q", fs=10.5); T(ax, 1.5, 3.2, "rarer", fs=10); T(ax, 1.4, -2.6, "denser", fs=10); T(ax, 3.4, -3.6, "(a) normal incidence", fs=10.5)
    x0 = 11.6; rect(ax, 8.2, -3.0, 7.0, 3.0, fc="#D6E9F8", ec="none", z=0); L(ax, (8.0, 0), (15.4, 0), lw=2.2); i = 40; mu = 1.55; r = np.degrees(np.arcsin(np.sin(np.radians(i)) / mu)); d = np.array([np.sin(np.radians(i)), -np.cos(np.radians(i))]); e = np.array([np.sin(np.radians(r)), -np.cos(np.radians(r))]); lam = .9; s = lam / np.sin(np.radians(i)); xs = [x0 + s * (k - 1) for k in range(-1, 4)]
    for x in (xs[1] - .1, xs[3] + .1): mid(ax, np.array((x, 0)) - 3.6 * d, (x, 0), lw=1.5, at=.35); mid(ax, (x, 0), np.array((x, 0)) + 2.9 * e, lw=1.5, at=.8)
    n1 = np.array([np.cos(np.radians(i)), np.sin(np.radians(i))]); n2 = np.array([np.cos(np.radians(r)), np.sin(np.radians(r))])
    for x in (xs[0], xs[1], xs[2]): p = np.array((x, 0.)); L(ax, p + .15 * n1 * 0, p + 2.6 * n1, c=BLUE, lw=2.2)
    for x in (xs[2], xs[3], xs[4]): p = np.array((x, 0.)); L(ax, p, p - 3.0 * n2, c=PURPLE, lw=2.2)
    dash(ax, (xs[3] + .1, 1.6), (xs[3] + .1, -1.6)); T(ax, 8.3, .35, "P", fs=10.5); T(ax, 15.2, .35, "Q", fs=10.5); T(ax, 11.7, -3.6, "(b) oblique incidence", fs=10.5); T(ax, 9.1, 2.3, "wavefronts\nfar apart", BLUE, 9.5) if 0 else None; return save(fig, path)


def star(ax, x, y, r=.8, c=BLUE, n=4):
    for k in range(n): a = PI * k / n; V(ax, (x - r * np.cos(a), y - r * np.sin(a)), (x + r * np.cos(a), y + r * np.sin(a)), c, 1.6, style="<|-|>", ms=8)
def polaroid(ax, x, y, h, w=.55, a=90, s=""):
    ell(ax, (x, y), 2 * w, 2 * h, fc="#C9CBE8", ec=INK); t = np.radians(a)
    for k in np.linspace(-.7, .7, 5): 
        if a == 90: q = h * np.sqrt(1 - k * k) * .93; L(ax, (x + k * w, y - q), (x + k * w, y + q), c=PURPLE, lw=1.1, z=4)
        else: L(ax, (x - w * .75, y + k * h * .8 - .5), (x + w * .75, y + k * h * .8 + .5), c=PURPLE, lw=1.1, z=4)
    T(ax, x, y - h - .4, s, fs=10)
def unpol(path):
    fig, ax = canvas(5.6, None, (0, 11.2), (-1.9, 1.7)); star(ax, 2.6, .2, 1.2, n=6); dot(ax, (2.6, .2)); T(ax, 2.6, -1.5, "(a) unpolarized light", fs=10.5); V(ax, (7.2, .2), (9.6, .2), BLUE, 2.2, style="<|-|>"); dot(ax, (8.4, .2)); T(ax, 8.4, -1.5, "(b) plane polarized light", fs=10.5); T(ax, 9.9, .55, "$\\vec{E}$", BLUE, 13); T(ax, 4.15, .55, "$\\vec{E}$", BLUE, 13); return save(fig, path)
def polar(path):
    fig, ax = canvas(W, None, (0, 15.6), (-2.7, 2.6)); circ(ax, (1.2, .1), .55, fc="#FFE9A3", ec=INK, lw=1.6); rect(ax, .95, -.85, .5, .5, fc=LGR); T(ax, 1.2, -1.3, "source", fs=10); L(ax, (1.8, .1), (14.4, .1), c=ORANGE, lw=1.4, z=1); V(ax, (14.2, .1), (15.0, .1), ORANGE, 1.6); star(ax, 3.4, .1, .85); T(ax, 3.4, 1.6, "unpolarized\n$I_0$", fs=10.5); polaroid(ax, 5.8, .1, 1.5, s="polarizer"); V(ax, (5.8, 1.6), (5.8, 2.4), RED, 1.6, ms=9); T(ax, 7.4, 2.2, "polarizing axis", RED, 9.8); V(ax, (8.0, -.8), (8.0, 1.0), BLUE, 2.2, style="<|-|>"); T(ax, 8.6, -1.5, "polarized\n$I_0/2$", fs=10.5); 
    poly(ax, [(10.2, -1.5), (12.6, -1.5), (12.6, 1.7), (10.2, 1.7)], fc="#E3EEFB", ec=BLUE, lw=1.4, z=0); x = np.linspace(10.2, 12.6, 80); pl(ax, x, .1 + 1.1 * np.sin(2 * PI * (x - 10.2) / 1.2), BLUE, 2); poly(ax, [(10.0, -.35), (12.2, -.35), (13.0, .45), (10.8, .45)], fc="#F7D9A8", ec=ORANGE, lw=1.3, z=1, ls="--"); T(ax, 11.4, 2.1, "plane of vibration ABCD", BLUE, 9.8); T(ax, 11.6, -2.0, "plane of polarization\n(perpendicular to it)", ORANGE, 9.8); return save(fig, path)
def malus(path):
    fig, ax = canvas(W, None, (0, 15.8), (-2.6, 2.4)); L(ax, (.6, 0), (15.2, 0), c=ORANGE, lw=1.4, z=1); V(ax, (14.8, 0), (15.5, 0), ORANGE, 1.6); star(ax, 1.5, 0, .85); T(ax, 1.5, -1.5, "$I_0$", fs=13)
    circ(ax, (4.3, 0), 1.45, fc="#DADCF0", ec=INK, lw=1.8, z=2); V(ax, (4.3, -1.25), (4.3, 1.25), RED, 2, style="<|-|>", z=5); T(ax, 4.3, -2.0, "first polarizer", fs=10); V(ax, (7.0, -.9), (7.0, .9), BLUE, 2.4, style="<|-|>"); T(ax, 7.0, 1.3, "$E_{10}$", BLUE, 12); T(ax, 7.0, -1.5, "$I_1=I_0/2$", fs=12); c = np.array((9.9, 0)); circ(ax, c, 1.45, fc="#DADCF0", ec=INK, lw=1.8, z=2); th = 35; u = np.array((np.sin(np.radians(th)), np.cos(np.radians(th)))); V(ax, c - 1.25 * u, c + 1.25 * u, RED, 2, style="<|-|>", z=5); dash(ax, (9.9, -1.4), (9.9, 1.9), c=INK, z=6); ang(ax, c, .75, 90 - th, 90, "θ", 1.02, col=INK); T(ax, 9.9, -2.0, "second polarizer", fs=10); q = np.array((12.9, 0)); a = .9 * np.cos(np.radians(th)); V(ax, q - a * u, q + a * u, BLUE, 2.4, style="<|-|>"); T(ax, 13.4, 1.3, "$E_{10}\\cos\\theta$", BLUE, 12); T(ax, 13.1, -1.5, "$I_2=I_1\\cos^2\\theta$", fs=12); T(ax, 4.3, 1.85, "axis", RED, 9.8); T(ax, 11.15, 1.75, "axis", RED, 9.8); return save(fig, path)


def pol(ax, p, q, arrows=True, dots=True, n=5, c=RED):
    p, q = np.array(p, float), np.array(q, float); u = unit(q - p); w = np.array((-u[1], u[0]))
    for k in np.linspace(.15, .82, n):
        m = p + k * (q - p)
        if arrows: V(ax, m - .28 * w, m + .28 * w, BLUE, 1.3, style="<|-|>", ms=6)
        if dots: dot(ax, m + (.1 * (q - p) / n if arrows else 0), c=INK, r=4)
def brewster(path):
    fig, ax = canvas(W, None, (0, 16.0), (-3.7, 3.6)); O = np.array((4.2, 0)); rect(ax, .6, -3.0, 7.2, 3.0, fc="#D9DDE3", ec="none", z=0); L(ax, (.6, 0), (7.8, 0), lw=2); tb = np.degrees(np.arctan(1.5)); a, b = np.radians(tb), np.radians(90 - tb); P = O - 3.7 * np.array((np.sin(a), -np.cos(a))); Q = O + 3.7 * np.array((np.sin(a), np.cos(a))); R = O + 3.3 * np.array((np.sin(b), -np.cos(b))); dash(ax, (4.2, 3.0), (4.2, -2.6), c=INK)
    mid(ax, P, O, at=.95); mid(ax, O, Q, at=.97); mid(ax, O, R, at=.97); pol(ax, P, O); pol(ax, O, Q, arrows=False); pol(ax, O, R, n=4); ang(ax, O, 1.0, 90, 90 + tb, "$\\theta_B$", 1.45); ang(ax, O, 1.0, 90 - tb, 90, "$\\theta_B$", 1.45); ang(ax, O, 1.0, -90, -90 + 90 - tb, "$\\theta_r$", 1.5); ang(ax, O, .5, 270 + 90 - tb, 360 + 90 - tb, "", .5, col=GREEN); T(ax, 5.5, -.35, "90°", GREEN, 10); T(ax, 1.5, 2.95, "unpolarized", fs=9.8); T(ax, 6.9, 2.95, "reflected: plane\npolarized", fs=9.8); T(ax, 2.3, -2.3, "refracted: partly\npolarized", fs=9.8); T(ax, 1.3, .3, "$n_1$", fs=12); T(ax, 1.3, -.4, "$n_2$", fs=12); T(ax, 4.2, -3.4, "(a) reflection at Brewster’s angle", fs=10.5)
    M = np.array((12.4, .6)); circ(ax, M, .22, fc=LR, ec=INK); T(ax, 13.9, .1, "air molecule", fs=9.8); L(ax, (8.9, .6), (12.1, .6), c=RED, lw=1.6); mid(ax, (9.2, .6), (12.1, .6), at=.9); pol(ax, (8.9, .6), (12.2, .6), n=4); mid(ax, (12.4, .3), (12.4, -2.4), at=.95); pol(ax, (12.4, .4), (12.4, -2.4), arrows=False, n=4); ang(ax, M, .7, 270, 360, "90°", 1.15) if 0 else None; T(ax, 10.2, 1.35, "sunlight (unpolarized)", fs=9.8); T(ax, 14.1, -1.6, "scattered at 90°:\nplane polarized", fs=9.8); T(ax, 12.2, -3.4, "(b) scattering", fs=10.5); return save(fig, path)


def ripples(path):
    fig, ax = canvas(6.4, None, (-6.4, 8.6), (-.8, 6.2)); lam, d = .9, 2.4; s = np.array([(-d / 2, 0), (d / 2, 0)])
    for p in s:
        for k in range(1, 7): arc(ax, p, k * lam, 0, 180, BLUE, 1.0); arc(ax, p, (k - .5) * lam, 0, 180, GREY, .8, "--")
    X, Y = np.meshgrid(np.linspace(-6, 6, 500), np.linspace(.02, 6, 300)); D = np.hypot(X + d / 2, Y) - np.hypot(X - d / 2, Y); D = np.where((np.hypot(X, Y) > 5.9), np.nan, D); ax.contour(X, Y, D, levels=[k * lam for k in range(-2, 3)], colors=GREEN, linewidths=2, linestyles="solid", zorder=3); ax.contour(X, Y, D, levels=[(k + .5) * lam for k in range(-2, 2)], colors=RED, linewidths=1.5, linestyles="dashed", zorder=3)
    for a in range(1, 13):
        for b in range(1, 13):
            r1, r2 = a * lam / 2, b * lam / 2; x = (r1 * r1 - r2 * r2) / (2 * d); y2 = r1 * r1 - (x + d / 2)**2
            if y2 > .3 and np.hypot(x, y2**.5) < 5.5: dot(ax, (x, y2**.5), c=BLUE if (a - b) % 2 == 0 else RED, r=4.2)
    for p, n in zip(s, ("$S_1$", "$S_2$")): dot(ax, tuple(p), r=7); T(ax, p[0], -.45, n, fs=13)
    for y, c, t in ((5.4, GREEN, "constructive"), (4.7, RED, "destructive")): L(ax, (5.2, y), (6.0, y), c=c, lw=2.2, ls="-" if c == GREEN else "--"); T(ax, 7.3, y, t, c, 9.8)
    for y, c, ls, t in ((1.5, BLUE, "-", "crest"), (.9, GREY, "--", "trough")): L(ax, (6.0, y), (6.8, y), c=c, lw=1.4, ls=ls); T(ax, 7.6, y, t, fs=9.8)
    return save(fig, path)


def ydse(path):
    fig, ax = canvas(W, None, (0, 16.0), (-3.6, 3.4)); xl, xb, xs = 2.6, 4.2, 10.6; dot(ax, (.8, 0), c=ORANGE, r=8); T(ax, .8, .45, "S", fs=11); lens(ax, xl, 0, 2.0, .25, .25)
    for y in (-1.5, -.75, 0, .75, 1.5): L(ax, (.8, 0), (xl, y), c=ORANGE, lw=1.2); L(ax, (xl, y), (xb, y), c=ORANGE, lw=1.2)
    for x in (3.1, 3.45, 3.8): L(ax, (x, -1.7), (x, 1.7), c=BLUE, lw=1.4)
    d = 1.3
    for a, b in ((2.6, d / 2 + .12), (d / 2 - .12, -d / 2 + .12), (-d / 2 - .12, -2.6)): L(ax, (xb, a), (xb, b), lw=4.5, z=6)
    T(ax, xb, 2.95, "A", fs=11); T(ax, xb, -2.95, "B", fs=11); lam = .5; f = 1.02
    for y, n in ((d / 2, "$S_1$"), (-d / 2, "$S_2$")):
        for k in range(1, 12): arc(ax, (xb, y), k * lam, -31, 31, BLUE, .7, "-", 1); arc(ax, (xb, y), (k - .5) * lam, -31, 31, GREY, .5, "--", 1)
        T(ax, xb - .5, y + .32 * np.sign(y), n, fs=11, bg="white")
    L(ax, (xs, -2.9), (xs, 2.9), lw=3); T(ax, xs, 3.15, "P", fs=11); T(ax, xs, -3.15, "Q", fs=11); Wf = 1.12; O = np.array((xb, 0))
    for k in (-2, -1, 0, 1, 2): L(ax, (xb + .7, k * Wf * .7 / 6.4), (xs, k * Wf), c=GREEN, lw=1.7); T(ax, xs + .6, k * Wf, "Max", GREEN, 9.5)
    for k in (-1.5, -.5, .5, 1.5): dash(ax, (xb + .7, k * Wf * .7 / 6.4), (xs, k * Wf), c=RED, lw=1.2); T(ax, xs + .6, k * Wf, "Min", RED, 9.5)
    y = np.linspace(-2.8, 2.8, 300); Z = np.repeat((np.cos(PI * y / Wf)**2)[:, None], 10, 1); img(ax, Z, 12.2, 14.6, -2.8, 2.8, "Greys_r"); T(ax, 13.4, -3.2, "fringes seen on screen", fs=9.8); T(ax, xl, -2.5, "lens", fs=9.8); T(ax, 7.4, -3.2, "D (about 1 m)", GREY, 9.8); return save(fig, path)


def geom(path):
    fig, ax = canvas(6.4, None, (-1.6, 10.6), (-3.0, 4.0)); D, d, y = 8.6, 2.4, 3.0; S1, S2, P = (0, d / 2), (0, -d / 2), (D, y)
    for a, b in ((2.6, d / 2 + .1), (d / 2 - .1, -d / 2 + .1), (-d / 2 - .1, -2.0)): L(ax, (0, a), (0, b), lw=4.5)
    L(ax, (D, -2.0), (D, 3.6), lw=3); L(ax, S1, P, c=RED, lw=2); L(ax, S2, P, c=RED, lw=2); dash(ax, S1, (D, d / 2)); dash(ax, S2, (D, -d / 2)); L(ax, (0, 0), (D, 0), c=INK, lw=1.3, ls="-."); dash(ax, (0, 0), P, c=BLUE); ang(ax, (0, 0), 2.6, 0, np.degrees(np.arctan(y / D)), "θ", 3.0)
    for p, s in (((-.5, d / 2), "$S_1$"), ((-.5, -d / 2), "$S_2$"), ((-.35, 0), "O"), ((D + .4, y), "P"), ((D + .45, 0), "O′"), ((D + .55, d / 2), "$S_1^{\\prime}$"), ((D + .55, -d / 2), "$S_2^{\\prime}$")): T(ax, *p, s, fs=12)
    dim(ax, (-1.05, -d / 2), (-1.05, d / 2), "d"); dim(ax, (D + 1.2, 0), (D + 1.2, y), "y"); dim(ax, (0, -2.4), (D, -2.4), "D"); return save(fig, path)


def intens(path):
    fig, ax = canvas(6.8, None, (-7.6, 8.2), (-1.2, 4.0)); x = np.linspace(-7, 7, 500); Wf = 2.3; V(ax, (-7.2, 0), (7.6, 0), INK, 1.5, ms=10); V(ax, (0, 0), (0, 3.6), INK, 1.5, ms=10); pl(ax, x, 2.6 * np.cos(PI * x / Wf)**2, RED, 2.4); dash(ax, (-7, 2.6), (7, 2.6)); dash(ax, (-7, 1.3), (7, 1.3), c=BLUE); T(ax, .55, 2.9, "$4I_0$", fs=12); T(ax, 7.7, 1.3, "$2I_0$", BLUE, 11); T(ax, .3, 3.7, "I")
    for k in range(-2, 3): T(ax, k * Wf, -.4, f"{k}W".replace("-", "–") if abs(k) > 1 else ("0" if k == 0 else "W" if k == 1 else "–W"), fs=10)
    T(ax, 7.4, -.4, "y", fs=11); T(ax, 0, -.95, "y = nW: bright (φ = 2nπ);   midway: dark (φ = odd multiple of π)", fs=9.8); return save(fig, path)


def film(path):
    fig, ax = canvas(6.2, None, (0, 12.8), (-2.6, 4.2)); mu = 1.4; i = 48; t = 1.8; r = np.degrees(np.arcsin(np.sin(np.radians(i)) / mu)); A = np.array((4.2, 0)); d = np.array((np.sin(np.radians(i)), -np.cos(np.radians(i)))); u = np.array((d[0], -d[1])); rect(ax, .6, -t, 10.2, t, fc="#D6E9F8", ec="none", z=0); L(ax, (.6, 0), (10.8, 0), lw=2); L(ax, (.6, -t), (10.8, -t), lw=2); h = t * np.tan(np.radians(r)); B = A + (h, -t); C = A + (2 * h, 0); mid(ax, A - 4.6 * d, A); mid(ax, A, A + 4.6 * u, GREEN); mid(ax, A, B, BLUE); mid(ax, B, C, BLUE); mid(ax, C, C + 4.2 * u, BLUE); D = A + (2 * h * d[0]) * u; L(ax, C, D, c=PURPLE, lw=1.6, ls="--"); dash(ax, (A[0], 3.0), (A[0], -t), c=INK); ang(ax, A, 1.0, 90, 90 + i, "$\\theta_1$", 1.4); ang(ax, A, .8, -90, -90 + r, "$\\theta_2$", 1.2, fs=10)
    for p, s in ((A + (-.35, -.35), "A"), (B + (0, -.4), "B"), (C + (.35, -.35), "C"), (D + (-.35, .25), "D"), (A + 4.85 * u, "E"), (C + 4.45 * u, "F")): T(ax, *p, s, fs=11)
    T(ax, 1.5, 3.6, "incident light", RED, 9.8); T(ax, 9.9, .9, "air, $n_1$", fs=11); T(ax, 9.9, -.9, "film, $n_2$", fs=11); dim(ax, (11.4, 0), (11.4, -t), "d"); T(ax, 9.9, 3.4, "two reflected rays\ninterfere", fs=9.8) if 0 else None; return save(fig, path)


def lloyd(path):
    fig, ax = canvas(6.8, None, (-2.2, 13.6), (-2.0, 3.9)); Sx, sx = 1.0, 11.0; S, V1 = (0, Sx), (0, -Sx); m1, m2 = 2.8, 7.2; y1, y2 = Sx * (sx - m1) / m1, Sx * (sx - m2) / m2; rect(ax, m1, -.22, m2 - m1, .2, fc=GREY); poly(ax, [(sx, y2), (sx, y1), (0, 0)], fc="none", ec="none"); L(ax, (sx, -1.4), (sx, 3.5), lw=3)
    for m, y in ((m1, y1), (m2, y2)): mid(ax, S, (m, 0), RED); mid(ax, (m, 0), (sx, y), RED); dash(ax, V1, (m, 0), c=RED)
    for y in (y1, y2): mid(ax, S, (sx, y), BLUE)
    img(ax, np.repeat((np.cos(np.linspace(0, 6 * PI, 200))**2)[:, None], 6, 1), sx + .15, sx + 1.0, y2, y1, "Greys_r"); dot(ax, S, r=8); circ(ax, V1, .12, fc="white"); T(ax, -.75, 1.35, "source S", fs=10); T(ax, -.6, -1.45, "virtual source S′", fs=10); T(ax, 5, -.65, "plane mirror", fs=10); T(ax, sx, -1.7, "screen", fs=10); T(ax, 12.7, 3.3, "fringes", fs=9.8); T(ax, 4.6, 2.6, "direct light", BLUE, 10); T(ax, 9.2, -.4, "reflected light", RED, 10); return save(fig, path)


def biprism(path):
    fig, ax = canvas(6.8, None, (-1.8, 13.4), (-3.2, 3.6)); xp, sx, s = 3.2, 11.4, .75; h = 1.9; q = .22; poly(ax, [(xp, h), (xp + q, 0), (xp, -h)], fc="#BFD9F0", ec=INK, lw=1.6, z=4); k = s / xp; ye = k * (sx - xp); poly(ax, [(xp + .1, 0), (sx, ye), (sx, -ye)], fc="#CBE8C3", ec="none", z=0)
    for g in (1, -1):
        for y in (0, h): mid(ax, (0, 0), (xp, g * y), ORANGE, lw=1.4) if (y or g > 0) else None; e = (sx, g * (y - s) / xp * sx + g * s); (L(ax, (xp, g * y), e, c=BLUE if g > 0 else RED, lw=1.5) if abs(e[1]) < 3.4 else L(ax, (xp, g * y), (xp + (3.2 - y) / ((y - s) / xp), g * 3.2), c=BLUE if g > 0 else RED, lw=1.5)); dash(ax, (0, g * s), (xp, g * y), c=BLUE if g > 0 else RED)
        dot(ax, (0, g * s), c=BLUE if g > 0 else RED, r=6)
    dot(ax, (0, 0), r=7); T(ax, -.4, 0, "S", fs=11); T(ax, -.45, s, "$S_1$", BLUE, 12); T(ax, -.45, -s, "$S_2$", RED, 12); dim(ax, (-1.15, -s), (-1.15, s), "d"); L(ax, (sx, -3.0), (sx, 3.3), lw=3); T(ax, sx + .95, 2.9, "screen", fs=10); T(ax, xp, 2.35, "biprism", fs=10); T(ax, 9.0, .0, "superposition\nregion", fs=9.8); dim(ax, (0, -2.4), (xp, -2.4), "$x_1$"); dim(ax, (xp, -2.4), (sx, -2.4), "$x_2$"); T(ax, 1.4, -2.95, "D = $x_1+x_2$", fs=11); return save(fig, path)


def plate(path):
    fig, ax = canvas(6.0, None, (-1.4, 11.0), (-2.4, 3.2)); D, d, y = 8.6, 2.2, 1.8
    for a, b in ((2.4, d / 2 + .1), (d / 2 - .1, -d / 2 + .1), (-d / 2 - .1, -1.9)): L(ax, (0, a), (0, b), lw=4.5)
    L(ax, (D, -1.9), (D, 2.9), lw=3); rect(ax, .3, .6, .4, 1.3, fc="#BFD9F0", z=4); T(ax, 3.1, 2.45, "plate: thickness t, index n", BLUE, 9.8); L(ax, (0, d / 2), (D, y), c=RED, lw=2); L(ax, (0, -d / 2), (D, y), c=RED, lw=2); dash(ax, (0, 0), (D, 0), c=INK); T(ax, -.55, d / 2, "$S_1$", fs=12); T(ax, -.55, -d / 2, "$S_2$", fs=12); T(ax, D + .45, 0, "O′", fs=11); T(ax, D + 1.3, y + .55, "P: new central\nfringe", GREEN, 9.8); dim(ax, (D + .9, 0), (D + .9, y), "y"); dim(ax, (0, -2.15), (D, -2.15), "D"); return save(fig, path)


def fraun(path):
    fig, ax = canvas(W, None, (0, 15.8), (-3.0, 3.0)); a = .9; x1, xs, x2, xp = 3.2, 5.6, 6.6, 13.4; dot(ax, (.8, 0), c=ORANGE, r=8); T(ax, .8, .45, "S", fs=11); lens(ax, x1, 0, 1.9, .28, .28); lens(ax, x2, 0, 1.9, .28, .28)
    for y in (-1.4, -.7, 0, .7, 1.4): L(ax, (.8, 0), (x1, y), c=ORANGE, lw=1.3); L(ax, (x1, y), (xs, y), c=ORANGE, lw=1.3)
    for x in (4.0, 4.4, 4.8): L(ax, (x, -1.6), (x, 1.6), c=BLUE, lw=1.4)
    L(ax, (xs, 2.3), (xs, a), lw=4.5); L(ax, (xs, -a), (xs, -2.3), lw=4.5); L(ax, (xp, -2.3), (xp, 2.6), lw=3); th = .27
    for y in (a - .1, 0, -a + .1): L(ax, (xs, y), (x2, y), (xp, 0), c=RED, lw=1.4); L(ax, (xs, y), (x2, y + th * (x2 - xs)), (xp, th * (xp - x2) + .0), c=BLUE, lw=1.4)
    T(ax, xs + .35, a + .5, "A", fs=11); T(ax, xs + .35, -a - .55, "B", fs=11); T(ax, xs - .3, .0, "O", fs=10); T(ax, xp + .5, 0, "$P_0$", fs=12); T(ax, xp + .4, th * (xp - x2), "P", fs=11); T(ax, 3.2, -2.35, "lens", fs=9.8); T(ax, xs, -2.65, "slit", fs=9.8); T(ax, 7.0, 2.3, "lens", fs=9.8); T(ax, xp, -2.65, "screen", fs=9.8); dim(ax, (x2, -2.2), (xp, -2.2), "F = D (D >> a)"); return save(fig, path)


def slit(path):
    fig, ax = canvas(6.4, None, (-2.6, 10.0), (-3.6, 4.8)); a = 4.4; th = 22; u = np.array((np.cos(np.radians(th)), np.sin(np.radians(th)))); A, B, O = np.array((0, a / 2)), np.array((0, -a / 2)), np.array((0, 0.)); L(ax, (0, 3.6), A, lw=5); L(ax, B, (0, -3.4), lw=5)
    for p, l in ((A, 5.4), (O, 7.2), (B, 8.8), ((0, a / 4), 6.2), ((0, -a / 4), 8.0)): p = np.array(p); e = p + l * u; V(ax, p, e, RED if p[1] in (a / 2, 0, -a / 2) else ORANGE, 1.9 if p[1] in (a / 2, 0, -a / 2) else 1.2)
    C = B + a * np.sin(np.radians(th)) * u; L(ax, A, C, c=BLUE, lw=2); K = (A + C) / 2; right(ax, C, A - C, -u, .3) if 0 else None; w = unit(A - C); L(ax, C + .3 * w, C + .3 * w - .3 * u, C - .3 * u, c=INK, lw=1.2); dash(ax, O, (6.4, 0), c=INK); ang(ax, O, 3.0, 0, th, "θ", 3.4); ang(ax, A, 1.5, -90, -90 + th, "θ", 1.85, col=BLUE)
    for p, s in ((A + (-.35, -.1), "A"), (B + (-.35, .1), "B"), (O + (-.35, 0), "O"), ((-.38, a / 4), "G"), ((-.38, -a / 4), "H"), (C + (.28, -.35), "C"), (K + (.33, -.33), "K")): T(ax, *p, s, fs=11, bg="white")
    dim(ax, (-1.4, -a / 2), (-1.4, a / 2), "a"); T(ax, 7.5, -1.9, "path difference between\nextreme rays BC = a sin θ", BLUE, 9.8); T(ax, 7.6, 4.3, "to P", RED, 10); T(ax, 7.2, 0, "to $P_0$", fs=11) if 0 else T(ax, 6.9, 0, "$P_0$", fs=11); return save(fig, path)


def patterns(path):
    fig, ax = canvas(W, None, (0, 17.4), (-1.6, 3.9)); t = np.linspace(-20, 20, 1601); sl = np.sinc(t / 10)**2; ys = np.cos(PI * t / 2.5)**2
    for x0, y, c, s in ((2.9, ys, BLUE, "(a) Young’s double slit"), (8.7, sl, RED, "(b) single slit"), (14.5, sl * ys, GREEN, "(c) double slit diffraction")):
        V(ax, (x0 - 2.7, 0), (x0 + 2.75, 0), INK, 1.3, ms=9); V(ax, (x0, 0), (x0, 3.5), INK, 1.3, ms=9); pl(ax, x0 + t / 8, 2.8 * y, c, 1.8); T(ax, x0 + .3, 3.55, "I", fs=11); T(ax, x0, -1.2, s, fs=10.2)
        if c == GREEN: pl(ax, x0 + t / 8, 2.8 * sl, RED, 1.2, "--")
        for k in (-20, -10, 0, 10, 20): T(ax, x0 + k / 8, -.35, f"{k}°".replace("-", "–"), fs=8.8)
    return save(fig, path)


def rayleigh(path):
    fig, ax = canvas(W, None, (0, 16.0), (-1.1, 6.4)); x = np.linspace(-9, 9, 260); X, Y = np.meshgrid(x, np.linspace(-7, 7, 200))
    for x0, s, n in ((2.7, 2.2, "(a) unresolved"), (8.0, 3.832, "(b) just resolved"), (13.3, 7.0, "(c) well resolved")):
        Z = airy(np.hypot(X - s / 2, Y)) + airy(np.hypot(X + s / 2, Y)); img(ax, np.clip(Z / Z.max(), 0, 1)**.6, x0 - 2.4, x0 + 2.4, 2.55, 2.55 + 4.8 * 14 / 18, "gray"); k = 4.8 / 18; a, b = airy(x - s / 2), airy(x + s / 2); m = 1.25; pl(ax, x0 + k * x, m * a, BLUE, 1.6); pl(ax, x0 + k * x, m * b, GREEN, 1.6); pl(ax, x0 + k * x, m * (a + b), RED, 1.8, "--"); L(ax, (x0 - 2.4, 0), (x0 + 2.4, 0), lw=1.3); T(ax, x0, -.65, n, fs=10.5)
        if n[1] == "b": dash(ax, (x0 + k * s / 2, 0), (x0 + k * s / 2, 2.4), c=INK)
    return save(fig, path)


def airyfig(path):
    fig, ax = canvas(6.4, None, (0, 14.0), (-2.7, 2.9)); X, Y = np.meshgrid(np.linspace(-14, 14, 400), np.linspace(-14, 14, 400)); poly(ax, [(3.0, -1.5), (4.0, -.9), (4.0, 1.9), (3.0, 1.3)], fc=GREY, z=2); ell(ax, (3.5, .2), .16, .34, fc="white", ec=INK); dot(ax, (.9, .2), c=RED, r=8); V(ax, (1.1, .2), (3.3, .2), RED, 1.6, ms=9)
    for g in (1, -1): L(ax, (3.55, .2), (7.2, .2 + 1.2 * g), c=RED, lw=1.2, ls="--")
    img(ax, airy(np.hypot(X, Y))**.35, 7.4, 12.2, -2.2, 2.6, "hot"); T(ax, .9, -.4, "source", fs=9.8); T(ax, 3.4, -2.0, "circular\naperture", fs=9.8); c = (9.8, .2); k = 4.8 / 28; V(ax, (13.0, 1.6), (c[0] + .3, c[1] + .15), BLUE, 1.5, ms=9, z=6); T(ax, 13.1, 1.95, "Airy disc", BLUE, 9.8); V(ax, (13.0, -.6), (c[0] + 5.14 * k, c[1] - .1), BLUE, 1.5, ms=9, z=6); T(ax, 13.1, -1.05, "Airy ring", BLUE, 9.8); T(ax, 9.8, -2.5, "screen", fs=9.8); return save(fig, path)


def micro(path):
    fig, ax = canvas(W, None, (0, 16.6), (-3.4, 3.4)); O, Op = np.array((.9, -.25)), np.array((.9, .45)); xl = 3.8; A, B = np.array((xl, 1.7)), np.array((xl, -1.7)); I, Ip = np.array((8.0, .55)), np.array((8.0, -.95)); lens(ax, xl, 0, 1.7, .3, .3)
    for p, q, c in ((O, I, BLUE), (Op, Ip, RED)):
        for k in (A, B): L(ax, p, k * .97 + np.array((xl, 0)) * .03, q, c=c, lw=1.4)
        dot(ax, p, c=c, r=6); circ(ax, q, .75, fc="none", ec=c, lw=1.6, ls="-"); dot(ax, q, c=c, r=5)
    T(ax, .45, -.4, "O", fs=11); T(ax, .4, .6, "O′", fs=11); T(ax, xl, 2.1, "A", fs=11); T(ax, xl, -2.1, "B", fs=11); T(ax, 8.95, .9, "I", fs=11); T(ax, 9.0, -1.3, "I′", fs=11); T(ax, 1.6, -2.0, "medium of\nindex n", fs=9.8); T(ax, 4.6, -3.1, "(a) objective of a microscope", fs=10.5); ang(ax, O, 1.0, -26, 0, "α", 1.35, col=INK); dash(ax, O, (3.6, -.25))
    o, a, al = np.array((11.4, -1.1)), 2.2, 30; r = np.radians(al); u1, u2 = np.array((np.cos(r), np.sin(r))), np.array((np.cos(r), -np.sin(r))); op = o + (0, a); C = o + a * np.sin(r) * u1; D = op - a * np.sin(r) * u2; V(ax, o, o + 3.6 * u1, BLUE, 1.8); V(ax, o, o + 2.2 * u2, BLUE, 1.8); V(ax, op, op + 2.0 * u1, RED, 1.8); V(ax, D, op + 3.6 * u2, RED, 1.8); L(ax, op, C, c=INK, lw=1.4, ls="--"); L(ax, o, D, c=INK, lw=1.4, ls="--"); dash(ax, o, o + (3.6, 0)); L(ax, o, op, lw=1.6); ang(ax, o, 1.5, 0, al, "α", 1.85); L(ax, o, C, c=GREEN, lw=3.6); L(ax, D, op, c=GREEN, lw=3.6)
    for p, s in ((o + (-.35, -.2), "O"), (op + (.05, .42), "O′"), (C + (.15, -.38), "C"), (D + (-.35, .1), "D"), (o + 3.95 * u1, "to A"), (op + 2.35 * u1, "to A"), (o + 2.6 * u2, "to B"), (op + 4.0 * u2, "to B")): T(ax, *p, s, fs=10.5)
    T(ax, 13.2, -3.1, "(b) O′D + OC = 2a sin α", fs=10.5); T(ax, 11.05, .1, "a", fs=11); return save(fig, path)


def tele(path):
    fig, ax = canvas(6.4, None, (-1.0, 12.0), (-3.0, 3.0)); xl, xs = 3.4, 10.4; th = .16; lens(ax, xl, 0, 2.0, .32, .32); L(ax, (xs, -2.6), (xs, 2.6), lw=2.6)
    for g, c, n in ((1, BLUE, "I"), (-1, RED, "I′")):
        q = (xs, -g * th * (xs - xl))
        for y in (-1.7, 0, 1.7): p = (0, y + g * th * xl); L(ax, p, (xl, y), q, c=c, lw=1.5); mid(ax, p, (xl, y), c, at=.4, lw=1.5)
        circ(ax, q, abs(2 * q[1]) , fc="none", ec=c, lw=1.4) if 0 else None; dot(ax, q, c=c, r=7); T(ax, xs + .5, q[1], n, c, 12)
    T(ax, xl, 2.4, "A", fs=11); T(ax, xl, -2.4, "B", fs=11); T(ax, 1.0, -2.8, "parallel light from two stars", fs=9.8); ang(ax, (xl, 0), 1.5, 180 - 9.1, 180 + 9.1, "θ", 1.85, col=INK); ang(ax, (xl, 0), 2.6, -9.1, 9.1, "θ", 3.0, col=INK); dim(ax, (-.7, -1.7), (-.7, 1.7), "D") if 0 else dim(ax, (xl + .75, -1.9), (xl + .75, 1.9), "D", bg="white"); T(ax, xs - 1.4, 2.4, "focal plane", fs=9.8); return save(fig, path)


ALL = {k: globals()[k] for k in "wavefronts huygens reflect refract wlen unpol polar malus brewster ripples ydse geom intens film lloyd biprism plate fraun slit patterns rayleigh airyfig micro tele".split()}
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
