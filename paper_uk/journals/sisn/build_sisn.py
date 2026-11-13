#!/usr/bin/env python3
"""Build the SISN submission version (Вісник НУ «Львівська політехніка». Інформаційні системи та мережі).

Source: stattia_fcabr_sisn.md (blocks marked <!-- @KEY -->). Base document: the journal's own Word template
(_src/tpl/template.docx, from https://science.lpnu.ua/uk/sisn/instrukciya-dlya-avtoriv). Its section settings
(A4; margins left 1.8, right 2.5, top 2, bottom 2.7 cm; header 1.25, footer 1.6 cm; page number centred at the bottom),
styles and the paragraph formatting of its sample paragraphs (UDC, title, author, affiliation, e-mail/ORCID, ©,
abstract, keywords, headings, body text TNR 11 pt with 1 cm indent and line spacing 1.1, table number/title/source,
figure caption, references with hanging indent, English block) are cloned and filled with our text. The body is
converted by pandoc (formulas as Word equations, tables, figures) and given the template's formatting.
Then the PDF is rendered with LibreOffice and the page count is printed.

Usage: python3 build_sisn.py   (writes stattia_fcabr_sisn.docx and .pdf next to this script)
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
MD = HERE / "stattia_fcabr_sisn.md"
TEMPLATE = HERE / "_src" / "tpl" / "template.docx"
OUT = HERE / "stattia_fcabr_sisn.docx"
TEXT_W = 9467  # twips: 21 - 1.8 - 2.5 = 16.7 cm
FONT = "Times New Roman"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def parse(md: str) -> dict:
    md = re.sub(r"^---\n.*?\n---\n", "", md, count=1, flags=re.S)
    parts = re.split(r"<!-- @([A-Z_]+) -->\n", md)
    return {k: re.sub(r"<!--.*?-->", "", v, flags=re.S).strip() for k, v in zip(parts[1::2], parts[2::2])}


# ---------------------------------------------------------------- xml helpers
def ppr(el):
    pp = el.find(qn("w:pPr"))
    if pp is None:
        pp = OxmlElement("w:pPr")
        el.insert(0, pp)
    return pp


def para_prop(el, tag, **attrs):
    pp = ppr(el)
    for old in pp.findall(qn(tag)):
        pp.remove(old)
    e = OxmlElement(tag)
    for k, v in attrs.items():
        e.set(qn("w:" + k), v)
    pp.append(e)
    return e


def text_of(el) -> str:
    return "".join(t.text or "" for t in el.iter(qn("w:t")))


def mk_run(text, rpr=None, bold=None, italic=None, size=None, sup=False):
    r = OxmlElement("w:r")
    rp = copy.deepcopy(rpr) if rpr is not None else OxmlElement("w:rPr")
    r.append(rp)
    set_rpr(rp, bold=bold, italic=italic, size=size)
    if sup:
        v = OxmlElement("w:vertAlign"); v.set(qn("w:val"), "superscript"); rp.append(v)
    t = OxmlElement("w:t")
    t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    t.text = text
    r.append(t)
    return r


def set_rpr(rp, bold=None, italic=None, size=None, font=FONT, lang="uk-UA"):
    for tag in ("w:rStyle", "w:color"):
        for o in rp.findall(qn(tag)):
            rp.remove(o)
    c = OxmlElement("w:color"); c.set(qn("w:val"), "auto"); rp.append(c)
    if font:
        for o in rp.findall(qn("w:rFonts")):
            rp.remove(o)
        f = OxmlElement("w:rFonts")
        for a in ("ascii", "hAnsi", "cs", "eastAsia"):
            f.set(qn("w:" + a), font)
        rp.insert(0, f)
    for tag, val in (("w:b", bold), ("w:bCs", bold), ("w:i", italic), ("w:iCs", italic)):
        if val is not None:
            for o in rp.findall(qn(tag)):
                rp.remove(o)
            e = OxmlElement(tag)
            if not val:
                e.set(qn("w:val"), "0")
            rp.append(e)
    if size:
        for tag in ("w:sz", "w:szCs"):
            for o in rp.findall(qn(tag)):
                rp.remove(o)
            e = OxmlElement(tag); e.set(qn("w:val"), str(int(size * 2))); rp.append(e)
    if lang and rp.find(qn("w:lang")) is None:
        e = OxmlElement("w:lang"); e.set(qn("w:val"), lang); rp.append(e)


def all_runs(el, **kw):
    for r in el.iter(qn("w:r")):
        if r.getparent().tag.startswith("{" + M + "}"):
            continue  # runs inside equations keep the math font
        rp = r.find(qn("w:rPr"))
        if rp is None:
            rp = OxmlElement("w:rPr"); r.insert(0, rp)
        set_rpr(rp, **kw)


def proto_p(tpl_p, runs):
    """New paragraph with the template paragraph's pPr and the given runs."""
    p = OxmlElement("w:p")
    src = tpl_p._p.find(qn("w:pPr"))
    if src is not None:
        p.append(copy.deepcopy(src))
    for r in runs:
        p.append(r)
    return p


