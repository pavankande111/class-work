"""Diagrams for Notes - Std 10 Geometry, Ch 1 Similarity."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
def poly(ax, pts, **k): ax.plot([p[0] for p in pts] + [pts[0][0]], [p[1] for p in pts] + [pts[0][1]], color=k.get("c", INK), lw=k.get("lw", 1.8))
def lab(ax, p, s, dx=0, dy=0, **k): ax.text(p[0] + dx, p[1] + dy, s, ha="center", va="center", fontsize=k.pop("fs", 12), fontweight="bold", **k)
def canvas(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl); return fig, ax
def line_int(p, d, q, e):
    A = np.array([[d[0], -e[0]], [d[1], -e[1]]]); t = np.linalg.solve(A, np.array(q) - np.array(p)); return tuple(np.array(p) + t[0] * np.array(d))


def bpt(path):
    fig, ax = canvas(8.8, 3.6, (-0.8, 11.2), (-0.7, 4.5))
    # left: BPT
    A, B, C = (2.5, 4.0), (0, 0), (5, 0); P = tuple(np.add(A, 0.4 * np.subtract(B, A))); Q = tuple(np.add(A, 0.4 * np.subtract(C, A)))
    poly(ax, [A, B, C]); ax.plot(*zip(P, Q), color=RED, lw=2)
    for p, s, d in [(A, "A", (0, .3)), (B, "B", (-.3, -.2)), (C, "C", (.3, -.2)), (P, "P", (-.3, 0)), (Q, "Q", (.3, 0))]: lab(ax, p, s, *d)
    ax.text(2.5, -0.65, "PQ ∥ BC  ⟹  AP/PB = AQ/QC", ha="center", fontsize=10.5, color=RED, fontweight="bold")
    # right: converse + ratio of areas
    ox = 6.2; A2, B2, C2 = (ox + 2.5, 4.0), (ox, 0), (ox + 5, 0); D = (ox + 2.5 * 1.0 + 0.4, 0)
    poly(ax, [A2, B2, C2]); ax.plot(*zip(A2, (ox + 2.9, 0)), color=BLUE, lw=1.6, ls="--"); ax.plot([ox + 2.5, ox + 2.5], [0, 4], color=GREY, lw=1, ls=":")
    for p, s, d in [(A2, "A", (0, .3)), (B2, "B", (-.3, -.2)), (C2, "C", (.3, -.2)), ((ox + 2.9, 0), "D", (0, -.3))]: lab(ax, p, s, *d)
    ax.text(ox + 2.5, -0.65, "equal height: A(ABD)/A(ADC) = BD/DC", ha="center", fontsize=9.5, color=BLUE, fontweight="bold")
    return save(fig, path)


def bisector(path):
    fig, ax = canvas(7.2, 6.2, (-1.0, 7.2), (-1.9, 9.6))
    Cc, A, B = (2.0, 4.0), (0.0, 0.0), (5.0, 0.0)
    ca = np.hypot(*np.subtract(Cc, A)); cb = np.hypot(*np.subtract(Cc, B)); E = (A[0] + (B[0] - A[0]) * ca / (ca + cb), 0.0)
    d = np.subtract(E, Cc); D = line_int(B, d, A, np.subtract(Cc, A))
    assert abs(np.hypot(*np.subtract(D, Cc)) - cb) < 1e-9                      # CD = CB as proved
    poly(ax, [A, B, Cc]); ax.plot(*zip(Cc, E), color=RED, lw=2); ax.plot(*zip(Cc, D), color=INK, lw=1.8); ax.plot(*zip(B, D), color=BLUE, lw=2, ls="--")
    for p, s, dd in [(A, "A", (-.3, -.2)), (B, "B", (.3, -.2)), (Cc, "C", (-.35, .1)), (E, "E", (0, -.35)), (D, "D", (.3, .15))]: lab(ax, p, s, *dd)
    ax.text(3.1, -1.4, "CE bisects ∠C;  BD ∥ CE meets AC produced at D\n⟹ CD = CB  ⟹  AE/EB = AC/CD = CA/CB", ha="center", fontsize=9.5, color=RED, fontweight="bold")
    return save(fig, path)


def parallels(path):
    fig, ax = canvas(7.4, 4.0, (-0.6, 10.2), (-0.5, 5.2))
    ys = [4.4, 2.6, 0.4]; names = ["l", "m", "n"]
    for y, n in zip(ys, names): ax.plot([0, 9.6], [y, y], color=INK, lw=1.6); lab(ax, (9.9, y), n, fs=12)
    def tr(x0, x1, c): ax.plot([x0, x1], [5.0, -0.1], color=c, lw=1.8)
    t1 = lambda y: 1.0 + (4.4 - y) / 4.4 * 2.6 * 0.9; t2 = lambda y: 5.0 + (4.4 - y) / 4.4 * 2.4 * -0.45
    tr(1.0 - 0.15, 1.0 + (5.1 / 4.4) * 2.34, BLUE); ax.plot([t2(5.0), t2(-0.1)], [5.0, -0.1], color=GREEN, lw=1.8)
    for y, s1, s2 in zip(ys, "ABC", "PQR"):
        lab(ax, (t1(y) - .35, y + .28), s1, fs=11, color=BLUE); lab(ax, (t2(y) + .35, y + .28), s2, fs=11, color=GREEN)
        ax.plot([t1(y)], [y], "o", color=BLUE, ms=5); ax.plot([t2(y)], [y], "o", color=GREEN, ms=5)
    ax.text(1.0, 5.15, "t₁", fontsize=11, color=BLUE, fontweight="bold"); ax.text(5.2, 5.25, "t₂", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(7.7, 3.5, "AB/BC = PQ/QR", fontsize=11, color=RED, fontweight="bold", ha="center")
    return save(fig, path)


def similar(path):
    fig, ax = canvas(9.6, 4.2, (-0.8, 13.2), (-0.8, 5.6))
    A, B, C = (2.0, 3.0), (0, 0), (4.0, 0); k = 1.5; ox = 6.4
    A2, B2, C2 = (ox + 2 * k, 3.0 * k), (ox, 0), (ox + 4 * k, 0); sc = k
    poly(ax, [A, B, C]); poly(ax, [A2, B2, C2], c=BLUE)
    ax.plot([A[0], A[0]], [A[1], 0], color=GREY, ls="--"); ax.plot([A2[0], A2[0]], [A2[1], 0], color=GREY, ls="--")
    for p, s, d in [(A, "A", (0, .3)), (B, "B", (-.3, -.2)), (C, "C", (.3, -.2)), (A2, "P", (0, .3)), (B2, "Q", (-.3, -.2)), (C2, "R", (.3, -.2)), ((A[0], 0), "D", (0, -.3)), ((A2[0], 0), "S", (0, -.3))]: lab(ax, p, s, *d)
    ax.text(6.5, 5.2, "ΔABC ~ ΔPQR  ⟹  A(ΔABC)/A(ΔPQR) = AB²/PQ² = BC²/QR² = AC²/PR²", ha="center", fontsize=9.5, color=RED, fontweight="bold")
    ax.text(6.3, -0.65, f"sides in ratio 1 : {sc:g}  →  areas in ratio 1 : {sc*sc:g}", ha="center", fontsize=10, color=GREEN, fontweight="bold")
    return save(fig, path)


ALL = dict(bpt=bpt, bisector=bisector, parallels=parallels, similar=similar)
