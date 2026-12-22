"""Diagrams for Notes - Physics XII, Ch 6 Superposition of Waves."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W, PI = 7.2, np.pi
def dash(ax, *p, c=GREY, lw=1.0, z=1): L(ax, *p, c=c, ls="--", lw=lw, z=z)
def pl(ax, x, y, c=BLUE, lw=2.4, ls="-", z=3): L(ax, *zip(np.asarray(x), np.asarray(y)), c=c, lw=lw, ls=ls, z=z)
G = lambda x, m, s=.38, a=1.0: a * np.exp(-((x - m) / s)**2)


def crs(ax, x0, x1, y, h, lam, ph=0.0, c=BLUE, n=9):
    """layers of air; compressions where cos(2 pi x/lam - ph) is maximum"""
    u = np.arange(x0 - lam, x1 + lam, lam / n); x = u - .16 * lam * np.sin(2 * PI * u / lam - ph)
    for k in x[(x >= x0) & (x <= x1)]: L(ax, (k, y), (k, y + h), c=c, lw=1.6)
def progressive(path):
    fig, ax = canvas(W, None, (0, 15.4), (-3.9, 2.9)); x = np.linspace(.8, 12.8, 400); lam = 4.0; ph = lambda x: 1.2 * np.sin(2 * PI * (x - .8) / lam); V(ax, (.8, 0), (13.8, 0), INK, 1.4, ms=10); L(ax, (.8, -1.6), (.8, 2.0), lw=1.4); pl(ax, x, ph(x))
    for k in (1.8, 2.8, 3.8, 5.8, 7.8, 9.8, 11.8): dot(ax, (k, ph(k)), c=RED, r=5)
    for k, d in ((2.35, 1), (4.4, -1), (6.35, 1), (8.4, -1)): V(ax, (k, ph(k)), (k, ph(k) + .75 * d), GREEN, 1.8, ms=10)
    dim(ax, (1.8, 1.75), (5.8, 1.75), "λ"); dim(ax, (9.8, 0), (9.8, 1.2), "A"); T(ax, 5.8, 2.35, "crest", fs=10); T(ax, 7.8, -1.6, "trough", fs=10); V(ax, (11.2, 2.3), (13.4, 2.3), RED, 2.8); T(ax, 12.3, 2.65, "wave, v", RED, 10); T(ax, 14.3, -.35, "x"); T(ax, 3.2, -1.75, "(a) transverse", fs=10.5)
    crs(ax, .8, 12.8, -3.2, .9, 4.0, 2 * PI * 1.8 / 4)
    for k, s in ((1.8, "C"), (3.8, "R"), (5.8, "C"), (7.8, "R"), (9.8, "C"), (11.8, "R")): T(ax, k, -2.05, s, RED if s == "C" else GREEN, 11)
    V(ax, (4.7, -3.55), (5.8, -3.55), GREEN, 2, style="<|-|>", ms=10); T(ax, 8.6, -3.6, "particles move to and fro along the wave", fs=9.5); T(ax, 14.2, -2.75, "(b) longi-\ntudinal", fs=10.5); return save(fig, path)


def refends(path):
    fig, ax = canvas(W, None, (0, 15.4), (-1.1, 4.4))
    for x0, rigid, s in ((.6, 1, "(a) fixed end (denser): crest → trough"), (8.3, 0, "(b) free end, ring (rarer): crest → crest")):
        x = np.linspace(x0, x0 + 5.6, 200); X = x0 + 5.6
        for y, a, d, n in ((2.7, .9, 1, "incident"), (.7, -.9 if rigid else .9, -1, "reflected")):
            pl(ax, x, y + G(x, x0 + 3.2, .42, a), BLUE if d > 0 else RED); q = y + (1.25 if a > 0 else .45); V(ax, (x0 + 3.2 - .7 * d, q), (x0 + 3.2 + .7 * d, q), INK, 1.8, ms=11); T(ax, x0 + .9, y + .35, n, GREY, 9.5); T(ax, x0 - .25, y, "A", fs=10)
            if not rigid: L(ax, (X + .05, y - .45), (X + .05, y + 1.0), c=GREY, lw=4); ell(ax, (X + .05, y), .34, .22, ec=INK, lw=2)
        if rigid: hatch(ax, (X, 3.9), (X, -.4), 1, 14, .25)
        T(ax, X + (.45 if rigid else .5), 2.75, "B", fs=11); T(ax, x0 + 2.9, -.8, s, fs=10.2)
    return save(fig, path)


def junction(path):
    fig, ax = canvas(W, None, (0, 15.4), (-1.1, 4.4))
    for x0, hv, s in ((.5, 1, "(a) heavy → light: crest reflected as crest"), (8.2, 0, "(b) light → heavy: crest reflected as trough")):
        O = x0 + 3.3; xl, xr = np.linspace(x0, O, 160), np.linspace(O, x0 + 6.6, 160); wl, wr = (4.6, 1.8) if hv else (1.8, 4.6)
        pl(ax, xl, 2.7 + G(xl, x0 + 1.7, .4, .9), BLUE, wl); pl(ax, xr, 2.7 + 0 * xr, BLUE, wr); r = .45 if hv else -.5; pl(ax, xl, .7 + G(xl, x0 + 1.5, .4, r), RED, wl); pl(ax, xr, .7 + G(xr, x0 + 5.0, .5 if hv else .3, .8 if hv else .55), GREEN, wr)
        V(ax, (x0 + 1.0, 4.0), (x0 + 2.5, 4.0), INK, 1.8, ms=11); V(ax, (x0 + 2.2, 1.45), (x0 + .8, 1.45), INK, 1.8, ms=11); V(ax, (x0 + 4.3, 1.8), (x0 + 5.7, 1.8), INK, 1.8, ms=11)
        for y in (2.7, .7): dot(ax, (O, y), r=6); T(ax, O, y - .4, "O", fs=10)
        T(ax, x0 + .4, 3.15, "P", fs=11); T(ax, x0 + 6.2, 3.1, "Q", fs=11); T(ax, x0 + 1.9, -.1, "reflected", RED, 9.5); T(ax, x0 + 5.1, .2, "transmitted", GREEN, 9.5); T(ax, x0 + 3.3, -.8, s, fs=10.2)
    return save(fig, path)


def reflong(path):
    fig, ax = canvas(W, None, (0, 15.8), (-1.2, 4.6))
    for x0, rigid, s in ((.4, 1, "(a) from a denser medium: C → C"), (8.2, 0, "(b) from a rarer medium: C → R")):
        X = x0 + 5.4
        for y, d, c in ((2.5, 1, BLUE), (.2, -1, RED)):
            same = d > 0 or rigid; crs(ax, x0, X - .03, y, 1.0, 2.7, 2 * PI * (X - (0 if same else 1.35)) / 2.7, c)
            for k in range(3): T(ax, X - .28 - 1.35 * k, y + 1.27, ("C" if k % 2 == 0 else "R") if same else ("R" if k % 2 == 0 else "C"), c, 11)
            V(ax, (x0 + .2 if d > 0 else x0 + 1.5, y + 1.3), (x0 + 1.5 if d > 0 else x0 + .2, y + 1.3), INK, 1.8, ms=11)
        if rigid: hatch(ax, (X, 3.9), (X, -.2), 1, 14, .25)
        else: dash(ax, (X, 4.0), (X, -.3), c=INK, lw=1.8)
        T(ax, X + 1.05, 2.3, "denser\nmedium" if rigid else "rarer\nmedium", fs=9.5); T(ax, x0 + 3.0, -.85, s, fs=10.5)
    T(ax, 7.75, 3.0, "", fs=9); return save(fig, path)


def pulses(path):
    fig, ax = canvas(W, None, (0, 16.4), (-1.0, 9.4)); x = np.linspace(0, 6.4, 300)
    for x0, sg, ts, s in ((1.0, 1, range(7), "(a) same phase"), (9.4, -1, range(5), "(b) opposite phase")):
        n = len(ts); H = 8.6 / 7 if sg > 0 else 8.6 / 5
        for t in ts:
            m1, m2 = (1.4 + t * .6, 5.0 - t * .6) if sg > 0 else (1.4 + t * .9, 5.0 - t * .9); y0 = 8.6 - H * (t + .55); a, b = G(x, m1, .42, .62), G(x, m2, .42, .62 * sg); over = abs(m1 - m2) < 1.5
            if over: pl(ax, x0 + x, y0 + a, GREY, 1.4, "--"); pl(ax, x0 + x, y0 + b, GREY, 1.4, "--")
            pl(ax, x0 + x, y0 + a + b, RED if over else BLUE, 2.4); T(ax, x0 - .45, y0 + .05, f"{t} s", fs=9.5)
            if not over: V(ax, (x0 + m1 - .35, y0 + .85), (x0 + m1 + .35, y0 + .85), INK, 1.5, ms=9); q = y0 + (.85 if sg > 0 else -.85); V(ax, (x0 + m2 + .35, q), (x0 + m2 - .35, q), INK, 1.5, ms=9)
        T(ax, x0 + 3.2, -.6, s, fs=10.5)
    T(ax, 4.2, 9.1, "constructive: 2 × height at t = 3 s", RED, 10); T(ax, 12.6, 9.1, "destructive: cancel at t = 2 s", RED, 10); return save(fig, path)


def interf(path):
    fig, ax = canvas(W, None, (0, 15.8), (-2.0, 5.0)); t = np.linspace(0, 1, 200)
    for x, ph, s, f in ((.5, 0, "φ = 0: loud (maximum)", "$A=A_1+A_2$"), (5.7, PI, "φ = π: soft (minimum)", "$A=|A_1-A_2|$"), (10.9, PI, "noise + antisound", "silence")):
        a, b = (.8, .5) if x < 10 else (.7, .7)
        for y, w, c in ((4.0, a * np.sin(4 * PI * t), BLUE), (2.5, b * np.sin(4 * PI * t + ph), GREEN), (.6, a * np.sin(4 * PI * t) + b * np.sin(4 * PI * t + ph), RED)): V(ax, (x, y), (x + 4.4, y), GREY, 1, ms=8); pl(ax, x + 4 * t, y + w, c, 2.4)
        T(ax, x + 2.1, -.95, s, fs=10); T(ax, x + 2.1, -1.4 if 0 else -.95 - .0, "", fs=8); T(ax, x + 2.1, -1.6, f, RED, 11.5)
    return save(fig, path)


def ex62(path):
    fig, ax = canvas(6.4, None, (0, 13.0), (-2.4, 2.2)); t = np.linspace(0, 1.15, 200)
    for x0, f, a, b, s in ((.8, np.sin, "displacement", "time", "(a) one particle"), (7.2, np.cos, "displacement", "position", "(b) the string at one instant")):
        V(ax, (x0, 0), (x0 + 5.3, 0), INK, 1.5, ms=10); V(ax, (x0, -1.3), (x0, 1.8), INK, 1.5, ms=10); pl(ax, x0 + 4 * t, 1.1 * f(2 * PI * t)); T(ax, x0 + 1.25, 1.95, a, fs=9.5); T(ax, x0 + 4.95, .35, b, fs=9.5); T(ax, x0 + 2.4, -2.0, s, fs=10.5)
    dash(ax, (1.8, 0), (1.8, 1.1)); dim(ax, (.8, -.3), (1.8, -.3), "", bg=None); T(ax, 1.3, -.62, "4 ms", RED, 10); 
    for k, s in ((1, "A"), (3, "B"), (5, "C")): x = 7.2 + k; dot(ax, (x, 0)) if k < 5 else None; T(ax, x + (.3 if k == 3 else -.25), -.3, s, fs=10.5) if k < 5 else None
    dim(ax, (8.2, .0 - 1.45), (10.2, -1.45), "2 cm = λ/2"); return save(fig, path)


def standing(path):
    fig, ax = canvas(W, None, (0, 15.4), (-3.4, 3.4)); x = np.linspace(0, 12, 400); k = PI / 3.0; X = 1.4 + x
    for a, c, lw, ls in ((1, RED, 2.6, "-"), (.6, GREY, 1.1, "-"), (0, GREY, 1.1, "-"), (-.6, GREY, 1.1, "-"), (-1, BLUE, 2.6, "--")): pl(ax, X, 1.5 * a * np.sin(k * x), c, lw, ls)
    for i in range(5): dot(ax, (1.4 + 3 * i, 0), r=8, c=INK); T(ax, 1.4 + 3 * i + (.4 if i == 0 else -.4 if i == 4 else 0), -.55 if 0 < i < 4 else -.95, "N", fs=11)
    for i in range(4): V(ax, (2.9 + 3 * i, -1.45), (2.9 + 3 * i, 1.45), GREEN, 1.8, style="<|-|>", ms=10); T(ax, 2.9 + 3 * i, 1.8, "A", GREEN, 11)
    dim(ax, (1.4, 2.55), (7.4, 2.55), "λ"); dim(ax, (7.4, 2.55), (10.4, 2.55), "λ/2"); dim(ax, (10.4, 2.55), (11.9, 2.55), "λ/4"); hatch(ax, (1.4, 1.0), (1.4, -1.0), -1, 6, .25); hatch(ax, (13.4, 1.0), (13.4, -1.0), 1, 6, .25); T(ax, 7.4, -2.15, "one loop: all particles in phase; next loop: opposite phase", fs=10); T(ax, 7.4, -2.95, "N = node (always at rest)     A = antinode (largest amplitude)", fs=10); return save(fig, path)


def pipe(ax, x, y, w, l, closed=True):
    L(ax, (x, y + l), (x, y), lw=2.6); L(ax, (x + w, y + l), (x + w, y), lw=2.6)
    if closed: L(ax, (x, y), (x + w, y), lw=2.6)
def longst(path):
    fig, ax = canvas(6.0, None, (0, 11.4), (-.9, 6.6)); l = 5.4; pipe(ax, 1.4, .2, 1.5, l); pipe(ax, 5.6, .2, 1.5, l); y = np.linspace(0, l, 200); s = .7 * np.sin(2 * PI * y / (4 * l / 3)); pl(ax, 2.15 + s, .2 + y, RED); pl(ax, 2.15 - s, .2 + y, BLUE, ls="--")
    for q, n in ((0, "N"), (l / 3, "A"), (2 * l / 3, "N"), (l, "A")): T(ax, 3.4, .25 + q, n, INK if n == "N" else GREEN, 11, bg="white"); T(ax, 7.6, .25 + q, n, INK if n == "N" else GREEN, 11); dash(ax, (2.9, .2 + q), (5.6, .2 + q), lw=.8)
    for q in np.linspace(0, l, 13): a = .38 * abs(np.sin(2 * PI * q / (4 * l / 3))); (V(ax, (6.35, .2 + q - a), (6.35, .2 + q + a), GREEN, 1.8, style="<|-|>", ms=7) if a > .08 else None); dot(ax, (6.35, .2 + q), r=3.4)
    T(ax, 2.15, -.5, "(a) drawn as loops", fs=10); T(ax, 6.35, -.5, "(b) real motion", fs=10); T(ax, 9.5, 3.4, "air layers move\nalong the pipe,\nnot across it", fs=10); return save(fig, path)


def modes(ax, x, y, l, ends, nq, lab, fr, nm, w=1.3, e=.32):
    """air column; ends = number of open ends; nq = number of quarter waves"""
    pipe(ax, x, y, w, l, ends == 1); Lc = l + e * ends; y0 = y if ends == 1 else y - e; q = np.linspace(0, Lc, 240); ph = (0 if ends == 1 else PI / 2); s = .5 * w * .93 * np.sin(PI / 2 * nq * q / Lc + ph); c = x + w / 2; pl(ax, c + s, y0 + q, RED); pl(ax, c - s, y0 + q, BLUE, ls="--")
    for i in range(nq + 1): n = ("N", "A")[(i + (ends == 2)) % 2]; T(ax, c, y0 + Lc * i / nq + (.28 if i == nq else -.28 if i == 0 else 0), n, INK if n == "N" else GREEN, 10.5, bg="white" if 0 < i < nq else None)
    dim(ax, (x - .45, y), (x - .45, y + l), "l"); T(ax, x + w + .85, y + l / 2, lab, fs=12); T(ax, c, y - 1.15, fr, RED, 10.5); T(ax, c, y - 1.75, nm, fs=9.8)
def closed(path):
    fig, ax = canvas(W, None, (0, 14.6), (-2.1, 6.0))
    for i, (n, lb, f, m) in enumerate(((1, "$L=\\dfrac{\\lambda}{4}$", "n", "(a) fundamental\n1st harmonic"), (3, "$L=\\dfrac{3\\lambda_1}{4}$", "3n", "(b) 1st overtone\n3rd harmonic"), (5, "$L=\\dfrac{5\\lambda_2}{4}$", "5n", "(c) 2nd overtone\n5th harmonic"))): modes(ax, 1.4 + 4.8 * i, .4, 4.8, 1, n, lb, f, m)
    return save(fig, path)
def openp(path):
    fig, ax = canvas(W, None, (0, 14.6), (-2.1, 6.2))
    for i, (n, lb, f, m) in enumerate(((2, "$L=\\dfrac{\\lambda}{2}$", "n", "(a) fundamental\n1st harmonic"), (4, "$L=\\lambda_1$", "2n", "(b) 1st overtone\n2nd harmonic"), (6, "$L=\\dfrac{3\\lambda_2}{2}$", "3n", "(c) 2nd overtone\n3rd harmonic"))): modes(ax, 1.4 + 4.8 * i, .6, 4.6, 2, n, lb, f, m)
    return save(fig, path)


def fork(ax, x, y, s=1.0, d=0):
    """horizontal tuning fork, prongs to the right"""
    L(ax, (x - 1.0 * s, y), (x - .2 * s, y), lw=3.4, c=GREY); L(ax, (x + 1.1 * s, y + .2 * s), (x, y + .2 * s), (x - .2 * s, y), (x, y - .2 * s), (x + 1.1 * s, y - .2 * s), lw=3, c=GREY)
def restube(path):
    fig, ax = canvas(6.4, None, (0, 12.8), (-1.2, 6.8)); rect(ax, 2.0, 0, 2.6, 3.0, fc="#CFE3F5", ec="none", z=0); L(ax, (2.0, 3.8), (2.0, 0), (4.6, 0), (4.6, 3.8), lw=2.2); L(ax, (2.0, 3.0), (4.6, 3.0), c=BLUE, lw=1.4); rect(ax, 2.95, .7, .7, 5.0, fc="white", ec="none", z=1); rect(ax, 2.95, .7, .7, 2.3, fc="#CFE3F5", ec="none", z=1); L(ax, (2.95, 5.7), (2.95, .7), lw=2.2); L(ax, (3.65, 5.7), (3.65, .7), lw=2.2); y = np.linspace(0, 2.9, 60); s = .3 * np.sin(PI / 2 * y / 2.9); pl(ax, 3.3 + s, 3 + y, RED, 1.8); pl(ax, 3.3 - s, 3 + y, RED, 1.8, "--"); fork(ax, 3.0, 6.2); dim(ax, (1.3, 3.0), (1.3, 5.9), "λ/4"); T(ax, 5.2, 4.9, "air column", fs=9.8); T(ax, 5.35, 1.4, "water", BLUE, 10); T(ax, 4.9, 6.2, "tuning fork", fs=9.8); T(ax, 3.3, -.8, "(a) resonance tube", fs=10.5)
    x = 8.6; L(ax, (x, 4.0), (x, .6), lw=2.4); L(ax, (x + 1.3, 4.0), (x + 1.3, .6), lw=2.4); L(ax, (x + .3, 5.6), (x + .3, 2.4), c=BLUE, lw=2.2); L(ax, (x + 1.0, 5.6), (x + 1.0, 2.4), c=BLUE, lw=2.2); fork(ax, x + .4, 6.2); V(ax, (x + 1.9, 3.6), (x + 1.9, 5.2), RED, 2.4, style="<|-|>"); T(ax, x + 2.9, 4.4, "slide the\ninner pipe", RED, 9.5); T(ax, x + 2.4, 1.6, "fixed pipe", fs=9.5); T(ax, x + .9, -.8, "(b) open pipe of variable length", fs=10.5); return save(fig, path)


def strings(path):
    fig, ax = canvas(6.6, None, (0, 13.4), (-1.0, 8.2)); l = 6.6; x0 = 1.0; x = np.linspace(0, l, 300)
    for i, (y, s, f, m) in enumerate(((6.4, "$l=\\dfrac{\\lambda}{2}$", "$n=\\dfrac{1}{2l}\\sqrt{\\dfrac{T}{m}}$", "fundamental, 1st harmonic"), (3.6, "$l=\\lambda_1$", "$n_1=2n$", "1st overtone, 2nd harmonic"), (.8, "$l=\\dfrac{3\\lambda_2}{2}$", "$n_2=3n$", "2nd overtone, 3rd harmonic"))):
        a = .8 * np.sin(PI * (i + 1) * x / l); pl(ax, x0 + x, y + a, RED); pl(ax, x0 + x, y - a, BLUE, ls="--"); L(ax, (x0, y - .9), (x0, y + .9), lw=3); L(ax, (x0 + l, y - .9), (x0 + l, y + .9), lw=3)
        for j in range(i + 2): dot(ax, (x0 + l * j / (i + 1), y), r=6)
        T(ax, 8.7, y + .1, s, fs=13); T(ax, 11.4, y + .15, f, RED, 14); T(ax, x0 + l / 2, y - 1.25, f"({'abc'[i]}) " + m, fs=10)
    dim(ax, (x0, 7.6), (x0 + l, 7.6), "l"); return save(fig, path)


def sono(path):
    fig, ax = canvas(W, None, (0, 15.0), (-2.4, 4.6)); poly(ax, [(1.0, 0), (11.4, 0), (11.4, 1.6), (1.0, 1.6)], fc="#EAD3B0", lw=2); poly(ax, [(1.0, 1.6), (2.0, 2.4), (12.4, 2.4), (11.4, 1.6)], fc="#F4E4CA", lw=2); poly(ax, [(11.4, 0), (12.4, .8), (12.4, 2.4), (11.4, 1.6)], fc="#D9BE95", lw=2)
    for x in (4.2, 6.2, 8.2): circ(ax, (x, .8), .22, fc="#6B5232", ec=INK)
    y = 2.75
    for x, s in ((3.6, "P"), (9.0, "Q")): poly(ax, [(x - .3, 2.0), (x + .3, 2.0), (x, y)], fc=GREY, z=4); T(ax, x + .55, 2.25, s, fs=11)
    rect(ax, 1.55, 2.0, .16, .8, fc=GREY); L(ax, (1.65, y), (12.75, y), c=BLUE, lw=2.2, z=5); circ(ax, (12.75, y - .3), .3, fc=LGR, lw=2, z=4); L(ax, (13.05, y - .3), (13.05, .6), c=BLUE, lw=2.2); 
    for k in range(3): rect(ax, 12.65, .2 - .32 * k, .8, .27, fc=LY, z=4)
    poly(ax, [(6.1, y + .08), (6.3, y + .42), (6.5, y + .08)], fc=LR, z=6); T(ax, 6.3, 3.5, "paper rider R", RED, 10); T(ax, 3.4, 3.2, "A", fs=11); T(ax, 9.1, 3.2, "B", fs=11); dim(ax, (3.6, 4.0), (9.0, 4.0), "vibrating length l"); T(ax, 1.3, 3.2, "hook", fs=10); T(ax, 13.7, 3.1, "pulley", fs=10); T(ax, 14.1, 1.4, "wire", fs=10); T(ax, 14.15, -.05, "slotted\nweights", fs=9.5); T(ax, 9.9, .8, "sound box", fs=10); T(ax, 10.6, 3.2, "bridges P, Q", GREY, 9.5) if 0 else None
    for x in (1.6, 11.0): L(ax, (x, 0), (x, -1.8), lw=3)
    L(ax, (.6, -.0), (12.0, -.0), lw=2.4); T(ax, 6.3, -1.2, "tension T = weight on the hanger", fs=10); return save(fig, path)


def beats(path):
    fig, ax = canvas(W, None, (-1.0, 15.0), (-2.6, 7.0)); t = np.linspace(0, 1, 1600); k = 13.6; n1, n2 = 18, 15; a, b = np.sin(2 * PI * n1 * t), np.sin(2 * PI * n2 * t)
    for y, w, c, s in ((6.0, .7 * a, BLUE, "$y_1$"), (4.0, .7 * b, GREEN, "$y_2$")): V(ax, (0, y), (14.4, y), GREY, 1, ms=8); pl(ax, k * t, y + w, c, 1.6); T(ax, -.5, y, s, c, 13)
    y = .9; V(ax, (0, y), (14.4, y), GREY, 1, ms=8); pl(ax, k * t, y + .75 * (a + b), RED, 1.6); e = 1.5 * np.cos(PI * (n1 - n2) * t); pl(ax, k * t, y + abs(e), INK, 1.5, "--"); pl(ax, k * t, y - abs(e), INK, 1.5, "--"); T(ax, -.5, y, "y", RED); T(ax, 14.6, y - .4, "t")
    for i in range(3): dash(ax, (k * (i + .5) / 3, y - 1.6), (k * (i + .5) / 3, y + 1.4)); T(ax, k * (i + .5) / 3, -1.05, "waning", GREEN, 9.5)
    for i in range(1, 3): T(ax, k * i / 3, -1.05, "waxing", RED, 9.5); dash(ax, (k * i / 3, 6.8), (k * i / 3, -.7), c=ORANGE)
    dim(ax, (k / 3, -1.75), (2 * k / 3, -1.75), ""); T(ax, k / 2, -2.2, "one beat: $T=1/(n_1-n_2)$", fs=11); return save(fig, path)


def radar(path):
    fig, ax = canvas(6.0, None, (0, 12.0), (-.6, 4.4)); poly(ax, [(1.0, 0), (2.2, 0), (1.75, .9), (1.45, .9)], fc=GREY); t = np.radians(np.linspace(-55, 55, 30)); c = np.array([1.3, 1.7]); d = np.radians(28); X = c[0] + .95 * np.cos(t + d); Y = c[1] + .95 * np.sin(t + d); pl(ax, X, Y, INK, 4); L(ax, (1.6, .9), (2.1, 1.95), lw=3); 
    x, y = 9.6, 3.6; poly(ax, [(x - 1.3, y), (x - .9, y + .22), (x + 1.0, y + .22), (x + 1.4, y + .75), (x + 1.55, y + .7), (x + 1.3, y - .1), (x - .9, y - .16)], fc=LGR, lw=1.8); poly(ax, [(x - .3, y), (x + .5, y), (x + .95, y - .75), (x + .65, y - .75)], fc=LB, lw=1.6); V(ax, (x - 1.6, y + .35), (x - 2.9, y - .1), RED, 2.4); T(ax, x - 2.6, y + .5, "v", RED)
    for p, q, cc, s in (((2.6, 2.4), (7.9, 3.35), BLUE, "sent, frequency n"), ((8.2, 2.9), (2.9, 1.7), GREEN, "echo, frequency n′")): V(ax, p, q, cc, 2.2); T(ax, (p[0] + q[0]) / 2 + (-.6 if cc == BLUE else 1.2), (p[1] + q[1]) / 2 + (.42 if cc == BLUE else -.5), s, cc, 10)
    T(ax, 6.6, .3, "beat frequency n′ – n gives the speed", fs=10); return save(fig, path)


def chars(path):
    fig, ax = canvas(W, None, (0, 16.0), (-1.8, 4.4)); t = np.linspace(0, 1, 500); s1 = lambda f, a: a * np.sin(2 * PI * f * t); q = lambda b, c: .62 * np.sin(4 * PI * t) + b * np.sin(8 * PI * t) + c * np.sin(12 * PI * t)
    for x, u, v, a, b, n in ((.5, s1(3, .9), s1(3, .35), "loud", "soft", "(a) loudness: amplitude"), (5.9, s1(6, .7), s1(2, .7), "shrill", "grave", "(b) pitch: frequency"), (11.3, q(.35, .15), q(-.1, .36), "violin", "flute", "(c) quality: overtones")):
        for y, w, c, l in ((3.1, u, RED, a), (.9, v, BLUE, b)): V(ax, (x, y), (x + 4.4, y), GREY, 1, ms=8); pl(ax, x + 4.0 * t, y + w, c, 2.2); T(ax, x + .5, y - 1.05 if l != "x" else 0, l, c, 10) if n[1] != "c" else None
        T(ax, x + 2.1, -1.0, n, fs=10.2)
    T(ax, 13.4, 1.95, "same loudness and pitch,\ndifferent shape", GREY, 9.2) if 0 else T(ax, 13.4, -1.55, "same pitch, different shape", GREY, 9.2); return save(fig, path)


def twosrc(path):
    fig, ax = canvas(6.4, None, (-6.4, 6.4), (-1.5, 1.6)); s = 2.6; L(ax, (-2 * s, 0), (2 * s, 0), lw=2); 
    for x, n in ((-2 * s, "$S_1$"), (2 * s, "$S_2$")): dot(ax, (x, 0), c=RED, r=9); T(ax, x, .55, n, RED, 13)
    for k in (.25, .75, 1.25, 1.75):
        for g in (-1, 1): L(ax, (g * k * s, -.2), (g * k * s, .2), c=GREEN, lw=3); T(ax, g * k * s, -.5, ("–" if g < 0 else "+") + str(k), GREEN, 9.5)
    dot(ax, (0, 0)); T(ax, 0, .45, "centre: minimum", fs=10); dim(ax, (-2 * s, 1.2), (2 * s, 1.2), "4 m"); T(ax, 0, -1.15, "green marks: maximum intensity (distance in metres)", fs=10); return save(fig, path)


ALL = {k: globals()[k] for k in "progressive refends junction reflong pulses interf ex62 standing longst closed openp restube strings sono beats radar chars twosrc".split()}
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
