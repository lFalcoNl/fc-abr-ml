#!/usr/bin/env python3
"""Verify the blind stage smoke test: python realdash14/smoke_check.py NAME N [--prefix stage] -> PASS/FAIL lines.
Branches claude/r14-w1-stage-NAME-K (K < N), files realdash14/runs/stage/NAME_K.jsonl(+.logs.jsonl.gz). Checks: every window of the list present with all 5 arms, no failed arm,
blind rows (no 'summary'), row_sha256 present and equal to the sha256 of the window's log record, ML rows carry one tree_sha256 and the session meta says fcabr / frozen_verified,
and the logs score end to end with the central scorer (V4 rule, ssim) for every arm."""
import hashlib, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "realdash14"))
import score_rows as SR  # noqa: E402

name, n = sys.argv[1], int(sys.argv[2])
ARMS = {"ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"}
_idf = ROOT / f"realdash14/stagedata/{name}_ids.json"
if not _idf.exists():                       # smoke20b etc. replay the list of smoke20
    _idf = ROOT / f"realdash14/stagedata/{name.rstrip('abcdefgh')}_ids.json"
ids = set(json.loads(_idf.read_text()))
vmaf = json.loads((ROOT / "pipeline/r14/media/vmaf_table.json").read_text()); ssim = json.loads((ROOT / "pipeline/r14/media/ssim_table.json").read_text())
tmp = Path("/tmp/claude-0/smoke_check"); tmp.mkdir(parents=True, exist_ok=True)
fails, rows, trees, metas = [], {}, set(), set()
def show(ref, rel):
    r = subprocess.run(["git", "show", f"{ref}:{rel}"], cwd=ROOT, capture_output=True); return r.stdout if r.returncode == 0 else None
subprocess.run(["git", "fetch", "-q", "origin"] + [f"+claude/r14-w1-stage-{name}-{k}:refs/remotes/origin/claude/r14-w1-stage-{name}-{k}" for k in range(n)], cwd=ROOT, capture_output=True)
scored = {}
for k in range(n):
    ref = f"origin/claude/r14-w1-stage-{name}-{k}"
    rb, lb = show(ref, f"realdash14/runs/stage/{name}_{k}.jsonl"), show(ref, f"realdash14/runs/stage/{name}_{k}.jsonl.logs.jsonl.gz")
    if rb is None or lb is None:
        fails.append(f"branch/files of slice {k} missing"); continue
    for l in rb.decode().splitlines():
        if l.strip():
            r = json.loads(l); rows[r["i"]] = r
    lp = tmp / f"{name}_{k}.logs.jsonl.gz"; lp.write_bytes(lb)
    for w in SR.iter_windows(lp):
        r = rows.get(w["i"])
        if r is None: fails.append(f"window {w['i']}: log without row"); continue
        if r.get("row_sha256") != hashlib.sha256(json.dumps(w).encode()).hexdigest(): fails.append(f"window {w['i']}: row_sha256 mismatch")
        for slot, L in w["logs"].items():
            if slot == "ml":
                cand = ((L.get("extra") or {}).get("meta") or {}).get("candidate") or {}
                trees.add(cand.get("tree_sha256")); metas.add((cand.get("config"), cand.get("frozen_verified")))
        arms, bad = SR.score_window(w, vmaf, ssim)
        if bad or set(arms) != ARMS: fails.append(f"window {w['i']}: scoring {sorted(arms)} bad={bad}")
        else: scored[w["i"]] = arms
if set(rows) != ids: fails.append(f"rows cover {len(rows)} of {len(ids)} windows (missing {sorted(ids - set(rows))[:5]})")
for i, r in rows.items():
    if set(r["arms"]) != ARMS: fails.append(f"window {i}: arms {sorted(r['arms'])}")
    for s, a in r["arms"].items():
        if "error" in a: fails.append(f"window {i} {s}: error {a['error'][:60]}")
        if "summary" in a: fails.append(f"window {i} {s}: summary text in a blind row")
if len(trees) != 1 or None in trees: fails.append(f"ML tree_sha256 values {trees}")
if len(metas) != 1 or any(not c or not c.startswith("srch_abm") or v is not True for c, v in metas): fails.append(f"ML meta {metas}")
print(f"windows {len(rows)}/{len(ids)}, scored {len(scored)}, ML tree {sorted(map(str, trees))}, meta {sorted(map(str, metas))}")
print("SMOKE PASS" if not fails else "SMOKE FAIL: " + " | ".join(fails[:8]))
sys.exit(1 if fails else 0)
