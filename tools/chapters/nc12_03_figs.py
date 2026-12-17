"""Diagrams for Notes – Chemistry XII, Ch 3 Ionic Equilibria."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
from matplotlib.patches import Rectangle
import numpy as np
def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def phscale(path):
    fig, ax = plt.subplots(figsize=(10, 3.0)); ax.set_xlim(-0.6, 15.6); ax.set_ylim(-1.6, 2.6); ax.axis("off")
    cm = plt.cm.RdYlBu_r
    for i in range(15):
        ax.add_patch(Rectangle((i, 0), 1, 0.7, fc=plt.cm.Spectral(i / 14.5), ec="white"))
        ax.text(i + 0.5, 0.35, str(i), ha="center", va="center", fontsize=9, fontweight="bold")
    ax.text(0.5, 1.15, "increasing acidity  ←", fontsize=9, color=RED); ax.text(14.5, 1.15, "→  increasing basicity", fontsize=9, color=BLUE, ha="right")
    ax.annotate("", (7, 0.75), (7, 1.7), arrowprops=dict(arrowstyle="-", color=INK)); ax.text(7, 1.85, "pH 7 neutral  [H$^{+}$] = [OH$^{-}$] = 10$^{-7}$ M", ha="center", fontsize=9.5)
    for x, s in ((2.0, "gastric juice\n≈ 2"), (7.4, "blood\n7.36–7.42"), (13.0, "0.1 M NaOH\npH 13")):
        ax.text(x + 0.5 if x != 7.4 else 7.9, -0.35 if x != 1.0 else -0.35, s, ha="center", va="top", fontsize=8)
    ax.text(7, -1.45, "pH + pOH = 14 (298 K);  each pH unit = ten-fold change in [H$^{+}$]", ha="center", fontsize=9, color=GREY)
    return save(fig, path)


def ostwald(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    c = np.linspace(0.01, 1, 200); a = axs[0]
    for Ka, col, lab in ((1.8e-5, BLUE, "Kₐ = 1.8×10$^{-}$⁵ (acetic acid)"), (7.2e-4, RED, "Kₐ = 7.2×10$^{-}$⁴ (HF)")):
        al = np.minimum(np.sqrt(Ka / c), 1); a.plot(c, al, color=col, lw=2, label=lab)
    a.set_xlabel("concentration c (mol L$^{-}$¹)", fontsize=9); a.set_ylabel("degree of dissociation α", fontsize=9); a.set_title("α = √(Kₐ/c): dilution increases α", fontsize=9.5); a.legend(fontsize=8); a.spines[["top", "right"]].set_visible(False)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 10); a.set_ylim(0, 6)
    a.text(0.2, 5.2, "HA  $\\rightleftharpoons$  H$^{+}$ + A$^{-}$", fontsize=12, color=RED)
    a.text(0.2, 4.2, "start (mol / V dm³)   1      0     0", fontsize=9); a.text(0.2, 3.5, "equilibrium            (1−α)    α     α", fontsize=9)
    a.text(0.2, 2.5, "Kₐ = α²c / (1−α)", fontsize=12, color=BLUE); a.text(0.2, 1.5, "α << 1  ⇒  Kₐ = α²c   and   α = √(Kₐ/c)", fontsize=11, color=GREEN)
    a.text(0.2, 0.5, "[H$^{+}$] = αc = √(Kₐ·c)", fontsize=11, color=ORANGE)
    fig.tight_layout(); return save(fig, path)


def hydrolysis(path):
    fig, ax = plt.subplots(figsize=(9, 4.6)); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")
    box(ax, 6, 5.3, 4, 0.8, "Salt dissolved in water\n(complete dissociation into ions)", "#F2F2F2", 9, True)
    cols = [(1.6, "Strong acid + strong base", "NaCl, KNO₃, Na₂SO₄", "no hydrolysis", "NEUTRAL   pH = 7", GREEN),
            (4.5, "Strong acid + weak base", "NH₄Cl, CuSO₄", "cation hydrolyses:\nM$^{+}$ + H₂O $\\rightleftharpoons$ MOH + H$^{+}$", "ACIDIC   pH < 7", RED),
            (7.5, "Weak acid + strong base", "CH₃COONa, Na₂CO₃, KCN", "anion hydrolyses:\nA$^{-}$ + H₂O $\\rightleftharpoons$ HA + OH$^{-}$", "BASIC   pH > 7", BLUE),
            (10.5, "Weak acid + weak base", "CH₃COONH₄, NH₄CN, NH₄F", "both ions hydrolyse;\ncompare Kₐ with K$_b$", "Kₐ>K$_b$ acidic\nKₐ=K$_b$ neutral\nKₐ<K$_b$ basic", ORANGE)]
    for x, t, ex, mech, res, col in cols:
        arr(ax, (6, 4.9), (x, 4.2), c=GREY); box(ax, x, 3.7, 2.7, 0.9, t, "#DEEBF7", 8.2, True)
        box(ax, x, 2.6, 2.7, 0.7, ex, "white", 8); box(ax, x, 1.6, 2.7, 0.9, mech, "white", 8); box(ax, x, 0.55, 2.7, 0.9, res, col, 8.5, True)
        for y0, y1 in ((3.25, 2.95), (2.25, 2.05), (1.15, 1.0)): arr(ax, (x, y0), (x, y1), c=GREY)
    fig.tight_layout(); return save(fig, path)


def buffer(path):
    fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.9))
    a = axs[0]; a.axis("off"); a.set_xlim(0, 10); a.set_ylim(0, 6)
    box(a, 5, 5.3, 8.4, 0.9, "CH₃COOH (weak acid, large reservoir)\n+ CH₃COO$^{-}$ from CH₃COONa (conjugate base, large)", "#E2EFDA", 8.5, True)
    box(a, 2.4, 3.2, 4.2, 1.1, "add H$^{+}$ (strong acid)\nCH₃COO$^{-}$ + H$^{+}$ → CH₃COOH", "#FCE4D6", 8.5); box(a, 7.6, 3.2, 4.2, 1.1, "add OH$^{-}$ (strong base)\nCH₃COOH + OH$^{-}$ → CH₃COO$^{-}$ + H₂O", "#DEEBF7", 8.5)
    arr(a, (3.5, 4.8), (2.6, 3.8), c=RED); arr(a, (6.5, 4.8), (7.4, 3.8), c=BLUE)
    box(a, 5, 1.2, 8.4, 0.9, "ratio [salt]/[acid] hardly changes  ⇒  pH nearly constant", "white", 9, True)
    arr(a, (2.4, 2.6), (4, 1.7), c=GREY); arr(a, (7.6, 2.6), (6, 1.7), c=GREY)
    a.set_title("Buffer action (acidic buffer)", fontsize=9.5)
    a = axs[1]; r = np.logspace(-2, 2, 100); pKa = 4.74
    a.plot(np.log10(r), pKa + np.log10(r), color=BLUE, lw=2); a.axhline(pKa, color=GREY, ls=":"); a.axvline(0, color=GREY, ls=":")
    a.axvspan(-1, 1, color="#E2EFDA", alpha=0.7); a.text(0, pKa - 0.9, "effective range\npH = pKₐ ± 1", ha="center", fontsize=8.5, color=GREEN)
    a.set_xlabel("log([salt]/[acid])", fontsize=9); a.set_ylabel("pH", fontsize=9); a.text(0.1, pKa + 0.15, "pH = pKₐ  when [salt] = [acid]", fontsize=8.5, color=RED)
    a.set_title("Henderson–Hasselbalch (acetic acid, pKₐ = 4.74)", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


def ksp(path):
    fig, axs = plt.subplots(1, 3, figsize=(11, 3.6))
    a = axs[0]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 5)
    a.add_patch(Rectangle((0.5, 0.5), 5, 3.2, fc="#DEEBF7", ec=INK, lw=1.5)); a.add_patch(Rectangle((0.5, 0.5), 5, 0.5, fc="#BFBFBF", ec="none")); a.text(3, 0.75, "AgCl(s)", ha="center", fontsize=9)
    rng = np.random.RandomState(3)
    for _ in range(6): a.text(rng.uniform(0.9, 5.1), rng.uniform(1.4, 3.3), "Ag$^{+}$", color=RED, fontsize=8, ha="center"); a.text(rng.uniform(0.9, 5.1), rng.uniform(1.4, 3.3), "Cl$^{-}$", color=BLUE, fontsize=8, ha="center")
    a.text(3, 4.2, "AgCl(s) $\\rightleftharpoons$ Ag$^{+}$ + Cl$^{-}$\nK$_{sp}$ = [Ag$^{+}$][Cl$^{-}$]", ha="center", fontsize=9.5); a.set_title("Saturated solution – dynamic equilibrium", fontsize=9.5)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 6); a.set_ylim(0, 5)
    a.text(3, 4.5, "Condition of precipitation", ha="center", fontsize=10, fontweight="bold")
    for y, t, c in ((3.5, "IP < Ksp   unsaturated   no precipitate", GREEN), (2.4, "IP = Ksp   saturated   equilibrium", ORANGE), (1.3, "IP > Ksp   supersaturated   precipitation", RED)):
        box(a, 3, y, 5.4, 0.8, t, "white", 9, True)
    a.text(3, 0.4, "IP = ionic product at any moment", ha="center", fontsize=8.5, color=GREY)
    a = axs[2]; Ag = np.logspace(-5, -1, 100); Ksp = 1.0e-10; S = Ksp / Ag
    a.loglog(Ag, S, color=BLUE, lw=2); a.set_xlabel("[Cl$^{-}$] added (mol/L)", fontsize=9); a.set_ylabel("solubility of AgCl (mol/L)", fontsize=9)
    a.set_title("Common-ion effect: solubility falls", fontsize=9.5); a.text(3e-5, 2e-6, "S = Ksp/[Cl$^{-}$]\n(illustrative Ksp = 10$^{-10}$)", fontsize=8.5, color=RED); a.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); return save(fig, path)


ALL = dict(phscale=phscale, ostwald=ostwald, hydrolysis=hydrolysis, buffer=buffer, ksp=ksp)
