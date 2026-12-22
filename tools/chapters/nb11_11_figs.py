"""Figures: Biology XI Ch 11 Cockroach"""
from bf import *
BR, DB, LT, OR_, WG = "#A8572B", "#6E3517", "#D99A62", "#E8B27A", "#F3D9B5"


def leg(ax, pts, w=.22, fc=DB): [L(ax, a, b, c=fc, lw=w * l, z=1.5) for a, b, l in zip(pts[:-1], pts[1:], (26, 18, 10, 7))]


def views(p):
    fig, ax = canvas(9, None, (0, 18), (0, 8.6)); x = 5.0
    for s in (-1, 1):
        wire(ax, [(x + s * .3, 7.35), (x + s * 1.2, 8.1), (x + s * 2.6, 8.3), (x + s * 3.6, 7.6)], DB, 1.6); leg(ax, [(x + s * .6, 6.2), (x + s * 1.5, 6.7), (x + s * 2.2, 7.2), (x + s * 2.7, 7.0)]); leg(ax, [(x + s * .7, 5.3), (x + s * 1.9, 5.2), (x + s * 2.7, 4.5), (x + s * 3.2, 4.4)]); leg(ax, [(x + s * .7, 4.8), (x + s * 1.9, 4.0), (x + s * 2.6, 2.6), (x + s * 3.1, 2.2)]); poly(ax, [(x + s * .25, 1.35), (x + s * .75, .7), (x + s * .5, 1.45)], fc=DB, lw=1)
    blob(ax, [(x - .8, 5.6), (x + .8, 5.6), (x + 1.0, 4.0), (x + .8, 2.2), (x, 1.2), (x - .8, 2.2), (x - 1.0, 4.0)], fc=LT); [wire(ax, [(x - .95 + .02 * k, 4.6 - .42 * k), (x, 4.45 - .42 * k), (x + .95 - .02 * k, 4.6 - .42 * k)], DB, 1.1) for k in range(7)]
    blob(ax, [(x + .3, 5.7), (x + 1.6, 5.9), (x + 3.4, 5.3), (x + 3.5, 4.2), (x + 2.2, 3.6), (x + .9, 4.4)], fc=WG, z=3); [wire(ax, [(x + .4, 5.6), (x + 1.8, 5.2 - .25 * k + .3), (x + 3.3, 5.0 - .28 * k)], DB, .7, z=4) for k in range(4)]; blob(ax, [(x + .2, 5.9), (x + 1.4, 6.5), (x + 3.2, 6.5), (x + 3.7, 6.0), (x + 2.4, 5.75), (x + 1.0, 5.6)], fc=BR, z=4)
    blob(ax, [(x + .25, 5.75), (x - .6, 5.85), (x - 1.05, 4.6), (x - .95, 2.6), (x - .35, 1.0), (x + .1, 2.6), (x + .3, 4.6)], fc=BR, z=4); [wire(ax, [(x, 5.5), (x - .5 - .1 * k, 3.8), (x - .35 - .1 * k, 1.8 + .3 * k)], DB, .8, z=5) for k in range(4)]
    ell(ax, (x, 7.15), 1.0, .75, 0, fc=BR, z=3); [ell(ax, (x + s * .38, 7.2), .22, .4, 0, fc=INK, z=5) for s in (-1, 1)]; ell(ax, (x, 6.35), 2.0, 1.15, 0, fc=OR_, z=5); ell(ax, (x, 6.35), 1.1, .55, 0, fc=BR, z=6, lw=.6)
    for s, t, q in (("antenna", (x - 1.9, 8.25), (1.4, 8.3)), ("compound eye", (x - .38, 7.2), (1.4, 7.6)), ("pronotum\n(prothorax)", (x - .8, 6.4), (1.4, 6.6)), ("forewing =\ntegmen", (x + 2.6, 6.25), (9.0, 6.8)), ("hindwing", (x + 2.8, 4.7), (9.0, 5.2)), ("leg", (x + 2.2, 3.4), (8.3, 3.2)), ("abdomen\n(10 segments)", (x + .75, 2.9), (7.0, 1.9)), ("anal cercus", (x + .55, 1.1), (6.7, .9))): lab(ax, s, t, q)
    x = 13.6
    for s in (-1, 1): wire(ax, [(x + s * .3, 7.6), (x + s * 1.0, 8.2), (x + s * 2.0, 8.3)], DB, 1.6); poly(ax, [(x + s * .25, 1.2), (x + s * .75, .55), (x + s * .5, 1.3)], fc=DB, lw=1); [leg(ax, [(x + s * .2, h), (x + s * 1.1, h - .15), (x + s * (1.7 + .2 * k), h + (.5 - .7 * k)), (x + s * (2.2 + .2 * k), h + (.4 - .85 * k))]) for k, h in enumerate((6.1, 5.3, 4.6))]
    ell(ax, (x, 7.4), .95, .95, 0, fc=BR, z=3); [poly(ax, [(x - .7 - .05 * k, h), (x + .7 + .05 * k, h), (x + .75 + .05 * k, h - .8), (x - .75 - .05 * k, h - .8)], fc=OR_, lw=1.2, z=2) for k, h in enumerate((6.8, 6.0, 5.2))]
    for k in range(9): w = (1.0, 1.08, 1.1, 1.08, 1.0, .9, .75, .58, .42)[k]; h = 4.45 - .36 * k; poly(ax, [(x - w, h), (x + w, h), (x + w * .97, h - .38), (x - w * .97, h - .38)], fc=LT, lw=1.1, z=2 + .01 * k)
    [L(ax, (x + s * .14, 1.2), (x + s * .2, .75), c=INK, lw=2.4, z=5) for s in (-1, 1)]; lab(ax, "HEAD", (x + .3, 7.5), (15.8, 7.75)); lab(ax, "THORAX: 3 segments,\n3 pairs of legs", (x + .7, 5.9), (15.9, 6.4)) if 0 else lab(ax, "THORAX: 3 segments,\n3 pairs of legs", (x + .6, 6.5), (15.8, 6.75)); lab(ax, "sternum", (x + .8, 3.6), (15.9, 3.0)); lab(ax, "anal style\n(male only)", (x + .18, .9), (15.4, 1.4)); lab(ax, "anal cercus", (x - .6, .85), (11.8, 1.5))
    T(ax, 5.0, .1, "DORSAL VIEW", RED, 11.5); T(ax, 13.6, .1, "VENTRAL VIEW (male)", RED, 11.5); ax.set_xlim(-.8, 19.2); ax.set_ylim(-.2, 8.7); return save(fig, p)


