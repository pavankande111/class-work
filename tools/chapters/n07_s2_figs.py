"""Diagrams for Notes – Std 10 Science 2, Ch 7 Introduction to Microbiology."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, FancyBboxPatch, Wedge
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE, BROWN = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0", "#8B5A2B"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def lab(ax, t, p, q, fs=8.5):
    ax.annotate(t, xy=p, xytext=q, fontsize=fs, va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))


def chain(ax, items, y, x0=0.0, w=1.75, h=0.85, gap=0.45, fs=8.5, fcs=None):
    xs = []
    for i, t in enumerate(items):
        x = x0 + i * (w + gap); fc = (fcs[i] if fcs else Y)
        box(ax, x, y, w, h, t, fc, fs); xs.append(x)
        if i: arr(ax, (x - gap, y + h / 2), (x, y + h / 2), lw=1.4, ms=12)
    return xs


def overview(path):
    fig, ax = new(10, 4.4)
    box(ax, 3.6, 1.8, 2.8, 0.8, "Industrial\nmicrobiology", P, 10)
    items = [("Dairy products\n(yoghurt, cheese,\nbutter, probiotics)", 0.0, 3.4, B), ("Bread, vinegar,\nsoya sauce,\nbeverages", 3.6, 3.6, B), ("Enzymes, organic\nacids, flavours,\ncolours, gums", 7.2, 3.4, B),
             ("Antibiotics", 0.0, 0.0, G), ("Fuels – methane,\nethanol, hydrogen", 2.5, -0.3, G), ("Pollution control –\nwaste, sewage,\nclean technology", 5.3, -0.3, G), ("Farming – inoculants,\nbio-insecticides", 7.9, 0.0, G)]
    for t, x, y, c in items:
        box(ax, x, y, 2.2, 0.85, t, c, 8.3)
        arr(ax, (5.0, 2.6 if y > 2 else 1.8), (x + 1.1, y if y > 2 else y + 0.85), lw=1.1, ms=10)
    ax.text(5.0, 2.95, "A. fermentation products", fontsize=8.5, color=RED, ha="center", bbox=dict(fc="white", ec="none", pad=1))
    ax.text(5.0, 1.45, "B. waste management, pollution control, etc.", fontsize=8.5, color=RED, ha="center", bbox=dict(fc="white", ec="none", pad=1))
    ax.set_xlim(-0.2, 10.3); ax.set_ylim(-0.5, 4.75); return save(fig, path)


def dairy(path):
    fig, ax = new(10.5, 3.9)
    chain(ax, ["Milk (lactose,\nproteins)", "Pasteurisation\n(kills unwanted\nmicrobes)", "Add lactobacilli\n(inoculant)", "Fermentation:\nlactose →\nlactic acid", "Lactic acid\ncoagulates\nmilk proteins", "Curd / yoghurt,\ncheese, cream"],
          2.6, 0, 1.55, 1.0, 0.27, 8, [B, Y, G, Y, Y, P])
    ax.text(5.2, 2.15, "Flavour compounds also form – e.g. diacetyl (butter flavour); acetaldehyde (yoghurt taste)", ha="center", fontsize=8.5, style="italic")
    ax.text(5.2, 1.6, "Industrial yoghurt", ha="center", fontsize=9.5, fontweight="bold", color=RED)
    chain(ax, ["Milk + condensed\nmilk powder\n(protein)", "Boil, cool to\nwarm", "Add Streptococcus\nthermophilus +\nLactobacillus\ndelbrueckii (1 : 1)", "Streptococcus → lactic\nacid → protein gel\n(dense yoghurt)", "Lactobacilli →\nacetaldehyde\n(taste)", "Add fruit juice;\npasteurise →\nshelf life"],
          0.0, 0, 1.55, 1.25, 0.27, 7.5, [B, Y, G, Y, Y, P])
    ax.set_xlim(-0.1, 11.0); ax.set_ylim(-0.1, 3.7); return save(fig, path)


def cheese(path):
    fig, ax = new(10.5, 3.6)
    steps = ["Tests on milk", "Add colour +\nLactococcus lactis,\nL. cremoris,\nS. thermophilus\n(sourness)", "Add rennet / fungal\nprotease → curd;\nremove whey", "Cut, wash, rub,\nsalt; add microbes,\npigments, flavours", "Press, cut\ninto pieces", "Store for\nripening"]
    chain(ax, steps, 1.9, 0, 1.55, 1.3, 0.27, 7.5, [B, G, Y, Y, Y, P])
    ax.plot([0.3, 10.0], [0.9, 0.9], color=INK, lw=1.5); arr(ax, (9.7, 0.9), (10.3, 0.9))
    for x, t, s in [(0.6, "Fresh – soft", "cottage, cream,\nmozzarella cheese"), (4.6, "3–12 months", "semi-hard\ncheddar cheese"), (8.6, "12–18 months", "very hard\nparmesan cheese")]:
        ax.plot([x, x], [0.8, 1.0], color=INK, lw=1.5); ax.text(x, 1.1, t, ha="center", fontsize=8.5, fontweight="bold"); ax.text(x, 0.6, s, ha="center", fontsize=8, va="top")
    ax.text(10.4, 0.9, "ripening\ntime", fontsize=8, va="center")
    ax.set_xlim(-0.1, 11.1); ax.set_ylim(-0.1, 3.4); return save(fig, path)


def microbes(path):
    fig, ax = new(11, 3.3)
    def rod(x, y, a=0, l=0.55, w=0.16, fc="#B4A7D6"):
        ax.add_patch(FancyBboxPatch((x - l / 2, y - w / 2), l, w, boxstyle=f"round,pad=0,rounding_size={w / 2}", fc=fc, ec=INK, lw=0.8,
                                    transform=matplotlib_rot(ax, x, y, a)))
    # Lactobacillus – rods in short chains
    for i, (x, y, a) in enumerate([(0.4, 2.0, 10), (0.95, 2.1, 10), (1.5, 2.2, 10), (0.6, 1.3, -20), (1.15, 1.1, -20), (1.6, 1.6, 60)]): rod(x, y, a)
    ax.text(1.0, 0.45, "Lactobacillus\n(rods – curd, yoghurt)", ha="center", fontsize=8.5)
    # Streptococcus – chain of cocci
    for k in range(7): ax.add_patch(Circle((2.6 + 0.24 * k, 1.9 + 0.12 * math.sin(k)), 0.12, fc="#93C47D", ec=INK, lw=0.8))
    for k in range(5): ax.add_patch(Circle((2.8 + 0.24 * k, 1.3 + 0.1 * math.cos(k)), 0.12, fc="#93C47D", ec=INK, lw=0.8))
    ax.text(3.35, 0.45, "Streptococcus\n(cocci in chains)", ha="center", fontsize=8.5)
    # Yeast budding
    for (x, y, r) in [(5.0, 1.6, 0.35), (5.38, 1.95, 0.18), (5.45, 1.25, 0.32), (5.75, 1.0, 0.14)]:
        ax.add_patch(Ellipse((x, y), 2 * r, 1.7 * r, fc="#FFE599", ec=INK, lw=0.9)); ax.add_patch(Circle((x, y), r * 0.25, fc="#E69138", ec=INK, lw=0.5))
    ax.text(5.3, 0.45, "Saccharomyces (yeast)\nbudding cells", ha="center", fontsize=8.5)
    # Aspergillus conidial head
    x, y = 7.3, 0.9
    ax.plot([x, x], [y, y + 1.2], color=INK, lw=2); ax.add_patch(Circle((x, y + 1.35), 0.2, fc="#D9D2E9", ec=INK, lw=0.9))
    for a in np.linspace(20, 160, 9):
        r = math.radians(a)
        for k in range(4): ax.add_patch(Circle((x + (0.28 + 0.12 * k) * math.cos(r), y + 1.35 + (0.28 + 0.12 * k) * math.sin(r)), 0.055, fc="#38761D", ec=INK, lw=0.4))
    ax.plot([x - 0.6, x + 0.7], [y, y], color=INK, lw=1.4)
    lab(ax, "conidia (spores)", (x + 0.55, y + 1.85), (x + 0.65, y + 2.3), 7.5); lab(ax, "conidiophore", (x, y + 0.6), (x + 0.35, y + 0.3), 7.5)
    ax.text(7.3, 0.45 - 0.0, "", fontsize=1); ax.text(7.2, 0.3, "Aspergillus (mould)", ha="center", fontsize=8.5)
    # Pseudomonas polar flagellum
    for (x, y, a) in [(9.2, 1.9, 15), (9.4, 1.2, -10)]:
        rod(x, y, a, 0.6, 0.2, "#9FC5E8")
        t = np.linspace(0, 1, 40); fx = x + 0.3 * math.cos(math.radians(a)) + 0.7 * t; fy = y + 0.3 * math.sin(math.radians(a)) + 0.08 * np.sin(14 * t)
        ax.plot(fx, fy, color=INK, lw=0.8)
    ax.text(9.5, 0.45, "Pseudomonas\n(rod, polar flagellum)", ha="center", fontsize=8.5)
    ax.set_xlim(-0.1, 10.8); ax.set_ylim(0.0, 3.3); return save(fig, path)


def matplotlib_rot(ax, x, y, a):
    import matplotlib.transforms as mt
    return mt.Affine2D().rotate_deg_around(x, y, a) + ax.transData


def bread_vinegar(path):
    fig, ax = new(10.5, 3.9)
    ax.text(5.2, 3.55, "Bread", ha="center", fontsize=10, fontweight="bold", color=RED)
    chain(ax, ["Flour + water +\nsalt + baker's yeast\n(S. cerevisiae)", "Dough kept\nwarm", "Yeast ferments sugar\n→ CO₂ + ethanol", "CO₂ bubbles make\ndough rise", "Baking → spongy,\nnutritious bread"],
          2.35, 0.2, 1.8, 1.0, 0.33, 8, [B, Y, G, Y, P])
    ax.text(5.2, 1.65, "Vinegar (4% acetic acid)", ha="center", fontsize=10, fontweight="bold", color=RED)
    chain(ax, ["Fruit juice, molasses,\nmaple syrup, starch", "Yeast\n(S. cerevisiae)\n→ ethanol", "Acetobacter +\nGluconobacter\n→ acetic acid", "Separate; bleach\n(potassium\nferrocyanide)", "Pasteurise + trace\nSO₂ → vinegar"],
          0.3, 0.2, 1.8, 1.05, 0.33, 8, [B, G, G, Y, P])
    ax.set_xlim(0, 10.6); ax.set_ylim(0.1, 3.8); return save(fig, path)


def biogas(path):
    fig, ax = new(9, 4.2)
    ax.fill_between([0, 9], 0, 1.6, color="#E2D3B9", zorder=0); ax.plot([0, 9], [1.6, 1.6], color=BROWN, lw=1.5)
    ax.add_patch(Rectangle((0.5, 1.6), 1.2, 0.8, fc="#F6E3B4", ec=INK, lw=1.1)); ax.text(1.1, 2.55, "Inlet (mixing) tank", ha="center", fontsize=8.5)
    ax.add_patch(Rectangle((0.95, 0.5), 0.3, 1.1, fc="#B45F06", ec=INK, lw=0.8))
    ax.add_patch(Wedge((4.5, 1.0), 1.9, 0, 180, fc="#F9CB9C", ec=INK, lw=1.2)); ax.add_patch(Rectangle((2.6, 0.2), 3.8, 0.8, fc="#B45F06", ec=INK, lw=1.2))
    ax.plot([1.25, 2.6], [0.6, 0.6], color=INK, lw=2.5)
    ax.add_patch(Wedge((4.5, 1.0), 1.9, 0, 180, width=0.0, fc="none")); ax.fill_between(np.linspace(2.7, 6.3, 50), 1.0, 1.0 + 0.95 * np.sqrt(np.clip(1 - ((np.linspace(2.7, 6.3, 50) - 4.5) / 1.8) ** 2, 0, 1)), color="#CFE2F3")
    ax.text(4.5, 0.55, "Slurry (dung + water)\nanaerobic bacteria", ha="center", fontsize=8.5, color="white", fontweight="bold")
    ax.text(4.5, 1.7, "Gas (methane + CO₂)", ha="center", fontsize=8.5)
    ax.plot([4.5, 4.5, 6.8], [2.9, 3.4, 3.4], color=INK, lw=2); arr(ax, (6.8, 3.4), (7.6, 3.4), lw=2); ax.text(7.7, 3.4, "gas to\nkitchen / lamp", fontsize=8.5, va="center")
    ax.add_patch(Rectangle((7.2, 1.6), 1.3, 0.7, fc="#B6D7A8", ec=INK, lw=1.1)); ax.plot([6.4, 7.5], [0.5, 1.6], color=INK, lw=2.5)
    ax.text(7.85, 2.45, "Outlet tank –\nslurry (manure)", ha="center", fontsize=8.5)
    ax.text(3.0, 3.0, "Digester (dome)", ha="center", fontsize=9, fontweight="bold")
    ax.set_xlim(0, 9.2); ax.set_ylim(0, 3.9); return save(fig, path)


def biofuel(path):
    fig, ax = new(9.5, 5.4)
    cx, cy, RX, RY = 4.6, 2.6, 3.3, 2.15
    items = ["Solar energy + CO₂", "Biomass (plants)", "Harvesting", "Threshing", "Cellulose / sugar", "Conversion of\ncellulose to glucose", "Fermentation →\nliquid fuel (ethanol)", "Biofuel burnt →\nCO₂ released"]
    pts = []
    for i, t in enumerate(items):
        a = math.radians(90 - i * 45); x, y = cx + RX * math.cos(a), cy + RY * math.sin(a); pts.append((x, y))
        box(ax, x - 0.95, y - 0.3, 1.9, 0.6, t, G if i < 2 else (P if i > 5 else Y), 8)
    for i in range(8):
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 8]
        f = 0.36; arr(ax, (x1 + f * (x2 - x1), y1 + f * (y2 - y1)), (x2 - f * (x2 - x1), y2 - f * (y2 - y1)), GREEN, 1.5, ms=12)
    ax.text(cx, cy, "Biofuel cycle\n(renewable;\nCO₂ is recycled)", ha="center", va="center", fontsize=9.5, fontweight="bold", color=GREEN)
    ax.set_xlim(0.2, 9.0); ax.set_ylim(0.1, 5.1); return save(fig, path)


def landfill(path):
    fig, ax = new(9, 4.0)
    ax.fill_between([0, 9], 0, 2.6, color="#E2D3B9"); ax.plot([0, 9], [2.6, 2.6], color=BROWN, lw=1.4)
    pit = [(1.5, 2.6), (2.3, 0.6), (6.7, 0.6), (7.5, 2.6)]
    ax.add_patch(Polygon(pit, closed=False, fc="none", ec=BLUE, lw=3))
    cols = ["#7F6000", "#A0522D", "#7F6000", "#A0522D", "#7F6000"]
    for k, yb in enumerate(np.linspace(0.65, 2.25, 5)):
        h = 0.32; xl = 2.3 - 0.8 * (yb - 0.6) / 2.0; xr = 6.7 + 0.8 * (yb - 0.6) / 2.0; xl2 = 2.3 - 0.8 * (yb + h - 0.6) / 2.0; xr2 = 6.7 + 0.8 * (yb + h - 0.6) / 2.0
        ax.add_patch(Polygon([(xl + 0.05, yb), (xr - 0.05, yb), (xr2 - 0.05, yb + h), (xl2 + 0.05, yb + h)], closed=True, fc="#BF9000" if k % 2 == 0 else "#D9C08F", ec="none"))
    ax.add_patch(Polygon([(1.3, 2.6), (7.7, 2.6), (7.2, 3.0), (1.8, 3.0)], closed=True, fc="#6B4F2A", ec=INK, lw=1))
    ax.plot([4.5, 4.5], [1.2, 3.6], color=GREY, lw=4); ax.text(4.65, 3.55, "Methane gas vent", fontsize=8.5)
    ax.plot([2.3, 6.7], [0.55, 0.55], color="#0B5394", lw=2, ls="--"); ax.plot([6.7, 8.2, 8.2], [0.55, 0.55, 3.0], color="#0B5394", lw=2)
    ax.add_patch(Rectangle((0.5, 0.0), 0.25, 3.0, fc="white", ec=INK, lw=1)); ax.text(0.62, 3.15, "Well to monitor\nground water", fontsize=8, ha="center")
    lab(ax, "Soil cover (sealed with soil slurry)", (3.0, 2.85), (1.2, 3.65)); lab(ax, "Layers of compressed garbage +\nsoil, saw dust, leafy waste", (5.5, 1.6), (6.0, 1.3))
    lab(ax, "Plastic sheet\nlining", (2.0, 1.3), (0.9, 1.0), 8); ax.text(8.3, 3.05, "Collection of\nsewage (leachate)", fontsize=8)
    ax.set_xlim(0, 9.4); ax.set_ylim(-0.05, 3.9); return save(fig, path)


def sewage(path):
    fig, ax = new(10, 3.6)
    box(ax, 0, 1.3, 1.7, 0.9, "Domestic / city\nsewage", B, 8.5)
    box(ax, 2.3, 1.3, 2.4, 0.9, "Processing unit: microbes\ndecompose carbon compounds,\nkill pathogens (cholera, typhoid)", Y, 7.8)
    arr(ax, (1.7, 1.75), (2.3, 1.75))
    outs = [("Methane + CO₂ → fuel (biogas)", 3.0, G), ("Sludge → fertiliser", 1.95, G), ("Treated water → safe for river,\ngardening, irrigation (cleaning)", 0.85, G), ("Phenol-oxidising bacteria\nbreak xenobiotic chemicals", -0.2, P)]
    for t, y, c in outs:
        box(ax, 6.0, y, 3.4, 0.75, t, c, 8.2); arr(ax, (4.7, 1.75), (6.0, y + 0.37), lw=1.1)
    ax.set_xlim(-0.1, 9.6); ax.set_ylim(-0.4, 3.9); return save(fig, path)


def clean(path):
    fig, ax = new(10.5, 4.6)
    box(ax, 4.0, 2.0, 2.4, 0.8, "Microbes in\nclean technology", P, 9.5)
    items = [("Oil spill (hydrocarbons)", "Pseudomonas, Alcanivorax\n(HCB) → CO₂ + H₂O", 0.0, 3.6), ("PET plastic", "Ideonella sakaiensis,\nVibrio", 3.9, 3.9), ("Rubber", "Actinomycetes, Streptomyces,\nNocardia, Actinoplanes", 7.6, 3.6),
             ("Acid rain / mine acid (H₂SO₄)", "Acidiphilium,\nAcidithiobacillus ferrooxidans", 0.0, 0.0), ("Uranium salts (soluble)", "Geobacter → insoluble salts", 3.9, -0.3), ("Sulphur in fuels; metal leaching", "Desulphurising microbes;\nthiobacilli, sulphobacilli", 7.6, 0.0)]
    for t, m, x, y in items:
        box(ax, x, y, 2.8, 0.95, f"{t}\n{m}", G if y > 2 else Y, 7.6)
        arr(ax, (5.2, 2.8 if y > 2 else 2.0), (x + 1.4, y if y > 2 else y + 0.95), lw=1.0, ms=10)
    ax.set_xlim(-0.1, 10.5); ax.set_ylim(-0.4, 5.0); return save(fig, path)


def xanthan(path):
    fig, ax = new(9.5, 3.8)
    box(ax, 3.6, 1.5, 2.3, 0.9, "Xanthan gum\n(Xanthomonas – starch,\nmolasses)", P, 8.5)
    uses = ["Ice cream, pudding,\nchocolate, milk shake", "Instant soups, sauces\n(thickener)", "Pigments, textile\npigments", "Fertilisers,\nweedicides", "Tooth paste", "High quality paper"]
    pos = [(0.0, 3.0), (3.6, 3.2), (7.2, 3.0), (0.0, 0.0), (3.6, -0.2), (7.2, 0.0)]
    for t, (x, y) in zip(uses, pos):
        box(ax, x, y, 2.3, 0.75, t, Y, 8); arr(ax, (4.75, 2.4 if y > 1 else 1.5), (x + 1.15, y if y > 1 else y + 0.75), lw=1, ms=10)
    ax.set_xlim(-0.1, 9.6); ax.set_ylim(-0.3, 4.1); return save(fig, path)


ALL = dict(overview=overview, dairy=dairy, cheese=cheese, microbes=microbes, bread_vinegar=bread_vinegar, biogas=biogas, biofuel=biofuel, landfill=landfill,
           sewage=sewage, clean=clean, xanthan=xanthan)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): f(os.path.join(out, k + ".png"))
    print("ok", len(ALL))
