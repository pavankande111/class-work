"""Diagrams for Notes – Chemistry XII, Ch 6 Chemical Kinetics."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np


def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def rates(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.5))
    t = np.linspace(0, 10, 100); a = axs[0]
    A = 1.0 * np.exp(-0.3 * t); B = 1 - A
    a.plot(t, A, color=BLUE, lw=2, label="[A] reactant"); a.plot(t, B, color=RED, lw=2, label="[B] product")
    t1 = 3.0; A1 = np.exp(-0.3 * t1); sl = -0.3 * A1
    tt = np.linspace(t1 - 1.8, t1 + 1.8, 10); a.plot(tt, A1 + sl * (tt - t1), color=GREEN, ls="--", lw=1.5); a.plot([t1], [A1], "o", color=GREEN)
    a.text(t1 + 0.3, A1 + 0.18, "tangent: slope = d[A]/dt\n(instantaneous rate at t₁)", fontsize=8, color=GREEN)
    a.set_xlabel("time", fontsize=9); a.set_ylabel("concentration", fontsize=9); a.legend(fontsize=8, loc="center right"); a.set_title("Instantaneous rate = slope of tangent (fig. 6.1)", fontsize=9.5); a.spines[["top", "right"]].set_visible(False)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    a.text(0.1, 6.3, "Rate of reaction", fontsize=10.5, fontweight="bold")
    a.text(0.1, 5.3, "A → B :  rate = −Δ[A]/Δt = +Δ[B]/Δt   (average)", fontsize=9.3)
    a.text(0.1, 4.4, "instantaneous:  rate = −d[A]/dt = d[B]/dt", fontsize=9.3)
    a.text(0.1, 3.3, "aA + bB → cC + dD:", fontsize=9.3); a.text(0.1, 2.5, "rate = −(1/a)d[A]/dt = −(1/b)d[B]/dt = (1/c)d[C]/dt = (1/d)d[D]/dt", fontsize=8.8, color=RED)
    a.text(0.1, 1.4, "unit of rate: mol dm⁻³ s⁻¹", fontsize=9.3, color=GREEN)
    fig.tight_layout(); return save(fig, path)


def orders(path):
    fig, axs = plt.subplots(2, 3, figsize=(10.5, 5.6))
    t = np.linspace(0, 10, 100)
    a = axs[0, 0]; a.plot(t, 1 - 0.1 * t, color=BLUE, lw=2); a.set_title("Zero order: [A]ₜ = [A]₀ − kt\nslope = −k", fontsize=9)
    a = axs[0, 1]; a.plot([0, 1], [0.05, 0.05], color=BLUE, lw=2); a.set_ylim(0, 0.12); a.set_title("Zero order: rate = k\n(independent of [A])", fontsize=9)
    a = axs[0, 2]; a.plot(t, np.exp(-0.3 * t), color=RED, lw=2); a.set_title("First order: [A]ₜ = [A]₀e^(−kt)\nt½ constant", fontsize=9)
    for x in (2.31, 4.62, 6.93): a.plot([x, x], [0, np.exp(-0.3 * x)], color=GREY, ls=":"); a.plot([0, x], [np.exp(-0.3 * x)] * 2, color=GREY, ls=":")
    a.set_yticks([1, 0.5, 0.25, 0.125]); a.set_yticklabels(["A₀", "A₀/2", "A₀/4", "A₀/8"]); a.set_xticks([2.31, 4.62, 6.93]); a.set_xticklabels(["t½", "2t½", "3t½"])
    a = axs[1, 0]; c = np.linspace(0, 1, 10); a.plot(c, 0.3 * c, color=RED, lw=2); a.set_title("First order: rate = k[A]\nslope = k", fontsize=9)
    a = axs[1, 1]; a.plot(t, -0.3 * t / 2.303, color=RED, lw=2); a.set_title("First order: log[A]ₜ vs t\nslope = −k/2.303", fontsize=9)
    a = axs[1, 2]; a.plot(t, 0.3 * t / 2.303, color=RED, lw=2); a.set_title("First order: log([A]₀/[A]ₜ) vs t\nthrough origin, slope = k/2.303", fontsize=9)
    for a in axs.flat: a.set_xticks(a.get_xticks()) if False else None; a.spines[["top", "right"]].set_visible(False)
    for a in (axs[0, 0], axs[0, 1], axs[1, 0], axs[1, 1], axs[1, 2]): a.set_xticks([]); a.set_yticks([])
    axs[0, 0].set_xlabel("time", fontsize=8); axs[0, 1].set_xlabel("[A]", fontsize=8); axs[1, 0].set_xlabel("[A]", fontsize=8); axs[1, 1].set_xlabel("time", fontsize=8); axs[1, 2].set_xlabel("time", fontsize=8); axs[0, 2].set_xlabel("time", fontsize=8)
    axs[0, 0].set_ylabel("[A]", fontsize=8); axs[0, 1].set_ylabel("rate", fontsize=8); axs[1, 0].set_ylabel("rate", fontsize=8); axs[1, 1].set_ylabel("log[A]", fontsize=8); axs[1, 2].set_ylabel("log([A]₀/[A])", fontsize=8); axs[0, 2].set_ylabel("[A]", fontsize=8)
    fig.tight_layout(); return save(fig, path)


def profile(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
    x = np.linspace(0, 1, 200)
    def curve(h0, h1, peak):  # smooth profile
        base = h0 + (h1 - h0) / (1 + np.exp(-12 * (x - 0.5)))
        return base + (peak - max(h0, h1)) * np.exp(-((x - 0.5) / 0.14) ** 2)
    a = axs[0]; y1 = curve(2.0, 1.0, 5.0); y2 = curve(2.0, 1.0, 3.6)
    a.plot(x, y1, color=RED, lw=2, label="uncatalysed"); a.plot(x, y2, color=GREEN, lw=2, ls="--", label="catalysed")
    a.annotate("", (0.5, 5.0), (0.5, 2.0), arrowprops=dict(arrowstyle="<->", color=RED)); a.text(0.53, 3.4, "Ea (uncat.)", fontsize=8.5, color=RED)
    a.annotate("", (0.38, 3.6), (0.38, 2.0), arrowprops=dict(arrowstyle="<->", color=GREEN)); a.text(0.02, 2.9, "Ea (cat.)", fontsize=8.5, color=GREEN)
    a.annotate("", (0.92, 1.0), (0.92, 2.0), arrowprops=dict(arrowstyle="<->", color=INK)); a.text(0.72, 1.45, "ΔH (same)", fontsize=8.5)
    a.text(0.03, 2.2, "reactants", fontsize=8.5); a.text(0.78, 0.65, "products", fontsize=8.5); a.text(0.45, 5.15, "activated complex", fontsize=8.5, ha="center")
    a.set_xlabel("reaction coordinate", fontsize=9); a.set_ylabel("potential energy", fontsize=9); a.set_yticks([]); a.set_xticks([]); a.set_ylim(0, 5.8); a.legend(fontsize=8, loc="upper left"); a.spines[["top", "right"]].set_visible(False)
    a.set_title("Catalyst lowers Ea only (fig. 6.7, 6.10)", fontsize=9.5)
    a = axs[1]; E = np.linspace(0, 10, 300)
    f1 = E * np.exp(-E / 1.2); f2 = E * np.exp(-E / 1.9)
    f1 /= np.trapezoid(f1, E); f2 /= np.trapezoid(f2, E)
    a.plot(E, f1, color=BLUE, lw=2, label="T₁"); a.plot(E, f2, color=RED, lw=2, label="T₂ > T₁")
    Ea = 5.0; m = E >= Ea; a.fill_between(E[m], 0, f1[m], color=BLUE, alpha=0.35); a.fill_between(E[m], f1[m], f2[m], color=RED, alpha=0.3)
    a.axvline(Ea, color=INK, ls="--"); a.text(Ea + 0.1, 0.2, "Ea", fontsize=9)
    a.set_xlabel("kinetic energy", fontsize=9); a.set_ylabel("fraction of molecules", fontsize=9); a.set_xticks([]); a.set_yticks([]); a.legend(fontsize=8.5); a.spines[["top", "right"]].set_visible(False)
    a.set_title("Fraction with E ≥ Ea rises with T (fig. 6.9)", fontsize=9.5)
    fig.tight_layout(); return save(fig, path)


def arrhenius(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.5))
    a = axs[0]; x = np.linspace(0.0025, 0.0036, 20); a.plot(x, 14 - 5000 * x * 1.0, color=BLUE, lw=2)
    a.text(0.0028, 1.2, "slope = −Ea/2.303R\nintercept = log A", fontsize=9, color=RED); a.set_xlabel("1/T", fontsize=9); a.set_ylabel("log₁₀ k", fontsize=9); a.set_xticks([]); a.set_yticks([]); a.spines[["top", "right"]].set_visible(False)
    a.set_title("Arrhenius plot: log k = log A − Ea/(2.303RT)", fontsize=9.5)
    a = axs[1]; a.axis("off"); a.set_xlim(0, 8); a.set_ylim(0, 7)
    a.text(0.1, 6.4, "Temperature dependence", fontsize=10.5, fontweight="bold")
    a.text(0.1, 5.3, "k = A e^(−Ea/RT)   (fraction of energetic collisions f = e^(−Ea/RT))", fontsize=9)
    a.text(0.1, 4.2, "log₁₀(k₂/k₁) = [Ea/(2.303 R)] × (T₂ − T₁)/(T₁T₂)", fontsize=9.5, color=RED)
    a.text(0.1, 3.1, "Larger Ea  ⇒ smaller k, but greater sensitivity to T", fontsize=9, color=BLUE)
    a.text(0.1, 2.1, "Typically k doubles for a 10 K rise (Ea ≈ 55 kJ mol⁻¹)", fontsize=9, color=GREEN)
    a.text(0.1, 1.0, "Ea = 75 kJ mol⁻¹ at 298 K: f = 7 × 10⁻¹⁴", fontsize=9, color=GREY)
    fig.tight_layout(); return save(fig, path)


ALL = dict(rates=rates, orders=orders, profile=profile, arrhenius=arrhenius)