def headm(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6.6)); x = 3.4; blob(ax, [(x, 5.9), (x + 1.1, 5.5), (x + 1.3, 4.5), (x + .8, 3.0), (x + .4, 2.2), (x - .4, 2.2), (x - .8, 3.0), (x - 1.3, 4.5), (x - 1.1, 5.5)], fc=BR)
    for s in (-1, 1): blob(ax, [(x + s * 1.0, 5.6), (x + s * 1.4, 5.0), (x + s * 1.15, 4.0), (x + s * .85, 4.5), (x + s * .75, 5.2)], fc="#2b2b2b", z=4); circ(ax, (x + s * .45, 4.7), .13, fc="white", z=5); wire(ax, [(x + s * .5, 4.45), (x + s * 1.3, 5.9), (x + s * 2.6, 6.4)], DB, 2, z=5); wire(ax, [(x + s * .8, 2.9), (x + s * 1.3, 2.4), (x + s * 1.1, 1.6), (x + s * .8, 1.3)], DB, 4, z=1.5); wire(ax, [(x + s * .3, 1.9), (x + s * .6, 1.4), (x + s * .4, .95)], DB, 3, z=1.5)
    blob(ax, [(x - .45, 2.75), (x + .45, 2.75), (x + .5, 2.1), (x, 1.9), (x - .5, 2.1)], fc=OR_, z=5)
    for s, t, q in (("compound eye", (x + 1.2, 4.8), (5.6, 5.4)), ("ocellar spot\n(fenestra)", (x + .45, 4.7), (5.6, 4.3)), ("antenna", (x + 2.3, 6.3), (6.6, 6.35)), ("labrum", (x + .3, 2.3), (5.6, 3.1)), ("maxillary palp", (x + 1.2, 2.0), (5.6, 2.1)), ("labial palp", (x + .52, 1.35), (5.2, 1.1))): lab(ax, s, t, q)
    x = 13.0; blob(ax, [(x - .7, 6.3), (x + .7, 6.3), (x + .8, 5.6), (x, 5.35), (x - .8, 5.6)], fc=OR_)
    for s in (-1, 1): poly(ax, [(x + s * 2.6, 5.7), (x + s * 1.9, 5.7), (x + s * 1.55, 5.2), (x + s * 1.75, 5.0), (x + s * 1.45, 4.8), (x + s * 1.7, 4.6), (x + s * 1.4, 4.35), (x + s * 1.8, 4.1), (x + s * 2.5, 4.6)], fc=DB); poly(ax, [(x + s * 2.5, 1.2), (x + s * 2.0, 1.2), (x + s * 1.9, 2.2), (x + s * 1.35, 3.0), (x + s * 1.6, 3.2), (x + s * 2.1, 2.7), (x + s * 2.4, 2.3)], fc=LT, lw=1.3); wire(ax, [(x + s * 2.35, 2.1), (x + s * 3.0, 2.5), (x + s * 2.9, 3.2), (x + s * 2.4, 3.6)], DB, 5, z=1.8); wire(ax, [(x + s * .5, 1.5), (x + s * 1.0, 1.9), (x + s * .9, 2.5)], DB, 4, z=1.8)
    blob(ax, [(x - .35, 3.2), (x + .35, 3.2), (x + .3, 4.6), (x, 4.9), (x - .3, 4.6)], fc="#F0A6A6", z=3); blob(ax, [(x - .55, .7), (x + .55, .7), (x + .55, 1.7), (x + .35, 2.5), (x + .1, 1.9), (x - .1, 1.9), (x - .35, 2.5), (x - .55, 1.7)], fc=LT)
    for s, t, q in (("LABRUM: upper lip", (x + .6, 6.0), (14.8, 6.35)), ("MANDIBLE: true jaw,\ncuts and crushes", (x + 2.4, 4.9), (16.0, 5.1)), ("HYPOPHARYNX:\ntongue", (x - .2, 4.0), (10.6, 4.0)), ("MAXILLA: holds\nfood, cleans\nantennae", (x + 2.5, 2.2), (16.3, 2.6)), ("LABIUM: lower lip", (x - .4, 1.1), (11.0, .5))): lab(ax, s, t, q, ha="right" if q[0] < 12 else None)
    ax.set_xlim(.2, 19.8); ax.set_ylim(.0, 6.8); T(ax, 3.4, .3, "HEAD (front view)", RED, 11.5); T(ax, 13.0, .15, "MOUTH PARTS", RED, 11.5); return save(fig, p)


def legf(p):
    fig, ax = canvas(8, None, (0, 16), (0, 4.6)); tube(ax, [(1.0, 3.4), (2.6, 2.7)], 1.0, fc=BR, taper=(1.2, .7)); ell(ax, (3.0, 2.5), .7, .6, -20, fc=OR_, z=4); tube(ax, [(3.2, 2.6), (6.6, 3.7)], .75, fc=BR, taper=(.9, .5)); tube(ax, [(6.6, 3.7), (10.4, 2.2)], .38, fc=LT, taper=(.45, .3)); [L(ax, (6.9 + .5 * k, 3.6 - .2 * k), (7.1 + .5 * k, 3.95 - .2 * k), lw=1.4) for k in range(7)]
    [tube(ax, [(10.5 + .62 * k, 2.15 - .14 * k), (11.05 + .62 * k, 2.03 - .14 * k)], .24, fc=OR_, lw=1.2) for k in range(5)]; [wire(ax, [(13.6, 1.45), (14.0, 1.45 + s * .1), (14.2, 1.3 + s * .3)], INK, 2.4) for s in (-1, 1)]; ell(ax, (13.75, 1.42), .3, .22, 0, fc="white", z=6)
    for s, t, q in (("COXA", (1.6, 3.1), (1.7, 1.5)), ("TROCHANTER", (3.0, 2.4), (4.0, 1.2)), ("FEMUR", (5.0, 3.2), (4.9, 4.4)), ("TIBIA (spines)", (8.6, 2.9), (9.6, 4.2)), ("TARSUS: 5 tarsomeres", (11.8, 1.9), (12.6, 3.3)), ("claws", (14.1, 1.6), (14.7, 2.4)), ("arolium: soft pad", (13.75, 1.4), (13.2, .5))): lab(ax, s, t, q, ha="center")
    return save(fig, p)


