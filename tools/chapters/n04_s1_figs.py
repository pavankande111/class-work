"""Diagrams for Notes – Std 10 Science 1, Ch 4 Effects of Electric Current."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Rectangle, Polygon, Ellipse, Arc, FancyBboxPatch, Wedge
import numpy as np

RED, BLUE, GREEN = "#C00000", "#2F75B5", "#548235"


def cell(ax, x, y, vertical=False, n=1):
    """Cell symbol centred at (x, y): long thin (+) and short thick (-) plates."""
    for k in range(n):
        dx = k * 0.5
        if vertical:
            ax.plot([x - 0.35, x + 0.35], [y + dx, y + dx], color=INK, lw=1.4); ax.plot([x - 0.18, x + 0.18], [y + dx + 0.18, y + dx + 0.18], color=INK, lw=3)
        else:
            ax.plot([x + dx, x + dx], [y - 0.4, y + 0.4], color=INK, lw=1.4); ax.plot([x + dx + 0.18, x + dx + 0.18], [y - 0.2, y + 0.2], color=INK, lw=3)


def meter(ax, x, y, s, r=0.38):
    ax.add_patch(Circle((x, y), r, fc="white", ec=INK, lw=1.3, zorder=3)); ax.text(x, y, s, ha="center", va="center", fontsize=10, fontweight="bold", zorder=4)


def resistor(ax, x0, x1, y, h=0.22):
    n = 6; xs = np.linspace(x0, x1, 2 * n + 1); ys = [y] + [y + (h if i % 2 else -h) for i in range(1, 2 * n)] + [y]
    ax.plot(xs, ys, color=INK, lw=1.4)


def circuit(path):
    fig, ax = plt.subplots(figsize=(5.4, 3.2)); ax.set_xlim(0, 10); ax.set_ylim(-0.6, 6); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([1, 1, 4.3], [1, 4.5, 4.5], color=INK, lw=1.4); ax.plot([5.7, 9, 9, 6.2], [4.5, 4.5, 1, 1], color=INK, lw=1.4)
    ax.plot([1, 3.6], [1, 1], color=INK, lw=1.4); ax.plot([4.4, 5.2], [1, 1], color=INK, lw=1.4)
    resistor(ax, 4.3, 5.7, 4.5); ax.text(5.0, 4.95, "R", ha="center", fontsize=11, fontweight="bold")
    ax.text(4.1, 4.85, "A", fontsize=10, color=RED, fontweight="bold"); ax.text(5.75, 4.85, "B", fontsize=10, color=RED, fontweight="bold")
    ax.plot([4.3, 4.3, 4.6], [4.5, 2.9, 2.9], color=INK, lw=1); ax.plot([5.4, 5.7, 5.7], [2.9, 2.9, 4.5], color=INK, lw=1); meter(ax, 5.0, 2.9, "V")
    meter(ax, 1, 2.75, "A")
    cell(ax, 3.7, 1); ax.text(3.6, 1.55, "+", fontsize=11); ax.text(3.95, 1.55, "–", fontsize=11)
    ax.add_patch(Circle((5.4, 1), 0.08, fc=INK)); ax.add_patch(Circle((6.2, 1), 0.08, fc=INK)); ax.plot([5.2, 5.4], [1, 1], color=INK, lw=1.4)
    ax.plot([5.4, 6.1], [1, 1.35], color=INK, lw=1.4); ax.text(5.8, 0.45, "key", ha="center", fontsize=9)
    arr(ax, (2.2, 4.5), (3.0, 4.5), c=RED, lw=1.4); ax.text(2.6, 4.75, "I", color=RED, fontsize=11, fontweight="bold", ha="center")
    ax.text(5.0, -0.45, r"V$_{AB}$ = potential difference across R;  I = current", ha="center", fontsize=9, style="italic")
    return save(fig, path)


def bulb(path):
    fig, ax = plt.subplots(figsize=(4.6, 4.4)); ax.set_xlim(-4.6, 5.0); ax.set_ylim(-4.6, 4.2); ax.set_aspect("equal"); ax.axis("off")
    t = np.linspace(-0.25 * np.pi, 1.25 * np.pi, 200)
    xs = 2.4 * np.cos(t); ys = 1.1 + 2.4 * np.sin(t)
    ax.fill(np.r_[xs, [-1.0, 1.0]], np.r_[ys, [-2.2, -2.2]], fc="#F2F7FC", ec="none")
    ax.plot(xs, ys, color=INK, lw=1.5); ax.plot([xs[0], 1.0, 1.0], [ys[0], -1.6, -2.2], color=INK, lw=1.5); ax.plot([xs[-1], -1.0, -1.0], [ys[-1], -1.6, -2.2], color=INK, lw=1.5)
    # screw cap
    ax.add_patch(Rectangle((-1.0, -3.6), 2.0, 1.4, fc="#BFBFBF", ec=INK, lw=1.2))
    for k in range(4): ax.plot([-1.0, 1.0], [-2.35 - 0.3 * k, -2.5 - 0.3 * k], color="#7F7F7F", lw=1)
    ax.add_patch(Polygon([[-0.5, -3.6], [0.5, -3.6], [0.25, -4.0], [-0.25, -4.0]], fc="#404040", ec=INK))
    # glass support & lead wires
    ax.add_patch(Polygon([[-0.35, -2.0], [0.35, -2.0], [0.12, 0.3], [-0.12, 0.3]], fc="#DDEBF7", ec="#7F7F7F", lw=0.8))
    ax.plot([-0.2, -1.2, -1.2], [-2.6, -0.5, 1.1], color="#7F7F7F", lw=1.1); ax.plot([0.2, 1.2, 1.2], [-2.6, -0.5, 1.1], color="#7F7F7F", lw=1.1)
    # coiled filament
    xf = np.linspace(-1.2, 1.2, 400); yf = 1.1 + 0.18 * np.sin(xf * 40) + 0.35 * np.sin(np.pi * (xf + 1.2) / 2.4)
    ax.plot(xf, yf, color="#C55A11", lw=1.2)
    for a in (-0.6, 0.0, 0.6): ax.plot([0, a], [0.3, 1.1 + 0.35 * np.sin(np.pi * (a + 1.2) / 2.4)], color="#7F7F7F", lw=0.7)
    lab = [((1.5, 1.6), (3.0, 2.8), "tungsten filament\n(coiled coil, ~3400 °C)"), ((2.0, 2.4), (3.0, 3.8), "glass bulb"),
           ((-0.9, 2.2), (-4.4, 3.0), "vacuum / nitrogen\n(inert gas)"), ((0.1, -1.2), (-4.4, -1.0), "glass support"),
           ((-1.2, -0.3), (-4.4, 0.6), "lead wires"), ((1.0, -3.0), (2.4, -3.4), "screw cap"), ((0.3, -3.85), (2.4, -4.3), "contact")]
    for p, q, s in lab:
        ax.plot([p[0], q[0]], [p[1], q[1]], color="#7F7F7F", lw=0.7); ax.text(q[0] + (0.05 if q[0] > 0 else -0.05), q[1], s, fontsize=8.5, ha="left" if q[0] > 0 else "right", va="center")
    return save(fig, path)


def straight(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.3), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax = axs[0]; ax.set_xlim(-4.5, 4.5); ax.set_ylim(-3.6, 4.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Polygon([[-4, -1.2], [2.2, -1.2], [4.2, 1.2], [-2, 1.2]], fc="#F2E6D0", ec=INK, lw=1))
    ax.plot([0, 0], [-3.4, -0.05], color="#C55A11", lw=3); ax.plot([0, 0], [0.05, 4.4], color="#C55A11", lw=3, zorder=5)
    for r in (0.55, 1.15, 1.9, 2.8):
        ax.add_patch(Ellipse((0, 0), 2 * r, 0.75 * r, fc="none", ec=BLUE, lw=1.2 if r < 1.5 else 0.8, zorder=4))
        ax.annotate("", xy=(-0.05, -0.375 * r), xytext=(0.12, -0.375 * r), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1), zorder=6)
    arr(ax, (0.45, 3.0), (0.45, 4.2), c=RED, lw=1.8); ax.text(0.65, 3.6, "current I", color=RED, fontsize=9)
    ax.text(-4.3, 3.5, "concentric circles,\nlarger & rarer\naway from wire", fontsize=8.5, color=BLUE)
    ax.text(0, -3.6, "card board", ha="center", fontsize=8.5); ax.text(2.4, -1.65, "magnetic lines of force", fontsize=8.5, color=BLUE, ha="center")
    ax.set_title("(a) Field around a straight conductor", fontsize=9.5)
    ax = axs[1]; ax.set_xlim(-3, 3); ax.set_ylim(-3.6, 4.6); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([0, 0], [-3.2, 4.2], color="#C55A11", lw=3); arr(ax, (0, 3.0), (0, 4.4), c=RED, lw=2.2)
    ax.text(0.3, 3.9, "thumb =\ncurrent", fontsize=8.5, color=RED)
    for y0 in (-1.0, 1.0):
        th = np.linspace(0.15 * np.pi, 1.85 * np.pi, 80)
        ax.plot(1.3 * np.cos(th + np.pi / 2), y0 + 0.45 * np.sin(th + np.pi / 2), color=BLUE, lw=2)
        ax.annotate("", xy=(0.25, y0 - 0.44), xytext=(-0.25, y0 - 0.44), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2))
    ax.text(0, -2.4, "curled fingers = direction of\nmagnetic lines of force", ha="center", fontsize=8.5, color=BLUE)
    ax.text(0, -3.4, "(anticlockwise seen from above\nwhen current flows upward)", ha="center", fontsize=7.5)
    ax.set_title("(b) Right hand thumb rule", fontsize=9.5)
    fig.tight_layout()
    return save(fig, path)


def loop(path):
    fig, ax = plt.subplots(figsize=(5.4, 4.2)); ax.set_xlim(-5, 5); ax.set_ylim(-4.4, 3.6); ax.set_aspect("equal"); ax.axis("off")
    ax.add_patch(Ellipse((0, 0), 5.0, 5.6, fc="none", ec="#C55A11", lw=3))
    ax.text(0, 3.05, "conductor loop (current I)", ha="center", fontsize=9)
    for cx, sgn in ((-2.5, 1), (2.5, -1)):
        for r in (0.35, 0.7, 1.1):
            ax.add_patch(Circle((cx, 0), r, fc="none", ec=BLUE, lw=1))
    ax.add_patch(Circle((-2.5, 0), 0.15, fc="white", ec=INK)); ax.plot([-2.5], [0], "o", ms=2.5, color=INK)
    ax.text(-2.5, 0, "×", ha="center", va="center", fontsize=1)
    ax.add_patch(Circle((2.5, 0), 0.15, fc="white", ec=INK)); ax.plot([2.42, 2.58], [-0.08, 0.08], color=INK, lw=1); ax.plot([2.42, 2.58], [0.08, -0.08], color=INK, lw=1)
    ax.text(-2.5, -1.45, "P (current out)", ha="center", fontsize=8.5); ax.text(2.5, -1.45, "Q (current in)", ha="center", fontsize=8.5)
    for y in (-0.5, 0, 0.5):
        arr(ax, (-1.2, y), (1.2, y), c=BLUE, lw=1.4)
    ax.text(0, 0.85, "nearly straight, parallel\nlines at the centre", ha="center", fontsize=8.5, color=BLUE)
    ax.text(0, -3.6, "Field at centre: all parts of the loop add in the same direction;\nn turns → n times the field", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def solenoid(path):
    fig, ax = plt.subplots(figsize=(6.4, 3.6)); ax.set_xlim(-6.5, 6.5); ax.set_ylim(-3.8, 3.3); ax.set_aspect("equal"); ax.axis("off")
    for k in range(10):
        x = -2.7 + k * 0.6
        ax.add_patch(Ellipse((x, 0), 0.5, 2.2, fc="none", ec="#C55A11", lw=1.6))
    ax.plot([-2.7, -3.6, -3.6], [-1.1, -1.1, -2.9], color="#C55A11", lw=1.6); ax.plot([2.7, 3.6, 3.6], [-1.1, -1.1, -2.9], color="#C55A11", lw=1.6)
    ax.plot([-3.6, -0.6], [-2.9, -2.9], color=INK, lw=1.2); ax.plot([0.6, 3.6], [-2.9, -2.9], color=INK, lw=1.2)
    ax.plot([-0.6, -0.6], [-3.25, -2.55], color=INK, lw=1.4); ax.plot([-0.35, -0.35], [-3.1, -2.7], color=INK, lw=3); ax.plot([-0.35, 0.6], [-2.9, -2.9], color=INK, lw=1.2)
    for y in (-0.6, 0, 0.6): arr(ax, (-3.0, y), (3.0, y), c=BLUE, lw=1.1, ms=10)
    for w, h in ((8.4, 3.4), (10.0, 4.4)):
        ax.add_patch(Ellipse((0, 0), w, h, fc="none", ec=BLUE, lw=0.9))
        arr(ax, (0.25, h / 2), (-0.25, h / 2), c=BLUE, lw=1, ms=10); arr(ax, (0.25, -h / 2), (-0.25, -h / 2), c=BLUE, lw=1, ms=10)
    ax.text(-3.5, 0, "S", fontsize=16, fontweight="bold", ha="center", va="center", color=GREEN)
    ax.text(3.5, 0, "N", fontsize=16, fontweight="bold", ha="center", va="center", color=RED)
    ax.text(0, -3.65, "inside: parallel lines → uniform field;  pattern same as a bar magnet", ha="center", fontsize=8.5, style="italic")
    return save(fig, path)


def force(path):
    fig, ax = plt.subplots(figsize=(6.2, 3.0)); ax.set_xlim(0, 12.4); ax.set_ylim(-0.4, 6); ax.set_aspect("equal"); ax.axis("off")
    # horseshoe magnet (top view schematic)
    ax.add_patch(Rectangle((0.6, 1.0), 1.4, 3.4, fc=RED, ec=INK)); ax.text(1.3, 2.7, "N", color="white", fontsize=14, fontweight="bold", ha="center", va="center")
    ax.add_patch(Rectangle((4.4, 1.0), 1.4, 3.4, fc=BLUE, ec=INK)); ax.text(5.1, 2.7, "S", color="white", fontsize=14, fontweight="bold", ha="center", va="center")
    for y in (1.6, 2.7, 3.8): arr(ax, (2.1, y), (4.3, y), c="#7F7F7F", lw=1, ms=10)
    ax.text(3.2, 4.65, "field H (N → S)", ha="center", fontsize=8.5)
    for x, lab, c in ((3.2, "A", INK), (2.5, "B", GREEN), (3.9, "C", RED)):
        ax.add_patch(Circle((x, 0.45), 0.22, fc="white", ec=c, lw=1.6)); ax.text(x, 0.45, lab, ha="center", va="center", fontsize=8, color=c, fontweight="bold")
    ax.text(3.2, -0.25, "wire positions (seen from above)", ha="center", fontsize=8)
    ax.text(0.6, 5.3, "A: no current;  C: current top → bottom;  B: current reversed", fontsize=8.5)
    # schematic: 3 perpendicular arrows
    o = (9.4, 1.6)
    arr(ax, o, (11.8, 1.6), c="#7F7F7F", lw=2); ax.text(11.9, 1.6, "field", fontsize=9, va="center")
    arr(ax, o, (9.4, 4.4), c=GREEN, lw=2); ax.text(9.5, 4.6, "force (motion)", fontsize=9, color=GREEN)
    ax.add_patch(Circle(o, 0.3, fc="white", ec=RED, lw=1.8)); ax.plot([o[0] - 0.2, o[0] + 0.2], [o[1] - 0.2, o[1] + 0.2], color=RED, lw=1.5); ax.plot([o[0] - 0.2, o[0] + 0.2], [o[1] + 0.2, o[1] - 0.2], color=RED, lw=1.5)
    ax.text(9.4, 0.85, "current into page (⊗)", ha="center", fontsize=8.5, color=RED)
    ax.text(9.6, 0.25, "force is perpendicular to both", fontsize=8.5, ha="center")
    return save(fig, path)


def fleming(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
    for ax, title, lab in ((axs[0], "Fleming’s LEFT hand rule (motor)", ["Thumb: FORCE / motion", "Fore (index) finger: FIELD", "Middle finger: CURRENT"]),
                           (axs[1], "Fleming’s RIGHT hand rule (generator)", ["Thumb: MOTION of conductor", "Fore (index) finger: FIELD", "Middle finger: INDUCED CURRENT"])):
        ax.set_xlim(-1.5, 5); ax.set_ylim(-1.8, 4); ax.set_aspect("equal"); ax.axis("off")
        o = (0.8, 0.4)
        arr(ax, o, (0.8, 3.4), c=GREEN, lw=2.4); arr(ax, o, (3.8, 0.4), c="#7F7F7F", lw=2.4); arr(ax, o, (-0.9, -1.2), c=RED, lw=2.4)
        ax.text(0.95, 3.5, lab[0], fontsize=8.5, color=GREEN); ax.text(3.0, 0.65, lab[1], fontsize=8.5, color="#404040", ha="center")
        ax.text(-0.4, -1.6, lab[2], fontsize=8.5, color=RED)
        ax.add_patch(Rectangle((0.8, 0.4), 0.3, 0.3, fc="none", ec=INK, lw=0.8))
        ax.set_title(title, fontsize=9.5)
        ax.text(2.6, 2.4, "all three\nmutually\nperpendicular", fontsize=8, style="italic", ha="center")
    fig.tight_layout()
    return save(fig, path)


def _coil_machine(ax, slip):
    """Rectangular coil ABCD between N (left) and S (right) in oblique view; front ends go to rings at the front."""
    def P(x, z):  # z = depth (0 front, 1 back) -> shifted up-right
        return (x + 1.1 * z, 1.4 * z)
    ax.add_patch(Polygon([[-4.6, -1.4], [-3.2, -1.4], [-3.2 + 1.1, 1.4 + 0.2], [-4.6 + 1.1, 1.4 + 0.2]], fc=RED, ec=INK)); ax.text(-3.4, 0.2, "N", fontsize=15, color="white", fontweight="bold", ha="center")
    ax.add_patch(Polygon([[3.0, -1.4], [4.4, -1.4], [4.4 + 1.1, 1.4 + 0.2], [3.0 + 1.1, 1.4 + 0.2]], fc=BLUE, ec=INK)); ax.text(4.3, 0.2, "S", fontsize=15, color="white", fontweight="bold", ha="center")
    A, B, C, D = P(-1.6, 0), P(-1.6, 1), P(1.6, 1), P(1.6, 0)
    ax.plot(*zip(A, B, C, D), color="#C55A11", lw=3)
    for p, s, off in ((A, "A", (-0.35, -0.1)), (B, "B", (-0.3, 0.15)), (C, "C", (0.15, 0.15)), (D, "D", (0.15, -0.1))):
        ax.text(p[0] + off[0], p[1] + off[1], s, fontsize=11, fontweight="bold")
    # axle through centre to the front
    cx = 0.0
    ax.plot([cx, cx], [-0.6, -3.0], color="#7F7F7F", lw=0); ax.plot([P(0, 0.5)[0], 0.0], [P(0, 0.5)[1], -2.2], color="#7F7F7F", lw=2, ls="--")
    ax.plot([A[0], -0.35, -0.35], [A[1], A[1], -1.4], color="#C55A11", lw=1.6); ax.plot([D[0], 0.35, 0.35], [D[1], D[1], -1.4], color="#C55A11", lw=1.6)
    if slip:
        ax.add_patch(Ellipse((0, -1.7), 1.3, 0.5, fc="#FFD966", ec=INK, lw=1.2)); ax.add_patch(Ellipse((0, -2.4), 1.3, 0.5, fc="#FFD966", ec=INK, lw=1.2))
        ax.text(0.8, -1.75, "R$_1$", fontsize=9, ha="left"); ax.text(-0.9, -2.45, "R$_2$", fontsize=9, ha="right")
        br = [(-0.9, -1.7, "B$_1$"), (0.9, -2.4, "B$_2$")]
    else:
        ax.add_patch(Wedge((0, -2.0), 0.65, 95, 265, fc="#FFD966", ec=INK, lw=1.2)); ax.add_patch(Wedge((0, -2.0), 0.65, -85, 85, fc="#FFD966", ec=INK, lw=1.2))
        ax.text(-0.35, -2.05, "X", fontsize=9, ha="center", fontweight="bold"); ax.text(0.35, -2.05, "Y", fontsize=9, ha="center", fontweight="bold")
        br = [(-0.95, -2.0, "E"), (0.95, -2.0, "F")]
    for x, y, s in br:
        ax.add_patch(Rectangle((x - 0.25 if x < 0 else x - 0.05, y - 0.18), 0.3, 0.36, fc="#404040", ec=INK)); ax.text(x + (-0.45 if x < 0 else 0.45), y + 0.3, s, fontsize=9, ha="center")
    return A, B, C, D, br


def motor(path):
    fig, ax = plt.subplots(figsize=(6.2, 4.2)); ax.set_xlim(-5.2, 6.2); ax.set_ylim(-5.0, 3.4); ax.set_aspect("equal"); ax.axis("off")
    A, B, C, D, br = _coil_machine(ax, slip=False)
    (ex, ey, _), (fx, fy, _) = br
    ax.plot([ex - 0.25, -2.0, -2.0, -0.6], [ey, ey, -4.2, -4.2], color=INK, lw=1.3); ax.plot([fx + 0.25, 2.0, 2.0, 0.2], [fy, fy, -4.2, -4.2], color=INK, lw=1.3)
    cell(ax, -0.5, -4.2); ax.text(-0.6, -3.65, "+", fontsize=11, ha="center"); ax.text(-0.25, -3.65, "–", fontsize=11, ha="center"); ax.text(-0.3, -4.85, "battery", ha="center", fontsize=8.5)
    # current arrows A->B, C->D and forces
    m = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); arr(ax, (A[0] + 0.2, A[1] + 0.25), (m[0] + 0.25, m[1] + 0.3), c=RED, lw=1.5, ms=11)
    m2 = ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2); arr(ax, (C[0] - 0.05, C[1] - 0.2), (m2[0] + 0.1, m2[1] - 0.2), c=RED, lw=1.5, ms=11)
    arr(ax, (m[0] - 0.5, m[1]), (m[0] - 0.5, m[1] - 1.5), c=GREEN, lw=2.2); ax.text(m[0] - 1.6, m[1] - 1.7, "force\ndown", fontsize=8.5, color=GREEN)
    arr(ax, (m2[0] + 0.3, m2[1]), (m2[0] + 0.3, m2[1] + 1.5), c=GREEN, lw=2.2); ax.text(m2[0] + 0.45, m2[1] + 1.4, "force up", fontsize=8.5, color=GREEN)
    ax.text(-4.9, 2.9, "split rings X, Y (commutator); carbon brushes E, F", fontsize=8.5)
    ax.text(2.2, -3.2, "coil rotates\nanticlockwise\n(seen from front)", fontsize=8.5, va="center", color=GREEN)
    return save(fig, path)


def generator(path):
    fig, ax = plt.subplots(figsize=(6.2, 4.2)); ax.set_xlim(-5.2, 6.2); ax.set_ylim(-5.0, 3.4); ax.set_aspect("equal"); ax.axis("off")
    A, B, C, D, br = _coil_machine(ax, slip=True)
    (b1x, b1y, _), (b2x, b2y, _) = br
    ax.plot([b1x - 0.25, -2.0, -2.0, -0.4], [b1y, b1y, -4.1, -4.1], color=INK, lw=1.3); ax.plot([b2x + 0.25, 2.0, 2.0, 0.4], [b2y, b2y, -4.1, -4.1], color=INK, lw=1.3)
    meter(ax, 0, -4.1, "G"); ax.text(0, -4.85, "galvanometer", ha="center", fontsize=8.5)
    m = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2); m2 = ((C[0] + D[0]) / 2, (C[1] + D[1]) / 2)
    arr(ax, (m[0] - 0.5, m[1] - 0.6), (m[0] - 0.5, m[1] + 0.9), c=GREEN, lw=2.2); ax.text(-3.0, 2.35, "AB moves up", fontsize=8.5, color=GREEN)
    arr(ax, (m2[0] + 0.35, m2[1] + 0.6), (m2[0] + 0.35, m2[1] - 0.9), c=GREEN, lw=2.2); ax.text(0.9, -0.9, "CD moves down", fontsize=8.5, color=GREEN)
    arr(ax, (A[0] + 0.2, A[1] + 0.25), (m[0] + 0.25, m[1] + 0.3), c=RED, lw=1.5, ms=11); arr(ax, (C[0] - 0.05, C[1] - 0.2), (m2[0] + 0.1, m2[1] - 0.2), c=RED, lw=1.5, ms=11)
    ax.text(-4.9, 2.9, "slip rings R$_1$, R$_2$; carbon brushes B$_1$, B$_2$; axle turned by external machine", fontsize=8.5)
    ax.text(2.2, -3.3, "induced current\nA→B→C→D\n(first half turn)", fontsize=8.5, va="center", color=RED)
    return save(fig, path)


def emi(path):
    fig, ax = plt.subplots(figsize=(6.2, 2.9)); ax.set_xlim(0, 12.4); ax.set_ylim(-0.6, 5.2); ax.set_aspect("equal"); ax.axis("off")
    for k in range(7): ax.add_patch(Ellipse((2.0 + k * 0.45, 2.6), 0.4, 2.0, fc="none", ec="#C55A11", lw=1.6))
    ax.plot([2.0, 2.0, 3.3], [1.6, 0.5, 0.5], color=INK, lw=1.2); ax.plot([4.7, 4.7, 4.1], [1.6, 0.5, 0.5], color=INK, lw=1.2); meter(ax, 3.7, 0.5, "G")
    ax.text(3.35, 3.9, "coil", ha="center", fontsize=9)
    ax.add_patch(Rectangle((6.3, 2.2), 1.3, 0.8, fc=RED, ec=INK)); ax.add_patch(Rectangle((7.6, 2.2), 1.3, 0.8, fc=BLUE, ec=INK))
    ax.text(6.95, 2.6, "N", color="white", fontweight="bold", ha="center", va="center"); ax.text(8.25, 2.6, "S", color="white", fontweight="bold", ha="center", va="center")
    arr(ax, (8.0, 3.5), (6.0, 3.5), c=GREEN, lw=1.8); arr(ax, (6.6, 1.7), (8.6, 1.7), c=GREEN, lw=1.8)
    ax.text(7.3, 3.8, "magnet moved in → deflection", ha="center", fontsize=8.5, color=GREEN); ax.text(7.6, 1.15, "moved out → opposite deflection", ha="center", fontsize=8.5, color=GREEN)
    ax.text(10.6, 2.6, "no motion → no current\nfaster motion → larger\ndeflection", fontsize=8.5, va="center", ha="center")
    ax.text(6.2, -0.45, "Current is induced whenever the magnetic lines of force through the coil change", ha="center", fontsize=8.8, style="italic")
    return save(fig, path)


def acdc(path):
    fig, axs = plt.subplots(1, 2, figsize=(7.2, 2.6))
    t = np.linspace(0, 0.04, 400)
    ax = axs[0]; ax.plot(t * 1000, 2 * np.sin(2 * np.pi * 50 * t), color=BLUE, lw=1.8); ax.axhline(0, color=INK, lw=0.8)
    ax.set_title("Alternating current (AC), 50 Hz", fontsize=9.5); ax.set_xlabel("time (ms)", fontsize=8.5); ax.set_ylabel("current (A)", fontsize=8.5)
    ax.annotate("", xy=(20, -2.6), xytext=(0, -2.6), arrowprops=dict(arrowstyle="<->", color=RED)); ax.text(10, -2.45, "1 cycle = 1/50 s = 20 ms", ha="center", fontsize=8, color=RED, va="bottom")
    ax.set_ylim(-3, 2.6)
    ax = axs[1]; tt = np.linspace(0, 10, 50)
    ax.plot(tt, np.full_like(tt, 1.5), color=GREEN, lw=1.8, label="stable DC"); ax.plot(tt, 0.3 + 0.12 * tt, color=RED, lw=1.5, label="increasing DC"); ax.plot(tt, 2.6 - 0.12 * tt, color="#7F6000", lw=1.5, label="decreasing DC")
    ax.axhline(0, color=INK, lw=0.8); ax.set_ylim(-0.3, 3); ax.legend(fontsize=7.5, frameon=False); ax.set_title("Direct current (DC) – one direction only", fontsize=9.5); ax.set_xlabel("time (s)", fontsize=8.5)
    for a in axs: a.spines[["top", "right"]].set_visible(False); a.tick_params(labelsize=7.5)
    fig.tight_layout()
    return save(fig, path)


ALL = dict(circuit=circuit, bulb=bulb, straight=straight, loop=loop, solenoid=solenoid, force=force, fleming=fleming, motor=motor, emi=emi, acdc=acdc, generator=generator)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
