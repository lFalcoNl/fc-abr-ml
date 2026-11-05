#!/bin/bash
# Runner setup: install W1's vendored itu-p1203 1.11.0 (commit 124b07dc, unmodified copy) from origin/claude/r14-w1 third_party/, every file
# sha256-checked against third_party/itu_p1203_MANIFEST.json, made importable via a site-packages .pth file (no pip git install).
set -e
cd "$(git rev-parse --show-toplevel)"
git fetch -q origin claude/r14-w1
D=/home/user/w1tp
rm -rf $D && mkdir -p $D
git archive origin/claude/r14-w1 third_party/itu_p1203 third_party/itu_p1203_MANIFEST.json | tar -x -C $D
python3 - <<EOF
import hashlib, json
m = json.load(open("$D/third_party/itu_p1203_MANIFEST.json"))
src = {p: h for p, h in m["files"].items() if not (p.endswith(".pyc") or "__pycache__" in p)}     # bytecode caches are listed but not in git: not source
bad = [p for p, h in src.items() if hashlib.sha256(open("$D/third_party/itu_p1203/" + p, "rb").read()).hexdigest() != h]
assert not bad and len(src) > 0, f"itu-p1203 sha mismatch: {bad[:5]}"
print("itu-p1203 vendored copy ok:", len(src), "source files (", len(m["files"]) - len(src), "pyc entries skipped)")
EOF
SP=$(python3 -c 'import site; print(site.getsitepackages()[0])')
echo "$D/third_party/itu_p1203" > "$SP/itu_p1203_vendored.pth"
python3 -c "import itu_p1203; print('import ok', itu_p1203.__file__)"
