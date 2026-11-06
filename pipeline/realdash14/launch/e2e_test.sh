#!/bin/bash
# End-to-end test of the R14 dash.js launch kit on BURNED data (RP13 week only; never rp9, never a test week). ~45-60 min on 4 CPUs.
#   bash pipeline/realdash14/launch/e2e_test.sh [WORKDIR]
# Works in a throwaway SPARSE clone (sparse_paths.txt) of the committed HEAD whose origin is a local bare repo (nothing is pushed to GitHub). Machine 0, a
# 260-window scratch draw built with main's draw14 (list_record, arm_order / arm_order6; machine 0 owns positions 0-4 and 250-254, replicate positions 0-4) on the burned RP13 week via enrich14 (id map), segment length 3 (RD14_SEG_LEN, test only), 2 lanes.
# Steps: selfcheck+stamp, keeper (seg 0, seg 1), SIGKILL of the play14 PID once segment 1 has its first row, keeper resume,
# idempotent rerun after wiping the local rows (restore from the branch), merge_score, analysis14 --selftest and on the scratch rows.
# Needs: mahimahi, Chrome for Testing, RD14_MEDIA (default /home/user/r14official), the built Puffer shim in $SHIM_FROM.
set -u
export PYTHONDONTWRITEBYTECODE=1
SRC=$(cd "$(dirname "$0")/../../.." && pwd)
T=${1:-/tmp/rd14_e2e}
SHIM_FROM=${SHIM_FROM:-/home/user/fc-abr-ml}
export RD14_MEDIA=${RD14_MEDIA:-/home/user/r14official}
fail() { echo "E2E FAIL: $*"; exit 1; }
ok() { echo "E2E PASS: $*"; }
rm -rf "$T"; mkdir -p "$T"
HEADSHA=$(git -C "$SRC" rev-parse HEAD)
git clone -q --bare --local "$SRC" "$T/origin.git" || fail "bare clone"
git clone -q --no-checkout "$T/origin.git" "$T/repo" || fail clone
git -C "$T/repo" sparse-checkout set --no-cone --stdin < "$SRC/pipeline/realdash14/launch/sparse_paths.txt" || fail sparse
git -C "$T/repo" checkout -q --detach "$HEADSHA" || fail "checkout of the committed HEAD"
for d in third_party/puffer_shim/build third_party/puffer-models third_party/npm; do
  [ -e "$SHIM_FROM/$d" ] && mkdir -p "$T/repo/$(dirname $d)" && cp -rn "$SHIM_FROM/$d" "$T/repo/$(dirname $d)/"
