"""Physics notes builder: Notes + automatic x^2 / v_0 markup, compact question-answer list, and a build check."""
import os, sys, re, subprocess, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from notes import *
from notes import Notes as _N
from qbank import ROOT
SCR = "/tmp/claude-0/s/789641386426/scratchpad/phy"


def mk(s):
    """x^2, 10^-3, v^{n+1}, v_0, E_{max} -> <sup>/<sub>; a minus sign inside an index becomes a true minus."""
    f = lambda t: lambda m: f"<{t}>" + (m.group(1) or m.group(2)).replace("-", "−").replace("–", "−") + f"</{t}>"
    s = re.sub(r"\^(?:\{([^{}]*)\}|([+\-−–]?(?:\d+[+\-−](?![\w(])|\d+|[A-Za-z°α-ωΑ-Ω])|[+\-−](?![\w])))", f("sup"), s)
    return re.sub(r"_(?:\{([^{}]*)\}|(\d+|[A-Za-zα-ωΑ-Ω]))", f("sub"), s)


class PNotes(_N):
    def rich(self, p, text, bold=False, size=None, color=None): return super().rich(p, mk(text), bold=bold, size=size, color=color)

    def h1(self, text):
        super().h1(""); p = self.doc.tables[-1].rows[0].cells[0].paragraphs[0]; self.rich(p, text, bold=True, size=12.5, color=RGBColor(255, 255, 255))

    def box(self, kind, heading, lines):
        eq = []; ls = lines if isinstance(lines, list) else [lines]
        super().box(kind, "", lines if not any("\\" in l for l in ls) else [(eq.append(l), f"@EQ{len(eq) - 1}@")[1] if "\\" in l else l for l in ls])
        for q in list(self.doc.tables[-1].rows[0].cells[0].paragraphs) if eq else []:      # a line with a backslash is an equation
            m = re.search(r"@EQ(\d+)@", q.text)
            if m:
                e = self.eqn(f"${eq[int(m[1])]}$"); im = e._p; im.getparent().remove(im); q._p.addprevious(im); q._p.getparent().remove(q._p)
        p = self.doc.tables[-1].rows[0].cells[0].paragraphs[0]; self.rich(p, heading, bold=True, size=11.5, color=RGBColor.from_string(BOX[kind][0]))

    def figure(self, path, width_cm, caption):
        self.fig_no += 1; self.picture(path, width_cm); p = self.para("", align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
        self.rich(p, f"<i>Fig. {self.fig_no}: {caption}</i>", size=10)

    def eqs(self, *tex, fs=13):
        for t in tex: self.eqn(f"${t}$", fs)

    def eqn(self, tex, fs=13, scale=1.0): return super().eqn(tex.replace("\\frac", "\\dfrac").replace("\\sfrac", "\\frac"), 12.5 if fs == 13 else fs, scale)

    def derivation(self, title, steps):
        super().derivation(title, [("eq", f"${s}$") if "\\" in s else s for s in steps])

    def det(self, lhs, rows, rhs=""):
        """lhs = | 3 x 3 determinant | rhs, all entries mathtext"""
        import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
        plt.rcParams["mathtext.fontset"] = "stix"; f = plt.figure(figsize=(6.6, 0.95)); w = 0.62; x0 = 0.05 + 0.105 * len(re.sub(r"\\\\[a-z]+|[{}\\s$]", "", lhs))
        f.text(0.02, 0.5, f"${lhs}$", fontsize=13, va="center"); y = [0.84, 0.5, 0.16]; xs = [(x0 + 0.38 + w * j) / 6.6 for j in range(3)]
        for r, row in enumerate(rows):
            for c, v in enumerate(row): f.text(xs[c], y[r], f"${v}$", fontsize=13, va="center", ha="center")
        for x in (xs[0] - 0.33 / 6.6, xs[2] + 0.33 / 6.6): f.add_artist(plt.Line2D([x, x], [0.02, 0.98], color="k", lw=1))
        if rhs: f.text(xs[2] + 0.45 / 6.6, 0.5, f"${rhs}$", fontsize=13, va="center")
        path = os.path.join(tempfile.mkdtemp(), "d.png"); f.savefig(path, dpi=300, bbox_inches="tight", pad_inches=0.02, transparent=True); plt.close(f)
        from PIL import Image
        p = self.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(2); p.add_run().add_picture(path, width=Cm(min(Image.open(path).size[0] / 300 * 2.54, 16.5)))

    def qa(self, items):
        """items: (label + question, answer or list of answer lines)"""
        for q, a in items:
            self.para("<b>" + q + "</b>", before=3, after=0.5, keep=True)
            for ln in ([a] if isinstance(a, str) else a):
                self.eqs(ln) if "\\" in ln else self.para(("<b>Ans.</b> " if ln is (a if isinstance(a, str) else a[0]) else "") + ln, indent=0.6, after=1)

    def tbl(self, rows, widths): self.table(rows, widths=widths); self.shade_header()


def finish(N, folder, title, cov):
    """coverage + leftover-markup check + save + PDF page count + contact sheets of every page"""
    N.coverage(cov); left = [l for l in N.text().split("\n") if re.search(r"[\^_]|</?(sub|sup|b|i)>|\?\?|&[a-z]+;|\\[a-z]", l)]
    assert not left, left[:5]
    docx = os.path.join(ROOT, "NOTES", folder, folder + "_Notes.docx"); docx, pdf = N.save(docx, title); d = tempfile.mkdtemp(dir=SCR)
    subprocess.run(["pdftoppm", "-r", "72", "-png", pdf, d + "/p"], check=True)
    from PIL import Image
    fs = sorted(os.listdir(d)); print(folder, len(fs), "pages,", N.fig_no, "figures"); out = []
    for k in range(0, len(fs), 8):
        ims = [Image.open(f"{d}/{f}") for f in fs[k:k + 8]]; w, h = ims[0].size; sh = Image.new("RGB", (4 * w, h * ((len(ims) + 3) // 4)), "white")
        for i, im in enumerate(ims): sh.paste(im, ((i % 4) * w, (i // 4) * h))
        sh.save(f"{SCR}/{folder[:8]}_{k // 8}.png"); print(f"{SCR}/{folder[:8]}_{k // 8}.png")
