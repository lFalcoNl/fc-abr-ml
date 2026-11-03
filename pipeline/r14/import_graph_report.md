# Import-graph coverage report (gate_r14.py, regenerated)

Produced by `pipeline/import_graph.py` (static AST walk, see its docstring) through `pipeline/lock_r14.py` on 2026-11-03T15:13Z
(read-only; no bytecode written). The test is the one `lock_r14.py write` / `check` / `status` run on the files the R14 lock
would hold (lock_r13's set plus lock_r14's NEW, `abr_v2/src/abr/**/*.py`, the harness `realplayer14/` (rglob, no runs/),
the operational scripts and the data reference `_work/scopus/pensieve/video_sizes.json`).

```
python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py
python3 pipeline/import_graph.py --self-test
python3 pipeline/lock_r14.py --self-test
python3 -m pytest -q pipeline/test_lock_r14.py
```

Result for gate_r14.py: OK, 106 repository .py files reachable, 0 uncovered,
0 unlocked data files read, 0 ambiguous module names, 0 undeclared dynamic imports,
1 declared dynamic-import exemption (DYNAMIC_OK), 12 data files declared not read on the gate's path (DATA_OK).

Baseline (the old chain, lock6..lock_r13 only, before the R14 additions): gate_r13.py uncovered 49 of 134;
gate_rp10.py uncovered 47 of 124 (this is leakage-2: the abr package modules, loaded by the dynamic run, were in no lock).

How to read it. The walk over-approximates (a function-level import counts even if the gate never calls that function), so
"UNCOVERED" means "could run, in no lock". Two declared exceptions are printed below: the pruned imports (PRUNE, with their
reasons in lock_r14.py and in the LEDGER lock event) and `gate_rp9.py`'s function-level `sys.path` edit, which is pruned because
gate_r14 imports gate_rp9 only for `log_lines()` and never calls `_prepare()`. Without that prune the walk finds `play.py` and
`control.py` under both realplayer9/ and realplayer14/ and the ambiguity check (fatal in lock_r14) fails; the real harness is
realplayer14 only (F-leakage-4). Open DRAFT markers (the frozen candidate files) are not part of this report.

## Full output of the graph test

