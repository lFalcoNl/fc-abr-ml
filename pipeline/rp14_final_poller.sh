#!/bin/sh
# rp14_final_poller.sh - the coordinator's final poller of the R14 browser test (PREREG_R14, stage 4 of PIPELINE_R14.md).
# Every POLL_S seconds (default 20 minutes) it brings in the workers' pushed shards and runs `gate_r14.py final`, which
# scores the one analysis only when all windows are there (otherwise it changes nothing). Operational only.
#
# Differences from rp13_final_poller.sh (each closes an R13 finding):
#   - it NEVER pulls into the playing clone (phase B review H3b: the coordinator plays machine 0 on that clone, and a pull
#     there every 20 minutes changed the harness under the running shard). It fetches (under the gate's git lock) and runs
#     `gate_r14.py final` in a SEPARATE worktree, <repo>/../rp14_final_wt (`git worktree add --detach`, created once and
#     reset to origin/<branch> each cycle), so the playing clone's working tree changes only at the gate's own
#     segment-boundary pull. The worktree borrows the untracked inputs of the playing clone by symlink (realplayer/media,
#     datasets/puffer/*) and the gate runs there with FCABR_REPO, RP14_BRANCH and RP14_GIT_LOCK (the playing clone's lock);
#     the final is skipped, and logged, while the drawn week is not built on this machine (the gate would build it);
#   - the coordinator's lines (launch checklist, rp14_m0_restore.sh, this poller) go to the LOCAL, untracked
#     pipeline/p14_runs/rp14_ops/coordinator.local.log; the poller appends the new lines to coordinator.log IN THE
#     WORKTREE, commits only that file (pathspec commit) under the lock and pushes (retrying after a fetch). Nothing is
#     committed on the playing clone, and a tracked coordinator.log can never collide with a local file in a pull;
#   - it logs the exit status of the sync and of the gate (R13 discarded both: a failed pull was invisible);
#   - it starts no kill and never signals a process (machine 0's keeper is restarted by rp14_m0_restore.sh, not here);
#   - one compact line per cycle, only when the outcome changed, plus a heartbeat line every HEARTBEAT_EVERY cycles.
#
#     setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &      # from the repository root
#     sh pipeline/rp14_final_poller.sh --once        # one cycle, then exit (manual check)
#     sh pipeline/rp14_final_poller.sh --self-test   # fake repository in the scratch directory; touches nothing real
#
# Environment overrides (used by --self-test): FCABR_REPO, POLL_S, HEARTBEAT_EVERY, PULL_CMD, GATE_CMD, FINAL, LOOKS, WT, WEEK.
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
: "${COORD_LOCAL:=$OPS/coordinator.local.log}"  # the coordinator's local, untracked log (all writers append here)
: "${COORD_REL:=pipeline/p14_runs/rp14_ops/coordinator.log}"   # the committed file, written in the worktree only
: "${COORD_OFFSET:=$OPS/.coordinator.offset}"  # lines of COORD_LOCAL already in the committed file
: "${WT:=$(dirname "$R")/rp14_final_wt}"       # the final poller's worktree (<repo>/../rp14_final_wt)
: "${WEEK:=$R/datasets/puffer/windows6_rp14.npz}"
: "${LOOKS:=$WT/pipeline/TEST_LOOKS.jsonl}"    # read in the worktree (= origin), not in the playing clone
: "${LINK_INPUTS:=1}"                          # symlink the playing clone's untracked inputs into the worktree
# the same key order as the gate's result line and the keeper's pattern (keeper_r14.sh FINAL)
: "${FINAL:="\"prereg\": \"PREREG_R14\", \"event\": \"result\", \"kind\": \"rp14\", \"final\": true"}"

utc() { date -u +%FT%TZ; }

# the gate's git lock (gate_r14.py git_lock: <git dir>/r14_git.lock) of the PLAYING clone, shared with the gate's pulls and pushes there
git_dir() { git -C "$R" rev-parse --absolute-git-dir 2> /dev/null || echo "$R/.git"; }
branch() { git -C "$R" branch --show-current; }

