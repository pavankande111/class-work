"""Diagrams for Notes – Std 10 Science 2, Ch 2 Life Processes in Living Organisms Part 1."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Ellipse, Polygon, Rectangle, FancyBboxPatch, PathPatch
from matplotlib.path import Path
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"


def respiratory(path):
    fig, ax = plt.subplots(figsize=(5.6, 5.4)); ax.set_xlim(-5, 5); ax.set_ylim(-4.6, 5); ax.set_aspect("equal"); ax.axis("off")
    # nasal cavity + pharynx + larynx
    ax.add_patch(Ellipse((0, 4.4), 1.6, 0.7, fc="#F8CBAD", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((-0.3, 2.6), 0.6, 1.5, fc="#F8CBAD", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((-0.38, 2.2), 0.76, 0.45, fc="#F4B183", ec=INK, lw=1.1))
    # trachea with rings
    ax.add_patch(Rectangle((-0.3, 0.6), 0.6, 1.6, fc="#FBE5D6", ec=INK, lw=1.1))
    for yy in np.arange(0.75, 2.2, 0.22): ax.plot([-0.3, 0.3], [yy, yy], color=INK, lw=0.6)
    # lungs
    for s in (-1, 1):
        th = np.linspace(0, 2 * np.pi, 200)
        x = s * (2.3 + 1.6 * np.cos(th)); yv = -0.7 + 2.3 * np.sin(th)
        ax.fill(x, yv, fc="#F4CCCC", ec=INK, lw=1.2, alpha=0.9)
    # bronchi tree
    def branch(x0, y0, ang, L, d):
        if d == 0: ax.add_patch(Circle((x0, y0), 0.13, fc="#E06666", ec=INK, lw=0.5)); return
        x1, y1 = x0 + L * math.cos(ang), y0 + L * math.sin(ang)
        ax.plot([x0, x1], [y0, y1], color="#8B4513", lw=0.8 + d * 0.9)
        branch(x1, y1, ang - 0.45, L * 0.68, d - 1); branch(x1, y1, ang + 0.45, L * 0.68, d - 1)
    for s in (-1, 1):
        x1, y1 = s * 1.3, -0.1
        ax.plot([0, x1], [0.6, y1], color="#8B4513", lw=4.4)
        base = math.pi / 2 + (0.75 if s < 0 else -0.75) + (math.pi if False else 0)
        branch(x1, y1, -math.pi / 2 + s * 0.35 + (0 if s > 0 else 0), 1.0, 3)
        branch(x1, y1, (math.pi + 0.5) if s < 0 else -0.5, 0.9, 3)
    # diaphragm
    xs = np.linspace(-4.3, 4.3, 100); ax.plot(xs, -3.4 + 0.5 * np.cos(xs / 4.3 * np.pi / 2) ** 2, color=RED, lw=3)
    lab = [("Nasal cavity", (0.8, 4.4), (2.2, 4.6)), ("Pharynx", (0.3, 3.4), (2.2, 3.7)), ("Larynx", (0.38, 2.4), (2.2, 2.8)),
           ("Trachea", (0.3, 1.4), (2.2, 1.9)), ("Bronchus", (-0.8, 0.25), (-4.9, 2.0)), ("Bronchioles", (-2.6, -1.0), (-4.9, 1.3)),
           ("Alveoli", (2.5, -1.65), (3.5, -3.0)), ("Lung", (3.6, 0.6), (4.1, 1.8)), ("Diaphragm", (-3.0, -3.25), (-4.9, -4.2))]
    for t, p, q in lab:
        ax.annotate(t, xy=p, xytext=q, fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))
    return save(fig, path)


def overview(path):
    fig, ax = plt.subplots(figsize=(7.4, 4.4)); ax.set_xlim(0, 15); ax.set_ylim(0, 9); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.2, 0.3), 4.6, 8.4, boxstyle="round,pad=0.05", fc="#F2F2F2", ec=GREY, lw=1, ls="--"))
    ax.text(2.5, 8.25, "CYTOPLASM", ha="center", fontsize=9, color=GREY, fontweight="bold")
    ax.add_patch(FancyBboxPatch((5.4, 0.3), 9.4, 8.4, boxstyle="round,pad=0.05", fc="#FDF3E7", ec=ORANGE, lw=1, ls="--"))
    ax.text(10.1, 8.25, "MITOCHONDRION", ha="center", fontsize=9, color=ORANGE, fontweight="bold")
    box(ax, 0.8, 6.6, 3.4, 1.0, "Glucose (6C)", Y, 10)
    box(ax, 0.8, 4.0, 3.4, 1.4, "1. Glycolysis", B, 10)
    ax.text(2.7, 3.45, "2 ATP (net), 2 NADH$_2$,\n2 H$_2$O", ha="left", fontsize=7.5)
    box(ax, 0.8, 1.9, 3.4, 1.0, "2 Pyruvic acid (3C)", Y, 9.5)
    arr(ax, (2.5, 6.6), (2.5, 5.4)); arr(ax, (2.5, 4.0), (2.5, 2.9))
    box(ax, 5.9, 1.9, 3.4, 1.0, "2 Acetyl-CoA (2C)", Y, 9.5)
    arr(ax, (4.2, 2.4), (5.9, 2.4)); ax.text(5.65, 1.45, "2 CO$_2$, 2 NADH$_2$", ha="left", va="top", fontsize=7.5)
    box(ax, 5.9, 4.0, 3.4, 1.4, "2. Krebs (TCA) cycle\nmatrix", G, 9.5)
    arr(ax, (7.6, 2.9), (7.6, 4.0))
    ax.text(7.6, 5.7, "per glucose: 4 CO$_2$, 6 NADH$_2$,\n2 FADH$_2$, 2 ATP", ha="center", fontsize=8)
    box(ax, 10.3, 4.0, 4.1, 1.4, "3. Electron transfer chain\ninner membrane", P, 9.5)
    arr(ax, (9.3, 4.7), (10.3, 4.7))
    ax.text(12.35, 2.2, "NADH$_2$ → 3 ATP\nFADH$_2$ → 2 ATP\n+ H$_2$O (O$_2$ is the\nfinal acceptor)", ha="center", fontsize=8)
    box(ax, 10.3, 6.6, 4.1, 1.0, "Total = 38 ATP", "#FFD966", 10.5)
    arr(ax, (12.35, 5.4), (12.35, 6.6))
    return save(fig, path)


def mitochondrion(path):
    fig, ax = plt.subplots(figsize=(6.2, 3.4)); ax.set_xlim(-5.2, 5.2); ax.set_ylim(-2.8, 2.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Ellipse((0, 0), 8.4, 4.0, fc="#F8CBAD", ec=INK, lw=1.6))
    ax.add_patch(Ellipse((0, 0), 7.8, 3.45, fc="#FCE4D6", ec=INK, lw=1.0))
    # cristae: folds of inner membrane
    for x in np.linspace(-2.9, 2.9, 7):
        top = (x, 1.72 * math.sqrt(max(0, 1 - (x / 3.9) ** 2)))
        sgn = 1 if int(round((x + 2.9) / 0.9667)) % 2 == 0 else -1
        y0 = top[1] * sgn
        yy = y0 - sgn * 1.25
        ax.add_patch(FancyBboxPatch((x - 0.13, min(y0, yy)), 0.26, abs(yy - y0), boxstyle="round,pad=0,rounding_size=0.12", fc="#FCE4D6", ec=INK, lw=1.0))
        ax.plot([x - 0.13, x + 0.13], [y0, y0], color="#FCE4D6", lw=2.2)
    for (x, y) in [(-3.3, 0.2), (-1.5, -0.1), (0.4, 0.3), (2.0, -0.2), (3.3, 0.1)]: ax.plot(x, y, "o", color=PURPLE, ms=2.5)
    labs = [("Outer membrane", (-1.0, 1.98), (-4.6, 2.4)), ("Inner membrane", (0.95, 1.66), (1.6, 2.4)), ("Cristae", (1.93, 0.6), (4.0, 1.7)),
            ("Matrix (Krebs cycle)", (-2.4, 0.4), (-5.2, -2.6)), ("ETC on inner membrane", (2.9, -0.5), (2.0, -2.6))]
    for t, p, q in labs: ax.annotate(t, xy=p, xytext=q, fontsize=8.5, arrowprops=dict(arrowstyle="-", lw=0.7, color=GREY))
    return save(fig, path)


def krebs(path):
    fig, ax = plt.subplots(figsize=(6.4, 6.0)); ax.set_xlim(-5.6, 5.6); ax.set_ylim(-5.0, 5.6); ax.set_aspect("equal"); ax.axis("off")
    st = ["Citric acid\n(6C)", "Isocitric acid\n(6C)", "α-Ketoglutaric\nacid (5C)", "Succinyl-CoA\n(4C)", "Succinic acid\n(4C)",
          "Fumaric acid\n(4C)", "Malic acid\n(4C)", "Oxaloacetic\nacid (4C)"]
    out = ["", "", "CO$_2$ + NADH$_2$", "CO$_2$ + NADH$_2$", "ATP (GTP)", "FADH$_2$", "", "NADH$_2$"]
    # out[i] is released on the step from st[i-1] -> st[i]
    R = 3.2; n = len(st); angs = [90 - 360 / n * i for i in range(n)]
    pts = [(R * math.cos(math.radians(a)), R * math.sin(math.radians(a))) for a in angs]
    for i in range(n):
        p, q = pts[i], pts[(i + 1) % n]
        a1, a2 = math.radians(angs[i] - 9), math.radians(angs[(i + 1) % n] + 9)
        arr(ax, (R * math.cos(a1), R * math.sin(a1)), (R * math.cos(a2), R * math.sin(a2)), c=GREEN, lw=1.8, rad=-0.18)
    for i, (s, p) in enumerate(zip(st, pts)):
        ax.text(p[0], p[1], s, ha="center", va="center", fontsize=8.3, bbox=dict(boxstyle="round,pad=0.25", fc=Y if i else B, ec="#888", lw=0.8))
    for i in range(n):
        if not out[i]: continue
        am = math.radians((angs[i - 1] + angs[i]) / 2 if i else 0)
        if i == 0: continue
        x, y = 4.75 * math.cos(am), 4.75 * math.sin(am)
        ax.text(x, y, out[i], ha="center", va="center", fontsize=8.5, color=RED, fontweight="bold")
        ax.annotate("", xy=(4.25 * math.cos(am), 4.25 * math.sin(am)), xytext=(3.3 * math.cos(am), 3.3 * math.sin(am)), arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.1))
    # acetyl CoA entry from oxaloacetic + acetyl-CoA -> citric
    am = math.radians((angs[7] + 360 + angs[0]) / 2)
    ax.text(-1.6, 5.3, "Acetyl-CoA (2C)", ha="center", fontsize=9, fontweight="bold", color=BLUE, bbox=dict(boxstyle="round,pad=0.2", fc=B, ec=BLUE))
    arr(ax, (-1.3, 5.05), (-1.0, 3.55), c=BLUE, lw=1.6)
    ax.text(0, 0.35, "Krebs cycle\n(TCA / citric acid cycle)", ha="center", va="center", fontsize=10, fontweight="bold")
    ax.text(0, -0.75, "in mitochondrial matrix\nper turn: 2 CO$_2$, 3 NADH$_2$,\n1 FADH$_2$, 1 ATP", ha="center", va="center", fontsize=8.3)
    return save(fig, path)


def atp(path):
    fig, ax = plt.subplots(figsize=(7.0, 2.4)); ax.set_xlim(0, 15); ax.set_ylim(0, 4.6); ax.axis("off")
    def mol(x0, n, lab):
        ax.add_patch(Polygon([(x0, 1.2), (x0 + 1.0, 0.8), (x0 + 1.6, 1.6), (x0 + 1.0, 2.4), (x0, 2.0)], fc="#C5E0B4", ec=INK, lw=1))
        ax.text(x0 + 0.8, 1.6, "Ribose", ha="center", va="center", fontsize=7.5)
        ax.add_patch(FancyBboxPatch((x0 + 0.1, 2.9), 1.4, 0.9, boxstyle="round,pad=0.05", fc=B, ec=INK, lw=1)); ax.text(x0 + 0.8, 3.35, "Adenine", ha="center", va="center", fontsize=7.5)
        ax.plot([x0 + 0.8, x0 + 0.8], [2.3, 2.9], color=INK, lw=1)
        xp = x0 + 1.6
        for k in range(n):
            xc = xp + 0.75 + k * 1.05
            ax.plot([xp + (k * 1.05), xc - 0.38], [1.6, 1.6], color=RED if k else INK, lw=2.4 if k else 1.2)
            ax.add_patch(Circle((xc, 1.6), 0.38, fc="#FFD966", ec=INK, lw=1)); ax.text(xc, 1.6, "P", ha="center", va="center", fontsize=9, fontweight="bold")
        ax.text(x0 + 2.4, 0.25, lab, ha="center", fontsize=10, fontweight="bold")
    mol(0.3, 3, "ATP"); mol(8.4, 2, "ADP")
    ax.add_patch(Circle((13.9, 1.6), 0.38, fc="#FFD966", ec=INK, lw=1)); ax.text(13.9, 1.6, "P", ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(13.9, 0.9, "inorganic\nphosphate", ha="center", va="top", fontsize=7.5)
    ax.text(13.1, 1.55, "+", fontsize=13, ha="center", va="center")
    arr(ax, (5.7, 2.0), (8.0, 2.0), lw=2); ax.text(6.85, 2.3, "+ H$_2$O", ha="center", fontsize=8.5)
    ax.text(6.85, 1.3, "energy released\n(≈ 7.3 kcal/mol)", ha="center", va="top", fontsize=8, color=RED)
    ax.text(2.9, 2.2, "high-energy\nphosphate bonds", fontsize=7.5, color=RED, ha="center")
    return save(fig, path)


def energy(path):
    """Corrected diagram of exercise Q5 + anaerobic respiration."""
    fig, axs = plt.subplots(1, 2, figsize=(9.0, 4.6), gridspec_kw=dict(width_ratios=[1.15, 1]))
    ax = axs[0]; ax.set_xlim(0, 12); ax.set_ylim(0, 11); ax.axis("off"); ax.set_title("(a) Aerobic: energy from carbohydrates, fats, proteins", fontsize=9.5)
    for x, t in [(0.3, "Lipids (fats)"), (4.3, "Carbohydrates"), (8.3, "Proteins")]: box(ax, x, 9.4, 3.4, 1.0, t, O, 9)
    for x, t in [(0.3, "Fatty acids"), (4.3, "Glycolysis"), (8.3, "Amino acids")]: box(ax, x, 7.2, 3.4, 1.0, t, B, 9)
    for x in (2.0, 6.0, 10.0): arr(ax, (x, 9.4), (x, 8.2))
    box(ax, 4.3, 5.1, 3.4, 1.0, "Pyruvic acid", Y, 9); arr(ax, (6.0, 7.2), (6.0, 6.1))
    box(ax, 4.3, 3.0, 3.4, 1.0, "Acetyl-CoA", Y, 9); arr(ax, (6.0, 5.1), (6.0, 4.0))
    arr(ax, (2.0, 7.2), (4.4, 3.7)); arr(ax, (10.0, 7.2), (7.6, 3.7))
    box(ax, 4.3, 1.4, 3.4, 0.9, "Krebs cycle", G, 9); arr(ax, (6.0, 3.0), (6.0, 2.3))
    ax.text(6.0, 0.25, "CO$_2$ + H$_2$O + Energy (ATP)", ha="center", fontsize=9.5, fontweight="bold"); arr(ax, (6.0, 1.4), (6.0, 0.75))
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(0, 11); ax.axis("off"); ax.set_title("(b) Anaerobic respiration (glycolysis + fermentation)", fontsize=9.5)
    box(ax, 3.0, 9.4, 4.0, 1.0, "Glucose", Y, 9.5); box(ax, 3.0, 7.2, 4.0, 1.0, "Glycolysis", B, 9.5); arr(ax, (5, 9.4), (5, 8.2))
    box(ax, 3.0, 5.0, 4.0, 1.0, "Pyruvic acid", Y, 9.5); arr(ax, (5, 7.2), (5, 6.0))
    for x, t, s in [(0.1, "Alcohol + CO$_2$", "Yeast"), (3.4, "Other products", "vinegar, vitamins\n(various microbes)"), (6.7, "Lactic acid", "muscle cells,\nRBCs (erythrocytes)")]:
        box(ax, x, 2.4, 3.2, 1.0, t, P, 8.5); ax.text(x + 1.6, 1.85, s, ha="center", va="top", fontsize=8)
        arr(ax, (5, 5.0), (x + 1.6, 3.4));
    ax.text(5, 4.15, "fermentation", ha="center", fontsize=8, style="italic", bbox=dict(fc="white", ec="none", pad=0.5))
    return save(fig, path)


def proteins(path):
    fig, ax = plt.subplots(figsize=(6.6, 4.2)); ax.set_xlim(-6, 6); ax.set_ylim(-3.9, 3.9); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, 0), 1.05, fc="#FFD966", ec=INK, lw=1.3)); ax.text(0, 0, "Amino\nacids", ha="center", va="center", fontsize=10, fontweight="bold")
    items = [("Skin: melanin,\nkeratin", 90), ("Bones: ossein", 35), ("Cells: membrane\nproteins, enzymes", -15), ("Pancreas: insulin,\ntrypsin", -65),
             ("Pituitary gland:\nvarious hormones", -115), ("Muscles: actin\nand myosin", -165), ("Blood: haemoglobin,\nantibodies", 145)]
    for t, a in items:
        r = math.radians(a); x, y = 3.9 * math.cos(r) * 1.12, 2.95 * math.sin(r)
        ax.text(x, y, t, ha="center", va="center", fontsize=8.5, bbox=dict(boxstyle="round,pad=0.3", fc=G, ec="#888"))
        arr(ax, (1.1 * math.cos(r), 1.1 * math.sin(r)), (x - 0.95 * math.cos(r) * 1.4, y - 0.5 * math.sin(r) * 1.3), lw=1.2)
    return save(fig, path)


def chrom_shape(ax, x, y, h=1.0, w=0.16, c="#E06666", ang=0.0, single=False, c2=None):
    """X-shaped duplicated chromosome (two sister chromatids joined at centromere) or a single chromatid."""
    ca, sa = math.cos(ang), math.sin(ang)
    def seg(dx):
        px, py = x + dx * ca, y + dx * sa
        ax.plot([px - h / 2 * sa * -1 * 0 + (-h / 2) * -sa, px + (h / 2) * -sa], [py - (-h / 2) * ca * -1 * 0 + (-h / 2) * ca, py + (h / 2) * ca],
                color=c if dx <= 0 or c2 is None else c2, lw=w * 30, solid_capstyle="round")
    if single: seg(0)
    else: seg(-w * 0.55); seg(w * 0.55)
    ax.plot(x, y, "o", color=INK, ms=w * 18 if not single else w * 14)


def chromosome(path):
    fig, ax = plt.subplots(figsize=(3.4, 3.4)); ax.set_xlim(-2.4, 2.4); ax.set_ylim(-2.2, 2.2); ax.set_aspect("equal"); ax.axis("off")
    for dx in (-0.28, 0.28):
        ax.add_patch(FancyBboxPatch((dx - 0.2, 0.15), 0.4, 1.55, boxstyle="round,pad=0,rounding_size=0.2", fc="#E06666", ec=INK, lw=1))
        ax.add_patch(FancyBboxPatch((dx - 0.2, -1.95), 0.4, 1.95, boxstyle="round,pad=0,rounding_size=0.2", fc="#E06666", ec=INK, lw=1))
    ax.add_patch(Ellipse((0, 0.07), 0.95, 0.32, fc="#404040", ec=INK))
    for t, p, q in [("Sister chromatids", (0.3, 1.2), (0.8, 1.9)), ("Centromere", (0.45, 0.07), (1.0, 0.3)), ("Short arm (p)", (-0.45, 0.9), (-2.4, 1.5)),
                    ("Long arm (q)", (-0.45, -1.0), (-2.4, -1.4)), ("Telomere", (0.3, -1.9), (0.8, -2.15))]:
        ax.annotate(t, xy=p, xytext=q, fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))
    return save(fig, path)


def _cell(ax, cx, cy, r=1.0, nucleus=False, plant=False):
    if plant: ax.add_patch(Rectangle((cx - r, cy - r * 0.85), 2 * r, 1.7 * r, fc="#F2F9EC", ec=GREEN, lw=1.6))
    else: ax.add_patch(Ellipse((cx, cy), 2 * r, 1.7 * r, fc="#FFF8E7", ec=INK, lw=1.2))
    if nucleus: ax.add_patch(Circle((cx, cy), r * 0.5, fc="none", ec=PURPLE, lw=1, ls="--"))


def _centriole(ax, x, y):
    ax.add_patch(Rectangle((x - 0.06, y - 0.03), 0.12, 0.06, fc=INK)); ax.add_patch(Rectangle((x - 0.03, y - 0.08), 0.06, 0.16, fc=INK))


def mitosis(path):
    fig, axs = plt.subplots(1, 6, figsize=(11.6, 2.9)); C1, C2 = "#E06666", "#5B9BD5"
    titles = ["Interphase\n(DNA doubled)", "Prophase", "Metaphase", "Anaphase", "Telophase", "Cytokinesis\n(2 daughter cells, 2n)"]
    for k, ax in enumerate(axs):
        ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.35, 1.25); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(titles[k], fontsize=9)
    # 2n = 4 : two homologous pairs (long red/blue, short red/blue)
    pairs = [(C1, 0.55), (C2, 0.55), (C1, 0.32), (C2, 0.32)]
    ax = axs[0]; _cell(ax, 0, 0); ax.add_patch(Circle((0, 0), 0.55, fc="#F3E5F5", ec=PURPLE, lw=1)); ax.add_patch(Circle((0.18, 0.12), 0.12, fc=PURPLE))
    th = np.linspace(0, 6 * np.pi, 120)
    for i, (c, h) in enumerate(pairs): ax.plot(-0.3 + 0.17 * i + 0.05 * np.sin(th * 2) , -0.35 + th / th[-1] * 0.6 * (h / 0.55), color=c, lw=0.8)
    _centriole(ax, 0.75, 0.55)
    ax = axs[1]; _cell(ax, 0, 0); ax.add_patch(Circle((0, 0), 0.62, fc="none", ec=PURPLE, lw=1, ls=(0, (3, 3))))
    for (c, h), (x, y, a) in zip(pairs, [(-0.3, 0.15, 0.4), (0.25, 0.2, -0.3), (-0.15, -0.3, 1.1), (0.3, -0.25, 0.2)]): chrom_shape(ax, x, y, h, 0.07, c, a)
    _centriole(ax, -0.85, 0.35); _centriole(ax, 0.85, -0.35)
    ax = axs[2]; _cell(ax, 0, 0); ax.plot([0, 0], [-0.8, 0.8], color=GREY, lw=0.6, ls=":")
    ys = [0.5, 0.18, -0.15, -0.45]
    for (c, h), y in zip(pairs, ys):
        chrom_shape(ax, 0, y, h * 0.55, 0.07, c, math.pi / 2)
        for s in (-1, 1): ax.plot([0, s * 0.9], [y, 0], color="#70AD47", lw=0.5)
    _centriole(ax, -0.92, 0); _centriole(ax, 0.92, 0); ax.text(0, -1.2, "equatorial plane", ha="center", fontsize=7, color=GREY)
    ax = axs[3]; _cell(ax, 0, 0, 1.1)
    for (c, h), y in zip(pairs, ys):
        for s in (-1, 1):
            x0 = s * 0.42
            ax.plot([x0, x0 + s * 0.18], [y * 0.8, y * 0.8 + h * 0.3], color=c, lw=2.2, solid_capstyle="round")
            ax.plot([x0, x0 + s * 0.18], [y * 0.8, y * 0.8 - h * 0.3], color=c, lw=2.2, solid_capstyle="round")
            ax.plot(x0, y * 0.8, "o", color=INK, ms=2.5); ax.plot([x0, s * 1.0], [y * 0.8, 0], color="#70AD47", lw=0.5)
    _centriole(ax, -1.0, 0); _centriole(ax, 1.0, 0); ax.text(0, -1.2, "‘bunch of bananas’", ha="center", fontsize=7, color=GREY)
    ax = axs[4]; ax.add_patch(Ellipse((0, 0), 2.5, 1.5, fc="#FFF8E7", ec=INK, lw=1.2))
    ax.plot([0, 0], [0.75, 0.5], color=INK, lw=1.2); ax.plot([0, 0], [-0.75, -0.5], color=INK, lw=1.2)
    for s in (-1, 1):
        ax.add_patch(Circle((s * 0.62, 0), 0.38, fc="#F3E5F5", ec=PURPLE, lw=1))
        for i, (c, h) in enumerate(pairs): ax.plot(s * 0.62 - 0.2 + 0.13 * i + 0.03 * np.sin(th[:60] * 3), -0.2 + th[:60] / th[59] * 0.4 * (h / 0.55), color=c, lw=0.8)
    ax.text(0, -1.2, "notch / furrow", ha="center", fontsize=7, color=GREY)
    ax = axs[5]
    for s in (-1, 1):
        ax.add_patch(Ellipse((s * 0.63, 0.25), 1.15, 0.95, fc="#FFF8E7", ec=INK, lw=1.1)); ax.add_patch(Circle((s * 0.63, 0.25), 0.26, fc="#F3E5F5", ec=PURPLE))
        ax.add_patch(Rectangle((s * 0.63 - 0.55, -1.05), 1.1, 0.8, fc="#F2F9EC", ec=GREEN, lw=1.4)); ax.add_patch(Circle((s * 0.63, -0.65), 0.2, fc="#F3E5F5", ec=PURPLE))
    ax.text(0, 0.95, "animal", ha="center", fontsize=7.5); ax.text(0, -1.3, "plant: cell plate", ha="center", fontsize=7.5)
    return save(fig, path)


def prophase1(path):
    fig, axs = plt.subplots(1, 5, figsize=(11.0, 2.9)); C1, C2 = "#E06666", "#5B9BD5"
    T = ["1. Leptotene", "2. Zygotene", "3. Pachytene", "4. Diplotene", "5. Diakinesis"]
    D = ["chromosomes thread-like,\nbegin to condense", "homologous chromosomes\npair (synapsis)", "bivalent / tetrad; crossing\nover → recombination",
         "homologues separate;\nchiasmata visible", "chromosomes most condensed;\nnuclear membrane disappears"]
    th = np.linspace(0, 1, 80)
    for k, ax in enumerate(axs):
        ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.75, 1.2); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(T[k], fontsize=9.5, fontweight="bold")
        ax.add_patch(Circle((0, 0), 1.05, fc="#F3E5F5" if k < 4 else "white", ec=PURPLE, lw=1.1, ls="-" if k < 4 else (0, (3, 3))))
        ax.text(0, -1.25, D[k], ha="center", va="top", fontsize=7.4)
        if k == 0:
            ax.plot(-0.35 + 0.08 * np.sin(th * 18), -0.6 + 1.2 * th, color=C1, lw=0.9); ax.plot(0.35 + 0.08 * np.sin(th * 18 + 1), -0.6 + 1.2 * th, color=C2, lw=0.9)
        elif k == 1:
            ax.plot(-0.12 + 0.05 * np.sin(th * 14), -0.6 + 1.2 * th, color=C1, lw=1.3); ax.plot(0.12 + 0.05 * np.sin(th * 14), -0.6 + 1.2 * th, color=C2, lw=1.3)
            ax.text(0.35, 0.65, "synapsis", fontsize=7, color=GREY)
        elif k == 2:
            for dx, c in [(-0.27, C1), (-0.11, C1), (0.11, C2), (0.27, C2)]:
                ax.plot([dx, dx], [-0.7, 0.7], color=c, lw=3.2, solid_capstyle="round")
            # exchanged segment
            ax.plot([-0.11, -0.11], [0.25, 0.7], color=C2, lw=3.2, solid_capstyle="round"); ax.plot([0.11, 0.11], [0.25, 0.7], color=C1, lw=3.2, solid_capstyle="round")
            ax.plot([-0.4, 0.4], [0.0, 0.0], "o", color=INK, ms=0); ax.plot([-0.19, 0.19], [-0.05, -0.05], "o", color=INK, ms=3)
            ax.text(0.45, 0.45, "crossing\nover", fontsize=7, color=RED)
        elif k == 3:
            # X-shaped bivalent with chiasma
            ax.plot([-0.45, -0.05, -0.45], [0.75, 0.25, -0.75], color=C1, lw=3, solid_capstyle="round")
            ax.plot([-0.3, 0.05, -0.3], [0.75, 0.25, -0.75], color=C1, lw=3, solid_capstyle="round")
            ax.plot([0.45, 0.05, 0.45], [0.75, 0.25, -0.75], color=C2, lw=3, solid_capstyle="round")
            ax.plot([0.3, -0.05, 0.3], [0.75, 0.25, -0.75], color=C2, lw=3, solid_capstyle="round")
            ax.text(0.15, 0.32, "chiasma", fontsize=7, color=RED)
        else:
            for dx, c in [(-0.16, C1), (-0.06, C1), (0.06, C2), (0.16, C2)]: ax.plot([dx, dx], [-0.4, 0.4], color=c, lw=4, solid_capstyle="round")
            ax.plot([-0.06, -0.06], [0.1, 0.4], color=C2, lw=4, solid_capstyle="round"); ax.plot([0.06, 0.06], [0.1, 0.4], color=C1, lw=4, solid_capstyle="round")
            ax.text(0, 0.62, "short, thick", fontsize=7, ha="center", color=GREY)
    return save(fig, path)


def meiosis(path):
    fig, ax = plt.subplots(figsize=(9.6, 3.8)); ax.set_xlim(0, 20); ax.set_ylim(-0.8, 7.4); ax.axis("off")
    C1, C2 = "#E06666", "#5B9BD5"
    def cell(x, y, r, chroms):
        ax.add_patch(Circle((x, y), r, fc="#FFF8E7", ec=INK, lw=1.2))
        for dx, dy, h, cols in chroms:
            for j, c in enumerate(cols):
                xx = x + dx + (j - (len(cols) - 1) / 2) * 0.13
                ax.plot([xx, xx], [y + dy - h / 2, y + dy + h / 2], color=c, lw=3, solid_capstyle="round")
    # parent 2n = 4 (duplicated): long pair (red / blue), short pair
    cell(2.0, 3.5, 1.6, [(-0.6, 0.2, 1.4, [C1, C1]), (-0.15, 0.2, 1.4, [C2, C2]), (0.35, -0.2, 0.8, [C1, C1]), (0.8, -0.2, 0.8, [C2, C2])])
    ax.text(2.0, 1.3, "Parent cell (2n = 4)\nDNA duplicated", ha="center", va="top", fontsize=8.5)
    # after meiosis I : two n cells with recombined sister chromatids
    cell(7.6, 5.4, 1.15, [(-0.3, 0.1, 1.2, [C1, C2]), (0.35, -0.1, 0.7, [C2, C2])])
    cell(7.6, 1.6, 1.15, [(-0.3, 0.1, 1.2, [C2, C1]), (0.35, -0.1, 0.7, [C1, C1])])
    arr(ax, (3.7, 4.0), (6.3, 5.1)); arr(ax, (3.7, 3.0), (6.3, 1.9))
    ax.text(4.9, 6.2, "MEIOSIS I\n(reductional)", ha="center", fontsize=9, fontweight="bold", color=BLUE)
    ax.text(4.9, 3.5, "crossing over;\nhomologues separate", ha="center", va="center", fontsize=7.8)
    ax.text(7.6, -0.3, "2 haploid cells (n = 2)", ha="center", fontsize=8.5)
    # meiosis II: 4 n cells single chromatids
    gam = [[(-0.2, 0.1, 1.1, [C1]), (0.25, -0.1, 0.65, [C2])], [(-0.2, 0.1, 1.1, [C2]), (0.25, -0.1, 0.65, [C2])],
           [(-0.2, 0.1, 1.1, [C2]), (0.25, -0.1, 0.65, [C1])], [(-0.2, 0.1, 1.1, [C1]), (0.25, -0.1, 0.65, [C1])]]
    for i, (y, src) in enumerate([(6.4, 5.4), (4.4, 5.4), (2.6, 1.6), (0.6, 1.6)]):
        cell(14.0, y, 0.82, gam[i]); arr(ax, (8.9, src[0] if False else src), (13.0, y), lw=1.3) if False else arr(ax, (8.9, src), (13.0, y), lw=1.3)
    ax.text(11.0, 7.0, "MEIOSIS II\n(like mitosis)", ha="center", fontsize=9, fontweight="bold", color=GREEN)
    ax.text(17.6, 3.5, "4 haploid cells\n(n = 2), each\ngenetically\ndifferent from\nparent and\nfrom each other\n→ gametes /\nspores", ha="center", va="center", fontsize=8.5)
    return save(fig, path)


def onion(path):
    fig, ax = plt.subplots(figsize=(5.2, 3.0)); ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    ax.add_patch(Polygon([(1.2, 4.6), (2.2, 5.8), (3.2, 4.6), (3.0, 3.2), (1.4, 3.2)], fc="#E6B8B7", ec=INK, lw=1.2))
    ax.add_patch(Rectangle((0.6, 0.3), 3.2, 3.0, fc="#DDEBF7", ec=INK, lw=1.2, alpha=0.8)); ax.text(2.2, 0.55, "water", ha="center", fontsize=8, color=BLUE)
    for dx in (-0.5, -0.2, 0.1, 0.4): ax.plot([2.2 + dx, 2.2 + dx * 1.6], [3.2, 1.2], color="#7F6000", lw=1.2)
    ax.text(2.2, 5.95, "onion (4–5 days)", ha="center", fontsize=8)
    steps = ["1. Cut root tips", "2. Stain: iodine in watch glass", "3. Place on slide, press gently", "4. Add 1–2 drops water,\n    cover slip (no air bubble)", "5. Observe under compound\n    microscope → stages of mitosis"]
    for i, s in enumerate(steps): ax.text(4.6, 5.4 - i * 1.1, s, fontsize=8.5, va="top")
    return save(fig, path)


ALL = dict(respiratory=respiratory, overview=overview, mitochondrion=mitochondrion, krebs=krebs, atp=atp, energy=energy, proteins=proteins,
           chromosome=chromosome, mitosis=mitosis, prophase1=prophase1, meiosis=meiosis, onion=onion)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
