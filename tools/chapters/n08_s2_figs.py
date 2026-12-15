"""Diagrams for Notes – Std 10 Science 2, Ch 8 Cell Biology and Biotechnology."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, FancyBboxPatch, Wedge, Arc
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE, BROWN = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0", "#8B5A2B"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"
SKIN = "#F4D6B0"


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def lab(ax, t, p, q, fs=8.5):
    ax.annotate(t, xy=p, xytext=q, fontsize=fs, va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))


def flask(ax, x, y, s=1.0, content=None):
    pts = [(x - 0.12 * s, y + 1.0 * s), (x - 0.12 * s, y + 0.6 * s), (x - 0.5 * s, y), (x + 0.5 * s, y), (x + 0.12 * s, y + 0.6 * s), (x + 0.12 * s, y + 1.0 * s)]
    ax.add_patch(Polygon([(x - 0.42 * s, y + 0.12 * s), (x + 0.42 * s, y + 0.12 * s), (x + 0.26 * s, y + 0.35 * s), (x - 0.26 * s, y + 0.35 * s)], closed=True, fc="#FFF2CC", ec="none"))
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=INK, lw=1.1); ax.plot([x - 0.5 * s, x + 0.5 * s], [y, y], color=INK, lw=1.1)
    ax.add_patch(Rectangle((x - 0.15 * s, y + 1.0 * s), 0.3 * s, 0.12 * s, fc="#D9D9D9", ec=INK, lw=0.8))
    if content == "explant": ax.add_patch(Rectangle((x - 0.1 * s, y + 0.35 * s), 0.2 * s, 0.1 * s, fc=GREEN, ec=INK, lw=0.6))
    if content == "callus":
        for dx, dy in [(-0.12, 0.4), (0, 0.45), (0.12, 0.4), (-0.06, 0.5), (0.06, 0.5)]: ax.add_patch(Circle((x + dx * s, y + dy * s), 0.07 * s, fc="#E2EFDA", ec=INK, lw=0.5))
    if content == "plantlet":
        ax.plot([x, x], [y + 0.35 * s, y + 0.8 * s], color=GREEN, lw=1.5)
        for sg in (-1, 1): ax.add_patch(Ellipse((x + sg * 0.1 * s, y + 0.72 * s), 0.18 * s, 0.08 * s, angle=sg * 30, fc="#93C47D", ec=INK, lw=0.5))
        for a in (-60, -90, -120): ax.plot([x, x + 0.12 * s * math.cos(math.radians(a))], [y + 0.35 * s, y + 0.35 * s + 0.12 * s * math.sin(math.radians(a))], color=BROWN, lw=0.8)


def plant_pot(ax, x, y, s=1.0, big=False):
    ax.add_patch(Polygon([(x - 0.35 * s, y + 0.5 * s), (x + 0.35 * s, y + 0.5 * s), (x + 0.25 * s, y), (x - 0.25 * s, y)], closed=True, fc="#C55A11", ec=INK, lw=0.9))
    h = 1.1 if big else 0.7
    ax.plot([x, x], [y + 0.5 * s, y + (0.5 + h) * s], color=GREEN, lw=2)
    for k in range(3 if big else 2):
        for sg in (-1, 1): ax.add_patch(Ellipse((x + sg * 0.17 * s, y + (0.75 + 0.3 * k) * s), 0.32 * s, 0.13 * s, angle=sg * 25, fc="#93C47D", ec=INK, lw=0.6))


def tissueculture(path):
    fig, ax = new(11, 3.4)
    # mother plant
    plant_pot(ax, 0.5, 0.8, 1.0, True); ax.add_patch(Circle((0.67, 1.85), 0.12, fc="none", ec=RED, lw=1.2))
    steps = [(0.5, "1. Explant (small\npiece of plant /\nmeristem) taken"), (2.3, "2. Sterilised and\nplaced on nutrient\nmedium (agar)"), (4.1, "3. Callus – mass of\nundifferentiated\ncells"),
             (5.9, "4. Shoots and roots\nform (plantlets) –\nhormones"), (7.7, "5. Hardening –\nplantlets shifted\nto pots"), (9.6, "6. Transferred to\nfield / nursery")]
    flask(ax, 2.3, 0.8, 1.1, "explant"); flask(ax, 4.1, 0.8, 1.1, "callus"); flask(ax, 5.9, 0.8, 1.1, "plantlet"); plant_pot(ax, 7.7, 0.8, 1.0); plant_pot(ax, 9.3, 0.8, 0.9, True); plant_pot(ax, 10.0, 0.8, 0.9, True)
    for (x, t) in steps: ax.text(x, 0.65, t, ha="center", va="top", fontsize=8)
    for x in (1.15, 2.95, 4.75, 6.55, 8.35): arr(ax, (x, 1.4), (x + 0.5, 1.4), lw=1.4, ms=12)
    ax.set_xlim(-0.2, 10.7); ax.set_ylim(-0.35, 2.6); return save(fig, path)


def stemsources(path):
    fig, ax = new(10.5, 4.0)
    # zygote -> morula -> blastocyst
    ax.add_patch(Circle((0.6, 2.5), 0.4, fc="#FCE4EC", ec=INK, lw=1)); ax.add_patch(Circle((0.6, 2.5), 0.1, fc="#E06666", ec=INK, lw=0.6)); ax.text(0.6, 1.9, "Zygote", ha="center", fontsize=8.5)
    arr(ax, (1.05, 2.5), (1.55, 2.5))
    for dx, dy in [(-0.14, 0.14), (0.14, 0.14), (-0.14, -0.14), (0.14, -0.14), (0, 0.24), (0, -0.24), (0.24, 0), (-0.24, 0)]:
        ax.add_patch(Circle((2.0 + dx, 2.5 + dy), 0.16, fc="#FCE4EC", ec=INK, lw=0.7))
    ax.text(2.0, 1.9, "Mass of similar\ncells (morula)", ha="center", fontsize=8.5, va="top"); arr(ax, (2.45, 2.5), (2.95, 2.5))
    cx, cy = 3.8, 2.5
    ax.add_patch(Circle((cx, cy), 0.75, fc="#DDEBF7", ec=INK, lw=1))
    for a in np.linspace(0, 2 * np.pi, 22, endpoint=False): ax.add_patch(Ellipse((cx + 0.68 * math.cos(a), cy + 0.68 * math.sin(a)), 0.2, 0.12, angle=math.degrees(a) + 90, fc="#F4CCCC", ec=INK, lw=0.5))
    for dx, dy in [(-0.25, 0.35), (-0.05, 0.4), (0.15, 0.37), (-0.15, 0.2), (0.05, 0.22), (-0.32, 0.15)]: ax.add_patch(Circle((cx + dx, cy + dy), 0.1, fc="#E06666", ec=INK, lw=0.5))
    lab(ax, "Inner cell mass =\nembryonic stem cells", (cx - 0.1, cy + 0.32), (cx + 1.0, cy + 1.25)); lab(ax, "Blastocoel (cavity)", (cx + 0.1, cy - 0.25), (cx + 1.0, cy - 0.25)); lab(ax, "Trophoblast", (cx + 0.5, cy - 0.5), (cx + 1.0, cy - 0.85))
    ax.text(cx, 1.45, "Blastocyst (5th–7th day)", ha="center", fontsize=9, fontweight="bold")
    ax.text(0.0, 4.35, "A. Embryonic stem cells – pluripotent (taken before 14th day)", ha="left", fontsize=9, fontweight="bold", color=RED)
    # adult sources
    ax.text(8.3, 4.35, "B. Adult stem cells – sources", ha="center", fontsize=9, fontweight="bold", color=RED)
    for i, (t, c) in enumerate([("Red bone marrow", "#F4CCCC"), ("Adipose connective tissue (fat)", Y), ("Blood", "#EA9999"), ("Umbilical cord blood (at birth)", B)]):
        box(ax, 6.8, 2.8 - i * 0.75, 3.0, 0.55, t, c, 8.5)
    ax.set_xlim(0, 10.2); ax.set_ylim(0.0, 4.6); return save(fig, path)


def stempotential(path):
    fig, ax = new(9.5, 4.6)
    cx, cy = 4.7, 2.3
    ax.add_patch(Circle((cx, cy), 0.55, fc="#FFE599", ec=INK, lw=1.2)); ax.add_patch(Circle((cx, cy), 0.18, fc="#E69138", ec=INK, lw=0.8)); ax.text(cx, cy - 0.85, "Stem cell", ha="center", fontsize=9.5, fontweight="bold")
    ax.add_patch(Arc((cx, cy + 0.75), 0.8, 0.8, theta1=200, theta2=-20, lw=1.3, color=GREEN)); arr(ax, (cx + 0.37, cy + 0.6), (cx + 0.3, cy + 0.52), GREEN, 1.3)
    ax.text(cx, cy + 1.3, "self-renewal\n(can replicate themselves)", ha="center", fontsize=8.5, color=GREEN)
    cells = [("Neurons (brain)", 1.0, 3.8), ("Bone cells\n(osteocytes)", 0.6, 2.2), ("Blood cells", 1.0, 0.6), ("Heart muscle", 8.4, 3.8), ("Liver cells\n(hepatocytes)", 8.8, 2.2), ("Intestine / skin\ncells", 8.4, 0.6)]
    for t, x, y in cells:
        box(ax, x - 0.85, y - 0.32, 1.7, 0.64, t, G, 8.2); arr(ax, (cx + (0.5 if x > cx else -0.5), cy + (y - cy) * 0.25), (x + (-0.88 if x > cx else 0.88), y), lw=1.1, ms=10)
    ax.text(cx, 0.1, "Can be transformed into other types of cells (differentiation) → tissues → organs", ha="center", fontsize=8.5, style="italic")
    ax.set_xlim(-0.4, 9.8); ax.set_ylim(-0.1, 4.4); return save(fig, path)


def donation(path):
    fig, ax = new(6.5, 5.6)
    x = 3.0
    ax.add_patch(Circle((x, 4.6), 0.45, fc=SKIN, ec=INK, lw=1)); ax.add_patch(Rectangle((x - 0.15, 4.05), 0.3, 0.15, fc=SKIN, ec=INK, lw=0.8))
    ax.add_patch(FancyBboxPatch((x - 0.85, 1.6), 1.7, 2.5, boxstyle="round,pad=0,rounding_size=0.35", fc=SKIN, ec=INK, lw=1))
    for sg in (-1, 1):
        ax.add_patch(FancyBboxPatch((x + sg * 0.95 - 0.15, 1.8), 0.3, 2.2, boxstyle="round,pad=0,rounding_size=0.12", fc=SKIN, ec=INK, lw=1))
        ax.add_patch(FancyBboxPatch((x + sg * 0.4 - 0.2, 0.0), 0.4, 1.7, boxstyle="round,pad=0,rounding_size=0.15", fc=SKIN, ec=INK, lw=1))
        ax.add_patch(Ellipse((x + sg * 0.17, 4.7), 0.16, 0.09, fc="white", ec=INK, lw=0.6)); ax.add_patch(Circle((x + sg * 0.17, 4.7), 0.03, fc=INK))
        ax.add_patch(Ellipse((x + sg * 0.38, 3.45), 0.55, 0.85, fc="#F4B6C2", ec=INK, lw=0.7))
        ax.add_patch(Ellipse((x + sg * 0.45, 2.3), 0.22, 0.35, fc="#A61C00", ec=INK, lw=0.6))
    ax.add_patch(Ellipse((x + 0.08, 3.25), 0.35, 0.42, fc="#CC0000", ec=INK, lw=0.7)); ax.add_patch(Ellipse((x - 0.25, 2.75), 0.85, 0.4, fc="#8B4513", ec=INK, lw=0.7))
    ax.add_patch(Ellipse((x + 0.25, 2.55), 0.6, 0.16, fc="#F9CB9C", ec=INK, lw=0.6))
    ax.plot([x + 0.4, x + 0.4], [0.25, 1.5], color="white", lw=3)
    L = [("Eyes (cornea)", (x - 0.17, 4.7), (0.0, 5.05)), ("Heart, heart valves", (x + 0.1, 3.25), (4.4, 4.2)), ("Lungs", (x - 0.45, 3.5), (0.0, 3.9)), ("Liver", (x - 0.4, 2.75), (0.0, 2.9)),
         ("Pancreas", (x + 0.35, 2.55), (4.4, 3.0)), ("Kidneys", (x + 0.48, 2.3), (4.4, 2.2)), ("Bone", (x + 0.4, 0.9), (4.4, 1.0)), ("Skin", (x - 1.05, 2.5), (0.0, 1.7))]
    for t, p, q in L: lab(ax, t, p, q, 9)
    ax.set_xlim(-0.1, 6.1); ax.set_ylim(-0.1, 5.3); return save(fig, path)


def plasmid(ax, x, y, r, gap=None, insert=None):
    if gap is None:
        ax.add_patch(Circle((x, y), r, fc="none", ec=BLUE, lw=3))
    else:
        ax.add_patch(Arc((x, y), 2 * r, 2 * r, theta1=gap[1], theta2=gap[0] + 360, color=BLUE, lw=3))
    if insert:
        ax.add_patch(Arc((x, y), 2 * r, 2 * r, theta1=insert[0], theta2=insert[1], color=RED, lw=3.5))


def insulin(path):
    fig, ax = new(11, 3.9)
    # human cell with gene
    ax.add_patch(Ellipse((0.8, 2.4), 1.4, 1.1, fc=P, ec=INK, lw=1)); ax.add_patch(Circle((0.8, 2.4), 0.3, fc="#D5A6BD", ec=INK, lw=0.8))
    ax.plot([0.6, 1.0], [2.4, 2.4], color=RED, lw=3); ax.text(0.8, 1.65, "Human cell –\ninsulin gene (DNA)", ha="center", fontsize=8, va="top")
    # bacterium with plasmid
    ax.add_patch(FancyBboxPatch((0.1, -0.1), 1.4, 0.75, boxstyle="round,pad=0,rounding_size=0.35", fc="#DDEBF7", ec=INK, lw=1)); plasmid(ax, 1.05, 0.27, 0.17)
    t = np.linspace(0, 1, 40); ax.plot(0.3 + 0.5 * t, 0.3 + 0.08 * np.sin(10 * t), color=INK, lw=0.8)
    ax.text(0.8, -0.3, "Bacterium (E. coli)\nwith plasmid", ha="center", fontsize=8, va="top")
    # cut
    arr(ax, (1.6, 2.4), (2.4, 2.4)); arr(ax, (1.6, 0.3), (2.4, 0.3)); ax.text(2.0, 2.6, "restriction\nenzyme", ha="center", fontsize=7.5); ax.text(2.0, 0.5, "restriction\nenzyme", ha="center", fontsize=7.5)
    ax.plot([2.7, 3.2], [2.4, 2.4], color=RED, lw=4); ax.text(2.95, 2.0, "insulin gene\n(cut out)", ha="center", fontsize=8, va="top")
    plasmid(ax, 2.95, 0.4, 0.4, gap=(80, 100)); ax.text(2.95, -0.25, "plasmid opened", ha="center", fontsize=8)
    arr(ax, (3.4, 2.2), (4.2, 1.4)); arr(ax, (3.5, 0.5), (4.2, 1.0)); ax.text(3.4, 1.25, "DNA ligase\n(join)", ha="center", fontsize=7.5)
    plasmid(ax, 4.85, 1.2, 0.5, gap=(70, 110), insert=(70, 110)); ax.text(4.85, 0.4, "Recombinant DNA\n(plasmid + human gene)", ha="center", fontsize=8, va="top")
    arr(ax, (5.5, 1.2), (6.2, 1.2))
    ax.add_patch(FancyBboxPatch((6.3, 0.85), 1.4, 0.75, boxstyle="round,pad=0,rounding_size=0.35", fc="#DDEBF7", ec=INK, lw=1)); plasmid(ax, 7.0, 1.22, 0.2, insert=(60, 120))
    ax.text(7.0, 0.65, "Transformed\nbacterium", ha="center", fontsize=8, va="top"); arr(ax, (7.8, 1.2), (8.4, 1.2))
    for i in range(3):
        for j in range(2):
            ax.add_patch(FancyBboxPatch((8.5 + 0.5 * i, 0.9 + 0.45 * j), 0.42, 0.3, boxstyle="round,pad=0,rounding_size=0.14", fc="#DDEBF7", ec=INK, lw=0.6))
    ax.text(9.2, 0.65, "Multiply in\nfermenter", ha="center", fontsize=8, va="top"); arr(ax, (10.1, 1.2), (10.5, 1.2))
    ax.text(10.6, 1.2, "Human\ninsulin\n(purified)", fontsize=8.5, va="center", fontweight="bold", color=RED)
    ax.set_xlim(-0.1, 11.4); ax.set_ylim(-0.75, 3.1); return save(fig, path)


def btcotton(path):
    fig, ax = new(11, 2.4)
    steps = ["Bacillus\nthuringiensis\n(soil bacterium)", "Bt gene (for\ninsect-killing\ntoxin) isolated", "Gene inserted in\ncotton cell genome\n(rDNA technique)", "Transgenic Bt\ncotton – toxin in\nleaves and bolls", "Bollworm eats\nleaf → toxin\ndestroys its gut", "Bollworm dies;\nless pesticide\nneeded"]
    cols = [B, Y, Y, G, O, G]
    for i, (t, c) in enumerate(zip(steps, cols)):
        x = i * 1.85; box(ax, x, 0.3, 1.6, 1.1, t, c, 8)
        if i: arr(ax, (x - 0.25, 0.85), (x, 0.85), lw=1.4, ms=12)
    ax.set_xlim(-0.1, 11.0); ax.set_ylim(0.1, 1.6); return save(fig, path)


def potato(path):
    fig, ax = new(11, 2.4)
    steps = ["Isolation of desired\ngene from human\npathogen", "Gene put into a\nplant virus", "Virus infects pieces\nof potato leaves", "Entire plant grown\nfrom leaf pieces\n(has pathogen gene)", "Transgenic potato\nmakes antigen", "Eating RAW potato →\nimmunity (cholera,\nE. coli diseases)"]
    cols = [B, Y, Y, G, G, P]
    for i, (t, c) in enumerate(zip(steps, cols)):
        x = i * 1.85; box(ax, x, 0.3, 1.6, 1.1, t, c, 7.8)
        if i: arr(ax, (x - 0.25, 0.85), (x, 0.85), lw=1.4, ms=12)
    ax.set_xlim(-0.1, 11.0); ax.set_ylim(0.1, 1.6); return save(fig, path)


def sheep(ax, x, y, s, fc, face):
    for dx in (-0.35, -0.15, 0.15, 0.35): ax.plot([x + dx * s, x + dx * s], [y - 0.25 * s, y - 0.7 * s], color=INK, lw=2)
    ax.add_patch(Ellipse((x, y), 1.1 * s, 0.7 * s, fc=fc, ec=INK, lw=1))
    for k in range(8): ax.add_patch(Circle((x - 0.4 * s + 0.11 * s * k, y + 0.3 * s), 0.08 * s, fc=fc, ec=INK, lw=0.4))
    ax.add_patch(Ellipse((x + 0.65 * s, y + 0.2 * s), 0.35 * s, 0.25 * s, fc=face, ec=INK, lw=1))
    ax.add_patch(Circle((x + 0.7 * s, y + 0.25 * s), 0.025 * s, fc="white" if face != "white" else INK))


def cloning(path):
    fig, ax = new(11, 4.0)
    sheep(ax, 0.9, 3.0, 1.0, "white", "white"); ax.text(0.9, 2.05, "Finn Dorset sheep\n(white face)", ha="center", fontsize=8.5, va="top")
    sheep(ax, 0.9, 0.85, 1.0, "white", "#222"); ax.text(0.9, -0.05, "Scottish sheep\n(black face)", ha="center", fontsize=8.5, va="top")
    ax.add_patch(Ellipse((3.0, 3.0), 0.7, 0.5, fc=P, ec=INK, lw=1)); ax.add_patch(Circle((3.0, 3.0), 0.13, fc=PURPLE, ec=INK, lw=0.7))
    ax.text(3.0, 2.55, "Udder cell (somatic)\n→ nucleus taken", ha="center", fontsize=8, va="top"); arr(ax, (1.7, 3.0), (2.6, 3.0))
    ax.add_patch(Circle((3.0, 0.9), 0.35, fc="#FFF2CC", ec=INK, lw=1)); ax.add_patch(Circle((3.1, 1.0), 0.09, fc="none", ec=INK, lw=0.7, ls="--"))
    ax.text(3.0, 0.45, "Ovum – nucleus\nremoved (enucleated)", ha="center", fontsize=8, va="top"); arr(ax, (1.7, 0.9), (2.6, 0.9))
    arr(ax, (3.4, 2.8), (4.4, 2.1)); arr(ax, (3.4, 1.1), (4.4, 1.7))
    ax.add_patch(Circle((4.9, 1.9), 0.38, fc="#FFF2CC", ec=INK, lw=1)); ax.add_patch(Circle((4.9, 1.9), 0.13, fc=PURPLE, ec=INK, lw=0.7))
    ax.text(4.9, 1.35, "Fusion (electric\npulse) – no sperm", ha="center", fontsize=8, va="top"); arr(ax, (5.35, 1.9), (6.0, 1.9))
    for dx, dy in [(-0.12, 0.12), (0.12, 0.12), (-0.12, -0.12), (0.12, -0.12)]: ax.add_patch(Circle((6.45 + dx, 1.9 + dy), 0.13, fc="#FFF2CC", ec=INK, lw=0.7))
    ax.text(6.45, 1.45, "Embryo", ha="center", fontsize=8, va="top"); arr(ax, (6.8, 1.9), (7.4, 1.9))
    sheep(ax, 8.0, 1.9, 0.8, "white", "#222"); ax.text(8.0, 1.05, "Implanted in uterus\nof Scottish sheep\n(surrogate mother)", ha="center", fontsize=8, va="top")
    arr(ax, (8.75, 1.9), (9.4, 1.9)); sheep(ax, 10.0, 1.9, 0.75, "white", "white")
    ax.text(10.0, 1.05, "‘Dolly’ – clone,\nlike Finn Dorset\n(5th July 1996)", ha="center", fontsize=8.5, va="top", fontweight="bold", color=RED)
    ax.set_xlim(0.1, 10.8); ax.set_ylim(-0.6, 3.6); return save(fig, path)


def fingerprint(path):
    fig, ax = new(9, 4.0)
    lanes = ["Crime-\nscene\nsample", "Sus-\npect 1", "Sus-\npect 2", "Sus-\npect 3", "", "Mother", "Child", "Man A", "Man B"]
    rng = np.random.default_rng(7)
    bands = {0: [0.8, 1.3, 1.9, 2.4, 3.0], 2: [0.8, 1.3, 1.9, 2.4, 3.0], 1: [0.6, 1.5, 2.1, 2.7, 3.2], 3: [0.9, 1.1, 1.7, 2.6, 3.3],
             5: [0.7, 1.2, 2.0, 2.8], 6: [0.7, 1.6, 2.0, 2.5, 2.8, 3.1], 7: [1.6, 2.5, 3.1, 0.95], 8: [1.0, 1.8, 2.3, 3.0]}
    ax.add_patch(Rectangle((-0.2, 0.3), 9.0, 3.3, fc="#1F3864", ec=INK, lw=1))
    for i, t in enumerate(lanes):
        if i == 4: continue
        x = i * 0.95 + 0.3
        ax.add_patch(Rectangle((x - 0.3, 3.4), 0.6, 0.12, fc="#333", ec="none"))
        for yb in bands[i]: ax.add_patch(Rectangle((x - 0.3, 3.6 - yb), 0.6, 0.09, fc="#FFD966", ec="none"))
        ax.text(x, 0.15, t, ha="center", va="top", fontsize=8)
    ax.plot([4.1, 4.1], [0.3, 3.6], color="white", lw=1, ls="--")
    ax.text(1.75, 3.85, "Forensic: suspect 2 matches", ha="center", fontsize=9, fontweight="bold", color=RED)
    ax.text(6.5, 3.85, "Paternity: child's bands come from\nmother + Man A (father)", ha="center", fontsize=9, fontweight="bold", color=RED)
    ax.set_xlim(-0.3, 8.9); ax.set_ylim(-0.75, 4.3); return save(fig, path)


def bioremed(path):
    fig, ax = new(10, 4.4)
    box(ax, 3.8, 1.8, 2.4, 0.8, "Bioremediation\n(phyto-remediation)", P, 9.5)
    items = [("Pseudomonas →\nhydrocarbon / oil pollutants", 0.0, 3.5), ("Fern Pteris vittata →\nabsorbs arsenic", 3.8, 3.7), ("GM Indian mustard →\nabsorbs selenium", 7.6, 3.5),
             ("Sunflower →\nuranium and arsenic", 0.0, 0.0), ("Deinococcus radiodurans (GM)\n→ radioactive debris", 3.8, -0.2), ("Alfalfa, clover, rye grass\n→ phyto-remediation", 7.6, 0.0)]
    for t, x, y in items:
        box(ax, x, y, 2.5, 0.85, t, G if y > 2 else Y, 8)
        arr(ax, (5.0, 2.6 if y > 2 else 1.8), (x + 1.25, y if y > 2 else y + 0.85), lw=1, ms=10)
    ax.set_xlim(-0.1, 10.2); ax.set_ylim(-0.3, 4.65); return save(fig, path)


def revolutions(path):
    fig, ax = new(10.5, 3.0)
    data = [("Green revolution", "Food grains – dwarf high-yielding\nwheat and rice, fertilisers,\npesticides, water management", "Dr. Norman Borlaug (USA)\nDr. M. S. Swaminathan (India)", "#C6E0B4"),
            ("White revolution", "Milk and milk products –\ncooperative dairy movement,\nAnand (Gujarat)", "Dr. Verghese Kurien", "#F2F2F2"),
            ("Blue revolution", "Fish, shrimp, lobster and other\naquatic organisms – pisciculture;\n‘Nil-Kranti Mission-2016’", "Government of India\n(50–100% subsidy)", "#BDD7EE")]
    for i, (t, w, p, c) in enumerate(data):
        x = i * 3.55
        box(ax, x, 1.9, 3.3, 0.6, t, c, 10); box(ax, x, 0.75, 3.3, 1.05, w, "white", 8, False); box(ax, x, 0.0, 3.3, 0.65, p, c, 8)
    ax.set_xlim(-0.1, 10.6); ax.set_ylim(-0.1, 2.6); return save(fig, path)


def beebox(path):
    fig, ax = new(8, 3.6)
    ax.add_patch(Rectangle((0.5, 0.3), 2.4, 0.25, fc="#8B5A2B", ec=INK, lw=1)); ax.add_patch(Rectangle((0.6, 0.55), 2.2, 1.3, fc="#E3C08D", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((0.6, 1.85), 2.2, 0.9, fc="#E3C08D", ec=INK, lw=1.1)); ax.add_patch(Polygon([(0.45, 2.75), (2.95, 2.75), (2.85, 3.0), (0.55, 3.0)], closed=True, fc="#7F6000", ec=INK, lw=1))
    ax.add_patch(Rectangle((1.4, 0.55), 0.6, 0.1, fc=INK)); ax.plot([0.6, 2.8], [1.85, 1.85], color=INK, lw=1.5, ls="--")
    lab(ax, "Roof (cover)", (2.0, 2.9), (3.3, 3.3)); lab(ax, "Super chamber – honey\nstored in frames", (2.6, 2.3), (3.3, 2.5)); lab(ax, "Queen excluder", (2.4, 1.85), (3.3, 1.8))
    lab(ax, "Brood chamber – queen,\neggs, larvae", (2.5, 1.2), (3.3, 1.15)); lab(ax, "Entrance", (1.7, 0.6), (3.3, 0.55)); lab(ax, "Stand / bottom board", (2.6, 0.4), (3.3, 0.05))
    # frame
    ax.add_patch(Rectangle((6.0, 0.6), 1.8, 1.9, fc="none", ec=BROWN, lw=3))
    for i in range(7):
        for j in range(6):
            cx, cy = 6.25 + 0.22 * i + (0.11 if j % 2 else 0), 0.85 + 0.27 * j
            if cx < 7.65: ax.add_patch(Polygon([(cx + 0.12 * math.cos(math.radians(a)), cy + 0.12 * math.sin(math.radians(a))) for a in range(30, 390, 60)], closed=True, fc="#FFD966", ec="#BF9000", lw=0.6))
    ax.text(6.9, 0.25, "Frame with comb\n(honey taken by\nextractor – hive safe)", ha="center", fontsize=8, va="top")
    ax.set_xlim(0.3, 8.0); ax.set_ylim(-0.5, 3.3); return save(fig, path)


ALL = dict(tissueculture=tissueculture, stemsources=stemsources, stempotential=stempotential, donation=donation, insulin=insulin, btcotton=btcotton, potato=potato,
           cloning=cloning, fingerprint=fingerprint, bioremed=bioremed, revolutions=revolutions, beebox=beebox)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): f(os.path.join(out, k + ".png"))
    print("ok", len(ALL))
