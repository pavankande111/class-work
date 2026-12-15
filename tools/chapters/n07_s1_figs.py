"""Diagrams for Notes – Std 10 Science 1, Ch 7 Lenses.
All image positions come from the lens formula 1/v - 1/u = 1/f and rays are traced paraxially
(a ray at height y with slope s leaves a thin lens of focal length f with slope s - y/f)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
from matplotlib.patches import Circle, Polygon, Ellipse, Arc, Rectangle, Wedge
import numpy as np

RED, BLUE, GREEN, GREY = "#C00000", "#2F75B5", "#548235", "#7F7F7F"


def image(u, f):
    if abs(1 / f + 1 / u) < 1e-12: return math.inf
    return 1 / (1 / f + 1 / u)


def lens(ax, x=0.0, h=1.8, kind="convex", w=0.22, fc="#DDEBF7"):
    y = np.linspace(-h, h, 60)
    if kind == "convex":
        xr = x + w * (1 - (y / h) ** 2) + 0.02; xl = x - w * (1 - (y / h) ** 2) - 0.02
    else:
        xr = x + 0.05 + w * (y / h) ** 2; xl = x - 0.05 - w * (y / h) ** 2
    ax.add_patch(Polygon(np.c_[np.r_[xr, xl[::-1]], np.r_[y, y[::-1]]], fc=fc, ec="#2F5597", lw=1.2, zorder=2))


def arrow_obj(ax, x, h, c=INK, ls="-", lw=2.0):
    ax.annotate("", xy=(x, h), xytext=(x, 0), arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, ls=ls, mutation_scale=12), zorder=4)


def seg(ax, p, q, c=RED, lw=1.3, ls="-", arrow=False):
    ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=lw, ls=ls, zorder=3)
    if arrow:
        m = (0.55 * p[0] + 0.45 * q[0], 0.55 * p[1] + 0.45 * q[1]); d = (q[0] - p[0], q[1] - p[1]); L = math.hypot(*d)
        ax.annotate("", xy=(m[0] + 0.05 * d[0] / L, m[1] + 0.05 * d[1] / L), xytext=(m[0] - 0.12 * d[0] / L, m[1] - 0.12 * d[1] / L),
                    arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=10), zorder=3)


def trace(x0, y0, s, lenses, x_end):
    """Return polyline points of a paraxial ray through lenses [(x, f), ...] sorted by x."""
    pts = [(x0, y0)]; x, y = x0, y0
    for xl, f in lenses:
        y = y + s * (xl - x); x = xl; pts.append((x, y)); s = s - y / f
    pts.append((x_end, y + s * (x_end - x)))
    return pts, s


def axis_marks(ax, f, xmin, xmax, labels=True):
    ax.plot([xmin, xmax], [0, 0], color=INK, lw=0.9, zorder=1)
    if labels:
        for x, s in ((-2 * f, "2F$_1$"), (-f, "F$_1$"), (f, "F$_2$"), (2 * f, "2F$_2$")):
            if xmin < x < xmax: ax.plot(x, 0, "o", color=INK, ms=2.5); ax.text(x, -0.38, s, ha="center", fontsize=7.5)
        ax.text(0.08, -0.38, "O", fontsize=7.5)


def convex_case(ax, u, f=2.0, ho=1.0, title=""):
    v = image(u, f)
    xmax = (v + 1.6) if (v != math.inf and v > 0) else 2.6 * f
    xmax = max(xmax, 2.4 * f + 0.4); xmin = min(u - 0.6, -2.4 * f - 0.4)
    lens(ax, 0, h=2.4 if abs(ho * v / u if v != math.inf else 1) > 1.6 else 1.8)
    axis_marks(ax, f, xmin, xmax)
    arrow_obj(ax, u, ho, c=INK); ax.text(u, ho + 0.15, "A", ha="center", fontsize=7.5); ax.text(u - 0.25, -0.38, "", fontsize=7)
    # ray 1: parallel then through F2
    seg(ax, (u, ho), (0, ho), arrow=True)
    s1 = -ho / f; seg(ax, (0, ho), (xmax, ho + s1 * xmax))
    # ray 2: through O
    s2 = ho / (0 - u) * -1  # slope of line from (u, ho) through origin
    s2 = -ho / (-u) * 1 if u < 0 else 0
    s2 = (0 - ho) / (0 - u)
    seg(ax, (u, ho), (xmax, s2 * xmax), c=BLUE, arrow=True)
    if v == math.inf:
        ax.text(xmax - 0.1, 1.4, "parallel rays:\nimage at infinity", ha="right", fontsize=7.5)
    elif v > 0:
        hi = ho * v / u; arrow_obj(ax, v, hi, c=GREEN)
        ax.text(v + 0.1, hi - 0.1 if hi < 0 else hi, "A$'$", fontsize=7.5, color=GREEN)
    else:
        hi = ho * v / u
        seg(ax, (0, ho), (v, ho + s1 * v), ls=":", lw=1.0); seg(ax, (u, ho), (v, s2 * v), c=BLUE, ls=":", lw=1.0)
        arrow_obj(ax, v, hi, c=GREEN, ls="--"); ax.text(v - 0.2, hi + 0.12, "A$'$ (virtual)", fontsize=7.5, color=GREEN, ha="center")
        xmin = min(xmin, v - 0.5)
    ylim = 2.6 if v == math.inf or abs(ho * v / u) < 2.2 else abs(ho * v / u) + 0.5
    ax.set_xlim(xmin, xmax); ax.set_ylim(-ylim, ylim); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=8.5)
    return v


def types(path):
    fig, ax = plt.subplots(figsize=(7.0, 2.2)); ax.set_xlim(0, 14); ax.set_ylim(-2.4, 2.0); ax.set_aspect("equal"); ax.axis("off")
    y = np.linspace(-1.5, 1.5, 60); t = (y / 1.5) ** 2
    shapes = [("Biconvex", 0.35 * (1 - t), -0.35 * (1 - t)), ("Plano-\nconvex", 0.5 * (1 - t), 0 * t - 0.1),
              ("Positive\nmeniscus", 0.5 * (1 - t) + 0.05, 0.25 * (1 - t) - 0.05), ("Biconcave", 0.1 + 0.3 * t, -0.1 - 0.3 * t),
              ("Plano-\nconcave", 0.1 + 0.4 * t, 0 * t - 0.1), ("Negative\nmeniscus", 0.1 + 0.25 * (1 - t) + 0.25 * t * 0 + 0.3 * t - 0.25 * (1 - t) * 0, -0.1 + 0.4 * (1 - t) - 0.4)]
    # rebuild negative meniscus explicitly: both surfaces curve the same way, thinner at the centre
    shapes[5] = ("Negative\nmeniscus", 0.45 * (1 - t) + 0.4 * t * 0 + 0.0, 0.05 + 0.0 * t)
    xs = [1.2, 3.5, 5.8, 8.1, 10.4, 12.7]
    for (name, r, l), x0 in zip(shapes, xs):
        if name.startswith("Negative"):
            r = x0 + 0.3 - 0.35 * (1 - t); l = x0 - 0.3 - 0.6 * (1 - t) * 0.9 + 0.0
            r = x0 + 0.25 + 0.15 * (1 - t); l = x0 - 0.35 + 0.55 * (1 - t)
        else:
            r = x0 + r; l = x0 + l
        ax.add_patch(Polygon(np.c_[np.r_[r, l[::-1]], np.r_[y, y[::-1]]], fc="#DDEBF7", ec="#2F5597", lw=1.2))
        ax.text(x0, -2.15, name, ha="center", fontsize=8)
    ax.text(3.5, 1.75, "converging (thicker at centre)", ha="center", fontsize=8, color=GREEN)
    ax.text(10.4, 1.75, "diverging (thinner at centre)", ha="center", fontsize=8, color=RED)
    return save(fig, path)


def cross(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.9))
    # (a) convex: intersection of two circles
    ax = axs[0]; R = 2.6; d = 4.2   # centres at ±d/2
    c1, c2 = (d / 2, 0), (-d / 2, 0)
    ax.add_patch(Circle(c1, R, fill=False, ls="--", ec=GREY, lw=0.8)); ax.add_patch(Circle(c2, R, fill=False, ls="--", ec=GREY, lw=0.8))
    h = math.sqrt(R * R - (d / 2) ** 2); th = math.degrees(math.atan2(h, d / 2))
    a1 = np.radians(np.linspace(180 - th, 180 + th, 50)); a2 = np.radians(np.linspace(-th, th, 50))
    left = np.c_[c1[0] + R * np.cos(a1), R * np.sin(a1)]; right = np.c_[c2[0] + R * np.cos(a2), R * np.sin(a2)]
    ax.add_patch(Polygon(np.r_[right, left[::-1]], fc="#DDEBF7", ec="#2F5597", lw=1.4))
    ax.plot([-5, 5], [0, 0], color=INK, lw=0.8)
    for p, s in ((c1, "C$_1$"), (c2, "C$_2$")): ax.plot(*p, "o", color=INK, ms=3); ax.text(p[0], -0.4, s, ha="center", fontsize=8.5)
    ax.plot(0, 0, "o", color=INK, ms=3); ax.text(0.1, 0.15, "O", fontsize=8.5)
    ax.plot([c1[0], c1[0] + R * math.cos(math.radians(150))], [0, R * math.sin(math.radians(150))], color=GREEN, lw=1); ax.text(1.4, 0.75, "R$_1$", fontsize=8.5, color=GREEN)
    ax.plot([c2[0], c2[0] + R * math.cos(math.radians(-30))], [0, R * math.sin(math.radians(-30))], color=GREEN, lw=1); ax.text(-1.6, -0.95, "R$_2$", fontsize=8.5, color=GREEN)
    ax.text(-0.8, 1.15, "1", fontsize=8.5, fontweight="bold"); ax.text(0.55, 1.15, "2", fontsize=8.5, fontweight="bold")
    ax.text(4.0, 2.3, "S$_1$", fontsize=8.5); ax.text(-4.4, 2.3, "S$_2$", fontsize=8.5)
    ax.text(-4.9, 0.12, "principal axis", fontsize=7.5)
    ax.set_xlim(-5, 5); ax.set_ylim(-2.9, 2.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(a) Convex lens", fontsize=9)
    # (b) concave
    ax = axs[1]; R = 2.0; d = 4.8; c1, c2 = (-d / 2, 0), (d / 2, 0)
    ax.add_patch(Circle(c1, R, fill=False, ls="--", ec=GREY, lw=0.8)); ax.add_patch(Circle(c2, R, fill=False, ls="--", ec=GREY, lw=0.8))
    H = 1.4; th = math.degrees(math.asin(H / R))
    a1 = np.radians(np.linspace(-th, th, 40)); a2 = np.radians(np.linspace(180 - th, 180 + th, 40))
    left = np.c_[c1[0] + R * np.cos(a1), R * np.sin(a1)]; right = np.c_[c2[0] + R * np.cos(a2), R * np.sin(a2)]
    ax.add_patch(Polygon(np.r_[left, right], fc="#DDEBF7", ec="#2F5597", lw=1.4))
    ax.plot([-5, 5], [0, 0], color=INK, lw=0.8)
    for p, s in ((c1, "C$_1$"), (c2, "C$_2$")): ax.plot(*p, "o", color=INK, ms=3); ax.text(p[0], -0.4, s, ha="center", fontsize=8.5)
    ax.plot(0, 0, "o", color=INK, ms=3); ax.text(0.08, 0.15, "O", fontsize=8.5)
    ax.plot([c1[0], c1[0] + R * math.cos(math.radians(35))], [0, R * math.sin(math.radians(35))], color=GREEN, lw=1); ax.text(-1.9, 0.75, "R$_1$", fontsize=8.5, color=GREEN)
    ax.plot([c2[0], c2[0] + R * math.cos(math.radians(215))], [0, R * math.sin(math.radians(215))], color=GREEN, lw=1); ax.text(1.4, -0.95, "R$_2$", fontsize=8.5, color=GREEN)
    ax.text(-0.6, 1.0, "1", fontsize=8.5, fontweight="bold"); ax.text(0.35, 1.0, "2", fontsize=8.5, fontweight="bold")
    ax.text(-4.6, 1.8, "S$_1$", fontsize=8.5); ax.text(4.2, 1.8, "S$_2$", fontsize=8.5)
    ax.set_xlim(-5, 5); ax.set_ylim(-2.9, 2.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(b) Concave lens", fontsize=9)
    fig.tight_layout()
    return save(fig, path)


def focus(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.6)); f = 2.4
    for ax, kind in zip(axs, ("convex", "concave")):
        ax.set_xlim(-3.6, 4.2); ax.set_ylim(-1.9, 1.9); ax.set_aspect("equal"); ax.axis("off")
        lens(ax, 0, 1.5, kind); ax.plot([-3.6, 4.2], [0, 0], color=INK, lw=0.8)
        ff = f if kind == "convex" else -f
        for y in (-1.1, -0.55, 0.55, 1.1):
            seg(ax, (-3.4, y), (0, y), arrow=True)
            s = -y / ff; seg(ax, (0, y), (4.0, y + s * 4.0))
            if kind == "concave": seg(ax, (0, y), (-f, 0), ls=":", lw=0.9)
        seg(ax, (-3.4, 0), (4.0, 0))
        for x, s in ((-f, "F$_1$"), (f, "F$_2$")): ax.plot(x, 0, "o", color=INK, ms=3); ax.text(x, -0.35, s, ha="center", fontsize=8.5)
        ax.text(0.08, -0.35, "O", fontsize=8.5)
        xs = (0, f) if kind == "convex" else (-f, 0)
        ax.annotate("", xy=(xs[1], -1.65), xytext=(xs[0], -1.65), arrowprops=dict(arrowstyle="<->", lw=0.8)); ax.text(sum(xs) / 2, -1.6, "f", ha="center", va="bottom", fontsize=9, style="italic")
        ax.set_title("(a) convex lens – converging" if kind == "convex" else "(b) concave lens – diverging", fontsize=9)
    fig.tight_layout()
    return save(fig, path)


def rules(path):
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.3)); f = 1.8
    for k, ax in enumerate(axs):
        ax.set_xlim(-3.6, 3.6); ax.set_ylim(-1.8, 1.8); ax.set_aspect("equal"); ax.axis("off")
        lens(ax, 0, 1.5); axis_marks(ax, f, -3.6, 3.6); ax.texts[-1].remove() if False else None
        if k == 0:
            seg(ax, (-3.3, 1.0), (0, 1.0), arrow=True); seg(ax, (0, 1.0), (3.4, 1.0 - 3.4 / f), arrow=True); t = "Rule 1: parallel to axis →\npasses through F$_2$"
        elif k == 1:
            y0 = 1.0; s = y0 / f   # from point on axis-side: ray through F1 reaches lens at y0
            seg(ax, (-3.3, y0 - s * 3.3), (0, y0), arrow=True); seg(ax, (0, y0), (3.4, y0), arrow=True); t = "Rule 2: through F$_1$ →\nemerges parallel to axis"
        else:
            seg(ax, (-3.3, 1.2), (3.3, -1.2), arrow=True); t = "Rule 3: through O →\ngoes undeviated"
        ax.set_title(t, fontsize=8.2)
    fig.tight_layout()
    return save(fig, path)


def convex_all(path):
    fig, axs = plt.subplots(3, 2, figsize=(7.4, 8.4)); f = 2.0
    # 1: object at infinity – inclined parallel rays focus on focal plane (axis-parallel bundle -> F2 point)
    ax = axs[0, 0]; lens(ax, 0, 1.8); axis_marks(ax, f, -5, 5.2)
    for y in (-1.0, -0.4, 0.4, 1.0): seg(ax, (-4.8, y), (0, y), arrow=True); seg(ax, (0, y), (f, 0)); seg(ax, (f, 0), (f + (f - 0) * 0.9, -y * 0.9))
    ax.text(f + 0.2, 1.2, "point image", fontsize=7.5, ha="center", color=GREEN)
    ax.set_xlim(-5, 5.2); ax.set_ylim(-2.6, 2.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("1. Object at infinity → image at F$_2$ (point, real, inverted)", fontsize=8.5)
    cases = [(-6.0, "2. Beyond 2F$_1$ → between F$_2$ and 2F$_2$, smaller, real"), (-4.0, "3. At 2F$_1$ → at 2F$_2$, same size, real"),
             (-3.0, "4. Between F$_1$ and 2F$_1$ → beyond 2F$_2$, larger, real"), (-2.0, "5. At F$_1$ → at infinity, very large"),
             (-1.2, "6. Between F$_1$ and O → same side, enlarged, virtual, erect")]
    vs = []
    for ax, (u, t) in zip([axs[0, 1], axs[1, 0], axs[1, 1], axs[2, 0], axs[2, 1]], cases): vs.append(convex_case(ax, u, f, 1.0, t))
    assert 2 < vs[0] < 4 and abs(vs[1] - 4) < 1e-9 and vs[2] > 4 and vs[3] == math.inf and vs[4] < 0
    fig.tight_layout()
    return save(fig, path)


def concave_img(path):
    f = -2.0; u = -3.0; ho = 1.2; v = image(u, f); hi = ho * v / u
    assert -2 < v < 0 and 0 < hi < ho
    fig, ax = plt.subplots(figsize=(5.6, 3.4)); ax.set_xlim(-5.0, 3.0); ax.set_ylim(-2.4, 2.6); ax.set_aspect("equal"); ax.axis("off")
    lens(ax, 0, 1.8, "concave"); ax.plot([-5, 3.6], [0, 0], color=INK, lw=0.9)
    for x, s in ((-4, "2F$_1$"), (-2, "F$_1$"), (2, "F$_2$")): ax.plot(x, 0, "o", color=INK, ms=2.5); ax.text(x, -0.35, s, ha="center", fontsize=8)
    ax.text(0.1, -0.35, "O", fontsize=8)
    arrow_obj(ax, u, ho); ax.text(u, ho + 0.15, "P", ha="center", fontsize=8.5); ax.text(u, -0.35, "Q", ha="center", fontsize=8)
    seg(ax, (u, ho), (0, ho), arrow=True); s = -ho / f; seg(ax, (0, ho), (2.2, ho + s * 2.2), arrow=True); seg(ax, (0, ho), (f, 0), ls=":", lw=1.0)
    ax.text(0.1, ho + 0.15, "A", fontsize=8.5); ax.text(2.0, ho + s * 2.0 - 0.35, "D", fontsize=8.5)
    s2 = -ho / u; seg(ax, (u, ho), (2.8, ho + s2 * (2.8 - u)), c=BLUE, arrow=True)
    arrow_obj(ax, v, hi, c=GREEN, ls="--"); ax.text(v + 0.1, hi + 0.1, "P$_1$", fontsize=8.5, color=GREEN); ax.text(v + 0.05, -0.35, "Q$_1$", fontsize=8, color=GREEN)
    ax.text(-4.9, -2.2, f"u = –3, f = –2  ⇒  v = {v:.1f} (virtual, erect, diminished)", fontsize=8)
    return save(fig, path)


def sign(path):
    fig, ax = plt.subplots(figsize=(5.6, 3.0)); ax.set_xlim(-5, 5); ax.set_ylim(-2.8, 2.6); ax.set_aspect("equal"); ax.axis("off")
    lens(ax, 0, 1.7); ax.annotate("", xy=(4.8, 0), xytext=(-4.8, 0), arrowprops=dict(arrowstyle="-|>", lw=1)); ax.annotate("", xy=(0, 2.4), xytext=(0, -2.4), arrowprops=dict(arrowstyle="-|>", lw=0.8, color=GREY))
    ax.text(4.6, 0.15, "X (principal axis)", ha="right", fontsize=8); ax.text(0.15, -0.35, "O (origin)", fontsize=8)
    ax.annotate("", xy=(-1.2, 2.2), xytext=(-4.4, 2.2), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.4)); ax.text(-4.4, 2.35, "direction of incident light", fontsize=8, color=RED)
    ax.text(-2.6, -1.0, "distances to the LEFT\nof O: negative (–)", ha="center", fontsize=8); ax.text(2.6, -1.0, "distances to the RIGHT\nof O: positive (+)", ha="center", fontsize=8)
    ax.text(0.4, 1.4, "heights above axis: +", fontsize=8, color=GREEN); ax.text(0.4, -1.8, "heights below axis: –", fontsize=8, color=GREEN)
    arrow_obj(ax, -3.2, 0.9); ax.text(-3.2, 1.05, "object (always on left, u is –)", fontsize=7.5, ha="center")
    ax.text(-4.9, -2.6, "Convex lens: f is +       Concave lens: f is –", fontsize=8.5, fontweight="bold")
    return save(fig, path)


def eye(path):
    fig, ax = plt.subplots(figsize=(6.4, 4.0)); ax.set_xlim(-4.6, 5.6); ax.set_ylim(-3.2, 3.2); ax.set_aspect("equal"); ax.axis("off")
    R = 2.4
    ax.add_patch(Circle((0.6, 0), R + 0.12, fc="white", ec=INK, lw=2.2))              # sclera
    ax.add_patch(Circle((0.6, 0), R - 0.02, fc="none", ec="#7F6000", lw=1.2))          # choroid
    ax.add_patch(Arc((0.6, 0), 2 * (R - 0.12), 2 * (R - 0.12), theta1=-130, theta2=130, ec=RED, lw=1.6))  # retina
    ax.add_patch(Arc((-1.55, 0), 1.6, 2.6, theta1=110, theta2=250, ec="#2F5597", lw=2.0))  # cornea bulge
    ax.add_patch(Ellipse((-0.9, 0), 0.55, 1.6, fc="#DDEBF7", ec="#2F5597", lw=1.3))      # lens
    for s in (1, -1):
        ax.plot([-1.35, -1.35], [s * 0.35, s * 1.25], color="#8B4513", lw=3)          # iris
        ax.add_patch(Ellipse((-0.9, s * 1.15), 0.5, 0.35, fc="#F4B183", ec=INK, lw=0.8))  # ciliary muscles
    ax.plot([2.95, 4.6], [0.15, 0.35], color="#BF9000", lw=4); ax.plot([2.95, 4.6], [-0.15, -0.35], color="#BF9000", lw=4)
    ax.plot(2.97, 0, "o", color=INK, ms=4)
    lab = [((-1.95, 1.2), (-4.4, 2.6), "cornea"), ((-1.35, 0.8), (-4.4, 1.6), "iris"), ((-1.35, 0.0), (-4.4, 0.4), "pupil"),
           ((-0.9, -0.5), (-4.4, -1.0), "crystalline lens"), ((-0.9, -1.15), (-4.4, -2.1), "ciliary muscles"), ((0.6, 2.5), (-1.6, 3.0), "sclera (sclerotic coat)"),
           ((1.9, 1.85), (3.2, 2.8), "choroid"), ((2.4, -1.4), (3.4, -2.6), "retina"), ((3.9, 0.3), (3.5, 1.3), "optic nerve"), ((2.97, 0), (4.0, -1.3), "optic disc (blind spot)")]
    for p, q, s in lab: ax.annotate(s, xy=p, xytext=q, fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))
    ax.text(0.9, -0.2, "vitreous humour", fontsize=7, color=GREY, ha="center")
    return save(fig, path)


def accommodation(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.5)); D = 2.4
    for ax, (near, t) in zip(axs, ((False, "(a) distant object: lens thin (flat), f largest"), (True, "(b) near object (25 cm): lens thick (rounded), f smaller"))):
        ax.set_xlim(-4.2, 3.4); ax.set_ylim(-1.8, 1.8); ax.set_aspect("equal"); ax.axis("off")
        ax.add_patch(Circle((1.2, 0), 1.25, fc="white", ec=INK, lw=1.6)); ax.add_patch(Arc((1.2, 0), 2.3, 2.3, theta1=-120, theta2=120, ec=RED, lw=1.2))
        ax.add_patch(Ellipse((0.15, 0), 0.25 if not near else 0.5, 1.1, fc="#DDEBF7", ec="#2F5597"))
        retina = 2.35
        if not near:
            f = retina - 0.15
            for y in (-0.45, 0.45): pts, _ = trace(-4.0, y, 0.0, [(0.15, f)], retina); ax.plot(*zip(*pts), color=RED, lw=1.1)
        else:
            src = -3.2; u = src - 0.15; f = 1 / (1 / (retina - 0.15) - 1 / u)
            assert f < retina - 0.15
            for s in (-0.13, 0.13): pts, _ = trace(src, 0.0, s, [(0.15, f)], retina); ax.plot(*zip(*pts), color=RED, lw=1.1)
            ax.plot(src, 0, "o", color=INK, ms=4); ax.text(src, 0.2, "near object", ha="center", fontsize=7.5)
        ax.plot(retina, 0, "o", color=GREEN, ms=4); ax.text(retina + 0.1, 0.15, "image on retina", fontsize=7.5, color=GREEN)
        ax.set_title(t, fontsize=8.3)
    fig.tight_layout()
    return save(fig, path)


def defects(path):
    fig, axs = plt.subplots(2, 2, figsize=(7.4, 4.8)); RT = 2.4; ex = 1.2   # eye lens at x=0, retina at x=RT
    def eyeball(ax):
        ax.add_patch(Circle((ex, 0), RT - ex + 0.05 + 0.0, fc="white", ec=INK, lw=1.6)) if False else None
        ax.add_patch(Ellipse((ex, 0), 2.5, 2.4, fc="white", ec=INK, lw=1.5)); ax.add_patch(Ellipse((0.0, 0), 0.32, 1.0, fc="#DDEBF7", ec="#2F5597"))
        ax.add_patch(Arc((ex, 0), 2.36, 2.26, theta1=-115, theta2=115, ec=RED, lw=1.1)); ax.axhline(0, color=GREY, lw=0.5)
    # myopia: eye f too short (2.0)
    fm = 2.0; fc_ = None
    ax = axs[0, 0]; eyeball(ax)
    for y in (-0.4, 0.4):
        pts, s = trace(-4.0, y, 0.0, [(0, fm)], RT); ax.plot(*zip(*pts), color=RED, lw=1.1)
    ax.plot(fm, 0, "o", color=GREEN, ms=4); ax.text(-2.2, 0.75, "image forms in front of retina", fontsize=7, color=GREEN, ha="center")
    ax.set_title("Myopia: distant object – image before retina", fontsize=8.3)
    # correction with concave lens at x=-1
    u_need = 1 / (1 / RT - 1 / fm); fcon = u_need + 1.0     # virtual source at x = -1 + fcon must equal u_need
    assert fcon < 0
    ax = axs[0, 1]; eyeball(ax); lens(ax, -1.0, 0.9, "concave", w=0.12)
    for y in (-0.4, 0.4):
        pts, s = trace(-4.0, y, 0.0, [(-1.0, fcon), (0, fm)], RT); ax.plot(*zip(*pts), color=RED, lw=1.1)
        assert abs(pts[-1][1]) < 1e-9
    ax.plot(RT, 0, "o", color=GREEN, ms=4); ax.text(-1.0, -1.25, f"concave lens (–ve power)", fontsize=7.5, ha="center")
    ax.set_title("Corrected with concave lens – image on retina", fontsize=8.3)
    # hypermetropia: near object at x=-3.2, eye can only reach f=2.1
    src = -3.4; fh = 2.1; v = image(src, fh); assert v > RT
    ax = axs[1, 0]; eyeball(ax)
    for s0 in (-0.12, 0.12):
        pts, s = trace(src, 0.0, s0, [(0, fh)], RT); ax.plot(*zip(*pts), color=RED, lw=1.1)
        ax.plot([RT, v], [pts[-1][1], 0], color=RED, lw=0.9, ls=":")
    ax.plot(src, 0, "o", color=INK, ms=4); ax.text(src, 0.2, "near object", fontsize=7.5, ha="center")
    ax.plot(v, 0, "o", color=GREEN, ms=4); ax.text(-2.2, -0.8, "image forms behind retina", fontsize=7, color=GREEN, ha="center")
    ax.set_title("Hypermetropia: near object – image behind retina", fontsize=8.3)
    xl = -1.0; up = 1 / (1 / RT - 1 / fh)                  # virtual object the eye needs
    fcv = 1 / (1 / (up - xl) - 1 / (src - xl)); assert fcv > 0
    ax = axs[1, 1]; eyeball(ax); lens(ax, xl, 0.9, "convex", w=0.12)
    for s0 in (-0.12, 0.12):
        pts, s = trace(src, 0.0, s0, [(xl, fcv), (0, fh)], RT); ax.plot(*zip(*pts), color=RED, lw=1.1); assert abs(pts[-1][1]) < 1e-9
    ax.plot(src, 0, "o", color=INK, ms=4); ax.plot(RT, 0, "o", color=GREEN, ms=4); ax.text(xl, -1.25, "convex lens (+ve power)", fontsize=7.5, ha="center")
    ax.set_title("Corrected with convex lens – image on retina", fontsize=8.3)
    for a in axs.flat: a.set_xlim(-4.2, 3.9); a.set_ylim(-1.5, 1.4); a.set_aspect("equal"); a.axis("off")
    fig.tight_layout()
    return save(fig, path)


def apparent(path):
    fig, ax = plt.subplots(figsize=(5.4, 2.4)); ax.set_xlim(-6.4, 1.4); ax.set_ylim(-0.6, 2.4); ax.set_aspect("equal"); ax.axis("off")
    E = (0.6, 0.0); ax.add_patch(Ellipse(E, 0.5, 0.35, fc="white", ec=INK)); ax.plot(*E, "o", color=INK, ms=3); ax.text(0.6, -0.45, "eye", ha="center", fontsize=8)
    ax.plot([-6.2, 0.6], [0, 0], color=GREY, lw=0.6)
    for x, nm, c in ((-2.0, "PQ (near)", GREEN), (-5.6, "P$_1$Q$_1$ (far)", BLUE)):
        arrow_obj(ax, x, 1.6, c=c); ax.plot([x, E[0]], [1.6, 0], color=c, lw=0.9, ls="--"); ax.text(x, 1.75, nm, ha="center", fontsize=8, color=c)
    a = math.degrees(math.atan2(1.6, 2.6)); b = math.degrees(math.atan2(1.6, 6.2))
    ax.add_patch(Arc(E, 1.6, 1.6, theta1=180 - a, theta2=180, ec=GREEN)); ax.text(-0.5, 0.35, "α", fontsize=10, color=GREEN)
    ax.add_patch(Arc(E, 2.8, 2.8, theta1=180 - b, theta2=180, ec=BLUE)); ax.text(-0.95, 0.06, "β", fontsize=10, color=BLUE)
    ax.text(-3.9, -0.45, "same height; α > β, so PQ looks bigger", ha="center", fontsize=8)
    return save(fig, path)


def simple_mic(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.8)); f = 2.0
    v = convex_case(axs[0], -1.3, f, 0.7, "(a) object between F and O – enlarged virtual erect image")
    assert v < 0 and abs(v / -1.3) > 2
    ax = axs[1]; lens(ax, 0, 1.6); axis_marks(ax, f, -3.2, 3.6)
    arrow_obj(ax, -f, 0.8); seg(ax, (-f, 0.8), (0, 0.8), arrow=True); seg(ax, (0, 0.8), (3.4, 0.8 - 3.4 * 0.8 / f))
    s2 = -0.8 / -f * -1; seg(ax, (-f, 0.8), (3.4, 0.8 - 0.8 / f * (3.4 + f)), c=BLUE, arrow=True)
    ax.text(3.3, 1.1, "rays parallel –\nimage at infinity", fontsize=7.5, ha="right")
    ax.set_xlim(-3.2, 3.6); ax.set_ylim(-1.9, 1.9); ax.set_aspect("equal"); ax.axis("off"); ax.set_title("(b) object at focus", fontsize=8.5)
    fig.tight_layout()
    return save(fig, path)


def compound(path):
    fo, fe = 1.0, 2.0; uo = -1.3; ho = 0.3
    vo = image(uo, fo); L = vo + 1.2; hi1 = ho * vo / uo; ue = vo - L; ve = image(ue, fe); hi2 = hi1 * ve / ue
    assert vo > 0 and -fe < ue < 0 and ve < 0
    fig, ax = plt.subplots(figsize=(7.0, 3.6)); xmin = min(L + ve - 2.9, uo - 0.8); ax.set_xlim(xmin, L + 2.2); ax.set_ylim(min(hi2, -2.1) - 0.4, 2.5); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([xmin, L + 2.2], [0, 0], color=INK, lw=0.8)
    lens(ax, 0, 0.8, w=0.18); lens(ax, L, 2.0, w=0.22)
    for x, s in ((fo, "F$_o$"), (-fo, "F$_o$"), (L - fe, "F$_e$"), (L + fe, "F$_e$")): ax.plot(x, 0, "o", color=INK, ms=2.5); ax.text(x, 0.15, s, ha="center", fontsize=7.5)
    arrow_obj(ax, uo, ho); ax.text(uo - 0.2, ho + 0.15, "object", ha="center", fontsize=7.5)
    arrow_obj(ax, vo, hi1, c=GREEN); ax.text(vo - 0.1, 0.3, "first image\n(real, inverted)", fontsize=7, color=GREEN, ha="center")
    for s0 in (0.0, -ho / -uo * 1.0):
        s0 = 0.0 if s0 == 0.0 else (0 - ho) / (0 - uo)
        pts, s = trace(uo, ho, s0, [(0, fo), (L, fe)], L + 2.0); ax.plot(*zip(*pts), color=RED, lw=1.1)
        xL, yL = pts[2]; ax.plot([xL, L + ve], [yL, yL + s * (ve)], color=RED, ls=":", lw=0.9)
    arrow_obj(ax, L + ve, hi2, c=BLUE, ls="--"); ax.text(L + ve - 2.8, hi2 + 0.1, "final image (virtual,\ninverted, highly magnified)", fontsize=7, color=BLUE)
    ax.text(0, 0.95, "objective\n(small f)", ha="center", fontsize=7.5); ax.text(L, 2.1, "eyepiece", ha="center", fontsize=7.5)
    ax.text(L + 1.6, 0.4, "eye", fontsize=7.5)
    return save(fig, path)


def telescope(path):
    fo, fe = 6.0, 1.5; L = fo + fe; s0 = -0.10
    fig, ax = plt.subplots(figsize=(7.0, 2.8)); ax.set_xlim(-3.4, L + 2.6); ax.set_ylim(-1.7, 1.6); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([-3.4, L + 2.6], [0, 0], color=INK, lw=0.8)
    lens(ax, 0, 1.3, w=0.14); lens(ax, L, 1.0, w=0.16)
    outs = []
    for y in (0.9, 0.3, -0.3):
        pts, s = trace(-3.2, y - s0 * 3.2 * -1 * -1, s0, [(0, fo), (L, fe)], L + 2.3)
        pts, s = trace(-3.2, y + 3.2 * s0 * -1 * 0 - (-3.2) * 0, s0, [(0, fo), (L, fe)], L + 2.3)
        ax.plot(*zip(*pts), color=RED, lw=1.1); outs.append(s)
    assert max(outs) - min(outs) < 1e-9          # emerge parallel (normal adjustment)
    yi = s0 * fo; arrow_obj(ax, fo, yi, c=GREEN); ax.text(fo - 1.6, yi - 0.75, "image by objective\n(at F$_o$ = F$_e$)", fontsize=7, color=GREEN, ha="center")
    ax.plot(fo, 0, "o", color=INK, ms=2.5)
    ax.text(0, 1.38, "objective (large aperture, long f$_o$)", ha="center", fontsize=7.5); ax.text(L, 1.05, "eyepiece\n(short f$_e$)", ha="center", fontsize=7.5)
    ax.text(-3.3, 1.05, "light from distant star", fontsize=7.5); ax.text(L + 1.0, -1.2, "eye", fontsize=7.5)
    ax.text(-3.3, -1.6, f"magnification ≈ f$_o$/f$_e$ = {fo / fe:.0f}", fontsize=7.5)
    return save(fig, path)


ALL = dict(types=types, cross=cross, focus=focus, rules=rules, convex_all=convex_all, concave_img=concave_img, sign=sign, eye=eye,
           accommodation=accommodation, defects=defects, apparent=apparent, simple_mic=simple_mic, compound=compound, telescope=telescope)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
