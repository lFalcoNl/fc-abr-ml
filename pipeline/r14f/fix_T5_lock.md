# T5 report: lock_r14 and the import graph

Files changed: pipeline/lock_r14.py, pipeline/import_graph.py, pipeline/r14/import_graph_report.md (regenerated), new pipeline/test_lock_r14.py.

## Changes (findings)
- leakage-2: NEW now lists from_findings14, dry_compare_r14, gate_r14_selftest, prereg14_check, the 8 ops scripts/docs, video_sizes.json, PREREG4-7.lock;
  GLOBS = abr_v2/src/abr/**/*.py; HARNESS = "realplayer14" (rglob minus runs/). Data refs now COUNT as problems unless locked or declared in DATA_OK
  (12 legacy refs, each with a static-evidence reason; the dynamic audit should confirm them). Wildcard digest keys (realplayer/media/*) count as coverage.
- F-leakage-3: DYNAMIC_OK = [("pipeline/import_graph.py", 408, ...)] honoured by import_graph.check_graph(dynamic_ok=...); a stale entry (line moved) is itself a problem.
  If anyone edits import_graph.py above line 408 the entry must be updated (test_real_config... fails loudly).
- F-leakage-4: harness dir is a search root; ambiguous module names are fatal (strict_ambiguous). Needed two walker fixes: a declared
  `file::syspath:<text>` prune (gate_rp9._prepare puts realplayer9 on sys.path inside a function gate_r14 never calls: gate_r14 imports gate_rp9 only for log_lines()),
  and a relative script name now resolves against the first matching base only (previously realplayer14/harness.py "decider.py" also pulled realplayer9/decider.py).
  Suggestion for T1 (not required): move log_lines out of gate_rp9 import to drop the prune.
- F-leakage-6: lock_r14.environment_record() (python, torch/numpy/scipy/itu_p1203/pandas versions, sha256 of `pip freeze`, fallback importlib.metadata);
  written into R14.lock ("environment") and the LEDGER lock event; `check` prints WARNING (exit 0) on mismatch.
- F-leakage-7: lock_preconditions(): base R13.lock must have sha256 5906ef80...; write refuses (exit 2) while TEST_LOOKS.jsonl has an rp13 look logged without result.
- leakage-5: check/status print an INFO line on gate_s11. Note: gate_s11.py IS among the locked files via lock_r13's chain (locked history, not in gate_r14 LOCKS); informational only.
- TODO markers: the placeholder PRUNE TODO(confirm) is resolved with a reason; the 3 candidate placeholders remain as documented DRAFT markers (write refuses while open; status reports them separately and returns 0 if no other problem).

## Commands and output
- `python3 pipeline/import_graph.py --self-test` -> `import_graph self-test OK`
- `python3 pipeline/lock_r14.py --self-test` -> `lock_r14 self-test: 11 scenarios passed (...)` / `lock_r14 self-test OK`
- `python3 -m pytest -q pipeline/test_lock_r14.py` -> `12 passed in 2.65s` (write refused on uncovered import, unlisted data ref, undeclared/stale dynamic import, ambiguity; harness rglob; globs; environment record + warning; rp13 look; base sha; abandoned gate; real-config checks). The tests could not pass before (the APIs did not exist).
- `python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py` (final, after T1-T4 edits to claim14, gate_r14_selftest, ops scripts, realplayer14):
  open TODO markers: 3 (3 documented DRAFT, 0 other); files to lock: 296; missing: 0; import-graph test: OK; preconditions OK; `problems: 0`.
- lock_rp10 / lock_s11 / lock_r13 check: RP10.lock OK, S11.lock OK, R13.lock OK. `lock_r14.py write` was never run.

## Open
- DATA_OK entries and the two prunes are static judgements; confirm with the audit-hook dynamic run before the freeze.
- Re-run `lock_r14.py status` after the final edit of any walked file (new imports of uncovered modules are caught, as intended).
