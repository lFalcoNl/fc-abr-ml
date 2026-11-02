# Amendment RP13-1 (execution only): 60 worker machines; the coordinating session does not play

Registered 2026-11-02 18:42 UTC by the coordinating session (https://claude.ai/code/session_01N7LgNujEPt2h6HbLCt3xfW),
**before any RP13 window was played or pushed**: `pipeline/p13_runs/sealed_rp13/` holds 0 rows and no shard; the only
RP13 shard ever started (on the coordinating machine, 2026-10-31 and 2026-11-02) was stopped at 0 rows at
2026-11-02T18:21:51Z (`p13_runs/rp13_ops/m0/interruptions.log`). Nothing about the data, the candidate, the comparators,
the metrics, the claims or the analysis changes. PREREG_R13.md itself is not edited; this file amends its section 5
(execution) and RP13_WORKER.md.

## 1. What changes

| item | PREREG_R13 section 5 / gate at ece3bff | this amendment |
|---|---|---|
| worker machines | 10 (machine 0 coordinates **and** plays) | 60 cloud sessions, K = 0..59; the coordinating session plays nothing |
| window -> machine | window i on machine i mod 10 (600 each) | window i on worker i mod 60 (100 each) |
| segments | 12 segments of 50 windows per machine (`PUSH_EVERY` 500) | 2 segments of 50 windows per machine (`PUSH_EVERY` 3000: segments end at 3000 and 6000) |
| lanes per machine | 8 | 8 |
| coordinator | runs `rp13_final_poller.sh` and its own shard | runs only `rp13_final_poller.sh` |

The only change to a locked file is two constants in `pipeline/gate_r13.py`:

```
-MACHINES = 10
-PUSH_EVERY = 500                                     # 50 windows per machine per segment
+MACHINES = 60                                        # Amendment RP13-1 (was 10; the coordinator does not play)
+PUSH_EVERY = 3000                                    # 50 windows per machine per segment (Amendment RP13-1; was 500)
```

`python pipeline/lock_r13.py write "Amendment RP13-1 ..."` rewrites `R13.lock` (the LEDGER lock event lists the changed
files: `pipeline/gate_r13.py` only). `RP13_WORKER.md` (not locked) is updated to K = 0..59.

## 2. What does not change

The week (2023-12-01..07, draw `p13/draw_r13.json`, sha256 2edd5bbb...), its 6000 windows and their order, the ML slot
seed rule (window i plays seed i mod 5), the candidate (`cand_r11c.json`, sha256 12e335a7...), the six comparators, the
metrics, `claim13`'s primary and secondary lists and margins, alpha 0.05, no early stopping, one final analysis when all
6000 windows are on `main`, the harness (`realplayer13`, Chromium 141.0.7390.37, mahimahi), 8 lanes per machine.

The machine that plays a window is not an input to any statistic: all slots of window i (the ML seed slot and every
comparator) are played on the same machine, back to back, by the same `play()` call, so every paired difference is
within-machine; the assignment i mod 60 is fixed before play and independent of the trace content (windows are in hash
order). `gate_r13.py final` merges the shards by window index after checking that every shard holds only its owner's
windows.

## 3. Why

The owner requires the browser test to finish in hours, not days: the first RP13 launch (2026-10-31 18:40 UTC, 10
sessions) was killed by the account's weekly usage limit and produced 0 windows in two days. At about 25 minutes per
window per lane and 8 lanes, 6000 windows take about 31 h of play on 10 machines and about 5.2 h on 60 (plus setup and
the week build, about 2 h). Two segments per machine keep the number of pushes to `main` at 120 (60 x 2, the same as 10 x 12) and give every
machine an equal load (100 windows).

## 4. The logged look

The `rp13` look logged in `TEST_LOOKS.jsonl` at commit ece3bff records `"machines": 10`. It is not re-logged: logging is
not a look, and the fields the gate verifies before playing (candidate hash, draw hash, week, no final result) are
unchanged. This file and the LEDGER entries (`R13-amend-1`) are the record of the deviation; the final report must cite
them.

## 5. Risks accepted

- 60 concurrent containers: more sessions can be lost (restarts, limits). A lost worker K is taken over by a new session
  with the same K (RP13_WORKER.md step 6): the gate restores K's pushed rows from `shards/mK.jsonl` and replays only the
  windows not yet pushed.
- Push contention at the two segment boundaries: the gate pulls with rebase and retries pushing (0, 2, 4, 8, 16 s); a
  shard whose push fails stays committed locally and is pushed with the next segment or restart.
- Worker K = 0 and the coordinator both used `rp13_ops/m0/`: from this amendment on the coordinator writes only to
  `rp13_ops/coordinator.log` and never changes `m0/interruptions.log` again (worker 0's gate commits it).
- Every interruption class is counted and reported in the final report, as for RP10 (PARTB8_REPORT.md section 11).
