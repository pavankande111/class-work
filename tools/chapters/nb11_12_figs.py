"""Figures: Biology XI Ch 12 Photosynthesis"""
from bf import *
CH, CD, STR = "#8FC46B", "#3E7D2E", "#E4F3D4"
def node(ax, x, y, s, fc, w=1.7, h=.62, fs=10):
    w = max(w, .183 * fs / 10 * max(map(len, s.split("\n"))) + .25); rect(ax, x - w / 2, y - h / 2, w, h, fc=fc, lw=1.4, z=5); T(ax, x, y, s, INK, fs, zorder=8)


def chloro(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.6)); c = (5.0, 3.3); ell(ax, c, 9.0, 5.6, 0, fc="#BFE0A0", lw=2); ell(ax, c, 8.5, 5.1, 0, fc=STR, lw=1.6); G = [(2.4, 3.9), (4.2, 4.6), (6.1, 4.3), (7.8, 3.5), (3.2, 2.3), (5.2, 2.2), (6.9, 2.1)]
    for a, b in ((0, 1), (1, 2), (2, 3), (4, 5), (5, 6), (0, 4), (3, 6)): L(ax, (G[a][0], G[a][1] + .1), (G[b][0], G[b][1] - .1), c=CD, lw=3.2, z=2.5)
    for x, y in G: [rect(ax, x - .5, y - .5 + .22 * k, 1.0, .19, fc=CH, lw=.8, ec=CD, z=4) for k in range(5)]
    [circ(ax, q, .09, fc=BRN, lw=.5, z=5) for q in ((1.7, 2.9), (4.3, 3.4), (5.0, 3.5), (6.9, 3.2), (3.4, 3.3), (8.5, 2.9), (4.2, 1.4))]; [circ(ax, q, .16, fc=YEL, lw=.8, z=5) for q in ((5.6, 3.1), (2.0, 2.4), (7.6, 4.6))]; wire(ax, [(5.9, 3.45), (6.2, 3.2), (5.95, 2.95), (6.3, 2.8), (6.6, 3.0), (6.35, 3.3), (5.9, 3.45)], RED, 1.6, z=5); ell(ax, (3.1, 1.45), .7, .3, 20, fc="white", lw=1, z=5)
    for s, t, q in (("outer membrane", (3.0, 5.8), (.6, 6.4)), ("inner membrane", (5.0, 5.83), (4.3, 6.45)), ("granum", (6.3, 4.6), (7.9, 6.35)), ("stroma", (7.9, 2.6), (9.2, 1.0)), ("stroma lamella", (7.1, 3.95), (9.3, 5.4)), ("DNA (circular)", (6.6, 3.0), (7.3, .15)), ("70S ribosome", (4.2, 1.4), (4.4, .15)), ("starch grain", (3.1, 1.4), (2.2, .15)), ("lipid droplet\n(plastoglobule)", (2.0, 2.4), (-.6, .75))): lab(ax, s, t, q, ha="center")
    x = 13.6; [(rect(ax, x - 1.5, 1.6 + .62 * k, 3.0, .5, fc=CH, ec=CD, lw=2.2, z=4), rect(ax, x - 1.3, 1.73 + .62 * k, 2.6, .24, fc="#EAF6FF", lw=.6, z=5)) for k in range(6)]; rect(ax, x + 1.5, 3.5, 2.2, .42, fc=CH, ec=CD, lw=2.2, z=3.5)
    lab(ax, "thylakoid membrane:\npigments, light reaction", (x - 1.3, 4.85), (11.6, 6.3), ha="center"); lab(ax, "thylakoid lumen: H⁺ collects", (x + .5, 1.85), (13.8, .95), ha="center"); lab(ax, "stroma\nlamella", (x + 3.0, 3.7), (17.0, 4.9), ha="center"); lab(ax, "stroma:\ndark reaction", (16.2, 2.6), (17.0, 1.7), ha="center"); T(ax, 13.9, .15, "ONE GRANUM (stack of thylakoids)", RED, 11); ax.set_xlim(-1.4, 18.6); ax.set_ylim(-.2, 6.8); return save(fig, p)


def chlmol(p):
    fig, ax = canvas(7.4, None, (0, 14.8), (0, 4.4)); c = (3.0, 2.5)
    for a in (45, 135, 225, 315): q = pt(c, 1.05, a); poly(ax, [pt(q, .52, a + 180 + 72 * k) for k in range(5)], fc="#CDE6B8", lw=1.6); T(ax, *pt(c, .78, a), "N", BLUE, 11, zorder=9); L(ax, pt(c, .2, a), pt(c, .6, a), lw=1, ls="--", z=6)
    [L(ax, pt(c, 1.32, a - 22), pt(c, 1.32, a + 22), lw=2) for a in (0, 90, 180, 270)]; circ(ax, c, .3, fc=ORANGE, z=8); T(ax, *c, "Mg", INK, 10, zorder=9); L(ax, pt(c, 1.55, 45), (4.7, 3.9), lw=1.6); T(ax, 8.6, 4.0, "R: –CH₃ in chlorophyll a,  –CHO in chlorophyll b", RED, 10.5)
    q = [pt(c, 1.5, -45), (4.7, 1.35)] + [(5.0 + .42 * k, 1.35 + (.22 if k % 2 else -.02)) for k in range(20)]; ax.plot(*zip(*q), color=INK, lw=2, zorder=4); T(ax, 3.0, .35, "HEAD: porphyrin ring\n(tetrapyrrole), absorbs light", GREEN, 10.5); T(ax, 9.3, .55, "TAIL: phytol, long hydrocarbon chain,\nfixes the molecule in the lipid membrane", BRN, 10.5); ax.set_ylim(-.1, 4.4); ax.set_xlim(.3, 14.6); return save(fig, p)


