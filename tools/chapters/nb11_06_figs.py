"""Figures: Biology XI Ch 6 Biomolecules"""
from bf import *


def bond(ax, p, q, n=1, c=INK, lw=1.6, z=3, off=.09):
    L(ax, p, q, c=c, lw=lw, z=z)
    if n == 2: d = np.array(q) - np.array(p); v = np.array([-d[1], d[0]]) / np.hypot(*d) * off; m = .14 * d; L(ax, tuple(p + v + m), tuple(q + v - m), c=c, lw=lw, z=z)


def at(ax, p, s, c=INK, fs=10.5, b=True): ax.text(p[0], p[1], s, ha="center", va="center", fontsize=fs, color=c, fontweight="bold" if b else "normal", zorder=6, bbox=dict(fc="white", ec="none", pad=.8))


def hexo(ax, c, s=1, beta=False, gal=False, fc=LB, hide=(), nums=True):
    P = {1: (1.25, 0), 2: (.65, -.7), 3: (-.65, -.7), 4: (-1.25, 0), 5: (-.65, .7), 0: (.65, .7)}; P = {k: (c[0] + s * x, c[1] + s * y) for k, (x, y) in P.items()}
    poly(ax, [P[k] for k in (1, 2, 3, 4, 5, 0)], fc, lw=1.6, z=2); L(ax, P[2], P[3], lw=3.4, z=3); L(ax, P[4], P[3], lw=2.6, z=3); L(ax, P[1], P[2], lw=2.6, z=3); at(ax, P[0], "O", RED, 11)
    for k, u in ((1, 1 if beta else -1), (2, -1), (3, 1), (4, 1 if gal else -1)):
        if k in hide: continue
        q = (P[k][0], P[k][1] + .62 * s * u); L(ax, P[k], q, lw=1.4); at(ax, (q[0], q[1] + .12 * u), "OH", BLUE if k == 1 else INK, 10)
    q = (P[5][0], P[5][1] + .55 * s); L(ax, P[5], q, lw=1.4); at(ax, (q[0], q[1] + .15), "CH$_2$OH", INK, 10)
    if nums: [T(ax, c[0] + (P[k][0] - c[0]) * .72, c[1] + (P[k][1] - c[1]) * .6, str(k), GREY, 8.5, b=False) for k in (1, 2, 3, 4)]
    return P


def tree(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7.2)); bx = lambda x, y, w, s, f, fs=10, h=.62: block(ax, x, y, w, h, s, f, fs)
    bx(9.4, 6.7, 4.2, "BIOMOLECULES", LY, 12); bx(5.6, 5.5, 2.6, "ORGANIC", LG, 11); bx(15.2, 5.5, 2.8, "INORGANIC", LB, 11); bx(2.9, 4.2, 3.4, "Macromolecules", LG); bx(8.8, 4.2, 3.2, "Micromolecules", LG)
    def fork(a, ys, bs, y1): m = (ys + y1) / 2; L(ax, (a, ys), (a, m), c=GREY); L(ax, (min(bs + [a]), m), (max(bs + [a]), m), c=GREY); [L(ax, (b, m), (b, y1), c=GREY) for b in bs]
    fork(9.4, 6.39, [5.6, 15.2], 5.81); fork(5.6, 5.19, [2.9, 8.8], 4.51); fork(2.9, 3.89, [.95, 2.9, 4.85], 3.2); fork(8.8, 3.89, [7.4, 10.2], 3.2); fork(15.2, 5.19, [12.6, 15.2, 17.7], 4.6)
    for x, s, m in ((.95, "Poly-\nsaccharides", "simple\nsugars"), (2.9, "Poly-\npeptides", "amino\nacids"), (4.85, "Poly-\nnucleotides", "nucleo-\ntides")): bx(x, 2.75, 1.8, s, "white", 9.5, .9); V(ax, (x, 1.75), (x, 2.28), GREY, 1.3); T(ax, x, 1.35, m, "#333", 10, b=False)
    T(ax, 2.9, .55, "monomers (building blocks)", BLUE, 10.5); bx(7.4, 2.75, 2.2, "Lipids", "white", 10, .9); bx(10.2, 2.75, 2.6, "Secondary\nmetabolites", "white", 9.5, .9); T(ax, 7.4, 1.6, "fatty acids,\nglycerol", "#333", 10, b=False); T(ax, 10.2, 1.35, "alkaloids, phenolics,\nterpenoids, toxins,\nlectins", "#333", 10, b=False)
    for x, h, m in ((12.6, "Prime", "C, H, O"), (15.2, "Macro", "N, P, K, Ca,\nMg, S"), (17.7, "Trace", "B, Cl, Zn, Cu,\nFe, Na, Mo,\nNi, Si, Co")): bx(x, 4.25, 1.9, h, "white", 10, .66); T(ax, x, 3.2, m, "#333", 10, b=False)
    return save(fig, p)


