"""Diagrams for Notes – Std 10 Science 1, Ch 10 Space Missions (orbit radii drawn to scale)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, Arc, FancyBboxPatch
import numpy as np

RED, BLUE, GREEN, GREY = "#C00000", "#2F75B5", "#548235", "#7F7F7F"
R_E = 6400.0


def satellite(ax, x, y, s=0.35, ang=0):
    ax.add_patch(Rectangle((x - s * 0.35, y - s * 0.35), s * 0.7, s * 0.7, fc="#BFBFBF", ec=INK, lw=0.8, zorder=5))
    for d in (-1, 1): ax.add_patch(Rectangle((x + d * s * 0.4 - (s * 1.0 if d < 0 else 0), y - s * 0.18), s * 1.0, s * 0.36, fc="#2F5597", ec=INK, lw=0.6, zorder=5))


def orbit(path):
    fig, ax = plt.subplots(figsize=(5.0, 4.2)); ax.set_xlim(-4.2, 4.6); ax.set_ylim(-3.6, 3.8); ax.set_aspect("equal"); ax.axis("off")
    R, r = 1.6, 3.1
    ax.add_patch(Circle((0, 0), R, fc="#A9D18E", ec=INK, lw=1.3)); ax.add_patch(Circle((0, 0), r, fc="none", ec=BLUE, lw=1.2, ls="--"))
    ax.text(-0.55, -0.75, "Earth\n(mass M)", ha="center", fontsize=9)
    th = math.radians(55); S = (r * math.cos(th), r * math.sin(th)); satellite(ax, *S, s=0.45)
    ax.plot([0, S[0]], [0, S[1]], color=INK, lw=1); ax.plot(0, 0, "o", color=INK, ms=3)
    Rp = (R * math.cos(th), R * math.sin(th)); ax.text(Rp[0] / 2 - 0.35, Rp[1] / 2 + 0.05, "R", fontsize=11, style="italic")
    ax.text((Rp[0] + S[0]) / 2 - 0.35, (Rp[1] + S[1]) / 2 + 0.05, "h", fontsize=11, style="italic")
    t = (-math.sin(th), math.cos(th)); ax.annotate("", xy=(S[0] + 1.3 * t[0], S[1] + 1.3 * t[1]), xytext=S, arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.6))
    ax.text(S[0] + 1.35 * t[0] - 0.35, S[1] + 1.35 * t[1] + 0.12, "v$_c$ (tangential)", fontsize=9, color=RED)
    ax.annotate("", xy=(S[0] * 0.8, S[1] * 0.8), xytext=S, arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.4)); ax.text(S[0] * 0.8 + 0.45, S[1] * 0.8 - 0.45, "F = GMm/r$^2$", fontsize=8.5, color=GREEN)
    ax.text(S[0] + 0.3, S[1] + 0.25, "satellite (m)", fontsize=8.5)
    ax.annotate("", xy=(r * math.cos(math.radians(-40)), r * math.sin(math.radians(-40))), xytext=(0, 0), arrowprops=dict(arrowstyle="<->", lw=0.9, color=BLUE))
    ax.text(1.0, -1.65, "r = R + h", fontsize=10, color=BLUE)
    ax.text(-4.1, 3.4, "satellite’s orbit", fontsize=8.5, color=BLUE)
    return save(fig, path)


def orbits(path):
    fig, ax = plt.subplots(figsize=(6.0, 5.6)); L = 46000; ax.set_xlim(-L, L * 1.05); ax.set_ylim(-L, L); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Circle((0, 0), R_E, fc="#A9D18E", ec=INK, lw=1.2)); ax.text(0, -1500, "Earth", ha="center", fontsize=8.5)
    data = [("LEO (180–2000 km)\nISS, Hubble ≈ 90 min", R_E + 1000, RED), ("MEO circular ≈ 20,200 km\n(GPS)", R_E + 20200, GREEN), ("HEO 35,780 km\ngeosynchronous (24 h)", R_E + 35780, BLUE)]
    for lab, rr, c in data: ax.add_patch(Circle((0, 0), rr, fc="none", ec=c, lw=1.5))
    ax.add_patch(Ellipse((0, 5000), 30000, 48000, fc="none", ec="#7030A0", lw=1.2, ls="--"))
    ax.text(-15500, 25000, "polar elliptical\norbit (MEO)", fontsize=8, color="#7030A0", ha="right")
    ax.annotate(data[0][0], xy=(R_E + 1000, 0), xytext=(14000, -9000), fontsize=8, color=RED, arrowprops=dict(arrowstyle="-", color=RED, lw=0.6))
    ax.annotate(data[1][0], xy=(0.7 * (R_E + 20200), -0.7 * (R_E + 20200)), xytext=(22000, -33000), fontsize=8, color=GREEN, arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.6))
    ax.annotate(data[2][0], xy=(0.62 * (R_E + 35780), 0.78 * (R_E + 35780)), xytext=(23000, 40000), fontsize=8, color=BLUE, arrowprops=dict(arrowstyle="-", color=BLUE, lw=0.6))
    ax.text(-L * 0.98, -L * 0.95, "drawn to scale (radius of Earth = 6400 km)", fontsize=7.5, style="italic")
    return save(fig, path)


def pslv(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 4.2), gridspec_kw={"width_ratios": [1, 1.25]})
    ax = axs[0]; ax.set_xlim(-3.4, 4.2); ax.set_ylim(-0.6, 11.4); ax.set_aspect("equal"); ax.axis("off")
    stages = [(0, 3.0, "#F4B183", "First stage – solid fuel"), (3.0, 2.4, "#9DC3E6", "Second stage – liquid fuel"), (5.4, 1.6, "#F4B183", "Third stage – solid fuel"),
              (7.0, 1.2, "#9DC3E6", "Fourth stage – liquid fuel")]
    w = 1.2
    for y, h, c, lab in stages:
        ax.add_patch(Rectangle((-w / 2, y), w, h, fc=c, ec=INK, lw=1.1)); ax.annotate(lab, xy=(w / 2, y + h / 2), xytext=(1.2, y + h / 2), fontsize=7.5, va="center", arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))
    ax.add_patch(Polygon([[-w / 2, 8.2], [w / 2, 8.2], [w / 2, 9.4], [0, 10.6], [-w / 2, 9.4]], fc="#E7E6E6", ec=INK, lw=1.1)); ax.annotate("place for satellite\n(heat shield)", xy=(w / 2, 9.2), xytext=(1.2, 9.6), fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))
    for d in (-1, 1):
        ax.add_patch(Rectangle((d * (w / 2 + 0.25) - 0.25, 0.3), 0.5, 2.6, fc="#F8CBAD", ec=INK, lw=0.8)); ax.add_patch(Polygon([[d * (w / 2 + 0.25) - 0.25, 2.9], [d * (w / 2 + 0.25) + 0.25, 2.9], [d * (w / 2 + 0.25), 3.4]], fc="#F8CBAD", ec=INK, lw=0.8))
    ax.annotate("strap-on boosters (solid)\n– initial thrust", xy=(-w / 2 - 0.5, 1.5), xytext=(-3.4, 5.2), fontsize=7.5, arrowprops=dict(arrowstyle="-", lw=0.6, color=GREY))
    ax.add_patch(Polygon([[-0.35, 0], [0.35, 0], [0.5, -0.5], [-0.5, -0.5]], fc="#7F7F7F", ec=INK))
    ax.set_title("(a) PSLV (ISRO) – four stages", fontsize=9)
    ax = axs[1]; ax.set_xlim(0, 10); ax.set_ylim(0, 8.4); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Rectangle((1.0, 1.4), 0.9, 3.4, fc="#9DC3E6", ec=INK)); ax.add_patch(Polygon([[1.0, 4.8], [1.9, 4.8], [1.45, 5.6]], fc="white", ec=INK))
    for k in range(6): ax.add_patch(Polygon([[1.1 + 0.12 * k, 1.4], [1.25 + 0.12 * k, 1.4], [1.18 + 0.12 * k, 0.4 + 0.1 * (k % 2)]], fc="#FFC000", ec="#ED7D31", lw=0.5))
    ax.annotate("", xy=(1.45, 7.2), xytext=(1.45, 5.8), arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=2)); ax.text(1.65, 6.6, "thrust (reaction)", fontsize=8, color=GREEN)
    ax.annotate("", xy=(1.45, 0.0), xytext=(1.45, 0.9), arrowprops=dict(arrowstyle="-|>", color=RED, lw=2)); ax.text(1.65, 0.15, "hot gases expelled (action)", fontsize=8, color=RED)
    ax.text(5.6, 7.6, "Multi-stage launch:", fontsize=8.5, fontweight="bold")
    steps = ["stage 1 burns, then empty tank\n+ engine are detached", "stage 2 ignites – lighter vehicle\nmoves faster", "last stage places satellite\nwith critical velocity v$_c$"]
    for i, s in enumerate(steps):
        y = 6.2 - 2.0 * i; ax.add_patch(FancyBboxPatch((4.4, y - 0.6), 5.4, 1.25, boxstyle="round,pad=0.05", fc="#F2F2F2", ec=GREY)); ax.text(7.1, y, s, ha="center", va="center", fontsize=7.8)
        if i < 2: ax.annotate("", xy=(7.1, y - 0.75 - 0.1), xytext=(7.1, y - 0.65), arrowprops=dict(arrowstyle="-|>", lw=1))
    ax.set_title("(b) Newton’s third law and staging", fontsize=9)
    fig.tight_layout()
    return save(fig, path)


def comm(path):
    fig, ax = plt.subplots(figsize=(6.0, 3.0)); ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.set_aspect("equal"); ax.axis("off")
    xs = np.linspace(0, 12, 100); ax.fill_between(xs, 0, 0.9 + 0.25 * np.cos((xs - 6) / 6 * 1.4), color="#A9D18E")
    satellite(ax, 6, 5.0, s=0.7); ax.text(6, 5.55, "communication satellite", ha="center", fontsize=8.5)
    ax.add_patch(Polygon([[1.4, 1.1], [2.4, 1.1], [1.9, 1.9]], fc="#BFBFBF", ec=INK)); ax.add_patch(Arc((1.9, 2.1), 1.0, 0.7, theta1=200, theta2=340, ec=INK, lw=1.5)); ax.text(1.9, 0.55, "earth station", ha="center", fontsize=8)
    ax.plot([10.0, 10.0], [1.1, 2.8], color=INK, lw=2); ax.plot([9.6, 10.4], [2.8, 2.8], color=INK, lw=1.5); ax.text(10.0, 0.55, "mobile tower", ha="center", fontsize=8)
    ax.add_patch(Rectangle((11.0, 1.1), 0.35, 0.65, fc=INK)); ax.text(11.2, 0.2, "phone", ha="center", fontsize=7.5)
    for p, q, c in (((2.0, 2.3), (5.6, 4.7), RED), ((6.4, 4.7), (9.9, 2.9), BLUE), ((10.2, 2.6), (11.1, 1.8), BLUE)):
        ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=c, lw=1.4, ls="--"))
    ax.text(2.7, 3.7, "uplink", fontsize=8, color=RED); ax.text(8.4, 4.0, "downlink", fontsize=8, color=BLUE)
    return save(fig, path)


def geo(path):
    fig, ax = plt.subplots(figsize=(5.0, 2.8)); ax.set_xlim(-5.6, 5.6); ax.set_ylim(-2.6, 2.8); ax.set_aspect("equal"); ax.axis("off")
    for k, (cx, ang) in enumerate(((-3.0, 90), (3.0, 180))):
        ax.add_patch(Circle((cx, 0), 1.0, fc="#A9D18E", ec=INK)); ax.add_patch(Circle((cx, 0), 2.2, fc="none", ec=BLUE, ls="--"))
        a = math.radians(ang); P = (cx + 1.0 * math.cos(a), 1.0 * math.sin(a)); ax.plot(*P, "o", color=RED, ms=5)
        S = (cx + 2.2 * math.cos(a), 2.2 * math.sin(a)); satellite(ax, *S, s=0.4); ax.plot([P[0], S[0]], [P[1], S[1]], color=RED, lw=0.8, ls=":")
        ax.add_patch(Arc((cx, 0), 0.9, 0.9, theta1=200, theta2=320, ec=INK)); ax.annotate("", xy=(cx + 0.45 * math.cos(math.radians(325)), 0.45 * math.sin(math.radians(325))), xytext=(cx + 0.45 * math.cos(math.radians(315)), 0.45 * math.sin(math.radians(315))), arrowprops=dict(arrowstyle="-|>", lw=0.8))
        ax.text(cx, -2.55, "t = 0" if k == 0 else "t = 6 h later", ha="center", fontsize=8.5)
    ax.text(0, 2.55, "satellite stays above the same place (red dot) – period 24 h, orbit above equator", ha="center", fontsize=8)
    return save(fig, path)


ALL = dict(orbit=orbit, orbits=orbits, pslv=pslv, comm=comm, geo=geo)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
