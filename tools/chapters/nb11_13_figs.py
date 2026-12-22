"""Figures: Biology XI Ch 13 Respiration"""
from bf import *
Y, E_ = "#FFF3B0", "#C96A00"
def node(ax, x, y, s, fc=Y, w=1.0, h=.62, fs=10): w = max(w, .183 * fs / 10 * max(map(len, s.split("\n"))) + .25); rect(ax, x - w / 2, y - h / 2, w, h, fc=fc, lw=1.4, z=5); T(ax, x, y, s, INK, fs, zorder=8)


def atp(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 4)); poly(ax, [pt((1.6, 2.4), .75, 30 + 60 * k) for k in range(6)], fc="#CDE6F7", lw=1.6); T(ax, 1.6, 2.4, "adenine", INK, 9.5, zorder=9); poly(ax, [pt((3.7, 2.2), .72, 90 + 72 * k) for k in range(5)], fc="#CDE6B8", lw=1.6); T(ax, 3.7, 2.2, "ribose", INK, 9.5, zorder=9); L(ax, (2.3, 2.4), (3.0, 2.4), lw=2)
    for k in range(3): circ(ax, (5.6 + 1.5 * k, 2.4), .5, fc=YEL, z=5); T(ax, 5.6 + 1.5 * k, 2.4, "P", INK, 12, zorder=9); (k == 0) and L(ax, (4.35, 2.4), (5.1, 2.4), lw=2); (k > 0) and T(ax, 4.85 + 1.5 * k, 2.42, "~", RED, 20)
    lab(ax, "high energy bonds", (7.85, 2.6), (7.6, 3.6), ha="center"); T(ax, 5.2, .9, "ATP = adenosine triphosphate", RED, 11); T(ax, 13.1, 2.2, "ATP  ⇌  ADP + Pi", INK, 13); V(ax, (11.7, 2.7), (14.5, 2.7), GREEN, 2.4, rad=-.35); T(ax, 13.1, 3.6, "energy released: 7.3 kcal", GREEN, 10.5); V(ax, (14.5, 1.75), (11.7, 1.75), ORANGE, 2.4, rad=-.35); T(ax, 13.1, .75, "phosphorylation: energy stored", ORANGE, 10.5); ax.set_ylim(.4, 4); ax.set_xlim(.4, 16.6); return save(fig, p)


def stages(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.6)); rect(ax, .1, .3, 17.8, 6.1, fc="#FFFBEC", lw=1.6); ell(ax, (11.2, 3.1), 12.6, 5.4, 0, fc="#F9D9C4", lw=2.2); q = [(5.9, 3.1), (6.6, 4.7), (8.6, 5.2), (9.0, 3.9), (9.4, 5.25), (12.6, 5.25), (13.0, 3.9), (13.4, 5.2), (15.6, 4.7), (16.6, 3.1), (15.6, 1.5), (13.4, .95), (11.2, .8), (8.6, .95), (6.6, 1.5)]; blob(ax, q, fc="#FCEFE3", lw=2)
    T(ax, 1.7, 5.95, "CYTOPLASM", RED, 11); T(ax, 11.2, 6.05, "MITOCHONDRION", RED, 11); node(ax, 2.2, 4.8, "glucose (6C)"); V(ax, (2.2, 4.45), (2.2, 3.5), BLUE, 2.6); T(ax, 3.7, 4.0, "1. GLYCOLYSIS", GREEN, 10.5); node(ax, 2.2, 3.1, "2 pyruvic acid (3C)"); V(ax, (3.9, 3.0), (6.3, 3.0), BLUE, 2.6); node(ax, 7.8, 3.0, "2 acetyl CoA\n(2C)", h=.95); T(ax, 7.6, 2.0, "2. LINK\nREACTION", GREEN, 10.5); V(ax, (8.95, 3.0), (10.2, 3.0), BLUE, 2.6); circ(ax, (11.2, 2.7), 1.0, fc="#DDF0C8", lw=2); T(ax, 11.2, 2.7, "3. KREBS\nCYCLE", GREEN, 10.5); V(ax, (12.2, 2.9), (13.4, 3.1), BLUE, 2.6); T(ax, 14.5, 3.0, "4. ETS on inner\nmembrane", GREEN, 10.5); T(ax, 14.4, 1.9, "O₂ → H₂O", BLUE, 11); T(ax, 11.2, 1.25, "matrix", INK, 10, b=False)
    V(ax, (2.2, 2.75), (2.2, 1.9), RED, 2.6); T(ax, 2.45, 1.45, "no O₂: FERMENTATION\n(lactic acid / ethanol)", RED, 10); ax.set_ylim(.2, 6.5); return save(fig, p)


