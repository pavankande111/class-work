import math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Ellipse, Patch
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]
ECT, MES, END = "#9DC3E6", "#F4B183", "#FFD966"

def symmetry(path):
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.5), dpi=200)
    for a in axs: a.set_xlim(-1.4, 1.4); a.set_ylim(-1.4, 1.4); a.set_aspect("equal"); a.axis("off")
    # A: bilateral (oval body with one axis)
    a = axs[0]; a.add_patch(Ellipse((0, 0), 1.5, 2.4, fc="#A9D18E", ec="#333", lw=1.4))
    a.add_patch(Circle((-0.25, 0.8), 0.07, fc="k")); a.add_patch(Circle((0.25, 0.8), 0.07, fc="k")); a.text(0, -1.75, "A", ha="center", fontsize=14, fontweight="bold")
    # B: asymmetrical blob
    b = axs[1]; pts = [(-0.9, 0.2), (-0.6, 0.9), (0.1, 1.0), (0.3, 0.4), (0.95, 0.5), (1.0, -0.3), (0.4, -0.9), (-0.2, -0.5), (-0.8, -0.8)]
    b.add_patch(Polygon(pts, closed=True, fc="#FFD966", ec="#333", lw=1.4)); b.text(0, -1.75, "B", ha="center", fontsize=14, fontweight="bold")
    # C: radial (five-armed star) with axis at centre
    c = axs[2]; star = []
    for i in range(10):
        r = 1.25 if i % 2 == 0 else 0.5; ang = math.pi / 2 + i * math.pi / 5; star.append((r * math.cos(ang), r * math.sin(ang)))
    c.add_patch(Polygon(star, closed=True, fc="#F4B183", ec="#333", lw=1.4)); c.text(0, -1.75, "C", ha="center", fontsize=14, fontweight="bold")
    fig.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(fig)

def coelom(path):
    fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.9), dpi=200)
    def base(a, lab):
        a.set_xlim(-1.15, 1.15); a.set_ylim(-1.15, 1.15); a.set_aspect("equal"); a.axis("off"); a.text(0, -1.45, lab, ha="center", fontsize=14, fontweight="bold")
        a.add_patch(Circle((0, 0), 1.0, fc=ECT, ec="#333", lw=1.2))
    def gut(a):
        a.add_patch(Circle((0, 0), 0.36, fc=END, ec="#333", lw=1.0)); a.add_patch(Circle((0, 0), 0.16, fc="white", ec="#333", lw=0.8))
    # A: pseudocoelom (cavity between mesoderm and endoderm)
    a = axs[0]; base(a, "A"); a.add_patch(Circle((0, 0), 0.88, fc=MES, ec="#333", lw=0.8)); a.add_patch(Circle((0, 0), 0.74, fc="white", ec="#333", lw=0.8)); gut(a)
    # B: acoelomate (no cavity)
    b = axs[1]; base(b, "B"); b.add_patch(Circle((0, 0), 0.88, fc=MES, ec="#333", lw=0.8)); gut(b)
    # C: eucoelom (cavity lined by mesoderm on both sides)
    c = axs[2]; base(c, "C"); c.add_patch(Circle((0, 0), 0.88, fc=MES, ec="#333", lw=0.8)); c.add_patch(Circle((0, 0), 0.74, fc="white", ec="#333", lw=0.8))
    c.add_patch(Circle((0, 0), 0.5, fc=MES, ec="#333", lw=0.8)); gut(c)
    fig.legend(handles=[Patch(fc=ECT, ec="#333", label="Ectoderm"), Patch(fc=MES, ec="#333", label="Mesoderm"), Patch(fc=END, ec="#333", label="Endoderm"), Patch(fc="white", ec="#333", label="Cavity / gut lumen")],
               loc="lower center", ncol=4, fontsize=9, frameon=False, bbox_to_anchor=(0.5, -0.02))
    fig.savefig(path, bbox_inches="tight", pad_inches=0.05); plt.close(fig)
