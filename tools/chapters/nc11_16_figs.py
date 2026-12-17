"""Diagrams for Notes – Chemistry XI, Ch 16 Chemistry in Everyday Life."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box, arr, INK
from matplotlib.patches import Circle, Polygon
import numpy as np
RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def fats(path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 3.4))
    for a in axs: a.axis("off"); a.set_xlim(0, 10); a.set_ylim(-0.8, 5)
    a = axs[0]; a.set_title("a. Saturated fat – chains pack closely\n(strong van der Waals forces, solid)", fontsize=9)
    xs = np.arange(0.5, 9.6, 0.8)
    for k in range(3):
        y = 4.0 - k * 1.2; ys = y + 0.25 * (np.arange(len(xs)) % 2)
        a.plot(xs, ys, color=BLUE, lw=2.2); a.plot([0.5], [ys[0]], "o", color=RED, ms=5)
    a = axs[1]; a.set_title("b. Unsaturated fat – cis C=C 'kinks' prevent close packing\n(weak forces, lower m.p., liquid)", fontsize=9)
    for k, off in enumerate((4.1, 2.4, 0.7)):
        sh = np.where((xs > 3.0) & (xs < 5.6), 0.0, 0.0); kink = 0.85 * ((xs >= 3.3) & (xs <= 5.0))
        ys = off + 0.25 * (np.arange(len(xs)) % 2) - kink * 0.8
        a.plot(xs, ys, color=GREEN, lw=2.2); a.plot([0.5], [ys[0]], "o", color=RED, ms=5)
        a.text(4.15, off - 1.05, "C=C", fontsize=7, color=ORANGE, ha="center")
    fig.tight_layout(); return save(fig, path)


def micelle(path):
    fig, ax = plt.subplots(figsize=(6.2, 5)); ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-3.2, 3.2); ax.set_ylim(-3.2, 3.2)
    ax.add_patch(Circle((0, 0), 1.0, fc="#FFE699", ec=INK)); ax.text(0, 0, "greasy\ndirt", ha="center", va="center", fontsize=10)
    for ang in np.arange(0, 360, 30):
        c, s = np.cos(np.radians(ang)), np.sin(np.radians(ang))
        ax.plot([1.0 * c, 2.0 * c], [1.0 * s, 2.0 * s], color=BLUE, lw=2)
        ax.add_patch(Circle((2.15 * c, 2.15 * s), 0.17, fc=RED, ec=INK))
    ax.text(0, -3.05, "polar heads (red, hydrophilic) face water;  non-polar tails (blue, hydrophobic) dissolve in the dirt", ha="center", fontsize=8)
    ax.set_title("Soap micelle around a grease drop", fontsize=10); return save(fig, path)


def hexa(a, cx, cy, r=0.5, rot=90):
    p = [(cx + r * np.cos(np.radians(rot + 60 * k)), cy + r * np.sin(np.radians(rot + 60 * k))) for k in range(6)]
    a.add_patch(Polygon(p, fc="none", ec=INK, lw=1.8)); a.add_patch(Circle((cx, cy), r * 0.55, fc="none", ec=INK, lw=1)); return p


def structures(path):
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.4))
    for a in axs: a.set_aspect("equal"); a.axis("off"); a.set_xlim(-2.4, 2.4); a.set_ylim(-2.1, 2.1)
    def sub(a, p, k, t, L=0.6, ha="center"):
        ang = np.radians(90 + 60 * k); dx, dy = np.cos(ang), np.sin(ang); x, y = p[k]
        a.plot([x, x + L * dx], [y, y + L * dy], color=INK, lw=1.8)
        a.text(x + (L + 0.05) * dx + (0.0 if ha == "center" else (0.05 if ha == "left" else -0.05)), y + (L + 0.12) * dy, t, ha=ha, va="center", fontsize=9)
    a = axs[0]; p = hexa(a, 0, -0.1, 0.6); sub(a, p, 0, "COOH"); sub(a, p, 1, "O–CO–CH₃", ha="right"); a.text(0, -1.7, "Aspirin\n(acetylsalicylic acid)", ha="center", fontsize=9, weight="bold")
    a = axs[1]; p = hexa(a, 0, -0.1, 0.6); sub(a, p, 0, "COOH"); sub(a, p, 1, "OH", ha="right"); a.text(0, -1.7, "Salicylic acid\n(2-hydroxybenzoic acid)", ha="center", fontsize=9, weight="bold")
    a = axs[2]; p = hexa(a, 0, 0, 0.6); sub(a, p, 0, "OH"); sub(a, p, 3, "NH–CO–CH₃"); a.text(0, -1.95, "Paracetamol (a phenol)", ha="center", fontsize=9, weight="bold")
    a = axs[3]; p = hexa(a, 0, 0, 0.6); sub(a, p, 0, "OH"); sub(a, p, 2, "CH₃", ha="left"); sub(a, p, 4, "CH₃", ha="right"); sub(a, p, 3, "Cl"); a.text(0, -1.95, "Chloroxylenol (in Dettol)", ha="center", fontsize=9, weight="bold")
    fig.tight_layout(); return save(fig, path)


def drugs(path):
    fig, ax = plt.subplots(figsize=(10, 3.7)); ax.axis("off"); ax.set_xlim(-0.4, 10.6); ax.set_ylim(0, 3.8)
    def b(x, y, w, s, fc): ax.add_patch(plt.Rectangle((x - w / 2, y - 0.3), w, 0.6, fc=fc, ec=INK, lw=1.2)); ax.text(x, y, s, ha="center", va="center", fontsize=8)
    def l(x1, y1, x2, y2): ax.plot([x1, x2], [y1 - 0.3, y2 + 0.3], color=INK, lw=1)
    b(5.1, 3.45, 3.6, "Drug (interacts with biomolecules)", "#DDEBF7")
    for x, s in ((1.2, "Analgesics &\nantipyretics"), (5.6, "Antimicrobials"), (9.0, "Traditional medicinal\nplants")): b(x, 2.35, 2.6, s, "#E2EFDA"); l(5.1, 3.45, x, 2.35)
    for x, s in ((0.4, "aspirin"), (2.0, "paracetamol")): b(x, 1.25, 1.4, s, "#FFF2CC"); l(1.2, 2.35, x, 1.25)
    for x, s in ((4.0, "Antiseptics\n(living tissue)"), (5.6, "Disinfectants\n(non-living)"), (7.2, "Antibiotics")): b(x, 1.25, 1.3, s, "#FFF2CC"); l(5.6, 2.35, x, 1.25)
    ax.text(4.0, 0.55, "iodine, boric acid,\ndettol, TCP", ha="center", fontsize=7, color=GREY); ax.text(5.6, 0.55, "phenol (higher conc.),\nfloor cleaners", ha="center", fontsize=7, color=GREY); ax.text(7.2, 0.55, "penicillin, salvarsan,\nchloramphenicol, sulpha", ha="center", fontsize=7, color=GREY)
    ax.text(9.0, 1.25, "turmeric, clove,\ncinnamon, amla …", ha="center", fontsize=8, color=GREY)
    return save(fig, path)


def sapon(path):
    fig, ax = plt.subplots(figsize=(10, 2.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 2.6)
    box(ax, 0.1, 0.9, 3.0, 1.1, "Oil / fat\n(triglyceride)\n+ 3 NaOH", "#FFF2CC", 10)
    arr(ax, (3.2, 1.45), (4.6, 1.45), lw=2); ax.text(3.9, 1.7, "saponification\n(alkaline hydrolysis)", ha="center", fontsize=8)
    box(ax, 4.7, 1.45, 2.4, 0.9, "Glycerol (glycerin)\nC₃H₅(OH)₃", "#E2EFDA", 9.5); box(ax, 4.7, 0.2, 2.4, 0.9, "Soap: 3 RCOO⁻Na⁺", "#DDEBF7", 9.5)
    arr(ax, (3.2, 1.35), (4.6, 0.75), lw=1.4)
    ax.text(8.5, 1.3, "NaOH → hard soap (laundry)\nKOH → soft soap (toilet)", ha="center", fontsize=8.5, color=GREY)
    return save(fig, path)


ALL = dict(fats=fats, micelle=micelle, structures=structures, drugs=drugs, sapon=sapon)
if __name__ == "__main__":
    for k, f in ALL.items(): print(f(os.path.join(sys.argv[1], k + ".png")))