def glyc(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 14.8)); x = 5.6; Yk = [14.2, 12.8, 11.4, 10.0]; 
    for y, s in zip(Yk, ("GLUCOSE (6C)", "glucose-6-phosphate (6C)", "fructose-6-phosphate (6C)", "fructose-1,6-bisphosphate (6C)")): node(ax, x, y, s, fs=11)
    E = [("1", "hexokinase, Mg²⁺", "ATP → ADP"), ("2", "phosphohexose isomerase", ""), ("3", "phosphofructokinase, Mg²⁺", "ATP → ADP")]
    for k, (n, e, a) in enumerate(E): V(ax, (x, Yk[k] - .33), (x, Yk[k + 1] + .33), BLUE, 2.6); T(ax, x - .5, Yk[k] - .7, n, RED, 11); T(ax, x + .35, Yk[k] - .7, e, INK, 10.5, ha="left", b=False); a and T(ax, x - 2.3, Yk[k] - .7, a, ORANGE, 11)
    node(ax, 4.0, 8.4, "glyceraldehyde-3-phosphate (3C)", fs=11); node(ax, 11.6, 8.4, "dihydroxyacetone phosphate (3C)", fs=11); V(ax, (5.2, 9.68), (4.3, 8.75), BLUE, 2.6); V(ax, (6.6, 9.68), (10.6, 8.75), BLUE, 2.6); T(ax, 4.2, 9.3, "4", RED, 11); T(ax, 9.9, 9.45, "aldolase", INK, 10.5, b=False); V(ax, (8.6, 8.4), (7.1, 8.4), BLUE, 2.4); T(ax, 7.9, 7.85, "5  triose phosphate isomerase", INK, 10.5, b=False)
    x = 5.6; W = [7.0, 5.7, 4.4, 3.1, 1.8, .5]; V(ax, (4.4, 8.05), (5.2, 7.35), BLUE, 2.6)
    for y, s in zip(W, ("2 × GLYCERALDEHYDE-3-PHOSPHATE (3C)", "2 × 1,3-bisphosphoglycerate (3C)", "2 × 3-phosphoglycerate (3C)", "2 × 2-phosphoglycerate (3C)", "2 × phosphoenolpyruvate, PEP (3C)", "2 × PYRUVIC ACID (3C)")): node(ax, x, y, s, fs=11)
    for k, (n, e, a, c) in enumerate((("6", "triose phosphate dehydrogenase, Zn²⁺; + 2Pi", "2NAD⁺ → 2NADH + 2H⁺", GREEN), ("7", "phosphoglycerate kinase, Mg²⁺", "2ADP → 2ATP", GREEN), ("8", "phosphoglycerate mutase", "", INK), ("9", "enolase, Mg²⁺", "2H₂O out", BLUE), ("10", "pyruvate kinase, Mg²⁺", "2ADP → 2ATP", GREEN))): V(ax, (x, W[k] - .33), (x, W[k + 1] + .33), BLUE, 2.6); T(ax, x - .5, W[k] - .65, n, RED, 11); T(ax, x + .35, W[k] - .65, e, INK, 10.5, ha="left", b=False); a and T(ax, x - 2.9, W[k] - .65, a, c, 11)
    rect(ax, 14.4, 7.6, .25, 6.9, fc=ORANGE, ec="none"); rect(ax, 14.4, .2, .25, 7.1, fc=GREEN, ec="none"); T(ax, 16.1, 11.2, "PREPARATORY\nPHASE\n2 ATP used", ORANGE, 11.5); T(ax, 16.1, 3.8, "PAY-OFF\nPHASE\n4 ATP and\n2 NADH made", GREEN, 11.5); ax.set_xlim(.3, 17.8); ax.set_ylim(0, 14.7); return save(fig, p)


