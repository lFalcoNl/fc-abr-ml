#!/bin/sh
# rp14_final_poller.sh - the coordinator's final poller of the R14 browser test (PREREG_R14, stage 4 of PIPELINE_R14.md).
# Every POLL_S seconds (default 20 minutes) it brings in the workers' pushed shards and runs `gate_r14.py final`, which
# scores the one analysis only when all windows are there (otherwise it changes nothing). Operational only.
#
# Differences from rp13_final_poller.sh (each closes an R13 finding):
#   - it writes ONLY pipeline/p14_runs/rp14_ops/coordinator.log (R13's poller wrote m0/final_poller.log and a line into
#     m0/interruptions.log, a file that belongs to worker 0 since Amendment RP13-1);
#   - it logs the exit status of the pull and of the gate (R13 discarded both: a failed pull was invisible);
#   - it starts no kill: the coordinator plays nothing, so it has no R14 process to stop (and it never signals one);
#   - one compact line per cycle, only when the outcome changed, plus a heartbeat line every HEARTBEAT_EVERY cycles.
#
#     setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &      # from the repository root
#     sh pipeline/rp14_final_poller.sh --once        # one cycle, then exit (manual check)
#     sh pipeline/rp14_final_poller.sh --self-test   # fake repository in the scratch directory; touches nothing real
#
# Environment overrides (used by --self-test): FCABR_REPO, POLL_S, HEARTBEAT_EVERY, PULL_CMD, GATE_CMD, FINAL, LOOKS.
# Written to pass `dash -n` / `sh -n`; shellcheck was not available when this file was written (not verified with it).

find_repo() {   # FCABR_REPO, else the nearest ancestor of this script that holds pipeline/lock_r13.py
  if [ -n "${FCABR_REPO:-}" ]; then echo "$FCABR_REPO"; return 0; fi
  fr_d=$(cd "$(dirname "$0")" 2> /dev/null && pwd)
  while [ -n "$fr_d" ] && [ "$fr_d" != / ]; do
    if [ -f "$fr_d/pipeline/lock_r13.py" ]; then echo "$fr_d"; return 0; fi
    fr_d=$(dirname "$fr_d")
  done
  return 1
}
R=$(find_repo) || { echo "rp14_final_poller: repository root not found" >&2; exit 1; }
: "${POLL_S:=1200}"
: "${HEARTBEAT_EVERY:=6}"                      # a line at least every 6 cycles (2 hours) even if nothing changed
: "${OPS:=$R/pipeline/p14_runs/rp14_ops}"
: "${COORD_LOG:=$OPS/coordinator.log}"
: "${LOOKS:=$R/pipeline/TEST_LOOKS.jsonl}"
# the same key order as the gate's result line and the keeper's pattern (keeper_r14.sh FINAL)
: "${FINAL:="\"prereg\": \"PREREG_R14\", \"event\": \"result\", \"kind\": \"rp14\", \"final\": true"}"

utc() { date -u +%FT%TZ; }

# the gate's git lock (gate_r14.py git_lock: <git dir>/r14_git.lock), shared with the pushes of the gate on this machine
git_dir() { git -C "$R" rev-parse --absolute-git-dir 2> /dev/null || echo "$R/.git"; }

default_pull() {
  dp_branch=$(git -C "$R" branch --show-current)
  ( flock 9; git -C "$R" pull -q --rebase --autostash origin "$dp_branch" ) 9> "$(git_dir)/r14_git.lock" > /dev/null 2>&1
}
default_gate() {
  ( cd "$R/abr_v2" && python ../pipeline/gate_r14.py final ) 2>&1
}
: "${PULL_CMD:=default_pull}"
: "${GATE_CMD:=default_gate}"

log_c() { mkdir -p "$(dirname "$COORD_LOG")" && echo "$(utc) final poller: $*" >> "$COORD_LOG"; }

final_recorded() { [ -f "$LOOKS" ] && grep -q -F -e "$FINAL" "$LOOKS"; }

# one cycle: pull, gate, then the log line. Sets $cycle_key (what the outcome was) for the caller.
cycle() {
  $PULL_CMD
  c_pull=$?
  c_out=$($GATE_CMD)
  c_gate=$?
  c_last=$(printf '%s\n' "$c_out" | tail -n 1 | cut -c1-160)
  cycle_key="pull=$c_pull gate=$c_gate $c_last"
  if [ "$cycle_key" != "$prev_key" ] || [ $((n_cycle % HEARTBEAT_EVERY)) -eq 0 ]; then
    log_c "cycle $n_cycle: pull exit $c_pull; gate final exit $c_gate; ${c_last:-no output}"
  fi
  prev_key=$cycle_key
}

