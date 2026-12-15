"""Diagrams for Notes – Std 10 Science 2, Ch 1 Heredity and Evolution. Facts asserted where checkable."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Ellipse, Polygon, Circle
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]
INK = "#222"

# ---- genetic code (subset, standard code) ----
CODE = {"AUG": "Met", "CCU": "Pro", "GAA": "Glu", "GAG": "Glu", "GUG": "Val", "ACU": "Thr", "UAA": "STOP", "UAG": "STOP", "UGA": "STOP"}
DNA_COMP = {"A": "T", "T": "A", "G": "C", "C": "G"}
RNA_COMP = {"A": "U", "U": "A", "G": "C", "C": "G"}
coding = "ATGCCTGAATAA"
template = "".join(DNA_COMP[b] for b in coding)              # written 3'->5'
mrna = "".join({"A": "U", "T": "A", "G": "C", "C": "G"}[b] for b in template)  # complementary to template
assert mrna == coding.replace("T", "U") == "AUGCCUGAAUAA"
codons = [mrna[i:i + 3] for i in range(0, 12, 3)]
aas = [CODE[c] for c in codons]; assert aas == ["Met", "Pro", "Glu", "STOP"]
anti = ["".join(RNA_COMP[b] for b in c) for c in codons]; assert anti[:2] == ["UAC", "GGA"]
assert 4 ** 3 == 64 and 64 - 3 == 61
# sickle cell: beta-globin codons 4-7 (coding strand) ACT CCT GAG GAG ; codon 6 GAG -> GTG
norm = ["ACT", "CCT", "GAG", "GAG"]; mut = ["ACT", "CCT", "GTG", "GAG"]
tr = lambda c: CODE[c.replace("T", "U")]
assert [tr(c) for c in norm] == ["Thr", "Pro", "Glu", "Glu"] and [tr(c) for c in mut] == ["Thr", "Pro", "Val", "Glu"]

BCOL = {"A": "#F4B183", "T": "#FFD966", "U": "#FFD966", "G": "#A9D18E", "C": "#9DC3E6"}


def _save(fig, path):
    fig.savefig(path, bbox_inches="tight", pad_inches=0.06, dpi=200); plt.close(fig); return path


def _box(ax, x, y, w, h, s, fc, fs=12, bold=True, ec="#444"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.15", fc=fc, ec=ec, lw=1.4))
    ax.text(x + w / 2, y + h / 2, s, ha="center", va="center", fontsize=fs, fontweight="bold" if bold else "normal")


def _arr(ax, p, q, c=INK, lw=1.6, ls="-", rad=0.0, ms=15):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="-|>", mutation_scale=ms, lw=lw, color=c, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}"))


def central_dogma(path):
    fig, ax = plt.subplots(figsize=(7.4, 2.7)); ax.set_xlim(0, 16.5); ax.set_ylim(-0.6, 4.4); ax.axis("off")
    for x, s, c in [(0.3, "DNA", "#DCE6F5"), (6.4, "mRNA", "#FFF2CC"), (13.2, "Protein", "#E2F0D9")]:
        _box(ax, x, 0.9, 3.0, 1.3, s, c, fs=15)
    _arr(ax, (3.4, 1.75), (6.3, 1.75)); _arr(ax, (9.5, 1.75), (13.1, 1.75))
    ax.text(4.85, 2.0, "Transcription", ha="center", fontsize=11, fontweight="bold")
    ax.text(4.85, 1.25, "(in nucleus)", ha="center", fontsize=9.5, style="italic")
    ax.text(11.3, 2.0, "Translation", ha="center", fontsize=11, fontweight="bold")
    ax.text(11.3, 1.25, "(ribosome)", ha="center", fontsize=9.5, style="italic")
    _arr(ax, (1.0, 2.25), (2.6, 2.25), rad=-1.6)
    ax.text(1.8, 3.75, "Replication", ha="center", fontsize=10.5, fontweight="bold")
    _arr(ax, (6.8, 0.85), (2.9, 0.85), ls="--", c="#C00000", rad=-0.35, lw=1.3)
    ax.text(4.85, -0.45, "Reverse transcription (retroviruses, e.g. HIV)", ha="center", fontsize=9.5, color="#C00000")
    return _save(fig, path)


def transcription(path):
    fig, ax = plt.subplots(figsize=(7.4, 3.2)); ax.set_xlim(-0.2, 15.4); ax.set_ylim(-0.3, 6.6); ax.axis("off")
    def strip(y, seq, lab, e5, e3):
        ax.text(0.0, y + 0.4, lab, fontsize=10.5, fontweight="bold", va="center")
        ax.text(3.55, y + 0.4, e5, fontsize=10, va="center", ha="right")
        for i, b in enumerate(seq):
            x = 3.7 + i * 0.86 + (i // 3) * 0.22
            ax.add_patch(Rectangle((x, y), 0.76, 0.8, fc=BCOL[b], ec="#333", lw=1)); ax.text(x + 0.38, y + 0.4, b, ha="center", va="center", fontsize=12, fontweight="bold")
        ax.text(x + 0.95, y + 0.4, e3, fontsize=10, va="center")
        return x
    strip(5.4, coding, "Coding strand", "5′", "3′")
    xe = strip(4.3, template, "Template strand", "3′", "5′")
    for i in range(12):
        x = 3.7 + i * 0.86 + (i // 3) * 0.22 + 0.38; ax.plot([x, x], [5.2, 5.4], color="#666", lw=0.8)
    _arr(ax, (8.9, 4.15), (8.9, 3.05), lw=2)
    ax.text(9.15, 3.6, "Transcription by RNA polymerase\n(mRNA complementary to template; U in place of T)", fontsize=9.5, va="center")
    strip(2.0, mrna, "mRNA", "5′", "3′")
    for k, (c, a) in enumerate(zip(codons, aas)):
        x0 = 3.7 + 3 * k * 0.86 + k * 0.22
        ax.plot([x0, x0 + 2.48], [1.85, 1.85], color="#444", lw=1); ax.plot([x0, x0], [1.85, 1.95], color="#444", lw=1); ax.plot([x0 + 2.48, x0 + 2.48], [1.85, 1.95], color="#444", lw=1)
        ax.text(x0 + 1.24, 1.5, f"codon {k + 1}", ha="center", fontsize=9, style="italic")
        ax.text(x0 + 1.24, 0.95, a, ha="center", fontsize=11.5, fontweight="bold", color="#C00000" if a == "STOP" else "#2E5597")
    ax.text(0.0, 0.95, "Amino acid", fontsize=10.5, fontweight="bold")
    ax.text(0.0, 0.2, "AUG = start codon (Met);  UAA, UAG, UGA = stop codons", fontsize=10, style="italic")
    return _save(fig, path)


def translation(path):
    fig, ax = plt.subplots(figsize=(7.2, 3.6)); ax.set_xlim(0, 14.5); ax.set_ylim(-0.4, 8.0); ax.axis("off")
    ax.add_patch(Ellipse((6.3, 1.65), 8.6, 2.0, fc="#D9D2E9", ec="#5B3A8E", lw=1.4))      # small subunit
    ax.add_patch(Ellipse((6.3, 4.4), 9.4, 4.6, fc="#EDE7F6", ec="#5B3A8E", lw=1.4))        # large subunit
    ax.text(10.2, 5.9, "Large subunit", fontsize=9.5, color="#5B3A8E"); ax.text(1.6, 0.55, "Small subunit", fontsize=9.5, color="#5B3A8E")
    y = 2.25
    ax.plot([0.3, 13.6], [y, y], color="#444", lw=1.2)
    ax.text(0.3, y + 0.15, "5′", fontsize=10); ax.text(13.3, y + 0.15, "3′", fontsize=10); ax.text(10.9, 1.4, "mRNA", fontsize=11, fontweight="bold")
    xs = [2.2, 5.0, 7.8, 10.6]
    for x, c in zip(xs, codons):
        for j, b in enumerate(c):
            ax.add_patch(Rectangle((x + j * 0.8, y), 0.72, 0.62, fc=BCOL[b], ec="#333", lw=0.9)); ax.text(x + j * 0.8 + 0.36, y + 0.31, b, ha="center", va="center", fontsize=11, fontweight="bold")
    # tRNAs on codon 1 and 2
    for k in (0, 1):
        x = xs[k]; a = anti[k]
        ax.add_patch(Polygon([[x - 0.1, y + 1.45], [x + 2.42, y + 1.45], [x + 1.86, y + 3.05], [x + 0.46, y + 3.05]], fc="#FCE4D6", ec="#C55A11", lw=1.3))
        for j, b in enumerate(a):
            ax.add_patch(Rectangle((x + j * 0.8, y + 0.82), 0.72, 0.62, fc=BCOL[b], ec="#333", lw=0.9)); ax.text(x + j * 0.8 + 0.36, y + 1.13, b, ha="center", va="center", fontsize=11, fontweight="bold")
            ax.plot([x + j * 0.8 + 0.36] * 2, [y + 0.64, y + 0.8], color="#333", lw=0.9)
        ax.text(x + 1.16, y + 2.3, "tRNA", ha="center", fontsize=10, fontweight="bold", color="#C55A11")
        ax.add_patch(Circle((x + 1.16, y + 3.75), 0.62, fc="#E2F0D9", ec="#548235", lw=1.3)); ax.text(x + 1.16, y + 3.75, aas[k], ha="center", va="center", fontsize=10.5, fontweight="bold")
        ax.plot([x + 1.16] * 2, [y + 3.05, y + 3.13], color="#333", lw=1.2)
    ax.plot([xs[0] + 1.78, xs[1] + 0.54], [y + 3.75] * 2, color="#C00000", lw=2.2)
    ax.text((xs[0] + xs[1]) / 2 + 1.16, y + 4.42, "peptide bond", ha="center", va="bottom", fontsize=9.5, color="#C00000", fontweight="bold")
    ax.text(xs[0] + 1.16, y - 0.85, "codon", ha="center", fontsize=9.5, style="italic"); ax.text(xs[0] - 0.4, y + 1.13, "anticodon", ha="right", fontsize=9.5, style="italic")
    _arr(ax, (8.4, 7.45), (11.6, 7.45), lw=2)
    ax.text(10.0, 7.65, "Translocation: ribosome moves 1 codon (5′→3′)", ha="center", fontsize=10, fontweight="bold")
    return _save(fig, path)


def mutation(path):
    fig, ax = plt.subplots(figsize=(7.2, 2.8)); ax.set_xlim(0, 14.6); ax.set_ylim(-0.2, 5.8); ax.axis("off")
    def row(y, cods, lab, hl):
        ax.text(0.0, y + 0.35, lab, fontsize=10.5, fontweight="bold", va="center")
        for k, c in enumerate(cods):
            x0 = 3.4 + k * 2.75
            for j, b in enumerate(c):
                ax.add_patch(Rectangle((x0 + j * 0.75, y), 0.68, 0.7, fc="#FF9999" if (k == 2 and j == 1 and hl) else BCOL[b], ec="#333", lw=0.9))
                ax.text(x0 + j * 0.75 + 0.34, y + 0.35, b, ha="center", va="center", fontsize=11.5, fontweight="bold")
            a = tr(c); ax.text(x0 + 1.07, y - 0.4, a, ha="center", fontsize=11, fontweight="bold", color="#C00000" if (k == 2 and hl) else "#2E5597")
    ax.text(3.4, 5.35, "Codon no. (β-globin gene):", fontsize=9.5, style="italic")
    for k in range(4): ax.text(3.4 + k * 2.75 + 1.07, 4.85, str(k + 4), ha="center", fontsize=9.5)
    row(3.75, norm, "Normal (HbA)", False); row(1.15, mut, "Sickle cell (HbS)", True)
    _arr(ax, (9.5, 3.15), (9.5, 1.95), c="#C00000", lw=1.8)
    ax.text(9.8, 2.55, "A → T (point mutation)", fontsize=10, color="#C00000", va="center")
    ax.text(0.0, -0.1, "Only 1 base changes → 6th amino acid Glu (glutamic acid) becomes Val (valine) → sickle-shaped RBCs", fontsize=9.8, style="italic")
    return _save(fig, path)


def _hull(pts):
    pts = sorted(set(pts))
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def forelimbs(path):
    """Homologous forelimbs: same bone plan (humerus, radius-ulna, carpals, metacarpals-phalanges), different shapes."""
    C = {"h": "#4472C4", "ru": "#ED7D31", "c": "#70AD47", "d": "#7030A0"}
    fig, axs = plt.subplots(1, 4, figsize=(7.4, 4.0))
    def bone(ax, p, q, c, lw): ax.plot([p[0], q[0]], [p[1], q[1]], color=c, lw=lw, solid_capstyle="round", zorder=2)
    def limb(ax, name, hum, ra, digits, skin=None, cannon=0):
        ax.set_xlim(-3.3, 3.3); ax.set_ylim(-12.6, 0.5); ax.set_aspect("equal"); ax.axis("off")
        bone(ax, (0, 0), (0, -hum), C["h"], 6)
        bone(ax, (-0.18, -hum - 0.1), (-0.3, -hum - ra), C["ru"], 3.2); bone(ax, (0.18, -hum - 0.1), (0.3, -hum - ra), C["ru"], 3.2)
        yc = -hum - ra - 0.25
        for dx in (-0.35, 0, 0.35):
            for dy in (0, -0.36): ax.add_patch(Circle((dx, yc + dy), 0.17, fc=C["c"], ec="none", zorder=3))
        y0 = yc - 0.6; pts = []
        if cannon:
            bone(ax, (0, y0), (0, y0 - cannon), C["d"], 5); y0 -= cannon
        for ang, segs in digits:
            x, y = (0 if cannon else 0.5 * math.sin(math.radians(ang))), y0
            for i, L in enumerate(segs):
                nx, ny = x + L * math.sin(math.radians(ang)), y - L * math.cos(math.radians(ang))
                bone(ax, (x, y), (nx, ny), C["d"], 2.6 if i == 0 else 2.0)
                ax.add_patch(Circle((nx, ny), 0.07, fc="white", ec=C["d"], lw=0.6, zorder=3)); x, y = nx, ny; pts.append((x, y))
        if skin == "hull":
            hp = _hull(pts + [(-0.6, -hum + 0.3), (0.6, -hum + 0.3)]); cx = sum(p[0] for p in hp) / len(hp); cy = sum(p[1] for p in hp) / len(hp)
            ax.add_patch(Polygon([(cx + 1.15 * (p[0] - cx), cy + 1.12 * (p[1] - cy)) for p in hp], fc="#EEEEEE", ec="#999", lw=0.8, zorder=0))
        elif skin == "wing":
            tips = [pts[i] for i in (4, 7, 10, 13)]  # tips of digits 2-5
            ax.add_patch(Polygon([(-0.3, -hum - ra)] + tips + [(2.9, -3.0), (0.5, -1.0)], fc="#EEEEEE", ec="#999", lw=0.8, zorder=0))
        ax.text(0, -12.4, name, ha="center", fontsize=11, fontweight="bold")
    limb(axs[0], "Human hand", 3.4, 2.8, [(-40, [0.8, 0.65, 0.5]), (-14, [1.2, 0.75, 0.5, 0.35]), (0, [1.25, 0.8, 0.5, 0.35]), (13, [1.2, 0.75, 0.45, 0.35]), (27, [1.05, 0.6, 0.4, 0.3])])
    limb(axs[1], "Bat wing", 2.6, 3.4, [(-55, [0.4, 0.3]), (-14, [1.9, 1.2, 0.8]), (4, [2.1, 1.4, 0.9]), (22, [1.9, 1.1, 0.7]), (40, [1.6, 0.9, 0.6])], skin="wing")
    limb(axs[2], "Whale flipper", 1.6, 1.4, [(-22, [0.75, 0.55, 0.5]), (-8, [0.95, 0.75, 0.65, 0.6, 0.55, 0.5]), (3, [0.95, 0.75, 0.7, 0.65, 0.6, 0.55, 0.5]), (13, [0.9, 0.7, 0.6, 0.55, 0.5]), (24, [0.75, 0.55, 0.5])], skin="hull")
    limb(axs[3], "Ox foreleg", 3.2, 3.2, [(-7, [0.9, 0.6, 0.5]), (7, [0.9, 0.6, 0.5])], cannon=2.3)
    axs[3].text(0.35, -8.4, "fused\nmetacarpals\n(cannon bone)", fontsize=7.5, va="center", ha="left")
    from matplotlib.patches import Patch
    fig.legend(handles=[Patch(color=C["h"], label="Humerus"), Patch(color=C["ru"], label="Radius & ulna"), Patch(color=C["c"], label="Carpals (wrist)"),
                        Patch(color=C["d"], label="Metacarpals & phalanges")], loc="lower center", ncol=4, fontsize=9.5, frameon=False, bbox_to_anchor=(0.5, 0.0))
    fig.subplots_adjust(wspace=0.02, bottom=0.1)
    return _save(fig, path)


def strata(path):
    fig, ax = plt.subplots(figsize=(7.0, 3.1)); ax.set_xlim(0, 14); ax.set_ylim(-0.3, 6.6); ax.axis("off")
    rows = [("Palaeozoic era", "541 – 252 million yrs ago", "Invertebrates, fishes (Pisces), amphibians", "#C9B79C"),
            ("Mesozoic era", "252 – 66 million yrs ago", "Reptiles (age of dinosaurs)", "#E2CDA7"),
            ("Cenozoic era", "66 million yrs ago – present", "Mammals and birds (Aves)", "#F4E6C8")]
    for i, (era, age, life, c) in enumerate(rows):
        y = 0.3 + i * 1.9
        ax.add_patch(Polygon([[0.5, y], [13.2, y], [13.2, y + 1.9], [0.5, y + 1.9]], fc=c, ec="#6B5B45", lw=1.3))
        ax.text(0.8, y + 1.25, era, fontsize=12.5, fontweight="bold", va="center"); ax.text(0.8, y + 0.6, age, fontsize=10, va="center", style="italic")
        ax.text(6.0, y + 0.95, life, fontsize=11.5, va="center")
    _arr(ax, (13.65, 5.9), (13.65, 0.4), lw=1.8)
    ax.text(13.85, 3.15, "Older (deeper)", rotation=270, va="center", fontsize=10)
    ax.text(6.85, 6.15, "Surface (youngest rocks)", ha="center", fontsize=10, style="italic")
    return _save(fig, path)


def links(path):
    fig, ax = plt.subplots(figsize=(7.2, 2.6)); ax.set_xlim(0, 15); ax.set_ylim(0, 5.4); ax.axis("off")
    data = [("Annelida", "Peripatus", "Arthropoda"), ("Reptiles", "Duck-billed platypus", "Mammals"), ("Pisces (fish)", "Lungfish", "Amphibia")]
    for i, (a, m, b) in enumerate(data):
        y = 4.1 - i * 1.7
        _box(ax, 0.2, y, 3.4, 1.05, a, "#DCE6F5", fs=11.5); _box(ax, 5.4, y, 4.2, 1.05, m, "#FFF2CC", fs=12); _box(ax, 11.4, y, 3.4, 1.05, b, "#E2F0D9", fs=11.5)
        _arr(ax, (5.35, y + 0.52), (3.65, y + 0.52)); _arr(ax, (9.65, y + 0.52), (11.35, y + 0.52))
    return _save(fig, path)


def darwin(path):
    fig, ax = plt.subplots(figsize=(7.4, 2.9)); ax.set_xlim(0, 15.4); ax.set_ylim(0, 5.6); ax.axis("off")
    st = [("Over-\nproduction", "#DCE6F5"), ("Struggle for\nexistence", "#DCE6F5"), ("Variations", "#DCE6F5"),
          ("Natural selection\n(survival of fittest)", "#FFF2CC"), ("Inheritance of\nuseful variations", "#FFF2CC"), ("Origin of\nnew species", "#E2F0D9")]
    pos = [(0.2, 3.2), (5.4, 3.2), (10.6, 3.2), (10.6, 0.3), (5.4, 0.3), (0.2, 0.3)]
    for (s, c), (x, y) in zip(st, pos): _box(ax, x, y, 4.2, 1.9, s, c, fs=11.5)
    for a, b in zip(pos, pos[1:]):
        if a[1] == b[1]:
            d = 1 if b[0] > a[0] else -1
            _arr(ax, (a[0] + (4.25 if d > 0 else -0.05), a[1] + 0.95), (b[0] + (-0.05 if d > 0 else 4.25), b[1] + 0.95))
        else: _arr(ax, (a[0] + 2.1, a[1] - 0.05), (b[0] + 2.1, b[1] + 1.95))
    return _save(fig, path)


def lamarck(path):
    fig, ax = plt.subplots(figsize=(7.4, 1.8)); ax.set_xlim(0, 15.4); ax.set_ylim(0, 2.6); ax.axis("off")
    st = ["Change in\nenvironment\n(new need)", "Use or disuse\nof organs", "Acquired\ncharacters", "Inherited by\noffspring (?)"]
    for i, s in enumerate(st):
        x = 0.1 + i * 3.9; _box(ax, x, 0.4, 3.2, 1.8, s, "#FFF4E5" if i < 3 else "#FDECEA", fs=10.8)
        if i < 3: _arr(ax, (x + 3.25, 1.3), (x + 3.85, 1.3))
    return _save(fig, path)


def speciation(path):
    fig, ax = plt.subplots(figsize=(7.4, 2.9)); ax.set_xlim(0, 16); ax.set_ylim(0, 6); ax.axis("off")
    _box(ax, 0.1, 2.2, 3.0, 1.6, "One parent\npopulation", "#DCE6F5", fs=11)
    ax.add_patch(Polygon([[4.4, 1.3], [5.5, 4.7], [6.6, 1.3]], fc="#A6A6A6", ec="#555"))
    ax.text(5.5, 0.8, "Geographical\nbarrier", ha="center", va="top", fontsize=9.8)
    _arr(ax, (3.15, 3.3), (4.1, 4.4)); _arr(ax, (3.15, 2.7), (4.1, 1.6))
    for y, s in [(4.0, "Group A: own mutations\n+ natural selection"), (0.6, "Group B: different mutations\n+ natural selection")]:
        _box(ax, 6.8, y, 4.6, 1.5, s, "#FFF2CC", fs=9.6, bold=False)
    _arr(ax, (11.45, 4.75), (12.3, 3.55)); _arr(ax, (11.45, 1.35), (12.3, 2.45))
    _box(ax, 12.35, 2.0, 3.55, 2.0, "Reproductive\nisolation →\nNEW SPECIES", "#E2F0D9", fs=10.8)
    return _save(fig, path)


def human(path):
    st = [("Lemur-like\nancestor", "7 crore"), ("Egypto-\npithecus", "4 crore"), ("Dryo-\npithecus", "2.5 crore"), ("Rama-\npithecus", "1 crore"),
          ("Australo-\npithecus", "40 lakh"), ("Skilled human\n(Homo habilis)", "20 lakh"), ("Erect man\n(Homo erectus)", "15 lakh"),
          ("Neanderthal\nman", "1.5 lakh"), ("Cro-Magnon\nman", "50,000")]
    fig, ax = plt.subplots(figsize=(7.4, 2.9)); ax.set_xlim(-1.2, 17.6); ax.set_ylim(-3.4, 3.4); ax.axis("off")
    _arr(ax, (-1.0, 0), (17.5, 0), lw=2.2, ms=18)
    for i, (n, yrs) in enumerate(st):
        x = i * 2.05; up = i % 2 == 0; c = plt.cm.Blues(0.35 + 0.07 * i)
        ax.add_patch(Circle((x, 0), 0.22, fc=c, ec="#2F4F8F", lw=1.2, zorder=3))
        ax.plot([x, x], [0, 0.95 if up else -0.95], color="#2F4F8F", lw=1)
        ax.text(x, 1.0 if up else -1.0, n, ha="center", va="bottom" if up else "top", fontsize=9.3, fontweight="bold")
        ax.text(x, -0.35 if up else 0.35, yrs, ha="center", va="top" if up else "bottom", fontsize=8.8, color="#C00000")
    ax.text(16.4, -2.9, "→ present", ha="right", fontsize=9.5, style="italic")
    ax.text(-1.0, -2.9, "years ago shown in red", ha="left", fontsize=9.5, style="italic")
    return _save(fig, path)


ALL = dict(dogma=central_dogma, transcription=transcription, translation=translation, mutation=mutation, limbs=forelimbs,
           strata=strata, links=links, darwin=darwin, lamarck=lamarck, speciation=speciation, human=human)

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for k, f in ALL.items(): print(f(f"{out}/{k}.png"))
