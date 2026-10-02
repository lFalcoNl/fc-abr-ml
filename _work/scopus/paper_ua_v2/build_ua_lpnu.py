#!/usr/bin/env python3
"""Build the Ukrainian article to the Lviv Polytechnic "Computer Systems and Networks"
(science.lpnu.ua/uk/cds) formatting rules, Option B of the advisor's brief:

  Times New Roman 11 pt, line spacing 1.1, justified, first-line indent 1 cm,
  A4, mirrored margins inner 1.8 cm / outer 2.5 cm, top 2 cm, bottom 2.7 cm,
  illustrations inline as PNG at >= 150 dpi, minimum 10 references.

Equations are native Word objects, reusing the OMML primitives already validated in
the English twins, so the two language versions carry identical mathematics.

Run: .venv-ml/bin/python3 _work/scopus/paper_ua_v2/build_ua_lpnu.py
"""
import importlib.util
import os
import re
import sys

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
MD = os.path.join(ROOT, "_work/scopus/paper_ua_v2/paper_ua_lpnu.md")
OUT = os.path.join(ROOT, "scopus/final_versions/Makohon_ABR_UA_LPNU_20260919.docx")
FONT, PT = "Times New Roman", 11.0

# reuse the equation primitives from the English builder: identical mathematics
spec = importlib.util.spec_from_file_location(
    "twins", os.path.join(ROOT, "_work/v4/build_twins_v4.py"))
twins = importlib.util.module_from_spec(spec)
sys.modules["twins"] = twins
spec.loader.exec_module(twins)
EQ, omath_para = twins.EQ, twins.omath_para


def setup(doc):
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    s.left_margin, s.right_margin = Cm(1.8), Cm(2.5)      # inner / outer
    s.top_margin, s.bottom_margin = Cm(2.0), Cm(2.7)
    # mirrored margins, so "inner" and "outer" hold on both recto and verso
    settings = doc.settings.element
    if settings.find(qn("w:mirrorMargins")) is None:
        settings.append(OxmlElement("w:mirrorMargins"))
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(PT)
    st.font.color.rgb = RGBColor(0, 0, 0)
    pf = st.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = 1.1
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.first_line_indent = Cm(1.0)


def _runs(par, text, size=PT, bold=False):
    for tok in re.split(r"(\*\*[^*]+\*\*)", text):
        if not tok:
            continue
        r = par.add_run(tok[2:-2] if tok.startswith("**") else tok)
        r.bold = True if tok.startswith("**") else bold
        r.font.name = FONT
        r.font.size = Pt(size)
        r.font.color.rgb = RGBColor(0, 0, 0)


def para(doc, text="", indent=True, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
         bold=False, size=PT, space_before=0):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(1.0 if indent else 0)
    p.paragraph_format.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    if text:
        _runs(p, text, size=size, bold=bold)
    return p


def build():
    doc = Document()
    setup(doc)
    lines = open(MD, encoding="utf-8").read().split("\n")
    i, last = 0, None
    while i < len(lines):
        ln = lines[i].rstrip()
        s = ln.strip()

        m = re.match(r"^<!--\s*OMML:(\w+)( REPLACES_PREV)?\s*-->$", s)
        if m:
            if m.group(2) and last is not None:
                last._p.getparent().remove(last._p)     # drop the plain-text stand-in
                last = None
            if m.group(1) in EQ:
                p = doc.add_paragraph()
                p.paragraph_format.first_line_indent = Cm(0)
                p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
                p._p.append(parse_xml(omath_para(EQ[m.group(1)])))
            i += 1
            continue
        if s.startswith("<!--"):
            while i < len(lines) and "-->" not in lines[i]:
                i += 1
            i += 1
            continue

        # markdown table
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[-: |]+\|\s*$", lines[i + 1]):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not re.match(r"^\s*\|[-: |]+\|\s*$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            ncol = max(len(r) for r in rows)
            tbl = doc.add_table(rows=0, cols=ncol)
            tbl.style = "Table Grid"
            for ri, row in enumerate(rows):
                cells = tbl.add_row().cells
                for ci in range(ncol):
                    cp = cells[ci].paragraphs[0]
                    cp.paragraph_format.first_line_indent = Cm(0)
                    cp.paragraph_format.alignment = (
                        WD_ALIGN_PARAGRAPH.CENTER if ri == 0 else WD_ALIGN_PARAGRAPH.LEFT)
                    _runs(cp, row[ci] if ci < len(row) else "", size=PT - 1, bold=(ri == 0))
            para(doc, "", indent=False)
            last = None
            continue

        if not s:
            i += 1
            continue

        im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", s)
        if im:
            cap, path = im.group(1), im.group(2)
            img = os.path.normpath(os.path.join(os.path.dirname(MD), path))
            p = doc.add_paragraph()
            p.paragraph_format.first_line_indent = Cm(0)
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            # inline with text, sized to the 16.7 cm text column.
            #
            # The two block diagrams were at 11.5 cm, which ENLARGES them: they are drawn
            # 3.1 in wide, so 11.5 cm is a 1.44x blow-up and their 9 pt labels printed at
            # 12.9 pt, larger than the 11 pt body text, while the pair cost 1.37 pages of a
            # 12-page cap. At 9.5 cm the labels still print at 10.9 pt, body-text size and
            # legible in grayscale, and the pair gives back about a fifth of a page.
            #
            # The screenshot and the charts are a different case and are NOT shrunk further:
            # the charts are drawn 13.6 in wide and embedded at 9 cm, so their labels are
            # already down at about 2.7 pt and the fix there is to redraw them at their
            # printed size, not to scale them again.
            width = 9.5 if "_bw" in path else (8.5 if "fig_player" in path else 9.0)
            p.add_run().add_picture(img, width=Cm(width))
            c = doc.add_paragraph()
            c.paragraph_format.first_line_indent = Cm(0)
            c.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            c.paragraph_format.space_after = Pt(6)
            _runs(c, cap, size=PT - 1)
            last = None
            i += 1
            continue

        h = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if h:
            lvl, txt = len(h.group(1)), h.group(2)
            p = para(doc, txt, indent=False,
                     align=WD_ALIGN_PARAGRAPH.CENTER if lvl == 1 else WD_ALIGN_PARAGRAPH.LEFT,
                     bold=True, size=PT + (1 if lvl == 1 else 0), space_before=8)
            last = p
            i += 1
            continue

        lm = re.match(r"^\s*(\d+\.)\s+(.*)$", ln)
        if lm:
            p = para(doc, lm.group(1) + " " + lm.group(2))
            last = p
            i += 1
            continue

        if ln.startswith("    "):
            p = para(doc, s, indent=False, align=WD_ALIGN_PARAGRAPH.CENTER)
            last = p
            i += 1
            continue

        # join hard-wrapped source lines into one logical paragraph
        buf = [s]
        while i + 1 < len(lines):
            nx = lines[i + 1]
            ns = nx.strip()
            if (not ns or ns.startswith(("|", "#", "!", "<!--"))
                    or re.match(r"^\s*\d+\.\s+", nx) or nx.startswith("    ")):
                break
            buf.append(ns)
            i += 1
        last = para(doc, " ".join(buf))
        i += 1

    doc.save(OUT)
    return OUT