def glucose(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.4)); x = 2.0; Y = np.linspace(5.6, 1.2, 6)
    for i, y in enumerate(Y):
        if i: L(ax, (x, Y[i - 1]), (x, y), lw=1.6)
    at(ax, (x, Y[0]), "CHO", RED); 
    for i, l in ((1, 1), (2, -1), (3, 1), (4, 1)): L(ax, (x - .7, Y[i]), (x + .7, Y[i]), lw=1.5); at(ax, (x, Y[i]), "C"); at(ax, (x + .95 * l, Y[i]), "OH", BLUE); at(ax, (x - .95 * l, Y[i]), "H")
    at(ax, (x, Y[5]), "CH$_2$OH"); [T(ax, .35, y, str(i + 1), GREY, 9, b=False) for i, y in enumerate(Y)]; T(ax, x, .35, "D-glucose: open chain", RED, 11); T(ax, 3.6, 5.6, "aldehyde\n= aldose", RED, 10, ha="center")
    hexo(ax, (6.6, 3.3), 1.05); T(ax, 6.6, .35, "α-glucose (ring)", RED, 11); hexo(ax, (11.0, 3.3), 1.05, beta=True); T(ax, 11.0, .35, "β-glucose (ring)", RED, 11); T(ax, 8.55, 1.9, "OH down", BLUE, 9.5); T(ax, 12.4, 4.75, "OH up", BLUE, 9.5)
    c = (15.9, 3.2); P = {"O": (0, .95), 2: (1.15, .2), 3: (.7, -.9), 4: (-.7, -.9), 5: (-1.15, .2)}; P = {k: (c[0] + a, c[1] + b) for k, (a, b) in P.items()}; poly(ax, [P[k] for k in ("O", 2, 3, 4, 5)], LY, lw=1.6, z=2); L(ax, P[3], P[4], lw=3.4); at(ax, P["O"], "O", RED, 11)
    for k, u, s, dx, l in ((2, 1, "OH", 0, .6), (2, -1, "CH$_2$OH", .45, .55), (3, 1, "OH", -.15, .45), (4, -1, "OH", 0, .6), (5, 1, "CH$_2$OH", 0, .6)): q = (P[k][0] + dx, P[k][1] + l * u); L(ax, P[k], q, lw=1.4); at(ax, (q[0], q[1] + .13 * u), s, INK, 10)
    T(ax, 15.9, .35, "fructose: 5-atom ring", RED, 11); return save(fig, p)


def malt(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 4.8)); hexo(ax, (1.9, 2.5), .95, nums=False); T(ax, 3.85, 2.5, "+", INK, 16); hexo(ax, (5.7, 2.5), .95, nums=False); T(ax, 1.9, .55, "α-glucose", BLUE, 10.5); T(ax, 5.7, .55, "α-glucose", BLUE, 10.5); ell(ax, (3.85, 1.6), 2.0, .95, 0, fc="none", ec=RED, lw=1.4, ls="--", z=8)
    V(ax, (7.6, 2.9), (9.4, 2.9), INK, 2); V(ax, (9.4, 2.4), (7.6, 2.4), GREY, 2); T(ax, 8.5, 3.5, "condensation\n– H$_2$O", RED, 10); T(ax, 8.5, 1.8, "hydrolysis\n+ H$_2$O", GREY, 10)
    A = hexo(ax, (11.6, 2.5), .95, nums=False, hide=(1,)); C = hexo(ax, (15.9, 2.5), .95, nums=False, hide=(4,)); o = ((A[1][0] + C[4][0]) / 2, 1.85); L(ax, A[1], (A[1][0], 1.85)); L(ax, C[4], (C[4][0], 1.85)); L(ax, (A[1][0], 1.85), (C[4][0], 1.85)); at(ax, o, "O", RED, 12); T(ax, 13.75, .55, "maltose: α-1,4 glycosidic bond", RED, 11); V(ax, (13.75, .85), (13.75, 1.6), RED, 1.4); return save(fig, p)


