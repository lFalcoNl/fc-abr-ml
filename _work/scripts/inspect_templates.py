import docx, os
os.chdir("/Users/makohon/Desktop/PHD/AdaptiveMLStreaming/scopus/final_versions")
for fn in ["Makohon_ABR_Scopus-style_DRAFT_tuning-seeds.docx",
           "Makohon_ABR_IEEE-style_DRAFT_tuning-seeds.docx"]:
    print("\n############", fn, "############")
    d = docx.Document(fn)
    try:
        ns = d.styles['Normal']
        print("Normal font:", ns.font.name, ns.font.size)
    except Exception as e:
        print("style err", e)
    n = 0
    for p in d.paragraphs:
        t = p.text.strip()
        if not t:
            continue
        n += 1
        if n > 50:
            break
        rf = p.runs[0].font.name if p.runs else None
        sz = p.runs[0].font.size if p.runs else None
        b = p.runs[0].bold if p.runs else None
        print(f"[{p.style.name}|{rf}|{sz}|b={b}] {t[:95]}")