def ferm(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.6)); node(ax, 2.0, 2.8, "glucose", fs=11); V(ax, (2.8, 2.8), (4.8, 2.8), BLUE, 2.6); T(ax, 3.8, 3.25, "glycolysis", GREEN, 10.5); T(ax, 3.8, 2.35, "2 ATP", GREEN, 11); node(ax, 6.1, 2.8, "2 pyruvic\nacid", fs=11, h=1.0); node(ax, 14.9, 4.6, "2 LACTIC ACID (3C)", fs=11, fc="#F7C6C6"); V(ax, (6.9, 3.35), (13.0, 4.6), BLUE, 2.6); T(ax, 9.4, 4.75, "lactate dehydrogenase", INK, 10.5, b=False); T(ax, 10.9, 3.75, "2NADH → 2NAD⁺", ORANGE, 10.5)
    node(ax, 10.6, 1.1, "2 acetaldehyde (2C)", fs=11); node(ax, 15.8, 1.1, "2 ETHANOL (2C)", fs=11, fc="#C9E6F7"); V(ax, (6.9, 2.25), (8.8, 1.35), BLUE, 2.6); V(ax, (12.4, 1.1), (14.25, 1.1), BLUE, 2.6); V(ax, (7.9, 1.7), (8.8, 2.5), RED, 2.2); T(ax, 9.3, 2.75, "2CO₂ ↑", RED, 11); T(ax, 6.7, 1.2, "pyruvate\ndecarboxylase", INK, 10, b=False); T(ax, 13.3, 1.75, "alcohol\ndehydrogenase", INK, 10, b=False); T(ax, 13.4, .3, "2NADH → 2NAD⁺", ORANGE, 10.5); T(ax, 17.0, 5.25, "MUSCLE, some bacteria", RED, 10.5) if 0 else T(ax, 14.9, 5.35, "muscles, Lactobacillus", RED, 10.5); T(ax, 15.8, 1.85, "yeast", RED, 10.5); T(ax, 3.4, .5, "NAD⁺ goes back to glycolysis,\nso glycolysis can go on", ORANGE, 10.5); ax.set_ylim(-.05, 5.7); ax.set_xlim(.8, 17.8); return save(fig, p)


def krebs(p):
    fig, ax = canvas(9, None, (0, 18), (0, 13)); c = (8.6, 5.6); R = 4.4; names = ["citrate (6C)", "cis-aconitate (6C)", "isocitrate (6C)", "oxalosuccinate (6C)", "α-ketoglutarate (5C)", "succinyl CoA (4C)", "succinate (4C)", "fumarate (4C)", "malate (4C)", "oxaloacetate, OAA (4C)"]; A = [54, 22, -8, -36, -64, -112, -146, 186, 156, 124]
    for k in range(10): a, b = A[k], A[(k + 1) % 10]; b -= 360 if b > a else 0; t = np.radians(np.linspace(a, b, 40)); ax.plot(c[0] + R * np.cos(t), c[1] + R * np.sin(t), color=BLUE, lw=3, zorder=2); m = (a + b) / 2; V(ax, pt(c, R, m + 3), pt(c, R, m - 3), BLUE, 3)
    [node(ax, *pt(c, R, a), n, fs=10.5) for a, n in zip(A, names)]; node(ax, 8.6, 11.0, "ACETYL CoA (2C)", fc="#C9E6F7", fs=11.5); V(ax, (8.6, 10.65), (8.75, 10.08), BLUE, 3); node(ax, 8.6, 12.6, "pyruvic acid (3C)", fs=11); V(ax, (8.6, 12.25), (8.6, 11.35), BLUE, 3); T(ax, 8.9, 11.8, "PDH complex", INK, 10.5, ha="left", b=False); T(ax, 6.6, 11.8, "CO₂ + NADH", RED, 11)
    def st(a, r, s, col=INK, ha="center", b=False, fs=10): x, y = pt(c, r, a); T(ax, x, y, s, col, fs, ha=ha, b=b)
    en = [(90, "1. citrate synthase\n(+ H₂O, CoA out)", R - .85), (38, "2. aconitase", R - 1.25), (7, "3. aconitase", R - 1.05), (-22, "4. isocitrate DH", R - 1.35), (-50, "5. isocitrate DH", R - 1.35), (-88, "6. α-KG dehydrogenase\ncomplex", R - .75), (-129, "7. succinyl CoA\nsynthetase", R - 1.05), (-162, "8. succinate DH", R - 1.35), (171, "9. fumarase", R - 1.05), (140, "10. malate DH", R - 1.35)]
    [st(a, r, s) for a, s, r in en]
    T(ax, 15.6, 8.2, "– H₂O", BLUE, 11); T(ax, 14.7, 6.4, "+ H₂O", BLUE, 11); T(ax, 14.6, 3.95, "NADH", GREEN, 12); T(ax, 13.2, 1.7, "CO₂ ↑", RED, 12); T(ax, 8.9, .65, "NADH + CO₂ ↑", RED, 12); T(ax, 3.5, 1.9, "GTP (ATP)", ORANGE, 12); T(ax, 2.6, 4.3, "FADH₂", GREEN, 12); T(ax, 2.7, 6.3, "+ H₂O", BLUE, 11); T(ax, 3.4, 8.4, "NADH", GREEN, 12); T(ax, 8.6, 5.6, "KREBS CYCLE\n(TCA, citric acid cycle)\nin matrix", RED, 12)
    ax.set_xlim(.8, 17); ax.set_ylim(.2, 13); return save(fig, p)


