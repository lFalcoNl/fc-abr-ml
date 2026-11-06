"""RETIRED for new screens (PIPELINE_SPEED A10, coordinator 20:17Z): run_screen2.py scores rows inline (fcabr InlineScorer, identical: 300/300 on the D300 pick
cell, results/A7A10_CHECK.md).  Kept only for legacy run_screen.py rows (runners already in flight).
rescore_main.py restricted to the files of the given keys (runs/<dir>/<key>.jsonl or <key>.s*.jsonl).   python3 -I rescore_main_keys.py runs/<dir> KEY[,KEY...]"""
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
d = HERE / sys.argv[1]
keys = sys.argv[2].split(",")
files = [f for f in sorted(d.glob("*.jsonl")) if any(f.name == f"{k}.jsonl" or f.name.startswith(k + ".s") for k in keys)]
with tempfile.TemporaryDirectory(dir=str(HERE / "runs")) as tmp:
    links = []
    for f in files:                                             # rescore in a temp dir of hard links, then the files are replaced atomically by rescore_main
        t = Path(tmp) / f.name
        shutil.copy2(f, t)
        links.append((t, f))
    sys.argv = ["rescore_main.py", tmp, "0/1"]
    runpy.run_path(str(HERE / "rescore_main.py"), run_name="__main__")
    for t, f in links:
        shutil.copy2(t, f)
