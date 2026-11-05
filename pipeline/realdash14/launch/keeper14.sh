#!/bin/sh
# Worker-side keeper of the R14 dash.js launch: runs gate14.py for segment 0 then segment 1 of machine K, restarts a failed play,
# re-runs runner_setup.sh quietly after a container restart, prints one STATUS line per window, exits non-zero on a fatal condition.
#
#   setsid nohup sh pipeline/realdash14/launch/keeper14.sh run K LIST.json FREEZE.json [mKK.json] > /dev/null 2>&1 < /dev/null &
#   sh pipeline/realdash14/launch/keeper14.sh wait      # blocks until the keeper ended (background-safe: no output until then), prints its last line
#   sh pipeline/realdash14/launch/keeper14.sh status    # last 3 lines of the log + keeper liveness
#
# Exit codes of `run`: 0 both segments pushed; 2 fatal (gate refused, scoring problem, setup failed, too many retries). Log: /tmp/rd14_keeper.log.
# Kills only PIDs it knows. No pkill/pgrep.
R=$(cd "$(dirname "$0")/../../.." && pwd); cd "$R"
export PYTHONDONTWRITEBYTECODE=1      # a rewritten .pyc must never dirty the freeze check
. "$(dirname "$0")/../ml_env.sh"          # RD14_ML=fcabr + explicit config (no fallback)
LOG=${RD14_KEEPER_LOG:-/tmp/rd14_keeper.log}
PIDF=/tmp/rd14_keeper.pid
HB=/tmp/rd14_keeper.hb
STAMP=${RD14_STAMP:-/tmp/rd14_setup_ok}
MAXTRY=${RD14_MAXTRY:-8}
log() { echo "KEEPER $(date -u +%FT%TZ) $*" | tee -a "$LOG"; }
case "$1" in
  status)
    tail -n 3 "$LOG" 2>/dev/null
    if [ -f "$PIDF" ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then echo "keeper alive pid $(cat $PIDF)"; else echo "keeper not running"; fi
    exit 0 ;;
  wait)
    n0=$(wc -l < "$LOG" 2>/dev/null || echo 0)
    while :; do
      if tail -n +$((n0+1)) "$LOG" 2>/dev/null | grep -qE 'KEEPER .* (DONE|FATAL)'; then tail -n 1 "$LOG"; exit 0; fi
      if ! { [ -f "$PIDF" ] && kill -0 "$(cat $PIDF)" 2>/dev/null; }; then
        tail -n +$((n0+1)) "$LOG" 2>/dev/null | grep -qE 'KEEPER .* (DONE|FATAL)' || { echo "KEEPER DEAD (container restart?): rerun the run command"; tail -n 1 "$LOG"; exit 3; }
      fi
      sleep 60
    done ;;
  run) shift ;;
  *) echo "usage: keeper14.sh run K LIST FREEZE [MACHINEFILE] | wait | status"; exit 64 ;;
esac
K=$1; LIST=$2; FREEZE=$3; MF=$4
[ -n "$K" ] && [ -f "$LIST" ] && [ -f "$FREEZE" ] || { echo "usage: keeper14.sh run K LIST FREEZE [MACHINEFILE]"; exit 64; }
if [ -f "$PIDF" ] && kill -0 "$(cat $PIDF)" 2>/dev/null; then echo "keeper already running (pid $(cat $PIDF))"; exit 1; fi
echo $$ > "$PIDF"
trap 'rm -f "$PIDF"' EXIT
fatal() { log "FATAL $*"; exit 2; }
heartbeat() { date +%s > "$HB"; }

need_setup() {   # a container restart resets ip_forward and /tmp (stamp); mahimahi/Chrome live outside /tmp
  [ -f "$STAMP" ] || return 0
  [ "$(cat /proc/sys/net/ipv4/ip_forward)" = "1" ] || return 0
  command -v mm-link > /dev/null || return 0
  return 1
}
ensure_setup() {
  if need_setup; then
    log "restart detected (stamp/ip_forward/mm-link): re-running runner_setup.sh quietly"
    sh pipeline/realdash14/runner_setup.sh > /tmp/rd14_setup_rerun.log 2>&1 || { tail -n 20 /tmp/rd14_setup_rerun.log | tee -a "$LOG"; fatal "runner_setup.sh failed (see /tmp/rd14_setup_rerun.log)"; }
    need_setup && fatal "runner_setup.sh ran but the stamp/ip_forward is still missing"
    log "runner_setup OK"
  fi
}
log "start machine $K list $LIST freeze $FREEZE"
SEGS=$(python3 pipeline/realdash14/launch/gate14.py segments --list "$LIST") || fatal "cannot read the segment ids of $LIST"
log "segments: $SEGS"
for S in $SEGS; do
  try=0
  while :; do
    try=$((try+1)); heartbeat
    ensure_setup
    [ "$try" -gt "$MAXTRY" ] && fatal "segment $S failed $MAXTRY times"
    log "machine $K segment $S attempt $try"
    # gate output goes through a pipe: relay only its STATUS/GATE lines (one per window), keep the exit code in a file
    rm -f /tmp/rd14_gate.rc
    { python3 pipeline/realdash14/launch/gate14.py run --list "$LIST" --freeze "$FREEZE" --machine "$K" --segment "$S" ${MF:+--machine-file "$MF"} ${RD14_LANES:+--lanes "$RD14_LANES"} 2>&1; echo $? > /tmp/rd14_gate.rc; } \
      | while IFS= read -r line; do heartbeat; case "$line" in GATE*) echo "$line" | tee -a "$LOG" ;; esac; done
    rc=$(cat /tmp/rd14_gate.rc 2>/dev/null || echo 99)
    case "$rc" in
      0) log "machine $K segment $S pushed"; break ;;
      2) fatal "gate refused (segment $S); see the GATE lines above" ;;
      5) fatal "scoring problem in segment $S (rows are pushed)" ;;
      4|6|7|99) log "segment $S rc=$rc: retrying in $((30*try)) s"; sleep $((30*try)) ;;
      *) fatal "gate14 exit $rc (segment $S)" ;;
    esac
  done
done
log "DONE machine $K: both segments pushed to origin/claude/r14-m$K"
exit 0
