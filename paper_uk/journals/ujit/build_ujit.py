#!/usr/bin/env python3
"""Build stattia_fcabr_ujit.docx and .pdf from stattia_fcabr_ujit.md in the layout of the
"Український журнал інформаційних технологій" (UJIT, Lviv Polytechnic).

The journal's own template (vymogydooformlennyastattiukrmovoyu20261.doc, converted once with LibreOffice to
_src/tpl_uk_conv/*.docx) is the pandoc reference document, so its paragraph styles (Txt, Zag_2, Zag_3, Zag_4, _UDK,
_UDK-en, Txt_t, Txt_p, Txt_w, Tab_z, Rys_z) are used by name. Direct formatting follows the author instructions
(https://science.lpnu.ua/uk/ujit/instrukciya-dlya-avtoriv) and the template: A4, margins 2 cm on all sides,
Times New Roman 14 pt, line spacing 1.5, first-line indent 1.5 cm, justified; section headings bilingual, bold,
centred; captions bilingual, 13 pt bold italic, centred (table caption above, figure caption below); table text 13 pt;
formulas centred with the number at the right margin.

Usage: python3 build_ujit.py [--table-spacing 1.0]   (needs pandoc, python-docx, LibreOffice)"""

from __future__ import annotations

import io
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent  # paper_uk: figures/ are resolved from here
SRC = HERE / "stattia_fcabr_ujit.md"
OUT = HERE / "stattia_fcabr_ujit.docx"
TEMPLATE = next((HERE / "_src" / "tpl_uk_conv").glob("*.docx"))
FONT = "Times New Roman"
TEXT_W = 9638  # twips: 210 - 2 * 20 = 170 mm
J, C, L, R = (WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT,
              WD_ALIGN_PARAGRAPH.RIGHT)
TABLE_SPACING = float(sys.argv[sys.argv.index("--table-spacing") + 1]) if "--table-spacing" in sys.argv else 1.0
MISSING = {"FirstParagraph": "First Paragraph", "BodyText": "Body Text", "Compact": "Compact",
           "CaptionedFigure": "Captioned Figure", "ImageCaption": "Image Caption", "TableCaption": "Table Caption"}


def set_runs(p, size=None, bold=None, italic=None, font=FONT):
    for r in p.runs:
        if size is not None:
            r.font.size = Pt(size)
        if bold is not None:
            r.font.bold = bold
        if italic is not None:
            r.font.italic = italic
        r.font.name = font
        rpr = r._r.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.insert(0, rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), font)


def fmt(p, align=None, left=0.0, first=0.0, before=0, after=0, line=1.5, keep=False):
    pf = p.paragraph_format
    if align is not None:
        pf.alignment = align
    pf.left_indent, pf.right_indent, pf.first_line_indent = Cm(left), Cm(0), Cm(first)
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.line_spacing = line
    pf.keep_with_next = keep


def tabs(p, stops):
    ppr = p._p.get_or_add_pPr()
    for old in ppr.findall(qn("w:tabs")):
        ppr.remove(old)
    el = OxmlElement("w:tabs")
    for kind, pos in stops:
        t = OxmlElement("w:tab")
        t.set(qn("w:val"), kind)
        t.set(qn("w:pos"), str(pos))
        el.append(t)
    succ = [qn(f"w:{x}") for x in ("suppressAutoHyphens", "kinsoku", "wordWrap", "overflowPunct", "topLinePunct",
                                   "autoSpaceDE", "autoSpaceDN", "bidi", "adjustRightInd", "snapToGrid", "spacing",
                                   "ind", "contextualSpacing", "mirrorIndents", "suppressOverlap", "jc", "textDirection",
                                   "textAlignment", "textboxTightWrap", "outlineLvl", "divId", "cnfStyle", "rPr",
                                   "sectPr", "pPrChange")]
    nxt = next((c for c in ppr if c.tag in succ), None)
    if nxt is not None:
        nxt.addprevious(el)
    else:
        ppr.append(el)


