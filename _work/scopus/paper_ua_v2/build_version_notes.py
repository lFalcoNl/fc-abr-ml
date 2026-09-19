#!/usr/bin/env python3
"""Render the advisor-facing UA/EN version note to .docx.

Kept in the repository rather than in a scratchpad so the note can be rebuilt
after any edit to UA_EN_VERSION_NOTES.md. Times New Roman throughout, black
text only, matching the house rule applied to every other deliverable.

Run: .venv-ml/bin/python3 _work/scopus/paper_ua_v2/build_version_notes.py
"""
import os
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
MD = os.path.join(ROOT, "_work/scopus/UA_EN_VERSION_NOTES.md")
OUT = os.path.join(ROOT, "_work/scopus/deliverables/UA_EN_version_notes.docx")
FONT, PT = "Times New Roman", 11.0


def style(doc):
    n = doc.styles["Normal"]
    n.font.name, n.font.size = FONT, Pt(PT)
    n.font.color.rgb = RGBColor(0, 0, 0)
    n.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    n.paragraph_format.line_spacing = 1.15
    n.paragraph_format.space_after = Pt(6)
    n.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    s = doc.sections[0]
    s.page_width, s.page_height = Cm(21.0), Cm(29.7)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(s, m, Cm(2.0))


def emit(doc, text, size=PT, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, after=6):
    """One paragraph, with **bold** spans resolved into separate runs."""
    p = doc.add_paragraph()
    p.paragraph_format.alignment = align
    p.paragraph_format.space_after = Pt(after)
    for i, chunk in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not chunk:
            continue
        r = p.add_run(chunk)
        r.font.name, r.font.size = FONT, Pt(size)
        r.font.color.rgb = RGBColor(0, 0, 0)
        r.font.bold = bold or (i % 2 == 1)
        r.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return p


def build():
    md = open(MD, encoding="utf-8").read()
    doc = Document()
    style(doc)

    # Join hard-wrapped source lines into real paragraphs, so Word does not
    # inherit the markdown line breaks as separate paragraphs.
    blocks, buf = [], []
    for line in md.split("\n"):
        if not line.strip():
            if buf:
                blocks.append(" ".join(buf))
                buf = []
        elif line.startswith("#") or line.startswith("|"):
            if buf:
                blocks.append(" ".join(buf))
                buf = []
            blocks.append(line)
        else:
            buf.append(line.strip())
    if buf:
        blocks.append(" ".join(buf))

    rows = []
    for b in blocks:
        if b.startswith("|"):
            rows.append(b)
            continue
        if rows:
            flush_table(doc, rows)
            rows = []
        if b.startswith("# "):
            emit(doc, b[2:], size=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, after=12)
        elif b.startswith("## "):
            emit(doc, b[3:], size=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, after=8)
        elif b.startswith("### "):
            emit(doc, b[4:], size=11, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, after=6)
        else:
            emit(doc, b)
    if rows:
        flush_table(doc, rows)

    doc.save(OUT)
    return doc


def flush_table(doc, rows):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    cells = [c for c in cells if not all(set(x) <= set("-: ") for x in c)]
    t = doc.add_table(rows=0, cols=len(cells[0]))
    t.style = "Table Grid"
    for i, row in enumerate(cells):
        wr = t.add_row().cells
        for j, val in enumerate(row[:len(cells[0])]):
            wr[j].text = ""
            p = wr[j].paragraphs[0]
            p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for k, chunk in enumerate(re.split(r"\*\*(.+?)\*\*", val)):
                if not chunk:
                    continue
                r = p.add_run(chunk)
                r.font.name, r.font.size = FONT, Pt(10)
                r.font.color.rgb = RGBColor(0, 0, 0)
                r.font.bold = (i == 0) or (k % 2 == 1)
                r.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    doc.add_paragraph()


def verify():
    """Refuse to ship a note that is not fully Times New Roman black."""
    d = Document(OUT)
    bad_font, bad_color = [], []
    for p in d.paragraphs:
        for r in p.runs:
            if r.font.name != FONT:
                bad_font.append(r.text[:30])
            if r.font.color.rgb is not None and str(r.font.color.rgb) != "000000":
                bad_color.append(r.text[:30])
    text = "\n".join(p.text for p in d.paragraphs)
    return {
        "path": os.path.basename(OUT),
        "paragraphs": len(d.paragraphs),
        "tables": len(d.tables),
        "non_tnr_runs": bad_font,
        "colored_runs": bad_color,
        "has_final_title": "Quality-Aware Cloud Streaming" in text,
        "em_dashes": text.count("—") + text.count("–"),
    }


if __name__ == "__main__":
    build()
    v = verify()
    print(v)
    assert not v["non_tnr_runs"] and not v["colored_runs"], "typography violation"
    assert v["has_final_title"], "the note does not carry the final title"
    assert v["em_dashes"] == 0, "em/en dash present"
