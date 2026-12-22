"""Diagrams for Notes - Physics XII, Ch 14 Dual Nature of Radiation and Matter."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2


def wavy(ax, p, q, n=5, a=.12, c=PURPLE, lw=1.9, ms=12):
    p, q = np.array(p, float), np.array(q, float); d = q - p; D = np.hypot(*d); u = d / D; v = np.array((-u[1], u[0])); k = np.linspace(0, 1, 300); e = .9; P = p + np.outer(k * e * D, u) + np.outer(a * np.sin(2 * np.pi * n * k), v); ax.plot(P[:, 0], P[:, 1], color=c, lw=lw, zorder=4); V(ax, p + e * d, q, c, lw, ms=ms)
def frame(ax, o, w, h, xl="", yl="", neg=0, dn=0): V(ax, (o[0] - neg, o[1]), (o[0] + w, o[1]), INK, 1.4); V(ax, (o[0], o[1] - dn), (o[0], o[1] + h), INK, 1.4); T(ax, o[0] + w * .62, o[1] - .38, xl, fs=10.5); T(ax, o[0], o[1] + h + .25, yl, fs=10.5)
def IV(V_, V0, I0, a=1.0): x = np.clip(V_ + V0, 0, None) / a; return I0 * (1 - np.exp(-x**1.6))


def process(path):
    fig, ax = canvas(5.6, None, (-.4, 8.2), (-1.3, 3.2)); rect(ax, .3, -.7, 7.2, 1.2, fc=LGR); [dot(ax, (x, y), c=BLUE, r=.09) for x, y in ((.8, -.2), (1.7, .2), (2.6, -.3), (3.4, .1), (4.3, -.35), (5.1, .15), (6, -.2), (6.9, .1))]
    for x in (.7, 1.6, 2.5): wavy(ax, (x, 2.9), (x + 1.1, .6), 6, .1)
    for x, q in ((4.2, (4.9, 2.2)), (5.2, (6.2, 1.9)), (6.0, (7.2, 1.4))): V(ax, (x, .55), q, GREEN, 2); dot(ax, q, c=BLUE, r=.11)
    T(ax, 3.3, 2.75, "UV radiation", PURPLE, 10.5); T(ax, 6.6, 2.5, "photoelectrons", BLUE, 10.5); T(ax, 3.9, -1.0, "metal surface", fs=10.5); return save(fig, path)


def setup(path):
    fig, ax = canvas(6.4, None, (-1.0, 9.6), (-.9, 7.6)); from matplotlib.patches import FancyBboxPatch as B; ax.add_patch(B((.8, 4.4), 6.4, 1.5, boxstyle="round,pad=0,rounding_size=.7", fc="#F4F9FD", ec=INK, lw=1.8)); L(ax, (1.6, 5.9), (2.6, 5.9), c=TEAL, lw=5); T(ax, 4.15, 6.3, "quartz window", TEAL, 10); L(ax, (3.1, 6.2), (2.65, 5.95), lw=.9, c=GREY)
    rect(ax, 1.5, 4.7, .16, .9, fc=ORANGE, z=4); rect(ax, 6.4, 4.7, .16, .9, fc=BLUE, z=4); T(ax, 1.25, 4.72, "E", fs=12); T(ax, 6.85, 4.72, "C", fs=12); circ(ax, (3.0, 7.2), .16, fc=LY); T(ax, 3.4, 7.25, "S", fs=12); wavy(ax, (2.9, 7.05), (1.75, 5.35), 6, .08)
    for y, x in ((5.4, 2.6), (5.15, 3.6), (4.9, 2.9)): dot(ax, (x, y), c=GREEN, r=.08); V(ax, (x, y), (x + 1.3, y), GREEN, 1.6, ms=10)
    T(ax, 5.5, 5.55, "electrons", GREEN, 10); L(ax, (1.5, 5.15), (0, 5.15), (0, 2.6), (2.9, 2.6)); L(ax, (6.56, 5.15), (8, 5.15), (8, 3.7)); meter(ax, (8, 3.7), (8, 2.6), "µA", r=.36); L(ax, (8, 2.6), (5.1, 2.6)); meter(ax, (0, 3.7), (8, 3.7), "V", r=.36); rect(ax, 2.9, 2.05, 2.2, 1.0, fc=LY, ls="--"); T(ax, 4, 2.55, "commutator", fs=10); L(ax, (3.4, 2.05), (3.4, 1.5), (1.2, 1.5), (1.2, 0)); resistor(ax, (1.2, .8), (6.8, .8), None, size=3.4); L(ax, (6.8, .8), (6.8, 0)); V(ax, (4.6, 2.05), (4.6, .98), INK, 1.6); cell(ax, (1.2, 0), (6.8, 0), None, n=2); T(ax, 4.0, -.62, "variable potential source", fs=10)
    T(ax, .0, 6.3, "emitter\n(photosensitive)", ORANGE, 9.5); T(ax, 8.4, 6.2, "collector", BLUE, 10); return save(fig, path)


def Iint(path):
    fig, ax = canvas(3.8, None, (-.9, 4.6), (-.8, 3.6)); frame(ax, (0, 0), 4.2, 3.0, "intensity of light", "photocurrent I"); L(ax, (0, 0), (3.4, 2.5), c=RED, lw=2.5); T(ax, 2.6, .8, r"$\nu,\;V$ fixed", fs=11.5); return save(fig, path)


def IVint(path):
    fig, ax = canvas(5.4, None, (-3.4, 6.4), (-1.1, 4.4)); frame(ax, (0, 0), 5.4, 3.7, "", "photocurrent I", neg=2.9); x = np.linspace(-1.5, 4.4, 300)
    for I0, c, s in ((1.4, BLUE, "low intensity"), (2.2, GREEN, "medium"), (3.0, RED, "high intensity")): ax.plot(x, IV(x, 1.5, I0, 1.5), color=c, lw=2.4); T(ax, 5.35, I0, s, c, 9.5)
    T(ax, -1.55, -.35, r"$-V_0$", fs=12); T(ax, 0, -.3, "0", fs=11); T(ax, 3.2, -.4, "accelerating potential", fs=10); T(ax, -2.3, -.85, "retarding potential", fs=10); T(ax, -2.1, 2.2, "same " + r"$\nu$", fs=11); return save(fig, path)


def IVfreq(path):
    fig, ax = canvas(5.4, None, (-4.0, 6.0), (-1.1, 3.9)); frame(ax, (0, 0), 5.4, 3.2, "", "photocurrent I", neg=3.7)
    for V0, c, s, a in ((.8, BLUE, "1", 1.2), (1.8, GREEN, "2", 1.7), (2.9, RED, "3", 2.3)): x = np.linspace(-V0, 4.6, 300); ax.plot(x, IV(x, V0, 2.4, a), color=c, lw=2.4); T(ax, -V0, -.35, rf"$-V_{{0{s}}}$", c, 11)
    T(ax, -2.2, 1.6, r"$\nu_3>\nu_2>\nu_1$", fs=12); T(ax, 0.12, -.33, "0", fs=11); V(ax, (3.7, 0), (3.7, 2.35), INK, 1.1, style="<|-|>", ms=8); T(ax, 4.75, 1.2, "saturation\ncurrent " + r"$I_0$", fs=9.5); T(ax, 3.2, -.75, "accelerating potential", fs=10); T(ax, -2.6, -.85, "retarding potential", fs=10); return save(fig, path)


def V0nu(path):
    fig, ax = canvas(5.2, None, (-1.6, 6.8), (-3.4, 3.6)); frame(ax, (0, 0), 6.2, 3.0, "", r"stopping potential $V_0$", dn=3.0)
    for x0, c, s, k in ((1.5, RED, "metal A", "A"), (2.9, BLUE, "metal B", "B")): L(ax, (x0, 0), (x0 + 2.6, 2.6 * .95), c=c, lw=2.5); L(ax, (0, -x0 * .95), (x0, 0), c=c, lw=1.6, ls="--"); T(ax, x0 + 2.75, 2.75, s, c, 10.5); T(ax, x0 + .15, -.38, rf"$\nu_{{0{k}}}$", c, 12); T(ax, -.8, -x0 * .95, rf"$-\phi_{{0{k}}}/e$", c, 12)
    T(ax, 5.7, -.4, r"frequency $\nu$", fs=11); T(ax, 4.2, -2.0, "same slope = h/e", fs=11); return save(fig, path)


def well(path):
    fig, ax = canvas(5.6, None, (-.4, 8.4), (-.6, 5.0)); rect(ax, .4, 0, 3.2, 1.6, fc="#DCE8F4", ec="none"); L(ax, (.4, 0), (3.6, 0), (3.6, 3.0), (8, 3.0), c=INK, lw=2.2); L(ax, (.4, 1.6), (3.6, 1.6), c=BLUE, lw=1.6); [dot(ax, (x, y), c=BLUE, r=.1) for x, y in ((.9, .5), (1.7, 1.0), (2.4, .4), (3.0, 1.1), (1.0, 1.35))]; L(ax, (2.6, 3.0), (3.6, 3.0), ls="--", lw=1.1)
    V(ax, (3.05, 1.6), (3.05, 3.0), ORANGE, 2, style="<|-|>"); T(ax, 3.32, 2.3, r"$\phi_0$", ORANGE, 14); V(ax, (2.0, 1.6), (2.0, 4.4), PURPLE, 2.2); T(ax, 1.6, 2.7, r"$h\nu$", PURPLE, 14); wavy(ax, (.2, 4.2), (1.85, 1.75), 5, .1); dot(ax, (2.0, 4.4), c=BLUE, r=.12); V(ax, (2.15, 4.4), (5.2, 4.4), GREEN, 1.8); V(ax, (5.6, 3.0), (5.6, 4.4), GREEN, 2, style="<|-|>"); T(ax, 6.9, 3.7, r"$KE_{max}=h\nu-\phi_0$", GREEN, 12.5); T(ax, 2.0, -.35, "electrons inside the metal", fs=10); T(ax, 6.0, 2.65, "outside the metal", fs=10); return save(fig, path)


def KEnu(path):
    fig, ax = canvas(4.4, None, (-1.4, 5.6), (-2.2, 3.4)); frame(ax, (0, 0), 5.0, 2.8, "", r"$KE_{max}$", dn=1.9); L(ax, (1.6, 0), (4.2, 2.6), c=RED, lw=2.5); L(ax, (0, -1.6), (1.6, 0), c=RED, lw=1.6, ls="--"); T(ax, 1.75, -.38, r"$\nu_0$", fs=13); T(ax, -.6, -1.6, r"$-\phi_0$", fs=13); T(ax, 4.9, -.35, r"$\nu$", fs=13); T(ax, 4.45, 1.6, "slope = h", fs=11); T(ax, 3.4, -1.3, r"$\nu<\nu_0$: no emission", fs=11); return save(fig, path)


def spectrum(path):
    fig, ax = canvas(W, None, (-.4, 14.6), (-1.9, 2.6)); names = ["γ-rays", "X-rays", "UV", "", "infrared", "microwaves", "radio"]; cols = ["#D9C7EE", "#C7D3F0", "#CFE0FF", "#9BE09B", "#F9D2C6", "#FBE7C3", "#EEEEEE"]; b = [-12, -14.0, -16.0, -18.38, -18.7, -22, -23.8, -26]; X = lambda e: (-12 + .4 - e) if 0 else (-11.6 - e) * 1.0
    b[0] = -11.7
    for i, (nm, c) in enumerate(zip(names, cols)): x0, x1 = X(b[i]), X(b[i + 1]); rect(ax, x0, 0, x1 - x0, .9, fc=c, lw=1.1); T(ax, (x0 + x1) / 2, .45, nm, fs=9)
    T(ax, X(-18.54), 1.35, "visible", GREEN, 9); 
    for e, l in ((-12, r"$2\times10^{-13}$ m"), (-15, r"$2\times10^{-10}$ m"), (-18, r"$2\times10^{-7}$ m"), (-21, r"$2\times10^{-4}$ m"), (-24, "0.2 m")): V(ax, (X(e), -.75), (X(e), -.05), RED, 1.5, ms=9); T(ax, X(e), -1.0, rf"$10^{{{e}}}$ J", RED, 11); T(ax, X(e), -1.5, l, BLUE, 11)
    V(ax, (12.5, 2.1), (2, 2.1), PURPLE, 1.8); T(ax, 7.2, 2.4, "photon energy and frequency increase", PURPLE, 10); return save(fig, path)


def compton(path):
    fig, ax = canvas(5.6, None, (-4.2, 5.0), (-2.6, 3.4)); wavy(ax, (-3.9, 0), (-.25, 0), 9, .16); circ(ax, (0, 0), .2, fc=LB); a = np.radians(50); wavy(ax, (.2 * np.cos(a), .2 * np.sin(a)), (3.6 * np.cos(a), 3.6 * np.sin(a)), 5.5, .16, c=RED); V(ax, (.2, -.1), (3.0, -1.6), GREEN, 2.2); dot(ax, (3.1, -1.65), c=BLUE, r=.14); L(ax, (.2, 0), (4.4, 0), ls="--", lw=1.1); ang(ax, (0, 0), 1.2, 0, 50, r"$\theta$", 1.3); T(ax, -2.3, .6, r"incident photon, $\lambda$", PURPLE, 11.5); T(ax, 3.6, 2.9, "scattered photon,\n" + r"$\lambda^{\prime}>\lambda$", RED, 11.5); T(ax, 3.4, -2.2, "recoil electron", GREEN, 11); T(ax, -.6, -.75, "electron at rest\n(graphite)", fs=10); return save(fig, path)


def photocell(path):
    fig, ax = canvas(4.6, None, (-3.4, 4.2), (-3.6, 3.4)); ell(ax, (0, .9), 3.4, 4.2, fc="#F4F9FD", lw=1.9); rect(ax, -.7, -1.7, 1.4, .7, fc=GREY); k = np.radians(np.linspace(105, 255, 60)); ax.fill(np.r_[-.1 + .95 * np.cos(k), (-.1 + .8 * np.cos(k))[::-1]], np.r_[1 + 1.25 * np.sin(k), (1 + 1.1 * np.sin(k))[::-1]], color=ORANGE, zorder=4); L(ax, (.55, -.2), (.55, 2.0), c=BLUE, lw=3); L(ax, (-.42, -.15), (-.42, -1.0)); L(ax, (.55, -.2), (.42, -1.0)); T(ax, -.55, 1.0, "E", fs=12); T(ax, .85, 1.0, "C", fs=12)
    [V(ax, (2.6, 2.9 + d), (.0, 1.5 + d), PURPLE, 1.6) for d in (0, -.35, -.7)]; T(ax, 3.3, 2.4, "light", PURPLE, 11); T(ax, -2.6, 1.6, "cathode\n(photosensitive)", ORANGE, 10); T(ax, 2.7, .2, "anode\n(wire)", BLUE, 10); L(ax, (-.42, -1.7), (-.42, -2.2), (-2, -2.2), (-2, -3.0)); L(ax, (.42, -1.7), (.42, -2.2), (2, -2.2)); meter(ax, (2, -2.2), (2, -3.0), "µA", r=.33); cell(ax, (2, -3.0), (-2, -3.0), None, n=3); T(ax, 0, -3.5, "high tension battery B", fs=10); return save(fig, path)


def alarm(path):
    fig, ax = canvas(5.8, None, (-.4, 10.4), (-1.6, 2.6)); block(ax, .9, .6, 1.5, .8, "light\nsource", LY, 10); [V(ax, (1.7, .6 + d), (5.7, .6 + d), PURPLE, 1.4) for d in (-.15, .15)]; circ(ax, (6.3, .6), .5, fc=LB); T(ax, 6.3, .6, "photo\ncell", fs=8.5); V(ax, (6.85, .6), (7.6, .6), INK, 1.6); block(ax, 8.8, .6, 2.2, .9, "relay +\nalarm / counter", LG, 10); circ(ax, (3.7, 2.0), .28, fc=LGR); L(ax, (3.7, 1.72), (3.7, .2), lw=2); L(ax, (3.7, .2), (3.35, -.7), lw=2); L(ax, (3.7, .2), (4.05, -.7), lw=2); L(ax, (3.25, 1.0), (3.7, 1.45), (4.15, 1.0), lw=2); T(ax, 3.8, -1.1, "a person cuts the beam: photocurrent stops", fs=10); return save(fig, path)


def matter(path):
    fig, ax = canvas(5.8, None, (-.6, 10.4), (-1.5, 1.7)); x = np.linspace(0, 8, 600); ax.plot(x, .95 * np.exp(-((x - 4) / 1.9)**2) * np.cos(2 * np.pi * (x - 4) / 1.1), color=BLUE, lw=2.2); dot(ax, (4, 0), c=RED, r=.16); V(ax, (8.3, 0), (9.9, 0), RED, 2.4); T(ax, 9.1, .4, r"$\vec{v}$", RED, 14); V(ax, (4, 1.2), (5.1, 1.2), INK, 1.4, style="<|-|>", ms=9); T(ax, 4.55, 1.5, r"$\lambda=h/mv$", fs=12.5); T(ax, 2.0, -1.2, "moving particle and its matter wave", fs=10); return save(fig, path)


def dg(path):
    fig, ax = canvas(6.6, None, (-2.4, 10.4), (-3.6, 4.0)); rect(ax, 0, -3.2, 9.0, 5.0, fc="#FAFCFE", lw=2); y = .7; T(ax, 1.15, -2.7, "vacuum chamber", fs=9.5); k = np.linspace(-.35, .35, 60); ax.plot(.7 + .09 * np.sin(k * 40), y + k, color=RED, lw=1.8, zorder=5); L(ax, (.7, y + .35), (-1.4, y + .35)); L(ax, (.7, y - .35), (-1.4, y - .35)); cell(ax, (-1.4, y - .35), (-1.4, y + .35), None); T(ax, -1.95, y, "L.T.", fs=10); T(ax, .75, y - .7, "F", fs=11)
    rect(ax, 1.5, y + .15, 1.5, .28, fc=ORANGE); rect(ax, 1.5, y - .43, 1.5, .28, fc=ORANGE); T(ax, 2.3, 1.45, "collimating anode", ORANGE, 9.5); C = (7.4, y); V(ax, (.85, y), (7.38, y), GREEN, 2.4); T(ax, 4.9, 1.05, "electron beam", GREEN, 10); rect(ax, 7.4, y - .7, .4, 1.4, fc=GREY); T(ax, 8.35, y + .3, "nickel\ncrystal", fs=9.5)
    R = 3.3; q = np.radians(np.linspace(192, 262, 60)); ax.plot(C[0] + R * np.cos(q), C[1] + R * np.sin(q), color=INK, lw=2.4); ax.plot(C[0] + (R + .22) * np.cos(q), C[1] + (R + .22) * np.sin(q), color=INK, lw=1.1); [L(ax, pt(C, R, d), pt(C, R + .22, d), lw=1) for d in range(192, 263, 5)]; p = pt(C, 2.75, 230); V(ax, C, p, BLUE, 2.4); ang(ax, C, 1.1, 180, 230, r"$\theta$", 1.35); D = pt(C, 3.0, 230); rect(ax, D[0] - .3, D[1] - .2, .6, .4, fc=LB, ang=0, z=6); T(ax, 8.0, -1.3, "scattered\nbeam", BLUE, 9.5); L(ax, (7.4, -1.2), (6.7, -.35), lw=.9, c=GREY); T(ax, 3.1, -1.1, "movable\ndetector", fs=9.5); L(ax, (3.7, -1.2), (D[0] - .3, D[1]), lw=.9, c=GREY); V(ax, D, (D[0] - .55, -3.15), INK, 1.4); T(ax, 6.7, -2.85, "to galvanometer", fs=9.5)
    L(ax, (-.6, y + .35), (-.6, 3.0)); cell(ax, (-.6, 3.0), (3.6, 3.0), None, n=4); L(ax, (3.6, 3.0), (3.6, 1.8)); L(ax, (3.6, 1.8), (2.9, 1.13), lw=1.4) if 0 else L(ax, (3.6, 1.8), (3.6, y + .29), (3.0, y + .29)); T(ax, 1.5, 3.65, "H.T. (accelerating voltage)", fs=10); return save(fig, path)


def dgcurve(path):
    fig, ax = canvas(6.6, None, (-.8, 15.4), (-1.5, 3.9)); th = np.linspace(10, 88, 300)
    for i, (v, h, c0) in enumerate(((44, .25, 58), (54, 1.5, 50), (64, .35, 45))):
        o = i * 5.1; V(ax, (o, 0), (o + 4.4, 0), INK, 1.3); V(ax, (o, 0), (o, 3.3), INK, 1.3); I = 3.0 * np.exp(-(th - 10) / 22) + h * np.exp(-((th - c0) / 8)**2); ax.plot(o + th / 90 * 4.1, I, color=RED if v == 54 else BLUE, lw=2.4); T(ax, o + 2.8, 3.1, f"{v} V", fs=11); [T(ax, o + d / 90 * 4.1, -.35, f"{d}°", fs=9.5) for d in (0, 50, 90)]
        if v == 54: L(ax, (o + 50 / 90 * 4.1, 0), (o + 50 / 90 * 4.1, 1.98), ls="--", lw=1.1); T(ax, o + 3.5, 2.2, "peak", RED, 10)
    T(ax, 7.3, -1.1, "scattering angle " + r"$\theta$" + "  (intensity along the vertical axis)", fs=11); return save(fig, path)


def etube(path):
    fig, ax = canvas(6.4, None, (-.8, 12.4), (-3.4, 3.3)); circ(ax, (7.0, 0), 2.6, fc="#F4F9FD", lw=1.9, z=1); rect(ax, .4, -.8, 4.6, 1.6, fc="#F4F9FD", lw=1.9, z=1); rect(ax, 4.3, -.75, .8, 1.5, fc="#F4F9FD", ec="none", z=1.5); rect(ax, .8, -.3, .15, .6, fc=RED); T(ax, .9, 1.2, "hot cathode", RED, 10); rect(ax, 2.0, .12, .5, .5, fc=ORANGE); rect(ax, 2.0, -.62, .5, .5, fc=ORANGE); T(ax, 2.5, -1.2, "anode (+)", ORANGE, 10); rect(ax, 4.2, -.5, .14, 1.0, fc=GREY); T(ax, 3.9, 1.2, "graphite\ntarget", fs=10); L(ax, (.95, 0), (9.6, 0), c=GREEN, lw=1.8)
    x = 7 + np.sqrt(2.6**2 - 1.15**2); [L(ax, (4.3, 0), (x, s * 1.15), c=BLUE, lw=1.8) for s in (1, -1)]; ang(ax, (4.3, 0), 2.6, 0, 14, r"$2\theta$", 1.2, fs=11); V(ax, (x + .35, 0), (x + .35, 1.15), INK, 1.3, style="<|-|>", ms=9); T(ax, x + .65, .55, "r", fs=13); dim(ax, (4.27, -2.95), (9.6, -2.95), "L"); L(ax, (4.27, -.5), (4.27, -3.1), ls=":", lw=1); L(ax, (9.6, 0), (9.6, -3.1), ls=":", lw=1); T(ax, 11.4, 2.6, "rings on\nthe screen", fs=10); [circ(ax, (11.4, -1.0), r, fc="none", ec=BLUE, lw=w) for r, w in ((.45, 2.6), (.85, 2))]; dot(ax, (11.4, -1.0), c=GREEN, r=.1); return save(fig, path)


def emission(path):
    fig, ax = canvas(W, None, (-.4, 14.4), (-1.8, 3.0))
    for o, s, t in ((0, "thermionic emission", "heat, about 2000 °C"), (5, "field emission", "strong field, about " + r"$10^6$" + " V/m"), (10, "photoelectric emission", "light of suitable frequency")):
        if o == 5: poly(ax, [(o, -.4), (o + 1.6, .35), (o + 1.6, .55), (o, 1.3)], fc=LGR); L(ax, (o + 3.4, -.7), (o + 3.4, 1.6), c=RED, lw=3.4); T(ax, o + 3.75, .5, "+", RED, 15); [V(ax, (o + 1.75, .45 + d * .2), (o + 3.0, .45 + d), GREEN, 1.8) for d in (-.6, 0, .6)]
        else: rect(ax, o, -.4, 3.6, .9, fc="#F7B9A5" if o == 0 else LGR); [(V(ax, (o + x, .55), (o + x, 1.9), GREEN, 1.8), dot(ax, (o + x, 2.0), c=BLUE, r=.11)) for x in ((.8, 1.8, 2.8) if o == 0 else (2.4, 3.1))]
        if o == 0: [wavy(ax, (x, -1.0), (x, -.45), 1.5, .08, c=RED, ms=8) for x in (.8, 1.8, 2.8)]
        if o == 10: [wavy(ax, (o + x, 2.4), (o + x + .8, .6), 4, .09) for x in (.0, .6)]
        T(ax, o + 1.8, 2.7, s, fs=10); T(ax, o + 1.8, -1.45, t, fs=9.5)
    return save(fig, path)


def lamp(path):
    fig, ax = canvas(5.6, None, (-.9, 9.6), (-1.0, 3.8))
    frame(ax, (0, 0), 3.7, 3.1, "", r"$\lambda$"); x = np.linspace(.33, 3.3, 100); ax.plot(x, .95 / x, color=RED, lw=2.4); T(ax, 3.5, -.38, "p", fs=13); T(ax, 2.3, 1.7, r"$\lambda=h/p$", RED, 13); frame(ax, (5.4, 0), 3.8, 3.1, "", r"$\lambda$"); L(ax, (5.4, 0), (8.6, 2.6), c=BLUE, lw=2.4); T(ax, 9.0, -.4, r"$1/\sqrt{V}$", fs=13); T(ax, 8.0, 1.0, r"slope $=h/\sqrt{2mq}$", BLUE, 11.5); return save(fig, path)


ALL = dict(process=process, setup=setup, Iint=Iint, IVint=IVint, IVfreq=IVfreq, V0nu=V0nu, well=well, KEnu=KEnu, spectrum=spectrum, compton=compton, photocell=photocell, alarm=alarm, matter=matter, lamp=lamp, dg=dg, dgcurve=dgcurve, etube=etube, emission=emission)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
