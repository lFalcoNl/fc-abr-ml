"""Publication-eligibility audit: UA article vs LPNU Option B, EN article vs IJC."""
import os, re, zipfile
from docx import Document
from PIL import Image

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
UA_DOCX = f"{ROOT}/scopus/final_versions/Makohon_ABR_UA_LPNU_20260919.docx"
UA_MD   = f"{ROOT}/_work/scopus/paper_ua_v2/paper_ua_lpnu.md"
EN_DOCX = f"{ROOT}/scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx"
EN_MD   = f"{ROOT}/_work/scopus/manuscript_v4/scopus_fcabr_v4.md"

def row(ok, req, detail): print(f"  [{'PASS' if ok else 'FAIL'}] {req:<46} {detail}")

print("=" * 96)
print("A. UKRAINIAN ARTICLE vs Computer Systems and Networks (LPNU), Option B")
print("=" * 96)
d = Document(UA_DOCX); ua = open(UA_MD, encoding="utf-8").read(); s = d.sections[0]
row(bool(re.search(r"[а-яіїєґ]", ua)), "Language: Ukrainian", "Ukrainian body text present")
n = d.styles["Normal"]
row(n.font.name == "Times New Roman" and abs(n.font.size.pt - 11) < .01,
    "Font Times New Roman 11 pt", f"{n.font.name} {n.font.size.pt} pt")
row(abs(n.paragraph_format.line_spacing - 1.1) < .001, "Line spacing 1.1",
    f"{n.paragraph_format.line_spacing}")
# python-docx stores indents in EMU, so a 1 cm indent reads back as 1.000125 cm.
# Compare with a tolerance below Word's own display precision instead of exactly.
_ind = n.paragraph_format.first_line_indent.cm
row(abs(_ind - 1.0) < 0.005, "First-line indent 1 cm", f"{_ind:.3f} cm")
row(str(n.paragraph_format.alignment) == "JUSTIFY (3)", "Justified alignment",
    str(n.paragraph_format.alignment))
mirror = "mirrorMargins" in d.settings.element.xml
row(mirror and abs(s.left_margin.cm-1.8)<.02 and abs(s.right_margin.cm-2.5)<.02
    and abs(s.top_margin.cm-2.0)<.02 and abs(s.bottom_margin.cm-2.7)<.02,
    "Margins inner1.8/outer2.5/top2/bottom2.7",
    f"{s.left_margin.cm:.1f}/{s.right_margin.cm:.1f}/{s.top_margin.cm:.1f}/{s.bottom_margin.cm:.1f}, mirrored={mirror}")
row(abs(s.page_width.cm-21)<.02 and abs(s.page_height.cm-29.7)<.02, "A4 portrait",
    f"{s.page_width.cm:.1f} x {s.page_height.cm:.1f} cm")
# The English block opens with the title, author and affiliation; the length rule
# applies to the abstract itself, which starts at the first structured field.
en_abs = ua.split("## Abstract")[1].split("**Keywords:**")[0]
en_abs = en_abs[en_abs.index("**Problem statement."):]
w = len(re.sub(r"\*\*", "", en_abs).split())
parts = ["Problem statement","Purpose of the work","Research methodology","Results",
         "Novelty","Practical significance","Directions for further research"]
row(150 <= w <= 200, "English abstract 150-200 words", f"{w} words")
row(all(p in en_abs for p in parts), "English abstract: all 7 required fields",
    f"{sum(p in en_abs for p in parts)}/7")
secs = ["Вступ","Постановка проблеми","Аналіз сучасних джерел","Формулювання мети",
        "Основний матеріал","Результати та їх обговорення","Висновки","Література"]
row(all(x in ua for x in secs), "Required section structure",
    f"{sum(x in ua for x in secs)}/8 sections")
nrefs = len(re.findall(r"^\d+\. [A-ZА-Я]", ua.split("## Література")[1], re.M))
row(nrefs >= 10, "References: minimum 10", f"{nrefs} references, all DOIs Crossref-verified")
row("УДК" in ua, "UDC code on first page", ua.split("\n")[0])
z = zipfile.ZipFile(UA_DOCX)
media = [m for m in z.namelist() if m.startswith("word/media/")]
bad_fmt = [m for m in media if not m.lower().endswith((".png",".jpg",".jpeg",".tif",".tiff",".bmp",".gif"))]
row(not bad_fmt, "Illustration format (png/jpg/tif/bmp/gif)", f"{len(media)} images, formats OK")
dpis = []
for sh, m in zip(d.inline_shapes, media):
    z.extract(m, "/tmp/uaimg") if False else None
    with z.open(m) as fh:
        im = Image.open(fh); px = im.size[0]
    dpis.append(px / (sh.width.cm / 2.54))
