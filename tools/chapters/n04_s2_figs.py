"""Diagrams for Notes – Std 10 Science 2, Ch 4 Environmental Management."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Polygon, Circle, Wedge, FancyBboxPatch
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, V = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"


def foodchain(path):
    fig, axs = plt.subplots(1, 2, figsize=(10.0, 3.6), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax = axs[0]; ax.set_xlim(0, 15); ax.set_ylim(0, 6.2); ax.axis("off"); ax.set_title("(a) Food chain of a paddy-field ecosystem (Exercise Q1)", fontsize=9.5)
    items = [("Paddy", "Producer\n(T1)", G), ("Grasshopper", "Primary consumer\n(herbivore, T2)", Y), ("Frog", "Secondary\nconsumer (T3)", O),
             ("Snake", "Tertiary\nconsumer (T4)", P), ("Eagle", "Top consumer\n(T5)", B)]
    for i, (n, r, c) in enumerate(items):
        x = 0.1 + i * 3.0; box(ax, x, 3.4, 2.4, 1.0, n, c, 8.0); ax.text(x + 1.2, 3.1, r, ha="center", va="top", fontsize=7.5)
        if i: arr(ax, (x - 0.6, 3.9), (x, 3.9))
    ax.text(7.5, 5.5, "Sun → energy flows in one direction →", ha="center", fontsize=9, color=ORANGE)
    ax.text(7.5, 0.7, "Decomposers (bacteria, fungi) act on dead matter of all levels → minerals back to soil", ha="center", fontsize=8,
            bbox=dict(boxstyle="round,pad=0.3", fc="#EDEDED", ec=GREY))
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(0, 7); ax.axis("off"); ax.set_title("(b) Food web – interlinked food chains", fontsize=9.5)
    nodes = {"Paddy / grass": (5, 0.6), "Grasshopper": (2.0, 2.4), "Rat": (5.0, 2.4), "Insect-eating bird": (8.2, 4.1), "Frog": (2.0, 4.3),
             "Snake": (5.0, 4.6), "Eagle": (5.0, 6.4)}
    for n, (x, y) in nodes.items():
        ax.text(x, y, n, ha="center", va="center", fontsize=8.5, bbox=dict(boxstyle="round,pad=0.25", fc=G if y < 1 else Y, ec="#888"))
    links = [("Paddy / grass", "Grasshopper"), ("Paddy / grass", "Rat"), ("Grasshopper", "Frog"), ("Grasshopper", "Insect-eating bird"), ("Frog", "Snake"),
             ("Rat", "Snake"), ("Snake", "Eagle"), ("Insect-eating bird", "Eagle")]
    for a, b in links:
        (x1, y1), (x2, y2) = nodes[a], nodes[b]; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
        arr(ax, (x1 + ux * 0.45, y1 + uy * 0.35), (x2 - ux * 0.45, y2 - uy * 0.35), lw=1.1, ms=11)
    return save(fig, path)


def pyramid(path):
    fig, ax = plt.subplots(figsize=(6.0, 3.6)); ax.set_xlim(-6, 6.5); ax.set_ylim(-0.3, 5.4); ax.axis("off")
    E = [10000, 1000, 100, 10]; names = ["Producers (paddy)", "Primary consumers (grasshopper)", "Secondary consumers (frog)", "Tertiary consumers (snake)"]
    cols = ["#A9D18E", "#FFE699", "#F4B183", "#F4B6C2"]
    for i in range(4):
        w0, w1 = 5.0 - i * 1.15, 5.0 - (i + 1) * 1.15
        ax.add_patch(Polygon([(-w0, i * 1.2), (w0, i * 1.2), (w1, (i + 1) * 1.2), (-w1, (i + 1) * 1.2)], fc=cols[i], ec=INK, lw=1.1))
        ax.text(0, i * 1.2 + (0.45 if i == 3 else 0.6), (names[i] if i < 3 else "Tertiary\n(snake)") + f"\n{E[i]:,} J", ha="center", va="center", fontsize=8 if i < 3 else 7)
        if i: ax.text(5.2 - i * 0.6, i * 1.2 + 0.1, "10%", fontsize=8, color=RED)
    ax.text(0, 5.1, "Energy pyramid – always upright (10% law)", ha="center", fontsize=9.5, fontweight="bold")
    ax.text(-5.9, 4.2, "~90% lost as heat\nat each level", fontsize=8, color=RED)
    return save(fig, path)


def ecosystem(path):
    fig, ax = plt.subplots(figsize=(9.4, 4.6)); ax.set_xlim(0, 20); ax.set_ylim(0, 10); ax.axis("off")
    box(ax, 8.0, 8.7, 4.0, 1.0, "Ecosystem", "#FFD966", 11)
    box(ax, 1.5, 6.8, 5.5, 0.9, "Abiotic components", B, 10); box(ax, 12.5, 6.8, 5.5, 0.9, "Biotic components", G, 10)
    arr(ax, (9.0, 8.7), (5.0, 7.7)); arr(ax, (11.0, 8.7), (15.0, 7.7))
    ab = [("Physical factors", "air, water, vapour,\nminerals, soil, sunlight"), ("Inorganic substances", "H, O, N, Ca, Fe,\nNa, K"), ("Organic substances", "proteins,\ncarbohydrates, fats")]
    for i, (h, d) in enumerate(ab):
        x = 0.1 + i * 2.95; box(ax, x, 4.9, 2.8, 0.85, h, Y, 8.2); ax.text(x + 1.4, 4.65, d, ha="center", va="top", fontsize=7.8); arr(ax, (4.25, 6.8), (x + 1.4, 5.75), lw=1.1, ms=10)
    box(ax, 10.3, 4.9, 2.8, 0.85, "Autotrophs", Y, 8.5); box(ax, 15.8, 4.9, 3.4, 0.85, "Heterotrophs", Y, 8.5)
    arr(ax, (14.0, 6.8), (11.7, 5.75), lw=1.1, ms=10); arr(ax, (16.5, 6.8), (17.5, 5.75), lw=1.1, ms=10)
    ax.text(11.7, 4.65, "Producers\n(green plants)", ha="center", va="top", fontsize=7.8)
    for i, (h, d) in enumerate([("Consumers", "primary → secondary\n→ tertiary"), ("Decomposers", "bacteria, fungi")]):
        x = 13.9 + i * 3.1; box(ax, x, 2.4, 2.9, 0.85, h, O, 8.5); ax.text(x + 1.45, 2.15, d, ha="center", va="top", fontsize=7.8); arr(ax, (17.5, 4.9), (x + 1.45, 3.25), lw=1.1, ms=10)
    ax.text(5.0, 1.5, "Interactions between biotic and abiotic factors → ecosystem\n(smallest: a pond;  largest: the Earth)", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def factors(path):
    fig, ax = plt.subplots(figsize=(8.6, 3.6)); ax.set_xlim(0, 18); ax.set_ylim(0, 7.6); ax.axis("off")
    box(ax, 6.0, 6.4, 6.0, 1.0, "Factors affecting environment", "#FFD966", 10)
    box(ax, 1.0, 4.6, 5.0, 0.9, "Natural factors", B, 9.5); box(ax, 12.0, 4.6, 5.0, 0.9, "Man-made factors", O, 9.5)
    arr(ax, (8.0, 6.4), (3.5, 5.5)); arr(ax, (10.0, 6.4), (14.5, 5.5))
    nat = "earthquakes\nfloods, droughts\ncyclones, storms\nvolcanoes\nlandslides, tsunami\nforest fires (natural)"
    man = "deforestation\npollution (air, water, soil, noise)\nindustrialisation\nunplanned urbanisation\npopulation explosion\noveruse of resources, mining"
    ax.text(3.5, 4.3, nat, ha="center", va="top", fontsize=8.5); ax.text(14.5, 4.3, man, ha="center", va="top", fontsize=8.5)
    ax.text(9.0, 3.0, "“The Earth is sufficient to\nsatisfy everyone’s need\nbut not the greed.”\n– Mahatma Gandhi", ha="center", va="center", fontsize=8.5, style="italic", color=GREEN)
    return save(fig, path)


def biodiversity(path):
    fig, ax = plt.subplots(figsize=(8.6, 3.0)); ax.set_xlim(0, 18); ax.set_ylim(0, 6.2); ax.axis("off")
    box(ax, 6.5, 5.0, 5.0, 0.95, "Biodiversity (3 levels)", "#FFD966", 10)
    lv = [("Genetic diversity", "variation within one species\ne.g. each human is different;\nvarieties of rice, mango", G),
          ("Species diversity", "variety of species in a region\ne.g. plants, animals, microbes", Y),
          ("Ecosystem diversity", "variety of ecosystems in a region\ne.g. forest, grassland, desert,\npond, sea; natural / artificial", B)]
    for i, (h, d, c) in enumerate(lv):
        x = 0.3 + i * 6.0; box(ax, x, 3.0, 5.4, 0.95, h, c, 9.5); ax.text(x + 2.7, 2.7, d, ha="center", va="top", fontsize=8.3); arr(ax, (9.0, 5.0), (x + 2.7, 3.95))
    return save(fig, path)


def threatened(path):
    fig, ax = plt.subplots(figsize=(8.8, 3.2)); ax.set_xlim(0, 20); ax.set_ylim(0, 7); ax.axis("off")
    box(ax, 6.5, 5.8, 7.0, 0.95, "Threatened species (IUCN Red List)", "#F4B6C2", 10)
    cl = [("Endangered", "may become extinct in near\nfuture without conservation\nlion-tailed monkey,\nlesser florican", RED),
          ("Rare", "number considerably\ndeclined; endemic\nred panda, musk deer", ORANGE),
          ("Vulnerable", "number very low and\ncontinues to decline\ntiger, lion", PURPLE),
          ("Indeterminate", "seem endangered but no\ndefinite data (shy)\ngiant squirrel (Shekru)", BLUE)]
    for i, (h, d, c) in enumerate(cl):
        x = 0.2 + i * 5.0; box(ax, x, 3.8, 4.6, 0.9, h, "white", 9.5, ec=c, lw=2); ax.text(x + 2.3, 3.5, d, ha="center", va="top", fontsize=8)
        arr(ax, (10.0, 5.8), (x + 2.3, 4.7), lw=1.1, ms=10)
    return save(fig, path)


def hotspots(path):
    fig, ax = plt.subplots(figsize=(6.6, 2.9)); ax.set_xlim(0, 13); ax.set_ylim(0, 5.6); ax.axis("off")
    ax.add_patch(Wedge((2.6, 2.7), 2.2, 90, 90 + 360 * 0.157, fc="#A9D18E", ec=INK)); ax.add_patch(Wedge((2.6, 2.7), 2.2, 90 + 360 * 0.157, 450, fc="#EDEDED", ec=INK))
    ax.text(2.6, 5.25, "Earlier: hotspots = 15.7% of Earth", ha="center", fontsize=8.5)
    ax.add_patch(Wedge((8.4, 2.7), 2.2, 90, 90 + 360 * 0.023, fc="#548235", ec=INK)); ax.add_patch(Wedge((8.4, 2.7), 2.2, 90 + 360 * 0.023, 450, fc="#EDEDED", ec=INK))
    ax.text(8.4, 5.25, "Now: only 2.3% left (86% destroyed)", ha="center", fontsize=8.5)
    arr(ax, (4.9, 2.7), (6.1, 2.7))
    ax.text(11.0, 2.7, "34 hotspots\nin the world\n\n1,50,000 plant\nspecies (50%)", fontsize=8.5, va="center")
    return save(fig, path)


def role(path):
    fig, ax = plt.subplots(figsize=(8.4, 4.2)); ax.set_xlim(-8.5, 8.5); ax.set_ylim(-4.2, 4.2); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, 0), 1.35, fc="#FFD966", ec=INK, lw=1.3)); ax.text(0, 0, "My role in\nenvironment", ha="center", va="center", fontsize=9.5, fontweight="bold")
    items = [("Conservation", "conserve available\nresources", 90), ("Control", "prevent harm, stop harmful\nactivities, change mindset", 30),
             ("Production", "revive harmed factors,\ninnovation", -30), ("Awareness", "education, guidance,\norganisation, participation", -90),
             ("Prevention", "prevent possible harm,\nnew plans", -150), ("Preservation", "preserve what is left,\nunknown regions", 150)]
    for h, d, a in items:
        r = math.radians(a); x, y = 5.0 * math.cos(r), 3.1 * math.sin(r)
        ax.text(x, y, f"$\\bf{{{h}}}$\n{d}", ha="center", va="center", fontsize=8, bbox=dict(boxstyle="round,pad=0.35", fc=G, ec="#888"))
        arr(ax, (1.4 * math.cos(r), 1.4 * math.sin(r)), (0.6 * x, 0.6 * y), lw=1.1, ms=10)
    return save(fig, path)


ALL = dict(foodchain=foodchain, pyramid=pyramid, ecosystem=ecosystem, factors=factors, biodiversity=biodiversity, threatened=threatened, hotspots=hotspots, role=role)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(os.path.join(out, k + ".png")))
