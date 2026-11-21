#!/usr/bin/env python3
"""Assemble the two v3 paper twins from the Paper A markdown source:

  scopus/final_versions/Makohon_ABR_DRAFT_for_supervisor_20260810.docx
      IEEE conventions: long title, "Abstract-" lead-in, "Index Terms-" line.
  scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx
      IJC (computingonline.net) conventions: <= 90-char title, 175-word
      abstract, "Keywords:" line (10, American spelling).

Both: Times New Roman throughout, native OMML display equations at the
<!-- OMML:name --> anchors (supervisor comment #9), fenced Algorithm blocks as
monospace listings, pipe tables as bordered tables, figures embedded at their
markdown anchors. Evidence comments are never rendered. The 20260617 FINAL
originals are preserved untouched; these are NEW files.

Run:  .venv-ml/bin/python3 _work/v3/build_twins_v3.py
"""
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import parse_xml
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
MD = os.path.join(ROOT, "_work/scopus/manuscript_v4/supervisor_draft_v4.md")
MANUSCRIPT = os.path.join(ROOT, "_work/scopus/manuscript_v4/scopus_fcabr_v4.md")
APPENDIX = os.path.join(ROOT, "_work/scopus/manuscript_v4/supervisor_appendix_ua.md")


def assemble():
    """Rebuild the draft source as manuscript + Ukrainian appendix.

    The draft used to be a hand-maintained copy of the manuscript, and it
    drifted: fixes applied to the paper (the missing figure callouts) never
    reached the document the supervisor actually reads. Assembling it makes
    that class of drift impossible.
    """
    with open(MANUSCRIPT, encoding="utf-8") as fh:
        man = fh.read()
    with open(APPENDIX, encoding="utf-8") as fh:
        app = fh.read()
    head = ("<!-- GENERATED FILE: assembled by _work/v4/build_supervisor_draft.py from\n"
            "     scopus_fcabr_v4.md plus supervisor_appendix_ua.md. Edit those, not this. -->\n")
    with open(MD, "w", encoding="utf-8") as fh:
        fh.write(head + man.rstrip() + "\n\n---\n\n" + app)

OUTDIR = os.path.join(ROOT, "scopus/final_versions")
FONT, PT = "Times New Roman", 11.0

# Official title, shortened to satisfy the IJC submission rule (<= 90 characters,
# no abbreviations) while preserving every concept of the mandated wording:
# 'QoE-Aware' is spelled out as 'Quality-Aware'. 81 characters.
TITLE = ("Machine Learning-Based Adaptive Bitrate Control for "
         "Quality-Aware Cloud Streaming")
IJC_ABSTRACT_BLOCKS = (
    ("Relevance.",
     "HTTP video delivery turns on one client-side decision: the next bitrate rung. Learned adaptive-bitrate (ABR) controllers raise mean quality of experience (QoE) but accept rebuffering, the strongest measured driver of viewer abandonment. No such controller can state, before fetching a segment, that it will not stall."),
    ("Novelty.",
     "FC-ABR computes at every segment a certified-safe set of rungs by a buffer-reachability recursion over a conformalized lower confidence bound on throughput, and confines a learned selector to that set. A lemma reduces stall-freedom to that bound's coverage, so its miscoverage level becomes a horizon-wide stall-probability budget. Controllers are also scored by regret against a clairvoyant planner, separating what a scenario offers from what a controller collects."),
    ("Practical significance.",
     "On a pre-registered held-out protocol the controller is significantly best against six baselines, including a trained Pensieve and a Comyco-style imitation learner, holds the lowest rebuffering, and captures 60 to 98 percent of each baseline's winnable gap. The confidence level is an operator-facing service-level dial, the controller runs in unmodified Chromium with HLS.js, and all artifacts are reproducible."),
)
KEYWORDS = (
    "adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee; "
    "imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level "
    "objective; oracle regret"
)
AUTHOR = "Makohon P. I."
AFFIL = "[[PENDING: author affiliation, ORCID, and contact details]]"

# ---------------------------------------------------------------- OMML
# Primitives follow _work/v2/omml/build_omml.py (validated in the v2 twins).
M_NS = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"'


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def T(text):
    sp = ' xml:space="preserve"' if (" " in text) else ""
    return f"<m:t{sp}>{esc(text)}</m:t>"


def r(text):
    return f"<m:r>{T(text)}</m:r>"


def rp(text):
    return f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr>{T(text)}</m:r>'



