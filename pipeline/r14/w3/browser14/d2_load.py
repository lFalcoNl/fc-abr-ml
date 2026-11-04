"""Loader for W1's browser logs (resync reader copied from realdash14/score_rows.py:iter_windows)."""
import glob, json, zlib
from pathlib import Path


def iter_windows(path):
    data = Path(path).read_bytes()
    pos, dropped = 0, 0
    while pos < len(data):
        d = zlib.decompressobj(31)
        out, ok = b"", False
        try:
            for c in range(pos, len(data), 4096):
                out += d.decompress(data[c:c + 4096])
                if d.eof:
                    ok = True
                    break
        except zlib.error:
            pass
        lines = out.split(b"\n")
        if not ok:
            lines = lines[:-1]
        for line in lines:
            if line.strip():
                try:
                    yield json.loads(line)
                except ValueError:
                    dropped += 1
        if ok:
            pos = min(len(data), c + 4096) - len(d.unused_data)
            continue
        dropped += 1
        nxt = data.find(b"\x1f\x8b\x08", pos + 1)
        pos = nxt if nxt > 0 else len(data)
    if dropped:
        print(f"{Path(path).name}: {dropped} damaged segment(s) skipped")


def load_all(rdir):
    """{i: logs-dict} over all precheck_N.jsonl.logs.jsonl.gz (later duplicates of i are ignored)."""
    out = {}
    for f in sorted(glob.glob(f"{rdir}/precheck_[0-9]*.jsonl.logs.jsonl.gz")):
        for w in iter_windows(f):
            out.setdefault(w["i"], w["logs"])
    return out
