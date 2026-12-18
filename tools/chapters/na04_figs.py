"""Diagrams for Notes - Std 10 Algebra, Ch 4 Financial Planning."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK

RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


def chain(path):
    fig, ax = plt.subplots(figsize=(10.5, 4.6)); ax.axis("off"); ax.set_xlim(-0.2, 10.9); ax.set_ylim(0, 4.6)
    names = ["Manufacturer", "Wholesaler", "Retailer", "Consumer"]; xs = [2.6, 5.0, 7.4, 9.8]
    cols = ["#DDEBF7", "#E2F0D9", "#FFF2CC", "#FCE4D6"]
    for n, x, c in zip(names, xs, cols): box(ax, x, 3.9, 1.8, 0.55, n, c, fs=11)
    sells = ["sells at ₹200", "sells at ₹300", "sells at ₹400"]
    for i in range(3):
        arr(ax, (xs[i] + 0.9, 3.9), (xs[i + 1] - 0.9, 3.9), c=BLUE, lw=1.8)
        ax.text((xs[i] + xs[i + 1]) / 2 + 0, 4.3, sells[i], ha="center", fontsize=9.5, color=BLUE)
    rows = [("Output tax (12%)", ["₹24", "₹36", "₹48"]), ("Input tax = ITC", ["₹0", "₹24", "₹36"]), ("GST payable", ["₹24", "₹12", "₹12"]), ("CGST + SGST", ["12 + 12", "6 + 6", "6 + 6"])]
    for r, (lab, vals) in enumerate(rows):
        y = 3.0 - r * 0.62
        ax.text(-0.15, y, lab, ha="left", va="center", fontsize=9.5, fontweight="bold", color=INK)
        for x, v in zip(xs[:3], vals):
            ax.text(x, y, v, ha="center", va="center", fontsize=11, color=RED if r == 2 else INK, fontweight="bold" if r == 2 else "normal")
    ax.plot([-0.2, 10.9], [3.3, 3.3], color="#999", lw=0.8)
    ax.text(9.8, 2.4, "pays ₹448\n(₹400 + ₹48 GST)", ha="center", va="center", fontsize=10, color=ORANGE, fontweight="bold")
    ax.text(5.25, 0.35, "Total GST to the government = 24 + 12 + 12 = ₹48 = 12% of the final price ₹400  (paid in the end by the consumer)", ha="center", fontsize=9.5, color=GREEN, fontweight="bold")
    ax.set_title("GST and Input Tax Credit along a trading chain (12 % GST)", fontsize=11, fontweight="bold")
    return save(fig, path)


def gstin(path):
    fig, ax = plt.subplots(figsize=(10.5, 2.8)); ax.axis("off"); ax.set_xlim(0, 10.5); ax.set_ylim(0, 2.8)
    parts = [("27", "state code\n(Maharashtra)", "#FCE4D6", 1.0), ("ABCDE1234H", "10-character PAN of the dealer", "#DDEBF7", 4.6), ("1", "registration\nnumber", "#E2F0D9", 0.9), ("Z", "'Z' by\ndefault", "#FFF2CC", 0.9), ("5", "check-sum\ndigit", "#F4B6B6", 0.9)]
    x = 0.4
    for s, lab, c, w in parts:
        box(ax, x + w / 2, 1.8, w, 0.7, s, c, fs=14)
        ax.text(x + w / 2, 1.0, lab, ha="center", va="center", fontsize=9)
        x += w + 0.12
    ax.text(5.25, 0.25, "GSTIN = 15 alpha-numerals:  2 + 10 + 1 + 1 + 1", ha="center", fontsize=10.5, fontweight="bold", color=BLUE)
    ax.set_title("Structure of a GSTIN (e.g. 27ABCDE1234H1Z5)", fontsize=11, fontweight="bold")
    return save(fig, path)


def types(path):
    fig, ax = plt.subplots(figsize=(10.5, 3.6)); ax.axis("off"); ax.set_xlim(-0.2, 10.7); ax.set_ylim(0, 3.6)
    box(ax, 5.25, 3.2, 2.6, 0.55, "Types of GST", "#BDD7EE", fs=12)
    items = [(1.7, "Intra-state sale", "CGST + SGST\n(UTGST in a Union Territory)", "#E2F0D9"), (5.25, "Inter-state sale", "IGST only\n(collected by the Centre)", "#FCE4D6"), (8.8, "Composition scheme", "turnover ₹20 lakh – ₹1.5 crore\n1 % (traders), 5 % (restaurants)", "#FFF2CC")]
    for x, t, d, c in items:
        arr(ax, (5.25, 2.9), (x, 2.3), c=GREY)
        box(ax, x, 1.95, 3.1, 0.6, t, c, fs=11)
        ax.text(x, 1.2, d, ha="center", va="center", fontsize=9.5)
    ax.text(5.25, 0.3, "Same state → Centre + State share equally;   different states → Centre collects it all", ha="center", fontsize=10, color=GREEN, fontweight="bold")
    return save(fig, path)


ALL = dict(chain=chain, gstin=gstin, types=types)
