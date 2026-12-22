"""Figures: Biology XI Ch 9 Morphology of Flowering Plants"""
from bf import *
RT, ST, GR = "#E9D3A6", "#8FC46B", "#6FA24C"; CO, SEP, YL = "#E88BAF", "#8FC46B", "#F4C24B"


def rootlets(ax, x, y0, y1, w0, n=7, l=.5, c="#9C7A45", seed=1):
    rs = np.random.RandomState(seed)
    for k in range(n):
        y = y0 + (y1 - y0) * k / max(n - 1, 1); s = 1 if k % 2 else -1; w = w0(y) if callable(w0) else w0; d = l * rs.uniform(.6, 1.1); wire(ax, [(x + s * w, y), (x + s * (w + d * .5), y - .05), (x + s * (w + d), y - .22)], c, 1.1, z=2)


def tuft(ax, x, y, n=5, l=1.0, w=.36, c="#8FC46B", sp=130):
    for a in np.linspace(90 - sp / 2, 90 + sp / 2, n): leaf(ax, (x, y), a, l, w, fc=c, veins=2, lw=.9)


def rootsys(p):
    fig, ax = canvas(9, None, (0, 18), (0, 7.2)); x = 2.2
    blob(ax, [(x - .5, 6.8), (x - .48, 3.5), (x - .42, 1.8), (x, .75), (x + .42, 1.8), (x + .48, 3.5), (x + .5, 6.8)], fc="#F6ECD2"); blob(ax, [(x - .46, 1.75), (x, 1.5), (x + .46, 1.75), (x + .3, .95), (x, .6), (x - .3, .95)], fc="#C79A66", z=5); pack(ax, lambda a, b: abs(a - x) < .34 and 1.55 < b < 2.15, (x - .5, x + .5, 1.5, 2.2), .17, fc="#E8A0A0", ec=XE if False else "#8A3B3B", lw=.6, rnd=False, shrink=1, z=4)
    for y in np.arange(3.6, 5.1, .16): [wire(ax, [(x + s * .48, y), (x + s * .95, y + .05), (x + s * (1.3 + .15 * ((y * 7) % 1)), y - .04)], "#A68A55", .9, z=2) for s in (-1, 1)]
    [L(ax, (x - .47, y), (x + .47, y), c=GREY, lw=.8, ls=":", z=4) for y in (2.25, 3.45, 5.2)]
    for s, y in (("MATURATION: cells take final form;\nlateral roots arise", 6.0), ("ROOT HAIRS: absorb water", 4.4), ("ELONGATION: cells grow longer", 2.85), ("CELL DIVISION: meristem, 1 mm", 1.95), ("ROOT CAP: protects, mucilage", 1.0)): lab(ax, s, (x + .25, y), (4.0, y))
    T(ax, 2.4, .15, "REGIONS OF A ROOT", RED, 11); x = 11.4; L(ax, (9.6, 5.3), (17.8, 5.3), c=BRN, lw=1.6)
    for a, t in ((11.4, 0), (15.8, 1)): tube(ax, [(a, 5.3), (a, 6.9)], .22, fc=ST); [leaf(ax, (a, y), b, 1.1, .42) for y, b in ((5.8, 25), (6.0, 155), (6.5, 35), (6.6, 145))] if not t else [leaf(ax, (a, y), b, 1.7, .3) for y, b in ((5.6, 30), (5.8, 150), (6.4, 40), (6.5, 140))]
    tube(ax, [(x, 5.3), (x + .05, 3.4), (x - .05, 1.2)], .3, fc=RT, taper=(.36, .05)); 
    for y, s in ((4.8, 1), (4.5, -1), (4.0, 1), (3.6, -1), (3.0, 1), (2.6, -1), (2.1, 1)): e = (x + s * (1.4 - (4.8 - y) * .25), y - .55); wire(ax, [(x, y), (x + s * .6, y - .15), e], "#9C7A45", 2, z=2); wire(ax, [(x + s * .7, y - .2), (x + s * .85, y - .6)], "#9C7A45", 1, z=2)
    lab(ax, "primary root\n(from radicle)", (x + .03, 1.6), (12.4, 1.1)); lab(ax, "secondary root", (x + 1.0, 4.45), (12.6, 2.6)); T(ax, 11.2, .15, "TAP ROOT: dicots", RED, 10.5); x = 15.8
    for k, a in enumerate(np.linspace(-68, 68, 13)): e = (x + np.sin(np.radians(a)) * 2.2, 5.3 - np.cos(np.radians(a)) * 3.0); wire(ax, [(x, 5.3), (x + np.sin(np.radians(a)) * 1.2, 5.3 - np.cos(np.radians(a)) * 1.2), (e[0], e[1])], "#9C7A45", 1.6, z=2)
    T(ax, x, .15, "FIBROUS ROOTS: monocots", RED, 10.5); return save(fig, p)


def store(p):
    fig, ax = canvas(10, None, (0, 20.8), (0, 6.2)); Y = 4.6
    def top(x, c="#8FC46B"): tuft(ax, x, Y + .1, 5, 1.3, .34, c, 90)
    x = 1.3; blob(ax, [(x - .75, Y - .2), (x, Y + .12), (x + .75, Y - .2), (x + .5, 3.0), (x + .15, 1.7), (x, 1.0), (x - .15, 1.7), (x - .5, 3.0)], fc="#F08A3C"); rootlets(ax, x, 3.8, 1.8, lambda y: .1 + (y - 1) * .17, 7, .4); top(x)
    x = 3.7; blob(ax, [(x - .2, Y), (x, Y + .1), (x + .2, Y), (x + .6, 3.4), (x + .5, 2.5), (x + .12, 1.5), (x, .9), (x - .12, 1.5), (x - .5, 2.5), (x - .6, 3.4)], fc="#F7D9E0"); rootlets(ax, x, 2.6, 1.4, .3, 5, .4); top(x)
    x = 6.2; blob(ax, [(x - .3, Y), (x, Y + .1), (x + .3, Y), (x + 1.0, 3.6), (x + .7, 2.8), (x + .1, 2.4), (x + .03, 1.6), (x, .9), (x - .03, 1.6), (x - .1, 2.4), (x - .7, 2.8), (x - 1.0, 3.6)], fc="#B5345C"); rootlets(ax, x, 2.2, 1.2, .05, 4, .5); top(x, "#7E9C4B")
    L(ax, (7.6, .4), (7.6, 6), c=GREY, lw=.9, ls=":"); T(ax, 3.7, 5.98, "TAP ROOT STORES", BLUE, 11) if 0 else None
    x = 9.0; tube(ax, [(x - .7, 5.3), (x + .9, 5.4)], .16, fc=ST); leaf(ax, (x - .3, 5.35), 70, .8, .5); leaf(ax, (x + .6, 5.4), 60, .8, .5); blob(ax, [(x + .1, 5.2), (x + .5, 4.2), (x + .75, 3.2), (x + .4, 1.9), (x - .1, 1.2), (x - .25, 2.2), (x - .3, 3.4), (x - .05, 4.4)], fc="#C9727F")
    x = 12.1; tube(ax, [(x, 4.4), (x, 5.9)], .2, fc=ST); [leaf(ax, (x, 5.4), a, .9, .4) for a in (40, 140)]
    for a in (-46, -23, 0, 23, 46): u = np.array([np.sin(np.radians(a)), -np.cos(np.radians(a))]); n = np.array([-u[1], u[0]]); b = np.array([x, 4.4]); blob(ax, [b, b + u * .9 + n * .18, b + u * 1.8 + n * .24, b + u * 2.6, b + u * 1.8 - n * .24, b + u * .9 - n * .18], fc=RT, z=3)
    x = 15.5; tube(ax, [(x, 4.4), (x, 5.9)], .2, fc=ST); [leaf(ax, (x, 5.4), a, .9, .4) for a in (40, 140)]
    for a in (-28, 0, 28):
        for k in range(5): q = (x + np.sin(np.radians(a)) * (.45 + k * .68), 4.4 - np.cos(np.radians(a)) * (.45 + k * .68)); ell(ax, q, .3, .56, a, fc=RT)
    x = 18.9; tube(ax, [(x, 4.4), (x, 5.9)], .2, fc=ST); [leaf(ax, (x, 5.3), a, 1.1, .5) for a in (45, 135)]
    for a in (-34, -11, 11, 34): e = (x + np.sin(np.radians(a)) * 2.6, 4.4 - np.cos(np.radians(a)) * 2.6); tube(ax, [(x, 4.4), ((x + e[0]) / 2 + .05, (4.4 + e[1]) / 2), e], .13, fc=RT, lw=1); ell(ax, e, .5, .85, a, fc=RT, z=4)
    for x, a, b in ((1.3, "CONICAL", "carrot"), (3.7, "FUSIFORM", "radish"), (6.2, "NAPIFORM", "beet"), (9.0, "TUBEROUS", "sweet potato"), (12.1, "FASCICLED", "Dahlia"), (15.5, "BEADED", "Indian spinach"), (18.9, "NODULOSE", "amhaldi")): T(ax, x, .45, a, RED, 10.5); T(ax, x, .02, b, "#333", 10, b=False)
    ax.set_ylim(-.3, 6.7); T(ax, 3.7, 6.45, "tap root stores food", BLUE, 11); T(ax, 14.0, 6.45, "adventitious roots store food", BLUE, 11); return save(fig, p)


