"""Shared helpers for Mathematics Part 1 (Algebra, Std 10) question banks."""
from m2 import *
SUBJ_A = "MATHEMATICS – I"
def new(chapter): return Paper(SUBJ_A, chapter)

def grid(ax, xr, yr, step=1, fs=7):
    for x in range(xr[0], xr[1] + 1): ax.plot([x, x], yr, color="#DDD", lw=0.7, zorder=0)
    for y in range(yr[0], yr[1] + 1): ax.plot(xr, [y, y], color="#DDD", lw=0.7, zorder=0)
    ax.annotate("", xy=(xr[1] + 0.4, 0), xytext=(xr[0] - 0.2, 0), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=INK))
    ax.annotate("", xy=(0, yr[1] + 0.4), xytext=(0, yr[0] - 0.2), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=INK))
    for x in range(xr[0], xr[1] + 1, step):
        if x: ax.text(x, -0.4, str(x), ha="center", va="center", fontsize=fs)
    for y in range(yr[0], yr[1] + 1, step):
        if y: ax.text(-0.35, y, str(y), ha="center", va="center", fontsize=fs)
    ax.text(xr[1] + 0.55, -0.35, "X", fontsize=9, fontweight="bold"); ax.text(-0.45, yr[1] + 0.55, "Y", fontsize=9, fontweight="bold")

def dot(ax, p, name, off=(0.0, 0.3), c="#C00000"):
    ax.plot(*p, "o", ms=4.5, color=c, zorder=5); ax.text(p[0] + off[0], p[1] + off[1], name, fontsize=10, fontweight="bold", ha="center", va="center")
