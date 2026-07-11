#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Splice the 14 OMML equations into a COPY of the unpacked Scopus twin.

Replaces each <w:r><w:drawing>...pic:cNvPr name="eq_<n>.png"...</w:r> run
with the corresponding <m:oMathPara> from build_omml.py. The twin itself
(twin_ro/) is never modified; output goes to test_build/.
"""
import os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "twin_ro", "unpacked")
DST = os.path.join(HERE, "test_build", "unpacked")

sys.path.insert(0, HERE)
from build_omml import EQ, MEDIA, RID, omathpara  # noqa: E402

def main():
    if os.path.exists(os.path.dirname(DST)):
        shutil.rmtree(os.path.dirname(DST))
    shutil.copytree(SRC, DST)

    p = os.path.join(DST, "word", "document.xml")
    doc = open(p, encoding="utf-8").read()

    replaced = 0
    for n in range(1, 15):
        # The run: <w:r> <w:drawing> ... name="eq_<n>.png" ... </w:drawing> </w:r>
        pat = re.compile(
            r"<w:r>\s*<w:drawing>(?:(?!</w:drawing>).)*?"
            rf'name="eq_{n}\.png"'
            r"(?:(?!</w:drawing>).)*</w:drawing>\s*</w:r>",
            re.S,
        )
        hits = pat.findall(doc)
        if len(hits) != 1:
            print(f"ERROR eq {n}: expected exactly 1 drawing run, "
                  f"found {len(hits)}")
            sys.exit(1)
        doc = pat.sub(lambda m_: omathpara(EQ[n]), doc, count=1)
        replaced += 1

    open(p, "w", encoding="utf-8").write(doc)
    print(f"replaced {replaced}/14 equation image runs with m:oMathPara "
          f"in {p}")
    # sanity: no eq_*.png drawings remain
    left = re.findall(r'name="eq_\d+\.png"', doc)
    print(f"remaining eq_*.png drawing refs in document.xml: {len(left)}")
    print(f"m:oMathPara count: {doc.count('<m:oMathPara>')}")

if __name__ == "__main__":
    main()
