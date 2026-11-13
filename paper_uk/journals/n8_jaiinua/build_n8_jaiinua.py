#!/usr/bin/env python3
"""Build the submission version for the journal «Штучний інтелект» / Artificial Intelligence
(jai.in.ua, ISSN 2710-1673, listed among DUIKT periodicals) from stattia_fcabr_n8_jaiinua.md.

jai.in.ua is outside the session's allowed network, so its guidelines page and sample article were NOT read
directly; the layout follows web-search excerpts of those pages (see README): Times New Roman; UDC top left 12 pt
bold; title 14 pt bold capitals in Ukrainian and English; abstracts and keywords 10 pt; body 12 pt, single spacing,
1 cm paragraph indent, two columns, bold section headings; APA references; running head
"ISSN 2710 – 1673 Штучний інтелект <year> № <n>" as in the journal's 2026 PDFs. Margins 20 mm, the 6 mm column gap,
caption, table and reference-list sizes are assumptions.
Figures, tables, Algorithm 1 and the long display formulas span the full text width (one-column continuous sections).
LibreOffice quirks handled here: keep-with-next on a heading that opens or closes a continuous section, or on an image
paragraph, makes its layout hang or overlap text, so those are switched off; the converter runs under `timeout`.
Writes the .docx, renders the .pdf with LibreOffice and prints the page count.

Usage: python3 build_n8_jaiinua.py   (needs pandoc, python-docx, LibreOffice, pdfinfo, coreutils timeout;
figures: paper_uk/figures; set TMPDIR to put the scratch directory elsewhere)
"""
from __future__ import annotations

import copy
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent
SRC = HERE / "stattia_fcabr_n8_jaiinua.md"
OUT = HERE / "stattia_fcabr_n8_jaiinua.docx"
FONT = "Times New Roman"
BODY_PT = 12
REF_PT = 9  # reference lists (size not stated in what could be read of the requirements)
MARG = dict(left=20, right=20, top=20, bottom=20)
GAP_MM = 6
WIDE_EQ = {2, 3, 4, 5, 7}  # display formulas too long for an 82.5 mm column
TEXT_W = int((210 - MARG["left"] - MARG["right"]) / 25.4 * 1440)  # twips
J, C, L = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT


def style_font(st, size, bold=None, font=FONT, italic=False):
    st.font.name = font
    st.font.size = Pt(size)
    rpr = st.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(fonts)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        fonts.attrib.pop(qn(a), None)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), font)
    if bold is not None:
        st.font.bold = bold
    st.font.italic = italic
    col = rpr.find(qn("w:color"))
    if col is not None:
        rpr.remove(col)


def set_margins(doc):
    for sec in doc.sections:
        sec.page_width, sec.page_height = Mm(210), Mm(297)
        sec.left_margin, sec.right_margin = Mm(MARG["left"]), Mm(MARG["right"])
        sec.top_margin, sec.bottom_margin = Mm(MARG["top"]), Mm(MARG["bottom"])
        sec.header_distance, sec.footer_distance = Mm(10), Mm(12)