def spectra(p):
    fig, axs = plt.subplots(1, 2, figsize=(10.6, 3.5)); w = np.linspace(380, 740, 700); g = lambda m, s, h: h * np.exp(-((w - m) / s) ** 2); a = g(430, 17, 1) + g(410, 16, .5) + g(662, 13, .78) + g(615, 20, .13); b = g(453, 15, 1.05) + g(642, 13, .42) + g(595, 25, .08); k = g(450, 22, .62) + g(480, 14, .55) + g(425, 18, .35); act = .88 * g(440, 38, 1) + .22 + g(480, 30, .25) + g(665, 24, .72) + g(630, 30, .2); act = act * (1 - 1 / (1 + np.exp(-(w - 688) / 6)))
    ax = axs[0]; ax.plot(w, a, color="#1B7F5C", lw=2.4); ax.plot(w, b, color="#8DB600", lw=2.4); ax.plot(w, k, color=ORANGE, lw=2.4); ax.text(395, 1.10, "chl a", color="#1B7F5C", fontsize=11, fontweight="bold"); ax.text(466, 1.05, "chl b", color="#6E8F00", fontsize=11, fontweight="bold"); ax.text(505, .5, "carotenoids", color="#C96A00", fontsize=11, fontweight="bold"); ax.text(676, .7, "chl a", color="#1B7F5C", fontsize=11, fontweight="bold"); ax.text(600, .45, "chl b", color="#6E8F00", fontsize=11, fontweight="bold"); ax.set_title("ABSORPTION SPECTRUM", fontsize=11.5, color=RED, fontweight="bold"); ax.set_ylabel("light absorbed", fontsize=11)
    ax = axs[1]; ax.plot(w, act, color=BLUE, lw=2.6); ax.plot(w, a * .9, color="#1B7F5C", lw=1.6, ls="--"); ax.text(505, .62, "rate of\nphotosynthesis", color=BLUE, fontsize=11, fontweight="bold"); ax.text(545, .12, "chl a absorption", color="#1B7F5C", fontsize=10.5); ax.annotate("red drop\n(above 680 nm)", (692, .4), (672, 1.0), fontsize=10.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED)); ax.set_title("ACTION SPECTRUM", fontsize=11.5, color=RED, fontweight="bold"); ax.set_ylabel("rate", fontsize=11)
    cm = plt.get_cmap("nipy_spectral")
    for ax in axs:
        for lo, hi, col in ((380, 430, "#7A3FB5"), (430, 490, "#2F6FE0"), (490, 560, "#38A938"), (560, 590, "#EFE23A"), (590, 630, "#F29A2E"), (630, 740, "#D8322A")): ax.axvspan(lo, hi, ymin=0, ymax=.05, color=col)
        ax.set_xlim(380, 740); ax.set_ylim(-.07, 1.25); ax.set_yticks([]); ax.set_xlabel("wavelength (nm)", fontsize=11); [ax.spines[z].set_visible(False) for z in ("top", "right")]
    fig.tight_layout(); fig.savefig(p, dpi=200); plt.close(fig); return p


def excite(p):
    fig, ax = canvas(8, None, (0, 16), (0, 4))
    for x, r, s in ((2.2, .95, "GROUND STATE"), (7.6, 1.45, "EXCITED STATE"), (13.2, .95, "IONISED: Chl a⁺")): circ(ax, (x, 2.2), .95, fc="none", lw=1.2, ls="--"); (r > 1) and circ(ax, (x, 2.2), r, fc="none", lw=1.6, ec=RED); circ(ax, (x, 2.2), .5, fc=CH); T(ax, x, 2.2, "Chl a" if x < 13 else "Chl a⁺", INK, 10.5, zorder=9); T(ax, x, .2, s, RED, 11)
    for q in ((2.2, 3.15), (7.6, 3.65), (15.4, 3.4)): circ(ax, q, .2, fc=BLUE, z=8); T(ax, *q, "e⁻", "white", 9, zorder=9)
    t = np.linspace(0, 1, 60); ax.plot(-.3 + 1.6 * t, 2.2 + .12 * np.sin(28 * t), color=ORANGE, lw=2.4); T(ax, .1, 2.75, "photon", ORANGE, 10.5); V(ax, (3.6, 2.2), (5.7, 2.2), BLUE, 2.4); T(ax, 4.65, 2.75, "electron jumps\nto a higher orbit", INK, 10, b=False); V(ax, (9.4, 2.2), (11.8, 2.2), BLUE, 2.4); T(ax, 10.6, 2.75, "electron goes to\nan acceptor", INK, 10, b=False); V(ax, (14.0, 2.9), (15.1, 3.3), BLUE, 2); ax.set_xlim(-.6, 16.2); ax.set_ylim(-.1, 4.1); return save(fig, p)


