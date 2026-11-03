#!/bin/sh
# dev_merge.sh EXP N: merge the runner slices' rows (branches claude/<EXP>-slice-1..N-1) into the local results dir,
# deduplicated by window index per label. EXP = d3 | d4. Run after every slice (local slice 0 included) has finished.
EXP=$1; N=$2
R=$(cd "$(dirname "$0")" && pwd)
case "$EXP" in
  d3) D=$R/results_comparator_hardening/full/rp9; REL=pipeline/r14/results_comparator_hardening/full/rp9 ;;
  d4) D=$R/results_tcpinfo_planner/rp9; REL=pipeline/r14/results_tcpinfo_planner/rp9 ;;
  *) echo "usage: dev_merge.sh d3|d4 N"; exit 2 ;;
esac
cd "$R/../.."
k=1; while [ $k -lt $N ]; do git fetch -q origin "claude/$EXP-slice-$k" || echo "slice $k: no branch yet"; k=$((k+1)); done
python3 - "$D" "$REL" "$EXP" "$N" <<'PY'
import json, subprocess, sys, glob, os
D, REL, EXP, N = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
labels = sorted(os.path.basename(p)[:-6] for p in glob.glob(f"{D}/*.jsonl") if not p.endswith(("timing.jsonl", "pairs.jsonl")))
tot_added = 0
for lab in labels:
    path = f"{D}/{lab}.jsonl"
    rows = {}
    for line in open(path):
        if line.strip():
            r = json.loads(line); rows[r["i"]] = r
    n_local = len(rows)
    for k in range(1, N):
        try:
            out = subprocess.run(["git", "show", f"origin/claude/{EXP}-slice-{k}:{REL}/{lab}.jsonl"], capture_output=True, text=True, check=True).stdout
        except subprocess.CalledProcessError as e:
            print(f"slice {k}: {lab}: git show failed ({e.stderr.strip()[:80]})"); continue
        for line in out.splitlines():
            if line.strip():
                r = json.loads(line); rows.setdefault(r["i"], r)
    with open(path, "w") as fh:
        for i in sorted(rows): fh.write(json.dumps(rows[i]) + "\n")
    tot_added += len(rows) - n_local
    print(f"{lab}: {n_local} local -> {len(rows)} merged")
print(f"merged {len(labels)} labels, {tot_added} rows added")
PY
