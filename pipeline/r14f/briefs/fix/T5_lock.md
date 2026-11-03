# Work package T5: lock_r14 and the import graph (Sonnet implementer)
Read pipeline/r14f/briefs/fix/COMMON_B.md first. Files you own: pipeline/lock_r14.py, pipeline/import_graph.py, pipeline/r14/import_graph_report.md
(regenerate), a new pipeline/test_lock_r14.py. Report: pipeline/r14f/fix_T5_lock.md. lock_r13.py and the older locks are locked history.

Findings to close: leakage-2 (NEW must cover every module reachable from pipeline/gate_r14.py: from_findings14, claim14, dry_compare_r14,
gate_r14_selftest, the whole abr_v2/src/abr closure (simplest: every abr_v2/src/abr/**/*.py), pipeline/metrics13.py etc. as the walk
reports, the data reference _work/scopus/pensieve/video_sizes.json, the harness directory realplayer14/** (rglob), and the operational
scripts keeper_r14.sh, rp14_machine_setup.sh, rp14_final_poller.sh, rp14_status.sh, rp14_m0_restore.sh, rp14_kill.py, RP14_WORKER.md,
launch_checklist_r14.md), F-leakage-3 (a declared, justified dynamic-import exemption list DYNAMIC_OK = [('pipeline/import_graph.py',
line, 'importlib.import_module in the walker itself')] that graph_test honours; lock_r14 status must reach 0 problems), F-leakage-4
(HARNESS = 'realplayer14' at the repository root; the walk's search roots include it; 'ambiguous' (two play.py candidates) must be empty
or the test fails), leakage-2's data refs counted as problems unless locked, F-leakage-6 (environment pinning: lock_r14 write records
python version, torch/numpy/scipy/itu_p1203 versions and a sha256 of `pip freeze` into the LEDGER lock event, and lock_r14 check
compares the current environment to the recorded one and prints a WARNING (not a failure) on mismatch; the gate's shard commit can
carry the same record: expose lock_r14.environment_record()), F-leakage-7 (the lock's base is R13.lock as rewritten by RP13-2
(sha256 5906ef80...); check that lock_r14 would refuse to write while pipeline/TEST_LOOKS.jsonl holds an rp13 look without a result,
which is now moot but keep the rule), leakage-5 (lock_r14 check also confirms that no gate of an abandoned look (gate_s11.py) is in
LOCKS; informational).
Tests: python3 pipeline/import_graph.py --self-test; python3 pipeline/lock_r14.py --self-test; python3 pipeline/lock_r14.py status
--gate pipeline/gate_r14.py -> 0 TODO markers except the documented DRAFT ones, 0 missing files, graph OK, 0 problems; pytest
pipeline/test_lock_r14.py (a throw-away repo: write refused on an uncovered import, on an unlisted data ref, on an unresolved dynamic
import not in DYNAMIC_OK; environment record present). Do NOT run `lock_r14.py write` on the real repository (that is the freeze; it
needs the owner). Record every command and output in your report.
