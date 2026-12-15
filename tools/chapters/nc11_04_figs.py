"""Diagrams for Notes – Chemistry XI, Ch 4 Structure of Atom."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Rectangle, Circle, Polygon, Ellipse, FancyArrowPatch
import numpy as np

RED, BLUE, GREEN, GREY, ORANGE, PURPLE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11", "#7030A0"
Y, B, G, P, O, L = "#FFF2CC", "#DDEBF7", "#E2EFDA", "#FCE4EC", "#FBE5D6", "#EDE7F6"
RH = 109677.0


def new(w, h):
    fig, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return fig, ax


def lam_nm(n1, n2): return 1e7 / (RH * (1 / n1 ** 2 - 1 / n2 ** 2))


def crt(path):
    fig, ax = new(10, 3.6)
    ax.add_patch(Ellipse((5, 1.6), 9.0, 2.0, fc="#F4F9FD", ec=INK, lw=1.5))
    ax.add_patch(Rectangle((0.9, 1.0), 0.25, 1.2, fc=GREY, ec=INK)); ax.add_patch(Rectangle((2.6, 1.0), 0.25, 0.45, fc=GREY, ec=INK)); ax.add_patch(Rectangle((2.6, 1.75), 0.25, 0.45, fc=GREY, ec=INK))
    ax.text(1.0, 2.35, "cathode (−)", ha="center", fontsize=8.5); ax.text(2.72, 2.35, "anode (+)\nwith hole", ha="center", fontsize=8.5)
    ax.plot([1.15, 9.0], [1.6, 1.6], color=GREEN, lw=2.2, ls="--")
    ax.add_patch(Rectangle((9.0, 1.0), 0.15, 1.2, fc="#C6E0B4", ec=INK)); ax.text(9.1, 0.75, "fluorescent\nscreen (ZnS)", ha="center", fontsize=8, va="top")
    ax.text(5.6, 1.75, "cathode rays (stream of electrons)", fontsize=9, color=GREEN)
    ax.plot([1.0, 1.0, 2.0], [1.0, 0.1, 0.1], color=INK); ax.plot([2.72, 2.72, 2.2], [1.0, 0.1, 0.1], color=INK)
    ax.text(2.1, 0.1, "high voltage", ha="center", va="center", fontsize=8.5, bbox=dict(fc="white", ec=INK))
    ax.plot([4.5, 4.5], [2.55, 2.75], color=INK); ax.text(4.5, 2.85, "to vacuum pump (low pressure gas)", ha="center", fontsize=8.5)
    ax.text(5, -0.35, "J. J. Thomson (1897): rays are negative, 1837 times lighter than H atom, present in all atoms → electron",
            ha="center", fontsize=8.6, style="italic")
    ax.set_xlim(0.3, 9.8); ax.set_ylim(-0.55, 3.1); return save(fig, path)


def rutherford(path):
    fig, ax = new(10, 4.2)
    # left: setup
    ax.add_patch(Rectangle((0.0, 1.6), 0.9, 0.8, fc="#D9D9D9", ec=INK)); ax.text(0.45, 1.3, "α source\n(lead box)", ha="center", fontsize=8, va="top")
    ax.plot([0.9, 2.4], [2.0, 2.0], color=RED, lw=2); ax.add_patch(Rectangle((2.4, 1.2), 0.08, 1.6, fc="#FFD966", ec=INK)); ax.text(2.45, 3.0, "thin gold foil", ha="center", fontsize=8)
    ax.add_patch(plt.matplotlib.patches.Arc((2.45, 2.0), 3.6, 3.6, theta1=-150, theta2=150, color="#70AD47", lw=3)); ax.text(4.3, 3.3, "ZnS screen", fontsize=8, color=GREEN)
    for a in [0, 8, -10]: ax.annotate("", xy=(2.45 + 1.75 * np.cos(np.radians(a)), 2 + 1.75 * np.sin(np.radians(a))), xytext=(2.48, 2.0), arrowprops=dict(arrowstyle="->", color=RED))
    ax.annotate("", xy=(2.45 + 1.75 * np.cos(np.radians(140)), 2 + 1.75 * np.sin(np.radians(140))), xytext=(2.4, 2.0), arrowprops=dict(arrowstyle="->", color=RED))
    # right: atom view
    cx, cy = 7.6, 2.0
    ax.add_patch(Circle((cx, cy), 1.6, fc="#F7FBFF", ec=GREY, ls="--")); ax.add_patch(Circle((cx, cy), 0.12, fc=RED, ec=INK))
    ax.text(cx, cy - 0.35, "nucleus (+)", ha="center", fontsize=8)
    for y in [3.3, 2.9, 1.1, 0.7]: ax.annotate("", xy=(9.6, y), xytext=(5.6, y), arrowprops=dict(arrowstyle="->", color=RED, lw=1))
    ax.annotate("", xy=(9.5, 3.0), xytext=(5.6, 2.35), arrowprops=dict(arrowstyle="->", color=RED, lw=1, connectionstyle="arc3,rad=0.25"))
    ax.annotate("", xy=(5.6, 1.85), xytext=(5.6, 2.1), arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.4, connectionstyle="arc3,rad=-0.0"))
    ax.plot([5.6, 7.42, 7.42, 5.6], [2.1, 2.1, 1.98, 1.85], color=PURPLE, lw=1.4)
    ax.text(5.9, 2.25, "bounced back", fontsize=7.5, color=PURPLE)
    ax.text(7.6, 0.05, "most pass straight • few deflected • very few (1 in ~20 000) bounce back", ha="center", fontsize=8.3)
    ax.text(5, -0.45, "Rutherford (1911): tiny, dense, positively charged nucleus; atom is mostly empty space", ha="center", fontsize=8.8, style="italic")
    ax.set_xlim(-0.2, 9.9); ax.set_ylim(-0.65, 3.9); return save(fig, path)


def neutron(path):
    fig, ax = new(10, 2.6)
    box(ax, 0.0, 0.8, 1.6, 0.8, "Polonium\nα source", O, 9); box(ax, 2.4, 0.8, 1.4, 0.8, "Beryllium", G, 9)
    box(ax, 5.3, 0.8, 1.4, 0.8, "Paraffin\n(rich in H)", Y, 9); box(ax, 8.2, 0.8, 1.6, 0.8, "detector", B, 9)
    arr(ax, (1.6, 1.2), (2.4, 1.2)); ax.text(2.0, 1.4, "α", ha="center", color=RED, fontsize=10)
    arr(ax, (3.8, 1.2), (5.3, 1.2), ls="--"); ax.text(4.55, 1.45, "neutral radiation\n(neutrons)", ha="center", fontsize=8.3)
    arr(ax, (6.7, 1.2), (8.2, 1.2)); ax.text(7.45, 1.45, "protons\nknocked out", ha="center", fontsize=8.3, color=RED)
    ax.text(5, 0.2, "Chadwick (1932): mass of neutral particle ≈ mass of proton → neutron (predicted by Rutherford 1920)", ha="center", fontsize=8.6, style="italic")
    ax.text(5, -0.25, "⁹₄Be + ⁴₂He → ¹²₆C + ¹₀n", ha="center", fontsize=10)
    ax.set_xlim(-0.1, 10.0); ax.set_ylim(-0.45, 2.2); return save(fig, path)


def wave(path):
    fig, ax = plt.subplots(figsize=(9, 3.0))
    x = np.linspace(0, 4.2 * np.pi, 400); ax.plot(x, np.sin(x), color=BLUE, lw=2)
    ax.axhline(0, color=GREY, lw=0.8)
    ax.annotate("", xy=(np.pi / 2 + 2 * np.pi, 1.15), xytext=(np.pi / 2, 1.15), arrowprops=dict(arrowstyle="<->"))
    ax.text(np.pi / 2 + np.pi, 1.22, "wavelength λ", ha="center", fontsize=9)
    ax.annotate("", xy=(np.pi / 2, 1.0), xytext=(np.pi / 2, 0), arrowprops=dict(arrowstyle="<->", color=RED))
    ax.text(np.pi / 2 + 0.1, 0.45, "amplitude", fontsize=9, color=RED)
    ax.text(np.pi / 2 + 2 * np.pi, 0.75, "crest", ha="center", fontsize=9); ax.text(3 * np.pi / 2, -1.25, "trough", ha="center", fontsize=9)
    ax.annotate("direction of propagation", xy=(13.4, -0.6), xytext=(9.5, -0.6), fontsize=9, va="center", arrowprops=dict(arrowstyle="->"))
    ax.set_ylim(-1.5, 1.5); ax.axis("off")
    fig.text(0.5, 0.02, "c = νλ ;  ν̄ = 1/λ ;  intensity ∝ amplitude²", ha="center", fontsize=10)
    return save(fig, path)


def spectrum_em(path):
    fig, ax = new(10, 1.9)
    regs = [("γ-rays", "#7030A0"), ("X-rays", "#8064A2"), ("UV", "#4472C4"), ("Visible", None), ("IR", "#C00000"), ("Microwave", "#ED7D31"), ("Radio", "#A5A5A5")]
    x = 0
    for name, c in regs:
        w = 1.4
        if c is None:
            for k, cc in enumerate(["#8B00FF", "#0000FF", "#00A0FF", "#00C000", "#FFFF00", "#FF8000", "#FF0000"]):
                ax.add_patch(Rectangle((x + k * w / 7, 0.5), w / 7, 0.6, fc=cc, ec="none"))
            ax.add_patch(Rectangle((x, 0.5), w, 0.6, fc="none", ec=INK))
        else:
            ax.add_patch(Rectangle((x, 0.5), w, 0.6, fc=c, ec=INK, alpha=0.75))
        ax.text(x + w / 2, 0.8, name, ha="center", va="center", fontsize=8.5, color="white" if c and name not in ("Radio",) else INK, weight="bold")
        x += w
    ax.annotate("", xy=(9.8, 0.25), xytext=(0, 0.25), arrowprops=dict(arrowstyle="->"))
    ax.text(4.9, 0.0, "wavelength increases → frequency and energy decrease", ha="center", fontsize=8.5, va="center")
    for xx, t in [(2.8 + 0.7, "~10¹⁶ Hz"), (5.6 + 0.7, "~10¹³ Hz"), (7.0 + 0.7, "~10¹⁰ Hz"), (8.4 + 0.7, "~10⁶ Hz")]:
        ax.text(xx, 1.3, t, ha="center", fontsize=8)
    ax.text(4.9, 1.3, "400–750 nm", ha="center", fontsize=8)
    ax.set_xlim(-0.1, 9.95); ax.set_ylim(-0.2, 1.55); return save(fig, path)


def hlines(path):
    fig, ax = plt.subplots(figsize=(10, 2.0))
    cols = {3: "#FF0000", 4: "#00B0F0", 5: "#3030FF", 6: "#8B00FF"}
    ax.add_patch(Rectangle((360, 0), 340, 1, fc="black"))
    for n in range(3, 12):
        l = lam_nm(2, n); ax.plot([l, l], [0, 1], color=cols.get(n, "#B070FF"), lw=2 if n < 7 else 0.8)
        if n < 7: ax.text(l, 1.08, f"{l:.0f} nm\n(n={n}→2)", ha="center", fontsize=7.5)
    ax.axvline(lam_nm(2, 1e9), color="white", ls=":", lw=0.8)
    ax.set_xlim(360, 700); ax.set_ylim(0, 1.5); ax.set_yticks([]); ax.set_xlabel("wavelength (nm)", fontsize=9); ax.tick_params(labelsize=8)
    ax.set_title("Balmer series of hydrogen – lines crowd together towards the series limit", fontsize=9)
    fig.tight_layout(); return save(fig, path)


def levels(path):
    fig, ax = plt.subplots(figsize=(10, 5.2))
    E = lambda n: -13.6 / n ** 2
    for n in range(1, 8):
        ax.plot([0, 10], [E(n), E(n)], color=INK, lw=1.2)
        ax.text(10.15, E(n), f"n = {n}", fontsize=8, va="center") if n < 5 else None
    ax.plot([0, 10], [0, 0], color=INK, lw=1, ls="--"); ax.text(10.15, 0.25, "n = ∞ (E = 0)", fontsize=8)
    series = [("Lyman (UV)", 1, 0.8, PURPLE), ("Balmer (visible)", 2, 3.0, BLUE), ("Paschen (IR)", 3, 5.0, RED), ("Brackett (IR)", 4, 6.9, ORANGE), ("Pfund (IR)", 5, 8.6, GREEN)]
    for name, nf, x, c in series:
        for k, ni in enumerate(range(nf + 1, nf + 5)):
            ax.annotate("", xy=(x + k * 0.28, E(nf)), xytext=(x + k * 0.28, E(ni)), arrowprops=dict(arrowstyle="->", color=c, lw=1.4))
        ax.text(x + 0.4, E(nf) - 0.55, name, ha="center", fontsize=8.5, color=c, va="top")
    ax.set_xlim(-0.2, 11.6); ax.set_ylim(-15.5, 1.0); ax.set_ylabel("energy (eV)  E = −13.6/n² eV = −2.18 × 10⁻¹⁸/n² J", fontsize=8.5)
    ax.set_xticks([]); ax.tick_params(labelsize=8)
    for s in ("top", "right", "bottom"): ax.spines[s].set_visible(False)
    ax.set_title("Electronic transitions in the hydrogen atom", fontsize=10)
    fig.tight_layout(); return save(fig, path)


def bohr(path):
    fig, ax = new(9, 4.0)
    cx, cy = 2.0, 2.0
    ax.add_patch(Circle((cx, cy), 0.15, fc=RED, ec=INK)); ax.text(cx, cy - 0.38, "+Ze", ha="center", fontsize=8)
    for n, r in [(1, 0.55), (2, 1.05), (3, 1.7)]:
        ax.add_patch(Circle((cx, cy), r, fc="none", ec=GREY)); ax.text(cx + r * 0.72, cy + r * 0.72, f"n={n}", fontsize=8)
    ax.add_patch(Circle((cx + 1.7, cy), 0.08, fc=BLUE)); ax.add_patch(Circle((cx, cy + 1.05), 0.08, fc=BLUE))
    ax.annotate("", xy=(cx + 0.02, cy + 0.6), xytext=(cx + 0.02, cy + 1.0), arrowprops=dict(arrowstyle="->", color=PURPLE, lw=1.5))
    ax.text(cx + 0.1, cy + 0.8, "hν emitted", fontsize=8, color=PURPLE)
    ax.annotate("", xy=(cx + 1.7, cy + 0.6), xytext=(cx + 1.7, cy), arrowprops=dict(arrowstyle="->", color=GREEN)); ax.text(cx + 1.8, cy + 0.35, "v", fontsize=9, color=GREEN)
    ax.plot([cx, cx + 1.7], [cy, cy], color=INK, lw=0.8, ls="--"); ax.text(cx + 1.0, cy - 0.2, "r", fontsize=9)
    lines = ["1. Electron moves in fixed circular orbits (stationary states)", "   of definite energy; energy constant while in an orbit.",
             "2. Energy absorbed → jumps up; emitted → falls down.", "3. Frequency rule:  ν = ΔE / h = (E₂ − E₁) / h",
             "4. Angular momentum quantised:  mvr = n h / 2π", "Results:  rₙ = 52.9 n²/Z pm;  Eₙ = −2.18 × 10⁻¹⁸ Z²/n² J"]
    for i, t in enumerate(lines): ax.text(4.2, 3.6 - i * 0.55, t, fontsize=9, va="center", weight="bold" if i == 5 else "normal")
    ax.set_xlim(0, 9.4); ax.set_ylim(0.1, 3.9); return save(fig, path)


def sorb(path):
    fig, axs = plt.subplots(1, 4, figsize=(10, 2.8))
    rng = np.random.default_rng(1)
    def cloud(ax, dens, R, title):
        ax.set_aspect("equal"); ax.axis("off")
        r = np.linspace(0, R, 3000); w = dens(r) * r ** 2; w /= w.sum()
        rr = rng.choice(r, 6000, p=w); th = rng.uniform(0, 2 * np.pi, 6000)
        ax.scatter(rr * np.cos(th), rr * np.sin(th), s=0.4, color=BLUE, alpha=0.6); ax.plot(0, 0, "o", color=RED, ms=3)
        ax.set_xlim(-R, R); ax.set_ylim(-R, R); ax.set_title(title, fontsize=9)
    cloud(axs[0], lambda r: np.exp(-2 * r), 4, "1s probability density")
    cloud(axs[1], lambda r: (2 - r) ** 2 * np.exp(-r), 10, "2s (spherical node)")
    for ax, (rad, t) in zip(axs[2:], [(1.0, "1s boundary surface"), (1.6, "2s boundary surface")]):
        ax.set_aspect("equal"); ax.axis("off"); ax.add_patch(Circle((0, 0), rad, fc="#BDD7EE", ec=BLUE, lw=1.5))
        ax.plot(0, 0, "o", color=RED, ms=3); ax.set_xlim(-1.8, 1.8); ax.set_ylim(-1.8, 1.8); ax.set_title(t, fontsize=9)
    fig.text(0.5, 0.02, "s orbitals are spherical; size increases with n; boundary surface encloses ~90 % probability", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def lobe(ax, ang, L=1.0, W=0.42, c="#BDD7EE", ec=BLUE, sign=None):
    t = np.linspace(0, np.pi, 100)
    r = L * np.sin(t) ** 1  # figure-of-eight lobe
    x, y = r * np.cos(t - np.pi / 2) * 0, None
    th = np.linspace(-np.pi / 2, np.pi / 2, 200); rr = L * np.cos(th) ** 2
    px, py = rr * np.cos(th), rr * np.sin(th) * W / 0.5
    a = np.radians(ang); X = px * np.cos(a) - py * np.sin(a); Yy = px * np.sin(a) + py * np.cos(a)
    ax.fill(X, Yy, color=c, ec=ec, lw=1.2)


def axes(ax, labels=("x", "y"), z=None):
    ax.annotate("", xy=(1.35, 0), xytext=(-1.35, 0), arrowprops=dict(arrowstyle="->", color=GREY, lw=0.8))
    ax.annotate("", xy=(0, 1.35), xytext=(0, -1.35), arrowprops=dict(arrowstyle="->", color=GREY, lw=0.8))
    ax.text(1.38, -0.05, labels[0], fontsize=8, va="center"); ax.text(0.05, 1.38, labels[1], fontsize=8)


def porb(path):
    fig, axs = plt.subplots(1, 3, figsize=(9, 3.0))
    for ax, (lab_, ang, ls) in zip(axs, [("2pₓ", 0, ("x", "y")), ("2p_y", 90, ("x", "y")), ("2p_z", 90, ("x", "z"))]):
        ax.set_aspect("equal"); ax.axis("off"); axes(ax, ls)
        lobe(ax, ang, c="#BDD7EE"); lobe(ax, ang + 180, c="#F8CBAD", ec=RED); ax.plot(0, 0, "o", color=INK, ms=3)
        ax.set_xlim(-1.5, 1.6); ax.set_ylim(-1.5, 1.6); ax.set_title(lab_.replace("_y", "y").replace("_z", "z").replace("ₓ", "x"), fontsize=10)
    fig.text(0.5, 0.02, "dumb-bell: two lobes on either side of a nodal plane through the nucleus; same size & energy, different orientation",
             ha="center", fontsize=8.3, style="italic")
    return save(fig, path)


def dorb(path):
    fig, axs = plt.subplots(1, 5, figsize=(10, 2.6))
    specs = [("d_xy", [45, 135, 225, 315], ("x", "y")), ("d_yz", [45, 135, 225, 315], ("y", "z")), ("d_xz", [45, 135, 225, 315], ("x", "z")),
             ("d_x²−y²", [0, 90, 180, 270], ("x", "y")), ("d_z²", None, ("x", "z"))]
    for ax, (t, angs, ls) in zip(axs, specs):
        ax.set_aspect("equal"); ax.axis("off"); axes(ax, ls)
        if angs:
            for k, a in enumerate(angs): lobe(ax, a, L=1.0, W=0.32, c="#BDD7EE" if k % 2 == 0 else "#F8CBAD", ec=BLUE if k % 2 == 0 else RED)
        else:
            lobe(ax, 90, L=1.1, W=0.36); lobe(ax, 270, L=1.1, W=0.36)
            ax.add_patch(Ellipse((0, 0), 1.1, 0.32, fc="#F8CBAD", ec=RED, lw=1.2))
        ax.set_xlim(-1.5, 1.6); ax.set_ylim(-1.5, 1.6); ax.set_title(t.replace("_", " "), fontsize=9.5)
    fig.text(0.5, 0.02, "five 3d orbitals – different shapes/orientations but equal energy (degenerate) in a free atom", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def aufbau(path):
    fig, ax = new(7, 5.0)
    rows = [["1s"], ["2s", "2p"], ["3s", "3p", "3d"], ["4s", "4p", "4d", "4f"], ["5s", "5p", "5d", "5f"], ["6s", "6p", "6d"], ["7s", "7p"]]
    for i, row in enumerate(rows):
        for j, s in enumerate(row):
            ax.add_patch(Circle((j * 1.2, -i * 0.75), 0.3, fc=[B, G, Y, P][j], ec=INK)); ax.text(j * 1.2, -i * 0.75, s, ha="center", va="center", fontsize=9.5, weight="bold")
    order = ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s", "4d", "5p", "6s", "4f", "5d", "6p", "7s"]
    for k in range(1, 9):
        pts = [(l * 1.2, -(k - l - 1) * 0.75) for l in range(4) if 1 <= k - l <= 7 and l < len(rows[k - l - 1])]
        if len(pts) < 2: continue
        top, bot = max(pts, key=lambda p: p[0]), min(pts, key=lambda p: p[0])
        d = np.array(bot) - np.array(top); d /= np.hypot(*d)
        ax.annotate("", xy=tuple(np.array(bot) + 0.45 * d), xytext=tuple(np.array(top) - 0.45 * d),
                    arrowprops=dict(arrowstyle="->", color=RED, lw=1.1, alpha=0.8))
    ax.text(4.0, -1.2, "Order of filling\n(n + l) rule:", fontsize=9.5, weight="bold", va="top")
    ax.text(4.0, -1.85, "\n".join([" < ".join(order[i:i + 4]) for i in range(0, 16, 4)]), fontsize=9, va="top")
    ax.text(4.0, -3.6, "lower (n + l) fills first;\nequal (n + l) → lower n first", fontsize=9, va="top", color=RED)
    ax.set_xlim(-0.5, 7.5); ax.set_ylim(-5.0, 0.5); return save(fig, path)


def hund(path):
    fig, ax = new(10, 3.4)
    def boxes(x, y, elec, lab_):
        for k, e in enumerate(elec):
            ax.add_patch(Rectangle((x + k * 0.5, y), 0.5, 0.5, fc="white", ec=INK))
            t = {"u": "↑", "d": "↓", "ud": "↑↓", "": ""}[e]
            ax.text(x + k * 0.5 + 0.25, y + 0.25, t, ha="center", va="center", fontsize=12, color=BLUE)
        ax.text(x + len(elec) * 0.25, y - 0.2, lab_, ha="center", va="top", fontsize=8.5)
    ax.text(0, 2.9, "Filling 4 electrons in p (oxygen 2p⁴):", fontsize=9.5, weight="bold")
    boxes(0.2, 1.9, ["ud", "u", "u"], "correct – 2 unpaired (Hund)"); boxes(2.8, 1.9, ["ud", "ud", ""], "wrong – pairing before\neach box singly filled")
    ax.text(5.6, 2.9, "Extra stability of half/fully filled d:", fontsize=9.5, weight="bold")
    ax.text(5.6, 2.25, "Cr (24): [Ar]", fontsize=9, va="center"); boxes(6.7, 2.0, ["u"], "4s¹"); boxes(7.4, 2.0, ["u"] * 5, "3d⁵")
    ax.text(5.6, 0.95, "Cu (29): [Ar]", fontsize=9, va="center"); boxes(6.7, 0.7, ["u"], "4s¹"); boxes(7.4, 0.7, ["ud"] * 5, "3d¹⁰")
    ax.text(0, 0.95, "Pauli: one box holds max 2 electrons, opposite spins ↑↓", fontsize=9)
    ax.text(0, 0.45, "He 1s²: (1, 0, 0, +½) and (1, 0, 0, −½)", fontsize=9)
    ax.set_xlim(-0.1, 10.1); ax.set_ylim(0.1, 3.2); return save(fig, path)


ALL = dict(crt=crt, rutherford=rutherford, neutron=neutron, wave=wave, spectrum_em=spectrum_em, hlines=hlines, levels=levels, bohr=bohr,
           sorb=sorb, porb=porb, dorb=dorb, aufbau=aufbau, hund=hund)
if __name__ == "__main__":
    d = sys.argv[1]
    for k, f in ALL.items(): print(f(os.path.join(d, k + ".png")))