def support(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (-.4, 11.2)); g = lambda x0, x1, y: L(ax, (x0, y), (x1, y), c=BRN, lw=1.8)
    n0 = (len(ax.patches), len(ax.lines), len(ax.texts), len(ax.collections)); y = 6.6; g(.2, 5.2, y); tube(ax, [(2.6, y), (2.6, 9.4)], .7, fc="#B98A5A"); tube(ax, [(2.6, 9.0), (1.5, 9.6), (.5, 9.7)], .3, fc="#B98A5A"); tube(ax, [(2.6, 9.0), (3.8, 9.6), (4.9, 9.7)], .3, fc="#B98A5A"); [tube(ax, [(x, 9.5), (x + .02, y)], .15, fc="#D2AE7E", lw=1) for x in (.8, 1.35, 3.8, 4.4)]; blob(ax, [(.2, 9.8), (1.2, 10.9), (2.7, 11.1), (4.2, 10.9), (5.2, 9.8), (3.9, 9.7), (2.6, 9.5), (1.3, 9.7)], fc=GR, z=4)
    g(5.8, 9.2, y); tube(ax, [(7.5, y - .3), (7.5, 10.9)], .32, fc=ST); [tube(ax, [(7.5, h), (7.5 + s * .5, h - .35), (7.5 + s * w, y - .15)], .12, fc=RT, lw=1) for h, w in ((7.4, .8), (8.1, 1.35)) for s in (-1, 1)]; [L(ax, (7.33, h), (7.67, h), lw=1.4, z=6) for h in (7.4, 8.1, 8.9, 9.7)]; [leaf(ax, (7.5, h), a, 1.6, .34) for h, a in ((8.9, 35), (9.7, 145), (10.4, 40))]
    g(9.9, 13.4, y); ax.add_patch(Rectangle((9.9, y - .6), 3.5, .6, fc="#CFE3F5", ec="none", zorder=1)) if "Rectangle" in globals() else rect(ax, 9.9, y - .6, 3.5, .6, fc="#CFE3F5", lw=0, z=1); tube(ax, [(11.6, y - .3), (11.6, 9.3)], .36, fc="#B98A5A"); blob(ax, [(10.4, 9.4), (10.8, 10.6), (11.7, 11.0), (12.6, 10.5), (12.9, 9.4), (11.6, 9.0)], fc=GR); wire(ax, [(10.0, 6.25), (11.6, 6.35), (13.3, 6.25)], "#9C7A45", 2.4, z=2)
    for x in (10.2, 10.6, 11.0, 12.2, 12.6, 13.0): poly(ax, [(x - .13, 6.3), (x, 7.7), (x + .13, 6.3)], fc="#D2AE7E", lw=1); [circ(ax, (x, h), .035, fc=INK, z=6) for h in (6.9, 7.2)]
    g(14.4, 18.8, y); blob(ax, [(16.2, 10.9), (16.15, 8.6), (15.6, 7.4), (14.6, y), (15.6, y), (16.3, 7.2), (16.6, y), (17.0, 7.2), (17.8, y), (18.7, y), (17.7, 7.4), (17.15, 8.6), (17.1, 10.9)], fc="#B98A5A")
    from matplotlib.transforms import Affine2D
    for art, k in ((ax.patches, 0), (ax.lines, 1), (ax.texts, 2), (ax.collections, 3)): [a.set_transform(Affine2D().translate(0, 1.3) + ax.transData) for a in list(art)[n0[k]:]]
    y = .9; tube(ax, [(.8, y + .2), (.8, 5.2)], .5, fc="#B98A5A"); tube(ax, [(1.5, y), (1.3, 2.4), (1.6, 3.8), (1.3, 5.1)], .13, fc=ST); [(leaf(ax, (1.45, h), a, 1.0, .75), [wire(ax, [(1.42, h), (1.2, h - .1 - k * .1), (1.03, h - .05 - k * .16)], "#9C7A45", 1, z=6) for k in range(3)]) for h, a in ((1.8, -5), (2.9, 15), (4.0, 0), (4.8, 40))]
    tube(ax, [(3.7, 2.6), (6.9, 3.0)], .7, fc="#B98A5A"); [leaf(ax, (5.2, 3.2), a, 1.7, .36) for a in (60, 90, 120, 35, 145)]; [wire(ax, [(5.2, 3.1), (5.2 + s * .5, 3.0), (5.2 + s * .9, 2.65 + .1 * s)], "#7A8C5A", 2.4, z=6) for s in (-1, 1)]; [tube(ax, [(5.2 + k * .2, 3.05), (5.2 + k * .4, 2.0), (5.2 + k * .5, 1.0)], .16, fc="#EDEFE0", lw=1, z=5) for k in (-1, 0, 1)]
    tube(ax, [(9.6, y + .2), (9.6, 5.4)], .55, fc=ST); wire(ax, [(9.1, 1.2), (10.2, 1.9), (9.0, 2.7), (10.2, 3.5), (9.0, 4.3), (10.1, 5.0)], "#E3B93A", 5, z=6); [circ(ax, q, .13, fc="#C98A1E", z=7) for q in ((9.35, 1.5), (9.85, 2.35), (9.35, 2.95), (9.85, 3.75), (9.35, 4.55))]
    circ(ax, (12.8, 3.1), 1.35, fc="#F4F8E8"); circ(ax, (12.8, 3.1), 1.1, fc="#F9F6E6", lw=.6); circ(ax, (12.45, 3.1), .24, fc="#E58A7B"); circ(ax, (12.95, 3.1), .2, fc="#8FB8E0"); blob(ax, [(14.2, 3.9), (14.3, 3.1), (14.2, 2.3), (15.5, 2.3), (15.6, 3.1), (15.5, 3.9)], fc="#E3B93A", z=4); blob(ax, [(14.4, 3.35), (13.5, 3.3), (12.6, 3.15), (13.5, 2.95), (14.4, 2.85)], fc="#E3B93A", z=5); lab(ax, "haustorium", (13.7, 3.1), (14.4, 5.1), ha="center"); lab(ax, "xylem", (12.45, 3.1), (12.0, 1.35), ha="center"); lab(ax, "phloem", (12.95, 3.05), (13.6, 1.35), ha="center"); T(ax, 11.9, 4.75, "host stem", INK, 10, b=False)
    rect(ax, 16.2, .9, 2.9, 1.3, fc="#CFE3F5", lw=0, z=1); tube(ax, [(16.3, 2.2), (19.0, 2.2)], .22, fc=ST); [leaf(ax, (q, 2.3), a, 1.1, .5) for q in (16.9, 18.2) for a in (60, 120)]; [tube(ax, [(q, 2.1), (q + .05, 1.2)], .34, fc="#F7F3E3") for q in (16.9, 18.2)]
    for x, h, a, b in ((2.6, 7.2, "PROP ROOTS", "banyan: pillars"), (7.5, 7.2, "STILT ROOTS", "maize, Pandanus"), (11.6, 6.85, "PNEUMATOPHORES", "Rhizophora: breathe"), (16.6, 7.2, "PLANK ROOTS", "silk cotton: buttress"), (1.6, .45, "CLIMBING", "betel, pothos"), (5.2, .45, "EPIPHYTIC", "Vanda: clinging +\nhanging (velamen)"), (9.6, .45, "SUCKING", "Cuscuta"), (13.6, .45, "HAUSTORIUM", "enters both xylem\nand phloem"), (17.6, .45, "FLOATING", "Jussiaea")): T(ax, x, h, a, RED, 10.5); T(ax, x, h - (.42 if "\n" not in b else .6), b, "#333", 10, b=False)
    ax.set_ylim(-.7, 12.6); return save(fig, p)