def poly_(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 5.6)); h = lambda x, y, f="#F4C24B", r=.17: poly(ax, [pt((x, y), r, a) for a in range(0, 360, 60)], f, lw=.7, z=5)
    t = np.linspace(0, 5.6 * np.pi, 46); X = .7 + 3.0 * t / t[-1]; Y = 3.6 + .62 * np.sin(t); ax.plot(X, Y, color=INK, lw=1, zorder=2); [h(a, b) for a, b in zip(X, Y)]; T(ax, 2.2, 1.55, "AMYLOSE\nunbranched helix", RED, 10.5)
    def br(o, a, n, dep, step, spread, f, every):
        q = o
        for i in range(n):
            q2 = pt(q, .3, a); L(ax, q, q2, lw=1, z=2); h(*q2, f); q = q2
            if dep and i % every == every - 1: br(q, a + spread * (1 if (i // every) % 2 else -1), max(3, n - i - 1), dep - 1, step, spread, f, every)
    br((4.7, 3.2), 20, 12, 1, .3, 50, "#F4C24B", 5); T(ax, 6.6, 1.55, "AMYLOPECTIN\nbranched", RED, 10.5); br((9.4, 2.9), 25, 9, 2, .3, 55, "#E9725B", 2); T(ax, 11.0, .65, "GLYCOGEN\nmany short branches", RED, 10.5)
    for k, y in enumerate((4.7, 3.7, 2.7)): L(ax, (13.9, y), (18.4, y), lw=1); [h(x, y, "#8CC152", .2) for x in np.arange(14.0, 18.5, .43)]
    for y in (4.2, 3.2): [L(ax, (x, y - .27), (x, y + .27), c=BLUE, lw=1.2, ls=":") for x in np.arange(14.2, 18.4, .43)]
    T(ax, 16.2, 1.55, "CELLULOSE\nstraight β-glucose chains", RED, 10.5); T(ax, 16.2, 5.3, "hydrogen bonds between chains", BLUE, 9.5); T(ax, 5.2, .5, "STARCH (plants)", BLUE, 11); return save(fig, p)


def fatty(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.6))
    def chain(x, y, n, d=None, z=.18):
        P = [(x, y)]
        a = 0
        for i in range(n):
            k = 1 if i % 2 == 0 else -1; P.append((P[-1][0] + .42 * np.cos(np.radians(a)) - k * z * np.sin(np.radians(a)), P[-1][1] + k * z * np.cos(np.radians(a)) + .42 * np.sin(np.radians(a))))
            if d and i == d: a = -35
        [bond(ax, P[i], P[i + 1], 2 if d and i == d else 1, c=RED if d and i == d else INK, lw=2, off=.12) for i in range(n)]; return P
    at(ax, (.9, 5.6), "HOOC", RED); chain(1.5, 5.6, 14); T(ax, 4.6, 4.75, "SATURATED (palmitic, stearic): only single bonds, straight, packs tightly", BLUE, 10.5) if 0 else T(ax, 4.3, 4.85, "SATURATED: straight, only single bonds", BLUE, 10.5)
    at(ax, (.9, 3.7), "HOOC", RED); P = chain(1.5, 3.7, 14, 7); T(ax, 3.6, 1.75, "UNSATURATED: bent at the C=C bond", BLUE, 10.5); V(ax, (5.3, 4.45), (4.8, 3.95), RED, 1.3); T(ax, 6.0, 4.35, "C=C", RED, 10.5)
    rect(ax, 10.0, 1.6, 1.5, 4.2, fc="#F6C28B"); T(ax, 10.75, 1.1, "glycerol", INK, 10.5); T(ax, 15.2, 1.1, "3 fatty acids", INK, 10.5)
    for y, s in ((5.2, "CH$_2$"), (3.7, "CH"), (2.2, "CH$_2$")): T(ax, 10.7, y, s, INK, 11); L(ax, (11.2, y), (11.9, y)); at(ax, (11.9, y), "O"); L(ax, (12.1, y), (12.7, y)); at(ax, (12.9, y), "C"); bond(ax, (12.9, y + .2), (12.9, y + .65), 2); at(ax, (12.9, y + .8), "O"); chain(13.15, y, 11)
    [L(ax, (10.7, a), (10.7, b)) for a, b in ((4.0, 4.9), (2.5, 3.4))]; ell(ax, (12.45, 2.35), 1.75, 1.5, 0, fc="none", ec=RED, ls="--", lw=1.4, z=8); T(ax, 12.45, .55 - .1, "ester bond", RED, 10.5); L(ax, (12.45, .7), (12.45, 1.58), c=RED, lw=1); T(ax, 13.8, 6.4, "TRIGLYCERIDE (fat) = 1 glycerol + 3 fatty acids", BLUE, 11); return save(fig, p)


def phos(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 5.8)); circ(ax, (2.2, 4.3), .55, fc="#E9725B"); T(ax, 2.2, 4.3, "P", "white", 12); rect(ax, 1.5, 3.1, 1.4, .5, fc="#F6C28B"); [wire(ax, [(2.2 + d, 3.1), (2.2 + d * 1.15, 2.2), (2.2 + d * (1 if d < 0 else 1.8), 1.0)], "#B98B2E", 3) for d in (-.35, .35)]
    lab(ax, "polar head: phosphate\n+ nitrogen group\n(hydrophilic)", (2.7, 4.4), (3.7, 4.9)); lab(ax, "glycerol", (2.9, 3.3), (3.7, 3.4)); lab(ax, "2 fatty acid tails\n(hydrophobic)", (2.7, 1.8), (3.7, 1.9)); T(ax, 2.6, .35, "one phospholipid", RED, 11)
    rect(ax, 8.4, 4.4, 6.6, 1.2, fc="#D6EBF7", lw=0, ec="#D6EBF7", z=0); rect(ax, 8.4, .5, 6.6, 1.1, fc="#D6EBF7", lw=0, ec="#D6EBF7", z=0); T(ax, 11.7, 5.2, "WATER", BLUE, 11); T(ax, 11.7, .85, "WATER", BLUE, 11)
    for x in np.arange(8.7, 14.9, .45):
        for y, s in ((4.2, -1), (1.8, 1)): [wire(ax, [(x + d, y + s * .15), (x + d * 1.4, y + s * .55), (x + d, y + s * 1.0)], "#B98B2E", 1.3) for d in (-.09, .09)]; circ(ax, (x, y), .2, fc="#E9725B", lw=.8, z=5)
    lab(ax, "polar heads\ntouch water", (14.65, 4.2), (15.4, 4.4)); lab(ax, "tails hide\ninside", (14.6, 3.0), (15.4, 2.9)); T(ax, 11.7, .1, "lipid bilayer", RED, 11); return save(fig, p)


def pep(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.2))
    def aa(x, y, r, l="H$_2$N", rr="COOH"): bond(ax, (x - 1, y), (x, y)); bond(ax, (x, y), (x + 1.05, y)); bond(ax, (x, y), (x, y + .75)); bond(ax, (x, y), (x, y - .75)); at(ax, (x, y), "C"); at(ax, (x, y + .85), "H"); at(ax, (x, y - .85), r, PURPLE); at(ax, (x - 1.15, y), l, BLUE); at(ax, (x + 1.3, y), rr, RED)
    aa(2.2, 4.4, "R"); T(ax, 2.2, 2.65, "general amino acid", INK, 10.5); lab(ax, "α-carbon", (2.3, 4.5), (3.0, 5.6)); T(ax, 1.0, 5.1, "amino\n(basic)", BLUE, 9.5); T(ax, 3.8, 5.0, "carboxyl\n(acidic)", RED, 9.5, ha="left") if 0 else T(ax, 3.7, 3.65, "carboxyl\n(acidic)", RED, 9.5)
    V(ax, (5.0, 4.4), (6.2, 4.4), INK, 1.8, style="<|-|>"); aa(8.2, 4.4, "R", "H$_3$N$^+$", "COO$^–$"); T(ax, 8.2, 2.65, "zwitterion: net charge 0", INK, 10.5)
    L(ax, (.3, 2.2), (18.5, 2.2), c=GREY, lw=.8, ls=":"); L(ax, (11.2, 2.3), (11.2, 6.1), c=GREY, lw=.8, ls=":")
    for y, t, s, f in ((5.6, "Acidic", "glutamic acid, aspartic acid", LR), (4.8, "Basic", "lysine, arginine, histidine", LB), (4.0, "Neutral", "valine, glycine, alanine", LG), (3.2, "Aromatic", "tyrosine, phenylalanine,\ntryptophan", LP)): block(ax, 12.5, y, 1.9, .54, t, f, 10); T(ax, 13.7, y, s, "#333", 10.5, b=False, ha="left")
    y = 1.25; k = lambda x, s, c=INK: at(ax, (x, y), s, c)
    L(ax, (.9, y), (17.6, y), lw=1.6); X = [(.9, "H$_2$N", BLUE), (2.2, "CHR$_1$", INK), (3.6, "CO", RED), (5.0, "NH", BLUE), (6.4, "CHR$_2$", INK), (7.8, "CO", RED), (9.2, "NH", BLUE), (10.6, "CHR$_3$", INK), (12.0, "CO", RED), (13.4, "NH", BLUE), (14.8, "CHR$_4$", INK), (16.4, "COOH", RED)]; L(ax, (17, y), (17.7, y), c="white", lw=4, z=4)
    [k(*q) for q in X]; [ell(ax, (x, y), 2.5, 1.0, 0, fc="none", ec=RED, ls="--", lw=1.3, z=8) for x in (4.3, 8.5, 12.7)]; T(ax, 8.5, .3, "peptide bond: – CO – NH –   (one H$_2$O lost at each bond)", RED, 11); T(ax, .9, .55, "N-terminal", BLUE, 9.5); T(ax, 16.6, .55, "C-terminal", RED, 9.5); return save(fig, p)


