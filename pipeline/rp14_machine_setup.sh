#!/bin/sh
# rp14_machine_setup.sh - set up a worker machine for the R14 browser test (PREREG_R14; stage 4 of PIPELINE_R14.md).
# Operational only and idempotent; 45-60 minutes. Successor of rp13_machine_setup.sh:
#   - RP9's machine setup first (mahimahi f1346c3, the pinned packages, the media, Chromium 141.0.7390.37 restored from
#     the repository, RP9's lock checks); then EVERY lock including R14.lock (rp13 stopped at lock_r13);
#   - the pinned Chromium is verified by sha256 again at the end (the platform once altered it after a restart);
#   - R14 rows, the keeper's local logs and the machine logs are kept out of git through
#     $(git rev-parse --git-path info/exclude) (works in a clone and in a worktree). Phase B review M4: the keeper's and
#     the lanes' files (mK/heartbeat, mK/interruptions.log, mK/lane_failures.log, mK/chrome.sha256, mK/environment.json) and the coordinator's
#     local log are LOCAL and untracked; the gate copies a snapshot of them to mK/committed/<name> under its git lock and
#     commits that (`git add -f`), so a pull's autostash never meets a file somebody is appending to. rp14_ops/LAUNCH is
#     tracked (the launch checklist commits it);
#   - the R14 harness tests (realplayer14/tests: test_play14.py, test_session14.py) replace RP13's; the Fugu and TCP_INFO checks of R13 are kept;
#   - no sealed data is read by any step; T4: it is safe BEFORE the freeze (no R14.lock, no draw, no week cache needed: the
#     lock_r14 check is skipped while pipeline/R14.lock is absent and done after LAUNCH), and it never builds the drawn week
#     (the coordinator builds and commits it once: gate_r14.py build-cache; workers run `keeper_r14.sh install-cache`).
#
#     sh pipeline/rp14_machine_setup.sh            # from the repository root; prints "RP14 machine setup OK" at the end
#     sh pipeline/rp14_machine_setup.sh --plan     # print the steps that would run and the exclude lines; run nothing
#     sh pipeline/rp14_machine_setup.sh --self-test  # exercise the exclude step and the plan in a fake repository
#
# Written to pass `dash -n`; shellcheck was not available when this file was written (not verified with it).

CHROME=/opt/pw-browsers/chromium-1194/chrome-linux/chrome
CHROME_SHA=85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95       # rp9_machine_setup.sh:40, keeper_r14.sh
LOCKS="lock6 lock7 lock8 lock8d lock9 lock_rp9 lock_rp10 lock_s11 lock_r13 lock_r14"

# the lines that keep R14's local state out of git (the gate force-adds what it commits)
exclude_lines() {
  printf '%s\n' \
    'pipeline/p14_runs/sealed_rp14/rows.jsonl' \
    'pipeline/p14_runs/sealed_rp14/rows.jsonl.logs.jsonl.gz' \
    'pipeline/p14_runs/sealed_rp14/*.tmp*' \
    'pipeline/p14_runs/rp14_ops/m*/gate_run.log' \
    'pipeline/p14_runs/rp14_ops/m*/keeper.out' \
    'pipeline/p14_runs/rp14_ops/m*/cleanup.log' \
    'pipeline/p14_runs/rp14_ops/m*/dry.log' \
    'pipeline/p14_runs/rp14_ops/m*/lane_failures.log' \
    'pipeline/p14_runs/rp14_ops/m*/interruptions.log' \
    'pipeline/p14_runs/rp14_ops/m*/heartbeat' \
    'pipeline/p14_runs/rp14_ops/m*/chrome.sha256' \
    'pipeline/p14_runs/rp14_ops/m*/environment.json' \
    'pipeline/p14_runs/rp14_ops/coordinator.local.log' \
    'pipeline/p14_runs/rp14_ops/.coordinator.offset'
}