done
cd "$T/repo" || fail cd
FROZEN=$(git rev-parse HEAD)
. pipeline/realdash14/ml_env.sh                    # RD14_ML=fcabr + explicit config (no fallback); the scratch clone gets its OWN fcabr manifest below (as the real freeze will)
sh pipeline/realdash14/fcabr_setup.sh > "$T/fcabr_setup.log" 2>&1 || { tail -n 5 "$T/fcabr_setup.log"; fail "fcabr weights"; }
python3 -I pipeline/r14/fcabr/tools/freeze.py "$(basename "$RD14_FCABR_CONFIG" .json)" --check > "$T/fcabr_freeze.log" 2>&1 && grep -q "FROZEN OK" "$T/fcabr_freeze.log" || { tail -n 3 "$T/fcabr_freeze.log"; fail "fcabr frozen manifest (committed by W6) does not verify"; }
ok "fcabr committed frozen manifest verifies (the deciders refuse to start otherwise)"
python3 - "$T" "$FROZEN" <<'EOF' || fail "scratch files"
import json, sys
sys.path.insert(0, "pipeline/r14/w4")
import draw14 as D                                   # main's draw14: list record, arm orders (5 and 6 arms) exactly as the real draw writes them
T, fz = sys.argv[1:]
N, REP, SEED = 260, 50, 14                            # scratch draw: ids 0..259 = enriched sample, 260..309 = replicate block (25 slow + 25 normal)
lst = D.list_record(N, "rp13", replicate=REP)
json.dump(lst, open(f"{T}/list.json", "w"))
own = [i for i in range(N) if (i // 5) % 50 == 0]      # machine 0: positions 0-4 and 250-254
rep = [{"p": p, "window": N + p, "arm_order6": D.arm_order6(SEED, N + p), "arm_order": D.arm_order(SEED, N + p)} for p in range(REP) if (p // 5) % 50 == 0]
segs = [own[k:k + 3] for k in range(0, len(own), 3)]
json.dump({"machine": 0, "week": "rp13", "N": N, "segments": [[{"i": i, "arm_order": D.arm_order(SEED, i), "arm_order6": D.arm_order6(SEED, i)} for i in sg] for sg in segs],
           "replicate": rep}, open(f"{T}/m00.json", "w"))
json.dump({"commit": fz, "note": "scratch freeze for the e2e test"}, open(f"{T}/freeze.json", "w"))
EOF
echo "== 0b. selection stage on the burned RP13 week (enrich14 -> hashed sel14 npz + manifest; windows by list id)"
( cd abr_v2 && python3 ../realdash14/enrich14.py --source-npz ../datasets/puffer/windows6_rp13.npz --week rp13 --n 260 --seed 14 --replicate-each 25 --out "$T/sel14_rp13" ) > "$T/enrich.log" 2>&1 || { tail -n 5 "$T/enrich.log"; fail "enrich14"; }
tail -n 1 "$T/enrich.log"; export RD14_WINDOWS_NPZ="$T/sel14_rp13"; MF="--machine-file $T/m00.json"
export RD14_BLIND=1      # final-run mode: workers push rows + hashed logs only, merge_score scores centrally
export RD14_MIN_FREE_GB=1 RD14_SEG_LEN=3 RD14_STAMP="$T/stamp" RD14_KEEPER_LOG="$T/keeper.log" RD14_LANES=2 RD14_MAXTRY=3
export PYTHONPATH="$T/repo/abr_v2/src:$T/repo/pipeline:$T/repo/pipeline/r14"
GATE="python3 pipeline/realdash14/launch/gate14.py"

echo "== 0. dry run, and the gates refuse without a stamp"
$GATE run --list "$T/list.json" --freeze "$T/freeze.json" --machine 0 --segment 0 $MF --dry-run | tail -n 4
$GATE run --list "$T/list.json" --freeze "$T/freeze.json" --machine 0 --segment 0 $MF > "$T/refuse.log" 2>&1; rc=$?
[ $rc -eq 2 ] && grep -q "stamp" "$T/refuse.log" && ok "no stamp -> gate refuses (rc 2)" || fail "gate did not refuse without a stamp (rc $rc)"
echo '{"commit": "0000000000000000"}' > "$T/badfreeze.json"
$GATE run --list "$T/list.json" --freeze "$T/badfreeze.json" --machine 0 --segment 0 $MF > "$T/refuse2.log" 2>&1; [ $? -eq 2 ] && ok "wrong frozen commit -> refuses" || fail "wrong freeze not refused"

echo "== 1. selfcheck (all 5 arms) + stamp"
( cd abr_v2 && python3 ../realdash14/harness14.py selfcheck ) > "$T/selfcheck.log" 2>&1 || { tail -n 20 "$T/selfcheck.log"; fail selfcheck; }
tail -n 2 "$T/selfcheck.log"; $GATE stamp || fail stamp
ok "selfcheck + stamp"

echo "== 2. keeper: segment 0, then segment 1 with a SIGKILL of play14 after its first row"
setsid nohup sh pipeline/realdash14/launch/keeper14.sh run 0 "$T/list.json" "$T/freeze.json" "$T/m00.json" > "$T/keeper.out" 2>&1 < /dev/null &
KP=$!
R1="$T/repo/realdash14/runs/r14/m00_s1.jsonl"; killed=0
for _ in $(seq 1 1200); do                       # up to 100 min
  sleep 5
  if [ $killed -eq 0 ] && [ -s "$R1" ] && [ -f /tmp/rd14_play.pid ]; then
    PP=$(cat /tmp/rd14_play.pid); echo "CRASH: SIGKILL play14 pid $PP with $(wc -l < "$R1") row(s) of segment 1"; kill -9 "$PP" && killed=1
  fi
  grep -qE 'KEEPER .* (DONE|FATAL)' "$T/keeper.log" 2>/dev/null && break
done
cat "$T/keeper.log" | tail -n 40
[ $killed -eq 1 ] && ok "play14 killed by PID mid-segment-1" || fail "never reached the crash point"
grep -q "KEEPER .* DONE" "$T/keeper.log" || fail "keeper did not finish: $(tail -n 1 "$T/keeper.log")"
grep -q "retrying" "$T/keeper.log" && ok "keeper retried after the crash" || fail "no retry line"
ok "keeper finished both segments"

echo "== 3. results on the machine branch (origin/claude/r14-m0)"
git fetch -q origin claude/r14-m0 || fail "branch not pushed"
for s in 0 1; do git show FETCH_HEAD:realdash14/runs/r14/m00_s$s.status.json | python3 -c "import json,sys; d=json.load(sys.stdin); print({k:d[k] for k in ('segment','windows_expected','windows_played','windows_scored','failed_arms','scored_without_o46')}); assert d['windows_played']==d['windows_expected']==3" || fail "status of segment $s"; done
ok "both segments pushed, 3/3 windows played each (blind)"
for s in 0 1; do git show FETCH_HEAD:realdash14/runs/r14/m00_s$s.scored.jsonl > /dev/null 2>&1 && fail "blind run pushed a scored file (segment $s)"; git show FETCH_HEAD:realdash14/runs/r14/m00_s$s.jsonl | grep -q '"summary"' && fail "blind rows carry a summary (segment $s)"; git show FETCH_HEAD:realdash14/runs/r14/m00_s$s.jsonl | grep -q row_sha256 || fail "rows lack row_sha256"; done
ok "blind push is metric-free: no scored file, no summary, row_sha256 present"
git show FETCH_HEAD:realdash14/runs/r14/m00_sr.status.json | python3 -c "import json,sys; d=json.load(sys.stdin); print({k:d[k] for k in ('segment','windows_expected','windows_played','failed_arms')}); assert d['windows_played']==d['windows_expected']==5" || fail "replicate segment status"
git show FETCH_HEAD:realdash14/runs/r14/m00_sr.jsonl | python3 -c "
import json,sys
rows=[json.loads(l) for l in sys.stdin if l.strip()]
assert len(rows)==5 and all(set(r['arms'])=={'dashjs_throughput','dashjs_bola','robustmpc','fugu','ml'} for r in rows), [sorted(r['arms']) for r in rows][:2]" || fail "replicate rows: 5 windows x 5 arms"
git show FETCH_HEAD:realdash14/runs/r14/m00_s0.jsonl | python3 -c "
import json,sys
rows=[json.loads(l) for l in sys.stdin if l.strip()]
assert rows and all('dashjs_dynamic' not in r['arms'] and len(r['arms'])==5 for r in rows)" || fail "main windows are not the 5 registered arms"
git show FETCH_HEAD:realdash14/runs/r14/m00_sr.jsonl.logs.jsonl.gz | python3 -c "
import gzip,json,sys
w=json.loads(gzip.decompress(sys.stdin.buffer.read()).splitlines()[0]); m=json.loads(w['logs']['ml']['extra']['meta']['settings'])
assert m['buffer']['fastSwitchEnabled'] is False, m['buffer']" || fail "replicate ran with fastSwitch on"
ok "replicate segment: 5 windows x 5 arms, fastSwitchEnabled=false; main windows 5 arms (dashjs_dynamic dropped by the owner)"

echo "== 4. idempotence: wipe local rows, rerun the gate (restore from branch, nothing replayed)"
rm -rf realdash14/runs/r14
for s in 0 1; do $GATE run --list "$T/list.json" --freeze "$T/freeze.json" --machine 0 --segment $s $MF 2>&1 | grep -E "restored|not played again|pushed" ; [ ${PIPESTATUS[0]} -eq 0 ] || fail "rerun segment $s"; done
ok "restore + no replay"

echo "== 5. merge_score (blind: central scoring from hashed logs; N check) + analysis14"
python3 pipeline/realdash14/launch/merge_score.py --from-logs --list "$T/list.json" --machines 0-0 --out "$T/rows_n.jsonl" > /dev/null 2>&1 && fail "merge_score accepted 6 windows against a frozen N of 260" || ok "merge_score refuses N != frozen N"
python3 pipeline/realdash14/launch/merge_score.py --from-logs --allow-incomplete --list "$T/list.json" --machines 0-0 --out "$T/rows.jsonl" --replicate-out "$T/rep_rows.jsonl" --report "$T/report.json" || fail merge_score
[ "$(wc -l < "$T/rep_rows.jsonl")" -eq 5 ] && ok "merge_score keeps the replicate apart (5 rows, not in the primary rows)" || fail "replicate rows"
cp pipeline/r14/w4/analysis14.py "$T/analysis14.py"       # main's analysis14 (synced into the repo); the registered family must have exactly 10 primaries
PYTHONPATH="$T" python3 -c "import analysis14 as A; assert len(A.default_tests()) == 10, len(A.default_tests())" || fail "analysis14 has not 10 primary tests"
python3 "$T/analysis14.py" --selftest > "$T/selftest.json" 2>&1 && ok "analysis14 --selftest" || { tail -n 5 "$T/selftest.json"; fail "analysis14 selftest"; }
python3 "$T/analysis14.py" "$T/rows.jsonl" --allow-incomplete --B 1000 --out "$T/result.json" --md "$T/result.md" > "$T/analysis.log" 2>&1 && ok "analysis14 on the scratch rows (6 windows, allow_incomplete)" || { tail -n 8 "$T/analysis.log"; fail "analysis14 run"; }
echo "E2E ALL PASS (artifacts in $T)"