def levels(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 5.4)); rs = np.random.RandomState(1); C = ["#F4C24B", "#8CC152", "#7FA8DC", "#E9725B", "#B79AD8"]
    for i, (x, y) in enumerate([(.6 + .32 * k, 4.4 - .0 * k) for k in range(9)] + [(3.16 + .26, 4.1), (3.42, 3.75)] + [(3.16 - .32 * k, 3.45) for k in range(9)] + [(.34, 3.15), (.34, 2.8)] + [(.6 + .32 * k, 2.5) for k in range(9)]): circ(ax, (x, y), .16, fc=C[rs.randint(5)], lw=.8, z=4)
    T(ax, 1.9, 1.35, "PRIMARY\nsequence of\namino acids", RED, 10.5)
    t = np.linspace(0, 7 * np.pi, 300); ax.plot(5.5 + .5 * np.cos(t), 2.3 + 2.4 * t / t[-1], color="#C2477F", lw=5, zorder=3); [L(ax, (5.95, y), (5.95, y + .4), c=BLUE, lw=1.2, ls=":", z=4) for y in (2.75, 3.4, 4.1)]; T(ax, 5.5, 5.05, "α-helix", INK, 10)
    for k in range(3): x = 7.0 + .75 * k; pts = [(x + (.12 if i % 2 else -.12), 2.4 + .37 * i) for i in range(7)]; wire(ax, pts, "#3B6FA8", 4, sm=False) if False else ax.plot(*zip(*pts), color="#3B6FA8", lw=5, zorder=3); [L(ax, (x + .15, 2.6 + .7 * i), (x + .6, 2.6 + .7 * i), c=BLUE, lw=1.2, ls=":") for i in range(4) if k < 2]
    T(ax, 7.75, 5.05, "β-pleated sheet", INK, 10); T(ax, 6.6, 1.35, "SECONDARY\nhydrogen bonds", RED, 10.5)
    Q = [(10.4, 2.6), (10.3, 3.9), (11.2, 4.7), (12.4, 4.4), (12.6, 3.3), (11.6, 2.9), (11.2, 3.6), (11.9, 4.0), (12.9, 2.6), (12.0, 2.2), (11.0, 2.35)]; tube(ax, Q, .32, fc="#8CC152", z=3); L(ax, (12.5, 3.2), (12.65, 2.75), c=RED, lw=3, z=6); lab(ax, "S–S bond", (12.6, 3.0), (13.2, 3.4), fs=9.5); T(ax, 11.6, 1.35, "TERTIARY\nfolded chain: myoglobin", RED, 10.5)
    for x, y, f, s in ((15.6, 4.1, "#E9725B", "α"), (17.2, 4.1, "#7FA8DC", "β"), (15.6, 2.7, "#7FA8DC", "β"), (17.2, 2.7, "#E9725B", "α")): ell(ax, (x, y), 1.65, 1.45, 0, fc=f); T(ax, x - .35, y, s, "white", 13); circ(ax, (x + .35, y), .2, fc="#7A0B0B", z=6)
    lab(ax, "haem (Fe)", (17.6, 4.2), (17.6, 5.2), ha="center", fs=9.5); T(ax, 16.4, 1.35, "QUATERNARY\n4 chains: haemoglobin", RED, 10.5); T(ax, 9.4, .3, "Only the primary structure is fixed directly by the gene. The rest follow from it.", BLUE, 10.5, b=False); return save(fig, p)