def antenna(p):
    fig, ax = canvas(7.6, None, (0, 15.2), (0, 4.6)); poly(ax, [(.8, 4.2), (6.4, 4.2), (4.4, .7), (2.8, .7)], fc="#F1F8E6", lw=1.4)
    rs = np.random.RandomState(4); cols = [CH, "#C6D94A", ORANGE]; P = [(1.6 + .95 * i + (.4 if j % 2 else 0), 3.8 - .72 * j) for j in range(4) for i in range(5) if abs(1.6 + .95 * i + (.4 if j % 2 else 0) - 3.6) < 2.55 - .4 * j]
    [circ(ax, q, .3, fc=cols[k % 3], lw=1, z=4) for k, q in enumerate(P)]; rect(ax, 3.0, .75, 1.2, .55, fc="#FF8A80", z=5); T(ax, 3.6, 1.02, "P680", INK, 10.5, zorder=9); wire(ax, [(1.7, 3.75), (2.6, 3.1), (3.3, 2.4), (3.6, 1.4)], RED, 2.4, z=7); V(ax, (3.58, 1.6), (3.6, 1.3), RED, 2.4); V(ax, (.2, 4.6), (1.4, 3.95), ORANGE, 3); T(ax, .1, 4.15, "light", ORANGE, 11)
    lab(ax, "ANTENNA (light harvesting) molecules:\nchlorophyll a, b, xanthophylls, carotenes", (5.2, 3.5), (7.0, 3.6)); lab(ax, "energy passes from molecule to molecule", (3.1, 2.6), (7.0, 2.3)); lab(ax, "REACTION CENTRE: special chlorophyll a\nPS II = P680,  PS I = P700", (4.2, 1.0), (7.0, 1.1)); V(ax, (3.0, .9), (1.6, .5), BLUE, 2); T(ax, 1.0, .35, "e⁻ out", BLUE, 10.5); ax.set_xlim(-.6, 15.2); ax.set_ylim(.1, 4.8); return save(fig, p)


def zs(p):
    fig, ax = canvas(9, None, (0, 18), (0, 8.2)); V(ax, (.5, .7), (.5, 7.8), INK, 2); ax.text(.1, 4.2, "energy of electrons", rotation=90, fontsize=10.5, ha="center", va="center"); node(ax, 4.0, 1.5, "PS II (P680)", "#A7D489", 2.6, .8, 11); node(ax, 11.5, 2.6, "PS I (P700)", "#A7D489", 2.6, .8, 11)
    V(ax, (4.0, 1.9), (4.0, 6.0), RED, 3); node(ax, 4.0, 6.35, "primary acceptor", "#FFE2A8", 2.8); node(ax, 6.4, 5.4, "plastoquinone", LB, 2.4); node(ax, 8.3, 4.5, "cytochrome b₆f", LB, 2.5); node(ax, 9.6, 3.6, "plastocyanin", LB, 2.2); V(ax, (5.2, 6.05), (5.7, 5.72), BLUE, 2.2); V(ax, (7.1, 5.1), (7.6, 4.82), BLUE, 2.2); V(ax, (8.7, 4.2), (9.1, 3.92), BLUE, 2.2); V(ax, (10.1, 3.3), (10.6, 3.02), BLUE, 2.2)
    V(ax, (11.5, 3.0), (11.5, 6.8), RED, 3); node(ax, 11.5, 7.15, "FeS protein (acceptor)", "#FFE2A8", 3.4); node(ax, 14.2, 6.3, "ferredoxin", LB, 2.0); node(ax, 15.8, 5.3, "NADP reductase", LB, 2.6); V(ax, (13.0, 6.85), (13.5, 6.6), BLUE, 2.2); V(ax, (14.8, 6.0), (15.2, 5.62), BLUE, 2.2); V(ax, (15.8, 5.0), (15.8, 4.1), BLUE, 2.2); T(ax, 15.8, 3.7, "NADP⁺ + 2e⁻ + H⁺ → NADPH", GREEN, 10.5)
    for x, y in ((1.7, 2.6), (13.7, 3.0)): s = 1 if x < 5 else -1; V(ax, (x, y), (x + s * (1.1 if x < 5 else .75), y - (.75 if x < 5 else .3)), ORANGE, 3); T(ax, x + (0 if x < 5 else .5), y + (.25 if x < 5 else 0), "light", ORANGE, 11)
    T(ax, 3.0, .15, "2H₂O → 4H⁺ + 4e⁻ + O₂ ↑   (Mn, Cl)", BLUE, 11); V(ax, (3.6, .4), (3.8, 1.08), BLUE, 2.2); V(ax, (7.3, 3.9), (6.7, 3.2), GREEN, 2); T(ax, 6.6, 2.85, "ADP + Pi → ATP", GREEN, 10.5); ax.set_xlim(-.3, 18.4); ax.set_ylim(-.15, 8); return save(fig, p)