def make_reference(path: Path) -> None:
    path.write_bytes(subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True,
                                    capture_output=True).stdout)
    doc = Document(str(path))
    names = {st.name for st in doc.styles}
    for nm in ("AuthorBlock", "AffilBlock", "UdcBlock", "AbstractBlock", "TitleEn", "AboutBlock"):
        if nm not in names:
            doc.styles.add_style(nm, 1).base_style = doc.styles["Normal"]
    for st in doc.styles:
        if st.type != 1:
            continue
        name, pf = st.name, st.paragraph_format
        pf.line_spacing = 1.0
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        pf.first_line_indent = Mm(0)
        if name == "Heading 1":  # article title
            style_font(st, 14, bold=True)
            pf.alignment = C
            pf.space_before, pf.space_after = Pt(10), Pt(8)
            pf.keep_with_next = True
        elif name.startswith("Heading"):
            style_font(st, BODY_PT, bold=True)
            pf.space_before, pf.space_after = Pt(8 if name == "Heading 2" else 6), Pt(4)
            pf.keep_with_next = True
            pf.alignment = C if name == "Heading 2" else L
            if name == "Heading 3":
                pf.first_line_indent = Mm(10)
        elif name == "AuthorBlock":
            style_font(st, BODY_PT)
            pf.alignment = C
            pf.space_before, pf.space_after = Pt(4), Pt(2)
        elif name == "AffilBlock":
            style_font(st, 10)
            pf.alignment = C
            pf.space_after = Pt(6)
        elif name == "UdcBlock":  # requirements page: UDC top left, TNR 12 pt, bold
            style_font(st, 12, bold=True)
            pf.alignment = L
        elif name == "AbstractBlock":
            style_font(st, 10)
            pf.alignment = J
            pf.first_line_indent = Mm(10)
            pf.space_after = Pt(2)
        elif name == "TitleEn":
            style_font(st, 14, bold=True)
            pf.alignment = C
            pf.space_before, pf.space_after = Pt(10), Pt(8)
        elif name == "Received":
            style_font(st, 9, italic=True)
            pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            pf.space_before, pf.space_after = Pt(8), Pt(8)
        elif name == "AboutHead":
            style_font(st, 9, italic=True)
            pf.alignment = C
            pf.space_after = Pt(4)
        elif name == "AboutBlock":
            style_font(st, 9)
            pf.alignment = J
            pf.first_line_indent = Mm(10)
            pf.space_after = Pt(3)
        elif name in ("Image Caption", "Caption"):
            style_font(st, 10)
            pf.alignment = C
            pf.space_after = Pt(6)
        elif name == "Table Caption":
            style_font(st, 10)
            pf.alignment = L
            pf.space_before, pf.space_after = Pt(6), Pt(2)
            pf.keep_with_next = False  # with keep-with-next LibreOffice pushes a full-width table to a new page
        elif name == "Captioned Figure":
            style_font(st, BODY_PT)
            pf.alignment = C
            pf.space_before = Pt(6)
            pf.keep_with_next = False  # keep-with-next on an image inside a one-column section breaks LibreOffice's layout
        elif name == "Compact":
            style_font(st, BODY_PT)
            pf.alignment = J
        elif name == "Source Code":
            style_font(st, 7.5, font="Courier New")
            pf.alignment = L
        else:
            style_font(st, BODY_PT)
        if name in ("Body Text", "First Paragraph", "Normal"):
            pf.first_line_indent = Mm(10)
            pf.alignment = J
    for st in doc.styles:
        if st.type == 2 and st.name == "Verbatim Char":
            style_font(st, 8, font="Courier New")
    set_margins(doc)
    doc.save(str(path))


def col_widths(t, size):
    pad = 140
    body, head = size * 20 * 0.53, size * 20 * 0.62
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


def fit_table(t, size):
    tblpr = t._tbl.tblPr
    for tag in ("w:tblW", "w:tblLayout", "w:jc", "w:tblCellMar", "w:tblBorders"):
        for old in tblpr.findall(qn(tag)):
            tblpr.remove(old)
    tblpr.append(tblpr.makeelement(qn("w:tblW"), {qn("w:w"): str(TEXT_W), qn("w:type"): "dxa"}))
    borders = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{side}")
        for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "000000")):
            e.set(qn("w:" + k), v)
        borders.append(e)
    tblpr.append(borders)
    tblpr.append(tblpr.makeelement(qn("w:tblLayout"), {qn("w:type"): "fixed"}))
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), "40"); e.set(qn("w:type"), "dxa"); mar.append(e)
    tblpr.append(mar)
    widths = col_widths(t, size)
    for gc, wv in zip(t._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(wv))
    for ri, row in enumerate(t.rows):
        trpr = row._tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        for j, tc in enumerate(row._tr.findall(qn("w:tc"))):
            tcpr = tc.get_or_add_tcPr()
            for old in tcpr.findall(qn("w:tcW")) + tcpr.findall(qn("w:tcBorders")):
                tcpr.remove(old)
            tcpr.insert(0, tcpr.makeelement(qn("w:tcW"), {qn("w:w"): str(widths[j]), qn("w:type"): "dxa"}))
        for cell in row.cells:
            for p in cell.paragraphs:
                p.alignment = L
                p.paragraph_format.first_line_indent = Mm(0)
                for r in p.runs:
                    r.font.size = Pt(size)
                    r.font.name = FONT
                    if ri == 0:
                        r.font.bold = True