def under(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 6.6)); Y = 3.9; [L(ax, (a, Y), (b, Y), c=BRN, lw=1.6) for a, b in ((.2, 5.2), (5.8, 9.4), (10.0, 13.2), (13.9, 18.6))]
    blob(ax, [(.5, 2.9), (1.1, 3.3), (1.7, 3.0), (2.4, 3.35), (3.2, 3.0), (4.0, 3.4), (4.7, 3.0), (4.6, 2.4), (3.9, 2.2), (3.4, 1.6), (3.0, 2.1), (2.2, 2.3), (1.6, 1.8), (1.2, 2.3), (.6, 2.4)], fc="#E3C48A"); [wire(ax, [(x, 3.12), (x + .1, 2.8), (x, 2.4)], BRN, 1.2, z=4) for x in (1.1, 1.8, 2.6, 3.4, 4.1)]; tube(ax, [(4.1, 3.3), (4.2, 5.2)], .2, fc=ST); [leaf(ax, (4.17, h), a, 1.1, .3) for h, a in ((4.5, 30), (4.7, 150), (5.2, 60), (5.2, 120))]; [wire(ax, [(x, 2.3), (x + .1, 1.7), (x, 1.2)], "#9C7A45", 1.1) for x in (1.0, 2.2, 2.9, 4.2)]
    lab(ax, "node with\nscale leaf", (1.8, 3.05), (1.4, 4.6), ha="center"); lab(ax, "bud", (3.42, 1.75), (3.6, 1.0))
    blob(ax, [(6.2, 2.5), (6.8, 3.2), (7.8, 3.3), (8.7, 2.9), (8.8, 2.0), (8.0, 1.4), (6.9, 1.4), (6.3, 1.8)], fc="#E3C48A"); [(wire(ax, [(x - .15, y - .02), (x, y + .1), (x + .17, y)], BRN, 1.6, z=5), circ(ax, (x, y - .05), .06, fc=BRN, z=5)) for x, y in ((7.0, 2.7), (7.7, 2.9), (7.4, 2.1), (8.2, 2.3), (8.5, 2.7), (8.3, 1.8))]; tube(ax, [(6.25, 2.3), (5.9, 2.9), (5.95, 3.9)], .14, fc="#EDE3C0"); lab(ax, "“eye” = node\nwith buds", (8.2, 2.3), (8.6, 4.7), ha="center"); lab(ax, "rose end", (8.75, 2.2), (9.0, 1.2), ha="center"); lab(ax, "heel end", (6.3, 2.2), (6.2, 1.1), ha="center")
    x = 11.6; 
    for r, f in ((1.35, "#C9727F"), (1.12, "#F3DDE3"), (.88, "#FBF0F3"), (.64, "#F3DDE3"), (.4, "#FBF0F3")): blob(ax, [(x, 1.35), (x + r * .8, 1.6), (x + r, 2.3), (x + r * .55, 3.05), (x + .14, 3.6), (x - .14, 3.6), (x - r * .55, 3.05), (x - r, 2.3), (x - r * .8, 1.6)], fc=f, lw=1.2, z=3 + (1.4 - r)); 
    blob(ax, [(x - .6, 1.42), (x, 1.62), (x + .6, 1.42), (x, 1.2)], fc="#E3C48A", z=6); [wire(ax, [(x + k * .16, 1.3), (x + k * .2, .8), (x + k * .28, .45)], "#9C7A45", 1.1) for k in range(-3, 4)]; [tube(ax, [(x + k * .05, 3.5), (x + k * .3, 4.8), (x + k * .7, 5.8)], .15, fc=ST, taper=(.17, .04), z=2) for k in (-1, 0, 1)]; lab(ax, "fleshy leaf\nbases (eaten)", (x + .95, 2.5), (13.5, 4.9), ha="center"); lab(ax, "disc stem", (x + .3, 1.4), (13.1, 1.0)); lab(ax, "bud", (x, 2.2), (10.0, 3.2))
    x = 16.2; blob(ax, [(x - 1.2, 2.3), (x - .8, 3.2), (x, 3.55), (x + .8, 3.2), (x + 1.2, 2.3), (x + .8, 1.4), (x, 1.15), (x - .8, 1.4)], fc="#C9A06A"); [wire(ax, [(x - w, h), (x, h - .22), (x + w, h)], BRN, 1.3, z=4) for h, w in ((3.1, .82), (2.7, 1.05), (2.25, 1.15), (1.85, 1.05))]; blob(ax, [(x + 1.0, 2.3), (x + 1.35, 2.8), (x + 1.75, 2.5), (x + 1.6, 2.0), (x + 1.15, 1.95)], fc="#D9B987"); tube(ax, [(x, 3.5), (x, 5.6)], .24, fc=ST); [leaf(ax, (x, h), a, 1.4, .8) for h, a in ((4.9, 25), (5.1, 155))]; [wire(ax, [(x + k * .25, 1.3), (x + k * .3, .8), (x + k * .4, .4)], "#9C7A45", 1.1) for k in range(-3, 4)]; lab(ax, "ring-like\nnode", (x - .9, 2.6), (14.0, 3.2), ha="center") ; lab(ax, "daughter corm", (x + 1.5, 2.1), (17.8, 1.3), ha="center")
    ax.set_ylim(-.7, 6.6); [(T(ax, a, .0, s, RED, 11), T(ax, a, -.45, t, "#333", 10, b=False)) for a, s, t in ((2.6, "RHIZOME", "ginger, turmeric, lotus"), (7.5, "TUBER", "potato"), (11.6, "BULB", "onion, garlic"), (16.2, "CORM", "arbi, zamikand"))]; return save(fig, p)


