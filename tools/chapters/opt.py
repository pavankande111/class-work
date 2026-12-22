"""Ray-optics helpers for physics figures: vector refraction / reflection, mirrors, lenses, prisms, eye, tree."""
from pf import *


def unit(v): v = np.array(v, float); return v / np.hypot(*v)
def refr(d, n, mu):
    """refract unit d at a surface with normal n (either sense); mu = n1/n2. None -> total internal reflection"""
    d, n = unit(d), unit(n); n = -n if d @ n > 0 else n; c = -d @ n; k = 1 - mu * mu * (1 - c * c)
    return None if k < 0 else unit(mu * d + (mu * c - np.sqrt(k)) * n)
def refl(d, n): d, n = unit(d), unit(n); return d - 2 * (d @ n) * n
def hit(p, d, a, b):
    """point where the ray p + t d meets the line ab"""
    p, d, a, b = (np.array(v, float) for v in (p, d, a, b)); t = np.linalg.solve(np.array([d, a - b]).T, a - p)[0]; return p + t * d
def cross(p, q, a, b): return hit(p, np.array(q, float) - np.array(p, float), a, b)
def hitc(p, d, c, r):
    """far intersection of the ray with a circle"""
    p, d, c = np.array(p, float), unit(d), np.array(c, float); w = p - c; b = w @ d; return p + (-b + np.sqrt(b * b - w @ w + r * r)) * d


def lens(ax, x, y, h, sl=.3, sr=.3, t=0, fc="#CFE6F7", z=3):
    """lens of half-height h centred on (x, y); sl, sr = bulge of the left / right face (negative = hollow); t = edge thickness"""
    v = np.linspace(-1, 1, 41); poly(ax, [(x - t / 2 - sl * (1 - k * k), y + h * k) for k in v] + [(x + t / 2 + sr * (1 - k * k), y + h * k) for k in v[::-1]], fc=fc, ec=INK, lw=1.6, z=z)
def mirror(ax, x, y, h, R, side=1, n=16, hat=True):
    """spherical mirror with pole (x, y), centre at x + R (sign gives the side); hatching on +side of x"""
    v = np.linspace(-h, h, 60); X = x + R - np.sign(R) * np.sqrt(R * R - v * v); ax.plot(X, y + v, color=INK, lw=2.6, zorder=4)
    if hat:
        for k in np.linspace(1, 58, n).astype(int): L(ax, (X[k], y + v[k]), (X[k] + .16 * side, y + v[k] + .12), lw=.9)
def tir(ax, c, a, sx, sy, fc="#CFE6F7"): poly(ax, [(c[0] + sx * a, c[1] + sy * a), (c[0] - sx * a, c[1] + sy * a), (c[0] + sx * a, c[1] - sy * a)], fc=fc, lw=1.6, z=2)
def eye(ax, x, y, s=.3, d=-1):
    """eye looking towards direction d (-1 = left)"""
    t = np.linspace(-.9, .9, 30); ax.plot(x + d * s * (np.cos(t) - .6) * 1.4, y + s * np.sin(t), color=INK, lw=1.8, zorder=6); L(ax, (x + d * s * .05, y + s * .75), (x - d * s * 1.1, y), (x + d * s * .05, y - s * .75), lw=1.8, z=6); circ(ax, (x + d * s * .28, y), s * .24, fc=INK, z=7)
def tree(ax, x, y, h, up=1, al=1):
    rect(ax, x - .05 * h, y, .1 * h, .5 * h * up, fc="#A9805B", lw=1, alpha=al)
    for a, b, r in ((0, .75, .24), (-.17, .58, .19), (.17, .58, .19)): circ(ax, (x + a * h, y + up * b * h), r * h, fc="#9CC98A", ec="#3F7D20", lw=1.2, alpha=al)