def first_rpr(tpl_p, skip_sup=True):
    for r in tpl_p._p.findall(qn("w:r")):
        rp = r.find(qn("w:rPr"))
        if r.find(qn("w:t")) is None:
            continue
        if skip_sup and rp is not None and rp.find(qn("w:vertAlign")) is not None:
            continue
        return copy.deepcopy(rp) if rp is not None else OxmlElement("w:rPr")
    return OxmlElement("w:rPr")


def md_runs(text, rpr, **kw):
    """Runs from text with *italic* spans (used for the APA references)."""
    out = []
    for i, part in enumerate(re.split(r"\*", text)):
        if part:
            out.append(mk_run(part, rpr, italic=True if i % 2 else kw.get("italic"), bold=kw.get("bold"), size=kw.get("size")))
    return out


def abs_runs(text, rpr):
    """Abstract runs: italic text, with the **structure labels** (Актуальність, Мета і метод, ...) bold italic."""
    out = []
    for i, part in enumerate(text.split("**")):
        if part:
            out.append(mk_run(part, rpr, bold=bool(i % 2), italic=True))
    return out


def replace_pPr(el, tpl_p):
    old = el.find(qn("w:pPr"))
    if old is not None:
        el.remove(old)
    src = tpl_p._p.find(qn("w:pPr"))
    if src is not None:
        el.insert(0, copy.deepcopy(src))


# ---------------------------------------------------------------- tables
def col_widths(rows, size):
    pad = 120
    body, head = size * 20 * 0.52, size * 20 * 0.68  # bold header glyphs are wider: keep short header words unbroken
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