def digest(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 9.4)); x = 3.6
    ell(ax, (x, 8.9), .9, .6, 0, fc="#F0C6C6"); tube(ax, [(x, 8.7), (x, 7.4)], .3, fc="#F6C9C9", taper=(.42, .28)); blob(ax, [(x - .15, 7.5), (x + .15, 7.5), (x + .75, 6.4), (x + .8, 5.6), (x + .25, 5.05), (x - .25, 5.05), (x - .8, 5.6), (x - .75, 6.4)], fc="#F2A9A9"); blob(ax, [(x - .35, 5.05), (x + .35, 5.05), (x + .42, 4.7), (x + .2, 4.35), (x - .2, 4.35), (x - .42, 4.7)], fc="#C0605F", z=4)
    for a in (-75, -45, -20, 20, 45, 75): b = (x + .18 * np.sign(a), 4.3); tube(ax, [b, (b[0] + 1.1 * np.sin(np.radians(a)), b[1] + .15 - .75 * abs(np.cos(np.radians(a))) * (.4 if abs(a) > 50 else .9))], .17, fc="#F7E08A", lw=1, z=2.5)
    tube(ax, [(x, 4.35), (x, 2.6)], .5, fc="#F5D7A0", z=3)
    for a in np.linspace(-85, 85, 15): wire(ax, [(x + .22 * np.sign(a), 2.55), (x + 1.2 * np.sin(np.radians(a)), 2.55 + .35 * np.cos(np.radians(a * 3))), (x + 1.9 * np.sin(np.radians(a)), 2.4 + .55 * np.cos(np.radians(a * 5)))], "#D9A400", 1.2, z=2)
    tube(ax, [(x, 2.6), (x, 2.05)], .36, fc="#CDE6B8", z=4); tube(ax, [(x, 2.05), (x + .9, 1.7), (x + 1.0, 1.1), (x + .1, 1.0)], .48, fc="#B7D99C", z=3.5); blob(ax, [(x + .1, 1.25), (x + .1, .8), (x - .5, .45), (x - .9, .35), (x - .95, .6), (x - .5, 1.15)], fc="#8FC46B", z=4)
    for s, t, q in (("pharynx", (x, 8.4), (5.5, 9.0)), ("oesophagus", (x + .1, 7.8), (5.5, 8.2)), ("CROP: stores food", (x + .6, 6.2), (5.5, 6.6)), ("GIZZARD: 6 teeth, grinds", (x + .3, 4.75), (5.5, 5.5)), ("6–8 HEPATIC CAECA", (x + .95, 4.2), (5.5, 4.65)), ("MESENTERON (stomach):\ndigests, absorbs", (x + .2, 3.4), (5.5, 3.6)), ("100–150 MALPIGHIAN TUBULES", (x + 1.6, 2.6), (5.7, 2.6)), ("ileum", (x + .1, 2.2), (5.7, 1.95)), ("colon", (x + 1.0, 1.4), (5.7, 1.3)), ("rectum: reabsorbs water", (x - .3, .8), (5.7, .6))): lab(ax, s, t, q)
    for a, b, s, c in ((9.0, 4.4, "FOREGUT", RED), (4.3, 2.6, "MIDGUT", "#B8860B"), (2.5, .4, "HINDGUT", GREEN)): L(ax, (1.1, a), (1.1, b), c=c, lw=3); ax.text(.65, (a + b) / 2, s, rotation=90, ha="center", va="center", fontsize=10.5, color=c, fontweight="bold")
    c = (15.2, 7.2); circ(ax, c, 1.75, fc="#E99A9A"); [circ(ax, c, r, fc="none", lw=.8, ec="#A84444") for r in (1.65, 1.55, 1.45)]; q = [pt(c, 1.25 if k % 2 == 0 else .72, 30 * k) for k in range(12)]; poly(ax, q, fc="white", lw=1.2, z=4); [poly(ax, [pt(c, 1.28, 30 + 60 * k - 13), pt(c, .3, 30 + 60 * k), pt(c, 1.28, 30 + 60 * k + 13)], fc=DB, z=5, lw=1) for k in range(6)]; lab(ax, "6 chitinous\nteeth", pt(c, .7, 30), (17.4, 8.7), ha="center"); lab(ax, "circular\nmuscle", pt(c, 1.55, -30), (17.9, 6.0), ha="center"); T(ax, 14.9, 5.0, "T.S. OF GIZZARD", RED, 11)
    x = 15.0; rs = np.random.RandomState(2)
    for s in (-1, 1): [circ(ax, (x + s * (1.35 + rs.uniform(-.75, .75)), 2.0 + rs.uniform(-.6, .6)), .2, fc="#F6E7C6", lw=.9, z=3) for _ in range(20)]; wire(ax, [(x + s * 1.2, 2.1), (x + s * .5, 2.5), (x, 2.9)], BLUE, 2, z=5); ell(ax, (x + s * 2.55, 1.7), .55, 1.5, s * 12, fc="#DDF0FA", z=2.5); wire(ax, [(x + s * 2.5, 2.4), (x + s * 1.4, 3.1), (x, 3.3)], "#7FA8C9", 2, z=5)
    tube(ax, [(x, 2.85), (x, 4.0)], .2, fc="#BFD8F0", z=6); lab(ax, "gland lobes", (x - 1.5, 1.7), (12.6, .95), ha="center"); lab(ax, "reservoir", (x + 2.55, 1.5), (17.9, .8), ha="center"); lab(ax, "common duct opens at\nbase of hypopharynx", (x, 3.8), (12.2, 3.9), ha="center"); T(ax, 15.2, .1, "SALIVARY GLANDS", RED, 11); T(ax, 3.6, -.1, "ALIMENTARY CANAL", RED, 11)
    ax.set_ylim(-.35, 9.4); return save(fig, p)


