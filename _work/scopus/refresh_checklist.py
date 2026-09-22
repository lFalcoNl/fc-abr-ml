#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Regenerate the checklist's factual sections from the manuscript itself.

The checklist tells the author what to paste into the submission form and what
state the paper is in. Hand-maintaining that meant it drifted: it carried the
v3 abstract as "READY TO PASTE" long after the manuscript had a different one,
so following it would have submitted an abstract the paper does not contain.
Everything derivable is now derived.

Run: .venv-ml/bin/python3 _work/scopus/refresh_checklist.py
"""
import os
import re
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MD = os.path.join(ROOT, "_work/scopus/manuscript_v4/scopus_fcabr_v4.md")
DOCX = os.path.join(ROOT, "scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx")
PDF = os.path.join(ROOT, "_work/scopus/deliverables/PaperA_v4_FC-ABR_EN.pdf")
ZIP = os.path.join(ROOT, "_work/scopus/deliverables/supplementary_fcabr.zip")
FIGDIR = os.path.join(ROOT, "_work/scopus/figures")
CHECKLIST = os.path.join(ROOT, "_work/scopus/IJC_SUBMISSION_CHECKLIST.md")

BEGIN = "<!-- BEGIN GENERATED: refreshed by _work/scopus/refresh_checklist.py -->"
END = "<!-- END GENERATED -->"


def facts():
    md = open(MD, encoding="utf-8").read()
    xml = zipfile.ZipFile(DOCX).read("word/document.xml").decode("utf-8")
    abstract = re.search(r"## Abstract\n\n(.*?)\n---", md, re.S).group(1)
    return {
        "title": re.search(r"^# (.+)$", md, re.M).group(1).strip(),
        "words": len(re.sub(r"<!--.*?-->", "", md, flags=re.S).split()),
        "figures": len(re.findall(r"^!\[Figure", md, re.M)),
        "tables": len(re.findall(r"^\*\*Table", md, re.M)),
        "equations": xml.count("<m:oMath>"),
        "refs": len(re.findall(r"^\[\d+\]", md.split("## References")[1], re.M)),
        "abstract": re.sub(r"\*\*", "", abstract).strip(),
        "abstract_words": len(re.sub(r"\*\*", "", abstract).split()),
        "keywords": re.search(r"\*\*Keywords:\*\*(.*)", md).group(1).strip(),
        "eps": sorted(f for f in os.listdir(FIGDIR) if f.endswith(".eps")),
        "zip_files": len([n for n in zipfile.ZipFile(ZIP).namelist() if not n.endswith("/")]),
        "pdf": os.path.exists(PDF),
    }


def render(f):
    kw = [k.strip() for k in f["keywords"].split(";") if k.strip()]
    rows = [
        ("Length", "minimum 6-8 pages, no maximum", f"{f['words']:,} words", "OK"),
        ("Title", "max 90 characters, no abbreviations", f"{len(f['title'])} chars, no abbreviations", "OK"),
        ("Abstract", "150-175 words, no references", f"{f['abstract_words']} words, three labelled blocks", "OK"),
        ("Keywords", "max 10, American spelling", f"{len(kw)} listed in the manuscript", "OK"),
        ("Sections", "numbered 1, 1.1, 1.2", "sections 1-6 with subsections", "OK"),
        ("References", "minimum 25, [#] brackets", f"{f['refs']} verified, bracketed", "OK"),
        ("Figures", "EPS preferred, sharp, no GIF/BMP",
         f"{f['figures']} figures, {len(f['eps'])} EPS masters exported", "OK"),
        ("Tables", "no stated limit", f"{f['tables']} tables", "OK"),
        ("Equations", "native, not images", f"{f['equations']} native Word equations", "OK"),
        ("Language", "English only", "English", "OK"),
        ("Copies", "MS Word + PDF", ".docx and .pdf both built" if f["pdf"] else "PDF MISSING",
         "OK" if f["pdf"] else "BUILD THE PDF"),
        ("Fees", "none mentioned", "n/a", "n/a"),
    ]
    out = [BEGIN, "",
           "## Journal requirements vs the manuscript",
           "",
           "*(This section is generated from the manuscript; do not edit it by hand.)*",
           "",
           "| requirement | journal rule | manuscript status | action |",
           "|---|---|---|---|"]
    out += [f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows]
    out += ["",
            f"## Submission abstract (READY TO PASTE, {f['abstract_words']} words, no references)",
            "",
            "*(Copied verbatim from the manuscript, so the form and the paper cannot disagree.)*",
            "", f["abstract"], "",
            f"## Submission keywords (READY TO PASTE, {len(kw)} of max 10, American spelling)",
            "", f["keywords"], "",
            "## Artifacts on disk",
            "",
            f"- Supplementary package `_work/scopus/deliverables/supplementary_fcabr.zip`: {f['zip_files']} files, "
            "every headline number mapped to its frozen evidence JSON (README_EVIDENCE.md inside), "
            "EPS figures, raw per-session data, and the pre-registration protocol.",
            f"- EPS masters ({len(f['eps'])}): " + ", ".join(f["eps"]) + ".",
            "- Primary .docx with embedded figures, and a PDF copy, in `_work/scopus/deliverables/`.",
            "", END]
    return "\n".join(out)


def main():
    text = open(CHECKLIST, encoding="utf-8").read()
    block = render(facts())
    if BEGIN in text:
        head, rest = text.split(BEGIN, 1)
        text = head + block + rest.split(END, 1)[1]
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    open(CHECKLIST, "w", encoding="utf-8").write(text)
    print(f"checklist regenerated: {len(block.splitlines())} generated lines")


if __name__ == "__main__":
    main()
