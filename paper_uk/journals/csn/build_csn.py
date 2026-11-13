#!/usr/bin/env python3
"""Build the CSN (Комп'ютерні системи та мережі) submission version from stattia_fcabr_csn.md.

The journal's own Word template (_src/template/template.docx, downloaded from science.lpnu.ua) is the base document:
its styles ("CSN: ..."), journal header block, even/odd running heads, CC licence note and English block are kept and
filled with our text; the body is converted by pandoc (formulas as Word equations, tables, figures) and restyled with
the template's styles. Page: A4, margins 2.5/1.5/2/2 cm, Times New Roman 11 pt, line spacing 1.1 (template styles).
Then the PDF is rendered with LibreOffice and the page count is printed.

Usage: python3 build_csn.py            (writes stattia_fcabr_csn.docx and .pdf next to this script)
"""
from __future__ import annotations

import copy
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent.parent  # paper_uk: figures/ live there
MD = HERE / "stattia_fcabr_csn.md"
TEMPLATE = HERE / "_src" / "template" / "template.docx"
OUT = HERE / "stattia_fcabr_csn.docx"
TEXT_W = 9638  # twips: 21 - 2.5 - 1.5 = 17 cm
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


# ---------------------------------------------------------------- markdown parsing
def parse(md: str) -> dict:
    md = re.sub(r"^---\n.*?\n---\n", "", md, count=1, flags=re.S)
    parts = re.split(r"<!-- @([A-Z_]+) -->\n", md)
    out = {}
    for key, val in zip(parts[1::2], parts[2::2]):
        out[key] = re.sub(r"<!--.*?-->", "", val, flags=re.S).strip()
    return out


def split_refs(body: str):
    head, refs = body.split("## Список літератури {.unnumbered}")
    items = []
    for line in refs.strip().splitlines():
        m = re.match(r"(\d+)\. (.*)", line.strip())
        if m:
            items.append((int(m.group(1)), m.group(2).replace("*", "")))
    nums = [n for n, _ in items]
    assert nums == list(range(1, len(items) + 1)), "references must be numbered 1..N"
    return head, [t for _, t in items]


def check_citations(body: str, n_refs: int) -> None:
    seen = []
    for grp in re.findall(r"\[(\d+(?:[–;, ]+\d+)*)\]", body):
        for a, b in re.findall(r"(\d+)(?:–(\d+))?", grp):
            rng = range(int(a), int(b) + 1) if b else [int(a)]
            for n in rng:
                if n not in seen:
                    seen.append(n)
    first = [n for n in seen if 1 <= n <= n_refs]
    missing = sorted(set(range(1, n_refs + 1)) - set(first))
    order_ok = first == sorted(first)
    print(f"citations: {len(first)} of {n_refs} sources cited; uncited: {missing}; numbered in order of first citation: {order_ok}")
    if missing or not order_ok:
        sys.exit("citation check failed")


# ---------------------------------------------------------------- docx helpers
def set_text(p, text: str) -> None:
    """Replace the visible text of a template paragraph, keeping the paragraph and first text run formatting."""
    runs = [r for r in p._p.findall(qn("w:r")) if r.find(qn("w:t")) is not None]
    rpr = runs[0].find(qn("w:rPr")) if runs else None
    for el in list(p._p):
        if el.tag in (qn("w:r"), qn("w:proofErr"), qn("w:bookmarkStart"), qn("w:bookmarkEnd"), qn("w:hyperlink")):
            if el.tag == qn("w:r") and (el.find(qn("w:drawing")) is not None or el.find("{http://schemas.openxmlformats.org/markup-compatibility/2006}AlternateContent") is not None):
                continue
            p._p.remove(el)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        # "**...**" marks the labels of the structured abstract; the template's abstract style is already bold,
        # so the labels are set bold italic to stand out
        for k, piece in enumerate(line.split("**")):
            if not piece and not (i and k == 0):
                continue
            r = OxmlElement("w:r")
            if rpr is not None:
                r.append(copy.deepcopy(rpr))
            if k % 2:
                rp = r.find(qn("w:rPr"))
                if rp is None:
                    rp = OxmlElement("w:rPr"); r.insert(0, rp)
                rp.append(OxmlElement("w:b")); rp.append(OxmlElement("w:i"))
            if i and k == 0:
                r.append(OxmlElement("w:br"))
            t = OxmlElement("w:t")
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            t.text = piece
            r.append(t)
            p._p.append(r)


def clone_with_text(p, text: str):
    el = copy.deepcopy(p._p)
    from docx.text.paragraph import Paragraph
    q = Paragraph(el, p._parent)
    set_text(q, text)
    return el