def circ_(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7)); x = 3.4; blob(ax, [(x - .8, 6.5), (x + .8, 6.5), (x + 1.35, 5.2), (x + 1.45, 3.2), (x + 1.0, 1.3), (x, .6), (x - 1.0, 1.3), (x - 1.45, 3.2), (x - 1.35, 5.2)], fc="#F6E1C8")
    for k in range(13): y = .95 + .37 * k; ell(ax, (x, y + .15), .46, .4, 0, fc="#E57373", z=4, lw=1.1); (k < 12) and [poly(ax, [(x + s * .24, y + .3), (x + s * .24, y), (x + s * (1.15 if 1 < k < 11 else .75), y + .15)], fc="#F2C2A2", lw=.7, z=3) for s in (-1, 1)]
    tube(ax, [(x, 5.75), (x, 6.9)], .2, fc="#E57373", z=4); lab(ax, "anterior aorta", (x + .05, 6.5), (4.7, 7.0)); lab(ax, "13-chambered heart", (x + .15, 4.4), (5.4, 5.2)); lab(ax, "alary muscles\n(12 pairs)", (x + .8, 3.3), (5.4, 3.7)); lab(ax, "ostia: valves let\nblood enter only", (x + .22, 2.2), (5.4, 2.2)); V(ax, (1.2, 1.2), (1.2, 6.2), RED, 2.4); ax.text(.75, 3.7, "blood flows forward", rotation=90, fontsize=10, color=RED, ha="center", va="center"); T(ax, 3.4, .15, "DORSAL VESSEL", RED, 11.5)
    c = (13.0, 3.6); ell(ax, c, 6.6, 5.2, 0, fc="#FFF3EC", lw=2.4); t = np.linspace(-1, 1, 30); ax.plot(c[0] + 3.05 * t, c[1] + 1.0 + .35 * (1 - t ** 2), color=DB, lw=2.2, zorder=4); ax.plot(c[0] + 2.7 * t, c[1] - 1.5 - .1 * (1 - t ** 2), color=DB, lw=2.2, zorder=4)
    ell(ax, (c[0], c[1] + 1.95), .9, .7, 0, fc="#E57373", z=5); circ(ax, (c[0], c[1] - .1), .75, fc="#CDE6B8", z=5); T(ax, c[0], c[1] - .1, "gut", INK, 10.5); [ell(ax, (c[0] + s * 1.6, c[1] + d), .8, .5, 20 * s, fc="#FFF3B0", z=5) for s in (-1, 1) for d in (.25, -.65)]; [circ(ax, (c[0] + s * .22, c[1] - 2.0), .22, fc="#BFD8F0", z=5) for s in (-1, 1)]
    for s, t_, q in (("heart", (c[0] + .3, c[1] + 2.0), (15.6, 6.6)), ("PERICARDIAL SINUS", (c[0] - 1.2, c[1] + 1.8), (9.9, 6.3)), ("dorsal diaphragm", (c[0] + 2.4, c[1] + 1.12), (16.6, 5.5)), ("PERIVISCERAL SINUS\n(largest)", (c[0] - 2.6, c[1] - .2), (9.7, 4.3)), ("fat body", (c[0] + 1.7, c[1] - .6), (16.7, 2.8)), ("ventral diaphragm", (c[0] + 1.9, c[1] - 1.53), (16.5, 1.5)), ("PERINEURAL SINUS", (c[0] - 1.0, c[1] - 2.1), (10.0, .8)), ("double nerve cord", (c[0] + .25, c[1] - 2.05), (15.0, .65))): lab(ax, s, t_, q, ha="right" if q[0] < 10.3 and "PERIV" in s else None)
    T(ax, 13.0, .1, "T.S. OF BODY: THREE SINUSES", RED, 11.5); ax.set_xlim(.3, 18.9); ax.set_ylim(-.2, 7.3); return save(fig, p)


def trach(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.4)); poly(ax, [(.8, .6), (1.5, .6), (1.5, 2.3), (.8, 2.3)], fc=BR); poly(ax, [(.8, 3.1), (1.5, 3.1), (1.5, 4.9), (.8, 4.9)], fc=BR); [L(ax, (1.0, h), (1.35, h + s * .15), lw=1.4, z=6) for h, s in ((2.4, 1), (2.6, 1), (2.85, 1))]; tube(ax, [(1.5, 2.7), (6.5, 2.7)], .8, fc="#DDF0FA", z=3); [ax.plot([1.7 + .24 * k, 1.85 + .24 * k], [2.32, 3.08], color="#4A6FB5", lw=1.6, zorder=5) for k in range(20)]
    for a, b in (((6.4, 2.85), (9.0, 4.1)), ((6.4, 2.7), (9.3, 2.7)), ((6.4, 2.55), (9.0, 1.3))): tube(ax, [a, b], .36, fc="#DDF0FA", z=2.8, taper=(.45, .3)); d = np.array(b) - np.array(a); [L(ax, tuple(np.array(a) + d * t + (0, .14)), tuple(np.array(a) + d * t + (.05, -.14)), c="#4A6FB5", lw=1.1, z=5) for t in np.linspace(.2, .92, 9)]
    circ(ax, (9.6, 2.7), .42, fc="#C9A7DA", z=4); [wire(ax, [(9.8, 2.7), (11.4, 2.7 + d * .6), (13.6, 2.7 + d)], "#4A90C2", 3, z=3) for d in (-1.5, -.5, .5, 1.5)]
    for d in (-1.5, -.5, .5, 1.5): tube(ax, [(12.9, 2.7 + d * .92), (13.8, 2.7 + d)], .1, fc=BLUE, z=6, lw=.4); rect(ax, 13.9, 2.7 + d - .32, 3.2, .64, fc="#F2A9A9", lw=1.2); [L(ax, (14.1 + .3 * k, 2.7 + d - .3), (14.1 + .3 * k, 2.7 + d + .3), c="#B25555", lw=1) for k in range(10)]
    for s, t, q in (("spiracle", (1.4, 2.65), (2.2, 4.7)), ("body wall", (1.15, .9), (2.6, .6)), ("trachea: spiral chitin\nkeeps it open", (4.4, 2.9), (5.2, 4.6)), ("smaller tracheae", (8.0, 1.8), (6.4, .7)), ("tracheole cell", (9.6, 2.5), (9.8, .8)), ("tracheole:\nno chitin", (11.4, 3.4), (11.1, 4.7)), ("fluid at the tip:\ngases dissolve", (13.3, 1.27), (12.0, .5)), ("muscle", (15.5, 4.3), (15.6, 5.0))): lab(ax, s, t, q, ha="center")
    V(ax, (.0, 2.7), (.75, 2.7), BLUE, 2.4); T(ax, .3, 3.15, "O₂ in", BLUE, 10.5); ax.set_xlim(-.4, 17.6); ax.set_ylim(.1, 5.5); return save(fig, p)