def ssup(base, sup):
    return f"<m:sSup><m:e>{base}</m:e><m:sup>{sup}</m:sup></m:sSup>"

def ssub(base, sub):
    return f"<m:sSub><m:e>{base}</m:e><m:sub>{sub}</m:sub></m:sSub>"


def frac(num, den):
    return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"


def acc(base, chr_):
    return (f'<m:acc><m:accPr><m:chr m:val="{chr_}"/></m:accPr>'
            f"<m:e>{base}</m:e></m:acc>")


HAT = "̂"


def d(content, beg="(", end=")"):
    pr = ""
    if beg != "(" or end != ")":
        pr = f'<m:dPr><m:begChr m:val="{beg}"/><m:endChr m:val="{end}"/></m:dPr>'
    return f"<m:d>{pr}<m:e>{content}</m:e></m:d>"


def nary(sub, sup, body):
    pr = ('<m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>')
    return (f"<m:nary>{pr}<m:sub>{sub}</m:sub><m:sup>{sup}</m:sup>"
            f"<m:e>{body}</m:e></m:nary>")


def omath_para(content):
    return (f"<m:oMathPara {M_NS}><m:oMathParaPr>"
            '<m:jc m:val="center"/></m:oMathParaPr>'
            f"<m:oMath>{content}</m:oMath></m:oMathPara>")


def qhat():
    return acc(r("q"), HAT)


EQ = {
    "eq_dl":
        rp("dl") + d(r("r") + rp(", ") + r("n")) + r("=")
        + frac(ssub(rp("size"), rp("bits")) + d(r("r") + rp(", ") + r("n")),
               ssub(rp("bw"), rp("lcb")))
        + r("+") + ssub(rp("rtt"), rp("ub")),
    "eq_recursion":
        ssub(r("b"), r("n+1")) + r("=") + rp("min")
        + d(ssub(r("b"), rp("max")) + rp(", ") + rp("max")
            + d(r("0") + rp(", ") + ssub(r("b"), r("n")) + r("-")
                + rp("dl") + d(r("r") + rp(", ") + r("n")))
            + r("+") + rp("seg")),
    "eq_cqr":
        r("Q") + r("=") + ssub(rp("quantile"), r("(1-δ)(n+1)/n"))
        + d(qhat() + d(ssub(r("x"), r("i"))) + r("-") + ssub(r("y"), r("i")))
        + rp(",   ") + rp("lcb") + d(r("x")) + r("=")
        + qhat() + d(r("x")) + r("-") + r("Q"),
    "eq_budget":
        r("P") + d(rp("stall within H ") + r("|") + rp(" r certified"))
        + r("≤") + ssub(r("δ"), rp("thr")) + r("+")
        + ssub(r("ρ"), rp("rtt")),
    "eq_qoe":
        rp("QoE") + r("=") + frac(r("1"), r("N"))
        + nary(r("n=1"), r("N"), r("q") + d(ssub(r("R"), r("n"))))
        + r("-") + r("μ") + frac(ssub(r("T"), rp("reb")), r("N"))
        + r("-") + frac(r("1"), r("N-1"))
        + nary(r("n=1"), r("N-1"),
               d(r("q") + d(ssub(r("R"), r("n+1"))) + r("-")
                 + r("q") + d(ssub(r("R"), r("n"))), beg="|", end="|")),
    "eq_pinball":
        ssub(r("ℓ"), r("τ")) + d(r("u")) + r("=") + rp("max")
        + d(r("τu") + rp(", ") + d(r("τ-1")) + r("u"),
            beg="{", end="}")
        + rp(",   ") + r("u") + r("=") + r("y") + r("-")
        + ssub(qhat(), r("τ")) + d(r("x"))
        + rp(",   ") + r("τ") + r("∈")
        + d(r("0.1") + rp(", ") + r("0.2") + rp(", ") + r("0.3"),
            beg="{", end="}"),
    "eq_regret":
        rp("Reg") + d(r("π")) + r("=")
        + ssub(rp("QoE"), rp("oracle")) + r("-") + ssub(rp("QoE"), r("π"))
        + rp(",   ") + r("C") + d(r("b")) + r("=")
        + frac(ssub(rp("QoE"), rp("ours")) + r("-") + ssub(rp("QoE"), r("b")),
               ssub(rp("QoE"), rp("oracle")) + r("-") + ssub(rp("QoE"), r("b"))),
    "eq_proof":
        ssub(rp("dl"), rp("real")) + d(r("r") + rp(", ") + r("n")) + r("=")
        + frac(ssub(rp("size"), rp("bits")) + d(r("r") + rp(", ") + r("n")),
               ssub(r("g"), r("n")))
        + r("+") + ssub(rp("rtt"), rp("real")) + r("≤")
        + frac(ssub(rp("size"), rp("bits")) + d(r("r") + rp(", ") + r("n")),
               ssub(rp("bw"), rp("lcb")))
        + r("+") + ssub(rp("rtt"), rp("ub")) + r("=")
        + rp("dl") + d(r("r") + rp(", ") + r("n")),
    "eq_safeset":
        r("S") + r("=") + d(
            r("r") + r("∈") + rp("ladder") + rp(" : ")
            + rp("dl") + d(r("r") + rp(", ") + r("n")) + r("≤") + ssub(r("b"), r("n"))
            + rp(" for all ") + r("n") + r("=") + r("0") + rp(", ") + r("…")
            + rp(", ") + r("H-1"), beg="{", end="}"),
    "eq_decision":
        ssup(r("r"), r("∗")) + r("=") + rp("min")
        + d(ssub(rp("arg max"), r("r∈S")) + ssub(r("z"), r("r")) + rp(",   ")
            + ssub(r("r"), rp("prev")) + r("+") + ssub(rp("max"), rp("up"))),
}

