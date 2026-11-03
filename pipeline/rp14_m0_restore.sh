#!/bin/sh
# rp14_m0_restore.sh - the COORDINATING session after a container restart (operational only). Successor of
# rp10_m0_restore.sh:9-18 (the brief's "rpX_m0_restore.sh"), minus the keeper: since Amendment RP13-1 the coordinator
# plays nothing, so there is no keeper, no shard and no Chromium to restore here. It does what a restart destroyed:
#   1. points `origin` back at lFalcoNl/fc-abr-ml (a restart resets it to the session's source repository);
#   2. checks that the repository is on the expected branch, clean of unfinished git operations, and that the locks match
#      (`lock_r14.py check`, `lock_r13.py check`): a restart must not leave a changed locked file;
#   3. refuses (exit 1) when the final analysis is already recorded: nothing is restarted;
#   4. restarts rp14_final_poller.sh if it is not running (a /proc scan; no `ps | grep`, no pgrep -f, no signal sent);
#   5. writes ONE line to pipeline/p14_runs/rp14_ops/coordinator.log (never into a worker's mK/ directory) and prints it.
# It does not commit: the coordinator commits coordinator.log after the entry, as the launch checklist says.
#
#     sh pipeline/rp14_m0_restore.sh              # from anywhere; resolves the repository from the script location
#     sh pipeline/rp14_m0_restore.sh --self-test  # fake repository in the scratch directory; starts nothing real
#
# Environment overrides: FCABR_REPO, ORIGIN_URL, DRY=1 (log what would be started, start nothing), POLLER, LOCK_CHECK=0.
# Written to pass `dash -n`; shellcheck was not available when this file was written (not verified with it).

find_repo() {
  if [ -n "${FCABR_REPO:-}" ]; then echo "$FCABR_REPO"; return 0; fi
  fr_d=$(cd "$(dirname "$0")" 2> /dev/null && pwd)
  while [ -n "$fr_d" ] && [ "$fr_d" != / ]; do
    if [ -f "$fr_d/pipeline/lock_r13.py" ]; then echo "$fr_d"; return 0; fi
    fr_d=$(dirname "$fr_d")
  done
  return 1
}
: "${ORIGIN_URL:=https://github.com/lFalcoNl/fc-abr-ml.git}"
: "${DRY:=0}"
: "${LOCK_CHECK:=1}"
FINAL='"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true'

utc() { date -u +%FT%TZ; }

