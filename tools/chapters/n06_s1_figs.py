"""Diagrams for Notes – Std 10 Science 1, Ch 6 Refraction of Light (all rays traced with Snell's law)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Arc, Wedge
import numpy as np

RED, BLUE, GREEN = "#C00000", "#2F75B5", "#548235"
d2r, r2d = math.radians, math.degrees


def snell(i_deg, n1, n2):
    s = n1 * math.sin(d2r(i_deg)) / n2
    return None if s > 1 else r2d(math.asin(s))


def ray(ax, p, q, c=RED, lw=1.6, mid=True):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=lw)
    if mid:
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2); d = (q[0] - p[0], q[1] - p[1]); L = math.hypot(*d)
        ax.annotate("", xy=(m[0] + 0.01 * d[0] / L, m[1] + 0.01 * d[1] / L), xytext=(m[0] - 0.2 * d[0] / L, m[1] - 0.2 * d[1] / L),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=13))


def slab(path):
    n, i = 1.5, 40.0; r = snell(i, 1, n); assert abs(snell(r, n, 1) - i) < 1e-9
    fig, ax = plt.subplots(figsize=(5.4, 5.0)); ax.set_xlim(-3.6, 5.4); ax.set_ylim(-5.3, 3.4); ax.set_aspect("equal"); ax.axis("off")
    t = 2.6
    ax.add_patch(Rectangle((-3.2, -t), 8.2, t, fc="#DDEBF7", ec=INK, lw=1.4))
    for s, xy in (("P", (-3.45, 0.05)), ("Q", (5.05, 0.05)), ("S", (-3.45, -t - 0.3)), ("R", (5.05, -t - 0.3))): ax.text(*xy, s, fontsize=11, fontweight="bold")
    N = (0.0, 0.0); L = 3.0
    A = (N[0] - L * math.sin(d2r(i)), N[1] + L * math.cos(d2r(i)))
    M = (N[0] + t * math.tan(d2r(r)), -t)
    D = (M[0] + 2.4 * math.sin(d2r(i)), M[1] - 2.4 * math.cos(d2r(i)))
    B = (N[0] - 1.6 * math.sin(d2r(i)), 1.6 * math.cos(d2r(i))); C = (M[0] + 1.0 * math.sin(d2r(i)), M[1] - 1.0 * math.cos(d2r(i)))
    ray(ax, A, N); ray(ax, N, M); ray(ax, M, D)
    for p, s, o in ((A, "A", (-0.35, 0)), (B, "B", (-0.4, -0.05)), (C, "C", (0.15, 0)), (D, "D", (0.15, -0.1)), (N, "N", (0.12, 0.12)), (M, "M", (-0.4, -0.4))):
        ax.plot(*p, "o", color=INK, ms=3.5); ax.text(p[0] + o[0], p[1] + o[1], s, fontsize=10.5, fontweight="bold")
    for p in (N, M): ax.plot([p[0], p[0]], [p[1] - 1.5, p[1] + 1.5], color="#7F7F7F", lw=0.9, ls="--")
    # extension of incident ray
    ext = (N[0] + 3.4 * math.sin(d2r(i)), N[1] - 3.4 * math.cos(d2r(i))); ax.plot([N[0], ext[0]], [N[1], ext[1]], color=RED, lw=0.9, ls=":")
    ax.add_patch(Arc(N, 1.4, 1.4, theta1=90, theta2=90 + i, color=INK, lw=0.9)); ax.text(-0.42, 0.85, "i", fontsize=11, style="italic")
    ax.add_patch(Arc(N, 1.4, 1.4, theta1=270, theta2=270 + r, color=INK, lw=0.9)); ax.text(0.12, -0.95, "r", fontsize=11, style="italic")
    ax.add_patch(Arc(M, 1.4, 1.4, theta1=90 + 180 - 180, theta2=90, color=INK, lw=0)); ax.add_patch(Arc(M, 1.2, 1.2, theta1=90, theta2=90 + r, color=INK, lw=0.9))
    ax.text(M[0] - 0.42, M[1] + 0.68, "i$_1$", fontsize=10.5, style="italic")
    ax.add_patch(Arc(M, 1.2, 1.2, theta1=270, theta2=270 + i, color=INK, lw=0.9)); ax.text(M[0] + 0.12, M[1] - 0.9, "e", fontsize=11, style="italic")
    # lateral displacement
    dvec = (math.sin(d2r(i)), -math.cos(d2r(i))); nvec = (dvec[1], -dvec[0])
    proj = (M[0] - N[0]) * nvec[0] + (M[1] - N[1]) * nvec[1]
    foot = (M[0] - proj * nvec[0], M[1] - proj * nvec[1])
    ax.annotate("", xy=M, xytext=foot, arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1.1))
    ax.text(foot[0] + 0.45, foot[1] - 0.15, "lateral\nshift", fontsize=8.5, color=GREEN)
    ax.text(3.6, 2.2, "Air", fontsize=10); ax.text(3.6, -1.4, "Glass", fontsize=10); ax.text(3.6, -3.6, "Air", fontsize=10)
    ax.text(0.9, -5.1, f"i = e = {i:.0f}°,  r = i$_1$ ≈ {r:.0f}°  (n = 1.5);  emergent ray MD parallel to incident ray AN", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def three(path):
    fig, axs = plt.subplots(1, 3, figsize=(7.2, 2.7))
    cases = [("rarer → denser:\nbends TOWARDS normal", 1.0, 1.5, 45, "#FFFFFF", "#DDEBF7", "Rarer (air)", "Denser (glass)"),
             ("denser → rarer:\nbends AWAY from normal", 1.5, 1.0, 30, "#DDEBF7", "#FFFFFF", "Denser (glass)", "Rarer (air)"),
             ("along the normal (i = 0):\nno bending", 1.0, 1.5, 0, "#FFFFFF", "#DDEBF7", "Rarer", "Denser")]
    for ax, (t, n1, n2, i, c1, c2, l1, l2) in zip(axs, cases):
        ax.set_xlim(-2, 2); ax.set_ylim(-2, 2); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Rectangle((-2, 0), 4, 2, fc=c1, ec="none")); ax.add_patch(Rectangle((-2, -2), 4, 2, fc=c2, ec="none")); ax.axhline(0, color=INK, lw=1.2)
        ax.plot([0, 0], [-1.9, 1.9], color="#7F7F7F", ls="--", lw=0.9)
        r = snell(i, n1, n2)
        p = (-1.7 * math.sin(d2r(i)), 1.7 * math.cos(d2r(i))); q = (1.7 * math.sin(d2r(r)), -1.7 * math.cos(d2r(r)))
        ray(ax, p, (0, 0)); ray(ax, (0, 0), q)
        if i:
            ax.add_patch(Arc((0, 0), 1.2, 1.2, theta1=90, theta2=90 + i, lw=0.8)); ax.text(-0.35, 0.75, "i", fontsize=10, style="italic")
            ax.add_patch(Arc((0, 0), 1.0, 1.0, theta1=270, theta2=270 + r, lw=0.8)); ax.text(0.12, -0.8, "r", fontsize=10, style="italic")
        ax.text(-1.95, 1.65, l1, fontsize=7.5); ax.text(-1.95, -1.9, l2, fontsize=7.5)
        ax.set_title(t, fontsize=8.5)
    fig.tight_layout()
    return save(fig, path)


def coin(path):
    fig, ax = plt.subplots(figsize=(5.8, 3.0)); ax.set_xlim(-5.6, 7); ax.set_ylim(-2.4, 3.6); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([-2, -2, 2, 2], [1.6, -1.8, -1.8, 1.6], color=INK, lw=1.6); ax.add_patch(Rectangle((-2, -1.8), 4, 2.6, fc="#DDEBF7", ec="none"))
    ax.plot([-2, 2], [0.8, 0.8], color="#2F5597", lw=1)
    O = (-0.6, -1.7); ax.add_patch(Rectangle((-0.9, -1.8), 0.6, 0.12, fc="#BF9000", ec=INK))
    # ray from coin refracted at surface towards eye
    i = 33.0; r = snell(i, 1.33, 1.0); P = (O[0] + (0.8 - O[1]) * math.tan(d2r(i)), 0.8)
    E = (P[0] + 2.6 * math.sin(d2r(r)), 0.8 + 2.6 * math.cos(d2r(r)))
    ray(ax, O, P); ray(ax, P, E)
    back = (P[0] - 2.2 * math.sin(d2r(r)), 0.8 - 2.2 * math.cos(d2r(r))); ax.plot([P[0], back[0]], [0.8, back[1]], color=RED, ls=":", lw=1)
    img_y = 0.8 - (P[0] - O[0]) / math.tan(d2r(r)); ax.add_patch(Rectangle((-0.9, img_y - 0.06), 0.6, 0.12, fc="none", ec="#BF9000", ls="--"))
    ax.text(-5.5, img_y, "image of coin\n(appears raised)", fontsize=8, va="center"); ax.plot([-2.9, -0.95], [img_y, img_y], color="#BF9000", lw=0.7)
    ax.plot([P[0], P[0]], [0.0, 1.8], color="#7F7F7F", ls="--", lw=0.8)
    ax.text(E[0] + 0.1, E[1], "eye", fontsize=9); ax.add_patch(Circle(E, 0.12, fc=INK))
    ax.text(-0.6, -2.2, "coin", ha="center", fontsize=8.5); ax.text(2.2, 0.2, "water", fontsize=8.5, color="#2F5597")
    ax.text(3.6, -1.2, "light from the coin bends\naway from the normal on\nleaving water, so the coin\nis seen raised (and visible\nafter water is filled)", fontsize=8.2)
    return save(fig, path)


def mirage(path):
    fig, ax = plt.subplots(figsize=(6.4, 2.8)); ax.set_xlim(0, 13); ax.set_ylim(-2.2, 4.2); ax.axis("off")
    for k in range(6):
        y = 3.5 - k * 0.6; ax.add_patch(Rectangle((0, y - 0.6), 13, 0.6, fc=plt.cm.Oranges(0.08 + 0.09 * k), ec="none"))
    ax.text(12.9, 3.6, "cold air (denser)", ha="right", fontsize=8.5); ax.text(12.9, 0.05, "hot air (rarer)", ha="right", fontsize=8.5)
    ax.add_patch(Rectangle((0, -0.3), 13, 0.3, fc="#7F7F7F", ec="none")); ax.text(6.5, -0.65, "hot road / desert surface", ha="center", fontsize=8.5)
    # tree
    ax.plot([1.2, 1.2], [-0.0, 2.2], color="#7F6000", lw=3); ax.add_patch(Circle((1.2, 2.7), 0.7, fc=GREEN, ec="none"))
    ax.plot([1.2, 1.2], [-0.3, -1.9], color="#7F6000", lw=3, alpha=0.4); ax.add_patch(Circle((1.2, -2.0), 0.6, fc=GREEN, ec="none", alpha=0.35))
    ax.text(2.1, -1.95, "inverted image (looks like reflection in water)", fontsize=8, alpha=0.9)
    xs = np.linspace(1.6, 11.6, 200); ys = 0.25 + 2.3 * ((xs - 5.2) / 3.6) ** 2 * (xs < 5.2) + 1.95 * ((xs - 5.2) / 6.4) ** 2 * (xs >= 5.2)
    ax.plot(xs, ys, color=RED, lw=1.6); ax.annotate("", xy=(11.6, ys[-1]), xytext=(11.3, ys[-8]), arrowprops=dict(arrowstyle="-|>", color=RED))
    ax.plot([11.6, 1.2], [ys[-1], -1.6], color=RED, lw=1, ls=":")
    ax.add_patch(Circle((11.75, ys[-1]), 0.14, fc=INK)); ax.text(11.9, ys[-1] + 0.25, "observer", fontsize=8.5)
    ax.text(5.2, 1.0, "ray bends gradually and\ncurves up (total internal\nreflection near the ground)", fontsize=8, ha="center")
    return save(fig, path)


def star_sun(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.1))
    ax = axs[0]; ax.set_xlim(0, 6); ax.set_ylim(0, 6); ax.set_aspect("equal"); ax.axis("off")
    for k in range(5): ax.add_patch(Rectangle((0, k * 0.9), 6, 0.9, fc=plt.cm.Blues(0.45 - 0.08 * k), ec="none"))
    ax.text(5.9, 0.15, "increasing refractive index ↓", fontsize=7.5, ha="right", color="white")
    pts = [(4.6, 5.6)]; ang = 28.0; x, y = pts[0]; n = [1.0, 1.00007, 1.00014, 1.00021, 1.00028, 1.00035]
    seg = [(5.6, 4.5), (4.5, 3.6), (3.6, 2.7), (2.7, 1.8), (1.8, 0.9), (0.9, 0.3)]
    a = d2r(ang)
    for k, (y0, y1) in enumerate(seg):
        a = a * (0.86 if k else 1.0); x1 = x - (y0 - y1) * math.tan(a); ax.plot([x, x1], [y0, y1], color=RED, lw=1.6); x = x1
    ax.plot(1.5, 0.3, "o", color=INK, ms=5); ax.text(1.6, 0.55, "observer", fontsize=8)
    ax.add_patch(Circle((4.6, 5.6), 0.12, fc="#FFC000", ec=INK)); ax.text(4.8, 5.55, "real\nposition", fontsize=7.5, va="center")
    xa = 1.5 + 5.3 * math.tan(a) * 0.95; ax.plot([1.5, 2.9], [0.3, 5.75], color=RED, ls=":", lw=1)
    ax.add_patch(Circle((2.9, 5.75), 0.12, fc="none", ec="#FFC000", lw=1.5)); ax.text(1.0, 5.75, "apparent\nposition", fontsize=7.5, va="center")
    ax.set_title("(a) Star appears higher – twinkling", fontsize=9)
    ax = axs[1]; ax.set_xlim(-3.4, 3.4); ax.set_ylim(-2.4, 3.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, -2.6), 3.6, fc="#DDEBF7", ec="none")); ax.add_patch(Circle((0, -2.6), 2.6, fc="#A9D18E", ec=INK))
    ax.text(0, -1.8, "Earth", ha="center", fontsize=9); ax.text(-2.9, 0.9, "atmosphere", fontsize=8, rotation=38)
    O = (0, 0.0); ax.plot(*O, "o", color=INK, ms=4); ax.text(0.1, 0.12, "observer", fontsize=8)
    ax.plot([-3.2, 3.2], [0, 0], color="#7F7F7F", lw=0.9, ls="--"); ax.text(-3.3, 0.12, "horizon", fontsize=8)
    ax.add_patch(Circle((3.0, -0.75), 0.25, fc="#FFC000", ec=INK)); ax.text(2.6, -1.45, "real Sun\n(below horizon)", fontsize=7.5, ha="center")
    xs = np.linspace(0.05, 2.75, 50); ys = -0.58 * (xs / 2.75) ** 1.6 + 0.0 * xs
    ax.plot(xs, ys * 1.15 * (1 - 0.0), color=RED, lw=1.5)
    ax.plot([0, 2.9], [0, 0.55], color=RED, ls=":", lw=1); ax.add_patch(Circle((3.0, 0.57), 0.25, fc="none", ec="#FFC000", lw=1.6)); ax.text(2.1, 1.05, "apparent Sun", fontsize=7.5)
    ax.set_title("(b) Sun seen before sunrise / after sunset", fontsize=9)
    fig.tight_layout()
    return save(fig, path)


def prism(path):
    fig, ax = plt.subplots(figsize=(6.4, 3.4)); ax.set_xlim(-4.5, 8.9); ax.set_ylim(-5.6, 4.6); ax.set_aspect("equal"); ax.axis("off")
    A = 60.0; h = 4.0; base = 2 * h * math.tan(d2r(A / 2))
    apex, bl, br = (0, h), (-base / 2, 0), (base / 2, 0)
    ax.add_patch(Polygon([apex, bl, br], fc="#E8F1FA", ec=INK, lw=1.5)); ax.text(0, 0.35, "glass prism", ha="center", fontsize=8.5)
    # left face direction and normal
    f1 = np.array(apex) - np.array(bl); f1 /= np.linalg.norm(f1); n1 = np.array([-f1[1], f1[0]])  # outward normal (points left/up)
    P = np.array(bl) + 0.5 * (np.array(apex) - np.array(bl))
    i = 48.0
    inc_dir = -(math.cos(d2r(i)) * n1) + math.sin(d2r(i)) * (-f1)   # incoming from left-below the normal
    # rotate so the ray comes from lower left going up-right
    inc_dir = np.array([math.cos(d2r(10)), math.sin(d2r(10))])
    cosi = -inc_dir @ n1; i_ang = r2d(math.acos(cosi))
    src = P - 4.0 * inc_dir; ax.plot([src[0], P[0]], [src[1], P[1]], color="#404040", lw=2.4); ax.text(src[0], src[1] + 0.25, "white light (sunlight)", fontsize=8.5)
    f2 = np.array(br) - np.array(apex); f2 /= np.linalg.norm(f2); n2 = np.array([-f2[1], f2[0]])
    if n2[0] < 0: n2 = -n2
    cols = [("R", "#C00000", 1.50), ("O", "#ED7D31", 1.52), ("Y", "#FFC000", 1.54), ("G", "#70AD47", 1.56), ("B", "#4472C4", 1.58), ("I", "#3B2C8F", 1.60), ("V", "#7030A0", 1.62)]
    devs = []
    for name, c, n in cols:
        # refraction at face 1 (vector Snell)
        mu = 1 / n; ci = -inc_dir @ n1; st = mu * mu * (1 - ci * ci); t1 = mu * inc_dir + (mu * ci - math.sqrt(1 - st)) * n1
        # intersection with face 2: apex + s*(br-apex)
        M = np.array([[t1[0], -(br[0] - apex[0])], [t1[1], -(br[1] - apex[1])]]); sol = np.linalg.solve(M, np.array(apex) - P); Q = P + sol[0] * t1
        mu2 = n; ci2 = -t1 @ (-n2); nn = -n2; st2 = mu2 * mu2 * (1 - ci2 * ci2)
        assert st2 < 1
        t2 = mu2 * t1 + (mu2 * ci2 - math.sqrt(1 - st2)) * nn
        ax.plot([P[0], Q[0]], [P[1], Q[1]], color=c, lw=0.9)
        end = Q + ((7.85 - Q[0]) / t2[0]) * t2; ax.plot([Q[0], end[0]], [Q[1], end[1]], color=c, lw=1.6); ax.text(end[0] + 0.45, end[1], name, fontsize=8.5, color=c, va="center", fontweight="bold")
        devs.append(r2d(math.atan2(t2[1], t2[0])))
    assert devs[0] > devs[-1]   # red deviates least (points higher)
    ax.text(5.6, 3.6, "red deviates least, violet most\n(spread exaggerated for clarity)", fontsize=8.5, ha="center")
    ax.add_patch(Rectangle((7.85, -5.3), 0.25, 6.7, fc="white", ec=INK)); ax.text(8.0, 1.6, "screen", fontsize=8, ha="center")
    return save(fig, path)


def spectrum(path):
    fig, ax = plt.subplots(figsize=(6.4, 1.3))
    wl = np.linspace(400, 700, 300)
    def rgb(w):
        if w < 440: return ((440 - w) / 40 * 0.6, 0, 1)
        if w < 490: return (0, (w - 440) / 50, 1)
        if w < 510: return (0, 1, (510 - w) / 20)
        if w < 580: return ((w - 510) / 70, 1, 0)
        if w < 645: return (1, (645 - w) / 65, 0)
        return (1, 0, 0)
    for w in wl: ax.axvspan(w, w + 1.01, color=rgb(w))
    for w, s in ((410, "V"), (440, "I"), (470, "B"), (520, "G"), (575, "Y"), (600, "O"), (660, "R")): ax.text(w, 1.08, s, ha="center", fontsize=9, fontweight="bold")
    ax.set_xlim(400, 700); ax.set_ylim(0, 1); ax.set_yticks([]); ax.set_xlabel("wavelength (nm);  1 nm = 10$^{-9}$ m", fontsize=8.5); ax.tick_params(labelsize=8)
    return save(fig, path)


def tir(path):
    n = 1.33; ic = r2d(math.asin(1 / n)); assert abs(ic - 48.75) < 0.05
    fig, ax = plt.subplots(figsize=(6.6, 3.2)); ax.set_xlim(-5.2, 7.4); ax.set_ylim(-3.2, 2.9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((-5.2, -3.2), 12.6, 3.2, fc="#DDEBF7", ec="none")); ax.axhline(0, color=INK, lw=1.2)
    ax.text(-5.0, 2.4, "Air (rarer)", fontsize=9); ax.text(-5.0, -2.9, "Water (denser)", fontsize=9)
    S = (-2.6, -2.8); ax.add_patch(Circle(S, 0.15, fc="#FFC000", ec=INK)); ax.text(-3.0, -3.15, "light source", fontsize=8)
    for i, c, lab in ((25, RED, "1"), (ic, GREEN, "2"), (62, BLUE, "3")):
        P = (S[0] + (0 - S[1]) * math.tan(d2r(i)), 0); ray(ax, S, P, c=c)
        ax.plot([P[0], P[0]], [-1.0, 1.0], color="#7F7F7F", ls="--", lw=0.7)
        refl = (P[0] + 2.4 * math.sin(d2r(i)), -2.4 * math.cos(d2r(i)))
        r = snell(i, n, 1.0)
        if r is not None and i < ic - 0.01:
            out = (P[0] + 2.4 * math.sin(d2r(r)), 2.4 * math.cos(d2r(r))); ray(ax, P, out, c=c); ray(ax, P, refl, c=c, lw=0.8)
            ax.text(out[0] - 0.4, out[1] + 0.05, "refracted (r > i)", fontsize=7.5, color=c); ax.text(refl[0] - 0.9, refl[1] - 0.3, "partial reflection", fontsize=7.5, color=c)
        elif r is not None or abs(i - ic) < 0.01:
            ray(ax, P, (P[0] + 2.8, 0.02), c=c); ax.text(P[0] + 0.2, 0.15, f"i = i$_c$ ≈ {ic:.0f}°, r = 90°", fontsize=8, color=c)
        else:
            ray(ax, P, refl, c=c); ax.text(refl[0] - 0.6, refl[1] - 0.35, "total internal reflection (i > i$_c$)", fontsize=7.5, color=c)
    ax.text(1.2, 2.5, f"critical angle for water: sin i$_c$ = 1/1.33 → i$_c$ ≈ {ic:.1f}°", fontsize=8.5, ha="center")
    return save(fig, path)


def rainbow(path):
    fig, ax = plt.subplots(figsize=(5.0, 3.6)); ax.set_xlim(-3.6, 4.6); ax.set_ylim(-3.4, 2.6); ax.set_aspect("equal"); ax.axis("off")
    R = 1.8; ax.add_patch(Circle((0, 0), R, fc="#DDEBF7", ec="#2F5597", lw=1.4)); ax.text(2.6, -1.6, "water droplet", ha="center", fontsize=8.5)
    b = 0.86 * R; P = np.array([-math.sqrt(R * R - b * b), b]); d = np.array([1.0, 0.0])
    ax.plot([-3.5, P[0]], [b, b], color="#404040", lw=2.2); ax.text(-3.5, b + 0.2, "sunlight", fontsize=8.5)
    for name, c, n in (("red", "#C00000", 1.33), ("violet", "#7030A0", 1.40)):
        nrm = P / R; ci = -d @ nrm; mu = 1 / n; t = mu * d + (mu * ci - math.sqrt(1 - mu * mu * (1 - ci * ci))) * nrm
        s = -2 * (P @ t); Q = P + s * t; ax.plot([P[0], Q[0]], [P[1], Q[1]], color=c, lw=1.1)
        nq = Q / R; t2 = t - 2 * (t @ nq) * nq; s2 = -2 * (Q @ t2); Rr = Q + s2 * t2; ax.plot([Q[0], Rr[0]], [Q[1], Rr[1]], color=c, lw=1.1)
        nr = Rr / R; ci3 = -t2 @ (-nr); mu3 = n; t3 = mu3 * t2 + (mu3 * ci3 - math.sqrt(1 - mu3 * mu3 * (1 - ci3 * ci3))) * (-nr)
        ax.plot([Rr[0], Rr[0] + 1.3 * t3[0]], [Rr[1], Rr[1] + 1.3 * t3[1]], color=c, lw=1.6)
        ax.text(Rr[0] + 1.35 * t3[0] + (0.1 if name == "red" else -0.75), Rr[1] + 1.35 * t3[1] - 0.15, name, fontsize=8, color=c)
    ax.text(2.0, 1.2, "internal\nreflection", fontsize=8, ha="left"); ax.text(-2.9, 0.5, "refraction +\ndispersion", fontsize=8)
    ax.text(0.6, -2.9, "refraction + further\ndispersion on leaving", fontsize=8)
    return save(fig, path)


ALL = dict(slab=slab, three=three, coin=coin, mirage=mirage, star_sun=star_sun, spectrum=spectrum, prism=prism, tir=tir, rainbow=rainbow)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
