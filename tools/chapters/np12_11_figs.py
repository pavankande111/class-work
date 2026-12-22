"""Diagrams for Notes - Physics XII, Ch 11 Magnetic Materials."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2; B_ = r"$\vec{B}$"; N_, S_ = "#E06666", "#6FA8DC"


def bar(ax, c, w, h, a, lab=("S", "N"), fs=12):
    """bar magnet centred at c, tilted by a; lab = (tail, head)"""
    u = np.array(pt((0, 0), 1, a)); v = np.array((-u[1], u[0])); c = np.array(c, float); q = lambda s, t: c + s * w / 2 * u + t * h / 2 * v
    for s0, s1, n in ((-1, 0, lab[0]), (0, 1, lab[1])): poly(ax, [q(s0, -1), q(s1, -1), q(s1, 1), q(s0, 1)], fc=N_ if n == "N" else S_, z=4); T(ax, *q((s0 + s1) / 2, 0), n, "white", fs)
    return q(-1, 0), q(1, 0)


def hang(path):
    fig, ax = canvas(5.4, None, (-2.6, 6.4), (-.4, 4.6)); rect(ax, -2.2, 0, 5.4, .25, fc="#D9B38C"); L(ax, (-1.6, .25), (-1.6, 4.2), (.4, 4.2), lw=4, c=GREY); L(ax, (.4, 4.2), (.4, 2.3), lw=1.2); bar(ax, (.4, 2.05), 2.4, .5, 0); T(ax, .4, 1.4, "geographic N–S direction", fs=9.5); bar(ax, (4.6, 2.05), 1.9, .5, 180); V(ax, (3.6, 2.75), (4.7, 2.75), PURPLE, 1.6, ms=11); V(ax, (1.5, 2.75), (.6, 2.75), PURPLE, 1.6, ms=11); T(ax, 2.6, 3.2, "like poles repel", PURPLE, 10); T(ax, -.4, 3.4, "inextensible\nstring", fs=9.5)
    return save(fig, path)


def torque(path):
    fig, ax = canvas(W, None, (-4, 9), (-2.6, 2.7)); [V(ax, (-3.4, y), (3.3, y), GREEN, 1.2, ms=9, z=0) for y in (-2.1, -1.4, -.7, 0, .7, 1.4, 2.1)]; a = 35; s, n = bar(ax, (0, 0), 3.6, .55, a); V(ax, n, n + (1.2, 0), RED, 2.4, z=6); V(ax, s, s - (1.2, 0), RED, 2.4, z=6); T(ax, n[0] + 1.3, n[1] + .32, "+pB", RED, 11, bg="white"); T(ax, s[0] - 1.3, s[1] - .32, "–pB", RED, 11, bg="white"); ang(ax, (0, 0), 2.3, 0, a, r"$\theta$", 1.12); T(ax, 3.55, 2.15, B_, GREEN, 14)
    O = (6, .4); V(ax, O, pt(O, 2.0, a), PURPLE, 2.6); T(ax, *pt(O, 2.3, a), r"$\vec{m}$", PURPLE, 14); V(ax, O, (8.2, .4), GREEN, 2.4); T(ax, 8.45, .4, B_, GREEN, 14); ang(ax, O, .8, 0, a, r"$\theta$", 1.35); fin = circ(ax, (6, -1.2), .2, fc="white", ec=RED, lw=1.6); L(ax, (5.88, -1.32), (6.12, -1.08), c=RED); L(ax, (5.88, -1.08), (6.12, -1.32), c=RED); T(ax, 7.3, -1.2, r"$\vec{\tau}$ into the paper", RED, 10.5)
    return save(fig, path)


def onlines(ax, cs, x0, c=GREEN, both=True):
    """direction arrows placed exactly on contour lines at x = x0"""
    for seg in [q for lev in cs.allsegs for q in lev]:
        if len(seg) < 5: continue
        q = seg if seg[-1, 0] > seg[0, 0] else seg[::-1]; k = int(np.argmin(abs(q[:, 0] - x0)))
        if abs(q[k, 0] - x0) < .05 and 2 < k < len(q) - 3: V(ax, q[k - 2], q[k + 2], c, 1.4, ms=9, z=4)


def ugraph(path):
    fig, ax = canvas(5.2, None, (-1.1, 5.1), (-1.6, 1.75)); V(ax, (0, 0), (4.6, 0), INK, 1.4); V(ax, (0, -1.4), (0, 1.5), INK, 1.4); t = np.linspace(0, 180, 200); ax.plot(t / 45, -1.1 * np.cos(np.radians(t)), color=RED, lw=2.4); [L(ax, (x, -.06), (x, .06)) for x in (2, 4)]; T(ax, 2.2, -.22, "90°"); T(ax, 4.05, -.22, "180°"); T(ax, -.5, 1.1, "+mB"); T(ax, -.5, -1.1, "–mB"); T(ax, -.2, .02, "0"); T(ax, .35, 1.5, r"$U_m$", fs=13); T(ax, 4.8, .02, r"$\theta$", fs=14); L(ax, (4, 0), (4, 1.1), ls=":", lw=1.2); L(ax, (0, 1.1), (4, 1.1), ls=":", lw=1); T(ax, 1.0, -1.3, "stable", GREEN, 10.5); T(ax, 3.9, 1.4, "unstable", RED, 10.5)
    return save(fig, path)


def vibmag(path):
    fig, ax = canvas(4.2, None, (-3, 4.2), (-.6, 4.6)); rect(ax, -2, 0, 4, 1.7, fc="#E9D3B4"); rect(ax, -1.75, .2, 3.5, 1.3, fc="white", lw=1); rect(ax, -.16, 1.7, .32, 2.5, fc="#EEF4FA"); circ(ax, (0, 4.3), .13, fc=GREY); L(ax, (0, 4.2), (0, 1.0), lw=1); bar(ax, (0, .85), 1.8, .34, 0, fs=10); t = np.radians(np.linspace(-25, 25, 20)); 
    a = np.radians(np.linspace(215, 325, 40)); curve(ax, 1.3 * np.cos(a), .85 + .42 * np.sin(a), PURPLE, 1.6, arrow=(.98,)); curve(ax, 1.3 * np.cos(a[::-1]), .85 + .42 * np.sin(a[::-1]), PURPLE, 1.6, arrow=(.98,))
    T(ax, 1.75, 3.9, "torsion head", fs=9.5); T(ax, 1.75, 3.0, "suspension\nfibre", fs=9.5); L(ax, (1.0, 3.0), (.03, 2.9), lw=.9, c=GREY); L(ax, (.9, 3.95), (.15, 4.25), lw=.9, c=GREY); L(ax, (2.4, .9), (.95, .86), lw=.9, c=GREY); T(ax, 3.15, .9, "vibrating\nmagnet", fs=9.5); T(ax, 0, -.35, "wooden box with glass sides", fs=9.5)
    return save(fig, path)


def poles(path):
    fig, ax = canvas(5.4, None, (-2, 7), (-2.1, 1.8))
    for o, s, sg in ((0, "N", 1), (5, "S", -1)):
        t = np.linspace(0, 2 * np.pi, 200) * sg; curve(ax, o + 1.3 * np.cos(t), 1.3 * np.sin(t), RED, 2.6, arrow=(.13, .63)); T(ax, o, 0, s, N_ if s == "N" else S_, 26); T(ax, o, -1.8, "current anticlockwise:\nnorth face" if sg > 0 else "current clockwise:\nsouth face", fs=9.5)
    return save(fig, path)


def electron(path):
    fig, ax = canvas(4.6, None, (-3.2, 3.2), (-2.5, 2.5)); t = np.linspace(0, 2 * np.pi, 200); curve(ax, 2.2 * np.cos(t), .8 * np.sin(t), BLUE, 2.2, arrow=(.68,)); circ(ax, (0, 0), .2, fc=RED, ec=RED); T(ax, 0, 0, "+", "white", 11, ) ; e = (2.2 * np.cos(-.5), .8 * np.sin(-.5)); circ(ax, e, .17, fc=BLUE, ec=BLUE, z=6); T(ax, *e, "–", "white", 10); L(ax, (.15, 0), e, ls="--", lw=1.2); T(ax, 1.05, .02, "r", fs=13); V(ax, e, (e[0] + .75, e[1] + .55), INK, 1.8); T(ax, 2.95, .25, r"$\vec{v}$", fs=13); V(ax, (0, .2), (0, 2.1), GREEN, 2.4); T(ax, .35, 2.0, r"$\vec{L}$", GREEN, 14); V(ax, (0, -.2), (0, -2.1), PURPLE, 2.4); T(ax, .55, -2.0, r"$\vec{m}_{orb}$", PURPLE, 14); t = np.radians(np.linspace(-95, -140, 30)); curve(ax, 2.5 * np.cos(t), 1.05 * np.sin(t), RED, 1.8, arrow=.97); T(ax, -1.7, -1.25, "I", RED, 13)
    return save(fig, path)


def spins(path):
    fig, ax = canvas(4.4, None, (-1.6, 5.4), (-2.1, 2.3)); V(ax, (1.8, -1.7), (1.8, 1.9), GREEN, 2.2); T(ax, 2.1, 1.9, B_, GREEN, 14)
    for x, s, n in ((0, 1, "1"), (3.8, -1, "2")): circ(ax, (x, 0), .16, fc=BLUE, ec=BLUE); V(ax, (x, .16 * s), (x, 1.4 * s), RED, 2.2); V(ax, (x, -.16 * s), (x, -1.4 * s), PURPLE, 2.2); T(ax, x - .4, 1.2 * s, r"$\vec{s}$", RED, 14); T(ax, x - .5, -1.2 * s, r"$\vec{m}_s$", PURPLE, 14); T(ax, x, 1.95, n)
    return save(fig, path)


def boxes(path):
    fig, ax = canvas(5.0, None, (-.8, 6.6), (-.9, 1.5))
    for i, (x, e) in enumerate(((0, 2), (2, 2), (3, 2), (4, 1))): 
        rect(ax, x, 0, 1, 1, fc=LY if e == 2 else LR); V(ax, (x + .35, .12), (x + .35, .88), BLUE, 2, ms=11); e == 2 and V(ax, (x + .65, .88), (x + .65, .12), RED, 2, ms=11)
    T(ax, .5, -.35, "3s", fs=12); T(ax, 3.5, -.35, "3p", fs=12); T(ax, 5.75, .5, "unpaired\nelectron", RED, 9.5); T(ax, .5, 1.25, "paired", fs=9.5)
    return save(fig, path)


def diapair(path):
    fig, ax = canvas(6, None, (-2.4, 8.4), (-2.5, 2.4)); t = np.linspace(0, 2 * np.pi, 200)
    for o, s, sg in ((0, "(a) m along B: current\nand m decrease", 1), (6, "(b) m opposite to B: current\nand m increase", -1)):
        tt = t if sg > 0 else t[::-1]; curve(ax, o + 1.6 * np.cos(tt), .55 * np.sin(tt), BLUE, 2.2, arrow=(.72 if sg > 0 else .3,)); k = np.radians(np.linspace(-60, -120, 30)); curve(ax, o + 1.75 * np.cos(k), .85 * np.sin(k), RED, 1.8, arrow=.97); T(ax, o - 1.25, -.95, r"$I_i$", RED, 12); T(ax, o + 1.75, -.55, "I", BLUE, 12); V(ax, (o, 0), (o, 1.7 * sg), PURPLE, 2.4); T(ax, o + .4, 1.5 * sg, r"$\vec{m}$", PURPLE, 14); circ(ax, (o, 0), .13, fc=RED, ec=RED, z=6); T(ax, o, -2.15, s, fs=9.5)
    V(ax, (3, -1.4), (3, 1.9), GREEN, 2.4); T(ax, 3.35, 1.8, B_, GREEN, 14)
    return save(fig, path)


def _cyl(ax, K, o=0, a=1.0, w=2.7, h=1.9, fc=LY, n=13, s="", z0=0):
    """flux lines A_z = y(1+K a^2/r^2) around a cylinder of radius a in a uniform horizontal field"""
    X, Yv = np.meshgrid(np.linspace(-w, w, 300), np.linspace(-h, h, 240)); r2 = X**2 + Yv**2; A = np.where(r2 > a * a, Yv * (1 + K * a * a / np.maximum(r2, 1e-6)), Yv * (1 + K)); circ(ax, (o, 0), a, fc=fc, lw=1.6, z=1); cs = ax.contour(X + o, Yv, A, levels=np.linspace(-1.75, 1.75, n), colors=GREEN, linewidths=1.5, linestyles="solid", zorder=3)
    onlines(ax, cs, o - w + .45); onlines(ax, cs, o + w - .35)
    T(ax, o, -h - .3, s, fs=10)


def lines3(path):
    fig, ax = canvas(W, None, (-3, 9.4), (-2.5, 2.1)); _cyl(ax, -.5, 0, s="(a) diamagnetic: lines are pushed out"); _cyl(ax, .55, 6.4, fc=LG, s="(b) paramagnetic: lines crowd inside")
    return save(fig, path)


def utube(path):
    fig, ax = canvas(W, None, (-2.2, 9.4), (-1.0, 4.4))
    for o, d, s in ((0, -1, "(a) diamagnetic liquid"), (6, 1, "(b) paramagnetic liquid")):
        yl, yr = 2.1 + .55 * d, 2.1 - .55 * d; col = "#A9C9EC"
        t = np.linspace(np.pi, 2 * np.pi, 40); L(ax, *([(o, yl)] + [(o + 1.2 + 1.2 * np.cos(a), .9 + 1.0 * np.sin(a)) for a in t] + [(o + 2.4, yr)]), c=col, lw=13, z=1)
        for r in (1.0, 1.4): L(ax, *([(o + 1.2 - r, 3.6)] + [(o + 1.2 + r * np.cos(a), .9 + (r - .2) * np.sin(a)) for a in t] + [(o + 1.2 + r, 3.6)]), lw=1.8, z=3)
        rect(ax, o - 1.3, 1.5, .8, 1.3, fc=N_); T(ax, o - .9, 2.15, "N", "white", 13); rect(ax, o + .5, 1.5, .8, 1.3, fc=S_); T(ax, o + .9, 2.15, "S", "white", 13); V(ax, (o + .0, 3.2), (o, 3.2 + .7 * d), RED, 2.2) if d > 0 else V(ax, (o, 3.5), (o, 2.8), RED, 2.2); V(ax, (o + 2.4, 3.5 if d > 0 else 2.95), (o + 2.4, 2.8 if d > 0 else 3.65), RED, 2.2); T(ax, o + 1.0, -.7, s, fs=10)
    return save(fig, path)


def para(path):
    fig, ax = canvas(W, None, (-.3, 12.3), (-1.3, 3.8)); R = np.random.RandomState(4)
    for k, (o, s, f) in enumerate(((0, "(a) no field", 0), (4.2, "(b) weak field", .45), (8.4, "(c) strong field", .93))):
        rect(ax, o, 0, 3.6, 3, fc=LY, lw=1.4)
        for i in range(5):
            for j in range(4): a = R.uniform(-180, 180) * (1 - f); c = np.array((o + .4 + .7 * i, .4 + .73 * j)); u = .27 * np.array(pt((0, 0), 1, a)); V(ax, c - u, c + u, PURPLE, 1.8, ms=9)
        T(ax, o + 1.8, -.4, s, fs=10); k and (V(ax, (o + 1.0, 3.35), (o + (1.8 if k == 1 else 2.8), 3.35), GREEN, 2.2), T(ax, o + (2.1 if k == 1 else 3.1), 3.4, B_, GREEN, 13))
    return save(fig, path)


def domains(path):
    fig, ax = canvas(6.4, None, (-.3, 11), (-1.0, 3.6)); rect(ax, 0, 0, 4.2, 3, fc=LY, lw=1.6); P = dict(a=(1.5, 1.7), b=(2.9, 1.3)); 
    for w in (((0, 1.9), P["a"]), ((1.3, 3), P["a"]), (P["a"], P["b"]), ((1.0, 0), P["a"]), (P["b"], (4.2, 2.1)), (P["b"], (3.1, 0)), (P["b"], (2.7, 3))): L(ax, *w, lw=1.5)
    for c, a in (((.65, 2.5), 40), ((.6, 1.0), -120), ((2.1, 2.35), 200), ((2.0, .7), 75), ((3.5, 2.4), -50), ((3.65, .8), 165)): u = .42 * np.array(pt((0, 0), 1, a)); V(ax, np.array(c) - u, np.array(c) + u, PURPLE, 2.4)
    [V(ax, (4.8, y), (6.0, y), GREEN, 1.8) for y in (.6, 1.2, 1.8, 2.4)]; T(ax, 5.4, 2.9, B_, GREEN, 14); rect(ax, 6.5, 0, 4.2, 3, fc=LY, lw=1.6); [V(ax, (7.0 + 1.3 * i, .5 + j), (7.9 + 1.3 * i, .5 + j), PURPLE, 2.4) for i in range(3) for j in range(3)]; T(ax, 2.1, -.5, "(a) unmagnetised: domains random", fs=10); T(ax, 8.6, -.5, "(b) magnetised: giant domain", fs=10)
    return save(fig, path)


def curie(path):
    fig, ax = canvas(5.2, 3.4, (-.9, 7.6), (-.8, 5)); axes(ax, (0, 0), 7.2, 4.6, "", "", o=None); T(ax, -.4, 4.4, r"$\chi$", fs=15); T(ax, 7.1, -.45, "T", fs=12); x = np.linspace(.2, 2.6, 60); y = pchip([.2, 1.2, 2.0, 2.4, 2.6], [4.1, 3.95, 3.3, 2.5, 2.05])(x); ax.plot(x, y, color=RED, lw=2.6); x = np.linspace(2.6, 7, 100); ax.plot(x, .35 + 1.7 * .9 / (x - 2.6 + .9), color=BLUE, lw=2.6); L(ax, (2.6, 0), (2.6, 2.05), ls="--", lw=1.2); T(ax, 2.6, -.42, r"$T_C$", fs=13); T(ax, 3.1, 3.8, "ferromagnetic", RED, 11, ha="left"); T(ax, 4.7, 1.45, "paramagnetic", BLUE, 11, ha="left")
    return save(fig, path)


def _loop(Hc, k, n=200): h = np.linspace(-1, 1, n); f = lambda x: np.tanh(k * x) ; g = .5 * (f(1 + Hc) + f(1 - Hc)); up = f(h - Hc); dn = f(h + Hc); w = lambda u, s: u + s * (np.tanh(k * (1 + Hc)) - np.tanh(k * (1 - Hc))) / 2 * (h * s * 1); return h, up + (g - f(1 - Hc)) * (h + 1) / 2 + (-g - f(-1 - Hc)) * (1 - h) / 2, dn + (g - f(1 + Hc)) * (h + 1) / 2 + (-g - f(-1 + Hc)) * (1 - h) / 2


def hyst(path):
    fig, ax = canvas(5.8, 4.6, (-1.55, 1.75), (-1.45, 1.5)); V(ax, (-1.35, 0), (1.45, 0), INK, 1.4); V(ax, (0, -1.25), (0, 1.35), INK, 1.4); T(ax, 1.55, -.02, "H", fs=13); T(ax, .08, 1.4, "B", fs=13); h, up, dn = _loop(.32, 2.6); curve(ax, h, up, RED, 2.6, arrow=(.7,)); curve(ax, h[::-1], dn[::-1], BLUE, 2.6, arrow=(.7,)); x = np.linspace(0, 1, 80); curve(ax, x, pchip([0, .15, .4, .7, 1], [0, .08, .55, .85, up[-1]])(x), GREEN, 2, ls="--", arrow=.55)
    i0 = 100; b = np.interp(0, h, dn); c = np.interp(0, dn, h); P = {"a": (1, up[-1]), "b": (0, b), "c": (c, 0), "d": (-1, up[0]), "e": (0, -b), "f": (-c, 0)}
    for s, p in P.items(): circ(ax, p, .035, fc=LY, z=7) if 0 else ax.plot(*p, "o", color=INK, ms=6, zorder=7)
    for s, p in (("a", (1.0, 1.1)), ("b", (-.09, b + .09)), ("c", (c - .07, .1)), ("d", (-1.0, -1.1)), ("e", (.09, -b - .09)), ("f", (-c + .08, -.1))): T(ax, *p, s, RED, 13)
    T(ax, 1.38, .92, "saturation", fs=10); T(ax, -.75, b + .02, "retentivity Ob", BLUE, 10); T(ax, -.95, .12, "coercivity Oc", BLUE, 10); T(ax, -.09, -.1, "O"); return save(fig, path)


def hardsoft(path):
    fig, ax = canvas(6.4, None, (-1.5, 4.9), (-1.7, 1.55))
    for o, Hc, k, s, c in ((0, .5, 3.2, "hard magnetic material (steel):\nwide loop", RED), (3.4, .09, 2.8, "soft magnetic material (soft iron):\nnarrow loop", BLUE)): V(ax, (o - 1.25, 0), (o + 1.25, 0), INK, 1.2, ms=10); V(ax, (o, -1.1), (o, 1.25), INK, 1.2, ms=10); h, up, dn = _loop(Hc, k); ax.fill_between(o + h, up, dn, color=LR if c == RED else LB, zorder=1); ax.plot(o + h, up, color=c, lw=2.2); ax.plot(o + h, dn, color=c, lw=2.2); T(ax, o + 1.33, -.1, "H"); T(ax, o + .1, 1.33, "B"); T(ax, o, -1.32, s, fs=9.5)
    return save(fig, path)


def emagnet(path):
    fig, ax = canvas(5.4, None, (-1, 8), (-1.9, 2.6)); rect(ax, 0, .6, 7, .8, fc=LGR, z=2); x = np.linspace(.8, 6.2, 900); ph = (x - .8) / 5.4 * 2 * np.pi * 11; ax.plot(x + .1 * np.cos(ph), 1.0 + .62 * np.sin(ph), color="#B5531C", lw=2.4, zorder=4); L(ax, (.9, 1.0), (.9, -1.3), (2.4, -1.3), c="#B5531C", lw=2); cell(ax, (2.4, -1.3), (4.2, -1.3), None); key(ax, (4.2, -1.3), (5.4, -1.3), "K", .4); L(ax, (5.4, -1.3), (6.3, -1.3), (6.3, 1.0), c="#B5531C", lw=2); T(ax, 3.5, 2.2, "solenoid with a soft iron core", fs=10)
    return save(fig, path)


def shield(path):
    fig, ax = canvas(5.8, None, (-3.9, 3.9), (-2.3, 2.3)); a, b, mu = 1.0, 1.4, 60.0; w, h = 2.9, 2.0
    # A = y(p + q/r^2): regions inner(p1), shell(p2,q2), outer(1,q3); continuity of A and of (1/mu) dA/dr
    M = np.array([[1, -1, -1 / a**2, 0], [1, -1 / mu, 1 / (mu * a**2), 0], [0, 1, 1 / b**2, -1 / b**2], [0, 1 / mu, -1 / (mu * b**2), 1 / b**2]]); p1, p2, q2, q3 = np.linalg.solve(M, [0, 0, 1, 1]); X, Yv = np.meshgrid(np.linspace(-w, w, 500), np.linspace(-h, h, 400)); r2 = np.maximum(X**2 + Yv**2, 1e-6); A = Yv * np.where(r2 < a * a, p1, np.where(r2 < b * b, p2 + q2 / r2, 1 + q3 / r2))
    circ(ax, (0, 0), b, fc="#C9CED6", lw=1.6, z=1); circ(ax, (0, 0), a, fc="white", lw=1.6, z=1.5); cs = ax.contour(X, Yv, A, levels=np.linspace(-2.6, 2.6, 14), colors=GREEN, linewidths=1.4, linestyles="solid", zorder=3); onlines(ax, cs, -2.3); onlines(ax, cs, 2.3)
    for x, s, c in ((-3.8, "N", N_), (2.95, "S", S_)): rect(ax, x, -2.0, .85, 4.0, fc=c); T(ax, x + .42, 0, s, "white", 18)
    T(ax, 0, 0, "shielded\narea", fs=10, bg="white"); T(ax, 1.9, -2.15, "iron ring", fs=9.5) if 0 else None; return save(fig, path)


ALL = dict(hang=hang, torque=torque, ugraph=ugraph, vibmag=vibmag, poles=poles, electron=electron, spins=spins, boxes=boxes, diapair=diapair, lines3=lines3, utube=utube, para=para, domains=domains, curie=curie, hyst=hyst, hardsoft=hardsoft, emagnet=emagnet, shield=shield)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
