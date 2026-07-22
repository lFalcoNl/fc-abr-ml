#!/usr/bin/env bash
# Assemble a cell-identical head-to-head scoring dir: fcabr (this smoke) vs the
# campaign's pensieve_trained + advanced_full on the SAME 4 cells (seed 8), then
# score with the authoritative scorer at mu=R_max(16) and mu=4.3. Read-only wrt
# the campaign (copies out, never writes back).
set -u
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/../../.." && pwd)
FC="$ROOT/_work/fcabr/browser"
SCORE="$FC/_score"
rm -rf "$SCORE"; mkdir -p "$SCORE"

PROFILES="office_wifi_easy stable_wifi_easy lte_5g_handover starlink_obstruction_cluster"
CAMP="$ROOT/_work/scopus/campaign/results"
ADVF="$ROOT/_work/scopus/improve/retrain_eval/_smoke"

# fcabr (this smoke)
cp "$FC"/_smoke/R1_fcabr_*seed8.json "$SCORE"/ 2>/dev/null
# pensieve_trained + advanced_full baselines (cell-identical traces, seed 8)
for pr in $PROFILES; do
  cp "$CAMP/R1_pensieve_trained_${pr}_seed8.json" "$SCORE"/ 2>/dev/null
  cp "$ADVF/R1_advanced_full_${pr}_seed8.json"    "$SCORE"/ 2>/dev/null
done

echo "assembled $(find "$SCORE" -name '*.json' | wc -l | tr -d ' ') files:"
find "$SCORE" -name '*.json' -exec basename {} \; | sort
echo ""
python3 "$ROOT/scripts/score_linear_qoe.py" "$SCORE" --json "$FC/_score/score.json"