def malp(p):
    fig, ax = canvas(8.4, None, (0, 16.8), (0, 4.6)); y = 2.6; tube(ax, [(1.0, y), (10.6, y)], 1.7, fc="#FBE7A8", z=2)
    for s in (-1, 1): [(poly(ax, [(1.6 + 1.1 * k, y + s * .85), (2.66 + 1.1 * k, y + s * .85), (2.66 + 1.1 * k, y + s * .32), (1.6 + 1.1 * k, y + s * .32)], fc="#F6C9C9" if k < 4 else "#CDE6B8", lw=1.1, z=3), ell(ax, (2.1 + 1.1 * k, y + s * .6), .32, .24, 0, fc="#7A4B9A", z=5), [L(ax, (1.7 + 1.1 * k + .12 * j, y + s * .32), (1.7 + 1.1 * k + .12 * j, y + s * .2), lw=.9, z=5) for j in range(8)]) for k in range(8)]
    V(ax, (3.0, y), (10.2, y), BLUE, 2.4, z=7); [V(ax, (2.2 + 1.1 * k, 4.2), (2.2 + 1.1 * k, 3.55), RED, 2) for k in range(4)]; [V(ax, (6.6 + 1.1 * k, 3.4), (6.6 + 1.1 * k, 4.1), GREEN, 2) for k in range(4)]; T(ax, 3.8, 4.45, "water, salts, waste enter", RED, 10.5); T(ax, 8.4, 4.45, "useful water, salts go back", GREEN, 10.5) ; tube(ax, [(12.4, 4.4), (12.4, .6)], 1.4, fc="#CDE6B8", z=1.5); T(ax, 12.4, 3.6, "ILEUM", INK, 11); [circ(ax, (12.2 + .2 * (k % 2), 2.3 - .32 * k), .1, fc="white", z=6) for k in range(5)]; V(ax, (10.6, y), (12.0, y), BLUE, 2.4, z=7); lab(ax, "uric acid crystals", (12.4, 1.7), (13.6, 1.6)); lab(ax, "microvilli\n(brush border)", (4.6, y - .27), (5.4, .55), ha="center"); T(ax, 2.6, 1.25, "distal: SECRETES", RED, 10.5); T(ax, 8.6, 1.25, "proximal: ABSORBS", GREEN, 10.5); ax.set_ylim(.1, 4.8); return save(fig, p)


def nerve(p):
    fig, ax = canvas(9, None, (0, 18), (0, 8)); x = 5.6; g = lambda y, w, h: ell(ax, (x, y), w, h, 0, fc="#F4C24B", z=5)
    [tube(ax, [(x + s * .5, 7.3), (x + s * .6, 6.7), (x + s * .35, 6.15)], .13, fc="#F4C24B", lw=1) for s in (-1, 1)]; [L(ax, (x + s * .1, 6.0), (x + s * .1, 1.0), c="#8a5a1a", lw=2.4, z=3) for s in (-1, 1)]; ell(ax, (x, 6.75), .42, .5, 0, fc="#F6C9C9", z=6); g(7.35, 1.7, .6); L(ax, (x, 7.05), (x, 7.65), lw=1.2, z=6); g(6.1, .95, .45)
    ys = (5.35, 4.65, 3.95, 3.3, 2.85, 2.4, 1.95, 1.5, 1.0)
    for k, y in enumerate(ys): g(y, .75 if k < 3 else .48 if k < 8 else .7, .4 if k < 3 else .26 if k < 8 else .42); [wire(ax, [(x + s * .3, y), (x + s * 1.2, y - .1), (x + s * (2.0 if k < 3 else 1.6), y - .3)], "#8a5a1a", 1.4, z=2) for s in (-1, 1)]
    [wire(ax, [(x + s * .8, 7.4), (x + s * 1.5, 7.7 - d), (x + s * 2.0, 7.8 - 1.4 * d)], "#8a5a1a", 1.6, z=2) for s in (-1, 1) for d in (0, .35)]; [wire(ax, [(x + s * .4, 6.05), (x + s * 1.1, 5.95 - d), (x + s * 1.5, 5.9 - 1.6 * d)], "#8a5a1a", 1.4, z=2) for s in (-1, 1) for d in (0, .15)]
    for s, t, q in (("BRAIN = supra-oesophageal\nganglion: antennae, eyes", (x + .7, 7.35), (8.4, 7.5)), ("circum-oesophageal connective", (x + .6, 6.7), (8.4, 6.6)), ("SUB-OESOPHAGEAL ganglion:\nmouth parts", (x + .4, 6.05), (8.4, 5.7)), ("3 THORACIC ganglia: legs, wings", (x + .3, 4.65), (8.4, 4.6)), ("double ventral nerve cord", (x + .1, 3.6), (8.4, 3.6)), ("6 ABDOMINAL ganglia", (x + .2, 2.4), (8.4, 2.5)), ("6th is the largest (in 7th segment)", (x + .3, 1.0), (8.4, 1.2)), ("oesophagus", (x - .15, 6.75), (2.7, 6.7)), ("NERVE RING", (x - .75, 7.2), (2.4, 7.4))): lab(ax, s, t, q)
    ax.set_xlim(.6, 15.4); ax.set_ylim(.5, 8.1); return save(fig, p)