def bases(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 5.6)); s = 1.05
    def ring(cx, cy, names, dbl, subs, pur):
        H = [150, 210, 270, 330, 30, 90] if pur else [270, 210, 150, 90, 30, 330]; P = {i + 1: (cx + s * np.cos(np.radians(a)), cy + s * np.sin(np.radians(a))) for i, a in enumerate(H)}; E = [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 1)]
        if pur: P.update({7: (cx + 1.817 * s, cy + .809 * s), 8: (cx + 2.405 * s, cy), 9: (cx + 1.817 * s, cy - .809 * s)}); E += [(5, 7), (7, 8), (8, 9), (9, 4)]
        poly(ax, [P[k] for k in (1, 2, 3, 4, 5, 6)], LB if not pur else LR, lw=0, z=1)
        if pur: poly(ax, [P[k] for k in (4, 5, 7, 8, 9)], LR, lw=0, z=1)
        for a, b in E: 
            d = (a, b) in dbl or (b, a) in dbl; m = np.array([cx, cy]) if a < 7 and b < 7 else np.array([cx + 1.55 * s, cy]); v = np.array(P[b]) - np.array(P[a]); n = np.array([-v[1], v[0]]); f = np.dot(n, m - np.array(P[a])) > 0; bond(ax, *((P[a], P[b]) if f else (P[b], P[a])), n=2 if d else 1, off=.13)
        [at(ax, P[k], v, BLUE) for k, v in names.items()]
        for k, t, n, c in subs: v = np.array(P[k]) - np.array([cx, cy]); q = np.array(P[k]) + v / np.hypot(*v) * .75; bond(ax, P[k], tuple(q), n, off=.1); at(ax, tuple(q + v / np.hypot(*v) * .1), t, c)
    ring(1.9, 2.7, {1: "N", 3: "N", 7: "N", 9: "NH"}, [(1, 6), (2, 3), (4, 5), (7, 8)], [(6, "NH$_2$", 1, BLUE)], True); T(ax, 2.6, .5, "Adenine (A)", RED, 11); ring(6.4, 2.7, {1: "HN", 3: "N", 7: "N", 9: "NH"}, [(2, 3), (4, 5), (7, 8)], [(6, "O", 2, RED), (2, "H$_2$N", 1, BLUE)], True); T(ax, 7.1, .5, "Guanine (G)", RED, 11)
    ring(11.2, 2.7, {1: "NH", 3: "N"}, [(3, 4), (5, 6)], [(4, "NH$_2$", 1, BLUE), (2, "O", 2, RED)], False); T(ax, 11.2, .5, "Cytosine (C)", RED, 11); ring(14.3, 2.7, {1: "NH", 3: "HN"}, [(5, 6)], [(4, "O", 2, RED), (2, "O", 2, RED), (5, "CH$_3$", 1, INK)], False); T(ax, 14.3, .5, "Thymine (T)", RED, 11); ring(17.5, 2.7, {1: "NH", 3: "HN"}, [(5, 6)], [(4, "O", 2, RED), (2, "O", 2, RED)], False); T(ax, 17.5, .5, "Uracil (U)", RED, 11)
    T(ax, 4.9, 5.3, "PURINES: two rings", BLUE, 12); T(ax, 14.3, 5.3, "PYRIMIDINES: one ring", BLUE, 12); L(ax, (9.2, .3), (9.2, 5.3), c=GREY, lw=.8, ls=":"); return save(fig, p)


def dna(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 9.0)); BC = dict(A="#E9725B", T="#7FA8DC", G="#8CC152", C="#F4C24B")
    def nt(x, y, b, s): 
        pent = [pt((x, y), .5, a + (0 if s > 0 else 180)) for a in (0, 72, 144, 216, 288)]; poly(ax, pent, "#F6DDBE", z=4); T(ax, x, y, "S", INK, 9.5, zorder=8); circ(ax, (x - s * .75, y + .75 * s), .27, fc="#F2A65A", z=5); T(ax, x - s * .75, y + .75 * s, "P", INK, 9, zorder=8); w = .95 if b in "TC" else 1.35; rect(ax, x + (.5 if s > 0 else -.5 - w), y - .24, w, .48, fc=BC[b], z=4); T(ax, x + s * (.5 + w / 2), y, b, INK, 10.5, zorder=8)
    for i, (a, b, n) in enumerate((("A", "T", 2), ("G", "C", 3), ("T", "A", 2), ("C", "G", 3))):
        y = 7.2 - 1.75 * i; nt(2.0, y, a, 1); nt(6.05, y, b, -1); x0 = 2.5 + (.95 if a in "TC" else 1.35); x1 = 5.55 - (.95 if b in "TC" else 1.35); [L(ax, (x0, y + d), (x1, y + d), c=BLUE, lw=1.4, ls=":") for d in ((-.1, .1) if n == 2 else (-.15, 0, .15))]
        L(ax, (1.45, y + .55), (1.8, y + .4), lw=1.6); L(ax, (6.6, y - .55), (6.25, y - .4), lw=1.6)
        if i < 3: L(ax, (1.8, y - .4), (1.3, y - .85), lw=1.6)
        if i: L(ax, (6.25, y + .4), (6.75, y + .85), lw=1.6)
    T(ax, 1.25, 8.6, "5′", RED, 13); T(ax, 1.6, .9, "3′", RED, 13); T(ax, 6.4, 8.1, "3′", RED, 13); T(ax, 7.35, 1.2, "5′", RED, 13); T(ax, 4.0, .3, "antiparallel strands; A = T, G ≡ C", RED, 11); lab(ax, "phosphodiester bond\n(3′ C to 5′ C)", (6.5, 5.9), (7.6, 6.3)); lab(ax, "hydrogen bonds", (4.2, 5.6), (7.6, 4.9)); T(ax, 9.0, .55, "S = deoxyribose\nP = phosphate", "#333", 10, b=False)
    y = np.linspace(.9, 8.5, 500); ph = (y - .9) / 3.4 * 2 * np.pi; X1 = 13 + 1.25 * np.cos(ph); X2 = 13 + 1.25 * np.cos(ph + 2.45)
    for k in range(0, 23):
        yy = .95 + .34 * k; i = np.argmin(abs(y - yy))
        if abs(X1[i] - X2[i]) > .35: m = (X1[i] + X2[i]) / 2; c = [("A", "T"), ("G", "C"), ("C", "G"), ("T", "A")][k % 4]; L(ax, (X1[i], yy), (m, yy), c=BC[c[0]], lw=4, z=2); L(ax, (m, yy), (X2[i], yy), c=BC[c[1]], lw=4, z=2)
    ax.plot(X1, y, color="#3B6FA8", lw=6, zorder=4); ax.plot(X2, y, color="#C2477F", lw=6, zorder=3.5)
    V(ax, (10.95, 2.0), (10.95, 5.4), INK, 1.4, style="<|-|>"); T(ax, 10.8, 3.4, "one turn\n34 Å\n(10 pairs)", INK, 10, ha="right"); V(ax, (11.75, .45), (14.25, .45), INK, 1.4, style="<|-|>"); T(ax, 13, .05, "diameter 20 Å", INK, 10); L(ax, (14.45, 6.05), (15.2, 6.05), lw=.8); L(ax, (14.45, 6.39), (15.2, 6.39), lw=.8); T(ax, 15.35, 6.22, "3.4 Å between two pairs", INK, 10, ha="left")
    lab(ax, "sugar-phosphate\nbackbone", (14.2, 4.35), (15.4, 4.6)); lab(ax, "base pair (step)", (13.1, 3.6), (15.4, 3.4)) ; T(ax, 15.4, 2.1, "major and minor\ngrooves alternate", INK, 10, b=False, ha="left"); return save(fig, p)


