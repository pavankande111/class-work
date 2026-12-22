"""Diagrams for Notes - Physics XII, Ch 13 AC Circuits."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from pf import ac as acsrc
from np12_12_figs import coil, arr
W = 7.2; CU = "#B5531C"


def sine(ax, x0, y0, w, a, ph=0, n=1.0, c=RED, lw=2.3, ls="-", f=np.sin): x = np.linspace(0, n, 300); ax.plot(x0 + w * x, y0 + a * f(2 * np.pi * x + ph), color=c, lw=lw, ls=ls, zorder=4)
def wax(ax, x0, y0, w, up, dn, ylab="", xlab=r"$\omega t$"): V(ax, (x0, y0), (x0 + w, y0), INK, 1.3, ms=10); V(ax, (x0, y0 - dn), (x0, y0 + up), INK, 1.3, ms=10); T(ax, x0 + w + .15, y0 - .28, xlab, fs=12); T(ax, x0, y0 + up + .2, ylab, fs=12)


def wave(path):
    fig, ax = canvas(5.8, None, (-.9, 7.4), (-1.7, 2.1)); wax(ax, 0, 0, 6.8, 1.6, 1.5, "e"); sine(ax, 0, 0, 6, 1.2); L(ax, (0, 1.2), (1.5, 1.2), (1.5, 0), ls=":", lw=1.1); T(ax, -.4, 1.2, r"$e_0$", fs=13)
    for x, y, s in ((1.5, -.35, r"$\pi/2$"), (3.15, .35, r"$\pi$"), (4.5, .35, r"$3\pi/2$"), (5.9, .35, r"$2\pi$")): T(ax, x, y, s, fs=12)
    return save(fig, path)


def rmsfig(path):
    fig, ax = canvas(6.2, None, (-1, 7.6), (-1.6, 2.3)); wax(ax, 0, 0, 6.8, 1.9, 1.5, "i"); sine(ax, 0, 0, 6, 1.4); x = np.linspace(0, 3, 100); ax.fill_between(x, 0, 1.4 * np.sin(x * np.pi / 3), color=LR, zorder=1)
    for y, s, c in ((1.4, r"$i_0$", INK), (.99, r"$i_{rms}=0.707\,i_0$", BLUE), (.892 - .0, r"$i_{av}=0.637\,i_0$", GREEN)): L(ax, (0, y), (3.6, y), c=c, lw=1.4, ls="--", z=5)
    T(ax, -.35, 1.4, r"$i_0$", fs=13); T(ax, 4.9, 1.25, r"$i_{rms}=0.707\,i_0$", BLUE, 12); T(ax, 4.9, .72, r"$i_{av}=0.637\,i_0$", GREEN, 12); return save(fig, path)


def phasors(path):
    fig, ax = canvas(6.4, None, (-1.4, 8.4), (-.7, 3.2)); a = 40
    for o, s in ((0, "(a) sine form"), (5, "(b) cosine form")): V(ax, (o, 0), (o + 2.7, 0), INK, 1.3); V(ax, (o, 0), (o, 2.6), INK, 1.3); p = pt((o, 0), 2.4, a); V(ax, (o, 0), p, RED, 2.6); T(ax, p[0] + .2, p[1] + .22, r"$i_0$", RED, 13); ang(ax, (o, 0), .6, 0, a, r"$\omega t$", 1.5); k = np.radians(np.linspace(58, 80, 20)); curve(ax, o + 2.4 * np.cos(k), 2.4 * np.sin(k), INK, 1.4, arrow=.95); T(ax, o + 1.15, 2.6, r"$\omega$", fs=12); T(ax, o + 1.3, -.95 + .4 if s[1] == "a" else -.95 + .4, "", fs=9)
    p = pt((0, 0), 2.4, a); L(ax, p, (0, p[1]), ls="--", lw=1.1); L(ax, (0, 0), (0, p[1]), c=BLUE, lw=3.4, z=3); T(ax, -.8, .8, r"$i_0\sin\omega t$", BLUE, 12); q = pt((5, 0), 2.4, a); L(ax, q, (q[0], 0), ls="--", lw=1.1); L(ax, (5, 0), (q[0], 0), c=BLUE, lw=3.4, z=3); T(ax, 6, -.35, r"$i_0\cos\omega t$", BLUE, 12); T(ax, 1.1, -.45, "(a) sine form", fs=9.5); T(ax, 7.9, .9, "(b) cosine\nform", fs=9.5)
    return save(fig, path)


def _circ(ax, o, kind, s):
    L(ax, (o, 0), (o, 2), c=CU, lw=2); L(ax, (o + 3, 0), (o + 3, 2), c=CU, lw=2); f = {"R": resistor, "L": inductor, "C": capacitor}[kind]; f(ax, (o, 2), (o + 3, 2), kind); acsrc(ax, (o, 0), (o + 3, 0), r"$e=e_0\sin\omega t$"); arr(ax, (o, .8), (o, 1.4), "i", (-.25, 0))


def pure(kind, dph):
    def g(path):
        fig, ax = canvas(W, None, (-.8, 14.4), (-2.0, 3.1)); _circ(ax, 0, kind, ""); o = 4.6; wax(ax, o, .7, 5.2, 1.7, 1.6, "e, i"); sine(ax, o, .7, 4.6, 1.25); sine(ax, o, .7, 4.6, .8, dph, c=BLUE, ls="--"); T(ax, o + 1.15, 2.2, "e", RED, 13); T(ax, *{0: (o + 1.15, 1.2), 1: (o + .35, 1.75), -1: (o + 2.3, 1.75)}[int(np.sign(dph))], "i", BLUE, 13); T(ax, o + 2.55, 1.0, r"$\pi$", fs=11); T(ax, o + 4.88, 1.0, r"$2\pi$", fs=11)
        c = (11.6, .3); a = 35; V(ax, c, (c[0] + 2.3, c[1]), INK, 1.2); V(ax, (c[0], c[1] - 1.5), (c[0], c[1] + 2.3), INK, 1.2); V(ax, c, pt(c, 2.2, a), RED, 2.6); T(ax, *pt(c, 2.5, a), r"$e_0$", RED, 13); b = a + np.degrees(dph); V(ax, c, pt(c, 1.35, b), BLUE, 2.6); q = pt(c, 1.68, b + (-14 if dph == 0 else 0)); T(ax, *q, r"$i_0$", BLUE, 13); ang(ax, c, .75, 0, a, r"$\omega t$", 1.65 if dph else 1.5)
        if dph: right(ax, c, pt(c, 1, a), pt(c, 1, b), .22)
        T(ax, 1.5, -1.6, "circuit", fs=10); T(ax, 7, -1.6, "graph", fs=10); T(ax, 12.3, -1.6, "phasor diagram", fs=10); return save(fig, path)
    return g


def zigzag(path):
    fig, ax = canvas(6.0, None, (-.5, 8.6), (-1, 2.8))
    for o, k, s, i in ((0, "R", "zigzag wire A", r"$I_A$"), (4.8, "L", "compact coil B", r"$I_B$")): (resistor if k == "R" else inductor)(ax, (o, 0), (o + 3.2, 0), None); L(ax, (o, 0), (o, .6), c=CU); L(ax, (o + 3.2, 0), (o + 3.2, 2), (o + 2.4, 2), c=CU); acsrc(ax, (o + .8, 2), (o + 2.4, 2), "V"); L(ax, (o, 1.5), (o, 2), (o + .8, 2), c=CU); meter(ax, (o, .6), (o, 1.5), "A", r=.3); T(ax, o + .55, .95, i, fs=12); T(ax, o + 1.6, -.6, s, fs=10)
    return save(fig, path)


def reac(path):
    fig, ax = canvas(5.6, None, (-1, 8.6), (-.9, 3.9))
    for o, s in ((0, r"$X_L$"), (4.9, r"$X_C$")): V(ax, (o, 0), (o + 3.2, 0), INK, 1.4); V(ax, (o, 0), (o, 3.3), INK, 1.4); T(ax, o - .4, 3.2, s, fs=13); T(ax, o + 3.2, -.35, "f", fs=12)
    L(ax, (0, 0), (2.8, 2.8), c=RED, lw=2.4); x = np.linspace(.34, 3, 80); ax.plot(4.9 + x, 1 / x, color=BLUE, lw=2.4); T(ax, 1.5, -.65, r"$X_L=2\pi fL$", RED, 12); T(ax, 6.6, -.65, r"$X_C=1/2\pi fC$", BLUE, 12); return save(fig, path)


def lcr(path):
    fig, ax = canvas(5.8, None, (-.8, 8.2), (-1.0, 3.5)); inductor(ax, (0, 2.2), (2.5, 2.2), "L"); capacitor(ax, (2.5, 2.2), (4.6, 2.2), "C"); resistor(ax, (4.6, 2.2), (7.2, 2.2), "R"); L(ax, (0, 2.2), (0, 0), c=INK); L(ax, (7.2, 2.2), (7.2, 0), c=INK); acsrc(ax, (0, 0), (7.2, 0), None); T(ax, 3.6, -.7, r"$e=e_0\sin(\omega t+\phi)$", fs=12); arr(ax, (0, .7), (0, 1.4), "i", (-.3, 0)); 
    for a, b, s in ((.25, 2.25, r"$e_L$"), (2.75, 4.35, r"$e_C$"), (4.85, 6.95, r"$e_R$")): dim(ax, (a, 1.45), (b, 1.45), s)
    return save(fig, path)


def lcrph(path):
    fig, ax = canvas(4.6, None, (-1.5, 4.6), (-2.1, 3.6)); O = (0, 0); V(ax, (-.4, 0), (4.3, 0), INK, 1.2); V(ax, (0, -1.9), (0, 3.4), INK, 1.2); V(ax, O, (0, 3.0), GREEN, 2.4); V(ax, O, (0, -1.2), ORANGE, 2.4); V(ax, O, (2.4, 0), BLUE, 2.8); V(ax, O, (0, 1.8), PURPLE, 3); V(ax, O, (2.4, 1.8), RED, 2.8); L(ax, (0, 1.8), (2.4, 1.8), (2.4, 0), ls="--", lw=1.2); ang(ax, O, .75, 0, 36.9, r"$\phi$", 1.35); T(ax, .45, 2.9, r"$e_L$", GREEN, 13); T(ax, .4, -1.2, r"$e_C$", ORANGE, 13); T(ax, 1.5, -.35, r"$e_R=i_0R$", BLUE, 12); T(ax, -.75, 1.7, r"$e_L-e_C$", PURPLE, 12); T(ax, 1.25, 1.35, r"$e_0$", RED, 14); T(ax, 3.7, -.35, r"$i_0$", fs=13); V(ax, (2.45, 0), (3.6, 0), INK, 2.4)
    for s, p in (("O", (-.25, -.25)), ("A", (2.45, -.32)), ("K", (2.65, 1.95)), ("B′", (-.3, 2.15)), ("B", (-.3, 3.05)), ("C", (-.3, -1.3))): T(ax, *p, s, fs=11)
    return save(fig, path)


def imptri(path):
    fig, ax = canvas(3.6, None, (-.6, 4.4), (-.7, 2.7)); poly(ax, [(0, 0), (3, 0), (3, 2.25)], fc=LY); right(ax, (3, 0), (0, 0), (3, 1), .2); T(ax, 1.5, -.35, "R", fs=14); T(ax, 3.75, 1.1, r"$X_L-X_C$", fs=13); T(ax, 1.3, 1.35, "Z", RED, 15); ang(ax, (0, 0), .7, 0, 36.9, r"$\phi$", 1.4); T(ax, -.25, -.15, "O"); T(ax, 3.2, -.25, "A"); T(ax, 3.15, 2.45, "K"); return save(fig, path)


def power(path):
    fig, ax = canvas(W, None, (-.8, 14.2), (-2.3, 2.7)); x = np.linspace(0, 1, 400); w = 2 * np.pi * x
    for o, ph, s, av in ((0, 0, "(a) resistor: P is never negative", 1), (7.4, -np.pi / 2, "(b) inductor: + and – areas cancel", 0)):
        wax(ax, o, 0, 6.3, 2.2, 1.6); e, i = 1.4 * np.sin(w), .9 * np.sin(w + ph); P = 1.9 * np.sin(w) * np.sin(w + ph); X = o + 5.7 * x; ax.plot(X, e, color=RED, lw=1.8); ax.plot(X, i, color=BLUE, lw=1.8, ls="--"); ax.fill_between(X, 0, P, color="#CDE8C5", zorder=1); ax.plot(X, P, color=GREEN, lw=2.3); T(ax, o + 2.9, -2.0, s, fs=10)
        av and (L(ax, (o, .95), (o + 5.7, .95), ls=":", lw=1.4, c=GREEN), T(ax, o + 2.87, 2.15, r"$P_{av}=e_0i_0/2$", GREEN, 11))
        T(ax, o + (.35 if av else .45), 1.35 if av else 1.4, "e" if not av else "", RED, 12)
    T(ax, 1.42, 2.15, "P", GREEN, 12); T(ax, 4.4, -1.1, "i", BLUE, 12); T(ax, 4.75, -1.55, "e", RED, 12); T(ax, 8.6, -1.2, "P", GREEN, 12); T(ax, 10.3, 1.1, "i", BLUE, 12); return save(fig, path)


def lcosc(path):
    fig, ax = canvas(W, None, (-.8, 18.2), (-1.6, 3.4)); 
    for k, (o, q, I, s) in enumerate(((0, 1, 0, "t = 0\nall energy in C"), (3.7, .5, 1, "discharging"), (7.4, 0, 2, "t = T/4\nall energy in L"), (11.1, -.5, 1, "charging in\nreverse"), (14.8, -1, 0, "t = T/2\nall energy in C"))):
        L(ax, (o, 0), (o, .5), c=INK); L(ax, (o, 1.7), (o, 2.3), (o + 2.2, 2.3), (o + 2.2, 1.25), c=INK); L(ax, (o, 0), (o + 2.2, 0), (o + 2.2, .95), c=INK); y = np.linspace(.5, 1.7, 300); ax.plot(o + .24 * np.sin((y - .5) / 1.2 * 2 * np.pi * 5 + np.pi / 2) - .0, y, color=CU, lw=2); [L(ax, (o + 1.8, yy), (o + 2.6, yy), lw=2.6) for yy in (.95, 1.25)]
        if q: up, dn = ("+", "–") if q > 0 else ("–", "+"); n = 3 if abs(q) == 1 else 2; [T(ax, o + 2.2 + .28 * (j - (n - 1) / 2), 1.47, up, RED if up == "+" else BLUE, 11) for j in range(n)]; [T(ax, o + 2.2 + .28 * (j - (n - 1) / 2), .72, dn, RED if dn == "+" else BLUE, 11) for j in range(n)]
        if I: [ell(ax, (o + s0 * (.42 + .16 * j), 1.1), .3 + .22 * j, 1.5 + .3 * j, fc="none", ec=GREEN, lw=1.1) for j in range(I) for s0 in (-1, 1)]; arr(ax, (o + 1.5, 2.3), (o + .8, 2.3), r"$I_0$" if I == 2 else "I", (0, .4))
        T(ax, o + 1.2, -.9, f"({'abcde'[k]}) " + s, fs=9)
    return save(fig, path)


def lcgraph(path):
    fig, ax = canvas(W, None, (-.8, 14.6), (-1.9, 2.3)); wax(ax, 0, 0, 6.4, 1.8, 1.6, "q, I", "t"); sine(ax, 0, 0, 5.8, 1.3, f=np.cos); sine(ax, 0, 0, 5.8, 1.0, c=BLUE, ls="--"); T(ax, .75, 1.45, "q", RED, 13); T(ax, 2.1, 1.25, "I", BLUE, 13); T(ax, 3, -1.75, "ideal LC circuit: constant amplitude", fs=10); wax(ax, 7.8, 0, 6.2, 1.8, 1.6, "q", "t"); t = np.linspace(0, 5.7, 500); ax.plot(7.8 + t, 1.4 * np.exp(-.42 * t) * np.cos(2 * np.pi * t / 1.4), color=RED, lw=2.2); ax.plot(7.8 + t, 1.4 * np.exp(-.42 * t), color=GREY, lw=1.1, ls="--"); T(ax, 10.8, -1.75, "real circuit: damped oscillations", fs=10); return save(fig, path)


def _res(ax, o, R, col, w=4.6, h=3.0, lw=2.4): x = np.linspace(.12, 2.2, 400); y = 1 / np.sqrt(R**2 + (x - 1 / x)**2); ax.plot(o + x / 2.2 * w, y * h * .12, color=col, lw=lw, zorder=4); return x, y


def serres(path):
    fig, ax = canvas(6.4, None, (-.8, 12.6), (-1.0, 4.2)); inductor(ax, (0, 2.4), (2.0, 2.4), "L"); capacitor(ax, (2.0, 2.4), (3.4, 2.4), "C"); resistor(ax, (3.4, 2.4), (5.2, 2.4), "R"); L(ax, (0, 2.4), (0, 0)); L(ax, (5.2, 2.4), (5.2, 0)); acsrc(ax, (0, 0), (5.2, 0), "e"); arr(ax, (0, .8), (0, 1.5), "i", (-.3, 0)); wax(ax, 7.2, 0, 5.0, 3.6, 0, r"$i_{rms}$", "f"); _res(ax, 7.2, .125, RED); L(ax, (7.2 + 4.6 / 2.2, 0), (7.2 + 4.6 / 2.2, 2.9), ls="--", lw=1.1); T(ax, 7.2 + 4.6 / 2.2, -.35, r"$f_r$", fs=13); T(ax, 9.9 + 1.0, 2.7, r"$i_{max}=e_{rms}/R$", RED, 11); return save(fig, path)


def parres(path):
    fig, ax = canvas(6.4, None, (-.8, 12.6), (-1.0, 4.4)); inductor(ax, (.9, 3.2), (4.3, 3.2), "L"); capacitor(ax, (.9, 1.8), (4.3, 1.8), "C"); L(ax, (.9, 1.8), (.9, 3.2)); L(ax, (4.3, 1.8), (4.3, 3.2)); L(ax, (.9, 2.5), (0, 2.5), (0, 0)); L(ax, (4.3, 2.5), (5.2, 2.5), (5.2, 0)); acsrc(ax, (0, 0), (5.2, 0), "e"); arr(ax, (0, .8), (0, 1.5), "i", (-.3, 0)); arr(ax, (1.1, 3.2), (1.6, 3.2), r"$i_L$", (0, .38)); arr(ax, (1.1, 1.8), (1.6, 1.8), r"$i_C$", (0, -.4)); wax(ax, 7.2, 0, 5.0, 3.6, 0, r"$i_{rms}$", "f"); x = np.linspace(.42, 1.75, 300); y = .35 + 1.5 * abs(x - 1 / x)**1.6; m = y < 3.3; ax.plot(7.2 + x[m] * 2.2, y[m], color=BLUE, lw=2.4); L(ax, (9.4, 0), (9.4, .4), ls="--", lw=1.1); L(ax, (7.2, .35), (9.4, .35), ls=":", lw=1.1); T(ax, 9.4, -.35, r"$f_r$", fs=13); T(ax, 6.75, .4, r"$i_{min}$", fs=11); return save(fig, path)


def sharp(path):
    fig, ax = canvas(6.0, None, (-1.6, 7.6), (-1.4, 4.4)); wax(ax, 0, 0, 6.6, 3.9, 0, "current amplitude", r"$\omega$"); w = 6.0; f = lambda x, R: 1 / np.sqrt(R**2 + (x - 1 / x)**2)
    for R, c, s, y in ((.3, RED, "low R", 2.3), (.6, GREEN, "moderate R", 1.5), (1.4, BLUE, "high R", .72)): x = np.linspace(.12, 2.1, 400); ax.plot(x / 2.1 * w, 3.3 * .3 * f(x, R), color=c, lw=2.3, zorder=4)
    s = w / 2.1; x1, x2 = [(-.3 * k + np.sqrt(.09 + 4)) / 2 for k in (1, -1)]; h = 3.3 / np.sqrt(2); L(ax, (0, 3.3), (s, 3.3), ls=":", lw=1.2); L(ax, (0, h), (x2 * s, h), ls=":", lw=1.2); [L(ax, (x * s, 0), (x * s, y), ls="--", lw=1) for x, y in ((x1, h), (1, 3.3), (x2, h))]; V(ax, (x1 * s, h), (x2 * s, h), PURPLE, 1.6, style="<|-|>", ms=9); T(ax, -.55, 3.3, r"$e_0/R$", fs=11.5); T(ax, -.75, h, r"$e_0/\sqrt{2}R$", fs=11.5); T(ax, 5.0, 2.95, r"bandwidth $2\Delta\omega$", PURPLE, 11); L(ax, (3.9, 2.9), (3.0, h + .08), lw=.9, c=GREY); T(ax, x1 * s - .12, -.35, r"$\omega_2$", fs=12); T(ax, s, -.35, r"$\omega_r$", fs=12); T(ax, x2 * s + .16, -.35, r"$\omega_1$", fs=12); T(ax, 4.6, 1.95, "low R", RED, 10); L(ax, (4.2, 1.9), (3.56, 1.55), lw=.9, c=GREY); T(ax, 5.5, 1.5, "moderate R", GREEN, 10); L(ax, (4.7, 1.45), (4.3, .95), lw=.9, c=GREY); T(ax, 5.9, .2, "high R", BLUE, 10); T(ax, .9, 1.2, r"$X_C>X_L$", fs=11); T(ax, 6.4, .95, r"$X_L>X_C$", fs=11); T(ax, 3, -1.0, r"$\omega_1=\omega_r+\Delta\omega,\;\;\omega_2=\omega_r-\Delta\omega$", fs=11); return save(fig, path)


def choke(path):
    fig, ax = canvas(5.0, None, (-.4, 7.4), (-1.6, 2.6)); [rect(ax, 1.0, 1.2 + .13 * i, 5.0, .13, fc=LGR, lw=.9, z=1) for i in range(5)]; coil(ax, 1.4, 5.6, 1.52, .62, 11, lw=2.2); L(ax, (1.4, 2.14), (.3, 2.14), (.3, -.8), c=CU); L(ax, (5.6, 2.14), (6.7, 2.14), (6.7, -.8), c=CU); acsrc(ax, (.3, -.8), (3.5, -.8), "e"); circ(ax, (5.0, -.8), .36, fc=LY); L(ax, (4.75, -1.05), (5.25, -.55)); L(ax, (4.75, -.55), (5.25, -1.05)); L(ax, (3.5, -.8), (4.64, -.8)); L(ax, (5.36, -.8), (6.7, -.8), c=CU); T(ax, 5.0, -1.4, "lamp", fs=10); T(ax, 3.5, .5, "laminated soft iron core", fs=10); return save(fig, path)


ALL = dict(wave=wave, rmsfig=rmsfig, phasors=phasors, pureR=pure("R", 0), zigzag=zigzag, pureL=pure("L", -np.pi / 2), pureC=pure("C", np.pi / 2), reac=reac, lcr=lcr, lcrph=lcrph, imptri=imptri, power=power, lcosc=lcosc, lcgraph=lcgraph, serres=serres, parres=parres, sharp=sharp, choke=choke)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
