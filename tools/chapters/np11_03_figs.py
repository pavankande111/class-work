"""Diagrams for Notes - Physics XI, Ch 3 Motion in a Plane."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import *
W = 7.2


def path_(path):
    fig, ax = canvas(W, None, (.2, 11.8), (-.9, 2.5)); k = 1.6; X = lambda m: 1.0 + k * m
    V(ax, (.6, 0), (11.4, 0), INK, 1.4)
    for m in range(0, 7): L(ax, (X(m), -.1), (X(m), .1)); T(ax, X(m), -.35, f"{m} m", fs=10)
    for a, b, y, c, s in ((2, 5, .55, BLUE, "3 m"), (5, 4, 1.05, RED, "1 m"), (4, 1, 1.55, ORANGE, "3 m")): V(ax, (X(a), y), (X(b), y), c, 2.2); T(ax, (X(a) + X(b)) / 2, y + .22, s, c, 10.5)
    L(ax, (X(5), .55), (X(5), 1.05), c=GREY, ls=":"); L(ax, (X(4), 1.05), (X(4), 1.55), c=GREY, ls=":"); dot(ax, (X(2), .55)); T(ax, X(2) - .45, .55, "start", fs=10); T(ax, X(1) - .4, 1.55, "end", fs=10)
    T(ax, 9.9, 2.1, "path length = 3 + 1 + 3 = 7 m", BLUE, 10.5) ; T(ax, 5.5, -.78, "displacement from 2 m to 1 m = –1 m (magnitude 1 m)", GREEN, 10.5); V(ax, (X(2), .22), (X(1), .22), GREEN, 2.6)
    return save(fig, path)


def xt(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 7.9)); P = [(.8, 5.1), (4.8, 5.1), (8.8, 5.1), (.8, .2)]
    for o in P: axes(ax, o, 2.8, 2.5, "t", "x")
    o = P[0]; L(ax, (o[0], o[1] + 1.3), (o[0] + 2.3, o[1] + 1.3), c=BLUE, lw=2.4); T(ax, 2.0, 4.5, "(a) At rest: slope 0", fs=10.5)
    o = P[1]; L(ax, o, (o[0] + 2.1, o[1] + 2.0), c=BLUE, lw=2.4); T(ax, 6.1, 4.5, "(b) Uniform velocity, +x", fs=10.5)
    o = P[2]; L(ax, (o[0], o[1] + 1.9), (o[0] + 2.1, o[1] + .3), c=BLUE, lw=2.4); T(ax, 10.1, 4.5, "(c) Uniform velocity, –x", fs=10.5)
    o = P[3]; L(ax, *[(o[0] + .38 * i, o[1] + (1.7 if i % 2 else .7)) for i in range(7)], c=BLUE, lw=2.4); T(ax, 2.1, -.5, "(d) To and fro, constant speed", fs=10.5)
    o = (5.8, .2); axes(ax, o, 5.4, 3.3, "t", "x"); f = lambda t: .35 + .13 * t**2.0; t = np.linspace(.4, 4.75, 90); curve(ax, o[0] + t, o[1] + f(t), BLUE, 2.4)
    t1, t2, t0, t3, t4 = 1.0, 2.0, 2.75, 3.5, 4.5
    pt_ = lambda t: (o[0] + t, o[1] + f(t))
    for t, s in ((t1, "t₁"), (t2, "t₂"), (t0, "t₀"), (t3, "t₃"), (t4, "t₄")): L(ax, pt_(t), (o[0] + t, o[1]), c=GREY, ls=":", lw=1.2); T(ax, o[0] + t, o[1] - .25, s, fs=10.5)
    L(ax, pt_(t1), pt_(t4), c=ORANGE, lw=1.8); L(ax, pt_(t2), pt_(t3), c=GREEN, lw=1.8); s = .26 * t0; p = pt_(t0); L(ax, (p[0] - 1.5, p[1] - 1.5 * s), (p[0] + 1.75, p[1] + 1.75 * s), c=RED, lw=2)
    for t, s, dx, dy in ((t1, "A", -.1, .25), (t4, "B", -.25, .12), (t2, "C", -.12, .28), (t3, "D", .22, -.1)): dot(ax, pt_(t)); T(ax, pt_(t)[0] + dx, pt_(t)[1] + dy, s)
    T(ax, p[0] - 1.7, p[1] - 1.5 * .26 * t0, "P", RED); T(ax, p[0] + 1.95, p[1] + 1.75 * .26 * t0, "Q", RED); T(ax, 8.4, -.7, "(e) Non-uniform: tangent PQ at t₀ gives instantaneous velocity", fs=10.5)
    return save(fig, path)


def vt(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 7.2)); P = [(1.0, 4.4), (7.2, 4.4), (1.0, .2), (7.2, .2)]
    F = [lambda t: 0 * t + 1.6, lambda t: .7 + .42 * t, lambda t: 2.3 - .42 * t, lambda t: .4 + .105 * t**2]; N = ["(a) Constant velocity, a = 0", "(b) Uniform positive acceleration", "(c) Uniform negative acceleration", "(d) Non-uniform acceleration"]
    for i, (o, f, n) in enumerate(zip(P, F, N)):
        axes(ax, o, 4.2, 2.5, "t", "v"); a, b = 1.2, 3.0; t = np.linspace(a, b, 40); ax.fill_between(o[0] + t, o[1], o[1] + f(t), color=LY, zorder=1); t = np.linspace(0 if i < 3 else .3, 3.7 if i < 3 else 4.0, 60); curve(ax, o[0] + t, o[1] + f(t), BLUE, 2.4)
        for x, s in ((a, "t₁"), (b, "t₂")): L(ax, (o[0] + x, o[1]), (o[0] + x, o[1] + float(f(x)))); T(ax, o[0] + x, o[1] - .25, s, fs=10.5)
        if i in (1, 2):
            for x, s in ((a, "v₁"), (b, "v₂")): L(ax, (o[0], o[1] + f(x)), (o[0] + x, o[1] + f(x)), ls=":", c=GREY); T(ax, o[0] - .32, o[1] + f(x), s, fs=10.5)
        if i == 0: T(ax, o[0] - .32, o[1] + 1.6, "v₀", fs=10.5)
        T(ax, o[0] + 2.1, o[1] + .42, "displace-\nment" , GREY, 9.5); T(ax, o[0] + 1.9, o[1] - .68, n, fs=10.5)
    o = P[3]; f = F[3]; A, B = (o[0] + 1.2, o[1] + f(1.2)), (o[0] + 3.0, o[1] + f(3.0)); L(ax, A, B, c=ORANGE); s = .21 * 2.1; m = (o[0] + 2.1, o[1] + f(2.1)); L(ax, (m[0] - 1.5, m[1] - 1.5 * s), (m[0] + 1.7, m[1] + 1.7 * s), c=RED); T(ax, A[0] - .1, A[1] + .27, "A"); T(ax, B[0] - .1, B[1] + .27, "B"); T(ax, m[0] - 1.68, m[1] - 1.5 * s + .02, "C", RED); T(ax, m[0] + 1.88, m[1] + 1.7 * s, "D", RED)
    return save(fig, path)


def eqm(path):
    fig, ax = canvas(5.4, None, (-1, 6.6), (-.6, 4.6)); axes(ax, (0, 0), 6.0, 4.2, "time", "velocity"); A, B, C, D = (0, 1.4), (4.4, 3.6), (4.4, 1.4), (4.4, 0)
    poly(ax, [(0, 0), D, C, A], fc=LB); poly(ax, [A, C, B], fc=LR); L(ax, A, B, c=BLUE, lw=2.8); L(ax, (0, 3.6), B, ls=":", c=GREY)
    for p, s in (((-.55, 1.4), "A, u"), ((-.25, 3.6), "v"), ((4.65, 3.7), "B"), ((4.65, 1.4), "C"), ((4.65, -.22), "D"), ((4.35, -.25), "t")): T(ax, *p, s)
    T(ax, 2.2, .7, "area = ut"); T(ax, 3.2, 1.95, "½(v – u)t"); dim(ax, (5.2, 1.4), (5.2, 3.6), "v – u = at", fs=10.5); return save(fig, path)


def fall(path):
    fig, ax = canvas(W, None, (0, 12), (-.5, 5.2)); y0 = 4.8; k = .27
    L(ax, (1.7, y0), (3.4, y0), lw=1.2)
    for n in range(0, 5):
        y = y0 - k * n * n; circ(ax, (2.0, y), .13, fc=RED); L(ax, (2.3, y), (3.0, y), c=GREY, lw=1); T(ax, 1.2, y + (.12 if n == 0 else 0), f"t = {n}t₀" if n > 1 else ("t₀" if n else "t = 0"), fs=10)
        if n: dim(ax, (2.8, y0 - k * (n - 1)**2), (2.8, y), "", ); T(ax, 3.6, (y + y0 - k * (n - 1)**2) / 2, ["", "d₁", "3d₁", "5d₁", "7d₁"][n], BLUE, 11)
    T(ax, 2.2, -.1, "(a) Falling from rest: 1 : 3 : 5 : 7", fs=10.5)
    hatch(ax, (6.0, .3), (11.4, .3), side=-1, n=24); x = 7.6; circ(ax, (x, 4.8), .15, fc=BLUE); circ(ax, (x, .45), .15, fc=ORANGE); circ(ax, (x, .3 + 1.5), .17, fc=GREEN); V(ax, (x, 4.6), (x, 3.7), BLUE); V(ax, (x, .65), (x, 1.4), ORANGE)
    T(ax, 6.9, 4.8, "ball", BLUE, 10.5); T(ax, 6.55, .72, "stone\n15 m/s", ORANGE, 10.5); T(ax, 6.7, 1.8, "meet", GREEN, 10.5)
    dim(ax, (9.0, .3), (9.0, 1.8), "10 m"); dim(ax, (9.0, 1.8), (9.0, 4.8), "20 m"); dim(ax, (10.6, .3), (10.6, 4.8), "30 m"); L(ax, (x + .2, 1.8), (9.2, 1.8), ls=":", c=GREY); L(ax, (x + .2, 4.8), (10.8, 4.8), ls=":", c=GREY); T(ax, 8.7, -.25, "(b) Example 3.2: they meet after 2 s", fs=10.5)
    return save(fig, path)


def twod(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 4.3)); o = (.8, .3); axes(ax, o, 4.6, 3.7, "x", "y"); P, Q = (1.9, 2.0), (4.4, 3.3); t = np.linspace(0, 1, 60)
    b = lambda t: ((1 - t)**3 * 1.2 + 3 * (1 - t)**2 * t * 2.3 + 3 * (1 - t) * t**2 * 3.2 + t**3 * 5.1, (1 - t)**3 * 1.85 + 3 * (1 - t)**2 * t * 1.5 + 3 * (1 - t) * t**2 * 4.4 + t**3 * 2.95)
    X, Y = b(t); curve(ax, X, Y, GREY, 1.8); i, j = np.argmin(abs(X - 1.75)), np.argmin(abs(X - 4.4)); P, Q = (X[i], Y[i]), (X[j], Y[j])
    V(ax, o, P, BLUE, 2.2); V(ax, o, Q, BLUE, 2.2); V(ax, P, Q, RED, 2.4); T(ax, 1.05, 1.4, r"$\vec{r_1}$", BLUE, 14); T(ax, 3.1, 1.65, r"$\vec{r_2}$", BLUE, 14); T(ax, 2.75, 2.95, r"$\Delta\vec{r}$", RED, 14); T(ax, P[0] - .1, P[1] + .3, "P"); T(ax, Q[0] + .1, Q[1] + .28, "Q")
    C = (Q[0], P[1]); L(ax, P, C, Q, ls="--", c=GREY, lw=1.3); T(ax, 3.75, P[1] - .2, "Δx"); T(ax, Q[0] + .3, (P[1] + Q[1]) / 2, "Δy")
    for p, s in ((P, "x₁"), (Q, "x₂")): L(ax, p, (p[0], .3), ls=":", c=GREY, lw=1.1); T(ax, p[0], .05, s, fs=10.5)
    for p, s in ((P, "y₁"), (Q, "y₂")): L(ax, p, (.8, p[1]), ls=":", c=GREY, lw=1.1); T(ax, .5, p[1], s, fs=10.5)
    T(ax, 3.0, -.6, "(a) Displacement in a plane", fs=10.5)
    o = (7.0, .3); axes(ax, o, 4.6, 3.7, "x", "y"); x = np.linspace(.5, 3.9, 60); f = lambda x: .5 + 2.5 * (1 - np.exp(-.62 * x)); curve(ax, 7 + x, .3 + f(x), GREY, 1.8); a = 1.4; s = 2.5 * .62 * np.exp(-.62 * a); P = (7 + a, .3 + f(a)); Q = (P[0] + 1.9, P[1] + 1.9 * s); V(ax, o, P, BLUE, 2.2); V(ax, P, Q, RED, 2.6); V(ax, P, (Q[0], P[1]), GREEN, 2); V(ax, (Q[0], P[1]), Q, ORANGE, 2); ang(ax, P, .55, 0, np.degrees(np.arctan(s)), "θ", 1.45)
    T(ax, P[0] - .1, P[1] + .3, "P"); T(ax, Q[0] + .2, Q[1] + .15, "Q"); T(ax, 8.05, .95, r"$\vec{r}$", BLUE, 14); T(ax, P[0] + .8, P[1] + 1.0, r"$\vec{v}$", RED, 15); T(ax, P[0] + 1.1, P[1] - .25, r"$v_x$", GREEN, 13); T(ax, Q[0] + .32, P[1] + .55, r"$v_y$", ORANGE, 13); T(ax, 9.2, -.6, "(b) Velocity is along the tangent", fs=10.5)
    return save(fig, path)


def relv(path):
    fig, ax = canvas(W, None, (0, 12), (-.7, 3.9)); 
    for y, s, v, c, k in ((2.6, "A", "300 km/h", BLUE, 1), (1.0, "B", "350 km/h", RED, -1)):
        x = 2.4; ell(ax, (x, y), 1.7, .34, fc="#DDE6EE"); poly(ax, [(x + .1 * k, y), (x - .35 * k, y + .55), (x - .5 * k, y + .55), (x - .25 * k, y)], fc="#C5D3DF"); poly(ax, [(x + .1 * k, y), (x - .35 * k, y - .55), (x - .5 * k, y - .55), (x - .25 * k, y)], fc="#C5D3DF"); V(ax, (x + 1.0 * k, y), (x + 2.2 * k, y), c, 2.6); T(ax, x + 1.6 * k, y + .3, v, c, 10.5); T(ax, x + .5 * k, y, s, fs=11)
    T(ax, 2.6, -.05, "v(A rel. B) = 300 – (–350)\n= 650 km/h", GREEN, 10.5); T(ax, 2.6, -.6, "(a) Example 3.3", fs=10.5)
    O = (8.2, .5); k = .0095; N_ = (O[0], O[1] + 300 * k); E = (O[0] + 100 * k, O[1] + 300 * k); V(ax, O, N_, BLUE, 2.4); V(ax, O, E, GREEN, 2.8); V(ax, N_, E, RED, 2.2); T(ax, 7.3, 1.9, "plane w.r.t.\nEarth\n300 km/h", BLUE, 10.5); T(ax, 8.75, 3.65, "–(wind) 100 km/h", RED, 10.5); T(ax, 10.1, 1.7, "plane w.r.t. wind\n316 km/h", GREEN, 10.5); V(ax, (11.4, 2.7), (11.4, 3.4), INK, 1.3); T(ax, 11.4, 3.6, "N", fs=10); V(ax, (10.4, .5), (9.4, .5), ORANGE, 2.2); T(ax, 10.0, .22, "wind (E to W)", ORANGE, 10); T(ax, 9.2, -.6, "(b) Example 3.6", fs=10.5)
    return save(fig, path)


def proj(path):
    fig, ax = canvas(W, None, (-.9, 12.6), (-2.3, 6.0)); u, th, g = 9.6, np.radians(60), 9.0; ux, uy = u * np.cos(th), u * np.sin(th); s = 1.0; TT = 2 * uy / g; Rr = ux * TT; k = 11 / Rr; ky = 4.4 / (uy**2 / 2 / g)
    X = lambda t: k * ux * t; Y = lambda t: ky * (uy * t - g * t * t / 2); t = np.linspace(0, TT * 1.06, 120); curve(ax, X(t), Y(t), BLUE, 2.4); axes(ax, (0, 0), 12.3, 5.6, "x", "y"); H = Y(TT / 2)
    sx = 1.6; sy = 2.35 / (uy); th2 = np.degrees(np.arctan(ky * uy / (k * ux)))
    sc = .17; vx = k * ux * sc
    def vel(t, lab, dx, dy):
        p = np.array([X(t), Y(t)]); vy = ky * (uy - g * t) * sc; dot(ax, p, c=RED); V(ax, p, p + (vx, 0), GREEN, 2); T(ax, *(p + (dx, dy)), lab)
        if abs(vy) > .05: V(ax, p, p + (0, vy), ORANGE, 2); V(ax, p, p + (vx, vy), RED, 2.4)
        return p, vy
    p, vy = vel(0, "", -.3, -.3); T(ax, .75, .95 + .9, "u", RED, 13); T(ax, 1.3, -.32, "u cos θ", GREEN, 10.5); T(ax, -.5, 1.9, "u sin θ", ORANGE, 10.5, rot=90); ang(ax, (0, 0), .62, 0, th2, None); T(ax, .85, .3, "θ")
    p, vy = vel(TT * .25, "A", -.3, .2); T(ax, p[0] - .35, p[1] + 1.05, r"$v_y$", ORANGE, 12); T(ax, p[0] + 1.35, p[1] + 1.35, r"$\vec{v}$", RED, 13)
    p, vy = vel(TT * .5, "P", 0, .35); T(ax, p[0] + 1.35, p[1] + .32, r"$v_x=u_x,\ v_y=0$", GREEN, 12)
    p, vy = vel(TT * .75, "B", .3, .25); T(ax, p[0] - .35, p[1] - .8, r"$v_y$", ORANGE, 12); T(ax, p[0] + 1.35, p[1] - .75, r"$\vec{v}$", RED, 13)
    p, vy = vel(TT, "Q", -.3, -.3); T(ax, 11.6, -.75, "θ"); ang(ax, p, .62, -th2, 0, None); T(ax, 12.1, -1.9, r"$\vec{v}$", RED, 13)
    L(ax, (5.5, 0), (5.5, H), ls="--", c=GREY); T(ax, 5.5, 2.2, "H", bg="white"); dim(ax, (0, -.8), (11, -.8), "R (horizontal range)"); L(ax, (0, 0), (0, -.95), c=GREY, lw=1); T(ax, 5.5, -1.7, "horizontal component stays u cos θ; only the vertical component changes", GREY, 10.5)
    return save(fig, path)


def ranges(path):
    fig, ax = canvas(W, None, (-.5, 11.6), (-1.0, 6.0)); axes(ax, (0, 0), 11.2, 5.4, "x", "y"); R = 10.0
    for d, c in ((15, ORANGE), (30, GREEN), (45, RED), (60, GREEN), (75, ORANGE)):
        a = np.radians(d); r = R * np.sin(2 * a); x = np.linspace(0, r, 100); y = x * np.tan(a) * (1 - x / r); curve(ax, x, y, c, 2.6 if d == 45 else 1.9); T(ax, r / 2, y.max() + .22, f"{d}°", c, bg="white" if d in (45, 30) else None)
    for x, s in ((5, "R(15°) = R(75°)"), (8.66, "R(30°) = R(60°)"), (10, "R max")): dot(ax, (x, 0)); T(ax, x if x != 10 else 10.4, -.3 if x != 10 else .35, s, fs=10)
    T(ax, 5.5, -.8, "same speed u, different angles of projection", GREY, 10.5); return save(fig, path)


def parab(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 4.6)); A = (2.6, 4.3); a, b, cy = 1.9, .42, .5
    L(ax, (2.6 - a, cy), A, (2.6 + a, cy)); t = np.radians(np.linspace(180, 360, 60)); curve(ax, 2.6 + a * np.cos(t), cy + b * np.sin(t), INK, 1.8); t = np.radians(np.linspace(0, 180, 60)); curve(ax, 2.6 + a * np.cos(t), cy + b * np.sin(t), GREY, 1.2, ls="--")
    # plane parallel to the left side: exact section, projected
    Hc = A[1] - cy; pts = []
    for ph in np.linspace(-np.pi, np.pi, 721):
        den = 1 + np.cos(ph)
        if den < 1e-6: continue
        h = 1.15 / den  # x + y/slope = const => section of a cone by a plane parallel to its side
        if h <= 1.0: pts.append((h, ph))
    k = 1.0; P = [(2.6 + a * h * np.cos(p), A[1] - Hc * h + b * h * np.sin(p)) for h, p in pts]; poly(ax, P, fc=LR, ec=RED, lw=2); T(ax, 2.6, -.6, "(a) Cone cut parallel to its side", fs=10.5)
    o = (8.6, 1.0); f = .55; x = np.linspace(-2.3, 2.3, 80); curve(ax, o[0] + x, o[1] + x**2 / (4 * f), BLUE, 2.4); L(ax, (6.0, o[1] - f), (11.2, o[1] - f), lw=2); T(ax, 6.7, o[1] - f - .25, "directrix", fs=10.5); L(ax, (o[0], .1), (o[0], 4.2), ls="-.", c=GREY, lw=1.1); F_ = (o[0], o[1] + f); dot(ax, F_, c=RED); T(ax, o[0] - .5, F_[1] + .2, "focus", RED, 10.5); T(ax, o[0] - .42, o[1] - .2, "vertex", fs=10)
    L(ax, (o[0] - 2 * f, F_[1]), (o[0] + 2 * f, F_[1]), c=GREEN, lw=2.2); T(ax, 6.75, F_[1], "latus\nrectum", GREEN, 10.5); p = 1.75; M = (o[0] + p, o[1] + p * p / 4 / f); L(ax, F_, M, c=ORANGE, lw=1.4); L(ax, M, (M[0], o[1] - f), c=ORANGE, lw=1.4); dot(ax, M); T(ax, M[0] + .95, 1.8, "equal\ndistances", ORANGE, 10.5); T(ax, 8.6, -.6, "(b) Focus, directrix and latus rectum", fs=10.5)
    return save(fig, path)


def ucm(path):
    fig, ax = canvas(W, None, (0, 12), (-.9, 4.7)); o = (2.7, 2.1); r = 1.75; axes(ax, o, 2.4, 2.3, "x", "y", neg=(2.1, 2.0)); circ(ax, o, r, ec=BLUE); P = pt(o, r, 40); V(ax, o, P, RED, 2.4); L(ax, P, (P[0], o[1]), ls="--", c=GREY); L(ax, P, (o[0], P[1]), ls="--", c=GREY); ang(ax, o, .5, 0, 40, None); T(ax, 3.62, 2.34, "θ = ωt", fs=10); dot(ax, P, (o[0] + r, o[1])); T(ax, P[0] + .2, P[1] + .2, "P"); T(ax, o[0] + r + .3, o[1] - .25, "P₀"); T(ax, 3.2, 2.85, r"$\vec{r}$", RED, 14); V(ax, pt(o, r + .22, 95), pt(o, r + .22, 130), GREY, 1.6, rad=.2); T(ax, 2.7, -.65, "(a) Radius vector at time t", fs=10.5)
    o = (8.9, 2.1); circ(ax, o, r, ec=BLUE); dot(ax, o); T(ax, o[0], o[1] - .28, "O")
    for d in (30, 120, 210, 300): p = np.array(pt(o, r, d)); u = np.array([-np.sin(np.radians(d)), np.cos(np.radians(d))]); V(ax, p, p + 1.15 * u, GREEN, 2.4); V(ax, p, p + .8 * (np.array(o) - p) / r, RED, 2.4); dot(ax, p)
    p = pt(o, r, 30); T(ax, p[0] + .0, p[1] + 1.15, r"$\vec{v}$", GREEN, 15, ha="left"); T(ax, 9.75, 2.95, r"$\vec{a}$", RED, 15); T(ax, 8.9, -.65, "(b) Velocity: tangent;  acceleration: to centre", fs=10.5)
    return save(fig, path)


def conical(path):
    fig, ax = canvas(W, None, (0, 12), (-1.0, 5.0)); O = (3.2, 4.5); C = (3.2, 1.0); m = (1.2, 1.0); hatch(ax, (2.4, 4.5), (4.0, 4.5), side=1, n=9); ell(ax, C, 4.0, 1.0, ec=GREY, ls="--"); L(ax, O, C, ls="--", c=GREY); L(ax, O, m, lw=2); L(ax, m, C, ls=":", c=GREY); circ(ax, m, .17, fc=RED, z=5)
    ang(ax, O, .7, 240.3, 270, "θ", 1.35); T(ax, 1.85, 2.9, "l", fs=13); dim(ax, (3.75, 1.0), (3.75, 4.5), "h = l cos θ"); T(ax, 2.35, .78, "r = l sin θ", fs=10); T(ax, 3.4, 4.25, "O") ; T(ax, 3.45, .78, "O′"); T(ax, .85, 1.0, "m"); V(ax, (4.5, .62), (5.0, .8), GREY, 1.6); T(ax, 3.0, -.75, "(a) Conical pendulum", fs=10.5)
    p = np.array([7.6, 1.8]); q = np.degrees(np.arctan2(3.5, 2.0)); Tn = 2.7; e = p + Tn * np.array([np.cos(np.radians(q)), np.sin(np.radians(q))]); V(ax, p, e, RED, 2.8); V(ax, p, (p[0], e[1]), GREEN, 2.2); V(ax, p, (e[0], p[1]), ORANGE, 2.2); L(ax, (p[0], e[1]), e, (e[0], p[1]), ls="--", c=GREY, lw=1.2); V(ax, p, (p[0], p[1] - (e[1] - p[1])), BLUE, 2.8); circ(ax, p, .15, fc=RED, z=6)
    ang(ax, p, .8, q, 90, "θ", 1.3); T(ax, e[0] + .25, e[1] + .1, r"$\vec{T}$", RED, 15); T(ax, 6.85, 3.4, "T cos θ", GREEN); T(ax, 10.1, 1.8, "T sin θ (towards O′)", ORANGE, 10.5); T(ax, 7.95, -.1, "mg", BLUE); T(ax, 9.0, -.75, "(b) Forces on the bob", fs=10.5)
    return save(fig, path)


def graphs(path):
    fig, ax = canvas(W, None, (0, 12.4), (-1.0, 3.9)); o = (.9, .3); axes(ax, o, 4.2, 3.2, "", "v (m/s)"); k, h = .46, .13; P = [(o[0] + k * t, o[1] + h * v) for t, v in ((0, 0), (3, 20), (6, 20), (8, 0))]; poly(ax, [P[0], P[1], P[2], (P[2][0], o[1])], fc=LY, ec="none", z=1); L(ax, *P, c=BLUE, lw=2.6)
    for t in range(1, 9): L(ax, (o[0] + k * t, o[1] - .06), (o[0] + k * t, o[1] + .06)); T(ax, o[0] + k * t, o[1] - .25, str(t), fs=9.5)
    for v in (5, 10, 15, 20): T(ax, o[0] - .3, o[1] + h * v, str(v), fs=9.5)
    L(ax, P[1], (P[1][0], o[1]), lw=1.2); L(ax, P[2], (P[2][0], o[1]), lw=1.2); T(ax, P[1][0], P[1][1] + .22, "A"); T(ax, P[2][0], P[2][1] + .22, "B"); T(ax, P[3][0] + .15, .6, "C"); T(ax, 5.2, .05, "t (s)", fs=10); T(ax, 2.9, -.7, "(a) Q3 (iv): car", fs=10.5)
    o = (6.6, .3); axes(ax, o, 5.4, 3.2, "", "v (m/s)"); s = 4.6 / 440; h = .13; P = [(0, 0), (10, 20), (230, 20), (240, 0), (260, 0), (270, 20), (430, 20), (440, 0)]; Q = [(o[0] + s * a, o[1] + h * b) for a, b in P]; poly(ax, Q, fc=LG, ec="none", z=1); L(ax, *Q, c=BLUE, lw=2.4); T(ax, 6.25, o[1] + 2.6, "20", fs=9.5)
    for t in (240, 260, 440): T(ax, o[0] + s * t + {240: -.15, 260: .18, 440: 0}[t], .05, str(t), fs=9.5)
    T(ax, 7.8, 1.5, "4600 m"); T(ax, 10.3, 1.5, "3400 m"); T(ax, 11.8, .05, "t (s)", fs=10); T(ax, 9.2, -.7, "(b) Q3 (vii): metro A to B to C", fs=10.5); return save(fig, path)


def incline(path):
    fig, ax = canvas(5.4, None, (-.5, 8.0), (-.6, 4.7)); ph, th = np.radians(22), np.radians(58); u2g = 6.6; R = 2 * u2g * np.cos(th) * np.sin(th - ph) / np.cos(ph)**2; e = (R * np.cos(ph), R * np.sin(ph)); x = np.linspace(0, e[0], 90); curve(ax, x, x * np.tan(th) - x**2 / (2 * u2g * np.cos(th)**2), BLUE, 2.4)
    L(ax, (0, 0), (7.6, 0)); L(ax, (0, 0), (7.4 * np.cos(ph), 7.4 * np.sin(ph)), lw=2.2); V(ax, (0, 0), (1.7 * np.cos(th), 1.7 * np.sin(th)), RED, 2.6); T(ax, .55, 1.6, "v₀", RED); ang(ax, (0, 0), 1.5, 0, 22, "φ", 1.2); ang(ax, (0, 0), .75, 0, 58, None); T(ax, .82, .62, "θ"); dot(ax, e); T(ax, e[0] + .2, e[1] - .35, "P")
    v = np.array([np.sin(ph), -np.cos(ph)]) * .32; dim(ax, tuple(v), tuple(np.array(e) + v), "R"); return save(fig, path)


ALL = dict(path=path_, xt=xt, vt=vt, eqm=eqm, fall=fall, twod=twod, relv=relv, proj=proj, ranges=ranges, parab=parab, ucm=ucm, conical=conical, graphs=graphs, incline=incline)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
