#!/usr/bin/env python3
"""Build paper_uk/stattia_r19n_uk.docx with pandoc: Times New Roman 14 pt, 1.5 line spacing, 20 mm margins,
figure captions under the figures and table captions above the tables (pandoc defaults)."""

from __future__ import annotations

import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Mm, Pt

HERE = Path(__file__).resolve().parent
SRC = HERE / "stattia_r19n_uk.md"
OUT = HERE / "stattia_r19n_uk.docx"


def style_font(st, size=14, bold=None):
    st.font.name = "Times New Roman"
    st.font.size = Pt(size)
    rpr = st.element.get_or_add_rPr()
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = rpr.makeelement(qn("w:rFonts"), {})
        rpr.append(fonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(a), "Times New Roman")
    if bold is not None:
        st.font.bold = bold
    try:
        st.font.color.rgb = None
    except Exception:
        pass


def make_reference(path: Path) -> None:
    ref = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True,
                         capture_output=True).stdout
    path.write_bytes(ref)
    doc = Document(str(path))
    for st in doc.styles:
        if st.type != 1:  # paragraph styles only
            continue
        name = st.name
        if name.startswith("Heading"):
            style_font(st, 14, bold=True)
        elif name in ("Image Caption", "Table Caption", "Caption"):
            style_font(st, 12)
            st.font.italic = False
        elif name in ("Compact",) or "Table" in name:
            style_font(st, 12)
        else:
            style_font(st, 14)
        pf = st.paragraph_format
        pf.line_spacing = 1.5 if not ("Caption" in name or "Table" in name or name == "Compact") else 1.0
        if name in ("Body Text", "First Paragraph", "Normal"):
            pf.first_line_indent = Mm(12.5)
            pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            pf.space_after = Pt(0)
    for sec in doc.sections:
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(20)
    doc.save(str(path))


def main() -> None:
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.docx"
        make_reference(ref)
        clean = Path(td) / "src_clean.md"
        import re as _re
        clean.write_text(_re.sub(r"^<!--.*?-->\s*\n", "", SRC.read_text(encoding="utf-8"), flags=_re.M), encoding="utf-8")
        subprocess.run(
            ["pandoc", str(clean), "-o", str(OUT), f"--reference-doc={ref}", f"--resource-path={HERE}",
             "-f", "markdown+pipe_tables+implicit_figures"],
            check=True,
            cwd=HERE,
        )
    doc = Document(str(OUT))
    for sec in doc.sections:
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = Mm(20)
    for t in doc.tables:
        tblpr = t._tbl.tblPr
        for old in tblpr.findall(qn("w:tblW")):
            tblpr.remove(old)
        w = tblpr.makeelement(qn("w:tblW"), {qn("w:w"): "5000", qn("w:type"): "pct"})
        tblpr.append(w)
        for old in tblpr.findall(qn("w:tblLayout")):
            tblpr.remove(old)
        grid = t._tbl.find(qn("w:tblGrid"))
        if grid is not None:
            cols = grid.findall(qn("w:gridCol"))
            ws = [float(gc.get(qn("w:w")) or 1) for gc in cols]
            for gc, wv in zip(cols, ws):
                gc.set(qn("w:w"), str(int(9638 * wv / sum(ws))))
        for row in t.rows:
            for cell in row.cells:
                tcpr = cell._tc.get_or_add_tcPr()
                for old in tcpr.findall(qn("w:tcW")):
                    tcpr.remove(old)
        t.style = doc.styles["Table"] if "Table" in [s.name for s in doc.styles] else t.style
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.size = Pt(9)
                        r.font.name = "Times New Roman"
    doc.save(str(OUT))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
