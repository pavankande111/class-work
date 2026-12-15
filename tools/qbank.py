"""Gurukul Classes question-bank builder (Word + PDF).  Format: see instructions.md."""
import os, re, subprocess, tempfile
import numpy as np
from PIL import Image
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement, parse_xml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO = os.path.join(ROOT, "assets", "gurukul-logo.jpg")
FONT, SIZE = "Times New Roman", 11.5
BLUE, ORANGE = RGBColor(0x44, 0x6A, 0xB3), RGBColor(0xE3, 0x6C, 0x0A)
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
TOK = re.compile(r"(<b>.*?</b>|<i>.*?</i>|<sub>.*?</sub>|<sup>.*?</sup>)")


def make_watermark(logo=LOGO, out=None, opacity=0.20):
    out = out or os.path.join(tempfile.gettempdir(), "gurukul_watermark.png")
    im = Image.open(logo).convert("RGB"); a = np.asarray(im).astype(float)
    ys, xs = np.where(a.min(axis=2) < 235)
    im = im.crop((xs.min() - 10, ys.min() - 10, xs.max() + 10, ys.max() + 10)); a = np.asarray(im).astype(float)
    alpha = np.clip((255 - a.min(axis=2)) * 1.6, 0, 255) * opacity
    Image.fromarray(np.dstack([a, alpha]).astype(np.uint8), "RGBA").save(out)
    return out


