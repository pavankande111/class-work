"""Diagrams for Notes - Std 10 Geometry, Ch 3 Circle."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
import numpy as np
from ng01_figs import poly, lab, canvas, RED, BLUE, GREEN, GREY, ORANGE

def circ(ax, c, r, col=INK, lw=2): ax.add_patch(plt.Circle(c, r, fill=False, ec=col, lw=lw))
def pt(c, r, deg): a = np.radians(deg); return (c[0] + r * np.cos(a), c[1] + r * np.sin(a))
def seg(ax, p, q, c=INK, lw=1.8, ls="-"): ax.plot(*zip(p, q), color=c, lw=lw, ls=ls)
def dot(ax, p): ax.plot(*p, "o", color=INK, ms=3.5)
def sec(E, deg, c, r):
    """intersections of the line from E in direction deg with the circle: (near, far)"""
    u = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))]); f = np.array(E) - np.array(c)
    b = f @ u; disc = b * b - (f @ f - r * r); assert disc > 0
    t1, t2 = -b - np.sqrt(disc), -b + np.sqrt(disc); return tuple(np.array(E) + t1 * u), tuple(np.array(E) + t2 * u)
def rtmark(ax, p, a, b, s=0.2):
    p, a, b = map(np.array, (p, a, b)); u = (a - p) / np.hypot(*(a - p)) * s; v = (b - p) / np.hypot(*(b - p)) * s
    ax.plot([p[0] + u[0], p[0] + u[0] + v[0], p[0] + v[0]], [p[1] + u[1], p[1] + u[1] + v[1], p[1] + v[1]], color=INK, lw=1.2)
def cap(ax, x, y, s, col=RED): ax.text(x, y, s, ha="center", va="center", fontsize=10, color=col, fontweight="bold")


def tangent(path):
    fig, ax = canvas(8.8, 3.9, (-3.0, 12.0), (-3.0, 3.2))
    O = (0.0, 0.0); r = 2.0; P = pt(O, r, -90); circ(ax, O, r); seg(ax, (-2.9, -2), (2.9, -2), BLUE, 2); seg(ax, O, P, RED, 2)
    rtmark(ax, P, O, (1, -2)); dot(ax, O)
    lab(ax, O, "O", -0.05, 0.3); lab(ax, P, "P", 0.0, -0.35); lab(ax, (2.6, -2), "l", 0.15, 0.3)
    cap(ax, 0, -2.75, "tangent l perpendicular to radius OP", BLUE)
    C = (7.0, 0.0); r2 = 1.6; D = (11.4, 0.0); al = np.degrees(np.arccos(r2 / 4.4)); circ(ax, C, r2)
    Pp, Qq = pt(C, r2, al), pt(C, r2, -al); assert abs(np.dot(np.subtract(D, Pp), np.subtract(C, Pp))) < 1e-9
    seg(ax, D, Pp, BLUE, 2); seg(ax, D, Qq, BLUE, 2); seg(ax, C, Pp, RED, 1.6); seg(ax, C, Qq, RED, 1.6); seg(ax, C, D, GREY, 1.2, "--"); dot(ax, C)
    rtmark(ax, Pp, C, D, 0.2); rtmark(ax, Qq, C, D, 0.2)
    for p, s, d in [(C, "A", (-0.3, 0)), (Pp, "P", (0.0, 0.32)), (Qq, "Q", (0.0, -0.32)), (D, "D", (0.35, 0))]: lab(ax, p, s, *d)
    cap(ax, 7.8, -2.75, "tangent segments DP = DQ", BLUE)
    return save(fig, path)


def touching(path):
    fig, ax = canvas(9.0, 3.2, (-3.0, 14.6), (-3.2, 3.0))
    X, Z, Y = (0.0, 0.0), (3.2, 0.0), (2.0, 0.0); circ(ax, X, 2.0); circ(ax, Z, 1.2); seg(ax, (2.0, -2.5), (2.0, 2.5), BLUE, 2); seg(ax, X, Z, RED, 1.2, "--")
    for p, s, d in [(X, "X", (0, 0.35)), (Z, "Z", (0, 0.35)), (Y, "Y", (0.3, -0.3))]: lab(ax, p, s, *d); dot(ax, p)
    cap(ax, 1.8, -2.9, "external: d(X,Z) = r₁ + r₂", RED)
    B, A, T = (8.6, 0.0), (9.8, 0.0), (11.0, 0.0); circ(ax, B, 2.4); circ(ax, A, 1.2); seg(ax, (11.0, -2.6), (11.0, 2.6), BLUE, 2); seg(ax, B, T, RED, 1.2, "--")
    for p, s, d in [(B, "B", (-0.1, 0.35)), (A, "A", (0.0, 0.35)), (T, "T", (0.35, -0.3))]: lab(ax, p, s, *d); dot(ax, p)
    cap(ax, 10.0, -2.9, "internal: d(A,B) = r₁ − r₂", RED)
    return save(fig, path)


def inscribed(path):
    fig, ax = canvas(9.4, 3.6, (-2.6, 14.4), (-3.0, 2.7))
    # (a) central angle 2x and inscribed angle x
    O = (0.0, 0.0); r = 1.9; circ(ax, O, r); B, C, A = pt(O, r, 210), pt(O, r, 330), pt(O, r, 90)
    seg(ax, A, B); seg(ax, A, C); seg(ax, O, B, RED, 1.6); seg(ax, O, C, RED, 1.6); dot(ax, O)
    for p, s, d in [(A, "A", (0, 0.3)), (B, "B", (-0.3, -0.1)), (C, "C", (0.3, -0.1)), (O, "O", (0.0, 0.3))]: lab(ax, p, s, *d)
    cap(ax, 0.0, -0.62, "2x", RED); cap(ax, 0.0, 1.25, "x", BLUE); cap(ax, 0.0, -2.45, "∠BAC = ½ m(arc BC)", BLUE)
    # (b) angles in the same arc equal
    O2 = (5.4, 0.0); circ(ax, O2, r); P, R = pt(O2, r, 200), pt(O2, r, 340); Q, S, Tt = pt(O2, r, 100), pt(O2, r, 55), pt(O2, r, 270)
    for X_ in (Q, S): seg(ax, P, X_); seg(ax, R, X_)
    seg(ax, P, Tt, GREY, 1.4); seg(ax, R, Tt, GREY, 1.4)
    for p, s, d in [(P, "P", (-0.3, 0)), (R, "R", (0.3, 0)), (Q, "Q", (-0.1, 0.3)), (S, "S", (0.25, 0.25)), (Tt, "T", (0, -0.3))]: lab(ax, p, s, *d)
    cap(ax, 5.4, -2.75, "∠PQR = ∠PSR;  ∠PTR = 180° − x", BLUE)
    # (c) semicircle
    O3 = (10.8, 0.0); circ(ax, O3, r); A3, B3, C3 = pt(O3, r, 180), pt(O3, r, 0), pt(O3, r, 62)
    seg(ax, A3, B3, RED, 1.6); seg(ax, A3, C3); seg(ax, B3, C3); rtmark(ax, C3, A3, B3, 0.22); dot(ax, O3)
    for p, s, d in [(A3, "A", (-0.3, 0)), (B3, "B", (0.3, 0)), (C3, "C", (0, 0.3)), (O3, "O", (0, -0.3))]: lab(ax, p, s, *d)
    cap(ax, 10.8, -2.45, "angle in a semicircle = 90°", BLUE)
    return save(fig, path)


def cyclic(path):
    fig, ax = canvas(7.4, 4.3, (-3.6, 4.2), (-3.4, 2.6))
    O = (0.0, 0.0); r = 2.0; circ(ax, O, r)
    A, B, C, D = pt(O, r, 205), pt(O, r, 300), pt(O, r, 20), pt(O, r, 120); poly(ax, [A, B, C, D])
    u = np.subtract(C, B); u = u / np.hypot(*u); E = tuple(np.add(C, 1.1 * u)); seg(ax, C, E, RED, 1.8)
    for p, s, d in [(A, "A", (-0.3, -0.1)), (B, "B", (0.1, -0.35)), (C, "C", (0.35, -0.1)), (D, "D", (-0.05, 0.35)), (E, "E", (0.25, 0.25))]: lab(ax, p, s, *d)
    cap(ax, 0.0, -2.75, "∠A + ∠C = 180°,  ∠B + ∠D = 180°", BLUE); cap(ax, 0.0, -3.2, "exterior ∠DCE = ∠A (opposite interior angle)", RED)
    return save(fig, path)


def _chords_in(ax, O, r, lbl=True):
    circ(ax, O, r); A, B, C, D = pt(O, r, 150), pt(O, r, 350), pt(O, r, 55), pt(O, r, 250)
    from ng01_figs import line_int
    E = line_int(A, np.subtract(B, A), C, np.subtract(D, C)); seg(ax, A, B); seg(ax, C, D); return A, B, C, D, E

def _outside(ax, O, r):
    circ(ax, O, r); E = (O[0] + 4.3, O[1]); A, B = sec(E, 180 - 17, O, r); C, D = sec(E, 180 + 17, O, r); return E, A, B, C, D


def angles(path):
    fig, ax = canvas(10.6, 3.7, (-2.6, 17.6), (-3.3, 2.6))
    O = (0.0, 0.0); r = 1.9; A, B, C, D, E = _chords_in(ax, O, r)
    for p, s, d in [(A, "A", (-0.3, 0.1)), (B, "B", (0.3, -0.1)), (C, "C", (0.1, 0.3)), (D, "D", (-0.1, -0.3)), (E, "E", (0.1, 0.28))]: lab(ax, p, s, *d)
    cap(ax, 0.0, -2.5, "∠AEC = ½[m(arc AC) + m(arc DB)]", BLUE)
    O2 = (5.0, 0.0); E2, A2, B2, C2, D2 = _outside(ax, O2, r)
    # near points A (upper) , C (lower); far points B (upper) , D (lower)   (secant 1 is the upper one)
    if A2[1] < C2[1]: A2, C2, B2, D2 = C2, A2, D2, B2
    seg(ax, E2, B2); seg(ax, E2, D2)
    for p, s, d in [(E2, "E", (0.3, 0)), (A2, "A", (0.0, 0.3)), (B2, "B", (-0.1, 0.32)), (C2, "C", (0.0, -0.3)), (D2, "D", (-0.1, -0.32))]: lab(ax, p, s, *d)
    cap(ax, 6.3, -2.5, "∠BED = ½[m(arc BD) − m(arc AC)]", BLUE)
    O3 = (13.2, 0.0); circ(ax, O3, r); Bp, Ap, T, Dd = pt(O3, r, 270), pt(O3, r, 30), pt(O3, r, 150), pt(O3, r, 330)
    seg(ax, (O3[0] - 2.4, -r), (O3[0] + 2.6, -r), BLUE, 2); seg(ax, Bp, Ap); seg(ax, Ap, T, GREY, 1.4); seg(ax, T, Bp, GREY, 1.4)
    Cc = (O3[0] + 2.3, -r)
    for p, s, d in [(Bp, "B", (0, -0.32)), (Ap, "A", (0.3, 0.15)), (T, "T", (-0.3, 0.1)), (Dd, "D", (0.35, -0.1)), (Cc, "C", (0.0, -0.32))]: lab(ax, p, s, *d)
    cap(ax, 13.2, -3.0, "∠ABC = ½ m(arc ADB) = ∠ATB", BLUE)
    return save(fig, path)


def products(path):
    fig, ax = canvas(10.6, 3.7, (-2.6, 17.6), (-3.3, 2.6))
    O = (0.0, 0.0); r = 1.9; A, B, C, D, E = _chords_in(ax, O, r)
    for p, s, d in [(A, "A", (-0.3, 0.1)), (B, "B", (0.3, -0.1)), (C, "C", (0.1, 0.3)), (D, "D", (-0.1, -0.3)), (E, "E", (0.1, 0.28))]: lab(ax, p, s, *d)
    cap(ax, 0.0, -2.5, "AE × EB = CE × ED", BLUE)
    O2 = (5.0, 0.0); E2, A2, B2, C2, D2 = _outside(ax, O2, r); seg(ax, E2, B2); seg(ax, E2, D2)
    for p, s, d in [(E2, "E", (0.3, 0)), (A2, "A", (0.0, 0.3)), (B2, "B", (-0.1, 0.32)), (C2, "C", (0.0, -0.3)), (D2, "D", (-0.1, -0.32))]: lab(ax, p, s, *d)
    cap(ax, 6.2, -2.5, "EA × EB = EC × ED  (secant–secant)", BLUE)
    O3 = (13.2, 0.0); circ(ax, O3, r); E3 = (O3[0] + 4.0, 0.0); al = np.degrees(np.arccos(r / 4.0)); T = pt(O3, r, al)
    assert abs(np.dot(np.subtract(E3, T), np.subtract(O3, T))) < 1e-9
    P1, P2 = sec(E3, 180 - 9, O3, r); seg(ax, E3, T, RED, 2); seg(ax, E3, P2)
    for p, s, d in [(E3, "E", (0.3, 0)), (T, "T", (0.0, 0.32)), (P1, "A", (0.05, -0.33)), (P2, "B", (-0.3, -0.1))]: lab(ax, p, s, *d)
    cap(ax, 14.0, -2.5, "ET² = EA × EB  (tangent–secant)", RED)
    return save(fig, path)


ALL = dict(tangent=tangent, touching=touching, inscribed=inscribed, cyclic=cyclic, angles=angles, products=products)
