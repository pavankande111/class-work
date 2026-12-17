"""Diagrams for Notes – Chemistry XII, Ch 7 Elements of Groups 16, 17 and 18."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nf import plt, save, box as _box, arr, INK
import numpy as np


def box(ax, x, y, w, h, *a, **k): return _box(ax, x - w / 2, y - h / 2, w, h, *a, **k)


RED, BLUE, GREEN, GREY, ORANGE = "#C00000", "#2F75B5", "#548235", "#7F7F7F", "#C55A11"


def mol(ax, cx, cy, center, ligs, title, sub="", lp=None, dbl=(), cc="#FFF2CC", lc="#DDEBF7", r=0.34):
    """ligs: list of (dx, dy, label). lp: list of (dx, dy) lone-pair positions. dbl: indices of double bonds."""
    for i, (dx, dy, lab) in enumerate(ligs):
        n = np.hypot(dx, dy); ux, uy = -dy / n, dx / n
        offs = (-0.05, 0.05) if i in dbl else (0,)
        for o in offs:
            ax.plot([cx + ux * o, cx + dx + ux * o], [cy + uy * o, cy + dy + uy * o], color=INK, lw=1.6, zorder=1)
        ax.add_patch(plt.Circle((cx + dx, cy + dy), r, fc=lc, ec=INK, lw=1, zorder=2)); ax.text(cx + dx, cy + dy, lab, ha="center", va="center", fontsize=8.5, zorder=3)
    ax.add_patch(plt.Circle((cx, cy), r + 0.06, fc=cc, ec=INK, lw=1.2, zorder=2)); ax.text(cx, cy, center, ha="center", va="center", fontsize=9.5, fontweight="bold", zorder=3)
    for (dx, dy) in (lp or []):
        ax.text(cx + dx, cy + dy, "••", ha="center", va="center", fontsize=9, color=RED, rotation=0 if abs(dx) < abs(dy) else 90, zorder=3)
    ax.text(cx, cy - 1.55, title, ha="center", va="top", fontsize=8.5, fontweight="bold")
    if sub: ax.text(cx, cy - 1.95, sub, ha="center", va="top", fontsize=7.5, color=GREY)


def trends(path):
    fig, axs = plt.subplots(1, 3, figsize=(10.5, 3.3))
    g17 = ["F", "Cl", "Br", "I"]
    a = axs[0]; a.bar(g17, [1680, 1256, 1142, 1008], color=BLUE); a.set_title("Ionisation enthalpy ΔᵢH₁ (kJ/mol)", fontsize=9); a.set_ylim(0, 1900)
    for i, v in enumerate([1680, 1256, 1142, 1008]): a.text(i, v + 30, str(v), ha="center", fontsize=8)
    a = axs[1]; v = [-333, -349, -325, -296]; a.bar(g17, v, color=GREEN); a.set_title("Electron gain enthalpy (kJ/mol)", fontsize=9); a.set_ylim(-400, 0)
    for i, x in enumerate(v): a.text(i, x - 22, str(x), ha="center", fontsize=8)
    a.set_xlabel("Cl most negative; F smaller (repulsion in small 2p)", fontsize=7.5, color=RED)
    a = axs[2]; v = [574, 432, 363, 295]; a.bar(["HF", "HCl", "HBr", "HI"], v, color=ORANGE); a.set_title("H–X bond dissociation enthalpy (kJ/mol)", fontsize=9); a.set_ylim(0, 700)
    for i, x in enumerate(v): a.text(i, x + 10, str(x), ha="center", fontsize=8)
    a.set_xlabel("strength HF > HCl > HBr > HI, so acidity HF < HCl < HBr < HI", fontsize=7.5, color=RED)
    for a in axs: a.spines[["top", "right"]].set_visible(False); a.tick_params(labelsize=8.5)
    fig.tight_layout(); return save(fig, path)


def contact(path):
    fig, ax = plt.subplots(figsize=(10, 3.2)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(0, 3.2)
    items = [(1.1, "S or FeS₂\n+ air (O₂)", "#FFF2CC"), (3.2, "Burner\nS + O₂ → SO₂", "#DDEBF7"), (5.4, "Converter, V₂O₅\n2SO₂ + O₂ ⇌ 2SO₃\n(720 K, 2 bar)", "#E2EFDA"), (7.6, "Absorber: SO₃ in\nconc. H₂SO₄ → oleum\nH₂S₂O₇", "#FCE4D6"), (9.3, "Dilute with\nwater → 98 %\nH₂SO₄", "#EDEDED")]
    for x, s, c in items: box(ax, x, 1.7, 1.75 if x < 9 else 1.2, 1.5, s, c, 8, False)
    for p, q in [(1.98, 2.3), (4.08, 4.52), (6.3, 6.72), (8.5, 8.7)]: arr(ax, (p, 1.7), (q + 0.0, 1.7), INK, 1.6)
    ax.text(5, 0.55, "Contact process: SO₂ → SO₃ is exothermic, reversible, volume decreases → low temperature, high pressure favour SO₃", ha="center", fontsize=8.3, color=RED)
    ax.text(5, 2.95, "Manufacture of sulfuric acid", ha="center", fontsize=10, fontweight="bold")
    fig.tight_layout(); return save(fig, path)


def small(path):
    fig, ax = plt.subplots(figsize=(10, 3.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-1.6, 2.2); ax.set_aspect("equal")
    s = 0.866
    mol(ax, 1.6, 0.4, "O", [(-1.0, -0.62, "O"), (1.0, -0.62, "O")], "Ozone, O₃", "128 pm, ∠117°; resonance hybrid", lp=[(0, 0.55)], dbl=(0,))
    mol(ax, 5.0, 0.4, "S", [(-1.0, -0.62, "O"), (1.0, -0.62, "O")], "Sulfur dioxide, SO₂", "∠119.5°; resonance hybrid", lp=[(0, 0.55)], dbl=(0, 1))
    mol(ax, 8.4, 0.4, "O", [(-0.9, -0.7, "H"), (0.9, -0.7, "H")], "Water, H₂O", "∠104° (H₂S 92°, H₂Se 91°, H₂Te 90°)", lp=[(0, 0.55)])
    fig.tight_layout(); return save(fig, path)


def oxoacids(path):
    fig, ax = plt.subplots(figsize=(10, 4.6)); ax.axis("off"); ax.set_xlim(0, 10); ax.set_ylim(-3.6, 2.4)
    ax.text(5, 2.2, "Oxoacids of chlorine: acid strength increases with oxidation state", ha="center", fontsize=9.5, fontweight="bold")
    names = [("HOCl", "hypochlorous (+1)", 0), ("HOClO", "chlorous (+3)", 1), ("HOClO₂", "chloric (+5)", 2), ("HOClO₃", "perchloric (+7)", 3)]
    pos = [(0.0, 0.9), (0.0, -0.9), (0.9, 0.0)]
    for i, (f, n, k) in enumerate(names):
        x = 2.0 + i * 2.2; y = 0.5
        for j in range(k):
            ox, oy = pos[j]
            ax.plot([x, x + ox], [y, y + oy], color=INK, lw=1.5); ax.plot([x + 0.06, x + 0.06 + ox], [y + 0.0, y + oy], color=INK, lw=1.5)
            ax.add_patch(plt.Circle((x + ox, y + oy), 0.2, fc="#FCE4D6", ec=INK, lw=0.8, zorder=2)); ax.text(x + ox, y + oy, "O", ha="center", va="center", fontsize=8, zorder=3)
        ax.plot([x, x - 0.7], [y, y], color=INK, lw=1.5)
        ax.add_patch(plt.Circle((x - 0.9, y), 0.2, fc="#FCE4D6", ec=INK, lw=0.8, zorder=2)); ax.text(x - 0.9, y, "O", ha="center", va="center", fontsize=8, zorder=3)
        ax.text(x - 1.35, y, "H", ha="center", va="center", fontsize=8.5)
        ax.add_patch(plt.Circle((x, y), 0.3, fc="#E2EFDA", ec=INK, zorder=3)); ax.text(x, y, "Cl", ha="center", va="center", fontsize=8.5, fontweight="bold", zorder=4)
        ax.text(x - 0.3, -1.0 - 0.9, f, ha="center", fontsize=8.5, fontweight="bold"); ax.text(x - 0.3, -2.25, n, ha="center", fontsize=7.4, color=GREY)
    ax.text(5, -2.9, "Sulfur: H₂SO₃ sulfurous (+4) • H₂SO₄ sulfuric (+6) • H₂S₂O₇ pyrosulfuric/oleum • H₂SO₅ peroxymonosulfuric • H₂S₂O₈ peroxydisulfuric • H₂S₂O₃ thiosulfuric", ha="center", fontsize=7.6)
    fig.tight_layout(); return save(fig, path)


def interhalogen(path):
    fig, ax = plt.subplots(figsize=(11, 3.8)); ax.axis("off"); ax.set_xlim(-1, 13.4); ax.set_ylim(-2.3, 2.0); ax.set_aspect("equal")
    mol(ax, 1.0, 0.4, "I", [(1.1, 0, "Cl")], "ICl, BrF, ClF", "XX′ : diatomic, linear")
    mol(ax, 4.2, 0.5, "Cl", [(0, 1.1, "F"), (-1.1, -0.4, "F"), (1.1, -0.4, "F")], "ClF₃, BrF₃", "bent T-shaped (3 bp + 2 lp)")
    mol(ax, 7.8, 0.4, "Br", [(0, 1.1, "F"), (-1.1, 0.0, "F"), (1.1, 0.0, "F"), (0, -1.1, "F")], "BrF₅, ClF₅, IF₅", "square pyramidal (5 bp + 1 lp)")
    mol(ax, 11.4, 0.4, "I", [(0, 1.1, "F"), (-1.1, 0.35, "F"), (1.1, 0.35, "F"), (-0.7, -0.95, "F"), (0.7, -0.95, "F")], "IF₇", "pentagonal bipyramidal (+7)")
    fig.tight_layout(); return save(fig, path)


def xenon(path):
    fig, ax = plt.subplots(figsize=(11, 3.8)); ax.axis("off"); ax.set_xlim(-1, 13.4); ax.set_ylim(-2.3, 2.0); ax.set_aspect("equal")
    mol(ax, 1.2, 0.4, "Xe", [(-1.2, 0, "F"), (1.2, 0, "F")], "XeF₂ (+2)", "linear; 3 lp + 2 bp", r=0.3)
    mol(ax, 4.4, 0.4, "Xe", [(0, 1.1, "F"), (0, -1.1, "F"), (-1.1, 0, "F"), (1.1, 0, "F")], "XeF₄ (+4)", "square planar; 2 lp", r=0.3)
    mol(ax, 7.9, 0.5, "Xe", [(0, 1.1, "O"), (-1.0, -0.7, "O"), (1.0, -0.7, "O")], "XeO₃ (+6)", "trigonal pyramidal; 1 lp", dbl=(0, 1, 2), r=0.3)
    mol(ax, 11.3, 0.4, "Xe", [(0, 1.15, "O"), (-1.1, -0.1, "F"), (1.1, -0.1, "F"), (0, -1.1, "F")], "XeOF₄ (+6)", "square pyramidal; 1 lp", dbl=(0,), r=0.3)
    fig.tight_layout(); return save(fig, path)


ALL = dict(trends=trends, small=small, oxoacids=oxoacids, contact=contact, interhalogen=interhalogen, xenon=xenon)
