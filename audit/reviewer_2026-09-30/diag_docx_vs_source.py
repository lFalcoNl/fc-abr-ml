#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Diagnostic: do the shipped DOCX files match their markdown sources?

Read-only. Compares normalised prose, float counts and headline numbers.
The question is not "is the source newer" but "do they disagree at all".
"""
import re
import sys
import zipfile
from docx import Document

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
PAIRS = [
    ("UA LPNU", f"{ROOT}/scopus/final_versions/Makohon_ABR_UA_LPNU_20260919.docx",
     f"{ROOT}/_work/scopus/paper_ua_v2/paper_ua_lpnu.md"),
    ("EN Scopus", f"{ROOT}/scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx",
     f"{ROOT}/_work/scopus/manuscript_v4/scopus_fcabr_v4.md"),
    ("EN IEEE", f"{ROOT}/scopus/final_versions/Makohon_ABR_IEEE-style_v4_20260808.docx",
     f"{ROOT}/_work/scopus/manuscript_v4/scopus_fcabr_v4.md"),
    ("Supervisor draft", f"{ROOT}/scopus/final_versions/Makohon_ABR_DRAFT_for_supervisor_20260810.docx",
     f"{ROOT}/_work/scopus/manuscript_v4/supervisor_draft_v4.md"),
]


def md_sentences(path):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = "\n".join(l for l in t.split("\n")
                  if not l.startswith(("|", "!", "    ", "#")))
    t = re.sub(r"\*\*|\*|`", "", t)
    t = re.sub(r"\[\[PENDING[^\]]*\]\]", "", t)
    return t


def docx_text(path):
    d = Document(path)
    return "\n".join(p.text for p in d.paragraphs)


def norm_words(t):
    return re.findall(r"[0-9A-Za-zА-Яа-яІіЇїЄєҐґ'’\-\.]+", t.lower())


for name, dx, md in PAIRS:
    doc = Document(dx)
    dt, mt = docx_text(dx), md_sentences(md)
    dw, mw = set(norm_words(dt)), set(norm_words(mt))
    xml = zipfile.ZipFile(dx).read("word/document.xml").decode("utf-8")
    print(f"=== {name}")
    print(f"    docx: {len(doc.paragraphs)} paras, {len(doc.tables)} tables, "
          f"{len(doc.inline_shapes)} images, {xml.count('<m:oMath>')} equations")
    raw = open(md, encoding="utf-8").read()
    n_img = len(re.findall(r"^!\[", raw, re.M))
    n_tab = len(re.findall(r"^\*\*(?:Table|Таблиця)", raw, re.M))
    print(f"    md:   {n_img} images, {n_tab} tables")
    only_md = sorted(w for w in mw - dw if len(w) > 4 and not w.replace(".", "").isdigit())
    only_dx = sorted(w for w in dw - mw if len(w) > 4 and not w.replace(".", "").isdigit())
    print(f"    words only in SOURCE ({len(only_md)}): {only_md[:12]}")
    print(f"    words only in DOCX   ({len(only_dx)}): {only_dx[:12]}")
    # headline numbers must survive the render
    nums = set(re.findall(r"\b\d+\.\d{2,3}\b", mt))
    missing = sorted(n for n in nums
                     if n not in dt and n.replace(".", ",") not in dt)
    print(f"    decimal numbers in source not found in docx: "
          f"{missing[:10] if missing else 'none'} (of {len(nums)})")
    print()
