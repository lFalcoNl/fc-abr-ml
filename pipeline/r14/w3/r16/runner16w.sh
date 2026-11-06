#!/bin/bash
# R16 sim TWIN rows for W1's browser screen (coordinator 14:36Z): one ARM on the twin lists under the 'none' and fitted 'final' profiles,
# 5 timing-jitter members each (profiles none_j0..4, final_j0..4), so W1 can compute each candidate's browser rho = r_ml / r_thr.
#   bash pipeline/r14/w3/r16/runner16w.sh ARM          ARM = comps | an fcabr kit config name (claude/r16-browser-kit d8a4cde7)
# Lists: w1scr (218 W1 primary windows; npz on branch r16-w3-w1scrdata) and calib_slow (200 calib300 slow windows; npz on r16-w3-calibdata).
# PREFLIGHT (w1scr windows i < first 8): fcabr arms: W3 run_screen2 R15 (c01) == fcabr kit base config under no profile (m, st), and the ARM under a
# non-empty probe profile differs from the ARM under 'none' on >= 1 of 8 rows; comps: probe differs on >= 1 of 8 rows per comparator. Else abort.
# Rows -> cand15/runs/m/r16twin_<list>_<tag>_<profile>, pushed to branch r16-w3-twin-<tag>.
set -euo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); ROOT=$(cd "$W3/../../.." && pwd); C=$W3/cand15
ARM=$1; LISTS=${2:-"w1scr calib_slow"}     # optional 2nd arg: lists (w1scr calib_slow dev4)
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
KIT=d8a4cde7
if [ "$ARM" = comps ]; then TAG=comps; elif [ "$ARM" = "$BASE" ]; then TAG=R15; else TAG=${ARM#${BASE}_}; fi
cd "$ROOT"
bash "$W3/r16/setup16.sh" > /tmp/setup16.log 2>&1; tail -2 /tmp/setup16.log; grep -q SETUP16_OK /tmp/setup16.log || { echo "SETUP FAILED (see /tmp/setup16.log)"; exit 1; }
declare -A NPZ=([w1scr]=/home/user/w1scr_windows.npz [calib_slow]=/home/user/calib300_windows.npz [dev4]=/home/user/dev4_windows.npz)
declare -A BR=([w1scr]=r16-w3-w1scrdata [calib_slow]=r16-w3-calibdata [dev4]=r16-w3-dev4data)
declare -A FN=([w1scr]=w1scr_windows.npz [calib_slow]=calib300_windows.npz [dev4]=dev4_windows.npz)
declare -A SHA=([w1scr]=13fdb31dc39d7112 [calib_slow]=3373666176edb35d [dev4]=1080344584f14ed9)
for L in w1scr $LISTS; do
  [ -f ${NPZ[$L]} ] || { git fetch -q origin ${BR[$L]} && git show FETCH_HEAD:${FN[$L]} > ${NPZ[$L]}; }
  [ "$(sha256sum ${NPZ[$L]} | cut -c1-16)" = ${SHA[$L]} ] || { echo "$L npz sha mismatch"; exit 1; }
done
MR=$W3/progF/lc/models/r150
COMMON="--plan-k 76 --fc-dir $MR --rq-map $MR/rq_map.json"
if [ "$ARM" = comps ]; then
  python3 -I "$W3/r16/puffer_models16.py" /home/user/fc-abr-fable | tail -1 | grep -q PUFFER_MODELS_OK || { echo "SETUP FAILED (puffer models)"; exit 1; }   # official GCS tarball + members, sha256 = manifest14
  (cd /home/user/fc-abr-fable && { python3 -c "import sys;sys.path.insert(0,'pipeline/r14');import released14 as R;R.check_build()" 2>/dev/null || nice python3 pipeline/r14/released14.py build > /tmp/adapter_build.log 2>&1; } && python3 -c "import sys;sys.path.insert(0,'pipeline/r14');import released14 as R;R.check_build();print('ADAPTER_OK')") | grep -q ADAPTER_OK || { tail -5 /tmp/adapter_build.log; echo "SETUP FAILED (puffer adapter build)"; exit 1; }   # released Fugu/RobustMPC adapter (cmake, from the vendored sources)
else
  if [ ! -d /home/user/fc-abr-kit/pipeline/r14/fcabr ]; then
    git fetch -q origin claude/r16-browser-kit
    rm -rf /home/user/fc-abr-kit; git worktree prune
    git worktree add -q --no-checkout --detach /home/user/fc-abr-kit $KIT
    git -C /home/user/fc-abr-kit sparse-checkout set --cone pipeline/r14/fcabr
    git -C /home/user/fc-abr-kit checkout -q
  fi
  export FCABR_PATH=/home/user/fc-abr-kit/pipeline/r14/fcabr
  [ -f $FCABR_PATH/fcabr/variants/named.py ] || { echo "SETUP FAILED (kit worktree)"; exit 1; }
fi
run_arm() {  # run_arm LIST OUT PROFILE [--shard K/N]     (cwd = $W3)
  local L=$1 O=$2 P=$3; shift 3
  export R15_SELNPZ=${NPZ[${L#_pf_}]}
  if [ "$ARM" = comps ]; then
    (cd $C && python3 -I run_screen2.py --list lists/$L.json --variants comparators_thr_rmpc.json --out $O $COMMON --fidelity $P "$@" &&
              python3 -I run_screen2.py --list lists/$L.json --variants comparators_bola.json --bola-fix --out $O $COMMON --fidelity $P "$@" &&
              python3 -I $W3/r16/run_fugu_c.py --list lists/$L.json --variants $W3/r16/comparators_fugu.json --out $O $COMMON --fidelity $P "$@")
  else
    python3 -I r16/run_fcabr_fid.py --fidelity $P screen --w3 "$ROOT" --list $L --config $ARM --out $C/runs/m/$O "$@"
  fi
}
cd "$W3"
PR=$W3/r16/profiles
echo '{"common": {"stall_floor_s": 0.111, "start_delay_s": 0.3735}, "arms": {"ml": {"gap_s": 0.033}, "dashjs_throughput": {"gap_s": 0.05}, "dashjs_bola": {"gap_s": 0.05}, "released_robustmpc": {"gap_s": 0.05}, "released_fugu": {"gap_s": 0.05}}}' > /tmp/probe16.json
python3 -c "
import json;d=json.load(open('$C/lists/w1scr.json'));d['windows']=d['windows'][:8];json.dump(d,open('$C/lists/_pf_w1scr.json','w'))"
cp $C/lists/w1scr_windows.sha256 $C/lists/_pf_w1scr_windows.sha256
rm -rf $C/runs/m/_pfw_*
run_arm _pf_w1scr _pfw_none $PR/none_j0.json > /tmp/pfw_none.log 2>&1 || { tail -8 /tmp/pfw_none.log; echo "PREFLIGHT ABORT (run)"; exit 1; }
run_arm _pf_w1scr _pfw_probe /tmp/probe16.json > /tmp/pfw_probe.log 2>&1 || { tail -8 /tmp/pfw_probe.log; echo "PREFLIGHT ABORT (run)"; exit 1; }
if [ "$ARM" != comps ]; then
  (cd $C && R15_SELNPZ=${NPZ[w1scr]} python3 -I run_screen2.py --list lists/_pf_w1scr.json --variants variants16_cells/c01_R15_n3cb3.json --out _pfw_w3r15 $COMMON) > /tmp/pfw_w3.log 2>&1 || { tail -8 /tmp/pfw_w3.log; echo "PREFLIGHT ABORT (run)"; exit 1; }
  if [ "$ARM" != "$BASE" ]; then
    (ARM=$BASE; run_arm _pf_w1scr _pfw_base $PR/none_j0.json) > /tmp/pfw_base.log 2>&1 || { tail -8 /tmp/pfw_base.log; echo "PREFLIGHT ABORT (run)"; exit 1; }
  fi
fi
python3 -c "
import json,glob
def rows(d):
    out={}
    for f in glob.glob('$C/runs/m/'+d+'/*.jsonl'):
        k=f.rsplit('/',1)[1].split('.s')[0]
        for l in open(f):
            r=json.loads(l); out.setdefault(k,{})[r['i']]=r
    return out
n,p=rows('_pfw_none'),rows('_pfw_probe')
ok=True
for k in n:
    d=sum(n[k][i]['m']!=p[k][i]['m'] for i in n[k]); print('PREFLIGHT',k,len(n[k]),'rows;',d,'differ under the probe'); ok&=len(n[k])==8 and d>=1
if '$ARM'!='comps':
    w=list(rows('_pfw_w3r15').values())[0]; b=list((rows('_pfw_base') if '$ARM'!='$BASE' else n).values())[0]
    s=sum((w[i]['m'],w[i]['st'])==(b[i]['m'],b[i]['st']) for i in w); print('PREFLIGHT W3 R15 vs fcabr kit base:',s,'of',len(w),'identical'); ok&=len(w)==8 and s==8
assert ok,'PREFLIGHT ABORT'
"
rm -rf $C/runs/m/_pfw_* $C/lists/_pf_w1scr*
OUTS=()
for L in $LISTS; do
  for P in none_j0 none_j1 none_j2 none_j3 none_j4 final_j0 final_j1 final_j2 final_j3 final_j4; do
    O=r16twin_${L}_${TAG}_$P
    for k in 0 1 2 3; do ( run_arm $L $O $PR/$P.json --shard $k/4 > /tmp/${O}_$k.log 2>&1 || echo FAIL >> /tmp/${O}_$k.log ) & done
    wait
    for k in 0 1 2 3; do grep -q FAIL /tmp/${O}_$k.log && { tail -5 /tmp/${O}_$k.log; echo "SHARD FAILED $O $k"; exit 1; }; done
    echo "DONE $O"; OUTS+=($O)
  done
done
cd "$ROOT"
B=r16-w3-twin-$TAG${2:+-$(echo $LISTS | tr " " "-")}
git checkout -q -B $B
for O in "${OUTS[@]}"; do git add -f pipeline/r14/w3/cand15/runs/m/$O; done
git commit -q -m "R16 twin rows: $ARM on w1scr + calib_slow, profiles none/final j0-4" || true
for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
git log --oneline -1
echo R16_RUNNER_DONE twin $TAG
