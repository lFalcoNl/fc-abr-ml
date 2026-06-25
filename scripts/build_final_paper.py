#!/usr/bin/env python3
"""Build the final Scopus-ready .docx from a content spec + real-data charts.

Consumes a JSON spec (see SPEC schema produced by the finalize workflow):
  { title, abstract, keywords[], ordered_sections[
       { heading, body_paragraphs[], formulas[{name,latex,plain,explanation}],
         pseudocode[{title,lines[]}], figures[{chart_id,caption,explanation_paragraph}] } ],
    results_table{caption,header[],rows[[]]}, references[] }

Charts (PNG) are expected in <charts_dir>/<chart_id>.png (produced by scripts/paper_charts.py).
Formulas are rendered to PNG via matplotlib mathtext (fallback: plain monospace run).

Styling matches scopus/final_scopus_paper.docx: US-Letter, 1in margins, bold headings,
"Figure N." / "Table N." / "Algorithm N." captions, centered 6.0x3.6in figures, bordered tables.

Usage:
  python scripts/build_final_paper.py <spec.json> <charts_dir> <out.docx> [--style scopus|ieee]
"""
import sys, os, json, re

from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BODY_FONT = "Times New Roman"
MONO_FONT = "Consolas"
FIG_W_IN  = 6.0
FIG_H_IN  = 3.6


# --------------------------------------------------------------------------- low-level
def set_cell_border(cell, **edges):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement("w:tcBorders")
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "6")
        el.set(qn("w:space"), "0"); el.set(qn("w:color"), "444444")
        borders.append(el)
    tcPr.append(borders)


def shade_cell(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:fill"), hexcolor)
    tcPr.append(shd)


def para(doc, text="", align=None, bold=False, italic=False, size=None,
         font=BODY_FONT, space_after=6, space_before=0, color=None):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_after = Pt(space_after); pf.space_before = Pt(space_before)
    if text:
        r = p.add_run(text)
        r.bold = bold; r.italic = italic
        r.font.name = font
        if size: r.font.size = Pt(size)
        if color: r.font.color.rgb = RGBColor(*color)
    return p


def strip_label(text, word):
    """Remove a leading 'Figure 3.' / 'Table 1.' / 'Algorithm 2.' that the spec may already embed."""
    return re.sub(rf"^\s*{word}\s*\d+[.:)]?\s*", "", text or "", flags=re.IGNORECASE).strip()


def inline_runs(p, text, font=BODY_FONT, size=11):
    """Render **bold**/*italic*/`code` inline within an existing paragraph."""
    for tok in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text):
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            r = p.add_run(tok[2:-2]); r.bold = True
        elif tok.startswith("*") and tok.endswith("*"):
            r = p.add_run(tok[1:-1]); r.italic = True
        elif tok.startswith("`") and tok.endswith("`"):
            r = p.add_run(tok[1:-1]); r.font.name = MONO_FONT
        else:
            r = p.add_run(tok)
        r.font.name = r.font.name or font
        r.font.size = Pt(size)


# --------------------------------------------------------------------------- formula render
def _mathtext_safe(expr):
    """Coerce a LaTeX string into the subset matplotlib mathtext understands."""
    expr = expr.strip()
    if expr.startswith("$") and expr.endswith("$"):
        expr = expr[1:-1]
    # \big( \Big) \bigg \bigl \bigr ... -> bare delimiter
    expr = re.sub(r"\\[Bb]i?gg?[lrm]?", "", expr)
    expr = re.sub(r"\\operatorname\s*", r"\\mathrm", expr)
    expr = re.sub(r"\\[dt]?frac", r"\\frac", expr)  # \dfrac/\tfrac -> \frac
    expr = expr.replace("\\!", "").replace("\\;", r"\ ").replace("\\:", r"\ ")
    expr = expr.replace("\\left", "").replace("\\right", "")
    expr = expr.replace("\\%", "\\%").replace("%", r"\%")
    return expr


