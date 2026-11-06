#!/bin/sh
# R17 confirmation (one look, never-read data, BLIND, interleaved: per-window seeded arm order, order seed 17), slice K of N of a tier.
#   Tier S: winner + ThroughputRule.   Tier G: winner + ThroughputRule + BOLA + RobustMPC + Fugu.
#   R17_WINNER=<frozen winner config name> RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r17_confirm_run.sh S|G K N TIERDIR
# TIERDIR = the repo-relative directory holding W3's draw17 outputs tier<T>.json + tier<T>_windows.npz (converted to selwin format by r17_tier_convert.py, hash-verified by play14). Pushes claude/r17-conf<TIER>-K. The winner is the ML slot (ml).
set -u
TIER=${1:?S or G}; K=${2:?slice}; N=${3:?slices}; TIERDIR=${4:?repo-relative directory of draw17 outputs (tier<T>.json + tier<T>_windows.npz)}
[ -n "${R17_WINNER:-}" ] || { echo "R17_CONFIRM_FAILED: set R17_WINNER=<winner config name>"; exit 1; }
case "$TIER" in S) ARMS=ml,dashjs_throughput;; G) ARMS=ml,dashjs_throughput,dashjs_bola,robustmpc,fugu;; *) echo "tier must be S or G"; exit 1;; esac
export PYTHONDONTWRITEBYTECODE=1 RD14_ML=fcabr RD14_BLIND=1 RD14_MEDIA=${RD14_MEDIA:-/home/user/r14media} RD14_FCABR_CONFIG=$R17_WINNER
cd "$(dirname "$0")/../.."
REPO=$PWD
python3 -I realdash14/sealed_guard.py || exit 1
sh pipeline/realdash14/materialize_r17.sh "$TIERDIR/tier$TIER.json" "$TIERDIR/tier${TIER}_windows.npz" || exit 1       # only the pinned inputs and the NAMED tier files are extracted (K2)
export RD17_DATA=${RD17_DATA:-/home/user/r17data}
python3 -I realdash14/r17_tier_convert.py --tier-dir "$RD17_DATA" --tier $TIER --out-prefix "$RD17_DATA/r17tier$TIER" || exit 1          # draw17 format -> selwin format (C2)
PREFIX=$RD17_DATA/r17tier$TIER
python3 -I -c "import sys; sys.path.insert(0,'pipeline/r14/fcabr'); from fcabr.frozen import verify; from fcabr.variants import named; n=sys.argv[1]; r=named.resolve(n); b=n if r is None else r[0].load_variant(r[1]).base; bad=verify(b); print('FROZEN OK' if not bad else 'FROZEN MISMATCH %s' % bad[:3], n, named.tree_sha256(n))" "$R17_WINNER" | tee /tmp/r17_confirm_check.txt | grep -q "FROZEN OK" || { echo "R17_CONFIRM_FAILED: winner base does not verify"; exit 1; }
cd "$REPO/abr_v2"; export PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
python3 ../realdash14/play14.py --week conf$TIER --windows "${PREFIX}_ids.json" --windows-npz "$PREFIX" --slice $K/$N --lanes 4 --play-s 100 --arms $ARMS --order-seed 17 --order-hash17 --id-offset 0 \
  --tag r17conf${TIER}_$K --outdir ../realdash14/runs/r17conf --push-branch claude/r17-conf$TIER-$K > /tmp/r17conf${TIER}_$K.log 2>&1 && echo "R17_CONFIRM_DONE $TIER $K" || echo "R17_CONFIRM_FAILED $TIER $K (rerun the same line; it resumes)"