run_poller() {
  n_cycle=0; prev_key=""
  log_c "started (pid $$, every ${POLL_S}s, repo $R)"
  while ! final_recorded; do
    sleep "$POLL_S"
    n_cycle=$((n_cycle + 1))
    cycle
  done
  log_c "stopped: the RP14 analysis is recorded in TEST_LOOKS.jsonl"
}

# ------------------------------------------------------------------------------------------------- self-test
self_test() {
  fake=${POLLER_SELFTEST_DIR:-/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/gapfill/poller_selftest}
  case $fake in /tmp/claude-0/*/scratchpad/r14/*) ;; *) echo "self-test directory must be under the scratch directory"; return 1 ;; esac
  rm -rf "$fake"
  mkdir -p "$fake/repo/pipeline" "$fake/repo/abr_v2"
  git -C "$fake/repo" init -q 2> /dev/null
  R=$fake/repo; OPS=$R/pipeline/p14_runs/rp14_ops; COORD_LOG=$OPS/coordinator.log; LOOKS=$R/pipeline/TEST_LOOKS.jsonl
  POLL_S=0; HEARTBEAT_EVERY=100
  : > "$LOOKS"
  t_fail=0
  check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; t_fail=$((t_fail + 1)); fi; }

  # fake pull / gate: the pull fails (exit 3) on cycle 2; the gate reports missing windows, then scores on cycle 5
  PULL_CMD=fake_pull; GATE_CMD=fake_gate
  fake_pull() { if [ "$n_cycle" -eq 2 ]; then return 3; fi; return 0; }
  fake_gate() {
    if [ "$n_cycle" -ge 5 ]; then
      printf '%s\n' '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true, "decision": "PASS"}' >> "$LOOKS"
      echo '{"n": 6000, "decision": "PASS"}'
    else
      echo "$((6000 - n_cycle * 1000)) of 6000 windows not yet played; nothing scored"
    fi
  }
  final_recorded && r=yes || r=no; check "no final at the start" "$r" no
  run_poller
  final_recorded && r=yes || r=no; check "stops when the final result is recorded" "$r" yes
  check "started line" "$(grep -c 'final poller: started' "$COORD_LOG")" 1
  check "stopped line" "$(grep -c 'stopped: the RP14 analysis is recorded' "$COORD_LOG")" 1
  check "pull exit status 3 is logged" "$(grep -c 'cycle 2: pull exit 3' "$COORD_LOG")" 1
  check "pull exit 0 is logged on a changed outcome" "$(grep -c 'cycle 1: pull exit 0' "$COORD_LOG")" 1
  check "gate exit and last gate line logged" "$(grep -c 'gate final exit 0; 5000 of 6000 windows not yet played' "$COORD_LOG")" 1
  check "the scoring line is logged" "$(grep -c 'cycle 5: .*"decision": "PASS"' "$COORD_LOG")" 1
  # an unchanged outcome is not logged again (cycle 3 and 4 differ in the count, so force an identical pair)
  : > "$COORD_LOG"; : > "$LOOKS"
  fake_pull() { return 0; }
  fake_gate() { if [ "$n_cycle" -ge 4 ]; then echo '{"n": 6000}' >> "$LOOKS"; printf '%s\n' '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}' >> "$LOOKS"; fi; echo "same"; }
  run_poller
  check "identical cycles are logged once (cycles 1..3 equal)" "$(grep -c 'cycle [123]:' "$COORD_LOG")" 1
  # a gate that fails is visible
  : > "$COORD_LOG"; : > "$LOOKS"
  fake_gate() { echo "boom"; if [ "$n_cycle" -ge 2 ]; then printf '%s\n' '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}' >> "$LOOKS"; fi; return 7; }
  run_poller
  check "gate failure exit status logged" "$(grep -c 'gate final exit 7; boom' "$COORD_LOG")" 1
  # the poller writes nothing but coordinator.log under the ops directory, and nothing under the repository elsewhere
  check "only coordinator.log in the ops directory" "$(ls "$OPS")" "coordinator.log"
  check "no m0 directory created" "$([ -e "$OPS/m0" ] && echo yes || echo no)" no
  # the final pattern is the gate's key order (a different order would never stop the poller)
  : > "$LOOKS"; printf '%s\n' '{"event": "result", "prereg": "PREREG_R14", "kind": "rp14", "final": true}' >> "$LOOKS"
  final_recorded && r=yes || r=no; check "different key order does not match (gate must keep the order)" "$r" no
  if [ "$t_fail" -eq 0 ]; then echo "rp14_final_poller self-test OK (fake directory $fake)"; return 0; fi
  echo "rp14_final_poller self-test FAILED: $t_fail"; return 1
}

case ${1:-} in
  --self-test) self_test; exit $? ;;
  --once) n_cycle=1; prev_key=""; cycle; echo "$cycle_key"; exit 0 ;;
  "") run_poller; exit 0 ;;
  *) echo "usage: rp14_final_poller.sh [--once | --self-test]"; exit 2 ;;
esac