def cyc(p):
    fig, ax = canvas(6.6, None, (0, 13), (0, 5.8)); node(ax, 3.2, .9, "PS I (P700)", "#A7D489", 2.7, .8, 11); V(ax, (3.2, 1.3), (3.2, 4.7), RED, 3); node(ax, 3.2, 5.05, "FeS (acceptor)", "#FFE2A8", 2.8); node(ax, 6.6, 5.05, "ferredoxin", LB, 2.0); node(ax, 9.0, 3.9, "cytochrome b₆f", LB, 2.6); node(ax, 7.6, 1.9, "plastocyanin", LB, 2.2); V(ax, (4.6, 5.05), (5.6, 5.05), BLUE, 2.2); V(ax, (7.6, 4.85), (8.5, 4.25), BLUE, 2.2); V(ax, (8.9, 3.55), (8.0, 2.25), BLUE, 2.2); V(ax, (6.5, 1.7), (4.6, 1.05), BLUE, 2.2); T(ax, 10.7, 2.7, "ADP + Pi → ATP", GREEN, 11); V(ax, (.6, 2.2), (1.8, 1.4), ORANGE, 3); T(ax, .5, 2.5, "light", ORANGE, 11); T(ax, 5.7, 3.1, "same electron\ncomes back", RED, 10.5); T(ax, 10.2, .7, "no O₂, no NADPH", RED, 11); ax.set_ylim(.2, 5.7); return save(fig, p)


def chemi(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.4)); rect(ax, 0, 4.0, 18, 2.4, fc=STR, ec="none"); rect(ax, 0, .2, 18, 2.6, fc="#EAF6FF", ec="none"); [(circ(ax, (.2 + .3 * k, 4.0), .13, fc="#F4C24B", lw=.6, z=2), circ(ax, (.2 + .3 * k, 2.8), .13, fc="#F4C24B", lw=.6, z=2)) for k in range(60)]; [L(ax, (.2 + .3 * k, 3.88), (.2 + .3 * k, 2.92), c="#C9A24A", lw=.8, z=1.8) for k in range(60)]
    for x, w, s, c in ((2.4, 2.0, "PS II", "#A7D489"), (6.4, 2.2, "cyt b₆f", "#A9CCE8"), (10.4, 2.0, "PS I", "#A7D489")): blob(ax, [(x - w / 2, 2.7), (x + w / 2, 2.7), (x + w / 2, 4.15), (x - w / 2, 4.15)], fc=c, z=4); T(ax, x, 3.42, s, INK, 11.5, zorder=8)
    circ(ax, (4.4, 3.4), .33, fc="#FFE2A8", z=5); T(ax, 4.4, 3.4, "PQ", INK, 9.5, zorder=8); circ(ax, (8.4, 2.75), .33, fc="#FFE2A8", z=5); T(ax, 8.4, 2.75, "PC", INK, 9.5, zorder=8); rect(ax, 15.0, 2.6, .9, 1.6, fc="#D8A7D8", z=4); circ(ax, (15.45, 4.85), .85, fc="#D8A7D8", z=5); T(ax, 15.45, 4.85, "CF₁", INK, 11, zorder=8); T(ax, 15.45, 3.4, "CF₀", INK, 11, zorder=8)
    V(ax, (3.4, 3.4), (4.0, 3.4), BLUE, 2, z=7); V(ax, (4.75, 3.4), (5.35, 3.4), BLUE, 2, z=7); V(ax, (7.3, 3.0), (8.05, 2.8), BLUE, 2, z=7); V(ax, (8.75, 2.8), (9.45, 3.1), BLUE, 2, z=7); T(ax, 2.6, 1.6, "2H₂O → O₂ + 4H⁺", BLUE, 11); V(ax, (2.4, 1.9), (2.4, 2.65), BLUE, 2); V(ax, (6.0, 4.9), (6.0, 1.9), RED, 2.6, z=9); T(ax, 6.0, 5.15, "H⁺ pumped in", RED, 10.5)
    V(ax, (10.6, 4.2), (11.6, 4.9), BLUE, 2); T(ax, 11.6, 5.2, "NADP⁺ + H⁺ → NADPH", GREEN, 10.5); V(ax, (15.45, 1.4), (15.45, 4.0), RED, 3, z=9); T(ax, 14.0, 6.0, "ADP + Pi → ATP", GREEN, 11); rs = np.random.RandomState(1); [T(ax, x, y, "H⁺", RED, 10) for x, y in ((8.2, 1.7), (9.3, 1.1), (10.4, 1.8), (11.5, 1.2), (12.5, 1.9), (13.4, 1.2), (14.4, 1.8), (16.5, 1.7), (7.2, 1.1), (17.2, 1.2), (4.9, .9))]; T(ax, 3.0, .5, "LUMEN: many H⁺, low pH", RED, 11); T(ax, 2.5, 6.05, "STROMA: few H⁺", RED, 11); T(ax, 12.9, 3.4, "MEMBRANE", INK, 10); ax.set_ylim(.2, 6.4); return save(fig, p)