def subaer(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 7.4)); fr = lambda x, y, n=5, l=.7: [wire(ax, [(x, y), (x + k * .12, y - l * .5), (x + k * .2, y - l)], "#9C7A45", 1.1) for k in range(-(n // 2), n // 2 + 1)]
    Y = 5.3; L(ax, (.2, Y - .1), (8.6, Y - .1), c=BRN, lw=1.6); tube(ax, [(.8, Y), (4.4, Y + .05), (8.2, Y)], .14, fc=ST)
    for x in (1.2, 4.2, 7.2): fr(x, Y); [leaf(ax, (x, Y), a, 1.4, .26) for a in (60, 90, 120)]
    lab(ax, "green, on the ground;\nroots at every node", (5.6, Y + .05), (5.7, 6.9), ha="center"); lab(ax, "node", (4.2, Y + .05), (2.8, 6.5), ha="center")
    x0 = 10.0; L(ax, (x0 - .3, Y - .1), (18.4, Y - .1), c=BRN, lw=1.6); tube(ax, [(11.2, Y - .1), (11.2, 6.9)], .2, fc=ST); [leaf(ax, (11.2, h), a, .8, .4) for h, a in ((5.9, 150), (6.3, 40), (6.7, 140), (6.9, 60))]; fr(11.2, Y); tube(ax, [(11.2, 5.4), (12.6, 6.6), (14.4, 6.3), (15.8, Y)], .14, fc=ST); fr(15.9, Y); [leaf(ax, (15.9, Y), a, .9, .4) for a in (50, 90, 130)]; lab(ax, "branch first goes up,\nthen bends and roots", (14.2, 6.35), (16.2, 7.0))
    Y = 1.9; L(ax, (.2, Y), (8.6, Y), c=BRN, lw=1.6); tube(ax, [(1.2, 1.2), (1.2, 3.6)], .24, fc=ST); [leaf(ax, (1.2, h), a, .8, .36) for h, a in ((2.4, 150), (2.6, 35), (3.4, 60), (3.4, 120))]; fr(1.2, 1.25); tube(ax, [(1.2, 1.4), (3.6, .9), (6.2, 1.1), (7.4, 2.2), (7.5, 3.0)], .16, fc="#F0E6C4"); [leaf(ax, (7.5, h), a, .8, .36) for h, a in ((2.6, 30), (2.9, 150), (3.0, 80))]; fr(5.3, 1.0, 3, .5); lab(ax, "non-green; runs below the soil\nand comes up obliquely", (4.4, .95), (4.3, 2.9), ha="center")
    rect(ax, 9.7, .4, 8.8, 1.5, fc="#CFE3F5", lw=0, z=1); L(ax, (9.7, 1.9), (18.5, 1.9), c=BLUE, lw=1.4)
    for x in (11.6, 16.4): [leaf(ax, (x, 1.8), a, 1.3, .7) for a in (35, 65, 90, 115, 145)]; fr(x, 1.8, 7, 1.1)
    tube(ax, [(11.8, 1.85), (14.0, 1.7), (16.2, 1.85)], .17, fc=ST); lab(ax, "ONE internode long", (14.0, 1.75), (14.0, 3.1), ha="center")
    ax.set_ylim(-.5, 7.7); [T(ax, x, y, s, RED, 11) for x, y, s in ((4.2, 4.2, "RUNNER: lawn grass"), (13.6, 4.25, "STOLON: mint"), (4.4, .0, "SUCKER: chrysanthemum, banana"), (14.0, .0, "OFFSET: water hyacinth, Pistia"))]; return save(fig, p)


def aerial(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 5.9)); tube(ax, [(1.4, .8), (1.4, 5.4)], .24, fc=ST); [(leaf(ax, (1.45, h), 10, 1.2, .5), poly(ax, [(1.5, h + .1), (2.3, h + .62), (1.5, h + .3)], fc=BRN, lw=1)) for h in (2.0, 3.6)]; lab(ax, "thorn in\nleaf axil", (2.15, 4.05), (2.6, 5.0))
    for c, w, h, a in (((5.0, 1.8), 1.1, 1.9, 0), ((4.5, 3.6), 1.0, 1.7, 15), ((5.7, 3.5), 1.0, 1.7, -20)): ell(ax, c, w, h, a, fc=GR); [[L(ax, (c[0] + dx, c[1] + dy), (c[0] + dx + e, c[1] + dy + .2), lw=.9, z=6) for e in (-.12, 0, .12)] for dx, dy in ((-.2, .4), (.2, .1), (-.15, -.3), (.2, -.5))]
    lab(ax, "spine = leaf", (5.9, 3.4), (6.7, 4.8), ha="center"); tube(ax, [(8.4, .8), (8.5, 5.4)], .14, fc=ST); [[L(ax, (8.45, h), (8.45 + .75 * np.cos(np.radians(a)), h + .75 * np.sin(np.radians(a))), c=DG, lw=2, z=4) for a in (20, 40, 60, 120, 140, 160)] for h in (1.6, 2.6, 3.6, 4.6)]; 
    tube(ax, [(11.4, .8), (11.5, 5.4)], .18, fc=ST); [(leaf(ax, (11.45, h), 175 if k % 2 else 5, 1.2, .9), ) for k, h in enumerate((1.6, 3.0, 4.4))]
    t = np.linspace(0, 6 * np.pi, 160)
    for h, s in ((3.05, -1), (4.45, 1)): ax.plot(11.45 + s * (.2 + t * .055) , h + .35 + .16 * np.sin(t) * (t / t[-1]) + .03 * t, color=DG, lw=1.6, zorder=5)
    lab(ax, "tendril", (12.3, 5.0), (12.9, 5.3)); tube(ax, [(14.2, .8), (14.3, 5.4)], .16, fc=ST); [(leaf(ax, (14.25, h), 5, 1.2, .8), circ(ax, (14.5, h + .3), .24, fc="#C9A06A", z=6)) for h in (1.8, 3.6)]; lab(ax, "bulbil", (14.55, 3.95), (15.1, 4.9), ha="center")
    tube(ax, [(17.2, .8), (17.3, 5.4)], .16, fc=ST); [(leaf(ax, (17.25, h), a, 1.4, .8, fc=GR), circ(ax, (17.25 + .65 * np.cos(np.radians(a)), h + .65 * np.sin(np.radians(a))), .1, fc=CO, z=6)) for h, a in ((1.6, 20), (2.9, 160), (4.1, 25))]; lab(ax, "flower on it", (17.9, 4.4), (18.1, 5.6), ha="right")
    ax.set_ylim(-.4, 5.9); [(T(ax, x, .35, s, RED, 10.5), T(ax, x, -.1, u, "#333", 10, b=False)) for x, s, u in ((1.6, "THORN", "Citrus, Duranta"), (5.1, "PHYLLOCLADE", "Opuntia"), (8.45, "CLADODE", "Asparagus"), (11.5, "STEM TENDRIL", "Passiflora"), (14.4, "BULBIL", "Dioscorea"), (17.3, "CLADOPHYLL", "Ruscus"))]; return save(fig, p)


def leafp(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 6.4)); tube(ax, [(2.0, .4), (2.2, 6.0)], .4, fc=ST); tube(ax, [(2.2, 2.2), (3.4, 2.9), (4.4, 3.2)], .17, fc=ST, taper=(.34, .14)); leaf(ax, (4.4, 3.2), 14, 4.4, 2.1, veins=6); [leaf(ax, (2.45, 2.3), a, .7, .3) for a in (75, -30)]; circ(ax, (2.35, 2.75), .16, fc=GR, z=6)
    lab(ax, "leaf base\n(hypopodium)", (2.4, 2.2), (1.3, 1.6), ha="right"); lab(ax, "axillary bud", (2.35, 2.8), (1.5, 3.6), ha="right"); lab(ax, "stipule", (2.75, 2.1), (3.4, 1.2)); lab(ax, "petiole\n(mesopodium)", (3.6, 2.97), (4.6, 1.5)); lab(ax, "lamina\n(epipodium)", (6.6, 4.3), (6.0, 5.7), ha="center"); lab(ax, "midrib", (6.8, 3.8), (8.0, 2.4)); lab(ax, "vein", (5.9, 3.95), (4.6, 5.0), ha="right"); lab(ax, "apex", (8.6, 4.25), (8.8, 5.2), ha="center")
    x = 11.6; blob(ax, [(x, .9), (x + 1.2, 2.0), (x + 1.2, 3.6), (x, 5.8), (x - 1.2, 3.6), (x - 1.2, 2.0)], fc="#CFE5B5", ec=DG); L(ax, (x, .5), (x, 5.7), c=DG, lw=2.2, z=5)
    for y in np.arange(1.5, 4.9, .5):
        w = 1.05 * (1 - max(0, y - 3.2) / 2.8); [wire(ax, [(x, y), (x + s * w * .5, y + .3), (x + s * w * .92, y + .5)], DG, 1.3, z=5) for s in (-1, 1)]; [(L(ax, (x + s * w * k, y + .1 + .3 * k), (x + s * w * (k + .05), y + .55 + .25 * k), c=DG, lw=.6, z=5), L(ax, (x + s * w * k, y + .4), (x + s * w * (k + .25), y + .3), c=DG, lw=.6, z=5)) for s in (-1, 1) for k in (.25, .5, .7)]
    x = 15.2; blob(ax, [(x - .3, .6), (x + .3, .6), (x + .65, 2.6), (x + .4, 4.6), (x, 5.9), (x - .4, 4.6), (x - .65, 2.6)], fc="#CFE5B5", ec=DG); [wire(ax, [(x + k * .1, .7), (x + k * .2, 2.6), (x + k * .12, 4.6), (x + k * .01, 5.7)], DG, 1.0 if k else 2, z=5) for k in (-2.6, -1.8, -.9, 0, .9, 1.8, 2.6)]
    ax.set_ylim(-.6, 6.7); T(ax, 11.5, -.1, "RETICULATE\n(dicots)", RED, 10.5); T(ax, 15.2, -.1, "PARALLEL\n(monocots)", RED, 10.5); T(ax, 4.6, .1, "PARTS OF A LEAF", RED, 11); return save(fig, p)


def comp(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 8.6)); lf = lambda q, a, l=.7, w=.34: leaf(ax, q, a, l, w, veins=0, lw=.9)
    def pin(x, y, h, n, odd, l=.7):
        L(ax, (x, y - .5), (x, y + h), c=DG, lw=1.8, z=4); [lf((x, y + h * (k + .4) / n), a, l) for k in range(n) for a in (25, 155)]
        if odd: lf((x, y + h), 90, l)
        else: [lf((x, y + h), a, l) for a in (62, 118)]
    pin(1.4, 5.2, 2.2, 4, False); pin(4.7, 5.2, 2.0, 4, True)
    x = 7.9; L(ax, (x, 4.7), (x, 7.6), c=DG, lw=1.8)
    for y in (5.4, 6.3, 7.2):
        for s in (-1, 1): L(ax, (x, y), (x + s * 1.35, y + .35), c=DG, lw=1.3, z=4); [lf((x + s * (.3 + .24 * k), y + .08 + .06 * k), 90 + d - s * 15, .32, .15) for k in range(5) for d in (0, 180)]
    x = 12.2; L(ax, (x, 4.7), (x, 7.9), c=DG, lw=1.8)
    for y in (5.3, 6.4, 7.5):
        for s in (-1, 1):
            L(ax, (x, y), (x + s * 1.7, y + .5), c=DG, lw=1.3, z=4)
            for k in (.35, .65, .95):
                b = (x + s * 1.7 * k, y + .5 * k)
                for d in (1, -1): e = (b[0] + s * .1, b[1] + d * .4); L(ax, b, e, c=DG, lw=.9, z=4); [lf((b[0] + s * .1 * j, b[1] + d * .4 * j), 90 * d + g, .22, .13) for j in (.5, 1) for g in (-50, 50)]
    x = 16.6; rs = np.random.RandomState(5)
    def br(b, a, l, n):
        e = (b[0] + l * np.cos(np.radians(a)), b[1] + l * np.sin(np.radians(a))); L(ax, b, e, c=DG, lw=.5 + n * .4, z=4)
        if n == 0: lf(e, a, .28, .1); return
        for d in (-42, 0, 42): br(e, a + d + rs.uniform(-6, 6), l * .62, n - 1)
    br((x, 4.7), 90, 1.25, 3); y = 1.7
    for X, n, sp in ((1.5, 1, 0), (4.8, 2, 90), (8.4, 3, 180), (12.3, 4, 270), (16.4, 7, 220)):
        L(ax, (X, .8), (X, y), c=DG, lw=2, z=4); A = [90] if n == 1 else ([45, 135] if n == 2 else [90, 215, 325] if n == 3 else [45, 135, 225, 315] if n == 4 else np.linspace(90 - 130, 90 + 130, n)); [leaf(ax, (X, y), a, 1.3, .6 if n < 7 else .42, veins=3, lw=1) for a in A]
    [(T(ax, x, h, a, RED, 9.6), T(ax, x, h - .42, b, "#333", 10, b=False)) for x, h, a, b in ((1.4, 4.35, "PARIPINNATE", "Cassia"), (4.7, 4.35, "IMPARIPINNATE", "rose, neem"), (7.9, 4.35, "BIPINNATE", "Caesalpinia"), (12.2, 4.35, "TRIPINNATE", "drumstick"), (16.6, 4.35, "DECOMPOUND", "coriander"), (1.5, .3, "UNIFOLIATE", "Citrus"), (4.8, .3, "BIFOLIATE", "Zornia"), (8.4, .3, "TRIFOLIATE", "Oxalis"), (12.3, .3, "QUADRIFOLIATE", "Marsilea"), (16.4, .3, "MULTIFOLIATE", "silk cotton"))]; ax.set_ylim(-.4, 9.0); T(ax, 9.6, 8.75, "top row: PINNATE (leaflets on a rachis)      bottom row: PALMATE (leaflets at the tip of the petiole)", BLUE, 11); return save(fig, p)


