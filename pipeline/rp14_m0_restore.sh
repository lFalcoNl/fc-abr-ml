#!/bin/sh
# rp14_m0_restore.sh - the COORDINATING session after a container restart (operational only). The coordinator PLAYS
# machine 0 (owner's R14 layout, F-operations-2), so a restart destroys its keeper, its Chromium state and the poller.
# In this order it:
#   1. refuses (exit 1) when the final analysis is already recorded (in the local TEST_LOOKS.jsonl or, after a fetch under the
#      gate's git lock, on origin/<branch>: the final poller commits it from its separate worktree, so the playing clone has
#      not pulled it): nothing is restarted;
#   2. points `origin` back at lFalcoNl/fc-abr-ml and refuses on an unfinished git operation;
#   3. checks the locks (`lock_r13.py check`, `lock_r14.py check`): a restart must not leave a changed locked file;
#   4. refuses while a CPU-heavy job runs (a /proc argv scan of python processes whose argv holds exp_*, planner_ablation,
#      dev_queue or `puffer6.py build`; it lists them): the coordinator plays and must not be loaded;
#   5. runs `keeper_r14.sh check` (pinned Chromium sha256, mm-link, rp user) and refuses when it fails;
#   6. restarts rp14_final_poller.sh if it is not running, and `keeper_r14.sh 0` if machine 0 is unfinished (no
#      `finished its windows` line in rp14_ops/m0/interruptions.log) and no keeper 0 runs (a /proc scan; no `ps | grep`,
#      no pgrep -f, no signal sent);
#   7. writes ONE line to pipeline/p14_runs/rp14_ops/coordinator.local.log (never into m0/) and prints it. It does not commit:
#      the poller appends the new local lines to coordinator.log in its own worktree (<repo>/../rp14_final_wt, recreated by the
#      poller if the restart lost it, `git worktree prune` first) and pushes from there; no commit, pull or checkout touches
#      this playing clone (phase B review H3b).
#
#     sh pipeline/rp14_m0_restore.sh              # from anywhere; resolves the repository from the script location
#     sh pipeline/rp14_m0_restore.sh --self-test  # fake repository in a mktemp directory; starts nothing real
#
# Environment overrides: FCABR_REPO, ORIGIN_URL, DRY=1 (log what would be started, start nothing), POLLER, KEEPER, LOCK_CHECK=0.
# Written to pass `sh -n` and `dash -n`; shellcheck was not available when this file was written (not verified with it).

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
: "${HEAVY_CMD:=heavy_jobs}"          # self-test only: a stand-in for the /proc scan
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