# ---------------------------------------------------------------- md parsing


def load_md(path):
    """Return (long_title, long_abstract_lines, body_lines)."""
    lines = open(path, encoding="utf-8").read().split("\n")
    title, i = "", 0
    while i < len(lines):
        m = re.match(r"^#\s+(.*)$", lines[i])
        if m:
            title = m.group(1).strip()
            i += 1
            break
        i += 1
    while i < len(lines) and not lines[i].startswith("## Abstract"):
        i += 1
    i += 1
    abstract = []
    while i < len(lines) and not re.match(r"^##\s+1\.", lines[i]):
        s = lines[i].strip()
        if s and not s.startswith("<!--") and not re.match(r"^---+$", s):
            abstract.append(s)
        i += 1
    return title, abstract, lines[i:]


# ---------------------------------------------------------------- rendering


def style_doc(doc):
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(PT)
    for name, size in (("Heading 1", 14), ("Heading 2", 12.5),
                       ("Heading 3", 11.5), ("Heading 4", 11)):
        s = doc.styles[name]
        s.font.name = FONT
        s.font.size = Pt(size)
        s.font.bold = True
        s.font.color.rgb = RGBColor(0, 0, 0)


def _iter_paragraphs(doc):
    for p in doc.paragraphs:
        yield p
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    yield p


def enforce_tnr_black(doc):
    """Hard override on every run: Times New Roman (ascii/hAnsi/cs, theme
    attributes stripped) and pure black (theme color stripped). Word's built-in
    styles carry blue theme colors and theme fonts that style-level overrides
    do not always defeat; run-level explicit formatting always wins."""
    for p in _iter_paragraphs(doc):
        for run in p.runs:
            rpr = run._element.get_or_add_rPr()
            rfonts = rpr.get_or_add_rFonts()
            for theme_attr in ("asciiTheme", "hAnsiTheme", "cstheme",
                               "eastAsiaTheme"):
                rfonts.attrib.pop(qn(f"w:{theme_attr}"), None)
            for font_attr in ("ascii", "hAnsi", "cs"):
                rfonts.set(qn(f"w:{font_attr}"), FONT)
            color = rpr.find(qn("w:color"))
            if color is not None:
                color.attrib.pop(qn("w:themeColor"), None)
                color.set(qn("w:val"), "000000")
            else:
                run.font.color.rgb = RGBColor(0, 0, 0)


def add_runs(par, text, size=None):
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            run = par.add_run(tok[2:-2])
            run.bold = True
        elif tok.startswith("*") and tok.endswith("*"):
            run = par.add_run(tok[1:-1])
            run.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            run = par.add_run(tok[1:-1])
            run.font.name = FONT
        else:
            run = par.add_run(tok)
        if size is not None:
            run.font.size = Pt(size)