def lmod(p):
    fig, ax = canvas(9.4, None, (0, 18.8), (0, 5.2)); t = np.linspace(0, 1, 150)
    def coil(b, a, l, r=.13, n=5): u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]); v = np.array([-u[1], u[0]]); P = np.array(b) + np.outer(t * l, u) + np.outer(r * np.sin(2 * np.pi * n * t) * np.minimum(1, 2.5 * t), v); ax.plot(P[:, 0], P[:, 1], color=DG, lw=1.6, zorder=5)
    tube(ax, [(1.2, .8), (1.3, 4.9)], .2, fc=ST); [[poly(ax, [(1.3, h - .07), (1.3 + .75 * np.cos(np.radians(a)), h + .75 * np.sin(np.radians(a))), (1.3, h + .07)], fc=BRN, lw=.8) for a in (30, 0, 150, 180)] for h in (1.6, 2.7, 3.8)]
    tube(ax, [(4.0, .8), (4.0, 4.9)], .18, fc=ST); L(ax, (4.0, 1.8), (6.2, 3.0), c=DG, lw=1.8, z=4); [leaf(ax, (4.0 + 2.2 * k, 1.8 + 1.2 * k), a, .9, .42) for k in (.25, .6) for a in (90, -25)]; [coil((4.0 + 2.2 * k, 1.8 + 1.2 * k), a, l) for k, a, l in ((.88, 95, .9), (.88, -30, .8), (1, 30, 1.1))]; [leaf(ax, (4.0, 1.7), a, .8, .5) for a in (150, -150)]
    tube(ax, [(8.0, .8), (8.0, 4.9)], .18, fc=ST); leaf(ax, (8.0, 2.4), 25, 1.9, .55); coil((9.7, 3.2), 40, .9); leaf(ax, (8.0, 3.5), 140, 1.1, .4); coil((7.15, 4.2), 120, .7)
    tube(ax, [(11.2, .8), (11.2, 4.9)], .18, fc=ST); L(ax, (11.2, 2.0), (12.1, 2.6), c=DG, lw=1.8); [leaf(ax, (12.1, 2.6), a, 1.0, .5) for a in (110, -40)]; [wire(ax, [(12.1, 2.6), (12.7 + k * .02, 2.95 + k * .25), (13.0, 2.9 + k * .3), (13.0, 2.65 + k * .3)], BRN, 2.4, z=5) for k in (-1, 0, 1)]
    tube(ax, [(14.6, .8), (14.6, 4.9)], .18, fc=ST); blob(ax, [(14.7, 1.9), (15.6, 2.7), (16.6, 3.5), (16.9, 3.55), (16.7, 2.9), (15.8, 2.0), (15.0, 1.6)], fc=GR); [L(ax, (16.8, 3.5), (17.7, 3.5 + d), c=DG, lw=1.2) for d in (.45, -.1)]; [leaf(ax, (16.8 + .9 * k, 3.5 + d * k), a, .3, .14, veins=0, lw=.7) for d in (.45, -.1) for k in (.3, .5, .7, .9) for a in (80, -80)]; lab(ax, "flat petiole", (15.8, 2.4), (16.6, 1.5)); lab(ax, "leaflets fall early", (17.5, 3.9), (17.2, 4.8), ha="center")
    ax.set_ylim(-.9, 5.3); [(T(ax, x, .2, a, RED, 10.5), T(ax, x, -.55, b, "#333", 10, b=False)) for x, a, b in ((1.4, "SPINES", "Opuntia"), (4.6, "LEAFLET\nTENDRIL", "pea"), (8.3, "LEAF TIP\nTENDRIL", "Gloriosa"), (12.0, "HOOKS", "Bignonia"), (15.8, "PHYLLODE", "Australian Acacia"))]; return save(fig, p)


def phyl(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.2)); X = (2.0, 6.4, 11.0, 15.6); [tube(ax, [(x, .8), (x, 4.6)], .17, fc=ST) for x in X]; [leaf(ax, (x, 4.6), 90, .6, .25) for x in X]
    [leaf(ax, (X[0], h), a, 1.5, .6) for h, a in ((1.2, 25), (2.0, 155), (2.8, 25), (3.6, 155))]
    for k, h in enumerate((1.3, 2.4, 3.5)):
        if k % 2: [leaf(ax, (X[1], h), a, 1.5, .6) for a in (15, 165)]
        else: leaf(ax, (X[1], h), -75, .85, .55, z=6); leaf(ax, (X[1], h), 78, .8, .5, z=2, fc="#5F8F3E")
        [leaf(ax, (X[2], h), a, 1.5, .6) for a in (15, 165)]; [leaf(ax, (X[3], h), a, 1.35 if abs(a) != 90 else .6, .42, z=3 + (a < 0)) for a in (22, 158, -22, 202)]
    ax.set_ylim(-1.3, 5.4); [(T(ax, x, .15, a, RED, 10.5), T(ax, x, -.75, b, "#333", 10, b=False)) for x, a, b in zip(X, ("ALTERNATE", "OPPOSITE\nDECUSSATE", "OPPOSITE\nSUPERPOSED", "WHORLED"), ("one leaf at a node\nmango, mustard", "pairs at right angles\nCalotropis", "pairs in one plane\njamun, guava", "3 or more at a node\nNerium, Alstonia"))]; return save(fig, p)


def infl(p):
    fig, ax = canvas(8.8, None, (0, 17.6), (0, 6.6)); fl = lambda x, y, r: ([ell(ax, pt((x, y), r * .75, a), r * 1.1, r * .75, a, fc=CO, lw=.9, z=5) for a in range(0, 360, 72)], circ(ax, (x, y), r * .4, fc=YL, z=6, lw=.8)); bd = lambda x, y, r: ell(ax, (x, y), r * 1.2, r * 1.8, 0, fc="#C8DFA6", z=5, lw=1)
    x = 3.4; tube(ax, [(x, .9), (x, 5.9)], .16, fc=ST, taper=(.2, .08)); [(L(ax, (x, h), (x + s * l, h + .45), c=DG, lw=1.8), (fl(x + s * (l + .15), h + .5, r) if r > .24 else bd(x + s * (l + .1), h + .5, r))) for h, s, l, r in ((1.7, -1, 1.2, .42), (2.3, 1, 1.1, .38), (3.0, -1, .9, .32), (3.6, 1, .75, .27), (4.3, -1, .55, .2), (4.9, 1, .4, .16))]; bd(x, 6.0, .13); lab(ax, "apical bud keeps growing", (x, 6.0), (4.4, 6.3)); lab(ax, "oldest flower\nat the BASE", (x - 1.5, 2.3), (.1, 4.4), ha="left"); V(ax, (6.3, 1.7), (6.3, 5.6), BLUE, 2.2); T(ax, 6.55, 3.7, "opens upward\n(acropetal)", BLUE, 10, ha="left")
    x = 12.6; tube(ax, [(x, .9), (x, 5.0)], .16, fc=ST); fl(x, 5.2, .46); [(L(ax, (x, h), (x + s * 1.3, h + 1.0), c=DG, lw=1.8), fl(x + s * 1.35, h + 1.1, .32)) for h, s in ((3.0, 1), (3.0, -1))]; [(L(ax, (x + s * .75, 3.58), (x + s * 1.7, 3.6), c=DG, lw=1.4), bd(x + s * 1.8, 3.65, .17)) for s in (-1, 1)]; [(L(ax, (x, 1.8), (x + s * 1.1, 2.5), c=DG, lw=1.8), bd(x + s * 1.15, 2.6, .2)) for s in (-1, 1)]; lab(ax, "oldest flower at the TOP;\ngrowth stops", (x + .2, 5.3), (13.8, 6.1)); V(ax, (15.4, 5.0), (15.4, 1.8), BLUE, 2.2); T(ax, 15.65, 3.2, "opens\ndownward\n(basipetal)", BLUE, 10, ha="left")
    T(ax, 3.4, .35, "RACEMOSE", RED, 11.5); T(ax, 12.6, .35, "CYMOSE", RED, 11.5); return save(fig, p)


