#!/bin/sh
# rp14_status.sh - coordinator status of the R14 browser test (PREREG_R14). COUNTS ONLY: it never prints the content of a
# row, a log or a shard. Successor of rp13_status.sh with these changes:
#   - M, PUSH_EVERY and the window count come from gate_r14.py (R13's script read only MACHINES);
#   - paths are p14_runs/sealed_rp14 and p14_runs/rp14_ops;
#   - it shows the age of each worker's COMMITTED heartbeat (the gate copies the local mK/heartbeat to mK/committed/heartbeat
#     under its git lock with each shard commit); because it is committed only at segment ends, an age below one segment
#     (60 windows on 8 lanes, about 3 h at M = 50) is normal, not a dead keeper;
#   - the progress of each shard in whole segments, the oldest shard, and the final-result count;
#   - the process counts come from a /proc scan (no `ps | grep`, no pgrep -f); it signals nothing;
#   - no per-session workflow journal lines (they were specific to one session directory).
#
#     sh pipeline/rp14_status.sh              # from any directory (reads origin/main; one `git fetch`)
#     sh pipeline/rp14_status.sh --self-test  # fake repository and fake origin in the scratch directory
#
# Environment: STATUS_REF (default origin/main), FCABR_REPO, SKIP_FETCH=1.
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

# const NAME : the integer assigned to NAME at the start of a line of the gate (MACHINES = 12 ... comment)
gate_const() { grep -E "^$1 *=" "$GATE" | head -n 1 | sed 's/^[A-Za-z_]* *= *\([0-9*A-Za-z_ ]*\).*/\1/' | tr -d ' '; }

