#!/usr/bin/env python3
"""Minimal, dependency-light Markdown -> .docx converter for the publication drafts.
Handles: # / ## / ### / #### headings, paragraphs, **bold** + *italic* inline,
markdown pipe-tables, '-'/'*'/'1.' lists, '>' blockquotes. Sets an academic base font.
Usage: python scripts/md_to_docx.py <in.md> <out.docx> [base_font] [base_pt]
"""
import sys, re, os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

IN, OUT = sys.argv[1], sys.argv[2]
FONT = sys.argv[3] if len(sys.argv) > 3 else "Times New Roman"
PT   = float(sys.argv[4]) if len(sys.argv) > 4 else 11.0

doc = Document()
st = doc.styles["Normal"]; st.font.name = FONT; st.font.size = Pt(PT)
# Built-in Heading styles ship blue + theme fonts; force base font, black, bold
for _hname, _hsize in (("Heading 1", 14), ("Heading 2", 12.5),
                       ("Heading 3", 11.5), ("Heading 4", 11)):
    _hs = doc.styles[_hname]
    _hs.font.name = FONT; _hs.font.size = Pt(_hsize); _hs.font.bold = True
    _hs.font.color.rgb = RGBColor(0, 0, 0)

def enforce_base_font_black(document):
    """Run-level override everywhere: base font (theme attrs stripped) + black."""
    def paras(d):
        for p in d.paragraphs: yield p
        for t in d.tables:
            for row in t.rows:
                for c in row.cells:
                    for p in c.paragraphs: yield p
    for p in paras(document):
        for run in p.runs:
            rpr = run._element.get_or_add_rPr()
            rf = rpr.get_or_add_rFonts()
            for a in ("asciiTheme", "hAnsiTheme", "cstheme", "eastAsiaTheme"):
                rf.attrib.pop(qn(f"w:{a}"), None)
            for a in ("ascii", "hAnsi", "cs"):
                rf.set(qn(f"w:{a}"), FONT)
            col = rpr.find(qn("w:color"))
            if col is not None:
                col.attrib.pop(qn("w:themeColor"), None)
                col.set(qn("w:val"), "000000")
            else:
                run.font.color.rgb = RGBColor(0, 0, 0)

def add_runs(par, text):
    """Render inline **bold** and *italic* into runs."""
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok: continue
        if tok.startswith("**") and tok.endswith("**"):
            r = par.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and tok.endswith("*"):
            r = par.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = par.add_run(tok[1:-1]); r.font.name = FONT
        else:
            par.add_run(tok)

lines = open(IN, encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    ln = lines[i].rstrip()
    # HTML comments (evidence anchors, OMML markers): never rendered
    if ln.strip().startswith("<!--"):
        while i < len(lines) and "-->" not in lines[i]:
            i += 1
        i += 1; continue
    # horizontal rule
    if re.match(r"^\s*---+\s*$", ln):
        i += 1; continue
    # fenced code block (e.g. Algorithm listings) -> monospace paragraphs
    if ln.strip().startswith("```"):
        i += 1
        while i < len(lines) and not lines[i].strip().startswith("```"):
            par = doc.add_paragraph()
            par.paragraph_format.space_after = Pt(0)
            par.paragraph_format.left_indent = Pt(12)
            r = par.add_run(lines[i].rstrip() or " ")
            r.font.name = FONT; r.font.size = Pt(PT - 2)
            i += 1
        i += 1; continue
    # markdown table block
    if ln.strip().startswith("|") and i+1 < len(lines) and re.match(r"^\s*\|[-: |]+\|\s*$", lines[i+1]):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            if not re.match(r"^\s*\|[-: |]+\|\s*$", lines[i]):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
            i += 1
        if rows:
            ncol = max(len(r) for r in rows)
            tbl = doc.add_table(rows=0, cols=ncol); tbl.style = "Table Grid"
            for ri, r in enumerate(rows):
                cells = tbl.add_row().cells
                for ci in range(ncol):
                    cells[ci].text = r[ci] if ci < len(r) else ""
                    for p in cells[ci].paragraphs:
                        for run in p.runs:
                            run.font.size = Pt(PT-1)
                            if ri == 0: run.bold = True
        continue
    if not ln.strip():
        i += 1; continue
    im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", ln.strip())
    if im:
        caption, path = im.group(1), im.group(2)
        img_path = path if os.path.isabs(path) else os.path.join(os.path.dirname(os.path.abspath(IN)), path)
        if os.path.exists(img_path):
            par = doc.add_paragraph(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
            par.add_run().add_picture(img_path, width=Inches(6.2))
            if caption:
                cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = cap.add_run(caption); r.italic = True; r.font.size = Pt(PT - 1)
        else:
            par = doc.add_paragraph(); add_runs(par, f"[MISSING IMAGE: {path}]")
        i += 1; continue
    m = re.match(r"^(#{1,4})\s+(.*)$", ln)
    if m:
        lvl = len(m.group(1))
        h = doc.add_heading(level=min(lvl, 4)); add_runs(h, m.group(2))
        i += 1; continue
    if ln.strip().startswith(">"):
        par = doc.add_paragraph(); par.paragraph_format.left_indent = Pt(18)
        add_runs(par, ln.strip()[1:].strip());
        for r in par.runs: r.italic = True
        i += 1; continue
    lm = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", ln)
    if lm:
        style = "List Number" if re.match(r"\d+\.", lm.group(1)) else "List Bullet"
        par = doc.add_paragraph(style=style); add_runs(par, lm.group(2))
        i += 1; continue
    # plain text: join hard-wrapped source lines into one logical paragraph
    buf = [ln.strip()]
    while i + 1 < len(lines):
        nxt = lines[i + 1]; ns = nxt.strip()
        if (not ns or ns.startswith(("|", "#", ">", "```", "![", "<!--"))
                or re.match(r"^\s*---+\s*$", nxt)
                or re.match(r"^\s*([-*]|\d+\.)\s+", nxt)
                or nxt.startswith("    ")):
            break
        buf.append(ns); i += 1
    par = doc.add_paragraph(); add_runs(par, " ".join(buf))
    i += 1

enforce_base_font_black(doc)
doc.save(OUT)
print(f"wrote {OUT}")
