"""Diagrams for Notes - Std 10 Algebra, Ch 6 Statistics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
from matplotlib.patches import Rectangle, Wedge

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def histpoly(path):
    edges = [7.5, 9.5, 11.5, 13.5, 15.5, 17.5]; f = [20, 40, 30, 25, 15]
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    for i, y in enumerate(f): ax.add_patch(Rectangle((edges[i], 0), 2, y, fc="#DDEBF7", ec=BLUE, lw=1.4))
    xs = [6.5] + [e + 1 for e in edges[:-1]] + [18.5]; ys = [0] + f + [0]
    ax.plot(xs, ys, "o-", color=RED, lw=2, ms=5)
    for x, y in zip(xs[1:-1], ys[1:-1]): ax.text(x + 0.35, y + 1.6, f"({x:g}, {y})", ha="center", fontsize=8, color=RED, bbox=dict(fc="white", ec="none", pad=0.6))
    ax.set_xlim(5.5, 19.5); ax.set_ylim(0, 46); ax.set_xticks([6.5] + edges + [18.5]); ax.set_xticklabels(["6.5", "7.5", "9.5", "11.5", "13.5", "15.5", "17.5", "18.5"])
    ax.set_xlabel("NAV classes (continuous)  – class marks 6.5 and 18.5 close the polygon"); ax.set_ylabel("number of mutual funds"); ax.grid(axis="y", color="#ddd", lw=0.6)
    ax.set_title("Histogram (blue) and frequency polygon (red) for the NAV data", fontsize=10, fontweight="bold")
    return save(fig, path)


def pie(path):
    labs = ["Factories", "Houses", "Roads", "Shops", "Offices", "Others"]; v = [24, 14, 7, 5, 6, 4]
    cols = ["#9DC3E6", "#A9D18E", "#FFD966", "#F4B183", "#C9C9C9", "#D5A6E6"]
    fig, ax = plt.subplots(figsize=(6.2, 4.6)); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.9, 1.9); ax.set_ylim(-1.45, 1.45)
    ang = 90
    for l, x, c in zip(labs, v, cols):
        th = 360 * x / 60; ax.add_patch(Wedge((0, 0), 1, ang - th, ang, fc=c, ec="white", lw=2))
        m = (ang - th / 2) * 3.14159265 / 180; import math
        ax.text(1.38 * math.cos(m), 1.22 * math.sin(m), f"{l}\n{th:g}°", ha="center", va="center", fontsize=9.5, fontweight="bold")
        ang -= th
    ax.set_title("Pie diagram: daily supply of electricity (60 000 units)", fontsize=10.5, fontweight="bold")
    return save(fig, path)


def modal(path):
    fig, ax = plt.subplots(figsize=(7.4, 4.0))
    edges = [6, 8, 10, 12, 14, 16]; f = [43, 58, 70, 42, 27]; cols = ["#DDEBF7", "#FFF2CC", "#FCE4D6", "#E2F0D9", "#DDEBF7"]
    for i, y in enumerate(f): ax.add_patch(Rectangle((edges[i], 0), 2, y, fc=cols[i], ec=INK, lw=1.2))
    ax.text(9, 60, "f₀ = 58", ha="center", fontsize=10, color=ORANGE, fontweight="bold"); ax.text(11, 71.5, "f₁ = 70 (modal class)", ha="center", fontsize=10, color=RED, fontweight="bold"); ax.text(13, 44, "f₂ = 42", ha="center", fontsize=10, color=GREEN, fontweight="bold")
    ax.plot([10, 12], [70, 42], color=GREY, ls="--", lw=1.6); ax.plot([10, 12], [58, 70], color=GREY, ls="--", lw=1.6)
    ax.plot([10.6, 10.6], [0, 61.6], color=RED, lw=1.8); ax.plot([10.6], [61.6], "o", color=RED); ax.text(10.6, -6.5, "mode ≈ 10.6", ha="center", fontsize=9.5, color=RED, fontweight="bold")
    ax.set_xlim(5, 17); ax.set_ylim(-9, 84); ax.set_xticks(edges); ax.set_xlabel("age group (years)", labelpad=14); ax.set_ylabel("number of children"); ax.grid(axis="y", color="#ddd", lw=0.6)
    ax.set_title("Locating the mode inside the modal class 10–12", fontsize=10, fontweight="bold")
    return save(fig, path)


ALL = dict(histpoly=histpoly, pie=pie, modal=modal)