# add_excludes FILE : append every line of exclude_lines that FILE does not have yet (idempotent, line by line);
# prints how many lines it added
add_excludes() {
  ae_file=$1
  mkdir -p "$(dirname "$ae_file")"
  touch "$ae_file"
  ae_added=0
  ae_all=$(exclude_lines)
  while IFS= read -r ae_line; do
    [ -n "$ae_line" ] || continue
    if ! grep -q -x -F -e "$ae_line" "$ae_file"; then
      printf '%s\n' "$ae_line" >> "$ae_file"
      ae_added=$((ae_added + 1))
    fi
  done << EOF
$ae_all
EOF
  echo "$ae_added"
}

setup() {
  set -e
  R=$(cd "$(dirname "$0")/.." && pwd)
  cd "$R"
  sh pipeline/rp9_machine_setup.sh
  for l in $LOCKS; do
    # T4 pre-setup: while the freeze is pending there is no R14.lock (and no draw, no week cache) on main; lock_r14's check
    # is then done by the post-LAUNCH verification (RP14_WORKER.md section 2) and by the keeper before every (re)start.
    if [ "$l" = lock_r14 ] && [ ! -f pipeline/R14.lock ]; then
      echo "pipeline/R14.lock absent (freeze pending): lock_r14 check deferred to the post-LAUNCH verification"
      continue
    fi
    python3 "pipeline/$l.py" check
  done
  add_excludes "$(git rev-parse --git-path info/exclude)" > /dev/null
  git config user.name > /dev/null 2>&1 || git config user.name "Claude"
  git config user.email > /dev/null 2>&1 || git config user.email "noreply@anthropic.com"
  echo "$CHROME_SHA  $CHROME" | sha256sum -c --quiet -
  python3 -c "import sys; sys.path.insert(0, 'pipeline/tests13'); import test_fugu13 as t; t.test_dp_matches_puffer_cc(); t.test_raw_input_matches_training_rows()"
  python3 -c "import sys, socket; sys.path.insert(0, 'realplayer14'); import tcpinfo; s = socket.socket(); s.bind(('127.0.0.1', 0)); s.listen(1); c = socket.create_connection(s.getsockname()); a, _ = s.accept(); a.sendall(b'x' * 100000); import time; time.sleep(0.2); t = tcpinfo.read(a); assert t and t['cwnd'] > 0, t"
  (cd abr_v2 && python3 -m pytest -q -p no:warnings ../realplayer14/tests/test_play14.py ../realplayer14/tests/test_session14.py)
  echo "RP14 machine setup OK"
}

plan() {
  echo "1. sh pipeline/rp9_machine_setup.sh"
  for l in $LOCKS; do echo "2. python3 pipeline/$l.py check"; done
  echo "   (lock_r14 only when pipeline/R14.lock exists: a pre-freeze pre-setup defers it; no draw table or week cache is read or built)"
  echo "3. exclude lines ($(exclude_lines | wc -l | tr -d ' ')):"; exclude_lines | sed 's/^/     /'
  echo "4. git identity if unset; 5. sha256 of $CHROME == $CHROME_SHA"
  echo "6. Fugu tests (pipeline/tests13), TCP_INFO probe (realplayer14/tcpinfo.py), realplayer14/tests/test_play14.py and test_session14.py"
}