# heavy_jobs : one line "pid argv" per CPU-heavy job: a python process whose argv holds a script named exp_*,
# *planner_ablation*, *dev_queue*, or puffer6.py followed by `build`. A /proc argv scan; this shell never matches itself.
heavy_jobs() {
  for pd in /proc/[0-9]*; do
    [ "${pd#/proc/}" = "$$" ] && continue
    [ -r "$pd/cmdline" ] || continue
    hj=$(tr '\0' '\n' < "$pd/cmdline" 2> /dev/null | awk '
        NR == 1 { b = $0; sub(/.*\//, "", b); if (b !~ /^python/) exit 1; line = $0; next }
        { line = line " " $0; b = $0; sub(/.*\//, "", b)
          if (b ~ /^exp_/ || b ~ /planner_ablation/ || b ~ /dev_queue/) hit = 1
          if (prev ~ /(^|\/)puffer6\.py$/ && $0 == "build") hit = 1
          prev = $0 }
        END { if (hit) print substr(line, 1, 120); exit hit ? 0 : 1 }') || continue
    echo "${pd#/proc/} $hj"
  done
}

restore() {
  R=$(find_repo) || { echo "rp14_m0_restore: repository root not found"; return 1; }
  cd "$R" || return 1
  : "${POLLER:=$R/pipeline/rp14_final_poller.sh}"
  : "${KEEPER:=$R/pipeline/keeper_r14.sh}"
  OPS=$R/pipeline/p14_runs/rp14_ops
  LOG=$OPS/coordinator.local.log
  mkdir -p "$OPS"
  looks=$R/pipeline/TEST_LOOKS.jsonl
  old=$(git remote get-url origin 2> /dev/null || echo none)
  if [ "$old" = none ]; then git remote add origin "$ORIGIN_URL"; else git remote set-url origin "$ORIGIN_URL"; fi
  notes="origin set to $ORIGIN_URL (was $old)"
  br=$(git branch --show-current)
  gd=$(git rev-parse --absolute-git-dir 2> /dev/null || echo "$R/.git")
  ( flock 9; git fetch -q origin "$br" ) 2> /dev/null 9> "$gd/r14_git.lock"       # the fetch takes the gate's lock; no checkout
  if { [ -f "$looks" ] && grep -q -F -e "$FINAL" "$looks"; } || \
     git show "origin/$br:pipeline/TEST_LOOKS.jsonl" 2> /dev/null | grep -q -F -e "$FINAL"; then
    echo "RP14 already has its final analysis: nothing restarted"
    return 1
  fi
  for op in rebase-merge rebase-apply MERGE_HEAD CHERRY_PICK_HEAD; do
    if [ -e "$(git rev-parse --git-path "$op" 2> /dev/null)" ]; then
      echo "an unfinished git operation ($op) is in $R: finish or abort it by hand, then run this script again"
      return 1
    fi
  done
  notes="$notes; branch $(git branch --show-current)"
  if [ "$LOCK_CHECK" = 1 ]; then
    for l in lock_r13 lock_r14; do
      lp=$R/pipeline/$l.py
      [ -f "$R/pipeline/R14.lock" ] || [ "$l" != lock_r14 ] || { notes="$notes; R14.lock not written yet (lock_r14 check skipped)"; continue; }
      if ! python3 "$lp" check > /dev/null 2>&1; then
        echo "$l check FAILED after the restart: a locked file changed. Fix the clone (git status), never the file"
        echo "$(utc) container restart on the coordinator: $l check FAILED; nothing restarted" >> "$LOG"
        return 1
      fi
      notes="$notes; $l check OK"
    done
  fi
  heavy=$($HEAVY_CMD)
  if [ -n "$heavy" ]; then
    echo "CPU-heavy jobs are running; the coordinator plays machine 0 and must not be loaded. Stop them (your own processes only), then run this again:"
    printf '%s\n' "$heavy"
    echo "$(utc) container restart on the coordinator: REFUSED, CPU-heavy jobs running ($(printf '%s\n' "$heavy" | wc -l | tr -d ' ')); nothing restarted" >> "$LOG"
    return 1
  fi
  if ! kc=$(sh "$KEEPER" check 2>&1); then
    echo "keeper check FAILED: $kc"
    echo "$(utc) container restart on the coordinator: REFUSED, keeper check failed ($(printf '%s\n' "$kc" | head -n 1 | cut -c1-100)); nothing restarted" >> "$LOG"
    return 1
  fi
  notes="$notes; keeper check OK"
  if [ "$(script_procs rp14_final_poller.sh)" -gt 0 ]; then
    started="poller already running (no restart)"
  elif [ "$DRY" = 1 ]; then
    started="DRY: would start $POLLER"
  else
    setsid nohup sh "$POLLER" > /dev/null 2>&1 < /dev/null &
    sleep 2
    if [ "$(script_procs rp14_final_poller.sh)" -gt 0 ]; then started="poller restarted"; else started="poller start FAILED"; fi
  fi
  if grep -q -F -e "finished its windows" "$OPS/m0/interruptions.log" 2> /dev/null; then
    k0="machine 0 finished (keeper 0 not restarted)"
  elif [ "$(script_procs keeper_r14.sh 0)" -gt 0 ]; then
    k0="keeper 0 already running (no restart)"
  elif [ "$DRY" = 1 ]; then
    k0="DRY: would start keeper_r14.sh 0"
  else
    setsid nohup sh "$KEEPER" 0 > /dev/null 2>&1 < /dev/null &
    sleep 2
    if [ "$(script_procs keeper_r14.sh 0)" -gt 0 ]; then k0="keeper 0 restarted"; else k0="keeper 0 start FAILED"; fi
  fi
  line="$(utc) container restart on the coordinator: $notes; $started; $k0"
  echo "$line" >> "$LOG"
  echo "$line"
  case $started$k0 in *FAILED*) return 1 ;; esac
  return 0
}

# ------------------------------------------------------------------------------------------------- self-test
self_test() {
  fake=${RESTORE_SELFTEST_DIR:-$(mktemp -d)}
  mkdir -p "$fake"; rm -rf "$fake/repo"; mkdir -p "$fake/repo/pipeline"
  git -C "$fake/repo" init -q 2> /dev/null
  R=$fake/repo; CL=$R/pipeline/p14_runs/rp14_ops/coordinator.local.log
  # fake poller and keeper: sleepers; the fake keeper's `check` exits with the code in $R/keeper_rc
  printf '#!/bin/sh\nsleep 30\n' > "$R/pipeline/rp14_final_poller.sh"
  printf '#!/bin/sh\nif [ "$1" = check ]; then echo "fake check"; exit "$(cat "%s/keeper_rc")"; fi\nsleep 30\n' "$R" > "$R/pipeline/keeper_r14.sh"
  echo 0 > "$R/keeper_rc"
  git -C "$R" remote add origin https://example.invalid/wrong.git
  t_fail=0
  check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; t_fail=$((t_fail + 1)); fi; }
  stop_fakes() {   # only the fake sleepers this test started (exact argv match; no pkill/pgrep)
    for pd in /proc/[0-9]*; do
      a2=$(tr '\0' '\n' < "$pd/cmdline" 2> /dev/null | sed -n 2p)
      case $a2 in "$R/pipeline/rp14_final_poller.sh"|"$R/pipeline/keeper_r14.sh") kill "${pd#/proc/}" 2> /dev/null ;; esac
    done
  }
  printf 'import sys\nsys.exit(0)\n' > "$R/pipeline/lock_r13.py"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1); rc=$?
  check "restore exits 0 (dry)" "$rc" 0
  check "origin reset" "$(git -C "$R" remote get-url origin)" "$ORIGIN_URL"
  check "one line in coordinator.log" "$(wc -l < "$CL" | tr -d ' ')" 1
  check "line says the poller would be started" "$(grep -c 'DRY: would start .*rp14_final_poller' "$CL")" 1
  check "line says keeper 0 would be started" "$(grep -c 'DRY: would start keeper_r14.sh 0' "$CL")" 1
  check "line says the keeper check passed" "$(grep -c 'keeper check OK' "$CL")" 1
  check "no m0 directory is created" "$([ -e "$R/pipeline/p14_runs/rp14_ops/m0" ] && echo yes || echo no)" no
  check "only the local coordinator log written" "$(ls "$R/pipeline/p14_runs/rp14_ops")" coordinator.local.log
  # a real start of the fake poller and keeper; a second run sees both running and starts neither
  out=$(FCABR_REPO=$R HEAVY_CMD=true sh "$SELF" 2>&1)
  check "fake poller started" "$(printf '%s\n' "$out" | grep -c 'poller restarted')" 1
  check "fake keeper 0 started" "$(printf '%s\n' "$out" | grep -c 'keeper 0 restarted')" 1
  out=$(FCABR_REPO=$R HEAVY_CMD=true sh "$SELF" 2>&1)
  check "second run does not start a second poller" "$(printf '%s\n' "$out" | grep -c 'poller already running')" 1
  check "second run does not start a second keeper 0" "$(printf '%s\n' "$out" | grep -c 'keeper 0 already running')" 1
  stop_fakes; sleep 1
  # machine 0 finished: the keeper is not restarted
  mkdir -p "$R/pipeline/p14_runs/rp14_ops/m0"
  echo "2026-11-05T00:00:00Z machine 0 finished its windows at 120 rows" > "$R/pipeline/p14_runs/rp14_ops/m0/interruptions.log"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1)
  check "finished machine 0: keeper not restarted" "$(printf '%s\n' "$out" | grep -c 'machine 0 finished (keeper 0 not restarted)')" 1
  rm -rf "$R/pipeline/p14_runs/rp14_ops/m0"
  # the keeper check fails: refuse, log, start nothing
  echo 1 > "$R/keeper_rc"; : > "$CL"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1); rc=$?
  check "failed keeper check refuses" "$rc" 1
  check "failed keeper check logged (one line)" "$(grep -c 'REFUSED, keeper check failed' "$CL")" 1
  check "failed keeper check: no start line" "$(grep -c 'DRY: would start' "$CL")" 0
  echo 0 > "$R/keeper_rc"
  # heavy_jobs (the real /proc scan) finds python processes by script name and lists them; other processes do not match
  python3 -c 'import time; time.sleep(30)' exp_selftest_heavy.py &
  h1=$!
  python3 -c 'import time; time.sleep(30)' x/puffer6.py build &
  h2=$!
  python3 -c 'import time; time.sleep(30)' x/puffer6.py info &
  h3=$!
  sleep 1
  hj=$(heavy_jobs)
  check "scan lists the exp_ script" "$(printf '%s\n' "$hj" | grep -c "^$h1 .*exp_selftest_heavy.py")" 1
  check "scan lists puffer6.py build" "$(printf '%s\n' "$hj" | grep -c "^$h2 .*puffer6.py build")" 1
  check "scan ignores puffer6.py info" "$(printf '%s\n' "$hj" | grep -c "^$h3 ")" 0
  kill "$h1" "$h2" "$h3" 2> /dev/null; wait "$h1" "$h2" "$h3" 2> /dev/null
  # a heavy job found: refuse, list it, one log line, nothing started
  : > "$CL"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD="echo 4242 python3 planner_ablation.py" sh "$SELF" 2>&1); rc=$?
  check "heavy job refuses" "$rc" 1
  check "heavy job is listed" "$(printf '%s\n' "$out" | grep -c '^4242 python3 planner_ablation.py')" 1
  check "heavy refusal logged (one line)" "$(wc -l < "$CL" | tr -d ' ')" 1
  check "heavy refusal: no start line" "$(grep -c 'DRY: would start' "$CL")" 0
  # an unfinished git operation refuses
  mkdir -p "$R/.git/rebase-merge"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1); rc=$?
  check "unfinished rebase refuses" "$rc" 1
  rmdir "$R/.git/rebase-merge"
  # a failing lock check refuses and logs
  printf 'import sys\nsys.exit(1)\n' > "$R/pipeline/lock_r13.py"
  : > "$CL"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1); rc=$?
  check "failed lock check refuses" "$rc" 1
  check "failed lock check logged" "$(grep -c 'lock_r13 check FAILED' "$CL")" 1
  printf 'import sys\nsys.exit(0)\n' > "$R/pipeline/lock_r13.py"
  # the final result already recorded: nothing is restarted
  printf '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}\n' > "$R/pipeline/TEST_LOOKS.jsonl"
  out=$(FCABR_REPO=$R DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1); rc=$?
  check "final recorded refuses" "$rc" 1
  # H3b: the final is on origin only (the poller pushed it from its worktree; this clone has not pulled): refuse too
  rm -f "$R/pipeline/TEST_LOOKS.jsonl"; rm -rf "$fake/origin.git" "$fake/o2"
  git init -q --bare "$fake/origin.git" 2> /dev/null
  git -C "$R" config user.name t; git -C "$R" config user.email t@t
  git -C "$R" checkout -q -b main 2> /dev/null || git -C "$R" checkout -q main
  git -C "$R" add pipeline/rp14_final_poller.sh; git -C "$R" commit -q -m base
  git clone -q -b main "$fake/origin.git" "$fake/o2" 2> /dev/null || { git -C "$R" push -q "$fake/origin.git" main 2> /dev/null; git clone -q -b main "$fake/origin.git" "$fake/o2" 2> /dev/null; }
  git -C "$fake/o2" config user.name t; git -C "$fake/o2" config user.email t@t
  mkdir -p "$fake/o2/pipeline"
  printf '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}\n' > "$fake/o2/pipeline/TEST_LOOKS.jsonl"
  git -C "$fake/o2" add -A; git -C "$fake/o2" commit -q -m final; git -C "$fake/o2" push -q origin main 2> /dev/null
  out=$(FCABR_REPO=$R ORIGIN_URL=$fake/origin.git DRY=1 HEAVY_CMD=true sh "$SELF" 2>&1); rc=$?
  check "final recorded on origin only (local TEST_LOOKS.jsonl absent): refuses" "$rc $(printf '%s\n' "$out" | grep -c 'already has its final analysis')" "1 1"
  check "... and the playing clone was not pulled (no TEST_LOOKS.jsonl appeared)" "$([ -e "$R/pipeline/TEST_LOOKS.jsonl" ] && echo present || echo absent)" absent
  stop_fakes
  if [ "$t_fail" -eq 0 ]; then echo "rp14_m0_restore self-test OK (fake directory $fake)"; return 0; fi
  echo "rp14_m0_restore self-test FAILED: $t_fail"; return 1
}

SELF=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
case ${1:-} in
  --self-test) self_test; exit $? ;;
  "") restore; exit $? ;;
  *) echo "usage: rp14_m0_restore.sh [--self-test]"; exit 2 ;;
esac
