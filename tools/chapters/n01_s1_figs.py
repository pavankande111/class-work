"""Diagrams for Notes – Std 10 Science 1, Ch 1 Gravitation."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Ellipse, Polygon, Wedge, FancyBboxPatch, Rectangle
import numpy as np


def concept(path):
    fig, ax = plt.subplots(figsize=(6.4, 3.0)); ax.set_xlim(-3.2, 11); ax.set_ylim(-3.0, 3.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, 0), 2.2, fc="#9DC3E6", ec="#1F4E79", lw=1.5)); ax.text(0, -0.2, "Earth", ha="center", fontsize=11, fontweight="bold")
    ax.add_patch(Circle((0, 0), 0.06, fc=INK))
    ax.plot([0.25, 0.25], [2.2, 2.85], color="#7F6000", lw=3)                         # tree trunk
    ax.add_patch(Circle((0.25, 3.05), 0.42, fc="#70AD47", ec="#375623"))
    ax.add_patch(Circle((0.55, 2.62), 0.11, fc="#C00000"))
    arr(ax, (0.55, 2.5), (0.55, 2.27), c="#C00000", lw=1.4, ms=10)
    ax.plot([0.55, 0.02], [2.5, 0.06], ls=":", color="#C00000", lw=1)
    ax.text(-0.5, 2.6, "falling apple", fontsize=9.5, ha="right")
    ax.add_patch(Circle((9.0, 0), 0.6, fc="#D9D9D9", ec="#555", lw=1.2)); ax.text(9.0, -1.0, "Moon", ha="center", fontsize=11, fontweight="bold")
    arr(ax, (8.3, 0), (2.4, 0), c="#C00000", lw=1.6); arr(ax, (2.3, 0.0), (8.3, 0.0), c="#C00000", lw=1.6)
    ax.text(5.3, 0.25, "gravitational force", ha="center", fontsize=10, color="#C00000")
    ax.text(5.3, -2.6, "(distances not to scale)", ha="center", fontsize=9, style="italic")
    return save(fig, path)


def stone(path):
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
    for k, ax in enumerate(axs):
        ax.set_xlim(-2.6, 3.4); ax.set_ylim(-2.6, 2.8); ax.set_aspect("equal"); ax.axis("off")
        th = np.linspace(0, 2 * np.pi, 200); ax.plot(2 * np.cos(th), 2 * np.sin(th), ls="--", color="#888", lw=1)
        ax.add_patch(Circle((0, 0), 0.12, fc="#C55A11"))
        p = (2 * math.cos(math.radians(40)), 2 * math.sin(math.radians(40)))
        if k == 0:
            ax.plot([0, p[0]], [0, p[1]], color="#7F6000", lw=1.5)
            arr(ax, p, (p[0] * 0.45, p[1] * 0.45), c="#C00000", lw=1.8)
            ax.text(1.0, 0.15, "centripetal\nforce", fontsize=9.5, color="#C00000")
            tng = (-math.sin(math.radians(40)), math.cos(math.radians(40)))
            arr(ax, p, (p[0] + 1.1 * tng[0], p[1] + 1.1 * tng[1]), c="#2F75B5", lw=1.6); ax.text(p[0] - 1.6, p[1] + 0.9, "velocity", fontsize=9.5, color="#2F75B5")
            ax.text(0.4, -2.55, "(a) string held: circular path", ha="center", fontsize=10, fontweight="bold")
        else:
            tng = (-math.sin(math.radians(40)), math.cos(math.radians(40)))
            ax.plot([p[0], p[0] + 1.7 * tng[0]], [p[1], p[1] + 1.7 * tng[1]], color="#2F75B5", lw=1.4, ls="-")
            ax.add_patch(Circle((p[0] + 1.7 * tng[0], p[1] + 1.7 * tng[1]), 0.18, fc="#7F7F7F"))
            ax.text(-1.2, 0.6, "flies off along\nthe tangent", fontsize=9.5, color="#2F75B5", ha="center")
            ax.text(0.4, -2.55, "(b) string released", ha="center", fontsize=10, fontweight="bold")
        ax.add_patch(Circle(p, 0.18, fc="#7F7F7F", ec="#333") if k == 0 else Circle(p, 0.08, fc="#bbb"))
        ax.text(0, -0.4, "centre", ha="center", fontsize=9)
    return save(fig, path)


def ellipse(path):
    a, b = 4.0, 2.6; c = math.sqrt(a * a - b * b)
    fig, ax = plt.subplots(figsize=(5.0, 3.2)); ax.set_xlim(-5, 5); ax.set_ylim(-3.9, 3.2); ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 300); ax.plot(a * np.cos(t), b * np.sin(t), color=INK, lw=1.6)
    F1, F2 = (-c, 0), (c, 0)
    for nm, f in (("F$_1$", F1), ("F$_2$", F2)): ax.add_patch(Circle(f, 0.08, fc=INK)); ax.text(f[0], f[1] - 0.45, nm, ha="center", fontsize=11)
    pts = {"A": 70, "B": 140, "C": 255}
    for nm, deg in pts.items():
        P = (a * math.cos(math.radians(deg)), b * math.sin(math.radians(deg)))
        assert abs(math.dist(P, F1) + math.dist(P, F2) - 2 * a) < 1e-9          # defining property of ellipse
        ax.plot([F1[0], P[0], F2[0]], [F1[1], P[1], F2[1]], color="#2F75B5", lw=1)
        ax.add_patch(Circle(P, 0.07, fc="#C00000")); ax.text(P[0] * 1.1, P[1] * 1.12, nm, fontsize=11, fontweight="bold", ha="center", va="center")
    ax.text(0, -3.75, "AF$_1$ + AF$_2$ = BF$_1$ + BF$_2$ = CF$_1$ + CF$_2$ = constant", ha="center", fontsize=10)
    return save(fig, path)


def kepler(path):
    a, e = 5.0, 0.6; b = a * math.sqrt(1 - e * e); c = a * e
    def pos(M):            # Kepler's equation M = E - e sin E (equal time steps = equal M steps)
        E = M
        for _ in range(60): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        return (a * math.cos(E), b * math.sin(E))
    def area(M0, M1):
        pts = [(c, 0)] + [pos(m) for m in np.linspace(M0, M1, 200)]
        x, y = np.array(pts).T; return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))), pts
    dM = 0.55
    A1, P1 = area(-dM, dM); A2, P2 = area(math.pi - dM, math.pi + dM); A3, P3 = area(4.05, 4.05 + 2 * dM)
    assert abs(A1 - A2) / A1 < 1e-3 and abs(A1 - A3) / A1 < 1e-3        # equal areas in equal times
    fig, ax = plt.subplots(figsize=(6.2, 3.6)); ax.set_xlim(-6.6, 6.6); ax.set_ylim(-4.8, 4.6); ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(0, 2 * np.pi, 400); ax.plot(a * np.cos(t), b * np.sin(t), color=INK, lw=1.5)
    for P, col in ((P1, "#F4B183"), (P2, "#9DC3E6"), (P3, "#C5E0B4")): ax.add_patch(Polygon(P, fc=col, ec="#555", lw=0.8, alpha=0.9))
    ax.add_patch(Circle((c, 0), 0.35, fc="#FFC000", ec="#C55A11", lw=1.2)); ax.text(c + 0.05, -0.75, "Sun (S)", ha="center", fontsize=10, fontweight="bold")
    lab = [(P1[1], "A", (0.35, -0.3)), (P1[-1], "B", (0.35, 0.3)), (P2[1], "C", (-0.35, 0.35)), (P2[-1], "D", (-0.35, -0.35)), (P3[1], "E", (0.2, 0.35)), (P3[-1], "F", (-0.3, 0.35))]
    for p, s, o in lab: ax.add_patch(Circle(p, 0.1, fc=INK)); ax.text(p[0] + o[0], p[1] + o[1], s, fontsize=11, fontweight="bold", ha="center", va="center")
    for P, s_ in ((P1, "1"), (P2, "2"), (P3, "3")):
        cx, cy = np.mean(np.array(P), axis=0); ax.text(cx, cy, s_, fontsize=11, ha="center", va="center", fontweight="bold")
    ax.add_patch(Circle(pos(1.5), 0.22, fc="#2F75B5")); ax.text(pos(1.5)[0], pos(1.5)[1] + 0.5, "planet", fontsize=9.5, ha="center")
    ax.text(0, -4.6, "Area ASB = Area CSD = Area ESF  (covered in equal times)", ha="center", fontsize=10)
    ax.text(5.7, 3.0, "faster\nnear Sun", fontsize=9, ha="center", color="#C55A11"); ax.text(-5.6, 3.2, "slower\nfar away", fontsize=9, ha="center", color="#2F75B5")
    return save(fig, path)


def two_masses(path):
    fig, ax = plt.subplots(figsize=(5.4, 1.7)); ax.set_xlim(-0.5, 11); ax.set_ylim(-1.6, 1.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((1.2, 0), 0.9, fc="#9DC3E6", ec="#1F4E79")); ax.text(1.2, 0, "m$_1$", ha="center", va="center", fontsize=13)
    ax.add_patch(Circle((9.2, 0), 0.65, fc="#F4B183", ec="#C55A11")); ax.text(9.2, 0, "m$_2$", ha="center", va="center", fontsize=13)
    arr(ax, (2.15, 0), (3.6, 0), c="#C00000", lw=1.8); arr(ax, (8.5, 0), (7.0, 0), c="#C00000", lw=1.8)
    ax.text(2.9, 0.25, "F", color="#C00000", fontsize=12); ax.text(7.7, 0.25, "F", color="#C00000", fontsize=12)
    ax.annotate("", xy=(1.2, -1.2), xytext=(9.2, -1.2), arrowprops=dict(arrowstyle="<|-|>", lw=1.2))
    ax.text(5.2, -1.05, "d (between centres)", ha="center", fontsize=10.5)
    return save(fig, path)


def tides(path):
    fig, ax = plt.subplots(figsize=(6.4, 3.0)); ax.set_xlim(-4.2, 10.5); ax.set_ylim(-3.3, 3.3); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Ellipse((0, 0), 6.0, 4.4, fc="#BDD7EE", ec="#2F75B5", lw=1.2))
    ax.add_patch(Circle((0, 0), 2.0, fc="#A9D18E", ec="#375623", lw=1.3)); ax.text(0, 0, "Earth", ha="center", va="center", fontsize=11, fontweight="bold")
    ax.add_patch(Circle((9.0, 0), 0.7, fc="#D9D9D9", ec="#555")); ax.text(9.0, -1.1, "Moon", ha="center", fontsize=11, fontweight="bold")
    arr(ax, (8.2, 0.0), (5.0, 0.0), c="#C00000", lw=1.5); ax.text(6.6, 0.25, "pull of moon", ha="center", fontsize=9.5, color="#C00000")
    ax.text(3.15, 0.9, "High\ntide", fontsize=10, fontweight="bold", color="#1F4E79"); ax.text(-3.2, 0.9, "High\ntide", fontsize=10, fontweight="bold", color="#1F4E79", ha="right")
    ax.text(0, 2.45, "Low tide", ha="center", fontsize=10, fontweight="bold", color="#7F6000"); ax.text(0, -2.75, "Low tide", ha="center", fontsize=10, fontweight="bold", color="#7F6000")
    return save(fig, path)


def g_graph(path):
    fig, ax = plt.subplots(figsize=(5.6, 3.0))
    r = np.linspace(0, 4, 400); g = np.where(r < 1, r, 1 / np.maximum(r, 1e-9) ** 2)
    ax.plot(r, g, color="#C00000", lw=2)
    ax.axvline(1, color="#888", ls="--", lw=1); ax.set_xlim(0, 4); ax.set_ylim(0, 1.15)
    ax.set_xlabel("distance from centre of earth, r (in units of R)", fontsize=10); ax.set_ylabel("g / g$_{surface}$", fontsize=10)
    ax.text(0.3, 0.62, "inside: g $\\propto$ r\n(g = 0 at centre)", fontsize=9.5, ha="center")
    ax.text(2.4, 0.42, "outside: g $\\propto$ 1/r$^2$", fontsize=9.5); ax.text(1.03, 1.05, "surface (r = R): g = 9.8 m/s$^2$", fontsize=9.5)
    ax.spines[["top", "right"]].set_visible(False)
    return save(fig, path)


def shape(path):
    fig, ax = plt.subplots(figsize=(4.8, 3.2)); ax.set_xlim(-5.4, 5.4); ax.set_ylim(-3.6, 3.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Ellipse((0, 0), 6.4, 5.4, fc="#BDD7EE", ec="#1F4E79", lw=1.5)); ax.plot([-3.2, 3.2], [0, 0], ls="--", color="#555", lw=1)
    ax.plot([0, 0], [-2.7, 2.7], color="#555", lw=1); ax.text(0.2, 3.0, "N pole: g = 9.832 m/s$^2$ (max)", fontsize=9.5)
    ax.text(0.2, -3.3, "S pole (max g)", fontsize=9.5); ax.text(3.3, 0.3, "Equator", fontsize=9.5); ax.text(3.3, -0.5, "g = 9.78 m/s$^2$\n(min)", fontsize=9.5, va="top")
    ax.annotate("", xy=(0, 0), xytext=(3.2, 0), arrowprops=dict(arrowstyle="<->", color="#C00000")); ax.text(1.6, 0.15, "R$_e$ (largest)", fontsize=9, color="#C00000", ha="center")
    ax.annotate("", xy=(0, 0), xytext=(0, 2.7), arrowprops=dict(arrowstyle="<->", color="#2F75B5")); ax.text(-0.35, 1.4, "R$_p$\n(smallest)", fontsize=9, color="#2F75B5", ha="right")
    return save(fig, path)


def throw_up(path):
    u, g = 9.0, 10.0; T = 2 * u / g; assert abs(T - 1.8) < 1e-12
    t = np.linspace(0, T, 200); v = u - g * t; h = u * t - 0.5 * g * t * t
    assert abs(h.max() - 4.05) < 1e-3
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.6))
    axs[0].plot(t, h, color="#2F75B5", lw=2); axs[0].set_xlabel("t (s)"); axs[0].set_ylabel("height (m)"); axs[0].set_title("height – time", fontsize=10)
    axs[0].axhline(4.05, ls=":", color="#888"); axs[0].text(0.05, 3.6, "h$_{max}$ = 4.05 m at t = 0.9 s", fontsize=8.5)
    axs[1].plot(t, v, color="#C00000", lw=2); axs[1].axhline(0, color="#555", lw=0.8); axs[1].set_xlabel("t (s)"); axs[1].set_ylabel("velocity (m/s)")
    axs[1].set_title("velocity – time (slope = –g)", fontsize=10); axs[1].text(0.95, 1.0, "v = 0 at top", fontsize=8.5)
    for ax in axs: ax.spines[["top", "right"]].set_visible(False); ax.set_xlim(0, 1.85)
    fig.tight_layout()
    return save(fig, path)


def escape(path):
    fig, ax = plt.subplots(figsize=(7.0, 2.6)); ax.set_xlim(-0.5, 17); ax.set_ylim(-1.8, 3.4); ax.axis("off")
    ax.add_patch(Wedge((0, -1.0), 3.0, 0, 90, fc="#9DC3E6", ec="#1F4E79")); ax.text(0.9, 0.2, "Earth\n(M, R)", fontsize=10, ha="center")
    ax.add_patch(Circle((2.6, 1.0), 0.25, fc="#C55A11")); arr(ax, (2.9, 1.0), (5.0, 1.0), c="#C00000", lw=2); ax.text(3.9, 1.25, "v$_{esc}$", fontsize=11, color="#C00000")
    ax.add_patch(Circle((15.5, 1.0), 0.25, fc="#C55A11")); ax.text(15.5, 1.5, "at rest at ∞", ha="center", fontsize=10)
    ax.plot([5.3, 14.8], [1.0, 1.0], ls=":", color="#555"); ax.text(10.0, 1.2, "moving away, slowing down", ha="center", fontsize=9.5, style="italic")
    ax.text(1.0, -1.65, "KE = ½ m v$_{esc}^2$,  PE = –GMm/R", fontsize=10.5)
    ax.text(15.6, -1.65, "KE = 0,  PE = 0", fontsize=10.5, ha="center")
    ax.text(8.6, -0.6, "E$_1$ = E$_2$  (conservation of energy)", ha="center", fontsize=11, fontweight="bold")
    return save(fig, path)


def orbit(path):
    fig, ax = plt.subplots(figsize=(4.6, 3.2)); ax.set_xlim(-4.4, 5.6); ax.set_ylim(-3.6, 3.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, 0), 1.6, fc="#9DC3E6", ec="#1F4E79")); ax.text(0, 0, "Earth", ha="center", va="center", fontsize=10, fontweight="bold")
    t = np.linspace(0, 2 * np.pi, 200); ax.plot(3 * np.cos(t), 3 * np.sin(t), ls="--", color="#888")
    P = (3 * math.cos(math.radians(35)), 3 * math.sin(math.radians(35)))
    ax.add_patch(Rectangle((P[0] - 0.25, P[1] - 0.18), 0.5, 0.36, fc="#BFBFBF", ec="#333"))
    arr(ax, P, (P[0] * 0.62, P[1] * 0.62), c="#C00000", lw=1.8); ax.text(1.9, 0.35, "gravity\n(only force)", fontsize=9, color="#C00000")
    tg = (-math.sin(math.radians(35)), math.cos(math.radians(35))); arr(ax, P, (P[0] + 1.6 * tg[0], P[1] + 1.6 * tg[1]), c="#2F75B5", lw=1.6)
    ax.text(P[0] - 0.4, P[1] + 1.5, "orbital velocity", fontsize=9, color="#2F75B5", ha="center")
    ax.text(0.6, -3.5, "satellite = continuous free fall → weightlessness", ha="center", fontsize=9.5, style="italic")
    return save(fig, path)


ALL = dict(concept=concept, stone=stone, ellipse=ellipse, kepler=kepler, masses=two_masses, tides=tides, ggraph=g_graph,
           shape=shape, throw=throw_up, escape=escape, orbit=orbit)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
