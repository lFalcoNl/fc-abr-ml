import docx, os, zipfile
os.chdir("/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/final_versions")
for fn in ["Makohon_ABR_IEEE-style_FINAL_20260617.docx",
           "Makohon_ABR_Scopus-style_FINAL_20260617.docx"]:
    print("\n====", fn, "====")
    sz = os.path.getsize(fn)
    d = docx.Document(fn)
    paras = [p for p in d.paragraphs if p.text.strip()]
    headings = [p.text for p in d.paragraphs if p.runs and p.runs[0].bold and
                (p.text[:2].strip().isdigit() or p.text.strip() in
                 ("Abstract", "References") or p.text.startswith("Algorithm"))]
    # images
    z = zipfile.ZipFile(fn)
    imgs = [n for n in z.namelist() if n.startswith("word/media/")]
    fonts = set()
    for p in d.paragraphs[:60]:
        for r in p.runs:
            if r.font.name: fonts.add(r.font.name)
    udc = any("UDC" in p.text for p in d.paragraphs)
    tables = d.tables
    print(f"  size: {sz/1024:.0f} KB | paragraphs: {len(paras)} | tables: {len(tables)} "
          f"({len(tables[0].rows)}x{len(tables[0].columns)} if any)" if tables else f"  size {sz/1024:.0f}KB")
    print(f"  embedded images: {len(imgs)}")
    print(f"  fonts used (first 60 paras): {sorted(fonts)}")
    print(f"  UDC present: {udc}  (expected: {'scopus' in fn.lower()})")
    print(f"  section headings: {headings}")
    # title font size
    t0 = d.paragraphs[0]
    print(f"  title: '{t0.text[:55]}...' size={t0.runs[0].font.size}")