self_test() {
  fake=${SETUP_SELFTEST_DIR:-$(mktemp -d)}
  mkdir -p "$fake"
  git -C "$fake" init -q 2> /dev/null
  t_fail=0
  check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; t_fail=$((t_fail + 1)); fi; }
  n=$(exclude_lines | wc -l | tr -d ' ')
  check "exclude_lines has 14 lines" "$n" 14
  check "the committed coordinator.log, the committed/ snapshots and LAUNCH are not excluded" "$(exclude_lines | grep -c 'final_poller.log\|rp14_ops/coordinator.log\|committed\|LAUNCH')" 0
  ex=$(git -C "$fake" rev-parse --git-path info/exclude)
  case $ex in /*) ;; *) ex=$fake/$ex ;; esac
  check "first add_excludes adds every line" "$(add_excludes "$ex")" "$n"
  check "second add_excludes adds none (idempotent)" "$(add_excludes "$ex")" 0
  printf 'something/else\n' >> "$ex"
  check "an unrelated existing line is kept" "$(grep -c '^something/else$' "$ex")" 1
  # git ignores the excluded paths but not the ones the gate commits
  mkdir -p "$fake/pipeline/p14_runs/sealed_rp14/shards" "$fake/pipeline/p14_runs/rp14_ops/m3"
  : > "$fake/pipeline/p14_runs/sealed_rp14/rows.jsonl"
  : > "$fake/pipeline/p14_runs/sealed_rp14/shards/m3.jsonl"
  : > "$fake/pipeline/p14_runs/rp14_ops/m3/gate_run.log"
  : > "$fake/pipeline/p14_runs/rp14_ops/m3/interruptions.log"
  : > "$fake/pipeline/p14_runs/rp14_ops/m3/heartbeat"
  : > "$fake/pipeline/p14_runs/rp14_ops/m3/lane_failures.log"
  mkdir -p "$fake/pipeline/p14_runs/rp14_ops/m3/committed"
  : > "$fake/pipeline/p14_runs/rp14_ops/m3/committed/heartbeat"
  : > "$fake/pipeline/p14_runs/rp14_ops/m3/chrome.sha256"
  : > "$fake/pipeline/p14_runs/rp14_ops/coordinator.local.log"
  : > "$fake/pipeline/p14_runs/rp14_ops/coordinator.log"
  : > "$fake/pipeline/p14_runs/rp14_ops/LAUNCH"
  check "M4: rows.jsonl, gate_run.log, lane_failures.log, interruptions.log, heartbeat, chrome.sha256 and the local coordinator log are ignored (7)" "$(git -C "$fake" status --short --ignored -uall | grep -c '^!!' | tr -d ' ')" 7
  check "the shard, the committed/ snapshot, coordinator.log and LAUNCH stay visible to git (4)" "$(git -C "$fake" status --short -uall | grep -c 'm3.jsonl\|committed/heartbeat\|rp14_ops/coordinator.log\|rp14_ops/LAUNCH')" 4
  # the plan lists every lock script, with R14.lock after R13.lock, and the Chromium check
  p=$(plan)
  check "plan checks lock_r13 then lock_r14" "$(printf '%s\n' "$p" | grep 'lock_r1[34].py check' | sed 's/.*pipeline.\(lock_r1[34]\).*/\1/' | tr '\n' ' ')" "lock_r13 lock_r14 "
  check "plan names the pinned Chromium" "$(printf '%s\n' "$p" | grep -c "$CHROME_SHA")" 1
  # the locks the gate checks (gate_r14.py LOCKS) must equal this list, when the gate is next to this script
  g=$(cd "$(dirname "$0")" && pwd)/gate_r14.py
  if [ -f "$g" ]; then
    gl=$(python3 -c "
import re, sys
s = open(sys.argv[1]).read()
m = re.search(r'^LOCKS = \(([^)]*)\)', s, re.S | re.M)
print(' '.join(x.strip(' \"\n').removesuffix('.py') for x in m.group(1).replace('\n', ' ').split(',') if x.strip(' \n')))" "$g")
    check "setup lock list equals gate_r14.py LOCKS" "$gl" "$LOCKS"
  else
    echo "skip gate_r14.py LOCKS comparison (no gate_r14.py next to this script)"
  fi
  if [ "$t_fail" -eq 0 ]; then echo "rp14_machine_setup self-test OK (fake directory $fake)"; return 0; fi
  echo "rp14_machine_setup self-test FAILED: $t_fail"; return 1
}

case ${1:-} in
  --self-test) self_test; exit $? ;;
  --plan) plan; exit 0 ;;
  "") setup ;;
  *) echo "usage: rp14_machine_setup.sh [--plan | --self-test]"; exit 2 ;;
esac
