"""Physics diagram primitives for Gurukul NOTES (used by np11_XX_figs.py and np12_XX_figs.py)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, INK
import numpy as np
from matplotlib.patches import FancyArrowPatch, Circle, Ellipse, Rectangle, Polygon, Arc, FancyBboxPatch
RED, BLUE, GREEN, GREY, ORANGE, PURPLE, TEAL = "#C00000", "#1F5FA8", "#3F7D20", "#7F7F7F", "#C55A11", "#6A3D9A", "#117A78"
LB, LY, LG, LR, LGR, LP = "#DCEAF7", "#FFF2CC", "#E2F0D9", "#FBE0DC", "#EDEDED", "#E9DFF3"


def canvas(w, h, xl, yl, equal=True):
    """w inch wide; h=None -> height from the limits (equal scale)."""
    if h is None: h = w * (yl[1] - yl[0]) / (xl[1] - xl[0])
    fig = plt.figure(figsize=(w, h)); ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.set_xlim(*xl); ax.set_ylim(*yl)
    if equal: ax.set_aspect("equal")
    return fig, ax


def save(fig, path, check=True):
    """Save; report labels that overlap each other or leave the canvas."""
    if check:
        fig.canvas.draw(); r = fig.canvas.get_renderer(); W, H = fig.bbox.width, fig.bbox.height; items = []
        for ax in fig.axes:
            for t in ax.texts:
                if t.get_text().strip():
                    items.append((t.get_text(), t.get_window_extent(r).shrunk(0.86, 0.72)))
        name = os.path.basename(path)
        for i, (s, b) in enumerate(items):
            if b.x0 < -2 or b.y0 < -2 or b.x1 > W + 2 or b.y1 > H + 2: print(f"  [{name}] outside canvas: {s!r}")
            for s2, b2 in items[i + 1:]:
                if b.overlaps(b2): print(f"  [{name}] overlap: {s!r} / {s2!r}")
    fig.savefig(path, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.05); plt.close(fig); return path


def T(ax, x, y, s, c=INK, fs=11, b=True, ha="center", va="center", rot=0, bg=None, **k):
    if bg: k["bbox"] = dict(fc=bg, ec="none", pad=1.0)
    return ax.text(x, y, s, color=c, fontsize=fs, fontweight="bold" if b else "normal", ha=ha, va=va, rotation=rot, zorder=k.pop("zorder", 6), **k)


def L(ax, *pts, c=INK, lw=1.8, ls="-", z=2, **k): ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=lw, ls=ls, zorder=z, solid_capstyle="round", **k)


def V(ax, p, q, c=RED, lw=2.0, ls="-", ms=14, rad=0.0, style="-|>", z=4):
    """arrow (vector / ray) p -> q"""
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, lw=lw, color=c, linestyle=ls, shrinkA=0, shrinkB=0, connectionstyle=f"arc3,rad={rad}", zorder=z))


def dim(ax, p, q, s, off=(0, 0), c=GREY, fs=10.5, lw=1.1, tc=INK, bg="white"):
    """double-headed dimension line with a label at its middle (shifted by off)"""
    V(ax, p, q, c, lw, ms=9, style="<|-|>"); T(ax, (p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1], s, tc, fs, bg=bg)


def ray(ax, p, q, c=RED, lw=1.6, at=0.55, ls="-"):
    """line with an arrow head part-way (light ray, field line)"""
    L(ax, p, q, c=c, lw=lw, ls=ls); p, q = np.array(p, float), np.array(q, float); m = p + at * (q - p); u = (q - p) / np.hypot(*(q - p)) * 1e-3
    V(ax, tuple(m - u), tuple(m + u), c, lw, ms=12)


def curve(ax, x, y, c=BLUE, lw=2.0, ls="-", arrow=None, z=3):
    ax.plot(x, y, color=c, lw=lw, ls=ls, zorder=z)
    for a in ([arrow] if isinstance(arrow, (int, float)) else arrow or []):
        i = min(int(a * (len(x) - 1)), len(x) - 2); V(ax, (x[i], y[i]), (x[i + 1], y[i + 1]), c, lw, ms=12)


def dot(ax, *P, c=INK, r=5, z=5):
    for p in P: ax.plot(*p, "o", color=c, ms=r, zorder=z)


def circ(ax, c, r, fc="none", ec=INK, lw=1.8, ls="-", z=2, **k): ax.add_patch(Circle(c, r, fc=fc, ec=ec, lw=lw, ls=ls, zorder=z, **k))
def ell(ax, c, w, h, ang=0, fc="none", ec=INK, lw=1.6, ls="-", z=2): ax.add_patch(Ellipse(c, w, h, angle=ang, fc=fc, ec=ec, lw=lw, ls=ls, zorder=z))
def rect(ax, x, y, w, h, fc=LB, ec=INK, lw=1.6, z=2, ang=0, ls="-", **k): ax.add_patch(Rectangle((x, y), w, h, angle=ang, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls, **k))
def poly(ax, pts, fc="none", ec=INK, lw=1.8, z=2, ls="-", **k): ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls, **k))


def block(ax, x, y, w, h, s, fc=LB, fs=11, ec="#555", tc=INK, z=3):
    """centred rounded label box"""
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0,rounding_size=0.12", fc=fc, ec=ec, lw=1.4, zorder=z)); T(ax, x, y, s, tc, fs)


def ang(ax, c, r, a1, a2, s=None, k=1.35, col=INK, fs=11, lw=1.3, arrow=False):
    """angle arc from a1 to a2 degrees at c, label at radius k*r"""
    t = np.radians(np.linspace(a1, a2, 40)); ax.plot(c[0] + r * np.cos(t), c[1] + r * np.sin(t), color=col, lw=lw, zorder=3)
    if arrow: V(ax, (c[0] + r * np.cos(t[-3]), c[1] + r * np.sin(t[-3])), (c[0] + r * np.cos(t[-1]), c[1] + r * np.sin(t[-1])), col, lw, ms=10)
    if s: m = np.radians((a1 + a2) / 2); T(ax, c[0] + k * r * np.cos(m), c[1] + k * r * np.sin(m), s, col, fs)


def pt(c, r, deg): return (c[0] + r * np.cos(np.radians(deg)), c[1] + r * np.sin(np.radians(deg)))


def right(ax, p, a, b, s=0.18, c=INK):
    p, a, b = (np.array(v, float) for v in (p, a, b)); u = (a - p) / np.hypot(*(a - p)) * s; v = (b - p) / np.hypot(*(b - p)) * s
    L(ax, p + u, p + u + v, p + v, c=c, lw=1.1)


def hatch(ax, p, q, side=1, n=14, d=0.16, c=INK, lw=1.8):
    """rigid support / ground: line p-q with hatching on one side"""
    L(ax, p, q, c=c, lw=lw); p, q = np.array(p, float), np.array(q, float); u = (q - p) / np.hypot(*(q - p)); nrm = np.array([-u[1], u[0]]) * side
    for t in np.linspace(0.02, 0.98, n): a = p + t * (q - p); L(ax, a, a + d * (nrm - 0.8 * u), c=c, lw=0.8)


def spring(ax, p, q, n=9, w=0.16, c=INK, lw=1.5, lead=0.12):
    p, q = np.array(p, float), np.array(q, float); u = q - p; l = np.hypot(*u); u = u / l; v = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, 40 * n); a = p + lead * l * u; s = (1 - 2 * lead) * l
    X = a[None] + np.outer(t * s, u) + np.outer(w * np.sin(2 * np.pi * n * t), v); L(ax, p, *X, q, c=c, lw=lw)


# ---------- circuit elements (between points p and q; wire included) ----------
def _uv(p, q): p, q = np.array(p, float), np.array(q, float); l = np.hypot(*(q - p)); u = (q - p) / l; return p, q, l, u, np.array([-u[1], u[0]])
def resistor(ax, p, q, s=None, size=0.9, h=0.13, off=0.34, c=INK, fs=11, tc=INK):
    p, q, l, u, v = _uv(p, q); a = p + (l - size) / 2 * u; n = 6; P = [a] + [a + size * (i + 0.5) / n * u + (h if i % 2 == 0 else -h) * v for i in range(n)] + [a + size * u]
    L(ax, p, *P, q, c=c, lw=1.6)
    if s: m = (p + q) / 2 + off * v; T(ax, m[0], m[1], s, tc, fs)
def cell(ax, p, q, s=None, off=0.45, n=1, c=INK, fs=11, gap=0.14, big=0.3, small=0.15, sign=True):
    """n cells; the long (positive) plate faces p"""
    p, q, l, u, v = _uv(p, q); tot = (2 * n - 1) * gap; a = p + (l - tot) / 2 * u; L(ax, p, a, c=c, lw=1.6); L(ax, a + tot * u, q, c=c, lw=1.6)
    for i in range(2 * n): b = a + i * gap * u; k = big if i % 2 == 0 else small; L(ax, b - k * v, b + k * v, c=c, lw=1.6 if i % 2 == 0 else 3)
    if sign: m = a - 0.16 * u + 0.24 * v; T(ax, m[0], m[1], "+", RED, 10); m = a + (tot + 0.16) * u + 0.24 * v; T(ax, m[0], m[1], "–", BLUE, 10)
    if s: m = (p + q) / 2 + off * v; T(ax, m[0], m[1], s, c, fs)
def capacitor(ax, p, q, s=None, off=0.5, gap=0.16, h=0.3, c=INK, fs=11):
    p, q, l, u, v = _uv(p, q); a = p + (l - gap) / 2 * u; b = a + gap * u; L(ax, p, a, c=c, lw=1.6); L(ax, b, q, c=c, lw=1.6)
    for x in (a, b): L(ax, x - h * v, x + h * v, c=c, lw=2.4)
    if s: m = (p + q) / 2 + off * v; T(ax, m[0], m[1], s, c, fs)
def inductor(ax, p, q, s=None, n=4, size=1.0, off=0.42, c=INK, fs=11, core=False):
    p, q, l, u, v = _uv(p, q); a = p + (l - size) / 2 * u; r = size / (2 * n); P = [p, a]
    for i in range(n):
        for t in np.linspace(np.pi, 0, 14): P.append(a + (2 * i + 1) * r * u + r * np.cos(t) * u + 1.25 * r * np.sin(t) * v)
    L(ax, *P, q, c=c, lw=1.6)
    if core:
        for k in (0.24, 0.3): L(ax, a + k * v, a + size * u + k * v, c=c, lw=1.2)
    if s: m = (p + q) / 2 + off * v; T(ax, m[0], m[1], s, c, fs)
def meter(ax, p, q, s, r=0.24, c=INK, fc="white", fs=11):
    p, q, l, u, v = _uv(p, q); m = (p + q) / 2; L(ax, p, m - r * u, c=c, lw=1.6); L(ax, m + r * u, q, c=c, lw=1.6); circ(ax, m, r, fc=fc, lw=1.6, z=3); T(ax, m[0], m[1], s, c, fs)
def ac(ax, p, q, s=None, r=0.26, off=0.48, c=INK, fs=11):
    p, q, l, u, v = _uv(p, q); m = (p + q) / 2; L(ax, p, m - r * u, c=c, lw=1.6); L(ax, m + r * u, q, c=c, lw=1.6); circ(ax, m, r, fc="white", lw=1.6, z=3)
    t = np.linspace(-1, 1, 40); ax.plot(m[0] + 0.62 * r * t, m[1] + 0.35 * r * np.sin(np.pi * t), color=c, lw=1.5, zorder=4)
    if s: k = m + off * v; T(ax, k[0], k[1], s, c, fs)
def key(ax, p, q, s="K", off=0.34, closed=False, c=INK, fs=11):
    p, q, l, u, v = _uv(p, q); m = (p + q) / 2; a, b = m - 0.16 * u, m + 0.16 * u; L(ax, p, a, c=c, lw=1.6); L(ax, b, q, c=c, lw=1.6)
    for x in (a, b): circ(ax, x, 0.045, fc="white", lw=1.3, z=4)
    L(ax, a, b if closed else a + 0.3 * u + 0.17 * v, c=c, lw=1.6)
    if s: k = m + off * v; T(ax, k[0], k[1], s, c, fs)
def diode(ax, p, q, s=None, off=0.42, h=0.17, c=INK, fc=LB, fs=11, zener=False, led=False):
    """anode at p, cathode at q"""
    p, q, l, u, v = _uv(p, q); m = (p + q) / 2; a, b = m - h * u, m + h * u; L(ax, p, a, c=c, lw=1.6); L(ax, b, q, c=c, lw=1.6)
    poly(ax, [a + h * v, a - h * v, b], fc=fc, ec=c, lw=1.5, z=3); L(ax, b + h * v, b - h * v, c=c, lw=2.2)
    if zener: L(ax, b + h * v, b + h * v + 0.09 * u, c=c, lw=2.2); L(ax, b - h * v, b - h * v - 0.09 * u, c=c, lw=2.2)
    if led:
        for k in (-0.05, 0.12): e = m + k * u + 0.24 * v; V(ax, e, e + 0.2 * v + 0.12 * u, ORANGE, 1.2, ms=8)
    if s: k = m + off * v; T(ax, k[0], k[1], s, c, fs)
def ground(ax, p, s=0.22, c=INK):
    for i, k in enumerate((1, 0.62, 0.25)): L(ax, (p[0] - k * s, p[1] - 0.09 * i), (p[0] + k * s, p[1] - 0.09 * i), c=c, lw=1.6)


# ---------- axes / graphs ----------
def axes(ax, O, w, h, xl="", yl="", fs=11, neg=(0, 0), c=INK, o="O"):
    """arrowed axes from O; neg = (left, down) extension"""
    V(ax, (O[0] - neg[0], O[1]), (O[0] + w, O[1]), c, 1.5, ms=12); V(ax, (O[0], O[1] - neg[1]), (O[0], O[1] + h), c, 1.5, ms=12)
    if xl: T(ax, O[0] + w, O[1] - 0.28, xl, c, fs, ha="right")
    if yl: T(ax, O[0] + 0.02, O[1] + h + 0.2, yl, c, fs, ha="center")
    if o: T(ax, O[0] - 0.18, O[1] - 0.2, o, c, fs)


def magnet(ax, x, y, w, h, lab=("N", "S"), vertical=False, fs=12):
    """bar magnet with lower-left corner (x, y); first label is left / bottom"""
    cols = {"N": "#E06666", "S": "#6FA8DC"}
    for i, s in enumerate(lab):
        X, Y, a, b = (x, y + i * h / 2, w, h / 2) if vertical else (x + i * w / 2, y, w / 2, h)
        rect(ax, X, Y, a, b, fc=cols.get(s, LGR), z=3); T(ax, X + a / 2, Y + b / 2, s, "white", fs)


def field_dots(ax, xs, ys, kind="x", c=BLUE, s=0.09, r=0.11, circle=False):
    """uniform field into (x) or out of (.) the page"""
    for x in xs:
        for y in ys:
            if circle: circ(ax, (x, y), r, ec=c, lw=1.0, z=1)
            if kind == "x": L(ax, (x - s, y - s), (x + s, y + s), c=c, lw=1.2, z=1); L(ax, (x - s, y + s), (x + s, y - s), c=c, lw=1.2, z=1)
            else: ax.plot(x, y, "o", color=c, ms=3, zorder=1)


def pchip(xs, ys):
    """monotone cubic interpolation through points; returns f(x)"""
    xs, ys = np.array(xs, float), np.array(ys, float); h = np.diff(xs); d = np.diff(ys) / h; m = np.zeros(len(xs))
    m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(xs) - 1):
        if d[i - 1] * d[i] > 0: w1, w2 = 2 * h[i] + h[i - 1], h[i] + 2 * h[i - 1]; m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
    def f(x):
        x = np.asarray(x, float); i = np.clip(np.searchsorted(xs, x) - 1, 0, len(h) - 1); t = (x - xs[i]) / h[i]
        return (1 + 2 * t) * (1 - t)**2 * ys[i] + t * (1 - t)**2 * h[i] * m[i] + t * t * (3 - 2 * t) * ys[i + 1] + t * t * (t - 1) * h[i] * m[i + 1]
    return f


def test_all(ALL, out, only=None):
    """render figures to out/<name>.png and build contact sheets out/_0.png ... (3 x 2 figures each)"""
    from PIL import Image, ImageDraw
    os.makedirs(out, exist_ok=True); names = [k for k in ALL if not only or k in only]
    for k in names: ALL[k](f"{out}/{k}.png")
    W, y, x, rowh, sheets, cur = 2010, 16, 6, 0, [], []
    for k in names:                                   # shelf packing: 3 per row, rows as tall as their tallest figure
        im = Image.open(f"{out}/{k}.png").convert("RGB"); im.thumbnail((655, 700))
        if x + 655 > W: x, y, rowh = 6, y + rowh + 22, 0
        if y + im.size[1] > 1500: sheets.append((cur, y + rowh)); cur, x, y, rowh = [], 6, 16, 0
        cur.append((k, im, x, y)); rowh = max(rowh, im.size[1]); x += 668
    sheets.append((cur, y + rowh))
    for n, (cur, h) in enumerate(sheets):
        sh = Image.new("RGB", (W, h + 12), "white"); d = ImageDraw.Draw(sh)
        for k, im, x, y in cur: sh.paste(im, (x, y)); d.text((x, y - 13), k, fill="red"); d.rectangle([x - 2, y - 2, x + im.size[0] + 2, y + im.size[1] + 2], outline="#ccc")
        sh.save(f"{out}/_{n}.png"); print(f"{out}/_{n}.png")
