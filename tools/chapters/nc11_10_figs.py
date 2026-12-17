"""Diagrams for Notes – Chemistry XI, Ch 10 States of Matter."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon, FancyArrowPatch
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6"
rng = np.random.default_rng(3)


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def states(path):
    fig, ax = new(10, 3.6)
    for k, nm in enumerate(["SOLID", "LIQUID", "GAS"]):
        x0 = 0.3 + k * 3.3
        ax.add_patch(Rectangle((x0, 0.5), 2.8, 2.4, fc="white", ec=INK, lw=1.5))
        if k == 0:
            pts = [(x0 + 0.4 + i * 0.5, 0.8 + j * 0.5) for i in range(5) for j in range(4)]
        elif k == 1:
            pts = [(x0 + 0.35 + i * 0.55 + rng.uniform(-0.1, 0.1), 0.75 + j * 0.5 + rng.uniform(-0.1, 0.1)) for i in range(5) for j in range(3)]
        else:
            pts = list(zip(rng.uniform(x0 + 0.3, x0 + 2.5, 9), rng.uniform(0.8, 2.6, 9)))
        for p in pts: ax.add_patch(Circle(p, 0.17, fc=[BLUE, "#9DC3E6", O][k], ec=INK, lw=0.8))
        ax.text(x0 + 1.4, 3.15, nm, ha="center", fontsize=11, weight="bold")
        ax.text(x0 + 1.4, 0.15, ["fixed positions,\nvery small spaces", "move short distances,\nmoderate spaces", "random motion,\nlarge spaces"][k], ha="center", fontsize=8.5)
    ax.set_xlim(0, 10.2); ax.set_ylim(-0.3, 3.5); return save(fig, path)


def forces(path):
    fig, ax = new(10, 3.8)
    # dipole-dipole
    def dip(x, y, ang=0):
        a = np.radians(ang); c, s = np.cos(a), np.sin(a)
        ax.add_patch(Circle((x - 0.35 * c, y - 0.35 * s), 0.25, fc="#F8CBAD", ec=INK)); ax.add_patch(Circle((x + 0.35 * c, y + 0.35 * s), 0.25, fc="#BDD7EE", ec=INK))
        ax.text(x - 0.35 * c, y - 0.35 * s, "δ+", ha="center", va="center", fontsize=7); ax.text(x + 0.35 * c, y + 0.35 * s, "δ−", ha="center", va="center", fontsize=7)
    dip(0.8, 2.7); dip(2.2, 2.7); dip(0.8, 1.6); dip(2.2, 1.6)
    ax.text(1.5, 0.45, "dipole–dipole\n(3–4 kJ/mol)", ha="center", fontsize=9)
    # ion-dipole
    ax.add_patch(Circle((5.2, 2.2), 0.33, fc="#9DC3E6", ec=INK)); ax.text(5.2, 2.2, "Na⁺", ha="center", va="center", fontsize=9, weight="bold")
    for a in (0, 90, 180, 270):
        c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); cx, cy = 5.2 + 0.9 * c, 2.2 + 0.9 * s
        ax.add_patch(Circle((cx, cy), 0.28, fc="#FDEADA", ec=INK)); ax.text(cx, cy, "H₂O", ha="center", va="center", fontsize=7)
    ax.text(5.2, 0.45, "ion–dipole\n(10–50 kJ/mol)", ha="center", fontsize=9)
    # pentane
    ax.plot([7.6, 9.9], [2.9, 2.9], color=INK, lw=6, solid_capstyle="round"); ax.text(8.75, 3.25, "n-pentane (long) b.p. 309.4 K", ha="center", fontsize=8.5)
    ax.add_patch(Circle((8.75, 1.7), 0.55, fc="#BFBFBF", ec=INK, lw=1.5)); ax.text(8.75, 2.45, "neo-pentane (compact) b.p. 282.7 K", ha="center", fontsize=8.5)
    ax.text(8.75, 0.45, "London dispersion:\nstronger for larger, elongated molecules", ha="center", fontsize=9)
    ax.set_xlim(0, 10.2); ax.set_ylim(0.1, 3.6); return save(fig, path)



def bp(path):
    fig, ax = plt.subplots(figsize=(7, 4.2))
    per = [2, 3, 4, 5]
    data = {"Group 16 (H₂O…H₂Te)": ([373, 213, 232, 271], RED), "Group 17 (HF…HI)": ([293, 188, 206, 238], BLUE), "Group 15 (NH₃…SbH₃)": ([240, 185, 218, 255], GREEN), "Group 14 (CH₄…SnH₄)": ([112, 161, 183, 221], GREY)}
    for k, (v, c) in data.items(): ax.plot(per, v, "o-", color=c, label=k, lw=2)
    ax.set_xticks(per); ax.set_xlabel("period of the element"); ax.set_ylabel("boiling point / K"); ax.legend(fontsize=8)
    ax.annotate("H₂O, HF, NH₃: abnormally high\n(hydrogen bonding)", (2, 373), (2.5, 330), fontsize=9, color=RED, arrowprops=dict(arrowstyle="->", color=RED))
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    return save(fig, path)


def gaslaws(path):
    fig, axs = plt.subplots(1, 4, figsize=(11, 3))
    V = np.linspace(0.5, 3, 100)
    for T, c in ((1, BLUE), (2, GREEN), (3, RED)):
        axs[0].plot(V, T / V, color=c); axs[1].plot([0, 5], [T] * 2, color=c); axs[2].plot(1 / V, T / V * 0 + T / V, color=c) if False else axs[2].plot(np.linspace(0.3, 2, 50), T * np.linspace(0.3, 2, 50), color=c)
    axs[0].set_title("Boyle: P–V isotherms", fontsize=9); axs[0].set_xlabel("V"); axs[0].set_ylabel("P")
    axs[1].set_title("PV vs P (T₁<T₂<T₃)", fontsize=9); axs[1].set_xlabel("P"); axs[1].set_ylabel("PV"); axs[1].set_ylim(0, 4)
    axs[2].set_title("P vs 1/V (straight line)", fontsize=9); axs[2].set_xlabel("1/V"); axs[2].set_ylabel("P")
    t = np.linspace(-273.15, 100, 50)
    for P_, c in ((1, BLUE), (2, RED)):
        axs[3].plot(t, (t + 273.15) / 373.15 / P_, color=c, label=f"P{P_}")
    axs[3].plot(t[:2], [0, 0], alpha=0); axs[3].axvline(-273.15, color=GREY, ls="--"); axs[3].set_xlim(-300, 110); axs[3].set_ylim(0, 1.2)
    axs[3].set_title("Charles: isobars meet at −273.15 °C", fontsize=9); axs[3].set_xlabel("t / °C"); axs[3].set_ylabel("V"); axs[3].legend(fontsize=8)
    for a in axs:
        for s in ("top", "right"): a.spines[s].set_visible(False)
        a.tick_params(labelsize=7)
    fig.tight_layout(); return save(fig, path)


def realgas(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
    P = np.linspace(0, 1000, 200)
    axs[0].axhline(1, color=INK, ls="--", label="ideal gas")
    axs[0].plot(P, 1 + 0.0009 * P, color=RED, label="H₂ (Z > 1)"); axs[0].plot(P, 1 + 0.0006 * P - 0.0000001 * P ** 2 + 0.0007 * P * 0, color=BLUE, label="N₂")
    axs[0].plot(P, 1 - 0.0016 * P + 0.0000025 * P ** 2 - 0.0, color=GREEN, label="CH₄ / CO₂ (dip, Z < 1)")
    axs[0].set_xlabel("P / bar"); axs[0].set_ylabel("Z = PV/nRT"); axs[0].set_ylim(0.3, 1.9); axs[0].legend(fontsize=7.5); axs[0].set_title("Compressibility factor (schematic of Fig. 10.15)", fontsize=9)
    V = np.linspace(0.6, 3.0, 100)
    axs[1].plot(V, 1 / V, color=INK, ls="--", label="ideal"); axs[1].plot(V, 1 / (V - 0.25) - 0.35 / V ** 2 * 0.0 + 0.0, color=RED, label="real (high P: V larger)")
    axs[1].set_xlabel("V"); axs[1].set_ylabel("P"); axs[1].set_ylim(0, 3.5); axs[1].legend(fontsize=8); axs[1].set_title("P–V: real vs ideal gas (Fig. 10.14)", fontsize=9)
    for a in axs:
        for s in ("top", "right"): a.spines[s].set_visible(False)
    fig.tight_layout(); return save(fig, path)




def hbond(path):
    fig, ax = new(9, 3.2)
    def water(x, y, d):
        for dy in (0.5, -0.5):
            ax.plot([x, x + d * 0.7], [y, y + dy], color=INK, lw=2, zorder=1)
            ax.add_patch(Circle((x + d * 0.7, y + dy), 0.17, fc="white", ec=INK, zorder=3)); ax.text(x + d * 0.7, y + dy, "H", ha="center", va="center", fontsize=7, zorder=4)
        ax.add_patch(Circle((x, y), 0.32, fc="#F8CBAD", ec=INK, zorder=2)); ax.text(x, y, "O", ha="center", va="center", fontsize=10, weight="bold", zorder=4)
    water(1.0, 1.6, 1); water(3.7, 1.6, 1)
    ax.plot([1.7, 3.38], [2.1, 1.7], color=RED, ls="--", lw=1.8, zorder=1)
    ax.text(2.5, 2.2, "H-bond", color=RED, fontsize=9, ha="center")
    for k in range(3):
        x = 5.8 + k * 1.2; ax.text(x, 1.6, "H–F", fontsize=12, weight="bold", ha="center", va="center")
        if k < 2: ax.plot([x + 0.48, x + 0.72], [1.6, 1.6], color=RED, ls=":", lw=2.4)
    ax.text(6.4, 0.9, "H–F···H–F···H–F", ha="center", fontsize=9, color=RED)
    ax.text(4.5, 2.9, "H bonding: X–H···Y (X, Y = F, O, N); up to ~40 kJ/mol", ha="center", fontsize=9.5)
    ax.set_xlim(0, 9.2); ax.set_ylim(0.4, 3.2); return save(fig, path)


def isotherm(path):
    fig, ax = plt.subplots(figsize=(6.5, 4.4))
    V = np.linspace(0.5, 3.0, 200)
    ax.plot(np.where(V < 0.5, np.nan, V), 1.6 / V, color=GREY, label="T > T_c (gas only)")
    Vt = np.linspace(0.45, 3.0, 200); Pt = np.where(Vt >= 1, 1.2 / Vt, 1.2 + (1 - Vt) * 3)
    ax.plot(Vt, Pt, color=GREEN, label="T = T_c")
    ax.plot([0.4, 0.5], [3.6, 0.6], color=BLUE, label="T < T_c"); ax.plot([0.5, 1.8], [0.6, 0.6], color=BLUE)
    Vg = np.linspace(1.8, 3.0, 40); ax.plot(Vg, 1.08 / Vg, color=BLUE)
    ax.plot(1.0, 1.2, "o", color=RED); ax.text(1.1, 1.55, "critical point\n(Tc, Pc, Vc)", fontsize=8.5, color=RED)
    ax.text(0.85, 0.3, "liquid + gas coexist", fontsize=8, color=BLUE); ax.text(0.52, 3.3, "liquid", fontsize=8.5)
    ax.set_xlabel("volume"); ax.set_ylabel("pressure"); ax.set_ylim(0, 4); ax.legend(fontsize=8); ax.set_title("Isotherms of CO₂ (schematic of Fig. 10.16)", fontsize=9.5)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    return save(fig, path)


def surface(path):
    fig, ax = new(9, 3.6)
    ax.add_patch(Rectangle((0.3, 0.5), 4.2, 2.0, fc="#DDEBF7", ec=INK)); ax.plot([0.3, 4.5], [2.5, 2.5], color=INK, lw=2.5)
    p = (1.5, 1.4)
    for a in range(0, 360, 60):
        ax.annotate("", (p[0] + 0.6 * np.cos(np.radians(a)), p[1] + 0.6 * np.sin(np.radians(a))), p, arrowprops=dict(arrowstyle="<-", color=RED, lw=1.2), zorder=1)
    ax.add_patch(Circle(p, 0.16, fc=BLUE, ec=INK, zorder=3)); ax.text(p[0], 0.55, "bulk molecule: forces balanced", ha="center", fontsize=8.5)
    q = (3.2, 2.3)
    for a in range(180, 361, 45):
        ax.annotate("", (q[0] + 0.6 * np.cos(np.radians(a)), q[1] + 0.6 * np.sin(np.radians(a))), q, arrowprops=dict(arrowstyle="<-", color=RED, lw=1.2), zorder=1)
    ax.add_patch(Circle(q, 0.16, fc=BLUE, ec=INK, zorder=3)); ax.text(q[0], 2.75, "surface molecule: net inward pull", ha="center", fontsize=8.5)
    ax.text(2.4, 0.1, "surface tension γ : force per unit length, SI N m⁻¹", ha="center", fontsize=9)
    for k, y in enumerate([0.8, 1.35, 1.9, 2.4]):
        ax.annotate("", (5.2 + 0.7 + 0.45 * (k if k < 2 else 3 - k) * 0 + [1.6, 3.0, 3.0, 1.6][k] + 0.0, y), (5.2, y), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5))
    ax.plot([5.2, 9.2], [0.5, 0.5], color=INK, lw=3); ax.plot([5.2, 9.2], [2.7, 2.7], color=INK, lw=3)
    ax.text(7.2, 3.1, "laminar flow in a tube: layers move faster towards the centre;\nviscosity η = internal friction between layers", ha="center", fontsize=8.5)
    ax.set_xlim(0, 9.5); ax.set_ylim(-0.2, 3.5); return save(fig, path)


ALL = dict(states=states, forces=forces, hbond=hbond, bp=bp, gaslaws=gaslaws, realgas=realgas, isotherm=isotherm, surface=surface)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
