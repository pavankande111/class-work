"""Diagrams for Notes - Physics XII, Ch 15 Structure of Atoms and Nuclei."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np12_14_figs import wavy
from np12_10_figs import grid, fin
W = 7.2; P = "#E06666"; NN = "#9FB6CD"
def nuc(ax, x, y, z, n, r=.16, seed=1):
    g = np.random.default_rng(seed); A = z + n; k = np.arange(A); R = r * .95 * np.sqrt(k); a = k * 2.39996; t = np.array([1] * z + [0] * n); g.shuffle(t); [circ(ax, (x + R[i] * np.cos(a[i]), y + R[i] * np.sin(a[i])), r, fc=P if t[i] else NN, lw=.7, z=5) for i in k[::-1]]


def thomson(path):
    fig, ax = canvas(4.4, None, (-2.4, 5.6), (-2.3, 2.3)); circ(ax, (0, 0), 2.0, fc="#FBD9D3", ec=RED, lw=2, z=1)
    for r, k in ((1.45, 7), (.7, 4)):
        for i in range(k): p = pt((0, 0), r, 360 * i / k + 15); circ(ax, p, .17, fc=LB, ec=BLUE, z=4); T(ax, *p, "–", BLUE, 10, )
    [T(ax, *pt((0, 0), r, a), "+", RED, 12) for r, a in ((1.75, 40), (1.75, 120), (1.8, 200), (1.75, 290), (1.05, 80), (1.05, 170), (1.05, 260), (1.05, 350), (.1, 0))]
    T(ax, 3.9, .7, "electrons", BLUE, 10.5); L(ax, (3.0, .65), pt((0, 0), 1.6, 15), lw=.9, c=GREY); T(ax, 3.9, -1.1, "sphere of\npositive charge", RED, 10.5); L(ax, (2.9, -1.0), (1.7, -.9), lw=.9, c=GREY); return save(fig, path)


def geiger(path):
    fig, ax = canvas(6.6, None, (-6.4, 4.6), (-3.2, 3.2)); rect(ax, -6.2, -.5, 1.0, 1.0, fc=GREY); rect(ax, -5.9, -.12, .7, .24, fc="white", z=5); dot(ax, (-5.75, 0), c=RED, r=5); T(ax, -5.6, -1.0, "source of\nα particles", fs=10)
    for x in (-4.4, -3.9): rect(ax, x, .12, .2, .6, fc=LGR); rect(ax, x, -.72, .2, .6, fc=LGR)
    T(ax, -4.0, -1.2, "collimator", fs=10); q = np.radians(np.linspace(-165, 165, 200)); ax.plot(2.5 * np.cos(q), 2.5 * np.sin(q), color=INK, lw=2.6); T(ax, 0, 2.9, "circular ZnS screen", fs=10); L(ax, (-5.7, 0), (0, 0), c=RED, lw=2); rect(ax, -.05, -.65, .1, 1.3, fc="#E8C872", z=5); T(ax, -.1, 1.1, "gold foil", fs=10)
    for a, w in ((0, 2.6), (4, 1.8), (-5, 1.8), (14, 1.2), (-17, 1.2), (50, 1), (-70, .9), (140, .9)): V(ax, (0, 0), pt((0, 0), 2.4, a), RED, w, ms=9)
    ang(ax, (0, 0), 1.3, 0, 50, r"$\theta$", 1.25); D = pt((0, 0), 2.85, -50); rect(ax, D[0] - .25, D[1] - .2, .5, .4, fc=LB, z=6); T(ax, 3.5, -2.5, "movable\nmicroscope", fs=10); return save(fig, path)


def scatter(path):
    fig, ax = canvas(5.8, None, (-5.4, 5.4), (-3.0, 3.4)); K = 1.0
    for b in (.06, .3, .65, 1.1, 1.7, 2.4, -.35, -.8, -1.5, -2.3):
        r, v = np.array([-9.0, b]), np.array([1.0, 0.0]); P_ = []
        for _ in range(4000):
            v = v + .5 * .008 * K * .5 * r / np.hypot(*r)**3; r = r + .008 * v; v = v + .5 * .008 * K * .5 * r / np.hypot(*r)**3; P_.append(r.copy())
            if r[0] > 5.2 or r[0] < -9.5 or abs(r[1]) > 3.1: break
        P_ = np.array(P_); m = P_[:, 0] > -5.0; Q = P_[m]; curve(ax, Q[:, 0], Q[:, 1], RED, 1.6, arrow=.93)
    circ(ax, (0, 0), .2, fc="#E8C872", z=6); T(ax, 0, 0, "+", fs=11); T(ax, .9, -.5 + .1, "nucleus", fs=10); T(ax, -4.3, 3.1, "α particles", RED, 10.5); T(ax, 1.5, 3.15, "deflected", fs=10); T(ax, -2.6, .52 - .05, "", fs=9); return save(fig, path)


def collapse(path):
    fig, ax = canvas(6.0, None, (-2.4, 8.6), (-2.3, 2.4)); 
    for o in (0, 6): circ(ax, (o, 0), .22, fc=P, z=5); T(ax, o, 0, "+", fs=12)
    [circ(ax, (0, 0), r, fc="none", ec=GREY, lw=1.2, ls="--") for r in (.9, 1.7)]; dot(ax, pt((0, 0), .9, 30), c=BLUE, r=6); p = pt((0, 0), 1.7, 130); dot(ax, p, c=BLUE, r=6); k = np.radians(np.linspace(132, 165, 20)); curve(ax, 1.7 * np.cos(k), 1.7 * np.sin(k), BLUE, 2, arrow=.95); T(ax, 0, -2.05, "Rutherford’s atom", fs=10); t = np.linspace(0, 5.6 * np.pi, 600); r = 1.75 * (1 - t / t[-1])**.6 + .22; curve(ax, 6 + r * np.cos(t), r * np.sin(t), BLUE, 1.8, arrow=.12); dot(ax, (6 + r[0], 0), c=BLUE, r=6); wavy(ax, (7.1, 1.4), (8.4, 2.1), 4, .1); T(ax, 6, -2.15, "electron should radiate and spiral in", fs=10); return save(fig, path)


def visible(path):
    fig, ax = canvas(6.4, None, (-.6, 11), (-1.5, 2.3)); rect(ax, 0, 0, 10.4, 1.4, fc="#111111", ec="none"); X = lambda l: (l - 380) / 310 * 10.4
    for l, c, s in ((410.2, "#7B3FE4", r"$H_\delta$"), (434.0, "#3F51E4", r"$H_\gamma$"), (486.1, "#19B5C9", r"$H_\beta$"), (656.3, "#E5261F", r"$H_\alpha$")): L(ax, (X(l), 0), (X(l), 1.4), c=c, lw=4.5); T(ax, X(l), -.35, f"{l:.0f}", fs=11); T(ax, X(l), 1.8, s, fs=13)
    T(ax, 6.0, -.35, "wavelength (nm)", fs=10); V(ax, (1.2, -1.0), (0, -1.0), PURPLE, 1.6); T(ax, 1.9, -1.0, "to UV", PURPLE, 10); V(ax, (9.2, -1.0), (10.4, -1.0), RED, 1.6); T(ax, 8.6, -1.0, "to IR", RED, 10); return save(fig, path)


def series(path):
    fig, ax = canvas(W, None, (-3.0, 11.4), (-.9, 6.4)); R = 1.0974e-2
    for y, n, a, b, s, c, tk in ((4.4, 1, 88, 124, "Lyman (UV)", PURPLE, (90, 100, 110, 120)), (2.2, 2, 350, 680, "Balmer\n(visible, UV)", BLUE, (400, 500, 600)), (0, 3, 780, 1950, "Paschen (IR)", RED, (1000, 1400, 1800))):
        X = lambda l: (l - a) / (b - a) * 10.4; L(ax, (0, y), (10.4, y), lw=1.4); lim = n * n / R; L(ax, (X(lim), y), (X(lim), y + 1.2), c=c, lw=1.8, ls=":"); [L(ax, (X(1 / (R * (1 / n**2 - 1 / m**2))), y), (X(1 / (R * (1 / n**2 - 1 / m**2))), y + 1.1), c=c, lw=1.9) for m in range(n + 1, n + 14)]
        for t in tk: L(ax, (X(t), y), (X(t), y - .12), lw=1.2); T(ax, X(t), y - .42, f"{t} nm", fs=9.5)
        T(ax, -1.6, y + .6, s, c, 10.5); T(ax, X(lim), y + 1.48, f"limit {lim:.0f} nm", c, 9.5)
    return save(fig, path)


def orbits(path):
    fig, ax = canvas(4.8, None, (-4.4, 5.0), (-3.4, 3.4)); circ(ax, (0, 0), .22, fc=P, z=5); T(ax, 0, 0, "+", fs=11)
    for n, r in ((1, .75), (2, 1.5), (3, 2.3), (4, 3.15)): circ(ax, (0, 0), r, fc="none", ec=GREY, lw=1.3); T(ax, *pt((0, 0), r + .02, 250), f"n={n}", fs=9.5, bg="white")
    a, b = pt((0, 0), 2.3, 60), pt((0, 0), 1.5, 45); dot(ax, a, c=BLUE, r=6); V(ax, a, b, BLUE, 2); wavy(ax, (1.6, 1.4), (3.9, 2.5), 5, .11, c=RED); T(ax, 3.7, 1.7, r"$h\nu=E_m-E_n$", RED, 12); p = pt((0, 0), 3.15, 150); dot(ax, p, c=BLUE, r=6); V(ax, p, pt((0, 0), 2.2, 150), GREEN, 2); T(ax, -3.35, 2.4, "electron\n(attracted by\nthe nucleus)", GREEN, 9.5); return save(fig, path)


def levels(path):
    fig, ax = canvas(5.8, None, (-1.6, 9.8), (-.6, 7.4)); Y = {1: 0, 2: 3.0, 3: 4.5, 4: 5.35, 5: 5.85, 6: 6.15}
    for n, y in Y.items(): L(ax, (0, y), (7.4, y), lw=2); T(ax, -.65, y, f"n = {n}", fs=10); T(ax, 8.4, y, f"–{13.6 / n**2:.2f} eV".replace("13.60", "13.6").replace("3.40", "3.4"), fs=10)
    rect(ax, 0, 6.6, 7.4, .5, fc=LGR); T(ax, 3.7, 6.85, "ionized atom (E > 0)", fs=9.5); T(ax, -.65, 6.6, r"$n=\infty$", fs=11); T(ax, 8.4, 6.6, "0", fs=10); [L(ax, (0, y), (7.4, y), lw=.9) for y in (6.33, 6.45, 6.53)]
    for n, x0, c, s, yy in ((1, .6, PURPLE, "Lyman (UV)", 1.0), (2, 2.9, BLUE, "Balmer (visible)", 3.35), (3, 5.2, RED, "Paschen (IR)", 4.8)): [V(ax, (x0 + .33 * i, Y[m]), (x0 + .33 * i, Y[n]), c, 1.6, ms=9) for i, m in enumerate(range(n + 1, 7))]
    T(ax, 3.3, 1.2, "Lyman (UV)", PURPLE, 10); T(ax, 5.3, 3.4, "Balmer (visible)", BLUE, 10); T(ax, 6.95, 4.85, "", RED, 10); T(ax, 6.25, 4.15, "Paschen (IR)", RED, 10); return save(fig, path)


def standing(path):
    fig, ax = canvas(3.8, None, (-3.2, 3.2), (-3.1, 3.1)); circ(ax, (0, 0), 2.2, fc="none", ec=GREY, lw=1.3, ls="--"); t = np.linspace(0, 2 * np.pi, 600); [ax.plot((2.2 + s * .45 * np.sin(4 * t)) * np.cos(t), (2.2 + s * .45 * np.sin(4 * t)) * np.sin(t), color=c, lw=2.3) for s, c in ((1, BLUE), (-1, "#9BB8DA"))]; circ(ax, (0, 0), .2, fc=P); T(ax, 0, 0, "+", fs=11); V(ax, (0, 0), (2.2, 0), INK, 1.4); T(ax, 1.15, .3, r"$r_4$", fs=13); T(ax, 0, -.75, r"$2\pi r_4=4\lambda_4$", fs=12.5); return save(fig, path)


def isotopes(path):
    fig, ax = canvas(5.8, None, (-.8, 11.4), (-1.6, 1.5))
    for i, (z, n, s) in enumerate(((1, 0, "hydrogen " + r"$^{1}_{1}H$"), (1, 1, "deuterium " + r"$^{2}_{1}H$"), (1, 2, "tritium " + r"$^{3}_{1}H$"), (2, 1, r"$^{3}_{2}He$"), (2, 2, r"$^{4}_{2}He$"))): nuc(ax, .3 + 2.5 * i, .1, z, n, .3, seed=i + 3); T(ax, .3 + 2.5 * i, -.95, s, fs=10.5)
    circ(ax, (7.5, 1.25), .13, fc=P); T(ax, 8.2, 1.25, "proton", fs=9.5); circ(ax, (9.4, 1.25), .13, fc=NN); T(ax, 10.2, 1.25, "neutron", fs=9.5); return save(fig, path)


def force(path):
    fig, ax = canvas(5.0, None, (-1.8, 7.2), (-2.9, 3.4)); V(ax, (0, 0), (6.8, 0), INK, 1.4); V(ax, (0, -2.7), (0, 3.0), INK, 1.4); r = np.linspace(.42, 4.2, 400); x = r / .8; F_ = 3.2 * (x**-6 - 1.35 * x**-3) * 1.4; m = F_ < 2.9; X = r * 1.45; ax.plot(X[m], F_[m], color=RED, lw=2.5); T(ax, 6.0, -.4, "separation r (fm)", fs=10); [(L(ax, (1.45 * k, -.08), (1.45 * k, .08), lw=1.2), T(ax, 1.45 * k + .05, .3, str(k), fs=10)) for k in (1, 2, 3)]; T(ax, -.95, 1.6, "repulsion", fs=10); T(ax, -.95, -1.5, "attraction", fs=10); T(ax, 3.9, 1.8, "beyond a few fm\nthe force is negligible", GREEN, 10); T(ax, 0, 3.2, "nuclear force", fs=10); return save(fig, path)


def bind(path):
    D = [(2, 1.112, "²H"), (3, 2.573, "³He"), (4, 7.074, "⁴He"), (6, 5.332, "⁶Li"), (7, 5.606, ""), (9, 6.463, ""), (12, 7.680, "¹²C"), (14, 7.476, "¹⁴N"), (16, 7.976, "¹⁶O"), (20, 8.032, ""), (24, 8.261, ""), (32, 8.493, "³²S"), (40, 8.551, ""), (56, 8.790, "⁵⁶Fe"), (75, 8.701, ""), (98, 8.635, "⁹⁸Mo"), (127, 8.445, "¹²⁷I"), (141, 8.354, ""), (184, 8.005, "¹⁸⁴W"), (197, 7.916, "¹⁹⁷Au"), (208, 7.867, ""), (238, 7.570, "²³⁸U")]
    fig, ax = canvas(6.4, None, (-1.6, 10.8), (-1.2, 6.6)); s = lambda a, e: (a / 25, e * .6); V(ax, (0, 0), (10.6, 0), INK, 1.4); V(ax, (0, 0), (0, 6.3), INK, 1.4); [(L(ax, (0, .6 * e), (10, .6 * e), c="#DDDDDD", lw=.8, z=0), T(ax, -.35, .6 * e, str(e), fs=10)) for e in (2, 4, 6, 8)]; [T(ax, a / 25, -.35, str(a), fs=10) for a in (0, 50, 100, 150, 200, 250)]
    rect(ax, 2, 0, 1.2, 5.6, fc="#E9F3E4", ec="none", z=0); Q = np.array([s(a, e) for a, e, _ in D]); ax.plot(Q[:, 0], Q[:, 1], color=RED, lw=1.9, zorder=4); ax.plot(Q[:, 0], Q[:, 1], "o", color=RED, ms=4.5, zorder=5); off = {"²H": (.4, 0), "³He": (.45, 0), "⁴He": (-.0, .28), "⁶Li": (.4, -.15), "¹²C": (-.12, .3), "¹⁴N": (.5, -.15), "¹⁶O": (.45, .02)}
    [T(ax, *(s(a, e) + np.array(off.get(n, (0, .32)))), n, fs=10) for a, e, n in D if n]; T(ax, 5.2, -.85, "mass number A", fs=10.5); T(ax, -1.2, 3, r"$E_B/A$ (MeV)", fs=11, rot=90); T(ax, 2.6, 2.6, "most\nstable", GREEN, 9.5); V(ax, (.5, 1.6), (1.7, 1.6), BLUE, 1.8); T(ax, 1.2, 1.2, "fusion", BLUE, 10); V(ax, (9.4, 3.2), (6.6, 3.2), PURPLE, 1.8); T(ax, 8.0, 2.8, "fission", PURPLE, 10); return save(fig, path)


def defect(path):
    fig, ax = canvas(5.4, None, (-.6, 9.6), (-2.2, 2.4)); g = [(0.2, .9, 1), (1.1, 1.2, 0), (.4, 0, 0), (1.4, .1, 1)]; [circ(ax, (x, y), .28, fc=P if z else NN) for x, y, z in g]; V(ax, (2.3, .6), (4.0, .6), INK, 2); T(ax, 3.15, 1.0, "combine", fs=10); nuc(ax, 5.2, .6, 2, 2, .28, 2); wavy(ax, (6.1, .9), (8.0, 1.7), 5, .1, c=RED); T(ax, 8.1, 1.1, "energy\n" + r"$\Delta M\,c^2$", RED, 12); T(ax, .8, -1.0, "2p + 2n\n(more mass)", fs=10); T(ax, 5.2, -1.0, "helium nucleus\n(less mass)", fs=10); return save(fig, path)


def decays(path):
    fig, ax = canvas(W, None, (-1.0, 14.6), (-1.7, 2.1))
    for o, k in ((0, 0), (5.2, 1), (10.4, 2)):
        nuc(ax, o, .2, 9, 11, .16, 5 + k); V(ax, (o + .95, .2), (o + 1.8, .2), INK, 2)
        if k == 0: nuc(ax, o + 2.6, -.2, 7, 9, .16, 7); nuc(ax, o + 3.2, 1.3, 2, 2, .16, 4); V(ax, (o + 3.45, 1.45), (o + 4.1, 1.85), RED, 1.6); T(ax, o + 1.7, -1.3, "α decay: Z – 2, A – 4", fs=10)
        if k == 1: nuc(ax, o + 2.6, -.1, 10, 10, .16, 8); dot(ax, (o + 3.2, 1.2), c=BLUE, r=5); V(ax, (o + 3.3, 1.25), (o + 4.1, 1.7), BLUE, 1.6); T(ax, o + 3.05, 1.55, r"$e^-$", BLUE, 12); T(ax, o + 4.0, .85, r"$\bar{\nu}$", fs=13); T(ax, o + 1.9, -1.3, "β⁻ decay: Z + 1, A same", fs=10)
        if k == 2: nuc(ax, o + 2.6, -.1, 9, 11, .16, 7); wavy(ax, (o + 2.9, .9), (o + 4.1, 1.7), 5, .09); T(ax, o + 2.7, 1.5, "γ", PURPLE, 13); T(ax, o + 1.9, -1.3, "γ decay: Z, A same", fs=10)
    return save(fig, path)


def abg(path):
    fig, ax = canvas(5.0, None, (-4.4, 4.8), (-1.5, 4.4)); grid(ax, np.arange(-2.6, 2.7, .87), np.arange(.7, 3.6, .8), fin, .13); rect(ax, -.6, -1.3, 1.2, 1.2, fc=GREY); rect(ax, -.1, -.8, .2, .75, fc="white", z=5); dot(ax, (0, -.7), c=RED, r=5); T(ax, 2.2, -.8, "radioactive source\nin a lead block", fs=9.5); V(ax, (0, -.1), (0, 4.1), PURPLE, 2.2); k = np.linspace(0, .62, 40); curve(ax, -6 + 6 * np.cos(k), 6 * np.sin(k), RED, 2.2, arrow=.97); k = np.linspace(0, 1.55, 40); curve(ax, 2.2 - 2.2 * np.cos(k), 2.2 * np.sin(k), BLUE, 2.2, arrow=.97); T(ax, .3, 4.0, "γ", PURPLE, 13); T(ax, -1.35, 3.9, "α", RED, 13); T(ax, 2.6, 2.3, "β⁻", BLUE, 13); T(ax, -3.6, 2.0, "field into\nthe paper", BLUE, 9.5); return save(fig, path)


def co57(path):
    fig, ax = canvas(5.2, None, (-3.4, 7.0), (-.9, 5.2)); L(ax, (-3.0, 4.6), (-.8, 4.6), lw=2.2); T(ax, -1.9, 4.95, r"$^{57}Co$", fs=13); V(ax, (-1.2, 4.55), (.4, 3.65), BLUE, 1.8); T(ax, -1.1, 3.7, r"$\beta^+$" + " decay", BLUE, 10.5)
    for y, s in ((3.6, "136 keV"), (.9, "14 keV"), (0, "0 (ground state)")): L(ax, (.3, y), (4.6, y), lw=2.2); T(ax, 5.8, y, s, fs=10)
    V(ax, (1.2, 3.6), (1.2, 0), PURPLE, 2); T(ax, .55, 1.9, "γ 136", PURPLE, 10); V(ax, (3.0, 3.6), (3.0, .9), RED, 2); T(ax, 3.7, 2.3, "γ 122", RED, 10); V(ax, (3.6, .9), (3.6, 0), GREEN, 2); T(ax, 4.2, .45, "γ 14", GREEN, 10); T(ax, 2.4, -.55, r"$^{57}Fe$", fs=13); return save(fig, path)


def chain238(path):
    seq = "αββααααα ββαββα".replace(" ", ""); fig, ax = canvas(6.4, None, (-1.5, 11.6), (-1.2, 8.6)); Z, A = 92, 238; X = lambda z: (z - 81) * .95; Y = lambda a: (a - 206) / 4; nm = {92: "U", 90: "Th", 91: "Pa", 88: "Ra", 86: "Rn", 84: "Po", 82: "Pb", 83: "Bi"}; pts = [(Z, A)]
    for k in seq: Z, A = (Z - 2, A - 4) if k == "α" else (Z + 1, A); pts.append((Z, A))
    assert (Z, A) == (82, 206) and seq.count("α") == 8 and seq.count("β") == 6
    for (z0, a0), (z1, a1), k in zip(pts, pts[1:], seq): p, q = np.array((X(z0), Y(a0))), np.array((X(z1), Y(a1))); d = q - p; V(ax, p + .17 * d, q - .2 * d, RED if k == "α" else BLUE, 1.7, ms=9)
    for z, a in pts: T(ax, X(z), Y(a), rf"$^{{{a}}}{nm[z]}$", fs=9.5)
    V(ax, (0, -.55), (11.2, -.55), INK, 1.3); T(ax, 5.6, -1.0, "atomic number Z increases", fs=10); T(ax, 1.6, 7.6, "red: α decay (8)", RED, 10.5); T(ax, 1.6, 7.0, "blue: β decay (6)", BLUE, 10.5); return save(fig, path)


def decaycurve(path):
    fig, ax = canvas(5.6, None, (-1.3, 9.0), (-1.1, 5.0)); V(ax, (0, 0), (8.7, 0), INK, 1.4); V(ax, (0, 0), (0, 4.7), INK, 1.4); t = np.linspace(0, 8.2, 200); ax.plot(t, 4 * .5**(t / 1.8), color=RED, lw=2.6)
    for k, s in ((0, r"$N_0$"), (1, r"$N_0/2$"), (2, r"$N_0/4$"), (3, r"$N_0/8$")): y = 4 / 2**k; T(ax, -.65, y, s, fs=12); k and (L(ax, (0, y), (1.8 * k, y), (1.8 * k, 0), ls="--", lw=1.1), T(ax, 1.8 * k, -.4, (r"$T_{1/2}$" if k == 1 else rf"${k}\,T_{{1/2}}$"), fs=12))
    T(ax, 8.3, -.4, "t", fs=12); T(ax, 5.2, 3.0, r"$N=N_0e^{-\lambda t}$", RED, 14); T(ax, .2, 4.8, "N", fs=12); return save(fig, path)


def fission(path):
    fig, ax = canvas(6.4, None, (-.8, 11.8), (-2.1, 2.3)); circ(ax, (0, 0), .14, fc=NN); V(ax, (.2, 0), (.9, 0), INK, 1.6); T(ax, .1, -.45, "slow\nneutron", fs=9); nuc(ax, 2.0, 0, 16, 24, .13, 1); T(ax, 2.0, -1.3, r"$^{235}_{\;92}U$", fs=13); V(ax, (3.1, 0), (3.9, 0), INK, 1.8); ell(ax, (5.2, 0), 2.3, 1.7, fc="none", ec=RED, lw=1.4, ls="--"); nuc(ax, 4.85, 0, 8, 12, .13, 2); nuc(ax, 5.6, 0, 8, 11, .13, 3); T(ax, 5.2, -1.3, r"$^{236}_{\;92}U$", fs=13); V(ax, (6.5, 0), (7.3, 0), INK, 1.8); nuc(ax, 8.3, 1.1, 9, 13, .13, 4); nuc(ax, 8.3, -1.1, 7, 10, .13, 5); T(ax, 9.6, 1.2, r"$^{140}_{\;56}Ba$", fs=13); T(ax, 9.6, -1.2, r"$^{94}_{36}Kr$", fs=13); [(circ(ax, (8.6, y), .14, fc=NN), V(ax, (8.8, y), (9.7, y * 1.3), INK, 1.4)) for y in (.2, -.2)]; T(ax, 10.6, 0, "2 neutrons\n+ energy", RED, 10); return save(fig, path)


def chain(path):
    fig, ax = canvas(6.0, None, (-.6, 11.0), (-3.5, 3.5)); 
    def node(x, y): circ(ax, (x, y), .32, fc="#E8C872", z=5); T(ax, x, y, "U", fs=10)
    V(ax, (-.4, 0), (.6, 0), INK, 1.4); node(1, 0); l1 = [(4.2, y) for y in (2.2, 0, -2.2)]
    for x, y in l1: V(ax, (1.3, y * .1), (x - .35, y * .97), INK, 1.4, ms=9); node(x, y)
    for x, y in l1:
        for d in (.75, 0, -.75): q = (7.6, y + d); V(ax, (x + .32, y + d * .1), (q[0] - .35, q[1]), INK, 1.2, ms=8); circ(ax, q, .26, fc="#E8C872", z=5); [V(ax, (q[0] + .28, q[1]), (9.2, q[1] + e), GREY, 1, ms=7) for e in (.22, 0, -.22)]
    for x, s in ((1, "1"), (4.2, "3"), (7.6, "9")): T(ax, x, -3.25, s, fs=12)
    T(ax, 9.9, -3.25, "27 …", fs=12); T(ax, 9.9, 3.2, "neutrons", fs=10); return save(fig, path)


def reactor(path):
    fig, ax = canvas(W, None, (-.6, 15.2), (-1.9, 5.2)); rect(ax, 0, 0, 5.0, 4.2, fc=LGR, lw=2); rect(ax, .5, .4, 4.0, 3.3, fc="#DCEBF7"); [rect(ax, x, .7, .28, 2.5, fc="#8CBF6A") for x in (.9, 1.9, 2.9, 3.8)]; [rect(ax, x, 1.7, .2, 3.0, fc=INK) for x in (1.45, 2.45, 3.4)]; T(ax, 2.5, 5.0, "control rods (cadmium or boron)", fs=9.5); T(ax, 2.5, -.4, "uranium fuel rods in a moderator", "#4C7F2E", 9.5); T(ax, 2.5, -1.0, "outer wall: concrete shield", fs=9.5)
    rect(ax, 6.6, .7, 2.2, 2.6, fc="#F7DCD6"); T(ax, 7.7, 2.0, "heat\nexchanger\n(steam)", fs=9.5); V(ax, (4.5, 3.0), (6.6, 3.0), RED, 2.6); V(ax, (6.6, 1.0), (4.5, 1.0), BLUE, 2.6); T(ax, 5.8, 3.65, "hot\ncoolant", RED, 9.5); T(ax, 5.8, .5, "cold", BLUE, 9.5); poly(ax, [(10, 1.9), (11.6, 1.4), (11.6, 3.2), (10, 2.7)], fc=LY); T(ax, 10.85, 2.3, "turbine", fs=9.5); V(ax, (8.8, 2.8), (10, 2.55), RED, 2.2); block(ax, 13.6, 2.3, 1.9, 1.1, "generator", LG, 10); L(ax, (11.6, 2.3), (12.65, 2.3), lw=2.6); L(ax, (10.8, 1.65), (10.8, .2), c=BLUE, lw=2); V(ax, (10.8, .2), (7.7, .2), BLUE, 2, ms=1) if 0 else L(ax, (10.8, .2), (7.7, .2), c=BLUE, lw=2); V(ax, (7.7, .2), (7.7, .68), BLUE, 2); T(ax, 9.6, -.2, "water", BLUE, 9.5); T(ax, 13.6, 1.3, "electricity", GREEN, 10); return save(fig, path)


def fusion(path):
    fig, ax = canvas(5.4, None, (-.8, 10.0), (-1.7, 1.8)); [circ(ax, (x, y), .28, fc=P) for x, y in ((0, .7), (1, .9), (.1, -.4), (1.1, -.2))]; T(ax, .55, -1.3, "4 protons", fs=10); V(ax, (2.0, .2), (3.4, .2), INK, 2); T(ax, 2.7, .7, "about\n" + r"$10^7$ K", fs=10); nuc(ax, 4.6, .2, 2, 2, .28, 2); T(ax, 4.6, -1.3, "helium nucleus", fs=10); [(circ(ax, (6.1, y), .15, fc="white", ec=RED), T(ax, 6.1, y, "+", RED, 9)) for y in (.7, -.1)]; T(ax, 6.7, .3, r"$2e^+$", RED, 12); T(ax, 8.5, .3, "+ neutrinos\n+ 26.7 MeV", fs=10.5); return save(fig, path)


ALL = dict(thomson=thomson, geiger=geiger, scatter=scatter, collapse=collapse, visible=visible, series=series, orbits=orbits, levels=levels, standing=standing, isotopes=isotopes, force=force, defect=defect, bind=bind, decays=decays, abg=abg, co57=co57, chain238=chain238, decaycurve=decaycurve, fission=fission, chain=chain, reactor=reactor, fusion=fusion)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
