#!/bin/bash
# Build Puffer dev then train windows (pipeline/puffer.py, PREREG3 trace rule), lowest priority; raw day files
# are deleted after each split is built (disk). Never touches the test days.
cd "$(dirname "$0")/../abr_v2"
PY=../../AdaptiveMLStreaming/.venv-ml/bin/python
for s in dev train; do
  echo "=== build $s $(date '+%F %T')"
  OMP_NUM_THREADS=1 PYTHONPATH=src nice -n 20 $PY ../pipeline/puffer.py build $s || exit 1
  python3 - <<PY
import json; from pathlib import Path
import sys
sys.path.insert(0, "../pipeline")
from puffer import SPLITS3, CACHE
import shutil
for d in SPLITS3["$s"]:
    p = CACHE / d
    if p.exists(): shutil.rmtree(p)
print("raw files of $s removed")
PY
done
echo "BUILD DONE $(date '+%F %T')"