def rna(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7.0)); L(ax, (.8, 5.6), (6.4, 5.6), lw=3, c="#3B6FA8"); [L(ax, (x, 5.6), (x, 5.95), lw=1.6, c=RED if x < 1.7 or x > 5.4 else INK) for x in np.arange(1.0, 6.3, .2)]; T(ax, .45, 5.6, "5′", INK, 11); T(ax, 6.75, 5.6, "3′", INK, 11); T(ax, 1.3, 5.1, "initiation\ncodon (AUG)", RED, 9.5); T(ax, 5.8, 5.1, "termination\ncodon", RED, 9.5); V(ax, (1.0, 6.25), (6.2, 6.25), GREY, 1.2, style="<|-|>"); T(ax, 3.6, 6.5, "cistron (one full polypeptide)", INK, 10); T(ax, 3.6, 4.35, "mRNA: straight, carries the message", RED, 11)
    wire(ax, [(.7, 1.2), (1.5, 1.6), (2.2, 2.6), (2.9, 3.3), (3.6, 3.2), (3.7, 2.6), (3.1, 2.1), (2.6, 1.4), (3.2, .9), (4.4, 1.2), (5.2, 2.0), (5.8, 2.9), (6.4, 2.7), (6.2, 2.0), (5.6, 1.5), (5.4, .9), (6.3, .8)], "#3B6FA8", 4); [L(ax, a, b, lw=1.6, c=RED) for a, b in (((2.0, 2.25), (2.85, 1.85)), ((2.3, 2.7), (3.1, 2.2)), ((2.6, 3.05), (3.5, 2.5)), ((4.9, 1.7), (5.55, 1.35)), ((5.2, 2.05), (5.9, 1.75)), ((5.5, 2.5), (6.2, 2.1)))]; T(ax, 3.6, .25, "rRNA: folded on itself", RED, 11)
    c = (12.6, 3.2); st = "#C2477F"
    def stem(p, a, n, w=.42, g=.24): 
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); v = np.array([-u[1], u[0]]); p = np.array(p); [L(ax, tuple(p + s * v * w), tuple(p + s * v * w + u * g * n), lw=3, c="#3B6FA8") for s in (-1, 1)]; [L(ax, tuple(p + v * w + u * g * (i + .5)), tuple(p - v * w + u * g * (i + .5)), lw=1.6, c=st) for i in range(n)]; return tuple(p + u * g * n)
    def loop(q, a, r=.62): o = pt(q, (r**2 - .42**2)**.5, a); t = np.radians(np.linspace(a + 180 + np.degrees(np.arcsin(.42 / r)), a + 540 - np.degrees(np.arcsin(.42 / r)), 60)); ax.plot(o[0] + r * np.cos(t), o[1] + r * np.sin(t), color="#3B6FA8", lw=3, zorder=3); return o
    q = stem((12.6, 3.75), 90, 7); wire(ax, [(q[0] + .42, q[1]), (q[0] + .42, q[1] + .75)], "#3B6FA8", 3); T(ax, q[0] - .45, q[1] + .22, "5′", INK, 11); T(ax, q[0] + .95, q[1] + .55, "3′", INK, 11); circ(ax, (q[0] + .42, q[1] + 1.05), .3, fc="#F4C24B", z=6)
    dl = loop(stem((12.0, 3.2), 180, 4), 180); tl = loop(stem((13.2, 3.2), 0, 5), 0); al = loop(stem((12.6, 2.65), 270, 5), 270)
    for a, b in (((12.18, 3.75), (12.0, 3.62)), ((13.02, 3.75), (13.2, 3.62)), ((12.0, 2.78), (12.18, 2.65))): L(ax, a, b, lw=3, c="#3B6FA8")
    wire(ax, [(13.02, 2.65), (13.35, 2.25), (13.75, 2.1), (13.8, 2.55), (13.2, 2.78)], "#3B6FA8", 3); [L(ax, (al[0] + d, al[1] - .6), (al[0] + d, al[1] - .95), lw=3, c=RED) for d in (-.2, 0, .2)]
    lab(ax, "amino acid joins here", (13.2, 6.5), (14.6, 6.6)); lab(ax, "acceptor stem", (13.02, 5.0), (14.6, 5.4)); lab(ax, "TψC loop: binds ribosome", (tl[0] + .3, tl[1] + .5), (15.5, 4.5), ha="left"); lab(ax, "DHU loop: binds\nthe enzyme that\nadds the amino acid", (dl[0], dl[1] + .6), (9.3, 5.2), ha="center"); lab(ax, "variable loop", (13.75, 2.3), (14.8, 1.8)); lab(ax, "anticodon (3 bases):\npairs with the codon", (al[0] + .2, al[1] - .85), (14.2, .75)); T(ax, 10.6, .25, "tRNA: clover leaf", RED, 11); return save(fig, p)


