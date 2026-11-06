#!/bin/bash
# R17 §5 simulator CONF runner (R17_PREREG §5/G8): the frozen winner (an fcabr variant) on the confirmation list conf17 = Tier S U Tier G
# (r17/make_conf17.py from the seed-17 draw), per fidelity profile member.  Derived from r16/runner16f.sh (unchanged setup, sparse fcabr
# worktree at FCABR_COMMIT, the same fail-safe preflight on SEL i < 8 against the committed R15 SEL rows); then the window npz is switched
# to conf17 (branch r17-w3-conf17data, sha-checked against cand15/lists/conf17_windows.sha256) and rows go to branch r17-w3-conf-<cell>-<p>.
#   bash pipeline/r14/w3/r17/runner17c.sh CELL CONFIG FCABR_COMMIT "PROFILES"      PROFILES e.g. "final_j0 final_j2 none_j0"
# G13: rows only; nothing is scored or read here.
set -euo pipefail
W3=$(cd "$(dirname "$0")/.." && pwd); ROOT=$(cd "$W3/../../.." && pwd); C=$W3/cand15
CELL=$1; CONFIG=$2; FC=$3; PROFS=$4
bash "$W3/r16/setup16.sh" > /tmp/setup16.log 2>&1; tail -2 /tmp/setup16.log; grep -q SETUP16_OK /tmp/setup16.log || { echo "SETUP FAILED"; exit 1; }
cd "$ROOT"
git fetch -q origin "$FC" 2>/dev/null || git fetch -q origin
if [ ! -d /home/user/fc-abr-cell/pipeline/r14/fcabr ]; then        # sparse: only the fcabr package (the full tree at $FC is ~4.3 GB)
  rm -rf /home/user/fc-abr-cell; git worktree prune
  git worktree add -q --no-checkout --detach /home/user/fc-abr-cell "$FC"
  git -C /home/user/fc-abr-cell sparse-checkout set --cone pipeline/r14/fcabr
  git -C /home/user/fc-abr-cell checkout -q
fi
[ -f /home/user/fc-abr-cell/pipeline/r14/fcabr/fcabr/variants/browser_risk.py ] || { echo "SETUP FAILED (fcabr worktree)"; exit 1; }
export FCABR_PATH=/home/user/fc-abr-cell/pipeline/r14/fcabr
NPZ=/home/user/sel_windows.npz
[ -f $NPZ ] || { git fetch -q origin r14-w3-data2 && git show FETCH_HEAD:sel_windows.npz > $NPZ; }
[ "$(sha256sum $NPZ | cut -c1-16)" = adbffa00cd9f9e8a ] || { echo "SEL npz sha mismatch"; exit 1; }
export R15_SELNPZ=$NPZ
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
mkdir -p /tmp/pf8 && python3 -c "import json;d=json.load(open('$C/lists/sel.json'));d['windows']=[w for w in d['windows'] if w['i']<8];json.dump(d,open('$C/lists/_pf8.json','w'))"
cp "$C/lists/sel_windows.sha256" "$C/lists/_pf8_windows.sha256"
echo '{"common": {}, "arms": {}}' > /tmp/pf8/none.json
echo '{"common": {"stall_floor_s": 0.111, "start_delay_s": 0.3735}, "arms": {"ml": {"gap_s": 0.033}}}' > /tmp/pf8/probe.json
cd "$W3"
# pf PROFILE TAG EXPECT: 8 SEL rows (i<8) of the plain R15 config under PROFILE vs the committed R15 SEL rows.
#   EXPECT=same: 8/8 identical (empty profile = unchanged sim);  EXPECT=diff: >= 1 of 8 differ (the patch reached the session process).
pf() {
  rm -rf /tmp/pf8/rows_$2
  python3 -I r16/run_fcabr_fid.py --fidelity "$1" screen --w3 "$ROOT" --list _pf8 --config $BASE --out /tmp/pf8/rows_$2 > /tmp/pf8/log_$2 2>&1
  python3 -c "
import json,glob
ref={json.loads(l)['i']:json.loads(l) for g in glob.glob('$C/runs/m/sel_s2d_r150k76/*tbk0.000126.s*of4.jsonl') for l in open(g)}
n=bad=0; hs=set()
for f in glob.glob('/tmp/pf8/rows_$2/*.jsonl'):
    hs.add(json.load(open(f+'.manifest.json'))['identity']['params'].get('fidelity_sha256'))
    for l in open(f):
        r=json.loads(l); q=ref[r['i']]; n+=1; bad+=(r['m'],r['st'],r['alt'])!=(q['m'],q['st'],q['alt'])
print('PREFLIGHT $2',n,'rows',bad,'differ, manifest profile sha',[h and h[:16] for h in hs])
assert n==8, 'PREFLIGHT ABORT: rows'
assert len(hs)==1 and None not in hs, 'PREFLIGHT ABORT: profile hash not in manifest'
assert ('$3'=='same' and bad==0) or ('$3'=='diff' and bad>=1), 'PREFLIGHT ABORT: $2 expected $3 (patch did not reach the session process?)'"
}
pf /tmp/pf8/none.json none same
pf /tmp/pf8/probe.json probe diff
CNPZ=/home/user/conf17_windows.npz
[ -f $CNPZ ] || { cd "$ROOT" && git fetch -q origin r17-w3-conf17data && git show FETCH_HEAD:conf17_windows.npz > $CNPZ; cd "$W3"; }
[ "$(sha256sum $CNPZ | cut -d" " -f1)" = "$(cut -d" " -f1 $C/lists/conf17_windows.sha256)" ] || { echo "conf17 npz sha mismatch"; exit 1; }
export R15_SELNPZ=$CNPZ
for P in $PROFS; do
  PF=/tmp/$P.json
  until (cd "$ROOT" && git fetch -q origin +claude/r14-w3:refs/r16/src && git show refs/r16/src:pipeline/r14/w3/r16/profiles/$P.json > $PF 2>/dev/null); do sleep 30; done
  echo "PROFILE $P $(sha256sum $PF | cut -c1-16)"
  python3 -c "import json,sys;d=json.load(open('$PF'));sys.exit(0 if d.get('common') or d.get('arms',{}).get('ml') else 1)" && pf $PF $P diff
  OUT=$C/runs/m/r17conf_${CELL}_$P
  for k in 0 1 2 3; do
    nice python3 -I r16/run_fcabr_fid.py --fidelity $PF screen --w3 "$ROOT" --list conf17 --config $CONFIG --shard $k/4 --out $OUT > /tmp/${CELL}_${P}_$k.log 2>&1 &
  done
  wait
  cd "$ROOT"
  B=r17-w3-conf-${CELL}-$P
  git checkout -q -B $B
  git add -f pipeline/r14/w3/cand15/runs/m/r17conf_${CELL}_$P
  git commit -q -m "R17 sim CONF rows: $CELL ($CONFIG @ fcabr $FC) profile $P" || true
  for i in 1 2 3 4; do git push -q -u origin $B && break; sleep $((2**i)); done
  git log --oneline -1
  cd "$W3"
done
echo R17_RUNNER_DONE $CELL