class Paper:
    def __init__(self, subject, chapter, class_label="10", logo=LOGO, kind="TEST", tag="WPQ"):
        self.kind, self.tag = kind, tag
        self.doc = Document(); self.n = 0
        d = self.doc
        st = d.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(SIZE)
        rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn("w:rFonts"))
        if rf is None: rf = OxmlElement("w:rFonts"); rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"): rf.set(qn(a), FONT)
        pf = st.paragraph_format; pf.space_after = Pt(2); pf.space_before = Pt(0); pf.line_spacing = 1.08
        sec = self.sec = d.sections[0]
        sec.page_width, sec.page_height = Cm(21), Cm(29.7)
        sec.left_margin = sec.right_margin = Cm(2.0); sec.top_margin = sec.bottom_margin = Cm(1.8)
        sec._sectPr.find(qn("w:pgMar")).addnext(parse_xml(
            f'<w:pgBorders xmlns:w="{W}" w:offsetFrom="page">' + "".join(
                f'<w:{s} w:val="single" w:sz="6" w:space="24" w:color="7F7F7F"/>' for s in ("top", "left", "bottom", "right")) + "</w:pgBorders>"))
        self._header(subject, chapter, class_label)
        self._watermark(make_watermark(logo))

    # ---------- text helpers ----------
    def _run(self, r, bold=False, italic=False, sub=False, sup=False, size=None, color=None):
        r.font.name = FONT; r._element.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), FONT)
        r.bold = bold or None; r.italic = italic or None
        if sub: r.font.subscript = True
        if sup: r.font.superscript = True
        if size: r.font.size = Pt(size)
        if color is not None: r.font.color.rgb = color

    def rich(self, p, text, bold=False, size=None, color=None):
        """Inline markup <b> <i> <sub> <sup>; tags may be nested."""
        on = {"b": 0, "i": 0, "sub": 0, "sup": 0}
        for part in re.split(r"(</?(?:b|i|sub|sup)>)", text):
            if not part: continue
            m = re.fullmatch(r"<(/?)(b|i|sub|sup)>", part)
            if m: on[m.group(2)] += -1 if m.group(1) else 1; continue
            r = p.add_run(part)
            self._run(r, bold=bold or on["b"] > 0, italic=on["i"] > 0, sub=on["sub"] > 0, sup=on["sup"] > 0, size=size, color=color)

    def para(self, text="", bold=False, align=None, indent=0, after=2, before=0, keep=False, size=None):
        p = self.doc.add_paragraph(); self.rich(p, text, bold=bold, size=size)
        pf = p.paragraph_format; pf.left_indent = Cm(indent); pf.space_after = Pt(after); pf.space_before = Pt(before)
        if keep: pf.keep_with_next = True
        if align is not None: p.alignment = align
        return p

    # ---------- header / watermark ----------
    def _header(self, subject, chapter, class_label):
        p = self.para(align=WD_ALIGN_PARAGRAPH.CENTER, after=0)
        self._run(p.add_run("GURUKUL CLASSES"), bold=True, size=19, color=BLUE)
        p = self.para(align=WD_ALIGN_PARAGRAPH.CENTER, after=2)
        self._run(p.add_run(self.kind), bold=True, size=13, color=ORANGE)
        t = self.doc.add_table(rows=1, cols=3); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
        for i, w in enumerate((4.0, 6.2, 6.8)): t.columns[i].width = Cm(w); t.rows[0].cells[i].width = Cm(w)
        c = t.rows[0].cells
        for cell, al in zip(c, (WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.RIGHT)):
            cell.paragraphs[0].alignment = al; cell.paragraphs[0].paragraph_format.space_after = Pt(0)
        p = c[0].paragraphs[0]
        self._run(p.add_run(f"CLASS:-{class_label}"), bold=True, size=11); self._run(p.add_run("TH"), bold=True, sup=True, size=11)
        self._run(c[1].paragraphs[0].add_run(subject), bold=True, size=11)
        self._run(c[2].paragraphs[0].add_run(f"{self.tag}-{chapter}"), bold=True, size=11)
        p = self.para(after=4)
        p._p.get_or_add_pPr().append(parse_xml(f'<w:pBdr xmlns:w="{W}"><w:bottom w:val="single" w:sz="8" w:space="2" w:color="E36C0A"/></w:pBdr>'))

    def _watermark(self, img, width_cm=13.5):
        hp = self.sec.header.paragraphs[0]; run = hp.add_run(); run.add_picture(img, width=Cm(width_cm))
        inl = run._r.find(".//" + qn("wp:inline"))
        ext, docPr, cnv, gr = (inl.find(qn(x)) for x in ("wp:extent", "wp:docPr", "wp:cNvGraphicFramePr", "a:graphic"))
        anc = parse_xml(f'<wp:anchor xmlns:wp="{WP}" distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="1" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">'
                        '<wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:align>center</wp:align></wp:positionH>'
                        '<wp:positionV relativeFrom="page"><wp:align>center</wp:align></wp:positionV></wp:anchor>')
        anc.append(ext); anc.append(parse_xml(f'<wp:effectExtent xmlns:wp="{WP}" l="0" t="0" r="0" b="0"/>'))
        anc.append(parse_xml(f'<wp:wrapNone xmlns:wp="{WP}"/>')); anc.append(docPr); anc.append(cnv); anc.append(gr)
        inl.getparent().replace(inl, anc)

    # ---------- content API ----------
    def section(self, title):
        self.n = 0; self.para(title, bold=True, before=8, after=3, keep=True, size=12)

    def sub(self, title):
        p = self.para("", before=4, after=2, keep=True); self.rich(p, f"<i>{title}</i>", bold=True)

    def Q(self, text, opts=None, keep=False):
        self.n += 1
        p = self.doc.add_paragraph(); pf = p.paragraph_format; pf.space_after = Pt(2); pf.space_before = Pt(3)
        self._run(p.add_run(f"Q{self.n}. "), bold=True); self.rich(p, text)
        if opts or keep: pf.keep_with_next = True
        for i, o in enumerate(opts or []):
            op = self.doc.add_paragraph(); op.paragraph_format.left_indent = Cm(0.6); op.paragraph_format.space_after = Pt(0)
            self.rich(op, f"({'abcd'[i]}) {o}")
            if i < len(opts) - 1: op.paragraph_format.keep_with_next = True

    def parts(self, items, indent=1.0):
        for i, it in enumerate(items): self.para(it, indent=indent, after=1, keep=i < len(items) - 1)

    def picture(self, path, width_cm):
        p = self.doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after = Pt(3); p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(path, width=Cm(width_cm))

    def table(self, rows, widths=None, header=True, col_w=7.5):
        t = self.doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for i, row in enumerate(rows):
            for j, tx in enumerate(row):
                cell = t.rows[i].cells[j]; cell.width = Cm((widths or [col_w] * len(row))[j])
                pp = cell.paragraphs[0]; pp.paragraph_format.space_after = Pt(1); self.rich(pp, tx, bold=header and i == 0)
                if i < len(rows) - 1: pp.paragraph_format.keep_with_next = True
            trPr = t.rows[i]._tr.get_or_add_trPr(); trPr.append(parse_xml(f'<w:cantSplit xmlns:w="{W}"/>'))
        self.para("", after=2)

    def save(self, docx_path, title=""):
        os.makedirs(os.path.dirname(docx_path), exist_ok=True)
        self.doc.core_properties.title = title; self.doc.core_properties.author = "Gurukul Classes"
        self.doc.save(docx_path)
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", os.path.dirname(docx_path), docx_path],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return docx_path, docx_path[:-5] + ".pdf"