def render_body(doc, body_lines, md_dir):
    last_par = [None]

    def remember(p):
        last_par[0] = p
        return p

    def delete_last():
        if last_par[0] is not None:
            el = last_par[0]._p
            el.getparent().remove(el)
            last_par[0] = None

    i = 0
    while i < len(body_lines):
        ln = body_lines[i].rstrip()
        s = ln.strip()
        om = re.match(r"^<!--\s*OMML:(\w+)( REPLACES_PREV)?\s*-->$", s)
        if om:
            name, repl = om.group(1), bool(om.group(2))
            if repl:
                delete_last()
            if name in EQ:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p._p.append(parse_xml(omath_para(EQ[name])))
                remember(p)
            i += 1
            continue
        if s.startswith("<!--"):
            while i < len(body_lines) and "-->" not in body_lines[i]:
                i += 1
            i += 1
            continue
        if re.match(r"^---+$", s):
            i += 1
            continue
        if s.startswith("```"):
            i += 1
            while i < len(body_lines) and not body_lines[i].strip().startswith("```"):
                p = doc.add_paragraph()
                p.paragraph_format.space_after = Pt(0)
                p.paragraph_format.left_indent = Pt(14)
                run = p.add_run(body_lines[i].rstrip() or " ")
                run.font.name = FONT
                run.font.size = Pt(PT - 2)
                remember(p)
                i += 1
            i += 1
            continue
        if s.startswith("|") and i + 1 < len(body_lines) and \
                re.match(r"^\s*\|[-: |]+\|\s*$", body_lines[i + 1]):
            rows = []
            while i < len(body_lines) and body_lines[i].strip().startswith("|"):
                if not re.match(r"^\s*\|[-: |]+\|\s*$", body_lines[i]):
                    rows.append([c.strip() for c in
                                 body_lines[i].strip().strip("|").split("|")])
                i += 1
            ncol = max(len(row) for row in rows)
            tbl = doc.add_table(rows=0, cols=ncol)
            tbl.style = "Table Grid"
            for ri, row in enumerate(rows):
                cells = tbl.add_row().cells
                for ci in range(ncol):
                    cell_text = row[ci] if ci < len(row) else ""
                    p = cells[ci].paragraphs[0]
                    add_runs(p, cell_text, size=PT - 1.5)
                    for run in p.runs:
                        run.font.name = FONT
                        if ri == 0:
                            run.bold = True
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            continue
        if not s:
            i += 1
            continue
        im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", s)
        if im:
            caption, path = im.group(1), im.group(2)
            img = path if os.path.isabs(path) else os.path.join(md_dir, path)
            if os.path.exists(img):
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.add_run().add_picture(img, width=Inches(6.2))
                cap = doc.add_paragraph()
                cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
                run = cap.add_run(caption)
                run.italic = True
                run.font.size = Pt(PT - 1)
                remember(cap)
            else:
                raise FileNotFoundError(img)
            i += 1
            continue
        hm = re.match(r"^(#{2,4})\s+(.*)$", ln)
        if hm:
            lvl = len(hm.group(1)) - 1
            h = doc.add_heading(level=lvl)
            add_runs(h, hm.group(2))
            for run in h.runs:
                run.font.name = FONT
                run.font.color.rgb = RGBColor(0, 0, 0)
            remember(h)
            i += 1
            continue
        if s.startswith(">"):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(18)
            add_runs(p, s[1:].strip())
            for run in p.runs:
                run.italic = True
            remember(p)
            i += 1
            continue
        lm = re.match(r"^\s*([-*]|\d+\.)\s+(.*)$", ln)
        if lm:
            style = ("List Number" if re.match(r"\d+\.", lm.group(1))
                     else "List Bullet")
            p = doc.add_paragraph(style=style)
            add_runs(p, lm.group(2))
            for run in p.runs:
                run.font.name = FONT
            remember(p)
            i += 1
            continue
        if ln.startswith("    "):
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.left_indent = Pt(14)
            run = p.add_run(s)
            run.font.name = FONT
            run.font.size = Pt(PT - 2)
            remember(p)
            i += 1
            continue
        # plain text: join hard-wrapped source lines into ONE logical paragraph
        # (markdown semantics), so bold/italic spans never break across lines
        buf = [s]
        while i + 1 < len(body_lines):
            nxt = body_lines[i + 1]
            ns = nxt.strip()
            if (not ns or ns.startswith(("|", "#", ">", "```", "![", "<!--"))
                    or re.match(r"^---+$", ns)
                    or re.match(r"^\s*([-*]|\d+\.)\s+", nxt)
                    or nxt.startswith("    ")):
                break
            buf.append(ns)
            i += 1
        p = doc.add_paragraph()
        add_runs(p, " ".join(buf))
        remember(p)
        i += 1


