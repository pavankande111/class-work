import re
"""Gurukul Classes chapter-notes builder: same branding as qbank.Paper (header, watermark, border, TNR)."""
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from qbank import Paper, W, BLUE, ORANGE

BOX = {  # kind: (title colour hex, fill hex)
    "key": ("446AB3", "EAF1FB"), "board": ("2E7D32", "EAF6EA"), "exam": ("C0392B", "FDECEA"),
    "remember": ("E36C0A", "FFF4E5"), "def": ("5B3A8E", "F1ECF8"),
    "ex": ("1F6F78", "E8F6F7"), "act": ("7F6000", "FFF9E0"), "deriv": ("2F5597", "F4F7FC"),
}


class Notes(Paper):
    def __init__(self, subject, chapter, class_label="10", **kw):
        super().__init__(subject, chapter, class_label=class_label, kind="NOTES", tag="NOTES", **kw)
        self.fig_no = 0

    def title(self, text, sub=None):
        p = self.para("", align=WD_ALIGN_PARAGRAPH.CENTER, before=2, after=1)
        self._run(p.add_run(text), bold=True, size=15, color=BLUE)
        if sub:
            p = self.para("", align=WD_ALIGN_PARAGRAPH.CENTER, after=4); self._run(p.add_run(sub), italic=True, size=10.5)

    def h1(self, text):
        """Numbered topic heading: coloured bar."""
        t = self.doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.rows[0].cells[0]; c.width = Cm(17)
        c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd xmlns:w="{W}" w:val="clear" w:color="auto" w:fill="446AB3"/>'))
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1); p.paragraph_format.space_before = Pt(1); p.paragraph_format.keep_with_next = True
        self._run(p.add_run(text), bold=True, size=12.5, color=RGBColor(0xFF, 0xFF, 0xFF))
        self.para("", after=0, keep=True, size=3)

    def h2(self, text):
        p = self.para("", before=4, after=1, keep=True); self.rich(p, "▸ " + text, bold=True, size=12, color=ORANGE)

    def bullets(self, items, indent=0.5, sym="•"):
        for i, it in enumerate(items):
            p = self.doc.add_paragraph(); pf = p.paragraph_format
            pf.left_indent = Cm(indent + 0.45); pf.first_line_indent = Cm(-0.45); pf.space_after = Pt(1)
            self._run(p.add_run(f"{sym} " if sym else f"{i + 1}. "), bold=not sym); self.rich(p, it)

    def numbered(self, items, indent=0.5):
        self.bullets(items, indent, sym=None)

    def box(self, kind, heading, lines):
        """Shaded callout. kind in BOX. lines: list of rich strings (each a bullet) or one string."""
        col, fill = BOX[kind]
        t = self.doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = t.rows[0].cells[0]; c.width = Cm(17)
        tcPr = c._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:shd xmlns:w="{W}" w:val="clear" w:color="auto" w:fill="{fill}"/>'))
        tcPr.append(parse_xml(f'<w:tcBorders xmlns:w="{W}">' + "".join(
            f'<w:{s} w:val="single" w:sz="{18 if s == "left" else 6}" w:color="{col}"/>' for s in ("top", "left", "bottom", "right")) + '</w:tcBorders>'))
        t.rows[0]._tr.get_or_add_trPr().append(parse_xml(f'<w:cantSplit xmlns:w="{W}"/>'))
        p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(1)
        self._run(p.add_run(heading), bold=True, size=11.5, color=RGBColor.from_string(col))
        for ln in ([lines] if isinstance(lines, str) else lines):
            q = c.add_paragraph(); q.paragraph_format.space_after = Pt(0.5)
            q.paragraph_format.left_indent = Cm(0.45); q.paragraph_format.first_line_indent = Cm(-0.45)
            self._run(q.add_run("• " if not isinstance(lines, str) else "")); self.rich(q, ln)
        self.para("", after=1, size=4)

    def figure(self, path, width_cm, caption):
        self.fig_no += 1
        self.picture(path, width_cm)
        p = self.para("", align=WD_ALIGN_PARAGRAPH.CENTER, after=4)
        self._run(p.add_run(f"Fig. {self.fig_no}: {caption}"), italic=True, size=10)

    def shade_header(self, fill="DCE6F5"):
        """Shade the first row of the last table added."""
        t = self.doc.tables[-1]
        for c in t.rows[0].cells:
            c._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd xmlns:w="{W}" w:val="clear" w:color="auto" w:fill="{fill}"/>'))

    def table(self, rows, widths=None, header=True, col_w=7.5):
        super().table(rows, widths, header, col_w)
        t = self.doc.tables[-1]; t.autofit = False
        ws = widths or [col_w] * len(rows[0])
        grid = t._tbl.tblGrid
        for gc, w in zip(grid.findall(f"{{{W}}}gridCol"), ws): gc.set(f"{{{W}}}w", str(int(w * 567)))
        tblPr = t._tbl.tblPr
        tblPr.append(parse_xml(f'<w:tblLayout xmlns:w="{W}" w:type="fixed"/>'))

    def mcqs(self, items):
        """items: (question, [4 options], answer letter). Answer key printed at end by answer_key()."""
        self._key = getattr(self, "_key", [])
        for q, opts, ans in items:
            self.Q(q, keep=True); self._key.append(ans)
            p = self.doc.add_paragraph(); p.paragraph_format.left_indent = Cm(0.6); p.paragraph_format.space_after = Pt(2)
            lab = [f"({'abcd'[i]}) {o}" for i, o in enumerate(opts)]
            if max(len(re.sub(r"<[^>]+>", "", o)) for o in opts) <= 17:
                for k in (4.8, 9.0, 13.2): p.paragraph_format.tab_stops.add_tab_stop(Cm(k))
                self.rich(p, "\t".join(lab))
            else:  # long options: 2 per line
                p.paragraph_format.tab_stops.add_tab_stop(Cm(9.0)); self.rich(p, lab[0] + "\t" + lab[1])
                r = p.add_run(); r.add_break(); self.rich(p, lab[2] + "\t" + lab[3])

    def answer_key(self):
        self.para("Answer key: " + "   ".join(f"{i + 1}–({a})" for i, a in enumerate(self._key)), bold=True, before=4)

    # ---------- equations, examples, coverage ----------
    def eqn(self, tex, fs=13, scale=1.0):
        """Display equation rendered from matplotlib mathtext, e.g. r'$F = G\\frac{m_1 m_2}{r^2}$'."""
        import matplotlib; matplotlib.use("Agg")
        import matplotlib.pyplot as plt, tempfile, os
        plt.rcParams["mathtext.fontset"] = "stix"
        f = plt.figure(figsize=(0.01, 0.01)); f.text(0, 0, tex, fontsize=fs)
        path = os.path.join(tempfile.mkdtemp(), "eq.png")
        f.savefig(path, dpi=300, bbox_inches="tight", pad_inches=0.03, transparent=True); plt.close(f)
        from PIL import Image
        w = Image.open(path).size[0] / 300 * 2.54 * scale
        p = self.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2); p.paragraph_format.space_before = Pt(1)
        p.add_run().add_picture(path, width=Cm(min(w, 16.5)))
        return p

    def example(self, q, steps, ans=None):
        """Solved example box: question, solution lines, boxed answer."""
        self.box("ex", "Solved example", ["<b>Q.</b> " + q] + steps + ([f"<b>Answer: {ans}</b>"] if ans else []))

    def activity(self, title, lines):
        self.box("act", "Activity: " + title, lines)

    def derivation(self, title, steps):
        """steps: list of str (rich text) or ('eq', tex) tuples."""
        self.h2(title)
        for i, st in enumerate(steps):
            if isinstance(st, tuple): self.eqn(st[1])
            else: self.para(st, indent=0.5, after=1, keep=i < len(steps) - 1)

    def text(self):
        out = [p.text for p in self.doc.paragraphs]
        for t in self.doc.tables:
            for row in t.rows:
                for c in row.cells: out.append(c.text)
        return "\n".join(out)

    def coverage(self, keywords):
        """Assert every keyword (case-insensitive) from the textbook chapter appears in the notes."""
        txt = self.text().lower()
        missing = [k for k in keywords if k.lower() not in txt]
        assert not missing, f"coverage: missing {missing}"
        print(f"coverage OK: {len(keywords)} textbook terms present")