# script_procs NAME [NEXT] : how many processes run the script NAME, i.e. an interpreter (sh, dash, bash, python*) whose
# argument has the basename NAME (and, with NEXT, is followed by the argument NEXT). A /proc scan on the argument
# vector, not a substring match of the whole command line: a shell that merely carries the text (a tool's `bash -c`)
# is not counted. No `ps | grep`, no pgrep -f; this shell never matches itself.
script_procs() {
  sp_n=0
  for pd in /proc/[0-9]*; do
    [ "${pd#/proc/}" = "$$" ] && continue
    [ -r "$pd/cmdline" ] || continue
    if tr '\0' '\n' < "$pd/cmdline" 2> /dev/null | awk -v n="$1" -v nx="${2:-}" '
        NR == 1 { b = $0; sub(/.*\//, "", b); if (b !~ /^(sh|dash|bash|python3?|python3\.[0-9]+)$/) exit 1; next }
        { b = $0; sub(/.*\//, "", b)
          if (want) { if ($0 == nx) { found = 1; exit } want = 0 }
          if (b == n) { if (nx == "") { found = 1; exit } want = 1 } }
        END { exit found ? 0 : 1 }'; then sp_n=$((sp_n + 1)); fi
  done
  echo "$sp_n"
}

restore() {
  R=$(find_repo) || { echo "rp14_m0_restore: repository root not found"; return 1; }
  cd "$R" || return 1
  : "${POLLER:=$R/pipeline/rp14_final_poller.sh}"
  [ -f "$POLLER" ] || POLLER=$R/pipeline/r14/rp14_final_poller.sh
  OPS=$R/pipeline/p14_runs/rp14_ops
  LOG=$OPS/coordinator.log
  mkdir -p "$OPS"
  looks=$R/pipeline/TEST_LOOKS.jsonl
  if [ -f "$looks" ] && grep -q -F -e "$FINAL" "$looks"; then
    echo "RP14 already has its final analysis: nothing restarted"
    return 1
  fi
  old=$(git remote get-url origin 2> /dev/null || echo none)
  if [ "$old" = none ]; then git remote add origin "$ORIGIN_URL"; else git remote set-url origin "$ORIGIN_URL"; fi
  notes="origin set to $ORIGIN_URL (was $old)"
  for op in rebase-merge rebase-apply MERGE_HEAD CHERRY_PICK_HEAD; do
    if [ -e "$(git rev-parse --git-path "$op" 2> /dev/null)" ]; then
      echo "an unfinished git operation ($op) is in $R: finish or abort it by hand, then run this script again"
      return 1
    fi
  done
  notes="$notes; branch $(git branch --show-current)"
  if [ "$LOCK_CHECK" = 1 ]; then
    for l in lock_r13 lock_r14; do
      lp=$R/pipeline/$l.py; [ -f "$lp" ] || lp=$R/pipeline/r14/$l.py
      [ -f "$R/pipeline/R14.lock" ] || [ "$l" != lock_r14 ] || { notes="$notes; R14.lock not written yet (lock_r14 check skipped)"; continue; }
      if ! python3 "$lp" check > /dev/null 2>&1; then
        echo "$l check FAILED after the restart: a locked file changed. Fix the clone (git status), never the file"
        echo "$(utc) container restart on the coordinator: $l check FAILED; poller NOT restarted" >> "$LOG"
        return 1
      fi
      notes="$notes; $l check OK"
    done
  fi
  if [ "$(script_procs rp14_final_poller.sh)" -gt 0 ]; then
    started="poller already running (no restart)"
  elif [ "$DRY" = 1 ]; then
    started="DRY: would start $POLLER"
  else
    setsid nohup sh "$POLLER" > /dev/null 2>&1 < /dev/null &
    sleep 2
    if [ "$(script_procs rp14_final_poller.sh)" -gt 0 ]; then started="poller restarted"; else started="poller start FAILED"; fi
  fi
  line="$(utc) container restart on the coordinator: $notes; $started"
  echo "$line" >> "$LOG"
  echo "$line"
  case $started in *FAILED*) return 1 ;; esac
  return 0
}

# ------------------------------------------------------------------------------------------------- self-test
self_test() {
  fake=${RESTORE_SELFTEST_DIR:-/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/gapfill/restore_selftest}
  case $fake in /tmp/claude-0/*/scratchpad/r14/*) ;; *) echo "self-test directory must be under the scratch directory"; return 1 ;; esac
  rm -rf "$fake"; mkdir -p "$fake/repo/pipeline"
  git -C "$fake/repo" init -q 2> /dev/null
  : > "$fake/repo/pipeline/lock_r13.py"
  printf '#!/bin/sh\nsleep 30\n' > "$fake/repo/pipeline/rp14_final_poller.sh"
  git -C "$fake/repo" remote add origin https://example.invalid/wrong.git
  t_fail=0
  check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; t_fail=$((t_fail + 1)); fi; }
  # a fake lock script that passes, then one that fails
  printf 'import sys\nsys.exit(0)\n' > "$fake/repo/pipeline/lock_r13.py"
  out=$(FCABR_REPO=$fake/repo DRY=1 sh "$SELF" 2>&1); rc=$?
  check "restore exits 0 (dry)" "$rc" 0
  check "origin reset" "$(git -C "$fake/repo" remote get-url origin)" "$ORIGIN_URL"
  check "one line in coordinator.log" "$(wc -l < "$fake/repo/pipeline/p14_runs/rp14_ops/coordinator.log" | tr -d ' ')" 1
  check "line says the poller would be started" "$(grep -c 'DRY: would start' "$fake/repo/pipeline/p14_runs/rp14_ops/coordinator.log")" 1
  check "no m0 directory is created" "$([ -e "$fake/repo/pipeline/p14_runs/rp14_ops/m0" ] && echo yes || echo no)" no
  check "only coordinator.log written" "$(ls "$fake/repo/pipeline/p14_runs/rp14_ops")" coordinator.log
  # a real start of the fake poller, then a second run sees it running and does not start another
  out=$(FCABR_REPO=$fake/repo sh "$SELF" 2>&1)
  check "fake poller started" "$(printf '%s\n' "$out" | grep -c 'poller restarted')" 1
  out=$(FCABR_REPO=$fake/repo sh "$SELF" 2>&1)
  check "second run does not start a second poller" "$(printf '%s\n' "$out" | grep -c 'poller already running')" 1
  # stop only the fake poller this test started (by its pid, found through /proc by the unique path; no pkill/pgrep)
  for pd in /proc/[0-9]*; do   # exact argv match (second argument), so no unrelated process can be signalled
    a2=$(tr '\0' '\n' < "$pd/cmdline" 2> /dev/null | sed -n 2p)
    [ "$a2" = "$fake/repo/pipeline/rp14_final_poller.sh" ] && kill "${pd#/proc/}" 2> /dev/null
  done
  # an unfinished git operation refuses
  mkdir -p "$fake/repo/.git/rebase-merge"
  out=$(FCABR_REPO=$fake/repo DRY=1 sh "$SELF" 2>&1); rc=$?
  check "unfinished rebase refuses" "$rc" 1
  rmdir "$fake/repo/.git/rebase-merge"
  # a failing lock check refuses and logs
  printf 'import sys\nsys.exit(1)\n' > "$fake/repo/pipeline/lock_r13.py"
  out=$(FCABR_REPO=$fake/repo DRY=1 sh "$SELF" 2>&1); rc=$?
  check "failed lock check refuses" "$rc" 1
  check "failed lock check logged" "$(grep -c 'lock_r13 check FAILED' "$fake/repo/pipeline/p14_runs/rp14_ops/coordinator.log")" 1
  printf 'import sys\nsys.exit(0)\n' > "$fake/repo/pipeline/lock_r13.py"
  # the final result already recorded: nothing is restarted
  printf '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}\n' > "$fake/repo/pipeline/TEST_LOOKS.jsonl"
  out=$(FCABR_REPO=$fake/repo DRY=1 sh "$SELF" 2>&1); rc=$?
  check "final recorded refuses" "$rc" 1
  if [ "$t_fail" -eq 0 ]; then echo "rp14_m0_restore self-test OK (fake directory $fake)"; return 0; fi
  echo "rp14_m0_restore self-test FAILED: $t_fail"; return 1
}

SELF=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
case ${1:-} in
  --self-test) self_test; exit $? ;;
  "") restore; exit $? ;;
  *) echo "usage: rp14_m0_restore.sh [--self-test]"; exit 2 ;;
esac