def enz(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7.0)); E = "#7FA8DC"; Sx = "#F4C24B"
    def lock(x, y, sub=None):
        poly(ax, [(x, y), (x + 1.9, y), (x + 1.9, y + .5), (x + 1.1, y + .5), (x + 1.1, y + 1.0), (x + 1.9, y + 1.0), (x + 1.9, y + 1.5), (x + 1.1, y + 1.5), (x + 1.1, y + 2.0), (x + 1.9, y + 2.0), (x + 1.9, y + 2.5), (x, y + 2.5)], E)
    def subs(x, y, half=None):
        A = [(x, y + 1.25), (x + 1.4, y + 1.25), (x + 1.4, y + .0), (x + .8, y), (x + .8, y + .5), (x, y + .5), (x, y + 1.0), (x + .8, y + 1.0), (x + .8, y + 1.25)]
        for lo in (0, 1): 
            if half is None or half == lo: poly(ax, [(x, y + .52 + lo), (x + .75, y + .52 + lo), (x + .75, y + .25 + lo * .98 + (.0)), (x + 1.5, y + .25 + lo * .98), (x + 1.5, y + 1.24 + lo), (x + .75, y + 1.24 + lo), (x + .75, y + .98 + lo), (x, y + .98 + lo)], Sx if lo else "#E9725B", z=4)
    y = 3.9; lock(.6, y); T(ax, 1.05, y + 1.25, "E", INK, 13); T(ax, 3.0, y + 1.25, "+", INK, 15); subs(3.5, y); V(ax, (5.5, y + 1.25), (6.6, y + 1.25), INK, 1.8); lock(7.0, y); subs(8.12, y); T(ax, 7.45, y + 1.25, "E", INK, 13); V(ax, (10.2, y + 1.25), (11.3, y + 1.25), INK, 1.8); lock(11.7, y); T(ax, 12.15, y + 1.25, "E", INK, 13); T(ax, 14.0, y + 1.25, "+", INK, 15); subs(14.6, y + .35, 1); subs(14.6, y - .35, 0)
    T(ax, 1.5, 6.7, "active site has a\nfixed, matching shape", BLUE, 9.5, b=False) if 0 else None; T(ax, 4.3, 3.6, "sucrose", INK, 10); T(ax, 8.2, 3.6, "enzyme-substrate complex", INK, 10); T(ax, 15.4, 3.35, "glucose + fructose", INK, 10); T(ax, 9.4, 6.75, "LOCK AND KEY MODEL (Emil Fischer, 1894): shape fits from the start", RED, 11.5)
    def soft(x, y, op): 
        t = np.radians(np.linspace(90 + op, 450 - op, 60)); P = [(x + 1.25 * np.cos(a), y + .85 * np.sin(a)) for a in t]; w = 1.25 * np.sin(np.radians(op)); d = .85 * np.cos(np.radians(op)); poly(ax, P + [(x + w * .55, y - .05), (x, y - .2), (x - w * .55, y - .05)], E)
    y = 1.5; soft(2.0, y, 36); T(ax, 2.0, y - .5, "E", INK, 13); circ(ax, (2.0, 2.75), .42, fc=Sx, z=5); V(ax, (3.8, y), (5.2, y), INK, 1.8); soft(7.0, y, 17); circ(ax, (7.0, 1.75), .42, fc=Sx, z=5); T(ax, 7.0, y - .5, "E", INK, 13); V(ax, (8.8, y), (10.2, y), INK, 1.8); soft(12.0, y, 36); T(ax, 12.0, y - .5, "E", INK, 13)
    for a0, dx, f in ((90, -.25, "#E9725B"), (270, .25, Sx)): poly(ax, [pt((12.0 + dx, 2.8), .42, a) for a in np.linspace(a0, a0 + 180, 30)], f, z=5)
    T(ax, 4.5, 1.95, "S touches E", INK, 9.5, b=False); lab(ax, "active site moulds\nitself round S", (7.45, 1.9), (8.4, 2.75), fs=9.5); T(ax, 15.2, 1.5, "products leave;\nE returns to\nits old shape", INK, 10, b=False); T(ax, 9.4, .2, "INDUCED FIT MODEL (Koshland, 1959): active site is flexible", RED, 11.5); return save(fig, p)


def energy(p):
    fig, ax = canvas(7.4, None, (0, 14.8), (0, 5.8)); V(ax, (1, .8), (1, 5.6), INK, 1.6); V(ax, (1, .8), (11, .8), INK, 1.6); x = np.linspace(1.4, 10.4, 200)
    for h, c in ((5.0, RED), (3.7, GREEN)): b = 2.6 - 1.2 / (1 + np.exp(-(x - 6.6) * 2.4)); yy = b + (h - 2.45) * np.exp(-((x - 5.7) / 1.15)**2); ax.plot(x, yy, color=c, lw=2.6, zorder=4)
    T(ax, 2.1, 2.95, "substrate", INK, 10.5); T(ax, 9.7, 1.75, "product", INK, 10.5); L(ax, (1.4, 2.6), (6.0, 2.6), c=GREY, lw=1, ls=":"); V(ax, (5.0, 2.6), (5.0, 4.4), RED, 1.2, style="<|-|>") if 0 else None; lab(ax, "without enzyme: high\nactivation energy", (5.8, 5.0), (7.6, 5.2)); lab(ax, "with enzyme: low\nactivation energy", (6.2, 3.55), (7.6, 3.7)); T(ax, 6, .35, "progress of reaction →", INK, 10); ax.text(.55, 3.2, "energy →", rotation=90, ha="center", va="center", fontsize=10); lab(ax, "transition state:\ntransient and unstable", (5.65, 5.05), (3.0, 5.2), ha="center"); return save(fig, p)