status() {
  R=$(find_repo) || { echo "rp14_status: repository root not found"; return 1; }
  cd "$R" || return 1
  REF=${STATUS_REF:-origin/main}
  GATE=$R/pipeline/gate_r14.py
  echo "UTC $(date -u +%FT%TZ)   UTC+2 $(TZ=Etc/GMT-2 date '+%F %T')"
  echo "origin: $(git remote get-url origin 2> /dev/null)   branch: $(git branch --show-current)   HEAD: $(git rev-parse --short HEAD)"
  if [ "${SKIP_FETCH:-0}" != 1 ]; then   # M4: the fetch takes the gate's git lock (a concurrent pull could fail on a ref lock)
    gd=$(git rev-parse --absolute-git-dir 2> /dev/null || echo "$R/.git")
    ( flock 9; git fetch -q origin "$(git branch --show-current)" ) 2> /dev/null 9> "$gd/r14_git.lock" || echo "WARNING: git fetch origin failed"
  fi
  echo "$REF: $(git log "$REF" --oneline -1 | cut -c1-90)"
  M=$(gate_const MACHINES); N=$(gate_const RP_WINDOWS)
  case $M in ''|*[!0-9]*) echo "WARNING: MACHINES is not a plain integer in $GATE ('$M')"; return 1 ;; esac
  case $N in ''|*[!0-9]*) N=6000 ;; esac
  per=$((N / M))
  PE=$(gate_const PUSH_EVERY)
  case $PE in
    *'*MACHINES') seg=${PE%\*MACHINES} ;;                      # 50*MACHINES: windows per machine per segment
    ''|*[!0-9]*) seg=0 ;;
    *) seg=$((PE / M)) ;;                                      # PUSH_EVERY = 3000 with M = 50: 60
  esac
  case $seg in ''|*[!0-9]*|0) seg=60 ;; esac
  total=0; present=0; missing=""; counts=""; oldest=""; now=$(date +%s)
  k=0
  while [ "$k" -lt "$M" ]; do
    f=pipeline/p14_runs/sealed_rp14/shards/m$k.jsonl
    if git cat-file -e "$REF:$f" 2> /dev/null; then
      n=$(git show "$REF:$f" | wc -l | tr -d ' ')
      present=$((present + 1)); total=$((total + n)); counts="$counts m$k=$n"
    else
      missing="$missing $k"
    fi
    k=$((k + 1))
  done
  echo "windows pushed: $total / $N   shards: $present / $M   windows per machine: $per (segments of $seg: $((per / seg)))"
  echo "rows per shard:$counts"
  echo "workers without a shard yet:$missing"
  # committed heartbeats: the first field is the keeper's UTC time at its last tick before that segment's push
  hb=""; k=0
  while [ "$k" -lt "$M" ]; do
    h=$(git show "$REF:pipeline/p14_runs/rp14_ops/m$k/committed/heartbeat" 2> /dev/null | head -n 1 | cut -d' ' -f1)
    if [ -n "$h" ]; then
      t=$(date -u -d "$h" +%s 2> /dev/null) && hb="$hb m$k=$(( (now - t) / 60 ))min"
    fi
    k=$((k + 1))
  done
  echo "age of committed heartbeats (pushed with each shard, so up to one segment old is normal):${hb:- none yet}"
  # machine 0 is played by this clone: its LOCAL heartbeat is rewritten every keeper tick (2 min); older than 10 min = dead keeper
  lh=$(head -n 1 pipeline/p14_runs/rp14_ops/m0/heartbeat 2> /dev/null | cut -d' ' -f1)
  if [ -n "$lh" ] && lt=$(date -u -d "$lh" +%s 2> /dev/null); then
    la=$(( (now - lt) / 60 ))
    if [ "$la" -gt 10 ]; then ls="STALE: the keeper of machine 0 is dead"; else ls=ok; fi
    echo "local heartbeat of machine 0 (this clone): ${la}min old ($ls)"
  else
    echo "local heartbeat of machine 0 (this clone): none"
  fi
  echo "coordinator.log lines on $REF: $(git show "$REF:pipeline/p14_runs/rp14_ops/coordinator.log" 2> /dev/null | wc -l | tr -d ' ')"
  echo "final RP14 result on $REF: $(git show "$REF:pipeline/TEST_LOOKS.jsonl" 2> /dev/null | grep -c '"kind": "rp14", "final": true')"
  echo "poller processes: $(script_procs rp14_final_poller.sh)   keeper processes here (machine 0 plays on this clone, expect 1 until it finishes): $(script_procs keeper_r14.sh)   shard processes: $(script_procs gate_r14.py shard)"
  echo "disk: $(df -h / | tail -1 | awk '{print $4" free, "$5" used"}')"
  [ -f pipeline/p14_runs/rp14_ops/coordinator.local.log ] && echo "local coordinator log tail: $(tail -n 2 pipeline/p14_runs/rp14_ops/coordinator.local.log | tr '\n' ' ' | cut -c1-200)"
  return 0
}

