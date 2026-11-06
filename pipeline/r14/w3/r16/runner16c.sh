#!/bin/bash
# R16 SEL re-rank: the 4 COMPARATOR arms on SEL 1200 under the fitted profile (LEDGER 'R16 SEL re-rank'); one runner for all members.
#   bash pipeline/r14/w3/r16/runner16c.sh "MEMBERS"        e.g. runner16c.sh "0 2"
# PREFLIGHT (no fidelity, SEL windows i < 8): Thr, RobustMPC, BOLA (--bola-fix) and Fugu mode c must equal the committed SEL comparator rows the gate uses
# (runs/sel_v2k76imod, runs/sel_v2_x1ck76: m, st) else abort; and under final_j0 at least 1 of 8 rows per arm must differ (the profile reached the arm).
# Then per member: 4 shards per comparator job, --fidelity r16/profiles/final_j<m>.json; rows pushed to branch r16-w3-sel-comps-j<m>.
set -euo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); ROOT=$(cd "$W3/../../.." && pwd); C=$W3/cand15
MEMBERS=$1
cd "$ROOT"
bash "$W3/r16/setup16.sh" > /tmp/setup16.log 2>&1; tail -3 /tmp/setup16.log; grep -q SETUP16_OK /tmp/setup16.log || { echo "SETUP FAILED (see /tmp/setup16.log)"; exit 1; }
# Fugu needs Puffer's released TTP models (gitignored, vendored by pipeline/r14/vendor14.py): official GCS tarball, sha256 = manifest14, then verify
python3 -I "$W3/r16/puffer_models16.py" /home/user/fc-abr-fable | tail -1 | grep -q PUFFER_MODELS_OK || { echo "SETUP FAILED (puffer models)"; exit 1; }   # official GCS tarball + members, sha256 = manifest14
(cd /home/user/fc-abr-fable && { python3 -c "import sys;sys.path.insert(0,'pipeline/r14');import released14 as R;R.check_build()" 2>/dev/null || nice python3 pipeline/r14/released14.py build > /tmp/adapter_build.log 2>&1; } && python3 -c "import sys;sys.path.insert(0,'pipeline/r14');import released14 as R;R.check_build();print('ADAPTER_OK')") | grep -q ADAPTER_OK || { tail -5 /tmp/adapter_build.log; echo "SETUP FAILED (puffer adapter build)"; exit 1; }   # released Fugu/RobustMPC adapter (cmake, from the vendored sources)
NPZ=/home/user/sel_windows.npz
[ -f $NPZ ] || { git fetch -q origin r14-w3-data2 && git show FETCH_HEAD:sel_windows.npz > $NPZ; }
[ "$(sha256sum $NPZ | cut -c1-16)" = adbffa00cd9f9e8a ] || { echo "SEL npz sha mismatch"; exit 1; }
export R15_SELNPZ=$NPZ
cd "$C"
MR=$W3/progF/lc/models/r150
COMMON="--plan-k 76 --fc-dir $MR --rq-map $MR/rq_map.json"
python3 -c "
import json,os;d=json.load(open('lists/sel.json'));d['windows']=[w for w in d['windows'] if w['i']<8];os.makedirs('/tmp/pfc',exist_ok=True);json.dump(d,open('/tmp/pfc/sel.json','w'))"
comps() {  # comps LIST OUT [--fidelity F] [--shard K/N]
  local L=$1 O=$2; shift 2
  python3 -I run_screen2.py --list $L --variants comparators_thr_rmpc.json --out $O $COMMON "$@"
  python3 -I run_screen2.py --list $L --variants comparators_bola.json --bola-fix --out $O $COMMON "$@"
  python3 -I $W3/r16/run_fugu_c.py --list $L --variants $W3/r16/comparators_fugu.json --out $O $COMMON "$@"
}
rm -rf runs/m/_r16c_pf0 runs/m/_r16c_pf1
mkdir -p /tmp/pfc/prof
until (cd "$ROOT" && git fetch -q origin +claude/r14-w3:refs/r16/src && git show refs/r16/src:pipeline/r14/w3/r16/profiles/final_j0.json > /tmp/pfc/prof/final_j0.json 2>/dev/null); do sleep 30; done
comps /tmp/pfc/sel.json _r16c_pf0 > /tmp/pfc/log0 2>&1 || { tail -8 /tmp/pfc/log0; echo "PREFLIGHT ABORT (run)"; exit 1; }
comps /tmp/pfc/sel.json _r16c_pf1 --fidelity /tmp/pfc/prof/final_j0.json > /tmp/pfc/log1 2>&1 || { tail -8 /tmp/pfc/log1; echo "PREFLIGHT ABORT (run)"; exit 1; }
python3 -c "
import json,glob
def rows(pat):
    out={}
    for g in glob.glob(pat):
        if g.endswith('manifest.json'): continue
        for l in open(g):
            r=json.loads(l); out[r['i']]=r
    return out
REF={'dashjs_throughput':'runs/sel_v2k76imod/dashjs_throughput.s*','dashjs_bola':'runs/sel_v2k76imod/dashjs_bola.s*',
     'released_robustmpc':'runs/sel_v2k76imod/released_robustmpc.s*','released_fugu':'runs/sel_v2_x1ck76/released_fugu.s*'}
ok=True
for a,p in REF.items():
    ref=rows(p); r0=rows(f'runs/m/_r16c_pf0/{a}.s*'); r1=rows(f'runs/m/_r16c_pf1/{a}.s*')
    same=sum((r0[i]['m'],r0[i]['st'])==(ref[i]['m'],ref[i]['st']) for i in r0); diff=sum(r1[i]['m']!=r0[i]['m'] for i in r1)
    print('PREFLIGHT',a,len(r0),'rows',same,'identical (no profile);',diff,'differ under final_j0')
    ok &= len(r0)==8 and same==8 and len(r1)==8 and diff>=1
assert ok, 'PREFLIGHT ABORT'
"
rm -rf runs/m/_r16c_pf0 runs/m/_r16c_pf1
for J in $MEMBERS; do
  OUT=r16sel_comps_j$J
  PF=/tmp/pfc/prof/final_j$J.json
  until (cd "$ROOT" && git fetch -q origin +claude/r14-w3:refs/r16/src && git show refs/r16/src:pipeline/r14/w3/r16/profiles/final_j$J.json > $PF 2>/dev/null); do sleep 30; done
  echo "PROFILE final_j$J $(sha256sum $PF | cut -c1-16)"
  for k in 0 1 2 3; do
    ( comps lists/sel.json $OUT --fidelity $PF --shard $k/4 > /tmp/${OUT}_$k.log 2>&1 ) &
  done
  wait
  for k in 0 1 2 3; do [ "$(grep -c '^DONE' /tmp/${OUT}_$k.log)" -ge 3 ] || { tail -5 /tmp/${OUT}_$k.log; echo "SHARD FAILED $k"; exit 1; }; done
  cd "$ROOT"
  B=r16-w3-sel-comps-j$J
  git checkout -q -B $B
  git add -f pipeline/r14/w3/cand15/runs/m/$OUT
  git commit -q -m "R16 SEL re-rank rows: comparators member $J (final_j$J)" || true
  for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
  git log --oneline -1
  cd "$C"
done
echo R16_RUNNER_DONE comps $MEMBERS