def ets(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7)); rect(ax, 0, 4.5, 18.8, 2.4, fc="#FCE8DA", ec="none"); rect(ax, 0, .2, 18.8, 2.7, fc="#EAF6DD", ec="none"); [(circ(ax, (.2 + .32 * k, 4.5), .14, fc="#F4C24B", lw=.6, z=2), circ(ax, (.2 + .32 * k, 2.95), .14, fc="#F4C24B", lw=.6, z=2), L(ax, (.2 + .32 * k, 4.36), (.2 + .32 * k, 3.1), c="#C9A24A", lw=.8, z=1.8)) for k in range(59)]
    for x, w, s, f in ((2.0, 2.0, "I", "#F2A9A9"), (5.0, 1.6, "II", "#C9E6A9"), (8.4, 1.9, "III", "#A9CCE8"), (12.2, 1.9, "IV", "#D8B7E8")): lo = 2.8 if s != "II" else 2.6; blob(ax, [(x - w / 2, lo), (x + w / 2, lo), (x + w / 2, 4.65 if s != "II" else 3.8), (x - w / 2, 4.65 if s != "II" else 3.8)], fc=f, z=4); T(ax, x, 3.65 if s != "II" else 3.15, s, INK, 14, zorder=9)
    circ(ax, (6.6, 3.75), .4, fc=YEL, z=6); T(ax, 6.6, 3.75, "CoQ", INK, 9.5, zorder=9); circ(ax, (10.3, 4.75), .42, fc=ORANGE, z=6); T(ax, 10.3, 4.75, "cyt c", INK, 9.5, zorder=9); rect(ax, 15.6, 2.7, .9, 2.0, fc="#F0B36B", z=4); T(ax, 16.05, 3.7, "F₀", INK, 12, zorder=9); circ(ax, (16.05, 1.95), .85, fc="#F0B36B", z=5); T(ax, 16.05, 1.95, "F₁", INK, 12, zorder=9)
    for a, b in (((3.0, 3.85), (6.15, 3.85)), ((5.75, 3.3), (6.3, 3.5)), ((7.0, 3.8), (7.55, 3.8)), ((9.2, 4.3), (9.9, 4.65)), ((10.7, 4.65), (11.4, 4.3))): V(ax, a, b, BLUE, 2.4, z=8)
    [(V(ax, (x, 3.2), (x, 5.6), RED, 2.4, z=7), T(ax, x, 5.85, n + "H⁺", RED, 11)) for x, n in ((1.4, "4"), (8.0, "4"), (12.7, "2"))]; V(ax, (16.05, 5.7), (16.05, 2.85), RED, 3, z=7); T(ax, 16.05, 6.0, "H⁺ flow back", RED, 11); T(ax, 1.9, 1.9, "NADH → NAD⁺", GREEN, 11); V(ax, (1.9, 2.15), (1.9, 2.8), GREEN, 2.2); T(ax, 5.0, 1.6, "FADH₂ → FAD", GREEN, 11); V(ax, (5.0, 1.85), (5.0, 2.6), GREEN, 2.2); T(ax, 11.9, 1.7, "½O₂ + 2H⁺ → H₂O", BLUE, 11); V(ax, (12.2, 2.8), (12.2, 2.0), BLUE, 2.2); T(ax, 16.0, .7, "ADP + Pi → ATP", ORANGE, 11.5)
    T(ax, 5.0, 6.55, "INTERMEMBRANE SPACE (outer chamber): many H⁺", RED, 11); T(ax, 7.6, .55, "MATRIX (inner chamber): few H⁺", RED, 11); ax.set_ylim(.2, 6.9); return save(fig, p)


