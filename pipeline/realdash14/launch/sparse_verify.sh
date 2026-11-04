#!/bin/sh
# Fresh sparse clone of BRANCH (default claude/r14-w1-kit) with sparse_paths.txt; checks what a worker needs without apt/mahimahi:
# every runtime import, harness14 import, play14 --help, gate14 --dry-run.   sh sparse_verify.sh [DIR] [BRANCH]
D=${1:-/tmp/rd14_sparse}; B=${2:-claude/r14-w1-kit}
rm -rf "$D"
git clone -q --no-checkout --filter=blob:none https://github.com/lFalcoNl/fc-abr-ml.git "$D" || exit 1
cd "$D" || exit 1
git fetch -q origin "$B" || exit 1
git show FETCH_HEAD:pipeline/realdash14/launch/sparse_paths.txt | git sparse-checkout set --no-cone --stdin || exit 1
git checkout -q FETCH_HEAD || exit 1
echo "sparse tree: $(du -sh --exclude=.git . | cut -f1), .git $(du -sh .git | cut -f1)"
export PYTHONPATH="$D/abr_v2/src:$D/pipeline:$D/pipeline/r14:$D/realplayer13:$D/realdash14"
python3 - <<'EOF' || exit 1
import sys
sys.path[:0] = ["pipeline/r14/metrics", "third_party/itu_p1203", "pipeline/realdash14/launch"]
import play14, harness14, decider14, score_rows, session, gate14, merge_score
import released14, vendor14, control, decider, specs13, cand13, score_session
import torch
w = play14.load_windows("rp13", [7, 30])
assert len(w) == 2
print("imports + rp13 window load OK")
EOF
(cd abr_v2 && python3 ../realdash14/play14.py --help > /dev/null) || exit 1
echo "play14 --help OK"
S=$(git rev-parse HEAD)
echo "{\"commit\": \"$S\"}" > /tmp/rd14_sparse_fz.json
echo '{"week": "rp13", "windows": [7, 107, 207, 307, 407, 507]}' > /tmp/rd14_sparse_list.json
RD14_SEG_LEN=3 python3 pipeline/realdash14/launch/gate14.py run --list /tmp/rd14_sparse_list.json --freeze /tmp/rd14_sparse_fz.json --machine 0 --segment 0 --dry-run | cut -c1-220
echo "SPARSE VERIFY DONE"