def front_matter(doc, variant, long_title, abstract_lines):
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = t.add_run(TITLE)
    run.bold = True
    run.font.size = Pt(15)
    a = doc.add_paragraph()
    a.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = a.add_run(AUTHOR)
    run.font.size = Pt(12)
    af = doc.add_paragraph()
    af.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = af.add_run(AFFIL)
    run.italic = True
    run.font.size = Pt(10)
    if variant == "ieee":
        # journal-length abstract in both twins (the ~700-word extended
        # abstract stays only in the working manuscript, never in a submission)
        # three labelled blocks (relevance, novelty, practical significance), one
        # paragraph each; IEEE sets the whole abstract bold
        for bi, (head, body) in enumerate(IJC_ABSTRACT_BLOCKS):
            p = doc.add_paragraph()
            if bi == 0:
                lead = p.add_run("Abstract--")
                lead.bold = True
                lead.italic = True
            h = p.add_run(head + " ")
            h.italic = True
            add_runs(p, body, size=PT - 1)
            for run in p.runs:
                run.bold = True
                run.font.size = Pt(PT - 1)
        k = doc.add_paragraph()
        lead = k.add_run("Index Terms--")
        lead.bold = True
        lead.italic = True
        kw = k.add_run(KEYWORDS)
        kw.italic = True
        kw.font.size = Pt(PT - 1)
    else:
        for bi, (head, body) in enumerate(IJC_ABSTRACT_BLOCKS):
            p = doc.add_paragraph()
            if bi == 0:
                lead = p.add_run("Abstract. ")
                lead.bold = True
            h = p.add_run(head + " ")
            h.bold = True
            add_runs(p, body, size=PT - 0.5)
        k = doc.add_paragraph()
        lead = k.add_run("Keywords: ")
        lead.bold = True
        kw = k.add_run(KEYWORDS + ".")
        kw.italic = True
        kw.font.size = Pt(PT - 0.5)


def build(variant, out_path, long_title, abstract_lines, body_lines):
    doc = Document()
    style_doc(doc)
    front_matter(doc, variant, long_title, abstract_lines)
    render_body(doc, body_lines, os.path.dirname(os.path.abspath(MD)))
    enforce_tnr_black(doc)
    doc.save(out_path)
    return out_path


def verify(path):
    doc = Document(path)
    xml = doc.element.xml
    n_math = xml.count("<m:oMath>")
    text = "\n".join(p.text for p in doc.paragraphs)
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                text += "\n" + cell.text
    problems = []
    for bad in ("EVIDENCE:", "OMML:", "—", "–", "```", "<!--"):
        if bad in text:
            problems.append(f"forbidden string present: {bad!r}")
    if "Consolas" in xml:
        problems.append("non-TNR font present: Consolas")
    colored = set(re.findall(r'w:color w:val="([0-9A-Fa-f]{6})"', xml))
    colored -= {"000000"}
    if colored:
        problems.append(f"non-black run colors present: {sorted(colored)}")
    if 'w:asciiTheme' in xml:
        problems.append("theme font attribute still present on a run")
    for artifact in ("**", "|---", "](", "####"):
        if artifact in text:
            problems.append(f"markdown artifact leaked into text: {artifact!r}")
    if TITLE not in text:
        problems.append("official title missing")
    if AUTHOR not in text:
        problems.append("author line missing")
    if "feasibility-certified" not in text:
        problems.append("FC-ABR acronym never expanded")
    n_pending = text.count("[[PENDING")
    # 3 intentional placeholders: author block, acknowledgements, artifact DOI
    if n_pending != 3:
        problems.append(f"expected exactly 3 PENDING markers, found {n_pending}")
    if n_math != len(EQ):
        problems.append(f"oMath count {n_math} != {len(EQ)}")
    n_img = len(doc.inline_shapes)
    return {"path": os.path.basename(path), "paragraphs": len(doc.paragraphs),
            "tables": len(doc.tables), "images": n_img, "omath": n_math,
            "problems": problems}


def main():
    assemble()
    long_title, abstract_lines, body_lines = load_md(MD)
    outs = [
        build("ieee", os.path.join(OUTDIR, "Makohon_ABR_DRAFT_for_supervisor_20260810.docx"),
              long_title, abstract_lines, body_lines),

    ]
    ok = True
    for out in outs:
        rep = verify(out)
        print(rep)
        ok = ok and not rep["problems"]
    print("TITLE CHARS (official, in-paper):", len(TITLE))
    words = sum(len((h + " " + b).split()) for h, b in IJC_ABSTRACT_BLOCKS)
    print("ABSTRACT WORDS (IJC):", words)
    assert 150 <= words <= 175, f"abstract {words} words, journal rule is 150-175"
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