```
== pipeline/gate_r14.py: 106 repository .py files reachable (import / sys.path / script reference) ==
  OK        abr_v2/src/abr/__init__.py   <- pipeline/from_findings14.py:92 [import] locks=R14
  OK        abr_v2/src/abr/config.py   <- pipeline/from_findings14.py:719 [import] locks=R14
  OK        abr_v2/src/abr/data/__init__.py   <- pipeline/puffer6.py:130 [import] locks=R14
  OK        abr_v2/src/abr/data/chunk_sizes.py   <- abr_v2/src/abr/config.py:64 [import] locks=R14
  OK        abr_v2/src/abr/data/real_traces.py   <- pipeline/common.py:90 [import] locks=R14
  OK        abr_v2/src/abr/data/scenarios.py   <- abr_v2/src/abr/training/pensieve_rl.py:202 [import] locks=R14
  OK        abr_v2/src/abr/data/traces.py   <- pipeline/puffer6.py:130 [import] locks=R14
  OK        abr_v2/src/abr/eval/__init__.py   <- pipeline/from_findings14.py:92 [import] locks=R14
  OK        abr_v2/src/abr/eval/abandon.py   <- pipeline/from_findings14.py:92 [import] locks=R14
  OK        abr_v2/src/abr/eval/abandon10.py   <- abr_v2/src/abr/eval/abandon13.py:19 [import] locks=R14
  OK        abr_v2/src/abr/eval/abandon11.py   <- pipeline/r11.py:55 [import] locks=R14
  OK        abr_v2/src/abr/eval/abandon13.py   <- pipeline/specs13.py:77 [import] locks=R14
  OK        abr_v2/src/abr/eval/abandon9.py   <- pipeline/from_findings14.py:746 [import] locks=R14
  OK        abr_v2/src/abr/eval/abandon_rt.py   <- realplayer14/control.py:170 [import] locks=R14
  OK        abr_v2/src/abr/eval/clustered.py   <- pipeline/p4.py:217 [import] locks=R14
  OK        abr_v2/src/abr/eval/extra_metrics.py   <- pipeline/from_findings14.py:394 [import] locks=R14
  OK        abr_v2/src/abr/eval/metrics.py   <- abr_v2/src/abr/eval/extra_metrics.py:37 [import] locks=R14
  OK        abr_v2/src/abr/eval/physics5.py   <- pipeline/from_findings14.py:747 [import] locks=R14
  OK        abr_v2/src/abr/eval/simulator.py   <- pipeline/from_findings14.py:748 [import] locks=R14
  OK        abr_v2/src/abr/features/__init__.py   <- abr_v2/src/abr/eval/simulator.py:22 [import] locks=R14
  OK        abr_v2/src/abr/features/pipeline.py   <- abr_v2/src/abr/eval/simulator.py:22 [import] locks=R14
  OK        abr_v2/src/abr/features/schema.py   <- abr_v2/src/abr/eval/simulator.py:23 [import] locks=R14
  OK        abr_v2/src/abr/policy/__init__.py   <- pipeline/from_findings14.py:749 [import] locks=R14
  OK        abr_v2/src/abr/policy/base.py   <- abr_v2/src/abr/eval/simulator.py:24 [import] locks=R14
  OK        abr_v2/src/abr/policy/classics.py   <- pipeline/common.py:137 [import] locks=R14
  OK        abr_v2/src/abr/policy/comparators8.py   <- pipeline/roster8.py:102 [import] locks=R14
  OK        abr_v2/src/abr/policy/conformal.py   <- abr_v2/src/abr/config.py:171 [import] locks=R14
  OK        abr_v2/src/abr/policy/fugu13.py   <- pipeline/from_findings14.py:749 [import] locks=R14
  OK        abr_v2/src/abr/policy/lcb.py   <- realplayer14/control.py:40 [import] locks=R14
  OK        abr_v2/src/abr/policy/lookahead.py   <- abr_v2/src/abr/policy/rcabr.py:34 [import] locks=R14
  OK        abr_v2/src/abr/policy/pensieve.py   <- pipeline/p4.py:91 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr.py   <- pipeline/ml4.py:61 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr10.py   <- pipeline/r9.py:119 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr13.py   <- pipeline/specs13.py:50 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr5.py   <- pipeline/ml5.py:50 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr6.py   <- pipeline/r9.py:84 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr8.py   <- pipeline/roster8.py:45 [import] locks=R14
  OK        abr_v2/src/abr/policy/rcabr9.py   <- pipeline/r9.py:118 [import] locks=R14
  OK        abr_v2/src/abr/policy/realworld.py   <- pipeline/common.py:179 [import] locks=R14
  OK        abr_v2/src/abr/policy/riskctl.py   <- pipeline/ml4.py:62 [import] locks=R14
  OK        abr_v2/src/abr/policy/stallnet.py   <- pipeline/specs13.py:78 [import] locks=R14
  OK        abr_v2/src/abr/policy/ttp_mpc.py   <- pipeline/p4.py:85 [import] locks=R14
  OK        abr_v2/src/abr/training/__init__.py   <- pipeline/p4.py:92 [import] locks=R14
  OK        abr_v2/src/abr/training/capacity.py   <- pipeline/ml4.py:63 [import] locks=R14
  OK        abr_v2/src/abr/training/capacity6.py   <- pipeline/roster8.py:46 [import] locks=R14
  OK        abr_v2/src/abr/training/pensieve_rl.py   <- pipeline/p4.py:92 [import] locks=R14
  OK        abr_v2/src/abr/training/rcabr_train.py   <- pipeline/ml4.py:102 [import] locks=R14
  OK        analysis_nistall/fugu_train.py   <- pipeline/ml6_ttp.py:43 [import] locks=R14
  OK        pipeline/cand13.py   <- pipeline/gate_r14.py:307 [import] locks=R14
  OK        pipeline/claim13.py   <- pipeline/claim14.py:217 [import] locks=R14
  OK        pipeline/claim14.py   <- pipeline/gate_r14.py:359 [import] locks=R14
  OK        pipeline/claim5.py   <- pipeline/ml6.py:275 [import] locks=R14
  OK        pipeline/claim6.py   <- pipeline/gate6.py:92 [import] locks=R14
  OK        pipeline/claim8c.py   <- pipeline/gate8.py:87 [import] locks=R14
  OK        pipeline/claim_rp9.py   <- pipeline/gate_rp9.py:164 [import] locks=R14
  OK        pipeline/common.py   <- pipeline/claim14.py:43 [import] locks=R14
  OK        pipeline/dry_compare_r14.py   <- pipeline/gate_r14.py:431 [import] locks=R14
  OK        pipeline/from_findings14.py   <- pipeline/gate_r14.py:76 [import] locks=R14
  OK        pipeline/gate6.py   <- pipeline/puffer6.py:51 [script-ref] locks=R14
  OK        pipeline/gate8.py   <- pipeline/puffer8.py:28 [script-ref] locks=R14
  OK        pipeline/gate_r14.py   <- (entry) [entry] locks=R14
  OK        pipeline/gate_r14_selftest.py   <- pipeline/gate_r14.py:679 [import] locks=R14
  OK        pipeline/gate_rp9.py   <- pipeline/gate_r14.py:483 [import] locks=R14
  OK        pipeline/import_graph.py   <- pipeline/lock_r14.py:41 [import] locks=R14
  OK        pipeline/lock4.py   <- pipeline/lock5.py:18 [import] locks=R14
  OK        pipeline/lock5.py   <- pipeline/lock6.py:18 [import] locks=R14
  OK        pipeline/lock6.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock7.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock8.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock8d.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock9.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock_r13.py   <- pipeline/gate_r14.py:95 [script-ref] locks=R14
  OK        pipeline/lock_r14.py   <- pipeline/gate_r14.py:95 [script-ref] locks=R14
  OK        pipeline/lock_rp10.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock_rp9.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/lock_s11.py   <- pipeline/gate_r14.py:94 [script-ref] locks=R14
  OK        pipeline/metrics13.py   <- pipeline/from_findings14.py:742 [import] locks=R14
  OK        pipeline/metrics3.py   <- pipeline/p4.py:25 [import] locks=R14
  OK        pipeline/ml4.py   <- pipeline/p4.py:134 [import] locks=R14
  OK        pipeline/ml5.py   <- pipeline/ml6.py:79 [import] locks=R14
  OK        pipeline/ml6.py   <- pipeline/gate6.py:90 [import] locks=R14
  OK        pipeline/ml6_ttp.py   <- pipeline/ml6.py:371 [script-ref] locks=R14
  OK        pipeline/ml8.py   <- pipeline/r9.py:32 [import] locks=R14
  OK        pipeline/p4.py   <- pipeline/from_findings14.py:743 [import] locks=R14
  OK        pipeline/puffer.py   <- pipeline/puffer6.py:31 [import] locks=R14
  OK        pipeline/puffer4.py   <- pipeline/gate_r14.py:298 [import] locks=R14
  OK        pipeline/puffer6.py   <- pipeline/gate_r14.py:297 [import] locks=R14
  OK        pipeline/puffer8.py   <- pipeline/r9.py:64 [import] locks=R14
  OK        pipeline/r10.py   <- pipeline/r11.py:32 [import] locks=R14
  OK        pipeline/r11.py   <- pipeline/gate_r14.py:425 [import] locks=R14
  OK        pipeline/r13.py   <- pipeline/gate_r14.py:404 [import] locks=R14
  OK        pipeline/r9.py   <- pipeline/gate_r14.py:424 [import] locks=R14
  OK        pipeline/roster8.py   <- pipeline/r9.py:108 [import] locks=R14
  OK        pipeline/specs13.py   <- pipeline/gate_r14.py:314 [import] locks=R14
  OK        pipeline/specs8.py   <- pipeline/from_findings14.py:156 [import] locks=R14
  OK        pipeline/ssim13.py   <- pipeline/from_findings14.py:423 [import] locks=R14
  OK        pipeline/startup_fairness.py   <- pipeline/specs13.py:60 [import] locks=R14
  OK        pipeline/ttp4_train.py   <- pipeline/ml6_ttp.py:37 [import] locks=R14
  OK        pipeline/ttp6_train.py   <- pipeline/ml6.py:374 [script-ref] locks=R14
  OK        realplayer14/control.py   <- pipeline/gate_r14.py:494 [import] locks=R14
  OK        realplayer14/decider.py   <- realplayer14/harness.py:195 [script-ref] locks=R14
  OK        realplayer14/harness.py   <- realplayer14/play.py:32 [import] locks=R14
  OK        realplayer14/play.py   <- pipeline/gate_r14.py:542 [import] locks=R14
  OK        realplayer14/server.py   <- realplayer14/harness.py:210 [script-ref] locks=R14
  OK        realplayer14/session.py   <- realplayer14/harness.py:259 [script-ref] locks=R14
  OK        realplayer14/tcpinfo.py   <- realplayer14/control.py:215 [import] locks=R14

== search roots (5) ==
  abr_v2   (heuristic from realplayer14/control.py:36)
  abr_v2/src   (sys.path at pipeline/specs13.py:17)
  analysis_nistall   (sys.path at pipeline/ml6_ttp.py:33)
  pipeline   (script directory (sys.path[0]))
  realplayer14   (--root)

== sys.path expressions that could not be evaluated ==
  pipeline/claim14.py:40: _p  (unresolved: _p)
  pipeline/from_findings14.py:66: p  (unresolved: p)
  pipeline/gate_r14.py:491: str(HARNESS)  (unresolved: HARNESS)
  pipeline/gate_r14.py:74: _p  (unresolved: _p)
  pipeline/import_graph.py:401: pipe  (unresolved: pipe)
  pipeline/lock_r14.py:44: str(REPO / 'pipeline')  (unresolved: REPO)
  realplayer14/control.py:35: str(ROOT / 'pipeline')  (unresolved: ROOT)
  realplayer14/control.py:36: str(ROOT / 'abr_v2' / 'src')  (unresolved: ROOT)

== unresolved dynamic imports declared in DYNAMIC_OK (justified exemptions) ==
  pipeline/import_graph.py:408: importlib.import_module(name)   [declared: importlib.import_module in the walker itself: imports the lock scripts named in LOCK_CHAIN (constants) to call their files(); not gate code]

== pruned imports (declared not executed; justify each in the lock) ==
  pipeline/common.py:207: scripts_real10_v4
  pipeline/gate_rp9.py:142: sys.path str(REPO / 'realplayer9')

== data files referenced by string constant, immutable, covered by no lock (COUNTED): 0 ==
  declared not read on the gate's path (data_ok): 12
    analysis_nistall/fugu/ttp_s0.npz   [declared: written by analysis_nistall/fugu_train.py (training), not read by the gate]
    analysis_nistall/fugu/ttp_s0_meta.json   [declared: written by analysis_nistall/fugu_train.py (training), not read by the gate]
    datasets/puffer/windows4_train.json   [declared: puffer6.py message/legacy path; the gate reads windows6_* tables via specs]
    datasets/puffer/windows6_rp9.npz   [declared: development table named by gate_rp9.py; R14 reads its own tables (not a look table)]
    pipeline/candidates4/c2.json   [declared: legacy candidate file named in ml5.py (R5), not loaded by gate_r14]
    pipeline/candidates5/c2r.json   [declared: legacy candidate file named in ml6.py (R6), not loaded by gate_r14]
    pipeline/candidates6/h1.json   [declared: legacy candidate file named in lock7.py (R7), not loaded by gate_r14]
    pipeline/fetch_test.sh   [declared: network fetch script named in common.py's messages, never run by the gate]
    pipeline/p4_models/pensieve_puffer.json   [declared: R4 training output named in p4.py, not loaded by gate_r14]
    pipeline/p4_models/ttp4_s0_meta.json   [declared: R4 training output named in ttp4_train.py, not loaded by gate_r14]
    pipeline/p6_models/ml_ttp.json   [declared: R6 training output named in ml6_ttp.py, not loaded by gate_r14]
    pipeline/p8_specs/comparators8_final.json   [declared: R8 spec named in specs8.py (locked history), not loaded by gate_r14]

== covered only by locks the gate does not run (LOCKS = ['lock6', 'lock7', 'lock8', 'lock8d', 'lock9', 'lock_rp9', 'lock_rp10', 'lock_s11', 'lock_r13', 'lock_r14']): 0 (information) ==

== UNCOVERED modules (in the gate's import graph, in no lock): 0 ==
RESULT: OK - every reachable module is covered
```
