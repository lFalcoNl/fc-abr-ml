#!/bin/sh
# R19 browser SMOKE TEST on R18 draw windows (development data; not a gate run, no significance claims).
# Arms: ml = R19d_f15 (fix A in the page + fix C + lock mirror + ramp weights, tree 3a460e86...), ml_r15 = frozen R15 (second ML slot, no fix A), ThroughputRule, BOLA, RobustMPC, Fugu.
# All six arms of a window play interleaved in ONE play14 invocation per window (seeded order sha256("19:" + id)). R19 fixes B0/B1 are in arms.js / player.html for all arms as documented in pipeline/r19/BROWSER_SMOKE.md.
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_smoke_run.sh WINDOWS_JSON TAG [PLAY_S]
# WINDOWS_JSON: list of draw18 window ids (list ids 0..3999). No rows are pushed (no --push-branch): rows stay in realdash14/runs/r19smoke/.
set -u
LIST=${1:?json list of draw18 window ids}; TAG=${2:?tag}; PLAYS=${3:-60}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
R19=r19d_f15
TREE_BASE=b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1
TREE_R19_PREFIX=3a460e86                                   # DECISIONS 2026-11-08 04:45 (UTC+2): R19d tree 3a460e86; the full hash is read from the tree and logged
export RD14_FCABR_CONFIG=$R19                              # the unlabeled ML slot (ml) serves R19d_f15
export RD14_ML_CONFIGS="{\"r15\":\"$BASE\"}"               # second ML slot (ml_r15): R15, unchanged
export RD14_FIXA_SLOTS=ml                                  # the page applies fix A to the unlabeled slot only
export RD14_B1=${RD14_B1:-1}
ARMS=${R19S_ARMS:-ml,ml_r15,dashjs_throughput,dashjs_bola,robustmpc,fugu}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || { echo "R19S_FAILED sealed_guard"; exit 1; }
# identity check: the frozen BASE of each served config must verify and the tree sha must be the registered one (R15: full sha; R19d_f15: prefix 3a460e86)
python3 -I - "$R19" "$BASE" "$TREE_BASE" "$TREE_R19_PREFIX" <<'PY' | tee /tmp/r19s_identity.txt | grep -q "IDENTITY OK" || { echo "R19S_FAILED identity"; cat /tmp/r19s_identity.txt; exit 1; }
import sys
sys.path.insert(0, "pipeline/r14/fcabr")
from fcabr.frozen import verify
from fcabr.variants import named
r19, base, tree_base, pre = sys.argv[1:5]
ok = True
for n, want in ((base, tree_base), (r19, pre)):
    r = named.resolve(n)
    b = n if r is None else r[0].load_variant(r[1]).base
    bad = verify(b)
    h = named.tree_sha256(n)
    good = not bad and h.startswith(want)
    ok &= good
    print(("OK " if good else "MISMATCH "), n, h, bad[:3])
print("IDENTITY OK" if ok else "IDENTITY FAIL")
PY
RD17_DATA=${RD17_DATA:-/home/user/r19data}; PREFIX=$RD17_DATA/draw18sel
[ -f "$PREFIX.npz" ] || { echo "R19S_FAILED missing $PREFIX.npz (build it with realdash14/r18_tier_convert.py --name draw18 from the draw18 files)"; exit 1; }
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week r18tier --windows "$LIST" --windows-npz "$PREFIX" --lanes 4 --play-s "$PLAYS" --arms "$ARMS" \
  --order-hash17 --id-offset 0 --order-hash-prefix 19: --tag "$TAG" --outdir ../realdash14/runs/r19smoke > /tmp/r19s_$TAG.log 2>&1 \
  && echo "R19S_DONE $TAG" || echo "R19S_FAILED $TAG (rerun the same line; it resumes)"