ORDER = {
    "pPr": "pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs "
           "suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd "
           "snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment "
           "textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange",
    "sectPr": "headerReference footerReference footnotePr endnotePr type pgSz pgMar paperSrc pgBorders lnNumType "
              "pgNumType cols formProt vAlign noEndnote titlePg textDirection bidi rtlGutter docGrid",
    "rPr": "rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid "
           "vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl cs em "
           "lang eastAsianLayout specVanish oMath",
    "tblPr": "tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc tblCellSpacing tblInd "
             "tblBorders shd tblLayout tblCellMar tblLook tblCaption tblDescription",
    "tcPr": "cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText vAlign hideMark",
    "trPr": "cnfStyle divId gridBefore gridAfter wBefore wAfter cantSplit trHeight tblHeader tblCellSpacing jc hidden",
}
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def normalize(root) -> None:
    """Word wants the children of pPr / rPr / tblPr / tcPr / trPr in schema order and without duplicates."""
    for kind, seq in ORDER.items():
        rank = {n: i for i, n in enumerate(seq.split())}
        for el in root.iter(qn("w:" + kind)):
            kids = [c for c in el if c.tag.startswith("{" + W_NS + "}")]
            last = {c.tag: c for c in kids}
            for c in kids:
                el.remove(c)
            keep = [c for c in kids if last[c.tag] is c]
            keep.sort(key=lambda c: rank.get(c.tag.split("}")[1], 999))
            for c in keep:
                el.append(c)


def field_run(par, instr):
    for kind, txt in (("begin", None), (None, instr), ("separate", None), (None, "1"), ("end", None)):
        r = OxmlElement("w:r")
        if kind:
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r.append(fc)
        elif txt == instr:
            it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "; r.append(it)
        else:
            t = OxmlElement("w:t"); t.text = txt; r.append(t)
        par._p.append(r)


def header_footer(doc):
    sec = doc.sections[0]
    hp = sec.header.paragraphs[0]
    hp.text = ""
    hp.alignment = L
    hp.paragraph_format.first_line_indent = Mm(0)
    hp.paragraph_format.tab_stops.add_tab_stop(Mm(210 - MARG["left"] - MARG["right"]), WD_TAB_ALIGNMENT.RIGHT)
    r = hp.add_run("ISSN 2710 – 1673 Штучний інтелект 20__ № _")
    r.font.size, r.font.name, r.font.italic = Pt(10), FONT, False
    pPr = hp._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr"); b = OxmlElement("w:bottom")
    for k, v in (("val", "single"), ("sz", "4"), ("space", "1"), ("color", "000000")):
        b.set(qn("w:" + k), v)
    bdr.append(b); pPr.append(bdr)
    fp = sec.footer.paragraphs[0]
    fp.text = ""
    fp.alignment = C
    fp.paragraph_format.first_line_indent = Mm(0)
    field_run(fp, "PAGE")


def columns(doc) -> None:
    """Two-column body; title block, figures, tables, Algorithm 1, long formulas and the closing author block in one
    column. Every run of blocks of one kind becomes a continuous section."""
    body = doc.element.body
    final = body.find(qn("w:sectPr"))
    kids = [k for k in body if k is not final]
    styles = {st.style_id: st.name for st in doc.styles}

    def sname(p):
        ppr = p.find(qn("w:pPr"))
        ps = ppr.find(qn("w:pStyle")) if ppr is not None else None
        return styles.get(ps.get(qn("w:val")), "") if ps is not None else ""

    kinds, started, closing, n_eq = [], False, False, 0
    for k in kids:
        if k.tag == qn("w:tbl"):
            kinds.append(1)
            continue
        nm = sname(k)
        txt = "".join(t.text or "" for t in k.iter(qn("w:t")))
        if nm == "Heading 2":
            started = True
        if nm == "Received":
            closing = True
        wide = (not started or closing or nm in ("Table Caption", "Image Caption", "Captioned Figure", "Source Code")
                or k.find(".//" + qn("w:drawing")) is not None)
        if k.find(qn("m:oMathPara")) is not None:
            n_eq += 1  # display formulas are numbered (1)-(9) in order
            wide = n_eq in WIDE_EQ
        kinds.append(1 if wide else 2)

    def sect(ncol, last=False):
        sp = copy.deepcopy(final)
        for tag in ("w:type", "w:cols"):
            for old in sp.findall(qn(tag)):
                sp.remove(old)
        ty = OxmlElement("w:type"); ty.set(qn("w:val"), "continuous"); sp.insert(0, ty)
        cols = OxmlElement("w:cols"); cols.set(qn("w:num"), str(ncol)); cols.set(qn("w:space"), str(int(GAP_MM / 25.4 * 1440)))
        cols.set(qn("w:equalWidth"), "1")
        sp.append(cols)
        return sp

    for i, k in enumerate(kids):
        if i + 1 < len(kids) and kinds[i] == kinds[i + 1]:
            continue
        if i + 1 == len(kids):
            new = sect(kinds[i]); body.replace(final, new)
            break
        if k.tag == qn("w:p") and k.find(".//" + qn("w:sectPr")) is None:
            k.get_or_add_pPr().append(sect(kinds[i]))
        else:  # a table ends the run: a 1 pt empty paragraph carries the section break
            p = OxmlElement("w:p"); ppr = OxmlElement("w:pPr")
            sp_ = OxmlElement("w:spacing")
            for a, v in (("before", "0"), ("after", "0"), ("line", "20"), ("lineRule", "exact")):
                sp_.set(qn("w:" + a), v)
            ppr.append(sp_); ppr.append(sect(kinds[i])); p.append(ppr)
            k.addnext(p)
    # LibreOffice's layout loops forever when a heading with keep-with-next opens or closes a continuous section
    # (found by bisection: the heading «Вступ» right after the one-column title block hangs the converter), so such
    # headings get keep-with-next switched off explicitly.
    # The title block fills page 1, so the first two-column section starts on a new page (otherwise the heading
    # «Вступ» is left alone at the foot of page 1).
    for k in body:
        if k.tag == qn("w:p") and sname(k) == "Heading 2":
            prev_sp = k.getprevious().find(".//" + qn("w:sectPr")) if k.getprevious() is not None else None
            first_sp = None
            for e in k.itersiblings():
                first_sp = e.find(".//" + qn("w:sectPr"))
                if first_sp is not None:
                    break
            if prev_sp is not None and first_sp is not None:
                first_sp.find(qn("w:type")).set(qn("w:val"), "nextPage")
            break

    def has_sect(e):
        return e is not None and e.find(".//" + qn("w:sectPr")) is not None

    for k in list(body):
        if k.tag != qn("w:p") or not sname(k).startswith("Heading"):
            continue
        if has_sect(k) or has_sect(k.getnext()) or has_sect(k.getprevious()):
            kn = OxmlElement("w:keepNext"); kn.set(qn("w:val"), "0")
            k.get_or_add_pPr().append(kn)


