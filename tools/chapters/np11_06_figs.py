"""Diagrams for Notes - Physics XI, Ch 6 Mechanical Properties of Solids."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2
def rod(ax, x, y, l, r, fc=LB, ls="-", w=.28):
    rect(ax, x, y - r, l, 2 * r, fc=fc, ec="none") if fc != "none" else None
    L(ax, (x, y - r), (x + l, y - r), lw=2, ls=ls); L(ax, (x, y + r), (x + l, y + r), lw=2, ls=ls); ell(ax, (x, y), w, 2 * r, fc=fc if fc != "none" else "none", ls=ls); ell(ax, (x + l, y), w, 2 * r, fc="#C9DFF0" if fc != "none" else "none", ls=ls)


def tensile(path):
    fig, ax = canvas(W, None, (0, 13), (-1.0, 3.9))
    rod(ax, .8, 2.8, 3.6, .35); dim(ax, (.8, 3.5), (4.4, 3.5), "L"); rod(ax, .8, 1.2, 4.5, .29); L(ax, (4.4, 2.5), (4.4, .35), ls=":", c=GREY); dim(ax, (4.4, .5), (5.3, .5), "Δl"); V(ax, (5.45, 1.2), (6.3, 1.2), RED, 2.6); T(ax, 5.95, 1.55, "F", RED); V(ax, (.6, 1.2), (0, 1.2), RED, 2.6); T(ax, .3, 1.55, "F", RED); T(ax, 3, -.65, "(a) Tensile stress: length increases", fs=10.5)
    rod(ax, 7.7, 2.8, 4.4, .3); dim(ax, (7.7, 3.5), (12.1, 3.5), "L"); rod(ax, 7.7, 1.2, 3.5, .36); L(ax, (12.1, 2.5), (12.1, .35), ls=":", c=GREY); dim(ax, (11.2, .5), (12.1, .5), "Δl"); L(ax, (11.2, .8), (11.2, .35), ls=":", c=GREY); V(ax, (12.4, 1.2), (11.45, 1.2), RED, 2.6); T(ax, 12.45, 1.6, "F", RED); V(ax, (6.7, 1.2), (7.5, 1.2), RED, 2.6); T(ax, 7.0, 1.6, "F", RED); T(ax, 9.9, -.65, "(b) Compressive stress: length decreases", fs=10.5); return save(fig, path)


def cube(ax, x, y, a, d=.45, sh=0, fc=LB, ls="-", lw=2, hid=True):
    f = [(x, y), (x + a, y), (x + a + sh, y + a), (x + sh, y + a)]; o = np.array([d * a, .5 * d * a]); g = [tuple(np.array(p) + o) for p in f]
    if fc != "none": poly(ax, f, fc=fc, ec="none"); poly(ax, [f[3], f[2], g[2], g[3]], fc="#C9DFF0", ec="none"); poly(ax, [f[1], g[1], g[2], f[2]], fc="#B5D0E6", ec="none")
    L(ax, *f, f[0], lw=lw, ls=ls); L(ax, f[3], g[3], g[2], g[1], f[1], lw=lw, ls=ls); L(ax, f[2], g[2], lw=lw, ls=ls)
    if hid: L(ax, f[0], g[0], g[1], c=GREY, lw=1, ls="--"); L(ax, g[0], g[3], c=GREY, lw=1, ls="--")
    return f, g


def volume(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 4.5)); c = np.array([2.7, 2.1]); circ(ax, c, 1.25, fc=LB); circ(ax, c, .8, fc="white", ls="--"); T(ax, 2.7, 2.1, "V – ΔV", fs=10.5); T(ax, 2.7, 3.12, "V", fs=11)
    for a in range(0, 360, 45): V(ax, pt(c, 2.15, a + 22), pt(c, 1.35, a + 22), RED, 2.2)
    T(ax, 4.95, 3.1, "P", RED); T(ax, 2.7, -.65, "(a) Sphere pressed from all sides", fs=10.5)
    f, g = cube(ax, 7.8, .9, 1.7); q = 7.8 + .85 + .2; V(ax, (6.6, 1.75), (7.75, 1.75), RED, 2.4); V(ax, (11.6, 1.95), (10.0, 1.95), RED, 2.4); V(ax, (9.05, 4.1), (9.05, 2.85), RED, 2.4); V(ax, (8.6, -.2), (8.6, .85), RED, 2.4); V(ax, (7.7, -.05), (8.25, .55 + .3), RED, 2.0) if False else None; T(ax, 11.4, 2.3, "P", RED); T(ax, 6.8, 2.1, "P", RED); T(ax, 9.4, 3.9, "P", RED); T(ax, 8.95, -.05, "P", RED); T(ax, 9.2, -.65, "(b) Cube: same pressure on every face", fs=10.5); return save(fig, path)


def shear(path):
    fig, ax = canvas(W, None, (0, 12), (-1.1, 4.0)); A, B, C, D = map(np.array, ((1.0, .5), (3.6, .5), (3.6, 3.1), (1.0, 3.1))); s = np.array([.75, 0]); poly(ax, [A, B, C + s, D + s], fc=LB, ec="none"); L(ax, A, B, C, D, A, lw=2); L(ax, A, D + s, C + s, B, lw=1.8, ls="--", c=BLUE); hatch(ax, (.7, .5), (3.9, .5), side=-1, n=10); V(ax, (4.45, 3.1), (5.4, 3.1), RED, 2.8); T(ax, 5.1, 3.45, "F", RED)
    for p, l, d in ((A, "A", (-.25, .2)), (B, "B", (.3, .2)), (C, "C", (-.05, .28)), (D, "D", (-.25, .1)), (D + s, "D′", (.15, .3)), (C + s, "C′", (.1, .3))): T(ax, *(p + d), l)
    dim(ax, (.35, .5), (.35, 3.1), "l"); dim(ax, (1.0, 3.75), (1.75, 3.75), "Δl"); ang(ax, A, 1.3, 74, 90, "θ", 1.2); T(ax, 2.6, -.75, "(a) Front face ABCD of the cube", fs=10.5)
    f, g = cube(ax, 7.0, .7, 2.0, d=.6, fc=LB); cube(ax, 7.0, .7, 2.0, d=.6, sh=.55, fc="none", ls="--", lw=1.4, hid=False); V(ax, (10.65, 3.25), (11.6, 3.25), RED, 2.8); T(ax, 11.3, 3.6, "F", RED); V(ax, (7.0, .35), (6.0, .35), RED, 2.8); T(ax, 6.3, .7, "–F", RED); T(ax, 8.3, 3.0, "A", fs=11.5); T(ax, 11.2, 1.5, "θ = Δl/l", fs=10.5); T(ax, 8.9, -.75, "(b) The block under a couple F, –F", fs=10.5); T(ax, 6.7, 1.7, "l"); return save(fig, path)


def hooke(path):
    fig, ax = canvas(5.2, None, (-.9, 5.4), (-.9, 3.9)); axes(ax, (0, 0), 5.0, 3.6, "strain", "stress"); L(ax, (0, 0), (3.4, 3.1), c=BLUE, lw=2.8); L(ax, (1.3, 1.185), (2.6, 1.185), (2.6, 2.37), ls="--", c=GREY); T(ax, 1.95, .9, "strain", GREY, 10); T(ax, 3.12, 1.75, "stress", GREY, 10); T(ax, 2.6, 3.25, "slope = modulus", BLUE, 10.5, ha="right") if False else None; T(ax, 1.35, 2.6, "slope =\nmodulus", BLUE, 10.5); return save(fig, path)


def searle(path):
    fig, ax = canvas(W, None, (0, 12), (-1.2, 6.6)); hatch(ax, (.7, 6.2), (3.7, 6.2), side=1, n=10); L(ax, (2.2, 6.2), (2.2, 3.3), c=BLUE, lw=1.8); L(ax, (2.2, 3.3), (2.2, 2.5), c=BLUE, lw=1.8); dim(ax, (1.2, 6.15), (1.2, 3.3), "L"); L(ax, (1.0, 3.3), (2.5, 3.3), ls=":", c=GREY); L(ax, (1.0, 2.5), (2.5, 2.5), ls=":", c=GREY); dim(ax, (1.2, 3.3), (1.2, 2.5), "l"); rect(ax, 1.8, 1.5, .8, .8, fc="#C8A46A"); L(ax, (2.2, 2.5), (2.2, 2.3), c=BLUE, lw=1.8); T(ax, 2.2, 1.9, "M"); V(ax, (2.2, 1.5), (2.2, .4), RED, 2.6); T(ax, 2.7, .75, "Mg", RED); T(ax, 2.95, 4.7, "radius r", BLUE, 10); T(ax, 2.2, -.85, "(a) Wire loaded with Mg", fs=10.5)
    hatch(ax, (6.2, 6.2), (9.6, 6.2), side=1, n=12); L(ax, (7.0, 6.2), (7.0, 3.6), c=GREY, lw=2); L(ax, (8.8, 6.2), (8.8, 3.6), c=BLUE, lw=2); rect(ax, 6.7, 2.2, .6, 1.4, fc="#EEE"); rect(ax, 8.5, 2.2, .6, 1.4, fc="#EEE"); L(ax, (7.0, 2.95), (8.8, 2.95), lw=5, c="#7FB77E"); ell(ax, (7.9, 2.98), .5, .16, fc="white"); L(ax, (8.8, 2.9), (8.8, 1.75), lw=3); circ(ax, (8.8, 1.75), .2, fc="#DDD"); L(ax, (7.0, 2.2), (7.0, 1.3), lw=1.5); rect(ax, 6.65, .7, .7, .6, fc="#C8A46A"); L(ax, (9.0, 2.2), (9.0, 2.2)); L(ax, (9.05, 2.2), (9.35, 1.9), (9.35, 1.2), lw=1.5)
    for k in range(3): rect(ax, 9.0, .6 + .2 * k, .7, .18, fc="#C8A46A")
    for (x, y, s, c, x2, y2) in ((5.55, 5.0, "reference\nwire", GREY, 6.95, 4.9), (10.4, 5.0, "experimental\nwire", BLUE, 8.85, 4.9), (10.6, 3.2, "spirit level", GREEN, 8.15, 2.98), (10.7, 2.2, "micrometer\nscrew", INK, 9.0, 1.78), (10.75, .9, "slotted\nweights", INK, 9.75, .9), (5.6, 1.0, "dead\nweight", INK, 6.6, 1.0)):
        T(ax, x, y, s, c, 10); d = .75 if x > 8 else .65; L(ax, (x - d if x > 8 else x + d, y), (x2, y2), c=GREY, lw=.9)
    T(ax, 8.0, -.85, "(b) Searle’s apparatus", fs=10.5); return save(fig, path)


def poisson(path):
    fig, ax = canvas(W, None, (0, 13), (-1.0, 3.3))
    rod(ax, 1.1, 1.5, 3.2, .62, fc="none", ls="--"); rod(ax, 1.1, 1.5, 4.2, .42); dim(ax, (1.1, 2.75), (4.3, 2.75), "L"); L(ax, (4.3, 2.2), (4.3, 2.9), ls=":", c=GREY); L(ax, (4.3, .8), (4.3, .2), ls=":", c=GREY); L(ax, (5.3, .9), (5.3, .2), ls=":", c=GREY); dim(ax, (4.3, .35), (5.3, .35), "l"); V(ax, (5.5, 1.5), (6.2, 1.5), RED, 2.6); V(ax, (.9, 1.5), (.2, 1.5), RED, 2.6); T(ax, 2.6, .55, "dashed: original", GREY, 10); T(ax, 3.1, -.65, "(a) Stretched: longer and thinner", fs=10.5)
    rod(ax, 7.8, 1.5, 4.2, .42, fc="none", ls="--"); rod(ax, 7.8, 1.5, 3.2, .62); dim(ax, (7.8, 2.75), (12.0, 2.75), "L"); L(ax, (12.0, 2.1), (12.0, 2.9), ls=":", c=GREY); L(ax, (11.0, .8), (11.0, .2), ls=":", c=GREY); L(ax, (12.0, .9), (12.0, .2), ls=":", c=GREY); dim(ax, (11.0, .35), (12.0, .35), "l"); V(ax, (12.95, 1.5), (12.25, 1.5), RED, 2.6); V(ax, (6.9, 1.5), (7.6, 1.5), RED, 2.6); T(ax, 9.9, -.65, "(b) Compressed: shorter and thicker", fs=10.5); return save(fig, path)


def curveSS(path):
    fig, ax = canvas(6.6, None, (-1.3, 10.3), (-1.3, 5.7)); axes(ax, (0, 0), 9.9, 5.4, "strain", "stress"); A, B, C, D = map(np.array, ((1.5, 2.9), (2.0, 3.35), (3.4, 3.7), (8.8, 3.7)))
    P = pchip
    x = np.linspace(1.5, 8.8, 200); f = P([1.5, 2.0, 3.4, 6.3, 8.8], [2.9, 3.35, 3.7, 4.6, 3.7]); L(ax, (0, 0), A, c=BLUE, lw=2.8); curve(ax, x[x <= 2.02], f(x[x <= 2.02]), BLUE, 2.8); curve(ax, x[x >= 2.0], f(x[x >= 2.0]), RED, 2.8); E = C - np.array([3.7 * 1.5 / 2.9, 3.7]); L(ax, C, E, ls="--", c=GREEN, lw=2); V(ax, C + .45 * (E - C), C + .55 * (E - C), GREEN, 2); dot(ax, A, B, C, D, E)
    T(ax, 1.15, 3.0, "A"); T(ax, 2.2, 3.08, "B"); T(ax, 3.5, 3.35, "C"); T(ax, 9.15, 3.7, "D"); T(ax, E[0], -.35, "E"); T(ax, 3.35, 1.3, "unloading\nfrom C", GREEN, 10, ha="left"); dim(ax, (0, -.85), (E[0], -.85), ""); T(ax, 2.9, -.85, "permanent set", fs=10); T(ax, .1 + .75, 4.65, "elastic limit\n(yield point) B", BLUE, 10); V(ax, (1.5, 4.25), (1.95, 3.5), GREY, 1); T(ax, 8.8, 3.15, "fracture", RED, 10); T(ax, 6.0, 5.0, "plastic region B to D", RED, 10.5); T(ax, 2.6, 2.45, "", fs=10); T(ax, 4.0, 2.55, "proportional limit A", BLUE, 10, ha="left"); V(ax, (3.95, 2.6), (1.62, 2.88), GREY, 1); T(ax, .15, 1.9, "", fs=9); return save(fig, path)


def hyst(path):
    fig, ax = canvas(5.4, None, (-1.0, 6.6), (-.9, 4.6)); axes(ax, (0, 0), 6.2, 4.2, "strain", "stress"); t = np.linspace(0, 1, 100); bz = lambda p: np.array([(1 - t)**3 * p[0][k] + 3 * (1 - t)**2 * t * p[1][k] + 3 * (1 - t) * t**2 * p[2][k] + t**3 * p[3][k] for k in (0, 1)]); u = bz([(0, 0), (1.2, 2.4), (3.0, 1.9), (4.6, 3.8)]); d = bz([(0, 0), (1.6, .6), (3.8, 1.2), (4.6, 3.8)]); poly(ax, list(zip(*u)) + list(zip(*d[:, ::-1])), fc=LY, ec="none"); curve(ax, *u, BLUE, 2.6); curve(ax, *d, RED, 2.6); V(ax, u[:, 45], u[:, 52], BLUE, 2.4); V(ax, d[:, 60], d[:, 53], RED, 2.4); T(ax, 4.85, 4.0, "B"); T(ax, 1.75, 2.15, "A", BLUE); T(ax, 3.35, .95, "C", RED); T(ax, 1.95, 3.1, "increasing load", BLUE, 10.5); T(ax, 5.2, 1.6, "decreasing\nload", RED, 10.5); T(ax, 2.05, 1.35, "energy lost", fs=9.5); return save(fig, path)


def energy(path):
    fig, ax = canvas(5.0, None, (-1.0, 5.6), (-.9, 3.9)); poly(ax, [(0, 0), (4.0, 0), (4.0, 3.0)], fc=LY, ec="none"); axes(ax, (0, 0), 5.2, 3.6, "extension", "load"); L(ax, (0, 0), (4, 3), c=BLUE, lw=2.8); L(ax, (4, 0), (4, 3), (0, 3), ls="--", c=GREY); poly(ax, [(2.0, 0), (2.25, 0), (2.25, 1.69), (2.0, 1.5)], fc=LR); T(ax, -.35, 3, "F"); T(ax, 4, -.32, "l"); T(ax, 2.12, -.32, "dx", RED, 10.5); T(ax, 1.75, 1.75, "f", RED); T(ax, 3.15, .8, "W = ½Fl", fs=11); return save(fig, path)


def micro(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 3.6)); x = np.linspace(.4, 5.4, 300); a = 1.35 + .13 * np.sin(3.1 * x) + .1 * np.sin(7.3 * x + 1); b = a + .02 + .22 * np.abs(np.sin(1.55 * x + .5)); poly(ax, list(zip(x, a)) + [(5.4, .3), (.4, .3)], fc="#D9C5A6"); poly(ax, list(zip(x, b)) + [(5.4, 2.6), (.4, 2.6)], fc="#BFD3E6"); gap = b - a; k = [i for i in range(1, len(x) - 1) if gap[i] < gap[i - 1] and gap[i] < gap[i + 1]]; [circ(ax, (x[i], (a[i] + b[i]) / 2), .17, fc="none", ec=RED, z=8) for i in k]; T(ax, 2.9, 3.05, "red rings: real points of contact", RED, 10.5); T(ax, 2.9, 2.2, "upper body", fs=10.5); T(ax, 2.9, .6, "lower body", fs=10.5); T(ax, 2.9, -.65, "(a) Polished surfaces under a microscope", fs=10.5)
    hatch(ax, (6.6, .7), (11.6, .7), side=-1, n=16); rect(ax, 8.0, .7, 2.0, 1.2, fc=LB); V(ax, (10, 1.4), (11.3, 1.4), RED, 2.8); T(ax, 11.0, 1.75, "F", RED); V(ax, (8.0, .85), (6.9, .85), GREEN, 2.8); T(ax, 7.2, 1.25, "friction", GREEN, 10.5); V(ax, (9, 1.3), (9, 3.1), BLUE, 2.4); T(ax, 9.3, 2.9, "N", BLUE); V(ax, (9.3, 1.3), (9.3, -.1), PURPLE, 2.4); T(ax, 9.8, .05, "mg", PURPLE); T(ax, 9.1, -.65, "(b) Forces on a block pulled by F", fs=10.5); return save(fig, path)


def fgraph(path):
    fig, ax = canvas(6.2, None, (-1.1, 8.6), (-1.0, 4.4)); axes(ax, (0, 0), 8.2, 4.0, "", "friction"); T(ax, 7.0, -.4, "applied force F", fs=11); L(ax, (0, 0), (3.2, 3.2), c=BLUE, lw=2.8); t = np.linspace(3.2, 3.7, 20); L(ax, (3.2, 3.2), (3.6, 2.4), (7.6, 2.4), c=RED, lw=2.8); L(ax, (0, 3.2), (3.2, 3.2), (3.2, 0), ls=":", c=GREY); L(ax, (0, 2.4), (3.6, 2.4), ls=":", c=GREY); T(ax, -.5, 3.2, r"$F_L$", fs=14); T(ax, -.5, 2.4, r"$F_k$", fs=14); T(ax, 1.9, 1.2, "static:\nfriction = F", BLUE, 10.5, ha="left"); T(ax, 5.8, 2.75, "kinetic (sliding)", RED, 10.5); T(ax, 4.6, 3.45, "limiting friction", fs=10.5); T(ax, 1.5, -.4, "at rest", GREY, 10.5); return save(fig, path)


def rolling(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 3.3)); hatch(ax, (.4, .6), (3.6, .6), side=-1, n=10); rect(ax, 1.2, .6, 1.5, .9, fc=LB); V(ax, (2.7, 1.1), (3.6, 1.1), INK, 2.2); V(ax, (1.2, .75), (.2, .75), RED, 3.6); T(ax, 2, -.65, "(a) Sliding: more friction", fs=10.5); hatch(ax, (4.4, .6), (7.6, .6), side=-1, n=10); circ(ax, (5.9, 1.3), .7, fc=LB); V(ax, (5.45, 2.2), (6.35, 2.2), INK, 2, rad=-.4); V(ax, (6.7, 1.3), (7.5, 1.3), INK, 2.2); V(ax, (5.9, .72), (5.35, .72), RED, 2.0); T(ax, 6.0, -.65, "(b) Rolling: least friction", fs=10.5); c = np.array([10, 1.6]); circ(ax, c, 1.45, fc="#CCD6DF"); circ(ax, c, 1.12, fc="white"); circ(ax, c, .7, fc="#CCD6DF"); circ(ax, c, .4, fc="white"); [circ(ax, pt(c, .91, a), .19, fc=ORANGE) for a in range(0, 360, 40)]; T(ax, 10, -.65, "(c) Ball bearing", fs=10.5); return save(fig, path)


ALL = dict(tensile=tensile, volume=volume, shear=shear, hooke=hooke, searle=searle, poisson=poisson, curveSS=curveSS, hyst=hyst, energy=energy, micro=micro, fgraph=fgraph, rolling=rolling)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