def calvin(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 9.2)); c = (7.6, 4.7); R = 3.1
    for a, b, col in ((82, -20, "#4A90C2"), (-32, -138, "#D9534F"), (-150, -262, "#3E9B4F")): t = np.radians(np.linspace(a, b, 60)); ax.plot(c[0] + R * np.cos(t), c[1] + R * np.sin(t), color=col, lw=6, zorder=2, alpha=.55); V(ax, pt(c, R, b + 6), pt(c, R, b), col, 4)
    node(ax, 7.6, 7.85, "6 RuBP (5C)", "#FFF3B0", 2.6, .75, 11); node(ax, 10.7, 3.5, "12 PGA (3C)", "#FFF3B0", 2.6, .75, 11); node(ax, 5.0, 2.6, "12 PGAL (3C)", "#FFF3B0", 2.8, .75, 11); T(ax, 8.1, 5.6, "1. CARBOXYLATION", "#2D6E9E", 11); T(ax, 8.2, 3.05, "2. REDUCTION", RED, 11); T(ax, 6.7, 4.4, "3. REGENERATION\nof RuBP", GREEN, 11)
    V(ax, (12.8, 7.6), (10.6, 6.6), BLUE, 2.6); T(ax, 13.9, 7.8, "6 CO₂ (+ 6H₂O)", BLUE, 11); T(ax, 12.6, 5.9, "RuBisCO", RED, 11); T(ax, 12.9, 5.4, "(6C compound, unstable)", INK, 10, b=False); T(ax, 11.4, 1.6, "12 ATP → 12 ADP", ORANGE, 11); T(ax, 11.4, 1.1, "12 NADPH → 12 NADP⁺", ORANGE, 11); V(ax, (9.6, 1.5), (8.6, 1.8), ORANGE, 2.2); T(ax, 2.0, 6.4, "6 ATP → 6 ADP", ORANGE, 11); V(ax, (3.3, 6.2), (4.6, 5.7), ORANGE, 2.2); T(ax, 2.7, 4.6, "10 PGAL", INK, 11); V(ax, (4.2, 2.2), (3.0, 1.2), GREEN, 2.6); T(ax, 2.2, .75, "2 PGAL → 1 GLUCOSE (6C)", GREEN, 11.5); ax.set_xlim(-.8, 16.8); ax.set_ylim(.4, 8.5); return save(fig, p)


def photor(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7)); [(rect(ax, x, .3, w, 6.0, fc=f, lw=1.6), T(ax, x + w / 2, 6.65, s, RED, 11.5)) for x, w, f, s in ((.2, 6.3, STR, "CHLOROPLAST"), (6.9, 5.4, "#E8E0F5", "PEROXISOME"), (12.7, 5.1, "#FCE8DA", "MITOCHONDRION"))]
    node(ax, 2.0, 5.5, "RuBP (5C)", "#FFF3B0", 2.0); node(ax, 2.0, 3.6, "PGA (3C)", "#FFF3B0", 1.9); node(ax, 4.75, 4.5, "phosphoglycolate\n(2C)", "#FFF3B0", 2.7, .95); node(ax, 4.9, 2.9, "glycolate (2C)", "#FFF3B0", 2.4); node(ax, 9.6, 5.0, "glycolate (2C)", "#FFF3B0", 2.4); node(ax, 9.6, 3.4, "glyoxylate (2C)", "#FFF3B0", 2.5); node(ax, 9.6, 2.0, "glycine (2C)", "#FFF3B0", 2.2); node(ax, 15.2, 4.4, "2 glycine", "#FFF3B0", 1.8); node(ax, 15.2, 1.6, "serine (3C)", "#FFF3B0", 2.0); node(ax, 9.6, .8, "serine → glycerate", "#FFF3B0", 3.0); node(ax, 2.2, .9, "glycerate (3C)", "#FFF3B0", 2.4)
    for a, b in (((2.0, 5.15), (2.0, 3.95)), ((2.9, 5.2), (4.0, 4.98)), ((4.9, 4.0), (4.9, 3.25)), ((9.6, 4.65), (9.6, 3.75)), ((9.6, 3.05), (9.6, 2.35)), ((15.2, 4.05), (15.2, 1.95)), ((14.2, 1.4), (11.15, .85)), ((8.05, .8), (3.45, .9)), ((2.1, 1.25), (2.0, 3.25))): V(ax, a, b, BLUE, 2.2)
    V(ax, (6.0, 3.1), (8.4, 4.8), BLUE, 2.2); V(ax, (10.7, 2.2), (14.2, 4.2), BLUE, 2.2); T(ax, 4.8, 5.75, "+ O₂  (RuBisCO\nas oxygenase)", RED, 10.5); T(ax, 10.8, 4.25, "+ O₂\n→ H₂O₂", RED, 10.5); V(ax, (15.3, 3.1), (16.6, 3.1), RED, 2.4); T(ax, 17.1, 3.1, "CO₂", RED, 12); T(ax, 16.7, 2.45, "+ NH₃", INK, 10.5); T(ax, 1.0, 2.3, "ATP\nused", ORANGE, 10.5); return save(fig, p)