def oxy(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 6)); ell(ax, (4.2, 3.0), 7.8, 5.2, 0, fc="#F9D9C4", lw=2); q = [(.9, 3.0), (1.6, 4.5), (2.4, 4.9), (2.7, 2.6), (3.0, 5.0), (4.0, 5.15), (4.3, 2.5), (4.6, 5.15), (5.5, 5.0), (5.8, 2.7), (6.1, 4.8), (7.0, 4.3), (7.5, 3.0), (6.8, 1.6), (5.2, 1.0), (3.4, .95), (1.7, 1.5)]; blob(ax, q, fc="#FCEFE3", lw=2)
    for s, t, u in (("outer membrane", (1.2, 4.7), (.6, 5.85)), ("inner membrane", (6.9, 4.4), (8.6, 5.6)), ("crista", (5.8, 3.2), (9.0, 4.2)), ("outer chamber", (7.75, 2.4), (9.0, 2.6)), ("matrix: Krebs cycle,\nDNA, 70S ribosomes", (5.0, 1.6), (9.0, .9))): lab(ax, s, t, u, ha=None if u[0] > 5 else "center")
    x = 14.4; rect(ax, x - 2.0, 2.2, 4.6, .9, fc="#F4C24B", lw=1.4); rect(ax, x - .35, 2.0, .7, 1.3, fc="#F0B36B", z=4); rect(ax, x - .18, 3.3, .36, .7, fc="#F0B36B", z=4); [ell(ax, pt((x, 4.6), .42, 60 * k), .6, .62, 0, fc="#E58F3A", z=5, lw=1) for k in range(6)]; lab(ax, "F₁ (head): makes ATP", (x + .5, 4.8), (15.0, 5.7), ha="center"); lab(ax, "F₀: proton channel", (x + .2, 2.3), (15.0, 1.4), ha="center"); T(ax, 14.6, .7, "OXYSOME (complex V)", RED, 11); T(ax, 4.2, .05, "MITOCHONDRION", RED, 11); ax.set_ylim(-.2, 6.1); ax.set_xlim(-.6, 17.4); return save(fig, p)


def amph(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7)); node(ax, 2.2, 6.3, "FATS", "#FFE2A8", fs=11.5, w=2); node(ax, 8.2, 6.3, "CARBOHYDRATES", "#FFE2A8", fs=11.5); node(ax, 15.2, 6.3, "PROTEINS", "#FFE2A8", fs=11.5, w=2); node(ax, 2.2, 4.8, "fatty acids +\nglycerol", h=.95); node(ax, 8.2, 4.8, "glucose → PGAL"); node(ax, 15.2, 4.8, "amino acids"); node(ax, 8.2, 3.5, "pyruvic acid"); node(ax, 8.2, 2.2, "ACETYL CoA", "#C9E6F7", fs=11.5); circ(ax, (8.2, .75), .0, fc="w"); node(ax, 8.2, .7, "KREBS CYCLE", "#DDF0C8", fs=11.5, w=3.4, h=.8)
    for a, b in (((2.2, 5.95), (2.2, 5.3)), ((8.2, 5.95), (8.2, 5.15)), ((15.2, 5.95), (15.2, 5.15)), ((8.2, 4.45), (8.2, 3.85)), ((8.2, 3.15), (8.2, 2.55)), ((8.2, 1.85), (8.2, 1.12)), ((13.9, 4.6), (9.4, 3.6)), ((14.4, 4.45), (9.5, 2.35)), ((15.0, 4.45), (10.0, .85))): V(ax, a, b, BLUE, 2.4)
    V(ax, (2.9, 4.3), (7.0, 2.4), BLUE, 2.4); V(ax, (3.6, 5.0), (6.75, 4.85), BLUE, 2); T(ax, 5.1, 5.25, "glycerol", INK, 10, b=False); T(ax, 4.0, 3.05, "β-oxidation", INK, 10.5, b=False); V(ax, (6.9, 1.95), (1.8, 4.2), RED, 2, rad=-.25); T(ax, 2.4, 2.1, "synthesis of\nfatty acids", RED, 10.5); V(ax, (10.0, .5), (16.3, 4.4), RED, 2, rad=.3); T(ax, 15.6, 1.0, "OAA, α-ketoglutarate →\naspartic, glutamic acid", RED, 10.5); T(ax, 12.6, 6.3, "blue: breakdown", BLUE, 10) if 0 else None; ax.set_ylim(.1, 6.8); return save(fig, p)


