# PIPELINE_R14F: the pipeline plan of record for R14 (stage 0 to stage 5)

Written 2026-11-03 on branch `claude/r14-fable` against HEAD `acc7444c` ("R14F integration: gate/keeper/poller/checklist
wired together"), by the Fable re-audit session, and re-checked at HEAD `86fb90a4` (15:43:21Z), which three commits made while
this file was written. Nothing in this file is a result, and nothing in it registers anything: R14 is
not frozen (`DRAFT = True` in `pipeline/gate_r14.py:85`), no R14 week is drawn (`SEED = None` in `pipeline/draw_r14.py:58`),
no R14 look is logged (`pipeline/TEST_LOOKS.jsonl` has 41 lines and no R14 entry), and no sealed row was opened to write it.

**What this file supersedes.** It replaces `pipeline/PIPELINE_R14.md` (written on `claude/r14-audit` before the RP13 result
and before the owner's 50-session layout) as the pipeline plan of record. `PIPELINE_R14.md` stays in the tree as history. The
audit of record is `pipeline/AUDIT_R14F.md`; the protocol draft is `pipeline/PREREG_R14.md` (DRAFT, not frozen); the test record
of the current tree is `pipeline/r14f/TESTS.md` (29 commands, all PASS, run after the phase B integration edits).

**Conventions.** Paths are repository-relative. "TESTS row n" means row n of `pipeline/r14f/TESTS.md`. Every number names the
file it comes from. "Not verified" marks anything this writer did not check. "Coordinator" is the one coordinating session; under
the owner's layout it also plays machine 0. "Worker K" is a Haiku worker session that plays machine K, K = 1..49. "Owner" is
the human owner.

**Changes after the test sweep (not covered by `TESTS.md`).** `git diff --stat acc7444c HEAD` touches `DECISIONS.md`,
`STATE.json`, `pipeline/LEDGER.jsonl` (the R14F-dev-3 line), `pipeline/r14/.gitignore` and `pipeline/gate_r14.py` (11 lines,
commit `79d63a99`: `cmd_dry` takes `GATE_DRY_SPLIT`, development splits only, and writes `summary.json`). `TESTS.md` ran at
`acc7444c`, so the `cmd_dry` change is not covered by any row there (not verified). Line numbers of `gate_r14.py` below are those
of `86fb90a4`.

## 0. Header: the four critic gaps and how each is closed

`pipeline/r14/critic2_completeness.md` named nine gaps; gaps 1 to 4 are the ones `AUDIT_R14F.md` section 5 tracks.

| gap (critic2) | status now | evidence |
|---|---|---|
| 1. `AUDIT_R14.md` stale against the r14 tree | Closed by supersession. | `AUDIT_R14F.md` is the audit of record (its header, "What this file supersedes"); it re-checked all 46 Opus findings and added 52 new ones, each judged by two verifier lenses (`AUDIT_R14F.md` "Method in 5 lines"). `AUDIT_R14.md` stays as history and is not edited (`AUDIT_R14F.md` section 5, row 1). |
| 2. "Pre-stated" gates not verifiable from file times | Closed for the R14F development runs; still open for the Opus fix gates. | R14F's own runs put the hypothesis and acceptance rule in `pipeline/LEDGER.jsonl` in a commit before the run: R14F-dev-1 is `LEDGER.jsonl:404`, commit `14681047` at 2026-11-03T14:32:58Z, and its play process started at 14:34:00Z (`ps -o lstart` of the running `planner_ablation.py play`, and the 14:34:00Z mtime of `pipeline/r14/planner_runs/rp9/positions.json`). R14F-dev-2 is `LEDGER.jsonl:406`, commit `620f08d5` at 15:11:54Z; its full run has not started (`pipeline/r14/results_r11c_variants/` holds only `rp9_dry/`). Correction for honesty: that `rp9_dry/` directory holds 10 files of one variant (`v_thr20_s0..s4`) with mtimes 15:11:17Z to 15:11:27Z, which is about 30 s **before** the hypothesis commit. It is a code-path dry run on development data, and its rows were not opened by this writer. The Opus fix gates (`pipeline/r14/exp_outage_forecast.py`, `pipeline/r14/exp_real_trigger.py`) stay "stated in untracked files, order not verifiable": the files are tracked now, but the critic found their gate lines written after their result files, no finder re-checked that (`AUDIT_R14F.md` section 5 row 2), and `pipeline/r14/LEDGER_R14_append_AUDIT8.md` was never inserted into the LEDGER (407 lines, no `R14-audit` id). |
| 3. `PIPELINE_R14.md` contradicts itself | Closed by this file. | `PIPELINE_R14.md` still says the coordinator plays nothing, M must divide 120 (12 proposed), segments of 50, and the move of the files happens in the freeze commit (`AUDIT_R14F.md` section 5 row 3 lists the lines). This file states the current tree instead. `PIPELINE_R14.md` is not edited beyond a 3-line "superseded" note at its top. |
| 4. Browser ablation arms not resolvable | Arm resolution closed; the pilot itself not run. | `realplayer14/control.py:106` `ablation_spec` resolves `trig:<comp>:s<k>`, `a1:<cand>:ml_s<k>` and `a1:ttp_mpc`/`ttp_mpc6`; `realplayer14/tests/test_control14_arms.py` (26 passed in `pipeline/r14f/fix_T2_harness.md`; part of the 92 passed of TESTS row 15). `realplayer14/pilot14.py` has the presets `--windows ablation` (238 distinct windows, six slots) and `--windows pool` (rp9 `step5`, 600 windows, the ML and all 10 comparators). Neither pilot has run (`realplayer14/runs/` does not exist). |

## 1. The layout as it is now

**Files at their final paths.** Commit `187e9ef1` (2026-11-03T15:08:34Z, DECISIONS.md entry "15:12Z: layout") moved the R14
runtime drafts with `git mv` before the freeze, so every test and lock walk runs in the final layout:

- `pipeline/`: `gate_r14.py`, `gate_r14_selftest.py`, `claim14.py`, `lock_r14.py`, `import_graph.py`, `draw_r14.py`,
  `from_findings14.py`, `dry_compare_r14.py`, `prereg14_check.py`, `test_from_findings14.py`, `test_claim14.py`,
  `test_lock_r14.py`, `test_rp14_worker_wait.sh`, `keeper_r14.sh`, `rp14_machine_setup.sh`, `rp14_final_poller.sh`,
  `rp14_status.sh`, `rp14_m0_restore.sh`, `rp14_kill.py`, `RP14_WORKER.md`, `launch_checklist_r14.md`, `PREREG_R14.md` (DRAFT).
- `realplayer14/` at the repository root (harness, `pilot14.py`, `tests/`).
- Audit material and experiments stay in `pipeline/r14/` (`exp_*.py`, `comparator14.py`, `planner_ablation.py`, `results_*`,
  notes) and `pipeline/r14f/` (re-audit notes, fix reports, `TESTS.md`).
- Outputs that do not exist yet: `pipeline/R14.lock`, `pipeline/p14/draw_r14.json`, `pipeline/p14_runs/sealed_{confirm14,test14,rp14}/`,
  `pipeline/p14_runs/rp14_ops/` (`coordinator.log`, `LAUNCH`, `mK/`) (paths from `gate_r14.py:91-105`, `lock_r14.py:57,78`).

**Draft constants** (`gate_r14.py:85-112`, `claim14.py:61-96`, checked against `PREREG_R14.md` section 8 by TESTS row 26,
"PREREG_R14 check OK: nothing open, constants agree"):

| constant | value | file |
|---|---|---|
| `DRAFT` | True (every sealed command refuses; `dry` and `protocol` work) | `gate_r14.py:85` |
| `CAND_NAME` | `r11c` (`pipeline/p11_specs/cand_r11c.json`) | `gate_r14.py:88` |
| `MACHINES`, `PUSH_EVERY`, `SEGMENT` | 50, 3000, 60 (`PUSH_EVERY // MACHINES`) | `gate_r14.py:97,98,112` |
| `ORDER_SEED`, `RP_WINDOWS`, `SIM_WEEKS` | 14052, 6000, confirm14 1500 / test14 3000 | `gate_r14.py:94-99` |
| `LOST_DEADLINE_H` | 30.0 h after the `launch` line | `gate_r14.py:638` |
| comparators | 10: R13's six, `ttp_mpc`, `cons_robustmpc_h8`, `cons_mpc_h8`, `cons_bola_bt12` | `claim14.py:61-64` |
| `NI_STALL` | rebuffer_s 0.02, rebuffer_ratio 0.0001, stall_count 0.01, longest_stall_s 0.02, stalled 0.005 | `claim14.py:71` |
| `PRIMARY_P1203` | None (P.1203 secondary under three inputs) | `claim14.py:73,80` |
| `MAX_EXCLUDED`, `MIN_ANALYSED` | 30, 4800 | `claim14.py:86-87` |
| bootstrap seeds, alpha | 14050 decides, 14051 reported, 0.05 | `PREREG_R14.md` section 8 |

`python3 pipeline/gate_r14.py protocol` (TESTS row 5) prints `"windows_per_machine": [120], "segments": 2,
"segment_windows_per_machine": 60, "windows_per_machine_seed": [24], "windows_per_machine_seed_segment": [12], "problems": []`
and `CONSISTENT`.

**What the freeze commit changes** (nothing else is edited at the freeze):
1. `gate_r14.py:85` `DRAFT = False`; the `TODO(D1)`, `TODO(D10)` and `TODO(freeze)` comments at `:85,88,97,99` resolved.
2. `lock_r14.py:79-86` `CANDIDATE_FILES`: the three placeholder strings replaced by the candidate spec, its model files
   (`PREREG_R14.md` section 1 lists the 20 model files with sha256 prefixes) and any new policy modules; `write` refuses while
   they are open (TESTS row 12: "write still refuses while the 3 DRAFT placeholders are open").
3. `PREREG_R14.md`: title from "DRAFT, not frozen" to frozen; each owner answer of its "Open for the owner" list written in;
   two stale sentences corrected (its section 5 says the keeper has no HEAD == LAUNCH check and that the staged Chromium hash is
   not verified; both are now implemented and tested: TESTS row 16 and `pipeline/r14f/fix_T2_harness.md` operations-6).
4. If R14F-dev-2 meets its committed rule, the candidate changes (`CAND_NAME`, the spec in `pipeline/p14_specs/`, PREREG
   section 1); otherwise r11c stays.
The draw seed is **not** part of the freeze commit; it gets its own commit before the draw (stage 2).

## 2. Stage 0: development (open data only)

**Allowed data** (`pipeline/r14f/briefs/fix/COMMON_B.md`): rp9 (`datasets/puffer/windows6_rp9.*`, the 2024-07 week, burned
since R11-start), trainsel (train6 positions 8000-8999), `realplayer11/runs`, `pipeline/p10_runs`, `pipeline/p11_runs/t15_rp9`,
`pipeline/r14/results_*`. Never: the sealed directories and week tables of rp13, rp10, s11, confirm13, test13, sealed9, or the raw
Puffer months 2023-02, 2023-11, 2023-12, 2024-04, 2024-08.

**What ran.**

| run | where | LEDGER | state |
|---|---|---|---|
| D1 `exp_from_findings --run --stage all` (comparator fairness bundle, P.1203 inputs; rp9 1500 + trainsel grid) | coordinator, results committed on `claude/r14-audit` (27cf1e0) | hypothesis `:399` (05:24:10Z), dev_result `:400` | done: `pipeline/r14/results_from_findings/full/score.txt` |
| D2 `exp_ssim_bounded --full --go` | coordinator, `claude/r14-audit` | `:399`, dev_result `:401` | done: no arm feasible (all 22 fail the pre-stated F2 guard) |
| D3 `exp_comparator_hardening --full --go` (73 arms) | coordinator slice 0 plus Haiku runner slices 1..8 (DECISIONS.md 14:45Z) | `:399` | **results pending** (`pipeline/r14/results_comparator_hardening/` holds `dry`, `pilot`, `full_estimate.out` only on this branch) |
| D4 `exp_tcpinfo_planner --full --go --splits rp9` | coordinator (train) plus runner slices (play) (DECISIONS.md 14:45Z) | `:399` | **results pending** (`pipeline/r14/results_tcpinfo_planner/` holds `dry`, `timing_dry.json` only) |
| R14F-dev-1 planner ablation, `pipeline/r14/planner_ablation.py play --split rp9 --arms all --workers 3`, 34 arms, 3000 rp9 windows | this machine, nice 19 | hypothesis `:404`, commit `14681047`, written before the run | **running** at the time of writing (play processes alive since 14:34:00Z); descriptive only, no accept/reject; feeds D6 |
| R14F-dev-2 r11c variants, `pipeline/r14/exp_r11c_variants.py play --split rp9 --n 1500 --workers 3` then score (v_thr20, v_pers2, v_sw32, v_sp15) | this machine, queued behind dev-1 | hypothesis and rule `:406`, commit `620f08d5` | **not started** (only the dry run of section 0); a variant replaces r11c only if it meets rules A1 to A4 of `:406` |
| R14F-dev-3 readiness run of the gate's own simulator path: `GATE_DRY_OUT=pipeline/r14/results_readiness/rp9 WORKERS=3 gate_r14.py dry 3000`, then `GATE_DRY_SPLIT=trainsel ... dry 1000` | this machine, queued behind dev-2 (DECISIONS.md 15:50Z) | hypothesis and rule `:407`, commit `79d63a99` (15:43:09Z) | **not started**; accepts nothing: R1 it must complete on both splits, R2 every primary test r11c fails is listed in `PREREG_R14.md` section 7 before the freeze without changing the primary list or margins, R3 the `summary.json` files are committed as is |

Each run gets a `dev_result` line naming its rows file after it ends; none exists yet for D3, D4 or R14F-dev-1/-2/-3.

**Exit criterion of stage 0.** The brief's rule (`pipeline/AUDIT_PROMPT_R14.md:99-100`): a fix is accepted only if, on
development data, it does not lose any primary test the current candidate wins and improves the weakest margins. For R14F-dev-2
that rule is made concrete as A1 to A4 in `LEDGER.jsonl:406`. If no variant passes, `PREREG_R14.md` section 1 keeps "r11c stays
the candidate because no fix was accepted". Stage 0 also needs: the R14F-dev-1 rows and `score_all.json` committed (PREREG D6
cites them), the D3/D4 `dev_result` lines, and the 15 stall NI power rows still missing from `PREREG_R14.md` section 3.

**Still open: the browser pilots (not run).**
- Full-pool pilot (F-rp13risk-4): `cd abr_v2 && python ../realplayer14/pilot14.py --windows pool --slots pool --tag p14_pool --lanes 8`
  (600 rp9 windows by position only, the ML plus all 10 comparators). Acceptance written before it runs (`PREREG_R14.md` D6):
  "ML-minus-BBA browser P.1203 shift within 0.02 of the simulator". Wall time at the protocol's 25 min per window per lane
  (`pipeline/AMENDMENT_RP13_1.md:48`, a figure for R13's 7-slot windows, not measured): 600 / 8 x 25 min = 31.3 h; with 11 slots
  per window it would be longer if time scales with slots (not verified).
- Ablation pilot: `cd abr_v2 && python ../realplayer14/pilot14.py --windows ablation --tag p14_ablation --lanes 8` (238
  windows, six slots). `AUDIT_R14F.md` D6 quotes about 12.4 h (from `PIPELINE_R14.md`) and about 10.5 h (AUDIT_R14 6.3); neither is
  measured.
- Setup attempt on this machine (DECISIONS.md 15:50Z): this container has no `rp` user, no mahimahi and only chromium-1243, so
  `sh pipeline/rp14_machine_setup.sh` runs detached at nice 19 (its processes, and the `rp9_machine_setup.sh` it calls, were
  alive at the time of writing). Its outcome is not known to this file. The pilot is to run only after the queued simulator runs
  finish, because CPU load distorts the player; if the setup fails, the pilot is reported as impossible on this machine.
- Both need a LEDGER hypothesis and a scorer committed first, `FCABR_REPO` set and no blanket `SEALED_OK` (`PREREG_R14.md` D6).
  Neither may run on the coordinator, which plays machine 0. **Who funds them is the owner's decision** (`PREREG_R14.md` "Open
  for the owner" item 4): an extra 8-lane session for about 10 to 31 h, or the freeze registers "no browser ablation; simulator
  decomposition only" and lists it under limits (`PREREG_R14.md` section 7).

## 3. Stage 1: freeze

**Who.** The coordinator writes and commits; the owner approves. The owner approves, in writing before the freeze commit: the
answers to `PREREG_R14.md` "Open for the owner" items 1 to 8 and 10 (P.1203 claim form; the stall claim form and the `NI_STALL`
margins; the pool; funding the pilots; the coordinator playing machine 0; B; `MIN_ANALYSED` and `LOST_DEADLINE_H`; a 12,000-window
look or not; the report title "under rule A1"), the candidate (after R14F-dev-2), and the deviations of section 10. Item 9 (the
draw seed) is stage 2.

**Commands, in this order** (from the repository root of the coordinator's clone of `main`, clean, with this branch merged):

```
python3 pipeline/lock_rp10.py check && python3 pipeline/lock_s11.py check && python3 pipeline/lock_r13.py check   # each prints OK
# fill lock_r14.py CANDIDATE_FILES; write the owner's answers into PREREG_R14.md; set gate_r14.py DRAFT = False
cd abr_v2 && PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test; cd ..                    # gate_r14 self-test OK
cd pipeline && python3 claim14.py --self-test && python3 -m pytest -q -p no:cacheprovider test_claim14.py test_lock_r14.py; cd ..
python3 pipeline/import_graph.py --self-test && python3 pipeline/lock_r14.py --self-test
cd abr_v2 && FCABR_REPO=$PWD/.. WORKERS=2 GATE_DRY_OUT=<scratch> python3 ../pipeline/gate_r14.py dry 40 \
    --compare ../pipeline/p11_runs/t15_rp9/rp9.jsonl --allow-partial --allow-new-metrics; cd ..           # 0 differences
python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py                  # problems: 0 and no DRAFT placeholder left
python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md --freeze               # PREREG_R14 check OK (needs DRAFT = False)
git commit -m "PREREG_R14 frozen: ..."                                           # protocol + code + specs, before the lock
python3 pipeline/lock_r14.py write "PREREG_R14 frozen: <candidate>, 10 comparators, claim14 ..., before any week is drawn"
python3 pipeline/lock_r14.py check                                               # R14.lock OK
git add pipeline/R14.lock pipeline/LEDGER.jsonl && git commit && git push        # plus a LEDGER freeze event naming the commit
```

What is verified of this list today: the self-tests and `status` pass in DRAFT (TESTS rows 4, 8, 9, 11, 12, 13); `dry` was run
with 12 windows, not 40 (TESTS row 6: "1020 values compared over 12 windows and 5 labels, 0 differences"; only the 5 ML seeds
are compared, because `rp9.jsonl` has no comparator rows); `prereg14_check.py --freeze`, the gate self-test with `DRAFT = False`,
`lock_r14.py write` and `check` against a real `R14.lock` were **never run** (not verified).

**Gate checks before leaving stage 1.** `lock_r14.py write` exits 0 and its LEDGER `lock` event carries the import-graph
summary and the environment record (`lock_r14.py` `environment_record`, `pipeline/r14f/fix_T5_lock.md`). `lock_r14.py`
refuses to write while `TEST_LOOKS.jsonl` has an rp13 look without a result or while `R13.lock` differs from sha256
`5906ef80...` (`lock_r14.py:90-91`; TESTS row 12 "preconditions ... OK"). Known open lock items (from this writer's checks, not
covered by a test): `pipeline/rp9_machine_setup.sh`, which `rp14_machine_setup.sh:61` runs, is in no lock (`grep -l
rp9_machine_setup pipeline/lock*.py` finds nothing), although `AUDIT_R14F.md` D12 lists it; and the `PRUNE` entry
`gate_rp9.py::syspath:realplayer9` (`lock_r14.py:118-126`) is now probably unneeded, because `gate_r14.py` no longer imports
`gate_rp9` (`grep gate_rp9 pipeline/gate_r14.py` finds nothing). The `DATA_OK` entries and both prunes are static judgements
(`fix_T5_lock.md` "Open"); the dynamic import run was not repeated after the move (not verified).

## 4. Stage 2: draw

**Who.** The coordinator, once, after stage 1 is on `main`.

```
cd abr_v2 && python3 ../pipeline/draw_r14.py --list-excluded; cd ..   # 22 excluded, 14 never read, sha256 63757e788cffd372
# set SEED = <integer> in pipeline/draw_r14.py:58 (owner's yes); git commit -m "R14 draw seed fixed (before the draw)"; git push
python3 pipeline/draw_r14.py --self-test                              # draw_r14 self-test OK (TESTS row 14)
python3 pipeline/draw_r14.py                                          # THE draw: HTTP HEAD per day file only
git add pipeline/p14/draw_r14.json && git commit -m "R14 draw ..." && git push
python3 pipeline/lock_r14.py write "R14 draw committed; draw output joins the lock; before any week is built"
git add pipeline/R14.lock pipeline/LEDGER.jsonl && git commit && git push
```

The list was run on 2026-11-03 (`PREREG_R14.md` section 4): 36 months in 2022-01..2024-12, **22 excluded, 14 never read**
(2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2023-07, 2024-02, 2024-03, 2024-05, 2024-09, 2024-10, 2024-11, 2024-12), sha256
of the excluded list `63757e788cffd372` (full value in `PREREG_R14.md` section 4). It is re-run and re-pasted in the freeze
commit. Rules (`draw_r14.py` docstring): metadata only; the draw refuses while `SEED` is None or if `draw_r14.json` exists; it
shuffles the never-read months with `random.Random(SEED)` and takes the first three complete ones as `confirm14`, `test14`,
`rp14`; the draw output joins `R14.lock` (`lock_r14.py:78` `DRAW_OUTPUT`). The seed is committed before the draw; the draw is
committed at once.

## 5. Stage 3: simulator looks

```
python3 pipeline/gate_r14.py log-sim confirm14 ; git add pipeline/TEST_LOOKS.jsonl ; git commit ; git push
cd abr_v2 && python3 ../pipeline/gate_r14.py sim confirm14       # 1500 windows, one look; the gate commits its result
# only if the committed confirm14 result says PASS:
python3 pipeline/gate_r14.py log-sim test14 ; commit ; push
cd abr_v2 && python3 ../pipeline/gate_r14.py sim test14          # 3000 windows, one look
```

**Gate checks before each look** (`gate_r14.py` docstring, changes 1 to 6): every lock in `LOCKS` checks OK, `R14.lock`
included (`gate_r14.py:101-102`); the committed `TEST_LOOKS.jsonl` holds one `logged` event for this kind and candidate and
no result; the logged draw hash, lock hash and constants equal the current ones or a later committed amendment names the new
values (`from_findings14.check_gate_vs_look`, latest amendment per key, a look lacking a key refused: `fix_T1_gate.md`); the
look is not abandoned; `test14` only after a committed `confirm14` PASS. The gate re-checks its own file hashes after every pull
and exits 4 if they changed (`gate_r14.py:126-134`, self-binding).

**What makes the look valid.** Five ML seeds plus the 10 comparators under physics v5 (fill 0.5), rule A1 for the
comparators, Fugu on the trace-estimated TCP_INFO (`PREREG_R14.md` section 2). Units: the 5-seed mean and each seed against
each comparator, 6 x 90 = 540 primary tests per look (`PREREG_R14.md` section 3). Played once, scored before any row is read,
committed by the gate. Run time of a look: not measured. Where: the coordinator's clone, with no browser test playing.

## 6. Stage 4: browser test (the owner's 50-session layout)

**Layout** (`COMMON_B.md` "THE OWNER'S R14 BROWSER LAYOUT", DECISIONS.md 14:05Z, `launch_checklist_r14.md` header):
M = 50 machines. **The coordinator plays machine 0 itself**; 49 Haiku worker sessions (`claude-haiku-5-5`, `RP14_WORKER.md`
"Model pin") play K = 1..49. Window i is played by `owner(i) = (i // 5) % 50`, so every machine plays all 5 ML seeds: 120
windows per machine in 2 segments of 60 (`PUSH_EVERY` 3000), 24 windows per machine-seed cell, 12 per segment; 8 lanes. Every
slot of a window plays back to back on one machine, so every paired difference is within-machine.

**Before the look (coordinator; `launch_checklist_r14.md` A).**
1. `python3 pipeline/gate_r14.py log-rp`, commit and push `TEST_LOOKS.jsonl` (the look binds windows, machines, push_every,
   order_seed, lock and draw hash).
2. **Archive every other session first**, the Fable session included; then `list_sessions`: refuse to launch unless 49 slots
   are free (A.2).
3. Capacity (A.3): no `rate_limit_event` or `usage_limit_reached` in the coordinator's latest result; the capacity line is
   computed and logged.
4. Machine 0 prerequisites (A.4): origin is `lFalcoNl/fc-abr-ml`; at least 10 GB free; no CPU-heavy job;
   `sh pipeline/rp14_machine_setup.sh` ends with `RP14 machine setup OK`; `sh pipeline/keeper_r14.sh check` prints `quick check OK`.
5. **LAUNCH file** (A.5): `echo "LAUNCH $(git rev-parse --short origin/main)" >> pipeline/p14_runs/rp14_ops/LAUNCH`. The keeper
   refuses to start a shard unless `git rev-parse --short HEAD` equals the last line of that file and logs
   `restart refused: HEAD != LAUNCH` (TESTS row 16).
6. **Launch line** (B.0), once, before the first session is created:
   `echo "launch $(date -u +%FT%TZ) LAUNCH $(git rev-parse --short origin/main)" >> pipeline/p14_runs/rp14_ops/coordinator.log`;
   check that `gate_r14.launch_time()` prints the time, not `None` (`gate_r14.py:641-649` reads the first line whose first word
   is `launch`). It starts the lost-machine clock. No hand commit: the poller commits `coordinator.log`.

**Creating the workers (B.1 to B.2).** 49 prompts from `RP14_WORKER.md` with K, M = 50 and `LAUNCH` substituted (the opening
prompt holds the whole brief; no peer message starts anything), title `RP14 worker K`, tag `rp14`. Created in **5 batches of
10** (the last of 9), K = 1..49 in order. **15-minute recreate rule:** any session still pending or classifier-blocked 15
minutes after its batch is archived and recreated once (same K, same prompt); never wait for a pending session; never a second
live session for the same K; the next batch only after the previous one runs.

**Machine 0 (B.3).** After its own setup the coordinator starts
`setsid nohup sh pipeline/keeper_r14.sh 0 > /dev/null 2>&1 < /dev/null &` and the final poller (below), runs nothing CPU-heavy
while it plays, and keeps one `run_in_background` wait armed (the `RP14_WORKER.md` section 2 wait with `m0`). After a coordinator
container restart: `sh pipeline/rp14_m0_restore.sh` (resets origin, checks locks, refuses and lists CPU-heavy jobs, runs
`keeper_r14.sh check`, restarts the poller and `keeper_r14.sh 0` if machine 0 is unfinished, writes one `coordinator.log` line;
TESTS row 17).

**Each worker** (`RP14_WORKER.md`): clone, `git checkout main`, pull; `HEAD` = `LAUNCH` and `MACHINES = 50` or `m<K> BLOCKED
version`; `sh pipeline/rp14_machine_setup.sh` first, then the four lock checks and `keeper_r14.sh check`; `m<K> setup OK
<LAUNCH>`; start `keeper_r14.sh K` detached; one background wait of 2 hours re-armed at its timeout (line-count baseline,
`KEEPER DEAD` after 10 minutes without heartbeat; TESTS row 22); one-line messages only. Workers never commit; the gate commits
each segment as "RP14 machine K: its windows below n played (not inspected); browser sha256 ..." with the shard, `interruptions.log`,
`heartbeat`, `lane_failures.log` and `chrome.sha256` (`gate_r14.py:611-624`).

**During the run.** Peer messages are one-line status and need no reply. **Archive each worker as it finishes** (`m<K>
finished` or `stopped: analysis recorded`; checklist C). The coordinator's routine action is `sh pipeline/rp14_status.sh` (counts
only) at long intervals. Nobody opens `sealed_rp14/` or any `gate_run.log`.

**The final poller.** `setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &`, every 20 minutes
(`POLL_S=1200`). It pulls under `r14_git.lock`, runs `gate_r14.py final --require-local-shard` (`rp14_final_poller.sh:49`),
which refuses with exit 5 while machine 0's own shard still runs on this host, and commits and pushes only `coordinator.log`
(TESTS row 19). `final` scores once when every non-excluded window is accounted for (pushed or failed), at both seeds, and
commits `final.json`, `rows_final.jsonl` and the result line; the keepers see it within 20 minutes and stop.

**Failed windows (D11 draft).** 3 retries with backoff 10, 30, 60 s; machine-level classes (`quiet_hang`, `timeout`,
`conn_refused`, `decider_dead`) stop the shard at once so the window replays unseen; a window-level failure that survives the
retries becomes a failed row with every attempt's slot and class; failed windows leave every slot; at most `MAX_EXCLUDED` = 30
(`fix_T2_harness.md`, `claim14.py:86`).

**Lost-machine rule and MIN_ANALYSED (D11 draft).** A machine with no pushed row `LOST_DEADLINE_H` = 30 h after the `launch`
line is excluded whole (`gate_r14.lost_machines`, `gate_r14.py:652-661`); a machine that pushed anything keeps its pushed
windows and its remaining windows count as failed. Take-over first: a new session under the same K replays only unpushed windows
(checklist D). The analysed n must be at least `MIN_ANALYSED` = 4800 windows, that is 40 machines, so at most 10 may be lost;
fewer is no analysis (`claim14.LOST_MACHINE_RULE`, `claim14.exclude_lost_machines`; TESTS row 9 "losing 11 machines (<
MIN_ANALYSED) is refused"). `launch_checklist_r14.md` does not mention `MIN_ANALYSED`; the gate and claim enforce it.

**Usage-limit rule** (checklist A.3 and D): on a usage limit, wait for `resetsAt`; never recreate a session during a limit
(replacements spend the same limit); if all sessions fail at once, create no replacements and take over in K order after the
reset; a worker whose keeper still pushes needs nothing (one `resume` message after the reset).

**Wall time and cost estimate** (arithmetic from the protocol's own figure, **not measured**):
- 120 windows per machine on 8 lanes, at 25 min per window per lane (`AMENDMENT_RP13_1.md:48`): each segment of 60 windows is
  8 rounds (60 / 8 = 7.5, rounded up; `gate_r14.py:107-111`), so play is 2 segments x 8 rounds x 25 min = 400 min = **6.7 h**.
  `launch_checklist_r14.md` B.3 prints 6.3 h, which is 120 x 25 / 8 / 60 without the half-empty last round of each segment.
- Plus setup about 1 h (`RP14_WORKER.md` section 1: 45 to 60 minutes) and the week build about 1 h (`RP14_WORKER.md` section 2):
  **about 9 h per machine**, with all 50 machines in parallel.
- Caveat (not verified): the 25 min figure is R13's, whose windows played 7 slots (the ML and 6 comparators); an R14 window plays
  11 slots (the ML and 10 comparators). If time scales with slots, a window takes about 25 x 11 / 7 = 39 min and play about
  2 x 8 x 39 min = 10.5 h per machine.
- Sessions: 50 (the coordinator and 49 workers).
- Tokens per worker: `launch_checklist_r14.md` A.3 targets **at most about 12 model turns per worker per day** and **under 50k
  tokens per worker per day** (one 2-hour background wait re-armed, plus setup); for 49 workers that is at most about 2.45M tokens
  per day (this file's multiplication). These are the protocol's own targets, not measurements. The one measured reference in that
  file is the RP13 workers' 55-minute status turns, about 1.6M tokens in two hours. The account's allowance is not verified.

## 7. Stage 5: report

The coordinator, after every look is final and every worker is archived (`launch_checklist_r14.md` E). Contents (brief stage 5;
`PREREG_R14.md` section 7): the decision of each look; every primary and secondary test with difference, 95% CI and p (with
`p_signflip` co-reported, `claim14.format_p` at the floor), superiority and non-inferiority counted separately; the second seed;
per-controller means in the browser and the simulator (`rows_final.jsonl`, `final.json` `sim_not_registered`); the failures
section and failure-by-slot table and the tipping-point sensitivity; lost machines; every interruption by class from every
`mK/interruptions.log` and `coordinator.log` (`pipeline/r14/operations_count_interruptions.py`, which now globs `p14_runs`; TESTS
row 25); every deviation and amendment with its commit; the R14F-dev-1 contrasts and any browser pilot; the limits list of
`PREREG_R14.md` section 7. `pipeline/report_tables.py` has no R14 entry yet (`grep p14 pipeline/report_tables.py` finds nothing),
so `REGISTERED_TESTS.md` needs it added. The report changes no claim.

## 8. What is logged before any result

| when | record |
|---|---|
| each development run | a LEDGER `hypothesis` line with its acceptance rule, committed before the run (R14F-dev-1 `:404` / `14681047`, R14F-dev-2 `:406` / `620f08d5`, R14F-dev-3 `:407` / `79d63a99`); a `dev_result` line after |
| each browser pilot (if funded) | a LEDGER hypothesis and the scorer, committed before it runs |
| freeze | the `PREREG_R14.md` commit with the owner's answers; LEDGER `freeze`; LEDGER `lock` with the import-graph summary and environment record |
| draw | the `SEED` commit; the draw commit; the second LEDGER `lock` |
| each simulator look | `TEST_LOOKS.jsonl` `logged`, committed and pushed |
| browser look | `TEST_LOOKS.jsonl` `logged` (windows, machines, push_every, order_seed, lock and draw hash); `rp14_ops/LAUNCH`; the `launch <ISO> LAUNCH <sha>` line and the capacity and creation lines in `coordinator.log` |
| any change | `AMENDMENT_RP14_n.md`, a LEDGER `amendment` event and, for a constant, a committed `amendment` line in `TEST_LOOKS.jsonl`, before it takes effect |

## 9. Scripts: exists at path / tested by / still missing

| stage | function | path | tested by (TESTS row) | still missing |
|---|---|---|---|---|
| 0 | development runs | `pipeline/r14/exp_from_findings.py`, `exp_ssim_bounded.py`, `exp_comparator_hardening.py`, `exp_tcpinfo_planner.py`, `planner_ablation.py`, `exp_r11c_variants.py` | 15 (`r14/test_comparator14.py` only) | D3, D4, R14F-dev-1 and R14F-dev-2 results and `dev_result` lines |
| 0 | browser pilots | `realplayer14/pilot14.py` (`--windows pool`, `--windows ablation`) | 15 (`test_pilot14.py`) | a run in a real browser; a scorer for the ablation rows (F-planner-3); the owner's funding |
| 1 | protocol | `pipeline/PREREG_R14.md` (DRAFT) | 26 | the owner's answers; the 15 stall NI power rows; two stale sentences (section 1 above) |
| 1 | PREREG check | `pipeline/prereg14_check.py` | 10, 26 | a `--freeze` run (needs `DRAFT = False`) |
| 1 | claim | `pipeline/claim14.py` | 8, 9 | owner's answers on margins, B, `MIN_ANALYSED` |
| 1 | gate | `pipeline/gate_r14.py`, `pipeline/gate_r14_selftest.py` | 4, 5, 6 | `DRAFT = False`; `dry 40` (12 run); a real `log-*`, `sim`, `shard`, `final` (never run); the `GATE_DRY_SPLIT` change of `79d63a99` is not in `TESTS.md` |
| 1 | dry comparison | `pipeline/dry_compare_r14.py` | 6, 7 | comparator rows on the development side (only the ML seeds are compared) |
| 1 | lock and import graph | `pipeline/lock_r14.py`, `pipeline/import_graph.py` | 8 (`test_lock_r14.py`), 11, 12, 13 | `CANDIDATE_FILES`; a real `write`/`check`; `rp9_machine_setup.sh` in no lock; the probably stale `gate_rp9` prune; a dynamic import run after the move |
| 1 | external timestamp | `pipeline/prereg_manifest.py`, `pipeline/OSF_REGISTRATION_R14.md` | none | owner's optional registration |
| 2 | draw | `pipeline/draw_r14.py` | 14 | `SEED` |
| 3 | simulator looks | `gate_r14.py sim` | 4, 6 (code path only) | a real look |
| 4 | worker prompt | `pipeline/RP14_WORKER.md` | 22 (wait command, model pin, never-commit) | none |
| 4 | launch checklist | `pipeline/launch_checklist_r14.md` | 4 (launch line parsed) | `MIN_ANALYSED` not mentioned |
| 4 | keeper | `pipeline/keeper_r14.sh` | 16, 23 | a real start of `gate_r14.py shard` |
| 4 | machine setup | `pipeline/rp14_machine_setup.sh` | 18 | a full real run (installs packages, builds mahimahi) |
| 4 | kill | `pipeline/rp14_kill.py` | 21 | none |
| 4 | final poller | `pipeline/rp14_final_poller.sh` | 19 | a live `git pull` and gate run |
| 4 | status | `pipeline/rp14_status.sh` | 20 | none |
| 4 | machine 0 restore | `pipeline/rp14_m0_restore.sh` | 17 | a real container restart |
| 4 | harness | `realplayer14/` (`play.py`, `harness.py`, `control.py`, `session.py`, `player.html`) | 15, 24 | any real Chromium/mahimahi session (none on this VM: `fix_T2_harness.md`); shellcheck and ruff not run |
| 5 | interruption counter | `pipeline/r14/operations_count_interruptions.py` | 25 | none |
| 5 | tables | `pipeline/report_tables.py` | none | the R14 looks |

## 10. Deviations, with reasons and sign-off

From the original brief (`pipeline/AUDIT_PROMPT_R14.md:113-114`: "6000 windows on 10 machines, window i on machine i mod 10,
8 lanes, segments of 50, every window played, one final analysis at alpha 0.05; machine 0 coordinates and runs final_poller")
and from `PIPELINE_R14.md` (coordinator plays nothing, M divides 120 with 12 proposed, segments of 50, files moved in the freeze
commit). None changes the candidate, a metric or the direction of the claim.

| # | brief / PIPELINE_R14 | now | reason | sign-off |
|---|---|---|---|---|
| 1 | 10 machines / M divides 120, 12 proposed | M = 50 | the owner's layout of 2026-11-03 (DECISIONS.md 14:05Z): 50 sessions at most, so nothing waits in the platform's queue (on RP13 11 of 60 sessions never started, `launch_checklist_r14.md` A.2) | `PREREG_R14.md` D10, at the freeze |
| 2 | `i mod 10` / `(i // 5) % M` | `(i // 5) % 50` | with ML seed `i % 5`, `i mod M` gives one seed per machine whenever 5 divides M (statistics-6, leakage-4); this rule gives 24 windows per machine-seed cell | D10 |
| 3 | segments of 50 / `PUSH_EVERY = 50 M` | SEGMENT 60, `PUSH_EVERY` 3000 | 6000 / 50 = 120 per machine; 2 segments so a lost container costs at most half a machine (`gate_r14.py:107-111`); the cost is about one extra round per machine (operations-3); the option of 40-window segments is in `AUDIT_R14F.md` D10 | D10 |
| 4 | machine 0 coordinates / the coordinator plays nothing (Amendment RP13-1) | the coordinator plays machine 0 and runs the poller | the owner's layout; made safe by `rp14_m0_restore.sh`, `final --require-local-shard`, the no-CPU-heavy rule and the always-armed wait (F-operations-2) | D10, "owner's yes needed for: the coordinator role" |
| 5 | every window played | failed windows excluded under D11 (at most 30), lost machines under `MIN_ANALYSED` 4800 | one window that always fails would otherwise block the analysis for ever (statistics-8); RP13 needed a lost-machine rule after the fact (Amendment RP13-2) | D11, with `MIN_ANALYSED` and `LOST_DEADLINE_H` |
| 6 | files moved in the freeze commit (PIPELINE_R14 0.3) | moved before the freeze, commit `187e9ef1` | every test and lock walk then runs in the final layout (F-leakage-4, F-operations-8); DRAFT stays True | DECISIONS.md 15:12Z entry; the owner confirms at the freeze |
| 7 | browser ablation "in a small browser pilot" (brief 3.6) | not run; drafted only | needs an 8-lane non-coordinator machine for 10 h or more | `PREREG_R14.md` D6: fund it, or register "no browser ablation" |

The owner signs these off in the freeze commit: the decision register of `PREREG_R14.md` (the column "owner's yes needed for")
and a DECISIONS.md entry naming the commit.

## 11. Checklist

Tick each line in order; record UTC and the commit it produces. Stop at any line that fails; a failure is logged, never worked
around.

**Preconditions**
1. RP13 is closed: `TEST_LOOKS.jsonl` last line and `LEDGER.jsonl:405` (FAIL 58/60). Done.
2. `python3 pipeline/lock_rp10.py check`, `python3 pipeline/lock_s11.py check`, `python3 pipeline/lock_r13.py check` print OK.
3. `claude/r14-fable` is merged onto `main` by the coordinator; the test sweep of `pipeline/r14f/TESTS.md` is re-run on the merged
   tree (it ran at `acc7444c`, before `79d63a99`).

**Stage 0**
4. R14F-dev-1 finishes; commit its rows and `score_all.json`; append its `dev_result` line.
5. R14F-dev-2 and R14F-dev-3 run; R14F-dev-3's failed tests go into `PREREG_R14.md` section 7 (rule R2 of `LEDGER.jsonl:407`).
5a. R14F-dev-2 runs (`pipeline/r14/exp_r11c_variants.py play --split rp9 --n 1500 --workers 3`, then score); `dev_result` line;
   candidate decision by rules A1 to A4 of `LEDGER.jsonl:406`.
6. D3 and D4 merged and scored; `dev_result` lines.
7. The owner decides on the browser pilots. If funded: LEDGER hypothesis and scorer committed, then
   `cd abr_v2 && python ../realplayer14/pilot14.py --windows pool --slots pool --tag p14_pool --lanes 8` and
   `... --windows ablation --tag p14_ablation --lanes 8` on a non-coordinator machine; rows committed. If not: "no browser ablation"
   goes into `PREREG_R14.md` section 7.
8. Fill the 15 stall NI power rows of `PREREG_R14.md` section 3 (`claim14.power_table`).

**Stage 1**
9. The owner answers `PREREG_R14.md` "Open for the owner" items 1 to 8 and 10 and signs off section 10 of this file.
10. Fill `lock_r14.py` `CANDIDATE_FILES`; decide on `rp9_machine_setup.sh` and the `gate_rp9` prune.
11. Set `gate_r14.py` `DRAFT = False`; resolve its TODO comments; correct the two stale PREREG sentences.
12. `cd abr_v2 && PYTHONPATH=../pipeline python3 ../pipeline/gate_r14.py --self-test` prints `gate_r14 self-test OK`.
13. `cd pipeline && python3 claim14.py --self-test && python3 -m pytest -q -p no:cacheprovider test_claim14.py test_lock_r14.py`.
14. `python3 pipeline/import_graph.py --self-test` and `python3 pipeline/lock_r14.py --self-test` print OK.
15. `cd abr_v2 && python3 ../pipeline/gate_r14.py dry 40 --compare ../pipeline/p11_runs/t15_rp9/rp9.jsonl --allow-partial --allow-new-metrics`
    prints `dry_compare OK: 0 differences`.
16. `python3 pipeline/lock_r14.py status --gate pipeline/gate_r14.py` prints `problems: 0` with no DRAFT placeholder.
17. `python3 pipeline/prereg14_check.py pipeline/PREREG_R14.md --freeze` prints `PREREG_R14 check OK`.
18. Commit the protocol and code. `python3 pipeline/lock_r14.py write "PREREG_R14 frozen: ..."`; `python3 pipeline/lock_r14.py check`
    prints `R14.lock OK`; commit `R14.lock` and the LEDGER; push; LEDGER `freeze` event.

**Stage 2**
19. `cd abr_v2 && python3 ../pipeline/draw_r14.py --list-excluded` shows 14 never-read months and sha256 `63757e788cffd372`.
20. Set `SEED` in `pipeline/draw_r14.py:58` (owner's yes); commit and push before the draw.
21. `python3 pipeline/draw_r14.py --self-test`, then `python3 pipeline/draw_r14.py` once; commit and push `pipeline/p14/draw_r14.json`.
22. `python3 pipeline/lock_r14.py write "R14 draw committed ..."`; commit; push; `lock_r14.py check` OK.

**Stage 3**
23. `python3 pipeline/gate_r14.py log-sim confirm14`; commit; push. `cd abr_v2 && python3 ../pipeline/gate_r14.py sim confirm14` once.
24. If confirm14 FAILED: stop; LEDGER entry; go to stage 5.
25. `log-sim test14`; commit; push; `sim test14` once. If it FAILED: stop; go to stage 5.

**Stage 4**
26. `python3 pipeline/gate_r14.py log-rp`; commit; push.
27. Archive every other session; `list_sessions` shows 49 free slots; capacity checked and logged; no limit signal.
28. Machine 0: `sh pipeline/rp14_machine_setup.sh` (`RP14 machine setup OK`), the four lock checks, `sh pipeline/keeper_r14.sh check`
    (`quick check OK`), at least 10 GB free, no CPU-heavy job.
29. `echo "LAUNCH $(git rev-parse --short origin/main)" >> pipeline/p14_runs/rp14_ops/LAUNCH`.
30. `echo "launch $(date -u +%FT%TZ) LAUNCH $(git rev-parse --short origin/main)" >> pipeline/p14_runs/rp14_ops/coordinator.log`;
    `gate_r14.launch_time()` prints the time.
31. Create workers K = 1..49 from `RP14_WORKER.md` in 5 batches of 10; recreate any pending or blocked K after 15 minutes, once.
32. `setsid nohup sh pipeline/keeper_r14.sh 0 > /dev/null 2>&1 < /dev/null &` and
    `setsid nohup sh pipeline/rp14_final_poller.sh > /dev/null 2>&1 < /dev/null &`; keep one `run_in_background` wait armed.
33. Receive `m<K> setup OK <LAUNCH>` and `m<K> keeper started` per K; a `BLOCKED version` or `BLOCKED lock` means fixing the clone,
    never a file.
34. During the run: `sh pipeline/rp14_status.sh` at long intervals; archive each worker as it finishes; take over a dead K with
    one new session under the same K; after a coordinator restart `sh pipeline/rp14_m0_restore.sh`; on a usage limit wait for
    `resetsAt`.
35. Any change to M, the owner rule, segments or the harness: an amendment and a LEDGER `amendment` event, committed before it
    takes effect.
36. The final analysis lands on `main` (`rp14` result, `final: true`); keepers stop within 20 minutes; archive the remaining
    sessions you created.

**Stage 5**
37. Report the decisions, every test with difference, CI and p, the second seed, per-controller means in both environments,
    failures, lost machines and the tipping point.
38. Count interruptions by class with `python3 pipeline/r14/operations_count_interruptions.py`; list every deviation with its commit.
39. Report the R14F-dev-1 contrasts, any pilot, and the limits of `PREREG_R14.md` section 7.
40. Add R14 to `pipeline/report_tables.py`, regenerate `REGISTERED_TESTS.md`, add LEDGER `result` and `report` entries; commit;
    push. Nothing about the claim changes.

**Not verified in this file:** the 25 min per window (the protocol's figure, for 7-slot windows); the token and turn figures (the
protocol's targets); the account allowance; anything in a real browser; a real `lock_r14.py write`, draw, look, shard or final;
the gate with `DRAFT = False`; the `cmd_dry` change of `79d63a99`; the D3, D4 and R14F-dev-1/-2/-3 results; the outcome of the
machine setup now running.
