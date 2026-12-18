"""Diagrams for Notes - Std 10 Geometry, Ch 2 Pythagoras Theorem."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
import numpy as np
from ng01_figs import poly, lab, canvas, line_int, RED, BLUE, GREEN, GREY, ORANGE


def rt(ax, V, size=0.22):
    """right-angle mark at vertex V[0] with neighbours V[1], V[2]"""
    p, a, b = map(np.array, V); u = (a - p) / np.hypot(*(a - p)) * size; v = (b - p) / np.hypot(*(b - p)) * size
    ax.plot([p[0] + u[0], p[0] + u[0] + v[0], p[0] + v[0]], [p[1] + u[1], p[1] + u[1] + v[1], p[1] + v[1]], color=INK, lw=1.2)


def altitude(path):
    fig, ax = canvas(7.4, 4.0, (-0.9, 7.4), (-0.9, 4.4))
    A, C = (0.0, 0.0), (6.4, 0.0)                      # hypotenuse AC; right angle at B
    # choose B on circle with diameter AC so ∠B = 90°
    B = (2.0, np.sqrt(2.0 * 4.4)); D = (B[0], 0.0)
    assert abs(np.dot(np.subtract(A, B), np.subtract(C, B))) < 1e-9
    poly(ax, [A, B, C]); ax.plot(*zip(B, D), color=RED, lw=2); rt(ax, (B, A, C)); rt(ax, (D, B, C), 0.2)
    for p, s, d in [(A, "A", (-.3, -.2)), (B, "B", (0, .3)), (C, "C", (.3, -.2)), (D, "D", (0, -.3))]: lab(ax, p, s, *d)
    ax.text(3.2, -0.8, "ΔADB ~ ΔBDC ~ ΔABC     BD² = AD × DC", ha="center", fontsize=10.5, color=RED, fontweight="bold")
    return save(fig, path)


def special(path):
    fig, ax = canvas(8.6, 3.6, (-0.8, 11.6), (-1.0, 4.4))
    # 30-60-90
    L, M, N = (0.0, 0.0), (2.6, 0.0), (2.6, 2.6 * np.tan(np.pi / 3) * 0 + 1.5 * 0 + 0)  # placeholder
    hyp = 4.0; a30 = 2.0; a60 = 2 * np.sqrt(3)
    P1 = (0.0, 0.0); P2 = (a60, 0.0); P3 = (a60, a30)
    poly(ax, [P1, P2, P3]); rt(ax, (P2, P1, P3), 0.25)
    ax.text(P1[0] + 0.55, P1[1] + 0.08, "30°", fontsize=10, color=BLUE, fontweight="bold"); ax.text(P3[0] - 0.55, P3[1] - 0.55, "60°", fontsize=10, color=BLUE, fontweight="bold")
    ax.text((P1[0] + P2[0]) / 2, -0.35, "(√3/2) × hyp.", ha="center", fontsize=10, color=RED, fontweight="bold"); ax.text(P2[0] + 0.1, a30 / 2, "½ × hyp.", ha="left", fontsize=10, color=GREEN, fontweight="bold")
    ax.text(1.4, a30 / 2 + 0.45, "hyp.", fontsize=10.5, rotation=30, fontweight="bold")
    ax.text(1.7, 3.35, "30° – 60° – 90°", ha="center", fontsize=11, fontweight="bold")
    # 45-45-90
    ox = 6.8; s = 2.6; Q1 = (ox, 0.0); Q2 = (ox + s, 0.0); Q3 = (ox + s, s)
    poly(ax, [Q1, Q2, Q3]); rt(ax, (Q2, Q1, Q3), 0.25)
    ax.text(Q1[0] + 0.6, 0.1, "45°", fontsize=10, color=BLUE, fontweight="bold"); ax.text(Q3[0] - 0.6, Q3[1] - 0.5, "45°", fontsize=10, color=BLUE, fontweight="bold")
    ax.text(ox + s / 2, -0.35, "(1/√2) × hyp.", ha="center", fontsize=10, color=RED, fontweight="bold"); ax.text(Q2[0] + 0.1, s / 2, "(1/√2) × hyp.", ha="left", fontsize=10, color=RED, fontweight="bold")
    ax.text(ox + 3.3, 3.35, "45° – 45° – 90°", ha="center", fontsize=11, fontweight="bold")
    return save(fig, path)


def trapezium(path):
    fig, ax = canvas(7.6, 3.8, (-1.0, 8.4), (-1.0, 5.2))
    x, y = 3.0, 4.0; z = 5.0
    O = (0.0, 0.0); R = (x + y, 0.0); Lt = (0.0, x); Rt = (x + y, y); X = (y, 0.0)
    assert abs(np.hypot(*np.subtract(Lt, X)) - z) < 1e-9 and abs(np.hypot(*np.subtract(Rt, X)) - z) < 1e-9
    assert abs(np.dot(np.subtract(Lt, X), np.subtract(Rt, X))) < 1e-9
    poly(ax, [O, R, Rt, Lt]); ax.plot(*zip(Lt, X), color=RED, lw=2); ax.plot(*zip(X, Rt), color=RED, lw=2)
    rt(ax, (X, Lt, Rt), 0.3)
    k = dict(ha="center", va="center", fontsize=12, fontweight="bold")
    ax.text(-0.45, x / 2, "x", color=BLUE, **k); ax.text(x + y + 0.45, y / 2, "y", color=BLUE, **k)
    ax.text(y / 2, -0.45, "y", color=BLUE, **k); ax.text(y + x / 2, -0.45, "x", color=BLUE, **k)
    ax.text(1.5, 1.95, "z", color=RED, **k); ax.text(5.9, 2.35, "z", color=RED, **k)
    ax.text(3.5, 4.6, "½(x+y)(x+y) = 2·(½xy) + ½z²   →   x² + y² = z²", ha="center", fontsize=10, color=GREEN, fontweight="bold")
    return save(fig, path)


def apollonius(path):
    fig, ax = canvas(9.0, 3.8, (-0.8, 13.6), (-0.9, 4.6))
    # left: acute angle C, AD ⟂ BC
    B, C, D = (0.0, 0.0), (5.0, 0.0), (3.4, 0.0); A = (3.4, 3.6)
    poly(ax, [A, B, C]); ax.plot(*zip(A, D), color=RED, lw=1.8); rt(ax, (D, A, C), 0.2)
    for p, s, d in [(A, "A", (0, .3)), (B, "B", (-.3, -.2)), (C, "C", (.3, -.2)), (D, "D", (0, -.3))]: lab(ax, p, s, *d)
    ax.text(2.5, -0.8, "∠C acute:  AB² = BC² + AC² − 2·BC·DC", ha="center", fontsize=9.5, color=BLUE, fontweight="bold")
    # right: Apollonius with median
    ox = 7.6; B2, C2, M2 = (ox, 0.0), (ox + 5.0, 0.0), (ox + 2.5, 0.0); A2 = (ox + 3.4, 3.6)
    poly(ax, [A2, B2, C2]); ax.plot(*zip(A2, M2), color=RED, lw=1.8)
    for p, s, d in [(A2, "A", (0, .3)), (B2, "B", (-.3, -.2)), (C2, "C", (.3, -.2)), (M2, "M", (0, -.3))]: lab(ax, p, s, *d)
    ax.text(ox + 2.5, -0.8, "AB² + AC² = 2AM² + 2BM²", ha="center", fontsize=9.5, color=BLUE, fontweight="bold")
    return save(fig, path)


ALL = dict(altitude=altitude, special=special, trapezium=trapezium, apollonius=apollonius)
