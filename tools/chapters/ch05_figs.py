import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon, FancyBboxPatch, Circle
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]

def cell(ax, x, y, lab=None):
    """Cell symbol, negative (short, thick) on the left, positive (long, thin) on the right."""
    ax.plot([x, x], [y - 0.28, y + 0.28], color="k", lw=4)
    ax.plot([x + 0.35, x + 0.35], [y - 0.5, y + 0.5], color="k", lw=1.6)
    ax.text(x - 0.12, y + 0.62, "–", fontsize=13, ha="center"); ax.text(x + 0.47, y + 0.62, "+", fontsize=13, ha="center")
    if lab: ax.text(x + 0.17, y - 0.95, lab, ha="center", fontsize=10)

def circuits(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.6, 2.6), dpi=200)
    a = axs[0]; a.set_xlim(0, 6); a.set_ylim(-1.5, 1.6); a.axis("off"); a.set_title("(i) Series connection", fontsize=11)
    a.plot([0.3, 1.5], [0, 0], "k", lw=1.5); cell(a, 1.5, 0, "Cell 1")
    a.plot([1.85, 3.3], [0, 0], "k", lw=1.5); cell(a, 3.3, 0, "Cell 2"); a.plot([3.65, 5.5], [0, 0], "k", lw=1.5)
    b = axs[1]; b.set_xlim(0, 6); b.set_ylim(-3.0, 3.0); b.axis("off"); b.set_title("(ii) Parallel connection", fontsize=11)
    for y, lab in ((1.6, "Cell 1"), (-1.6, "Cell 2")):
        b.plot([1.0, 2.6], [y, y], "k", lw=1.5); cell(b, 2.6, y); b.plot([2.95, 4.6], [y, y], "k", lw=1.5); b.text(2.77, y - 0.85, lab, ha="center", fontsize=10)
    b.plot([1.0, 1.0], [1.6, -1.6], "k", lw=1.5); b.plot([4.6, 4.6], [1.6, -1.6], "k", lw=1.5)
    b.plot([0.4, 1.0], [0, 0], "k", lw=1.5); b.plot([4.6, 5.3], [0, 0], "k", lw=1.5)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(fig)

def dam(path):
    fig, ax = plt.subplots(figsize=(6.4, 3.4), dpi=200); ax.set_xlim(0, 13); ax.set_ylim(0, 6.4); ax.axis("off")
    ax.add_patch(Rectangle((0.3, 1.0), 5.3, 4.2, fc="#9DC3E6", ec="#2F5597", lw=1.3))           # reservoir water
    ax.text(2.9, 3.2, "Reservoir", ha="center", fontsize=13, fontweight="bold", color="#1F3864")
    ax.plot([0.3, 5.6], [5.2, 5.2], color="#2F5597", lw=2); ax.text(0.4, 5.45, "Water level", fontsize=10, style="italic")
    ax.add_patch(Polygon([[5.6, 1.0], [5.6, 5.7], [6.5, 5.7], [7.4, 1.0]], fc="#A6A6A6", ec="#333", lw=1.3))  # dam wall
    ax.add_patch(Rectangle((0.3, 0.7), 7.1, 0.3, fc="#7F7F7F", ec="#333"))
    for y, lab in ((4.6, "A"), (3.1, "B"), (1.4, "C")):
        ax.add_patch(Circle((5.6, y), 0.13, fc="#C00000", ec="none")); ax.text(5.2, y + 0.22, lab, fontsize=13, fontweight="bold", color="#C00000", ha="right")
    ax.plot([5.6, 6.0, 7.6, 8.1], [3.1, 3.1, 1.5, 1.2], color="#2F5597", lw=3)                 # penstock from B
    ax.text(7.2, 2.6, "Penstock", fontsize=10, style="italic")
    ax.add_patch(FancyBboxPatch((8.0, 0.9), 1.7, 0.8, boxstyle="round,pad=0.02", fc="#FFF2CC", ec="#444")); ax.text(8.85, 1.3, "Turbine", ha="center", va="center", fontsize=10, fontweight="bold")
    ax.add_patch(FancyBboxPatch((10.0, 0.9), 2.2, 0.8, boxstyle="round,pad=0.02", fc="#E2F0D9", ec="#444")); ax.text(11.1, 1.3, "Generator", ha="center", va="center", fontsize=10, fontweight="bold")
    ax.plot([9.7, 10.0], [1.3, 1.3], "k", lw=2)
    fig.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(fig)
