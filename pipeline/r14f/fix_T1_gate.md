# Fix T1: the gate (report)

## Changed (files)
- gate_r14.py: MACHINES 50, PUSH_EVERY 3000, SEGMENT = PUSH_EVERY // MACHINES (60), ORDER_SEED 14052; protocol_problems (RP_WINDOWS % PUSH_EVERY, PUSH_EVERY % M,
  SEGMENT % 5, equal loads, seed coverage; '120 % m' removed); protocol_table + `protocol` prints it; operations-3 comment (16 vs 15 rounds) at SEGMENT;
  self-binding (BOUND_AT_IMPORT = sha256 of gate, from_findings14, claim14; check_bound after every _pull in cmd_shard/cmd_final -> ops log
  'gate changed after pull; restart required', exit 4); `final --require-local-shard` (/proc argv scan local_shard_procs, exit 5);
  final now pulls under the git lock, passes failed ROWS (with tries) and lost machines to claim14.final(expected=exclude_lost_machines(lost)["n"]),
  writes final.json "failures" (count, indices, per-slot/class counts of every attempt, recovered attempts) and "lost_machines";
  lost_machines()/launch_time(): a machine with no pushed row after LOST_DEADLINE_H (DRAFT 30 h) from the 'launch <ISO>' line of
  p14_runs/rp14_ops/coordinator/coordinator.log is lost (no record / before the deadline: none, final waits); pool_specs() = ff.comparator_specs14()
  (checked against claim14.comparators()); claim14.comparators() everywhere; log_lines inlined (no gate_rp9 import).
- gate_r14_selftest.py: rewritten sections 1, 2, 4 (stale-process, latest-amendment, missing-key cases), new sections for failures, machine 0 / require-local-shard,
  lost machines, self-binding (throw-away repo); no hard-coded paths.
- from_findings14.py: find_repo() ($FCABR_REPO or ancestor with pipeline/lock_r13.py), MAIN = find_repo(); effective_constants + check_gate_vs_look
  (latest amendment per key, gate must equal effective lock hash and constants, look lacking a key refused).
- dry_compare_r14.py: loads the development format {i,row:{name,m}}; --allow-new-metrics (metrics only the dry row has, e.g. SSIM columns).
- r14/comparator14.py, planner_ablation.py, exp_*.py, rp13risk_*.py: repository from __file__/FCABR_REPO; printed commands are repo-relative.
- r14/operations_count_interruptions.py: repo-relative root, p14_runs globs, classes 'restart refused', 'giving up', 'take-over', 'container restart', 'lane failure (<class>)', 'gate changed after pull'.
- pipeline/test_from_findings14.py (the file lives in pipeline/, not pipeline/r14/): expected open looks ['s11'] (RP13 closed), stale-process/missing-key cases.

## Before (HEAD 711901c7, old code)
```
OLD: stale 50-machine process ACCEPTED after an amendment to 60
OLD: look lacking 'machines' ACCEPTED
OLD protocol_problems(50,3000,6000): ['MACHINES 50 does not divide 120: ...', 'PUSH_EVERY 3000 != 50 x MACHINES (2500): ...']
```
## Commands and output (after)
```
$ cd abr_v2 && PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test      -> rc=0, 90 'ok' lines, last line: gate_r14 self-test OK
$ python3 pipeline/gate_r14.py protocol
{"DRAFT": true, "order_seed": 14052, "machines": 50, "push_every": 3000, "windows": 6000, "windows_per_machine": [120], "segments": 2, "segment_windows_per_machine": 60, "windows_per_machine_seed": [24], "windows_per_machine_seed_segment": [12], "problems": []}
50 machines (machine 0 = the coordinator), 6000 windows: [120] per machine in 2 segments of 60 (PUSH_EVERY 3000); per machine-seed cell [24], per segment [12]; CONSISTENT
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml PYTHONPATH=src:../pipeline python3 -m pytest -q -p no:cacheprovider ../pipeline/test_from_findings14.py ../pipeline/r14/test_comparator14.py
22 passed, 11 warnings in 55.17s
$ python3 pipeline/dry_compare_r14.py --self-test      -> dry_compare self-test OK (19 checks)
$ cd abr_v2 && FCABR_REPO=/home/user/fc-abr-ml WORKERS=2 GATE_DRY_OUT=<scratch> python3 ../pipeline/gate_r14.py dry 12 --compare ../pipeline/p11_runs/t15_rp9/rp9.jsonl --allow-partial --allow-new-metrics
{"dry_rp9_12": true, "passed": 289, "of": 540, "second_seed_passed": 290}
dry_compare: 1020 values compared over 12 windows and 5 labels, 0 differences (tol 0.0)
  labels compared: ml_s0, ml_s1, ml_s2, ml_s3, ml_s4
  gate labels with no development file/rows (NOT compared): bba, bola, cons_bola_bt12, cons_mpc_h8, cons_robustmpc_h8, fugu, mpc, pensieve_puffer, robustmpc, ttp_mpc
  development rows not in the dry output (not compared): 14940
dry_compare OK: 0 differences
(compares the 5 ML seeds' 17 shared metrics on rp9 windows 0-11 exactly; rp9.jsonl has no comparator rows and predates ssim_db/ssim_qoe/ssim_var_db, hence the two flags.
 Without --allow-new-metrics it fails with '180 metrics on one side only'.)
$ python3 pipeline/lock_rp10.py check -> RP10.lock OK ; lock_s11.py check -> S11.lock OK ; lock_r13.py check -> R13.lock OK
```
## Open / for others
- T2: realplayer14/pilot14.py ROOT still falls back to "/home/user/fc-abr": use the same find-by-lock_r13 resolution. control.py FALLBACK roster must use claim14's 'cons_*' labels
  (the self-test checks it when control.py imports). Failed rows should carry `tries` (play.py failed row has none yet: failures section then counts 'unknown').
- T4: keeper/poller should treat exit 4 ('gate changed after pull') as restart, exit 5 as 'wait'; poller should call `gate_r14.py final --require-local-shard`; coordinator launch must append `launch <ISO utc>` to p14_runs/rp14_ops/coordinator/coordinator.log (the lost-machine deadline). LOST_DEADLINE_H is a DRAFT constant to settle in PREREG.
- Not mine, still hard-coded `/home/user/fc-abr`: r14/outage14.py:33 and r14/real_trigger14.py:42 (`MAIN = Path("/home/user/fc-abr")` -> `MAIN = Path(os.environ.get("FCABR_REPO") or next(q for q in Path(__file__).resolve().parents if (q/"pipeline"/"lock_r13.py").is_file()))`),
  r14/leakage_dyn_imports.py:7, r14/leakage_import_walk.py:6 (REPO), r14/test_comparator14.py docstring line 3.
- Test locations: the brief names pipeline/r14/test_from_findings14.py; it lives at pipeline/test_from_findings14.py.
- The old-code 'fails before' is shown for check_gate_vs_look and protocol_problems; the other new self-test cases test new functions (no old counterpart).