def ppr(el):
    pp = el.find(qn("w:pPr"))
    if pp is None:
        pp = OxmlElement("w:pPr")
        el.insert(0, pp)
    return pp


def set_style(el, style_id: str) -> None:
    pp = ppr(el)
    ps = pp.find(qn("w:pStyle"))
    if ps is None:
        ps = OxmlElement("w:pStyle")
        pp.insert(0, ps)
    ps.set(qn("w:val"), style_id)


def para_prop(el, tag: str, **attrs) -> None:
    pp = ppr(el)
    old = pp.find(qn(tag))
    if old is not None:
        pp.remove(old)
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), v)
    pp.append(e)


def no_numbering(el) -> None:
    para_prop(el, "w:numPr")
    num = ppr(el).find(qn("w:numPr"))
    il = OxmlElement("w:ilvl"); il.set(qn("w:val"), "0")
    ni = OxmlElement("w:numId"); ni.set(qn("w:val"), "0")
    num.append(il); num.append(ni)


def run_props(el, bold=None, italic=None, size=None, font=None) -> None:
    for r in el.iter(qn("w:r")):
        rp = r.find(qn("w:rPr"))
        if rp is None:
            rp = OxmlElement("w:rPr")
            r.insert(0, rp)
        rs = rp.find(qn("w:rStyle"))
        if rs is not None and rs.get(qn("w:val")) in ("VerbatimChar", "Hyperlink"):
            rp.remove(rs)
        if font:
            f = OxmlElement("w:rFonts")
            for a in ("ascii", "hAnsi", "cs"):
                f.set(qn("w:" + a), font)
            rp.insert(0, f)
        if bold is not None:
            b = OxmlElement("w:b")
            if not bold:
                b.set(qn("w:val"), "0")
            rp.append(b)
        if italic is not None:
            i = OxmlElement("w:i")
            if not italic:
                i.set(qn("w:val"), "0")
            rp.append(i)
        if size:
            for tag in ("w:sz", "w:szCs"):
                s = OxmlElement(tag)
                s.set(qn("w:val"), str(int(size * 2)))
                rp.append(s)


def col_widths(rows, size):
    """Every column gets at least its longest word; the rest of the width goes where it removes most wrapped lines."""
    pad = 140
    body, head = size * 20 * 0.53, size * 20 * 0.62
    ncol = len(rows[0])
    tw = [[(head if i == 0 else body) * len(c) for c in r] for i, r in enumerate(rows)]
    mins = [max((head if i == 0 else body) * len(w) for i, r in enumerate(rows) for w in (r[j].split() or [""])) + pad
            for j in range(ncol)]
    mins = [m + 60 if m <= 800 else m for m in mins]  # short labels such as "P10" need a little more than the estimate
    nats = [max(max(r[j] for r in tw) + pad, mins[j]) for j in range(ncol)]
    if sum(mins) >= TEXT_W:
        # keep narrow columns (short labels such as "P10") whole; shrink only the wide ones
        small = [m <= 800 for m in mins]
        rest = TEXT_W - sum(m for m, s in zip(mins, small) if s)
        big = sum(m for m, s in zip(mins, small) if not s)
        return [int(m) if s else int(rest * m / big) for m, s in zip(mins, small)]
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


