#!/bin/bash
# Real Microsoft Word render -> PDF -> page count.
# The ONLY trustworthy page gate for this document: a metric-based estimator was
# off by ~5 pages on it (table-heavy layout + a TOC field the estimator cannot
# expand), so every page decision is made against this number.
#
# Note: after `save as`, Word re-binds the document, so the original reference no
# longer answers `close`. Close by index and swallow the benign error instead.
set -u
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming
IN="$PWD/scopus/report/Makohon_Opys_proektu_CHERNETKA_20260716.docx"
OUT="$PWD/_work/v2/uk_draft/chernetka_render.pdf"
rm -f "$OUT"
osascript >/dev/null 2>&1 <<EOF
tell application "Microsoft Word"
  set d to open file name POSIX file "$IN" with read only
  save as d file name POSIX file "$OUT" file format format PDF
  try
    close every document saving no
  end try
end tell
EOF
python3 -c "
import re, sys, os
p = '$OUT'
if not os.path.exists(p):
    sys.exit('FATAL: Word produced no PDF')
d = open(p, 'rb').read()
print('REAL PAGES:', len(re.findall(rb'/Type\s*/Page(?![s/])', d)))"
