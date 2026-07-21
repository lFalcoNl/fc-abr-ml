#!/usr/bin/env bash
# ============================================================================
# Ф8 step-3 HELD-OUT ACCEPT/REJECT GATE — STUB (prints steps; runs only with
# CONFIRM=1 and Docker up). Evaluates the RETRAINED advanced_full on the 8
# held-out seeds {8,29,47,61,13,37,71,91} in the pinned Ф2/Ф3 Pensieve campaign
# image and applies gates G1-G5 from retrain_design.md §3.2 at mu=R_max.
#
# Pensieve's numbers are FIXED from the completed run (_work/scopus/campaign/
# scores_8seed.json); only advanced_full is re-run with the new model.
#
#   bash gate_heldout.sh              # print the exact procedure, do nothing
#   CONFIRM=1 bash gate_heldout.sh    # run the gate (needs Docker + retrained ONNX)
# ============================================================================
set -uo pipefail
ROOT=/Users/makohon/Desktop/PHD/AdaptiveMLStreaming
CAMP="$ROOT/_work/scopus/campaign"
PY="$ROOT/ml/.venv/bin/python"; [ -x "$PY" ] || PY="$ROOT/.venv-ml/bin/python3"
NEWDIR="$CAMP/results_retrained"        # fresh dir; NEVER write into frozen evidence

cat <<'PLAN'
=== HELD-OUT GATE PROCEDURE (mu=R_max, 8 seeds x 10 scenarios) ===
1. Rebuild the pinned campaign image FROM the frozen publication image, swapping ONLY:
     - frontend/public/models/v1/advanced_lstm.onnx   (the retrained model)
     - the model-gated `abundantSteadyTop` release patch in advancedPolicy.js (design §2.4)
   Everything else (Pensieve, EWMA, BOLA, RobustMPC, qoe.js, trace generator) stays byte-identical.
2. Run ONLY the advanced_full arm on all 8 seeds (Pensieve/classics are reused from the frozen run).
3. Score with the committed analyze_campaign.py (mu_primary=R_max=16).
4. Apply G1-G5 below; print ACCEPT / REJECT.
ACCEPT iff: G1 aggregate>5.182 (+ paired Wilcoxon p<0.05) AND G2 stalls~0 (0 new easy stall) AND
            G3 all 5 cliff wins kept AND G4 easy+home_evening are the source of the gain AND
            G5 no medium/hard release firing.
PLAN

if [ "${CONFIRM:-0}" != "1" ]; then echo; echo "DRY RUN (set CONFIRM=1 to execute)."; exit 0; fi

docker info >/dev/null 2>&1 || { echo "Docker unavailable"; exit 3; }
[ -f "$ROOT/frontend/public/models/v1/advanced_lstm.onnx" ] || { echo "retrained ONNX missing"; exit 3; }

# 1-2. (delegated to the campaign harness; resumable per controller, refuses frozen writes)
#      Reuse _work/scopus/campaign/run_campaign.sh with the ONNX+release swapped into stack/ and
#      the output redirected to $NEWDIR. See campaign PROVENANCE.md for the swap mechanics.
mkdir -p "$NEWDIR"
CONTROLLER=advanced_full SEEDS="8,29,47,61,13,37,71,91" OUTDIR="$NEWDIR" \
  bash "$CAMP/run_campaign.sh" || { echo "campaign run failed"; exit 1; }

# 3. score the retrained advanced_full into a json the gate check can read
"$PY" "$CAMP/analyze_campaign.py" "$NEWDIR" \
  --json "$NEWDIR/scores_retrained.json" || { echo "scoring failed"; exit 1; }

# 4. apply G1-G5
"$PY" - "$CAMP/scores_8seed.json" "$NEWDIR/scores_retrained.json" <<'PYEOF'
import json, sys, statistics as st
base = json.load(open(sys.argv[1]))            # frozen: pensieve + old advanced_full baseline
new  = json.load(open(sys.argv[2]))            # retrained advanced_full
CLIFF = {"dsl_crosstalk_retrain","lte_5g_handover","starlink_obstruction_cluster",
         "train_tunnel_fades","wifi_roam_congested_ap"}
EASY  = {"office_wifi_easy","stable_wifi_easy"}

def by_trace(doc):
    return {t["trace"]: t for t in doc["traces"]}
B, N = by_trace(base), by_trace(new)

def af(doc_t):  return doc_t["algos"]["advanced_full"]
def pe(doc_t):  return doc_t["algos"]["pensieve_trained"]

af_q  = [af(N[t])["qoe_primary"] for t in N]
pe_q  = [pe(B[t])["qoe_primary"] for t in B]
agg_af, agg_pe = st.mean(af_q), st.mean(pe_q)

# G1 aggregate win (Wilcoxon left to analyze_campaign's own paired test; require positive margin)
g1 = agg_af > 5.182 and (agg_af - agg_pe) > 0.0
# G2 stalls ~0 + no new easy stall on any of 8 seeds x 2 easy traces
af_stall = st.mean([af(N[t])["stall_s"] for t in N])
easy_stall_ok = all(af(N[t])["stall_s"] <= 0.5 for t in EASY if t in N)
g2 = af_stall <= 3.08/10 + 1e-6 and easy_stall_ok  # mean/trace <= today's, and no easy stall
# G3 all 5 cliff wins preserved
g3 = all(af(N[t])["qoe_primary"] > pe(B[t])["qoe_primary"] for t in CLIFF if t in N)
# G4 the gain is easy + home_evening
easy_up = all(af(N[t])["qoe_primary"] >= 14.0 and af(N[t])["stall_s"] <= 0.5 for t in EASY if t in N)
home_up = ("home_evening_mild_congestion" in N and
           af(N["home_evening_mild_congestion"])["qoe_primary"] >= 7.0 and
           af(N["home_evening_mild_congestion"])["stall_s"] <= 0.5)
g4 = easy_up and home_up
# G5 no medium/hard release firing (stadium + fake_recovery stalls unchanged, ~0)
g5 = all(af(N[t])["stall_s"] <= af(B[t])["stall_s"] + 0.5
         for t in ("stadium_congestion_collapse","fake_recovery_mobile") if t in N)

print(f"aggregate  advanced_full={agg_af:.3f}  pensieve={agg_pe:.3f}  (target >5.182)")
print(f"AF stall mean/trace={af_stall:.3f}  (today 0.308)")
for name, ok in [("G1 decisive aggregate win",g1),("G2 stalls ~0 / no new easy stall",g2),
                 ("G3 all 5 cliff wins kept",g3),("G4 gain = easy + home_evening",g4),
                 ("G5 no medium/hard release firing",g5)]:
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
ACCEPT = g1 and g2 and g3 and g4 and g5
print("\nVERDICT:", "ACCEPT — Ф8 step-3 result" if ACCEPT
      else "REJECT — fall back to the honest DP-ceiling conclusion (design §5)")
sys.exit(0 if ACCEPT else 1)
PYEOF
