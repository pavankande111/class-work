"""Diagrams for Notes - Physics XII, Ch 4 Thermodynamics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W, HOT, COLD, GAS = 7.2, "#E57368", "#9DB9E0", "#CFE3F5"
sn, cs = (lambda d: np.sin(np.radians(d))), (lambda d: np.cos(np.radians(d)))
def P2(p, r, a): return np.array(p, float) + r * np.array([cs(a), sn(a)])


def blob(ax, x, y, w=1.6, h=1.0, fc="#D5D5D5"):
    t = np.linspace(0, 2 * np.pi, 160); r = 1 + .06 * np.cos(3 * t + .6) + .05 * np.sin(5 * t); ax.fill(x + w * r * np.cos(t), y + h * r * np.sin(t), fc=fc, ec=INK, lw=2, zorder=2)
def fat(ax, p, q, c=RED, w=9): V(ax, p, q, c, w * .55, ms=w * 2.4, z=5)
def flame(ax, x, y, s=1.0):
    t = np.linspace(0, 1, 30); g = .22 * s * np.sin(np.pi * t**.7); ax.fill(np.r_[x - g, (x + g)[::-1]], np.r_[y + .75 * s * t, (y + .75 * s * t)[::-1]], fc="#F29B38", ec=RED, lw=1, zorder=4)
def cylv(ax, x, y, w, h, lev, fc=GAS, z=0, rod=True, ins=False):
    """vertical cylinder: gas up to lev, piston on top"""
    rect(ax, x, y, w, lev, fc=fc, ec="none", z=z); L(ax, (x, y + h), (x, y), (x + w, y), (x + w, y + h), lw=2.4); rect(ax, x + .04, y + lev, w - .08, .26, fc=GREY, z=3)
    if rod: L(ax, (x + w / 2, y + lev + .26), (x + w / 2, y + h + .25), c=GREY, lw=4)
def cylh(ax, x, y, w, h, lev, fc=GAS):
    """horizontal cylinder, closed at the left; piston at lev"""
    rect(ax, x, y, lev, h, fc=fc, ec="none", z=0); L(ax, (x + w, y + h), (x, y + h), (x, y), (x + w, y), lw=2.4); rect(ax, x + lev, y + .03, .26, h - .06, fc=GREY, z=3); L(ax, (x + lev + .26, y + h / 2), (x + w + .5, y + h / 2), c=GREY, lw=5)
def pv(ax, O, w, h, xl="V", yl="p"): axes(ax, O, w, h, xl, yl)
def drop(ax, O, p, xs=None, ys=None, fs=11):
    """dashed guide lines from a point to both axes with labels"""
    L(ax, (p[0], O[1]), p, (O[0], p[1]), c=GREY, ls="--", lw=1.0, z=1)
    if xs: T(ax, p[0], O[1] - .3, xs, fs=fs)
    if ys: T(ax, O[0] - .35, p[1], ys, fs=fs)
def fillu(ax, x, y, y0, c="#CFE0F2"): ax.fill_between(x, y0, y, color=c, zorder=0)
hyp = lambda v, k, g=1.0: k / v**g


def zeroth(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.3, 3.8))
    for x, sol, n in ((1.0, ("AB", "AC"), "given"), (4.8, ("AB", "AC", "BC"), "so")):
        P = {"A": (x + .9, 2.8), "B": (x, .7), "C": (x + 1.8, .7)}
        for s in sol: a, b = np.array(P[s[0]]), np.array(P[s[1]]); u = (b - a) / np.hypot(*(b - a)); V(ax, tuple(a + .42 * u), tuple(b - .42 * u), RED if s == "BC" else BLUE, 2.4, style="<|-|>")
        for k, p in P.items(): rect(ax, p[0] - .32, p[1] - .3, .64, .6, fc=LY, z=5); T(ax, *p, k)
    V(ax, (3.3, 1.7), (4.4, 1.7), INK, 2.4, ms=18); T(ax, 3.8, -.8, "(a) zeroth law: ↔ means thermal equilibrium", fs=10.5)
    for x, s in ((9.0, "A"), (12.2, "B")):
        rect(ax, x, 0, 1.9, 1.6, fc=GAS, ec="none", z=0); L(ax, (x, 2.2), (x, 0), (x + 1.9, 0), (x + 1.9, 2.2), lw=2.2); ell(ax, (x + .95, 1.6), 1.9, .18, ec=BLUE, lw=1.2); rect(ax, x + .82, .5, .26, 2.7, fc="white", lw=1.3, z=3); circ(ax, (x + .95, .5), .19, fc=RED, ec=RED, z=4); L(ax, (x + .95, .5), (x + .95, 2.3), c=RED, lw=3, z=4); T(ax, x + .4, .5, s)
    T(ax, 11.55, 3.4, "thermometer C", fs=10.5); T(ax, 11.6, -.8, "(b) same reading: same temperature", fs=10.5); return save(fig, path)


def system(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.6, 4.2)); blob(ax, 2.6, 1.5, 1.6, 1.05); T(ax, 2.6, 1.5, "system"); T(ax, 2.4, 3.4, "surroundings (environment)", GREY, 10.5); V(ax, (4.9, 2.5), (4.05, 2.0), INK, 1.2, ms=9); T(ax, 5.0, 2.75, "boundary", fs=10.5); T(ax, 2.7, -.6, "(a) system and boundary", fs=10.5)
    for x, n, h, m in ((7.2, "(b) open", 1, 1), (10.2, "(c) closed", 1, 0), (13.2, "(d) isolated", 0, 0)):
        rect(ax, x, .2, 1.8, 1.7, fc=GAS, ec="none", z=0); L(ax, (x, 1.9 + .3 * m), (x, .2), (x + 1.8, .2), (x + 1.8, 1.9 + .3 * m), lw=2.4)
        if not m: L(ax, (x - .1, 1.9), (x + 1.9, 1.9), lw=5)
        if not h: rect(ax, x - .3, -.1, 2.4, 2.3, fc="none", ec="#B08D57", lw=6, z=1)
        if h: V(ax, (x + .5, 1.6), (x + .5, 3.2), RED, 3.2, ms=17); T(ax, x + .35, 3.5, "heat", RED, 10)
        if m: V(ax, (x + 1.3, 1.6), (x + 1.3, 3.0), BLUE, 3.2, ms=17); T(ax, x + 1.6, 3.5, "matter", BLUE, 10)
        T(ax, x + .9, -.6, n, fs=10.5)
    for x, s in ((8.1, "kettle"), (11.1, "sealed boiler"), (14.1, "thermos flask")): T(ax, x, -1.2, s, GREY, 9.5)
    return save(fig, path)


def heatflow(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.7, 3.6))
    for x, a, n, c in ((2.4, 1, "$T_S<T_E$:  Q > 0", RED), (7.8, -1, "$T_S>T_E$:  Q < 0", BLUE), (13.2, 0, "$T_S=T_E$:  Q = 0", GREEN)):
        blob(ax, x, 1.2, 1.35, .95); T(ax, x - .2, 1.35, "system $T_S$", fs=11); T(ax, x, 3.0, "environment $T_E$", GREY, 11)
        if a: p, q = (x + 2.1, -.1), (x + .75, .85); fat(ax, p if a > 0 else q, q if a > 0 else p, c)
        T(ax, x, -.75, n, c, 12)
    for x, s in ((2.4, "(a) system gains energy"), (7.8, "(b) system loses energy"), (13.2, "(c) thermal equilibrium")): T(ax, x, -1.35, s, fs=10)
    return save(fig, path)


def twoways(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.5, 4.6)); rng = np.random.default_rng(3)
    for x, l, s in ((.7, 2.0, "100 °C"), (4.6, 2.0, "200 °C")):
        cylv(ax, x, .9, 2.0, 3.0, l); [dot(ax, (x + .2 + 1.6 * a, 1.1 + (l - .4) * b), c=BLUE, r=3.4) for a, b in rng.uniform(0, 1, (12, 2))]; T(ax, x + 1.0, 1.9, s, RED, 11, bg=GAS)
    for k in (.5, 1.0, 1.5): flame(ax, .7 + k, 0)
    V(ax, (3.1, 2.2), (4.2, 2.2), INK, 2.4, ms=17); T(ax, 3.65, 2.65, "heat Q", RED, 10); T(ax, 3.7, -.9, "(a) by heating (piston fixed)", fs=10.5)
    for x, l, s in ((8.9, 2.4, "100 °C"), (13.0, 1.2, "200 °C")):
        cylv(ax, x, .9, 2.0, 3.0, l, rod=False); [dot(ax, (x + .2 + 1.6 * a, 1.05 + (l - .3) * b), c=BLUE, r=3.4) for a, b in rng.uniform(0, 1, (12, 2))]; T(ax, x + 1.0, .9 + l / 2, s, RED, 11, bg=GAS); V(ax, (x + 1, 4.5), (x + 1, 1.2 + l), RED, 3.2, ms=17); T(ax, x + 1.4, 4.2, "F", RED)
    V(ax, (11.3, 2.2), (12.5, 2.2), INK, 2.4, ms=17); T(ax, 11.9, 2.65, "work W", RED, 10); T(ax, 12.0, -.9, "(b) by quick compression (insulated)", fs=10.5); return save(fig, path)


def work(path):
    fig, ax = canvas(W, None, (0, 15.8), (-1.5, 3.3))
    for x, out, s in ((.4, 1, "(a) piston moves out: W > 0"), (6.0, 0, "(b) piston moves in: W < 0")):
        cylh(ax, x, 0, 3.8, 2.0, 2.5); y1, y2 = 1.45, .55; a, b = (1.2, .7) if out else (.7, 1.3); V(ax, (x + 2.3 - a, y1), (x + 2.35, y1), BLUE, 2, ms=12); V(ax, (x + 2.3, y2), (x + 2.3 - b, y2), BLUE, 2, ms=12); dot(ax, (x + 2.3 - a, y1), c=BLUE, r=6); dot(ax, (x + 2.3, y2), c=BLUE, r=6); T(ax, x + .55, y1 + .2, "before", fs=9) if out else T(ax, x + .75, y1 + .2, "before", fs=9); T(ax, x + .5, y2 - .1, "after", fs=9); V(ax, (x + 3.1, 2.5) if out else (x + 4.3, 2.5), (x + 4.3, 2.5) if out else (x + 3.1, 2.5), RED, 2.6); T(ax, x + 3.7, 2.95, "piston", RED, 10); T(ax, x + 2.1, -.9, s, fs=10.5)
    x = 11.4; cylh(ax, x, 0, 3.6, 2.0, 2.0); rect(ax, x + 2.7, .03, .26, 1.94, fc="none", ls="--", ec=GREY, z=3); V(ax, (x + .7, 1.0), (x + 1.98, 1.0), RED, 2.8); T(ax, x + .95, 1.4, "F = pA", RED, 11); dim(ax, (x + 2.13, 2.4), (x + 2.83, 2.4), "", bg=None); T(ax, x + 2.5, 2.8, "dx"); T(ax, x + 1.0, .4, "gas, p", BLUE, 10); T(ax, x + 1.9, -.9, "(c) dW = pA dx = p dV", fs=10.5); return save(fig, path)


def firstlaw(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.9, 3.4))
    for x, q, w, qs, ws, u, s in ((2.6, 1, 1, "Q = + 200 J", "W = + 100 J", "ΔU = + 100 J", "(a) U increases"), (7.8, -1, -1, "Q = – 200 J", "W = – 100 J", "ΔU = – 100 J", "(b) U decreases"), (13.0, 1, 1, "Q = + 200 J", "W = + 200 J", "ΔU = 0", "(c) U unchanged")):
        blob(ax, x, 1.0, 1.15, .85); T(ax, x, 1.0, "system", fs=10.5); a, b = (x - 2.1, 1.0), (x - .95, 1.0); fat(ax, a if q > 0 else b, b if q > 0 else a, RED, 9); a, b = (x + .95, 1.0), (x + 2.1, 1.0); fat(ax, a if w > 0 else b, b if w > 0 else a, BLUE, 9 if "200" in ws else 6); T(ax, x - 1.3, 2.3, qs, RED, 10); T(ax, x + 1.3, 2.75, ws, BLUE, 10); T(ax, x, -.5, u, GREEN, 12); T(ax, x, -1.2, s, fs=10.5)
    return save(fig, path)


def noneq(path):
    fig, ax = canvas(5.6, None, (0, 11.2), (-1.0, 3.6)); circ(ax, (2.2, 1.6), 1.35, fc=GAS, lw=3); T(ax, 2.2, 1.6, "air at high p\nequilibrium", fs=10); V(ax, (4.0, 1.6), (5.4, 1.6), INK, 2.4, ms=17); T(ax, 4.7, 2.05, "puncture", RED, 10)
    t = np.radians(np.linspace(20, 340, 100)); ax.plot(7.4 + (1.2 + .12 * np.cos(4 * t)) * np.cos(t), 1.5 + (1.0 + .1 * np.sin(5 * t)) * np.sin(t), color=INK, lw=3); T(ax, 7.1, 1.5, "p and T not\nuniform", fs=9.5)
    for a, l in ((-28, 1.6), (0, 2.0), (28, 1.6)): V(ax, tuple(P2((8.4, 1.5), .15, a)), tuple(P2((8.4, 1.5), l, a)), BLUE, 2.2)
    T(ax, 2.2, -.5, "(a) equilibrium state", fs=10.5); T(ax, 8.0, -.5, "(b) non-equilibrium state", fs=10.5); return save(fig, path)


def areas(path):
    fig, ax = canvas(W, None, (0, 15.8), (-2.0, 4.2)); v = np.linspace(1.0, 3.0, 60)
    for x, d, s, e in ((.9, 1, "(a) expansion", "W > 0"), (6.2, -1, "(b) compression", "W < 0")):
        O = (x, 0); pv(ax, O, 4.0, 3.6); y = 3.0 / v; X = x + v; fillu(ax, X, y, 0, "#CFE0F2" if d > 0 else "#F6D2CC"); curve(ax, X[::d], y[::d], RED, 2.4, arrow=.5); a, b = (X[0], y[0]), (X[-1], y[-1]); L(ax, (X[0], 0), a, c=GREY, ls="--", lw=1); L(ax, (X[-1], 0), b, c=GREY, ls="--", lw=1); dot(ax, a, b); q = (a, b) if d > 0 else (b, a)
        T(ax, q[0][0] + (.0 if d > 0 else .25), q[0][1] + .3, "1"); T(ax, q[1][0] + (.25 if d > 0 else 0), q[1][1] + .3, "2"); T(ax, q[0][0], -.32, "$V_1$", fs=12); T(ax, q[1][0], -.32, "$V_2$", fs=12); T(ax, x + 1.8, .65, "area = W", fs=10); T(ax, x + 2.0, -1.0, s, fs=10.5); T(ax, x + 2.0, -1.6, e, RED, 11)
    O = (11.5, 0); pv(ax, O, 4.0, 3.6); fillu(ax, np.array([12.5, 14.5]), np.array([2.2, 2.2]), 0); curve(ax, np.linspace(12.5, 14.5, 30), np.full(30, 2.2), RED, 2.4, arrow=.5); L(ax, (12.5, 0), (12.5, 2.2), c=GREY, ls="--", lw=1); L(ax, (14.5, 0), (14.5, 2.2), c=GREY, ls="--", lw=1); L(ax, (11.5, 2.2), (12.5, 2.2), c=GREY, ls="--", lw=1); dot(ax, (12.5, 2.2), (14.5, 2.2)); T(ax, 12.5, 2.55, "1"); T(ax, 14.5, 2.55, "2"); T(ax, 12.5, -.32, "$V_i$", fs=12); T(ax, 14.5, -.32, "$V_f$", fs=12); T(ax, 13.5, 1.1, "$p(V_f-V_i)$", fs=11.5); T(ax, 13.5, -1.0, "(c) constant pressure", fs=10.5); T(ax, 13.5, -1.6, "W > 0", RED, 11); return save(fig, path)


def paths(path):
    fig, ax = canvas(W, None, (0, 17.6), (-1.7, 3.9)); v = np.linspace(.8, 2.8, 50); f = lambda v: 2.24 / v
    for i, x in enumerate((.8, 5.3, 9.8, 14.3)):
        O = (x, 0); pv(ax, O, 3.3, 3.4); A, B, C, D = (x + .8, 2.8), (x + 2.8, .8), (x + 2.8, 2.8), (x + .8, .8)
        if i == 1: fillu(ax, x + v, f(v), 0)
        if i == 2: fillu(ax, np.array([A[0], C[0]]), np.array([2.8, 2.8]), 0)
        if i == 3: fillu(ax, np.array([D[0], B[0]]), np.array([.8, .8]), 0)
        if i in (0, 1): curve(ax, x + v, f(v), RED, 2.2, arrow=.45); T(ax, x + 1.8, 1.65, "1", RED)
        if i in (0, 2): ray(ax, A, C, BLUE, 2.2, .55); ray(ax, C, B, BLUE, 2.2, .55); T(ax, x + 1.8, 3.1, "2", BLUE); T(ax, C[0] + .25, 3.05, "C", fs=10)
        if i in (0, 3): ray(ax, A, D, GREEN, 2.2, .55); ray(ax, D, B, GREEN, 2.2, .55); T(ax, x + 1.6, .48, "3", GREEN); T(ax, D[0] - .25, .6, "D", fs=10)
        dot(ax, A, B); T(ax, A[0] - .1, 3.12, "A", fs=11); T(ax, B[0] + .3, .95, "B", fs=11); L(ax, (A[0], 0), A, c=GREY, ls="--", lw=.9, z=1); L(ax, (B[0], 0), B, c=GREY, ls="--", lw=.9, z=1); T(ax, A[0], -.32, "$V_i$", fs=11); T(ax, B[0], -.32, "$V_f$", fs=11); T(ax, x - .3, 2.8, "$p_i$", fs=11); T(ax, x - .3, .8, "$p_f$", fs=11); L(ax, (x, 2.8), A, c=GREY, ls="--", lw=.9, z=1); L(ax, (x, .8), D, c=GREY, ls="--", lw=.9, z=1); T(ax, x + 1.7, -1.15, ("(a) three paths", "(b) path 1", "(c) path 2: most work", "(d) path 3: least work")[i], fs=9.6)
    return save(fig, path)


def free(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.6, 4.6))
    for x, l, s in ((.7, 1.1, "$V_i$"), (4.3, 2.2, "$V_f$")): cylv(ax, x, .9, 2.0, 3.0, l); T(ax, x + 1, .9 + l / 2, s, fs=13)
    for k in (.5, 1.0, 1.5): flame(ax, 4.3 + k, 0)
    V(ax, (2.95, 2.2), (4.05, 2.2), INK, 2.4, ms=17); V(ax, (6.7, 2.4), (6.7, 3.6), RED, 2.4); T(ax, 7.2, 3.0, "W", RED); T(ax, 3.6, -.6, "(a) slow isothermal expansion", fs=10.5); T(ax, 3.6, -1.2, "Q > 0, W > 0", RED, 11)
    for x, two in ((8.8, 1), (12.6, 0)):
        rect(ax, x - .28, .32, 2.56, 3.36, fc="#E9D8B8", ec="#B08D57", lw=1.6, z=0); rect(ax, x, .6, 2.0, 2.8, fc="white", lw=2.2, z=1); rect(ax, x, .6, 2.0, 1.2 if two else 2.8, fc=GAS, lw=1.6, z=1)
        if two: L(ax, (x, 1.8), (x + 2, 1.8), c=RED, lw=2.6); T(ax, x + 1, 2.6, "Y: vacuum\n$V_i'$", fs=10.5); T(ax, x + 1, 1.2, "X: gas $V_i$", fs=10.5)
        else: T(ax, x + 1, 2.0, "$V_f=V_i+V_i'$", fs=11)
    V(ax, (11.25, 2.0), (12.2, 2.0), INK, 2.4, ms=17); T(ax, 11.6, 4.1, "insulation", "#8A6A35", 10); T(ax, 11.6, -.6, "(b) free expansion: partition broken", fs=10.5); T(ax, 11.6, -1.2, "Q = 0, W = 0, ΔU = 0", RED, 11); return save(fig, path)


def revirr(path):
    fig, ax = canvas(5.8, None, (0, 11.6), (-1.3, 4.0)); v = np.linspace(.7, 3.2, 60)
    for x in (.9, 6.9):
        O = (x, 0); pv(ax, O, 4.1, 3.5); f = 2.1 / v; curve(ax, x + v, f, RED, 2.3, arrow=.35 if x > 2 else (.3,)); A, B = (x + .7, 3.0), (x + 3.2, f[-1]); dot(ax, A, B); T(ax, A[0] + .15, 3.3, "A"); T(ax, B[0] + .25, .9, "B")
        if x < 2: curve(ax, (x + v)[::-1], f[::-1], RED, 0, arrow=.35); i = 34; V(ax, (x + v[i], f[i]), (x + v[i - 1], f[i - 1]), BLUE, 2.3, ms=15)
        else: ray(ax, B, A, BLUE, 2.2, .5)
        L(ax, (A[0], 0), A, c=GREY, ls="--", lw=1); L(ax, (B[0], 0), B, c=GREY, ls="--", lw=1); T(ax, A[0], -.32, "$V_i$", fs=11); T(ax, B[0], -.32, "$V_f$", fs=11)
    T(ax, 2.9, -1.0, "(a) reversible: same path back", fs=10.5); T(ax, 8.9, -1.0, "(b) irreversible: different path", fs=10.5); return save(fig, path)


def four(path):
    fig, ax = canvas(W, None, (0, 17.6), (-2.3, 3.9)); v = np.linspace(.8, 2.9, 60)
    for x, n, e in ((.8, "(a) isothermal", "ΔT = 0"), (5.3, "(b) isobaric", "Δp = 0"), (9.8, "(c) isochoric", "ΔV = 0"), (14.3, "(d) adiabatic", "Q = 0")):
        O = (x, 0); pv(ax, O, 3.3, 3.4)
        if "iso" in n and "therm" in n or "adia" in n:
            g = 1.0 if "therm" in n else 1.5; y = 2.9 * (.8 / v)**g; curve(ax, x + v, y, RED, 2.4, arrow=.45); A, B = (x + .8, 2.9), (x + 2.9, y[-1]); lab = ("$V_i$", "$V_f$", "$p_i$", "$p_f$")
        elif "bar" in n: A, B = (x + .8, 1.9), (x + 2.8, 1.9); ray(ax, A, B, RED, 2.4, .55); lab = ("$V_i$", "$V_f$", "p", "")
        else: A, B = (x + 1.6, 2.8), (x + 1.6, .9); ray(ax, A, B, RED, 2.4, .55); lab = ("V", "", "$p_i$", "$p_f$")
        drop(ax, O, A, lab[0], lab[2]); drop(ax, O, B, lab[1], lab[3]); dot(ax, A, B); T(ax, A[0] + (.1 if A[0] != B[0] else .3), A[1] + (.32 if A[0] != B[0] else 0), "A", fs=11); T(ax, B[0] + (.1 if A[0] != B[0] else .3), B[1] + (.32 if A[0] != B[0] else 0), "B", fs=11); T(ax, x + 1.6, -1.1, n, fs=10); T(ax, x + 1.6, -1.8, e, RED, 11)
    return save(fig, path)


def compare(path):
    fig, ax = canvas(6.6, None, (0, 13.2), (-1.4, 4.5)); v = np.linspace(1.4, 4.2, 60); v2 = np.linspace(.85, 4.2, 90)
    O = (.9, 0); pv(ax, O, 5.0, 4.0); c = 2.2; curve(ax, .9 + v2, 2.0 * (1.9 / v2), BLUE, 2.4); m = 2.0 * (1.9 / v2)**1.6; k = m < 4.0; curve(ax, .9 + v2[k], m[k], RED, 2.4); dot(ax, (2.8, 2.0)); T(ax, 3.05, 2.3, "P"); T(ax, 5.2, 1.3, "isotherm", BLUE, 10.5); T(ax, 4.2, .35, "adiabat", RED, 10.5); T(ax, 3.3, -.95, "(a) adiabat is steeper (slope γ times)", fs=10.5)
    x = 7.6; O = (x, 0); pv(ax, O, 5.0, 4.0); v = np.linspace(1.0, 3.8, 60); A = (x + 1.0, 3.2); L(ax, A, (x + 3.8, 3.2), c=GREEN, lw=2.4); curve(ax, x + v, 3.2 / v, BLUE, 2.4); curve(ax, x + v, 3.2 / v**1.6, RED, 2.4); L(ax, A, (A[0], .5), c=ORANGE, lw=2.4); L(ax, (x + 3.8, 0), (x + 3.8, 3.2), c=GREY, ls="--", lw=1); dot(ax, A); T(ax, A[0], 3.5, "A"); T(ax, x + 3.0, 3.5, "isobaric", GREEN, 10.5); T(ax, x + 2.9, 1.55, "isothermal", BLUE, 10.5); T(ax, x + 2.3, .4, "adiabatic", RED, 10.5); T(ax, x + .72, 1.6, "isochoric", ORANGE, 10.5, rot=90); T(ax, x + 1.0, -.32, "$V_i$", fs=11); T(ax, x + 3.8, -.32, "$V_f$", fs=11); T(ax, x + 2.4, -.95, "(b) four processes from A", fs=10.5); return save(fig, path)


def cyclic(path):
    fig, ax = canvas(W, None, (0, 16.4), (-1.6, 4.1)); t = np.linspace(0, 1, 60)
    def bez(P, Q, R): P, Q, R = map(np.array, (P, Q, R)); return ((1 - t)**2)[:, None] * P + (2 * t * (1 - t))[:, None] * Q + (t**2)[:, None] * R
    for x, d, s, e in ((.8, -1, "(a) anticlockwise", "W < 0"), (6.0, 1, "(b) clockwise", "W > 0")):
        O = (x, 0); pv(ax, O, 4.1, 3.6); A, B = (x + .8, 3.0), (x + 3.3, .9); lo = bez(A, (x + 1.2, .9), B); up = bez(A, (x + 3.0, 3.1), B); ax.fill(np.r_[lo[:, 0], up[::-1, 0]], np.r_[lo[:, 1], up[::-1, 1]], color="#F6D2CC" if d < 0 else "#CFE0F2", zorder=0); lo2, up2 = (lo, up[::-1]) if d < 0 else (lo[::-1], up); curve(ax, lo2[:, 0], lo2[:, 1], RED, 2.3, arrow=.5); curve(ax, up2[:, 0], up2[:, 1], BLUE, 2.3, arrow=.5); dot(ax, A, B); T(ax, A[0], 3.3, "A"); T(ax, B[0] + .28, .85, "B"); T(ax, x + 1.25, 1.35, "1", RED); T(ax, x + 3.05, 2.55, "2", BLUE); L(ax, (A[0], 0), A, c=GREY, ls="--", lw=1, z=1); L(ax, (B[0], 0), B, c=GREY, ls="--", lw=1, z=1); T(ax, A[0], -.32, "$V_i$", fs=11); T(ax, B[0], -.32, "$V_f$", fs=11); T(ax, x + 2.0, -.95, s + ": " + e, fs=10.5)
    T(ax, 13.6, 3.6, "area of the loop\n= net work W = Q", fs=11); T(ax, 13.6, 2.3, "ΔU = 0 for\nevery cycle", GREEN, 11); return save(fig, path)


def vtex(path):
    fig, ax = canvas(5.6, None, (0, 11.2), (-1.3, 4.0)); O = (.9, 0); axes(ax, O, 4.1, 3.5, "T", "V"); A, B, C = (2.1, 1.1), (4.17, 3.0), (2.1, 3.0); L(ax, O, A, c=GREY, ls="--", lw=1)
    for p, q in ((A, B), (B, C), (C, A)): ray(ax, p, q, RED, 2.3, .55)
    drop(ax, O, A, "$T_1$", "$V_1$"); drop(ax, O, C, None, "$V_2$"); drop(ax, O, B, "$T_2$"); dot(ax, A, B, C); T(ax, 2.4, .95, "A"); T(ax, 4.45, 3.1, "B"); T(ax, 1.95, 3.32, "C"); T(ax, 2.9, -1.0, "(a) V–T diagram", fs=10.5)
    O = (6.6, 0); pv(ax, O, 4.3, 3.5); A, B, C = (7.6, 3.0), (10.2, 3.0), (10.2, 3.0 * 1.0 / 3.6); v = np.linspace(3.6, 1.0, 60); ray(ax, A, B, RED, 2.3, .55); ray(ax, B, C, RED, 2.3, .55); curve(ax, 6.6 + v, 3.0 / v, RED, 2.3, arrow=.5); dot(ax, A, B, C); T(ax, 7.5, 3.3, "A"); T(ax, 10.45, 3.2, "B"); T(ax, 10.5, .8, "C"); T(ax, 8.9, 3.3, "isobaric", BLUE, 9.5); T(ax, 10.45, 1.9, "isochoric", BLUE, 9.5, rot=90); T(ax, 8.0, 1.05, "isothermal", BLUE, 9.5); T(ax, 8.7, -1.0, "(b) p–V diagram", fs=10.5); return save(fig, path)


def flow(ax, x, y, wC, wW, th, tc, fr=False, h=1.4, r=.35, labs=("$Q_H$", "$W$", "$Q_C$"), cold=True, hot=True, bw=2.6):
    """engine (fr=False) or refrigerator (fr=True) energy-flow diagram; hot reservoir at the top"""
    w = wC + wW; x0 = x - w / 2; yt, yj, yb = y + 2 * h, y + h, y; G = "#A9A9A9"; t = np.radians(np.linspace(180, 270, 30)); c = (x0 + w + r, yj); hd = .3
    if hot: rect(ax, x - bw / 2, yt, bw, .75, fc=HOT, lw=1.6); T(ax, x, yt + .38, th, "white", 10)
    if cold: rect(ax, x - bw / 2, yb - .75, bw, .75, fc=COLD, lw=1.6); T(ax, x, yb - .38, tc, INK, 10)
    rect(ax, x0, yj, w, h - (hd if fr else 0), fc=G, ec="none", z=1)
    if fr: poly(ax, [(x0 - .15, yt - hd), (x0 + w + .15, yt - hd), (x0 + w / 2, yt)], fc=G, ec="none", z=1)
    if wC: b = yb + (0 if fr else hd); rect(ax, x0, b, wC, yj - b + .02, fc=G, ec="none", z=1)
    if wC and not fr: poly(ax, [(x0 - .15, b), (x0 + wC + .15, b), (x0 + wC / 2, yb)], fc=G, ec="none", z=1)
    if wW:
        o = [(c[0] + (r + wW) * np.cos(a), c[1] + (r + wW) * np.sin(a)) for a in t]; i = [(c[0] + r * np.cos(a), c[1] + r * np.sin(a)) for a in t[::-1]]; poly(ax, o + i, fc=G, ec="none", z=1); X = c[0] + (.45 if not fr else .8); ym = yj - r - wW / 2; rect(ax, c[0] - .01, ym - wW / 2, X - c[0], wW, fc=G, ec="none", z=1)
        if not fr: poly(ax, [(X, ym - wW / 2 - .15), (X, ym + wW / 2 + .15), (X + .35, ym)], fc=G, ec="none", z=1)
        T(ax, X + (.7 if not fr else .35), ym, labs[1], BLUE, 13)
        if fr: V(ax, (X - .05, ym), (X - .65, ym), "white", 2, z=5, ms=12)
    T(ax, x, yj + h * .55, labs[0], RED if hot else INK, 13) if labs[0] else None
    if wC: T(ax, x0 - .45, yb + h * .5, labs[2], INK, 13)


def engine(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.9, 4.2)); flow(ax, 2.8, .2, .65, .75, "hot reservoir $T_H$", "cold reservoir $T_C$", bw=3.2); circ(ax, (3.0, 1.6), .95, ec=INK, lw=1.4, z=5); T(ax, .9, 1.8, "engine", fs=10.5); L(ax, (1.45, 1.8), (2.05, 1.7), lw=1); T(ax, 3.2, -1.5, "(a) energy flow: $W=|Q_H|-|Q_C|$", fs=10.5)
    O = (7.8, -.4); pv(ax, O, 6.4, 4.2); v = np.linspace(1.3, 4.3, 60); hi = 4.75 / v**1.15; lo = 2.0 / v**1.15; X = O[0] + v; ax.fill_between(X, O[1] + lo, O[1] + hi, color="#CFE0F2", zorder=0); curve(ax, X, O[1] + hi, RED, 2.3, arrow=.45); curve(ax, X[::-1], O[1] + lo[::-1], BLUE, 2.3, arrow=.5); A, B, C, D = (X[0], O[1] + lo[0]), (X[0], O[1] + hi[0]), (X[-1], O[1] + hi[-1]), (X[-1], O[1] + lo[-1]); ray(ax, A, B, ORANGE, 2.3, .55); ray(ax, C, D, GREEN, 2.3, .65); dot(ax, A, B, C, D)
    T(ax, A[0] - .3, A[1], "A"); T(ax, B[0] - .1, B[1] + .3, "B"); T(ax, C[0] + .3, C[1] + .1, "C"); T(ax, D[0] + .3, D[1], "D"); T(ax, 8.45, 2.0, "heat\nabsorbed", ORANGE, 9.5) if 0 else T(ax, 8.75, 1.9, "heat\nabsorbed", ORANGE, 9.2, ha="right") if 0 else T(ax, 8.8, 2.05, "heat absorbed", ORANGE, 9.5, rot=90); T(ax, 11.4, 2.2, "work done by gas", RED, 10); T(ax, 13.3, .15, "heat rejected", GREEN, 9.5) if 0 else T(ax, 13.45, .28, "heat\nrejected", GREEN, 9.5); T(ax, 9.95, -.05, "work done on gas", BLUE, 9.2); T(ax, 10.7, 1.05, "area = W", fs=10.5); T(ax, 10.8, -1.5, "(b) p–V diagram of a heat engine", fs=10.5); return save(fig, path)


def serp(ax, x, y, w, n, dy, c, lw=3.2):
    """serpentine coil going down from (x, y); returns the end point"""
    P = [(x, y)]
    for i in range(n): P += [(x + (w if i % 2 == 0 else 0), y - i * dy), (x + (w if i % 2 == 0 else 0), y - (i + 1) * dy)]
    P.append((x, P[-1][1])); L(ax, *P, c=c, lw=lw, z=3); return P[-1]
def fridge(path):
    fig, ax = canvas(W, None, (0, 14.8), (-1.6, 5.6)); rect(ax, .6, -.1, 4.0, 5.2, fc="#EAF2FB", lw=2.4); T(ax, 2.6, .4, "inside of refrigerator (cold)", BLUE, 9.5); B, R = BLUE, RED
    e = serp(ax, 1.4, 4.2, 1.7, 6, .45, B); q = serp(ax, 12.0, 4.2, -1.7, 6, .45, R); L(ax, (1.4, 4.2), (1.4, 4.7), (6.6, 4.7), c=B, lw=3.2); L(ax, (7.4, 4.7), (12.0, 4.7), (12.0, 4.2), c=R, lw=3.2); L(ax, e, (1.4, .95), (6.0, .95), c=B, lw=3.2); L(ax, q, (12.0, .95), (8.0, .95), c=R, lw=3.2)
    poly(ax, [(6.6, 5.0), (6.6, 4.4), (7.4, 5.0), (7.4, 4.4)], fc=LY, z=4); T(ax, 7.0, 5.3, "expansion valve", fs=10); circ(ax, (7.0, .95), .95, fc=LGR, lw=2, z=4); T(ax, 7.0, .95, "comp-\nressor", fs=9.5); V(ax, (7.0, -1.0), (7.0, -.02), GREEN, 3, ms=17); T(ax, 7.4, -.75, "work W", GREEN, 10.5, ha="left")
    V(ax, (9.4, 4.7), (8.8, 4.7), R, 3, ms=20); V(ax, (5.6, 4.7), (5.0, 4.7), B, 3, ms=20); V(ax, (4.9, .95), (5.6, .95), B, 3, ms=20); V(ax, (9.0, .95), (9.7, .95), R, 3, ms=20)
    T(ax, 3.7, 3.5, "evaporator\ncoil", BLUE, 9.5); T(ax, 9.3, 3.4, "condenser\ncoil", RED, 9.5); T(ax, 6.0, 2.6, "low p", BLUE, 10); T(ax, 8.2, 2.6, "high p", RED, 10); fat(ax, (.0, 3.0), (1.25, 3.0), BLUE, 6); T(ax, .75, 2.45, "$Q_C$", BLUE, 13); fat(ax, (12.2, 3.0), (13.6, 3.0), RED, 7); T(ax, 13.9, 3.45, "$Q_H$ to room", RED, 11); 
    for p, s in (((6.2, 4.2), "1"), ((2.25, 4.45), "2"), ((8.1, 1.7), "3"), ((11.2, 4.45), "4")): circ(ax, p, .2, fc="white", ec=INK, lw=1.2, z=6); T(ax, *p, s, fs=9, zorder=8)
    return save(fig, path)


def fridgeflow(path):
    fig, ax = canvas(W, None, (0, 15.0), (-1.9, 4.2)); flow(ax, 2.6, .2, .8, .55, "hot reservoir $T_H$", "cold reservoir $T_C$", fr=True, bw=3.2); T(ax, 3.0, -1.5, "(a) $|Q_H|=|Q_C|+|W|$", fs=11)
    for x, inn, s in ((6.8, 1, "(b) air conditioner"), (11.6, 0, "(c) heat pump")):
        poly(ax, [(x, .2), (x + 2.4, .2), (x + 2.4, 2.2), (x + 1.2, 3.2), (x, 2.2)], fc="#EAF2FB" if inn else "#FBE9E2", lw=2); T(ax, x + 1.0, 2.45, "room", fs=10); a, b = (x + .45, x + 2.75); serp(ax, a, 1.9, .5, 4, .3, BLUE if inn else RED, 2.4); serp(ax, b, 1.9, .5, 4, .3, RED if inn else BLUE, 2.4)
        p, q = (x + 1.1, 1.3), (x + 2.75 - .08, 1.3); V(ax, p if inn else q, q if inn else p, ORANGE, 3, ms=17); T(ax, x + 1.75, 1.65, "heat", ORANGE, 9.5); T(ax, x + .72, .4, "evaporator" if inn else "condenser", BLUE if inn else RED, 8.2) if 0 else None; T(ax, x + 1.2, -.3, ("evaporator inside" if inn else "condenser inside"), BLUE if inn else RED, 9.5); T(ax, x + 1.9, -.8, ("condenser outside" if inn else "evaporator outside"), RED if inn else BLUE, 9.5); T(ax, x + 1.7, -1.5, s, fs=10.5)
    return save(fig, path)


def limits(path):
    fig, ax = canvas(6.0, None, (0, 12.0), (-1.9, 4.2)); hatch(ax, (.6, -.4), (5.0, -.4), -1, 14, .25); 
    for x, y, n, s in ((1.7, 3.2, "A", "h"), (3.7, 1.4, "B", "h/2")): rect(ax, x - .45, y, .9, .45, fc=LGR); T(ax, x, y + .22, n); dim(ax, (x, -.4), (x, y), s)
    T(ax, 2.8, -1.5, "(a) half the height, half the energy", fs=10); flow(ax, 8.6, .2, .65, .65, "800 K", "400 K", bw=3.0); T(ax, 9.0, -1.5, "(b) maximum efficiency 50%", fs=10); return save(fig, path)


def second(path):
    fig, ax = canvas(W, None, (0, 17.6), (-2.5, 4.2)); flow(ax, 2.0, .2, .6, .7, "hot", "cold", bw=2.6); flow(ax, 6.2, .2, 0, 1.1, "hot", "cold", bw=2.6); flow(ax, 10.6, .2, .75, .55, "hot", "cold", fr=True, bw=2.6); flow(ax, 15.2, .2, 1.0, 0, "hot", "cold", fr=True, bw=2.6)
    for x, a, b, c in ((2.2, "(a) real engine", "possible", GREEN), (6.5, "(b) perfect engine", "impossible", RED), (10.9, "(c) real refrigerator", "possible", GREEN), (15.2, "(d) perfect refrigerator", "impossible", RED)):
        T(ax, x, -1.3, a, fs=10); T(ax, x, -2.0, b, c, 11)
    for x in (6.5, 15.2): L(ax, (x - 1.2, .4), (x + 1.2, 2.8), c=RED, lw=3, z=8, alpha=.75); L(ax, (x - 1.2, 2.8), (x + 1.2, .4), c=RED, lw=3, z=8, alpha=.75)
    return save(fig, path)


def carnot(path):
    fig, ax = canvas(6.4, None, (-.2, 12.4), (-1.0, 7.4)); g, TH, TC = 1.4, 13.0, 8.4; V1, V2 = 2.6, 5.4; k = (TH / TC)**(1 / (g - 1)); k = 1.75; TC = TH / k**(g - 1); V4, V3 = V1 * k, V2 * k; s = 1.0; O = (.8, 0); axes(ax, O, 11.2, 6.8, "V", "p"); iso = lambda v, T: T * 1.15 / v; adi = lambda v, v0, T0: T0 * 1.15 / v0 * (v0 / v)**g
    a = np.linspace(V1, V2, 50); b = np.linspace(V2, V3, 50); c = np.linspace(V3, V4, 50); d = np.linspace(V4, V1, 50); X = np.r_[a, b, c, d]; Y = np.r_[iso(a, TH), adi(b, V2, TH), iso(c, TC), adi(d, V1, TH)]; ax.fill(O[0] + X, Y, color="#E3EDF8", zorder=0)
    curve(ax, O[0] + a, iso(a, TH), RED, 2.6, arrow=.5); curve(ax, O[0] + b, adi(b, V2, TH), GREEN, 2.6, arrow=.5); curve(ax, O[0] + c, iso(c, TC), BLUE, 2.6, arrow=.5); curve(ax, O[0] + d, adi(d, V1, TH), ORANGE, 2.6, arrow=.5)
    e = np.linspace(2.3, V1, 10); L(ax, *zip(O[0] + e, iso(e, TH)), c=RED, ls=":", lw=1.4); e = np.linspace(V2, 7.6, 20); L(ax, *zip(O[0] + e, iso(e, TH)), c=RED, ls=":", lw=1.4); T(ax, O[0] + 8.0, iso(7.6, TH) + .05, "$T_H$", RED, 13); e = np.linspace(V3, 10.4, 10); L(ax, *zip(O[0] + e, iso(e, TC)), c=BLUE, ls=":", lw=1.4); T(ax, O[0] + 10.8, iso(10.4, TC), "$T_C$", BLUE, 13)
    P = {"A": (V1, iso(V1, TH)), "B": (V2, iso(V2, TH)), "C": (V3, iso(V3, TC)), "D": (V4, iso(V4, TC))}
    for (n, (v, p)), i, o in zip(P.items(), "1234", ((.55, .25), (.35, .3), (.1, .35), (-.3, -.3))): q = (O[0] + v, p); dot(ax, q); T(ax, q[0] + o[0], q[1] + o[1], n, fs=13); L(ax, (q[0], 0), q, c=GREY, ls="--", lw=.9, z=1); T(ax, q[0], -.35, f"$V_{i}$", fs=12)
    V(ax, (O[0] + 4.3, 5.6), (O[0] + 4.0, 4.1), RED, 3, ms=17); T(ax, O[0] + 5.6, 5.9, "$Q_H$ absorbed from source", RED, 11.5); m = (V3 + V4) / 2; V(ax, (O[0] + m - .4, iso(m, TC) - .05), (O[0] + m - .6, .35), BLUE, 3, ms=17); T(ax, O[0] + m + .75, .55, "$Q_C$ to sink", BLUE, 11)
    T(ax, O[0] + 5.35, 3.65, "isothermal\nexpansion", RED, 9.5); T(ax, O[0] + 7.7, 2.75 - .35, "adiabatic\nexpansion", GREEN, 9.5) if 0 else T(ax, O[0] + 8.0, 1.62 + .7, "", fs=9); T(ax, O[0] + 7.55, 1.4 + .0, "adiabatic expansion", GREEN, 9.5, ha="left") if 0 else None; T(ax, O[0] + 4.9, 2.55, "W", fs=14); T(ax, O[0] + 2.25, 3.0, "adiabatic\ncompression", ORANGE, 9.5); T(ax, O[0] + 7.2, 2.55 - .1, "", fs=9); T(ax, O[0] + 9.2, 2.5, "adiabatic\nexpansion", GREEN, 9.5); V(ax, (O[0] + 8.4, 2.3), (O[0] + 7.3, 1.75), GREEN, 1.2, ms=9); T(ax, O[0] + 5.9, 1.3, "isothermal\ncompression", BLUE, 9.5) if 0 else T(ax, O[0] + 3.4, 1.2, "isothermal\ncompression", BLUE, 9.5); V(ax, (O[0] + 4.3, 1.2), (O[0] + 5.8, 1.72), BLUE, 1.2, ms=9); return save(fig, path)


def steps(path):
    """four strokes of the Carnot engine"""
    fig, ax = canvas(W, None, (0, 15.8), (-2.0, 4.6))
    for i, (l, st, n, q, up, c) in enumerate(((1.7, "source $T_H$", "A→B isothermal\nexpansion", "$Q_H$ in", 1, HOT), (2.4, "insulator", "B→C adiabatic\nexpansion", "Q = 0", 1, "#E9D8B8"), (1.6, "sink $T_C$", "C→D isothermal\ncompression", "$Q_C$ out", -1, COLD), (1.0, "insulator", "D→A adiabatic\ncompression", "Q = 0", -1, "#E9D8B8"))):
        x = .7 + 3.9 * i; cylv(ax, x, .6, 2.2, 3.1, l, rod=False, fc=("#F7CFC8", "#E7DDE6", GAS, "#DADCE9")[i]); rect(ax, x - .3, -.1, 2.8, .62, fc=c, lw=1.6); T(ax, x + 1.1, .2, st, fs=10); a, b = (x + 1.1, 2.75 + .3 * (i == 1)), (x + 1.1, 3.95 + .2 * (i == 1)); a = (x + 1.1, .6 + l + .3); b = (x + 1.1, a[1] + 1.0); V(ax, a if up > 0 else b, b if up > 0 else a, RED if up > 0 else BLUE, 2.8, ms=16); T(ax, x + 1.1, .6 + l / 2, q, fs=11); T(ax, x + 1.1, -1.0, n, fs=10)
        T(ax, x + 1.75, a[1] + .7, "W > 0" if up > 0 else "W < 0", RED if up > 0 else BLUE, 9.5)
    return save(fig, path)


def stirling(path):
    fig, ax = canvas(5.6, None, (-.2, 9.2), (-1.0, 6.2)); O = (.8, 0); axes(ax, O, 7.8, 5.7, "V", "p"); v = np.linspace(1.8, 5.2, 60); hi, lo = 9.2 / v, 5.0 / v; X = O[0] + v; ax.fill_between(X, lo, hi, color="#E3EDF8", zorder=0); curve(ax, X, hi, RED, 2.5, arrow=.5); curve(ax, X[::-1], lo[::-1], BLUE, 2.5, arrow=.5); A, B, C, D = (X[0], hi[0]), (X[-1], hi[-1]), (X[-1], lo[-1]), (X[0], lo[0]); ray(ax, B, C, GREEN, 2.5, .6); ray(ax, D, A, ORANGE, 2.5, .55); dot(ax, A, B, C, D)
    for p, s, o in ((A, "A", (.3, .2)), (B, "B", (.1, .32)), (C, "C", (.1, -.3)), (D, "D", (-.3, -.1))): T(ax, p[0] + o[0], p[1] + o[1], s, fs=13)
    e = np.linspace(5.2, 6.4, 8); L(ax, *zip(O[0] + e, 9.2 / e), c=RED, ls=":", lw=1.4); L(ax, *zip(O[0] + e, 5.0 / e), c=BLUE, ls=":", lw=1.4); T(ax, 7.6, 1.45, "$T_H$", RED, 13); T(ax, 7.6, .75, "$T_C$", BLUE, 13); V(ax, (4.4, 4.4), (3.75, 3.2), RED, 2.6); T(ax, 4.7, 4.7, "$Q_H$", RED, 13); V(ax, (3.75, 1.55), (3.35, .5), BLUE, 2.6); T(ax, 3.8, .65, "$Q_C$", BLUE, 13); V(ax, (1.4, 3.9), (2.5, 3.9), ORANGE, 2.4); T(ax, 1.75, 4.25, "Q", ORANGE); V(ax, (6.1, 1.35), (6.9, 2.1), GREEN, 2.4); T(ax, 7.1, 2.3, "Q", GREEN); 
    for p, s in ((A, "$V_a$"), (B, "$V_b$")): L(ax, (p[0], 0), (p[0], 5.0 / (p[0] - .8)), c=GREY, ls="--", lw=.9, z=1); T(ax, p[0], -.35, s, fs=12)
    return save(fig, path)


def exq(path):
    fig, ax = canvas(6.6, None, (0, 13.4), (-1.3, 4.6)); O = (1.2, 0); axes(ax, O, 5.0, 4.1, "", ""); T(ax, 1.2, 4.35, "p (10$^5$ Pa)", fs=10.5); T(ax, 5.6, -.32, "V (10$^{-3}$ m$^3$)", fs=9.5); u, k = .65, .32; e = (1.2 + 4 * u, 6 * k); ell(ax, e, 4 * u, 10 * k, fc="#CFE0F2", ec=RED, lw=2.4)
    for x in (2, 4, 6): L(ax, (1.2 + x * u, -.08), (1.2 + x * u, .08)); (T(ax, 1.2 + x * u, -.32, str(x), fs=10) if x < 6 else T(ax, 1.2 + x * u - .0, .3, "6", fs=10))
    for y in (1, 6, 11): L(ax, (1.12, y * k), (1.28, y * k)); T(ax, .8, y * k, str(y), fs=10); L(ax, (1.2, y * k), (e[0], y * k), c=GREY, ls="--", lw=.9, z=3)
    L(ax, e, (e[0] + 2 * u, e[1]), c=BLUE, lw=1.6, z=4); T(ax, e[0] + u, e[1] + .22, "2", BLUE, 10); L(ax, e, (e[0], e[1] + 5 * k), c=BLUE, lw=1.6, z=4); T(ax, e[0] - .2, e[1] + .8, "5", BLUE, 10); T(ax, 3.6, -.95, "(a) Q10: area = π(2)(5)", fs=10.5)
    O = (8.4, 0); axes(ax, O, 4.6, 4.1, "V (L)", ""); T(ax, 8.4, 4.35, "p (10$^5$ Pa)", fs=10.5); u, k = .6, .55; P = {n: (8.4 + a * u, b * k) for n, a, b in (("A", 2, 6), ("B", 6, 6), ("C", 6, 2), ("D", 2, 2))}; ax.fill([p[0] for p in P.values()], [p[1] for p in P.values()], color="#CFE0F2", zorder=0)
    for a, b in ("AB", "BC", "CD", "DA"): ray(ax, P[a], P[b], RED, 2.3, .55)
    for n, o in (("A", (-.1, .3)), ("B", (.2, .3)), ("C", (.3, 0)), ("D", (-.3, -.1))): dot(ax, P[n]); T(ax, P[n][0] + o[0], P[n][1] + o[1], n)
    for x in (2, 6): L(ax, (8.4 + x * u, -.08), (8.4 + x * u, .08)); T(ax, 8.4 + x * u, -.32, str(x), fs=10) if x == 2 else T(ax, 8.4 + x * u, .3, "6", fs=10)
    for y in (2, 6): L(ax, (8.32, y * k), (8.48, y * k)); T(ax, 8.0, y * k, str(y), fs=10)
    T(ax, 10.6, -.95, "(b) Q12: rectangle ABCD", fs=10.5); return save(fig, path)


def exvt(path):
    fig, ax = canvas(W, None, (0, 15.6), (-1.3, 4.0)); D = {"a": (.76, 1.94), "b": (1.79, 2.69), "c": (1.79, 1.06), "d": (.76, .74)}; R = lambda s: [(np.linspace(D[p][0], D[q][0], 40), np.linspace(D[p][1], D[q][1], 40)) for p, q in s]
    seg = R(("ab", "bc", "cd", "da")); col = (RED, BLUE, GREEN, ORANGE)
    for x, f, xl, yl, s in ((.8, lambda t, v: (1.55 * t, 1.15 * v), "T", "V", "(a) given V–T"), (6.0, lambda t, v: (1.35 * v, 1.9 * t / v), "V", "p", "(b) p–V"), (11.2, lambda t, v: (1.55 * t, 1.9 * t / v), "T", "p", "(c) p–T")):
        axes(ax, (x, 0), 4.1, 3.6, xl, yl)
        for (t, v), c in zip(seg, col): X, Y = f(t, v); curve(ax, x + X, Y, c, 2.3, arrow=.5)
        for n, (t, v) in D.items(): X, Y = f(t, v); dot(ax, (x + X, Y)); T(ax, x + X + (.25 if n in "bc" else -.25), Y + (.15 if n in "bc" else -.12), n, fs=11)
        T(ax, x + 1.9, -1.0, s, fs=10.5)
    return save(fig, path)


ALL = {k: globals()[k] for k in "zeroth system heatflow twoways work firstlaw noneq areas paths free revirr four compare cyclic vtex engine fridge fridgeflow limits second carnot steps stirling exq exvt".split()}
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
