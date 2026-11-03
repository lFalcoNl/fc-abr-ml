# Import-graph coverage report (gate_r13.py, gate_rp10.py)

Produced by `pipeline/r14/import_graph.py` (static AST walk, see its docstring) on 2026-11-03T03:09:10Z, against the main
checkout `/home/user/fc-abr` at commit `36ea42a` (read-only; `python3 -B`, no bytecode written, `git status` clean before and after).
Commands, run from `/home/user/fc-abr`:

```
python3 -B /home/user/fc-abr-r14/pipeline/r14/import_graph.py gate_r13.py  --repo /home/user/fc-abr    # exit 1
python3 -B /home/user/fc-abr-r14/pipeline/r14/import_graph.py gate_rp10.py --repo /home/user/fc-abr    # exit 1
```

Lock scripts compared (their `files()` called read-only): lock6, lock7, lock8, lock8d, lock9, lock_rp9, lock_rp10, lock_s11,
lock_r13. Both gates exit 1: the lock chain does not cover their full static import graph.

How to read it. The walk over-approximates (a function-level import counts even if the gate never calls that function),
so "UNCOVERED" means "could run, in no lock", not "ran". The audit-hook run in `leakage_dyn_imports.py` (audit_leakage.md
section 4.2) is the dynamic cross-check: 12 modules and one data table that actually ran are in no lock
(`abr/__init__.py`, `abr/data/{__init__,chunk_sizes,traces}.py`, `abr/eval/__init__.py`,
`abr/features/{__init__,pipeline,schema}.py`, `abr/policy/{__init__,conformal,lcb}.py`, `abr/training/__init__.py`, and
`_work/scopus/pensieve/video_sizes.json`); every one of them appears in the lists below. The static list is a superset:
the extra entries are reached only through imports inside functions or branches the gate does not take.
Not verified here: which of the extra static-only entries ever execute. The dynamic run (audit_leakage.md section 4.2,
54 repository modules for gate_r13, not re-run by this tool) lists only the 12 above as unlocked; I did not re-derive it.

Chain-of-reach note: `pipeline/lock4.py` and `pipeline/lock5.py` are reached because `lock6.py` does `import lock5`
(lock5 imports lock4); they run whenever `lock6.py check` runs and are in no lock. String references inside lock
scripts (their file lists, including the DROP set) are not followed.

## Pruned view (for lock_r14)

The one large static-only chain is `pipeline/common.py:207 import scripts_real10_v4 as V4` inside `ml_roster()`, which
no gate is known to call (`grep -n ml_roster pipeline/*.py` finds its only caller at `pipeline/common.py:371`, inside `_init`, the process-pool initialiser of the older scorer; whether a gate reaches `_init` is not traced here, and `scripts_real10_v4` is absent from the 12 unlocked modules the audit-hook run saw). With that single import declared not executed
(`--prune pipeline/common.py::scripts_real10_v4`), gate_r13 has 106 reachable files and 21 uncovered:

```
abr_v2/src/abr/__init__.py
abr_v2/src/abr/data/__init__.py
abr_v2/src/abr/data/chunk_sizes.py
abr_v2/src/abr/data/real_traces.py
abr_v2/src/abr/data/scenarios.py
abr_v2/src/abr/data/traces.py
abr_v2/src/abr/eval/__init__.py
abr_v2/src/abr/eval/abandon13.py
abr_v2/src/abr/features/__init__.py
abr_v2/src/abr/features/pipeline.py
abr_v2/src/abr/features/schema.py
abr_v2/src/abr/policy/__init__.py
abr_v2/src/abr/policy/conformal.py
abr_v2/src/abr/policy/lcb.py
abr_v2/src/abr/policy/lookahead.py
abr_v2/src/abr/policy/rcabr13.py
abr_v2/src/abr/policy/rcabr8.py
abr_v2/src/abr/policy/riskctl.py
abr_v2/src/abr/training/__init__.py
pipeline/lock4.py
pipeline/lock5.py
```

## gate_r13.py (exit 1)

