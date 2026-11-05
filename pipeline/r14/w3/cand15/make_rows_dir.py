"""Audit-1: a scoring rows dir for 1-seed cells: runs/<out>/ = comparators of runs/<list>_v2 (BOLA from runs/<list>_v2bf, the V1 fixed port) + the given ML
cells' rows from runs/<list>_v2 (rescored, main metrics).   python3 -I make_rows_dir.py LIST OUT KEY[,KEY...]"""
import glob
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
lst, out, keys = sys.argv[1], sys.argv[2], sys.argv[3].split(",")
base, bf, dst = HERE / "runs" / f"{lst}_v2", HERE / "runs" / f"{lst}_v2bf", HERE / "runs" / out
dst.mkdir(exist_ok=True)
for f in dst.glob("*.jsonl"):
    f.unlink()
files = glob.glob(str(base / "dashjs_throughput*.jsonl")) + glob.glob(str(bf / "dashjs_bola*.jsonl")) + glob.glob(str(base / "released_*.jsonl"))
assert any("dashjs_bola" in f for f in files), "no fixed-port BOLA rows"
for k in keys:
    fk = glob.glob(str(base / f"{k}.s*.jsonl")) + glob.glob(str(base / f"{k}.jsonl"))
    assert fk, k
    files += fk
for f in files:
    shutil.copy(f, dst / Path(f).name)
print(len(files), "files ->", dst)