def kranz(p):
    fig, axs = plt.subplots(1, 2, figsize=(10.6, 4.7))
    for ax, c4 in zip(axs, (0, 1)):
        ax.set_aspect("equal"); ax.axis("off"); rs = np.random.RandomState(5); rowc(ax, 0, 9, 5.4, 5.9, 12, fc="#FFF7DC"); rowc(ax, 0, 9, .2, .7, 12, fc="#FFF7DC"); c = (4.5, 3.05)
        if not c4:
            [(poly(ax, [(.05 + .56 * k, 3.7), (.56 + .56 * k, 3.7), (.56 + .56 * k, 5.35), (.05 + .56 * k, 5.35)], fc="#DDF0C8", lw=1), [circ(ax, (.17 + .56 * k + .27 * (j % 2), 3.9 + .22 * j), .09, fc=CD, lw=.4, z=5) for j in range(6)]) for k in range(16)]
            for q in [(.5, 3.2), (1.2, 2.9), (.6, 2.3), (1.4, 2.1), (2.2, 3.1), (2.6, 2.4), (.5, 1.3), (1.3, 1.2), (2.2, 1.4), (3.0, 1.1), (3.1, 3.2), (8.4, 3.2), (7.6, 3.1), (8.2, 2.3), (7.3, 2.3), (6.4, 3.0), (6.3, 2.0), (8.4, 1.3), (7.5, 1.4), (6.7, 1.1), (5.8, 3.4), (5.7, 1.2)]: (circ(ax, q, .3, fc="#DDF0C8", lw=1), [circ(ax, pt(q, .19, 90 * j), .07, fc=CD, lw=.4, z=5) for j in range(4)])
            ringc(ax, (4.5, 2.4), .62, 1.0, 0, 360, 10, fc="white"); circ(ax, (4.5, 2.4), .62, fc="#F9D9D9"); [circ(ax, (4.3 + .2 * k, 2.65), .1, fc="white", z=6) for k in range(3)]; lab(ax, "palisade mesophyll", (1.5, 4.5), (1.8, 6.5), ha="center"); lab(ax, "spongy mesophyll", (7.2, 2.0), (7.4, -.35), ha="center"); lab(ax, "bundle sheath: small, no chloroplasts", (3.75, 2.0), (2.9, -.35), ha="center")
            T(ax, 6.7, 6.5, "C₃ LEAF", RED, 12)
        else:
            for r0, n, sz in ((2.02, 17, .31),): [(circ(ax, pt(c, r0, 360 / n * k), sz, fc="#DDF0C8", lw=1), [circ(ax, pt(pt(c, r0, 360 / n * k), .18, 90 * j), .07, fc="#6DB04A", lw=.4, z=5) for j in range(4)]) for k in range(n)]
            [(circ(ax, q, .32, fc="#DDF0C8", lw=1), [circ(ax, pt(q, .2, 90 * j), .07, fc="#6DB04A", lw=.4, z=5) for j in range(4)]) for q in [(x, y) for x in (.45, 1.2, 7.8, 8.55) for y in (1.1, 1.85, 2.6, 3.35, 4.1, 4.85)]]
            ringc(ax, c, .75, 1.6, 0, 360, 11, fc="#BFE3A5", lw=2); [[ell(ax, pt(c, r, 360 / 11 * (k + .5) + d), .26, .17, 360 / 11 * k, fc=CD, lw=.5, z=6) for r, d in ((1.0, -6), (1.0, 7), (1.22, 0), (1.4, -7), (1.4, 7))] for k in range(11)]; circ(ax, c, .75, fc="#F9D9D9", z=5); [circ(ax, (4.2 + .3 * k, 3.3), .14, fc="white", z=6) for k in range(3)]; [circ(ax, (4.2 + .2 * k, 2.8), .08, fc=LB, z=6, lw=.7) for k in range(4)]
            lab(ax, "bundle sheath: large, thick wall,\nmany chloroplasts, no grana", (3.3, 3.6), (1.9, 6.5), ha="center"); lab(ax, "mesophyll in a ring:\nchloroplasts with grana", (6.2, 1.9), (7.0, -.35), ha="center"); lab(ax, "vascular bundle", (4.5, 2.6), (2.2, -.35), ha="center"); T(ax, 7.2, 6.5, "C₄ LEAF (Kranz)", RED, 12)
        ax.set_xlim(-.2, 9.2); ax.set_ylim(-1.0, 7.3)
    fig.subplots_adjust(0, 0, 1, 1, .02); fig.savefig(p, dpi=200); plt.close(fig); return p


