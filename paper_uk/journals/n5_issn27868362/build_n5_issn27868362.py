#!/usr/bin/env python3
"""Build the submission version for «Наукові записки ДУІКТ» (Державний університет
інформаційно-комунікаційних технологій, ISSN 2786-8362).

Source: stattia_fcabr_n5_issn27868362.md (blocks marked <!-- @KEY -->).
The journal's own site (journals.duikt.edu.ua) is blocked for this session, so the layout follows what could be
verified: the University's regulation on its professional journals (https://duikt.edu.ua/uploads/p_447_78826471.pdf,
items 4.1 and 4.3: Word, Times New Roman 12 pt, margins top 20 mm, left 30 mm, bottom 25 mm, all pages
numbered, reference list by DSTU 8302:2015, UDC index). The right margin is not stated there: 10 mm is used.
Paragraph formatting (title block, headings, formulas, tables, captions) is cloned from the Ukrainian template
of the same publisher's sister journal «Телекомунікаційні та інформаційні технології»
(_src/tpl_ua/template_ua.docx = https://duikt.edu.ua/uploads/p_130_55825695.docx); its journal header and
copyright footer are removed. The script is adapted from ../n4_issn24129070 (same publisher, same regulation).

Usage: python3 build_n5_issn27868362.py            single line spacing (fits the 20-page limit)
       python3 build_n5_issn27868362.py --interval 1.5   the regulation's "not less than 1.5" spacing,
                                                          written to *_interval15.docx/.pdf
"""
from __future__ import annotations

import copy
import datetime
import zipfile
import io
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from PIL import Image
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

HERE = Path(__file__).resolve().parent
KEY = "n5_issn27868362"
PAPER = HERE.parent.parent  # paper_uk: figures/ live there
MD = HERE / f"stattia_fcabr_{KEY}.md"
TEMPLATE = HERE / "_src" / "tpl_ua" / "template_ua.docx"
REFS_EN = "--no-refs-en" not in sys.argv  # transliterated References (APA): recommended, not required by the regulation
INTERVAL = 1.5 if "--interval" in sys.argv and sys.argv[sys.argv.index("--interval") + 1] == "1.5" else 1.0
OUT = HERE / (f"stattia_fcabr_{KEY}.docx" if INTERVAL == 1.0 else f"stattia_fcabr_{KEY}_interval15.docx")
TEXT_W = 9638  # twips: 210 - 30 - 10 = 170 mm
REF_PT = 10  # reference lists: 10 pt, as in the base article (the regulation sets 12 pt for the main text)
FONT = "Times New Roman"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"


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


def abs_runs(text):
    """Abstract text, italic 11 pt, with the structure labels (**Актуальність.** ...) in bold italic."""
    return [mk_run(part, OxmlElement("w:rPr"), bold=bool(i % 2), italic=True, size=11)
            for i, part in enumerate(text.split("**")) if part]


