"""Diagrams for Notes – Chemistry XI, Ch 12 Chemical Equilibrium."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def _clean(axs):
    for a in np.atleast_1d(axs):
        for s in ("top", "right"): a.spines[s].set_visible(False)
        a.tick_params(labelsize=7)


def approach(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.2)); t = np.linspace(0, 10, 200)
    # N2O4 -> 2NO2 concentrations (start with N2O4 only)
    n2o4 = 1.0 - 0.5 * (1 - np.exp(-0.7 * t)) * 0.8; no2 = 2 * (1.0 - n2o4)
    axs[0].plot(t, no2, color=ORANGE, label="NO₂"); axs[0].plot(t, n2o4, color=BLUE, label="N₂O₄"); axs[0].axvline(6, color=GREY, ls="--"); axs[0].text(6.2, 0.9, "equilibrium\nachieved", fontsize=8)
    axs[0].set_title("Concentration vs time, from N₂O₄ (Fig. 12.4a)", fontsize=8.5); axs[0].set_xlabel("time"); axs[0].set_ylabel("concentration"); axs[0].legend(fontsize=8)
    rf = 1.0 * np.exp(-0.6 * t) + 0.45; rr = 0.45 - 0.45 * np.exp(-0.6 * t)
    axs[1].plot(t, rf, color=BLUE, label="forward  $k_f$[N₂O₄]"); axs[1].plot(t, rr, color=ORANGE, label="reverse  $k_r$[NO₂]²"); axs[1].axvline(6, color=GREY, ls="--")
    axs[1].set_title("Rates become equal (Fig. 12.4b)", fontsize=8.5); axs[1].set_xlabel("time"); axs[1].set_ylabel("rate"); axs[1].legend(fontsize=7.5); axs[1].text(6.2, 1.0, "rate(f) = rate(r)", fontsize=8)
    h2 = 1.0 - 0.8 * (1 - np.exp(-0.8 * t)) * 0.5; hi = 2 * (1 - h2)
    axs[2].plot(t, h2, color=BLUE, label="H₂ (= I₂)"); axs[2].plot(t, hi, color=RED, label="HI"); axs[2].plot(t, 0.58 + 0 * t, color=BLUE, ls=":", lw=0.8)
    axs[2].plot(t, 1.0 + 0.0 * t * 0, alpha=0)  # spacing
    axs[2].set_title("H₂ + I₂ ⇌ 2HI approached from H₂/I₂ side", fontsize=8.5); axs[2].set_xlabel("time"); axs[2].legend(fontsize=8)
    _clean(axs); fig.tight_layout(); return save(fig, path)


def qk(path):
    fig, ax = plt.subplots(figsize=(9, 2.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3)
    ax.annotate("", (9.6, 1.5), (0.4, 1.5), arrowprops=dict(arrowstyle="-", lw=2.5, color=INK))
    ax.plot([5, 5], [1.2, 1.8], color=RED, lw=3); ax.text(5, 1.95, "$Q_c = K_c$ (equilibrium)", ha="center", fontsize=10, color=RED, weight="bold")
    ax.text(2.7, 2.35, "$Q_c < K_c$", ha="center", fontsize=11, weight="bold"); ax.annotate("", (4.6, 0.95), (0.8, 0.95), arrowprops=dict(arrowstyle="-|>", lw=2, color=BLUE)); ax.text(2.7, 0.45, "net FORWARD reaction\n(products form)", ha="center", fontsize=9, color=BLUE)
    ax.text(7.3, 2.35, "$Q_c > K_c$", ha="center", fontsize=11, weight="bold"); ax.annotate("", (5.4, 0.95), (9.2, 0.95), arrowprops=dict(arrowstyle="-|>", lw=2, color=ORANGE)); ax.text(7.3, 0.45, "net REVERSE reaction\n(reactants form)", ha="center", fontsize=9, color=ORANGE)
    return save(fig, path)


def extent(path):
    fig, ax = plt.subplots(figsize=(9, 2.2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 2.2)
    ax.annotate("", (9.7, 1.2), (0.3, 1.2), arrowprops=dict(arrowstyle="-|>", lw=2, color=INK))
    for x, t in ((2.0, "10⁻³"), (5.0, "1"), (8.0, "10³")): ax.plot([x, x], [1.1, 1.3], color=INK, lw=2); ax.text(x, 1.4, t, ha="center", fontsize=10)
    ax.text(5, 2.0, "$K_c$ (log scale)", ha="center", fontsize=10, weight="bold")
    ax.text(1.0, 0.45, "very small:\nreaction hardly\nproceeds", ha="center", fontsize=8.5, color=ORANGE); ax.text(5.0, 0.45, "appreciable amounts of\nreactants AND products", ha="center", fontsize=8.5, color=GREEN); ax.text(9.0, 0.45, "very large:\nnearly complete", ha="center", fontsize=8.5, color=BLUE)
    return save(fig, path)


def lechat(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.3))
    t1 = np.linspace(0, 4, 50); t2 = np.linspace(4, 10, 100)
    h2 = np.r_[0.5 + 0 * t1, 1.5 - 0.5 * (1 - np.exp(-(t2 - 4) * 0.8)) * 0 + (0.8 - 1.5) * (1 - np.exp(-(t2 - 4) * 0.8)) * 0 + 0 * t2]
    # H2: jumps to 1.2 then falls to 0.9 ; NH3 rises
    H = np.r_[0.6 + 0 * t1, 1.3 - 0.35 * (1 - np.exp(-(t2 - 4) * 0.7))]; Nn = np.r_[0.8 + 0 * t1, 0.8 + 0.25 * (1 - np.exp(-(t2 - 4) * 0.7))]
    tt = np.r_[t1, t2]
    axs[0].plot(tt, H, color=BLUE, label="H₂"); axs[0].plot(tt, Nn, color=RED, label="NH₃"); axs[0].axvline(4, color=GREY, ls="--"); axs[0].text(4.1, 1.33, "H₂ added", fontsize=8)
    axs[0].set_xlabel("time"); axs[0].set_ylabel("concentration"); axs[0].set_title("N₂ + 3H₂ ⇌ 2NH₃: add H₂ → shifts right", fontsize=8.5); axs[0].legend(fontsize=8)
    P = np.linspace(1, 600, 100)
    for Tt, c, k in ((400, BLUE, 1.0), (500, GREEN, 0.55), (600, RED, 0.3)):
        axs[1].plot(P, 100 * (1 - np.exp(-k * P / 140)) * (0.95 if Tt == 400 else 0.85 if Tt == 500 else 0.7), color=c, label=f"{Tt} °C")
    axs[1].set_xlabel("total pressure / atm"); axs[1].set_ylabel("% NH₃ at equilibrium (schematic)"); axs[1].set_title("Yield rises with P, falls with T (exothermic, Δn = −2)", fontsize=8.5); axs[1].legend(fontsize=8)
    _clean(axs); fig.tight_layout(); return save(fig, path)


def energy(path):
    fig, ax = plt.subplots(figsize=(6, 3.4))
    x = np.linspace(0, 10, 300)
    base = 2 + 0 * x; g = lambda h, c: h * np.exp(-((x - 5) ** 2) / 1.6)
    ax.plot(x, np.where(x < 5, 3, 1.5) + g(4.5, 1) - (g(4.5, 1) * (x < 0)), alpha=0)
    ax.plot(x, 3 + 0 * x * 0 - 1.5 * (1 / (1 + np.exp(-3 * (x - 5)))) + 4.0 * np.exp(-((x - 5) ** 2) / 1.2), color=RED, label="uncatalysed")
    ax.plot(x, 3 - 1.5 * (1 / (1 + np.exp(-3 * (x - 5)))) + 2.2 * np.exp(-((x - 5) ** 2) / 1.2), color=GREEN, label="with catalyst")
    ax.text(0.3, 3.15, "reactants", fontsize=8.5); ax.text(7.5, 1.9, "products", fontsize=8.5)
    ax.set_xlabel("reaction progress"); ax.set_ylabel("energy"); ax.set_yticks([]); ax.set_xticks([]); ax.legend(fontsize=8)
    ax.set_title("Catalyst lowers $E_a$ of forward and reverse equally → K unchanged", fontsize=8.5); _clean(ax); return save(fig, path)


def haber(path):
    fig, ax = plt.subplots(figsize=(10, 2.8)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 2.8)
    from matplotlib.patches import FancyBboxPatch
    def bx(x, y, w, h, s, fc):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04", fc=fc, ec=INK)); ax.text(x + w / 2, y + h / 2, s, ha="center", va="center", fontsize=8.5)
    bx(0.2, 1.3, 1.9, 1.0, "N₂ (air) + H₂\n(natural gas)\n1 : 3 by volume", "#DDEBF7"); bx(3.0, 1.3, 2.6, 1.0, "converter\nFe (+Mo) catalyst\n~450–500 °C, 200–250 atm", "#FFF2CC"); bx(6.5, 1.3, 1.5, 1.0, "cooler:\nNH₃ liquefies", "#E2EFDA"); bx(8.6, 1.3, 1.2, 1.0, "liquid NH₃", "#FCE4EC")
    for a, b in ((2.1, 3.0), (5.6, 6.5), (8.0, 8.6)): ax.annotate("", (b, 1.8), (a, 1.8), arrowprops=dict(arrowstyle="-|>", lw=1.6, color=INK))
    ax.plot([7.2, 7.2, 1.2], [1.3, 0.7, 0.7], color=GREY, lw=1.4); ax.annotate("", (1.2, 1.3), (1.2, 0.7), arrowprops=dict(arrowstyle="-|>", lw=1.4, color=GREY)); ax.text(4.2, 0.35, "unreacted N₂ + H₂ recycled", ha="center", fontsize=8.5, color=GREY)
    return save(fig, path)


ALL = dict(approach=approach, qk=qk, extent=extent, lechat=lechat, energy=energy, haber=haber)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
