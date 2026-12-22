"""Biology diagram primitives for Gurukul NOTES (on top of pf.py): smooth organic shapes, leaves, labels with leader lines."""
from pf import *
from scipy.interpolate import splprep, splev
import pf as _pf
K = 0.76          # figures are drawn smaller so that the labels are about 8 pt when printed


def canvas(w, h, xl, yl, equal=True): return _pf.canvas(w * K, h and h * K, xl, yl, equal)


SKIN, PINK, FLESH, YEL, BRN, DG = "#F6D7C3", "#F4B6C2", "#E8998D", "#FFE08A", "#8B5A2B", "#2E6B1F"


def spl(pts, closed=True, n=240, s=0):
    p = np.array(pts, float)
    if closed: p = np.vstack([p, p[:1]])
    k = min(3, len(p) - 1); tck, _ = splprep(p.T, s=s, per=closed, k=k); return np.array(splev(np.linspace(0, 1, n), tck)).T


def blob(ax, pts, fc=LG, ec=INK, lw=1.6, z=2, ls="-", **k):
    """smooth closed shape through the points"""
    q = spl(pts); ax.add_patch(Polygon(q, closed=True, fc=fc, ec=ec, lw=lw, zorder=z, ls=ls, **k)); return q


def wire(ax, pts, c=INK, lw=1.6, z=3, ls="-"):
    """smooth open curve through the points"""
    q = spl(pts, closed=False); ax.plot(q[:, 0], q[:, 1], color=c, lw=lw, zorder=z, ls=ls, solid_capstyle="round"); return q


def tube(ax, pts, w, fc=LB, ec=INK, lw=1.4, z=3, taper=None, cap=True):
    """organic tube of width w along a smooth line; taper=(w0,w1)"""
    q = spl(pts, closed=False, n=160); d = np.gradient(q, axis=0); nrm = np.c_[-d[:, 1], d[:, 0]] / np.hypot(*d.T)[:, None]
    h = (np.linspace(taper[0], taper[1], len(q)) if taper else np.full(len(q), w)) / 2; a, b = q + nrm * h[:, None], q - nrm * h[:, None]
    def arc(c, v, r):
        t0 = np.arctan2(v[1], v[0]); t = np.linspace(t0, t0 - np.pi, 14); return np.c_[c[0] + r * np.cos(t), c[1] + r * np.sin(t)]
    pts2 = np.vstack([a, arc(q[-1], nrm[-1], h[-1]), b[::-1], arc(q[0], -nrm[0], h[0])]) if cap else np.vstack([a, b[::-1]])
    ax.add_patch(Polygon(pts2, closed=True, fc=fc, ec=ec, lw=lw, zorder=z)); return q


def leaf(ax, base, ang_, l, w, fc="#8FC46B", ec=DG, veins=4, z=3, lw=1.2):
    t = np.linspace(0, 1, 40); y = w / 2 * np.sin(np.pi * t**0.8); u = np.array([np.cos(np.radians(ang_)), np.sin(np.radians(ang_))]); n = np.array([-u[1], u[0]])
    P = np.array(base) + np.outer(t * l, u); up, lo = P + np.outer(y, n), P - np.outer(y, n)
    ax.add_patch(Polygon(np.vstack([up, lo[::-1]]), closed=True, fc=fc, ec=ec, lw=lw, zorder=z)); ax.plot(P[:, 0], P[:, 1], color=ec, lw=lw, zorder=z + .1)
    for i in range(1, veins + 1):
        k = int(i * 34 / (veins + 1)); m = min(k + 5, 38)
        for e, s in ((up, 1), (lo, -1)): ax.plot([P[k, 0], .85 * e[m, 0] + .15 * P[m, 0]], [P[k, 1], .85 * e[m, 1] + .15 * P[m, 1]], color=ec, lw=lw * .55, zorder=z + .1)


def lab(ax, s, tip, at, ha=None, c=INK, fs=10, lw=0.9, lc="#555", b=False, z=7, bg=None, dot_=True, via=None):
    """label at `at` with a leader line to `tip`"""
    ha = ha or ("left" if at[0] > tip[0] + 1e-9 else "right" if at[0] < tip[0] - 1e-9 else "center")
    pts = [at] + ([via] if via else []) + [tip]; ax.plot([p[0] for p in pts], [p[1] for p in pts], color=lc, lw=lw, zorder=z - .5)
    if dot_: ax.plot(*tip, "o", color=lc, ms=2.4, zorder=z - .4)
    r = ax.get_xlim(); g = (r[1] - r[0]) * .006; T(ax, at[0] + (g if ha == "left" else -g if ha == "right" else 0), at[1] + (0 if ha != "center" else (1.6 * g if at[1] > tip[1] else -1.6 * g)), s, c, fs, b, ha=ha, va="center" if ha != "center" else ("bottom" if at[1] > tip[1] else "top"), bg=bg)


def scatter(ax, inside, n, box, c=BLUE, r=2, seed=1, z=4, m="o"):
    """n random dots inside a polygon (Nx2 array)"""
    from matplotlib.path import Path
    g = np.random.default_rng(seed); P = Path(inside); k = []
    while len(k) < n:
        q = (g.uniform(box[0], box[1]), g.uniform(box[2], box[3]))
        if P.contains_point(q): k.append(q)
    k = np.array(k); ax.plot(k[:, 0], k[:, 1], m, color=c, ms=r, zorder=z, mew=0); return k


def cilia(ax, q, l=.12, c=INK, lw=.8, every=5, z=2, out=1):
    """hairs along a closed outline q"""
    d = np.gradient(q, axis=0); n = np.c_[d[:, 1], -d[:, 0]] / np.hypot(*d.T)[:, None]
    if np.sum(q[:-1, 0] * q[1:, 1] - q[1:, 0] * q[:-1, 1]) < 0: n = -n
    for i in range(0, len(q), every): ax.plot([q[i, 0], q[i, 0] + out * l * n[i, 0]], [q[i, 1], q[i, 1] + out * l * n[i, 1]], color=c, lw=lw, zorder=z)


def flow(ax, boxes, y, x0, w, h, gap, fc=LB, fs=10, col=INK, fcs=None):
    """row of boxes joined by arrows"""
    for i, s in enumerate(boxes):
        x = x0 + i * (w + gap); block(ax, x + w / 2, y, w, h, s, (fcs or [fc] * 99)[i], fs)
        if i: V(ax, (x - gap + .02, y), (x - .02, y), col, 1.6, ms=11)