def col_widths(t, size):
    """Each column gets at least its longest word; the rest of the width goes where it saves most wrapped lines."""
    pad = 120
    body, head = size * 20 * 0.52, size * 20 * 0.56
    rows = [[c.text for c in r.cells] for r in t.rows]
    ncol = len(rows[0])
    tw = [[(head if i == 0 else body) * len(c) for c in r] for i, r in enumerate(rows)]
    mins = [max((head if i == 0 else body) * len(w) for i, r in enumerate(rows) for w in (r[j].split() or [""])) + pad
            for j in range(ncol)]
    nats = [max(max(r[j] for r in tw) + pad, mins[j]) for j in range(ncol)]
    if sum(mins) >= TEXT_W:
        return [int(TEXT_W * m / sum(mins)) for m in mins]
    if sum(nats) <= TEXT_W:
        return [int(TEXT_W * x / sum(nats)) for x in nats]

    def lines(ws):
        return sum(max(-(-r[j] // (ws[j] - pad)) for j in range(ncol)) for r in tw)

    ws = list(mins)
    while True:
        left = TEXT_W - sum(ws)
        base, best = lines(ws), None
        for j in range(ncol):
            for inc in range(40, int(min(left, nats[j] - ws[j])) + 1, 40):
                gain = base - lines(ws[:j] + [ws[j] + inc] + ws[j + 1:])
                if gain > 0:
                    if best is None or gain / inc > best[0]:
                        best = (gain / inc, j, inc)
                    break
        if best is None:
            break
        ws[best[1]] += best[2]
    left = TEXT_W - sum(ws)
    need = [max(x - w, 1) for x, w in zip(nats, ws)]
    return [int(w + left * d / sum(need)) for w, d in zip(ws, need)]


def fit_table(t, size, widths=None):
    tblpr = t._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:jc", "w:tblCellMar", "w:tblBorders", "w:tblInd"):
        for old in tblpr.findall(qn(tag)):
            tblpr.remove(old)
    tblpr.append(tblpr.makeelement(qn("w:tblW"), {qn("w:w"): str(TEXT_W), qn("w:type"): "dxa"}))
    tblpr.append(tblpr.makeelement(qn("w:jc"), {qn("w:val"): "center"}))
    tblpr.append(tblpr.makeelement(qn("w:tblLayout"), {qn("w:type"): "fixed"}))
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement(f"w:{side}")
        e.set(qn("w:w"), "28")  # as in the template table
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}")
        for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "000000")):
            e.set(qn(f"w:{k}"), v)
        borders.append(e)
    tblpr.append(borders)
    order = ["tblStyle", "tblpPr", "tblOverlap", "bidiVisual", "tblStyleRowBandSize", "tblStyleColBandSize", "tblW",
             "jc", "tblCellSpacing", "tblInd", "tblBorders", "shd", "tblLayout", "tblCellMar", "tblLook", "tblCaption",
             "tblDescription"]
    for e in sorted(tblpr, key=lambda e: order.index(e.tag.split("}")[1]) if e.tag.split("}")[1] in order else 99):
        tblpr.append(e)
    widths = widths or col_widths(t, size)
    grid = t._tbl.find(qn("w:tblGrid"))
    for gc, wv in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(wv))
    for ri, row in enumerate(t.rows):
        trpr = row._tr.get_or_add_trPr()
        for old in list(trpr):
            trpr.remove(old)
        trpr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        for j, tc in enumerate(row._tr.findall(qn("w:tc"))):
            tcpr = tc.get_or_add_tcPr()
            for old in tcpr.findall(qn("w:tcW")) + tcpr.findall(qn("w:tcBorders")):
                tcpr.remove(old)
            tcpr.insert(0, tcpr.makeelement(qn("w:tcW"), {qn("w:w"): str(widths[j]), qn("w:type"): "dxa"}))
            v = OxmlElement("w:vAlign")
            v.set(qn("w:val"), "center")
            tcpr.append(v)
        for cell in row.cells:
            for p in cell.paragraphs:
                fmt(p, align=C if ri == 0 else L, line=TABLE_SPACING, keep=ri == 0)
                set_runs(p, size=size, bold=True if ri == 0 else None)