def flower(p):
    fig, ax = canvas(8, None, (0, 16), (0, 7)); x = 7.4; tube(ax, [(x, 0), (x, 1.2)], .3, fc=ST); blob(ax, [(x - .8, 1.6), (x - .4, 1.15), (x, 1.0), (x + .4, 1.15), (x + .8, 1.6), (x, 1.85)], fc="#B9D99A", z=4)
    for s in (-1, 1): blob(ax, [(x + s * .7, 1.5), (x + s * 1.7, 1.7), (x + s * 2.4, 2.6), (x + s * 1.6, 2.2)], fc=SEP); blob(ax, [(x + s * .6, 1.65), (x + s * 1.6, 2.5), (x + s * 3.0, 4.2), (x + s * 3.2, 5.6), (x + s * 2.1, 5.0), (x + s * 1.1, 3.4)], fc=CO); wire(ax, [(x + s * .45, 1.7), (x + s * .85, 3.2), (x + s * 1.2, 4.6)], "#B8860B", 2.4, z=5); blob(ax, [(x + s * 1.05, 4.5), (x + s * 1.0, 5.1), (x + s * 1.2, 5.35), (x + s * 1.42, 5.1), (x + s * 1.37, 4.5)], fc=YL, z=6); L(ax, (x + s * 1.21, 4.55), (x + s * 1.21, 5.3), lw=1, z=7)
    blob(ax, [(x - .5, 2.2), (x - .35, 1.75), (x, 1.65), (x + .35, 1.75), (x + .5, 2.2), (x + .28, 2.9), (x, 3.1), (x - .28, 2.9)], fc=GR, z=6); tube(ax, [(x, 3.0), (x, 5.2)], .16, fc="#B9D99A", z=5); blob(ax, [(x - .35, 5.35), (x, 5.15), (x + .35, 5.35), (x + .2, 5.65), (x - .2, 5.65)], fc="#C8DFA6", z=6); [circ(ax, q, .13, fc="white", z=7) for q in ((x - .17, 2.1), (x + .17, 2.1), (x - .15, 2.5), (x + .15, 2.5))]
    for s, t, q in (("stigma", (x + .1, 5.45), (9.0, 6.5)), ("anther", (x + 1.3, 5.0), (11.6, 6.0)), ("filament", (x + .95, 3.6), (11.6, 3.4)), ("PETAL (corolla)", (x + 2.7, 4.6), (11.6, 4.7)), ("SEPAL (calyx)", (x + 2.0, 2.2), (11.6, 2.4)), ("thalamus", (x + .5, 1.4), (11.6, 1.4)), ("pedicel", (x + .1, .5), (11.6, .5)), ("style", (x - .02, 4.2), (3.6, 6.3)), ("ovary", (x - .3, 2.7), (3.6, 3.0)), ("ovule", (x - .17, 2.1), (3.6, 2.1))): lab(ax, s, t, q)
    T(ax, 13.6, 5.6, "STAMEN\n(androecium)", RED, 10.5) if 0 else None; T(ax, 1.7, 4.4, "CARPEL / PISTIL\n(gynoecium) =\nstigma + style\n+ ovary", RED, 10.5); T(ax, 14.8, 5.9, "STAMEN =\nanther +\nfilament", RED, 10.5); return save(fig, p)


def ovary(p):
    fig, ax = canvas(8.6, None, (0, 17.2), (0, 5.6)); X = (2.6, 8.6, 14.6)
    for k, x in enumerate(X):
        tube(ax, [(x, .7), (x, 1.5)], .26, fc=ST)
        if k == 0: blob(ax, [(x - .5, 1.5), (x + .5, 1.5), (x + .35, 2.0), (x, 2.15), (x - .35, 2.0)], fc="#B9D99A"); oy, oh = 2.7, .75; b = [(x + s * .45, 1.7) for s in (-1, 1)]
        elif k == 1: blob(ax, [(x - .3, 1.45), (x + .3, 1.45), (x + 1.0, 2.0), (x + 1.25, 2.9), (x + 1.02, 2.95), (x + .75, 2.2), (x, 1.85), (x - .75, 2.2), (x - 1.02, 2.95), (x - 1.25, 2.9), (x - 1.0, 2.0)], fc="#B9D99A"); oy, oh = 2.45, .65; b = [(x + s * 1.13, 2.9) for s in (-1, 1)]
        else: blob(ax, [(x - .3, 1.45), (x + .3, 1.45), (x + .85, 2.2), (x + .7, 3.2), (x + .3, 3.45), (x - .3, 3.45), (x - .7, 3.2), (x - .85, 2.2)], fc="#B9D99A"); oy, oh = 2.4, .7; b = [(x + s * .45, 3.35) for s in (-1, 1)]
        ell(ax, (x, oy), .95, 2 * oh, 0, fc=GR, z=5); [circ(ax, (x + a, oy + c), .1, fc="white", z=6) for a in (-.18, .18) for c in (-.2, .2)]; tube(ax, [(x, oy + oh - .05), (x, 4.7)], .12, fc="#B9D99A", z=5); ell(ax, (x, 4.75), .4, .2, 0, fc="#C8DFA6", z=6)
        for s, q in zip((-1, 1), b): blob(ax, [q, (q[0] + s * .7, q[1] + .1), (q[0] + s * 1.0, q[1] + .5), (q[0] + s * .5, q[1] + .35)], fc=SEP, z=3); blob(ax, [q, (q[0] + s * .75, q[1] + .7), (q[0] + s * .95, q[1] + 1.7), (q[0] + s * .3, q[1] + 1.0)], fc=CO, z=3.5); wire(ax, [q, (q[0] + s * .1, q[1] + .8), (q[0] + s * .12, q[1] + 1.4)], "#B8860B", 2, z=4.5); ell(ax, (q[0] + s * .12, q[1] + 1.5), .2, .36, 0, fc=YL, z=6)
    ax.set_ylim(-.9, 5.6); [(T(ax, x, .3, a, RED, 11), T(ax, x, -.35, b, "#333", 10, b=False)) for x, a, b in zip(X, ("HYPOGYNOUS", "PERIGYNOUS", "EPIGYNOUS"), ("ovary SUPERIOR\nmustard, brinjal, china rose", "ovary HALF INFERIOR\nrose, plum, peach", "ovary INFERIOR\nguava, cucumber, sunflower"))]; return save(fig, p)


def arcp(ax, c, r, a0, a1, w=.16, fc=CO, keel=False, dr=0, z=4):
    """petal seen in section: arc; dr = end radii shift (start inside, end outside)"""
    t = np.linspace(a0, a1, 30); R = r + np.linspace(-dr, dr, 30); tube(ax, [pt(c, q, a) for q, a in zip(R[::3], t[::3])], w, fc=fc, z=z, lw=1.1)


def aest(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.2)); X = (2.2, 6.8, 11.4, 15.9); y = 3.2
    [arcp(ax, (X[0], y), 1.4, 90 + 72 * k - 34, 90 + 72 * k + 34) for k in range(5)]
    [arcp(ax, (X[1], y), 1.4, 90 + 72 * k - 46, 90 + 72 * k + 46, dr=.2, z=4 + .1 * k) for k in range(5)]
    for k, (r0, r1, f) in enumerate(((1.6, 1.6, "#D0587F"), (1.2, 1.55, CO), (1.2, 1.2, "#F7CBDA"), (1.2, 1.55, CO), (1.2, 1.55, CO))):
        m = 90 + 72 * k; A = [(-44, 1.62), (0, 1.62), (44, 1.62)] if k == 0 else [(-44, 1.18), (0, 1.2), (44, 1.18)] if k == 2 else [(-44, 1.22), (0, 1.4), (44, 1.58)] if k in (1,) else [(-44, 1.58), (0, 1.4), (44, 1.22)] if k == 4 else [(-44, 1.55), (0, 1.42), (44, 1.55 if 0 else 1.3)]
        tube(ax, [pt((X[2], y), r, m + a) for a, r in A], .16, fc=f, z=4, lw=1.1)
    x = X[3]; tube(ax, [pt((x, y), r, a) for a, r in ((10, 1.45), (50, 1.65), (90, 1.7), (130, 1.65), (170, 1.45))], .2, fc="#D0587F", lw=1.1); [tube(ax, [pt((x, y), r, a) for a, r in A], .17, fc=CO, lw=1.1, z=5) for A in (((35, 1.2), (0, 1.35), (-45, 1.25)), ((145, 1.2), (180, 1.35), (225, 1.25)))]; [tube(ax, [pt((x, y), r, a) for a, r in A], .17, fc="#F7CBDA", lw=1.1, z=6) for A in (((-30, .85), (-60, .98), (-90, 1.1)), ((210, .85), (240, .98), (270, 1.1)))]
    lab(ax, "standard", (x, 4.9), (x + 1.3, 5.3)) ; lab(ax, "wing", (x + 1.33, 3.0), (x + 1.75, 4.3), ha="center"); lab(ax, "keel (2 joined)", (x + .3, 2.25), (x + .6, 1.55), ha="center")
    ax.set_ylim(-.5, 5.6); [(T(ax, a, .75, s, RED, 11), T(ax, a, .05, t, "#333", 10, b=False)) for a, s, t in zip(X, ("VALVATE", "TWISTED", "IMBRICATE", "VEXILLARY"), ("edges only touch\nCalotropis", "each covers the next\nchina rose, cotton", "one fully out, one fully in\nCassia, gulmohar", "standard > wings > keel\npea, bean"))]; return save(fig, p)