```
== pipeline/gate_r13.py: 134 repository .py files reachable (import / sys.path / script reference) ==
  UNCOVERED abr_v2/scripts_hard_report.py   <- abr_v2/scripts_real10.py:367 [import] locks=-
  UNCOVERED abr_v2/scripts_real10.py   <- abr_v2/scripts_real10_v2.py:29 [import] locks=-
  UNCOVERED abr_v2/scripts_real10_v2.py   <- abr_v2/scripts_real10_v4.py:32 [import] locks=-
  UNCOVERED abr_v2/scripts_real10_v3.py   <- abr_v2/scripts_real10_v4.py:33 [import] locks=-
  UNCOVERED abr_v2/scripts_real10_v4.py   <- pipeline/common.py:207 [import] locks=-
  UNCOVERED abr_v2/src/abr/__init__.py   <- pipeline/puffer6.py:130 [import] locks=-
  UNCOVERED abr_v2/src/abr/cli.py   <- abr_v2/scripts_hard_report.py:27 [import] locks=-
  OK        abr_v2/src/abr/config.py   <- pipeline/specs13.py:62 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/data/__init__.py   <- pipeline/puffer6.py:130 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/chunk_sizes.py   <- abr_v2/src/abr/config.py:64 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/real_scenarios.py   <- abr_v2/scripts_real10_v4.py:36 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/real_traces.py   <- pipeline/common.py:90 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/scenarios.py   <- abr_v2/src/abr/training/pensieve_rl.py:202 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/traces.py   <- pipeline/puffer6.py:130 [import] locks=-
  UNCOVERED abr_v2/src/abr/eval/__init__.py   <- pipeline/specs13.py:77 [import] locks=-
  OK        abr_v2/src/abr/eval/abandon.py   <- pipeline/r13.py:54 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon10.py   <- abr_v2/src/abr/eval/abandon13.py:19 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon11.py   <- pipeline/r11.py:55 [import] locks=lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/abandon13.py   <- pipeline/specs13.py:77 [import] locks=-
  OK        abr_v2/src/abr/eval/abandon9.py   <- pipeline/r13.py:55 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon_rt.py   <- realplayer13/control.py:80 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/ceiling.py   <- abr_v2/scripts_hard_report.py:86 [import] locks=-
  OK        abr_v2/src/abr/eval/clustered.py   <- pipeline/p4.py:217 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/extra_metrics.py   <- pipeline/common.py:390 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/harness.py   <- abr_v2/src/abr/cli.py:27 [import] locks=-
  OK        abr_v2/src/abr/eval/metrics.py   <- abr_v2/src/abr/eval/simulator.py:21 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/physics5.py   <- pipeline/r13.py:56 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/simulator.py   <- pipeline/r13.py:57 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/stats.py   <- abr_v2/src/abr/cli.py:221 [import] locks=-
  UNCOVERED abr_v2/src/abr/export/__init__.py   <- abr_v2/src/abr/cli.py:126 [import] locks=-
  UNCOVERED abr_v2/src/abr/export/contract.py   <- abr_v2/src/abr/cli.py:126 [import] locks=-
  UNCOVERED abr_v2/src/abr/export/onnx_export.py   <- abr_v2/src/abr/cli.py:127 [import] locks=-
  UNCOVERED abr_v2/src/abr/features/__init__.py   <- abr_v2/src/abr/eval/simulator.py:22 [import] locks=-
  UNCOVERED abr_v2/src/abr/features/pipeline.py   <- abr_v2/src/abr/eval/simulator.py:22 [import] locks=-
  UNCOVERED abr_v2/src/abr/features/schema.py   <- abr_v2/src/abr/eval/simulator.py:23 [import] locks=-
  UNCOVERED abr_v2/src/abr/hard_suite.py   <- abr_v2/scripts_hard_report.py:31 [import] locks=-
  UNCOVERED abr_v2/src/abr/model/__init__.py   <- abr_v2/src/abr/cli.py:83 [import] locks=-
  UNCOVERED abr_v2/src/abr/model/network.py   <- abr_v2/src/abr/cli.py:83 [import] locks=-
  UNCOVERED abr_v2/src/abr/model/persistence.py   <- abr_v2/src/abr/cli.py:84 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/__init__.py   <- pipeline/specs13.py:63 [import] locks=-
  OK        abr_v2/src/abr/policy/base.py   <- abr_v2/src/abr/policy/fugu13.py:37 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/classics.py   <- pipeline/common.py:137 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/comparators8.py   <- pipeline/roster8.py:102 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/conformal.py   <- abr_v2/src/abr/config.py:171 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/fugu.py   <- abr_v2/scripts_real10_v4.py:227 [import] locks=-
  OK        abr_v2/src/abr/policy/fugu13.py   <- pipeline/specs13.py:63 [import] locks=lock_r13
  UNCOVERED abr_v2/src/abr/policy/lcb.py   <- realplayer13/control.py:40 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/lookahead.py   <- abr_v2/src/abr/training/rcabr_train.py:22 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/mlp_policy.py   <- abr_v2/scripts_real10_v4.py:223 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/neural.py   <- abr_v2/src/abr/cli.py:30 [import] locks=-
  OK        abr_v2/src/abr/policy/pensieve.py   <- pipeline/p4.py:91 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr.py   <- pipeline/ml4.py:61 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr10.py   <- pipeline/r9.py:119 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/rcabr13.py   <- pipeline/specs13.py:50 [import] locks=-
  OK        abr_v2/src/abr/policy/rcabr5.py   <- pipeline/ml5.py:50 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr6.py   <- pipeline/r9.py:84 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/rcabr8.py   <- pipeline/roster8.py:45 [import] locks=-
  OK        abr_v2/src/abr/policy/rcabr9.py   <- pipeline/r9.py:118 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/realworld.py   <- pipeline/common.py:179 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/riskctl.py   <- pipeline/ml4.py:62 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/riskctl2.py   <- abr_v2/scripts_real10_v2.py:84 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/riskctl3.py   <- abr_v2/scripts_real10_v3.py:182 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/riskctl4.py   <- abr_v2/scripts_real10_v4.py:235 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/safety.py   <- abr_v2/src/abr/eval/ceiling.py:102 [import] locks=-
  OK        abr_v2/src/abr/policy/stallnet.py   <- pipeline/specs13.py:78 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/ttp_mpc.py   <- abr_v2/src/abr/policy/rcabr13.py:22 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/training/__init__.py   <- pipeline/p4.py:92 [import] locks=-
  OK        abr_v2/src/abr/training/capacity.py   <- pipeline/ml4.py:63 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/training/capacity6.py   <- pipeline/roster8.py:46 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/training/dataset.py   <- abr_v2/src/abr/cli.py:44 [import] locks=-
  UNCOVERED abr_v2/src/abr/training/loop.py   <- abr_v2/src/abr/cli.py:86 [import] locks=-
  OK        abr_v2/src/abr/training/pensieve_rl.py   <- pipeline/p4.py:92 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/training/rcabr_train.py   <- pipeline/ml6.py:126 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/training/select.py   <- abr_v2/src/abr/cli.py:87 [import] locks=-
  UNCOVERED abr_v2/src/abr/training/teacher.py   <- abr_v2/src/abr/training/dataset.py:29 [import] locks=-
  OK        analysis_nistall/fugu_train.py   <- pipeline/ml6_ttp.py:43 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/cand13.py   <- pipeline/gate_r13.py:121 [import] locks=lock_r13
  OK        pipeline/claim13.py   <- pipeline/gate_r13.py:209 [import] locks=lock_r13
  OK        pipeline/claim5.py   <- pipeline/ml6.py:275 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim6.py   <- pipeline/gate6.py:92 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim8c.py   <- pipeline/gate8.py:87 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim_rp9.py   <- pipeline/gate_rp9.py:164 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/common.py   <- pipeline/claim13.py:24 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate6.py   <- pipeline/puffer6.py:51 [script-ref] locks=lock6,lock7
  OK        pipeline/gate8.py   <- pipeline/puffer8.py:28 [script-ref] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate9.py   <- realplayer9/control.py:55 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate_r13.py   <- (entry) [entry] locks=lock_r13
  OK        pipeline/gate_rp9.py   <- pipeline/gate_r13.py:267 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED pipeline/lock4.py   <- pipeline/lock5.py:18 [import] locks=-
  UNCOVERED pipeline/lock5.py   <- pipeline/lock6.py:18 [import] locks=-
  OK        pipeline/lock6.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock6,lock7
  OK        pipeline/lock7.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock7
  OK        pipeline/lock8.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock8d.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock9.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock_r13.py   <- pipeline/gate_r13.py:61 [script-ref] locks=lock_r13
  OK        pipeline/lock_rp10.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock_rp9.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock_s11.py   <- pipeline/gate_r13.py:60 [script-ref] locks=lock_s11,lock_r13
  OK        pipeline/metrics13.py   <- pipeline/specs13.py:47 [import] locks=lock_r13
  OK        pipeline/metrics3.py   <- pipeline/p4.py:25 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml4.py   <- pipeline/p4.py:134 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml5.py   <- pipeline/ml6.py:79 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml6.py   <- pipeline/gate6.py:90 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml6_ttp.py   <- pipeline/ml6.py:371 [script-ref] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml8.py   <- pipeline/r9.py:32 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/p4.py   <- pipeline/r13.py:51 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer.py   <- pipeline/puffer6.py:31 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer4.py   <- pipeline/gate_r13.py:112 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer6.py   <- pipeline/gate_r13.py:111 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer8.py   <- pipeline/r9.py:64 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/r10.py   <- pipeline/r11.py:32 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/r11.py   <- pipeline/gate_r13.py:222 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        pipeline/r13.py   <- pipeline/gate_r13.py:203 [import] locks=lock_r13
  OK        pipeline/r9.py   <- pipeline/gate_r13.py:221 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/roster8.py   <- pipeline/r9.py:108 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/specs13.py   <- pipeline/gate_r13.py:195 [import] locks=lock_r13
  OK        pipeline/specs8.py   <- pipeline/specs13.py:27 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/startup_fairness.py   <- pipeline/specs13.py:60 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ttp4_train.py   <- pipeline/ml6_ttp.py:37 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ttp6_train.py   <- pipeline/ml6.py:374 [script-ref] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer13/control.py   <- pipeline/gate_r13.py:276 [import] locks=lock_r13
  OK        realplayer13/decider.py   <- realplayer13/harness.py:150 [script-ref] locks=lock_r13
  OK        realplayer13/harness.py   <- realplayer13/play.py:21 [import] locks=lock_r13
  OK        realplayer13/play.py   <- pipeline/gate_r13.py:319 [import] locks=lock_r13
  OK        realplayer13/server.py   <- realplayer13/harness.py:165 [script-ref] locks=lock_r13
  OK        realplayer13/session.py   <- realplayer13/harness.py:211 [script-ref] locks=lock_r13
  OK        realplayer13/tcpinfo.py   <- realplayer13/control.py:125 [import] locks=lock_r13
  OK        realplayer9/control.py   <- pipeline/gate_r13.py:276 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/decider.py   <- realplayer13/harness.py:150 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/harness.py   <- realplayer13/play.py:21 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/play.py   <- pipeline/gate_r13.py:319 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/server.py   <- realplayer13/harness.py:165 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/session.py   <- realplayer13/harness.py:211 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13

== search roots (6) ==
  abr_v2   (sys.path at pipeline/common.py:24)
  abr_v2/src   (sys.path at pipeline/specs13.py:17)
  analysis_nistall   (sys.path at pipeline/ml6_ttp.py:33)
  pipeline   (script directory (sys.path[0]))
  realplayer13   (sys.path at pipeline/gate_r13.py:273)
  realplayer9   (sys.path at pipeline/gate_rp9.py:142)

== ambiguous module names (same dotted name under several roots; all candidates followed) ==
  pipeline/gate_r13.py:276: control -> realplayer13/control.py, realplayer9/control.py
  pipeline/gate_r13.py:319: play -> realplayer13/play.py, realplayer9/play.py
  pipeline/gate_rp9.py:149: control -> realplayer13/control.py, realplayer9/control.py
  pipeline/gate_rp9.py:188: play -> realplayer13/play.py, realplayer9/play.py
  pipeline/gate_rp9.py:360: play -> realplayer13/play.py, realplayer9/play.py
  realplayer13/decider.py:38: control -> realplayer13/control.py, realplayer9/control.py
  realplayer13/play.py:21: harness -> realplayer13/harness.py, realplayer9/harness.py
  realplayer13/play.py:30: control -> realplayer13/control.py, realplayer9/control.py
  realplayer9/decider.py:31: control -> realplayer13/control.py, realplayer9/control.py
  realplayer9/play.py:19: harness -> realplayer13/harness.py, realplayer9/harness.py
  realplayer9/play.py:28: control -> realplayer13/control.py, realplayer9/control.py

== data files referenced by string constant, immutable, covered by no lock (information only): 32 ==
  .git/r13_git.lock   <- pipeline/gate_r13.py:127
  .git/rp9_git.lock   <- pipeline/gate_rp9.py:85
  _work/scopus/pensieve/video_sizes.json   <- abr_v2/src/abr/data/chunk_sizes.py:29
  abr_v2/evidence/real10/models/pensieve_ctrl13.pt   <- abr_v2/scripts_real10_v4.py:271
  abr_v2/evidence/real10/models/pensieve_v12.pt   <- abr_v2/scripts_real10_v4.py:270
  abr_v2/evidence/real10/scenarios.json   <- abr_v2/scripts_real10.py:102
  abr_v2/evidence/real10/test/rows.json   <- abr_v2/scripts_real10.py:372
  abr_v2/evidence/real10/v3/fresh/inspect.json   <- abr_v2/scripts_real10_v3.py:73
  abr_v2/evidence/real10/v3/fresh/scenarios.json   <- abr_v2/scripts_real10_v3.py:149
  abr_v2/evidence/real10/v3/models.json   <- abr_v2/scripts_real10_v3.py:501
  abr_v2/evidence/real10/v3/test/rows.json   <- abr_v2/scripts_real10_v3.py:519
  abr_v2/evidence/real10/v4/fresh/scenarios.json   <- abr_v2/scripts_real10_v4.py:491
  abr_v2/evidence/real10/v4/inspect/sessions_8vvn3k3hmz.json   <- abr_v2/scripts_real10_v4.py:210
  analysis_nistall/fugu/ttp_s0.npz   <- analysis_nistall/fugu_train.py:157
  analysis_nistall/fugu/ttp_s0_meta.json   <- analysis_nistall/fugu_train.py:158
  datasets/puffer/windows4_train.json   <- pipeline/puffer6.py:114
  datasets/puffer/windows4_train.npz   <- pipeline/puffer6.py:118
  datasets/puffer/windows6_rp9.npz   <- pipeline/gate_rp9.py:153
  datasets/puffer/windows_dev.npz   <- pipeline/puffer4.py:129
  pipeline/PREREG4.lock   <- pipeline/lock4.py:16
  pipeline/PREREG5.lock   <- pipeline/lock5.py:21
  pipeline/PREREG6.lock   <- pipeline/lock6.py:21
  pipeline/PREREG7.lock   <- pipeline/lock7.py:21
  pipeline/R13.lock   <- pipeline/gate_r13.py:162
  pipeline/candidates4/c2.json   <- pipeline/ml5.py:209
  pipeline/candidates5/c2r.json   <- pipeline/ml6.py:108
  pipeline/fetch_test.sh   <- pipeline/common.py:77
  pipeline/p4_models/pensieve_puffer.json   <- pipeline/p4.py:93
  pipeline/p4_models/ttp4_s0_meta.json   <- pipeline/ttp4_train.py:123
  pipeline/p6_models/ml_ttp.json   <- pipeline/ml6_ttp.py:78
  pipeline/p8_specs/comparators8_final.json   <- pipeline/specs8.py:50
  realplayer/media/manifest.json   <- realplayer13/harness.py:137

== covered only by locks the gate does not run (LOCKS = ['lock6', 'lock7', 'lock8', 'lock8d', 'lock9', 'lock_rp9', 'lock_rp10', 'lock_s11', 'lock_r13']): 0 (information) ==

== UNCOVERED modules (in the gate's import graph, in no lock): 49 ==
  abr_v2/scripts_hard_report.py   <- abr_v2/scripts_real10.py:367
  abr_v2/scripts_real10.py   <- abr_v2/scripts_real10_v2.py:29
  abr_v2/scripts_real10_v2.py   <- abr_v2/scripts_real10_v4.py:32
  abr_v2/scripts_real10_v3.py   <- abr_v2/scripts_real10_v4.py:33
  abr_v2/scripts_real10_v4.py   <- pipeline/common.py:207
  abr_v2/src/abr/__init__.py   <- pipeline/puffer6.py:130
  abr_v2/src/abr/cli.py   <- abr_v2/scripts_hard_report.py:27
  abr_v2/src/abr/data/__init__.py   <- pipeline/puffer6.py:130
  abr_v2/src/abr/data/chunk_sizes.py   <- abr_v2/src/abr/config.py:64
  abr_v2/src/abr/data/real_scenarios.py   <- abr_v2/scripts_real10_v4.py:36
  abr_v2/src/abr/data/real_traces.py   <- pipeline/common.py:90
  abr_v2/src/abr/data/scenarios.py   <- abr_v2/src/abr/training/pensieve_rl.py:202
  abr_v2/src/abr/data/traces.py   <- pipeline/puffer6.py:130
  abr_v2/src/abr/eval/__init__.py   <- pipeline/specs13.py:77
  abr_v2/src/abr/eval/abandon13.py   <- pipeline/specs13.py:77
  abr_v2/src/abr/eval/ceiling.py   <- abr_v2/scripts_hard_report.py:86
  abr_v2/src/abr/eval/harness.py   <- abr_v2/src/abr/cli.py:27
  abr_v2/src/abr/eval/stats.py   <- abr_v2/src/abr/cli.py:221
  abr_v2/src/abr/export/__init__.py   <- abr_v2/src/abr/cli.py:126
  abr_v2/src/abr/export/contract.py   <- abr_v2/src/abr/cli.py:126
  abr_v2/src/abr/export/onnx_export.py   <- abr_v2/src/abr/cli.py:127
  abr_v2/src/abr/features/__init__.py   <- abr_v2/src/abr/eval/simulator.py:22
  abr_v2/src/abr/features/pipeline.py   <- abr_v2/src/abr/eval/simulator.py:22
  abr_v2/src/abr/features/schema.py   <- abr_v2/src/abr/eval/simulator.py:23
  abr_v2/src/abr/hard_suite.py   <- abr_v2/scripts_hard_report.py:31
  abr_v2/src/abr/model/__init__.py   <- abr_v2/src/abr/cli.py:83
  abr_v2/src/abr/model/network.py   <- abr_v2/src/abr/cli.py:83
  abr_v2/src/abr/model/persistence.py   <- abr_v2/src/abr/cli.py:84
  abr_v2/src/abr/policy/__init__.py   <- pipeline/specs13.py:63
  abr_v2/src/abr/policy/conformal.py   <- abr_v2/src/abr/config.py:171
  abr_v2/src/abr/policy/fugu.py   <- abr_v2/scripts_real10_v4.py:227
  abr_v2/src/abr/policy/lcb.py   <- realplayer13/control.py:40
  abr_v2/src/abr/policy/lookahead.py   <- abr_v2/src/abr/training/rcabr_train.py:22
  abr_v2/src/abr/policy/mlp_policy.py   <- abr_v2/scripts_real10_v4.py:223
  abr_v2/src/abr/policy/neural.py   <- abr_v2/src/abr/cli.py:30
  abr_v2/src/abr/policy/rcabr13.py   <- pipeline/specs13.py:50
  abr_v2/src/abr/policy/rcabr8.py   <- pipeline/roster8.py:45
  abr_v2/src/abr/policy/riskctl.py   <- pipeline/ml4.py:62
  abr_v2/src/abr/policy/riskctl2.py   <- abr_v2/scripts_real10_v2.py:84
  abr_v2/src/abr/policy/riskctl3.py   <- abr_v2/scripts_real10_v3.py:182
  abr_v2/src/abr/policy/riskctl4.py   <- abr_v2/scripts_real10_v4.py:235
  abr_v2/src/abr/policy/safety.py   <- abr_v2/src/abr/eval/ceiling.py:102
  abr_v2/src/abr/training/__init__.py   <- pipeline/p4.py:92
  abr_v2/src/abr/training/dataset.py   <- abr_v2/src/abr/cli.py:44
  abr_v2/src/abr/training/loop.py   <- abr_v2/src/abr/cli.py:86
  abr_v2/src/abr/training/select.py   <- abr_v2/src/abr/cli.py:87
  abr_v2/src/abr/training/teacher.py   <- abr_v2/src/abr/training/dataset.py:29
  pipeline/lock4.py   <- pipeline/lock5.py:18
  pipeline/lock5.py   <- pipeline/lock6.py:18
RESULT: FAIL - the lock does not cover the gate's import graph
```

