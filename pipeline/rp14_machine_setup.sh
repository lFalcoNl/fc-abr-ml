#!/bin/sh
# rp14_machine_setup.sh - set up a worker machine for the R14 browser test (PREREG_R14; stage 4 of PIPELINE_R14.md).
# Operational only and idempotent; 45-60 minutes. Successor of rp13_machine_setup.sh:
#   - RP9's machine setup first (mahimahi f1346c3, the pinned packages, the media, Chromium 141.0.7390.37 restored from
#     the repository, RP9's lock checks); then EVERY lock including R14.lock (rp13 stopped at lock_r13);
#   - the pinned Chromium is verified by sha256 again at the end (the platform once altered it after a restart);
#   - R14 rows, the keeper's local logs and the machine logs are kept out of git through
#     $(git rev-parse --git-path info/exclude) (works in a clone and in a worktree). The gate commits only its shards,
#     mK/interruptions.log and mK/heartbeat (`git add -f`); the heartbeat is NOT excluded (the gate commits it with each
#     shard, PIPELINE_R14 section 2.2 change 5);
#   - the R14 harness tests (realplayer14/tests: test_play14.py, test_session14.py) replace RP13's; the Fugu and TCP_INFO checks of R13 are kept;
#   - no sealed data is read by any step.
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
    'pipeline/p14_runs/rp14_ops/final_poller.log'
}

# add_excludes FILE : append every line of exclude_lines that FILE does not have yet (idempotent, line by line);
# prints how many lines it added
add_excludes() {
  ae_file=$1
  mkdir -p "$(dirname "$ae_file")"
  touch "$ae_file"
  ae_added=0
  for ae_i in 1 2 3 4 5 6 7 8; do
    ae_line=$(exclude_lines | sed -n "${ae_i}p")
    if ! grep -q -x -F -e "$ae_line" "$ae_file"; then
      printf '%s\n' "$ae_line" >> "$ae_file"
      ae_added=$((ae_added + 1))
    fi
  done
  echo "$ae_added"
}

setup() {
  set -e
  R=$(cd "$(dirname "$0")/.." && pwd)
  [ -f "$R/pipeline/lock_r13.py" ] || R=$(cd "$(dirname "$0")/../.." && pwd)        # run from pipeline/r14/ before the move
  cd "$R"
  sh pipeline/rp9_machine_setup.sh
  for l in $LOCKS; do
    lp=pipeline/$l.py; [ -f "$lp" ] || lp=pipeline/r14/$l.py
    python3 "$lp" check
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
  echo "3. exclude lines ($(exclude_lines | wc -l | tr -d ' ')):"; exclude_lines | sed 's/^/     /'
  echo "4. git identity if unset; 5. sha256 of $CHROME == $CHROME_SHA"
  echo "6. Fugu tests (pipeline/tests13), TCP_INFO probe (realplayer14/tcpinfo.py), realplayer14/tests/test_play14.py and test_session14.py"
}

self_test() {
  fake=${SETUP_SELFTEST_DIR:-/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/gapfill/setup_selftest}
  case $fake in /tmp/claude-0/*/scratchpad/r14/*) ;; *) echo "self-test directory must be under the scratch directory"; return 1 ;; esac
  rm -rf "$fake"; mkdir -p "$fake"
  git -C "$fake" init -q 2> /dev/null
  t_fail=0
  check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: got '$2' expected '$3'"; t_fail=$((t_fail + 1)); fi; }
  n=$(exclude_lines | wc -l | tr -d ' ')
  check "exclude_lines has the 8 lines add_excludes loops over" "$n" 8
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
  check "rows.jsonl and gate_run.log are ignored (2)" "$(git -C "$fake" status --short --ignored -uall | grep -c '^!!' | tr -d ' ')" 2
  check "the shard, interruptions.log and heartbeat stay visible to git" "$(git -C "$fake" status --short -uall | grep -c 'm3')" 3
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
