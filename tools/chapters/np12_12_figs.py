"""Diagrams for Notes - Physics XII, Ch 12 Electromagnetic Induction."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np12_10_figs import fin, fout, grid, arr
W = 7.2; B_ = r"$\vec{B}$"; v_ = r"$\vec{v}$"; CU = "#B5531C"; NR, SB = "#E06666", "#6FA8DC"


def coil(ax, x0, x1, y, r=.6, n=7, c=CU, lw=2.4, z=4):
    t = np.linspace(0, 2 * np.pi * n, 80 * n); w = (x1 - x0) / n; ax.plot(x0 + (x1 - x0) * t / t[-1] + .28 * w * np.cos(t + np.pi / 2), y + r * np.sin(t + np.pi / 2), color=c, lw=lw, zorder=z)

def vcoil(ax, y0, y1, x, r=.5, n=6, c=CU, lw=2.4, z=4):
    t = np.linspace(0, 2 * np.pi * n, 80 * n); w = (y1 - y0) / n; ax.plot(x + r * np.sin(t + np.pi / 2), y0 + (y1 - y0) * t / t[-1] + .28 * w * np.cos(t + np.pi / 2), color=c, lw=lw, zorder=z)


def mag(ax, x, y, w=1.8, h=.55, lab="SN"):
    for i, k in enumerate(lab): rect(ax, x + i * w / 2, y - h / 2, w / 2, h, fc=NR if k == "N" else SB, z=5); T(ax, x + (i + .5) * w / 2, y, k, "white", 13)


def faraday(path):
    fig, ax = canvas(5.8, None, (-.4, 8), (-2.4, 1.6)); mag(ax, 0, .3); V(ax, (.4, 1.0), (1.5, 1.0), RED, 2.2); T(ax, 1.75, 1.05, v_, RED, 13); coil(ax, 3.2, 6.6, .3, .75, 7); L(ax, (3.2, 1.05), (2.8, 1.05), (2.8, -1.7), (4.4, -1.7), c=CU, lw=2); L(ax, (6.6, 1.05), (7.1, 1.05), (7.1, -1.7), (5.4, -1.7), c=CU, lw=2); meter(ax, (4.4, -1.7), (5.4, -1.7), "G", r=.36); T(ax, 7.6, .3, "coil", fs=10.5)
    return save(fig, path)


def twocoils(path):
    fig, ax = canvas(6.4, None, (-.6, 9.6), (-2.5, 1.7)); 
    for o, n in ((0, r"$C_1$"), (5.2, r"$C_2$")): coil(ax, o + .7, o + 3.3, .3, .75, 6); T(ax, o + 2.0, 1.4, n, fs=13); L(ax, (o + .7, 1.05), (o + .2, 1.05), (o + .2, -1.7), c=CU, lw=2); L(ax, (o + 3.3, 1.05), (o + 3.8, 1.05), (o + 3.8, -1.7), c=CU, lw=2)
    meter(ax, (1.4, -1.7), (2.6, -1.7), "G", r=.36); L(ax, (.2, -1.7), (1.4, -1.7), c=CU, lw=2); L(ax, (2.6, -1.7), (3.8, -1.7), c=CU, lw=2); cell(ax, (5.4, -1.7), (7.0, -1.7), None); key(ax, (7.0, -1.7), (9.0, -1.7), "K", .4)
    return save(fig, path)


def lenz(path):
    fig, ax = canvas(W, None, (-3.2, 10.1), (-2.3, 2.3))
    for o, sg, s in ((0, 1, "(a) N pole approaches:\nnear face becomes N (repels)"), (7, -1, "(b) N pole moves away:\nnear face becomes S (attracts)")):
        t = np.linspace(0, 2 * np.pi, 200); tt = t if sg > 0 else -t; ax.plot(o + 1.0 + .45 * np.cos(t), 1.3 * np.sin(t), color=CU, lw=3, zorder=3); k = (15 if sg > 0 else 85); mag(ax, o - 2.6, 0); V(ax, (o - 2.2, .75), (o - .9, .75), RED, 2.2) if sg > 0 else V(ax, (o - .9, .75), (o - 2.2, .75), RED, 2.2); T(ax, o - 1.55, 1.1, v_, RED, 13)
        # near side of the ring (towards the magnet, left half) drawn thicker; induced current seen from the magnet
        a = np.radians(np.linspace(140, 220, 20)); a = a if sg > 0 else a[::-1]; curve(ax, o + 1.0 + .45 * np.cos(a), 1.3 * np.sin(a), GREEN, 3, arrow=.6, z=6); V(ax, (o + 1.0, 0), (o + (-.3 if sg > 0 else 2.3), 0), PURPLE, 2.4); T(ax, o + (.05 if sg > 0 else 2.55), .35 if sg > 0 else 0, r"$\vec{m}$", PURPLE, 13); T(ax, o - .1, -1.95, s, fs=9.5)
    return save(fig, path)


def jump(path):
    fig, ax = canvas(5.0, None, (-1.4, 6), (-2.6, 3.4)); rect(ax, .55, -1.2, .6, 3.4, fc=LGR); vcoil(ax, -.9, .7, .85, .55, 6); t = np.linspace(0, 2 * np.pi, 100); 
    for y, l in ((1.1, "--"), (2.6, "-")): ax.plot(.85 + .75 * np.cos(t), y + .2 * np.sin(t), color=GREY if l == "--" else "#8A8FA0", lw=2 if l == "--" else 5, ls=l, zorder=5)
    V(ax, (2.0, 1.2), (2.0, 2.6), RED, 2.4); T(ax, 3.35, 2.6, "metal ring\njumps up", fs=10); L(ax, (1.4, -.9), (2.4, -.9), (2.4, -2.1), c=CU, lw=2); L(ax, (.3, -.9), (-.4, -.9), (-.4, -2.1), (.2, -2.1), c=CU, lw=2); T(ax, 2.95, .1, "coil", fs=10); T(ax, 0.85, -1.5, "iron core", fs=9.5); L(ax, (.2, -2.1), (.3, -2.1), c=CU); from pf import ac as _a; circ(ax, (.75, -2.1), .3, fc="white"); T(ax, .75, -2.1, "~", fs=15); L(ax, (.3, -2.1), (.45, -2.1), c=CU, lw=2); L(ax, (1.05, -2.1), (1.3, -2.1), c=CU, lw=2); key(ax, (1.3, -2.1), (2.4, -2.1), "K", -.35)
    return save(fig, path)


def flux(path):
    fig, ax = canvas(5.4, None, (-2.6, 6.8), (-2, 2.4)); [V(ax, (-2.4, y), (3.0, y + .0), BLUE, 1.3, ms=10, z=1) for y in (-1.5, -.9, -.3, .3, .9, 1.5)]; ell(ax, (0, 0), 1.3, 3.0, ang=-25, fc="#FBE3D0", ec=CU, lw=2, z=2) ; n = np.array(pt((0, 0), 1, 0 + 25)); V(ax, (0, 0), 2.3 * np.array(pt((0, 0), 1, -25)), RED, 2.6, z=5); T(ax, *(2.65 * np.array(pt((0, 0), 1, -25))), r"$d\vec{a}$", RED, 14, bg="white"); L(ax, (0, 0), (2.2, 0), ls="--", lw=1.2, z=4); ang(ax, (0, 0), 1.1, -25, 0, r"$\theta$", 1.25); T(ax, 3.35, 1.5, B_, BLUE, 14); T(ax, 5.2, .2, r"$d\phi=\vec{B}\cdot d\vec{a}$" + "\n" + r"$=B\,da\,\cos\theta$", fs=13)
    return save(fig, path)


def rail(path):
    fig, ax = canvas(5.6, None, (-1.2, 7.4), (-1.0, 3.8)); grid(ax, np.arange(-.6, 6.9, .95), (-.55, .75, 1.6, 2.5, 3.45), fin, .12); L(ax, (6, 0), (0, 0), (0, 3), (6, 3), c=CU, lw=3); L(ax, (3.4, -.1), (3.4, 3.1), c=INK, lw=5); L(ax, (4.6, 0), (4.6, 3), c=GREY, lw=2, ls="--"); V(ax, (3.45, 1.15), (4.5, 1.15), RED, 2.4); T(ax, 4.0, 1.45, v_, RED, 14, bg="white"); dim(ax, (-.45, 0), (-.45, 3), r"$\ell$", bg="white"); dim(ax, (0, .4), (3.35, .4), "x", bg="white"); T(ax, 3.4, 3.35, "Q", bg="white"); T(ax, 3.4, -.38, "P", bg="white"); arr(ax, (1.5, 3), (.9, 3), "i", (0, -.3)); T(ax, 7.1, 3.0, B_, BLUE, 14); dim(ax, (3.45, 2.1), (4.55, 2.1), "v dt", bg="white")
    return save(fig, path)


def rod(path):
    fig, ax = canvas(4.4, None, (-1.6, 4.4), (-1, 4)); grid(ax, np.arange(-1.1, 4, .95), (-.5, .55, 1.6, 2.65, 3.6), fin, .12); rect(ax, .98, 0, .55, 3.1, fc="#F3D3BC", lw=1.6, z=5); [T(ax, 1.25, 2.95 - .25 * i, "+", RED, 13) for i in range(3)]; [T(ax, 1.25, .12 + .22 * i, "–", BLUE, 13) for i in range(3)]; [t.set_zorder(8) for t in ax.texts]; V(ax, (1.6, 1.55), (2.9, 1.55), RED, 2.4, z=7); T(ax, 3.15, 1.6, v_, RED, 14, bg="white"); circ(ax, (1.25, 1.55), .14, fc=BLUE, ec=BLUE, z=8); V(ax, (1.25, 1.4), (1.25, .75), GREEN, 2.2, z=8); T(ax, .45, 1.15, r"$\vec{F}_m$", GREEN, 12, bg="white"); T(ax, .8, 3.25, "Q", bg="white"); T(ax, .8, -.1, "P", bg="white"); T(ax, 4.0, 3.1, B_, BLUE, 13)
    return save(fig, path)


def rotbar(path):
    fig, ax = canvas(4.6, None, (-3, 3.4), (-2.8, 2.8)); grid(ax, np.arange(-2.6, 2.9, 1.04), np.arange(-2.4, 2.6, .96), fout, .11); circ(ax, (0, 0), 2.2, fc="none", ec=GREY, ls="--"); u = np.array(pt((0, 0), 1, 30)); L(ax, (0, 0), 2.2 * u, c=CU, lw=6, z=5); dot(ax, (0, 0), c=INK, r=7); L(ax, 1.25 * u, 1.5 * u, c=RED, lw=7, z=6); T(ax, 1.05, 1.3, r"$d\ell$", RED, 13, bg="white"); v = np.array((-u[1], u[0])); V(ax, 1.4 * u, 1.4 * u - 1.0 * v, PURPLE, 2.2, z=6); T(ax, 1.95, -.3, v_, PURPLE, 14, bg="white"); T(ax, -.35, -.25, "O", bg="white"); T(ax, 2.2, 1.35, "A", bg="white"); a = np.radians(np.linspace(100, 60, 20)); curve(ax, 2.45 * np.cos(a), 2.45 * np.sin(a), INK, 1.8, arrow=.95); T(ax, 0.1, 2.6, r"$\omega$", fs=14, bg="white"); T(ax, .75, .1, r"$\ell$", fs=13, bg="white")
    return save(fig, path)


def swing(path):
    fig, ax = canvas(5.4, None, (-4, 4.4), (-3.6, 2.2)); O = (0, 1.8); R = 4.2; hatch(ax, (-.7, 1.8), (.7, 1.8), 1, 8); a = np.radians(np.linspace(-150, -30, 80)); ax.plot(O[0] + R * np.cos(a), O[1] + R * np.sin(a), color=GREY, lw=5, zorder=1); L(ax, O, pt(O, R, -132), lw=1.4); L(ax, O, pt(O, R, -48), lw=1.2, ls="--", c=GREY); L(ax, O, (0, -2.4), lw=1.1, ls="--", c=GREY); th = -132; c = np.array(pt(O, R, th)); u = np.array((-np.sin(np.radians(th)), np.cos(np.radians(th)))); w = np.array(pt((0, 0), 1, th)); 
    for s0, s1, n in ((-.8, 0, "S"), (0, .8, "N")): poly(ax, [c + s0 * u - .2 * w, c + s1 * u - .2 * w, c + s1 * u + .2 * w, c + s0 * u + .2 * w], fc=NR if n == "N" else SB, z=5); T(ax, *(c + (s0 + s1) / 2 * u), n, "white", 10)
    ang(ax, O, 1.1, -132, -90, r"$\theta_0$", 1.3); t = np.linspace(0, 2 * np.pi, 80); [ax.plot(dx + .16 * np.cos(t), -2.4 + .72 * np.sin(t), color=CU, lw=2, zorder=4) for dx in (-.16, 0, .16)]; T(ax, 1.15, -3.2, "coil", fs=10.5); L(ax, (.85, -3.15), (.3, -2.95), lw=.9, c=GREY); T(ax, 3.3, .3, "circular arc", fs=10)
    return save(fig, path)


def swgraph(path):
    fig, axs = plt.subplots(2, 1, figsize=(6.0, 4.2)); T0, th0 = 2.0, 1.0; t = np.linspace(0, 2.0, 2000); th = -th0 * np.cos(2 * np.pi * t / T0); w = .09; ph = 1 / (1 + (th / w)**2)**1.5; e = -np.gradient(ph, t); 
    for a, y, s, c in ((axs[0], ph, r"$\phi$", BLUE), (axs[1], e / abs(e).max(), "e", RED)):
        a.plot(t, y, color=c, lw=2); a.axhline(0, color=INK, lw=1.1); a.set_yticks([]); [a.spines[k].set_visible(False) for k in ("top", "right", "bottom")]; a.set_ylabel(s, rotation=0, fontsize=15, labelpad=12); a.set_xlim(0, 2.05); a.set_xticks([.5, 1, 1.5, 2]); a.set_xticklabels([r"$T_0/4$", r"$T_0/2$", r"$3T_0/4$", r"$T_0$"], fontsize=12); a.tick_params(length=0)
    axs[1].text(.40, -1.15, r"$-e_0$", color=RED, fontsize=12, ha="right"); axs[1].text(.60, .9, r"$+e_0$", color=RED, fontsize=12); axs[1].set_ylim(-1.35, 1.35); axs[1].set_xlabel("time", fontsize=12); fig.tight_layout(); fig.savefig(path, dpi=220); plt.close(fig); return path


def rect2(path):
    fig, ax = canvas(5.0, None, (-.8, 6.2), (-.6, 3.0)); coil(ax, 0, 0 + 1e-6, 0) if 0 else None; vcoil(ax, .5, 2.0, 0, .35, 5); T(ax, -.6, 1.25, "coil", fs=10); L(ax, (.35, 2.05), (.35, 2.5), (1.2, 2.5)); diode(ax, (1.2, 2.5), (2.6, 2.5), "D", .4); resistor(ax, (2.6, 2.5), (4.4, 2.5), "R"); capacitor(ax, (4.4, 2.5), (4.4, 0), "C", -.5) ; L(ax, (4.4, 2.5), (5.6, 2.5), (5.6, 1.6)); L(ax, (5.6, .9), (5.6, 0), (.35, 0), (.35, .45)); meter(ax, (5.6, 1.6), (5.6, .9), "V", r=.33)
    return save(fig, path)


def gener(path):
    fig, ax = canvas(5.6, None, (-4.4, 4.8), (-4.2, 2.4))
    for x, s, c in ((-4.1, "N", "#F2A6A0"), (2.9, "S", "#A9C9EC")): rect(ax, x, -1.3, 1.2, 2.6, fc=c); T(ax, x + .6, 0, s, "white", 18)
    [V(ax, (-2.8, y), (2.8, y), GREEN, 1.0, ms=9, z=0) for y in (-.95, -.3, .35, 1.0)]; a, b, c, d = (-1.9, -.75), (-1.1, 1.05), (1.9, .75), (1.1, -1.05); L(ax, (-.25, -.92), a, b, c, d, (.25, -1.0), c=CU, lw=3.2, z=4); L(ax, (0, -4.0), (0, 1.9), ls="--", lw=1.1, c=GREY)
    for s, p in (("a", (-2.15, -.8)), ("b", (-1.15, 1.35)), ("c", (2.15, .85)), ("d", (1.25, -1.35))): T(ax, *p, s, fs=11.5)
    L(ax, (-.25, -.92), (-.25, -2.0), c=CU, lw=2.4); L(ax, (.25, -1.0), (.25, -2.75), c=CU, lw=2.4); [ell(ax, (0, y), 1.3, .42, fc="#E8C872", z=5) for y in (-2.0, -2.8)]; T(ax, 1.55, -2.0, "slip rings", fs=9.5)
    for y, yy in ((-2.0, -2.0), (-2.8, -2.8)): rect(ax, -1.15, y - .16, .45, .32, fc=GREY, z=6); L(ax, (-1.15, y), (-2.6, y), lw=1.8)
    resistor(ax, (-2.6, -2.0), (-2.6, -2.8), None, .5); T(ax, -3.25, -2.4, "load", fs=9.5); T(ax, -1.3, -3.3, "brushes", fs=9.5); k = np.radians(np.linspace(200, 340, 40)); curve(ax, .55 * np.cos(k), -3.75 + .16 * np.sin(k), INK, 1.8, arrow=.97); T(ax, .85, -3.75, r"$\omega$", fs=14); 
    return save(fig, path)


def acwave(path):
    fig, ax = canvas(6.2, None, (-.6, 9), (-3.0, 1.9)); V(ax, (0, 0), (8.8, 0), INK, 1.3); V(ax, (0, -1.4), (0, 1.7), INK, 1.3); t = np.linspace(0, 8, 200); ax.plot(t, 1.2 * np.sin(t * np.pi / 4), color=RED, lw=2.4); T(ax, -.3, 1.6, "e", fs=13); T(ax, 8.8, -.3, "t", fs=12); T(ax, -.35, 1.2, r"$e_0$", fs=12); L(ax, (0, 1.2), (2, 1.2), ls=":", lw=1.1)
    for i, s in enumerate(("0", "T/4", "T/2", "3T/4", "T")): T(ax, 2 * i + (-.3 if i == 2 else .2 if i else .15), -.3 if i != 3 else .3, s, fs=10)
    for i in range(5): c = (2 * i, -2.2); a = 90 - 90 * i; u = np.array(pt((0, 0), .55, a)); L(ax, np.array(c) - u, np.array(c) + u, c=CU, lw=3.4); circ(ax, np.array(c) + u, .1, fc=CU, ec=CU); n = np.array(pt((0, 0), .55, a - 90)); V(ax, c, np.array(c) + n, PURPLE, 1.6, ms=9)
    V(ax, (.7, -2.85), (1.6, -2.85), GREEN, 1.8, ms=10); T(ax, 1.9, -2.85, B_, GREEN, 12)
    return save(fig, path)


def dcgen(path):
    fig, ax = canvas(6.2, None, (-2.6, 9), (-1.5, 1.9)); 
    for a in (0, 180): t = np.radians(np.linspace(a + 8, a + 172, 40)); ax.plot(-.9 + .75 * np.cos(t), .75 * np.sin(t), color="#C99A2E", lw=8, solid_capstyle="butt")
    for s in (-1, 1): rect(ax, -.9 + s * 1.05 - .15, -.25, .3, .5, fc=GREY)
    T(ax, -.9, -1.2, "split ring commutator", fs=9.5); V(ax, (2, 0), (8.8, 0), INK, 1.3); V(ax, (2, -.3), (2, 1.7), INK, 1.3); t = np.linspace(0, 6.3, 300); ax.plot(2 + t, 1.2 * abs(np.sin(t * np.pi / 2.1)), color=RED, lw=2.4); T(ax, 1.7, 1.6, "e", fs=13); T(ax, 8.8, -.3, "t", fs=12); T(ax, 5.2, -.6, "pulsating DC", fs=10)
    return save(fig, path)


def loopout(path):
    fig, ax = canvas(6.2, None, (-4.2, 5.6), (-1.2, 4.0)); rect(ax, -3.9, -.6, 5.4, 4.2, fc=LB, ec=GREY, lw=1.1, z=0, ls="--"); grid(ax, np.arange(-3.5, 1.3, .95), (-.2, .75, 1.55, 2.35, 3.2), fin, .12); L(ax, (-1.6, .3), (3.0, .3), (3.0, 2.7), (-1.6, 2.7), (-1.6, .3), c=CU, lw=3.2); arr(ax, (.2, 2.7), (.8, 2.7), "i", (0, .3)); arr(ax, (.8, .3), (.2, .3)); arr(ax, (-1.6, 1.0), (-1.6, 1.8)); V(ax, (3.0, 1.5), (4.6, 1.5), RED, 2.6); T(ax, 4.95, 1.5, r"$\vec{F},\ \vec{v}$", RED, 13); V(ax, (-1.6, 2.1), (-3.0, 2.1), GREEN, 2.4); T(ax, -3.35, 2.05, r"$\vec{F}_1$", GREEN, 13, bg="white"); V(ax, (0, 2.75), (0, 3.6), GREEN, 2); T(ax, -.42, 3.45, r"$\vec{F}_2$", GREEN, 12, bg="white"); V(ax, (0, .25), (0, -.7), GREEN, 2); T(ax, .42, -.55, r"$\vec{F}_3$", GREEN, 12, bg="white"); dim(ax, (3.45, .3), (3.45, 2.7), "L") if 0 else T(ax, 2.65, 1.95, "L", fs=12); dim(ax, (-1.6, -.9), (1.5, -.9), "x"); T(ax, 4.6, 3.2, B_ + " into paper", BLUE, 10)
    return save(fig, path)


def eddy(path):
    fig, ax = canvas(W, None, (-3, 9.6), (-2.6, 2.6)); 
    # (a) plate leaving the field
    rect(ax, -2.6, -1.8, 2.6, 3.6, fc=LB, ec=GREY, lw=1.1, ls="--", z=0); [fin(ax, x, y, .11) for x in (-2.2, -1.5) for y in (-1.4, -.5, .4, 1.3)]; rect(ax, -1.2, -1.2, 2.8, 2.4, fc="#E9C7AE", lw=1.6, z=2); t = np.linspace(2 * np.pi, 0, 200); [curve(ax, .1 + a * np.cos(t), b * np.sin(t), RED, 1.8, arrow=(.25, .75), z=4) for a, b in ((.45, .35), (.8, .65), (1.1, .95))]; V(ax, (1.65, 0), (2.7, 0), INK, 2.4); T(ax, 2.9, .3, v_, fs=13); T(ax, .1, -2.3, "(a) eddy currents in a plate\nleaving the field", fs=9.5)
    # (b) pendulum
    O = (6.6, 2.3); hatch(ax, (6.0, 2.3), (7.2, 2.3), 1, 7); P = pt(O, 3.1, -112); L(ax, O, P, lw=2); circ(ax, P, .62, fc="#E9C7AE", lw=1.8, z=4); Q = pt(O, 3.1, -68); L(ax, O, Q, lw=1.1, ls="--", c=GREY); circ(ax, Q, .62, fc="none", ec=GREY, ls="--"); rect(ax, 5.95, -1.6, 1.3, 1.5, fc=LB, ec=BLUE, lw=1.3, z=1); [fin(ax, x, y, .1) for x in (6.25, 6.95) for y in (-1.3, -.85, -.4)]; T(ax, 6.6, -2.3, "(b) copper disc swinging\nthrough a magnetic field", fs=9.5)
    return save(fig, path)


def selfL(path):
    fig, ax = canvas(5.2, None, (-.4, 6.6), (-2.2, 2.2)); coil(ax, 1.0, 4.8, .8, .6, 8); L(ax, (1.0, 1.4), (.2, 1.4), (.2, -1.5), (1.2, -1.5), c=CU, lw=2); L(ax, (4.8, 1.4), (6.0, 1.4), (6.0, -1.5), (5.2, -1.5), c=CU, lw=2); cell(ax, (1.2, -1.5), (2.6, -1.5), None); key(ax, (2.6, -1.5), (3.8, -1.5), "K", .4); resistor(ax, (3.8, -1.5), (5.2, -1.5), "Rh"); V(ax, (4.1, -1.95), (4.95, -1.05), INK, 1.4, ms=10); [V(ax, (.6, y), (5.4, y), BLUE, 1.2, ms=10, z=2) for y in (.5, .8, 1.1)]; T(ax, 5.65, .8, r"$\phi$", BLUE, 14); arr(ax, (.2, -.6), (.2, .1), "I", (.3, 0))
    return save(fig, path)


def eden(path):
    fig, ax = canvas(5.4, None, (-.8, 7.2), (-1.7, 1.9)); rect(ax, 0, -.75, 6.2, 1.5, fc=LB, ec="none", z=0); coil(ax, 0, 6.2, 0, .75, 14, lw=1.9); ell(ax, (0, 0), .5, 1.5, fc="#D6E4F5", ec=BLUE, z=1); [V(ax, (.6, y), (5.8, y), BLUE, 1.3, ms=10, z=2) for y in (-.35, 0, .35)]; dim(ax, (1.9, -1.2), (4.3, -1.2), r"$\ell$"); L(ax, (1.9, -1.35), (1.9, 1.05), ls="--", lw=1.3); L(ax, (4.3, -1.35), (4.3, 1.05), ls="--", lw=1.3); T(ax, 3.1, 1.3, r"volume $A\ell$, energy $U_B$", fs=12); T(ax, -.55, 0, "A", BLUE, 12); T(ax, 6.7, 0, B_, BLUE, 14)
    return save(fig, path)


def coaxL(path):
    fig, ax = canvas(5.6, None, (-1.6, 7.4), (-2, 2)); rect(ax, 0, -1.4, 6, 2.8, fc=LGR, ec="none", z=0); L(ax, (0, 1.4), (6, 1.4), lw=1.8); L(ax, (0, -1.4), (6, -1.4), lw=1.8); rect(ax, 0, -.4, 6.4, .8, fc="#E8B08C", lw=1.5, z=2); ell(ax, (0, 0), .9, 2.8, fc="white", lw=1.8, z=3); ell(ax, (0, 0), .3, .8, fc="#E8B08C", lw=1.5, z=4); rect(ax, 3.2, .85, .8, .2, fc=RED, ec=RED, z=5); T(ax, 4.5, .95, "dr", RED, 11); V(ax, (2.6, 0), (2.6, .9), BLUE, 1.6, ms=9, z=6); T(ax, 2.35, .65, "r", BLUE, 12); arr(ax, (4.4, 0), (5.1, 0)); T(ax, 5.3, -.02, "I", RED, 12); arr(ax, (5.1, -1.4), (4.4, -1.4)); T(ax, 4.75, -1.7, "I", RED, 12); T(ax, -.95, .15, "a", fs=12); L(ax, (-.8, .15), (-.05, .2), lw=.9, c=GREY); T(ax, -.95, 1.05, "b", fs=12); L(ax, (-.8, 1.05), (-.05, .95), lw=.9, c=GREY); dim(ax, (0, 1.75), (6, 1.75), r"$\ell$")
    return save(fig, path)


def mutual(path):
    fig, ax = canvas(6.4, None, (-.6, 9.8), (-2.4, 1.9)); 
    for o, n in ((0, r"$N_1$ (primary)"), (5.0, r"$N_2$ (secondary)")): coil(ax, o + .8, o + 3.4, .4, .7, 6); T(ax, o + 2.1, 1.55, n, fs=11); L(ax, (o + .8, 1.1), (o + .2, 1.1), (o + .2, -1.7), c=CU, lw=2); L(ax, (o + 3.4, 1.1), (o + 4.0, 1.1), (o + 4.0, -1.7), c=CU, lw=2)
    [V(ax, (.5, y), (8.8, y), BLUE, 1.2, ms=10, z=2) for y in (.2, .6)]; T(ax, 9.25, .4, r"$\phi_{21}$", BLUE, 13); cell(ax, (.2, -1.7), (1.5, -1.7), None); key(ax, (1.5, -1.7), (2.7, -1.7), "K", .4); resistor(ax, (2.7, -1.7), (4.0, -1.7), "Rh"); V(ax, (2.95, -2.1), (3.8, -1.3), INK, 1.4, ms=10); L(ax, (5.2, -1.7), (6.5, -1.7), c=CU, lw=2); L(ax, (7.7, -1.7), (9.0, -1.7), c=CU, lw=2); meter(ax, (6.5, -1.7), (7.7, -1.7), "G", r=.36); arr(ax, (.2, -.7), (.2, 0), r"$I_1$", (.42, 0))
    return save(fig, path)


def charger(path):
    fig, ax = canvas(5.0, None, (-1.6, 6.4), (-2.2, 3.0)); rect(ax, -.8, -1.6, 3.4, .8, fc=LGR); T(ax, 4.5, -1.2, "charging base", fs=10); rect(ax, .55, -.8, .7, 2.4, fc="#DDE3EA", lw=1.3, z=1); vcoil(ax, -.6, 1.4, .9, .48, 9, c=BLUE); poly(ax, [(-.2, .1), (2.0, .1), (2.0, 2.6), (-.2, 2.6)], fc="none", lw=1.8); vcoil(ax, .3, 1.0, .9, .8, 3, c=RED); T(ax, 4.2, 1.9, "toothbrush\nhandle", fs=10); T(ax, 4.4, .65, r"coil $N_H$ in handle", RED, 10); T(ax, 4.4, -.2, r"coil $N_B$ of base", BLUE, 10); L(ax, (2.9, .65), (1.75, .65), lw=.9, c=GREY); L(ax, (3.0, -.2), (1.4, -.35), lw=.9, c=GREY); L(ax, (3.2, 1.9), (2.02, 1.9), lw=.9, c=GREY)
    return save(fig, path)


def pwires(path):
    fig, ax = canvas(5.2, None, (-1.4, 6.6), (-1.9, 2.0)); [rect(ax, 0, y - .16, 5.6, .32, fc="#E8B08C", lw=1.3) for y in (1.2, -1.2)]; arr(ax, (4.2, 1.2), (4.9, 1.2)); T(ax, 4.5, 1.62, "I", RED, 12); arr(ax, (4.9, -1.2), (4.2, -1.2)); T(ax, 4.5, -1.62, "I", RED, 12); dim(ax, (-.4, -1.2), (-.4, 1.2), "d"); rect(ax, .6, .05, 4.8, .16, fc=LB, ec=BLUE, lw=1); T(ax, 5.8, .13, "dr", BLUE, 11); V(ax, (2.2, 1.2), (2.2, .2), INK, 1.4, ms=10); T(ax, 2.45, .65, "r", fs=12); fin(ax, 3.4, .65, .15); T(ax, 3.8, .65, B_, BLUE, 12); T(ax, -.95, 1.5, "radius a", fs=9.5)
    return save(fig, path)


def trans(path):
    fig, ax = canvas(5.6, None, (-2.6, 7.6), (-.9, 4.2)); poly(ax, [(0, 0), (5, 0), (5, 3.8), (0, 3.8)], fc="#C9CED6", lw=1.6, z=1); rect(ax, 1.0, .9, 3.0, 2.0, fc="white", lw=1.6, z=2); [L(ax, (.25 * i, .25 * i), (5 - .25 * i, .25 * i), c=GREY, lw=.0) for i in ()]
    for y in np.linspace(1.05, 2.75, 5): L(ax, (-.18, y), (1.18, y + .12), c=CU, lw=3, z=5)
    for y in np.linspace(1.0, 2.8, 9): L(ax, (3.82, y), (5.18, y + .08), c="#2E7D32", lw=2.4, z=5)
    L(ax, (-.18, 1.05), (-1.6, 1.05), c=CU, lw=2); L(ax, (-.18, 2.75), (-1.6, 2.75), c=CU, lw=2); L(ax, (5.18, 1.08), (6.4, 1.08), c="#2E7D32", lw=2); L(ax, (5.18, 2.88), (6.4, 2.88), c="#2E7D32", lw=2); L(ax, (-1.6, 1.05), (-1.6, 1.6), c=CU, lw=2); L(ax, (-1.6, 2.2), (-1.6, 2.75), c=CU, lw=2); circ(ax, (-1.6, 1.9), .3, fc="white"); T(ax, -1.6, 1.9, "~", fs=15); resistor(ax, (6.4, 2.88), (6.4, 1.08), None, .9); T(ax, 7.0, 1.98, "load", fs=10); t = np.linspace(0, 1, 10); L(ax, (.5, .45), (4.5, .45), (4.5, 3.35), (.5, 3.35), (.5, .45), c=BLUE, lw=1.4, ls="--", z=3); V(ax, (2.4, 3.35), (2.7, 3.35), BLUE, 1.6, z=6); V(ax, (2.7, .45), (2.4, .45), BLUE, 1.6, z=6); T(ax, 2.5, 1.9, "laminated soft\niron core", fs=9.5); T(ax, -.6, 3.2, "P", CU, 13); T(ax, 5.6, 3.3, "S", "#2E7D32", 13); T(ax, -1.0, .6, r"$N_p$", CU, 12); T(ax, 5.9, .6, r"$N_s$", "#2E7D32", 12)
    return save(fig, path)


def wires3(path):
    fig, ax = canvas(5.8, None, (-.6, 9.4), (-1.7, 2.6)); 
    for o, ax_ in ((0, "a"), (3.3, "b"), (6.6, "c")): grid(ax, (o, o + .8, o + 1.6), (-.2, .55, 1.3, 2.05), fin, .11)
    L(ax, (.4, -.4), (.4, 2.3), c=CU, lw=4); V(ax, (.45, .9), (1.3, .9), RED, 2.2); T(ax, 1.1, -1.2, "(a) moving across\nthe lines: emf", fs=9.5)
    L(ax, (4.5, -.4), (4.5, 2.3), c=CU, lw=4); V(ax, (4.5, 2.0), (4.5, 2.55), RED, 2.2); T(ax, 4.2, -1.2, "(b) moving along its\nown length: no emf", fs=9.5)
    L(ax, (7.05, -.4), (7.05, 2.3), c=CU, lw=4); fin(ax, 7.05, .95, .24, RED); T(ax, 7.4, -1.2, "(c) moving into the paper,\nalong the lines: no emf", fs=9.5)
    return save(fig, path)


def wirefield(path):
    fig, ax = canvas(W, None, (-1.9, 9.9), (-2.5, 2.1)); X, Yv = np.meshgrid(np.linspace(-1.7, 1.7, 300), np.linspace(-1.8, 1.8, 300))
    for o, k, s in ((0, 0, "(a) no current: no force"), (4, 1, "(b) current into paper:\nforce to the left"), (8, -1, "(c) current out of paper:\nforce to the right")):
        A = X + .42 * k * np.log(np.sqrt(X**2 + Yv**2) + 1e-3); A[np.hypot(X, Yv) < .2] = np.nan; cs = ax.contour(X + o, Yv, A, levels=np.linspace(-2, 2, 15), colors=BLUE, linewidths=1.3, linestyles="solid")
        for seg in [q for lev in cs.allsegs for q in lev if len(q) > 6]:
            for y0 in (1.35, -1.35):
                j = int(np.argmin(abs(seg[:, 1] - y0)))
                if abs(seg[j, 1] - y0) < .05 and 2 < j < len(seg) - 3: a, b = seg[j - 2], seg[j + 2]; a, b = (a, b) if a[1] > b[1] else (b, a); V(ax, a, b, BLUE, 1.3, ms=8)
        circ(ax, (o, 0), .19, fc="white", ec=RED, z=5) if k == 0 else (fin if k > 0 else fout)(ax, o, 0, .19, RED); k and V(ax, (o - .22 * k, 0), (o - 1.25 * k, 0), GREEN, 2.6, z=6); T(ax, o, -2.15, s, fs=9.5)
    return save(fig, path)


def semiloop(path):
    fig, ax = canvas(5.0, None, (-3.2, 3.2), (-1.4, 2.4)); grid(ax, np.arange(-2.9, 3, 1.16), (-1.0, .45, 1.2, 2.0), fin, .11); L(ax, (-3, 0), (-1.5, 0), c=CU, lw=3); L(ax, (1.5, 0), (3, 0), c=CU, lw=3); t = np.linspace(np.pi, 0, 60); ax.plot(1.5 * np.cos(t), 1.5 * np.sin(t), color=CU, lw=3); L(ax, (-1.5, 0), (1.5, 0), ls="--", lw=1.2, c=GREY); V(ax, (0, 0), pt((0, 0), 1.46, 60), INK, 1.4); T(ax, .15, .7, "R", fs=12, bg="white"); k = np.radians(np.linspace(-60, 240, 40)); curve(ax, 2.3 + .12 * np.cos(k), .32 * np.sin(k), RED, 1.8, arrow=.95); T(ax, 2.35, -.6, "f", RED, 13, bg="white")
    return save(fig, path)


ALL = dict(faraday=faraday, twocoils=twocoils, lenz=lenz, jump=jump, flux=flux, rail=rail, rod=rod, rotbar=rotbar, swing=swing, swgraph=swgraph, rect2=rect2, wires3=wires3, gener=gener, acwave=acwave, dcgen=dcgen, loopout=loopout, eddy=eddy, selfL=selfL, eden=eden, coaxL=coaxL, mutual=mutual, charger=charger, pwires=pwires, trans=trans, semiloop=semiloop, wirefield=wirefield)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
