#!/usr/bin/env python3
"""Markdown -> real PDF, in one step.

md_to_pdf_html.py only emits print-ready HTML; the PDF comes from a separate
headless-Chromium print pass. Passing it an "out.pdf" path silently produces a
file that is HTML with a .pdf extension, which looks fine in a directory
listing and is not a PDF at all. This wrapper runs both stages and refuses to
leave behind anything that is not a valid PDF.

Usage: .venv-ml/bin/python3 scripts/md_to_pdf.py <in.md> <out.pdf>
"""
import pathlib
import subprocess
import sys
import tempfile

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
HERE = pathlib.Path(__file__).resolve().parent


def md_to_pdf(src: pathlib.Path, out: pathlib.Path) -> dict:
    if out.suffix.lower() != ".pdf":
        raise SystemExit(f"output must end in .pdf, got {out.name}")
    if not pathlib.Path(CHROME).exists():
        raise SystemExit(f"headless Chromium not found at {CHROME}")

    with tempfile.TemporaryDirectory() as tmp:
        # Stage 1 writes the HTML beside nothing that matters; image paths in the
        # markdown are relative to the SOURCE, and stage 1 already absolutizes them.
        html = pathlib.Path(tmp) / "print.html"
        subprocess.run([sys.executable, str(HERE / "md_to_pdf_html.py"),
                        str(src), str(html)], check=True, capture_output=True)
        subprocess.run([CHROME, "--headless", "--disable-gpu",
                        "--no-pdf-header-footer",
                        f"--print-to-pdf={out}", html.as_uri()],
                       check=True, capture_output=True)

    raw = out.read_bytes()
    stats = {
        "path": out.name,
        "bytes": len(raw),
        "pages": raw.count(b"/Type /Page") - raw.count(b"/Type /Pages"),
        "images": raw.count(b"/Subtype /Image"),
    }
    # The failure this script exists to prevent: HTML wearing a .pdf extension.
    if not raw.startswith(b"%PDF"):
        raise SystemExit(f"{out} is not a PDF (no %PDF header)")
    if stats["pages"] < 1:
        raise SystemExit(f"{out} has no pages")
    return stats


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    print(md_to_pdf(pathlib.Path(sys.argv[1]).resolve(),
                    pathlib.Path(sys.argv[2]).resolve()))
