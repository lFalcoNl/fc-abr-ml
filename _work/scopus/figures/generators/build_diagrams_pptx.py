#!/usr/bin/env python3
"""Build the editable PowerPoint deck of simplified black-and-white block diagrams.

One slide per diagram, built from NATIVE PowerPoint objects (rectangles, straight
connectors, text boxes) so every block and label can be moved or retyped in
PowerPoint. Geometry is read from _work/scopus/diagrams/diagrams_bw.py, the same
declaration the PNG renderer uses.

Style, per the advisor: white fill, thin black outline, no gradient, no shadow, no
3D, no icons, one upright label font, axis-aligned connectors only. The slide is
sized to the diagram (16 x 24 cm), which is within the text width of both target
journals, so a diagram can be copied straight into the manuscript.

Run: .venv-ml/bin/python3 _work/scopus/figures/generators/build_diagrams_pptx.py
"""
import copy
import os
import sys

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Cm, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "_work/scopus/diagrams"))
import diagrams_bw as D                                        # noqa: E402

OUT = os.path.join(ROOT, "_work/scopus/deliverables/FC-ABR_block_diagrams_BW.pptx")
BLACK, WHITE = RGBColor(0, 0, 0), RGBColor(0xFF, 0xFF, 0xFF)


def _style_line(shape, dashed=False, arrow=False):
    ln = shape.line
    ln.color.rgb = BLACK
    ln.width = Pt(D.BLOCK_LW_PT)
    el = shape.line._get_or_add_ln()
    if dashed:
        d = el.makeelement(qn("a:prstDash"), {"val": "dash"})
        el.append(d)
    if arrow:
        tail = el.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "sm", "len": "sm"})
        el.append(tail)


def _add_block(slide, b):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Cm(b["cx"] - b["w"] / 2), Cm(b["cy"] - b["h"] / 2),
        Cm(b["w"]), Cm(b["h"]))
    shp.fill.solid()
    shp.fill.fore_color.rgb = WHITE
    shp.shadow.inherit = False                      # no shadow
    _style_line(shp)
    tf = shp.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Cm(0.12)
    tf.margin_top = tf.margin_bottom = Cm(0.04)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    lines = b["text"].split("\n")
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = PP_ALIGN.CENTER
        para.space_before = Pt(0)
        para.space_after = Pt(0)
        run = para.add_run()
        run.text = line
        run.font.name = D.FONT
        run.font.size = Pt(D.FS_BLOCK)
        run.font.bold = False
        run.font.italic = False
        run.font.color.rgb = BLACK
    return shp


def _add_textbox(slide, x, y, text, size, rotate=0, anchor_centre=False):
    w, h = Cm(9.0), Cm(0.6)
    box = slide.shapes.add_textbox(Cm(x), Cm(y - 0.3), w, h)
    tf = box.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    para = tf.paragraphs[0]
    para.alignment = PP_ALIGN.CENTER if anchor_centre else PP_ALIGN.LEFT
    run = para.add_run()
    run.text = text
    run.font.name = D.FONT
    run.font.size = Pt(size)
    run.font.bold = False
    run.font.italic = False
    run.font.color.rgb = BLACK
    if rotate:
        box.rotation = rotate
    return box


def _add_edge(slide, e):
    pts, dashed = e["pts"], e.get("dashed", False)
    for i, (a, b) in enumerate(zip(pts[:-1], pts[1:])):
        c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                       Cm(a[0]), Cm(a[1]), Cm(b[0]), Cm(b[1]))
        _style_line(c, dashed=dashed, arrow=(i == len(pts) - 2))
    if e.get("label"):
        seg = None
        for a, b in zip(pts[:-1], pts[1:]):
            if abs(a[1] - b[1]) < 0.01 and abs(a[0] - b[0]) > 0.4:
                seg = (a, b, True)
                break
        if seg is None:
            seg = (pts[0], pts[1], False)
        (x0, y0), (x1, y1), horizontal = seg
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        box = _add_textbox(slide, mx - 1.0 if horizontal else mx + 0.12, my,
                           e["label"], D.FS_EDGE, anchor_centre=horizontal)
        box.fill.solid()                       # mask the line the label sits on
        box.fill.fore_color.rgb = WHITE
        box.line.fill.background()


def main():
    prs = Presentation()
    prs.slide_width = Cm(D.CANVAS_W)
    prs.slide_height = Cm(max(x.get("canvas_h", D.CANVAS_H) for x in D.DIAGRAMS))
    blank = prs.slide_layouts[6]                    # completely blank
    for d in D.DIAGRAMS:
        slide = prs.slides.add_slide(blank)
        for e in d["edges"]:
            _add_edge(slide, e)
        for b in d["blocks"]:
            _add_block(slide, b)
        for lb in d.get("labels", []):
            _add_textbox(slide, lb["x"], lb["y"], lb["text"], lb["size"],
                         rotate=lb.get("rotate", 0))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    prs.save(OUT)
    print(f"wrote {OUT}")
    print(f"slides: {len(prs.slides.__iter__.__self__._sldIdLst)}  "
          f"size: {D.CANVAS_W} x {prs.slide_height.cm:.2f} cm")


if __name__ == "__main__":
    main()
