# Work package T1: the gate, the claim's constants binding, protocol check, portability (Sonnet implementer)
Read pipeline/r14f/briefs/fix/COMMON_B.md first. Files you own: pipeline/gate_r14.py, pipeline/gate_r14_selftest.py,
pipeline/from_findings14.py (protocol/owner/check functions and the MAIN path only; the comparator/metric helpers are T3's),
pipeline/dry_compare_r14.py, pipeline/r14/operations_count_interruptions.py, pipeline/r14/planner_ablation.py (path handling only),
pipeline/r14/comparator14.py (path handling only), pipeline/r14/exp_*.py (path handling only), pipeline/r14/rp13risk_*.py (paths only),
pipeline/r14/test_from_findings14.py (path and stale expectations only). Report: pipeline/r14f/fix_T1_gate.md.

Findings to close (ids in pipeline/r14f/findings_index.md): F-operations-1 / F-statistics-1 / F-leakage-2 / F-rp13risk-5 (gate rejects
M=50), F-leakage-1 (check_gate_vs_look accepts stale constants), leakage-1 (nothing forces the pulled gate into the process),
statistics-6/leakage-4 (owner14, keep), F-operations-2 (coordinator plays machine 0: the gate must allow machine 0 on the coordinator
and the final analysis must run only when machine 0's shard is done; nothing in the gate may assume the coordinator plays nothing),
operations-3 (segment barrier: document the 16-vs-15-round cost of 60-window segments in a comment; no change of layout),
F-metrics-5 / F-fairness-7 / F-rp13risk-7 / F-operations-8 (hard-coded /home/user/fc-abr paths; tests that do not run here),
operations-5 (operations_count_interruptions.py: repo-relative root, a p14_runs glob, the R14 classes 'restart refused', 'giving up',
'take-over', 'container restart', 'lane failure (<class>)'), leakage-3 (keep the lock-hash binding).
Concretely:
1. Constants: MACHINES = 50, PUSH_EVERY = 3000, SEGMENT = PUSH_EVERY // MACHINES (60), ORDER_SEED = 14052 (draft), RP_WINDOWS 6000.
   protocol_problems(): RP_WINDOWS % PUSH_EVERY == 0, PUSH_EVERY % MACHINES == 0, SEGMENT % N_SEEDS == 0 (every machine-seed cell is
   whole within a segment), seed coverage from ff.seed_coverage, equal loads. Remove the '120 % m' rule. The self-test must show, for
   M = 50: equal loads 120, 2 whole segments of 60, 24 windows per machine-seed, 12 per segment; and must refuse M = 48/49 (unequal) and
   PUSH_EVERY = 2500. Print the table in `gate_r14.py protocol`.
2. check_gate_vs_look (from_findings14): the effective constants are those of the LATEST committed amendment event for each key it
   names, else the look's; the gate refuses unless its own constants equal the effective ones and its lock hash equals the effective
   lock hash; a look that lacks any key of _consts(kind) is refused. Replace gate_r14_selftest.py line ~147's assertion accordingly and
   add the synthetic 'stale old-constant process' case from F-leakage-1 as a refusal test.
3. Self-binding: at import the gate records sha256 of its own file, from_findings14.py and claim14.py; after every _pull() in
   cmd_shard/cmd_final it recomputes them and, if any changed, logs 'gate changed after pull; restart required' to the ops log and exits 4
   (the keeper restarts it). Test it in the self-test with a throw-away repo (the existing harness).
4. Machine 0 on the coordinator: shard --machine 0 is an ordinary machine; add `gate_r14.py final --require-local-shard` semantics so that
   final refuses while this machine's own shard is still running (a /proc argv scan like rp14_m0_restore.sh's script_procs) and keeps the
   'N of 6000 not yet played' behaviour. Test with the self-test harness.
5. Failed windows (with T2): the gate's final keeps excluding rows with "failed": true; add to final.json a 'failures' section: count,
   per-slot counts of the failing slot of each attempt (from the row's tries list), and the list of failed window indices. The decision
   logic itself is claim14's (T3).
6. Portability: from_findings14.MAIN, comparator14.MAIN, planner_ablation.MAIN, pilot14 ROOT, rp13risk_*.py, operations_count_interruptions.py
   and test_from_findings14.py resolve the repository from __file__ (ancestor with pipeline/lock_r13.py) or FCABR_REPO; tests must run
   from this checkout: `cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q ../pipeline/r14/test_from_findings14.py
   ../pipeline/r14/test_comparator14.py` must pass (fix the stale test_abandoned_look_is_closed: RP13 is now closed, so expected open
   looks = ['s11']).
7. dry_compare_r14: `gate_r14.py dry N --compare` reproduces development rows (rp9) with zero difference against
   pipeline/p11_runs/t15_rp9/rp9.jsonl for the ML seeds on the first N windows where comparable; document what is compared.
Run: python3 pipeline/gate_r14_selftest.py (via `cd abr_v2 && PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test`),
`python3 pipeline/gate_r14.py protocol`, `cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml WORKERS=2 python3 ../pipeline/gate_r14.py dry 12`
(code path, 12 windows), the two pytest files, and the three lock checks. Put every command and output in your report.