def keep_blocks(doc) -> None:
    """A one-column block that LibreOffice splits at a page end overlaps the two-column text on the next page, and a
    figure could land on one page and its caption on the next. So Algorithm 1 (one paragraph with line breaks) must
    not split, and each figure caption is moved into the image paragraph after a line break (10 pt runs), which then
    must not split either."""
    for p in list(doc.paragraphs):
        if p.style.name == "Source Code":
            p.paragraph_format.keep_together = True
        if p.style.name != "Captioned Figure":
            continue
        nxt = p._p.getnext()
        if nxt is None or nxt.tag != qn("w:p"):
            continue
        cap = [q for q in doc.paragraphs if q._p is nxt]
        if not cap or cap[0].style.name != "Image Caption":
            continue
        br = OxmlElement("w:r"); br.append(OxmlElement("w:br")); p._p.append(br)
        for r in cap[0].runs:
            r.font.size = Pt(10)
            p._p.append(r._r)
        nxt.getparent().remove(nxt)
        p.paragraph_format.keep_together = True
        p.paragraph_format.space_after = Pt(6)


def fix_math(doc) -> None:
    """Math glyphs that LibreOffice's OMML import mis-renders (Word shows the same OMML correctly either way):
    the overline accent U+203E (pandoc's \\bar) is drawn as an acute, so the combining macron (Word's own \\bar) is used;
    pandoc splits \\mathrm{stall}, \\mathrm{квантиль} etc. into one upright run per letter, which LibreOffice spaces
    out in italics, so consecutive one-letter upright runs are joined into one run."""
    body = doc.element.body
    for c in body.iter(qn("m:chr")):
        if c.get(qn("m:val")) == "\u203e":
            c.set(qn("m:val"), "\u0304")

    def upright_letter(r):
        t = r.find(qn("m:t"))
        rpr = r.find(qn("m:rPr"))
        sty = rpr.find(qn("m:sty")) if rpr is not None else None
        return (t is not None and sty is not None and sty.get(qn("m:val")) == "p"
                and re.fullmatch(r"[A-Za-zА-Яа-яІіЇїЄєҐґ]", t.text or "") is not None)

    for mr in list(body.iter(qn("m:r"))):
        if mr.getparent() is None or not upright_letter(mr):
            continue
        t = mr.find(qn("m:t"))
        nxt = mr.getnext()
        while nxt is not None and nxt.tag == qn("m:r") and upright_letter(nxt):
            t.text += nxt.find(qn("m:t")).text
            nxt.getparent().remove(nxt)
            nxt = mr.getnext()


