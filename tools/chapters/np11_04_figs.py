"""Diagrams for Notes - Physics XI, Ch 4 Laws of Motion."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2
def man(ax, x, y, h=1.0, c="#444"):
    circ(ax, (x, y + .88 * h), .1 * h, fc="#EFC9A8", lw=1.2); L(ax, (x, y + .78 * h), (x, y + .4 * h), c=c, lw=2.4); L(ax, (x - .18 * h, y), (x, y + .4 * h), (x + .18 * h, y), c=c, lw=2.2); L(ax, (x - .2 * h, y + .5 * h), (x, y + .7 * h), (x + .2 * h, y + .5 * h), c=c, lw=2)


def pairs(path):
    fig, ax = canvas(W, None, (0, 12), (-.7, 2.7))
    circ(ax, (1.0, 1.2), .75, fc=LB); T(ax, 1.0, 1.2, "Earth", fs=10.5); circ(ax, (3.6, 1.2), .3, fc="#DDD"); T(ax, 3.6, .7, "moon", fs=10.5); V(ax, (1.75, 1.2), (2.4, 1.2), RED, 2.4); V(ax, (3.3, 1.2), (2.65, 1.2), RED, 2.4); T(ax, 2.5, 1.55, "F and –F", RED, 10.5); T(ax, 2.1, -.45, "(a) Gravitational pair", fs=10.5)
    magnet(ax, 5.2, 1.0, .95, .4, ("S", "N")); magnet(ax, 6.65, 1.0, .95, .4, ("N", "S")); V(ax, (5.2, 1.2), (4.6, 1.2), RED, 2.4); V(ax, (7.6, 1.2), (8.2, 1.2), RED, 2.4); T(ax, 4.85, 1.55, "–F", RED); T(ax, 7.95, 1.55, "F", RED); T(ax, 6.4, -.45, "(b) Repelling magnets", fs=10.5)
    rect(ax, 9.0, 1.0, 1.3, .42, fc="#CFE3C6"); [L(ax, (10.35, 1.08 + .09 * i), (11.6, 1.08 + .09 * i - .0), c=BLUE, lw=1.4) for i in range(4)]; V(ax, (10.5, .75), (11.6, .75), BLUE, 2.2); T(ax, 11.0, .45, "force on water", BLUE, 10); V(ax, (9.9, 1.75), (8.9, 1.75), RED, 2.2); T(ax, 9.7, 2.05, "recoil on pipe", RED, 10); T(ax, 10.3, -.45, "(c) Hose pipe", fs=10.5)
    return save(fig, path)


def frames(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 3.6))
    for x, tilt, s, c in ((.4, 20, "accelerating: non-inertial", RED), (6.4, 0, "constant velocity: inertial", GREEN)):
        L(ax, (x, .5), (x, 1.7), (x + .8, 2.9), (x + 3.6, 2.9), (x + 4.4, 1.7), (x + 4.9, 1.5), (x + 4.9, .5), (x, .5), lw=2)
        for w in (1.0, 3.9): circ(ax, (x + w, .42), .36, fc="#666")
        L(ax, (x - .2, .05), (x + 5.2, .05), lw=1.4); p = np.array([x + 2.3, 2.9]); a = np.radians(270 - tilt); q = p + 1.4 * np.array([np.cos(a), np.sin(a)]); L(ax, p, q); circ(ax, q, .14, fc=ORANGE)
        if tilt: L(ax, p, p - (0, 1.5), ls="--", c=GREY); V(ax, (x + 3.0, 1.0), (x + 4.3, 1.0), RED, 2.6); T(ax, x + 3.6, 1.28, "a", RED); V(ax, q - (.15, 0), q - (1.0, 0), PURPLE, 2.2); T(ax, q[0] - .6, q[1] - .3, "–ma", PURPLE)
        else: V(ax, (x + 3.0, 1.0), (x + 4.3, 1.0), GREEN, 2.6); T(ax, x + 3.6, 1.28, "v", GREEN)
        T(ax, x + 2.4, -.45, s, c, 10.5)
    return save(fig, path)


def lift(path):
    fig, ax = canvas(W, None, (0, 12), (-1.1, 4.0))
    for i, (d, s, f) in enumerate(((0, "at rest or uniform velocity", "N = mg"), (1, "accelerating upward", "N = m(g + a)"), (-1, "accelerating downward", "N = m(g – a)"))):
        x = .5 + 3.95 * i; rect(ax, x, .3, 2.2, 2.7, fc="#F4F6F8"); L(ax, (x + 1.1, 3.0), (x + 1.1, 3.8), lw=2); rect(ax, x + .55, .3, 1.1, .2, fc="#B5651D"); man(ax, x + 1.1, .5, 1.6)
        V(ax, (x + 1.75, .5), (x + 1.75, .5 + 1.25 + .4 * d), BLUE, 2.4); T(ax, x + 1.98, 1.0, "N", BLUE); V(ax, (x + .45, 1.75), (x + .45, .5), RED, 2.4); T(ax, x + .2, 1.5, "mg", RED, 10)
        if d: V(ax, (x + 2.55, 1.6 - .6 * d), (x + 2.55, 1.6 + .6 * d), GREEN, 2.6); T(ax, x + 2.8, 1.6, "a", GREEN); V(ax, (x + 1.1, 2.55 if d < 0 else 2.75), (x + 1.1, 2.9 if d < 0 else 2.35), PURPLE, 2.2) ; T(ax, x + .62, 2.62, "–ma", PURPLE, 10)
        T(ax, x + 1.1, -.1, f); T(ax, x + 1.1, -.6, s, GREY, 10.5)
    return save(fig, path)


def three(path):
    fig, ax = canvas(5.2, None, (-3.2, 3.2), (-2.5, 2.6)); circ(ax, (0, 0), 2.0, ec=GREY)
    for a, s, c in ((90, "A", RED), (210, "B", BLUE), (330, "C", BLUE)): p = pt((0, 0), 2.0, a); circ(ax, p, .14, fc=ORANGE); T(ax, *pt((0, 0), 2.35 if s == "A" else 2.6, a), f"{s}, m"); V(ax, (0, 0), pt((0, 0), 1.2, a), c, 2.6)
    circ(ax, (0, 0), .15, fc="#888"); T(ax, .32, .22, "M"); T(ax, -.45, 1.0, r"$F_{MA}$", RED, 13); T(ax, -1.15, -.35, r"$F_{MB}$", BLUE, 13); T(ax, 1.15, -.35, r"$F_{MC}$", BLUE, 13); V(ax, (0, 0), (0, -1.2), GREEN, 2.4); ang(ax, (0, 0), .5, 210, 270, "60°", 1.5, fs=9.5); ang(ax, (0, 0), .5, 270, 330, "60°", 1.5, fs=9.5); T(ax, 0, -1.5, "resultant of B and C = F", GREEN, 10.5); return save(fig, path)


def work(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 3.6)); o = (.9, .3); axes(ax, o, 4.5, 3.0, "s", "F"); f = lambda x: 1.5 + .55 * np.sin(1.3 * x - .6) ; x = np.linspace(.3, 4.0, 80); curve(ax, o[0] + x, o[1] + f(x), BLUE, 2.4); x = np.linspace(.9, 3.4, 60); ax.fill_between(o[0] + x, o[1], o[1] + f(x), color=LY); rect(ax, o[0] + 1.9, o[1], .22, f(2.0), fc="#F4A6A0", lw=1)
    for a, s in ((.9, "s₁"), (3.4, "s₂")): L(ax, (o[0] + a, o[1]), (o[0] + a, o[1] + f(a))); T(ax, o[0] + a, .05, s)
    T(ax, o[0] + 2.0, .05, "ds", RED, 10.5); T(ax, 2.95, 2.75, "dW = F ds", RED, 10.5); V(ax, (2.95, 2.55), (2.92, 1.6), RED, 1.2); T(ax, 3.0, -.65, "(a) Force varying non-linearly", fs=10.5)
    o = (7.0, .3); axes(ax, o, 4.5, 3.0, "s", "F"); P = [(o[0] + .9, o[1]), (o[0] + 3.4, o[1]), (o[0] + 3.4, o[1] + 1.2), (o[0] + .9, o[1] + 2.2)]; poly(ax, P, fc=LY); L(ax, (o[0] + .3, o[1] + 2.44), (o[0] + 4.0, o[1] + .96), c=BLUE, lw=2.4)
    for p, s in zip(P, ("s₁", "s₂", "B", "A")): T(ax, p[0] + (.15 if s in "AB" else 0), p[1] + (.25 if s in "AB" else -.25), s)
    T(ax, 9.15, 1.2, "W = area of\ntrapezium", fs=10.5); T(ax, 9.1, -.65, "(b) Force varying linearly", fs=10.5); return save(fig, path)


def system(path):
    fig, ax = canvas(W, None, (-.3, 12.6), (-1.0, 6.4)); 
    for x in (1.6, 4.2): hatch(ax, (x - .5, 6.0), (x + .5, 6.0), side=1, n=7); L(ax, (x, 6.0), (x, 5.4), lw=3, c="#777"); circ(ax, (x, 5.4), .5, fc="#E6EBF0"); dot(ax, (x, 5.4))
    circ(ax, (2.9, 3.9), .8, fc="#E6EBF0"); dot(ax, (2.9, 3.9)); L(ax, (2.1, 5.4), (2.1, 3.9), c=ORANGE); L(ax, (3.7, 5.4), (3.7, 3.9), c=ORANGE); L(ax, (2.9, 3.9), (2.9, 2.0), lw=2)
    L(ax, (1.1, 5.4), (1.1, 2.0), c=ORANGE); block(ax, 1.1, 3.4, .75, .5, "1 kg", LG, 9.5); block(ax, 1.1, 1.8, .75, .55, "2 kg", LG, 9.5); block(ax, 2.9, 1.7, .8, .6, "3 kg", LG, 9.5); L(ax, (4.7, 5.4), (4.7, .9), c=ORANGE); block(ax, 4.7, 3.0, .75, .65, "4 kg", LG, 9.5)
    circ(ax, (5.2, .9), .5, fc="#E6EBF0"); dot(ax, (5.2, .9)); L(ax, (5.2, .4), (6.6, .4), c=ORANGE); rect(ax, 6.6, 0, 1.0, .8, fc=LG); T(ax, 7.1, .4, "5 kg", fs=9.5); L(ax, (4.6, 0), (9.2, 0)); e = (7.6 + 1.6 * .5, .4 + 1.6 * .866); V(ax, (7.6, .4), e, RED, 2.6); L(ax, (7.6, .4), (8.6, .4), ls=":", c=GREY); ang(ax, (7.6, .4), .5, 0, 60, "60°", 1.5, fs=9.5); T(ax, 8.9, 1.9, "F = 100 N", RED, 10.5)
    for x, y, s in ((.75, 4.4, "T₂"), (.75, 2.6, "T₃"), (5.0, 4.4, "T₂"), (4.4, 1.8, "T₁"), (5.95, .68, "T₁"), (1.6, 4.62, "P₁"), (4.2, 4.68, "P₃"), (3.25, 4.2, "P₂"), (5.2, 1.65, "P₄")): T(ax, x, y, s, fs=10)
    V(ax, (6.6, -.25), (5.7, -.25), PURPLE, 2.2); T(ax, 6.0, -.5, "10 N", PURPLE, 10); T(ax, 3.2, -.75, "(a) The system", fs=10.5)
    c = (7.3, 4.4); block(ax, *c, .8, .7, "2 kg", LG, 10); V(ax, (7.3, 4.75), (7.3, 5.8), BLUE, 2.4); V(ax, (7.3, 4.05), (7.3, 3.0), RED, 2.4); T(ax, 7.65, 5.6, "T₃", BLUE); T(ax, 7.65, 3.2, "2g", RED); V(ax, (6.5, 4.0), (6.5, 4.8), GREEN, 1.8); T(ax, 6.28, 4.4, "a", GREEN); T(ax, 7.3, 2.6, "(b) T₃ – 2g = 2a", fs=10.5)
    c = np.array([10.7, 4.2]); block(ax, *c, .9, .8, "5 kg", LG, 10); 
    for d, s, k, off in (((0, 1), "N", BLUE, (0, .2)), ((0, -1), "5g", RED, (.35, .1)), ((-1, 0), "T₁", ORANGE, (.1, .25)), ((1, 0), "F cos 60°", GREEN, (-.1, -.28))): d = np.array(d, float); V(ax, c + d * .45, c + d * 1.45, k, 2.4); T(ax, *(c + d * 1.45 + off), s, k, 10.5)
    V(ax, c + (.25, .4), c + (.25, 1.2), GREEN, 2.2); T(ax, c[0] + .95, c[1] + 1.15, "F sin 60°", GREEN, 10.5); V(ax, c + (-.45, -.22), c + (-1.2, -.22), PURPLE, 2); T(ax, c[0] - 1.1, c[1] - .5, "10 N", PURPLE, 10); T(ax, 10.7, 2.05, "(c) FBD of 5 kg", fs=10.5); return save(fig, path)


def atwood(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 4.8)); hatch(ax, (2.0, 4.5), (4.0, 4.5), side=1, n=9); L(ax, (3, 4.5), (3, 3.6), lw=3, c="#777"); circ(ax, (3, 3.6), .65, fc="#E6EBF0"); dot(ax, (3, 3.6)); L(ax, (2.35, 3.6), (2.35, 1.9)); L(ax, (3.65, 3.6), (3.65, 1.3)); block(ax, 2.35, 1.6, .7, .6, "m₁", LG); block(ax, 3.65, .9, .9, .85, "m₂", LO if "LO" in globals() else LR); V(ax, (1.7, 1.2), (1.7, 2.1), GREEN); T(ax, 1.45, 1.6, "a", GREEN); V(ax, (4.45, 1.4), (4.45, .5), GREEN); T(ax, 4.7, .95, "a", GREEN); T(ax, 2.05, 2.7, "T"); T(ax, 3.95, 2.7, "T"); T(ax, 3, -.65, "(a) Atwood machine, m₂ > m₁", fs=10.5)
    for x, r, s, g, d in ((7.2, .32, "m₁", "m₁g", 1), (10.2, .45, "m₂", "m₂g", -1)): c = (x, 2.1); circ(ax, c, r, fc=LB); V(ax, (x, 2.1 + r), (x, 4.1), BLUE, 2.4); V(ax, (x, 2.1 - r), (x, .9 if d > 0 else .1), RED, 2.4); T(ax, x + .3, 3.9, "T", BLUE); T(ax, x + .5, 1.1 if d > 0 else .4, g, RED); T(ax, x, 2.1, s); V(ax, (x - .8, 2.1 - .4 * d), (x - .8, 2.1 + .4 * d), GREEN); T(ax, x - 1.05, 2.1, "a", GREEN); T(ax, x, -.65, "(b) T – m₁g = m₁a" if d > 0 else "(c) m₂g – T = m₂a", fs=10.5)
    return save(fig, path)


def headon(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 2.4))
    for x0, k in ((.5, 0), (4.5, 1), (8.4, 2)):
        L(ax, (x0 - .1, .6), (x0 + 3.2, .6), ls=":", c=GREY); a, b = {0: (.5, 2.0), 1: (1.2, 1.88), 2: (1.0, 2.2)}[k]; circ(ax, (x0 + a, .6), .28, fc=LB); circ(ax, (x0 + b, .6), .4, fc=LR); T(ax, x0 + a, .6, "m₁", fs=9.5); T(ax, x0 + b, .6, "m₂", fs=9.5)
        if k == 0: V(ax, (x0 + .2, 1.3), (x0 + 1.4, 1.3), BLUE, 2.4); T(ax, x0 + .8, 1.6, "u₁", BLUE); V(ax, (x0 + 1.8, 1.3), (x0 + 2.4, 1.3), RED, 2.4); T(ax, x0 + 2.1, 1.6, "u₂", RED)
        if k == 1: V(ax, (x0 + 1.2, 1.3), (x0 + .4, 1.3), BLUE, 2.4); T(ax, x0 + .7, 1.65, "force on 1", BLUE, 10); V(ax, (x0 + 1.9, 1.3), (x0 + 2.7, 1.3), RED, 2.4); T(ax, x0 + 2.45, 1.65, "force on 2", RED, 10)
        if k == 2: V(ax, (x0 + 1.0, 1.3), (x0 + .2, 1.3), BLUE, 2.4); T(ax, x0 + .6, 1.6, "v₁", BLUE); V(ax, (x0 + 2.0, 1.3), (x0 + 3.1, 1.3), RED, 2.4); T(ax, x0 + 2.5, 1.6, "v₂", RED)
        T(ax, x0 + 1.5, -.5, ("(a) Before", "(b) During impact", "(c) After")[k], fs=10.5)
    return save(fig, path)


def cases(path):
    fig, ax = canvas(W, None, (0, 12), (-.3, 4.5)); T(ax, 3.9, 4.25, "before"); T(ax, 8.9, 4.25, "after")
    for y, r1, r2, s, v1, v2, a, b in ((3.3, .3, .3, "equal masses", 0, 1, "stops", "u₁"), (1.9, .5, .18, "heavy hits light", 1, 2, "≈ u₁", "≈ 2u₁"), (.5, .18, .5, "light hits heavy", -1, 0, "≈ –u₁", "≈ 0")):
        T(ax, 1.0, y, s, GREY, 10.5); circ(ax, (3.0, y), r1, fc=LB); circ(ax, (5.0, y), r2, fc=LR); V(ax, (3.0 + r1, y), (4.1 + r1 * .3, y), BLUE, 2.4); T(ax, 3.75, y + .3, "u₁", BLUE); T(ax, 5.0, y - r2 - .2, "at rest", fs=9.5); L(ax, (6.3, y - .5), (6.3, y + .5), c=GREY, ls=":"); circ(ax, (8.2, y), r1, fc=LB); circ(ax, (9.6, y), r2, fc=LR)
        if v1: V(ax, (8.2 + r1 * v1, y), (8.2 + (r1 + .55) * v1, y), BLUE, 2.4)
        if v2: V(ax, (9.6 + r2, y), (9.6 + r2 + .7 * v2, y), RED, 2.4)
        T(ax, 8.0 if v1 >= 0 else 7.5, y + r1 + .22, a, BLUE, 10); T(ax, 10.3 if v2 else 10.55, y + .3, b, RED, 10)
    return save(fig, path)


def oblique(path):
    fig, ax = canvas(6.4, None, (-3.6, 4.4), (-2.7, 2.8)); a, b = (-.9, 0), (1.2, 0); circ(ax, a, .9, fc=LB); circ(ax, b, 1.2, fc=LR); L(ax, (-3.4, 0), (3.6, 0), ls="-.", c=GREY); L(ax, (0, -2.3), (0, 2.3), ls="--", c=GREY); T(ax, 3.75, .25, "line of\nimpact", GREY, 10); T(ax, .1, -2.5, "common tangent", GREY, 10)
    V(ax, pt(a, 2.5, 155), pt(a, .06, 155), BLUE, 2.2); T(ax, -3.2, 1.35, r"$\vec{u_1}$", BLUE, 14); V(ax, a, pt(a, 2.3, -65), RED, 2.2); T(ax, -.45, -2.1, r"$\vec{v_1}$", RED, 14); V(ax, pt(b, 2.5, 105), pt(b, .06, 105), BLUE, 2.2); T(ax, .95, 2.45, r"$\vec{u_2}$", BLUE, 14); V(ax, b, pt(b, 2.4, -42), RED, 2.2); T(ax, 3.2, -1.65, r"$\vec{v_2}$", RED, 14)
    ang(ax, a, .5, 155, 180, "α₁", 1.35); ang(ax, a, .45, -65, 0, "β₁", 1.5); ang(ax, b, .42, 105, 180, "α₂", 1.55); ang(ax, b, .55, -42, 0, "β₂", 1.45); dot(ax, a, b); T(ax, a[0] + .1, .22, "m₁", fs=10); T(ax, b[0] + .3, .25, "m₂", fs=10); return save(fig, path)


def impulse(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 3.9)); o = (.9, .3); axes(ax, o, 4.5, 3.3, "t", "F"); t = np.linspace(1.0, 3.2, 100); f = 2.8 * np.sin(np.pi * (t - 1.0) / 2.2)**2; ax.fill_between(o[0] + t, o[1], o[1] + f, color=LY); curve(ax, o[0] + t, o[1] + f, BLUE, 2.4); T(ax, 3.0, 1.1, "area = J", fs=10.5); dim(ax, (1.9, .05), (4.1, .05), "Δt"); T(ax, 3.0, -.65, "(a) Impulse = area under F–t curve", fs=10.5)
    o = (7.0, .3); axes(ax, o, 4.7, 3.3, "t", "F")
    for w, h, c, s, p in ((1.0, 2.9, RED, "hard ball", (8.75, 3.0)), (3.4, .853, GREEN, "soft ball / hands\ndrawn back", (10.6, 1.65))): t = np.linspace(0, w, 80); curve(ax, o[0] + .4 + t, o[1] + h * np.sin(np.pi * t / w)**2, c, 2.4); T(ax, *p, s, c, 10.5)
    T(ax, 9.3, -.65, "(b) Same area: longer time, smaller force", fs=10.5); return save(fig, path)


def torque(path):
    fig, ax = canvas(W, None, (0, 12), (-3.3, 4.0))
    # door
    L(ax, (.7, .6), (.7, 3.4), lw=4, c="#777"); rect(ax, .7, .7, 2.0, 2.6, fc="#EAD7B7"); V(ax, (3.6, 1.4), (2.6, 2.0), RED, 2.6); T(ax, 3.6, 1.1, "F", RED); T(ax, .45, 3.7, "hinges", fs=10); dim(ax, (.7, .35), (2.6, .35), "r"); T(ax, 1.8, -.2, "(a) Opening a door", fs=10.5)
    for x, s, k in ((6.0, "(b) Anticlockwise: torque outward", 1), (10.0, "(c) Clockwise: torque inward", -1)):
        O = np.array([x - .8, 1.4]); t = np.linspace(0, 2 * np.pi, 100); poly(ax, [(x + (1.5 + .12 * np.sin(3 * a)) * np.cos(a), 1.8 + (1.2 + .12 * np.cos(2 * a)) * np.sin(a)) for a in t], fc=LB); P = O + np.array([1.7, .75]); V(ax, O, P, INK, 2.2); d = np.array([-.55, .95]) if k > 0 else np.array([.75, -.95]); V(ax, P, P + 1.15 * d, RED, 2.6); u = (P - O) / np.hypot(*(P - O)); L(ax, P, P + 1.0 * u, ls=":", c=GREY); circ(ax, O, .15, fc="white", lw=1.6, z=5)
        if k > 0: dot(ax, O, r=5, z=6)
        else: L(ax, O - (.1, .1), O + (.1, .1), z=6, lw=1.5); L(ax, O - (.1, -.1), O + (.1, -.1), z=6, lw=1.5)
        a1, a2 = np.degrees(np.arctan2(u[1], u[0])), np.degrees(np.arctan2(d[1], d[0])); ang(ax, P, .42, min(a1, a2), max(a1, a2), "θ", 1.9 if k > 0 else 2.0); T(ax, *(O + (.75, .05)), r"$\vec{r}$", fs=14); T(ax, *(P + 1.15 * d + ((.3, .0) if k > 0 else (-.35, .0))), r"$\vec{F}$", RED, 14); T(ax, O[0] - .3, O[1] - .15, "O"); T(ax, x, -.2, s, fs=10.5)
    y = -1.7; V(ax, (1.0, y), (3.0, y), INK, 2); [L(ax, (1.0 + .13 * i - .15, y + .16), (1.0 + .13 * i, y), (1.0 + .13 * i - .15, y - .16), lw=1.4) for i in range(4)]; T(ax, 2, -2.7, "arrow in the plane", fs=10.5)
    for x, s, dd, cr in ((4.9, "tip seen:\nout of the paper", 1, 0), (7.6, "feathers seen:\ninto the paper", 0, 1), (10.4, "perpendicular\nto the paper", 1, 1)):
        circ(ax, (x, y), .38, lw=2.4)
        if cr: L(ax, (x - .27, y - .27), (x + .27, y + .27), lw=2.4); L(ax, (x - .27, y + .27), (x + .27, y - .27), lw=2.4)
        if dd: dot(ax, (x, y), r=10)
        T(ax, x, -2.75, s, fs=10.5)
    return save(fig, path)


def couple(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 4.2)); y1, y2 = 3.2, .8; L(ax, (.3, y1), (5.6, y1), ls="--", c=GREY); L(ax, (.3, y2), (5.6, y2), ls="--", c=GREY); A, B = np.array([3.9, y1]), np.array([2.3, y2]); V(ax, A, A + (1.4, 0), RED, 2.8); V(ax, B, B - (1.4, 0), RED, 2.8); V(ax, B, A, BLUE, 2.2); T(ax, 5.1, 3.5, r"$\vec{F_1}$", RED, 14); T(ax, 1.1, .45, r"$\vec{F_2}$", RED, 14); T(ax, 3.45, 1.75, r"$\vec{r_{12}}$", BLUE, 14); ang(ax, B, .55, 0, 56.3, "α", 1.4); dim(ax, (1.0, y2), (1.0, y1), "r"); T(ax, 3.0, 3.85, "line of action of F₁", GREY, 10); T(ax, 4.4, .45, "line of action of F₂", GREY, 10); T(ax, 3.0, -.7, "(a) Torque of a couple = r F", fs=10.5)
    # axis inside / outside
    for x, ya, s in ((6.4, 2.2, "(b) Axis between"), (9.4, .2, "(c) Axis outside")):
        rect(ax, x, .8, 2.0, 2.2, fc=LY); V(ax, (x + 1.4, 3.0), (x + 2.5, 3.0), RED, 2.4); V(ax, (x + .6, .8), (x - .3 if ya > .5 else x - .3, .8), RED, 2.4); T(ax, x + 2.2, 3.3, "F", RED); T(ax, x - .15, .5 if ya > .5 else 1.1, "–F", RED); circ(ax, (x + 1.0, ya), .15, fc="white", z=5); L(ax, (x + .9, ya - .1), (x + 1.1, ya + .1), z=6, lw=1.4); L(ax, (x + .9, ya + .1), (x + 1.1, ya - .1), z=6, lw=1.4)
        if ya > .5: L(ax, (x + 1.0, ya), (x + 1.5, ya), ls=":", c=GREY); dim(ax, (x + 1.45, ya), (x + 1.45, 3.0), "x"); dim(ax, (x + 1.45, .8), (x + 1.45, ya), "y")
        else: L(ax, (x + 1.0, ya), (x + 2.0, ya), ls=":", c=GREY); dim(ax, (x + 1.75, ya), (x + 1.75, 3.0), "q"); dim(ax, (x + .75, ya), (x + .75, .8), "p"); L(ax, (x + .6, ya), (x + 1.0, ya), ls=":", c=GREY)
        T(ax, x + 1.0, -.7, s, fs=10.5)
    return save(fig, path)


def equil(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 2.6)); 
    for x0, k, s, t in ((.4, -1, "(a) Stable", "P.E. minimum"), (4.4, 1, "(b) Unstable", "P.E. maximum"), (8.4, 0, "(c) Neutral", "P.E. constant")):
        x = np.linspace(-1.6, 1.6, 80); y = .8 + k * .75 * np.exp(-(x / .62)**2) + (.45 if k < 0 else 0); curve(ax, x0 + 1.6 + x, y, INK, 2.4); yb = .8 + k * .75 + (.45 if k < 0 else 0) + .19; circ(ax, (x0 + 1.6, yb), .17, fc=RED)
        if k < 0: V(ax, (x0 + 1.0, .95), (x0 + 1.4, .72), GREEN, 1.8); V(ax, (x0 + 2.2, .95), (x0 + 1.8, .72), GREEN, 1.8)
        elif k > 0: V(ax, (x0 + 1.9, 1.75), (x0 + 2.45, 1.3), GREEN, 1.8); V(ax, (x0 + 1.3, 1.75), (x0 + .75, 1.3), GREEN, 1.8)
        else: circ(ax, (x0 + 2.6, yb), .17, ls="--", ec=GREY); circ(ax, (x0 + .6, yb), .17, ls="--", ec=GREY)
        T(ax, x0 + 1.6, -.3, s, fs=10.5); T(ax, x0 + 1.6, -.75, t, GREY, 10.5)
    return save(fig, path)


def plank(path):
    fig, ax = canvas(W, None, (0, 12), (-1.1, 4.6)); hatch(ax, (.6, 4.0), (5.4, 4.0), side=1, n=20); 
    for x, s in ((1.0, "T₁"), (5.0, "T₂")): L(ax, (x, 4.0), (x, 1.0), lw=1.6); V(ax, (x, 1.0), (x, 2.2), BLUE, 2.4); T(ax, x + .35, 2.0, s, BLUE)
    rect(ax, .7, .75, 4.6, .25, fc="#D9B382"); man(ax, 3.8, 1.0, 1.4); V(ax, (3.0, .75), (3.0, -.2), RED, 2.4); V(ax, (3.8, .75), (3.8, -.45), RED, 2.4); T(ax, 2.55, -.1, "300 N", RED, 10); T(ax, 4.35, -.35, "500 N", RED, 10); dim(ax, (1.0, 3.3), (3.0, 3.3), "1 m"); dim(ax, (3.0, 2.75), (3.8, 2.75), "x"); L(ax, (3.0, 3.4), (3.0, 1.0), ls=":", c=GREY); L(ax, (3.8, 2.85), (3.8, 2.4), ls=":", c=GREY); T(ax, .75, 1.3, "A"); T(ax, 3, -.85, "(a) Example 4.10", fs=10.5)
    A = np.array([9.0, 3.9]); h = 3.6; w = h * np.tan(np.radians(20)); B, C = A + (-w, -h), A + (w, -h); L(ax, A, B, lw=2.6); L(ax, A, C, lw=2.6); L(ax, (B + A) / 2, (C + A) / 2, lw=2.2, c=ORANGE); L(ax, (6.9, .3), (11.1, .3)); V(ax, B, B + (0, 1.2), BLUE, 2.4); V(ax, C, C + (0, 1.2), BLUE, 2.4); T(ax, B[0] - .3, 1.3, "N", BLUE); T(ax, C[0] + .3, 1.3, "N", BLUE); V(ax, A, A - (0, 1.2), RED, 2.4); T(ax, 9.3, 2.35, "W", RED) if False else T(ax, 9.0, 2.45, "W", RED); M = (A + B) / 2; V(ax, M, M + (.55, 0), ORANGE, 2.4); M2 = (A + C) / 2; V(ax, M2, M2 - (.55, 0), ORANGE, 2.4); T(ax, 9.0, 1.85, "T   T", ORANGE, 10.5); T(ax, 7.75, 3.1, "½ m", fs=10); T(ax, 7.35, 1.6 + .4, "½ m", fs=10); ang(ax, A, .75, 250, 290, None); T(ax, 9.65, 3.5, "40°", fs=10); T(ax, 9, -.85, "(b) Example 4.11: ladder with cross bar", fs=10.5); return save(fig, path)


def cmdef(path):
    fig, ax = canvas(5.2, None, (-3.0, 4.2), (-1.8, 3.2)); V(ax, (0, 0), (3.6, 0), GREY, 1.3); V(ax, (0, 0), (0, 2.9), GREY, 1.3); V(ax, (0, 0), (-1.4, -1.3), GREY, 1.3); T(ax, 3.75, -.2, "x"); T(ax, -.2, 2.9, "y"); T(ax, -1.6, -1.35, "z"); T(ax, .15, -.25, "O")
    for p, s, r in (((2.6, 2.3), "m₁", .16), ((1.4, -1.2), "m₂", .13), ((-1.7, 1.6), "mₙ", .14)): V(ax, (0, 0), p, BLUE, 1.6); circ(ax, p, r, fc=ORANGE, z=5); T(ax, p[0] + .4, p[1] + .15, s)
    V(ax, (0, 0), (1.7, .95), RED, 2.6); dot(ax, (1.7, .95), c=RED, r=8); T(ax, 2.4, .95, "c.m.", RED); T(ax, 1.2, .4, r"$\vec{r}$", RED, 14); T(ax, 1.1, 1.45, r"$\vec{r_1}$", BLUE, 13); T(ax, 1.05, -.55, r"$\vec{r_2}$", BLUE, 13); T(ax, -.75, 1.15, r"$\vec{r_n}$", BLUE, 13); return save(fig, path)


def cmtab(path):
    fig, ax = canvas(W, None, (0, 13), (-.2, 7.6)); t = np.radians(np.linspace(0, 180, 60)); 
    def base(x, y, w=1.3): L(ax, (x - w, y), (x + w, y), c=GREY, lw=1.1); L(ax, (x, y), (x, y + 2.35), c=GREY, lw=1.1, ls="-.")
    def cm(x, y, s): dot(ax, (x, y), c=RED, r=7); T(ax, x + .12, y, s, RED, 10, ha="left", bg="white")
    X = [1.6, 4.9, 8.2, 11.4]; y = 4.9
    base(X[0], y); poly(ax, [(X[0] - .9, y), (X[0] + .9, y), (X[0], y + 1.95)], fc=LB); cm(X[0], y + .65, "H/3"); T(ax, X[0], y - .5, "isosceles triangle\n(height H)", fs=10)
    x = X[1] - 1.0; poly(ax, [(x, y), (x + 2.1, y), (x, y + 1.8)], fc=LB); dot(ax, (x + .7, y + .6), c=RED, r=7); T(ax, x + 1.75, y + 1.15, "(p/3, q/3)", RED, 10); T(ax, x + 1.0, y - .17, "p", fs=10); T(ax, x - .2, y + .9, "q", fs=10); T(ax, X[1], y - .55, "right-angled triangle", fs=10)
    R = 1.15; base(X[2], y); curve(ax, X[2] + R * np.cos(t), y + R * np.sin(t), BLUE, 3); cm(X[2], y + 2 * R / np.pi, "2R/π"); T(ax, X[2], y - .5, "semicircular ring", fs=10)
    base(X[3], y); poly(ax, list(zip(X[3] + R * np.cos(t), y + R * np.sin(t))), fc=LB); cm(X[3], y + 4 * R / 3 / np.pi, "4R/3π"); T(ax, X[3], y - .5, "semicircular disc", fs=10)
    y = 1.0
    for i, (s, k, fc) in enumerate((("hemispherical shell", .5, "none"), ("solid hemisphere", .375, "#BFD4EA"))):
        base(X[i], y); ell(ax, (X[i], y), 2 * R, .5, fc=fc); curve(ax, X[i] + R * np.cos(t), y + R * np.sin(t), INK, 2); 
        if i: poly(ax, list(zip(X[i] + R * np.cos(t), y + R * np.sin(t))), fc="#BFD4EA", z=1)
        cm(X[i], y + k * R, ("R/2", "3R/8")[i]); T(ax, X[i], y - .6, s, fs=10)
    for i, (s, k, fc) in enumerate((("hollow cone", 1 / 3, "none"), ("solid cone", .25, "#BFD4EA"))):
        x = X[i + 2]; base(x, y); poly(ax, [(x - .9, y), (x + .9, y), (x, y + 2.0)], fc=fc, ec="none", z=1); L(ax, (x - .9, y), (x, y + 2.0), (x + .9, y)); ell(ax, (x, y), 1.8, .42, fc=fc); cm(x, y + 2 * k, ("h/3", "h/4")[i]); T(ax, x, y - .6, s + " (height h)", fs=10)
    return save(fig, path)


def cmex(path):
    fig, ax = canvas(W, None, (0, 13), (-1.2, 5.3)); s = .82; o = (.7, .3)
    N_ = {1: (0, 4), 2: (1, 4), 3: (2, 4), 4: (0, 3), 5: (0, 2), 6: (1, 2), 7: (0, 1), 8: (0, 0), 9: (1, 0), 10: (2, 0)}
    for n, (i, j) in N_.items(): rect(ax, o[0] + s * i, o[1] + s * j, s, s, fc=LB, lw=1, ec=GREY); T(ax, o[0] + s * (i + .5), o[1] + s * (j + .5) + .16, str(n), fs=9.5); dot(ax, (o[0] + s * (i + .5), o[1] + s * (j + .5) - .12), r=3)
    c = (o[0] + s * .5 + .7 * s, o[1] + s * 2.5 - .12); dot(ax, c, c=RED, r=8); T(ax, c[0] + 1.55, c[1], "c.m. (0.7, 0)", RED, 10); dim(ax, (.7, 4.7), (.7 + 3 * s, 4.7), "3 cm"); dim(ax, (.35, .3), (.35, .3 + 5 * s), "5"); T(ax, 2.0, -.8, "(a) Example 4.12", fs=10.5)
    C, B = np.array([5.3, 1.1]), np.array([8.1, 1.1]); A = C + np.array([1.4, 1.4 * 3**.5]); poly(ax, [A, B, C], lw=1.2); 
    for p, r, t, d in ((A, .22, "A  m", (.6, .15)), (B, .42, "B  4m", (0, -.65)), (C, .62, "C  9m", (0, -.85))): circ(ax, p, r, fc=LG); T(ax, *(p + d), t, fs=10); dot(ax, p, r=3)
    g = C + np.array([45 / 14, 10 * 3**.5 / 28]) * .28; dot(ax, g, c=RED, r=8); T(ax, g[0] + .55, g[1] + .28, "c.m.", RED, 10); T(ax, 6.7, -.8, "(b) Example 4.13", fs=10.5)
    O = np.array([11.0, 2.4]); r = .8; circ(ax, O, 2 * r, fc=LP if "LP" in globals() else LB); circ(ax, O + (r, 0), r, fc="white"); dot(ax, O, O + (r, 0)); T(ax, O[0] - .1, O[1] + .28, "O"); T(ax, O[0] + r, O[1] + .28, "D"); dot(ax, O - (r / 3, 0), c=RED, r=8); T(ax, O[0] - .55, O[1] - .3, "c.m.", RED, 10); T(ax, O[0] - .3, O[1] - 1.2, "3m", fs=10); dim(ax, (O[0] - 2 * r, 4.35), (O[0], 4.35), "2r"); T(ax, 11, .35, "OC = r/3", RED, 10.5); T(ax, 11, -.8, "(c) Example 4.14", fs=10.5); return save(fig, path)


def cg(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 4.6)); t = np.linspace(0, 2 * np.pi, 160); shp = np.stack([(1 + .28 * np.cos(2 * t + .4) + .12 * np.sin(3 * t)) * np.cos(t), (1 + .28 * np.cos(2 * t + .4) + .12 * np.sin(3 * t)) * np.sin(t)], 1) * 1.15
    x, y = shp.T; A = .5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y); k = x * np.roll(y, -1) - np.roll(x, -1) * y; c = np.array([np.sum((x + np.roll(x, -1)) * k), np.sum((y + np.roll(y, -1)) * k)]) / (6 * A); shp = shp - c; i1, i2 = 35, 100
    for x0, i, s in ((1.8, i1, "(a) Hung from P"), (5.2, i2, "(b) Hung from Q")):
        p = shp[i] * .9; a = np.pi / 2 - np.arctan2(p[1], p[0]); Rm = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]]); S = shp @ Rm.T; top = np.array([x0, 3.7]); ctr = top - Rm @ p; poly(ax, S + ctr, fc=LB); hatch(ax, (x0 - .6, 4.2), (x0 + .6, 4.2), side=1, n=7); L(ax, (x0, 4.2), top, lw=1.4); V(ax, top, (x0, .5), RED, 1.6, ls="--"); P1, P2 = Rm @ (shp[i1] * .9) + ctr, Rm @ (shp[i2] * .9) + ctr; dot(ax, P1, P2)
        if i == i2: d = ctr - P1; L(ax, P1, P1 + 1.9 * d, c=GREY, ls="--"); dot(ax, ctr, c=RED, r=8); T(ax, ctr[0] - .45, ctr[1] + .05, "c.g.", RED)
        for q, n in ((P1, "P"), (P2, "Q")): u = (q - ctr) / np.hypot(*(q - ctr)); T(ax, *(q - .1 * u + np.array([.27, 0.02])), n, fs=10)
        T(ax, x0, .15, "plumb line", RED, 10); T(ax, x0, -.6, s, fs=10.5)
    # high jumper
    L(ax, (7.6, .4), (7.6, 3.6), lw=3, c="#888"); L(ax, (11.4, .4), (11.4, 3.6), lw=3, c="#888"); L(ax, (7.6, 2.4), (11.4, 2.4), lw=2.4, c=ORANGE); a = np.radians(np.linspace(200, -20, 60)); X, Y = 9.5 + 1.35 * np.cos(a), 1.75 + 1.25 * np.sin(a); curve(ax, X, Y, "#444", 7); circ(ax, (X[0] - .1, Y[0] - .3), .24, fc="#EFC9A8"); L(ax, (X[-1], Y[-1]), (X[-1] + .1, Y[-1] - .55), c="#444", lw=5); dot(ax, (9.5, 2.05), c=RED, r=8); T(ax, 9.5, 1.7, "c.g. below the bar", RED, 10); T(ax, 11.0, 2.65, "bar", ORANGE, 10); T(ax, 9.5, -.6, "(c) High jumper (Fosbury flop)", fs=10.5); return save(fig, path)


def exfig(path):
    fig, ax = canvas(W, None, (0, 13), (-1.2, 3.8)); rect(ax, 1.2, 1.5, 3.0, .2, fc="#D9B382"); L(ax, (1.6, 1.5), (1.6, -.3), lw=2.4); L(ax, (3.8, 1.5), (3.8, -.3), lw=2.4); rect(ax, 2.0, 1.7, 1.4, .8, fc=LB); T(ax, 2.7, 2.1, "35 kg wt", fs=10)
    for x, k, s, h in ((1.0, 1, "20 kg", .3), (4.4, -1, "2 kg pan", .3)): circ(ax, (x, 1.75), .22, fc="#DDD"); L(ax, (2.0 if k > 0 else 3.4, 1.97), (x, 1.97)); L(ax, (x - .22 * k, 1.75), (x - .22 * k, .75)); block(ax, x - .22 * k, .5, .85 if k > 0 else 1.15, .5, s, LG if k > 0 else LR, 9)
    T(ax, 2.7, -.75, "(a) Q3 (iv)", fs=10.5)
    L(ax, (5.9, 2.0), (8.7, 2.0), lw=5, c="#C8935A"); k = 1.4; x0 = 5.9
    for x in (.5, 1.5): poly(ax, [(x0 + k * x, 1.95), (x0 + k * x - .2, 1.4), (x0 + k * x + .2, 1.4)], fc="#999"); L(ax, (x0 + k * x - .4, 1.4), (x0 + k * x + .4, 1.4))
    man(ax, x0 + k * 1.75, 2.05, 1.1); V(ax, (x0 + k, 1.95), (x0 + k, .7), RED); T(ax, x0 + k - .1, .45, "200 N", RED, 10); V(ax, (x0 + k * 1.75, 1.3), (x0 + k * 1.75, .3), RED); T(ax, x0 + k * 1.75 + .35, .05, "400 N", RED, 10); T(ax, x0 + .7, 2.35, "1.25 m walked", fs=9.5); T(ax, 7.3, -.75, "(b) Q3 (xiv)", fs=10.5)
    k = 1.55; w = (11.9, .1); hatch(ax, (11.9, .1), (11.9, 3.3), side=-1, n=14); L(ax, (9.3, .1), (11.9, .1), lw=2); b = np.array([11.9 - 1.2 * k, .1]); tp = np.array([11.9, .1 + 1.6 * k]); L(ax, b, tp, lw=3, c="#C8935A"); V(ax, tp, tp - (1.0, 0), BLUE); T(ax, 10.75, 2.85, "R = 150 N", BLUE, 10); V(ax, b, b + (0, 1.1), BLUE); T(ax, b[0] - .55, 1.15, "300 N", BLUE, 10); V(ax, b - (.75, .0), b, GREEN); T(ax, b[0] - .4, -.2, "150 N", GREEN, 10); m = b + .5 * (tp - b); V(ax, m, m - (0, .85), RED); T(ax, m[0] + .1, m[1] - 1.02, "100", RED, 10); m = b + .75 * (tp - b); V(ax, m, m - (0, 1.2), RED); T(ax, m[0] + .1, m[1] - 1.38, "200", RED, 10); T(ax, 11.0, -.75, "(c) Q3 (xv)", fs=10.5); return save(fig, path)


ALL = dict(pairs=pairs, frames=frames, lift=lift, three=three, work=work, system=system, atwood=atwood, headon=headon, cases=cases, oblique=oblique, impulse=impulse, torque=torque, couple=couple, equil=equil, plank=plank, cmdef=cmdef, cmtab=cmtab, cmex=cmex, cg=cg, exfig=exfig)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