def make_reference(path: Path) -> None:
    """The template converted from .doc lacks the table and character styles pandoc needs; add them from pandoc's
    default reference document. The template's own styles stay as they are."""
    dflt = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True,
                          capture_output=True).stdout
    dstyles = zipfile.ZipFile(io.BytesIO(dflt)).read("word/styles.xml").decode("utf-8")
    with zipfile.ZipFile(TEMPLATE) as zin, zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename.startswith("word/media/") or item.filename.startswith("word/embeddings/"):
                continue
            data = zin.read(item.filename)
            if item.filename == "word/styles.xml":
                t = data.decode("utf-8")
                have = set(re.findall(r'w:styleId="([^"]+)"', t))
                add = [m.group(0) for m in re.finditer(r'<w:style [^>]*w:styleId="([^"]+)".*?</w:style>', dstyles, re.S)
                       if m.group(1) not in have]
                data = t.replace("</w:styles>", "".join(add) + "</w:styles>").encode("utf-8")
            zout.writestr(item, data)


def preprocess(s: str) -> tuple[str, list[str]]:
    """Take the '\\qquad (n)' equation numbers out of display formulas; they are set at the right margin later."""
    nums = []

    def strip(m):
        nums.append(m.group(2))
        return m.group(1) + "$$"

    s = re.sub(r"(\$\$.*?)\s*\\qquad\s*\((\d+)\)\s*\$\$", strip, s, flags=re.S)
    return s, nums


