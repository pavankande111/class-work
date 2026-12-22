"""Diagrams for Notes - Physics XI, Ch 14 Semiconductors."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2
PC, NC, DC = "#FADBD8", "#D6E6F5", "#F7F7F7"
rng_ = lambda s: np.random.default_rng(s)


def band(ax, x, y, w, h, s, fc, fs=10.5, tc=INK): rect(ax, x, y, w, h, fc=fc, z=3); T(ax, x + w / 2, y + h / 2, s, tc, fs)
def ion(ax, p, s, r=.17): circ(ax, p, r, fc="white", ec=RED if s == "+" else BLUE, lw=1.4, z=5); T(ax, p[0], p[1], "+" if s == "+" else "–", RED if s == "+" else BLUE, 9, zorder=6)
def el(ax, p, r=.09): circ(ax, p, r, fc=BLUE, ec=BLUE, z=6)
def hole(ax, p, r=.1): circ(ax, p, r, fc="white", ec=RED, lw=1.7, z=6)


def condT(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.2, 4.3)); x = np.linspace(.35, 4.4, 100)
    axes(ax, (1.2, .4), 5, 3.4, "", ""); curve(ax, 1.2 + x, .4 + 1.1 / x, RED, 2.6); axes(ax, (8.6, .4), 5, 3.4, "", ""); curve(ax, 8.6 + x, .4 + 2.9 * np.exp(-1.6 / x) * 1.35, BLUE, 2.6)
    for X, s in ((1.2, "(a) metal: conductivity falls"), (8.6, "(b) semiconductor: conductivity rises")): T(ax, X - .5, 2.1, "conductivity", rot=90, fs=10); T(ax, X + 2.6, 0, "temperature", fs=10); T(ax, X + 2.5, -.75, s, fs=10.5)
    return save(fig, path)


def sodium(path):
    fig, axs = plt.subplots(1, 3, figsize=(W, 3.5), gridspec_kw=dict(width_ratios=(1, 1.35, 1.9))); fig.subplots_adjust(.03, .02, .995, .98, .06, 0); lev = [(-3.3, "1s"), (-2.0, "2s"), (-1.35, "2p"), (-.45, "3s")]
    U = lambda x, C: -sum(.62 / np.maximum(np.abs(x - c), .05) for c in C)
    for k, (ax, C) in enumerate(zip(axs, ([0], [-.6, .6], [-1.8, -.6, .6, 1.8]))):
        w = 1.35 if k == 0 else 1.9 if k == 1 else 3.0; x = np.linspace(-w, w, 1500); y = U(x, C); ax.plot(x, np.where(y > -4, y, np.nan), color=INK, lw=1.6); ax.set_xlim(-w - .1, w + .62); ax.set_ylim(-5.3, 1.1); ax.axis("off")
        for e, n in lev:
            if k == 2 and n == "3s": ax.add_patch(Rectangle((-w, -.62), 2 * w, .5, fc="#CFE2F3", ec=BLUE, lw=1.2, hatch="////", zorder=3)); ax.text(w + .06, -.37, "3s band", fontsize=10, va="center", fontweight="bold", color=BLUE); continue
            dy = (.09,) if k == 0 else (-.09, .09) if n == "3s" else (0,)
            seg = y < e
            for d in dy: ax.plot(x, np.where(y < e + d, e + d, np.nan), color=BLUE if n == "3s" else GREEN, lw=2.2 if k < 2 else 4 if n in ("2p",) else 3, zorder=3)
            ax.text(w + .06, e, n, fontsize=10, va="center", fontweight="bold", color=BLUE if n == "3s" else GREEN)
        for c in C: ax.plot(c, -4.05, "o", color=RED, ms=8)
        ax.text(0, -4.85, ("(a) isolated atom", "(b) two atoms:\n3s splits into two", "(c) solid sodium: 3s level becomes a band")[k], ha="center", va="center", fontsize=10, fontweight="bold")
    axs[0].annotate("", (-1.35, .95), (-1.35, -3.6), arrowprops=dict(arrowstyle="-|>", lw=1.4)); axs[0].text(-1.2, .75, "energy", fontsize=9.5, fontweight="bold"); return save(fig, path)


def nabands(path):
    fig, ax = canvas(W, None, (0, 14.4), (-.9, 5.4))
    for y, h, s, f in ((.2, .45, "1s band (completely filled)", 1), (1.35, .5, "2s band (completely filled)", 1), (2.5, .6, "2p band (completely filled)", 1), (3.9, 1.1, "3s band (half filled)", .5)): rect(ax, .4, y, 2.9, h, fc="white", z=2); rect(ax, .4, y, 2.9, h * f, fc="#9FC5E8", z=3, hatch="///"); T(ax, 3.5, y + h / 2, s, fs=10, ha="left")
    T(ax, 3.4, -.55, "(a) Sodium", fs=10.5); band(ax, 9.6, 3.5, 3.6, .95, "Conduction band", "#EAF2FB"); band(ax, 9.6, .6, 3.6, .95, "Valence band", "#9FC5E8"); dim(ax, (11.4, 1.55), (11.4, 3.5), "energy gap $E_g$", c=RED, tc=RED); V(ax, (9.1, .5), (9.1, 4.7), GREY, 1.6); T(ax, 8.7, 2.6, "electron energy", GREY, 10, rot=90); T(ax, 11.4, -.55, "(b) A solid that is not a good conductor", fs=10.5); return save(fig, path)


def three(path):
    fig, ax = canvas(W, None, (0, 14.6), (-1.6, 5.6)); V(ax, (.5, 0), (.5, 5.2), GREY, 1.6); T(ax, .15, 2.6, "electron energy", GREY, 10, rot=90)
    for x, g, a, b in ((1.2, None, "(a) Metal", "bands overlap,\nno gap"), (5.7, 1.0, "(b) Semiconductor", "gap about 1 eV\nor less"), (10.2, 2.6, "(c) Insulator", "wide gap\n(diamond 5.47 eV)")):
        rect(ax, x, .3, 3.5, 1.2, fc="#9FC5E8", z=3)
        if g is None: rect(ax, x, 1.15, 3.5, 1.2, fc="#EAF2FB", z=4, alpha=.75); T(ax, x + 1.75, .7, "valence band", fs=10); T(ax, x + 1.75, 1.9, "conduction band", fs=10); T(ax, x + 1.75, 1.32, "overlap", RED, 9)
        else: rect(ax, x, 1.5 + g, 3.5, 1.2, fc="#EAF2FB", z=3); T(ax, x + 1.75, .9, "valence band", fs=10); T(ax, x + 1.75, 2.1 + g, "conduction band", fs=10); V(ax, (x + 1.3, 1.5), (x + 1.3, 1.5 + g), RED, 1.4, ms=10, style="<|-|>"); T(ax, x + 1.85, 1.5 + g / 2, "$E_g$", RED, 13)
        T(ax, x + 1.75, -.35, a, fs=11); T(ax, x + 1.75, -1.1, b, RED, 10)
    return save(fig, path)


def atom2(ax, p, s, fc=LB, r=.36, fs=10.5): circ(ax, p, r, fc=fc, z=5); T(ax, p[0], p[1], s, fs=fs, zorder=6)


def silicon(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.2, 5.4)); C = np.array([3.1, 2.3]); V4 = [np.array(p) for p in ((3.1, 4.9), (.9, .9), (3.5, .2), (5.4, 1.2))]
    for i in range(4):
        for j in range(i + 1, 4): L(ax, V4[i], V4[j], c=GREY, ls=":", lw=1.2)
        L(ax, C, V4[i], lw=5, c="#8FB4D9", z=3); atom2(ax, V4[i], "Si")
    atom2(ax, C, "Si", LY); T(ax, 3.1, -.85, "(a) each Si at the centre of a tetrahedron", fs=10.5)
    for i in range(3):
        for j in range(3):
            p = np.array([8.9 + 2 * i, .6 + 1.9 * j]); atom2(ax, p, "Si")
            for d, ok in (((1, 0), i < 2), ((0, 1), j < 2)):
                if ok:
                    d = np.array(d); q = p + d * (2 if d[0] else 1.9); n = np.array([-d[1], d[0]]) * .13
                    for s in (1, -1): L(ax, p + n * s, q + n * s, c=GREY, lw=1.2); el(ax, p + (q - p) * .5 + n * s * 1 + d * .12 * s)
    T(ax, 10.9, -.85, "(b) flat picture: two shared electrons per bond", fs=10.5); return save(fig, path)


def vac(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.0, 4.0)); r = rng_(3)
    for x, s in ((.3, "(a) at 0 K: valence band full"), (6.9, "(b) at room temperature")):
        rect(ax, x, 2.5, 4.6, 1.0, fc="#EAF2FB"); rect(ax, x, .2, 4.6, 1.0, fc="#CFE2F3"); T(ax, x + 2.3, -.6, s, fs=10.5); P = [(x + .35 + .56 * i, .45 + .5 * j) for i in range(8) for j in range(2)]
        lift = [] if x < 1 else [3, 7, 13]
        for k, p in enumerate(P):
            if k in lift: hole(ax, p); q = (p[0], 3.0); V(ax, (p[0], p[1] + .15), (q[0], 2.8), GREY, 1.3, ls=":", ms=9); el(ax, q)
            else: el(ax, p)
    T(ax, 12.7, 3.0, "free electrons\nin conduction band", BLUE, 10); T(ax, 12.7, .7, "holes in\nvalence band", RED, 10); T(ax, 5.95, 1.85, "$E_g$", RED, 13); V(ax, (5.4, 1.2), (5.4, 2.5), RED, 1.4, ms=10, style="<|-|>"); return save(fig, path)


def current(path):
    fig, ax = canvas(6.6, None, (0, 13.2), (-.4, 5.6)); rect(ax, 2.2, 2.2, 8.8, 2.4, fc=LGR); [rect(ax, x, 2.2, .25, 2.4, fc=GREY, z=3) for x in (2.0, 10.95)]
    for i in range(3): y = 2.6 + .8 * i; el(ax, (6.2 + .9 * i, y), .14); V(ax, (6.0 + .9 * i, y), (4.7 + .9 * i, y), BLUE, 1.8, ms=12); hole(ax, (7.9 + .4 * i, y), .15) if i != 5 else 0; V(ax, (8.1 + .4 * i, y), (9.3 + .4 * i, y), RED, 1.8, ms=12)
    T(ax, 4.4, 5.05, "electrons move to +", BLUE, 10.5); T(ax, 9.0, 5.05, "holes move to –", RED, 10.5); L(ax, (2.0, 3.4), (.9, 3.4), (.9, .6), (5.8, .6), lw=1.6); cell(ax, (5.8, .6), (7.4, .6), n=2); L(ax, (7.4, .6), (12.3, .6), (12.3, 3.4), (11.2, 3.4), lw=1.6); T(ax, 1.5, 3.75, "+", RED, 14); T(ax, 11.7, 3.75, "–", BLUE, 14); V(ax, (.9, 1.4), (.9, 2.4), INK, 2.2); T(ax, .5, 1.9, "I"); T(ax, 6.6, 1.55, "$I = I_e + I_h$", fs=12); return save(fig, path)


def shells(path):
    fig, ax = canvas(6.6, None, (0, 13.6), (-1.2, 6.4))
    for c, s, n, R0, dr, o in (((3.3, 2.9), "Sb", (2, 8, 18, 18, 5), .75, .5, BLUE), ((10.2, 2.9), "B", (2, 3), 1.0, .85, RED)):
        circ(ax, c, .42, fc=LY); T(ax, *c, s)
        for i, k in enumerate(n):
            r = R0 + dr * i; circ(ax, c, r, lw=1, ec=GREY, z=1); last = i == len(n) - 1
            for j in range(k): p = pt(c, r, 90 + 360 * j / k); circ(ax, p, .13 if last else .075, fc=o if last else INK, ec=o if last else INK, z=4)
    T(ax, 3.3, -.35, "Antimony (Z = 51): 2, 8, 18, 18, 5", fs=10.5); T(ax, 3.3, -.9, "5 valence electrons", BLUE, 10.5); T(ax, 10.2, -.35, "Boron (Z = 5): 2, 3", fs=10.5); T(ax, 10.2, -.9, "3 valence electrons", RED, 10.5); return save(fig, path)


def dope(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 5.3))
    for x0, s in ((1.0, "Sb"), (8.4, "B")):
        for i in range(3):
            for j in range(3):
                p = np.array([x0 + 2 * i, .5 + 1.95 * j]); mid = i == j == 1; atom2(ax, p, s if mid else "Si", (LG if s == "Sb" else LR) if mid else LB)
                for d, ok in ((np.array((1, 0)), i < 2), (np.array((0, 1)), j < 2)):
                    if not ok: continue
                    q = p + d * (2 if d[0] else 1.95); n = np.array([-d[1], d[0]]) * .13; miss = s == "B" and i == 1 and j == 1 and d[0] == 1
                    for t in (1, -1):
                        L(ax, p + n * t, q + n * t, c=GREY, lw=1.2); e = p + (q - p) * .5 + n * t + d * .12 * t
                        hole(ax, e, .13) if miss and t == 1 else el(ax, e)
    e = (3.9, 3.35); el(ax, e, .13); T(ax, 3.95, 5.0, "fifth electron: free to conduct", BLUE, 10); V(ax, (4.1, 4.8), (3.95, 3.55), BLUE, 1.3, ms=10); T(ax, 11.6, 5.0, "missing electron: a hole", RED, 10); V(ax, (11.6, 4.8), (11.52, 2.8), RED, 1.3, ms=10); T(ax, 3.0, -.45, "(a) n-type: pentavalent impurity", fs=10.5); T(ax, 3.0, -.95, "donor", BLUE, 10.5); T(ax, 10.4, -.45, "(b) p-type: trivalent impurity", fs=10.5); T(ax, 10.4, -.95, "acceptor", RED, 10.5); return save(fig, path)


def npband(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.0, 4.6))
    for x, s in ((.4, "n"), (7.6, "p")):
        band(ax, x, 3.0, 3.6, 1.1, "" , "#EAF2FB"); band(ax, x, .1, 3.6, 1.1, "", "#9FC5E8"); T(ax, x + 1.8, 3.4 if s == "n" else 3.55, "conduction band", fs=10); T(ax, x + 1.8, .4 if s == "p" else .65, "valence band", fs=10); y = 2.65 if s == "n" else 1.55; L(ax, (x, y), (x + 3.6, y), c=RED, ls="--", lw=2); T(ax, x + 5.05, y, "donor levels\n(0.05 eV below in Si)" if s == "n" else "acceptor levels\n(extra hole levels)", RED, 9.5)
        for i in range(6):
            q = x + .3 + .6 * i
            if s == "n": el(ax, (q, 3.8)); V(ax, (q, 2.7), (q, 3.12), BLUE, 1, ms=7)
            else: hole(ax, (q, .95)); V(ax, (q, 1.05), (q, 1.5), BLUE, 1, ms=7)
        T(ax, x + 1.8, -.6, "(a) n-type: electrons are majority" if s == "n" else "(b) p-type: holes are majority", fs=10.5)
    return save(fig, path)


def holes(path):
    fig, ax = canvas(W, None, (0, 14.4), (-.6, 5.6)); T(ax, .75, 5.25, "time", GREY, 10)
    for k in range(4):
        y = 4.5 - 1.05 * k; T(ax, .75, y, str(k + 1), GREY); h = 1 + k * 2
        for i in range(9):
            x = 2.4 + 1.2 * i; hole(ax, (x, y), .2) if i == h else el(ax, (x, y), .17)
        if k < 3: V(ax, (2.4 + 1.2 * (h + 2), y - .18), (2.4 + 1.2 * h + .1, y - .22), BLUE, 1.5, rad=-.35, ms=11)
    T(ax, 1.5, 2.9, "+", RED, 18); T(ax, 12.9, 2.9, "–", BLUE, 18); V(ax, (5.6, .45), (9.4, .45), RED, 2.6); T(ax, 7.5, .1, "hole appears to move towards –", RED, 10.5); V(ax, (9.4, 5.2), (5.6, 5.2), BLUE, 2.6); T(ax, 7.5, 5.5, "electrons actually jump towards +", BLUE, 10.5); return save(fig, path)


def pnj(ax, x, y, w, h, dw, seed=1, lab=True):
    """p-n junction box with depletion half-width dw"""
    m = x + w / 2; rect(ax, x, y, w / 2, h, fc=PC, z=2); rect(ax, m, y, w / 2, h, fc=NC, z=2); r = rng_(seed)
    if dw: rect(ax, m - dw, y, 2 * dw, h, fc=DC, z=3, lw=1.2, ls="--")
    nx = max(1, round(dw / .42)); ny = max(2, int(h / .45))
    for i in range(nx if dw else 0):
        for j in range(ny): yy = y + h * (j + .5) / ny; ion(ax, (m - dw + dw * (i + .5) / nx, yy), "-", .15); ion(ax, (m + dw * (i + .5) / nx, yy), "+", .15)
    for s, a, b, f in ((0, x + .2, m - dw - .2, hole), (1, m + dw + .2, x + w - .2, el)):
        k = max(1, int((b - a) / .5))
        for i in range(k + 1):
            for j in range(ny): f(ax, (a + (b - a) * i / k + r.uniform(-.07, .07), y + h * (j + .5) / ny + r.uniform(-.08, .08)), .09)
    L(ax, (m, y), (m, y + h), lw=1.6, z=4)
    if lab: T(ax, x + w * .16, y - .3, "p", RED); T(ax, x + w * .84, y - .3, "n", BLUE)


def junction(path):
    fig, ax = canvas(W, None, (0, 14.4), (-5.4, 3.0)); pnj(ax, .3, .4, 5.8, 1.8, 0, 2); V(ax, (2.6, 1.6), (4.1, 1.6), RED, 2.2, z=8); V(ax, (3.8, .95), (2.3, .95), BLUE, 2.2, z=8); T(ax, 3.2, 2.6, "holes diffuse to n, electrons to p", fs=10); T(ax, 3.2, -.6, "(a) just formed: diffusion", fs=10.5)
    pnj(ax, 8.0, .4, 5.8, 1.8, .9, 5); T(ax, 10.9, 2.6, "depletion region", PURPLE, 10.5); V(ax, (12.0, -.2), (9.8, -.2), GREEN, 2.4); T(ax, 9.45, -.2, r"$\vec{E}$", GREEN, 13); T(ax, 10.9, -.75, "(b) equilibrium: E stops more diffusion", fs=10.5)
    axes(ax, (8.0, -4.4), 6.0, 2.6, "", "", o=""); L(ax, (8.0, -4.2), (10.0, -4.2), c=PURPLE, lw=2.6); t = np.linspace(0, 1, 60); curve(ax, 10.0 + 1.8 * t, -4.2 + 1.5 * (3 * t**2 - 2 * t**3), PURPLE, 2.6); L(ax, (11.8, -2.7), (13.6, -2.7), c=PURPLE, lw=2.6); L(ax, (10, -1.1), (10, -4.4), c=GREY, ls=":", lw=1); L(ax, (11.8, -1.1), (11.8, -4.4), c=GREY, ls=":", lw=1); dim(ax, (12.6, -4.2), (12.6, -2.7), "$V_B$", c=RED, tc=RED); T(ax, 7.6, -3.0, "potential", GREY, 10, rot=90); T(ax, 10.9, -4.95, "(d) potential barrier: n-side is higher", fs=10.5)
    for i, (f, s) in enumerate(((hole, "hole (majority in p)"), (el, "electron (majority in n)"), (lambda a, p: ion(a, p, "-"), "acceptor ion, fixed"), (lambda a, p: ion(a, p, "+"), "donor ion, fixed"))): f(ax, (1.2, -1.8 - .65 * i)); T(ax, 1.6, -1.8 - .65 * i, s, fs=10, ha="left")
    T(ax, 3.2, -4.95, "(c) symbols", fs=10.5); return save(fig, path)


def bias(path):
    fig, ax = canvas(W, None, (0, 15.0), (-2.6, 3.0))
    for x, dw, s, a, c in ((.2, .45, "(a) Forward bias", 1, "barrier falls, layer narrow:\nlarge current (mA)"), (5.2, .8, "(b) Zero bias", 0, "equilibrium:\nno net current"), (10.2, 1.25, "(c) Reverse bias", -1, "barrier rises, layer wide:\ntiny current (µA)")):
        pnj(ax, x, 1.0, 4.4, 1.4, dw, 7, lab=False); T(ax, x + .5, 2.7, "p", RED); T(ax, x + 3.9, 2.7, "n", BLUE); T(ax, x + 2.2, -1.05, s, fs=11); T(ax, x + 2.2, -1.9, c, RED if a == 1 else INK, 9.5); L(ax, (x, 1.7), (x - .12, 1.7), (x - .12, 0), lw=1.6); L(ax, (x + 4.4, 1.7), (x + 4.52, 1.7), (x + 4.52, 0), lw=1.6)
        if a == 0: L(ax, (x - .12, 0), (x + 4.52, 0), lw=1.6)
        elif a == 1: cell(ax, (x - .12, 0), (x + 4.52, 0))
        else: cell(ax, (x + 4.52, 0), (x - .12, 0), sign=False); T(ax, x + 1.9, .25, "–", BLUE, 10); T(ax, x + 2.55, .25, "+", RED, 10)
    return save(fig, path)


def fab(path):
    fig, ax = canvas(5.6, None, (0, 11.2), (-.6, 3.2)); y = 1.5; poly(ax, [(2.4, .7), (8.8, .7), (8.8, 2.3), (2.4, 2.3)], fc="#EDEDED", ec="none"); ell(ax, (8.8, y), .8, 1.6, fc="#EDEDED"); ell(ax, (2.4, y), .8, 1.6, fc="#EDEDED", z=3); L(ax, (2.4, .7), (8.8, .7)); L(ax, (2.4, 2.3), (8.8, 2.3)); ell(ax, (2.4, y), .3, .5, fc=RED, z=4); ell(ax, (8.8, y), .3, .5, fc=BLUE, z=4); T(ax, 1.0, y, "p-type\nimpurity", RED, 10); T(ax, 10.3, y, "n-type\nimpurity", BLUE, 10); T(ax, 5.6, 1.5, "pure silicon crystal"); V(ax, (3.0, 1.0), (4.6, 1.0), RED, 1.8); V(ax, (8.2, 1.0), (6.6, 1.0), BLUE, 1.8); L(ax, (5.6, .75), (5.6, 1.25), ls=":", c=GREY); T(ax, 5.6, .2, "junction forms in the middle on heating in a furnace", GREY, 10); return save(fig, path)


def symbol(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.3, 3.6)); rect(ax, .7, 1.8, 1.5, 1.1, fc=PC); rect(ax, 2.2, 1.8, 1.5, 1.1, fc=NC); T(ax, 1.45, 2.35, "p", RED, 13); T(ax, 2.95, 2.35, "n", BLUE, 13); L(ax, (.2, 2.35), (.7, 2.35)); L(ax, (3.7, 2.35), (4.2, 2.35)); diode(ax, (.2, .7), (4.2, .7), h=.38); T(ax, .8, .2, "anode (p)", RED, 10); T(ax, 3.6, .2, "cathode (n)", BLUE, 10); T(ax, 2.2, -.85, "(a) Symbol: arrow = current direction", fs=10)
    for x, f in ((5.7, 1), (10.4, 0)):
        L(ax, (x, .5), (x, 2.6), lw=1.6); L(ax, (x + 3.6, .5), (x + 3.6, 2.6), lw=1.6); diode(ax, (x, 2.6), (x + 1.9, 2.6), h=.28); resistor(ax, (x + 1.9, 2.6), (x + 3.6, 2.6), "R")
        if f: cell(ax, (x, .5), (x + 3.6, .5)); V(ax, (x, 1.3), (x, 1.9), RED, 2); T(ax, x + .45, 1.6, "mA", RED, 10)
        else: cell(ax, (x + 3.6, .5), (x, .5), sign=False); T(ax, x + 1.45, .85, "–", BLUE, 10); T(ax, x + 2.15, .85, "+", RED, 10); T(ax, x + 1.8, 1.7, "almost no current", GREY, 10)
        T(ax, x + 1.8, -.5, "(b) Forward bias" if f else "(c) Reverse bias", fs=10.5); T(ax, x + 1.8, -1.0, "p to +, n to –" if f else "p to –, n to +", GREY, 10)
    return save(fig, path)


def ivfull(path):
    fig, ax = canvas(6.8, None, (-7.2, 6.6), (-4.8, 4.8)); axes(ax, (0, 0), 6.0, 4.3, "", "", neg=(6.6, 4.3), o="")
    for v, c, s in ((.7, RED, "Si"), (.3, BLUE, "Ge")):
        x = np.linspace(0, v + .16, 300); y = np.minimum(.06 * x / v + 4.0 * np.maximum(0, (x - v * .86) / (.3 if v > .5 else .26))**2.0 * 3.2, 4.0); k = y < 3.95; curve(ax, x[k] * 5.2, y[k], c, 2.6); T(ax, x[k][-1] * 5.2 + .1, 4.2, s, c)
    for v, s in ((.3, "0.3 V"), (.7, "0.7 V")): L(ax, (v * 5.2, 0), (v * 5.2, -.18), lw=1.4); T(ax, v * 5.2, -.5, s, fs=10)
    x = np.linspace(0, -5.0, 200); curve(ax, x, -.35 * (1 - np.exp(x * 2)) + .012 * x, PURPLE, 2.6); xx = np.linspace(0, .75, 50); curve(ax, -5.0 - xx, -.41 - 6.4 * xx**1.8, PURPLE, 2.6); L(ax, (-5.0, .15), (-5.0, -.4), c=GREY, ls=":"); T(ax, -5.0, .5, "breakdown\nvoltage", GREY, 10); T(ax, -2.6, -1.0, "leakage current (µA),\nalmost constant", PURPLE, 10); T(ax, -4.0, -3.2, "breakdown\nregion", PURPLE, 10); T(ax, 5.4, .4, "forward voltage", fs=10); T(ax, -2.2, .4, "reverse voltage", fs=10); T(ax, 1.05, 4.55, "forward current (mA)", fs=10, ha="center", bg="white"); T(ax, 1.7, -4.2, "reverse current (µA)", fs=10); T(ax, 5.2, 1.6, "knee: current\nrises sharply", RED, 10); V(ax, (4.5, 1.2), (3.45, .25), RED, 1.2, ms=10); T(ax, 3.3, -1.5, "forward bias (I in mA)", GREY, 10); T(ax, 3.3, -2.2, "note: the two current\nscales are different", GREY, 9.5); return save(fig, path)


def ideal(path):
    fig, ax = canvas(W, None, (0, 14.4), (-1.6, 4.4)); O = (2.8, .9); axes(ax, O, 2.6, 2.9, "", "I", neg=(2.4, 1.2), o=""); T(ax, 5.5, .6, "V"); L(ax, (.5, .9), O, (2.8, 3.5), c=RED, lw=3.4, z=6); T(ax, 4.4, 2.6, "forward:\nR = 0", RED, 10); T(ax, 1.3, 1.5, "reverse:\nR = ∞", RED, 10); T(ax, 2.8, -1.1, "(a) Ideal diode", fs=10.5)
    O = (8.4, 0); axes(ax, O, 5.5, 3.9, "", "I"); T(ax, 13.9, -.35, "V"); g = lambda v: .13 * v**2.3; v = np.linspace(0, 4.35, 100); curve(ax, O[0] + v, g(v), BLUE, 2.6); vo = 3.7; P = (O[0] + vo, g(vo)); L(ax, (O[0], P[1]), P, (P[0], 0), ls="--", c=GREY, lw=1.3); dot(ax, P, c=RED); L(ax, O, P, c=GREEN, lw=1.8, ls="-."); T(ax, 9.7, 1.4, "$R_g = V/I$", GREEN, 12, bg="white"); m = .13 * 2.3 * vo**1.3; a = .8; L(ax, (P[0] - a, P[1] - m * a), (P[0] + .45, P[1] + .45 * m), c=RED, lw=1.8); q = (P[0] - a, P[1] - m * a); L(ax, q, (P[0] , q[1]), P, c=RED, lw=1.4); T(ax, P[0] - .35, q[1] - .3, "ΔV", RED, 10, bg="white"); T(ax, P[0] + .35, (q[1] + P[1]) / 2, "ΔI", RED, 10); T(ax, 10.6, 3.5, "$r_g = ΔV/ΔI$", RED, 12); T(ax, 8.1, P[1], "$I_0$"); T(ax, P[0], -.35, "$V_0$"); T(ax, 11.0, -1.1, "(b) DC and AC resistance", fs=10.5); return save(fig, path)


def ex3(path):
    fig, ax = canvas(W, None, (0, 14.7), (-1.1, 2.9))
    for x, s, k in ((.2, "(a) given circuit", 0), (5.1, "(b) forward: 15 Ω", 1), (10.0, "(c) reverse: 30 Ω", 2)):
        a, b = x + .5, x + 4.0; dot(ax, (x + .1, 1.2), (b + .4, 1.2)); T(ax, x + .1, .8, "A"); T(ax, b + .4, .8, "B"); L(ax, (x + .1, 1.2), (a, 1.2), lw=1.6); L(ax, (b, 1.2), (b + .4, 1.2), lw=1.6); L(ax, (a, .3), (a, 2.1), lw=1.6); L(ax, (b, .3), (b, 2.1), lw=1.6); resistor(ax, (a, .3), (b, .3), "30 Ω  (D)", off=-.38, fs=10); resistor(ax, (a, 2.1), (a + 1.7, 2.1), "30 Ω  (C)", fs=10)
        if k == 0: diode(ax, (a + 1.7, 2.1), (b, 2.1), h=.2)
        elif k == 1: L(ax, (a + 1.7, 2.1), (b, 2.1), c=RED, lw=2.4)
        else: L(ax, (a + 1.7, 2.1), (a + 2.2, 2.1), lw=1.6); L(ax, (a + 2.2, 2.1), (a + 2.8, 2.5), lw=1.6); L(ax, (a + 2.9, 2.1), (b, 2.1), lw=1.6); T(ax, a + 2.6, 1.7, "open", RED, 10)
        T(ax, x + 2.3, -.8, s, fs=10.5)
    return save(fig, path)


def therm(path):
    fig, ax = canvas(5.4, None, (0, 9.6), (-.5, 4.3)); axes(ax, (1.2, .5), 6.6, 3.3, "temperature", ""); T(ax, .75, 2.2, "resistance", rot=90, fs=10.5); x = np.linspace(0, 5.6, 100); curve(ax, 1.4 + x, .75 + 2.7 * np.exp(-x / 1.5), BLUE, 2.8); curve(ax, 1.4 + x, .85 + .15 * x / 5.6 + 2.5 / (1 + np.exp(-(x - 4.0) * 2.6)), RED, 2.8); T(ax, 8.3, 3.3, "PTC: rises", RED); T(ax, 8.3, .95, "NTC: falls", BLUE); return save(fig, path)


ALL = dict(condT=condT, sodium=sodium, nabands=nabands, three=three, silicon=silicon, vac=vac, current=current, shells=shells, dope=dope, npband=npband, holes=holes, junction=junction, bias=bias, fab=fab, symbol=symbol, ivfull=ivfull, ideal=ideal, ex3=ex3, therm=therm)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