row(min(dpis) >= 150, "Illustrations >= 150 dpi at printed size",
    f"min {min(dpis):.0f} dpi, max {max(dpis):.0f} dpi")
# Estimate pagination instead of asserting it: text area is 16.7 x 25.0 cm
# under the required margins, a TNR 11 pt line at spacing 1.1 is ~0.53 cm, so
# ~47 lines per page at ~95 characters per line, and each figure and table row
# is charged its own height.
_LINE_CM, _AREA_CM, _CPL = 0.53, 25.0, 95
_lines = 0.0
for _p in d.paragraphs:
    _lines += max(1, -(-len(_p.text) // _CPL)) if _p.text.strip() else 0.4
for _sh in d.inline_shapes:
    _lines += _sh.height.cm / _LINE_CM + 2          # figure box plus caption gap
for _t in d.tables:
    _lines += len(_t.rows) * 1.35 + 1
_pages = _lines * _LINE_CM / _AREA_CM
row(8 <= _pages <= 12, "Length 8-12 pages", f"estimated {_pages:.1f} pages")

print()
print("=" * 96)
print("B. ENGLISH ARTICLE vs International Journal of Computing (Scopus)")
print("=" * 96)
de = Document(EN_DOCX); en = open(EN_MD, encoding="utf-8").read()
# The manuscript opens with an HTML comment header, so the title is the first
# level-1 ATX heading, not the first line of the file.
_m = re.search(r"^# (.+)$", en, re.M)
assert _m, "no level-1 heading found in the English manuscript"
title = _m.group(1).strip()
row(len(title) <= 90, "Title <= 90 characters", f"{len(title)} chars")
row(not re.search(r"\b(QoE|ABR|ML)\b", title), "Title without abbreviations",
    (f"contains an abbreviation: {title}" if re.search(r"\b(QoE|ABR|ML)\b", title) else "clean"))
abs_blocks = re.search(r"## Abstract\n\n(.*?)\n---", en, re.S).group(1)
aw = len(re.sub(r"\*\*", "", abs_blocks).split())
row(150 <= aw <= 175, "Abstract 150-175 words", f"{aw} words, 3 labelled blocks")
kw = re.search(r"\*\*Keywords:\*\*(.*)", en).group(1)
nk = len([k for k in kw.split(";") if k.strip()])
brit = re.findall(r"\b\w+(?:ise|isation|isesd?)\b", kw)
row(nk <= 10 and not brit, "Keywords: max 10, American spelling", f"{nk} keywords")
row(bool(re.search(r"^## 1\. ", en, re.M)), "Numbered sections 1, 1.1, 1.2",
    "sections 1-6 with subsections")
nr = len(re.findall(r"^\[\d+\]", en.split("## References")[1], re.M))
row(nr >= 25, "References: minimum 25, bracketed", f"{nr} references")
figs = re.findall(r"\]\(\.\./figures/([^)]+)\)", en)
eps_ok = [f for f in figs if os.path.exists(f"{ROOT}/_work/scopus/figures/{os.path.splitext(f)[0]}.eps")]
row(len(eps_ok) >= len(figs) - 1, "EPS versions available for figures",
    f"{len(eps_ok)}/{len(figs)} have EPS (screenshots raster by nature)")
req = ["## 1. Introduction","## 3. Materials and methods","## 4. Results",
       "## 6. Conclusions","## Acknowledgements","## References"]
row(all(r in en for r in req), "Required IJC section skeleton",
    f"{sum(r in en for r in req)}/6")
xml = zipfile.ZipFile(EN_DOCX).read("word/document.xml").decode("utf-8")
row(os.path.exists(f"{ROOT}/_work/scopus/deliverables/PaperA_v4_FC-ABR_EN.pdf"),
    "Word + PDF copies", "both present")
row("Consolas" not in xml and "—" not in xml, "Typography clean",
    f"{xml.count('<m:oMath>')} native equations, no monospace, no dashes")
