"""Diagrams for Notes – Chemistry XII, Ch 2 Solutions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Polygon
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def solubility(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.3))
    t = np.linspace(0, 100, 50); a = axs[0]
    a.plot(t, 35 + 0.05 * t, color=BLUE, label="NaCl, KCl (slight rise)"); a.plot(t, 14 + 1.9 * t ** 1.0 * 0.5 + 0.012 * t ** 2, color=RED, label="KNO₃, NaNO₃ (rises steeply)")
    a.plot(t, 5 + 0.9 * t * (t < 32) + (5 + 0.9 * 32 - 0.12 * (t - 32)) * (t >= 32) - 5 * (t >= 32), color=GREEN, label="Na₂SO₄ (decreases with T)")
    a.set_xlabel("temperature (°C)", fontsize=9); a.set_ylabel("solubility (g/100 g water)", fontsize=9); a.legend(fontsize=7.5, loc="upper left"); a.set_title("Solids (qualitative sketch of fig. 2.1)", fontsize=9.5)
    a.spines[["top", "right"]].set_visible(False)
    a = axs[1]; p = np.linspace(0, 5, 20); a.plot(p, 0.9 * p, color=BLUE, lw=2); a.set_xlabel("pressure of gas, P (bar)", fontsize=9); a.set_ylabel("solubility S (mol/L)", fontsize=9)
    a.text(2.2, 0.8, "S = K$_H$ P  (Henry's law)\nstraight line through origin;\nslope = K$_H$", fontsize=9, color=RED); a.set_title("Gas in liquid", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def raoult(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.3))
    x = np.linspace(0, 1, 50); P1, P2 = 450, 700
    for a, (title, k) in zip(axs, (("Ideal solution", 0), ("Positive deviation\n(ethanol + acetone)", 1), ("Negative deviation\n(chloroform + acetone)", -1))):
        dev = k * 220 * x * (1 - x)
        p1 = P1 * (1 - x) + dev * 0.5; p2 = P2 * x + dev * 0.5
        a.plot(x, P1 * (1 - x) + 0 * x, color=GREY, ls="--", lw=1); a.plot(x, P2 * x, color=GREY, ls="--", lw=1); a.plot(x, P1 * (1 - x) + P2 * x, color=GREY, ls="--", lw=1)
        a.plot(x, p1, color=BLUE, lw=1.6); a.plot(x, p2, color=GREEN, lw=1.6); a.plot(x, p1 + p2, color=RED, lw=2.2)
        a.set_xlabel("mole fraction x₂  (0 → pure A₁, 1 → pure A₂)", fontsize=8); a.set_ylabel("vapour pressure", fontsize=9); a.set_title(title, fontsize=9.5); a.set_yticks([]); a.spines[["top", "right"]].set_visible(False)
        a.text(0.03, 0.9 * P2, "red: total P\nblue: P₁   green: P₂", fontsize=7.5, color=GREY)
    axs[0].text(0.5, 160, "P = P₁° x₁ + P₂° x₂\nΔmixH = 0, ΔmixV = 0", fontsize=8, ha="center"); axs[1].text(0.5, 90, "A–B weaker than A–A, B–B", fontsize=8, ha="center"); axs[2].text(0.5, 90, "A–B stronger than A–A, B–B", fontsize=8, ha="center")
    fig.tight_layout(); return save(fig, path)


def vptemp(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.6))
    T = np.linspace(0, 1, 100); a = axs[0]
    solv = 760 * np.exp(6 * (T - 0.6)); sol = solv * 0.8
    a.plot(T, solv, color=BLUE, lw=2, label="pure solvent"); a.plot(T, sol, color=RED, lw=2, label="solution")
    a.axhline(760, color=GREY, ls="--"); t0 = 0.6; t1 = 0.6 + np.log(1 / 0.8) / 6
    a.axvline(t0, ymax=0.62, color=GREY, ls=":"); a.axvline(t1, ymax=0.62, color=GREY, ls=":")
    a.annotate("", (t1, 700), (t0, 700), arrowprops=dict(arrowstyle="<->", color=GREEN)); a.text((t0 + t1) / 2, 620, "ΔT$_b$", ha="center", color=GREEN, fontsize=10)
    a.set_ylim(0, 1100); a.set_xlim(0.25, 0.9); a.set_xticks([t0, t1]); a.set_xticklabels(["T$_b^0$", "T$_b$"]); a.set_yticks([760]); a.set_yticklabels(["760 mm Hg"]); a.set_xlabel("temperature", fontsize=9); a.legend(fontsize=8, loc="upper left"); a.set_title("Boiling point elevation", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    a = axs[1]; T = np.linspace(0, 1, 100)
    liq = 100 * np.exp(3 * (T - 0.5)); solid = 100 * np.exp(5.2 * (T - 0.5)); soln = liq * 0.88
    a.plot(T, solid, color=GREY, lw=2, label="solid solvent"); a.plot(T, liq, color=BLUE, lw=2, label="pure liquid solvent"); a.plot(T, soln, color=RED, lw=2, label="solution")
    tf0 = 0.5; i = np.argmin(abs(solid - soln)); tf = T[i]
    a.axvline(tf0, ymax=0.5, color=GREY, ls=":"); a.axvline(tf, ymax=0.5, color=GREY, ls=":"); a.annotate("", (tf0, 40), (tf, 40), arrowprops=dict(arrowstyle="<->", color=GREEN)); a.text((tf + tf0) / 2, 22, "ΔT$_f$", ha="center", color=GREEN, fontsize=10)
    a.set_xlim(0.2, 0.8); a.set_ylim(0, 300); a.set_xticks([tf, tf0]); a.set_xticklabels(["T$_f$", "T$_f^0$"]); a.set_yticks([]); a.set_xlabel("temperature", fontsize=9); a.legend(fontsize=8, loc="upper left"); a.set_title("Freezing point depression", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def osmosis(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
    for a in axs: a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 4.2)
    a = axs[0]; a.set_title("Osmosis", fontsize=9.5)
    a.add_patch(Rectangle((0.5, 0.5), 5, 2.4, fc="white", ec=INK, lw=1.6)); a.add_patch(Rectangle((0.5, 0.5), 2.5, 1.9, fc="#DEEBF7", ec="none")); a.add_patch(Rectangle((3.0, 0.5), 2.5, 1.9, fc="#BDD7EE", ec="none"))
    a.plot([3, 3], [0.5, 2.9], color=RED, lw=2.5, ls=(0, (2, 1))); a.text(3, 3.1, "semipermeable\nmembrane", ha="center", fontsize=8, color=RED)
    arr(a, (2.3, 1.5), (3.7, 1.5), c=GREEN); a.text(1.7, 0.2, "pure solvent / dilute", ha="center", fontsize=8); a.text(4.3, 0.2, "concentrated solution", ha="center", fontsize=8)
    a = axs[1]; a.set_title("Osmotic pressure (thistle-tube set-up)", fontsize=9.5)
    a.add_patch(Rectangle((0.6, 0.4), 4.8, 1.5, fc="#DEEBF7", ec=INK, lw=1.6)); a.add_patch(Polygon([(2.2, 1.2), (3.8, 1.2), (3.2, 1.6), (2.8, 1.6)], fc="#BDD7EE", ec=INK)); a.plot([2.8, 3.2], [1.6, 1.6], color=RED, lw=3)
    a.add_patch(Rectangle((2.88, 1.6), 0.24, 2.3, fc="#BDD7EE", ec=INK)); a.plot([3.2, 3.9], [3.5, 3.5], color=GREEN); a.plot([3.2, 3.9], [1.9, 1.9], color=GREY, ls=":"); a.annotate("", (3.7, 3.5), (3.7, 1.9), arrowprops=dict(arrowstyle="<->", color=GREEN)); a.text(4.25, 2.7, "h\n(π = hρg)", fontsize=8.5, color=GREEN); a.text(1.3, 1.1, "water", fontsize=8.5); a.text(3.0, 4.05, "sugar solution", fontsize=8, ha="center")
    a = axs[2]; a.set_title("Reverse osmosis", fontsize=9.5)
    a.add_patch(Rectangle((0.5, 0.5), 5, 2.6, fc="white", ec=INK, lw=1.6)); a.add_patch(Rectangle((0.5, 0.5), 2.5, 2.2, fc="#DEEBF7", ec="none")); a.add_patch(Rectangle((3.0, 0.5), 2.5, 2.2, fc="#BDD7EE", ec="none"))
    a.plot([3, 3], [0.5, 3.1], color=RED, lw=2.5, ls=(0, (2, 1))); arr(a, (3.7, 1.5), (2.3, 1.5), c=GREEN); arr(a, (4.2, 3.9), (4.2, 3.2), c=RED, lw=3); a.text(4.2, 4.05, "pressure > π", ha="center", fontsize=8.5, color=RED)
    a.text(1.7, 0.2, "fresh water", ha="center", fontsize=8); a.text(4.3, 0.2, "salt water", ha="center", fontsize=8)
    fig.tight_layout(); return save(fig, path)


ALL = dict(solubility=solubility, raoult=raoult, vptemp=vptemp, osmosis=osmosis)
if __name__ == "__main__":
    for k, f in ALL.items(): print(f(os.path.join(sys.argv[1], k + ".png")))