def eye(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 4.9)); c = (2.4, .3)
    for a in np.linspace(35, 145, 12): q0, q1 = pt(c, 1.3, a), pt(c, 3.6, a); u = 4.4; poly(ax, [pt(c, 3.6, a - u), pt(c, 3.85, a), pt(c, 3.6, a + u), pt(c, 1.3, a + u * .9), pt(c, 1.3, a - u * .9)], fc="#DDF0FA", lw=1, z=3); L(ax, q1, q0, c=DB, lw=2, z=4)
    T(ax, 2.4, .45, "COMPOUND EYE:\nabout 2000 ommatidia", RED, 10.5); x = 7.4; poly(ax, [(x - .6, 4.0), (x, 4.35), (x + .6, 4.0), (x + .3, 1.1), (x - .3, 1.1)], fc="#EEF7FC"); poly(ax, [(x - .55, 3.8), (x + .55, 3.8), (x + .12, 2.9), (x - .12, 2.9)], fc="#BFE3EE", lw=1, z=4); rect(ax, x - .1, 1.2, .2, 1.7, fc="#F2A9A9", lw=1, z=4); [[circ(ax, (x + s * (.42 - .025 * k), 3.0 - .22 * k), .07, fc=INK, z=5) for k in range(8)] for s in (-1, 1)]; wire(ax, [(x, 1.2), (x, .5)], "#8a5a1a", 2.4)
    for s, t, q in (("cornea (hexagonal facet)", (x + .2, 4.15), (8.9, 4.5)), ("crystalline cone", (x + .2, 3.5), (8.9, 3.7)), ("pigment cell", (x + .35, 2.55), (8.9, 2.8)), ("rhabdome", (x + .05, 1.9), (8.9, 1.9)), ("nerve fibre", (x, .7), (8.9, .9))): lab(ax, s, t, q)
    T(ax, 7.4, .05, "ONE OMMATIDIUM", RED, 10.5); x0 = 13.0; pic = [(1, 3), (2, 3), (3, 3), (1, 2), (3, 2), (1, 1), (2, 1), (3, 1), (2, 4), (0, 2), (4, 2)]; [poly(ax, [pt((x0 + .72 * i + (.36 if j % 2 else 0), 1.2 + .62 * j), .4, 30 + 60 * k) for k in range(6)], fc=GREEN if (i, j) in pic else "#EAF4E4", lw=.8) for i in range(5) for j in range(6)]; T(ax, 14.7, .2, "MOSAIC IMAGE: many small dots,\nsees movement well, not detail", RED, 10); ax.set_ylim(-.2, 4.9); ax.set_xlim(-1.2, 17.2); return save(fig, p)


def male(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7)); x = 4.2; blob(ax, [(x - 2.0, 6.6), (x + 2.0, 6.6), (x + 2.2, 4.4), (x + 1.5, 2.0), (x + .7, .9), (x - .7, .9), (x - 1.5, 2.0), (x - 2.2, 4.4)], fc="#FBEBDD")
    for s in (-1, 1): [circ(ax, (x + s * (1.45 + .12 * (k % 2)), 6.1 - .2 * k), .16, fc="white", z=4, lw=1) for k in range(9)]; wire(ax, [(x + s * 1.5, 4.4), (x + s * 1.3, 3.3), (x + s * .7, 2.7), (x + s * .15, 3.0)], BLUE, 2.4, z=4); poly(ax, [(x + s * .8, 1.0), (x + s * 1.4, .35), (x + s * 1.05, 1.15)], fc=DB, lw=1); L(ax, (x + s * .3, .9), (x + s * .4, .3), lw=3)
    [tube(ax, [(x, 3.3), pt((x, 3.3), .7, a), pt((x, 3.3), 1.0 if a % 40 else 1.25, a + 8)], .1, fc="#E8B27A", lw=.8, z=5) for a in range(-10, 200, 14)]; [circ(ax, (x + dx, 2.85 + dy), .11, fc="#F2A9A9", z=6, lw=.7) for dx, dy in ((-.15, 0), (.1, .05), (-.02, -.15), (.2, -.12), (-.22, -.16))]; tube(ax, [(x, 2.9), (x, 1.5)], .26, fc="#F2A9A9", z=5); tube(ax, [(x + .35, 2.2), (x + .5, 1.5)], .3, fc="#CDE6B8", z=4); [blob(ax, q, fc=DB, z=5) for q in ([(x - .6, 1.6), (x - .2, 1.4), (x - .3, .95), (x - .75, 1.2)], [(x + .6, 1.6), (x + .2, 1.4), (x + .3, .95), (x + .75, 1.2)], [(x - .15, 1.4), (x + .15, 1.4), (x + .1, 1.0), (x - .1, 1.0)])]
    for s, t, q in (("testis (4th–6th segment)", (x + 1.6, 5.5), (7.0, 6.2)), ("vas deferens", (x + 1.35, 3.5), (7.0, 4.6)), ("MUSHROOM GLAND\n(6th–7th segment)", (x + .8, 3.9), (7.0, 5.4)), ("seminal vesicle", (x + .18, 2.8), (7.0, 3.6)), ("ejaculatory duct", (x + .1, 1.9), (7.0, 2.8)), ("phallic gland", (x + .45, 1.9), (7.0, 2.1)), ("phallomeres", (x + .5, 1.3), (7.0, 1.4)), ("anal cercus", (x + 1.2, .6), (7.0, .7)), ("anal style", (x - .38, .4), (2.2, .5))): lab(ax, s, t, q)
    x = 13.6; blob(ax, [(x - 2.0, 6.6), (x + 2.0, 6.6), (x + 2.2, 4.4), (x + 1.6, 2.0), (x + .7, .9), (x - .7, .9), (x - 1.6, 2.0), (x - 2.2, 4.4)], fc="#FBEBDD")
    for s in (-1, 1):
        for k in range(4): pts = [(x + s * .75, 3.3), (x + s * (.7 + .33 * k), 4.6), (x + s * (.55 + .12 * k), 6.2)]; q = spl(pts, closed=False, n=60); [ell(ax, tuple(q[int(59 * t)]), .3 * (1.15 - t), .3 * (1.1 - t) + .05, 0, fc="#F4C24B", z=4, lw=.8) for t in np.linspace(.12, .98, 9)]
        tube(ax, [(x + s * .75, 3.4), (x + s * .5, 2.8), (x, 2.4)], .26, fc="#F2A9A9", z=5); wire(ax, [(x + s * .2, 1.6), (x + s * .9, 2.0), (x + s * 1.3, 2.5), (x + s * 1.1, 2.9), (x + s * 1.5, 3.1)], TEAL, 2.4, z=4); poly(ax, [(x + s * .7, 1.0), (x + s * 1.3, .35), (x + s * .95, 1.15)], fc=DB, lw=1)
    tube(ax, [(x, 2.45), (x, 1.75)], .34, fc="#F2A9A9", z=5.5); blob(ax, [(x - .55, 1.8), (x + .55, 1.8), (x + .5, 1.0), (x, .8), (x - .5, 1.0)], fc="#E8B27A", z=5); ell(ax, (x + .1, 2.95), .3, .5, 0, fc="#BFD8F0", z=6); wire(ax, [(x + .1, 2.7), (x + .28, 2.2), (x + .2, 1.6)], BLUE, 1.6, z=6)
    for s, t, q in (("ovary: 8 ovarioles\n(2nd–6th segment)", (x + 1.3, 5.0), (16.5, 5.9)), ("lateral oviduct", (x + .6, 3.0), (16.5, 4.5)), ("spermatheca", (x + .15, 3.0), (16.5, 3.7)), ("collaterial gland", (x + 1.2, 2.7), (16.5, 2.9)), ("common oviduct\n(vagina)", (x + .1, 2.1), (16.5, 2.1)), ("genital chamber", (x + .4, 1.3), (16.5, 1.2))): lab(ax, s, t, q)
    T(ax, 4.2, -.1, "MALE", RED, 12); T(ax, 13.6, -.1, "FEMALE", RED, 12); ax.set_xlim(.6, 19.3); ax.set_ylim(-.35, 6.9); return save(fig, p)


