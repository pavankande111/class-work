"""Small, verifiable diagram helpers (matplotlib)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]


def flow(path, boxes, arrows=None, w=7.4, fc="#FFF2CC", fs=11.5, blank_fc="white"):
    """Horizontal flow chart. boxes: list of str (use '' for a blank box).
    arrows: labels above arrows (len(boxes)-1), '' for none, '(a) ______' for blanks."""
    n = len(boxes); arrows = arrows or [""] * (n - 1)
    bw, gap = 1.9, 1.5; total = n * bw + (n - 1) * gap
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
