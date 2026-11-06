"""Fetch + verify the gitignored vendored files (Puffer's released TTP models, the dash.js npm tarball) for the released-Fugu comparator on a runner (they are gitignored; vendored by pipeline/r14/vendor14.py).
Downloads the official GCS tarball, checks it and every member against the fable worktree's third_party/manifest14.json (sha256), extracts.
  python3 -I r16/puffer_models16.py FABLE_ROOT        -> prints PUFFER_MODELS_OK or exits 1"""
import hashlib
import io
import json
import sys
import tarfile
import urllib.request
from pathlib import Path

root = Path(sys.argv[1])
tp = root / "third_party"
man = json.loads((tp / "manifest14.json").read_text())
ent = [e for e in man["sources"] if e.get("kind") == "gcs"]
assert ent, "no gcs entry in manifest14"
for e in ent:
    tgz = tp / e["local"]
    if not tgz.is_file() or hashlib.sha256(tgz.read_bytes()).hexdigest() != e["sha256"]:
        tgz.parent.mkdir(parents=True, exist_ok=True)
        b = urllib.request.urlopen(e["url"], timeout=120).read()
        assert hashlib.sha256(b).hexdigest() == e["sha256"], "tarball sha256 mismatch"
        tgz.write_bytes(b)
    b = tgz.read_bytes()
    out = tp / e["extract_to"]
    with tarfile.open(fileobj=io.BytesIO(b), mode="r:gz") as t:
        for m in e["members"]:
            f = out / m["path"]
            if not (f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == m["sha256"]):
                data = t.extractfile(m["tar_name"]).read()
                assert hashlib.sha256(data).hexdigest() == m["sha256"], m["path"]
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_bytes(data)
    print("gcs ok", e["object"], len(e["members"]), "members")
for e in [e for e in man["sources"] if e.get("kind") == "npm"]:      # gitignored npm tarball(s) (released dash.js; verify_vendor needs them)
    f = tp / e["local"]
    if not (f.is_file() and hashlib.sha256(f.read_bytes()).hexdigest() == e["sha256"]):
        b = urllib.request.urlopen(e["tarball"], timeout=300).read()
        assert hashlib.sha256(b).hexdigest() == e["sha256"], "npm tarball sha256 mismatch"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(b)
    print("npm ok", e["local"])
print("PUFFER_MODELS_OK")
