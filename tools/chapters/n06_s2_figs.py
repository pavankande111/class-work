"""Diagrams for Notes – Std 10 Science 2, Ch 6 Animal Classification (self-drawn schematic sketches)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, Wedge, FancyBboxPatch
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE, BROWN = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0", "#8B5A2B"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"
SKIN = "#F4D6B0"


def lab(ax, t, p, q, fs=8.5, ha=None):
    kw = dict(ha=ha) if ha else {}
    ax.annotate(t, xy=p, xytext=q, fontsize=fs, va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY), **kw)


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def ttl(ax, x, y, t, fs=9.5):
    ax.text(x, y, t, ha="center", fontsize=fs, fontweight="bold")


# ======================= charts =======================
def kingdoms(path):
    fig, ax = new(9, 3.6)
    box(ax, 3.3, 3.0, 2.6, 0.6, "Living organisms", Y, 10)
    box(ax, 0.6, 1.7, 2.6, 0.6, "Unicellular organisms", B, 9)
    box(ax, 6.0, 1.7, 2.6, 0.6, "Multicellular organisms", G, 9)
    arr(ax, (4.3, 3.0), (2.0, 2.3)); arr(ax, (4.9, 3.0), (7.2, 2.3))
    for i, (t, x) in enumerate([("Kingdom:\nMonera", 0.0), ("Kingdom:\nProtista", 1.9)]):
        box(ax, x, 0.2, 1.6, 0.8, t, "#F2F2F2", 8.5); arr(ax, (1.9, 1.7), (x + 0.8, 1.0))
    for t, x in [("Kingdom:\nPlantae", 4.6), ("Kingdom:\nFungi", 6.5), ("Kingdom:\nAnimalia", 8.4)]:
        box(ax, x, 0.2, 1.6, 0.8, t, P if "Animalia" in t else "#F2F2F2", 8.5); arr(ax, (7.3, 1.7), (x + 0.8, 1.0))
    ax.text(2.7, -0.25, "(blank in Fig. 6.1 = Protista)", ha="center", fontsize=8, color=RED)
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.45, 3.75); return save(fig, path)


def conventional(path):
    fig, ax = new(10, 6.2)
    box(ax, 0, 2.6, 1.6, 0.9, "Kingdom:\nAnimalia", P, 9)
    box(ax, 2.2, 4.4, 1.9, 0.7, "Sub-kingdom:\nNon-chordates", Y, 8.5)
    box(ax, 2.2, 1.0, 1.9, 0.7, "Sub-kingdom:\nChordates", G, 8.5)
    arr(ax, (1.6, 3.2), (2.2, 4.7)); arr(ax, (1.6, 2.9), (2.2, 1.35))
    phy = ["Protozoa", "Porifera", "Cnidaria", "Platyhelminthes", "Aschelminthes", "Annelida", "Arthropoda", "Mollusca", "Echinodermata", "Hemichordata"]
    for i, p in enumerate(phy):
        c, r = i // 5, i % 5; x, y = 4.8 + c * 2.4, 5.6 - r * 0.42
        ax.text(x, y, f"{i + 1}. {p}", fontsize=8.5, va="center")
    ax.text(4.75, 6.05, "10 phyla", fontsize=8.5, color=RED, fontweight="bold"); arr(ax, (4.1, 4.75), (4.7, 4.75))
    box(ax, 4.7, 1.0, 1.7, 0.7, "Phylum:\nChordata", G, 8.5); arr(ax, (4.1, 1.35), (4.7, 1.35))
    for i, s in enumerate(["1. Urochordata", "2. Cephalochordata", "3. Vertebrata"]):
        ax.text(7.0, 2.1 - i * 0.6, s, fontsize=8.5, va="center"); arr(ax, (6.4, 1.35), (6.95, 2.1 - i * 0.6), lw=1)
    ax.text(7.0, 2.55, "Sub-phyla", fontsize=8.5, color=RED, fontweight="bold")
    for i, s in enumerate(["1. Cyclostomata", "2. Pisces", "3. Amphibia", "4. Reptilia", "5. Aves", "6. Mammalia"]):
        ax.text(9.25, 1.9 - i * 0.42, s, fontsize=8.5, va="center")
    ax.text(9.25, 2.35, "Classes", fontsize=8.5, color=RED, fontweight="bold"); arr(ax, (8.55, 0.9), (9.2, 0.9), lw=1)
    ax.set_xlim(-0.1, 10.9); ax.set_ylim(-0.6, 6.3); return save(fig, path)


def newchart(path):
    fig, ax = new(10.5, 6.3)
    box(ax, 0, 2.6, 1.6, 1.1, "Kingdom:\nAnimalia\n(multicellular,\nno cell wall)", P, 8)
    box(ax, 2.1, 4.6, 1.6, 0.6, "Cellular grade", Y, 8.5); box(ax, 2.1, 1.6, 1.6, 0.9, "Tissue / organ /\norgan-system\ngrade", Y, 8)
    arr(ax, (1.6, 3.4), (2.1, 4.9)); arr(ax, (1.6, 2.9), (2.1, 2.05))
    box(ax, 4.2, 4.6, 1.6, 0.6, "Asymmetrical", B, 8.5); arr(ax, (3.7, 4.9), (4.2, 4.9))
    box(ax, 4.2, 3.2, 1.6, 0.6, "Radial symmetry", B, 8.5); box(ax, 4.2, 1.2, 1.6, 0.6, "Bilateral symmetry", B, 8.5)
    arr(ax, (3.7, 2.2), (4.2, 3.5)); arr(ax, (3.7, 1.9), (4.2, 1.5))
    box(ax, 6.3, 2.4, 1.7, 0.5, "Acoelomate", G, 8.5); box(ax, 6.3, 1.25, 1.7, 0.5, "Pseudocoelomate", G, 8.5); box(ax, 6.3, -0.4, 1.7, 0.5, "Eucoelomate", G, 8.5)
    arr(ax, (5.8, 1.6), (6.3, 2.6)); arr(ax, (5.8, 1.5), (6.3, 1.5)); arr(ax, (5.8, 1.35), (6.3, -0.15))
    ph = [("1. Porifera", 4.9), ("2. Cnidaria", 3.5), ("3. Platyhelminthes", 2.65), ("4. Aschelminthes", 1.5)]
    for t, y in ph: ax.text(8.6, y, t, fontsize=9, va="center", fontweight="bold")
    arr(ax, (5.8, 4.9), (8.5, 4.9), lw=1); arr(ax, (5.8, 3.5), (8.5, 3.5), lw=1); arr(ax, (8.0, 2.65), (8.5, 2.65), lw=1); arr(ax, (8.0, 1.5), (8.5, 1.5), lw=1)
    eu = ["5. Annelida", "6. Arthropoda", "7. Mollusca", "8. Echinodermata", "9. Hemichordata", "10. Chordata"]
    for i, t in enumerate(eu):
        y = 0.75 - i * 0.38; ax.text(8.6, y, t, fontsize=9, va="center", fontweight="bold"); arr(ax, (8.0, -0.15), (8.5, y), lw=0.8)
    ax.text(5.0, 5.55, "Body organization  →  Symmetry  →  Body cavity  →  Phylum", ha="center", fontsize=9.5, color=RED, fontweight="bold")
    ax.set_xlim(-0.1, 10.6); ax.set_ylim(-1.5, 5.8); return save(fig, path)


# ======================= general chordate =======================
def chordate(path):
    fig, ax = new(9, 3.4)
    t = np.linspace(0, 1, 60)
    top = np.c_[0.3 + 7.7 * t, 1.6 + 0.85 * np.sin(np.pi * t ** 0.8)]
    bot = np.c_[0.3 + 7.7 * t, 1.6 - 0.75 * np.sin(np.pi * t ** 0.8)]
    ax.add_patch(Polygon([(7.4, 1.6), (8.8, 2.4), (8.8, 0.8)], closed=True, fc="#FDEBD3", ec=INK, lw=1.3))   # tail fin
    bodyp = Polygon(np.r_[top, bot[::-1]], closed=True, fc="#FDEBD3", ec=INK, lw=1.3); ax.add_patch(bodyp)
    ax.add_patch(Rectangle((0.8, 1.75), 7.6, 0.14, fc="#BFBFBF", ec=INK, lw=0.9))                         # notochord
    ax.plot([1.0, 7.9], [2.06, 2.06], color=BLUE, lw=4, solid_capstyle="round"); ax.plot([1.0, 7.9], [2.06, 2.06], color="white", lw=1.2)  # hollow nerve cord
    for k in range(6): ax.plot([1.4 + 0.25 * k, 1.55 + 0.25 * k], [1.2, 1.55], color=RED, lw=1.4)        # gill slits
    ax.add_patch(Ellipse((2.6, 1.0), 0.45, 0.3, fc="#E06666", ec=INK, lw=0.8))                          # heart ventral
    ax.plot([0.35, 6.6], [1.38, 1.0], color=BROWN, lw=1.3); ax.plot(6.6, 1.0, "o", ms=3, color=BROWN)
    for x in np.arange(3.6, 7.0, 0.45): ax.plot([x, x + 0.18, x], [2.25, 1.6, 0.98], color="#D9A066", lw=0.6)[0].set_clip_path(bodyp)
    lab(ax, "Notochord (dorsal supporting rod)", (3.0, 1.82), (1.6, 3.2)); lab(ax, "Dorsal hollow nerve cord", (6.5, 2.06), (6.2, 2.85))
    lab(ax, "Mouth", (0.35, 1.4), (-0.6, 2.2)); lab(ax, "Pharyngeal gill slits", (1.8, 1.3), (0.2, 0.2)); lab(ax, "Heart (ventral)", (2.6, 0.9), (2.4, -0.05))
    lab(ax, "Anus", (6.6, 1.0), (6.0, 0.15)); lab(ax, "Post-anal tail / tail fin", (8.4, 1.3), (7.6, -0.1)); lab(ax, "Muscle blocks", (4.5, 2.35), (4.6, 3.0))
    ax.set_xlim(-0.8, 9.6); ax.set_ylim(-0.3, 3.5); return save(fig, path)


# ======================= small reusable animals =======================
def amoeba(ax, x, y, s=1.0):
    a = np.linspace(0, 2 * np.pi, 200); r = s * (0.7 + 0.18 * np.sin(5 * a) + 0.08 * np.cos(3 * a))
    ax.add_patch(Polygon(np.c_[x + r * np.cos(a), y + 0.8 * r * np.sin(a)], closed=True, fc="#E8F4E0", ec=INK, lw=1))
    ax.add_patch(Circle((x + 0.1 * s, y), 0.17 * s, fc="#9FC5E8", ec=INK, lw=0.8)); ax.add_patch(Circle((x - 0.3 * s, y + 0.2 * s), 0.1 * s, fc="white", ec=INK, lw=0.6))


def sycon(ax, x, y, s=1.0, labels=False):
    # vase: outer wall, inner spongocoel
    out = [(x - 0.55 * s, y), (x - 0.75 * s, y + 1.2 * s), (x - 0.6 * s, y + 2.4 * s), (x - 0.35 * s, y + 2.8 * s),
           (x + 0.35 * s, y + 2.8 * s), (x + 0.6 * s, y + 2.4 * s), (x + 0.75 * s, y + 1.2 * s), (x + 0.55 * s, y)]
    ax.add_patch(Polygon(out, closed=True, fc="#F6E3B4", ec=INK, lw=1.1))
    inn = [(x - 0.3 * s, y + 0.35 * s), (x - 0.45 * s, y + 1.3 * s), (x - 0.33 * s, y + 2.4 * s), (x - 0.25 * s, y + 2.8 * s),
           (x + 0.25 * s, y + 2.8 * s), (x + 0.33 * s, y + 2.4 * s), (x + 0.45 * s, y + 1.3 * s), (x + 0.3 * s, y + 0.35 * s)]
    ax.add_patch(Polygon(inn, closed=True, fc="#DDEBF7", ec=INK, lw=0.9))
    for k in range(9): ax.plot([x - 0.25 * s + k * 0.0625 * s, x - 0.3 * s + k * 0.075 * s], [y + 2.8 * s, y + 3.05 * s], color=INK, lw=0.6)  # spicule fringe
    for yy in np.linspace(y + 0.6 * s, y + 2.2 * s, 5):
        for sg in (-1, 1):
            xo = x + sg * (0.66 * s - 0.05 * s * abs(yy - y - 1.2 * s)); ax.add_patch(Circle((xo, yy), 0.05 * s, fc="white", ec=INK, lw=0.6))
    if labels:
        arr(ax, (x, y + 2.9 * s), (x, y + 3.7 * s), BLUE, 1.4); ax.text(x + 0.12 * s, y + 3.55 * s, "water out", fontsize=7.5, color=BLUE)
        for sg in (-1, 1): arr(ax, (x + sg * 1.25 * s, y + 1.65 * s), (x + sg * 0.72 * s, y + 1.65 * s), BLUE, 1.2)
        lab(ax, "Osculum (outlet)", (x + 0.2 * s, y + 2.85 * s), (x + 0.9 * s, y + 3.3 * s)); lab(ax, "Spicules", (x - 0.3 * s, y + 3.0 * s), (x - 1.9 * s, y + 3.3 * s))
        lab(ax, "Ostia (pores) – water in", (x + 0.68 * s, y + 1.2 * s), (x + 1.0 * s, y + 0.8 * s)); lab(ax, "Spongocoel", (x, y + 1.0 * s), (x - 2.0 * s, y + 0.5 * s))
        lab(ax, "Body wall", (x - 0.6 * s, y + 2.0 * s), (x - 2.0 * s, y + 2.3 * s))


def collar_cell(ax, x, y, s=1.0):
    ax.add_patch(Ellipse((x, y), 0.5 * s, 0.7 * s, fc="#F6E3B4", ec=INK, lw=0.9)); ax.add_patch(Circle((x, y - 0.1 * s), 0.1 * s, fc="#9FC5E8", ec=INK, lw=0.6))
    ax.plot([x - 0.18 * s, x - 0.12 * s], [y + 0.3 * s, y + 0.75 * s], color=INK, lw=0.8); ax.plot([x + 0.18 * s, x + 0.12 * s], [y + 0.3 * s, y + 0.75 * s], color=INK, lw=0.8)
    yy = np.linspace(y + 0.3 * s, y + 1.2 * s, 30); ax.plot(x + 0.06 * s * np.sin(12 * (yy - y) / s), yy, color=RED, lw=0.9)


def hydra(ax, x, y, s=1.0, labels=False):
    body = [(x - 0.18 * s, y), (x - 0.28 * s, y + 1.2 * s), (x - 0.3 * s, y + 2.2 * s), (x - 0.18 * s, y + 2.6 * s),
            (x + 0.18 * s, y + 2.6 * s), (x + 0.3 * s, y + 2.2 * s), (x + 0.28 * s, y + 1.2 * s), (x + 0.18 * s, y)]
    ax.add_patch(Polygon(body, closed=True, fc="#D9EAD3", ec=INK, lw=1.1)); ax.add_patch(Ellipse((x, y), 0.45 * s, 0.14 * s, fc="#B6D7A8", ec=INK, lw=0.8))
    ax.add_patch(Polygon([(x - 0.18 * s, y + 2.6 * s), (x, y + 2.85 * s), (x + 0.18 * s, y + 2.6 * s)], closed=True, fc="#D9EAD3", ec=INK, lw=1))
    for ang in [-70, -40, -12, 12, 40, 70]:
        a = math.radians(ang); t = np.linspace(0, 1, 30)
        px = x + np.sin(a) * 1.3 * s * t + 0.12 * s * np.sin(6 * t) * np.cos(a); py = y + 2.72 * s + np.cos(a) * 1.1 * s * t
        ax.plot(px, py, color=GREEN, lw=2.2 * s, solid_capstyle="round")
    ax.add_patch(Polygon([(x + 0.29 * s, y + 0.9 * s), (x + 0.75 * s, y + 1.35 * s), (x + 0.8 * s, y + 1.5 * s), (x + 0.6 * s, y + 1.45 * s), (x + 0.28 * s, y + 1.15 * s)], closed=True, fc="#D9EAD3", ec=INK, lw=0.9))
    for k in range(3): ax.plot([x + 0.78 * s, x + (0.95 + 0.1 * k) * s], [y + 1.48 * s, y + (1.7 + 0.05 * k) * s], color=GREEN, lw=1.2)
    for yy in (y + 2.05 * s, y + 2.3 * s):
        ax.add_patch(Polygon([(x - 0.29 * s, yy - 0.08 * s), (x - 0.42 * s, yy), (x - 0.29 * s, yy + 0.08 * s)], closed=True, fc="#F4CCCC", ec=INK, lw=0.7))
    ax.add_patch(Ellipse((x - 0.3 * s, y + 1.25 * s), 0.22 * s, 0.35 * s, fc="#FFE599", ec=INK, lw=0.8))
    if labels:
        lab(ax, "Tentacles", (x + 0.8 * s, y + 3.5 * s), (x + 1.4 * s, y + 3.6 * s)); lab(ax, "Mouth (on hypostome)", (x + 0.05 * s, y + 2.82 * s), (x + 1.5 * s, y + 2.75 * s))
        lab(ax, "Testes", (x - 0.4 * s, y + 2.2 * s), (x - 1.6 * s, y + 2.4 * s)); lab(ax, "Ovary", (x - 0.4 * s, y + 1.25 * s), (x - 1.6 * s, y + 1.3 * s))
        lab(ax, "New bud", (x + 0.7 * s, y + 1.3 * s), (x + 1.2 * s, y + 0.9 * s)); lab(ax, "Body (polyp)", (x + 0.2 * s, y + 0.6 * s), (x + 1.0 * s, y + 0.3 * s))
        lab(ax, "Basal disc", (x - 0.2 * s, y), (x - 1.6 * s, y + 0.15 * s))


def jellyfish(ax, x, y, s=1.0, labels=False):
    ax.add_patch(Wedge((x, y), 1.0 * s, 0, 180, fc="#D5E8F7", ec=INK, lw=1.1))
    ax.add_patch(Wedge((x, y), 0.65 * s, 0, 180, fc="none", ec=GREY, lw=0.6, ls="--"))
    for xx in np.linspace(x - 0.95 * s, x + 0.95 * s, 11):
        t = np.linspace(0, 1, 20); ax.plot(xx + 0.05 * s * np.sin(10 * t), y - 1.2 * s * t, color=BLUE, lw=0.6)
    for dx in (-0.2, 0.0, 0.2):
        t = np.linspace(0, 1, 30); ax.plot(x + dx * s + 0.12 * s * np.sin(8 * t + dx * 10), y - 1.3 * s * t, color=PURPLE, lw=3 * s, solid_capstyle="round")
    if labels:
        lab(ax, "Bell (umbrella)", (x + 0.5 * s, y + 0.7 * s), (x + 1.2 * s, y + 1.0 * s)); lab(ax, "Tentacles (with cnidoblasts)", (x + 0.85 * s, y - 0.8 * s), (x + 1.2 * s, y - 0.5 * s))
        lab(ax, "Oral arms", (x + 0.15 * s, y - 1.0 * s), (x + 1.2 * s, y - 1.25 * s)); lab(ax, "Mouth (below)", (x, y - 0.05 * s), (x - 2.0 * s, y - 0.3 * s))


def planaria(ax, x, y, s=1.0, labels=False):
    t = np.linspace(0, np.pi, 80); L, W = 2.6 * s, 0.45 * s
    w = W * np.sin(t) ** 0.6 * (1 + 0.25 * np.exp(-((t - 0.35) / 0.12) ** 2))
    xs = x + L * t / np.pi
    ax.add_patch(Polygon(np.r_[np.c_[xs, y + w], np.c_[xs[::-1], y - w[::-1]]], closed=True, fc="#E6D3C3", ec=INK, lw=1.1))
    for sg in (-1, 1): ax.add_patch(Circle((x + 0.35 * s, y + sg * 0.12 * s), 0.05 * s, fc=INK))
    ax.plot([x + 1.0 * s, x + 1.55 * s], [y, y], color=BROWN, lw=3 * s, solid_capstyle="round"); ax.add_patch(Circle((x + 1.55 * s, y), 0.05 * s, fc="white", ec=INK, lw=0.6))
    for xx in np.linspace(x + 0.6 * s, x + 2.3 * s, 7):
        for sg in (-1, 1): ax.plot([xx, xx + 0.08 * s], [y + sg * 0.12 * s, y + sg * 0.3 * s], color="#C9A27E", lw=0.8)
    if labels:
        lab(ax, "Eye spots", (x + 0.35 * s, y + 0.14 * s), (x - 0.3 * s, y + 0.85 * s)); lab(ax, "Auricle (head)", (x + 0.3 * s, y - 0.4 * s), (x - 0.4 * s, y - 0.9 * s))
        lab(ax, "Pharynx", (x + 1.2 * s, y), (x + 1.0 * s, y + 0.85 * s)); lab(ax, "Mouth (ventral)", (x + 1.55 * s, y), (x + 1.7 * s, y - 0.85 * s))
        lab(ax, "Branched intestine", (x + 2.0 * s, y + 0.25 * s), (x + 2.4 * s, y + 0.8 * s))


def human(ax, x, y, s=1.0, labels=False):
    ax.add_patch(Circle((x, y + 2.7 * s), 0.35 * s, fc=SKIN, ec=INK, lw=1)); ax.add_patch(Rectangle((x - 0.12 * s, y + 2.25 * s), 0.24 * s, 0.15 * s, fc=SKIN, ec=INK, lw=0.8))
    ax.add_patch(FancyBboxPatch((x - 0.75 * s, y), 1.5 * s, 2.3 * s, boxstyle=f"round,pad=0,rounding_size={0.3 * s}", fc=SKIN, ec=INK, lw=1))
    for sg in (-1, 1): ax.add_patch(Ellipse((x + sg * 0.33 * s, y + 1.75 * s), 0.45 * s, 0.75 * s, fc="#F4B6C2", ec=INK, lw=0.7))
    ax.add_patch(Ellipse((x + 0.05 * s, y + 1.55 * s), 0.3 * s, 0.38 * s, fc="#CC0000", ec=INK, lw=0.7))
    ax.add_patch(Ellipse((x - 0.3 * s, y + 1.05 * s), 0.65 * s, 0.35 * s, fc="#8B4513", ec=INK, lw=0.7))
    ax.add_patch(Ellipse((x + 0.3 * s, y + 1.0 * s), 0.4 * s, 0.3 * s, fc="#F9CB9C", ec=INK, lw=0.7))
    t = np.linspace(0, 6 * np.pi, 200); ax.plot(x + 0.38 * s * np.sin(t) * (1 - t / 30), y + 0.45 * s + 0.25 * s * np.cos(1.5 * t) * 0.6, color="#E69138", lw=1.4)
    if labels:
        lab(ax, "Lungs", (x - 0.45 * s, y + 1.9 * s), (x - 1.6 * s, y + 2.2 * s)); lab(ax, "Heart", (x + 0.1 * s, y + 1.55 * s), (x + 1.1 * s, y + 1.9 * s))
        lab(ax, "Liver", (x - 0.4 * s, y + 1.05 * s), (x - 1.6 * s, y + 1.1 * s)); lab(ax, "Stomach", (x + 0.35 * s, y + 1.0 * s), (x + 1.1 * s, y + 1.2 * s))
        lab(ax, "Intestine", (x + 0.2 * s, y + 0.5 * s), (x + 1.1 * s, y + 0.4 * s)); lab(ax, "Brain (in cranium)", (x, y + 2.8 * s), (x + 0.6 * s, y + 3.3 * s))


def grades(path):
    fig, ax = new(11, 3.4)
    amoeba(ax, 0.8, 1.4, 0.75); sycon(ax, 3.0, 0.3, 0.6); hydra(ax, 5.2, 0.1, 0.62); planaria(ax, 6.8, 1.4, 0.9); human(ax, 10.1, 0.1, 0.62)
    for x, t, e in [(0.8, "Protoplasmic grade", "Amoeba (unicellular)"), (3.0, "Cellular grade", "Sycon – no tissues"), (5.2, "Cell–tissue grade", "Hydra, jellyfish"),
                    (8.0, "Tissue–organ grade", "Planaria (flatworm)"), (10.1, "Organ–system grade", "Crab, frog, human")]:
        ax.text(x, -0.35, t, ha="center", fontsize=9, fontweight="bold"); ax.text(x, -0.7, e, ha="center", fontsize=8, style="italic")
    ax.set_xlim(-0.2, 11.2); ax.set_ylim(-0.9, 3.3); return save(fig, path)


def humanfig(path):
    fig, ax = new(4.5, 3.8); human(ax, 0, 0, 1.0, True); ax.set_xlim(-2.4, 2.6); ax.set_ylim(-0.2, 3.5); return save(fig, path)


# ======================= symmetry, germ layers, coelom =======================
def starfish_shape(ax, x, y, R, r, fc="#F6B26B", ec=INK, lw=1.1, rot=90):
    pts = []
    for k in range(10):
        a = math.radians(rot + 36 * k); rr = R if k % 2 == 0 else r; pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, joinstyle="round"))


def butterfly(ax, x, y, s=1.0):
    for sg in (-1, 1):
        ax.add_patch(Ellipse((x + sg * 0.55 * s, y + 0.35 * s), 0.95 * s, 0.85 * s, angle=sg * 25, fc="#F9CB9C", ec=INK, lw=0.9))
        ax.add_patch(Ellipse((x + sg * 0.42 * s, y - 0.45 * s), 0.65 * s, 0.7 * s, angle=-sg * 20, fc="#FFE599", ec=INK, lw=0.9))
        ax.add_patch(Circle((x + sg * 0.6 * s, y + 0.4 * s), 0.1 * s, fc=INK))
        ax.plot([x + sg * 0.04 * s, x + sg * 0.3 * s], [y + 0.75 * s, y + 1.2 * s], color=INK, lw=0.8); ax.add_patch(Circle((x + sg * 0.3 * s, y + 1.2 * s), 0.04 * s, fc=INK))
    ax.add_patch(Ellipse((x, y), 0.14 * s, 1.5 * s, fc="#7F6000", ec=INK, lw=0.8))


def symmetry(path):
    fig, ax = new(10, 3.4)
    a = np.linspace(0, 2 * np.pi, 200); r = 1.0 + 0.25 * np.sin(3 * a + 0.4) + 0.15 * np.cos(5 * a) + 0.1 * np.sin(2 * a)
    ax.add_patch(Polygon(np.c_[1.4 + r * np.cos(a), 1.5 + 1.1 * r * np.sin(a)], closed=True, fc="#F6E3B4", ec=INK, lw=1.1))
    for p in [(1.0, 1.8), (1.7, 2.1), (1.5, 1.1), (1.9, 1.5), (1.1, 1.2)]: ax.add_patch(Circle(p, 0.07, fc="white", ec=INK, lw=0.6))
    ax.text(1.4, -0.2, "Asymmetrical\n(some sponges) – no plane gives\ntwo equal halves", ha="center", fontsize=8.5, va="top")
    starfish_shape(ax, 5.0, 1.5, 1.25, 0.5)
    for k in range(5):
        a1 = math.radians(90 + 72 * k); ax.plot([5.0 + 1.45 * math.cos(a1), 5.0 - 1.45 * math.cos(a1)], [1.5 + 1.45 * math.sin(a1), 1.5 - 1.45 * math.sin(a1)], color=RED, lw=0.9, ls="--")
    ax.text(5.0, -0.2, "Radial symmetry (star fish)\n5 planes through the central axis\ngive equal halves", ha="center", fontsize=8.5, va="top")
    butterfly(ax, 8.6, 1.5, 1.1); ax.plot([8.6, 8.6], [-0.05, 3.0], color=RED, lw=1.1, ls="--")
    ax.text(8.6, -0.2, "Bilateral symmetry (insects, fish, frog,\nbirds, human) – only ONE plane\ngives two equal halves", ha="center", fontsize=8.5, va="top")
    ax.set_xlim(-0.2, 10.6); ax.set_ylim(-1.2, 3.1); return save(fig, path)


def germ(path):
    fig, ax = new(8, 3.6)
    for x, layers, name in [(1.8, [("Ectoderm", "#9FC5E8", 1.3), ("Mesoglea (non-living\n'dead' layer)", "#EEEEEE", 1.08), ("Endoderm", "#F9CB9C", 0.98), ("", "white", 0.68)], "Diploblastic (Cnidaria)"),
                            (6.6, [("Ectoderm", "#9FC5E8", 1.3), ("Mesoderm", "#B6D7A8", 1.08), ("Endoderm", "#F9CB9C", 0.8), ("", "white", 0.5)], "Triploblastic (most other animals)")]:
        for t, c, r in layers: ax.add_patch(Circle((x, 1.7), r, fc=c, ec=INK, lw=0.9))
        ax.text(x, 0.0, name, ha="center", fontsize=9.5, fontweight="bold")
    lab(ax, "Ectoderm", (1.8 - 1.2, 2.2), (-0.4, 3.2)); lab(ax, "Mesoglea (non-living\n'dead' layer)", (1.8 + 1.03, 2.0), (2.8, 3.25)); lab(ax, "Endoderm", (1.8 + 0.85, 1.4), (3.1, 0.7))
    lab(ax, "Gut cavity", (1.8, 1.7), (0.4, 0.4))
    lab(ax, "Ectoderm", (6.6 - 1.2, 2.2), (4.9, 3.2)); lab(ax, "Mesoderm", (6.6 + 0.95, 2.1), (8.0, 3.0)); lab(ax, "Endoderm", (6.6 + 0.65, 1.4), (8.0, 0.8))
    ax.set_xlim(-0.6, 9.0); ax.set_ylim(-0.3, 3.5); return save(fig, path)


def coelom(path):
    fig, ax = new(10, 3.8)
    E, M, N, C = "#9FC5E8", "#B6D7A8", "#F9CB9C", "#FFF2CC"
    # acoelomate
    x = 1.6
    for c, r in [(E, 1.3), (M, 1.12), (N, 0.55), ("white", 0.35)]: ax.add_patch(Circle((x, 1.8), r, fc=c, ec=INK, lw=0.9))
    ax.text(x, 0.1, "Acoelomate", ha="center", fontsize=9.5, fontweight="bold"); ax.text(x, -0.25, "Porifera, Cnidaria, Platyhelminthes", ha="center", fontsize=8)
    # pseudocoelomate
    x = 5.0
    for c, r in [(E, 1.3), (M, 1.12), (C, 0.95), (N, 0.55), ("white", 0.35)]: ax.add_patch(Circle((x, 1.8), r, fc=c, ec=INK, lw=0.9))
    ax.text(x, 0.1, "Pseudocoelomate", ha="center", fontsize=9.5, fontweight="bold"); ax.text(x, -0.25, "Aschelminthes (Ascaris)", ha="center", fontsize=8)
    lab(ax, "Pseudocoelom (not lined\nby mesoderm on gut side)", (x + 0.75, 1.6), (x + 0.9, 3.45), 8)
    # eucoelomate
    x = 8.4
    for c, r in [(E, 1.3), (M, 1.12), (C, 0.95), (M, 0.72), (N, 0.55), ("white", 0.35)]: ax.add_patch(Circle((x, 1.8), r, fc=c, ec=INK, lw=0.9))
    ax.text(x, 0.1, "Eucoelomate (true coelom)", ha="center", fontsize=9.5, fontweight="bold"); ax.text(x, -0.25, "Annelida onwards … Chordata", ha="center", fontsize=8)
    lab(ax, "Coelom – cavity inside\nmesoderm (lined on both sides)", (x + 0.85, 1.5), (x + 0.4, 3.45), 8)
    # legend
    for i, (c, t) in enumerate([(E, "Ectoderm"), (M, "Mesoderm"), (N, "Endoderm"), (C, "Body cavity"), ("white", "Gut")]):
        ax.add_patch(Rectangle((0.2 + i * 1.9, -1.0), 0.3, 0.22, fc=c, ec=INK, lw=0.7)); ax.text(0.6 + i * 1.9, -0.89, t, fontsize=8.5, va="center")
    ax.set_xlim(0, 10.6); ax.set_ylim(-1.2, 3.8); return save(fig, path)


# ======================= phylum sketches =======================
def porifera(path):
    fig, ax = new(8, 4.4)
    sycon(ax, 2.6, 0.2, 1.0, True); ttl(ax, 2.6, -0.4, "Sycon (L.S.) – water current")
    collar_cell(ax, 6.8, 2.2, 1.1); ttl(ax, 6.8, 0.9, "Collar cell (choanocyte)")
    lab(ax, "Flagellum", (6.85, 3.2), (7.4, 3.6)); lab(ax, "Collar", (6.65, 2.9), (5.6, 3.3)); lab(ax, "Nucleus", (6.8, 2.1), (5.6, 1.6))
    ax.set_xlim(0.2, 8.3); ax.set_ylim(-0.6, 4.1); return save(fig, path)


def cnidaria(path):
    fig, ax = new(9, 4.6)
    hydra(ax, 2.0, 0.3, 1.0, True); ttl(ax, 2.0, -0.35, "Hydra (polyp – cylindrical)")
    jellyfish(ax, 6.4, 2.6, 1.0, True); ttl(ax, 6.4, -0.35, "Jellyfish – Aurelia (medusa – umbrella)")
    ax.set_xlim(0.2, 9.6); ax.set_ylim(-0.6, 4.3); return save(fig, path)


def platy(path):
    fig, ax = new(10, 3.6)
    planaria(ax, 0.3, 2.3, 1.05, True); ttl(ax, 1.7, 0.95, "Planaria (free living)")
    # liver fluke
    x, y = 5.3, 2.0
    t = np.linspace(0, 2 * np.pi, 100); ax.add_patch(Polygon(np.c_[x + 0.55 * np.cos(t) * (1 + 0.3 * np.sin(t)), y + 1.0 * np.sin(t)], closed=True, fc="#E6B8AF", ec=INK, lw=1.1))
    ax.add_patch(Polygon([(x - 0.15, y + 0.85), (x, y + 1.35), (x + 0.15, y + 0.85)], closed=True, fc="#E6B8AF", ec=INK, lw=1.0))
    ax.add_patch(Circle((x, y + 1.2), 0.08, fc="white", ec=INK, lw=0.8)); ax.add_patch(Circle((x, y + 0.6), 0.12, fc="white", ec=INK, lw=0.8))
    ax.add_patch(Circle((x, y + 0.85), 0.04, fc=INK)); ax.add_patch(Circle((x, y - 0.95), 0.04, fc=INK))
    lab(ax, "Oral sucker (mouth)", (x, y + 1.2), (x + 0.5, y + 1.55), 8); lab(ax, "Genital aperture", (x, y + 0.85), (x - 1.6, y + 1.3), 8)
    lab(ax, "Ventral sucker", (x, y + 0.6), (x + 0.75, y + 0.65), 8); lab(ax, "Leaf-like body", (x + 0.4, y - 0.3), (x + 0.75, y - 0.2), 8); lab(ax, "Excretory pore", (x, y - 0.95), (x + 0.5, y - 1.2), 8)
    ttl(ax, x, 0.25, "Liver fluke (endoparasite)")
    # tapeworm
    x0 = 7.6; ax.add_patch(Circle((x0 + 0.15, 3.15), 0.15, fc="#FFF2CC", ec=INK, lw=0.9))
    for a in range(0, 360, 40): ax.plot([x0 + 0.15 + 0.15 * math.cos(math.radians(a)), x0 + 0.15 + 0.22 * math.cos(math.radians(a))], [3.15 + 0.15 * math.sin(math.radians(a)), 3.15 + 0.22 * math.sin(math.radians(a))], color=INK, lw=0.6)
    yy = 3.0; w = 0.08
    for k in range(16):
        h = 0.06 + 0.012 * k; w = min(0.08 + 0.022 * k, 0.4)
        ax.add_patch(Rectangle((x0 + 0.15 - w / 2, yy - h), w, h, fc="#FFF2CC", ec=INK, lw=0.6)); yy -= h
    lab(ax, "Scolex (hooks + suckers)", (x0 + 0.3, 3.2), (x0 + 0.7, 3.4), 8); lab(ax, "Proglottids (segments)", (x0 + 0.3, 1.6), (x0 + 0.7, 1.9), 8)
    ttl(ax, x0 + 0.5, 0.25, "Tapeworm (endoparasite)")
    ax.set_xlim(-0.6, 10.2); ax.set_ylim(0.1, 3.75); return save(fig, path)


def worm(ax, x, y, L, W, fc, seg=False, curl=0.0, ec=INK, n=60):
    t = np.linspace(0, 1, n); cx = x + L * t; cy = y + curl * np.sin(np.pi * t) * 0 + 0 * t
    w = W * np.sin(np.pi * np.clip(t, 0.02, 0.98)) ** 0.35
    return t, cx, cy, w


def aschel(path):
    fig, ax = new(9, 3.2)
    # female: long straight
    t = np.linspace(0, 1, 120); L = 7.0; x0, y0 = 0.5, 2.3
    w = 0.16 * np.sin(np.pi * np.clip(t, 0.01, 0.99)) ** 0.4
    ax.add_patch(Polygon(np.r_[np.c_[x0 + L * t, y0 + w], np.c_[x0 + L * t[::-1], y0 - w[::-1]]], closed=True, fc="#F4CCCC", ec=INK, lw=1))
    ax.plot(x0 + 0.02, y0, "o", ms=3, color=INK); ax.plot(x0 + 0.33 * L, y0 - 0.12, "o", ms=2.5, color=INK); ax.plot(x0 + 0.97 * L, y0 - 0.06, "o", ms=2.5, color=INK)
    lab(ax, "Mouth", (x0, y0), (x0 - 0.4, y0 + 0.6), 8); lab(ax, "Genital aperture (vulva)", (x0 + 0.33 * L, y0 - 0.12), (x0 + 1.4, y0 - 0.65), 8)
    lab(ax, "Anus", (x0 + 0.97 * L, y0 - 0.06), (x0 + L - 0.6, y0 - 0.6), 8); lab(ax, "Straight tail", (x0 + L, y0), (x0 + L + 0.3, y0 + 0.5), 8)
    ax.text(x0 + 3.5, y0 + 0.4, "Female Ascaris – longer, straight tail", fontsize=9, fontweight="bold", ha="center")
    # male: shorter, curved tail
    L = 5.0; x0, y0 = 0.5, 0.6; t = np.linspace(0, 1, 120)
    cx = x0 + L * t; cy = y0 + np.where(t > 0.85, -2.2 * (t - 0.85) ** 1.3, 0)
    w = 0.13 * np.sin(np.pi * np.clip(t, 0.01, 0.99)) ** 0.4
    ax.add_patch(Polygon(np.r_[np.c_[cx, cy + w], np.c_[cx[::-1], cy[::-1] - w[::-1]]], closed=True, fc="#F4CCCC", ec=INK, lw=1))
    ax.plot([cx[-8], cx[-8] - 0.05], [cy[-8] - 0.05, cy[-8] - 0.28], color=INK, lw=1)
    lab(ax, "Curved tail with\npenial spicules", (cx[-8], cy[-8] - 0.2), (x0 + L + 0.5, y0 - 0.4), 8); lab(ax, "Mouth", (x0, y0), (x0 - 0.4, y0 + 0.55), 8)
    ax.text(x0 + 2.4, y0 + 0.4, "Male Ascaris – shorter", fontsize=9, fontweight="bold", ha="center")
    ax.text(7.8, 0.6, "Unisexual · thread-like\nnon-segmented · cuticle\npseudocoelomate", fontsize=8.5, ha="center", color=RED)
    ax.set_xlim(-0.2, 9.0); ax.set_ylim(-0.1, 3.0); return save(fig, path)


def annelida(path):
    fig, ax = new(10, 3.8)
    # earthworm
    x0, y0, L = 0.4, 2.7, 6.0; t = np.linspace(0, 1, 120); w = 0.2 * np.sin(np.pi * np.clip(t, 0.01, 0.99)) ** 0.3
    ew = Polygon(np.r_[np.c_[x0 + L * t, y0 + w], np.c_[x0 + L * t[::-1], y0 - w[::-1]]], closed=True, fc="#E6B8AF", ec=INK, lw=1); ax.add_patch(ew)
    for xx in np.arange(x0 + 0.1, x0 + L - 0.05, 0.12): ax.plot([xx, xx], [y0 - 0.25, y0 + 0.25], color="#A0522D", lw=0.5)[0].set_clip_path(ew)
    ax.add_patch(Rectangle((x0 + 0.65, y0 - 0.25), 0.36, 0.5, fc="#A0522D", ec=INK, lw=0.8)).set_clip_path(ew)
    lab(ax, "Mouth", (x0, y0), (x0 - 0.2, y0 + 0.6), 8); lab(ax, "Clitellum", (x0 + 0.83, y0 + 0.2), (x0 + 1.2, y0 + 0.65), 8)
    lab(ax, "Ring-like segments (metameric)", (x0 + 3.0, y0 + 0.2), (x0 + 2.6, y0 + 0.7), 8); lab(ax, "Anus", (x0 + L, y0), (x0 + L + 0.2, y0 + 0.5), 8)
    ax.text(x0 + 3.0, y0 - 0.5, "Earthworm (setae help locomotion)", ha="center", fontsize=9, fontweight="bold")
    # leech
    x0, y0, L = 0.4, 0.9, 3.0; t = np.linspace(0, 1, 100); w = 0.35 * np.sin(np.pi * np.clip(t, 0.0, 1.0)) ** 0.6 + 0.08
    ax.add_patch(Polygon(np.r_[np.c_[x0 + L * t, y0 + w], np.c_[x0 + L * t[::-1], y0 - w[::-1]]], closed=True, fc="#93C47D", ec=INK, lw=1))
    for xx in np.arange(x0 + 0.2, x0 + L - 0.1, 0.13): ax.plot([xx, xx], [y0 - 0.25, y0 + 0.25], color="#38761D", lw=0.5)
    ax.add_patch(Ellipse((x0 + 0.05, y0), 0.18, 0.25, fc="#6AA84F", ec=INK, lw=0.8)); ax.add_patch(Ellipse((x0 + L, y0), 0.3, 0.45, fc="#6AA84F", ec=INK, lw=0.8))
    lab(ax, "Anterior sucker (mouth)", (x0, y0), (x0 - 0.3, y0 - 0.75), 8); lab(ax, "Posterior sucker", (x0 + L, y0), (x0 + L - 0.3, y0 - 0.75), 8)
    ax.text(x0 + 1.5, y0 + 0.6, "Leech (ectoparasite)", ha="center", fontsize=9, fontweight="bold")
    # nereis
    x0, y0, L = 5.2, 0.9, 4.0; t = np.linspace(0, 1, 100); w = 0.15 * np.sin(np.pi * np.clip(t, 0.02, 0.98)) ** 0.3
    ax.add_patch(Polygon(np.r_[np.c_[x0 + L * t, y0 + w], np.c_[x0 + L * t[::-1], y0 - w[::-1]]], closed=True, fc="#F9CB9C", ec=INK, lw=1))
    for xx in np.arange(x0 + 0.35, x0 + L - 0.15, 0.2):
        for sg in (-1, 1): ax.add_patch(Ellipse((xx, y0 + sg * 0.25), 0.08, 0.2, fc="#E69138", ec=INK, lw=0.4))
    for sg in (-1, 1): ax.plot([x0, x0 - 0.35], [y0 + sg * 0.05, y0 + sg * 0.3], color=INK, lw=0.8)
    lab(ax, "Parapodia", (x0 + 2.0, y0 + 0.3), (x0 + 2.4, y0 + 0.75), 8); lab(ax, "Tentacles", (x0 - 0.3, y0 + 0.28), (x0 - 0.6, y0 + 0.7), 8)
    ax.text(x0 + 2.0, y0 - 0.65, "Nereis (marine)", ha="center", fontsize=9, fontweight="bold")
    ax.set_xlim(-0.4, 10.2); ax.set_ylim(0.1, 3.5); return save(fig, path)


def insect(ax, x, y, s=1.0, labels=False):
    ax.add_patch(Ellipse((x, y + 1.55 * s), 0.38 * s, 0.32 * s, fc="#B45F06", ec=INK, lw=0.9))
    for sg in (-1, 1):
        t = np.linspace(0, 1, 30); ax.plot(x + sg * (0.1 * s + 0.9 * s * t), y + 1.7 * s + 1.0 * s * t - 0.3 * s * t ** 2, color=INK, lw=0.8)
        ax.add_patch(Circle((x + sg * 0.13 * s, y + 1.6 * s), 0.05 * s, fc=INK))
    ax.add_patch(Ellipse((x, y + 1.15 * s), 0.55 * s, 0.5 * s, fc="#B45F06", ec=INK, lw=0.9))
    ax.add_patch(Ellipse((x, y + 0.1 * s), 0.7 * s, 1.6 * s, fc="#783F04", ec=INK, lw=0.9))
    for yy in np.linspace(y - 0.5 * s, y + 0.7 * s, 7): ax.plot([x - 0.3 * s, x + 0.3 * s], [yy, yy], color="#C9A27E", lw=0.5)
    for sg in (-1, 1):
        ax.add_patch(Ellipse((x + sg * 0.17 * s, y + 0.25 * s), 0.38 * s, 1.55 * s, angle=sg * 8, fc="#E8D5B0", ec=INK, lw=0.8, alpha=0.85))
        for k, (dy, a1, a2) in enumerate([(1.25, 0.55, 0.9), (1.12, 0.7, 0.2), (1.0, 0.75, -0.6)]):
            p0 = (x + sg * 0.25 * s, y + dy * s); p1 = (x + sg * (0.25 + a1) * s, y + (dy + 0.15) * s); p2 = (x + sg * (0.3 + a1 + 0.15) * s, y + (dy + 0.15 + a2 * 0.6) * s)
            ax.plot([p0[0], p1[0], p2[0]], [p0[1], p1[1], p2[1]], color=INK, lw=1.4); ax.plot(*p1, "o", ms=2, color=INK)
    for sg in (-1, 1): ax.plot([x + sg * 0.08 * s, x + sg * 0.22 * s], [y - 0.68 * s, y - 0.95 * s], color=INK, lw=0.9)
    if labels:
        lab(ax, "Head", (x + 0.18 * s, y + 1.55 * s), (x + 1.3 * s, y + 2.4 * s)); lab(ax, "Antennae", (x - 0.7 * s, y + 2.24 * s), (x - 1.9 * s, y + 2.65 * s))
        lab(ax, "Compound eye", (x - 0.13 * s, y + 1.6 * s), (x - 1.9 * s, y + 1.9 * s)); lab(ax, "Thorax (3 segments)", (x + 0.25 * s, y + 1.15 * s), (x + 1.35 * s, y + 1.75 * s))
        lab(ax, "Jointed legs (3 pairs)", (x + 1.0 * s, y + 1.27 * s), (x + 1.4 * s, y + 0.95 * s)); lab(ax, "Wings", (x + 0.3 * s, y + 0.1 * s), (x + 1.4 * s, y + 0.2 * s))
        lab(ax, "Abdomen (segmented)", (x - 0.25 * s, y - 0.3 * s), (x - 2.1 * s, y - 0.2 * s)); lab(ax, "Anal cerci", (x + 0.2 * s, y - 0.92 * s), (x + 1.0 * s, y - 0.9 * s))


def spider(ax, x, y, s=1.0):
    ax.add_patch(Ellipse((x, y + 0.45 * s), 0.55 * s, 0.5 * s, fc="#666", ec=INK, lw=0.9)); ax.add_patch(Ellipse((x, y - 0.25 * s), 0.85 * s, 1.0 * s, fc="#444", ec=INK, lw=0.9))
    for sg in (-1, 1):
        for k, a in enumerate([60, 25, -10, -40]):
            r = math.radians(a); p0 = (x + sg * 0.22 * s, y + (0.55 - 0.08 * k) * s); p1 = (p0[0] + sg * 0.55 * s * math.cos(r), p0[1] + 0.55 * s * math.sin(r) + 0.25 * s)
            p2 = (p1[0] + sg * 0.35 * s, p1[1] - 0.65 * s); ax.plot([p0[0], p1[0], p2[0]], [p0[1], p1[1], p2[1]], color=INK, lw=1.2)


def arthropoda(path):
    fig, ax = new(8.5, 4.2)
    insect(ax, 2.6, 1.0, 1.0, True); ttl(ax, 2.6, -0.45, "Cockroach (insect) – dorsal view")
    spider(ax, 7.2, 2.0, 1.0); ttl(ax, 7.2, 0.55, "Spider – 4 pairs of legs")
    ax.text(7.2, 0.0, "Jointed appendages · chitinous\nexoskeleton · segmented body", ha="center", fontsize=8.5, color=RED, va="top")
    ax.set_xlim(0.2, 8.8); ax.set_ylim(-0.7, 3.8); return save(fig, path)


def mollusca(path):
    fig, ax = new(10, 3.6)
    # snail
    x, y = 1.6, 1.4
    ax.add_patch(Polygon([(x - 1.3, y - 0.55), (x + 1.4, y - 0.55), (x + 1.75, y - 0.25), (x + 1.55, y + 0.05), (x - 1.0, y - 0.25)], closed=True, fc="#D9D2E9", ec=INK, lw=1))
    for sg, ln in ((0, 0.75), (1, 0.45)):
        a = math.radians(60 + 25 * sg); ax.plot([x + 1.55, x + 1.55 + ln * math.cos(a)], [y + 0.0, y + ln * math.sin(a)], color=INK, lw=1.4)
    ax.add_patch(Circle((x + 1.55 + 0.75 * math.cos(math.radians(60)), y + 0.75 * math.sin(math.radians(60))), 0.05, fc=INK))
    ax.add_patch(Circle((x, y + 0.6), 0.95, fc="#E3C08D", ec=INK, lw=1.1))
    th = np.linspace(0, 5 * np.pi, 300); r = 0.9 * (1 - th / (5 * np.pi)); ax.plot(x + r * np.cos(th), y + 0.6 + r * np.sin(th), color=BROWN, lw=1)
    lab(ax, "Shell (spiral, external)", (x - 0.5, y + 1.2), (x - 1.2, y + 1.85), 8); lab(ax, "Eye (on tentacle)", (x + 1.92, y + 0.65), (x + 1.6, y + 1.35), 8)
    lab(ax, "Muscular foot", (x - 0.8, y - 0.45), (x - 1.0, y - 0.95), 8)
    ttl(ax, x, -0.05, "Snail (Pila) – asymmetrical")
    # bivalve
    x, y = 5.0, 1.5
    ax.add_patch(Ellipse((x, y), 1.9, 1.3, fc="#CFE2F3", ec=INK, lw=1.1))
    for k in range(1, 4): ax.add_patch(Ellipse((x, y + 0.16 * k), 1.9 - 0.42 * k, 1.3 - 0.3 * k, fc="none", ec=GREY, lw=0.6))
    ax.add_patch(Ellipse((x, y + 0.6), 0.35, 0.18, fc="#6FA8DC", ec=INK, lw=0.8))
    lab(ax, "Hinge / umbo", (x, y + 0.65), (x + 0.6, y + 1.15), 8); lab(ax, "Growth lines on shell", (x + 0.6, y - 0.3), (x + 0.9, y - 0.75), 8)
    ttl(ax, x, -0.05, "Bivalve – two shells")
    # octopus
    x, y = 8.3, 2.2
    for k in range(8):
        a = math.radians(-160 + k * 20); t = np.linspace(0, 1, 40)
        px = x + (0.2 + 1.3 * t) * math.cos(a) + 0.15 * np.sin(6 * t + k); py = y - 0.35 + (0.2 + 1.3 * t) * math.sin(a) * 0.9
        ax.plot(px, py, color="#A64D79", lw=5 * (1 - 0.7 * t[0]), solid_capstyle="round", alpha=0.9)
        ax.plot(px[5::6], py[5::6], "o", ms=2, color="white")
    ax.add_patch(Ellipse((x, y + 0.35), 1.1, 1.3, fc="#C27BA0", ec=INK, lw=1.1))
    for sg in (-1, 1): ax.add_patch(Circle((x + sg * 0.28, y - 0.1), 0.1, fc="white", ec=INK, lw=0.7))
    lab(ax, "Head / mantle", (x + 0.4, y + 0.6), (x + 0.9, y + 1.25), 8); lab(ax, "Eye", (x + 0.28, y - 0.1), (x + 1.0, y + 0.35), 8)
    lab(ax, "8 arms with suckers", (x + 1.0, y - 1.1), (x + 0.8, y - 1.7), 8)
    ttl(ax, x, -0.05, "Octopus – internal / no shell")
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.3, 3.3); return save(fig, path)


def echino(path):
    fig, ax = new(9.5, 3.4)
    starfish_shape(ax, 1.6, 1.5, 1.35, 0.5); ax.add_patch(Circle((1.6, 1.5), 0.32, fc="#E69138", ec=INK, lw=0.8))
    for k in range(5):
        a = math.radians(90 + 72 * k)
        for d in (0.55, 0.8, 1.05): ax.add_patch(Circle((1.6 + d * math.cos(a), 1.5 + d * math.sin(a)), 0.035, fc=INK))
    ax.add_patch(Circle((1.75, 1.62), 0.06, fc="#FFE599", ec=INK, lw=0.6))
    lab(ax, "Arm", (1.6 + 1.0 * math.cos(math.radians(18)), 1.5 + 1.0 * math.sin(math.radians(18))), (3.2, 2.5), 8); lab(ax, "Central disc", (1.4, 1.4), (-0.4, 0.3), 8)
    lab(ax, "Calcareous spines", (1.6 + 0.8 * math.cos(math.radians(162)), 1.5 + 0.8 * math.sin(math.radians(162))), (-0.4, 2.8), 8)
    lab(ax, "Madreporite", (1.75, 1.62), (2.6, 3.1), 8)
    ttl(ax, 1.6, -0.1, "Star fish (aboral view)")
    ax.text(1.6, -0.45, "tube feet on lower (oral) side", ha="center", fontsize=8, style="italic")
    x, y = 5.0, 1.5; ax.add_patch(Circle((x, y), 0.65, fc="#8E7CC3", ec=INK, lw=1))
    for a in np.linspace(0, 2 * np.pi, 36, endpoint=False): ax.plot([x + 0.65 * np.cos(a), x + 1.15 * np.cos(a)], [y + 0.65 * np.sin(a), y + 1.15 * np.sin(a)], color="#351C75", lw=1)
    ttl(ax, x, -0.1, "Sea urchin")
    x, y = 8.0, 1.5
    ax.add_patch(Ellipse((x, y), 2.2, 0.8, fc="#B45F06", ec=INK, lw=1))
    for xx in np.linspace(x - 0.8, x + 0.8, 9): ax.add_patch(Circle((xx, y + 0.2 * math.sin(xx * 3)), 0.05, fc="#FFE599", ec=INK, lw=0.4))
    for k in range(7): a = math.radians(140 + k * 13); ax.plot([x - 1.05, x - 1.05 + 0.45 * math.cos(a)], [y, y + 0.45 * math.sin(a) * 0.9], color="#783F04", lw=1.2)
    lab(ax, "Tentacles around mouth", (x - 1.35, y + 0.25), (x - 1.6, y + 1.2), 8)
    ttl(ax, x, -0.1, "Sea cucumber")
    ax.set_xlim(-0.6, 9.4); ax.set_ylim(-0.6, 3.2); return save(fig, path)


def hemi(path):
    fig, ax = new(9, 2.8)
    x, y = 0.6, 1.3
    ax.add_patch(Ellipse((x + 0.55, y), 1.1, 0.6, fc="#F6B26B", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((x + 1.05, y - 0.32), 0.45, 0.64, fc="#E69138", ec=INK, lw=1.0))
    t = np.linspace(0, 1, 120); L = 6.5; cx = x + 1.5 + L * t; cy = y + 0.15 * np.sin(4 * np.pi * t) * t
    w = 0.3 * (1 - 0.6 * t)
    ax.add_patch(Polygon(np.r_[np.c_[cx, cy + w], np.c_[cx[::-1], cy[::-1] - w[::-1]]], closed=True, fc="#FFE599", ec=INK, lw=1))
    for xx in np.linspace(x + 1.7, x + 2.9, 9): ax.plot([xx, xx + 0.08], [y + 0.05, y + 0.22], color=RED, lw=1)
    ax.add_patch(Rectangle((x + 0.55, y - 0.03), 0.5, 0.06, fc="#BFBFBF", ec=INK, lw=0.5))
    lab(ax, "Proboscis", (x + 0.3, y + 0.25), (x - 0.2, y + 1.0), 8.5); lab(ax, "Collar", (x + 1.27, y + 0.32), (x + 1.2, y + 1.15), 8.5)
    lab(ax, "Notochord only in proboscis\n(stomochord)", (x + 0.8, y), (x - 0.3, y - 1.05), 8); lab(ax, "Pharyngeal gill slits", (x + 2.3, y + 0.15), (x + 2.6, y + 1.05), 8.5)
    lab(ax, "Trunk", (x + 5.0, y - 0.05), (x + 5.2, y - 0.85), 8.5)
    ax.text(x + 4.6, y + 0.95, "Balanoglossus (acorn worm) – connecting link", fontsize=9.5, fontweight="bold")
    ax.set_xlim(-0.2, 9.0); ax.set_ylim(-0.1, 2.5); return save(fig, path)


def protochord(path):
    fig, ax = new(10, 3.6)
    # Herdmania
    x, y = 1.4, 0.3
    t = np.linspace(0, 2 * np.pi, 120); ax.add_patch(Polygon(np.c_[x + 0.8 * np.cos(t) * (1 + 0.1 * np.sin(2 * t)), y + 1.4 + 1.2 * np.sin(t)], closed=True, fc="#D9EAD3", ec=GREEN, lw=3))
    ax.add_patch(Rectangle((x - 0.2, y + 2.5), 0.25, 0.4, fc="#D9EAD3", ec=INK, lw=0.9)); ax.add_patch(Rectangle((x + 0.55, y + 1.9), 0.4, 0.22, fc="#D9EAD3", ec=INK, lw=0.9))
    ax.add_patch(Polygon([(x - 0.6, y + 0.4), (x - 0.8, y), (x + 0.8, y), (x + 0.6, y + 0.4)], closed=True, fc="#B6D7A8", ec=INK, lw=0.9))
    lab(ax, "Branchial aperture", (x - 0.08, y + 2.9), (x - 1.4, y + 3.25), 8); lab(ax, "Atrial aperture", (x + 0.95, y + 2.0), (x + 1.2, y + 2.6), 8)
    lab(ax, "Tunic / test", (x - 0.78, y + 1.2), (x - 1.75, y + 0.7), 8); lab(ax, "Foot (attached)", (x + 0.5, y + 0.2), (x + 1.1, y + 0.35), 8)
    ttl(ax, x, -0.35, "Herdmania (Urochordata)")
    # Amphioxus
    x0, y0, L = 3.8, 1.6, 6.0; t = np.linspace(0, 1, 120)
    w = 0.35 * np.sin(np.pi * np.clip(t, 0, 1)) ** 0.7 + 0.01
    am = Polygon(np.r_[np.c_[x0 + L * t, y0 + w], np.c_[x0 + L * t[::-1], y0 - w[::-1]]], closed=True, fc="#FCE5CD", ec=INK, lw=1.1); ax.add_patch(am)
    ax.plot([x0 + 0.03, x0 + L - 0.03], [y0 + 0.04, y0 + 0.04], color=GREY, lw=2.5)[0].set_clip_path(am)
    ax.plot([x0 + 0.5, x0 + L - 0.6], [y0 + 0.16, y0 + 0.16], color=BLUE, lw=1.5)[0].set_clip_path(am)
    for xx in np.arange(x0 + 0.8, x0 + 2.2, 0.13): ax.plot([xx, xx + 0.08], [y0 - 0.2, y0 - 0.02], color=RED, lw=0.9)[0].set_clip_path(am)
    for xx in np.arange(x0 + 2.3, x0 + 3.9, 0.25): ax.add_patch(Rectangle((xx, y0 - 0.28), 0.14, 0.12, fc="#FFE599", ec=INK, lw=0.5))
    ax.plot([x0 + 2.2, x0 + 4.6], [y0 - 0.1, y0 - 0.15], color=BROWN, lw=1.2); ax.plot(x0 + 4.6, y0 - 0.15, "o", ms=3, color=BROWN)
    for xx in np.arange(x0 + 0.6, x0 + L - 0.6, 0.3): ax.plot([xx + 0.08, xx, xx + 0.08], [y0 + 0.4, y0 + 0.05, y0 - 0.4], color="#D9A066", lw=0.5)[0].set_clip_path(am)
    lab(ax, "Notochord (whole length)", (x0 + 2.4, y0 + 0.04), (x0 + 0.6, y0 + 1.05), 8); lab(ax, "Nerve cord (dorsal)", (x0 + 3.9, y0 + 0.16), (x0 + 3.2, y0 + 0.9), 8)
    lab(ax, "Pharynx with gill slits", (x0 + 1.3, y0 - 0.12), (x0 + 0.2, y0 - 0.85), 8); lab(ax, "Gonads", (x0 + 3.0, y0 - 0.25), (x0 + 2.8, y0 - 0.85), 8)
    lab(ax, "Anus", (x0 + 4.6, y0 - 0.15), (x0 + 4.4, y0 - 0.75), 8); lab(ax, "Segmental muscles", (x0 + 5.2, y0 + 0.15), (x0 + 5.0, y0 + 0.95), 8)
    ttl(ax, x0 + 3.0, -0.35, "Amphioxus (Cephalochordata)")
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.55, 3.4); return save(fig, path)


def fishes(path):
    fig, ax = new(10, 3.6)
    # Petromyzon
    x0, y0, L = 0.2, 2.6, 4.2; t = np.linspace(0, 1, 120); w = 0.2 * np.sin(np.pi * np.clip(t, 0.03, 1)) ** 0.25 * (1 - 0.6 * t)
    ax.add_patch(Polygon(np.r_[np.c_[x0 + L * t, y0 + w], np.c_[x0 + L * t[::-1], y0 - w[::-1]]], closed=True, fc="#D5A6BD", ec=INK, lw=1))
    ax.add_patch(Polygon([(x0 + 2.5, y0 + 0.17), (x0 + 3.2, y0 + 0.38), (x0 + 4.2, y0 + 0.05), (x0 + 4.2, y0)], closed=True, fc="#D5A6BD", ec=INK, lw=0.8))
    ax.add_patch(Ellipse((x0 + 0.05, y0), 0.18, 0.4, fc="#A64D79", ec=INK, lw=0.8)); ax.add_patch(Circle((x0 + 0.45, y0 + 0.07), 0.05, fc=INK))
    for k in range(7): ax.add_patch(Circle((x0 + 0.75 + 0.13 * k, y0 - 0.02), 0.03, fc="white", ec=INK, lw=0.5))
    lab(ax, "Jawless sucker mouth", (x0 + 0.05, y0 - 0.18), (x0 - 0.1, y0 - 0.65), 8); lab(ax, "Eye", (x0 + 0.45, y0 + 0.07), (x0 + 0.3, y0 + 0.55), 8)
    lab(ax, "7 gill openings", (x0 + 1.1, y0 - 0.02), (x0 + 1.3, y0 - 0.6), 8); lab(ax, "No scales, no paired fins", (x0 + 2.6, y0 - 0.1), (x0 + 2.5, y0 - 0.6), 8)
    ttl(ax, x0 + 2.1, y0 + 0.65, "Petromyzon (Cyclostomata)")
    # Shark / Scoliodon
    x0, y0 = 5.2, 1.3; t = np.linspace(0, 1, 120); L = 3.8
    top = 0.42 * np.sin(np.pi * t ** 0.8) ** 0.9; bot = 0.33 * np.sin(np.pi * t ** 0.8) ** 0.9
    ax.add_patch(Polygon(np.r_[np.c_[x0 + L * t, y0 + top], np.c_[x0 + L * t[::-1], y0 - bot[::-1]]], closed=True, fc="#BDD7EE", ec=INK, lw=1.1))
    ax.add_patch(Polygon([(x0 + L - 0.05, y0), (x0 + L + 0.95, y0 + 0.85), (x0 + L + 0.45, y0 + 0.05), (x0 + L + 0.55, y0 - 0.35)], closed=True, fc="#9DC3E6", ec=INK, lw=1))
    for p in [[(x0 + 1.3, y0 + 0.4), (x0 + 1.75, y0 + 0.95), (x0 + 2.0, y0 + 0.37)], [(x0 + 2.75, y0 + 0.27), (x0 + 3.0, y0 + 0.55), (x0 + 3.15, y0 + 0.2)],
              [(x0 + 1.0, y0 - 0.3), (x0 + 1.5, y0 - 0.75), (x0 + 1.45, y0 - 0.3)], [(x0 + 2.4, y0 - 0.27), (x0 + 2.7, y0 - 0.55), (x0 + 2.75, y0 - 0.22)],
              [(x0 + 3.1, y0 - 0.17), (x0 + 3.3, y0 - 0.4), (x0 + 3.4, y0 - 0.12)]]:
        ax.add_patch(Polygon(p, closed=True, fc="#9DC3E6", ec=INK, lw=0.9))
    ax.add_patch(Circle((x0 + 0.35, y0 + 0.1), 0.05, fc=INK))
    for k in range(5): ax.plot([x0 + 0.7 + 0.08 * k] * 2, [y0 - 0.12, y0 + 0.12], color=INK, lw=0.8)
    ax.plot([x0 + 0.15, x0 + 0.35], [y0 - 0.15, y0 - 0.2], color=INK, lw=1.2)
    ax.plot(np.linspace(x0 + 0.5, x0 + L, 30), y0 + 0.05 + 0 * t[:30], color=GREY, lw=0.8, ls="--")
    lab(ax, "Eye", (x0 + 0.35, y0 + 0.1), (x0 - 0.2, y0 + 0.75), 8); lab(ax, "Gill slits (5)", (x0 + 0.8, y0 + 0.1), (x0 + 0.4, y0 + 1.15), 8)
    lab(ax, "Dorsal fins", (x0 + 1.75, y0 + 0.9), (x0 + 2.2, y0 + 1.3), 8); lab(ax, "Lateral line", (x0 + 2.2, y0 + 0.05), (x0 + 3.6, y0 + 0.95), 8)
    lab(ax, "Caudal (tail) fin – steering", (x0 + L + 0.6, y0 + 0.5), (x0 + L - 0.4, y0 + 1.6), 8); lab(ax, "Mouth (ventral)", (x0 + 0.25, y0 - 0.18), (x0 - 0.5, y0 - 0.75), 8)
    lab(ax, "Pectoral fin", (x0 + 1.4, y0 - 0.6), (x0 + 0.9, y0 - 1.15), 8); lab(ax, "Pelvic fin", (x0 + 2.6, y0 - 0.45), (x0 + 2.2, y0 - 1.15), 8)
    ttl(ax, x0 + 2.4, y0 - 1.6, "Scoliodon – dog fish (Pisces)")
    ax.set_xlim(-0.3, 10.4); ax.set_ylim(-0.45, 3.4); return save(fig, path)


def limb(ax, pts, c, lw):
    ax.plot([p[0] for p in pts], [p[1] for p in pts], color=c, lw=lw, solid_capstyle="round", solid_joinstyle="round")


def frog(ax, x, y, s=1.0, labels=False):
    C, D = "#93C47D", "#38761D"
    for sg in (-1, 1):
        limb(ax, [(x + sg * 0.35 * s, y - 0.55 * s), (x + sg * 0.95 * s, y - 0.75 * s), (x + sg * 0.45 * s, y - 1.25 * s), (x + sg * 1.0 * s, y - 1.6 * s)], C, 9 * s)
        for k in range(5): a = math.radians(-60 + sg * 0 + k * 22); fx = x + sg * 1.0 * s; ax.plot([fx, fx + sg * 0.4 * s * math.cos(a)], [y - 1.6 * s, y - 1.6 * s + 0.4 * s * math.sin(a)], color=D, lw=1.1)
        ax.add_patch(Wedge((x + sg * 1.0 * s, y - 1.6 * s), 0.35 * s, (-60 if sg > 0 else 150), (30 if sg > 0 else 240), fc=C, ec="none", alpha=0.6))
        limb(ax, [(x + sg * 0.35 * s, y + 0.45 * s), (x + sg * 0.75 * s, y + 0.3 * s), (x + sg * 0.85 * s, y + 0.7 * s)], C, 6 * s)
        for k in range(4): a = math.radians(60 + k * 20 - (0 if sg > 0 else 0)); ax.plot([x + sg * 0.85 * s, x + sg * (0.85 * s + 0.22 * s * math.cos(a))], [y + 0.7 * s, y + 0.7 * s + 0.22 * s * math.sin(a)], color=D, lw=1)
    ax.add_patch(Ellipse((x, y), 0.95 * s, 1.5 * s, fc=C, ec=INK, lw=1.1))
    ax.add_patch(Ellipse((x, y + 0.85 * s), 0.85 * s, 0.7 * s, fc=C, ec=INK, lw=1.1))
    for sg in (-1, 1):
        ax.add_patch(Circle((x + sg * 0.27 * s, y + 0.98 * s), 0.12 * s, fc="#FFD966", ec=INK, lw=0.8)); ax.add_patch(Circle((x + sg * 0.27 * s, y + 0.98 * s), 0.05 * s, fc=INK))
        ax.add_patch(Circle((x + sg * 0.33 * s, y + 0.68 * s), 0.08 * s, fc="#B6D7A8", ec=INK, lw=0.7)); ax.add_patch(Circle((x + sg * 0.08 * s, y + 1.17 * s), 0.025 * s, fc=INK))
    if labels:
        lab(ax, "Nares (nostrils)", (x + 0.08 * s, y + 1.17 * s), (x + 0.9 * s, y + 1.55 * s), 8); lab(ax, "Eye (with eyelids)", (x + 0.35 * s, y + 1.0 * s), (x + 1.1 * s, y + 1.15 * s), 8)
        lab(ax, "Tympanum (no external ear)", (x - 0.4 * s, y + 0.68 * s), (x - 2.6 * s, y + 1.25 * s), 8); lab(ax, "Fore limb – 4 digits, no claws", (x - 0.85 * s, y + 0.7 * s), (x - 2.6 * s, y + 0.55 * s), 8)
        lab(ax, "Soft moist skin – no neck", (x - 0.2 * s, y - 0.2 * s), (x - 2.6 * s, y - 0.4 * s), 8); lab(ax, "Webbed hind limb – 5 toes", (x + 1.1 * s, y - 1.7 * s), (x + 1.4 * s, y - 1.1 * s), 8)


def lizard(ax, x, y, s=1.0, labels=False):
    C = "#BF9000"
    t = np.linspace(0, 1, 60); ax.plot(x + 0.15 * s * np.sin(5 * t), y - 0.7 * s - 1.7 * s * t, color=C, lw=10 * s * 1.0, solid_capstyle="round", alpha=1)
    for k in range(10): ax.plot(x + 0.15 * s * np.sin(5 * t[k * 6:k * 6 + 6]), y - 0.7 * s - 1.7 * s * t[k * 6:k * 6 + 6], color=C, lw=max(10 * s * (1 - k / 11), 1), solid_capstyle="round")
    for sg in (-1, 1):
        for yy, dy in ((0.35, 0.3), (-0.45, -0.3)):
            p0 = (x + sg * 0.2 * s, y + yy * s); p1 = (x + sg * 0.6 * s, y + (yy + 0.05) * s); p2 = (x + sg * 0.75 * s, y + (yy + dy) * s)
            limb(ax, [p0, p1, p2], C, 5 * s)
            for k in range(5): a = math.radians((90 if dy > 0 else -90) + (k - 2) * 25); ax.plot([p2[0], p2[0] + 0.18 * s * math.cos(a)], [p2[1], p2[1] + 0.18 * s * math.sin(a)], color=INK, lw=0.8)
    ax.add_patch(Ellipse((x, y), 0.55 * s, 1.6 * s, fc="#F1C232", ec=INK, lw=1.0))
    ax.add_patch(Rectangle((x - 0.13 * s, y + 0.72 * s), 0.26 * s, 0.2 * s, fc="#F1C232", ec="none"))
    ax.add_patch(Ellipse((x, y + 1.1 * s), 0.42 * s, 0.6 * s, fc="#F1C232", ec=INK, lw=1.0))
    for sg in (-1, 1): ax.add_patch(Circle((x + sg * 0.13 * s, y + 1.18 * s), 0.05 * s, fc=INK))
    for px in np.linspace(x - 0.18 * s, x + 0.18 * s, 4):
        for py in np.linspace(y - 0.6 * s, y + 0.6 * s, 8): ax.plot(px, py, ".", ms=2, color=BROWN)
    if labels:
        lab(ax, "Eyes", (x + 0.13 * s, y + 1.18 * s), (x + 0.8 * s, y + 1.5 * s), 8); lab(ax, "Neck", (x + 0.13 * s, y + 0.82 * s), (x + 0.9 * s, y + 0.95 * s), 8)
        lab(ax, "Dry scaly skin", (x + 0.1 * s, y + 0.1 * s), (x + 1.1 * s, y - 0.05 * s), 8); lab(ax, "Digits with claws", (x - 0.75 * s, y + 0.65 * s), (x - 2.2 * s, y + 0.9 * s), 8)
        lab(ax, "Legs (creeping)", (x - 0.6 * s, y - 0.4 * s), (x - 2.2 * s, y - 0.5 * s), 8); lab(ax, "Tail", (x + 0.1 * s, y - 1.8 * s), (x + 0.8 * s, y - 1.8 * s), 8)


def frog_lizard(path):
    fig, ax = new(10, 4.6)
    frog(ax, 2.9, 2.5, 1.0, True); ttl(ax, 2.9, 0.15, "Frog (Amphibia) – dorsal view")
    lizard(ax, 7.6, 2.3, 1.0, True); ttl(ax, 7.6, -0.3, "Wall lizard (Reptilia)")
    ax.set_xlim(-0.3, 10.0); ax.set_ylim(-0.5, 4.1); return save(fig, path)


def pigeon(ax, x, y, s=1.0, labels=False):
    C = "#B7B7B7"
    for k in range(5): a = math.radians(195 + k * 8); ax.add_patch(Polygon([(x - 0.8 * s, y - 0.05 * s), (x - 0.8 * s + 1.0 * s * math.cos(a) - 0.06 * s, y + 1.0 * s * math.sin(a)), (x - 0.8 * s + 1.0 * s * math.cos(a) + 0.06 * s, y + 1.0 * s * math.sin(a) - 0.08 * s)], closed=True, fc="#999", ec=INK, lw=0.6))
    for sg in (-0.12, 0.12):
        ax.plot([x + sg * s, x + (sg + 0.05) * s], [y - 0.5 * s, y - 0.95 * s], color="#CC4125", lw=2)
        for a in (-150, -90, -30): ax.plot([x + (sg + 0.05) * s, x + (sg + 0.05) * s + 0.2 * s * math.cos(math.radians(a + 0))], [y - 0.95 * s, y - 0.95 * s + 0.1 * s * math.sin(math.radians(a))], color="#CC4125", lw=1.3)
    ax.add_patch(Ellipse((x, y), 1.9 * s, 1.1 * s, angle=-12, fc=C, ec=INK, lw=1.1))
    ax.add_patch(Polygon([(x + 0.75 * s, y + 0.3 * s), (x + 1.15 * s, y + 0.95 * s), (x + 1.35 * s, y + 0.85 * s), (x + 1.05 * s, y + 0.1 * s)], closed=True, fc="#A6A6A6", ec=INK, lw=0.9))
    ax.add_patch(Circle((x + 1.3 * s, y + 1.05 * s), 0.3 * s, fc=C, ec=INK, lw=1))
    ax.add_patch(Polygon([(x + 1.55 * s, y + 1.1 * s), (x + 1.85 * s, y + 0.98 * s), (x + 1.55 * s, y + 0.95 * s)], closed=True, fc="#E69138", ec=INK, lw=0.8))
    ax.add_patch(Circle((x + 1.38 * s, y + 1.12 * s), 0.06 * s, fc="#E69138", ec=INK, lw=0.6))
    ax.add_patch(Ellipse((x - 0.05 * s, y + 0.1 * s), 1.4 * s, 0.6 * s, angle=-15, fc="#8C8C8C", ec=INK, lw=0.9))
    for k in range(4): ax.plot([x - 0.45 * s + 0.25 * k * s, x - 0.6 * s + 0.25 * k * s], [y + 0.05 * s - 0.06 * k * s, y - 0.15 * s - 0.06 * k * s], color="#444", lw=0.7)
    if labels:
        lab(ax, "Beak (jaws)", (x + 1.75 * s, y + 1.0 * s), (x + 2.1 * s, y + 1.4 * s), 8); lab(ax, "Eye", (x + 1.38 * s, y + 1.12 * s), (x + 1.4 * s, y + 1.65 * s), 8)
        lab(ax, "Head", (x + 1.2 * s, y + 1.3 * s), (x + 0.5 * s, y + 1.65 * s), 8); lab(ax, "Neck", (x + 1.0 * s, y + 0.5 * s), (x + 1.8 * s, y + 0.4 * s), 8)
        lab(ax, "Wing (fore limb) with feathers", (x - 0.2 * s, y + 0.2 * s), (x - 1.0 * s, y + 1.2 * s), 8); lab(ax, "Tail feathers", (x - 1.4 * s, y - 0.2 * s), (x - 2.2 * s, y + 0.3 * s), 8)
        lab(ax, "Scaly legs with claws", (x + 0.18 * s, y - 0.95 * s), (x + 0.7 * s, y - 1.1 * s), 8)


def bat(ax, x, y, s=1.0, labels=False):
    for sg in (-1, 1):
        tips = [(x + sg * 2.4 * s, y + 0.9 * s), (x + sg * 2.2 * s, y - 0.1 * s), (x + sg * 1.6 * s, y - 0.6 * s), (x + sg * 0.9 * s, y - 0.75 * s)]
        mem = [(x + sg * 0.2 * s, y + 0.4 * s), (x + sg * 0.9 * s, y + 0.75 * s)] + tips + [(x + sg * 0.25 * s, y - 0.85 * s)]
        ax.add_patch(Polygon(mem, closed=True, fc="#5B4A3F", ec=INK, lw=0.9, alpha=0.85))
        ax.plot([x + sg * 0.2 * s, x + sg * 0.9 * s], [y + 0.4 * s, y + 0.75 * s], color=INK, lw=1.5)
        for tp in tips: ax.plot([x + sg * 0.9 * s, tp[0]], [y + 0.75 * s, tp[1]], color="#222", lw=1.1)
        ax.plot([x + sg * 0.9 * s, x + sg * 0.98 * s], [y + 0.75 * s, y + 0.95 * s], color=INK, lw=1.2)
        ax.plot([x + sg * 0.15 * s, x + sg * 0.3 * s], [y - 0.65 * s, y - 1.0 * s], color=INK, lw=1.8)
    ax.add_patch(Ellipse((x, y - 0.15 * s), 0.5 * s, 1.1 * s, fc="#3D2B1F", ec=INK, lw=0.9))
    ax.add_patch(Circle((x, y + 0.55 * s), 0.22 * s, fc="#3D2B1F", ec=INK, lw=0.9))
    for sg in (-1, 1):
        ax.add_patch(Polygon([(x + sg * 0.08 * s, y + 0.7 * s), (x + sg * 0.22 * s, y + 1.05 * s), (x + sg * 0.22 * s, y + 0.65 * s)], closed=True, fc="#3D2B1F", ec=INK, lw=0.8))
        ax.add_patch(Circle((x + sg * 0.08 * s, y + 0.58 * s), 0.035 * s, fc="white"))
    if labels:
        lab(ax, "Patagium (skin wing)", (x - 1.6 * s, y + 0.1 * s), (x - 2.9 * s, y - 1.1 * s), 8); lab(ax, "Long fingers support wing", (x + 1.6 * s, y + 0.35 * s), (x + 1.4 * s, y + 1.4 * s), 8)
        lab(ax, "Thumb with claw", (x - 0.98 * s, y + 0.95 * s), (x - 2.0 * s, y + 1.4 * s), 8); lab(ax, "Eyes, external ears", (x + 0.15 * s, y + 0.85 * s), (x + 0.2 * s, y + 1.55 * s), 8)
        lab(ax, "Legs", (x + 0.3 * s, y - 1.0 * s), (x + 0.9 * s, y - 1.3 * s), 8); lab(ax, "Body covered with fur", (x - 0.1 * s, y - 0.3 * s), (x - 1.2 * s, y - 1.5 * s), 8)


def bird_bat(path):
    fig, ax = new(10, 4.0)
    pigeon(ax, 2.0, 1.9, 1.0, True); ttl(ax, 2.2, 0.15, "Pigeon (Aves)")
    bat(ax, 7.4, 1.9, 1.0, True); ttl(ax, 7.4, 0.15, "Bat (Mammalia) – flying mammal")
    ax.set_xlim(-0.6, 10.4); ax.set_ylim(-0.0, 3.7); return save(fig, path)


ALL = dict(kingdoms=kingdoms, conventional=conventional, chordate=chordate, grades=grades, humanfig=humanfig, symmetry=symmetry, germ=germ, coelom=coelom,
           newchart=newchart, porifera=porifera, cnidaria=cnidaria, platy=platy, aschel=aschel, annelida=annelida, arthropoda=arthropoda, mollusca=mollusca,
           echino=echino, hemi=hemi, protochord=protochord, fishes=fishes, frog_lizard=frog_lizard, bird_bat=bird_bat)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): f(os.path.join(out, k + ".png"))
    print("ok", len(ALL))
