#!/usr/bin/env python3
"""Dump the PhD annual-report documents (filled report + reporting card) with
paragraph indices and styles, so the 'scientific works / наукові праці' section
can be located precisely before replacement."""
import glob, os, docx

os.chdir("/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/report")
candidates = sorted(glob.glob("*.docx"))
print("report files:", candidates, "\n")
for fn in candidates:
    print("=" * 80)
    print(fn)
    print("=" * 80)
    try:
        d = docx.Document(fn)
    except Exception as e:
        print("  open error:", e); continue
    for i, p in enumerate(d.paragraphs):
        t = p.text.strip()
        if t:
            print(f"[{i:3}] ({p.style.name}) {t[:110]}")
    # also dump tables (reports often keep publications in a table)
    for ti, tb in enumerate(d.tables):
        print(f"  --- TABLE {ti}: {len(tb.rows)}x{len(tb.columns)} ---")
        for ri, row in enumerate(tb.rows):
            cells = [c.text.strip()[:60] for c in row.cells]
            if any(cells):
                print(f"    row {ri}: {cells}")
