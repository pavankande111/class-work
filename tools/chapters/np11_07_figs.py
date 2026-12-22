"""Diagrams for Notes - Physics XI, Ch 7 Thermal Properties of Matter."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np11_06_figs import rod, cube
W = 7.2
WATER = "#CFE6F7"
def flame(ax, x, y, h=.7):
    t = np.linspace(0, 1, 30); w = .28 * h
    for k, c in ((1, ORANGE), (.55, "#FFD54A")): poly(ax, [(x - w * k * np.sin(np.pi * s**.7), y + h * k * s) for s in t] + [(x + w * k * np.sin(np.pi * s**.7), y + h * k * s) for s in t[::-1]], fc=c, ec="none")


def zeroth(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 3.7))
    def w(x, y, a, b, ad): rect(ax, x, y, a, b, fc="white" if ad else INK); [L(ax, (x + (i * .2), y), (x + (i * .2) + .2, y + b), lw=1) for i in range(int(a / .2))] if ad and a > b else ([L(ax, (x, y + i * .2), (x + a, y + i * .2 + .2), lw=1) for i in range(int(b / .2))] if ad else None)
    for x0, mid, s in ((.6, True, "(a) A and B each reach equilibrium with C"), (6.8, False, "(b) Wall changed: no heat flows, T_A = T_B")):
        rect(ax, x0, 1.4, 2.1, 1.5, fc=LR); rect(ax, x0 + 2.4, 1.4, 2.1, 1.5, fc=LB); rect(ax, x0, .2, 4.5, 1.0, fc=LG); T(ax, x0 + 1.05, 2.15, "A"); T(ax, x0 + 3.45, 2.15, "B"); T(ax, x0 + 2.25, .7, "C"); w(x0, 1.2, 4.5, .2, not mid) if mid else w(x0, 1.2, 4.5, .2, True); w(x0 + 2.1, 1.4, .3, 1.5, mid); T(ax, x0 + 2.25, -.65, s.replace("T_A = T_B", "").rstrip(", ") if False else s.replace("T_A", "$T_A$").replace("T_B", "$T_B$"), fs=10)
    T(ax, 6.0, 3.35, "slanting lines: adiabatic wall      thick dark: diathermic wall", GREY, 10); return save(fig, path)


def tftc(path):
    fig, ax = canvas(5.4, None, (-1.3, 6.2), (-1.0, 4.9)); axes(ax, (0, 0), 5.6, 4.5, "", ""); k = 4.0 / 212; X = 4.2; L(ax, (0, 32 * k), (X, 4.0), c=RED, lw=2.8); L(ax, (0, 4.0), (X, 4.0), (X, 0), ls="--", c=GREY); L(ax, (0, 32 * k), (X, 32 * k), ls="--", c=GREY); T(ax, -.4, 4.0, "212", fs=11); T(ax, -.35, 32 * k, "32", fs=11); T(ax, X, -.32, "100", fs=11); T(ax, X / 2, .9, r"$\Delta T_C$ = 100", BLUE, 10.5); T(ax, X + .85, 2.3, r"$\Delta T_F$ = 180", BLUE, 10.5); T(ax, 5.3, -.38, r"$T_C$ (°C)", fs=12); T(ax, -.65, 4.55, r"$T_F$ (°F)", fs=12); return save(fig, path)


def gases(path):
    fig, ax = canvas(W, None, (0, 14), (-1.3, 4.6))
    for x0, y, s, names in ((3.4, "V", "(a) Constant pressure", ("Gas 1", "Gas 2", "Gas 3")), (10.4, "P", "(b) Constant volume", ("Gas A", "Gas B", "Gas C"))):
        z = x0 - 2.73; V(ax, (z - .5, 0), (x0 + 3.0, 0), INK, 1.8); V(ax, (x0, 0), (x0, 4.2), INK, 1.8); T(ax, x0 - .35, 4.1, y); T(ax, x0 + 2.75, .3, "T (°C)", fs=10.5)
        for m, c, n in zip((.68, .47, .29), (RED, BLUE, GREEN), names): L(ax, (z, 0), (x0 - .7, m * 2.03), c=c, lw=1.8, ls="--"); L(ax, (x0 - .7, m * 2.03), (x0 + 2.1, m * 4.83), c=c, lw=2.4); T(ax, x0 + 2.65, m * 4.83 + .08, n, c, 10.5)
        dot(ax, (z, 0)); T(ax, z, -.35, "–273.15", RED, 10.5)
        for v in (-1, 1, 2): L(ax, (x0 + v, -.07), (x0 + v, .07)); T(ax, x0 + v, -.35, str(v * 100), fs=10)
        T(ax, x0, -.35, "0", fs=10); T(ax, x0, -.95, s, fs=10.5)
    return save(fig, path)


def scales(path):
    fig, ax = canvas(6.4, None, (-2.6, 7.4), (-.9, 6.0)); rows = ((5.0, "steam point", ("373.15", "100", "212")), (3.75, "body temperature", ("310.05", "36.9", "98.4")), (2.6, "ice point", ("273.15", "0", "32")), (.5, "absolute zero", ("0", "–273.15", "–459.67")))
    for x, n in ((1, "K"), (3.6, "°C"), (6.2, "°F")): rect(ax, x - .16, .3, .32, 5.1, fc="white"); rect(ax, x - .07, .3, .14, 3.45, fc=RED, ec="none"); circ(ax, (x, .12), .3, fc=RED); T(ax, x, 5.72, n)
    for y, s, v in rows:
        T(ax, -1.3, y, s, fs=10.5); L(ax, (.1, y), (6.4, y), ls=":", c=GREY, lw=1)
        for x, t in zip((1, 3.6, 6.2), v): T(ax, x + .75, y + .2, t, fs=10.5); L(ax, (x - .16, y), (x + .16, y), lw=1.6)
    T(ax, 2.6, -.6, "(not to scale)", GREY, 10); return save(fig, path)


def expand(path):
    fig, ax = canvas(W, None, (0, 14), (-1.1, 4.0)); rod(ax, .5, 2.9, 3.0, .28, fc="#BFE0EA"); dim(ax, (.5, 3.5), (3.5, 3.5), "l"); rod(ax, .5, 1.4, 3.9, .28, fc="#F3C9C0"); L(ax, (3.5, 2.6), (3.5, .6), ls=":", c=GREY); dim(ax, (3.5, .75), (4.4, .75), "Δl"); T(ax, 2.4, -.7, "(a) Linear: Δl/l = αΔT", fs=10.5); rect(ax, 6.0, .4, 2.9, 2.9, fc="#F9DCD5"); rect(ax, 6.0, .4, 2.3, 2.3, fc="#BFE0EA"); T(ax, 7.15, 1.55, "A"); T(ax, 7.4, 3.0, "ΔA", RED, 11); T(ax, 7.4, -.7, "(b) Areal: ΔA/A = βΔT", fs=10.5); cube(ax, 10.3, .3, 2.3, d=.5, fc="none", ls="--", lw=1.4, hid=False); cube(ax, 10.3, .3, 1.8, d=.5, fc="#D6ECF3", hid=False); T(ax, 11.2, 1.2, "V"); T(ax, 12.25, 2.9, "ΔV", RED, 11); T(ax, 11.8, -.7, "(c) Volume: ΔV/V = γΔT", fs=10.5); return save(fig, path)


def gammaT(path):
    fig, ax = canvas(5.2, None, (-1.3, 6.4), (-.9, 4.0)); axes(ax, (0, 0), 5.9, 3.6, "T (K)", ""); f = pchip([0, .5, 1.3, 2.2, 3.4, 5.2], [0, .25, 1.4, 2.35, 2.75, 2.9]); x = np.linspace(0, 5.2, 100); curve(ax, x, f(x), RED, 2.8); T(ax, -.1, 3.8, r"γ ($10^{-5}$ $K^{-1}$)", fs=11); T(ax, -.35, 1.5, "3", fs=11); T(ax, -.35, 3.0, "6", fs=11); L(ax, (-.08, 1.5), (.08, 1.5)); L(ax, (-.08, 3), (.08, 3)); [(L(ax, (v, -.08), (v, .08)), T(ax, v, -.35, s, fs=11)) for v, s in ((1.65, "250"), (3.3, "500"))]; return save(fig, path)


def calorimeter(path):
    fig, ax = canvas(6.6, None, (-1.5, 10.6), (-.3, 6.4)); rect(ax, 1.6, .3, 5.2, 4.0, fc="#D9C5A6"); rect(ax, 2.0, .7, 4.4, 3.6, fc="white"); rect(ax, 2.7, 1.1, 3.0, 3.2, fc="#C98B5B"); rect(ax, 2.85, 1.25, 2.7, 3.05, fc="white", ec="none"); rect(ax, 2.85, 1.25, 2.7, 1.9, fc=WATER, ec="none"); L(ax, (2.85, 3.15), (5.55, 3.15), c=BLUE, lw=1.4); rect(ax, 1.4, 4.3, 5.6, .35, fc="#8A6D3B"); [rect(ax, a, .7, .7 if a < 3 else .7, .25, fc="#8A6D3B") for a in (2.9, 4.8)]
    L(ax, (3.6, 1.8), (3.6, 5.8), c=RED, lw=4); circ(ax, (3.6, 1.8), .13, fc=RED); L(ax, (4.8, 5.8), (4.8, 1.9), lw=2.4); ell(ax, (4.8, 1.85), .9, .25); circ(ax, (4.0, 1.55), .24, fc=GREY); 
    for s, p, q in (("thermometer", (1.7, 5.7), (3.5, 5.4)), ("stirrer", (6.4, 5.7), (4.9, 5.4)), ("insulating lid", (8.8, 4.9), (7.0, 4.5)), ("insulating jacket", (9.0, 1.6), (6.65, 1.6)), ("copper vessel", (8.9, 3.4), (5.65, 3.0)), ("water", (8.3, 2.5), (5.2, 2.4)), ("air gap", (.3, 2.6), (2.3, 2.4)), ("hot sample A", (.0, .9), (3.8, 1.5)), ): T(ax, *p, s, fs=10.5); d = .15 if q[0] > p[0] else -.15; L(ax, (p[0] + d * (len(s) * .72 + 1), p[1]), q, c=GREY, lw=1)
    return save(fig, path)


def heating(path):
    fig, ax = canvas(W, None, (-1.6, 13.4), (-1.3, 5.9)); axes(ax, (0, 0), 12.6, 5.3, "heat supplied (time)", ""); T(ax, -.6, 5.5, "T (°C)", fs=11); P = [(0.3, .3), (1.4, 1.2), (3.6, 1.2), (6.2, 3.6), (10.4, 3.6), (11.6, 4.9)]; L(ax, *P[:2], c=BLUE, lw=3); L(ax, *P[1:3], c=RED, lw=3); L(ax, *P[2:4], c=BLUE, lw=3); L(ax, *P[3:5], c=RED, lw=3); L(ax, *P[4:], c=BLUE, lw=3); L(ax, (0, 1.2), (1.4, 1.2), ls=":", c=GREY); L(ax, (0, 3.6), (6.2, 3.6), ls=":", c=GREY); T(ax, -.35, 1.2, "0"); T(ax, -.55, 3.6, "100"); T(ax, 1.4, .1 + .3, "ice", BLUE, 10.5); T(ax, 2.5, 1.65, "melting", RED, 10.5); T(ax, 5.7, 2.3, "water", BLUE, 10.5); T(ax, 8.3, 4.05, "boiling", RED, 10.5); T(ax, 11.75, 4.2, "steam", BLUE, 10.5)
    for p, l, d in ((P[1], "A", (-.1, .3)), (P[2], "B", (.15, -.35)), (P[3], "C", (0, .35)), (P[4], "D", (.15, -.35))): dot(ax, p); T(ax, p[0] + d[0], p[1] + d[1], l)
    for a, b, s in ((1.4, 3.6, r"$L_f$ = 3.33 × $10^5$ J/kg"), (6.2, 10.4, r"$L_v$ = 22.6 × $10^5$ J/kg")): dim(ax, (a, -.75), (b, -.75), ""); T(ax, (a + b) / 2, -1.1, s, fs=10)
    return save(fig, path)


def boil(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 5.3))
    c = (2.9, 1.9); circ(ax, c, 1.0, fc="white"); t = np.radians(np.linspace(180 + 10, 350, 50)); poly(ax, [(c[0] + 1.0 * np.cos(a), c[1] + 1.0 * np.sin(a)) for a in t], fc=WATER, ec="none"); poly(ax, [(2.65, 2.84), (3.15, 2.84), (3.15, 3.7), (2.65, 3.7)], fc="white"); L(ax, (2.68, 2.85), (3.12, 2.85), c="white", lw=3); rect(ax, 2.58, 3.6, .64, .3, fc="#B07B4A"); L(ax, (2.8, 1.8), (2.8, 5.0), c=RED, lw=3); L(ax, (3.05, 2.9), (3.05, 4.4), (4.3, 4.4), lw=2.4, c=GREY); T(ax, 4.95, 4.4, "steam", fs=10.5); T(ax, 1.55, 4.8, "thermometer", fs=10.5); [circ(ax, p, .07, fc="white") for p in ((2.5, 1.4), (3.1, 1.3), (3.3, 1.6), (2.6, 1.65), (3.0, 1.55))]; flame(ax, 2.9, .05, .75); L(ax, (1.9, .85), (3.9, .85), lw=2.4); T(ax, 2.9, -.65, "(a) Boils at 100 °C at 1 atm", fs=10.5)
    c = (8.6, 2.5); circ(ax, c, 1.0, fc="white"); poly(ax, [(c[0] + 1.0 * np.cos(a), c[1] + 1.0 * np.sin(a)) for a in t], fc=WATER, ec="none"); poly(ax, [(8.35, 1.56), (8.85, 1.56), (8.85, .8), (8.35, .8)], fc=WATER); L(ax, (8.39, 1.56), (8.81, 1.56), c=WATER, lw=4); rect(ax, 8.28, .55, .64, .3, fc="#B07B4A"); circ(ax, c, 1.0, fc="none"); L(ax, (8.39, 1.53), (8.81, 1.53), c=WATER, lw=5); [circ(ax, p, .07, fc="white", z=9) for p in ((8.3, 1.9), (8.8, 2.0), (9.0, 2.2), (8.4, 2.15), (8.7, 2.25))]
    for dx in (-.55, -.2, .2, .55): V(ax, (8.6 + dx, 4.7), (8.6 + dx, 3.75), BLUE, 2)
    T(ax, 10.6, 4.4, "ice-cold water", BLUE, 10.5); T(ax, 10.75, 2.9, "low vapour\npressure", fs=10.5); L(ax, (9.8, 2.95), (9.0, 2.95), c=GREY, lw=1); T(ax, 8.6, -.65, "(b) Boils again at about 80 °C", fs=10.5); L(ax, (9.7, .3), (7.5, .3), lw=2.4); L(ax, (8.0, .3), (8.3, .7), lw=1.6); L(ax, (9.2, .3), (8.9, .7), lw=1.6); return save(fig, path)


def phase(path):
    fig, ax = canvas(W, None, (0, 15), (-1.7, 5.4))
    for x0, name, C, Pc, yt, yy, tt, sl in ((1.5, "(a) Water", (1.5, 1.0), (5.0, 4.2), [(4.2, "218"), (2.4, "1"), (1.0, "0.006")], None, [("0.01", 1.5), ("100", 3.6), ("374", 5.0)], -.5), (9.0, "(b) Carbon dioxide", (1.9, 1.7), (5.0, 4.2), [(4.2, "73"), (1.7, "5.11"), (.75, "1")], None, [("–78.5", 1.0), ("–56.6", 1.95), ("31.1", 5.0)], .6)):
        V(ax, (x0, 0), (x0 + 5.7, 0), INK, 1.8); V(ax, (x0, 0), (x0, 5.0), INK, 1.8); T(ax, x0 - .05, 5.25, "P (atm)", fs=10.5); T(ax, x0 + 5.0, -.8, "T (°C)", fs=10.5)
        o = np.array([x0, 0]); xs = np.linspace(.3, C[0], 40); sv = pchip([.3, 1.0, C[0]], [.12, .75 if sl > 0 else .5, C[1]]); curve(ax, x0 + xs, sv(xs), PURPLE, 2.6); xl = np.linspace(C[0], Pc[0], 60); lv = pchip([C[0], 3.6, Pc[0]], [C[1], 2.4 if sl < 0 else 2.75, Pc[1]]); curve(ax, x0 + xl, lv(xl), RED, 2.6); L(ax, o + C, o + C + (sl, 4.7 - C[1]), c=BLUE, lw=2.6); dot(ax, o + C, o + Pc); T(ax, *(o + C + (.35 if sl < 0 else .4, -.3)), "C"); T(ax, *(o + Pc + (.2, .4)), "critical point", fs=10)
        T(ax, x0 + (.55 if sl < 0 else .95), 3.0, "solid", fs=10.5); T(ax, x0 + (2.35 if sl < 0 else 3.25), 3.6 if sl < 0 else 3.9, "liquid", fs=10.5); T(ax, x0 + (4.3 if sl < 0 else 3.9), 1.2, "vapour", fs=10.5); T(ax, *(o + C + (sl * .85 + .35 * np.sign(sl) if sl > 0 else sl * .9 + .5, 3.2 if sl > 0 else 3.35)), "l–s", BLUE, 10.5); T(ax, x0 + 4.05 + .35, 2.65 if sl < 0 else 2.75, "l–v", RED, 10.5); T(ax, x0 + (.55 if sl < 0 else 1.25), .72 if sl < 0 else .5, "s–v", PURPLE, 10.5)
        for y, s in yt: T(ax, x0 - .5 - .1 * (len(s) > 3), y, s, fs=10); xx = {4.2: Pc[0], C[1]: C[0], 2.4: 3.6, .75: 1.0}[y]; L(ax, (x0, y), (x0 + xx, y), ls=":", c=GREY, lw=1.2)
        for s, x in tt: T(ax, x0 + x, -.35, s, fs=10); L(ax, (x0 + x, 0), (x0 + x, {5.0: 4.2, 1.5: 1.0, 1.95: 1.7, 3.6: 2.4, 1.0: .75}[x]), ls=":", c=GREY, lw=1.2)
        T(ax, x0 + 2.6, -1.35, name, fs=10.5)
    return save(fig, path)


def conduct(path):
    fig, ax = canvas(W, None, (0, 14), (-1.1, 4.6)); rod(ax, 1.2, 3.0, 3.6, .38, fc="#F6D9C8"); flame(ax, .85, 2.35, .7); T(ax, .75, 3.6, r"$T_1$", RED, 13); T(ax, 5.25, 3.0, r"$T_2$", BLUE, 13); [V(ax, (a, 3.0), (a + .7, 3.0), RED, 2) for a in (1.7, 2.7, 3.7)]; dim(ax, (1.2, 3.75), (4.8, 3.75), "x"); V(ax, (1.0, .2), (1.0, 2.0), INK, 1.6); V(ax, (1.0, .2), (5.3, .2), INK, 1.6); L(ax, (1.2, 1.7), (4.8, .6), c=RED, lw=2.6); T(ax, .7, 1.9, "T", fs=11); T(ax, 5.0, -.1, "distance", fs=10); T(ax, 3.9, 1.5, "steady state", RED, 10.5); T(ax, 3, -.75, "(a) Metal bar in steady state", fs=10.5)
    f, g = cube(ax, 7.8, .5, 2.2, d=.55, fc="#FBEFE8"); V(ax, (6.6, 1.6), (7.75, 1.6), RED, 2.8); V(ax, (10.7, 1.9), (11.7, 1.9), RED, 2.8); T(ax, 7.05, 1.95, "Q", RED); T(ax, 11.75, 2.3, "Q", RED); T(ax, 7.35, 3.1, r"$T_1$", RED, 13); T(ax, 11.4, 3.1, r"$T_2$", BLUE, 13); T(ax, 10.6, 1.35, "A"); dim(ax, (7.8, .1), (10.0, .1), "x"); L(ax, (7.45, 2.8), (7.9, 2.4), lw=1, c=GREY); L(ax, (11.1, 2.9), (10.7, 2.6), lw=1, c=GREY); T(ax, 9.2, -.75, "(b) Cube: heat flows from face 1 to face 2", fs=10.5); return save(fig, path)


def convect(path):
    fig, ax = canvas(W, None, (0, 15), (-1.2, 4.6)); rect(ax, .8, .9, 2.8, 2.5, fc=WATER); L(ax, (.8, 3.4), (.8, 3.9), lw=2.2); L(ax, (3.6, 3.4), (3.6, 3.9), lw=2.2); flame(ax, 2.2, .05, .8)
    for a, b, c in (((2.05, 1.1), (2.05, 3.0), RED), ((1.95, 3.15), (1.15, 3.0), RED), ((1.1, 2.8), (1.1, 1.3), BLUE), ((1.2, 1.1), (1.9, 1.05), BLUE), ((2.35, 1.1), (2.35, 3.0), RED), ((2.45, 3.15), (3.25, 3.0), RED), ((3.3, 2.8), (3.3, 1.3), BLUE), ((3.2, 1.1), (2.5, 1.05), BLUE)): V(ax, a, b, c, 2.2)
    T(ax, 2.2, -.8, "(a) Convection currents", fs=10.5)
    for x0, s, up in ((5.0, "(b) Day: sea breeze", True), (10.2, "(c) Night: land breeze", False)):
        rect(ax, x0, .2, 2.2, .8, fc=WATER, ec="none"); rect(ax, x0 + 2.2, .2, 2.2, 1.0, fc="#D9C5A6", ec="none"); T(ax, x0 + 1.1, .6, "sea", fs=10.5); T(ax, x0 + 3.3, .65, "land", fs=10.5); hot, cold = (x0 + 3.5, x0 + .9) if up else (x0 + .9, x0 + 3.5); V(ax, (hot, 1.4), (hot, 3.0), RED, 2.4); V(ax, (hot, 3.2), (cold, 3.2), RED, 2.2); V(ax, (cold, 3.0), (cold, 1.5), BLUE, 2.4); V(ax, (cold, 1.45), (hot, 1.45), BLUE, 2.8); T(ax, x0 + 2.2, 1.8, "breeze", BLUE, 10.5); T(ax, x0 + 2.2, 3.55, "warm air", RED, 10); T(ax, x0 + 2.2, -.8, s, fs=10.5)
        if up: circ(ax, (x0 + 4.2, 4.15), .28, fc="#FFD54A")
        else: circ(ax, (x0 + 4.2, 4.15), .26, fc="#EEE")
    return save(fig, path)


def cooling(path):
    fig, ax = canvas(W, None, (0, 13), (-1.4, 4.5)); V(ax, (1, 0), (6, 0), INK, 1.8); V(ax, (1, 0), (1, 4.2), INK, 1.8); T(ax, .6, 4.1, "T"); T(ax, 6.05, -.35, "t"); x = np.linspace(0, 4.6, 100); f = lambda x: .8 + 2.9 * np.exp(-.6 * x); curve(ax, 1 + x, f(x), RED, 2.8); L(ax, (1, .8), (5.8, .8), ls="--", c=GREY); T(ax, .6, .8, r"$T_0$", fs=13); a = 1.3; m = -.6 * 2.9 * np.exp(-.6 * a); L(ax, (1 + a - 1.1, f(a) - 1.1 * m), (1 + a + 1.4, f(a) + 1.4 * m), c=BLUE, lw=2); dot(ax, (1 + a, f(a))); T(ax, 1 + a + .3, f(a) + .2, "A"); T(ax, 4.2, 2.9, "slope of tangent\n= dT/dt", BLUE, 10.5); T(ax, 3.4, -.95, "(a) Cooling curve", fs=10.5)
    V(ax, (8, 0), (12.4, 0), INK, 1.8); V(ax, (8, 0), (8, 4.2), INK, 1.8); L(ax, (8, 0), (11.6, 3.4), c=RED, lw=2.8); T(ax, 7.75, -.3, "O"); T(ax, 8.1, 4.4, "dT/dt"); T(ax, 12.0, -.4, r"(T – $T_0$)", fs=11.5); T(ax, 9.4, 2.4, "slope C", RED, 10.5); T(ax, 10.0, -.95, "(b) Rate ∝ temperature difference", fs=10.5); return save(fig, path)


ALL = dict(zeroth=zeroth, tftc=tftc, gases=gases, scales=scales, expand=expand, gammaT=gammaT, calorimeter=calorimeter, heating=heating, boil=boil, phase=phase, conduct=conduct, convect=convect, cooling=cooling)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
