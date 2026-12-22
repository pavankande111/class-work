"""Diagrams for Notes - Physics XI, Ch 13 Electromagnetic Waves and Communication System."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from matplotlib.patches import Wedge
W = 7.2


def tower(ax, p, h, a=90, w=.5, c=INK):
    """lattice tower: foot centre p, height h, direction a (deg)"""
    p = np.array(p, float); u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); n = np.array([-u[1], u[0]]); top = p + h * u; ax.plot(*zip(p + n * w / 2, top, p - n * w / 2), color=c, lw=1.6, zorder=5); k = 5
    for i in range(k):
        f, g = i / k, (i + 1) / k; s = 1 if i % 2 else -1; A = p + f * h * u + s * n * w / 2 * (1 - f); B = p + g * h * u - s * n * w / 2 * (1 - g); ax.plot(*zip(A, B), color=c, lw=1, zorder=5); C = p + f * h * u - s * n * w / 2 * (1 - f); ax.plot(*zip(A, C), color=c, lw=1, zorder=5)
    return tuple(top)


def box(ax, x, y, w, h, s, fc=LB, fs=10.5):
    rect(ax, x, y, w, h, fc=fc); T(ax, x + w / 2, y + h / 2, s, fs=fs)


def em(path):
    fig, ax = canvas(W, None, (-1.9, 13.6), (-3.3, 3.6)); q = np.array([-.62, -.5]); z = np.linspace(0, 10.2, 400); k = 2 * np.pi / 5.1; s = 2.1 * np.sin(k * z); L(ax, (-.3, 0), (11.2, 0), lw=1.4); V(ax, (10.8, 0), (11.6, 0)); T(ax, 12.6, 0, "z: direction\nof travel", fs=10); V(ax, (0, -2.6), (0, 3.0), BLUE, 1.8); T(ax, 0, 3.3, "x  (E)", BLUE); V(ax, tuple(-1.6 * q), tuple(2.7 * q), RED, 1.8); T(ax, -1.45, -1.75, "y  (B)", RED); ax.plot(z, s, color=BLUE, lw=2.2, zorder=4); b = 2.0 * np.sin(k * z); ax.plot(z + b * q[0], b * q[1], color=RED, lw=2.2, zorder=4)
    for t in np.arange(.425, 10.2, .425):
        v = np.sin(k * t)
        if abs(v) > .2: V(ax, (t, 0), (t, 2.1 * v), BLUE, 1.1, ms=8, z=3); V(ax, (t, 0), (t + 2.0 * v * q[0], 2.0 * v * q[1]), RED, 1.1, ms=8, z=3)
    dim(ax, (1.275, 2.55), (6.375, 2.55), "λ"); T(ax, 9.3, 2.75, r"$\vec{E}$", BLUE, 15); T(ax, 7.0, -1.75, r"$\vec{B}$", RED, 15, bg="white"); T(ax, 5.2, -2.95, "E ⊥ B ⊥ direction of travel;  E and B are in phase", fs=10.5); return save(fig, path)


def source(path):
    fig, ax = canvas(W, None, (0, 14.4), (-.6, 4.2)); y = 2.0
    for x, s, c in ((.1, "charge\noscillates\n(accelerates)", LR), (3.75, "E changes\nwith time", LB), (7.4, "B is produced\nand changes", LG), (11.05, "E is produced\nand changes", LB)): box(ax, x, y - .9, 3.0, 1.8, s, c)
    for x in (3.1, 6.75, 10.4): V(ax, (x, y), (x + .65, y), INK, 2.4)
    curve(ax, *np.array([(12.5, 3.0), (12.4, 3.6), (10.7, 3.8), (9.0, 3.6), (8.9, 3.0)]).T, c=GREEN, lw=2.2); V(ax, (8.9, 3.2), (8.9, 2.95), GREEN, 2.2); T(ax, 10.7, 3.4, "again and again", GREEN, 10, bg="white"); T(ax, 7.2, .3, "The fields keep each other going, so the wave travels on even in empty space", GREY, 10.5); return save(fig, path)


def spectrum(path):
    fig, ax = canvas(W, 4.3, (-14.2, 7.2), (-4.9, 5.0), equal=False); lg = np.log10
    B = [("γ-rays", 6e-13, 1e-10, "#C9A7E8", 1), ("X-rays", 1e-11, 3e-8, "#A9B8EA", 0), ("UV", 3e-8, 4e-7, "#B79BE0", 1), ("IR", 8e-7, 3e-4, "#F2A6A0", 1), ("micro-\nwaves", 3e-4, 6e-2, "#F6CF94", 1), ("radio waves", 6e-2, 1e5, "#BFE0B4", 1)]
    for n, a, b, c, up in B:
        a, b = lg(a), lg(b); y = 0 if n != "X-rays" else 0; ax.add_patch(Rectangle((a, 0), b - a, 1.5, fc=c, ec=INK, lw=1, alpha=.85, zorder=3)); x = (a + b) / 2 if n not in ("γ-rays", "X-rays") else (-11.55 if n == "γ-rays" else -9.0); T(ax, x, .75, n, fs=10)
    cm = plt.get_cmap("nipy_spectral")
    v = [("V", 380, 450, "#7B2FBF"), ("B", 450, 495, "#2A5BD7"), ("G", 495, 570, "#2FA84F"), ("Y", 570, 590, "#F2D21B"), ("O", 590, 620, "#F28C1B"), ("R", 620, 750, "#D8261C")]
    a, b = lg(4e-7), lg(8e-7); ax.add_patch(Rectangle((a, 0), b - a, 1.5, fc="#F9E04B", ec=INK, lw=1, zorder=4)); X = lambda n: -10.5 + (n - 380) * 11 / 370
    for s, p, q, c in v: ax.add_patch(Rectangle((X(p), -3.7), X(q) - X(p), 1.2, fc=c, ec="white", lw=1, zorder=3)); T(ax, (X(p) + X(q)) / 2, -3.1, s, "white" if s != "Y" else INK, 11)
    for n in (380, 450, 495, 570, 620, 750): T(ax, X(n), -4.15, str(n), fs=9)
    T(ax, 1.9, -4.15, "nm", fs=10); T(ax, 3.7, -3.1, "visible light", fs=10.5); L(ax, (a, 0), (X(380), -2.5), c=GREY, ls=":"); L(ax, (b, 0), (X(750), -2.5), c=GREY, ls=":")
    for e in range(-12, 6, 2): L(ax, (e, 0), (e, -.18), lw=1); T(ax, e, -.6, f"$10^{{{e}}}$", fs=10)
    for e in range(4, 22, 2): x = 8.477 - e; L(ax, (x, 1.5), (x, 1.68), lw=1); T(ax, x, 2.1, f"$10^{{{e}}}$", fs=10)
    T(ax, 6.2, -.6, "λ (m)", fs=10); T(ax, 6.3, 2.1, "ν (Hz)", fs=10); V(ax, (1.0, -1.35), (5.4, -1.35), BLUE, 2); T(ax, 3.2, -1.8, "wavelength increases", BLUE, 10); V(ax, (-5, 3.0), (-12.5, 3.0), RED, 2); T(ax, -8.7, 3.5, "frequency and energy increase", RED, 10); return save(fig, path)


def layers(path):
    fig, ax = canvas(6.6, None, (-4.6, 7.4), (-.4, 7.9)); O = (0, -1.0); r = [1.6, 2.5, 3.5, 4.6, 6.2, 8.0]; c = ["#CFE3F7", "#DDEBFA", "#E7F1FB", "#EFE8F8", "#F7F3FB"]
    for i in range(4, -1, -1): ax.add_patch(Wedge(O, r[i + 1], 60, 120, width=r[i + 1] - r[i], fc=c[i], ec=INK, lw=1.2, zorder=2))
    ax.add_patch(Wedge(O, 1.6, 60, 120, fc="#8FC68A", ec=INK, lw=1.2, zorder=2)); T(ax, 0, .1, "Earth"); N_ = ["Troposphere", "Stratosphere", "Mesosphere", "Thermosphere", "Exosphere"]
    for i, n in enumerate(N_): T(ax, 0, O[1] + (r[i] + r[i + 1]) / 2 + (.4 if i == 4 else 0), n, fs=11)
    for i, n in enumerate(("20 km", "50 km", "85 km", "690 km", "10,000 km")): p = pt(O, r[i + 1], 60); T(ax, p[0] + .85, p[1], n, GREY, 10)
    ax.add_patch(Wedge(O, 7.0, 60, 120, width=2.55, fc="none", ec=RED, lw=1.8, ls="--", zorder=5)); T(ax, 5.75, 4.45, "ionosphere\n(60 km – 1000 km)\nreflects sky waves", RED, 10); T(ax, 4.6, 1.3, "(not to scale)", GREY, 9); return save(fig, path)


def modes(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-.6, 7.9)); O = np.array([0, -13.0]); R = 14.0
    ax.add_patch(Wedge(O, R, 62, 118, fc="#CFE6C4", ec=INK, lw=1.4)); ax.add_patch(Wedge(O, R + 4.4, 66, 114, width=.75, fc="#F6D9D6", ec="none", zorder=1)); T(ax, 4.6, 4.35, "ionosphere", RED, 10.5, rot=-14); T(ax, 0, .3, "Earth", GREEN)
    P = lambda a, r=R: np.array(pt(O, r, a)); A = tower(ax, P(112), 1.3, 112, .4); B = tower(ax, P(68), 1.3, 68, .4); C = tower(ax, P(100), 1.3, 100, .4); T(ax, -6.35, 1.5, "transmitter", fs=10); T(ax, 6.3, 1.5, "receiver", fs=10); sat = np.array([0, 7.2]); rect(ax, -.3, 7.0, .6, .4, fc=GREY, z=6); rect(ax, -1.15, 7.05, .75, .3, fc=BLUE, z=6); rect(ax, .4, 7.05, .75, .3, fc=BLUE, z=6); T(ax, 2.9, 7.25, "communication satellite", fs=10)
    M = P(90, R + 4.0); ray(ax, A, M, RED, 2.2); ray(ax, M, B, RED, 2.2); T(ax, 3.55, 3.1, "sky wave", RED, 11, bg="white"); ray(ax, A, (0, 6.95), PURPLE, 1.9, ls="--"); ray(ax, (0, 6.95), B, PURPLE, 1.9, ls="--"); T(ax, -4.1, 5.35, "space wave\nvia satellite", PURPLE, 10, bg="white"); ray(ax, A, C, BLUE, 2.2); T(ax, -3.3, 2.65, "space wave\n(line of sight)", BLUE, 10, bg="white")
    a = np.linspace(111, 69, 160); r = R + .22 + .12 * np.sin(a * 2.4); curve(ax, O[0] + r * np.cos(np.radians(a)), O[1] + r * np.sin(np.radians(a)), ORANGE, 2, arrow=.75); T(ax, 2.3, 1.7, "ground wave", ORANGE, 11); return save(fig, path)


def rng(path):
    fig, ax = canvas(6.8, None, (-5.6, 5.6), (-3.0, 4.6)); R = 2.9; circ(ax, (0, 0), R, fc="#DDEEFB"); a1, a2 = 90 + 38, 90 - 30; h1, h2 = R / np.cos(np.radians(38)), R / np.cos(np.radians(30)); A, C = pt((0, 0), h1, a1), pt((0, 0), h2, a2); B = (0, R); L(ax, A, C, c=RED, lw=2.4, z=6)
    for a, h, n, m, s in ((a1, h1, "A'", "A", "h"), (a2, h2, "C'", "C", "h'")):
        f = pt((0, 0), R, a); g = pt((0, 0), h, a); L(ax, (0, 0), f, ls="--", c=GREY); L(ax, f, g, lw=5, c=INK, z=5); T(ax, g[0] + (-.35 if a > 90 else .35), g[1] + .2, n); T(ax, *pt((0, 0), R - .4, a + (7 if a > 90 else -8)), m); T(ax, (f[0] + g[0]) / 2 + (-.4 if a > 90 else .45), (f[1] + g[1]) / 2 - .15, s, ORANGE, 13)
    L(ax, (0, 0), B, ls="--", c=GREY); dot(ax, (0, 0)); T(ax, 0, -.4, "O"); T(ax, .3, 1.4, "R"); T(ax, -1.75, 1.0, "R"); T(ax, 0, 3.25, "B"); L(ax, (-.28, R), (-.28, R - .28), (0, R - .28), lw=1.2); T(ax, -1.2, 3.3, "d", RED, 14); T(ax, .95, 3.3, "d'", RED, 14); T(ax, 0, 4.2, "line of sight just touches the Earth at B", RED, 10.5); T(ax, 4.0, -2.6, "(not to scale)", GREY, 9); return save(fig, path)


def skip(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-.4, 5.4)); O = np.array([0, -29.0]); R = 30.0; P = lambda x: (x, O[1] + np.sqrt(R * R - x * x)); ax.add_patch(Wedge(O, R, 76, 104, fc="#CFE6C4", ec=INK, lw=1.4)); ax.add_patch(Wedge(O, R + 3.5, 78, 102, width=.8, fc="#F6D9D6", ec="none", zorder=1)); T(ax, 4.9, 3.75, "ionosphere", RED, 10); X = P(-5.2); top = tower(ax, X, .8, 95, .35); T(ax, -6.35, 1.0, "transmitter", fs=10); I = lambda x: (x, O[1] + np.sqrt((R + 2.95)**2 - x * x))
    V(ax, top, (-5.45, 4.9), PURPLE, 2); T(ax, -3.35, 5.1, "steep ray, ν above critical: escapes", PURPLE, 10); ray(ax, top, I(-1.9), RED, 2.2); D = P(1.7); ray(ax, I(-1.9), D, RED, 2.2); ray(ax, top, I(.4), BLUE, 1.8); ray(ax, I(.4), P(5.6), BLUE, 1.8); dot(ax, D, c=RED); T(ax, 1.7, .55, "first point\nreached", RED, 10); T(ax, 5.3, .15, "next points", BLUE, 10); dim(ax, (-5.2, .02), (1.7, .02), "skip distance: no sky wave here", off=(0, 0), fs=10); return save(fig, path)


def blockd(path):
    fig, ax = canvas(W, None, (0, 16.4), (-2.3, 3.4)); rect(ax, 3.62, -.5, 9.15, 3.3, fc="#F7F7F7"); T(ax, 8.2, 2.35, "Communication System", BLUE, 11)
    for x, w, s, c in ((0, 2.1, "Information\nsource", LY), (4.0, 2.2, "Transmitter", LB), (7.3, 1.9, "Channel", LG), (10.4, 2.1, "Receiver", LB), (14.3, 2.1, "User of\ninformation", LY)): box(ax, x, .1, w, 1.4, s, c, 10)
    for a, b, s in ((2.1, 4.0, "message\nsignal"), (6.2, 7.3, ""), (9.2, 10.4, ""), (12.5, 14.3, "message\nsignal")): V(ax, (a, .8), (b, .8), INK, 2); T(ax, 2.8 if a < 5 else 13.63, 1.6, s, GREY, 8.5) if s else None
    T(ax, 6.75, 1.75, "transmitted\nsignal", GREY, 8.5); T(ax, 9.8, 1.75, "received\nsignal", GREY, 8.5); box(ax, 7.3, -2.0, 1.9, .9, "Noise", LR, 10); V(ax, (8.25, -1.1), (8.25, .1), RED, 2); return save(fig, path)


def adsig(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 3.4)); axes(ax, (.9, .9), 5.2, 2.1, "", ""); L(ax, (.9, -.7), (.9, .9)); T(ax, .9, 3.25, "V"); T(ax, 6.4, .9, "t"); x = np.linspace(0, 4.4, 200); curve(ax, .9 + x, .9 + 1.3 * np.sin(2 * np.pi * x / 4.4), BLUE, 2.4); [T(ax, .4, y, s, fs=10) for y, s in ((2.2, "+5"), (.9, "0"), (-.4, "–5"))]; T(ax, 3.4, -1.3, "(a) Analog: varies continuously", fs=10.5)
    axes(ax, (8.6, .9), 5.2, 2.1, "", ""); T(ax, 8.6, 3.25, "V"); T(ax, 14.1, .9, "t"); L(ax, (8.6, .9), (9.3, .9), (9.3, 2.2), (10.4, 2.2), (10.4, .9), (11.5, .9), (11.5, 2.2), (12.6, 2.2), (12.6, .9), (13.3, .9), c=RED, lw=2.6, z=6); [T(ax, 8.1, y, s, fs=10) for y, s in ((2.2, "+5"), (.9, "0"))]; T(ax, 11.2, -1.3, "(b) Digital: only two values", fs=10.5); return save(fig, path)


def repeat(path):
    fig, ax = canvas(W, None, (-7.2, 7.2), (-.8, 4.2)); O = np.array([0, -11.0]); R = 12.0; ax.add_patch(Wedge(O, R, 57, 123, fc="#CFE6C4", ec=INK, lw=1.4)); T(ax, 0, .3, "Earth", GREEN); tp = [tower(ax, pt(O, R, a), 1.7, a, .5) for a in (118, 99.5, 80.5, 62)]
    for i in range(3):
        a, b = np.array(tp[i]), np.array(tp[i + 1]); d = b - a; n = np.array([-d[1], d[0]]) / np.hypot(*d); t = np.linspace(.08, .92, 160); q = a + np.outer(t, d) + np.outer(.16 * np.sin(t * 60), n); curve(ax, q[:, 0], q[:, 1], BLUE, 1.6); V(ax, tuple(q[-3]), tuple(b - .02 * d), BLUE, 1.6, ms=12)
    T(ax, -6.1, 2.6, "transmitter", RED, 10.5); T(ax, 6.1, 2.6, "receiver", RED, 10.5); T(ax, 0, 3.75, "repeaters: receive, amplify, send on", RED, 10.5); [V(ax, (s * 1.0, 3.5), (s * 1.9, 2.95), GREY, 1.3) for s in (-1, 1)]; return save(fig, path)


def modul(path):
    fig, axs = plt.subplots(5, 2, figsize=(W, 5.6)); fig.subplots_adjust(.12, .06, .995, .93, .05, .25); t = np.linspace(0, 1, 6000); fc = 22
    sq = ((t > .2) & (t < .42)) | ((t > .66) & (t < .88)); S = [sq * 1.0, np.sin(2 * np.pi * 2 * t)]
    for j, s in enumerate(S):
        dt = t[1] - t[0]; am = (.55 + .45 * s) if j == 0 else (.6 + .4 * s); ph = 2 * np.pi * np.cumsum(fc * (1 + (.8 * s if j == 0 else .55 * s))) * dt
        Y = [np.sin(2 * np.pi * fc * t), s, am * np.sin(2 * np.pi * fc * t), np.sin(ph), np.sin(2 * np.pi * fc * t + (np.pi * s if j == 0 else 2.6 * s))]
        for i, (y, c) in enumerate(zip(Y, (GREY, GREEN, RED, BLUE, PURPLE))):
            ax = axs[i, j]; ax.plot(t, y, color=c, lw=1.5); ax.set_xlim(0, 1); ax.set_ylim(-1.35, 1.35) if i != 1 or j else ax.set_ylim(-.35, 1.35); ax.axis("off")
            if i == 2: e = am; ax.plot(t, e, color=GREY, lw=1, ls=":"); ax.plot(t, -e, color=GREY, lw=1, ls=":")
            if j == 0: ax.text(-.02, .5, ("carrier", "signal", "AM", "FM", "PM")[i], transform=ax.transAxes, ha="right", va="center", fontsize=11, fontweight="bold", color=c)
            if j == 0: [ax.axvline(x, color="#BBBBBB", lw=.8, ls="--") for x in (.2, .42, .66, .88)]
    fig.text(.33, .955, "square signal", ha="center", fontsize=11, fontweight="bold"); fig.text(.78, .955, "sine (audio) signal", ha="center", fontsize=11, fontweight="bold"); fig.text(.55, .015, "time →", ha="center", fontsize=10.5); return save(fig, path)


ALL = dict(em=em, source=source, spectrum=spectrum, layers=layers, modes=modes, rng=rng, skip=skip, blockd=blockd, adsig=adsig, repeat=repeat, modul=modul)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