# ------------------------------------------------------------------------------------------------- self-test
self_test() {
  fake=${STATUS_SELFTEST_DIR:-$(mktemp -d)}
  mkdir -p "$fake"; rm -rf "$fake/origin.git" "$fake/work"
  git init -q --bare "$fake/origin.git" 2> /dev/null
  git clone -q "$fake/origin.git" "$fake/work" 2> /dev/null
  cd "$fake/work" || return 1
  git checkout -q -b main 2> /dev/null
  git config user.name t; git config user.email t@t
  mkdir -p pipeline/p14_runs/sealed_rp14/shards pipeline/p14_runs/rp14_ops/m0 pipeline/p14_runs/rp14_ops/m2
  : > pipeline/lock_r13.py
  printf 'MACHINES = 3\nPUSH_EVERY = 50 * MACHINES\nRP_WINDOWS = 600\n' > pipeline/gate_r14.py
  printf '{"i": 0}\n{"i": 3}\n{"i": 6}\n' > pipeline/p14_runs/sealed_rp14/shards/m0.jsonl
  printf '{"i": 2}\n' > pipeline/p14_runs/sealed_rp14/shards/m2.jsonl
  hb=$(date -u -d '90 minutes ago' +%FT%TZ)
  mkdir -p pipeline/p14_runs/rp14_ops/m0/committed
  printf '%s rows=3 built=1 restarts_without_progress=0\n' "$hb" > pipeline/p14_runs/rp14_ops/m0/committed/heartbeat     # the gate's snapshot (tracked)
  printf '{"prereg": "PREREG_R14", "event": "logged", "kind": "rp14"}\n' > pipeline/TEST_LOOKS.jsonl
  printf '2026-11-04T00:00:00Z started\n' > pipeline/p14_runs/rp14_ops/coordinator.log
  git add -A && git commit -q -m fake && git push -q -u origin main 2> /dev/null
  printf '%s rows=3 built=1 restarts_without_progress=0\n' "$hb" > pipeline/p14_runs/rp14_ops/m0/heartbeat                  # the keeper's local file (untracked)
  out=$(FCABR_REPO=$fake/work STATUS_REF=origin/main sh "$SELF" 2>&1)
  t_fail=0
  check() { if printf '%s\n' "$out" | grep -q -F -e "$2"; then echo "ok   $1"; else echo "FAIL $1: '$2' not in output"; t_fail=$((t_fail + 1)); fi; }
  check "windows and shards counted" "windows pushed: 4 / 600   shards: 2 / 3   windows per machine: 200 (segments of 50: 4)"
  check "local heartbeat of machine 0 shown with its age" "local heartbeat of machine 0 (this clone): 90min old (STALE"
  check "rows per shard" "rows per shard: m0=3 m2=1"
  check "missing worker listed" "workers without a shard yet: 1"
  check "heartbeat age (90 min, +-1) from the committed snapshot" "m0=9"
  check "no final result yet" "final RP14 result on origin/main: 0"
  check "coordinator.log counted (committed by the poller's worktree)" "coordinator.log lines on origin/main: 1"
  # the output never carries row content
  if printf '%s\n' "$out" | grep -q '"i"'; then echo "FAIL output shows row content"; t_fail=$((t_fail + 1)); else echo "ok   no row content printed"; fi
  printf '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}\n' >> pipeline/TEST_LOOKS.jsonl
  git commit -q -am final && git push -q origin main 2> /dev/null
  out=$(FCABR_REPO=$fake/work STATUS_REF=origin/main sh "$SELF" 2>&1)
  check "final result counted" "final RP14 result on origin/main: 1"
  # M = 50 and PUSH_EVERY = 3000 (the owner's layout): 120 windows per machine, segments of 60
  printf 'MACHINES = 50\nPUSH_EVERY = 3000\nRP_WINDOWS = 6000\n' > pipeline/gate_r14.py; git commit -q -am m50 && git push -q origin main 2> /dev/null
  printf '%s rows=3\n' "$(date -u -d '3 minutes ago' +%FT%TZ)" > pipeline/p14_runs/rp14_ops/m0/heartbeat
  out=$(FCABR_REPO=$fake/work STATUS_REF=origin/main sh "$SELF" 2>&1)
  check "M = 50: shards out of 50, 120 per machine, segments of 60" "shards: 2 / 50   windows per machine: 120 (segments of 60: 2)"
  check "fresh local heartbeat is ok" "local heartbeat of machine 0 (this clone): 3min old (ok)"
  # a non-integer MACHINES is reported, not guessed
  printf 'MACHINES = None\n' > pipeline/gate_r14.py; git commit -q -am bad && git push -q origin main 2> /dev/null
  out=$(FCABR_REPO=$fake/work STATUS_REF=origin/main sh "$SELF" 2>&1)
  check "non-integer MACHINES reported" "WARNING: MACHINES is not a plain integer"
  if [ "$t_fail" -eq 0 ]; then echo "rp14_status self-test OK (fake directory $fake)"; return 0; fi
  echo "rp14_status self-test FAILED: $t_fail"; return 1
}

SELF=$(cd "$(dirname "$0")" && pwd)/$(basename "$0")
case ${1:-} in
  --self-test) self_test; exit $? ;;
  "") status; exit $? ;;
  *) echo "usage: rp14_status.sh [--self-test]"; exit 2 ;;
esac