def life(p):
    fig, ax = canvas(9, None, (0, 18), (0, 4.4)); poly(ax, [(.8, 1.4), (3.4, 1.4), (3.4, 2.9), (3.2, 3.1), (1.0, 3.1), (.8, 2.9)], fc=DB); [L(ax, (1.0 + .32 * k, 2.9), (1.0 + .32 * k, 1.5), c=OR_, lw=1.2, z=4) for k in range(8)]; V(ax, (3.8, 2.3), (5.0, 2.3), BLUE, 2.4); T(ax, 4.4, 3.4, "32–58\ndays", BLUE, 10)
    def bug(x, y, s, wing): [wire(ax, [(x + k * .1 * s, y + .8 * s), (x + k * .45 * s, y + 1.3 * s), (x + k * .8 * s, y + 1.35 * s)], DB, 1.2) for k in (-1, 1)]; [L(ax, (x + k * .2 * s, y + h * s), (x + k * .85 * s, y + (h * 1.7 - .1) * s), c=DB, lw=1.6, z=1.5) for k in (-1, 1) for h in (.3, 0, -.25)]; ell(ax, (x, y - .2 * s), .75 * s, 1.5 * s, 0, fc=LT, z=2); [L(ax, (x - .33 * s, y - (.1 + .16 * k) * s), (x + .33 * s, y - (.1 + .16 * k) * s), c=DB, lw=.8, z=3) for k in range(5)]; ell(ax, (x, y + .75 * s), .38 * s, .32 * s, 0, fc=BR, z=3); ell(ax, (x, y + .48 * s), .72 * s, .38 * s, 0, fc=OR_, z=4); wing and [ell(ax, (x + k * .2 * s, y - .3 * s), .46 * s, 1.5 * s, k * 4, fc=BR, z=5) for k in (-1, 1)]
    bug(6.0, 2.2, .75, 0); V(ax, (6.9, 2.3), (7.6, 2.3), BLUE, 2.2); bug(8.7, 2.3, 1.05, 0); V(ax, (9.8, 2.3), (10.5, 2.3), BLUE, 2.2); bug(11.8, 2.3, 1.3, 0); [ell(ax, (11.8 + k * .35, 2.45), .3, .5, 0, fc=BR, z=6) for k in (-1, 1)]; V(ax, (13.2, 2.3), (14.0, 2.3), BLUE, 2.4); bug(15.5, 2.3, 1.5, 1); lab(ax, "wing pad", (12.15, 2.4), (13.2, 3.9), ha="center"); lab(ax, "wings", (15.8, 1.7), (17.2, 1.2), ha="center")
    [T(ax, x, .45, s, RED, 10.5) for x, s in ((2.1, "OOTHECA"), (8.7, "NYMPHS: about 13 moults"), (15.5, "ADULT"))]; T(ax, 2.1, .02, "14–16 eggs, 8 mm", "#333", 10, b=False); T(ax, 8.7, .02, "wingless, sexually immature", "#333", 10, b=False); ax.set_ylim(-.3, 4.6); return save(fig, p)