def style_table(tbl, cell_proto) -> None:
    """Template table: style "af" (grid), centred, cell text TNR 10 pt centred (9/8 pt for wide tables)."""
    rows = [[text_of(tc) for tc in tr.findall(qn("w:tc"))] for tr in tbl.findall(qn("w:tr"))]
    ncol = len(rows[0])
    size = 8 if ncol >= 9 else 9 if ncol >= 6 else 10
    tp = tbl.find(qn("w:tblPr"))
    for c in list(tp):
        tp.remove(c)
    st = OxmlElement("w:tblStyle"); st.set(qn("w:val"), "af"); tp.append(st)
    w_ = OxmlElement("w:tblW"); w_.set(qn("w:w"), str(TEXT_W)); w_.set(qn("w:type"), "dxa"); tp.append(w_)
    jc = OxmlElement("w:jc"); jc.set(qn("w:val"), "center"); tp.append(jc)
    bd = OxmlElement("w:tblBorders")
    for side in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement("w:" + side)
        for k, v in (("val", "single"), ("sz", "4"), ("space", "0"), ("color", "000000")):
            e.set(qn("w:" + k), v)
        bd.append(e)
    tp.append(bd)
    lay = OxmlElement("w:tblLayout"); lay.set(qn("w:type"), "fixed"); tp.append(lay)
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement("w:" + side); e.set(qn("w:w"), "45"); e.set(qn("w:type"), "dxa"); mar.append(e)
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
            va = OxmlElement("w:vAlign"); va.set(qn("w:val"), "center"); tcp.append(va)
            for p in tc.findall(qn("w:p")):
                replace_pPr(p, cell_proto)
                para_prop(p, "w:spacing", before="0", after="0", line="240", lineRule="auto")
                para_prop(p, "w:jc", val="left" if (ri > 0 and (ncol <= 2 or (j == 0 and ncol <= 6))) else "center")
                all_runs(p, bold=True if ri == 0 else None, size=size)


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
    "trPr": "cnfStyle divId gridBefore gridAfter wBefore wAfter cantSplit trHeight tblHeader tblCellSpacing jc hidden",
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
    refs = [r.strip() for r in d["REFS"].split("\n\n") if r.strip()]
    keys = [r.replace("*", "").lower() for r in refs]
    assert keys == sorted(keys), "references must be in alphabetical order"
    body_md = d["BODY"]
    for grp in re.findall(r"\(([^()]*\d{4}[a-z]?|[^()]*n\.d\.)\)", body_md):
        if grp.count(";") >= 3:
            sys.exit(f"more than 3 sources in one citation: {grp}")

    tdir = Path(tempfile.mkdtemp(dir=HERE))
    try:
        bmd = tdir / "body.md"
        bmd.write_text(body_md, encoding="utf-8")
        bdocx = tdir / "body.docx"
        subprocess.run(["pandoc", str(bmd), "-o", str(bdocx), f"--resource-path={PAPER}",
                        "-f", "markdown+pipe_tables+implicit_figures-auto_identifiers"], check=True, cwd=PAPER)
        src = Document(str(bdocx))
        doc = Document(str(TEMPLATE))
        T = doc.paragraphs
        # template prototypes (paragraph indices of shablonstattinovyy0409.docx)
        P_UDK, P_TITLE, P_AUTH, P_AFF, P_CONT, P_COPY, P_ABS, P_KW = T[0], T[1], T[3], T[4], T[7], T[9], T[10], T[11]
        P_H1, P_TEXT, P_TABNUM, P_TABTITLE, P_TABSRC = T[14], T[15], T[56], T[57], T[58]
        P_FIG, P_FIGCAP, P_ACK, P_COI, P_CONTRIB, P_REFH, P_REF = T[64], T[65], T[90], T[97], T[104], T[110], T[123]
        P_ETITLE, P_EAUTH, P_EAFF, P_ECONT, P_ECOPY, P_EABS, P_EKW, P_EMPTY = T[130], T[131], T[132], T[134], T[136], T[137], T[138], T[12]
        assert text_of(P_REF._p).startswith("Beaver") and "ARTICLE TITLE" in text_of(P_ETITLE._p), "template changed"
        cell_proto = doc.tables[0].rows[0].cells[0].paragraphs[0]

        out = []
        # ---- title block in the template order: УДК, title, author, affiliation, e-mail/ORCID, ©, abstract, keywords
        out.append(proto_p(P_UDK, [mk_run(d["UDK"], first_rpr(P_UDK))]))
        out.append(proto_p(P_TITLE, [mk_run(d["TITLE"], first_rpr(P_TITLE))]))
        out.append(proto_p(P_AUTH, [mk_run(d["AUTHORS"], first_rpr(P_AUTH))]))
        out.append(proto_p(P_AFF, [mk_run(d["AFFIL"], first_rpr(P_AFF))]))
        out.append(proto_p(P_CONT, [mk_run(d["CONTACT"], first_rpr(P_CONT))]))
        out.append(proto_p(P_COPY, [mk_run(d["COPYRIGHT"], first_rpr(P_COPY))]))
        out.append(proto_p(P_ABS, [mk_run("Анотація. ", OxmlElement("w:rPr")),
                                   *abs_runs(d["ABSTRACT"], OxmlElement("w:rPr"))]))
        out.append(proto_p(P_KW, [mk_run("Ключові слова – ", OxmlElement("w:rPr")),
                                  mk_run(d["KEYWORDS"], OxmlElement("w:rPr"))]))

        # ---- body from pandoc, given the template formatting
        heads = {"Подяки": P_ACK, "Конфлікт інтересів": P_COI, "Внесок кожного автора": P_CONTRIB}
        figno = 1000
        fig_w = [float(x) for x in re.findall(r"\]\(figures/[^)]*\)\{width=([\d.]+)cm\}", body_md)]
        assert all(x * 360000 <= TEXT_W * 635 for x in fig_w), "figure wider than the text column"
        for el in list(src.element.body):
            if el.tag == qn("w:sectPr"):
                continue
            el = copy.deepcopy(el)
            for bm in list(el.iter(qn("w:bookmarkStart"))) + list(el.iter(qn("w:bookmarkEnd"))):
                bm.getparent().remove(bm)
            if el.tag == qn("w:p"):
                ps = el.find(qn("w:pPr") + "/" + qn("w:pStyle"))
                st = ps.get(qn("w:val")) if ps is not None else "Normal"
                text = text_of(el)
                if st.startswith("Heading"):
                    proto = next((p for k, p in heads.items() if text.startswith(k)), P_H1)
                    replace_pPr(el, proto)
                    para_prop(el, "w:keepNext")
                    all_runs(el, bold=True, italic=False, size=11)
                elif st == "ImageCaption":
                    replace_pPr(el, P_FIGCAP); para_prop(el, "w:keepLines")
                    all_runs(el, italic=True, size=10)
                elif el.find(".//" + qn("w:drawing")) is not None:
                    replace_pPr(el, P_FIG); para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", before="120", after="0", line="240", lineRule="auto")
                elif st == "TableCaption":
                    m = re.match(r"Таблиця (\d+) – (.*)", text, re.S)
                    num = proto_p(P_TABNUM, [mk_run(f"Таблиця {m.group(1)}.", first_rpr(P_TABNUM))])
                    para_prop(num, "w:keepNext"); para_prop(num, "w:spacing", before="120", after="0", line="264", lineRule="auto")
                    out.append(num)
                    prefix = f"Таблиця {m.group(1)} – "
                    for t in el.iter(qn("w:t")):
                        if not prefix:
                            break
                        cut = min(len(prefix), len(t.text or ""))
                        if (t.text or "")[:cut] == prefix[:cut]:
                            t.text = t.text[cut:]; prefix = prefix[cut:]
                    replace_pPr(el, P_TABTITLE); para_prop(el, "w:keepNext")
                    para_prop(el, "w:ind", firstLine="0")
                    para_prop(el, "w:spacing", before="0", after="60", line="264", lineRule="auto")
                    all_runs(el, bold=True)
                elif text.startswith("Джерело: розроблено автором"):
                    replace_pPr(el, P_TABSRC); para_prop(el, "w:spacing", before="40", after="120", line="264", lineRule="auto")
                    all_runs(el, italic=True, size=10)
                elif st == "SourceCode":
                    replace_pPr(el, P_TEXT); para_prop(el, "w:ind", firstLine="0", left="567")
                    para_prop(el, "w:jc", val="left"); para_prop(el, "w:spacing", before="60", after="60", line="240", lineRule="auto")
                    para_prop(el, "w:keepLines")
                    all_runs(el, size=9, font="Courier New")
                else:
                    replace_pPr(el, P_TEXT)
                    if el.find(".//" + qn("m:oMathPara")) is not None:
                        para_prop(el, "w:ind", firstLine="0"); para_prop(el, "w:jc", val="center")
                        para_prop(el, "w:spacing", before="60", after="60", line="264", lineRule="auto")
                    all_runs(el, italic=None)
                    # template body text paragraphs: plain (the prototype's own sample run is italic)
            elif el.tag == qn("w:tbl"):
                style_table(el, cell_proto)
            for blip in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
                rid = blip.get(qn("r:embed"))
                blip.set(qn("r:embed"), doc.part.relate_to(src.part.related_parts[rid], RT.IMAGE))
            for dp in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr"):
                figno += 1; dp.set("id", str(figno))
            for inl in el.iter(WP + "inline"):
                # pandoc caps images at its own default text width (14.8 cm); restore the width given in the source
                # ({width=16cm}), which is the native size of the figures, so labels keep their designed >= 8 pt.
                want = int(round(fig_w.pop(0) * 360000))
                ext = inl.find(WP + "extent")
                cx, cy = int(ext.get("cx")), int(ext.get("cy"))
                if cx != want:
                    ncy = str(int(round(cy * want / cx)))
                    for e in [ext] + list(inl.iter(A + "ext")):
                        e.set("cx", str(want)); e.set("cy", ncy)
            for np_ in list(el.iter(qn("w:numPr"))):
                np_.getparent().remove(np_)
            out.append(el)

        # ---- references (APA 7, unnumbered, alphabetical, hanging indent)
        out.append(proto_p(P_REFH, [mk_run(d["REFS_HEAD"], first_rpr(P_REFH))]))
        rrp = first_rpr(P_REF)
        for r in refs:
            el = proto_p(P_REF, md_runs(r, rrp))
            para_prop(el, "w:jc", val="left")  # justified entries stretch long URLs/DOIs
            out.append(el)
        out.append(proto_p(P_EMPTY, []))
        # ---- English block after the references (template: bilingual information for a Ukrainian article)
        out.append(proto_p(P_ETITLE, [mk_run(d["EN_TITLE"], first_rpr(P_ETITLE))]))
        out.append(proto_p(P_EAUTH, [mk_run(d["EN_AUTHORS"], first_rpr(P_EAUTH))]))
        out.append(proto_p(P_EAFF, [mk_run(d["EN_AFFIL"], first_rpr(P_EAFF))]))
        out.append(proto_p(P_ECONT, [mk_run(d["EN_CONTACT"], first_rpr(P_ECONT))]))
        out.append(proto_p(P_ECOPY, [mk_run(d["EN_COPYRIGHT"], first_rpr(P_ECOPY))]))
        for el in out[-5:]:
            para_prop(el, "w:keepNext")  # keep the English title block together with the abstract
        er = first_rpr(P_EABS)
        out.append(proto_p(P_EABS, [mk_run("Abstract. ", er, bold=True, italic=False),
                                    *abs_runs(d["EN_ABSTRACT"], er)]))
        out.append(proto_p(P_EKW, [mk_run("Keywords – ", first_rpr(P_EKW), bold=True),
                                   mk_run(d["EN_KEYWORDS"], first_rpr(P_EKW), bold=True)]))

        body = doc.element.body
        sect = body.find(qn("w:sectPr"))
        for el in list(body):
            if el is not sect:
                body.remove(el)
        for el in out:
            sect.addprevious(el)
        cp = doc.core_properties
        cp.title = d["TITLE"].capitalize(); cp.author = "Макогон П."; cp.subject = ""; cp.keywords = ""
        cp.comments = ""; cp.last_modified_by = "Макогон П."; cp.category = ""
        assert not fig_w, "figure widths not matched to images"
        normalize(doc.element.body)
        doc.save(str(OUT))
        n_eq = len(doc.element.body.findall(".//" + qn("m:oMath")))
        print(f"wrote {OUT.name}: {len(doc.tables)} tables, {n_eq} equations, {len(refs)} references")
        # ---- PDF via LibreOffice
        prof = tdir / "lo_profile"
        subprocess.run(["soffice", f"-env:UserInstallation=file://{prof}", "--headless", "--convert-to", "pdf",
                        "--outdir", str(HERE), str(OUT)], check=True, capture_output=True, timeout=300)
        info = subprocess.run(["pdfinfo", str(OUT.with_suffix(".pdf"))], capture_output=True, text=True).stdout
        print("PDF:", re.search(r"Pages:\s+(\d+)", info).group(1), "pages,", re.search(r"Page size:\s+(.*)", info).group(1))
    finally:
        shutil.rmtree(tdir, ignore_errors=True)


if __name__ == "__main__":
    main()