def c4(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.6)); rect(ax, .3, .5, 7.6, 5.4, fc="#EAF6DD", lw=2); rect(ax, 9.3, .5, 8.2, 5.4, fc="#CFE8B9", lw=3.2); T(ax, 4.1, 6.3, "MESOPHYLL CELL (PEPcase)", RED, 11.5); T(ax, 13.4, 6.3, "BUNDLE SHEATH CELL (RuBisCO)", RED, 11.5); node(ax, 1.9, 3.2, "PEP (3C)", "#FFF3B0", 2.0); node(ax, 4.6, 5.0, "OAA (4C)", "#FFF3B0", 2.0); node(ax, 6.4, 3.8, "malic acid (4C)", "#FFF3B0", 2.6); node(ax, 6.2, 1.3, "pyruvic acid (3C)", "#FFF3B0", 2.8); node(ax, 11.0, 3.8, "malic acid (4C)", "#FFF3B0", 2.6); node(ax, 11.1, 1.3, "pyruvic acid (3C)", "#FFF3B0", 2.8)
    V(ax, (2.1, 3.55), (3.6, 4.75), BLUE, 2.4); V(ax, (5.2, 4.65), (6.0, 4.15), BLUE, 2.4); V(ax, (7.75, 3.8), (9.65, 3.8), BLUE, 2.4); V(ax, (11.0, 3.45), (11.0, 1.65), BLUE, 2.4); V(ax, (9.65, 1.3), (7.65, 1.3), BLUE, 2.4); V(ax, (4.75, 1.4), (2.1, 2.85), BLUE, 2.4); V(ax, (.6, 5.6), (2.6, 4.2), RED, 2.6); T(ax, 2.3, 5.55, "CO₂ from air", RED, 10.5); T(ax, 6.8, 5.0, "NADPH", ORANGE, 10); T(ax, 2.6, 1.5, "ATP → AMP\n(= 2 ATP)", ORANGE, 10.5); V(ax, (11.15, 2.6), (12.9, 2.6), RED, 2.6); T(ax, 12.0, 2.95, "CO₂", RED, 11.5); circ(ax, (14.6, 2.6), 1.4, fc="#FFF9D9", lw=2, ec=CD); T(ax, 14.6, 2.6, "CALVIN\nCYCLE\n(C₃)", GREEN, 11.5); V(ax, (15.2, 3.95), (15.7, 4.8), GREEN, 2.4); T(ax, 15.6, 5.15, "sugar → phloem", GREEN, 10.5); T(ax, 8.6, .2, "plasmodesmata", INK, 10, b=False); ax.set_ylim(0, 6.7); return save(fig, p)


def cam(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.6)); rect(ax, .2, .3, 8.5, 4.7, fc="#CBD3E6", lw=2); rect(ax, 9.2, .3, 8.6, 4.7, fc="#FFF7D6", lw=2); T(ax, 4.4, 5.35, "NIGHT: stomata OPEN, acidification", "#2B3F7A", 11.5); T(ax, 13.5, 5.35, "DAY: stomata CLOSED, deacidification", "#B06A00", 11.5)
    V(ax, (.0, 4.3), (1.5, 4.0), RED, 2.6); T(ax, 1.0, 4.6, "CO₂ in", RED, 11); node(ax, 2.2, 1.2, "starch → PEP", "#FFF3B0", 2.4); node(ax, 3.0, 3.3, "OAA (4C)", "#FFF3B0", 2.0); node(ax, 6.0, 3.3, "malic acid", "#FFF3B0", 2.0); ell(ax, (6.4, 1.4), 3.4, 1.5, 0, fc="#CFE8F7"); T(ax, 6.4, 1.4, "stored in\nVACUOLE", INK, 10.5); V(ax, (2.3, 1.55), (2.8, 2.95), BLUE, 2.4); V(ax, (1.6, 3.9), (2.4, 3.65), RED, 2.2); T(ax, 1.4, 2.4, "PEPcase", RED, 10.5); V(ax, (4.05, 3.3), (4.95, 3.3), BLUE, 2.4); V(ax, (6.1, 2.95), (6.3, 2.2), BLUE, 2.4)
    node(ax, 11.0, 3.4, "malic acid", "#FFF3B0", 2.0); node(ax, 11.0, 1.2, "pyruvic acid", "#FFF3B0", 2.2); V(ax, (8.0, 1.8), (10.0, 3.2), BLUE, 2.4); V(ax, (11.0, 3.05), (11.0, 1.55), BLUE, 2.4); V(ax, (11.1, 2.4), (13.0, 2.4), RED, 2.6); T(ax, 12.1, 2.75, "CO₂", RED, 11.5); circ(ax, (14.6, 2.4), 1.3, fc="#E6F5D9", lw=2, ec=CD); T(ax, 14.6, 2.4, "CALVIN\nCYCLE", GREEN, 11.5); V(ax, (15.9, 2.4), (16.6, 2.4), GREEN, 2.4); T(ax, 17.15, 2.4, "sugar", GREEN, 11); T(ax, 14.6, 4.3, "RuBisCO, light, ATP, NADPH", ORANGE, 10.5); ax.set_ylim(.1, 5.7); return save(fig, p)