def main() -> None:
    s, eq_nums = preprocess(SRC.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as td:
        clean = Path(td) / "src.md"
        clean.write_text(s, encoding="utf-8")
        ref = Path(td) / "reference.docx"
        make_reference(ref)
        subprocess.run(["pandoc", str(clean), "-o", str(OUT), f"--reference-doc={ref}",
                        f"--resource-path={PAPER}", "-f", "markdown+pipe_tables+implicit_figures+fenced_divs"],
                       check=True, cwd=PAPER)
    doc = Document(str(OUT))
    st = doc.styles
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Cm(2)
    sec.header_distance = sec.footer_distance = Cm(1.25)

    eq_i = 0
    in_refs = False
    in_en = False
    for p in list(doc.paragraphs):
        sid = p._p.pPr.pStyle.val if p._p.pPr is not None and p._p.pPr.pStyle is not None else ""
        name = p.style.name if p.style is not None else MISSING.get(sid, sid)
        text = p.text.strip()
        if name == "Heading 1":
            p.style = st["Zag_3"]
            fmt(p, align=C, before=6, after=6, keep=True)
            set_runs(p, size=14, bold=True)
            in_refs = text == "References"
            continue
        if name == "Txt" and text.startswith(("Рубрика", "Correspondence")):
            fmt(p, align=L, line=1.5)
            set_runs(p, size=14)
            for r in p.runs:
                if r.text.startswith(("Рубрика", "Correspondence")):
                    r.font.bold = True
        elif name == "_UDK":
            fmt(p, align=L, before=12, line=1.5, keep=True)  # UDC, then authors, as in the template
            set_runs(p, size=14, bold=True, italic=False)
        elif name == "_UDK-en":
            in_refs = False
            in_en = text.startswith("P.")
            fmt(p, align=L, before=12 if in_en else 6, line=1.5, keep=True)
            if in_en:
                p.paragraph_format.page_break_before = False
            set_runs(p, size=14, bold=True, italic=True)
        elif name == "Txt_t":
            fmt(p, align=L, line=1.5, keep=True)
            set_runs(p, size=14)
        elif name in ("Zag_2", "Zag_4"):
            fmt(p, align=C, before=6, after=6, line=1.5, keep=True)
            set_runs(p, size=14, bold=True)
            if name == "Zag_2":
                for r in p.runs:
                    r.font.all_caps = True
        elif name == "Txt_p":
            fmt(p, align=J, first=1.5, line=1.5)
            set_runs(p, size=14)
        elif name == "Txt_w":
            editor_only = text.startswith("Дослівний")
            # template style Txt_w: 12 pt; the editor-only literal translation is set the same way
            fmt(p, align=J, before=1, line=1.0)
            set_runs(p, size=12)
        elif name in ("Tab_z", "Table Caption"):
            p.style = st["Tab_z"]
            fmt(p, align=C, before=6, after=3, line=1.0, keep=True)
            set_runs(p, size=13, bold=True, italic=True)
        elif name in ("Captioned Figure", "Figure"):
            fmt(p, align=C, before=6, after=2, line=1.0, keep=True)
        elif name in ("Image Caption", "Caption"):
            p.style = st["Rys_z"]
            fmt(p, align=C, before=0, after=6, line=1.0)
            set_runs(p, size=13, bold=True, italic=True)
        elif p._p.findall(qn("m:oMathPara")):  # display formula: centred, number at the right margin
            omp = p._p.find(qn("m:oMathPara"))
            maths = omp.findall(qn("m:oMath"))
            p._p.remove(omp)
            p.style = st["Form_r"]
            fmt(p, align=L, before=3, after=3, line=1.5)
            tabs(p, [("center", TEXT_W // 2), ("right", TEXT_W)])
            p.add_run("\t")
            anchor = p.runs[-1]._r
            for mth in maths:
                anchor.addnext(mth)
                anchor = mth
            p.add_run("\t" + (f"({eq_nums[eq_i]})" if eq_i < len(eq_nums) else ""))
            set_runs(p, size=14)
            eq_i += 1
        elif name in ("First Paragraph", "Body Text", "Compact", "Normal", "Txt") or p.style is None:
            if p._p.getparent().tag == qn("w:tc"):
                continue
            is_list = p._p.pPr is not None and p._p.pPr.find(qn("w:numPr")) is not None
            p.style = st["Txt"]
            if in_refs:  # numbered APA list: hanging indent
                fmt(p, align=L, left=0, first=0, line=1.5)
            elif is_list:
                fmt(p, align=J, left=0, first=1.5, line=1.5)
            else:
                fmt(p, align=J, first=0 if text.startswith("де ") else 1.5, line=1.5)
            set_runs(p, size=14)
    assert eq_i == len(eq_nums), (eq_i, len(eq_nums))

    for t in doc.tables:
        head = [c.text.strip() for c in t.rows[0].cells]
        if head[0] == "№" and len(head) == 6:  # hypotheses table: one line per row (widths in cm, sum 17)
            fit_table(t, 13, [int(TEXT_W * w / 17.0) for w in (0.85, 3.15, 3.3, 5.6, 1.7, 2.4)])
        elif head[0] == "Параметр":  # reproducibility table: narrow label column
            fit_table(t, 13, [int(TEXT_W * w / 17.0) for w in (2.4, 14.6)])
        else:
            fit_table(t, 13)
    # formulas: Word equations take their size from the run properties (else the 12 pt document default);
    # set 14 pt as in the text; "*" becomes U+2217 (LibreOffice draws a plain "*" in OMML as a wrong glyph)
    for mr in doc.element.body.iter(qn("m:r")):
        mt = mr.find(qn("m:t"))
        if mt is not None and mt.text == "*":
            mt.text = "\u2217"
        for old in mr.findall(qn("w:rPr")):
            mr.remove(old)
        rpr = OxmlElement("w:rPr")
        for tag in ("w:sz", "w:szCs"):
            e = OxmlElement(tag)
            e.set(qn("w:val"), "28")
            rpr.append(e)
        mrpr = mr.find(qn("m:rPr"))
        (mrpr.addnext if mrpr is not None else lambda e: mr.insert(0, e))(rpr)
    # document defaults inherited from the LibreOffice-converted template name Liberation Serif; use Times New Roman
    for rf in doc.styles.element.findall(f"{qn('w:docDefaults')}/{qn('w:rPrDefault')}/{qn('w:rPr')}/{qn('w:rFonts')}"):
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), FONT)
    for el in doc.styles.element.iter(qn("w:lang")):
        el.set(qn("w:val"), "uk-UA")
    cp = doc.core_properties
    cp.title = "Керування бітрейтом відео на зважених за ризиком квантильних сценаріях"
    cp.author, cp.subject, cp.keywords, cp.comments = "П. Макогон", "УДК 004.738.5:004.85", "FC-ABR; DASH; ABR", ""
    doc.save(str(OUT))
    print("wrote", OUT, "| formulas:", eq_i, "| tables:", len(doc.tables))
    with tempfile.TemporaryDirectory() as prof:
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--norestore",
                        "--convert-to", "pdf", "--outdir", str(HERE), str(OUT)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
        # the journal asks for *.doc (MS Word 2003); this copy is converted by LibreOffice from the .docx
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--norestore",
                        "--convert-to", "doc", "--outdir", str(HERE), str(OUT)], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=300)
    info = subprocess.run(["pdfinfo", str(OUT.with_suffix(".pdf"))], capture_output=True, text=True).stdout
    print("pdf pages:", re.search(r"Pages:\s+(\d+)", info).group(1))


if __name__ == "__main__":
    main()
