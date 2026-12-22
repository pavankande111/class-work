"""Diagrams for Notes - Physics XII, Ch 16 Semiconductor Devices."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
from np12_10_figs import arr
from np12_14_figs import wavy
W = 7.2; PC = "#CFE0F5"; NC = "#F6CFC9"
def wv(ax, x0, y0, w, a, f, c=RED, lw=2, n=400): t = np.linspace(0, 1, n); ax.plot(x0 + w * t, y0 + a * f(t), color=c, lw=lw, zorder=4)
hw = lambda k: (lambda t: np.maximum(np.sin(2 * np.pi * k * t), 0)); fw = lambda k: (lambda t: np.abs(np.sin(2 * np.pi * k * t))); sn = lambda k: (lambda t: np.sin(2 * np.pi * k * t))
def ax0(ax, x, y, w, up, dn=0, yl=None, xl="time", fs=9.5):
    V(ax, (x, y), (x + w, y), INK, 1.3, ms=9); V(ax, (x, y - dn), (x, y + up), INK, 1.3, ms=9); yl and T(ax, x - .15, y + up / 2 if not dn else y, yl, fs=fs, ha="right"); xl and T(ax, x + w, y - .28, xl, fs=fs)
def trans(ax, x, y, h=2.0, ct=False):
    """primary at x, secondary at x+.8, spanning y..y+h"""
    inductor(ax, (x, y + h), (x, y), None, n=5, size=h * .75); inductor(ax, (x + .8, y), (x + .8, y + h), None, n=5, size=h * .75); [L(ax, (x + k, y + .15 * h), (x + k, y + .85 * h), lw=1.5) for k in (.36, .44)]
def bjt(ax, x, y, t="npn", s=1.0, circle=True, lab=True):
    """base lead from the left; returns B, C, E lead ends"""
    P = lambda a, b: (x + a * s, y + b * s); circle and circ(ax, P(.12, 0), .55 * s, fc="white", lw=1.5, z=2); L(ax, P(-.9, 0), P(-.1, 0), lw=1.7, z=4); L(ax, P(-.1, -.3), P(-.1, .3), lw=3.2, z=4); L(ax, P(-.1, .12), P(.35, .42), P(.35, 1.0), lw=1.7, z=4); a, b = np.array(P(-.1, -.12)), np.array(P(.35, -.42)); L(ax, a, b, P(.35, -1.0), lw=1.7, z=4); d = b - a
    V(ax, *((a + .1 * d, b) if t == "npn" else (b, a + .12 * d)), RED, 1.7, ms=12, z=5); return P(-.9, 0), P(.35, 1.0), P(.35, -1.0)


def blockd(path):
    fig, ax = canvas(W, None, (-1.6, 15.4), (-2.4, 2.0)); xs = (1.6, 4.9, 8.2, 11.5)
    for x, s, c in zip(xs, ("transformer", "diode\nrectifier", "filter", "voltage\nregulator"), (LB, LY, LG, LP)): block(ax, x, 1.0, 2.1, 1.2, s, c, 10)
    T(ax, -.7, 1.0, "AC mains\n230 V\n50 Hz", fs=9.5); V(ax, (0, 1), (.5, 1), INK, 1.6); [V(ax, (x + 1.08, 1), (x + 2.2, 1), INK, 1.6) for x in xs[:3]]; V(ax, (12.6, 1), (13.7, 1), INK, 1.6); T(ax, 14.4, 1, "load", fs=10.5)
    for x, f, s in ((2.6, sn(2), "(a) AC"), (5.9, fw(1), "(b) pulsating DC"), (9.2, lambda t: 1 - .22 * np.mod(4 * t, 1), "(c) DC with ripple"), (12.5, lambda t: .9 + 0 * t, "(d) steady DC")): L(ax, (x, -.9), (x + 1.7, -.9), c=GREY, lw=1); wv(ax, x, -.9, 1.6, .6, f); T(ax, x + .85, -2.0, s, fs=9.5)
    return save(fig, path)


def half(path):
    fig, ax = canvas(5.4, None, (-1.5, 8.6), (-.8, 3.4)); ac(ax, (0, 0), (0, 2.4), "AC", off=.6); L(ax, (0, 2.4), (1.4, 2.4), lw=1.6); L(ax, (0, 0), (1.4, 0), lw=1.6); trans(ax, 1.4, 0, 2.4); T(ax, 2.2, 2.75, "A", RED, 12); T(ax, 2.2, -.4, "B", RED, 12); diode(ax, (2.2, 2.4), (6.0, 2.4), "diode D", h=.22); resistor(ax, (6.0, 2.4), (6.0, 0), None); T(ax, 5.45, 1.2, r"$R_L$", fs=13); L(ax, (6, 0), (2.2, 0), lw=1.6); [L(ax, (6, y), (7.2, y), lw=1.6) for y in (0, 2.4)]; dim(ax, (7.0, 0), (7.0, 2.4), None); T(ax, 7.75, 1.2, r"$V_{out}$", fs=13); T(ax, 6.35, 2.05, "+", RED, 12); T(ax, 6.35, .35, "–", BLUE, 13); arr(ax, (6, 2.4), (4.6, 2.4), None) if 0 else V(ax, (4.8, 2.05), (5.5, 2.05), GREEN, 1.8); T(ax, 5.15, 1.75, "I", GREEN, 11); return save(fig, path)


def halfw(path):
    fig, ax = canvas(5.8, None, (-2.2, 8.6), (-3.2, 1.8)); ax0(ax, 0, 0, 8.2, 1.4, 1.2, "input"); wv(ax, 0, 0, 7.5, 1, sn(2.5)); ax0(ax, 0, -2.8, 8.2, 1.3, 0, "output"); wv(ax, 0, -2.8, 7.5, 1, hw(2.5), BLUE); [L(ax, (1.5 * k, 1), (1.5 * k, -2.8), ls="--", lw=.9, c=GREY) for k in range(1, 6)]; [T(ax, 1.5 * k + .75, -1.5, s, GREEN if s == "D on" else GREY, 9.5) for k, s in enumerate(("D on", "D off", "D on", "D off", "D on"))]; return save(fig, path)


def full(path):
    fig, ax = canvas(6.0, None, (-1.5, 9.4), (-1.0, 4.0)); ac(ax, (0, 0), (0, 3), "AC", off=.6); L(ax, (0, 3), (1.4, 3), lw=1.6); L(ax, (0, 0), (1.4, 0), lw=1.6); trans(ax, 1.4, 0, 3.0); T(ax, 2.2, 3.35, "A", RED, 12); T(ax, 2.2, -.4, "B", RED, 12); diode(ax, (2.2, 3), (5.6, 3), r"$D_1$", h=.22, fs=13); diode(ax, (2.2, 0), (5.6, 0), r"$D_2$", h=.22, fs=13); L(ax, (5.6, 0), (5.6, 3), lw=1.6); dot(ax, (5.6, 3), r=5); T(ax, 5.6, 3.35, "P", RED, 12); L(ax, (5.6, 3), (7.4, 3), lw=1.6); resistor(ax, (7.4, 3), (7.4, 1.5), None); T(ax, 7.95, 2.25, r"$R_L$", fs=13); T(ax, 7.4, 3.35, "Q", RED, 12); L(ax, (7.4, 1.5), (5.75, 1.5), lw=1.6); t = np.linspace(0, np.pi, 20); L(ax, *[(5.6 + .15 * np.cos(a), 1.5 + .15 * np.sin(a)) for a in t], lw=1.6); L(ax, (5.45, 1.5), (2.2, 1.5), lw=1.6); dot(ax, (2.2, 1.5), r=5); T(ax, 2.75, 1.8, "C (centre tap)", fs=9.5, ha="left"); T(ax, 7.4, 1.15, "R", RED, 12); V(ax, (6.0, 2.7), (6.9, 2.7), GREEN, 1.8); T(ax, 6.45, 2.4, "I", GREEN, 11); T(ax, 7.75, 2.85, "+", RED, 12); L(ax, (4.6, 1.5), (4.6, 1.15), lw=1.6); ground(ax, (4.6, 1.15)); return save(fig, path)


def fullw(path):
    fig, ax = canvas(6.0, None, (-2.6, 8.6), (-6.0, 1.7))
    for y, f, s, c in ((0, sn(2.5), "input", RED), (-2.1, hw(2.5), r"$D_1$ conducts", BLUE), (-3.9, lambda t: np.maximum(-np.sin(5 * np.pi * t), 0), r"$D_2$ conducts", GREEN), (-5.6, fw(2.5), "total output", PURPLE)): ax0(ax, 0, y, 8.2, 1.35, 1.1 if y == 0 else 0, s, "time" if y in (-5.6,) else None); wv(ax, 0, y, 7.5, 1, f, c)
    [L(ax, (1.5 * k, 1), (1.5 * k, -5.6), ls="--", lw=.8, c=GREY) for k in range(1, 6)]; return save(fig, path)


def ripple(path):
    fig, ax = canvas(4.6, None, (-1.0, 7.4), (-.8, 3.8)); ax0(ax, 0, 0, 6.8, 3.4, 0, None); T(ax, .1, 3.6, "voltage", fs=10); wv(ax, 0, 2.2, 5.6, .45, sn(4)); L(ax, (0, 2.2), (5.8, 2.2), ls="--", lw=1.2); dim(ax, (1.0, 0), (1.0, 2.2), None); T(ax, 1.55, 1.0, r"$V_{DC}$", fs=13); [L(ax, (5.3, y), (6.2, y), lw=.9, c=GREY) for y in (1.75, 2.65)]; dim(ax, (6.05, 1.75), (6.05, 2.65), None); T(ax, 6.7, 2.2, "ripple", RED, 10.5); return save(fig, path)


def filt(path):
    fig, ax = canvas(4.8, None, (-1.8, 7.4), (-.6, 3.0)); rect(ax, 0, -.2, 1.9, 2.8, fc=LY); T(ax, .95, 1.2, "rectifier", fs=11, rot=90); [L(ax, (-.9, y), (0, y), lw=1.6) for y in (.1, 2.3)]; T(ax, -1.3, 1.2, "AC", fs=11.5); [L(ax, (1.9, y), (6.4, y), lw=1.6) for y in (.1, 2.3)]; capacitor(ax, (3.6, 2.3), (3.6, .1), None); T(ax, 3.0, 1.2, "C", fs=13); T(ax, 3.95, 1.5, "+", RED, 11); resistor(ax, (5.4, 2.3), (5.4, .1), None); T(ax, 5.95, 1.2, r"$R_L$", fs=13); T(ax, 6.9, 1.2, "DC", fs=11.5); T(ax, 3.6, 2.65, "X", fs=11); T(ax, 3.6, -.3, "Y", fs=11); return save(fig, path)


def filtw(path):
    fig, ax = canvas(5.0, None, (-1.2, 8.0), (-.8, 3.4)); ax0(ax, 0, 0, 7.6, 3.0, 0, None); T(ax, .1, 3.2, "V", fs=11); wv(ax, 0, 0, 6.6, 2.3, fw(2), GREY, 1.4); t = np.linspace(0, 4, 2000); v = np.abs(np.sin(np.pi * t)); o = np.zeros_like(v); 
    for i in range(1, len(t)): o[i] = max(v[i], o[i - 1] * np.exp(-(t[i] - t[i - 1]) / 2.6))
    ax.plot(t * 1.65, 2.3 * o, color=RED, lw=2.4, zorder=5); T(ax, -.5, 2.3, r"$V_P$", fs=13); L(ax, (0, 2.3), (6.6, 2.3), ls=":", lw=1); T(ax, .85, 2.6, "A", fs=11); k = np.argmax(np.diff(o[(t > .55)]) > 0); q = np.where(t > .55)[0][0] + k; T(ax, t[q] * 1.65, 2.3 * o[q] - .3, "B", fs=11); T(ax, 2.5, 2.6, "C", fs=11); T(ax, 3.6, -.45, "dashed grey: without capacitor" if 0 else "grey: without capacitor;  red: with capacitor", fs=9.5); return save(fig, path)


def zener(path):
    fig, ax = canvas(6.0, None, (-5.6, 5.0), (-4.2, 3.6)); V(ax, (-5.2, 0), (4.4, 0), INK, 1.5); V(ax, (0, -3.9), (0, 3.2), INK, 1.5); x = np.linspace(0, 2.05, 100); ax.plot(x, .012 * (np.exp(2.7 * x) - 1), color=RED, lw=2.6); ax.plot([0, -3.4], [0, -.15], color=RED, lw=2.6); s = np.linspace(0, 1, 60); ax.plot(-3.4 - .28 * (1 - np.exp(-5 * s)), -.15 - 3.4 * s**1.25, color=RED, lw=2.6)
    T(ax, 1.0, 3.3, r"$I_F$ (mA)", fs=12); T(ax, 4.4, -.4, r"$V_F$", fs=13); T(ax, -5.2, .4, r"$V_R$", fs=13); T(ax, .95, -3.8, r"$I_R$ (mA)", fs=12); L(ax, (-3.65, .0), (-3.65, .5), ls="--", lw=1); T(ax, -3.5, .75, r"$V_Z$", BLUE, 14); T(ax, 1.8, -.4, "0.3 – 0.7 V", fs=9.5)
    for y, n in ((-.55, r"$I_{Z(min)}$"), (-3.3, r"$I_{Z(max)}$")): L(ax, (-3.6, y), (0, y), ls="--", lw=1, c=GREY); T(ax, .75, y, n, BLUE, 12)
    T(ax, -1.7, -1.9, "Zener\nbreakdown\nregion", GREEN, 10); T(ax, 3.3, 1.8, "forward bias:\nordinary diode", fs=9.5); diode(ax, (-4.9, 2.4), (-2.6, 2.4), None, h=.25, zener=True); T(ax, -4.9, 2.05, "anode", fs=9.5); T(ax, -2.5, 2.05, "cathode", fs=9.5); T(ax, -3.75, 3.1, "symbol", fs=10); return save(fig, path)


def zreg(path):
    fig, ax = canvas(6.0, None, (-1.6, 9.2), (-.7, 3.6)); L(ax, (0, 0), (7.8, 0), lw=1.6); [circ(ax, (0, y), .07, fc="white", z=5) for y in (0, 2.6)]; dim(ax, (-.1, .15), (-.1, 2.45), None); T(ax, -.9, 1.3, "unregulated\n" + r"$V_{in}$", fs=10.5); T(ax, .3, 2.95, "+", RED, 12); T(ax, .3, .3, "–", BLUE, 13); resistor(ax, (0, 2.6), (3.6, 2.6), r"$R_S$", fs=13, off=.42); T(ax, 1.8, 2.15, r"$V_S$", fs=12); L(ax, (3.6, 2.6), (7.8, 2.6), lw=1.6); diode(ax, (4.0, 0), (4.0, 2.6), None, h=.24, zener=True); T(ax, 3.35, 1.3, r"$V_Z$", fs=13); V(ax, (4.5, 2.2), (4.5, 1.6), GREEN, 1.8); T(ax, 4.85, 1.9, r"$I_Z$", GREEN, 12); resistor(ax, (6.4, 2.6), (6.4, 0), None); T(ax, 5.85, 1.0, r"$R_L$", fs=13); V(ax, (6.8, 2.2), (6.8, 1.6), GREEN, 1.8); T(ax, 7.15, 1.9, r"$I_L$", GREEN, 12); V(ax, (2.8, 2.95), (3.4, 2.95), GREEN, 1.8); T(ax, 3.1, 3.25, r"$I_S$", GREEN, 12); dim(ax, (7.7, .1), (7.7, 2.5), None); T(ax, 8.5, 1.3, "regulated\n" + r"$V_0=V_Z$", fs=10.5); [dot(ax, p, r=5) for p in ((4, 0), (4, 2.6), (6.4, 0), (6.4, 2.6))]; return save(fig, path)


def light(ax, x, y, n=3, dx=.45, dy=-1.0, sx=.4): [V(ax, (x + i * dx - sx, y - dy), (x + i * dx, y), ORANGE, 1.6, ms=10) for i in range(n)]
def photod(path):
    fig, ax = canvas(W, None, (-.8, 13.6), (-2.0, 3.0)); diode(ax, (0, .4), (2.8, .4), None, h=.3); [V(ax, (1.0 + .35 * i, 1.7), (1.25 + .35 * i, .95), ORANGE, 1.6, ms=10) for i in range(2)]; T(ax, 0, .05, "anode", fs=9.5); T(ax, 2.7, .05, "cathode", fs=9.5); T(ax, 1.4, -1.7, "(a) symbol", fs=10); o = 5.2; rect(ax, o, 0, 2.6, 1.4, fc=PC); rect(ax, o + 4.0, 0, 2.6, 1.4, fc=NC); rect(ax, o + 2.6, 0, 1.4, 1.4, fc="#FFF9E3"); T(ax, o + .9, 1.15, "p", fs=12); T(ax, o + 5.8, 1.15, "n", fs=12); light(ax, o + 2.9, 1.45, 3); T(ax, o + 4.7, 2.3, "light", ORANGE, 10.5)
    circ(ax, (o + 3.2, .9), .13, fc=BLUE); circ(ax, (o + 3.2, .45), .13, fc="white", ec=RED); V(ax, (o + 3.4, .9), (o + 4.5, .9), BLUE, 1.5, ms=9); V(ax, (o + 3.0, .45), (o + 2.0, .45), RED, 1.5, ms=9); T(ax, o + 4.95, .7, "electron", BLUE, 9.5); T(ax, o + 1.2, .45, "hole", RED, 9.5); T(ax, o + 3.3, -.3, "depletion region", fs=9.5); L(ax, (o, .7), (o - .6, .7), (o - .6, -1.0), lw=1.6); L(ax, (o + 6.6, .7), (o + 7.2, .7), (o + 7.2, -1.0), lw=1.6); cell(ax, (o + 7.2, -1.0), (o - .6, -1.0), None, n=2); T(ax, o + 3.3, -1.7, "(b) reverse biased and illuminated", fs=10); return save(fig, path)


def pdiv(path):
    fig, ax = canvas(W, None, (-5.4, 8.2), (-4.2, 2.8)); V(ax, (-5.0, 0), (2.4, 0), INK, 1.4); V(ax, (0, -3.8), (0, 2.2), INK, 1.4); x = np.linspace(-4.6, 1.75, 400)
    for k, s, c in ((.12, "dark current", GREY), (.95, "", RED), (1.8, "", RED), (2.65, "", RED)): y = .02 * (np.exp(2.7 * x) - 1) - k * (1 - np.exp(np.minimum(3 * (x - 2.2), 0)) * 0); m = y < 1.7; ax.plot(x[m], y[m], color=c, lw=2.1)
    T(ax, -3.9, .3, "reverse bias V", fs=9.5); T(ax, 2.6, -.35, "+V", fs=10); T(ax, .5, 2.5, "I (µA)", fs=10); T(ax, -3.4, -.4, "dark current", GREY, 9.5); V(ax, (-4.9, -.9), (-4.9, -2.7), ORANGE, 1.7); T(ax, -3.2, -3.3, "more light, more reverse current", ORANGE, 9.5)
    o = 4.2; V(ax, (o, -2.6), (o + 3.6, -2.6), INK, 1.4); V(ax, (o, -2.6), (o, 1.6), INK, 1.4); T(ax, o + 1.8, -3.1, "light intensity", fs=9.5); T(ax, o + .2, 1.9, r"$I_R$ (µA)", fs=11); X = np.linspace(0, 3.3, 100); ax.plot(o + X, -2.2 + 3.0 * (X / 2.0) / (1 + (X / 2.0)**8)**.125, color=RED, lw=2.3); T(ax, o - .4, -2.2, r"$I_D$", fs=12); T(ax, o - .4, .8, r"$I_S$", fs=12); L(ax, (o, .8), (o + 2.6, .8), ls=":", lw=1); T(ax, o + 2.4, 1.15, "saturation", fs=9.5); return save(fig, path)


def solar(path):
    fig, ax = canvas(5.8, None, (-2.6, 9.0), (-1.4, 4.2)); rect(ax, 0, 0, 5.4, .2, fc=GREY); rect(ax, 0, .2, 5.4, 1.1, fc=PC); rect(ax, 0, 1.3, 5.4, .5, fc="#FFF9E3"); rect(ax, 0, 1.8, 5.4, .4, fc=NC); rect(ax, 0, 2.2, 5.4, .12, fc="#6FA8DC"); [rect(ax, x, 2.32, .55, .25, fc=GREY) for x in (.2, 2.4, 4.6)]; [V(ax, (x + .6, 3.9), (x, 2.45), ORANGE, 1.7) for x in (1.2, 1.7, 3.4, 3.9)]; T(ax, 5.2, 3.8, "sunlight", ORANGE, 10.5)
    for y, s, h_ in ((2.75, "front contact", 2.45), (2.25, "antireflection coating", 2.26), (1.8, "n-region (thin)", 2.0), (1.35, "depletion region", 1.55), (.8, "p-region (thick)", .8), (.1, "rear contact", .1)): T(ax, 6.0, y, s, fs=9.5, ha="left"); L(ax, (5.95, y), (5.4 if h_ < 2.4 else 5.15, h_), lw=.8, c=GREY)
    circ(ax, (2.3, 1.55), .13, fc=BLUE); V(ax, (2.3, 1.68), (2.3, 2.12), BLUE, 1.6, ms=9); circ(ax, (2.8, 1.55), .13, fc="white", ec=RED); V(ax, (2.8, 1.42), (2.8, .6), RED, 1.6, ms=9); T(ax, 1.45, 1.55, "electron", BLUE, 9.5); T(ax, 3.4, .75, "hole", RED, 9.5); L(ax, (.2, 2.45), (-1.4, 2.45), (-1.4, 1.9), lw=1.6); L(ax, (0, .1), (-1.4, .1), (-1.4, .6), lw=1.6); resistor(ax, (-1.4, 1.9), (-1.4, .6), None); T(ax, -2.0, 1.25, r"$R_L$", fs=13); T(ax, -.5, 2.7, "–", BLUE, 14); T(ax, -.5, -.2, "+", RED, 13); return save(fig, path)


def solariv(path):
    fig, ax = canvas(5.0, None, (-1.6, 7.8), (-1.0, 4.4)); ax0(ax, 0, 0, 6.8, 4.0, 0, None, "V", 11); T(ax, 0, 4.2, "I", fs=11); a = .55; V0 = 5.6; f = lambda v: 3.2 * (1 - (np.exp(v / a) - 1) / (np.exp(V0 / a) - 1)); v = np.linspace(0, V0, 300); ax.plot(v, f(v), color=RED, lw=2.6); k = np.argmax(v * f(v)); m = (v[k], f(v[k])); rect(ax, 0, 0, *m, fc=LG, ec="none", z=0); dot(ax, m, c=GREEN, r=6); L(ax, (0, m[1]), m, (m[0], 0), ls="--", lw=1); T(ax, 6.1, 3.4, "maximum\npower point", GREEN, 10); T(ax, -.55, 3.25, r"$I_{sc}$", fs=13); T(ax, 5.7, -.4, r"$V_{oc}$", fs=13); T(ax, m[0], -.4, r"$V_{max}$", fs=12); T(ax, -.6, m[1] - .2, r"$I_{max}$", fs=12); T(ax, 2.2, 1.3, "area = power", GREEN, 10); return save(fig, path)


def ledf(path):
    fig, ax = canvas(W, None, (-.8, 14.2), (-2.3, 4.0)); diode(ax, (-.3, .6), (2.5, .6), None, h=.3); [V(ax, (1.0 + .35 * i, 1.1), (1.35 + .35 * i, 1.9), ORANGE, 1.6, ms=10) for i in range(2)]; T(ax, -.2, .2, "A", fs=11); T(ax, 2.4, .2, "K", fs=11); T(ax, 1.1, -2.0, "(a) symbol", fs=10)
    o = 4.9; t = np.linspace(0, np.pi, 40); poly(ax, [(o - .9, .4)] + [(o - .9 * np.cos(a), 1.7 + .9 * np.sin(a)) for a in t] + [(o + .9, .4)], fc="#FDE3DF"); rect(ax, o - 1.05, .2, 2.1, .25, fc="#F6CFC9"); L(ax, (o - .35, -1.4), (o - .35, 1.2), lw=2.6); L(ax, (o + .35, -1.0), (o + .35, 1.1), lw=2.6); poly(ax, [(o + .05, 1.45), (o + .2, 1.1), (o + .5, 1.1), (o + .65, 1.45)], fc=LGR); rect(ax, o + .25, 1.15, .2, .13, fc=ORANGE, z=6); L(ax, (o - .35, 1.2), (o, 1.75), (o + .33, 1.28), lw=1, c=INK); T(ax, o - .75, -1.1, "+", RED, 13); T(ax, o + .75, -.8, "–", BLUE, 14); T(ax, o + 2.0, 2.7, "epoxy lens", fs=9.5); L(ax, (o + 1.3, 2.6), (o + .6, 2.3), lw=.8, c=GREY); T(ax, o + 2.0, 1.4, "chip in a\nreflecting cup", fs=9.5); L(ax, (o + 1.1, 1.35), (o + .5, 1.22), lw=.8, c=GREY); T(ax, o, -2.0, "(b) structure", fs=10)
    o = 8.6; rect(ax, o, 0, 1.9, 1.5, fc=PC); rect(ax, o + 1.9, 0, .8, 1.5, fc="#FFF9E3"); rect(ax, o + 2.7, 0, 1.9, 1.5, fc=NC); T(ax, o + .4, 1.2, "p", fs=12); T(ax, o + 4.2, 1.2, "n", fs=12); [wavy(ax, (o + x, 1.6), (o + x, 2.8), 3, .08, c=ORANGE) for x in (1.9, 2.3, 2.7)]; T(ax, o + 2.3, 3.2, "emitted light", ORANGE, 10); circ(ax, (o + 1.0, .75), .14, fc="white", ec=RED); V(ax, (o + 1.2, .75), (o + 1.9, .75), RED, 1.5, ms=9); circ(ax, (o + 3.6, .75), .14, fc=BLUE); V(ax, (o + 3.4, .75), (o + 2.7, .75), BLUE, 1.5, ms=9); T(ax, o + .95, .3, "hole", RED, 9.5); T(ax, o + 3.65, .3, "electron", BLUE, 9.5); L(ax, (o, .75), (o - .4, .75), (o - .4, -1.0), lw=1.6); L(ax, (o + 4.6, .75), (o + 5.0, .75), (o + 5.0, -1.0), lw=1.6); cell(ax, (o - .4, -1.0), (o + 5.0, -1.0), None, n=2); T(ax, o + 2.3, -2.0, "(c) forward biased: recombination gives light", fs=10); return save(fig, path)


def lediv(path):
    fig, ax = canvas(5.0, None, (-1.2, 7.8), (-1.0, 4.4)); ax0(ax, 0, 0, 6.8, 4.0, 0, None, None); T(ax, .3, 4.2, "forward current (mA)", fs=10, ha="left"); T(ax, 5.2, -.75, "forward voltage (V)", fs=10); [(L(ax, (1.5 * k, 0), (1.5 * k, -.1), lw=1.2), T(ax, 1.5 * k, -.38, str(k), fs=10)) for k in (1, 2, 3, 4)]
    for v0, c, s in ((1.2, "#8B1A1A", "infrared"), (1.65, RED, "red"), (2.0, "#D99A00", "yellow"), (2.35, GREEN, "green"), (2.9, BLUE, "blue")): x = np.linspace(0, .62, 60); ax.plot(1.5 * (v0 + x), 3.3 * (np.exp(5 * x) - 1) / (np.exp(3.1) - 1), color=c, lw=2.1); T(ax, 1.5 * (v0 + .62), 3.55, s, c, 9.5, rot=35, ha="center") if 0 else T(ax, 1.5 * (v0 + .6) + .05, 3.75 if s in ("infrared", "yellow", "blue") else 3.45, s, c, 9)
    return save(fig, path)


def seven(path):
    fig, ax = canvas(5.6, None, (-1.2, 10.6), (-.9, 3.4)); seg = {"a": ((0, 2.8), (1.4, 2.8)), "b": ((1.4, 2.8), (1.4, 1.4)), "c": ((1.4, 1.4), (1.4, 0)), "d": ((0, 0), (1.4, 0)), "e": ((0, 0), (0, 1.4)), "f": ((0, 1.4), (0, 2.8)), "g": ((0, 1.4), (1.4, 1.4))}
    def dig(o, on, lab=False):
        for k, (p, q) in seg.items(): p, q = np.array(p, float), np.array(q, float); d = q - p; L(ax, p + .1 * d + (o, 0), q - .1 * d + (o, 0), c=RED if k in on else "#E3E3E3", lw=7)
        if lab: [T(ax, o + x, y, s.upper(), fs=10) for s, x, y in (("a", .7, 3.2), ("b", 1.8, 2.1), ("c", 1.8, .7), ("d", .7, -.4), ("e", -.4, .7), ("f", -.4, 2.1), ("g", .7, 1.0))]
    dig(0, "", True); dig(3.4, "abcdfg"); dig(6.0, "abged"); dig(8.6, "bc"); T(ax, 4.1, -.55, "9: A B C D F G", fs=9.5); T(ax, 6.8, -.55, "2: A B G E D", fs=9.5) if 0 else None; return save(fig, path)


def bjtsym(path):
    fig, ax = canvas(W, None, (-1.6, 14.4), (-2.2, 2.3))
    for o, t in ((0, "npn"), (3.4, "pnp")): bjt(ax, o, .2, t); T(ax, o - 1.15, .2, "B", fs=11); T(ax, o + .7, 1.2, "C", fs=11); T(ax, o + .7, -.8, "E", fs=11); T(ax, o, -1.5, "n-p-n" if t == "npn" else "p-n-p", fs=11)
    for o, a, b in ((6.4, "n", "p"), (10.9, "p", "n")):
        c1, c2 = (NC, PC) if a == "n" else (PC, NC); rect(ax, o, -.4, 1.1, 1.2, fc=c1); rect(ax, o + 1.1, -.4, .35, 1.2, fc=c2); rect(ax, o + 1.45, -.4, 1.6, 1.2, fc=c1); T(ax, o + .55, .2, a, fs=12); T(ax, o + 1.28, .2, b, fs=12); T(ax, o + 2.25, .2, a, fs=12); L(ax, (o - .5, .2), (o, .2), lw=1.6); L(ax, (o + 3.05, .2), (o + 3.4, .2), lw=1.6); L(ax, (o + 1.28, -.4), (o + 1.28, -.95), lw=1.6); T(ax, o + .5, 1.15, "emitter", fs=9.5); T(ax, o + 2.3, 1.15, "collector", fs=9.5); T(ax, o + 1.95, -.8, "base", fs=9.5); T(ax, o + 1.3, -1.5, f"{a}-{b}-{a}", fs=11)
    return save(fig, path)


def analogy(path):
    fig, ax = canvas(4.6, None, (-.8, 8.6), (-1.7, 1.3))
    for o, t in ((0, "n-p-n"), (4.6, "p-n-p")): m = (o + 1.6, .4); a, c = (o, .4), (o + 3.2, .4); (diode(ax, m, a), diode(ax, m, c)) if t == "n-p-n" else (diode(ax, a, m), diode(ax, c, m)); L(ax, m, (o + 1.6, -.6), lw=1.6); dot(ax, m, r=5); T(ax, o, .8, "E", fs=11); T(ax, o + 3.2, .8, "C", fs=11); T(ax, o + 1.95, -.5, "B", fs=11); T(ax, o + 1.6, -1.3, t, fs=10.5)
    return save(fig, path)


def bjtwork(path):
    fig, ax = canvas(6.4, None, (-1.8, 10.8), (-3.2, 3.2)); rect(ax, 0, 0, 3.0, 2.0, fc=NC); rect(ax, 3.0, 0, 1.0, 2.0, fc=PC); rect(ax, 4.0, 0, 4.6, 2.0, fc=NC); T(ax, 1.5, 2.35, "n emitter", fs=10); T(ax, 3.5, 2.35, "p base", fs=10); T(ax, 6.3, 2.35, "n collector", fs=10); [(circ(ax, (.5, y), .12, fc=BLUE), V(ax, (.7, y), (7.6, y), BLUE, 1.9)) for y in (1.6, 1.15, .7)]; circ(ax, (.5, .28), .12, fc=BLUE); ax.plot([.7, 3.0, 3.35, 3.5], [.28, .28, .15, -.5], color=BLUE, lw=1.5, zorder=5); V(ax, (3.5, -.4), (3.5, -.75), BLUE, 1.5, ms=9); T(ax, 6.2, .35, "about 95% reach the collector", BLUE, 9.5); T(ax, 1.9, -.45, "about 5% to base", BLUE, 9.5)
    L(ax, (0, 1), (-.9, 1), (-.9, -2.0), lw=1.6); L(ax, (3.5, 0), (3.5, -2.0), lw=1.6); L(ax, (8.6, 1), (9.5, 1), (9.5, -2.0), lw=1.6); cell(ax, (3.5, -2.0), (-.9, -2.0), None, n=1); cell(ax, (9.5, -2.0), (3.5, -2.0), None, n=3); T(ax, 1.3, -2.65, r"$V_{EB}$: forward bias", fs=11); T(ax, 6.5, -2.65, r"$V_{CB}$: reverse bias", fs=11)
    V(ax, (-1.2, -.2), (-1.2, -1.1), RED, 1.8); T(ax, -1.5, -.6, r"$I_E$", RED, 12) if 0 else T(ax, -1.5, .2, r"$I_E$", RED, 13); V(ax, (3.85, -1.6), (3.85, -.9), RED, 1.8); T(ax, 4.3, -1.25, r"$I_B$", RED, 13); V(ax, (9.8, -1.1), (9.8, -.2), RED, 1.8); T(ax, 10.3, -.6, r"$I_C$", RED, 13); T(ax, 4.2, 2.95, "red arrows: conventional current (opposite to electrons)", RED, 9.5); return save(fig, path)


def configs(path):
    fig, ax = canvas(W, None, (-1.9, 13.6), (-2.6, 2.3))
    b, c, e_ = bjt(ax, 0, .2, circle=False); T(ax, -1.35, .2, "B in", fs=9.5); T(ax, 1.0, 1.1, "C out", fs=9.5); ground(ax, e_); T(ax, 1.3, -.6, "E common", RED, 9.5); T(ax, .2, -2.2, "(a) common emitter, CE", fs=10)
    x, y = 5.4, 0; L(ax, (x - .35, y), (x + .35, y), lw=3.2); L(ax, (x, y), (x, y - .7), lw=1.7); ground(ax, (x, y - .7)); L(ax, (x - 1.5, y + .7), (x - .8, y + .7), (x - .18, y), lw=1.7); V(ax, (x - .25, y + .08), (x - .8, y + .7), RED, 1.7, ms=12); L(ax, (x + .18, y), (x + .8, y + .7), (x + 1.5, y + .7), lw=1.7); T(ax, x - 1.4, 1.1, "E in", fs=9.5); T(ax, x + 1.4, 1.1, "C out", fs=9.5); T(ax, x + 1.1, -.6, "B common", RED, 9.5); T(ax, x, -2.2, "(b) common base, CB", fs=10)
    o = 11.0; L(ax, (o - .9, .2), (o - .1, .2), lw=1.7); L(ax, (o - .1, -.1), (o - .1, .5), lw=3.2); L(ax, (o - .1, .32), (o + .35, .62), (o + .35, 1.2), lw=1.7); V(ax, (o - .1, .32), (o + .35, .62), RED, 1.7, ms=12); L(ax, (o - .1, .08), (o + .35, -.22), (o + .35, -.8), lw=1.7); ground(ax, (o + .35, -.8)); T(ax, o - 1.3, .2, "B in", fs=9.5); T(ax, o + 1.0, 1.1, "E out", fs=9.5); T(ax, o + 1.35, -.6, "C common", RED, 9.5); T(ax, o + .1, -2.2, "(c) common collector, CC", fs=10); return save(fig, path)


def cecircuit(path):
    fig, ax = canvas(6.0, None, (-6.2, 6.4), (-3.4, 3.2)); B, C, E = bjt(ax, 0, .4, circle=True); L(ax, E, (.35, -2.6), lw=1.6); T(ax, -.75, .72, "B", fs=10); T(ax, .65, 1.05, "C", fs=10); T(ax, .65, -.35, "E", fs=10); meter(ax, (-2.9, .4), B, "µA", r=.36, fs=9.5); L(ax, (-2.9, .4), (-4.9, .4), lw=1.6); meter(ax, (-2.9, .4), (-2.9, -2.6), "V", r=.36, fs=11); T(ax, -2.15, -1.1, r"$V_{BE}$", fs=12); cell(ax, (-4.9, .4), (-4.9, -2.6), None); T(ax, -5.65, -1.1, r"$V_{BB}$", fs=12); L(ax, (-4.9, -2.6), (5.0, -2.6), lw=1.6); L(ax, C, (.35, 2.4), lw=1.6); meter(ax, (.35, 2.4), (2.9, 2.4), "mA", r=.36, fs=9.5); L(ax, (2.9, 2.4), (5.0, 2.4), lw=1.6); meter(ax, (2.9, 2.4), (2.9, -2.6), "V", r=.36, fs=11); T(ax, 3.7, -.1, r"$V_{CE}$", fs=12); cell(ax, (5.0, 2.4), (5.0, -2.6), None, n=2); T(ax, 5.8, -.1, r"$V_{CC}$", fs=12); V(ax, (-3.0, .85), (-2.3, .85), GREEN, 1.8); T(ax, -2.65, 1.2, r"$I_B$", GREEN, 12); V(ax, (1.1, 2.65), (.4, 2.65), GREEN, 1.8); T(ax, .7, 2.98, r"$I_C$", GREEN, 12); V(ax, (.65, -1.2), (.65, -2.0), GREEN, 1.8); T(ax, 1.1, -1.6, r"$I_E$", GREEN, 12); L(ax, (.35, -2.6), (.35, -2.75), lw=1.6); ground(ax, (.35, -2.75)); return save(fig, path)


def cechar(path):
    fig, ax = canvas(W, None, (-1.6, 14.2), (-1.3, 5.2)); ax0(ax, 0, 0, 5.0, 4.4, 0, None, None); T(ax, .3, 4.7, r"$I_B$ (µA)", fs=12); [(L(ax, (-.08, .7 * k), (0, .7 * k)), T(ax, -.45, .7 * k, str(20 * k), fs=9.5)) for k in range(1, 6)]; [(L(ax, (.8 * k, 0), (.8 * k, -.08)), T(ax, .8 * k, -.35, f"{.2 * k:.1f}", fs=9.5)) for k in range(1, 6)]; v = np.linspace(0, .86, 200); y = 3.6 * (np.exp(18 * v) - 1) / (np.exp(18 * .86) - 1); ax.plot(v * 4, y, color=RED, lw=2.5); T(ax, 4.7, 3.4, r"$V_{CE}=10$ V", RED, 11); T(ax, 2.4, -.95, r"$V_{BE}$ (V)   (a) input", fs=11)
    o = 7.4; ax0(ax, o, 0, 6.2, 4.4, 0, None, None); T(ax, o + .3, 4.7, r"$I_C$ (mA)", fs=12); x = np.linspace(0, 5, 200)
    for k in range(1, 7): ax.plot(o + x, .62 * k * (1 - np.exp(-x / .22)) * (1 + .012 * x), color=BLUE, lw=2); T(ax, o + 5.6, .62 * k * 1.06, f"{10 * k} µA", BLUE, 9.5)
    ax.plot(o + x, 0 * x + .04, color=GREY, lw=2); T(ax, o + 5.75, 4.3, r"$I_B$", BLUE, 12); [T(ax, o - .4, .62 * k, str(2 * k), fs=9.5) for k in range(1, 6)]; [T(ax, o + .8 * k, -.35, str(2 * k), fs=9.5) for k in range(1, 7)]; rect(ax, o, 0, .62, 4.0, fc="#FDE9CF", ec="none", z=0); T(ax, o + 1.0, 4.2, "saturation", ORANGE, 9.5); T(ax, o + 5.75, .2, "0 (cut-off)", GREY, 9); T(ax, o + 2.9, -.95, r"$V_{CE}$ (V)   (b) output", fs=11); T(ax, o + 3.5, 4.2, "active region", GREEN, 10); return save(fig, path)


def amp(path):
    fig, ax = canvas(6.6, None, (-6.8, 7.8), (-3.6, 3.4)); B, C, E = bjt(ax, 0, .2); L(ax, E, (.35, -2.8), lw=1.6); resistor(ax, (-3.0, .2), B, None, size=1.0); T(ax, -2.0, .65, r"$R_B$", fs=12); ac(ax, (-4.6, .2), (-3.0, .2), None) if 0 else L(ax, (-4.8, .2), (-3.0, .2), lw=1.6); ac(ax, (-4.8, .2), (-4.8, -1.2), None); T(ax, -5.5, -.5, r"$v_i$", RED, 13); cell(ax, (-4.8, -1.2), (-4.8, -2.8), None); T(ax, -5.6, -2.0, r"$V_{BB}$", fs=12); L(ax, (-4.8, -2.8), (4.6, -2.8), lw=1.6); L(ax, C, (.35, 1.4), lw=1.6); L(ax, (.35, 1.4), (2.6, 1.4), lw=1.6) if 0 else None; resistor(ax, (.35, 3.0), (.35, 1.1), None, size=.9); T(ax, -.25, 2.05, r"$R_L$", fs=12); L(ax, (.35, 3.0), (4.6, 3.0), lw=1.6); cell(ax, (4.6, 3.0), (4.6, -2.8), None, n=2); T(ax, 5.35, .1, r"$V_{CC}$", fs=12); capacitor(ax, (.35, 1.2), (3.0, 1.2), "C", off=.5); dot(ax, (.35, 1.2), r=5); circ(ax, (3.0, 1.2), .07, fc="white"); circ(ax, (3.0, -2.8), .07, fc="white"); dim(ax, (3.0, -2.6), (3.0, 1.05), None); T(ax, 3.5, -.8, r"$v_o$", BLUE, 13); T(ax, 1.25, -.4, r"$V_{CE}$", fs=12); wv(ax, -6.6, 1.6, 1.6, .25, sn(1.5), RED, 1.8); T(ax, -5.8, 2.2, "small input", RED, 9.5); wv(ax, 5.8, 2.0, 1.7, .75, lambda t: -np.sin(3 * np.pi * t), BLUE, 1.8); T(ax, 6.6, 3.1, "large output,\nopposite phase", BLUE, 9.5); L(ax, (.35, -2.8), (.35, -2.95), lw=1.6); ground(ax, (.35, -2.95)); return save(fig, path)


def signals(path):
    fig, ax = canvas(6.0, None, (-1.0, 11.4), (-1.9, 1.9)); ax0(ax, 0, 0, 4.6, 1.5, 1.2, None); T(ax, 0, 1.7, "V", fs=10); wv(ax, 0, 0, 4.1, 1, sn(1.25)); T(ax, 2.1, -1.65, "(a) analog", fs=10); ax0(ax, 6.2, -.9, 4.8, 2.2, 0, None); T(ax, 6.2, 1.55, "V", fs=10); X = [0, .6, .6, 1.2, 1.2, 1.9, 1.9, 2.3, 2.3, 2.8, 2.8, 3.7, 3.7, 4.2]; Y = [1, 1, 0, 0, 1, 1, 0, 0, 1, 1, 0, 0, 1, 1]; ax.plot(6.2 + np.array(X), -.9 + 1.5 * np.array(Y), color=BLUE, lw=2.2); T(ax, 5.55, .6, "1 (5 V)", fs=9.5); T(ax, 5.55, -.85, "0 (0 V)", fs=9.5); T(ax, 8.4, -1.65, "(b) digital", fs=10); return save(fig, path)


def gate(ax, x, y, k, s=1.0):
    P = lambda a, b: (x + a * s, y + b * s); neg = k in ("NOT", "NAND", "NOR"); t = np.linspace(-np.pi / 2, np.pi / 2, 40)
    if k == "NOT": poly(ax, [P(0, -.5), P(0, .5), P(.95, 0)], fc=LY); tip = .95; ins = [(0, 0)]
    elif k in ("AND", "NAND"): poly(ax, [P(0, -.55)] + [P(.55 + .6 * np.cos(a), .55 * np.sin(a)) for a in t] + [P(0, .55)], fc=LB); tip = 1.15; ins = [(0, .28), (0, -.28)]
    else:
        q = np.linspace(-1, 1, 30); back = [P(.22 * (1 - u * u), .55 * u) for u in q]; top = [P(1.3 * w, .55 * (1 - w**2.2)) for w in np.linspace(0, 1, 30)]; bot = [P(1.3 * w, -.55 * (1 - w**2.2)) for w in np.linspace(1, 0, 30)]; poly(ax, back + top + bot, fc=LG if k != "X-OR" else LP); tip = 1.3; ins = [(.17, .28), (.17, -.28)]
        if k == "X-OR": L(ax, *[P(.22 * (1 - u * u) - .16, .55 * u) for u in q], lw=1.7); ins = [(.01, .28), (.01, -.28)]
    if neg: circ(ax, P(tip + .1, 0), .1 * s, fc="white", lw=1.5, z=5); tip += .2
    for (a, b), n in zip(ins, "AB"): L(ax, P(-.6, b), P(a, b), lw=1.6); T(ax, *P(-.8, b), n, fs=11)
    L(ax, P(tip, 0), P(tip + .5, 0), lw=1.6); T(ax, *P(tip + .72, 0), "Y", RED, 11); return P(tip + .5, 0)


def gates(path):
    fig, ax = canvas(W, None, (-1.3, 11.2), (-3.75, 1.4)); ex = {"NOT": r"$Y=\overline{A}$", "OR": r"$Y=A+B$", "AND": r"$Y=A\cdot B$", "NAND": r"$Y=\overline{A\cdot B}$", "NOR": r"$Y=\overline{A+B}$", "X-OR": r"$Y=A\oplus B$"}
    for i, k in enumerate(ex): x, y = 4.2 * (i % 3), -2.4 * (i // 3); gate(ax, x, y, k); T(ax, x + .5, y + .95, k, fs=11.5); T(ax, x + .6, y - .92, ex[k], RED, 13)
    return save(fig, path)


def universal(path):
    fig, ax = canvas(W, None, (-1.6, 14.8), (-2.4, 2.1))
    def nand(x, y, s=.8): t = np.linspace(-np.pi / 2, np.pi / 2, 40); poly(ax, [(x, y - .55 * s)] + [(x + s * (.55 + .6 * np.cos(a)), y + .55 * s * np.sin(a)) for a in t] + [(x, y + .55 * s)], fc=LB); circ(ax, (x + 1.25 * s, y), .1 * s, fc="white", lw=1.5, z=5); return (x + 1.35 * s, y), [(x, y + .28 * s), (x, y - .28 * s)]
    def tie(p, ins): j = (ins[0][0] - .3, p[1]); L(ax, p, j, lw=1.6); [L(ax, j, (j[0], q[1]), q, lw=1.6) for q in ins]
    o, ins = nand(0, 0); tie((-.9, 0), ins); L(ax, o, (1.7, 0), lw=1.6); T(ax, -1.15, 0, "A", fs=11); T(ax, 1.95, 0, "Y", RED, 11); T(ax, .4, -1.9, "NOT", fs=11)
    o, ins = nand(4.0, 0); [(L(ax, (3.4, q[1]), q, lw=1.6), T(ax, 3.15, q[1], n, fs=11)) for q, n in zip(ins, "AB")]; o2, i2 = nand(6.0, 0); tie(o, i2); L(ax, o2, (7.6, 0), lw=1.6); T(ax, 7.85, 0, "Y", RED, 11); T(ax, 5.5, -1.9, "AND", fs=11)
    a, ia = nand(10.2, .9); b, ib = nand(10.2, -.9); tie((9.4, .9), ia); tie((9.4, -.9), ib); T(ax, 9.15, .9, "A", fs=11); T(ax, 9.15, -.9, "B", fs=11); y, iy = nand(12.2, 0); L(ax, a, (11.7, .9), (11.7, iy[0][1]), iy[0], lw=1.6); L(ax, b, (11.7, -.9), (11.7, iy[1][1]), iy[1], lw=1.6); L(ax, y, (13.8, 0), lw=1.6); T(ax, 14.05, 0, "Y", RED, 11); T(ax, 11.6, -1.9, "OR", fs=11); return save(fig, path)


def switches(path):
    fig, ax = canvas(6.2, None, (-1.0, 12.4), (-1.7, 2.3))
    for o, k in ((0, "AND"), (6.6, "OR")):
        cell(ax, (o, 1.6), (o, -.6), None); L(ax, (o, -.6), (o + 5, -.6), (o + 5, .1), lw=1.6); circ(ax, (o + 5, .45), .32, fc=LY); [L(ax, (o + 5 - .22 * s, .23), (o + 5 + .22 * s, .67), lw=1.3) for s in (1, -1)]; L(ax, (o + 5, .77), (o + 5, 1.6), lw=1.6)
        if k == "AND": key(ax, (o, 1.6), (o + 2.4, 1.6), "A"); key(ax, (o + 2.4, 1.6), (o + 5, 1.6), "B")
        else: L(ax, (o, 1.6), (o + 1.2, 1.6), lw=1.6); L(ax, (o + 3.8, 1.6), (o + 5, 1.6), lw=1.6); [(L(ax, (o + 1.2, 1.6), (o + 1.2, y), lw=1.6), L(ax, (o + 3.8, 1.6), (o + 3.8, y), lw=1.6), key(ax, (o + 1.2, y), (o + 3.8, y), n)) for y, n in ((1.6, "A"), (.6, "B"))]
        T(ax, o + 2.6, -1.3, "series switches: AND" if k == "AND" else "parallel switches: OR", fs=10)
    return save(fig, path)


ALL = dict(blockd=blockd, half=half, halfw=halfw, full=full, fullw=fullw, ripple=ripple, filt=filt, filtw=filtw, zener=zener, zreg=zreg, photod=photod, pdiv=pdiv, solar=solar, solariv=solariv, ledf=ledf, lediv=lediv, seven=seven, bjtsym=bjtsym, analogy=analogy, bjtwork=bjtwork, configs=configs, cecircuit=cecircuit, cechar=cechar, amp=amp, signals=signals, gates=gates, universal=universal, switches=switches)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