def stamens(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 5.2)); an = lambda q: (ell(ax, q, .26, .42, 0, fc=YL, z=6), L(ax, (q[0], q[1] - .18), (q[0], q[1] + .18), lw=.8, z=7)); f = lambda a, b: wire(ax, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .02), b], "#B8860B", 2, z=4)
    x = 1.8; poly(ax, [(x - .5, .9), (x - .3, 2.6), (x + .3, 2.6), (x + .5, .9)], fc="#F6E0A8"); [(f((x + k * .13, 2.5), (x + k * .42, 3.7 - abs(k) * .12)), an((x + k * .42, 3.85 - abs(k) * .12))) for k in (-2, -1, 0, 1, 2)]
    x = 5.2; poly(ax, [(x - .75, .9), (x - .7, 2.6), (x + .45, 2.6), (x + .5, .9)], fc="#F6E0A8"); [(f((x - .6 + k * .13, 2.5), (x - 1.0 + k * .26, 3.6)), an((x - 1.0 + k * .26, 3.75 + .25 * (k % 2)))) for k in range(9)]; f((x + 1.05, .9), (x + 1.3, 3.6)); an((x + 1.3, 3.75)); T(ax, x - .1, 1.6, "9", INK, 11); T(ax, x + 1.35, 1.6, "1", INK, 11)
    x = 9.0; [(poly(ax, [(x + q - .2, .9), (x + q * 1.15 - .2, 2.2), (x + q * 1.15 + .2, 2.2), (x + q + .2, .9)], fc="#F6E0A8"), [(f((x + q * 1.15 + k * .12, 2.1), (x + q * 1.4 + k * .27, 3.6)), an((x + q * 1.4 + k * .27, 3.75))) for k in (-1, 0, 1)]) for q in (-.9, 0, .9)]
    x = 13.0; rect(ax, x - .72, 3.1, 1.44, .95, fc=YL, z=5); [L(ax, (x - .72 + k * .288, 3.1), (x - .72 + k * .288, 4.05), lw=1.1, z=6) for k in range(1, 5)]; [f((x + k * .4, .9), (x + k * .29, 3.1)) for k in (-2, -1, 0, 1, 2)]
    x = 16.6; blob(ax, [(x - .7, .9), (x - .8, 2.4), (x - 1.3, 4.1), (x, 4.4), (x + 1.3, 4.1), (x + .8, 2.4), (x + .7, .9)], fc="#F7D3DF"); [(f((x + k * .28, 1.9), (x + k * .5, 3.2)), an((x + k * .5, 3.35))) for k in (-2, -1, 0, 1, 2)]
    ax.set_ylim(-.6, 4.9); [(T(ax, a, .45, s, RED, 9.4), T(ax, a, -.15, t, "#333", 10, b=False)) for a, s, t in ((1.8, "MONADELPHOUS", "1 bundle\nchina rose"), (5.3, "DIADELPHOUS", "2 bundles, (9) + 1\npea"), (9.0, "POLYADELPHOUS", "many bundles\nCitrus"), (13.0, "SYNGENESIOUS", "anthers joined\nsunflower"), (16.6, "EPIPETALOUS", "joined to petals\nDatura, brinjal"))]; return save(fig, p)


def plac(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 4.8)); X = (1.9, 5.5, 9.2, 12.9, 16.5); y = 3.0; O = lambda q: circ(ax, q, .2, fc="white", z=7); W = "#8FC46B"; I = "#E9F4DA"
    x = X[0]; blob(ax, [(x - 1.0, y), (x - .5, y + 1.1), (x, y + 1.35), (x + .5, y + 1.1), (x + 1.0, y), (x + .5, y - 1.1), (x, y - 1.35), (x - .5, y - 1.1)], fc=W); blob(ax, [(x - .78, y), (x - .4, y + .85), (x, y + 1.02), (x + .4, y + .85), (x + .78, y), (x + .4, y - .85), (x, y - 1.1), (x - .4, y - .85)], fc=I); [(L(ax, (x + s * .1, y - 1.0), (x + s * .3, y - .55), lw=1.4, z=6), O((x + s * .34, y - .4))) for s in (-1, 1)]
    x = X[1]; circ(ax, (x, y), 1.3, fc=W); [circ(ax, pt((x, y), .62, a), .52, fc=I, lw=1.1) for a in (90, 210, 330)]; [(L(ax, pt((x, y), .15, a), pt((x, y), .5, a), lw=1.4, z=6), O(pt((x, y), .62, a))) for a in (90, 210, 330)]
    x = X[2]; circ(ax, (x, y), 1.3, fc=W); circ(ax, (x, y), 1.08, fc=I, lw=1.1); [(blob(ax, [pt((x, y), 1.12, a - 14), pt((x, y), .9, a), pt((x, y), 1.12, a + 14), pt((x, y), 1.2, a)], fc=W, z=5, lw=1), [(L(ax, pt((x, y), .98, a + d * .6), pt((x, y), .75, a + d), lw=1.3, z=6), O(pt((x, y), .66, a + d))) for d in (-17, 17)]) for a in (90, 210, 330)]
    x = X[3]; circ(ax, (x, y), 1.3, fc=W); circ(ax, (x, y), 1.08, fc=I, lw=1.1); circ(ax, (x, y), .34, fc=W, z=5); [(L(ax, pt((x, y), .34, a), pt((x, y), .6, a), lw=1.3, z=6), O(pt((x, y), .7, a))) for a in range(0, 360, 60)]
    x = X[4]; blob(ax, [(x - .85, y - .3), (x - .6, y + .8), (x - .1, y + 1.4), (x + .1, y + 1.4), (x + .6, y + .8), (x + .85, y - .3), (x + .5, y - 1.2), (x - .5, y - 1.2)], fc=W); blob(ax, [(x - .62, y - .3), (x - .42, y + .6), (x, y + .95), (x + .42, y + .6), (x + .62, y - .3), (x + .35, y - .95), (x - .35, y - .95)], fc=I); L(ax, (x, y - .98), (x, y - .55), lw=1.6, z=6); ell(ax, (x, y - .1), .55, .9, 0, fc="white", z=7)
    ax.set_ylim(-.2, 4.8); [(T(ax, a, 1.25, s, RED, 11), T(ax, a, .4, t, "#333", 10, b=False)) for a, s, t in zip(X, ("MARGINAL", "AXILE", "PARIETAL", "FREE CENTRAL", "BASAL"), ("along the suture\npea", "on central axis,\nmany chambers\nchina rose, lemon", "on the inner wall\nmustard, papaya", "axis free, no walls\nDianthus, primrose", "one ovule at the base\nsunflower, marigold"))]; return save(fig, p)


def fruits(p):
    fig, ax = canvas(9, None, (0, 18), (0, 5.4)); x, y = 2.6, 2.9
    blob(ax, [(x - .5, y + 2.0), (x + .7, y + 1.7), (x + 1.4, y + .3), (x + .8, y - 1.5), (x - .3, y - 2.0), (x - 1.3, y - 1.1), (x - 1.4, y + .7)], fc="#E8A21E", lw=2.6); blob(ax, [(x - .3, y + 1.2), (x + .4, y + .9), (x + .7, y), (x + .3, y - 1.0), (x - .3, y - 1.2), (x - .75, y - .5), (x - .8, y + .5)], fc="#C98A4A", lw=1.6, z=4); blob(ax, [(x - .2, y + .7), (x + .25, y + .4), (x + .35, y - .2), (x, y - .75), (x - .35, y - .5), (x - .45, y + .2)], fc="#FBF0D6", z=5)
    [lab(ax, s, t, q) for s, t, q in (("epicarp: skin", (x + 1.3, y + .9), (4.9, 4.6)), ("mesocarp: fleshy, eaten", (x + 1.0, y - .2), (4.9, 3.6)), ("endocarp: stony", (x + .5, y - .6), (4.9, 2.6)), ("seed", (x + .05, y - .4), (4.9, 1.6)))]
    x, y = 11.0, 2.9; blob(ax, [(x, y + 1.35), (x + 1.0, y + 1.75), (x + 1.8, y + .8), (x + 1.6, y - .8), (x + .6, y - 1.7), (x, y - 1.45), (x - .6, y - 1.7), (x - 1.6, y - .8), (x - 1.8, y + .8), (x - 1.0, y + 1.75)], fc="#F7E3A6", ec="#B5243A", lw=3); tube(ax, [(x, y + 1.3), (x + .15, y + 2.1)], .13, fc=BRN); blob(ax, [(x, y + .85), (x + .7, y + .5), (x + .75, y - .4), (x, y - .85), (x - .75, y - .4), (x - .7, y + .5)], fc="#F3D9A0", lw=1.4, z=4); [(blob(ax, [(x + s * .1, y + .5), (x + s * .5, y + .3), (x + s * .5, y - .3), (x + s * .1, y - .5)], fc="#FBF6E3", lw=1, z=5), ell(ax, (x + s * .3, y), .22, .5, 0, fc=BRN, z=6)) for s in (-1, 1)]
    [lab(ax, s, t, q) for s, t, q in (("THALAMUS: fleshy, eaten", (x + 1.4, y + .6), (13.4, 4.3)), ("true fruit (from ovary)", (x + .72, y - .2), (13.4, 3.0)), ("seed", (x + .32, y - .15), (13.4, 1.9)))]
    ax.set_ylim(-.1, 5.4); T(ax, 3.4, .3, "MANGO: true fruit (drupe)", RED, 11); T(ax, 12.2, .3, "APPLE: false fruit (pome)", RED, 11); return save(fig, p)