def lims(p):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.3)); x = np.linspace(0, 10, 300); f = lambda x, m, k: np.minimum(k * x, m) * .55 + m * (1 - np.exp(-k * x / m)) * .45
    ax = axs[0]; ax.plot(x, f(x, 3, 1.1), color=BLUE, lw=2.4); ax.plot(x, f(x, 5.5, 1.1), color=GREEN, lw=2.4); ax.text(6.5, 2.2, "low CO₂", color=BLUE, fontsize=11); ax.text(6.4, 5.45, "high CO₂", color=GREEN, fontsize=11); ax.annotate("light limits", (1.2, 1.3), (2.6, .5), fontsize=10.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED)); ax.annotate("CO₂ limits (plateau)", (7, 2.95), (4.6, 3.6), fontsize=10.5, color=RED, arrowprops=dict(arrowstyle="->", color=RED)); ax.set_xlabel("light intensity", fontsize=11); ax.set_title("LIGHT", color=RED, fontsize=11.5, fontweight="bold")
    ax = axs[1]; ax.plot(x, f(x, 3.4, 2.6), color=GREEN, lw=2.4); ax.plot(x, f(np.maximum(x - .5, 0), 5, 1.05), color=BLUE, lw=2.4); ax.text(.9, 3.9, "C₄: saturates at\n360 µL/L", color=GREEN, fontsize=10.5, ha="left"); ax.text(4.3, 1.9, "C₃: only beyond\n450 µL/L", color=BLUE, fontsize=10.5); ax.set_xlabel("CO₂ concentration", fontsize=11); ax.set_title("CARBON DIOXIDE", color=RED, fontsize=11.5, fontweight="bold")
    ax = axs[2]; t = np.linspace(5, 50, 300); ax.plot(t, 4.6 * np.exp(-((t - 27) / 10) ** 2), color=BLUE, lw=2.4); ax.plot(t, 4.9 * np.exp(-((t - 37) / 9) ** 2), color=GREEN, lw=2.4); ax.text(12, 4.3, "C₃", color=BLUE, fontsize=12); ax.text(43, 4.6, "C₄", color=GREEN, fontsize=12); ax.set_xlabel("temperature (°C)", fontsize=11); ax.set_title("TEMPERATURE", color=RED, fontsize=11.5, fontweight="bold")
    for ax in axs: ax.set_yticks([]); ax.set_ylim(0, 6); ax.set_ylabel("rate of photosynthesis", fontsize=10.5); [ax.spines[z].set_visible(False) for z in ("top", "right")]
    [a.set_xticks([]) for a in axs[:2]]; fig.tight_layout(); fig.savefig(p, dpi=200); plt.close(fig); return p


def link(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 4.6)); block(ax, 4.2, 2.3, 4.6, 2.4, "LIGHT REACTION\n(photochemical)\nthylakoid membrane", "#CFE8B9", 11.5); block(ax, 12.6, 2.3, 4.6, 2.4, "DARK REACTION\n(biochemical)\nstroma", "#FFF3B0", 11.5); V(ax, (6.6, 2.9), (10.2, 2.9), GREEN, 3); T(ax, 8.4, 3.25, "ATP + NADPH", GREEN, 11.5); V(ax, (10.2, 1.7), (6.6, 1.7), ORANGE, 3); T(ax, 8.4, 1.3, "ADP + Pi + NADP⁺", ORANGE, 11.5)
    for x, s, a in ((3.2, "light", 1), (5.2, "H₂O", 1), (4.2, "O₂", 0), (12.6, "CO₂", 1), (12.6, "glucose + H₂O", 0)): y = (4.2, 3.55) if a else (1.05, .4); V(ax, (x, y[0]), (x, y[1]), BLUE if a else RED, 2.6); T(ax, x, 4.42 if a else .15, s, BLUE if a else RED, 11.5)
    ax.set_ylim(-.1, 4.7); ax.set_xlim(1.4, 15.4); return save(fig, p)


ALL = dict(chloro=chloro, chlmol=chlmol, spectra=spectra, link=link, excite=excite, antenna=antenna, zs=zs, cyc=cyc, chemi=chemi, calvin=calvin, photor=photor, kranz=kranz, c4=c4, cam=cam, lims=lims)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
