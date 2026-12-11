"""Small, verifiable diagram helpers (matplotlib)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]


def flow(path, boxes, arrows=None, w=7.4, fc="#FFF2CC", fs=11.5, blank_fc="white", bw=1.9, gap=1.5):
    """Horizontal flow chart. boxes: list of str (use '' for a blank box).
    arrows: labels above arrows (len(boxes)-1), '' for none, '(a) ______' for blanks."""
    n = len(boxes); arrows = arrows or [""] * (n - 1)
    total = n * bw + (n - 1) * gap
    fig, ax = plt.subplots(figsize=(w, 1.9), dpi=200); ax.set_xlim(0, total); ax.set_ylim(0, 2.8); ax.axis("off")
    for i, b in enumerate(boxes):
        x = i * (bw + gap)
        ax.add_patch(FancyBboxPatch((x, 0.7), bw, 1.0, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    fc=fc if b and "____" not in b else blank_fc, ec="#444", lw=1.3))
        ax.text(x + bw / 2, 1.2, b, ha="center", va="center", fontsize=fs, fontweight="bold" if "____" not in b else "normal")
        if i < n - 1:
            ax.add_patch(FancyArrowPatch((x + bw + 0.05, 1.2), (x + bw + gap - 0.05, 1.2), arrowstyle="-|>", mutation_scale=16, lw=1.5, color="#333"))
            if arrows[i]:
                ax.text(x + bw + gap / 2, 1.55, arrows[i], ha="center", va="bottom", fontsize=fs - 1.5,
                        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#444", lw=1) if "____" in arrows[i] else None)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(fig); return path


def hub(path, center, items, w=7.4, h=3.4, fs=10, cfc="#FFF2CC"):
    """Concept map: a centre box with boxes around it joined by lines. Items containing '____' are drawn as blank boxes."""
    import math
    fig, ax = plt.subplots(figsize=(w, h), dpi=200); ax.set_xlim(-5, 5); ax.set_ylim(-2.4, 2.4); ax.axis("off")
    n = len(items)
    for i, t in enumerate(items):
        ang = math.pi / 2 + (i + 0.5) * 2 * math.pi / n if n % 2 == 0 else math.pi / 2 + i * 2 * math.pi / n
        x, y = 3.4 * math.cos(ang), 1.75 * math.sin(ang)
        ax.plot([0, x], [0, y], color="#555", lw=1.2, zorder=1)
        blank = "____" in t
        ax.add_patch(FancyBboxPatch((x - 1.35, y - 0.42), 2.7, 0.84, boxstyle="round,pad=0.02,rounding_size=0.1", fc="white" if blank else "#E2F0D9", ec="#444", lw=1.2, zorder=2))
        ax.text(x, y, t, ha="center", va="center", fontsize=fs - 0.5, fontweight="normal" if blank else "bold", zorder=3)
    ax.add_patch(FancyBboxPatch((-1.55, -0.6), 3.1, 1.2, boxstyle="round,pad=0.02,rounding_size=0.15", fc=cfc, ec="#444", lw=1.5, zorder=2))
    ax.text(0, 0, center, ha="center", va="center", fontsize=fs + 1, fontweight="bold", zorder=3)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(fig); return path
