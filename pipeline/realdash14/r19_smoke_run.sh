#!/bin/sh
# R19 browser SMOKE TEST on R18 draw windows (development data; not a gate run, no significance claims). The harness is the R18 kit, unchanged (no fix A, no B1, no B0).
# Arms: ml = R19f (tree bbf0fb9e), ml_c3 = R19m_c3 (tree 413d46dd), ThroughputRule, BOLA, RobustMPC, Fugu; optional ml_r15 (frozen R15) via R19S_ARMS.
# Only the served configs and the identity table differ from R18. All arms of a window play interleaved in ONE play14 invocation per window (seeded order sha256("19:" + id)).
#   RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_smoke_run.sh WINDOWS_JSON TAG [PLAY_S]
# No rows are pushed (no --push-branch): rows stay in realdash14/runs/r19smoke/.
set -u
LIST=${1:?json list of draw18 window ids}; TAG=${2:?tag}; PLAYS=${3:-60}
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media}
BASE=srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch
R19F=${R19F:-r19f}; R19C3=r19m_c3                              # R19F / TREE_F override: serve another variant in the ml slot (e.g. R19F=r19n, tree 4c6f982e...)
TREE_BASE=b92fedbae67c7104e1af5d9d061db5de11461ef9659fff5360b2a16de9b2adb1
TREE_F=${TREE_F:-bbf0fb9ed9545d2f4e01b65e22bea6344834f6957d3bd47419cd6a6d2c3e6278}      # pipeline/r19/freeze/r19f/IDENTITY_r19f.json
TREE_C3=413d46dde20ec7184e48bf7dc27b2a92d0a2f9506fc186a25ffef4a6ff388fc1     # pipeline/r19/freeze/r19m_c3/IDENTITY_r19m_c3.json
export RD14_FCABR_CONFIG=$R19F                              # the unlabeled ML slot (ml) serves R19f
export RD14_ML_CONFIGS="{\"c3\":\"$R19C3\",\"r15\":\"$BASE\"}"
ARMS=${R19S_ARMS:-ml,ml_c3,dashjs_throughput,dashjs_bola,robustmpc,fugu}
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || { echo "R19S_FAILED sealed_guard"; exit 1; }
# identity check: the frozen BASE of every served config must verify and the tree sha must equal the registered one (IDENTITY_r19f.json / IDENTITY_r19m_c3.json)
python3 -I - "$BASE" "$TREE_BASE" "$R19F" "$TREE_F" "$R19C3" "$TREE_C3" <<'PY' | tee /tmp/r19s_identity.txt | grep -q "IDENTITY OK" || { echo "R19S_FAILED identity"; cat /tmp/r19s_identity.txt; exit 1; }
import sys
sys.path.insert(0, "pipeline/r14/fcabr")
from fcabr.frozen import verify
from fcabr.variants import named
a = sys.argv[1:]
ok = True
for n, want in zip(a[0::2], a[1::2]):
    r = named.resolve(n)
    b = n if r is None else r[0].load_variant(r[1]).base
    bad = verify(b)
    h = named.tree_sha256(n)
    good = not bad and h == want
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