def mouths(p):
    fig, ax = canvas(9, None, (0, 18), (0, 4.6)); H = lambda x, y=3.3: (circ(ax, (x, y), .6, fc=LT, z=3), [ell(ax, (x + s * .48, y + .1), .34, .6, 0, fc="#8B2E2E", z=4) for s in (-1, 1)], [wire(ax, [(x + s * .2, y + .5), (x + s * .5, y + 1.0), (x + s * 1.0, y + 1.1)], DB, 1.6) for s in (-1, 1)])
    x = 1.9; H(x); t = np.linspace(0, 4.2 * np.pi, 120); r = .52 - .035 * t; ax.plot(x + .02 + r * np.sin(t), 2.1 + r * np.cos(t) + .05, color=DB, lw=2.4, zorder=5)
    x = 5.5; H(x); tube(ax, [(x, 2.75), (x, 1.9)], .3, fc=OR_); blob(ax, [(x - .75, 1.55), (x - .3, 1.95), (x + .3, 1.95), (x + .75, 1.55), (x, 1.4)], fc="#F0A6A6", z=4); [L(ax, (x + .15 * k, 1.85), (x + .2 * k, 1.5), lw=.9, z=5) for k in range(-3, 4)]
    x = 9.1; H(x); [L(ax, (x + .07 * k, 2.8), (x + .02 * k, 1.2), c=DB, lw=1.4, z=5) for k in range(-2, 3)]; L(ax, (x, 1.3), (x, 1.0), lw=1.4)
    x = 12.7; H(x); [poly(ax, [(x + s * .1, 2.8), (x + s * .65, 2.4), (x + s * .5, 1.8), (x + s * .15, 1.9), (x + s * .3, 2.2)], fc=DB, z=5, lw=1) for s in (-1, 1)]
    x = 16.3; H(x); [poly(ax, [(x + s * .3, 2.8), (x + s * .6, 2.4), (x + s * .35, 2.1), (x + s * .3, 2.4)], fc=DB, z=5, lw=1) for s in (-1, 1)]; tube(ax, [(x, 2.8), (x, 1.2)], .16, fc="#F0A6A6", z=5); circ(ax, (x, 1.12), .11, fc="#F0A6A6", z=6)
    [(T(ax, a, .65, s.replace(", ", ",\n"), RED, 10), T(ax, a, .0, u, "#333", 10, b=False)) for a, s, u in ((1.9, "SIPHONING", "butterfly"), (5.5, "SPONGING", "housefly"), (9.1, "PIERCING, SUCKING", "mosquito, bed bug"), (12.7, "CHEWING, BITING", "cockroach, mantis"), (16.3, "CHEWING, LAPPING", "honey bee"))]; ax.set_ylim(-.3, 4.7); return save(fig, p)


def frog(p):
    fig, ax = canvas(9, None, (0, 18), (0, 6.8))
    for x, sex in ((4.0, "m"), (13.2, "f")):
        for s in (-1, 1):
            blob(ax, [(x + s * .5, 4.6), (x + s * .95, 4.2), (x + s * .95, 2.9), (x + s * .6, 2.5), (x + s * .4, 3.2)], fc="#B5543F", z=4)
            if sex == "m": ell(ax, (x + s * .65, 4.9), .5, 1.0, 0, fc="#FFF3B0", z=5); [wire(ax, [(x + s * .68, 4.5 - .05 * k), (x + s * (.72 + .07 * k), 4.0), (x + s * .75, 3.75)], BLUE, 1.2, z=6) for k in range(3)]; tube(ax, [(x + s * .9, 3.2), (x + s * .85, 2.2), (x + s * .2, 1.4)], .15, fc="#BFD8F0", z=3.5)
            else: rs = np.random.RandomState(3); [circ(ax, (x + s * (1.25 + rs.uniform(-.35, .35)), 4.4 + rs.uniform(-.7, .7)), .13, fc=INK if k % 2 else "#EEE", z=5, lw=.6) for k in range(26)]; q = [(x + s * .7, 6.2), (x + s * 2.0, 5.8), (x + s * 1.7, 5.1), (x + s * 2.3, 4.6), (x + s * 1.8, 4.0), (x + s * 2.3, 3.4), (x + s * 1.6, 2.8), (x + s * .9, 1.9), (x + s * .25, 1.35)]; wire(ax, q, "#C96A8B", 5, z=3); tube(ax, [(x + s * .9, 3.2), (x + s * .6, 2.2), (x + s * .15, 1.6)], .12, fc="#BFD8F0", z=3.5)
            [blob(ax, [(x + s * .5, 5.3), pt((x + s * .6, 5.4), .9, a - 10), pt((x + s * .6, 5.4), 1.15, a), pt((x + s * .6, 5.4), .9, a + 10)], fc="#F4C24B", z=3, lw=.9) for a in ((70, 95, 120) if s > 0 else (60, 85, 110))]
        blob(ax, [(x - .4, 1.6), (x + .4, 1.6), (x + .3, .8), (x, .6), (x - .3, .8)], fc="#E8B27A", z=5); blob(ax, [(x, 1.1), (x + .7, 1.5), (x + 1.3, 1.2), (x + 1.1, .7), (x + .4, .7)], fc="#FFF6D0", z=4)
    for s, t, q in (("fat body", (4.7, 6.1), (6.8, 6.4)), ("testis", (4.7, 5.0), (6.8, 5.5)), ("vasa efferentia\n(10–12)", (4.8, 4.05), (6.8, 4.6)), ("kidney", (4.8, 3.3), (6.8, 3.6)), ("urinogenital duct", (4.85, 2.2), (6.8, 2.6)), ("urinary bladder", (5.1, 1.1), (6.8, 1.5)), ("cloaca", (3.8, 1.2), (2.0, 1.3)), ("ovary", (14.6, 4.6), (16.4, 6.0)), ("oviduct", (15.4, 4.6), (16.9, 4.8)), ("kidney", (14.0, 3.3), (16.4, 3.2)), ("ureter (separate)", (13.8, 2.2), (15.9, 2.1)), ("cloaca", (13.0, 1.1), (11.2, 1.2))): lab(ax, s, t, q)
    T(ax, 4.0, .15, "MALE: urinogenital duct is common", RED, 11); T(ax, 13.4, .15, "FEMALE: ureter and oviduct open separately", RED, 11); ax.set_xlim(.8, 18.6); ax.set_ylim(-.1, 7); return save(fig, p)


ALL = dict(views=views, headm=headm, legf=legf, digest=digest, circ_=circ_, trach=trach, malp=malp, nerve=nerve, eye=eye, male=male, life=life, mouths=mouths, frog=frog)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
