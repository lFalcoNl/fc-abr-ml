#!/bin/bash
# ext5 evidence-extension runner — RESUMABLE + idempotent.
# Pre-registered protocol: _work/ext_seed_protocol.md (commit it BEFORE running).
# Evaluates the 4 RESERVED frozen-test seeds {13,37,71,91} x 10 paper scenarios x
# the paper's 4-algo roster inside the FROZEN Jun-23 isolated image (01fa487ab9ba),
# one (scenario,seed) per one-off container. NEVER rebuilds the image; NEVER writes
# into the frozen backend/heldout_isolated. Safe to invoke repeatedly (the watchdog
# relaunches it on death); skips (scenario,seed) combos that already hold 4 algo JSONs.
cd /Users/makohon/Desktop/PHD/AdaptiveMLStreaming || exit 1
ACC=_work/eval_ext5_acc
EXT=backend/heldout_isolated_ext
TMP=backend/_iso_run_ext5
LOG=_work/logs/eval_ext5_run.log
ISOLOG=_work/logs/eval_ext5_iso.log
DONE=_work/logs/eval_ext5.DONE
IMG=adaptivemlstreaming-isolated-runner:latest
IMG_ID_PREFIX=sha256:01fa487ab9ba
COMPOSE="docker compose -f docker-compose.isolated.yml"
PROFILES="stable_wifi_easy office_wifi_easy fake_recovery_mobile home_evening_mild_congestion lte_5g_handover wifi_roam_congested_ap dsl_crosstalk_retrain stadium_congestion_collapse starlink_obstruction_cluster train_tunnel_fades"
SEEDS="13 37 71 91"
ALGOS="ewma_throughput,robust_mpc,bola_enhanced,advanced_full"
N_ALGOS=4
mkdir -p "$ACC" "$EXT" _work/logs
echo "[$(date '+%F %T')] ext5 runner invoked (pid $$)" >> "$LOG"

absorb() {  # TMP -> EXT + ACC mirror; only JSONs that parse (guards truncated writes)
  local f
  for f in "$TMP"/R1_*.json; do
    [ -f "$f" ] || continue
    if python3 -c "import json,sys; json.load(open(sys.argv[1]))" "$f" 2>/dev/null; then
      cp "$f" "$EXT/"; cp "$f" "$ACC/"
    else
      echo "[$(date '+%F %T')] SKIP unparseable $f (will re-run its cell)" >> "$LOG"
    fi
  done
}
guard_image() {  # the frozen image must be used as-is; abort on any id drift
  local id; id=$(docker image inspect "$IMG" --format '{{.Id}}' 2>/dev/null)
  case "$id" in
    "$IMG_ID_PREFIX"*) return 0 ;;
    *) echo "[$(date '+%F %T')] IMAGE GUARD FAIL: id='$id' != ${IMG_ID_PREFIX}* -> ABORT" >> "$LOG"; exit 9 ;;
  esac
}
guard_frozen() {  # frozen paper evidence must never change
  local n; n=$(ls backend/heldout_isolated/R1_*.json 2>/dev/null | wc -l | tr -d ' ')
  if [ "${n:-0}" -ne 160 ]; then
    echo "[$(date '+%F %T')] FROZEN-DIR GUARD FAIL: n=$n != 160 -> ABORT" >> "$LOG"; exit 8
  fi
}

absorb   # pick up leftovers from a previous (possibly dead) run

open -a Docker 2>/dev/null
for i in $(seq 1 30); do docker info >/dev/null 2>&1 && break; sleep 4; done
# containerd-store name-index refresh (harmless no-op when name already resolves)
docker image inspect "$IMG" >/dev/null 2>&1 || docker tag 01fa487ab9ba "$IMG" 2>>"$LOG"
guard_image; guard_frozen

for seed in $SEEDS; do
  for pr in $PROFILES; do
    have=$(ls "$EXT"/R1_*_"${pr}"_seed"${seed}".json 2>/dev/null | wc -l | tr -d ' ')
    if [ "${have:-0}" -ge "$N_ALGOS" ]; then continue; fi
    echo "[$(date '+%F %T')] run ${pr} seed${seed} (have ${have:-0}/$N_ALGOS)" >> "$LOG"
    guard_image
    rm -rf "$TMP"; mkdir -p "$TMP"      # fresh container output each run
    ISO_PROFILES="$pr" ISO_SEEDS="$seed" ISO_ALGORITHMS="$ALGOS" ISO_ROUNDS=1 \
      ISO_OUT="./$TMP" $COMPOSE run --rm isolated-runner >> "$ISOLOG" 2>&1
    rc=$?
    absorb; guard_frozen
    now=$(ls "$EXT"/R1_*_"${pr}"_seed"${seed}".json 2>/dev/null | wc -l | tr -d ' ')
    tot=$(ls "$EXT"/R1_*.json 2>/dev/null | wc -l | tr -d ' ')
    echo "[$(date '+%F %T')] done ${pr} seed${seed} rc=$rc -> ${now:-0}/$N_ALGOS (ext total $tot/160)" >> "$LOG"
  done
done
rm -rf "$TMP"

# complete only when every (scenario,seed) cell holds all 4 algo JSONs (160 total)
total=$(ls "$EXT"/R1_*.json 2>/dev/null | wc -l | tr -d ' ')
missing=""
for seed in $SEEDS; do
  for pr in $PROFILES; do
    c=$(ls "$EXT"/R1_*_"${pr}"_seed"${seed}".json 2>/dev/null | wc -l | tr -d ' ')
    [ "${c:-0}" -lt "$N_ALGOS" ] && missing="$missing ${pr}:seed${seed}=${c:-0}"
  done
done
if [ -z "$missing" ] && [ "${total:-0}" -ge 160 ]; then
  echo "[$(date '+%F %T')] ALL COMPLETE ($total files) -> DONE" >> "$LOG"
  touch "$DONE"
else
  echo "[$(date '+%F %T')] INCOMPLETE total=${total:-0}/160 missing:[$missing] (watchdog will relaunch)" >> "$LOG"
fi