def verify(path):
    d = Document(path)
    xml = d.element.xml
    text = "\n".join(p.text for p in d.paragraphs)
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                text += "\n" + c.text
    problems = []

    # Every prose paragraph of the source must survive into the document. The
    # REPLACES_PREV marker deletes the paragraph BEFORE it, to remove a plain-text
    # equation stand-in; when the stand-in sat AFTER the marker instead, the builder
    # silently deleted the prose. Three paragraphs vanished that way, including the
    # one defining every symbol in the formulas and the words "Теорема 1. За
    # припущення обмінюваності", which left the probability bound stated without its
    # hypothesis. A reader of the shipped file could not have known.
    import re as _re
    _src = open(MD, encoding="utf-8").read()
    # A block is prose unless it is a table row, an image, a heading, a comment, or
    # an indented plain-text equation stand-in, which REPLACES_PREV deletes on purpose.
    # Test the RAW block for the indent and the stripped one for the rest: stripping
    # first hides the indent, and not stripping hides a heading after a blank line.
    _paras = []
    for _raw in _src.split("\n\n"):
        if _raw.lstrip("\n").startswith("    "):
            continue
        _y = _raw.strip()
        if _y and not _y.startswith(("|", "!", "#", "<!--")):
            _paras.append(_y)
    _lost = [x for x in _paras
             if _re.sub(r"\*\*|\*|`", "", x)[:60].strip() not in text]
    for _x in _lost:
        problems.append("paragraph lost in rendering: " + " ".join(_x.split())[:70])

    s = d.sections[0]
    for name, got, want in (("left/inner", s.left_margin.cm, 1.8), ("right/outer", s.right_margin.cm, 2.5),
                            ("top", s.top_margin.cm, 2.0), ("bottom", s.bottom_margin.cm, 2.7),
                            ("page width", s.page_width.cm, 21.0), ("page height", s.page_height.cm, 29.7)):
        if abs(got - want) > 0.02:
            problems.append(f"{name} margin {got:.2f} != {want}")
    n = d.styles["Normal"]
    if n.font.name != FONT or abs(n.font.size.pt - PT) > 0.01:
        problems.append(f"base font {n.font.name} {n.font.size.pt}")
    if abs(n.paragraph_format.line_spacing - 1.1) > 0.001:
        problems.append("line spacing")
    if "mirrorMargins" not in d.settings.element.xml:
        problems.append("mirrored margins not set")
    for bad in ("<!--", "OMML:", "—", "–", "```"):
        if bad in text:
            problems.append(f"leaked {bad!r}")
    return {"path": os.path.basename(path), "paragraphs": len(d.paragraphs),
            "tables": len(d.tables), "images": len(d.inline_shapes),
            "equations": xml.count("<m:oMath>"), "problems": problems}


if __name__ == "__main__":
    out = build()
    rep = verify(out)
    print(rep)
    sys.exit(1 if rep["problems"] else 0)
