# v2 OMML swap plan — equation PNGs → native Word math

Supervisor comment #9: "ALL formulas must be typed in the equation editor with
ALL symbols explained." This plan replaces every equation PNG in the canonical
paper with hand-written native OMML (`<m:oMath>`), validated in
`test_build/test_omml_all14.docx`.

**Scope.** Applies to BOTH twins (verified identical anchors, rIds, and
`xmlns:m` root declaration in each):
- `scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`
- `scopus/final_versions/Makohon_ABR_IEEE-style_FINAL_20260617.docx`

Never edit the FINAL twins in place — assemble v2 from a fresh unpack.

## Anchor model

Each of the 14 equations sits in its own centered paragraph:

```xml
<w:p>
  <w:pPr><w:spacing w:before="80" w:after="80"/><w:jc w:val="center"/></w:pPr>
  <w:r>
    <w:drawing> ... <pic:cNvPr id="0" name="eq_N.png"/> ...
                    <a:blip r:embed="rIdXX"/> ... </w:drawing>
  </w:r>
</w:p>
```

immediately followed by a right-aligned number paragraph
(`<w:jc w:val="right"/>`, run text `(N)`, Times New Roman 11 pt). The
`pic:cNvPr name="eq_N.png"` attribute is a **unique** anchor per equation
(proven: exactly 1 regex hit per equation in both twins).

## Per-equation replacement

Replace the **entire `<w:r>...</w:r>` run containing the drawing** (not the
paragraph) with the corresponding `<m:oMathPara>` block copied from
`equations.xml` (copy the `<m:oMathPara>...</m:oMathPara>` node ONLY — strip
the `<equation>` wrapper element, which exists just for cataloguing).

KEEP UNCHANGED: the paragraph's `<w:pPr>` (spacing + centering) and the
following `"(N)"` number paragraph — numbering stays as plain text runs.

| Eq | anchor (`pic:cNvPr name`) | r:embed | media file | doc para# (Scopus unpack) | "(N)" para# |
|----|--------------------------|---------|-----------------|------|------|
| 1  | eq_1.png  | rId9  | word/media/image1.png  | 16  | 17  |
| 2  | eq_2.png  | rId10 | word/media/image2.png  | 21  | 22  |
| 3  | eq_3.png  | rId11 | word/media/image3.png  | 26  | 27  |
| 4  | eq_4.png  | rId13 | word/media/image5.png  | 47  | 48  |
| 5  | eq_5.png  | rId14 | word/media/image6.png  | 50  | 51  |
| 6  | eq_6.png  | rId15 | word/media/image7.png  | 56  | 57  |
| 7  | eq_7.png  | rId16 | word/media/image8.png  | 62  | 63  |
| 8  | eq_8.png  | rId17 | word/media/image9.png  | 65  | 66  |
| 9  | eq_9.png  | rId18 | word/media/image10.png | 71  | 72  |
| 10 | eq_10.png | rId19 | word/media/image11.png | 74  | 75  |
| 11 | eq_11.png | rId20 | word/media/image12.png | 80  | 81  |
| 12 | eq_12.png | rId21 | word/media/image13.png | 83  | 84  |
| 13 | eq_13.png | rId23 | word/media/image15.png | 117 | 118 |
| 14 | eq_14.png | rId24 | word/media/image16.png | 120 | 121 |

(Paragraph indices are 0-based over all `<w:p>` in document.xml of the
current Scopus twin unpack — informational only; the `name="eq_N.png"`
anchor is the authoritative locator.)

NOT equations — do not touch: image4.png (rId12), image14.png (rId22),
image17–29.png (rId25–37) are figures/charts.

## Proven replacement regex (from make_test_build.py, 14/14 unique hits)

```python
pat = re.compile(
    r"<w:r>\s*<w:drawing>(?:(?!</w:drawing>).)*?"
    rf'name="eq_{n}\.png"'
    r"(?:(?!</w:drawing>).)*</w:drawing>\s*</w:r>",
    re.S)
doc = pat.sub(lambda m: OMATHPARA[n], doc, count=1)
```

Automation: `make_test_build.py` in this directory performs the full 14-swap
against a copy of the twin unpack; the v2 assembler can point its `SRC` at
the v2 base and reuse it as-is.

## Namespaces / fonts / rels

- `xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math"` is
  ALREADY declared on `<w:document>` in both twins — no namespace edits.
- No `fontTable.xml` or `styles.xml` changes required: Word renders OMML in
  Cambria Math automatically (standard equation-editor appearance; body text
  stays Times New Roman).
- Orphaned media/rels after the swap: `rId9–11, rId13–21, rId23–24` and their
  14 media PNGs become unreferenced. RECOMMENDED: leave both in place
  (unreferenced relationships are valid OOXML; zero risk). If package size
  matters, delete the 14 media files AND their `<Relationship>` entries in
  `word/_rels/document.xml.rels` together — never one without the other.
  `wp:docPr` ids of the remaining 15 figure drawings stay unique either way.

## Assembly + re-validation sequence

```bash
python3 unpack.py <v2_base>.docx v2_unpacked          # docx-skill script
python3 make_test_build.py                            # with SRC=v2_unpacked
xmllint --noout v2_unpacked/word/document.xml
python3 pack.py v2_unpacked v2.docx
python3 validate.py v2.docx --original <v2_base>.docx # must print "All validations PASSED!"
# final human check: open in Word — equations must be editable (double-click
# opens the equation editor), centered, with the (N) labels right-aligned.
```

## Content guarantee

Each `m:oMath` was hand-derived from `_work/scripts/build_formula_imgs.py`
(the generator of the PNGs) and cross-checked visually against the actual
embedded media PNGs. Coefficients preserved exactly: Eq. 6 = 0.7/0.25/0.25/0.2,
**Eq. 9 = 0.80/0.20**, Eq. 13 = 0.28/0.26/4.60/2.50, Eq. 14 ε = 0.16.
See validation_report.md for the per-equation audit trail.
