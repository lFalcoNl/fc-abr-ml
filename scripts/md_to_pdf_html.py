"""Markdown -> print-quality HTML for chromium print-to-pdf (paper PDF copies).

All text Times New Roman, pure black (user directive); fenced code renders as a
bordered listing. Usage: python3 scripts/md_to_pdf_html.py <in.md> <out.html>
Then print with puppeteer (A4, 13-14 mm margins).
"""
import sys, re, pathlib
import markdown

src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
text = src.read_text()
text = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # strip evidence comments
base = src.parent.resolve()
text = re.sub(r"\]\((\.\./[^)]+)\)", lambda m: f"]({(base / m.group(1)).resolve()})", text)
body = markdown.markdown(text, extensions=["tables", "fenced_code"])
html = f"""<meta charset='utf-8'><style>
* {{ font-family: 'Times New Roman', serif; color: #000; }}
body {{ font-size: 11pt; line-height: 1.35; margin: 2.2cm; }}
h1 {{ font-size: 15pt; }} h2 {{ font-size: 13pt; }} h3 {{ font-size: 12pt; }}
code, pre, kbd, tt {{ font-family: 'Times New Roman', serif; color: #000; }}
pre {{ font-size: 9.5pt; white-space: pre-wrap; border: 1px solid #999; padding: 6px 9px; }}
table {{ border-collapse: collapse; margin: 8px 0; font-size: 9.5pt; }}
td, th {{ border: 1px solid #000; padding: 3px 7px; }}
img {{ max-width: 100%; }}
a, a:visited {{ color: #000; text-decoration: none; }}
</style><body>{body}</body>"""
out.write_text(html)
print(f"wrote {out}")