def style_table(tbl, sid) -> None:
    """Journal rule: no vertical lines. Horizontal rules at top, under the header and at the bottom; 10 pt (9 pt if wide)."""
    rows = [[("".join(t.text or "" for t in tc.iter(qn("w:t")))) for tc in tr.findall(qn("w:tc"))]
            for tr in tbl.findall(qn("w:tr"))]
    # 9 pt for wide tables and for the dense reproducibility table (long cells); 10 pt (template) otherwise
    dense = max(len(c) for r in rows for c in r) > 150
    size = 9 if len(rows[0]) >= 7 or dense else 10
    tp = tbl.find(qn("w:tblPr"))
    for tag in ("w:tblStyle", "w:tblW", "w:tblLayout", "w:jc", "w:tblCellMar", "w:tblBorders", "w:tblLook"):
        for old in tp.findall(qn(tag)):
            tp.remove(old)
    w_ = OxmlElement("w:tblW"); w_.set(qn("w:w"), str(TEXT_W)); w_.set(qn("w:type"), "dxa"); tp.append(w_)
    jc = OxmlElement("w:jc"); jc.set(qn("w:val"), "center"); tp.append(jc)
    bd = OxmlElement("w:tblBorders")
    for side in ("top", "bottom"):
        e = OxmlElement("w:" + side)
        for k, v in (("val", "single"), ("sz", "8"), ("space", "0"), ("color", "000000")):
            e.set(qn("w:" + k), v)
        bd.append(e)
    for side in ("left", "right", "insideV", "insideH"):
        e = OxmlElement("w:" + side); e.set(qn("w:val"), "nil"); bd.append(e)
    tp.append(bd)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tp.append(lay)
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement("w:" + side); e.set(qn("w:w"), "40"); e.set(qn("w:type"), "dxa"); mar.append(e)
    tp.append(mar)
    widths = col_widths(rows, size)
    grid = tbl.find(qn("w:tblGrid"))
    for gc, wv in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(wv))
    for ri, tr in enumerate(tbl.findall(qn("w:tr"))):
        trp = tr.find(qn("w:trPr"))
        if trp is None:
            trp = OxmlElement("w:trPr"); tr.insert(0, trp)
        trp.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trp.append(OxmlElement("w:tblHeader"))
        for j, tc in enumerate(tr.findall(qn("w:tc"))):
            tcp = tc.find(qn("w:tcPr"))
            if tcp is None:
                tcp = OxmlElement("w:tcPr"); tc.insert(0, tcp)
            for old in tcp.findall(qn("w:tcW")) + tcp.findall(qn("w:tcBorders")):
                tcp.remove(old)
            tw = OxmlElement("w:tcW"); tw.set(qn("w:w"), str(widths[j])); tw.set(qn("w:type"), "dxa"); tcp.insert(0, tw)
            if ri == 0:  # rule under the header row
                b = OxmlElement("w:tcBorders"); e = OxmlElement("w:bottom")
                for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "000000")):
                    e.set(qn("w:" + k), v)
                b.append(e); tcp.append(b)
            for p in tc.findall(qn("w:p")):
                set_style(p, sid["center"] if j and not dense else sid["left"])
                para_prop(p, "w:spacing", line="240", lineRule="auto", before="0", after="0")
                para_prop(p, "w:jc", val="left" if j == 0 or dense else "center")
                run_props(p, bold=True if ri == 0 else None, size=size)


# Word expects the children of pPr / rPr / tblPr / tcPr in schema order and without duplicates.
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
}


def normalize(root) -> None:
    for kind, seq in ORDER.items():
        rank = {n: i for i, n in enumerate(seq.split())}
        for el in root.iter(qn("w:" + kind)):
            kids = [c for c in el if c.tag.startswith("{" + W + "}")]
            last = {}
            for c in kids:
                last[c.tag] = c
            for c in kids:
                el.remove(c)
            keep = [c for c in kids if last[c.tag] is c]
            keep.sort(key=lambda c: rank.get(c.tag.split("}")[1], 999))
            for c in keep:
                el.append(c)