## gate_rp10.py (exit 1)

```
== pipeline/gate_rp10.py: 124 repository .py files reachable (import / sys.path / script reference) ==
  UNCOVERED abr_v2/scripts_hard_report.py   <- abr_v2/scripts_real10.py:367 [import] locks=-
  UNCOVERED abr_v2/scripts_real10.py   <- abr_v2/scripts_real10_v2.py:29 [import] locks=-
  UNCOVERED abr_v2/scripts_real10_v2.py   <- abr_v2/scripts_real10_v4.py:32 [import] locks=-
  UNCOVERED abr_v2/scripts_real10_v3.py   <- abr_v2/scripts_real10_v4.py:33 [import] locks=-
  UNCOVERED abr_v2/scripts_real10_v4.py   <- pipeline/common.py:207 [import] locks=-
  UNCOVERED abr_v2/src/abr/__init__.py   <- pipeline/puffer6.py:130 [import] locks=-
  UNCOVERED abr_v2/src/abr/cli.py   <- abr_v2/scripts_hard_report.py:27 [import] locks=-
  OK        abr_v2/src/abr/config.py   <- realplayer11/control.py:34 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/data/__init__.py   <- pipeline/puffer6.py:130 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/chunk_sizes.py   <- abr_v2/src/abr/config.py:64 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/real_scenarios.py   <- abr_v2/scripts_real10_v4.py:36 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/real_traces.py   <- pipeline/common.py:90 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/scenarios.py   <- abr_v2/src/abr/training/pensieve_rl.py:202 [import] locks=-
  UNCOVERED abr_v2/src/abr/data/traces.py   <- pipeline/puffer6.py:130 [import] locks=-
  UNCOVERED abr_v2/src/abr/eval/__init__.py   <- realplayer11/control.py:35 [import] locks=-
  OK        abr_v2/src/abr/eval/abandon.py   <- abr_v2/src/abr/eval/simulator.py:172 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon10.py   <- pipeline/r10.py:44 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon11.py   <- realplayer11/control.py:134 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon9.py   <- realplayer11/play.py:26 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/abandon_rt.py   <- realplayer11/control.py:130 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/ceiling.py   <- abr_v2/scripts_hard_report.py:86 [import] locks=-
  OK        abr_v2/src/abr/eval/clustered.py   <- pipeline/p4.py:217 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/extra_metrics.py   <- pipeline/common.py:390 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/harness.py   <- abr_v2/src/abr/cli.py:27 [import] locks=-
  OK        abr_v2/src/abr/eval/metrics.py   <- abr_v2/src/abr/eval/simulator.py:21 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/physics5.py   <- pipeline/r10.py:65 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/eval/simulator.py   <- realplayer11/control.py:35 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/eval/stats.py   <- abr_v2/src/abr/cli.py:221 [import] locks=-
  UNCOVERED abr_v2/src/abr/export/__init__.py   <- abr_v2/src/abr/cli.py:126 [import] locks=-
  UNCOVERED abr_v2/src/abr/export/contract.py   <- abr_v2/src/abr/cli.py:126 [import] locks=-
  UNCOVERED abr_v2/src/abr/export/onnx_export.py   <- abr_v2/src/abr/cli.py:127 [import] locks=-
  UNCOVERED abr_v2/src/abr/features/__init__.py   <- abr_v2/src/abr/eval/simulator.py:22 [import] locks=-
  UNCOVERED abr_v2/src/abr/features/pipeline.py   <- abr_v2/src/abr/eval/simulator.py:22 [import] locks=-
  UNCOVERED abr_v2/src/abr/features/schema.py   <- abr_v2/src/abr/eval/simulator.py:23 [import] locks=-
  UNCOVERED abr_v2/src/abr/hard_suite.py   <- abr_v2/scripts_hard_report.py:31 [import] locks=-
  UNCOVERED abr_v2/src/abr/model/__init__.py   <- abr_v2/src/abr/cli.py:83 [import] locks=-
  UNCOVERED abr_v2/src/abr/model/network.py   <- abr_v2/src/abr/cli.py:83 [import] locks=-
  UNCOVERED abr_v2/src/abr/model/persistence.py   <- abr_v2/src/abr/cli.py:84 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/__init__.py   <- realplayer11/control.py:36 [import] locks=-
  OK        abr_v2/src/abr/policy/base.py   <- abr_v2/src/abr/eval/simulator.py:24 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/classics.py   <- pipeline/common.py:137 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/comparators8.py   <- pipeline/roster8.py:102 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/conformal.py   <- abr_v2/src/abr/config.py:171 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/fugu.py   <- abr_v2/scripts_real10_v4.py:227 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/lcb.py   <- realplayer11/control.py:36 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/lookahead.py   <- abr_v2/src/abr/training/rcabr_train.py:22 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/mlp_policy.py   <- abr_v2/scripts_real10_v4.py:223 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/neural.py   <- abr_v2/src/abr/cli.py:30 [import] locks=-
  OK        abr_v2/src/abr/policy/pensieve.py   <- pipeline/p4.py:91 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr.py   <- pipeline/ml4.py:61 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr10.py   <- pipeline/r9.py:119 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr5.py   <- pipeline/ml5.py:50 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/rcabr6.py   <- abr_v2/src/abr/policy/stallnet.py:16 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/rcabr8.py   <- pipeline/roster8.py:45 [import] locks=-
  OK        abr_v2/src/abr/policy/rcabr9.py   <- pipeline/r9.py:118 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/realworld.py   <- pipeline/common.py:179 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/policy/riskctl.py   <- pipeline/ml4.py:62 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/riskctl2.py   <- abr_v2/scripts_real10_v2.py:84 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/riskctl3.py   <- abr_v2/scripts_real10_v3.py:182 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/riskctl4.py   <- abr_v2/scripts_real10_v4.py:235 [import] locks=-
  UNCOVERED abr_v2/src/abr/policy/safety.py   <- abr_v2/src/abr/eval/ceiling.py:102 [import] locks=-
  OK        abr_v2/src/abr/policy/stallnet.py   <- realplayer11/control.py:131 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/policy/ttp_mpc.py   <- pipeline/p4.py:85 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/training/__init__.py   <- pipeline/p4.py:92 [import] locks=-
  OK        abr_v2/src/abr/training/capacity.py   <- pipeline/ml4.py:63 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/training/capacity6.py   <- pipeline/ml6.py:62 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/training/dataset.py   <- abr_v2/src/abr/cli.py:44 [import] locks=-
  UNCOVERED abr_v2/src/abr/training/loop.py   <- abr_v2/src/abr/cli.py:86 [import] locks=-
  OK        abr_v2/src/abr/training/pensieve_rl.py   <- pipeline/p4.py:92 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        abr_v2/src/abr/training/rcabr_train.py   <- pipeline/ml6.py:126 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED abr_v2/src/abr/training/select.py   <- abr_v2/src/abr/cli.py:87 [import] locks=-
  UNCOVERED abr_v2/src/abr/training/teacher.py   <- abr_v2/src/abr/training/dataset.py:29 [import] locks=-
  OK        analysis_nistall/fugu_train.py   <- pipeline/ml6_ttp.py:43 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim5.py   <- pipeline/ml6.py:275 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim6.py   <- pipeline/gate6.py:92 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim8c.py   <- pipeline/gate8.py:87 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim_rp10.py   <- pipeline/gate_rp10.py:214 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        pipeline/claim_rp9.py   <- pipeline/gate_rp9.py:164 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/common.py   <- pipeline/puffer.py:25 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate6.py   <- pipeline/puffer6.py:51 [script-ref] locks=lock6,lock7
  OK        pipeline/gate8.py   <- pipeline/puffer8.py:28 [script-ref] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate9.py   <- realplayer11/control.py:85 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate_rp10.py   <- (entry) [entry] locks=lock_rp10,lock_s11,lock_r13
  OK        pipeline/gate_rp9.py   <- pipeline/gate_rp10.py:173 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  UNCOVERED pipeline/lock4.py   <- pipeline/lock5.py:18 [import] locks=-
  UNCOVERED pipeline/lock5.py   <- pipeline/lock6.py:18 [import] locks=-
  OK        pipeline/lock6.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock6,lock7
  OK        pipeline/lock7.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock7
  OK        pipeline/lock8.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock8d.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock9.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock_rp10.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock_rp10,lock_s11,lock_r13
  OK        pipeline/lock_rp9.py   <- pipeline/gate_rp10.py:50 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/metrics3.py   <- pipeline/p4.py:25 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml4.py   <- pipeline/p4.py:134 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml5.py   <- pipeline/ml6.py:79 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml6.py   <- pipeline/gate6.py:90 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml6_ttp.py   <- pipeline/ml6.py:371 [script-ref] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ml8.py   <- pipeline/gate9.py:93 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/p4.py   <- realplayer11/control.py:162 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer.py   <- pipeline/puffer6.py:31 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer4.py   <- pipeline/gate_rp10.py:144 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer6.py   <- pipeline/gate_rp10.py:142 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/puffer8.py   <- pipeline/ml8.py:46 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/r10.py   <- realplayer11/control.py:94 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/r11.py   <- realplayer11/control.py:120 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        pipeline/r9.py   <- pipeline/gate9.py:95 [import] locks=lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/roster8.py   <- pipeline/ml8.py:60 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/specs8.py   <- realplayer11/control.py:86 [import] locks=lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/startup_fairness.py   <- pipeline/ml6.py:97 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ttp4_train.py   <- pipeline/ml6_ttp.py:37 [import] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        pipeline/ttp6_train.py   <- pipeline/ml6.py:374 [script-ref] locks=lock6,lock7,lock8,lock8d,lock9,lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer11/control.py   <- pipeline/gate_rp10.py:143 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        realplayer11/decider.py   <- realplayer11/harness.py:150 [script-ref] locks=lock_rp10,lock_s11,lock_r13
  OK        realplayer11/harness.py   <- realplayer11/play.py:19 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        realplayer11/play.py   <- pipeline/gate_rp10.py:215 [import] locks=lock_rp10,lock_s11,lock_r13
  OK        realplayer11/server.py   <- realplayer11/harness.py:165 [script-ref] locks=lock_rp10,lock_s11,lock_r13
  OK        realplayer11/session.py   <- realplayer11/harness.py:211 [script-ref] locks=lock_rp10,lock_s11,lock_r13
  OK        realplayer9/control.py   <- pipeline/gate_rp10.py:143 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/decider.py   <- realplayer11/harness.py:150 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/harness.py   <- realplayer11/play.py:19 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/play.py   <- pipeline/gate_rp10.py:215 [import] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/server.py   <- realplayer11/harness.py:165 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13
  OK        realplayer9/session.py   <- realplayer11/harness.py:211 [script-ref] locks=lock_rp9,lock_rp10,lock_s11,lock_r13

== search roots (6) ==
  abr_v2   (sys.path at pipeline/common.py:24)
  abr_v2/src   (sys.path at pipeline/gate_rp10.py:135)
  analysis_nistall   (sys.path at pipeline/ml6_ttp.py:33)
  pipeline   (script directory (sys.path[0]))
  realplayer11   (sys.path at pipeline/gate_rp10.py:136)
  realplayer9   (sys.path at pipeline/gate_rp9.py:142)

== ambiguous module names (same dotted name under several roots; all candidates followed) ==
  pipeline/gate_rp10.py:143: control -> realplayer11/control.py, realplayer9/control.py
  pipeline/gate_rp10.py:215: play -> realplayer11/play.py, realplayer9/play.py
  pipeline/gate_rp9.py:149: control -> realplayer11/control.py, realplayer9/control.py
  pipeline/gate_rp9.py:188: play -> realplayer11/play.py, realplayer9/play.py
  pipeline/gate_rp9.py:360: play -> realplayer11/play.py, realplayer9/play.py
  realplayer11/decider.py:37: control -> realplayer11/control.py, realplayer9/control.py
  realplayer11/play.py:19: harness -> realplayer11/harness.py, realplayer9/harness.py
  realplayer11/play.py:28: control -> realplayer11/control.py, realplayer9/control.py
  realplayer9/decider.py:31: control -> realplayer11/control.py, realplayer9/control.py
  realplayer9/play.py:19: harness -> realplayer11/harness.py, realplayer9/harness.py
  realplayer9/play.py:28: control -> realplayer11/control.py, realplayer9/control.py

== data files referenced by string constant, immutable, covered by no lock (information only): 33 ==
  .git/rp10_git.lock   <- pipeline/gate_rp10.py:82
  .git/rp9_git.lock   <- pipeline/gate_rp9.py:85
  _work/scopus/pensieve/video_sizes.json   <- abr_v2/src/abr/data/chunk_sizes.py:29
  abr_v2/evidence/real10/models/pensieve_ctrl13.pt   <- abr_v2/scripts_real10_v4.py:271
  abr_v2/evidence/real10/models/pensieve_v12.pt   <- abr_v2/scripts_real10_v4.py:270
  abr_v2/evidence/real10/scenarios.json   <- abr_v2/scripts_real10.py:102
  abr_v2/evidence/real10/test/rows.json   <- abr_v2/scripts_real10.py:372
  abr_v2/evidence/real10/v3/fresh/inspect.json   <- abr_v2/scripts_real10_v3.py:73
  abr_v2/evidence/real10/v3/fresh/scenarios.json   <- abr_v2/scripts_real10_v3.py:149
  abr_v2/evidence/real10/v3/models.json   <- abr_v2/scripts_real10_v3.py:501
  abr_v2/evidence/real10/v3/test/rows.json   <- abr_v2/scripts_real10_v3.py:519
  abr_v2/evidence/real10/v4/fresh/scenarios.json   <- abr_v2/scripts_real10_v4.py:491
  abr_v2/evidence/real10/v4/inspect/sessions_8vvn3k3hmz.json   <- abr_v2/scripts_real10_v4.py:210
  analysis_nistall/fugu/ttp_s0.npz   <- analysis_nistall/fugu_train.py:157
  analysis_nistall/fugu/ttp_s0_meta.json   <- analysis_nistall/fugu_train.py:158
  datasets/puffer/windows4_train.json   <- pipeline/puffer6.py:114
  datasets/puffer/windows4_train.npz   <- pipeline/puffer6.py:118
  datasets/puffer/windows6_rp10.npz   <- pipeline/gate_rp10.py:147
  datasets/puffer/windows6_rp9.npz   <- pipeline/gate_rp9.py:153
  datasets/puffer/windows_dev.npz   <- pipeline/puffer4.py:129
  pipeline/PREREG4.lock   <- pipeline/lock4.py:16
  pipeline/PREREG5.lock   <- pipeline/lock5.py:21
  pipeline/PREREG6.lock   <- pipeline/lock6.py:21
  pipeline/PREREG7.lock   <- pipeline/lock7.py:21
  pipeline/candidates4/c2.json   <- pipeline/ml5.py:209
  pipeline/candidates5/c2r.json   <- pipeline/ml6.py:108
  pipeline/fetch_test.sh   <- pipeline/common.py:77
  pipeline/p11_specs/cand_r11a.json   <- realplayer11/control.py:80
  pipeline/p4_models/pensieve_puffer.json   <- pipeline/p4.py:93
  pipeline/p4_models/ttp4_s0_meta.json   <- pipeline/ttp4_train.py:123
  pipeline/p6_models/ml_ttp.json   <- pipeline/ml6_ttp.py:78
  pipeline/p8_specs/comparators8_final.json   <- pipeline/specs8.py:50
  realplayer/media/manifest.json   <- realplayer11/harness.py:137

== covered only by locks the gate does not run (LOCKS = ['lock6', 'lock7', 'lock8', 'lock8d', 'lock9', 'lock_rp9', 'lock_rp10']): 0 (information) ==

== UNCOVERED modules (in the gate's import graph, in no lock): 47 ==
  abr_v2/scripts_hard_report.py   <- abr_v2/scripts_real10.py:367
  abr_v2/scripts_real10.py   <- abr_v2/scripts_real10_v2.py:29
  abr_v2/scripts_real10_v2.py   <- abr_v2/scripts_real10_v4.py:32
  abr_v2/scripts_real10_v3.py   <- abr_v2/scripts_real10_v4.py:33
  abr_v2/scripts_real10_v4.py   <- pipeline/common.py:207
  abr_v2/src/abr/__init__.py   <- pipeline/puffer6.py:130
  abr_v2/src/abr/cli.py   <- abr_v2/scripts_hard_report.py:27
  abr_v2/src/abr/data/__init__.py   <- pipeline/puffer6.py:130
  abr_v2/src/abr/data/chunk_sizes.py   <- abr_v2/src/abr/config.py:64
  abr_v2/src/abr/data/real_scenarios.py   <- abr_v2/scripts_real10_v4.py:36
  abr_v2/src/abr/data/real_traces.py   <- pipeline/common.py:90
  abr_v2/src/abr/data/scenarios.py   <- abr_v2/src/abr/training/pensieve_rl.py:202
  abr_v2/src/abr/data/traces.py   <- pipeline/puffer6.py:130
  abr_v2/src/abr/eval/__init__.py   <- realplayer11/control.py:35
  abr_v2/src/abr/eval/ceiling.py   <- abr_v2/scripts_hard_report.py:86
  abr_v2/src/abr/eval/harness.py   <- abr_v2/src/abr/cli.py:27
  abr_v2/src/abr/eval/stats.py   <- abr_v2/src/abr/cli.py:221
  abr_v2/src/abr/export/__init__.py   <- abr_v2/src/abr/cli.py:126
  abr_v2/src/abr/export/contract.py   <- abr_v2/src/abr/cli.py:126
  abr_v2/src/abr/export/onnx_export.py   <- abr_v2/src/abr/cli.py:127
  abr_v2/src/abr/features/__init__.py   <- abr_v2/src/abr/eval/simulator.py:22
  abr_v2/src/abr/features/pipeline.py   <- abr_v2/src/abr/eval/simulator.py:22
  abr_v2/src/abr/features/schema.py   <- abr_v2/src/abr/eval/simulator.py:23
  abr_v2/src/abr/hard_suite.py   <- abr_v2/scripts_hard_report.py:31
  abr_v2/src/abr/model/__init__.py   <- abr_v2/src/abr/cli.py:83
  abr_v2/src/abr/model/network.py   <- abr_v2/src/abr/cli.py:83
  abr_v2/src/abr/model/persistence.py   <- abr_v2/src/abr/cli.py:84
  abr_v2/src/abr/policy/__init__.py   <- realplayer11/control.py:36
  abr_v2/src/abr/policy/conformal.py   <- abr_v2/src/abr/config.py:171
  abr_v2/src/abr/policy/fugu.py   <- abr_v2/scripts_real10_v4.py:227
  abr_v2/src/abr/policy/lcb.py   <- realplayer11/control.py:36
  abr_v2/src/abr/policy/lookahead.py   <- abr_v2/src/abr/training/rcabr_train.py:22
  abr_v2/src/abr/policy/mlp_policy.py   <- abr_v2/scripts_real10_v4.py:223
  abr_v2/src/abr/policy/neural.py   <- abr_v2/src/abr/cli.py:30
  abr_v2/src/abr/policy/rcabr8.py   <- pipeline/roster8.py:45
  abr_v2/src/abr/policy/riskctl.py   <- pipeline/ml4.py:62
  abr_v2/src/abr/policy/riskctl2.py   <- abr_v2/scripts_real10_v2.py:84
  abr_v2/src/abr/policy/riskctl3.py   <- abr_v2/scripts_real10_v3.py:182
  abr_v2/src/abr/policy/riskctl4.py   <- abr_v2/scripts_real10_v4.py:235
  abr_v2/src/abr/policy/safety.py   <- abr_v2/src/abr/eval/ceiling.py:102
  abr_v2/src/abr/training/__init__.py   <- pipeline/p4.py:92
  abr_v2/src/abr/training/dataset.py   <- abr_v2/src/abr/cli.py:44
  abr_v2/src/abr/training/loop.py   <- abr_v2/src/abr/cli.py:86
  abr_v2/src/abr/training/select.py   <- abr_v2/src/abr/cli.py:87
  abr_v2/src/abr/training/teacher.py   <- abr_v2/src/abr/training/dataset.py:29
  pipeline/lock4.py   <- pipeline/lock5.py:18
  pipeline/lock5.py   <- pipeline/lock6.py:18
RESULT: FAIL - the lock does not cover the gate's import graph
```
