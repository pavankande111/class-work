"""Diagrams for Notes – Chemistry XI, Ch 13 Nuclear Chemistry and Radioactivity."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def _clean(a):
    for s in ("top", "right"): a.spines[s].set_visible(False)
    a.tick_params(labelsize=8)


def belt(path):
    fig, ax = plt.subplots(figsize=(6, 4.6))
    Z = np.linspace(1, 92, 100)
    N = Z + np.where(Z > 20, 43 * (np.clip(Z - 20, 0, None) / 63) ** 1.2, 0)
    ax.fill_between(Z, N - 3 - 0.04 * Z, N + 3 + 0.04 * Z, color="#BDD7EE", alpha=0.8, label="stability belt (stable nuclides)")
    ax.plot(Z, Z, color=INK, ls="--", lw=1.2, label="N = Z (N/Z = 1)")
    ax.text(8, 62, "excess neutrons:\nβ⁻ emitters\n(N/Z too high)", fontsize=8.5, color=RED); ax.text(52, 25, "excess protons:\nβ⁺ / EC emitters\nor α emitters (heavy)", fontsize=8.5, color=GREEN)
    ax.text(4, 100, "all nuclides with\nZ > 83 are radioactive", fontsize=8.5, color=ORANGE)
    ax.set_xlabel("Z  (number of protons)"); ax.set_ylabel("N  (number of neutrons)"); ax.set_xlim(0, 95); ax.set_ylim(0, 150); ax.legend(fontsize=8, loc="upper left"); ax.set_title("Neutron–proton plot (textbook fig. 13.1)", fontsize=9.5); _clean(ax)
    return save(fig, path)


def bea(path):
    fig, ax = plt.subplots(figsize=(7, 3.6))
    A = np.linspace(4, 238, 400)
    B = np.interp(A, [4, 8, 12, 16, 20, 30, 56, 120, 208, 238], [7.07, 7.06, 7.68, 7.98, 8.03, 8.5, 8.79, 8.5, 7.87, 7.6])
    ax.plot(A, B, color=BLUE, lw=2)
    for a, b, t in ((4, 7.07, "⁴He"), (12, 7.68, "¹²C"), (16, 7.98, "¹⁶O")): ax.plot(a, b, "o", color=RED, ms=4); ax.text(a + 3, b - 0.6, t, fontsize=8)
    ax.plot(56, 8.79, "o", color=RED); ax.text(60, 8.9, "⁵⁶Fe (8.79 MeV) – most stable", fontsize=8.5, color=RED); ax.text(40, 3.0, "FUSION\n(light nuclei join:\nB/A rises)", fontsize=8.5, color=GREEN, ha="center"); ax.text(180, 6.0, "FISSION\n(heavy nucleus splits:\nB/A rises)", fontsize=8.5, color=ORANGE, ha="center")
    ax.set_xlabel("mass number A"); ax.set_ylabel("binding energy per nucleon / MeV"); ax.set_ylim(0, 10); ax.set_title("Binding energy per nucleon vs mass number (textbook fig. 13.2, schematic)", fontsize=9); _clean(ax)
    return save(fig, path)


def decay(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.2)); t = np.linspace(0, 5, 200)
    axs[0].plot(t, 100 * 0.5 ** t, color=BLUE)
    for k in range(1, 5): axs[0].plot([k, k], [0, 100 * 0.5 ** k], color=GREY, ls=":"); axs[0].text(k + 0.05, 100 * 0.5 ** k + 3, f"{100 * 0.5 ** k:g}%", fontsize=7.5)
    axs[0].set_xlabel("time (in half-lives, t½)"); axs[0].set_ylabel("N / N₀ (%)"); axs[0].set_title("Exponential decay  N = N₀e⁻ᵏᵗ", fontsize=8.5)
    axs[1].plot(t * 300, 800 * 0.5 ** t, color=RED); axs[1].set_xlabel("time"); axs[1].set_ylabel("activity (dps)"); axs[1].set_title("Activity vs time (Fig. 13.4)", fontsize=8.5)
    axs[2].plot(t * 300, np.log10(800) - 0.30103 * t, color=GREEN); axs[2].text(600, 2.7, "slope = −λ/2.303", fontsize=9, color=GREEN); axs[2].set_xlabel("time"); axs[2].set_ylabel("log₁₀ activity"); axs[2].set_title("Straight line (Fig. 13.3)", fontsize=8.5)
    for a in axs: _clean(a)
    fig.tight_layout(); return save(fig, path)


def modes(path):
    fig, ax = plt.subplots(figsize=(8, 3.2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
    rows = [("α decay", r"$^{A}_{Z}X \rightarrow\ ^{A-4}_{Z-2}Y + ^{4}_{2}He$", "daughter two places to the LEFT; A falls by 4, Z by 2", ORANGE),
            ("β⁻ decay", r"$^{A}_{Z}X \rightarrow\ ^{A}_{Z+1}Y + ^{0}_{-1}e$", "A unchanged, Z up by 1 (n → p + e⁻)", BLUE), ("γ emission", "excited nucleus → ground state + γ", "no change in A or Z; accompanies α/β decay", GREEN)]
    for i, (a, b, c, col) in enumerate(rows):
        y = 3.2 - i * 1.1; ax.add_patch(Rectangle((0.1, y - 0.4), 1.6, 0.8, fc=col, ec=INK, alpha=0.25)); ax.text(0.9, y, a, ha="center", va="center", fontsize=10, weight="bold"); ax.text(1.9, y + 0.15, b, fontsize=9.5, va="center"); ax.text(1.9, y - 0.25, c, fontsize=8.5, va="center", color=GREY)
    return save(fig, path)


def chain(path):
    fig, ax = plt.subplots(figsize=(9, 3.4)); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-0.8, 3.6)
    def nuc(x, y, fc="#9DC3E6", r=0.28): ax.add_patch(Circle((x, y), r, fc=fc, ec=INK))
    nuc(0.8, 1.8, "#C00000"); ax.text(0.8, 1.8, "n", color="w", ha="center", va="center", fontsize=8)
    ax.annotate("", (1.9, 1.8), (1.15, 1.8), arrowprops=dict(arrowstyle="-|>", color=RED)); nuc(2.4, 1.8, "#9DC3E6", 0.5); ax.text(2.4, 1.8, "²³⁵U", ha="center", va="center", fontsize=9)
    for x, y, t in ((4.3, 2.6, "¹⁴²Ba"), (4.3, 1.0, "⁹¹Kr")): nuc(x, y, "#FFE699", 0.38); ax.text(x, y, t, ha="center", va="center", fontsize=8)
    ax.annotate("", (3.9, 2.4), (2.9, 1.95), arrowprops=dict(arrowstyle="-|>", color=INK)); ax.annotate("", (3.9, 1.2), (2.9, 1.65), arrowprops=dict(arrowstyle="-|>", color=INK))
    for k, y in enumerate((3.2, 1.8, 0.4)):
        ax.annotate("", (6.5, y), (4.9, 1.8 + (y - 1.8) * 0.3), arrowprops=dict(arrowstyle="-|>", color=RED)); nuc(6.8, y, "#9DC3E6", 0.35); ax.text(6.8, y, "²³⁵U", ha="center", va="center", fontsize=7.5)
        ax.annotate("", (8.4, y + 0.25), (7.2, y), arrowprops=dict(arrowstyle="-|>", color=RED)); ax.annotate("", (8.4, y - 0.25), (7.2, y), arrowprops=dict(arrowstyle="-|>", color=RED))
    ax.text(9.0, 1.8, "…chain\nreaction\n(~200 MeV\nper fission)", fontsize=8.5, va="center")
    ax.text(5.5, -0.5, "²³⁵U + n → ¹⁴²Ba + ⁹¹Kr + 3n + energy: 3 neutrons → 3 more fissions → 9 neutrons …", ha="center", fontsize=8.5)
    return save(fig, path)


def reactor(path):
    fig, ax = plt.subplots(figsize=(9, 3.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 4)
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((0.3, 0.9), 3.3, 2.5, boxstyle="round,pad=0.05", fc="#F2F2F2", ec=INK, lw=2)); ax.text(1.95, 3.6, "reactor core (in radiation shield)", ha="center", fontsize=8.5)
    for x in (0.9, 1.6, 2.3, 3.0): ax.add_patch(Rectangle((x - 0.1, 1.0), 0.2, 2.0, fc="#7F6000", ec=INK)); 
    for x in (1.25, 2.65): ax.add_patch(Rectangle((x - 0.07, 1.6), 0.14, 1.8, fc="#C00000", ec=INK))
    ax.text(1.95, 0.2, "U-235 fuel rods (brown) · Cd control rods (red)\nmoderator: D₂O / graphite", ha="center", fontsize=7.5)
    ax.annotate("", (5.2, 2.6), (3.65, 2.6), arrowprops=dict(arrowstyle="-|>", lw=2, color=RED)); ax.text(4.4, 2.8, "hot coolant", fontsize=8, color=RED)
    ax.add_patch(FancyBboxPatch((5.2, 1.8), 1.7, 1.6, boxstyle="round,pad=0.05", fc="#DDEBF7", ec=INK)); ax.text(6.05, 2.6, "heat exchanger\n(steam generator)", ha="center", va="center", fontsize=8)
    ax.annotate("", (3.65, 1.6), (5.2, 1.6), arrowprops=dict(arrowstyle="-|>", lw=2, color=BLUE)); ax.text(4.4, 1.25, "cooled water\n(pump)", fontsize=8, color=BLUE, ha="center")
    ax.annotate("", (7.7, 2.6), (6.95, 2.6), arrowprops=dict(arrowstyle="-|>", lw=2, color=GREY)); ax.add_patch(FancyBboxPatch((7.7, 2.1), 1.1, 1.0, boxstyle="round,pad=0.05", fc="#E2EFDA", ec=INK)); ax.text(8.25, 2.6, "turbine +\ngenerator", ha="center", va="center", fontsize=8)
    ax.text(8.25, 1.5, "→ electricity;\nsteam condensed by\nriver water", ha="center", fontsize=8)
    return save(fig, path)


ALL = dict(belt=belt, bea=bea, decay=decay, modes=modes, chain=chain, reactor=reactor)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
