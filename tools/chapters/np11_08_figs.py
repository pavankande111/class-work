"""Diagrams for Notes - Physics XI, Ch 8 Sound."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np11_04_figs import man
W = 7.2


def phase(path):
    fig, ax = canvas(W, None, (-1.6, 14.2), (-1.9, 6.4)); a = 1.25; lam = 7.2; X = 10.8; y0 = 4.4
    x = np.linspace(0, X, 400); f = lambda x: a * np.sin(2 * np.pi * (X - x) / lam); V(ax, (0, y0 - 1.6), (0, y0 + 1.8), INK, 1.8); V(ax, (0, y0), (13.4, y0), INK, 1.8); curve(ax, x, y0 + f(x), BLUE, 2.6); T(ax, 13.6, y0 - .35, "x"); T(ax, -.75, y0 + 1.7, "y"); T(ax, -.35, y0, "O")
    for n, u, d in (("A", 0, (.1, -.4)), ("B", .25, (0, .35)), ("C", .5, (.35, -.3)), ("D", .75, (0, -.38)), ("E", 1, (.35, .3)), ("F", 1.25, (0, .35)), ("G", 1.5, (.4, -.35))):
        p = np.array([X - u * lam, y0 + a * np.sin(2 * np.pi * u)]); dot(ax, p); T(ax, *(p + d), n)
    for u, n, d in ((.62, "Q", (.4, .0)), (.88, "P", (-.4, .0))): p = np.array([X - u * lam, y0 + a * np.sin(2 * np.pi * u)]); dot(ax, p, c=RED); T(ax, *(p + d), n, RED)
    dim(ax, (X - 1.25 * lam + .3, y0 + 1.62), (X - .25 * lam - .3, y0 + 1.62), "λ"); V(ax, (11.4, y0 + .8), (12.9, y0 + .8), GREEN, 2.4); T(ax, 12.2, y0 + 1.2, "wave", GREEN, 10.5); T(ax, 6.2, 2.15, "(a) Displacement of particles against distance, at one instant", fs=10.5)
    y0 = .3; V(ax, (0, y0 - 1.4), (0, y0 + 1.3), INK, 1.8); V(ax, (0, y0), (13.4, y0), INK, 1.8); t = np.linspace(0, 12, 400); curve(ax, t, y0 + .9 * np.sin(2 * np.pi * t / 6), RED, 2.6); dim(ax, (1.5, y0 + 1.2), (7.5, y0 + 1.2), "T"); T(ax, 13.6, y0 - .35, "t"); T(ax, -.35, y0, "O"); T(ax, -.75, y0 + 1.2, "y"); T(ax, 6.2, -1.5, "(b) Displacement of one particle against time", fs=10.5); return save(fig, path)


def types(path):
    fig, ax = canvas(W, None, (0, 14), (-1.0, 6.3)); x = np.linspace(.5, 12.1, 47); y = 4.4 + 1.0 * np.sin(2 * np.pi * (x - .5) / 5.8); curve(ax, np.linspace(.5, 12.1, 300), 4.4 + np.sin(2 * np.pi * (np.linspace(.5, 12.1, 300) - .5) / 5.8), GREY, 1.4); [circ(ax, p, .09, fc=BLUE, ec=BLUE) for p in zip(x, y)]; L(ax, (.3, 4.4), (12.3, 4.4), ls=":", c=GREY); T(ax, 1.95, 5.75, "crest"); T(ax, 4.85, 3.0, "trough"); dim(ax, (1.95, 6.05), (7.75, 6.05), "λ"); V(ax, (10.65, 3.55), (10.65, 4.25), RED, 2); V(ax, (10.65, 3.2), (10.65, 2.6), RED, 2); T(ax, 12.1, 3.0, "particles\nvibrate ⊥", RED, 10.5); V(ax, (12.4, 4.9), (13.7, 4.9), GREEN, 2.6); T(ax, 13.0, 5.3, "wave", GREEN, 10.5); T(ax, 6.5, 2.2, "(a) Transverse wave", fs=10.5)
    u = np.linspace(.5, 12.1, 70); s = u - .62 * np.sin(2 * np.pi * (u - .5) / 3.86 + 0); [L(ax, (v, .3), (v, 1.4), lw=1.5, c=BLUE) for v in s]; c = [.5 + 3.86 * k for k in range(1, 3)]; r = [.5 + 3.86 * (k + .5) for k in range(3)]; [T(ax, a, 1.7, "C") for a in c]; [T(ax, a, 1.7, "R") for a in r]; dim(ax, (c[0], 0), (c[1], 0), "λ"); V(ax, (12.4, .85), (13.7, .85), GREEN, 2.6); T(ax, 13.0, 1.25, "wave", GREEN, 10.5); V(ax, (9.9, -.1), (10.6, -.1), RED, 2); V(ax, (9.7, -.1), (9.0, -.1), RED, 2); T(ax, 12.0, -.1, "particles vibrate ∥", RED, 10.5); T(ax, 6.0, -.7, "(b) Longitudinal wave   C: compression   R: rarefaction", fs=10.5); return save(fig, path)


def activity(path):
    fig, ax = canvas(W, None, (-.8, 14.5), (-3.6, 3.4)); x = np.linspace(0, 6, 300)
    V(ax, (0, -2.4), (0, 2.8), INK, 1.8); V(ax, (0, 0), (6.7, 0), INK, 1.8); curve(ax, x, 1.0 * np.sin(2 * np.pi * x / 6), RED, 2.6); curve(ax, x, 2.0 * np.sin(2 * np.pi * x / 3), BLUE, 2.6); T(ax, 3.75, -1.05, "A", RED); T(ax, 1.15, 2.25, "B", BLUE); T(ax, 6.75, -.35, "x"); T(ax, 0, 3.1, "y"); T(ax, 3.2, -3.1, r"(1) $\lambda_A = 2\lambda_B$,  $A_A = A_B/2$", fs=10.5)
    o = 8.0; k = .5; V(ax, (o, -2.4), (o, 2.8), INK, 1.8); V(ax, (o, 0), (o + 6.2, 0), INK, 1.8); X = np.linspace(0, 11.5, 400); sc = .6
    curve(ax, o + k * X, sc * 3 * np.cos(2 * np.pi * X / 6), RED, 2.6); X = np.linspace(0, 11, 400); curve(ax, o + k * X, sc * 2 * np.sin(2 * np.pi * X / 4), BLUE, 2.6)
    for n in range(1, 12): L(ax, (o + k * n, -.08), (o + k * n, .08), lw=1.2)
    for n in (2, 4, 6, 8, 10): T(ax, o + k * n + (.17 if n in (4, 8) else -.17 if n in (6,) else 0), -.3, str(n), fs=9)
    for n in (2, 3): L(ax, (o - .1, sc * n), (o + .1, sc * n), lw=1.2); T(ax, o - .4, sc * n, str(n), fs=10)
    T(ax, o + 6.05, 1.7, "P", RED); T(ax, o + 5.85, -1.2, "Q", BLUE); T(ax, o + 6.3, -.35, "x"); T(ax, o, 3.1, "y"); T(ax, o + 2.9, -3.1, "(2) P: λ = 6, A = 3     Q: λ = 4, A = 2", fs=10.5); return save(fig, path)


def pulses(path):
    fig, ax = canvas(W, None, (0, 14), (-1.0, 3.6)); g = lambda x, c, h: h * np.exp(-((x - c) / .5)**2)
    for x0, c1, c2, s in ((0, 1.1, 3.2, "(a) before"), (4.8, 2.15, 2.15, "(b) overlap: y = y₁ + y₂"), (9.6, 3.2, 1.1, "(c) after")):
        x = np.linspace(0, 4.3, 200); L(ax, (x0, .4), (x0 + 4.3, .4), ls=":", c=GREY)
        if c1 == c2: curve(ax, x0 + x, .4 + g(x, c1, 1.0), RED, 1.6, "--"); curve(ax, x0 + x, .4 + g(x, c2, 1.4), BLUE, 1.6, "--"); curve(ax, x0 + x, .4 + g(x, c1, 2.4), PURPLE, 2.8)
        else: curve(ax, x0 + x[(x > c1 - 1.05) & (x < c1 + 1.05)], .4 + g(x[(x > c1 - 1.05) & (x < c1 + 1.05)], c1, 1.0), RED, 2.6); curve(ax, x0 + x[(x > c2 - 1.05) & (x < c2 + 1.05)], .4 + g(x[(x > c2 - 1.05) & (x < c2 + 1.05)], c2, 1.4), BLUE, 2.6); V(ax, (x0 + c1 - .3, 1.75), (x0 + c1 + .5, 1.75), RED, 2.2); V(ax, (x0 + c2 + .3, 2.15), (x0 + c2 - .5, 2.15), BLUE, 2.2)
        T(ax, x0 + 2.15, -.4, s, fs=10.5)
    return save(fig, path)


def echo(path):
    fig, ax = canvas(W, None, (0, 14), (-1.2, 3.8)); L(ax, (.2, .2), (6.4, .2), lw=2); man(ax, .9, .2, 1.9); rect(ax, 5.9, .2, .45, 3.0, fc="#C9A68A"); V(ax, (1.5, 1.8), (5.8, 1.8), BLUE, 2.4); V(ax, (5.8, 1.2), (1.5, 1.2), RED, 2.4, ls="--"); T(ax, 3.7, 2.15, "sound", BLUE, 10.5); T(ax, 3.7, .85, "echo", RED, 10.5); dim(ax, (.9, -.15), (5.9, -.15), "d"); T(ax, 3.3, -.8, "(a) Echo: 2d = vt", fs=10.5)
    rect(ax, 7.6, -.2, 6.2, 3.0, fc=WATER, ec="none"); L(ax, (7.6, 2.8), (13.8, 2.8), c=BLUE, lw=2); poly(ax, [(9.3, 2.65), (11.5, 2.65), (11.9, 3.15), (8.9, 3.15)], fc="#D9C5A6"); rect(ax, 9.9, 3.15, .9, .4, fc="white"); V(ax, (10.2, 2.6), (9.9, .5), BLUE, 2.4); V(ax, (10.35, .5), (10.65, 2.6), RED, 2.4, ls="--"); ell(ax, (10.1, .25), 1.7, .4, fc=GREY); rect(ax, 9.9, .4, .35, .2, fc=GREY); T(ax, 8.8, 1.6, "ultrasonic\npulse", BLUE, 10); T(ax, 11.8, 1.6, "reflected\npulse", RED, 10); dim(ax, (13.2, .4), (13.2, 2.7), "d"); T(ax, 10.7, -.8, "(b) SONAR: depth d = vt/2", fs=10.5); return save(fig, path)


WATER = "#CFE6F7"


def hall(path):
    fig, ax = canvas(5.8, None, (-.6, 8.2), (-.4, 5.0)); y = np.linspace(-1.9, 1.9, 60); F0 = 1.2; curve(ax, y * y / (4 * F0) + .5, y + 2.4, INK, 4); P = np.array([.5 + F0, 2.4]); 
    for v in (-1.6, -.95, .95, 1.6): q = np.array([v * v / (4 * F0) + .5, v + 2.4]); ray(ax, P, q, ORANGE, 1.6); ray(ax, q, (7.4, q[1]), BLUE, 1.8, .6)
    circ(ax, P, .16, fc=RED, z=7); T(ax, 2.95, 2.4, "speaker at focus", RED, 10.5); T(ax, .15, 4.6, "parabolic surface", fs=10.5, ha="left"); T(ax, 6.4, 4.45, "to audience", BLUE, 10.5); return save(fig, path)


def doppS(path):
    fig, ax = canvas(W, None, (0, 14), (-1.2, 6.4)); y = 5.0; L(ax, (.6, y), (13, y), lw=2); S2, S1, Lx = 1.2, 3.6, 12.4; dot(ax, (S2, y), (S1, y), c=RED); dot(ax, (Lx, y), c=BLUE); T(ax, S2, y - .4, r"$S_2$", RED, 13); T(ax, S1, y - .4, r"$S_1$", RED, 13); T(ax, Lx, y - .4, "L", BLUE); V(ax, (S1 - .2, y + .3), (S1 - 1.4, y + .3), RED, 2.4); T(ax, 4.15, y + .35, r"$v_s$", RED, 13); dim(ax, (S1, y + .85), (Lx, y + .85), "d"); dim(ax, (S2, y - .95), (S1, y - .95), r"$v_sT_0$"); dim(ax, (S2, y - 1.45), (Lx, y - 1.45), r"$d + v_sT_0$"); T(ax, 6.8, 2.95, "(a) Source moving away, listener at rest", fs=10.5)
    y = 1.4; L(ax, (.6, y), (13, y), lw=2); S_, L2, L1 = 1.2, 8.6, 12.4; dot(ax, (S_, y), c=RED); dot(ax, (L2, y), (L1, y), c=BLUE); T(ax, S_, y - .4, "S", RED); T(ax, L2, y - .4, r"$L_2$", BLUE, 13); T(ax, L1, y - .4, r"$L_1$", BLUE, 13); V(ax, (L1 - .2, y + .3), (L1 - 1.4, y + .3), BLUE, 2.4); T(ax, L1 + .45, y + .35, r"$v_L$", BLUE, 13); dim(ax, (S_, y + .8), (L2, y + .8), r"$d - v_Lt_1$"); dim(ax, (L2, y + .8), (L1, y + .8), r"$v_Lt_1$"); dim(ax, (S_, y - .95), (L1, y - .95), "d"); T(ax, 6.8, -.75, "(b) Listener approaching, source at rest", fs=10.5); return save(fig, path)


def fronts(path):
    fig, ax = canvas(W, None, (0, 14), (-1.1, 5.2)); c = np.array([3.0, 2.4]); [circ(ax, c, r, fc="none", ec=BLUE, lw=1.6) for r in (.55, 1.1, 1.65, 2.2)]; dot(ax, c, c=RED, r=7); T(ax, 3.0, -.7, "(a) Source at rest: same λ all round", fs=10.5); v = .3
    for k in range(1, 5): circ(ax, (10.6 - v * k * 1.0, 2.4), .55 * k, fc="none", ec=BLUE, lw=1.6)
    dot(ax, (10.6, 2.4), c=RED, r=7); V(ax, (10.6, 2.4), (11.6 + .6, 2.4), RED, 2.4); T(ax, 12.45, 2.4, r"$v_s$", RED, 13, bg="white"); T(ax, 12.9, 3.6, "λ shorter,\nn higher", GREEN, 10.5); T(ax, 6.85, 4.4, "λ longer,\nn lower", PURPLE, 10.5); T(ax, 10.2, -.7, "(b) Source moving to the right", fs=10.5); return save(fig, path)


def bat(path):
    fig, ax = canvas(W, None, (0, 13), (-1.3, 4.6)); a = np.radians(53); A = np.array([1.4, .4]); B = np.array([8.8, .4]); L(ax, (.6, .4), (12.4, .4), ls="--", c=GREY); q = A + 4.6 * np.array([np.cos(a), np.sin(a)]); V(ax, A, q, BLUE, 2.8); L(ax, q, (q[0], .4), ls=":", c=GREY); V(ax, A, (q[0], .4), GREEN, 2.8); ang(ax, A, .8, 0, 53, "53°", 1.45); b = np.radians(37); p = B + 1.9 * np.array([np.cos(b), np.sin(b)]); V(ax, B, p, RED, 2.8); L(ax, p, (p[0], .4), ls=":", c=GREY); V(ax, B, (p[0], .4), GREEN, 2.8); ang(ax, B, .6, 0, 37, None); T(ax, 9.75, .72, "37°", fs=10); dot(ax, A, B); T(ax, .9, .75, "car", fs=11); T(ax, 8.4, .75, "bat", fs=11); T(ax, 4.35, 4.3, r"$V_C$ = 50 m/s", BLUE, 11); T(ax, 10.5, 1.95, r"$V_B$ = 12.5 m/s", RED, 11); T(ax, 2.9, -.05, r"$V_C$ cos 53° = 30 m/s", GREEN, 10.5); T(ax, 9.8, -.05, r"$V_B$ cos 37° = 10 m/s", GREEN, 10.5); T(ax, 6.4, -.9, "Only components along the line joining them are used", fs=10.5); return save(fig, path)


ALL = dict(phase=phase, types=types, activity=activity, pulses=pulses, echo=echo, hall=hall, doppS=doppS, fronts=fronts, bat=bat)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
