#!/bin/sh
# Fetch the R14 media (exact bytes used in every R14 run) and verify sha256 against vmaf_table.json.
set -e; OUT=${OUT:-/home/user/r14media}
git clone -q --depth 1 --branch r14-media https://github.com/lFalcoNl/fc-abr-ml.git "$OUT.tmp" && mv "$OUT.tmp/media" "$OUT" && rm -rf "$OUT.tmp"
python3 -I -c "
import json,hashlib,sys
t=json.load(open('$OUT/vmaf_table.json'))['sha256'];bad=[f'r{r}/{f}' for r,d in t.items() for f,h in d.items() if hashlib.sha256(open(f'$OUT/r{r}/{f}','rb').read()).hexdigest()!=h]
print('media ok' if not bad else f'SHA MISMATCH {bad[:5]}'); sys.exit(1 if bad else 0)"