def expt(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.6)); rect(ax, .6, .5, 3.4, 2.8, fc="#D6ECF8", lw=2); tube(ax, [(2.3, .9), (2.3, 4.7)], .9, fc="white", z=3); rect(ax, 1.88, 1.0, .84, 1.5, fc="#F3E3B0", ec="none", z=4); rect(ax, 1.88, 2.5, .84, .22, fc="#E8A33A", ec="none", z=4); [circ(ax, (2.05 + .22 * (k % 3), 1.2 + .24 * k), .05, fc="white", lw=.6, z=5) for k in range(5)]; rect(ax, 1.8, 4.5, 1.0, .45, fc=DB, z=6) if 0 else rect(ax, 1.8, 4.5, 1.0, .45, fc="#7a4a2a", z=6)
    wire(ax, [(2.3, 3.6), (2.3, 5.5), (2.5, 5.9), (4.5, 5.9), (6.4, 5.8), (6.6, 5.3), (6.6, 1.3)], INK, 3.4, z=7); wire(ax, [(2.3, 3.6), (2.3, 5.5), (2.5, 5.9), (4.5, 5.9), (6.4, 5.8), (6.6, 5.3), (6.6, 1.3)], "white", 1.6, z=8); tube(ax, [(6.6, .9), (6.6, 4.4)], .9, fc="white", z=3); rect(ax, 6.18, 1.0, .84, 1.7, fc="#E9EEF2", ec="none", z=4); [circ(ax, (6.75, 1.4 + .3 * k), .06, fc="white", lw=.7, z=9) for k in range(4)]
    for s, t, q in (("delivery tube", (4.4, 5.9), (4.4, 5.1)), ("oil layer: no air", (2.6, 2.6), (4.6, 3.9)), ("yeast + 10% glucose", (2.5, 1.6), (4.6, 2.4)), ("warm water\n(37–38 °C)", (3.7, .8), (4.75, 1.0)), ("lime water\nturns milky", (6.9, 1.8), (8.4, 2.6))): lab(ax, s, t, q, ha="center")
    T(ax, 4.0, -.05, "A. YEAST: CO₂ + ethanol without O₂", RED, 11); poly(ax, [(11.4, .5), (16.2, .5), (16.2, 1.9), (11.4, 1.9)], fc="#C9CED6", lw=2); rect(ax, 13.35, 1.0, .9, 4.6, fc="white", z=3, lw=2); rect(ax, 13.38, 1.0, .84, 2.7, fc="#B9C0CA", ec="none", z=4); [circ(ax, q, .19, fc="#D9B36B", z=6, lw=.9) for q in ((13.6, 3.9), (14.0, 3.95), (13.8, 4.25))]; lab(ax, "CO₂ collects", (13.8, 5.1), (15.6, 5.7)); lab(ax, "germinating seeds\n(coats removed)", (14.0, 4.1), (15.6, 4.4)); lab(ax, "mercury", (14.0, 2.8), (15.6, 2.9)); lab(ax, "KOH pellet absorbs\nCO₂; mercury rises", (13.6, 4.6), (11.6, 5.2), ha="center"); T(ax, 13.8, -.05, "B. SEEDS IN MERCURY", RED, 11); ax.set_ylim(-.35, 6.4); ax.set_xlim(.3, 18.4); return save(fig, p)


def rq(p):
    fig, ax = plt.subplots(figsize=(8.4, 2.9)); n = ["oxalic acid", "malic acid", "carbohydrate", "protein", "fat (tripalmitin)"][::-1]; v = [4.0, 1.33, 1.0, .9, .7][::-1]; ax.barh(n, v, color=["#4A90C2" if x < 1 else "#3E9B4F" if x == 1 else "#D9822B" for x in v], height=.6); [ax.text(x + .05, k, f"{x:g}", va="center", fontsize=12, fontweight="bold") for k, x in enumerate(v)]; ax.axvline(1, color=RED, ls="--", lw=1.4); ax.set_xlim(0, 4.6); ax.set_xlabel("respiratory quotient = CO₂ released ÷ O₂ used", fontsize=11); ax.tick_params(labelsize=11); [ax.spines[z].set_visible(False) for z in ("top", "right")]; fig.tight_layout(); fig.savefig(p, dpi=200); plt.close(fig); return p


ALL = dict(atp=atp, stages=stages, glyc=glyc, ferm=ferm, oxy=oxy, krebs=krebs, ets=ets, amph=amph, expt=expt, rq=rq)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