# ensure_wt : the worktree exists (created once, detached at origin/<branch>; a lost one is pruned and made again)
ensure_wt() {
  if [ -e "$WT/.git" ]; then return 0; fi
  git -C "$R" worktree prune 2> /dev/null
  git -C "$R" worktree add -q -f --detach "$WT" "origin/$(branch)" > /dev/null 2>&1
}

# link_inputs : the worktree borrows the untracked, git-ignored inputs the final needs from the playing clone: the media
# (their digest is part of the lock check) and the datasets/puffer tables (the drawn week). Never copies, never writes there.
link_inputs() {
  [ "$LINK_INPUTS" = 1 ] || return 0
  li_dir=$WT/realplayer
  if [ -e "$R/realplayer/media" ] && [ ! -e "$WT/realplayer/media" ]; then mkdir -p "$li_dir" && ln -s "$R/realplayer/media" "$WT/realplayer/media"; fi
  mkdir -p "$WT/datasets/puffer"
  for li in "$R"/datasets/puffer/*; do
    [ -e "$li" ] || continue
    li_b=${li##*/}
    [ -e "$WT/datasets/puffer/$li_b" ] || [ -L "$WT/datasets/puffer/$li_b" ] || ln -s "$li" "$WT/datasets/puffer/$li_b"
  done
  return 0
}

# default_pull : bring origin in WITHOUT touching the playing clone's work tree: fetch under the lock, reset the worktree.
default_pull() {
  dp_branch=$(branch)
  ( flock 9; git -C "$R" fetch -q origin "$dp_branch" ) 9> "$(git_dir)/r14_git.lock" > /dev/null 2>&1 || return 1
  ensure_wt || return 2
  git -C "$WT" reset -q --hard "origin/$dp_branch" > /dev/null 2>&1 || return 3
  link_inputs
}
default_gate() {
  if [ ! -f "$WEEK" ]; then echo "the drawn week is not built on this machine yet ($WEEK): final skipped"; return 0; fi
  ( cd "$WT/abr_v2" && FCABR_REPO="$WT" RP14_BRANCH="$(branch)" RP14_GIT_LOCK="$(git_dir)/r14_git.lock" \
      python3 ../pipeline/gate_r14.py final --require-local-shard ) 2>&1
}
: "${COMMIT_COORD:=1}"                          # 0: do not commit coordinator.log (self-test only)
: "${PUSH_WAITS:=0 2 4 8 16}"                  # seconds before each push attempt
: "${PULL_CMD:=default_pull}"
: "${GATE_CMD:=default_gate}"

# commit_coord : append the lines of COORD_LOCAL that the committed coordinator.log lacks to it IN THE WORKTREE, commit only
# that file under the playing clone's git lock and push (HEAD:<branch>); a failed push is retried after a fetch and a reset,
# and the lines are sent again by the next call (the offset moves only after a successful push). The playing clone gets
# no commit and no checkout.
commit_coord() {
  [ "$COMMIT_COORD" = 1 ] || return 0
  [ -f "$COORD_LOCAL" ] || return 0
  (
    flock 9
    cc_branch=$(branch)
    git -C "$R" fetch -q origin "$cc_branch" || exit 0
    ensure_wt || exit 0
    for cc_w in $PUSH_WAITS; do
      sleep "$cc_w"
      git -C "$WT" reset -q --hard "origin/$cc_branch" || exit 0
      cc_off=$(cat "$COORD_OFFSET" 2> /dev/null || echo 0)
      cc_tot=$(wc -l < "$COORD_LOCAL" | tr -d ' ')
      [ "$cc_tot" -gt "$cc_off" ] || exit 0
      mkdir -p "$(dirname "$WT/$COORD_REL")"
      tail -n +$((cc_off + 1)) "$COORD_LOCAL" | head -n $((cc_tot - cc_off)) >> "$WT/$COORD_REL"
      git -C "$WT" add -f -- "$COORD_REL" || exit 0
      git -C "$WT" commit -q -m "RP14 coordinator.log" -m "Co-Authored-By: Claude <noreply@anthropic.com>" -- "$COORD_REL" || exit 0
      if git -C "$WT" push -q origin "HEAD:refs/heads/$cc_branch" > /dev/null 2>&1; then echo "$cc_tot" > "$COORD_OFFSET"; exit 0; fi
      git -C "$R" fetch -q origin "$cc_branch" > /dev/null 2>&1
    done
  ) 9> "$(git_dir)/r14_git.lock" > /dev/null 2>&1
  return 0
}

