#!/bin/sh
# Set up a machine for the R13 browser test (PREREG_R13.md section 5). Operational only and idempotent; 45-60 minutes.
# RP9's machine setup (rp9_machine_setup.sh: mahimahi f1346c3, the pinned packages, the media, Chromium 141.0.7390.37,
# RP9's lock checks and tests), then R13's: every lock including R13.lock, the R13 rows and machine logs kept out of
# git (the gate commits only its shards), and the R13 harness and Fugu tests (no sealed data is read).
#
#     sh pipeline/rp13_machine_setup.sh            # from the repository root; prints "RP13 machine setup OK" at the end
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
cd "$R"
sh pipeline/rp9_machine_setup.sh
for l in lock6 lock7 lock8 lock8d lock9 lock_rp9 lock_rp10 lock_s11 lock_r13; do python3 "pipeline/$l.py" check; done
grep -q "sealed_rp13/rows.jsonl" .git/info/exclude 2> /dev/null ||
  printf 'pipeline/p13_runs/sealed_rp13/rows.jsonl\npipeline/p13_runs/sealed_rp13/rows.jsonl.logs.jsonl.gz\npipeline/p13_runs/sealed_rp13/*.tmp*\npipeline/p13_runs/rp13_ops/m*/gate_run.log\npipeline/p13_runs/rp13_ops/m*/final_poller.log\npipeline/p13_runs/rp13_ops/m*/keeper.out\n' >> .git/info/exclude
git config user.name > /dev/null 2>&1 || git config user.name "Claude"
git config user.email > /dev/null 2>&1 || git config user.email "noreply@anthropic.com"
python3 -c "import sys; sys.path.insert(0, 'pipeline/tests13'); import test_fugu13 as t; t.test_dp_matches_puffer_cc(); t.test_raw_input_matches_training_rows()"
python3 -c "import sys, socket; sys.path.insert(0, 'realplayer13'); import tcpinfo; s = socket.socket(); s.bind(('127.0.0.1', 0)); s.listen(1); c = socket.create_connection(s.getsockname()); a, _ = s.accept(); a.sendall(b'x' * 100000); import time; time.sleep(0.2); t = tcpinfo.read(a); assert t and t['cwnd'] > 0, t"
echo "RP13 machine setup OK"