def render_formula(latex, idx, out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"formula_{idx}.png")
    candidates = [latex.strip(), _mathtext_safe(latex)]
    for expr in candidates:
        if not expr:
            continue
        if not (expr.startswith("$") and expr.endswith("$")):
            expr = f"${expr}$"
        try:
            fig = plt.figure(figsize=(0.01, 0.01))
            fig.text(0, 0, expr, fontsize=15)
            fig.savefig(path, dpi=200, bbox_inches="tight", pad_inches=0.08, transparent=False)
            plt.close(fig)
            return path
        except Exception:
            plt.close("all")
            continue
    return None


# --------------------------------------------------------------------------- builder
def build(spec, charts_dir, out_docx, style="scopus"):
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Inches(8.5); sec.page_height = Inches(11)
    for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, m, Inches(1.0))
    normal = doc.styles["Normal"]
    normal.font.name = BODY_FONT; normal.font.size = Pt(11)

    formula_dir = os.path.join(os.path.dirname(out_docx), "_formula_imgs")
    fig_n = tbl_n = alg_n = eq_n = 0

    # ---- title block
    para(doc, spec["title"], align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=16, space_after=4)
    para(doc, "[Author Name(s)] · [Institution] · [ORCID] · [email]",
         align=WD_ALIGN_PARAGRAPH.CENTER, italic=True, size=10, space_after=2, color=(90, 90, 90))
    if style == "scopus":
        para(doc, "https://doi.org/to-be-assigned    UDC 004.77:004.85:004.738.5",
             align=WD_ALIGN_PARAGRAPH.CENTER, size=9, space_after=10, color=(120, 120, 120))

    # ---- abstract
    para(doc, "Abstract", bold=True, size=12, space_before=4)
    ap = doc.add_paragraph(); ap.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    ap.paragraph_format.space_after = Pt(6)
    inline_runs(ap, spec["abstract"])
    if spec.get("keywords"):
        kp = doc.add_paragraph(); kp.paragraph_format.space_after = Pt(10)
        r = kp.add_run("Keywords: "); r.bold = True; r.font.name = BODY_FONT; r.font.size = Pt(11)
        r2 = kp.add_run(", ".join(spec["keywords"])); r2.italic = True
        r2.font.name = BODY_FONT; r2.font.size = Pt(11)

    # ---- sections (Abstract + References are rendered separately; skip the duplicates)
    def _bare(h):
        return re.sub(r"^\s*\d+[.)]?\s*", "", h).strip().lower()
    sections = [s for s in spec["ordered_sections"] if _bare(s["heading"]) not in ("abstract", "references")]
    auto = 0
    for s in sections:
        heading = s["heading"]
        if not re.match(r"^\d", heading):
            auto += 1
            heading = f"{auto}. {heading}"
        para(doc, heading, bold=True, size=12.5, space_before=8, space_after=4)

        for bp in s.get("body_paragraphs", []):
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.space_after = Pt(6)
            inline_runs(p, bp)

        # formulas
        for f in s.get("formulas", []):
            eq_n += 1
            img = render_formula(f.get("latex", ""), eq_n, formula_dir)
            cap = doc.add_paragraph(); cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cap.paragraph_format.space_before = Pt(2); cap.paragraph_format.space_after = Pt(2)
            if img and os.path.exists(img):
                cap.add_run().add_picture(img, height=Inches(0.34))
                tail = cap.add_run(f"     ({eq_n})"); tail.font.size = Pt(10)
            else:
                # piecewise / unsupported-by-mathtext: render the plain form as clean serif math text
                r = cap.add_run(f.get("plain", f.get("latex", "")))
                r.font.name = BODY_FONT; r.italic = True; r.font.size = Pt(11)
                tail = cap.add_run(f"     ({eq_n})"); tail.font.size = Pt(10)
            if f.get("explanation"):
                ep = doc.add_paragraph(); ep.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                ep.paragraph_format.space_after = Pt(6)
                where = "where " if not f["explanation"].lower().startswith("where") else ""
                inline_runs(ep, where + f["explanation"])

        # pseudocode
        for pc in s.get("pseudocode", []):
            alg_n += 1
            para(doc, f"Algorithm {alg_n}. {strip_label(pc.get('title',''), 'Algorithm')}", bold=True, size=10.5,
                 space_before=6, space_after=2)
            t = doc.add_table(rows=1, cols=1)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            cell = t.rows[0].cells[0]
            set_cell_border(cell); shade_cell(cell, "F7F7F7")
            cell.paragraphs[0].text = ""
            for ln in pc.get("lines", []):
                lp = cell.add_paragraph()
                lp.paragraph_format.space_after = Pt(0); lp.paragraph_format.space_before = Pt(0)
                rr = lp.add_run(ln); rr.font.name = MONO_FONT; rr.font.size = Pt(8.5)
            # remove the empty leading paragraph
            cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
            doc.add_paragraph().paragraph_format.space_after = Pt(4)

        # figures
        for fg in s.get("figures", []):
            cid = fg["chart_id"]
            png = os.path.join(charts_dir, cid + ".png")
            fig_n += 1
            fp = doc.add_paragraph(); fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            fp.paragraph_format.space_before = Pt(6); fp.paragraph_format.space_after = Pt(2)
            if os.path.exists(png):
                fp.add_run().add_picture(png, width=Inches(FIG_W_IN))
            else:
                r = fp.add_run(f"[MISSING CHART: {cid}]"); r.bold = True; r.font.color.rgb = RGBColor(200, 0, 0)
            capt = doc.add_paragraph(); capt.alignment = WD_ALIGN_PARAGRAPH.CENTER
            capt.paragraph_format.space_after = Pt(2)
            cr = capt.add_run(f"Figure {fig_n}. {strip_label(fg.get('caption',''), 'Figure')}")
            cr.italic = True; cr.font.size = Pt(9.5); cr.font.name = BODY_FONT
            if fg.get("explanation_paragraph"):
                ep = doc.add_paragraph(); ep.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                ep.paragraph_format.space_after = Pt(8)
                inline_runs(ep, fg["explanation_paragraph"])

        # results table (placed in the section whose heading mentions "Result")
        rt = spec.get("results_table")
        if rt and "result" in s["heading"].lower() and not getattr(build, "_table_done", False):
            build._table_done = True
            tbl_n += 1
            para(doc, f"Table {tbl_n}. {strip_label(rt.get('caption',''), 'Table')}", bold=True, size=10,
                 space_before=6, space_after=2)
            header = rt["header"]; rows = rt["rows"]
            t = doc.add_table(rows=1, cols=len(header))
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for j, h in enumerate(header):
                c = t.rows[0].cells[j]; c.text = ""
                rr = c.paragraphs[0].add_run(h); rr.bold = True; rr.font.size = Pt(9); rr.font.name = BODY_FONT
                set_cell_border(c); shade_cell(c, "DCE6F1")
            for row in rows:
                cells = t.add_row().cells
                for j in range(len(header)):
                    c = cells[j]; c.text = ""
                    val = str(row[j]) if j < len(row) else ""
                    rr = c.paragraphs[0].add_run(val); rr.font.size = Pt(8.5); rr.font.name = BODY_FONT
                    set_cell_border(c)
            doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # ---- references
    if spec.get("references"):
        para(doc, "References", bold=True, size=12.5, space_before=10, space_after=4)
        for i, ref in enumerate(spec["references"], start=1):
            rp = doc.add_paragraph(); rp.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            rp.paragraph_format.space_after = Pt(3)
            rp.paragraph_format.left_indent = Inches(0.3)
            rp.paragraph_format.first_line_indent = Inches(-0.3)
            r = rp.add_run(f"[{i}] "); r.bold = True; r.font.size = Pt(10); r.font.name = BODY_FONT
            r2 = rp.add_run(ref); r2.font.size = Pt(10); r2.font.name = BODY_FONT

    doc.save(out_docx)
    return dict(figures=fig_n, tables=tbl_n, algorithms=alg_n, equations=eq_n,
                sections=len(spec["ordered_sections"]))


if __name__ == "__main__":
    spec_path = sys.argv[1]
    charts_dir = sys.argv[2]
    out_docx = sys.argv[3]
    style = "scopus"
    if "--style" in sys.argv:
        style = sys.argv[sys.argv.index("--style") + 1]
    spec = json.load(open(spec_path))
    build._table_done = False
    stats = build(spec, charts_dir, out_docx, style=style)
    print(f"wrote {out_docx}: {stats}")
