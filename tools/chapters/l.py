"""Shared helpers for Std XII Mathematics & Statistics question banks (Part I = L1, Part II = L2)."""
from c11 import *
import c11 as _c11
SUBJ1 = "MATHEMATICS & STATISTICS – I"; SUBJ2 = "MATHEMATICS & STATISTICS – II"
def new1(ch): return Paper(SUBJ1, ch, class_label="12")
def new2(ch): return Paper(SUBJ2, ch, class_label="12")
def done(P, folder, title):
    print(P.save(os.path.join(ROOT, folder, folder + "_Question_Bank.docx"), title + " – Question Bank"))
def axes(ax, xr, yr, fs=8, xt=None, yt=None, grid=False, step=1):
    if grid:
        for x in np.arange(xr[0], xr[1] + 0.01, step): ax.plot([x, x], yr, color="#E3E3E3", lw=0.6, zorder=0)
        for y in np.arange(yr[0], yr[1] + 0.01, step): ax.plot(xr, [y, y], color="#E3E3E3", lw=0.6, zorder=0)
    ax.annotate("", xy=(xr[1] + 0.3, 0), xytext=(xr[0] - 0.2, 0), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=INK))
    ax.annotate("", xy=(0, yr[1] + 0.3), xytext=(0, yr[0] - 0.2), arrowprops=dict(arrowstyle="-|>", lw=1.2, color=INK))
    ax.text(xr[1] + 0.45, -0.25, "X", fontsize=9, fontweight="bold"); ax.text(0.15, yr[1] + 0.45, "Y", fontsize=9, fontweight="bold")
    ax.text(-0.25, -0.3, "O", fontsize=9)
def dot(ax, p, name=None, off=(0.0, 0.3), c="#C00000", fs=10):
    ax.plot(*p, "o", ms=4.5, color=c, zorder=5)
    if name: ax.text(p[0] + off[0], p[1] + off[1], name, fontsize=fs, fontweight="bold", ha="center", va="center")