log_c() {
  mkdir -p "$(dirname "$COORD_LOCAL")" && echo "$(utc) final poller: $*" >> "$COORD_LOCAL"
  commit_coord
}

final_recorded() { [ -f "$LOOKS" ] && grep -q -F -e "$FINAL" "$LOOKS"; }

# one cycle: sync the worktree, gate, then the log line. Sets $cycle_key (what the outcome was) for the caller. A failed
# sync (no fetch, no worktree) skips the gate: it would score a stale tree.
cycle() {
  $PULL_CMD
  c_pull=$?
  if [ "$c_pull" -ne 0 ] && [ "$PULL_CMD" = default_pull ]; then
    c_out="sync of the final worktree failed; gate not run"
    c_gate=-
  else
    c_out=$($GATE_CMD)
    c_gate=$?
  fi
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
  fake=${POLLER_SELFTEST_DIR:-$(mktemp -d)}
  mkdir -p "$fake"; rm -rf "$fake/repo"
  mkdir -p "$fake/repo/pipeline" "$fake/repo/abr_v2"
  git -C "$fake/repo" init -q 2> /dev/null
  R=$fake/repo; OPS=$R/pipeline/p14_runs/rp14_ops; COORD_LOCAL=$OPS/coordinator.local.log; COORD_LOG=$COORD_LOCAL
  LOOKS=$R/pipeline/TEST_LOOKS.jsonl; WT=$fake/rp14_final_wt; COORD_OFFSET=$OPS/.coordinator.offset
  POLL_S=0; HEARTBEAT_EVERY=100; COMMIT_COORD=0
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
  check "only the local coordinator log in the ops directory" "$(ls "$OPS")" "coordinator.local.log"
  check "no m0 directory created" "$([ -e "$OPS/m0" ] && echo yes || echo no)" no
  # the final pattern is the gate's key order (a different order would never stop the poller)
  : > "$LOOKS"; printf '%s\n' '{"event": "result", "prereg": "PREREG_R14", "kind": "rp14", "final": true}' >> "$LOOKS"
  final_recorded && r=yes || r=no; check "different key order does not match (gate must keep the order)" "$r" no

  # H3b (phase B review): the poller never pulls into the playing clone. Real git: a bare origin, the playing clone, a second clone
  rm -rf "$fake/origin.git" "$fake/repo2" "$fake/rp14_final_wt" "$fake/other" "$fake/week.npz"
  git init -q --bare "$fake/origin.git" 2> /dev/null
  git clone -q "$fake/origin.git" "$fake/repo2" 2> /dev/null
  git -C "$fake/repo2" config user.name t; git -C "$fake/repo2" config user.email t@t
  git -C "$fake/repo2" checkout -q -b main 2> /dev/null
  echo seed > "$fake/repo2/seed.txt"; git -C "$fake/repo2" add seed.txt; git -C "$fake/repo2" commit -q -m seed
  git -C "$fake/repo2" push -q -u origin main 2> /dev/null
  git clone -q -b main "$fake/origin.git" "$fake/other" 2> /dev/null
  git -C "$fake/other" config user.name t; git -C "$fake/other" config user.email t@t
  R=$fake/repo2; OPS=$R/pipeline/p14_runs/rp14_ops; COORD_LOCAL=$OPS/coordinator.local.log; COORD_LOG=$COORD_LOCAL
  COORD_OFFSET=$OPS/.coordinator.offset; WT=$fake/rp14_final_wt; LOOKS=$WT/pipeline/TEST_LOOKS.jsonl; WEEK=$fake/week.npz
  LINK_INPUTS=1; COMMIT_COORD=1; PUSH_WAITS="0 0"; PULL_CMD=default_pull; GATE_CMD=default_gate
  mkdir -p "$R/pipeline" "$R/realplayer/media" "$R/datasets/puffer"
  echo m > "$R/realplayer/media/a.bin"; echo w > "$R/datasets/puffer/windows6_rp14.npz"      # untracked inputs of the playing clone
  echo dirty > "$R/dirty.txt"; git -C "$R" add dirty.txt          # a staged file that is not ours must stay staged
  head_before=$(git -C "$R" rev-parse HEAD)
  echo "new harness code" > "$fake/other/harness_new.py"; git -C "$fake/other" add harness_new.py; git -C "$fake/other" commit -q -m "a harness change"
  git -C "$fake/other" push -q origin main 2> /dev/null
  default_pull; check "default_pull succeeds (fetch under the lock, worktree created and reset)" "$?" 0
  check "the pushed change is in the worktree" "$(cat "$WT/harness_new.py" 2> /dev/null)" "new harness code"
  check "H3b: the playing clone's work tree does not change (HEAD the same, the pushed file absent)" "$(git -C "$R" rev-parse HEAD) $([ -e "$R/harness_new.py" ] && echo present || echo absent)" "$head_before absent"
  check "the worktree is a registered git worktree" "$(git -C "$R" worktree list | grep -c rp14_final_wt)" 1
  check "the untracked media and the week table are borrowed by symlink" "$([ -L "$WT/realplayer/media" ] && [ -L "$WT/datasets/puffer/windows6_rp14.npz" ] && echo linked)" linked
  # the gate runs in the worktree, with the worktree as repository, the branch and the playing clone's lock
  mkdir -p "$fake/other/abr_v2" "$fake/other/pipeline"
  printf 'import os, sys\nprint(os.getcwd(), os.environ["FCABR_REPO"], os.environ["RP14_BRANCH"], os.environ["RP14_GIT_LOCK"], *sys.argv[1:])\n' > "$fake/other/pipeline/gate_r14.py"
  : > "$fake/other/abr_v2/.keep"
  git -C "$fake/other" add -A; git -C "$fake/other" commit -q -m "fake gate"; git -C "$fake/other" push -q origin main 2> /dev/null
  default_pull
  : > "$WEEK"
  check "default_gate runs gate_r14.py final in the worktree (cwd, FCABR_REPO, branch, lock)" "$(default_gate)" \
    "$WT/abr_v2 $WT main $(git_dir)/r14_git.lock final --require-local-shard"
  rm -f "$WEEK"
  check "the final is skipped while the drawn week is not built here" "$(default_gate | cut -c1-35)" "the drawn week is not built on this"
  : > "$WEEK"
  # the coordinator's lines: local file -> committed coordinator.log IN THE WORKTREE, pathspec commit, pushed
  log_c "first line"
  check "the coordinator line is on origin/main" "$(git -C "$fake/origin.git" show main:pipeline/p14_runs/rp14_ops/coordinator.log 2> /dev/null | grep -c 'first line')" 1
  check "the commit touches only coordinator.log" "$(git -C "$fake/origin.git" show --name-only --format= main | tr '\n' ' ')" "pipeline/p14_runs/rp14_ops/coordinator.log "
  log_c "second line"
  check "the next call appends only the new line (no duplicate)" "$(git -C "$fake/origin.git" show main:pipeline/p14_runs/rp14_ops/coordinator.log | wc -l | tr -d ' ') $(git -C "$fake/origin.git" show main:pipeline/p14_runs/rp14_ops/coordinator.log | grep -c 'first line')" "2 1"
  check "H3b: no commit and no tracked coordinator.log on the playing clone (HEAD the same, no committed file, staged file still staged)" \
    "$(git -C "$R" rev-parse HEAD) $(git -C "$R" ls-files pipeline/p14_runs | wc -l | tr -d ' ') $(git -C "$R" diff --cached --name-only)" "$head_before 0 dirty.txt"
  check "the local log keeps both lines" "$(wc -l < "$COORD_LOCAL" | tr -d ' ')" 2
  # a failed push keeps the lines for the next call (the offset moves only after a push)
  git -C "$R" remote set-url origin "$fake/nowhere.git"
  log_c "while origin is gone"
  check "origin gone: the offset did not move" "$(cat "$COORD_OFFSET")" 2
  git -C "$R" remote set-url origin "$fake/origin.git"
  log_c "origin is back"
  check "the lines of the outage arrive with the next successful call" "$(git -C "$fake/origin.git" show main:pipeline/p14_runs/rp14_ops/coordinator.log | grep -c 'while origin is gone\|origin is back')" 2
  # the whole poller with the real sync: a fake gate that commits and pushes its result from the worktree (as the real final does)
  git -C "$R" reset -q dirty.txt 2> /dev/null; rm -f "$R/dirty.txt"
  fake_gate() {
    if [ "$n_cycle" -ge 2 ]; then
      printf '%s\n' '{"prereg": "PREREG_R14", "event": "result", "kind": "rp14", "final": true}' >> "$LOOKS"
      git -C "$WT" add -f pipeline/TEST_LOOKS.jsonl; git -C "$WT" commit -q -m final; git -C "$WT" push -q origin HEAD:refs/heads/main
    fi
    echo same
  }
  GATE_CMD=fake_gate
  run_poller
  check "the poller stops when the final is on origin (read in the worktree)" "$(git -C "$fake/origin.git" show main:pipeline/TEST_LOOKS.jsonl | grep -c '"final": true')" 1
  check "... and the playing clone still has not moved" "$(git -C "$R" rev-parse HEAD)" "$head_before"
  # a failed sync skips the gate (it would score a stale tree)
  : > "$COORD_LOCAL"; echo 0 > "$COORD_OFFSET"; COMMIT_COORD=0; PULL_CMD=default_pull; GATE_CMD=fake_gate
  git -C "$R" remote set-url origin "$fake/nowhere.git"
  n_cycle=1; prev_key=""; cycle
  check "a failed fetch is logged as such and the gate does not run" "$cycle_key" "pull=1 gate=- sync of the final worktree failed; gate not run"
  git -C "$R" remote set-url origin "$fake/origin.git"
  COMMIT_COORD=1
  # the commit waits for a held r14_git.lock (the gate's lock)
  ( flock 9; sleep 3 ) 9> "$(git_dir)/r14_git.lock" &
  lk=$!
  sleep 1
  t0=$(date +%s); log_c "lock test"; t1=$(date +%s)
  wait "$lk"
  [ $((t1 - t0)) -ge 1 ] && r=waited || r=no_wait; check "commit_coord waits for the gate's git lock" "$r" waited
  check "the locked commit reached origin" "$(git -C "$fake/origin.git" show main:pipeline/p14_runs/rp14_ops/coordinator.log | grep -c 'lock test')" 1
  if [ "$t_fail" -eq 0 ]; then echo "rp14_final_poller self-test OK (fake directory $fake)"; return 0; fi
  echo "rp14_final_poller self-test FAILED: $t_fail"; return 1
}

case ${1:-} in
  --self-test) self_test; exit $? ;;
  --once) n_cycle=1; prev_key=""; cycle; echo "$cycle_key"; exit 0 ;;
  "") run_poller; exit 0 ;;
  *) echo "usage: rp14_final_poller.sh [--once | --self-test]"; exit 2 ;;
esac
