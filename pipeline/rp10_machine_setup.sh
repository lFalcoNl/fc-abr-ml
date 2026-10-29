#!/bin/sh
# Set up a machine for RP10 (PREREG_RP10.md section 5). Operational only and idempotent; about 45-60 minutes.
# RP9's machine setup (rp9_machine_setup.sh: mahimahi f1346c3, the pinned packages, the media, Chromium 141.0.7390.37,
# RP9's lock checks and tests), then RP10's: every lock including RP10.lock, the RP10 rows and machine logs kept out
# of git (the gate commits only its shards), and the R11 harness and RP10 gate tests (no sealed data is read).
#
#     sh pipeline/rp10_machine_setup.sh            # from the repository root; prints "RP10 machine setup OK" at the end
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
cd "$R"
sh pipeline/rp9_machine_setup.sh
for l in lock6 lock7 lock8 lock8d lock9 lock_rp9 lock_rp10; do python3 "pipeline/$l.py" check; done
grep -q "sealed_rp10/rows.jsonl" .git/info/exclude 2> /dev/null ||
  printf 'pipeline/p11_runs/sealed_rp10/rows.jsonl\npipeline/p11_runs/sealed_rp10/rows.jsonl.logs.jsonl.gz\npipeline/p11_runs/sealed_rp10/*.tmp*\npipeline/p11_runs/rp10_ops/m*/gate_run.log\npipeline/p11_runs/rp10_ops/m*/look_poller.log\npipeline/p11_runs/rp10_ops/m*/keeper.out\n' >> .git/info/exclude
git config user.name > /dev/null 2>&1 || git config user.name "Claude"
git config user.email > /dev/null 2>&1 || git config user.email "noreply@anthropic.com"
cd abr_v2
python3 -m pytest -q -p no:warnings ../realplayer11/tests ../pipeline/test_gate_rp10.py
echo "RP10 machine setup OK"