def plain(text):
    return text.replace("**", "")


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
    body, head = size * 20 * 0.52, size * 20 * 0.60
    ncol = len(rows[0])
    tw = [[(head if i == 0 else body) * len(c) for c in r] for i, r in enumerate(rows)]
    mins = [max((head if i == 0 else body) * len(w) for i, r in enumerate(rows) for w in (re.split(r"[ \t\n]+", r[j].strip()) or [""])) + pad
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
    """Template table: style "a7" (grid), centred, cell text TNR 10 pt (9/8 pt for wide tables); header bold."""
    rows = [[text_of(tc) for tc in tr.findall(qn("w:tc"))] for tr in tbl.findall(qn("w:tr"))]
    ncol = len(rows[0])
    size = 8 if ncol >= 9 else 9 if ncol >= 6 else 10
    tp = tbl.find(qn("w:tblPr"))
    for c in list(tp):
        tp.remove(c)
    st = OxmlElement("w:tblStyle"); st.set(qn("w:val"), "a7"); tp.append(st)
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
    if rows[0][:3] == ["Порівняння", "Показник", "Межа"]:  # Table 6: "Межа" must not split; taken from the last column
        need = 700 - widths[2]
        if need > 0:  # taken in equal parts from the four numeric columns, which have spare room
            widths[2] += need
            for j in range(3, 7):
                widths[j] -= -(-need // 4)
            widths[-1] += TEXT_W - sum(widths)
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
                para_prop(p, "w:jc", val="left" if (ri > 0 and (j == 0 and ncol <= 6 or ncol == 2)) else "center")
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
EQ_RE = re.compile(r"\$\$(.+?)\s*\\qquad \((\d+)\)\$\$", re.S)


def blank_line(el, before=True, after=True):
    """The sister template leaves one empty line before/after formulas, figures and tables; 6 pt is used here
    (not a requirement of this journal) to keep the 20-page limit."""
    sp = ppr(el).find(qn("w:spacing"))
    attrs = dict(sp.attrib) if sp is not None else {}
    e = para_prop(el, "w:spacing")
    for k, v in attrs.items():
        e.set(k, v)
    if before:
        e.set(qn("w:before"), "120")
    if after:
        e.set(qn("w:after"), "120")


def scrub_package(path: Path) -> None:
    """Rewrite docProps: no template leftovers; author only."""
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    who = "Макогон П."
    tmp = path.with_suffix(".tmp")
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/core.xml":
                x = data.decode("utf-8")
                x = re.sub(r"<cp:lastPrinted>.*?</cp:lastPrinted>", "", x)
                x = re.sub(r"<dc:creator>.*?</dc:creator>|<dc:creator/>", f"<dc:creator>{who}</dc:creator>", x)
                x = re.sub(r"<cp:lastModifiedBy>.*?</cp:lastModifiedBy>|<cp:lastModifiedBy/>",
                           f"<cp:lastModifiedBy>{who}</cp:lastModifiedBy>", x)
                x = re.sub(r"<cp:revision>.*?</cp:revision>", "<cp:revision>1</cp:revision>", x)
                x = re.sub(r"(<dcterms:(created|modified)[^>]*>).*?(</dcterms:\2>)", lambda m: m.group(1) + now + m.group(3), x)
                x = re.sub(r"<dc:description>.*?</dc:description>", "<dc:description></dc:description>", x)
                data = x.encode("utf-8")
            elif item.filename == "docProps/app.xml":
                x = data.decode("utf-8")
                for tag in ("Company", "Manager", "HyperlinkBase"):
                    x = re.sub(rf"<{tag}>.*?</{tag}>", f"<{tag}></{tag}>" if tag == "Company" else "", x)
                for tag in ("TotalTime", "Pages", "Words", "Characters", "Lines", "Paragraphs", "CharactersWithSpaces"):
                    x = re.sub(rf"<{tag}>.*?</{tag}>", "", x)
                data = x.encode("utf-8")
            zout.writestr(item, data)
    tmp.replace(path)


def main() -> None:
    d = parse(MD.read_text(encoding="utf-8"))
    refs_ua = [r.strip() for r in d["REFS_UA"].split("\n\n") if r.strip()]
    refs_en = [r.strip() for r in d["REFS_EN"].split("\n\n") if r.strip()]
    assert len(refs_ua) == len(refs_en) >= 10
    foreign = sum(1 for r in refs_ua if not re.search(r"[А-Яа-яІіЇїЄєҐґ]", r.replace("дата звернення", "")))
    kws = [k for k in d["KEYWORDS"].rstrip(".").split(", ")]
    assert 3 <= len(kws) <= 8 and 3 <= len(d["EN_KEYWORDS"].split(", ")) <= 8, "3 to 8 keywords"
    n_ua = len("Анотація. " + plain(d["ABSTRACT"]) + " Ключові слова: " + d["KEYWORDS"])
    n_en = len("Abstract. " + plain(d["EN_ABSTRACT"]) + " Keywords: " + d["EN_KEYWORDS"])
    assert n_ua >= 1800 and n_en >= 1800, "abstracts must have at least 1800 characters"
    body_md = d["BODY"]
    eqs = {}

    def eq(m):
        eqs[m.group(2)] = True
        return f"$\\displaystyle {m.group(1).strip()}$ EQNUM{m.group(2)}"
    body_md = EQ_RE.sub(eq, body_md)
    assert "$$" not in body_md, "unnumbered display formula left"
    for grp in re.findall(r"\[(\d+[;–][^\]]*)\]", body_md):
        sys.exit(f"citation must list each number in its own brackets: [{grp}]")

    tdir = Path(tempfile.mkdtemp(dir=HERE))
    try:
        # figures resampled to 300 dpi at their printed width and stored as 256-colour PNG,
        # so that the .docx stays under the 1.5 MB upload limit reported for the journal
        (tdir / "figures").mkdir()
        fig_cm = []  # printed widths in document order, from {width=..cm}
        for name, wcm in re.findall(r"\(figures/([\w.]+\.png)\)\{width=(\d+(?:\.\d+)?)cm\}", body_md):
            fig_cm.append(float(wcm))
            im = Image.open(PAPER / "figures" / name).convert("RGBA")
            bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im)
            px = int(float(wcm) / 2.54 * 300)
            im = bg.convert("RGB")
            if im.width > px:
                im = im.resize((px, round(im.height * px / im.width)), Image.LANCZOS)
            im.quantize(256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(
                tdir / "figures" / name, optimize=True, dpi=(300, 300))
        bmd = tdir / "body.md"
        bmd.write_text(body_md, encoding="utf-8")
        bdocx = tdir / "body.docx"
        subprocess.run(["pandoc", str(bmd), "-o", str(bdocx), f"--resource-path={tdir}",
                        "-f", "markdown+pipe_tables+implicit_figures-auto_identifiers"], check=True, cwd=tdir)
        src = Document(str(bdocx))
        doc = Document(str(TEMPLATE))
        T = doc.paragraphs
        # prototypes: paragraph indices of p_130_55825695.docx (Ukrainian template)
        P_UDK, P_EMPTY, P_AUTH, P_DEG, P_AFF, P_ORC, P_MAIL = T[0], T[1], T[2], T[3], T[4], T[5], T[6]
        P_TITLE, P_ABS, P_KW = T[14], T[16], T[18]
        P_EAUTH, P_EDEG, P_EAFF, P_EORC, P_EMAIL, P_ETITLE, P_EABS, P_EKW = T[20], T[21], T[22], T[23], T[24], T[32], T[34], T[35]
        P_H1, P_TEXT, P_SUB, P_SUB2, P_EQ, P_CODE = T[37], T[38], T[55], T[57], T[66], T[73]
        P_FIG, P_FIGCAP, P_TABNUM, P_TABTITLE, P_BEMPTY = T[85], T[86], T[91], T[92], T[39]
        P_REFH, P_REF, P_REFH_EN, P_RECV = T[109], T[111], T[117], T[121]
        assert text_of(P_TITLE._p) == "НАЗВА СТАТТІ" and text_of(P_REFH_EN._p) == "References" \
            and text_of(P_TABNUM._p).startswith("Таблиця") and "Received" in text_of(P_RECV._p), "template changed"
        cell_proto = doc.tables[0].rows[1].cells[1].paragraphs[0]

        def simple(proto, text, size=12, **kw):
            return proto_p(proto, [mk_run(text, OxmlElement("w:rPr"), size=size, **kw)])

        def empty(proto=P_EMPTY):
            el = proto_p(proto, [])
            if proto is P_BEMPTY:  # half-height empty line (6 pt) to keep the 20-page limit
                rp = ppr(el).find(qn("w:rPr"))
                if rp is None:
                    rp = OxmlElement("w:rPr"); ppr(el).append(rp)
                for o in rp.findall(qn("w:sz")) + rp.findall(qn("w:szCs")):
                    rp.remove(o)
                sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "12"); rp.append(sz)
            return el

        out = []
        # ---- title block in the template order
        r0 = OxmlElement("w:rPr")
        out.append(proto_p(P_UDK, [mk_run(d["UDK"], r0, size=12), mk_run("\t", r0, size=12), mk_run("\t", r0, size=12),
                                   mk_run(d["DOI"], r0, size=12)]))
        out.append(empty())
        out.append(simple(P_AUTH, d["AUTHOR"], bold=True))
        out.append(simple(P_DEG, d["DEGREE"]))
        out.append(simple(P_AFF, d["AFFIL"], italic=True))
        out.append(simple(P_ORC, d["ORCID"]))
        out.append(simple(P_MAIL, d["EMAIL"], italic=True))
        out.append(empty())
        out.append(simple(P_TITLE, d["TITLE"], bold=True))
        out.append(empty())
        # abstract and keywords: the template's sample runs carry no size, i.e. the Normal size (11 pt), italic
        out.append(proto_p(P_ABS, [mk_run("Анотація.", OxmlElement("w:rPr"), bold=True, italic=True, size=11),
                                   *abs_runs(" " + d["ABSTRACT"])]))
        out.append(proto_p(P_KW, [mk_run("Ключові слова:", OxmlElement("w:rPr"), bold=True, italic=True, size=11),
                                  mk_run(" " + d["KEYWORDS"], OxmlElement("w:rPr"), bold=False, italic=True, size=11)]))
        out.append(empty())
        for el in out[1:-3]:  # the title block is kept with the abstract; the long abstract itself may break
            para_prop(el, "w:keepNext")
        out.append(simple(P_EAUTH, d["EN_AUTHOR"], bold=True))
        out.append(simple(P_EDEG, d["EN_DEGREE"]))
        out.append(simple(P_EAFF, d["EN_AFFIL"]))
        out.append(simple(P_EORC, d["EN_ORCID"]))
        out.append(simple(P_EMAIL, d["EN_EMAIL"], italic=True))
        out.append(empty())
        out.append(simple(P_ETITLE, d["EN_TITLE"], bold=True))
        out.append(empty())
        for el in out[-8:]:
            para_prop(el, "w:keepNext")
        out.append(proto_p(P_EABS, [mk_run("Abstract.", OxmlElement("w:rPr"), bold=True, italic=True, size=11),
                                    *abs_runs(" " + d["EN_ABSTRACT"])]))
        out.append(proto_p(P_EKW, [mk_run("Keywords:", OxmlElement("w:rPr"), bold=True, italic=True, size=11),
                                   mk_run(" " + d["EN_KEYWORDS"], OxmlElement("w:rPr"), bold=False, italic=True, size=11)]))
        for el in out:
            for r in el.iter(qn("w:r")):
                set_rpr(r.find(qn("w:rPr")), lang="uk-UA")

        # ---- body from pandoc, given the template formatting
        figno = 1000
        first_h = True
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
                if st in ("Heading2", "Heading1"):
                    out.append(empty(P_BEMPTY))  # the template leaves an empty line before each section heading
                    replace_pPr(el, P_H1); para_prop(el, "w:keepNext")
                    all_runs(el, bold=True, italic=False, size=12)
                elif st == "Heading3":
                    replace_pPr(el, P_SUB); para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", before="240", after="120", line="240", lineRule="auto")
                    all_runs(el, bold=True, italic=False, size=12)
                elif st == "Heading4":
                    replace_pPr(el, P_SUB2); para_prop(el, "w:keepNext")
                    para_prop(el, "w:spacing", before="120", after="60", line="240", lineRule="auto")
                    all_runs(el, bold=True, italic=True, size=12)
                elif st == "ImageCaption":
                    replace_pPr(el, P_FIGCAP); para_prop(el, "w:keepLines")
                    blank_line(el, before=False)
                    all_runs(el, italic=False, size=12)
                elif el.find(".//" + qn("w:drawing")) is not None:
                    replace_pPr(el, P_FIG); para_prop(el, "w:keepNext")
                    blank_line(el, after=False)
                elif st == "TableCaption":
                    m = re.match(r"Таблиця (\d+) – (.*)", text, re.S)
                    num = simple(P_TABNUM, f"Таблиця {m.group(1)}")
                    para_prop(num, "w:keepNext"); blank_line(num, after=False)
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
                    para_prop(el, "w:spacing", before="0", after="60", line="240", lineRule="auto")
                    all_runs(el, bold=True, size=12)
                elif st == "SourceCode":
                    replace_pPr(el, P_CODE); para_prop(el, "w:keepLines")
                    para_prop(el, "w:spacing", before="240", after="240", line="240", lineRule="auto")
                    all_runs(el, size=9, font="Courier New")
                elif "EQNUM" in text:
                    num = re.search(r"EQNUM(\d+)", text).group(1)
                    for r in list(el.findall(qn("w:r"))):
                        if "EQNUM" in text_of(r) or not text_of(r).strip():
                            el.remove(r)
                    replace_pPr(el, P_EQ)
                    para_prop(el, "w:jc", val="left")
                    tabs = para_prop(el, "w:tabs")
                    for val, pos in (("center", TEXT_W // 2), ("right", TEXT_W)):
                        tb = OxmlElement("w:tab"); tb.set(qn("w:val"), val); tb.set(qn("w:pos"), str(pos)); tabs.append(tb)
                    para_prop(el, "w:spacing", before="240", after="240", line="240", lineRule="auto")
                    rp = OxmlElement("w:rPr")
                    first = el.find(qn("m:oMath"))
                    first.addprevious(mk_run("\t", rp, size=12))
                    el.append(mk_run("\t", rp, size=12)); el.append(mk_run(f"({num})", rp, size=12))
                    for mr in el.iter("{%s}r" % M):  # equation font of the template: Cambria Math 12 pt
                        rpw = mr.find(qn("w:rPr"))
                        if rpw is None:  # schema order in m:r: m:rPr, w:rPr, then m:t
                            rpw = OxmlElement("w:rPr")
                            mrp = mr.find(qn("m:rPr"))
                            if mrp is not None:
                                mrp.addnext(rpw)
                            else:
                                mr.insert(0, rpw)
                        for o in rpw.findall(qn("w:rFonts")) + rpw.findall(qn("w:sz")):
                            rpw.remove(o)
                        mrp = mr.find(qn("m:rPr"))
                        nor = mrp is not None and mrp.find(qn("m:nor")) is not None  # \text{...}: upright text
                        f = OxmlElement("w:rFonts")
                        for a in ("ascii", "hAnsi", "cs"):
                            f.set(qn("w:" + a), FONT if nor else "Cambria Math")
                        rpw.append(f)
                        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "24"); rpw.append(sz)
                else:
                    replace_pPr(el, P_TEXT)
                    all_runs(el, italic=None, size=12)
            elif el.tag == qn("w:tbl"):
                style_table(el, cell_proto)
            for dr in el.iter(qn("w:drawing")):
                # pandoc caps images at 5334000 EMU (14.82 cm); restore the width the figure was drawn for
                bl = next(dr.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"))
                im_w, im_h = Image.open(io.BytesIO(src.part.related_parts[bl.get(qn("r:embed"))].blob)).size
                cx = round(fig_cm.pop(0) * 360000); cy = round(cx * im_h / im_w)
                assert cx <= TEXT_W * 635, "figure wider than the text block"
                for ext in list(dr.iter("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}extent")) + \
                        list(dr.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}ext")):
                    ext.set("cx", str(cx)); ext.set("cy", str(cy))
            for blip in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}blip"):
                rid = blip.get(qn("r:embed"))
                blip.set(qn("r:embed"), doc.part.relate_to(src.part.related_parts[rid], RT.IMAGE))
            for dp in el.iter("{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr"):
                figno += 1; dp.set("id", str(figno))
            for np_ in list(el.iter(qn("w:numPr"))):
                np_.getparent().remove(np_)
            out.append(el)
            if el.tag == qn("w:tbl"):
                out.append(empty(P_BEMPTY))  # one empty line after a table

        # ---- reference lists: DSTU 8302:2015, numbered in order of first citation; then References (APA, transliterated)
        out.append(empty(P_BEMPTY))
        out.append(simple(P_REFH, "Список використаної літератури", bold=True))
        out.append(empty(P_BEMPTY))
        for r in refs_ua:
            el = proto_p(P_REF, md_runs(r, OxmlElement("w:rPr"), size=REF_PT))
            para_prop(el, "w:jc", val="left")  # justified entries stretch long URLs/DOIs
            out.append(el)
        for r in (refs_en if REFS_EN else []):
            if r is refs_en[0]:
                out.append(empty(P_BEMPTY))
                out.append(simple(P_REFH_EN, "References", bold=True))
                out.append(empty(P_BEMPTY))
            el = proto_p(P_REF, md_runs(r, OxmlElement("w:rPr"), size=REF_PT))
            para_prop(el, "w:jc", val="left")
            for rr in el.iter(qn("w:r")):
                set_rpr(rr.find(qn("w:rPr")), lang=None)
                lg = OxmlElement("w:lang"); lg.set(qn("w:val"), "en-US"); rr.find(qn("w:rPr")).append(lg)
            out.append(el)
        out.append(empty(P_BEMPTY))
        for line in [x.strip() for x in d["RECEIVED"].split("\n") if x.strip()]:
            out.append(simple(P_RECV, line, size=10, bold=True))

        # page set-up of the University regulation (item 4.3); journal header and copyright footer removed;
        # page number centred in the footer of every page
        from docx.shared import Mm
        sec = doc.sections[0]
        sec.top_margin, sec.left_margin, sec.bottom_margin, sec.right_margin = Mm(20), Mm(30), Mm(25), Mm(10)
        for part in (sec.header, sec.first_page_header, sec.footer, sec.first_page_footer):
            for c in list(part._element):  # also drops structured-document wrappers of the template
                part._element.remove(c)
            part._element.append(OxmlElement("w:p"))
        for pg in sec._sectPr.findall(qn("w:pgNumType")):
            sec._sectPr.remove(pg)  # the template starts numbering at 16
        for part in (sec.footer, sec.first_page_footer):
            p = part._element.find(qn("w:p"))
            para_prop(p, "w:jc", val="center")
            for kind, txt in (("begin", None), (None, " PAGE "), ("end", None)):
                r = OxmlElement("w:r"); rp = OxmlElement("w:rPr"); r.append(rp); set_rpr(rp, size=12)
                if kind:
                    fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), kind); r.append(fc)
                else:
                    it = OxmlElement("w:instrText"); it.text = txt; r.append(it)
                p.append(r)
        if INTERVAL != 1.0:  # the regulation's manuscript spacing; tables keep single spacing
            for el in out:
                if el.tag != qn("w:p"):
                    continue
                sp = ppr(el).find(qn("w:spacing"))
                if sp is None:
                    sp = para_prop(el, "w:spacing")
                sp.set(qn("w:line"), "360"); sp.set(qn("w:lineRule"), "auto")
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
        normalize(doc.element.body)
        # math glyphs that LibreOffice's OMML import mis-renders: "*" in a superscript shows as a red "¿",
        # and the overline accent U+203E (pandoc's \bar) shows as an acute; use U+2217 and the combining macron
        for t in doc.element.body.iter(qn("m:t")):
            if t.text == "*":
                t.text = "\u2217"
        for mr in doc.element.body.iter(qn("m:r")):  # keep m:rPr, w:rPr first in every math run
            for tag in (qn("w:rPr"), qn("m:rPr")):
                e = mr.find(tag)
                if e is not None:
                    mr.remove(e); mr.insert(0, e)
        for c in doc.element.body.iter(qn("m:chr")):
            if c.get(qn("m:val")) == "\u203e":
                c.set(qn("m:val"), "\u0304")
        # pandoc splits \mathrm{квантиль} into one upright run per letter; join such Cyrillic letters into one run
        for mr in list(doc.element.body.iter(qn("m:r"))):
            t = mr.find(qn("m:t"))
            if t is None or mr.getparent() is None or not re.fullmatch(r"[а-яіїєґ]+", t.text or ""):
                continue
            nxt = mr.getnext()
            while nxt is not None and nxt.tag == qn("m:r"):
                t2 = nxt.find(qn("m:t"))
                if t2 is None or not re.fullmatch(r"[а-яіїєґ]+", t2.text or ""):
                    break
                t.text += t2.text
                nxt.getparent().remove(nxt)
                nxt = mr.getnext()
        xml = doc.element.xml
        for rid, rel in list(doc.part.rels.items()):  # the template's sample image is no longer referenced
            if rel.reltype == RT.IMAGE and f'"{rid}"' not in xml:
                doc.part.drop_rel(rid)
        doc.save(str(OUT))
        assert not fig_cm, "figure count mismatch"
        scrub_package(OUT)
        n_eq = len(doc.element.body.findall(".//" + qn("m:oMath")))
        print(f"wrote {OUT.name}: {len(doc.tables)} tables, {n_eq} equations ({len(eqs)} numbered), "
              f"{len(refs_ua)} references ({foreign} foreign = {100 * foreign / len(refs_ua):.0f} %), "
              f"abstracts {n_ua} / {n_en} characters with spaces incl. keywords, {len(kws)} keywords")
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