# ---------------------------------------------------------------- build
def main() -> None:
    d = parse(MD.read_text(encoding="utf-8"))
    body_md, refs = split_refs(d["BODY"])
    check_citations(body_md, len(refs))
    body_md = re.sub(r"<!--.*?-->\n?", "", body_md, flags=re.S)

    tdir = Path(tempfile.mkdtemp(dir=HERE))
    try:
        bmd = tdir / "body.md"
        bmd.write_text(body_md, encoding="utf-8")
        bdocx = tdir / "body.docx"
        subprocess.run(["pandoc", str(bmd), "-o", str(bdocx), f"--resource-path={PAPER}",
                        "-f", "markdown+pipe_tables+implicit_figures-auto_identifiers"], check=True, cwd=PAPER)
        src = Document(str(bdocx))
        # pandoc shrinks images to its default text width (14.8 cm); restore the widths given in the markdown
        # ({width=..cm}), so that figure labels drawn for 16 cm stay >= 8 pt at their printed size
        want = [float(w) for w in re.findall(r"!\[[^\]]*\]\([^)]*\)\{width=([\d.]+)cm\}", body_md)]
        inl = list(src.element.body.iter("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline"))
        assert len(inl) == len(want), (len(inl), len(want))
        for el, wcm in zip(inl, want):
            ext = el.find("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent")
            cx, cy = int(ext.get("cx")), int(ext.get("cy"))
            ncx = int(wcm * 360000); ncy = int(cy * ncx / cx)
            for e in [ext] + list(el.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}ext")):
                if e.get("cx"):
                    e.set("cx", str(ncx)); e.set("cy", str(ncy))
        doc = Document(str(TEMPLATE))
        sid = {k: doc.styles[n].style_id for k, n in {
            "text": "CSN: Text", "h1": "CSN: Header 1", "h": "CSN: Header", "fig": "CSN: Figure", "figname": "CSN: Fig name",
            "tabnum": "CSN: Table number", "tabtitle": "CSN: Table Title", "center": "CSN: In table center",
            "left": "CSN: In table left", "lit": "CSN: Literature Sources"}.items()}
        P = doc.paragraphs
        T = {i: P[i] for i in range(len(P))}
        # ---- Ukrainian title block (template paragraphs 0-18)
        # volume line: the template pushes "ISSN" right with eight tabs, which wraps on A4; use one right tab stop
        vol = T[1]._p
        runs = vol.findall(qn("w:r"))
        i_issn = next(i for i, r in enumerate(runs) if "ISSN" in "".join(t.text or "" for t in r.iter(qn("w:t"))))
        i_year = max(i for i, r in enumerate(runs[:i_issn]) if re.search(r"\d", "".join(t.text or "" for t in r.iter(qn("w:t")))))
        for r in runs[i_year + 1:i_issn]:
            vol.remove(r)
        tab_run = OxmlElement("w:r"); tab_run.append(OxmlElement("w:tab")); runs[i_issn].addprevious(tab_run)
        tabs = OxmlElement("w:tabs"); tb = OxmlElement("w:tab"); tb.set(qn("w:val"), "right"); tb.set(qn("w:pos"), str(TEXT_W))
        tabs.append(tb); ppr(vol).append(tabs)
        set_text(T[3], d["UDK"])
        set_text(T[5], d["TITLE"])
        set_text(T[7], d["AUTHORS"])
        aff = d["AFFIL"].split("\n")
        set_text(T[9], aff[0]); set_text(T[10], aff[1])
        set_text(T[11], d["EMAIL"]); set_text(T[12], d["ORCID"])
        set_text(T[16], d["COPYRIGHT"])
        abstract = clone_with_text(T[19], d["ABSTRACT"])
        keywords = clone_with_text(T[23], d["KEYWORDS"])
        cc_note = T[28]._p
        # ---- English block (template paragraphs 83-101)
        set_text(T[83], d["EN_TITLE"]); set_text(T[85], d["EN_AUTHORS"])
        eaff = d["EN_AFFIL"].split("\n")
        set_text(T[87], eaff[0]); set_text(T[88], eaff[1])
        set_text(T[89], d["EN_EMAIL"]); set_text(T[90], d["EN_ORCID"]); set_text(T[94], d["EN_COPYRIGHT"])
        en_abstract = clone_with_text(T[97], d["EN_ABSTRACT"])
        en_keywords = clone_with_text(T[101], d["EN_KEYWORDS"])
        refs_head = T[68]._p
        lit_proto = T[75]
        ref_els = [clone_with_text(lit_proto, r) for r in refs]

        # ---- body from pandoc, restyled
        heads_unnumbered = {"Декларації", "Декларація про використання штучного інтелекту"}
        moved = []
        first_text_done = False
        figno = 1000
        for el in list(src.element.body):
            if el.tag == qn("w:sectPr"):
                continue
            el = copy.deepcopy(el)
            if el.tag == qn("w:p"):
                ps = el.find(qn("w:pPr") + "/" + qn("w:pStyle"))
                st = ps.get(qn("w:val")) if ps is not None else "Normal"
                text = "".join(t.text or "" for t in el.iter(qn("w:t")))
                if st in ("Heading2",):
                    if text.strip() in heads_unnumbered:
                        set_style(el, sid["h"])
                    else:
                        set_style(el, sid["h1"])
                    para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", before="120", after="60", line="264", lineRule="auto")
                elif st == "Heading3":
                    set_style(el, sid["text"]); run_props(el, bold=True); para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", before="60", line="264", lineRule="auto")
                elif st in ("ImageCaption",):
                    set_style(el, sid["figname"]); para_prop(el, "w:ind", firstLine="0"); para_prop(el, "w:keepLines")
                    para_prop(el, "w:spacing", after="120", line="264", lineRule="auto")
                elif st in ("CaptionedFigure", "Figure") or el.find(".//" + qn("w:drawing")) is not None:
                    set_style(el, sid["fig"]); para_prop(el, "w:ind", firstLine="0"); para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", before="60", line="240", lineRule="auto")
                elif st == "TableCaption":
                    m = re.match(r"(Таблиця \d+) – (.*)", text, re.S)
                    num = OxmlElement("w:p"); set_style(num, sid["tabnum"]); para_prop(num, "w:keepNext")
                    para_prop(num, "w:spacing", before="120")
                    r = OxmlElement("w:r"); t = OxmlElement("w:t"); t.text = m.group(1); r.append(t); num.append(r)
                    moved.append(num)
                    # drop the "Таблиця N – " prefix from the caption runs
                    prefix = m.group(1) + " – "
                    for t in el.iter(qn("w:t")):
                        if not prefix:
                            break
                        cut = min(len(prefix), len(t.text or ""))
                        if (t.text or "")[:cut] == prefix[:cut]:
                            t.text = t.text[cut:]; prefix = prefix[cut:]
                    set_style(el, sid["tabtitle"]); para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", after="60")
                elif st == "SourceCode":
                    set_style(el, sid["text"]); para_prop(el, "w:ind", firstLine="0", left="567")
                    para_prop(el, "w:jc", val="left"); para_prop(el, "w:spacing", line="240", lineRule="auto")
                    run_props(el, size=9, font="Courier New")
                else:
                    set_style(el, sid["text"])
                    if el.find(".//" + qn("m:oMathPara")) is not None:
                        para_prop(el, "w:ind", firstLine="0"); para_prop(el, "w:jc", val="center")
                    run_props(el)
            elif el.tag == qn("w:tbl"):
                style_table(el, sid)
            # images: re-link to the template package
            for blip in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
                rid = blip.get(qn("r:embed"))
                part = src.part.related_parts[rid]
                blip.set(qn("r:embed"), doc.part.relate_to(part, RT.IMAGE))
            for dp in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr"):
                figno += 1; dp.set("id", str(figno))
            moved.append(el)
            if (not first_text_done and el.tag == qn("w:p") and
                    el.find(qn("w:pPr") + "/" + qn("w:pStyle")).get(qn("w:val")) == sid["text"]):
                # licence note at the foot of page 1, after the first paragraph (as in the template); space after it
                # so that its logo (anchored 0.39 cm below the paragraph top, 0.64 cm high) never covers the next line
                para_prop(cc_note, "w:spacing", before="192", after="200", line="264", lineRule="auto")
                moved.append(cc_note)
                first_text_done = True

        # ---- assemble the document body in the template order
        body = doc.element.body
        keep_head = [T[i]._p for i in range(0, 19)]
        en_block = [T[i]._p for i in range(80, 97)]
        sect = body.find(qn("w:sectPr"))
        new = keep_head + [abstract, keywords, T[24]._p] + moved + [refs_head] + ref_els + en_block + [en_abstract, en_keywords]
        for el in list(body):
            if el is not sect:
                body.remove(el)
        for el in new:
            sect.addprevious(el)
        # ---- page: A4 (author instructions; the template file itself is set to Letter)
        pg = sect.find(qn("w:pgSz")); pg.set(qn("w:w"), "11906"); pg.set(qn("w:h"), "16838")
        # ---- running heads: odd pages title, even pages authors
        for rel in doc.part.rels.values():
            if rel.reltype == RT.HEADER:
                hdr = rel.target_part
                from docx.text.paragraph import Paragraph
                for p in hdr.element.findall(qn("w:p")):
                    txt = "".join(t.text or "" for t in p.iter(qn("w:t")))
                    if "Назва статті" in txt:
                        set_text(Paragraph(p, None), d["RUNNING_TITLE"])
                    elif "Петренко" in txt:
                        set_text(Paragraph(p, None), d["AUTHORS"])
        cp = doc.core_properties
        cp.title = d["TITLE"].capitalize(); cp.author = d["AUTHORS"]; cp.subject = ""; cp.keywords = ""; cp.comments = ""
        cp.last_modified_by = d["AUTHORS"]
        normalize(doc.element.body)
        for rel in doc.part.rels.values():
            if rel.reltype == RT.HEADER:
                normalize(rel.target_part.element)
        doc.save(str(OUT))
        n_eq = len(doc.element.body.findall(".//" + qn("m:oMath")))
        print(f"wrote {OUT.name}: {len(doc.tables)} tables, {n_eq} equations, {len(refs)} references")
        # ---- PDF via LibreOffice
        prof = tdir / "lo_profile"
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf",
                        "--outdir", str(HERE), str(OUT)], check=True, capture_output=True, timeout=300)
        info = subprocess.run(["pdfinfo", str(OUT.with_suffix(".pdf"))], capture_output=True, text=True).stdout
        pages = re.search(r"Pages:\s+(\d+)", info).group(1)
        size = re.search(r"Page size:\s+(.*)", info).group(1)
        print(f"PDF: {pages} pages, {size}")
    finally:
        shutil.rmtree(tdir, ignore_errors=True)


if __name__ == "__main__":
    main()