def seeds(p):
    fig, ax = canvas(9.2, None, (0, 18.4), (0, 6)); x, y = 2.0, 3.2
    blob(ax, [(x - 1.2, y + .3), (x - .7, y + 1.4), (x, y + 1.25), (x + .8, y + 1.35), (x + 1.2, y + .2), (x + .5, y - 1.1), (x, y - 1.7), (x - .5, y - 1.1)], fc="#B5764A"); ell(ax, (x, y - .75), .24, .46, 0, fc="#F3E3C6", z=5); circ(ax, (x, y - 1.15), .06, fc=INK, z=6); lab(ax, "seed coat\n(testa + tegmen)", (x + .8, y + .7), (2.6, 5.5)); lab(ax, "hilum: scar", (x + .1, y - .7), (3.5, 2.3)); lab(ax, "micropyle: pore", (x + .03, y - 1.16), (3.5, 1.5))
    x = 8.3; [blob(ax, [(x + s * .1, y), (x + s * .8, y + .95), (x + s * 1.8, y + .85), (x + s * 2.1, y - .1), (x + s * 1.5, y - 1.0), (x + s * .7, y - .8)], fc="#F4D58A") for s in (-1, 1)]; tube(ax, [(x, y + .1), (x - .02, y - .85)], .24, fc="#FBF6E3", taper=(.24, .06), z=6); [leaf(ax, (x, y + .1), a, .5, .24, fc="#E6F2D3", veins=0, z=7) for a in (65, 115)]; lab(ax, "cotyledon:\nstores food", (x + 1.3, y + .5), (9.6, 5.3)); lab(ax, "plumule: shoot", (x - .05, y + .35), (6.9, 5.2), ha="center"); lab(ax, "radicle: root", (x, y - .6), (8.3, 1.3), ha="center")
    x, y = 13.6, 3.1; blob(ax, [(x - 1.3, y + 1.0), (x - .8, y + 1.9), (x + .8, y + 1.9), (x + 1.3, y + 1.0), (x + 1.0, y - .8), (x, y - 1.9), (x - 1.0, y - .8)], fc="#F2C14E", lw=2.4); blob(ax, [(x - 1.1, y + 1.0), (x - .7, y + 1.68), (x + .7, y + 1.68), (x + 1.1, y + 1.0), (x + .82, y - .7), (x, y - 1.7), (x - .82, y - .7)], fc="#FBEFC8", lw=1, ec="#B5764A", z=3)
    blob(ax, [(x - .75, y - .1), (x - .1, y + .75), (x + .15, y + .4), (x + .1, y - .9), (x, y - 1.6), (x - .75, y - .8)], fc="#E6F2D3", z=4); blob(ax, [(x - .5, y - .1), (x - .15, y + .4), (x - .02, y + .1), (x, y - 1.0), (x - .1, y - 1.35), (x - .5, y - .8)], fc="white", z=5); wire(ax, [(x - .25, y + .25), (x - .22, y - .4), (x - .18, y - 1.2)], DG, 3, z=6)
    for s, t, q in (("fruit wall + seed coat", (x + 1.0, y + 1.6), 5.5), ("aleurone layer: protein", (x + 1.07, y + .7), 4.7), ("endosperm: starch", (x + .5, y + .8), 3.95), ("scutellum = cotyledon", (x + .06, y - .1), 3.2), ("plumule in coleoptile", (x - .24, y + .1), 2.45), ("radicle in coleorhiza", (x - .19, y - 1.1), 1.7)): lab(ax, s, t, (15.4, q))
    T(ax, 5.2, .4, "DICOT: gram (non-endospermic)", RED, 11); T(ax, 14.8, .4, "MONOCOT: maize (endospermic)", RED, 11); ax.set_xlim(0, 19.2); return save(fig, p)


def fam(p):
    fig, ax = canvas(9.6, None, (0, 19.2), (0, 7.6)); X = (3.1, 9.6, 16.1); y = 4.5
    for x in X: circ(ax, (x, y + 2.45), .1, fc=INK)
    AN = lambda q, a=0: (ell(ax, (q[0] - .07, q[1]), .16, .26, 0, fc=YL, z=6, lw=.9), ell(ax, (q[0] + .07, q[1]), .16, .26, 0, fc=YL, z=6, lw=.9)); c = (X[0], y)
    ks = [270, 342, 54, 126, 198]; [arcp(ax, c, 2.1, a - 37, a + 37, .13, SEP, dr=.1) for a in ks]; [ax.plot(*np.array([pt(c, 2.1, q) for q in np.linspace(a + 33, a + 39, 5)]).T, color=DG, lw=1.4) for a in ks]
    tube(ax, [pt(c, r, a) for a, r in ((30, 1.55), (60, 1.75), (90, 1.8), (120, 1.75), (150, 1.55))], .17, fc="#D0587F", lw=1); [tube(ax, [pt(c, r, a) for a, r in A], .15, fc=CO, lw=1, z=5) for A in (((45, 1.45), (5, 1.55), (-40, 1.5)), ((135, 1.45), (175, 1.55), (220, 1.5)))]; [tube(ax, [pt(c, r, a) for a, r in A], .15, fc="#F7CBDA", lw=1, z=5.5) for A in (((-25, 1.28), (-58, 1.35), (-88, 1.42)), ((205, 1.28), (238, 1.35), (268, 1.42)))]
    A = [90 + 36 * k for k in range(1, 10)]; ax.plot(*np.array([pt(c, .95, a) for a in np.linspace(126, 414, 60)]).T, color="#B8860B", lw=2, zorder=4); [AN(pt(c, .95, a)) for a in A]; AN(pt(c, .98, 90)); [ax.plot(*np.array([pt(c, 1.6, a) for a in np.linspace(0, 1, 2)]).T, lw=0)]; ell(ax, c, .55, .8, 0, fc=W_ if False else ST, z=5); ell(ax, c, .33, .55, 0, fc="#F4FAE8", z=5.5, lw=.8); [circ(ax, (c[0] + s * .07, c[1] + .1), .06, fc="white", z=6, lw=.8) for s in (-1, 1)]
    c = (X[1], y); [arcp(ax, c, 2.1, 90 + 72 * k + 36 - 34, 90 + 72 * k + 36 + 34, .15, SEP) for k in range(5)]; ax.plot(*np.array([pt(c, 2.1, a) for a in np.linspace(0, 360, 100)]).T, color=DG, lw=1.2, zorder=3); [arcp(ax, c, 1.6, 90 + 72 * k - 34, 90 + 72 * k + 34, .15, CO) for k in range(5)]; [(AN(pt(c, 1.05, 126 + 72 * k)), L(ax, pt(c, 1.15, 126 + 72 * k), pt(c, 1.55, 126 + 72 * k), c="#B8860B", lw=2)) for k in range(5)]; circ(ax, c, .62, fc=ST, z=5); [ell(ax, pt(c, .3, a), .36, .74, a, fc="#F4FAE8", z=5.5, lw=.8) for a in (35, 215)]; ell(ax, c, .36, .5, 35, fc=ST, z=5.8, lw=.6); [circ(ax, pt(c, .36, a + d), .06, fc="white", z=6, lw=.8) for a in (35, 215) for d in (-38, 0, 38)]
    c = (X[2], y); [arcp(ax, c, 2.0, 90 + 120 * k + 60 - 42, 90 + 120 * k + 60 + 42, .15, CO) for k in range(3)]; [arcp(ax, c, 1.6, 90 + 120 * k - 42, 90 + 120 * k + 42, .15, CO) for k in range(3)]; ax.plot(*np.array([pt(c, 1.8, a) for a in np.linspace(0, 360, 100)]).T, color=GREY, lw=.8, ls=":"); [AN(pt(c, 1.25, 150 + 120 * k)) for k in range(3)]; [AN(pt(c, .98, 90 + 120 * k)) for k in range(3)]; circ(ax, c, .6, fc=ST, z=5); [circ(ax, pt(c, .3, a), .22, fc="#F4FAE8", z=5.5, lw=.8) for a in (90, 210, 330)]; [circ(ax, pt(c, .24, a), .07, fc="white", z=6, lw=.8) for a in (90, 210, 330)]
    lab(ax, "mother axis", (X[0], y + 2.45), (X[0] + 1.6, 7.2)); lab(ax, "standard", (X[0] + .6, y + 1.7), (5.8, 6.2)); lab(ax, "keel", (X[0] + .7, y - 1.15), (5.7, 2.6)); T(ax, X[0], 1.75, "FABACEAE: pea", RED, 11.5); T(ax, X[1], 1.75, "SOLANACEAE: Datura", RED, 11.5); T(ax, X[2], 1.75, "LILIACEAE: onion", RED, 11.5)
    F_ = (("%", r"$K_{(5)}\ C_{1+2+(2)}\ A_{(9)+1}\ G_{1}$"), ("⊕", r"$K_{(5)}\ C_{(5)}\ A_{5}\ G_{(2)}$"), ("⊕", r"$P_{3+3}\ A_{3+3}\ G_{(3)}$"))
    for x, (s, f) in zip(X, F_): ax.text(x - 2.2, 1.0, s + " ⚥", fontfamily="DejaVu Sans", fontsize=11, ha="center", va="center"); t = ax.text(x - 1.7, 1.0, f, fontsize=12.5, ha="left", va="center"); fig.canvas.draw(); b = t.get_window_extent().transformed(ax.transData.inverted()); L(ax, (b.x1 - (.3 if "(" not in f[-7:] else .62) - .22, .72), (b.x1 - (.3 if "(" not in f[-7:] else .62) + .1, .72), lw=1.2)
    [T(ax, a, .25, s, "#333", 10, b=False) for a, s in zip(X, ("bilateral; superior ovary", "radial; petals + stamens joined", "radial; 6 tepals in two whorls"))]; return save(fig, p)


ALL = dict(rootsys=rootsys, store=store, support=support, under=under, subaer=subaer, aerial=aerial, leafp=leafp, comp=comp, lmod=lmod, phyl=phyl, infl=infl, flower=flower, ovary=ovary, aest=aest, stamens=stamens, plac=plac, fruits=fruits, seeds=seeds, fam=fam)
if __name__ == "__main__": test_all(ALL, sys.argv[1], sys.argv[2:])
