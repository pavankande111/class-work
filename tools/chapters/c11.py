"""Shared helpers for Std XI Chemistry question banks (Maharashtra HSC, Part: Chemistry)."""
import os, sys, tempfile, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from qbank import Paper, ROOT
import figs
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, Arc, Polygon, Wedge, FancyBboxPatch, FancyArrowPatch, Rectangle, Ellipse
plt.rcParams["font.family"] = ["Liberation Serif", "DejaVu Serif"]
T = tempfile.mkdtemp()
INK = "#222"

def new(chapter): return Paper("CHEMISTRY", chapter, class_label="11")

def done(P, folder, title):
    print(P.save(os.path.join(ROOT, folder, folder + "_Question_Bank.docx"), title + " – Question Bank"))

def canvas(w, h):
    f, ax = plt.subplots(figsize=(w, h), dpi=200); ax.set_aspect("equal"); ax.axis("off"); return f, ax

def save(f, name):
    p = f"{T}/{name}.png"; f.savefig(p, bbox_inches="tight", pad_inches=0.06); plt.close(f); return p

def line(ax, p, q, lw=1.6, ls="-", c=INK): ax.plot([p[0], q[0]], [p[1], q[1]], lw=lw, ls=ls, color=c, solid_capstyle="round")
def txt(ax, xy, s, fs=10, **kw): ax.text(xy[0], xy[1], s, fontsize=fs, ha=kw.pop("ha", "center"), va=kw.pop("va", "center"), **kw)
def arrow(ax, p, q, lw=1.5, c=INK, style="-|>"): ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=13, lw=lw, color=c))
def label(ax, xy, s, off=(0.0, 0.0), fs=14, c="#C00000"): ax.text(xy[0] + off[0], xy[1] + off[1], s, fontsize=fs, fontweight="bold", color=c, ha="center", va="center")

def sections(P, mcq, b, c, d, e):
    """Each of b is a list of (kind, items) already built by caller; kept simple: callers use P directly."""
    pass
