#!/usr/bin/env python3
"""Build the submission version for "Computer Systems and Information Technologies" (CSIT, Khmelnytskyi National
University, ISSN 2710-0766) - an English-language journal.

Step 1 assembles stattia_fcabr_n7_computersystem.md from
  src_en.md                      - the English translation of the owner-approved Ukrainian article (text only),
  ../../stattia_fcabr_uk_final.md - the base article: its result tables 4-7 are converted mechanically (decimal point,
                                    translated labels), its Ukrainian abstract and keywords are copied, and its DSTU
                                    reference list is reused (the Medvetskyi 2021 issue is no. 1; fixed if an older base has no. 2),
  figures_en/*.png               - figures with English labels (figs_en.py).
Step 2 writes the .docx with pandoc + python-docx and renders the .pdf with LibreOffice.

Layout (journal's Authors' Instructions as reported by search summaries; the site itself could not be opened from the
build machine): A4 portrait, margins left 2.5 / right 1.5 / top 2 / bottom 2 cm, Times New Roman 12 pt, single
spacing; title 14 pt bold capitals; abstract 10 pt italic (at least 1800 characters); references 10 pt, DSTU
8302:2015, numbered by first appearance; formulas are Word equations; figures inline; tables are kept on one page.
First-line indent 1.25 cm, caption size 10 pt, heading style and the Ukrainian title/abstract block are assumptions.
Also from the journal's pages (search summaries): UDC top left, then a DOI line (assigned by the editors); a separate
section "Declaration on the use of generative artificial intelligence tools" before the references is mandatory (Policy).

Usage: python3 build_n7_computersystem.py   (needs pandoc, python-docx, LibreOffice, pdfinfo)
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent
BASE = PAPER / "stattia_fcabr_uk_final.md"
SRC_EN = HERE / "src_en.md"
SRC = HERE / "stattia_fcabr_n7_computersystem.md"
OUT = HERE / "stattia_fcabr_n7_computersystem.docx"
FONT = "Times New Roman"
BODY_PT = 12
INDENT = 12.5
MARG = dict(left=25, right=15, top=20, bottom=20)
TEXT_W = int((210 - MARG["left"] - MARG["right"]) / 25.4 * 1440)  # twips
J, C, L = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.LEFT

# labels of the result tables 4-7 of the base article (cells are matched whole, after stripping)
CELLS = {
    "№": "No.", "Порівняння": "Comparator", "Показник": "Metric", "Алгоритм порівняння": "Comparator",
    "Перевага [95 % ДІ]": "Advantage [95% CI]", "$h$, браузер": "$h$, browser", "$h$, симулятор": "$h$, simulator",
    "Перевага за природної суміші [95 % ДІ]": "Advantage at the natural mix [95% CI]",
    "частка зупинок": "share of stall time", "VMAF, середнє": "VMAF, mean",
    "Мережі": "Networks", "Перевага за QoE": "QoE advantage", "Вищий бітрейт": "Higher bitrate",
    "Менше перемикань": "Fewer switches", "Менше зупинок": "Fewer stalls", "Запуск": "Start-up",
    "усі": "all", "повільні": "slow", "нормальні": "normal",
    "Межа": "Margin", "Браузер: перевага": "Browser: advantage", "Браузер: нижня 95 % межа": "Browser: lower 95% bound",
    "Симулятор: перевага": "Simulator: advantage", "Симулятор: нижня 95 % межа": "Simulator: lower 95% bound",
    "Природна суміш (браузер): перевага [95 % ДІ]": "Natural mix (browser): advantage [95% CI]",
    "час запуску, с": "start-up time, s", "кількість зупинок": "number of stalls",
    "VMAF, 5-й перцентиль": "VMAF, 5th percentile",
    "Найкращий з аналогів": "Best comparator", "Різниця, вибірка 50/50 [95 % ДІ]": "Difference, 50/50 sample [95% CI]",
    "Різниця, природна суміш [95 % ДІ]": "Difference, natural mix [95% CI]", "Статус": "Status",
    "QoE (Інь), ум. од.": "QoE (Yin), units", "ITU-T P.1203, бал": "ITU-T P.1203, points",
    "Частка часу зупинок": "Share of stall time", "Кількість зупинок": "Number of stalls",
    "Тривалість зупинок, с": "Stall duration, s", "Кількість перемикань": "Number of switches",
    "Час запуску, с": "Start-up time, s", "Доставлений бітрейт, кбіт/с": "Delivered bitrate, kbit/s",
    "Обсяг даних, МБ": "Data volume, MB",
    "перевага (первинна гіпотеза)": "superiority (primary hypothesis)", "краще (описово)": "better (descriptive)",
    "не гірше (перевірка неменшовартісності)": "not worse (non-inferiority check)",
    "без значущої різниці (описово)": "no significant difference (descriptive)",
    "гірше (у межах 0,25 с)": "worse (within the 0.25 s margin)", "гірше (описово)": "worse (descriptive)",
}
CYR = re.compile("[А-Яа-яІіЇїЄєҐґ]")


def en_table(base: str, tag: str) -> str:
    block = re.search(rf"<!-- BEGIN {tag} -->\n(.*?)<!-- END {tag} -->", base, flags=re.S).group(1).strip()
    out = []
    for line in block.split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        new = []
        for c in cells:
            c = CELLS.get(c, c)
            if not set(c) <= set("-"):
                c = re.sub(r"(?<=\d),(?=\d)", ".", c)   # decimal comma -> decimal point
                c = c.replace("; ", ", ")                 # interval separator
            assert not CYR.search(c), c
            new.append(c)
        out.append("| " + " | ".join(new) + " |")
    return "\n".join(out)


def en_refs(base: str) -> str:
    block = base.split("## Список використаних джерел", 1)[1].split("## References", 1)[0].strip()
    old = "*Інфокомунікаційні технології та електронна інженерія*. 2021. Т. 1, № 2. С. 76–85."
    block = block.replace(old, old.replace("№ 2", "№ 1"))  # older base lists had the issue wrong: it is 1(1)
    assert old.replace("№ 2", "№ 1") in block
    block = block.replace("(дата звернення: ", "(date of access: ")
    assert block.count("\n") == 31
    return block


def make_md() -> None:
    base = BASE.read_text(encoding="utf-8")
    s = SRC_EN.read_text(encoding="utf-8")
    uk_abs = re.search(r"^\*\*Анотація\.\*\* (.*)$", base, flags=re.M).group(1)
    uk_kw = re.search(r"^\*\*Ключові слова:\*\* (.*)$", base, flags=re.M).group(1)
    fills = {"UK_ABSTRACT": uk_abs, "UK_KEYWORDS": "Ключові слова: " + uk_kw, "REFS": en_refs(base)}
    for tag in ("T3", "T7", "T4", "T5"):
        fills[tag] = en_table(base, tag)
    for k, v in fills.items():
        assert "{{" + k + "}}" in s, k
        s = s.replace("{{" + k + "}}", v)
    assert "{{" not in s
    SRC.write_text(s, encoding="utf-8")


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


def make_reference(path: Path) -> None:
    path.write_bytes(subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True,
                                    capture_output=True).stdout)
    doc = Document(str(path))
    names = {st.name for st in doc.styles}
    for nm in ("AuthorBlock", "AbstractBlock", "TitleUk"):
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
        if name in ("Heading 1", "TitleUk"):  # article title: 14 pt bold capitals
            style_font(st, 14, bold=True)
            pf.alignment = C
            pf.space_before, pf.space_after = Pt(10), Pt(10)
            pf.keep_with_next = True
        elif name.startswith("Heading"):
            style_font(st, BODY_PT, bold=True)
            pf.space_before, pf.space_after = Pt(10), Pt(6)
            pf.keep_with_next = True
            pf.alignment = C
        elif name == "AuthorBlock":
            style_font(st, BODY_PT)
            pf.alignment = C
        elif name == "AbstractBlock":
            style_font(st, 10, italic=True)
            pf.alignment = J
            pf.first_line_indent = Mm(INDENT)
        elif name in ("Image Caption", "Caption"):
            style_font(st, 10)
            pf.alignment = C
            pf.space_after = Pt(8)
        elif name == "Table Caption":
            style_font(st, 10)
            pf.alignment = L
            pf.space_before, pf.space_after = Pt(8), Pt(3)
            pf.keep_with_next = True
        elif name == "Captioned Figure":
            style_font(st, BODY_PT)
            pf.alignment = C
            pf.space_before = Pt(8)
            pf.keep_with_next = True
        elif name == "Compact":
            style_font(st, BODY_PT)
            pf.alignment = J
        elif name == "Source Code":
            style_font(st, 8, font="Courier New")
            pf.alignment = L
        else:
            style_font(st, BODY_PT)
        if name in ("Body Text", "First Paragraph", "Normal"):
            pf.first_line_indent = Mm(INDENT)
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


def fit_table(t, size, keep=True):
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
                if keep and ri < len(t.rows) - 1:
                    p.paragraph_format.keep_with_next = True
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


def author_info() -> None:
    """Separate file with information about the author in Ukrainian and English (required by the Terms of Publication;
    the exact set of fields is not known - to be checked against the journal's page)."""
    doc = Document()
    st = doc.styles["Normal"]
    style_font(st, 12)
    set_margins(doc)
    doc.add_paragraph().add_run("Відомості про автора / Information about the author").bold = True
    rows = [("Прізвище, ім'я, по батькові", "Макогон Павло [ПОТРІБНІ ДАНІ: по батькові]", "Surname, first name", "Makohon Pavlo"),
            ("Науковий ступінь, вчене звання, посада", "[ПОТРІБНІ ДАНІ]", "Degree, academic title, position", "[ПОТРІБНІ ДАНІ]"),
            ("Місце роботи (навчання)", "Національний університет «Львівська політехніка», [ПОТРІБНІ ДАНІ: кафедра], м. Львів, Україна",
             "Affiliation", "Lviv Polytechnic National University, [ПОТРІБНІ ДАНІ: department], Lviv, Ukraine"),
            ("ORCID", "[ПОТРІБНІ ДАНІ]", "ORCID", "[ПОТРІБНІ ДАНІ]"),
            ("E-mail, телефон", "[ПОТРІБНІ ДАНІ]", "E-mail, phone", "[ПОТРІБНІ ДАНІ]"),
            ("Scopus Author ID / ResearcherID (за наявності)", "[ПОТРІБНІ ДАНІ]", "Scopus Author ID / ResearcherID (if any)", "[ПОТРІБНІ ДАНІ]"),
            ("Назва статті", "Керування бітрейтом відео на зважених за ризиком квантильних сценаріях: попередньо зафіксована перевірка в браузері",
             "Title of the paper", "Video bitrate control on risk-weighted quantile scenarios: pre-specified browser evaluation")]
    t = doc.add_table(rows=0, cols=4)
    t.style = "Table Grid"
    for r in rows:
        for c, v in zip(t.add_row().cells, r):
            c.text = v
    doc.save(str(HERE / "author_info_n7_computersystem.docx"))


def main() -> None:
    make_md()
    author_info()
    td = Path(tempfile.mkdtemp(dir=HERE))
    try:
        ref = td / "ref.docx"
        make_reference(ref)
        subprocess.run(["pandoc", str(SRC), "-o", str(OUT), f"--reference-doc={ref}", f"--resource-path={HERE}",
                        "-f", "markdown+pipe_tables+implicit_figures+fenced_divs-auto_identifiers"],
                       check=True, cwd=HERE)
        doc = Document(str(OUT))
        set_margins(doc)
        for t in doc.tables:
            if t.rows and any(c.text.strip() for c in t.rows[0].cells):
                fit_table(t, 9 if len(t.columns) >= 7 else 10)
        for t in doc.tables:
            nxt = t._tbl.getnext()
            if nxt is not None and nxt.tag == qn("w:p"):
                for p in doc.paragraphs:
                    if p._p is nxt:
                        p.paragraph_format.space_before = Pt(8)
        in_refs = False
        for p in doc.paragraphs:
            name = p.style.name
            if name.startswith("Heading"):
                in_refs = p.text.strip() == "REFERENCES"
            elif in_refs:
                p.paragraph_format.left_indent = Mm(7)
                p.paragraph_format.first_line_indent = Mm(-7)
                p.alignment = J
                for r in p.runs:
                    r.font.size = Pt(10)
                ppr = p._p.get_or_add_pPr()
                mark = ppr.find(qn("w:rPr"))
                if mark is None:
                    mark = OxmlElement("w:rPr"); ppr.append(mark)
                sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "20"); mark.append(sz)
            elif p._p.findall(qn("m:oMathPara")):
                p.paragraph_format.first_line_indent = Mm(0)
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
            elif name == "Source Code":
                p.alignment = L
                p.paragraph_format.first_line_indent = Mm(0)
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(4)
                p.paragraph_format.keep_together = True
            elif name in ("Body Text", "First Paragraph") and p.text.startswith("where "):
                p.paragraph_format.first_line_indent = Mm(0)
            if p.text.startswith(("UDC", "DOI:")):
                p.paragraph_format.first_line_indent = Mm(0)
                p.alignment = L
        cp = doc.core_properties
        cp.title = "Video bitrate control on risk-weighted quantile scenarios: pre-specified browser evaluation"
        cp.author = cp.last_modified_by = "Makohon P."
        cp.comments = cp.subject = cp.keywords = cp.category = ""
        # LibreOffice's OMML import draws "*" in a superscript as a red "¿" and the overline accent U+203E
        # (pandoc's \bar) as an acute; use U+2217 and the combining macron (Word's own \bar)
        for mt in doc.element.body.iter(qn("m:t")):
            if mt.text == "*":
                mt.text = "\u2217"
        for ch in doc.element.body.iter(qn("m:chr")):
            if ch.get(qn("m:val")) == "\u203e":
                ch.set(qn("m:val"), "\u0304")
        normalize(doc.element.body)
        doc.save(str(OUT))
        n_eq = len(doc.element.body.findall(".//" + qn("m:oMath")))
        print(f"wrote {OUT.name}: {len(doc.tables)} tables, {n_eq} equations, {OUT.stat().st_size / 1e6:.2f} MB")
        prof = td / "lo"
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf",
                        "--outdir", str(HERE), str(OUT)], check=True, capture_output=True, timeout=300)
        info = subprocess.run(["pdfinfo", str(OUT.with_suffix(".pdf"))], capture_output=True, text=True).stdout
        print("PDF:", re.search(r"Pages:\s+(\d+)", info).group(1), "pages,", re.search(r"Page size:\s+(.*)", info).group(1))
    finally:
        shutil.rmtree(td, ignore_errors=True)


if __name__ == "__main__":
    main()