def main() -> None:
    td = Path(tempfile.mkdtemp(prefix="build_n8_"))
    try:
        ref = td / "ref.docx"
        make_reference(ref)
        s = SRC.read_text(encoding="utf-8")
        s = re.sub(r"^<!--.*?-->\s*\n", "", s, flags=re.M)
        clean = td / "src.md"
        clean.write_text(s, encoding="utf-8")
        subprocess.run(["pandoc", str(clean), "-o", str(OUT), f"--reference-doc={ref}", f"--resource-path={PAPER}",
                        "-f", "markdown+pipe_tables+implicit_figures+fenced_divs-auto_identifiers"],
                       check=True, cwd=PAPER)
        doc = Document(str(OUT))
        set_margins(doc)
        header_footer(doc)
        for t in doc.tables:
            if t.rows and any(c.text.strip() for c in t.rows[0].cells):
                fit_table(t, 8 if len(t.columns) >= 7 else 9)
        for t in doc.tables:
            nxt = t._tbl.getnext()
            if nxt is not None and nxt.tag == qn("w:p"):
                nxt_p = [p for p in doc.paragraphs if p._p is nxt]
                if nxt_p:
                    nxt_p[0].paragraph_format.space_before = Pt(6)
        in_refs = False
        for p in doc.paragraphs:
            if p.style.name.startswith("Heading"):
                in_refs = p.text.strip() in ("Література", "References")
            elif in_refs:
                p.paragraph_format.left_indent = Mm(6)
                p.paragraph_format.first_line_indent = Mm(-6)
                p.alignment = L
                for r in p.runs:
                    r.font.size = Pt(REF_PT)
                ppr = p._p.get_or_add_pPr()
                mark = ppr.find(qn("w:rPr"))
                if mark is None:
                    mark = OxmlElement("w:rPr"); ppr.append(mark)
                sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(REF_PT * 2))); mark.append(sz)
            elif p._p.findall(qn("m:oMathPara")):
                p.paragraph_format.first_line_indent = Mm(0)
                p.paragraph_format.space_before = Pt(3)
                p.paragraph_format.space_after = Pt(3)
            elif p.style.name == "Source Code":
                p.alignment = L
                p.paragraph_format.first_line_indent = Mm(0)
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
                for r in p.runs:  # 7.5 pt so that the longest line of Algorithm 1 fits the text width
                    r.font.size = Pt(8)
            elif p.style.name in ("Body Text", "First Paragraph") and p.text.startswith("де "):
                p.paragraph_format.first_line_indent = Mm(0)
            if p.text.startswith("УДК") or p.text.startswith("DOI"):
                p.paragraph_format.first_line_indent = Mm(0)
                p.alignment = L
        cp = doc.core_properties
        cp.title = "Керування бітрейтом відео на зважених за ризиком квантильних сценаріях"
        cp.author = cp.last_modified_by = "Макогон П."
        cp.comments = cp.subject = cp.keywords = cp.category = ""
        keep_blocks(doc)
        columns(doc)
        fix_math(doc)
        normalize(doc.element.body)
        for part in (doc.sections[0].header, doc.sections[0].footer):
            normalize(part._element)
        doc.save(str(OUT))
        n_eq = len(doc.element.body.findall(".//" + qn("m:oMath")))
        print(f"wrote {OUT.name}: {len(doc.tables)} tables, {n_eq} equations, {OUT.stat().st_size / 1e6:.2f} MB")
        prof, pdf_dir = td / "lo", td / "pdf"
        # `timeout -k` kills the whole LibreOffice process if its layout ever hangs; the PDF is written to a scratch
        # directory first so that a stray converter can never overwrite the published file.
        subprocess.run(["timeout", "-k", "5", "240", "soffice", f"-env:UserInstallation=file://{prof}", "--headless",
                        "--convert-to", "pdf", "--outdir", str(pdf_dir), str(OUT)], check=True, capture_output=True)
        shutil.copyfile(pdf_dir / OUT.with_suffix(".pdf").name, OUT.with_suffix(".pdf"))
        info = subprocess.run(["pdfinfo", str(OUT.with_suffix(".pdf"))], capture_output=True, text=True).stdout
        print("PDF:", re.search(r"Pages:\s+(\d+)", info).group(1), "pages,", re.search(r"Page size:\s+(.*)", info).group(1))
    finally:
        shutil.rmtree(td, ignore_errors=True)


if __name__ == "__main__":
    main()
