"""Diagrams for Notes – Std 10 Science 1, Ch 5 Heat."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, FancyBboxPatch, Wedge
import numpy as np

RED, BLUE, GREEN = "#C00000", "#2F75B5", "#548235"


def thermometer(ax, x, y0, y1, lvl, w=0.16):
    ax.add_patch(Rectangle((x - w / 2, y0), w, y1 - y0, fc="white", ec=INK, lw=0.9, zorder=5))
    ax.add_patch(Circle((x, y0), w * 1.2, fc=RED, ec=INK, lw=0.9, zorder=6))
    ax.add_patch(Rectangle((x - w / 4, y0), w / 2, lvl - y0, fc=RED, ec="none", zorder=6))


def burner(ax, cx, top):
    ax.add_patch(Rectangle((cx - 0.18, top - 1.3), 0.36, 1.3, fc="#BFBFBF", ec=INK, lw=1.1))
    ax.add_patch(Rectangle((cx - 0.55, top - 1.45), 1.1, 0.18, fc="#7F7F7F", ec=INK, lw=1.1))
    ax.add_patch(Polygon([[cx - 0.17, top], [cx, top + 0.85], [cx + 0.17, top]], fc="#5B9BD5", ec="#2F5597", lw=0.8))


def setup(path):
    fig, ax = plt.subplots(figsize=(4.4, 3.8)); ax.set_xlim(0, 8); ax.set_ylim(-0.4, 7.2); ax.set_aspect("equal"); ax.axis("off")
    # tripod / stand
    ax.plot([2.0, 2.4, 2.4], [0.0, 2.9, 2.9], color="#7F7F7F", lw=2); ax.plot([5.6, 5.2], [0.0, 2.9], color="#7F7F7F", lw=2)
    ax.add_patch(Rectangle((1.9, 2.9), 3.8, 0.12, fc="#7F7F7F", ec=INK))
    ax.add_patch(Rectangle((2.6, 3.02), 2.4, 2.4, fc="#DDEBF7", ec="none"))
    ax.plot([2.6, 2.6, 5.0, 5.0], [5.6, 3.02, 3.02, 5.6], color=INK, lw=1.6)
    rng = np.random.default_rng(1)
    for _ in range(9):
        x, y = rng.uniform(2.8, 4.6), rng.uniform(3.2, 4.9)
        ax.add_patch(Rectangle((x, y), 0.35, 0.3, angle=rng.uniform(0, 40), fc="white", ec="#5B9BD5", lw=0.9))
    thermometer(ax, 3.9, 3.5, 6.9, 4.4)
    burner(ax, 3.8, 1.75)
    ax.text(5.9, 6.2, "thermometer", fontsize=9); arr(ax, (5.85, 6.25), (4.05, 6.0), lw=0.9)
    ax.text(5.6, 4.6, "ice pieces", fontsize=9); arr(ax, (5.55, 4.65), (4.7, 4.3), lw=0.9)
    ax.text(5.9, 1.3, "burner", fontsize=9); arr(ax, (5.85, 1.35), (4.1, 1.2), lw=0.9)
    ax.text(0.2, 2.3, "stand", fontsize=9)
    return save(fig, path)


def heating_curve(path):
    fig, ax = plt.subplots(figsize=(5.8, 3.4))
    t = [0, 5, 15, 25, 52]; T = [0, 0, 100, 100, 100]
    ax.plot([0, 6], [0, 0], color=BLUE, lw=2.4); ax.plot([6, 16], [0, 100], color=GREEN, lw=2.4); ax.plot([16, 30], [100, 100], color=RED, lw=2.4)
    for x, y, s in ((0, 0, "A"), (6, 0, "B"), (16, 100, "C"), (30, 100, "D")):
        ax.plot([x], [y], "o", color=INK, ms=4); ax.text(x + 0.3, y + 4, s, fontsize=11, fontweight="bold")
    ax.text(3, -22, "ice + water (solid + liquid)\nat 0 °C", ha="center", fontsize=8.5, color=BLUE)
    ax.text(9.0, 52, "water\n(liquid)", fontsize=8.5, color=GREEN)
    ax.text(23, 95, "boiling water + vapour\n(liquid + gas) at 100 °C", ha="center", va="top", fontsize=8.5, color=RED)
    ax.annotate("latent heat\nof fusion", xy=(3, 1), xytext=(4.5, 30), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.annotate("latent heat of\nvaporization", xy=(26, 99), xytext=(23, 50), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.set_xlim(-1, 32); ax.set_ylim(-34, 116); ax.set_xlabel("time (minutes)", fontsize=9); ax.set_ylabel("temperature (°C)", fontsize=9)
    ax.set_yticks([0, 20, 40, 60, 80, 100]); ax.set_xticks([]); ax.spines[["top", "right"]].set_visible(False); ax.axhline(0, color="#BFBFBF", lw=0.6, zorder=0)
    return save(fig, path)


def regelation(path):
    fig, ax = plt.subplots(figsize=(4.8, 3.6)); ax.set_xlim(0, 9.6); ax.set_ylim(-0.2, 6.6); ax.set_aspect("equal"); ax.axis("off")
    dx, dy = 0.9, 0.7
    for x in (1.0, 7.4):   # pillars (front and back faces)
        ax.add_patch(Polygon([[x + dx, 0.5 + dy], [x + 0.6 + dx, 0.5 + dy], [x + 0.6 + dx, 3.5 + dy], [x + dx, 3.5 + dy]], fc="#BFBFBF", ec=INK, lw=0.8))
        ax.add_patch(Rectangle((x, 0.5), 0.6, 3.0, fc="#A6A6A6", ec=INK, lw=1))
    # back wire hanging (behind slab)
    ax.plot([4.5 + dx, 4.5 + dx], [3.5, 1.9], color=INK, lw=1.3); ax.add_patch(Rectangle((4.5 + dx - 0.4, 1.1), 0.8, 0.8, fc="#595959", ec=INK))
    # slab: top, side, front
    ax.add_patch(Polygon([[1.0, 4.6], [8.0, 4.6], [8.0 + dx, 4.6 + dy], [1.0 + dx, 4.6 + dy]], fc="#EAF2FA", ec="#2F5597", lw=1.2))
    ax.add_patch(Polygon([[8.0, 3.5], [8.0 + dx, 3.5 + dy], [8.0 + dx, 4.6 + dy], [8.0, 4.6]], fc="#C9DDF0", ec="#2F5597", lw=1.2))
    ax.add_patch(Rectangle((1.0, 3.5), 7.0, 1.1, fc="#DDEBF7", ec="#2F5597", lw=1.3))
    # wire across the top, sunk a little (groove), front hanging part
    ax.plot([4.5, 4.5 + dx], [4.35, 4.35 + dy], color=INK, lw=1.6)
    ax.plot([4.5, 4.5], [4.35, 1.9], color=INK, lw=1.3); ax.add_patch(Rectangle((4.1, 1.1), 0.8, 0.8, fc="#404040", ec=INK))
    ax.plot([4.5, 4.5 + dx], [4.6, 4.6 + dy], color="#2F5597", lw=0.8, ls=":")
    ax.text(3.0, 4.0, "ice slab", ha="center", fontsize=9, color="#2F5597")
    ax.text(6.4, 6.0, "thin metal wire", fontsize=8.5); arr(ax, (6.35, 6.05), (5.1, 4.85), lw=0.8)
    ax.text(4.9, 0.6, "equal weights", ha="center", fontsize=8.5); ax.text(1.3, 0.1, "stand", fontsize=8.5)
    ax.text(4.8, -0.15, "", fontsize=1)
    return save(fig, path)


def volume(path):
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    T = np.linspace(0, 10, 200); v = 1 + 8.0e-6 * (T - 4) ** 2
    ax.plot(T, v, color=BLUE, lw=2); ax.plot([4], [1.0], "o", color=RED, ms=5)
    ax.annotate("minimum volume\n(maximum density) at 4 °C", xy=(4, 1.0), xytext=(4.6, 1.00017), fontsize=8.5, arrowprops=dict(arrowstyle="->", color=RED), color=RED)
    ax.set_xlabel("temperature (°C)", fontsize=9); ax.set_ylabel("volume of 1 g water (cm$^3$)", fontsize=9)
    ax.ticklabel_format(useOffset=False); ax.set_xticks(range(0, 11, 2)); ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
    ax.text(0.3, 1.00023, "0 → 4 °C: contracts\n(anomalous)", fontsize=8); ax.text(7.2, 1.00012, "above 4 °C:\nexpands", fontsize=8)
    return save(fig, path)


def hope(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 3.4), gridspec_kw=dict(width_ratios=[1, 1.25]))
    ax = axs[0]; ax.set_xlim(0, 8); ax.set_ylim(-0.3, 8.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((2.8, 0.5), 2.4, 7.0, fc="#DDEBF7", ec=INK, lw=1.4))
    ax.add_patch(Polygon([[1.2, 4.6], [6.8, 4.6], [6.3, 3.1], [1.7, 3.1]], fc="#F2F2F2", ec=INK, lw=1.4, hatch="..."))
    ax.add_patch(Rectangle((2.8, 3.1), 2.4, 1.5, fc="#DDEBF7", ec="none")); ax.plot([2.8, 2.8], [3.1, 4.6], color=INK, lw=1.4); ax.plot([5.2, 5.2], [3.1, 4.6], color=INK, lw=1.4)
    ax.text(0.9, 5.3, "freezing mixture\n(ice + salt)", fontsize=8.5, ha="left"); arr(ax, (1.7, 5.15), (2.0, 4.2), lw=0.9)
    for x0, y, lab, val in ((5.2, 6.2, "T$_2$", "0 °C"), (5.2, 1.6, "T$_1$", "4 °C")):
        ax.plot([4.0, 7.3], [y, y], color=INK, lw=0); ax.add_patch(Rectangle((5.2, y - 0.08), 2.2, 0.16, fc="white", ec=INK, lw=0.9)); ax.add_patch(Circle((5.0, y), 0.22, fc=RED, ec=INK))
        ax.text(7.6, y, lab, fontsize=10, va="center"); ax.text(6.3, y + 0.35, val, fontsize=8, ha="center")
    ax.text(4.0, 0.0, "water in cylinder", ha="center", fontsize=8.5)
    ax.set_title("(a) Hope’s apparatus", fontsize=9.5)
    ax = axs[1]
    t = np.linspace(0, 45, 300)
    T1 = np.where(t < 8, 10 - 0.75 * t, np.where(t < 30, 4.0, np.maximum(4 - 0.27 * (t - 30), 0)))
    T2 = np.where(t < 20, 10 - 0.3 * t, np.maximum(4 - 0.8 * (t - 20), 0))
    ax.plot(t, T1, color=BLUE, lw=2, label="T$_1$ (lower)"); ax.plot(t, T2, color=RED, lw=2, label="T$_2$ (upper)")
    ax.plot([20], [4], "o", color=INK, ms=4); ax.annotate("intersection: 4 °C =\ntemp. of max. density", xy=(20, 4), xytext=(22, 7.5), fontsize=8, arrowprops=dict(arrowstyle="->", lw=0.8))
    ax.axhline(4, color="#BFBFBF", lw=0.6, ls="--"); ax.set_xlabel("time (minutes)", fontsize=9); ax.set_ylabel("temperature (°C)", fontsize=9)
    ax.set_ylim(-0.5, 11); ax.legend(fontsize=8, frameon=False, loc="lower left"); ax.tick_params(labelsize=8); ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("(b) T$_1$ and T$_2$ vs time (schematic)", fontsize=9.5)
    fig.tight_layout()
    return save(fig, path)


def lake(path):
    fig, ax = plt.subplots(figsize=(5.4, 3.0)); ax.set_xlim(0, 10); ax.set_ylim(-0.2, 5.6); ax.axis("off")
    ax.add_patch(Polygon([[0, 4.6], [10, 4.6], [9, 0.4], [1, 0.4]], fc="#BDD7EE", ec=INK, lw=1.2))
    ax.add_patch(Rectangle((0.2, 4.15), 9.6, 0.45, fc="white", ec="#5B9BD5", lw=1.2, hatch="////")); ax.text(5, 4.85, "ice layer (0 °C) – poor conductor, insulates water below", ha="center", fontsize=8.5)
    ax.text(0.15, 5.25, "air below 0 °C", fontsize=8.5, color=BLUE)
    cols = ["#DDEBF7", "#BDD7EE", "#9DC3E6", "#2E75B6"]
    for i, (lab, c) in enumerate(zip(["1 °C", "2 °C", "3 °C", "4 °C (densest water at bottom)"], cols)):
        y = 3.7 - i * 0.85; ax.text(9.3 - i * 0.15, y, lab, fontsize=8, ha="right", color=INK if i < 3 else "white")
    ax.add_patch(Polygon([[1.0 + 0.0, 0.4], [9.0, 0.4], [8.75, 1.35], [1.25, 1.35]], fc="#2E75B6", ec="none", alpha=0.6))
    for (x, y) in ((3.0, 1.1), (5.2, 2.0), (2.6, 2.7)):
        ax.add_patch(Ellipse((x, y), 0.9, 0.38, fc="#F4B183", ec=INK, lw=0.8)); ax.add_patch(Polygon([[x + 0.42, y], [x + 0.75, y + 0.2], [x + 0.75, y - 0.2]], fc="#F4B183", ec=INK, lw=0.8))
        ax.add_patch(Circle((x - 0.25, y + 0.05), 0.05, fc=INK))
    ax.text(3.8, 0.0, "aquatic animals and plants survive in water at 4 °C", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def wax(path):
    fig, ax = plt.subplots(figsize=(5.4, 2.6)); ax.set_xlim(0, 10); ax.set_ylim(-1.0, 3.8); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((0.5, 0), 9, 1.6, fc="#FFF2CC", ec=INK, lw=1.2)); ax.add_patch(Rectangle((0.3, -0.3), 9.4, 0.3, fc="#A6A6A6", ec=INK))
    for x, d, lab, c in ((2.2, 1.15, "Iron\n(c = 0.110)\ndeepest", "#7F7F7F"), (5.0, 0.75, "Copper\n(c = 0.095)\nmiddle", "#C55A11"), (7.8, 0.35, "Lead\n(c ≈ 0.031)\nleast", "#595959")):
        r = 0.6; cy = 1.6 + r - d
        ax.add_patch(Circle((x, cy), r, fc=c, ec=INK, lw=1.2, zorder=3))
        ax.add_patch(Rectangle((x - r, cy - r), 2 * r, 1.6 - (cy - r), fc="#FFE699", ec="none", zorder=2))
        ax.text(x, 3.1, lab, ha="center", va="bottom", fontsize=8.5)
    ax.text(5, -0.75, "equal masses at 100 °C placed on a thick wax slab (specific heat in cal/g °C)", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def calorimeter(path):
    fig, ax = plt.subplots(figsize=(4.8, 3.6)); ax.set_xlim(0, 10.5); ax.set_ylim(-0.4, 7.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1.0, 0.2), 6.0, 4.8, fc="#E7E6E6", ec=INK, lw=1.4, hatch="xx"))
    ax.add_patch(Rectangle((2.2, 0.8), 3.6, 4.0, fc="#F8CBAD", ec=INK, lw=1.4))
    ax.add_patch(Rectangle((2.3, 0.9), 3.4, 2.6, fc="#DDEBF7", ec="none"))
    ax.add_patch(Rectangle((0.8, 5.0), 6.4, 0.35, fc="#7F6000", ec=INK))
    thermometer(ax, 4.6, 1.6, 7.0, 3.0)
    ax.plot([3.1, 3.1], [1.3, 6.6], color="#404040", lw=1.4); ax.plot([2.6, 3.6], [1.3, 1.3], color="#404040", lw=2)
    ax.add_patch(Circle((3.8, 1.55), 0.35, fc="#7F7F7F", ec=INK))
    for (tx, ty, s, px, py) in ((7.6, 6.7, "thermometer", 4.75, 6.4), (0.1, 7.0, "stirrer", 3.05, 6.4), (7.6, 5.4, "lid", 7.0, 5.2),
                                (7.6, 4.5, "copper calorimeter", 5.8, 4.4), (7.6, 0.6, "insulating jacket", 6.6, 0.6), (7.6, 2.5, "water", 5.5, 2.5), (7.6, 1.5, "hot solid", 4.1, 1.55)):
        ax.text(tx, ty, s, fontsize=8.5, va="center"); ax.plot([tx - 0.08 if tx > 5 else tx + 1.0, px], [ty, py], color="#7F7F7F", lw=0.7)
    return save(fig, path)


def saturation(path):
    fig, ax = plt.subplots(figsize=(4.4, 2.6))
    ax.bar(["20 °C", "40 °C"], [14.7, 49], color=[BLUE, RED], width=0.5)
    for i, v in enumerate([14.7, 49]): ax.text(i, v + 1, f"{v} g", ha="center", fontsize=9)
    ax.set_ylabel("max. vapour (g per kg dry air)", fontsize=8.5); ax.set_ylim(0, 58); ax.spines[["top", "right"]].set_visible(False); ax.tick_params(labelsize=8.5)
    ax.set_title("Warm air can hold more water vapour", fontsize=9.5)
    return save(fig, path)


ALL = dict(setup=setup, curve=heating_curve, regelation=regelation, volume=volume, hope=hope, lake=lake, saturation=saturation, wax=wax, calorimeter=calorimeter)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