def graphs(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 4.8)); X = (1.0, 5.9, 10.6, 15.2); w = 3.4
    for x, a, t in zip(X, ("[S] →", "[E] →", "temperature (°C) →", "pH →"), ("(a) Substrate", "(b) Enzyme", "(c) Temperature", "(d) pH")): V(ax, (x, 1), (x, 4.4), INK, 1.4); V(ax, (x, 1), (x + w, 1), INK, 1.4); T(ax, x + w / 2, .55 if a[0] != "t" else .35, a, INK, 9.5); T(ax, x + w / 2, 4.65, t, RED, 11); ax.text(x - .28 if x != X[0] else x - .75, 2.6, "rate →", rotation=90, ha="center", va="center", fontsize=9.5)
    s = np.linspace(0, 3.2, 100); ax.plot(X[0] + s, 1 + 3.3 * s / (.6 + s), color=BLUE, lw=2.4, zorder=4); L(ax, (X[0], 4.2), (X[0] + 3.3, 4.2), c=GREY, ls="--", lw=1); L(ax, (X[0], 2.65), (X[0] + .6, 2.65), c=RED, ls="--", lw=1.2); L(ax, (X[0] + .6, 2.65), (X[0] + .6, 1), c=RED, ls="--", lw=1.2); T(ax, X[0] - .1, 4.2, "V$_{max}$", INK, 9, ha="right"); T(ax, X[0] - .1, 2.65, "½V", RED, 9, ha="right"); T(ax, X[0] + .7, .7, "K$_m$", RED, 10) ; [T(ax, X[0] + a, b, t, GREEN, 10) for a, b, t in ((.02 + .35, 1.7, "A"), (1.25, 2.9, "B"), (2.9, 3.4, "C"))]
    L(ax, (X[1], 1), (X[1] + 3.0, 4.1), c=BLUE, lw=2.4); s = np.linspace(0, 1, 100); ax.plot(X[2] + 3.0 * s, 1 + 3.0 * np.where(s < .62, np.exp(-((s - .62) / .28)**2), np.exp(-((s - .62) / .15)**2)), color=RED, lw=2.4, zorder=4); L(ax, (X[2] + 1.86, 1), (X[2] + 1.86, 4), c=GREY, ls="--", lw=1); T(ax, X[2] + 1.86, .75, "37–40", INK, 9); T(ax, X[2] + 2.95, 2.9, "denatured", RED, 9)
    s = np.linspace(0, 3.1, 100); ax.plot(X[3] + s, 1 + 2.9 * np.exp(-((s - .75) / .38)**2), color=GREEN, lw=2.4); ax.plot(X[3] + s, 1 + 2.9 * np.exp(-((s - 2.2) / .42)**2), color=PURPLE, lw=2.4); T(ax, X[3] + .75, 4.1, "pepsin 2", GREEN, 9.5); T(ax, X[3] + 2.3, 4.1, "trypsin 8+", PURPLE, 9.5); return save(fig, p)


def inhib(p):
    fig, ax = canvas(9.0, None, (0, 18), (0, 4.6)); E = "#7FA8DC"
    def en(x, y, ns=False): poly(ax, [(x - 1.6, y - .9), (x + 1.6, y - .9), (x + 1.6, y + .7), (x + .5, y + .7), (x, y - .1), (x - .5, y + .7), (x - 1.6, y + .7)], E); 
    tri = lambda x, y, f, s, z=5: (poly(ax, [(x - .5, y + .8), (x + .5, y + .8), (x, y)], f, z=z), T(ax, x, y + .55, s, INK, 10, zorder=8))
    en(2.4, 2.2); tri(2.4, 2.1, "#F4C24B", "S"); T(ax, 2.4, .8, "normal: substrate in\nthe active site", INK, 10); en(8.0, 2.2); tri(8.0, 2.1, "#E9725B", "I"); tri(9.6, 3.2, "#F4C24B", "S"); T(ax, 8.0, .65, "COMPETITIVE\ninhibitor looks like the substrate\nand takes its seat", RED, 10)
    en(14.0, 2.2); circ(ax, (15.6, 1.9), .42, fc="#B79AD8", z=6); T(ax, 15.6, 1.9, "I", INK, 10, zorder=8); tri(13.95, 3.15, "#F4C24B", "S"); T(ax, 14.0, .65, "NON-COMPETITIVE\ninhibitor binds at another site\nand changes the shape", RED, 10); return save(fig, p)


def meta(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.2)); B = lambda x, y, w, s, f: block(ax, x, y, w, .7, s, f, 10.5)
    for x, a, b in ((2.6, "Glycogen, starch", "Glucose"), (7.6, "Triglycerides", "Glycerol + fatty acids"), (12.6, "Proteins", "Amino acids")): B(x, 5.3, 3.6, a, LY); B(x, 3.3, 4.2, b, LG); V(ax, (x - .5, 4.9), (x - .5, 3.7), RED, 2); V(ax, (x + .5, 3.7), (x + .5, 4.9), BLUE, 2); V(ax, (x, 2.9), (x, 1.85), RED, 2)
    block(ax, 7.6, 1.42, 14.0, .75, "METABOLIC POOL: glycolysis and Krebs cycle intermediates", LP, 11); V(ax, (7.6, 1.0), (7.6, .5), RED, 2); T(ax, 7.6, .2, "CO$_2$ + H$_2$O + nitrogenous waste (from amino acids)", INK, 10.5)
    T(ax, 16.6, 4.9, "CATABOLISM\nbreaks down;\nreleases ATP", RED, 10.5); T(ax, 16.6, 3.2, "ANABOLISM\nbuilds up;\nuses ATP", BLUE, 10.5); return save(fig, p)


ALL = dict(tree=tree, glucose=glucose, malt=malt, poly=poly_, fatty=fatty, phos=phos, pep=pep, levels=levels, bases=bases, dna=dna, rna=rna, enz=enz, energy=energy, graphs=graphs, inhib=inhib, meta=meta)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
