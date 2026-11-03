# R14 fix candidate: the comparison-side, metric, protocol and operations fixes that no named candidate covers

Author: research engineer, R14 audit (2026-11-03). Files, all new, all under `pipeline/r14/`:
`fix_from_findings.md` (this), `exp_from_findings.py` (experiment, `--dry` / `--full` / `--run`), `from_findings14.py` (the
code: dash.js rule, comparator settings, TTP bias probe, P.1203 input, protocol checks, operations helpers),
`test_from_findings14.py` (16 tests), `results_from_findings/` (dry rows, `dry_output.txt`, `TEST_LOOKS_append_s11.jsonl`).
Nothing in the main checkout was edited; after the last run `python -B pipeline/lock_r13.py check` printed `R13.lock OK` and
`git -C /home/user/fc-abr status --short` was empty.

## 0. Verdict (read this first)

**Viable: yes, as a measurement, protocol and operations package. It does not change the candidate (r11c stays), and by
construction it cannot raise any primary margin: every comparator-side item can only make the comparison harder for the ML.**
That is its purpose (a reviewer who re-configures the comparators must not find a different answer from ours), and it is
also its risk: three items (dash.js rule, stall-conservative RobustMPC/MPC/BOLA, the 1080p P.1203 input) are likely to lose
at least one test that RP13 would win. The honest decision rule, stated before any full-run number exists, is in section 5.

What is real and what is not (details in section 7):

| piece | status |
|---|---|
| dash.js `AbandonRequestsRule` as a simulator fetch rule (`make_fetch_dashjs`) | REAL, property-tested, played on 5 windows x 24 arms; the **browser page variant and the browser parity test are NOT built** |
| stall-conservative RobustMPC h8 / MPC h8 / BOLA bt12, selection rule re-derived on the 160 tune8 points | REAL (rule reproduces the three picks exactly); the v5 grid replay (`--stage grid`) ran on 5 windows x 4 points only |
| send-time buffer for BBA/BOLA (`SendTimeBuffer`) | REAL, played |
| Fugu TTP per-size-bin bias probe + corrected arm (`RecordingTTP`, `BinnedTTP`, `fit_bias`) | REAL probe and arm; **no retrained TTP** (that is a multi-hour training job, not attempted); dry factors fitted on 5 windows are noise |
| P.1203 R14 input (`p1203_input14`, `p1203_variants`) | REAL, parity with `extra_metrics.p1203_o46` exact on 3 synthetic sessions and 5 played windows |
| protocol checks: abandoned look, gate vs look, owner rule, p-value label, failure rule | REAL pure functions + tests against the real `TEST_LOOKS.jsonl`; the failure imputation is a STUB (sensitivity row only) |
| operations: launch check, per-window retry, quiet watchdog, profile cleanup, disk guard, failure classes | REAL and tested with fakes; **the wiring into `realplayer14/play.py`, `session.py`, the keepers and `RP14_WORKER.md` is specified here, not built** (those files live outside `pipeline/r14/`) |
| RP13 development evidence (rp13risk-2), browser pilots | SPEC + exact command; needs a machine with Chromium and mahimahi, not run |

## 1. Problems addressed (finding ids)

| id | sev | what this bundle does |
|---|---|---|
| fairness-1 | medium | register each planning comparator at a QoE-max and a pre-stated stall-conservative setting; selection rule + replay (`select_conservative`, `CONSERVATIVE`, `--stage grid`) |
| fairness-2 | medium | dash.js-faithful abandonment rule as the comparators' second arm (`make_fetch_dashjs`, arms `dj_*`) |
| fairness-3 | medium | bias probe by chunk-size bin and a disclosed bias-corrected Fugu arm (`a1_fugu_bc`); the probe is the test "ratios 0.95-1.05 in every bin" |
| fairness-4 | medium | TTP-MPC as an arm (`a1_ttp_mpc`, `dj_ttp_mpc`) so the closest linear-QoE competitor is scored with the same machinery (the Fugu-linear arm belongs to the comparator-hardening candidate) |
| fairness-6 | low | BBA/BOLA on the send-time buffer (`sb_bba`, `sb_bola`) |
| fairness-5, planner-1/-3 | low | not rebuilt: `planner_ablation.py` (task 6) already builds "comparator + ML trigger" and "ML planner + A1"; this bundle only reuses its conclusion that they are secondary arms |
| metrics-1, metrics-2 | medium, low | `p1203_input14` + `p1203_variants` (registered, 1080p, study ladder, R14 = ladder + 1080p + explicit audio) and silence of the reference logger |
| statistics-1 | medium | already written by the statistics agent (`statistics_early_stop_bias.py`); here only the design rule: RP14 keeps one fixed-size look (section 3.E) |
| statistics-3, leakage-5 | low | `check_looks14`, `open_looks`, and the append-only S11 abandonment line (`results_from_findings/TEST_LOOKS_append_s11.jsonl`, NOT appended) |
| statistics-5, -6, -8, leakage-1, -3, -4 | low | `fmt_p`, `owner14` + `seed_coverage`, `failure_row` + the registered rule, `check_gate_vs_look`, `foreign_windows` |
| rp13risk-1 | high | the ML-side fix (real-progress trigger) is another candidate and was rejected (`fix_real_trigger.md`); what is left for this bundle is the pilot that quantifies the gap on the whole pool (rp13risk-2) |
| rp13risk-2 | medium | exact command to regenerate the missing development evidence (600 RP9-week windows, 7 slots), section 3.F |
| operations-1 | high | `launch_decision` + CLI `launch-check` (refuses after a limit signal), `RP14_WORKER.md` budget, fewer longer-lived workers (section 3.D) |
| operations-2, -5 | medium, low | `run_window_with_retry`, `classify_failure`, `quiet_watchdog` (section 3.D) |
| operations-4 | low | `clean_profiles`, `disk_ok` and the CLI `clean-profiles`, `disk-check` |

Not addressed here: metrics-3/-4, statistics-2/-4, leakage-2/-6, fairness-7/-8/-9/-10, planner-4/-5, operations-3/-6/-7 (low; wording
or other agents' files).

## 2. Evidence the problems are as described (re-derived here)

- **Comparator settings (fairness-1).** `pipeline/tune8.py:77` `pooled = {k: float(np.mean([r["m"][k]["qoe_lin"] ...` and
  `:80` `best = max((k for k in specs ...), key=lambda k: pooled[k])`: the frozen setting is the QoE maximum. Re-derived from the 160 grid points'
  dev6 rows (`p8_runs/tune8*/dev6_0_1500.jsonl`, 1500 windows, physics v4 + A1; `tune8_means()`): RobustMPC h3 mu16 lowest QoE 11.412,
  stalled 2.73%, stall count 0.1207; h8 mu16 own QoE 10.818, stalled 1.20%, stall count 0.1040. MPC h3 mu32: stalled 11.93%;
  h8 mu24: 4.60%. BOLA bt6: 2.40%; bt12: 2.00%. The pre-stated rule ("lowest stalled share among the points within 1.0 linear QoE of
  the family's QoE-max point") reproduces the three audit picks exactly (test `repo_conservative_selection`).
- **Against those points the ML's stall tests were thin** (not re-derived here; `audit_fairness.md:78-85`, r9i vs RobustMPC h8 mu16 own on dev6:
  QoE +1.5048 p0.0001, rebuffer_s +0.0116 p0.0473, stall_count +0.0035 p0.1483 MISS, stalled +0.0029 p0.1686 MISS; 15 of 30 per-seed
  tests missed). r9i is the PREREG9-era candidate, not r11c: the r11c number is what `--stage arms` produces.
- **A1 is not dash.js's rule.** `abr_v2/src/abr/eval/abandon.py:91` `if projected > ABANDON_MULTIPLIER * seg_s and projected - k > left:`
  abandons only when a stall is projected. In `repo_dashjs_rule_properties`: 16 Mb/s rung over a 6 Mb/s link (10.7 s download) with 12 s of
  buffer: A1 keeps the download, the dash.js rule abandons after 0.54 s to rung 4 (0.9 x 6000 kb/s supports 3000 kb/s, not 6000).
- **Tiny test of the same thing on played windows** (5 hard windows, section 4): `dj_bba` stalls 10.0 s vs `a1_bba` 4.2 s; `dj_robustmpc`
  1.47 s vs 1.57 s. The direction differs per comparator; there is no single "dash.js makes the comparators better or worse".
- **P.1203 input.** `abr_v2/src/abr/eval/extra_metrics.py:94` `"IGen": {"device": "pc", "displaySize": "3840x2160", ...}` and `:86`
  `"codec": "h264", ... "fps": 30.0`; I11 is empty (`:91`), so the reference substitutes O21 = 5.0 and warns. The registered path warned in my
  test (`warnings registered path 1, explicit O21 0`). Under R14's input, the P.1203 margin of the ML over BBA on the 5 plumbing windows goes from
  +0.356 (registered) to -0.010 (1080p display) and -0.042 (R14 input): the sign flip the metrics audit found on 400 real RP9-week windows.
- **Fugu TTP bias.** The probe (natural play + a forced rung cycle, so every rung has an observed time) on 5 windows gives actual/predicted
  1.235 (>= 4500 packets) on the evaluation windows, 1.347 on the fit windows; the audit's 20-window probe gave 20-22% under-prediction
  (`audit_fairness.md` section 1.3; a ratio of 1.25 is a 20% under-prediction). Five windows cannot give 1.00 +- 0.05 per bin; the full stage
  fits on 600 windows and measures the ratios again on 300 held-out windows.
- **Owner rule.** `pipeline/gate_r13.py:252-253` `def owner(i: int) -> int: return i % MACHINES`, with `ML slot = i % 5`: test
  `test_owner_rule_covers_all_seeds` shows 1 seed per machine under `i % M` for M = 10 and 60, and 5 seeds per machine (100 windows each at
  M = 60) under `(i // 5) % M`.
- **Lane failure kills the shard.** `realplayer13/play.py:52` calls `run_session(...)` with no `try`; `_next_result` raises when a lane exits
  non-zero; the hang is bounded only by `realplayer13/harness.py:65` `SESSION_TIMEOUT_S = 1200.0` (and `session.py` default `--timeout 1100`).
  Profiles: `realplayer13/session.py:101` creates `rp_profile_*` in `/tmp`, removed only at `:116` in a `finally` that SIGKILL skips.
- **Abandoned S11 is executable.** `open_looks(TEST_LOOKS.jsonl)` returns `['s11', 'rp13']` today: S11 is logged, never closed;
  `check_looks14(looks, 's11')` passes today and refuses once the abandonment line is appended (LEDGER line 382 is the event it records).

## 3. The change in detail

Everything is a new file. The runners are not edited: `exp_from_findings.py` calls the same functions as `r13.play_one`
(`from_findings14.play_one14` is a copy that keeps the session, takes the comparators' default fetch rule as an argument and adds the P.1203
variants) through the existing hook `abr.eval.abandon9.use(penalized(rule, 0.5))`; a policy's own `fetch_rule` (the ML's `learned11`) still
wins, so the ML rows are the rows of `r13.play_one`: test `repo_play_parity` asserts max |difference| = 0.0 over every metric for ML seed 0 and three comparators on 3 windows.

### 3.A Comparator fairness (`from_findings14.py` section A, `arms_def`)

Arms (label: what changes), all physics v5 fill 0.5, 28 with five ML seeds:
`a1_<c>` the pool under the registered rule (the status quo, for contrasts); `dj_<c>` the same under the dash.js rule;
`cons_<c>` and `dj_cons_<c>` RobustMPC h8 mu16 own, MPC h8 mu24 lowest, BOLA bt12 lowest; `a1_ttp_mpc`, `dj_ttp_mpc` (PREREG9's frozen TTP-MPC);
`sb_bba`, `sb_bola` (decide on `min(buffer, cap - segment)` = 10.996 s while playing, as `rcabr9.py:157` already does for planners);
`a1_fugu_bc` (Fugu with `BinnedTTP`: each chunk-size bin's predicted time distribution is re-sampled by the fitted factor; mass beyond bin 19
goes to the overflow bin as the policy computes it).

dash.js rule parameters (`make_fetch_dashjs`; v4.7.4 as transcribed in `audit_fairness.md` section 1.2): skipped while the buffer left
exceeds 12 s; estimate = bytes since the first byte / time since it, first checked 0.5 s after the first byte then every 0.25 s
(**stub**: dash.js is event driven and needs 5 progress samples; 0.25 s spacing assumes they are there); abandon when the projected total
download time is at least 1.8 x the segment duration and the bytes still to come exceed the target rung's estimated total; target = highest
rung whose nominal bitrate is at most 0.9 x the estimate, else rung 0; also active during the startup fill (`in_startup=True`, faithful).

How it plugs into the existing pieces: `specs13.pool()` / `specs8.comparators()` for the specs, `cand13.specs("r11c")` for the ML,
`specs13.build` (+ `SendTimeBuffer` / `BinnedTTP` wrappers), `claim13.one` for the tests (the P.1203 variants are registered to
`claim13.HIGHER` at run time in the script's own process, no file edited). Browser: nothing is touched. A browser arm needs (a) `realplayer14/`
copy of `player.html` with the dash.js condition (formula above), (b) `control.py` resolving `dj:<c>`, `cons:<c>`, `sb:<c>` names, (c) a parity
test like `realplayer13/tests/test_abandon11_parity.py` between this module and the page: **not built**.

**Retraining the TTP (the stronger half of fairness-3) is not done**; the corrected arm is the disclosed fallback the finding names. It
corrects only the mean time of the TTP's distribution per size bin, not its shape; its factors are fitted on rp9's odd windows and evaluated on
even ones.

### 3.B Metrics (`p1203_input14`, `p1203_variants`)

`p1203_input14(session, display, res_by_rung, audio_o21, codec, fps)` starts from the registered input (`extra_metrics.p1203_input`, so
the locked file is the single source of the segment/stall logic) and overrides: resolutions by rung from `ssim13.RES` (320x180 ... 1920x1080,
the resolutions the SSIM table was computed at), display 1920x1080, and `O21 = [5.0] x ceil(media seconds)` instead of an empty I11
(removes the warning; scoring with `quiet=True` and the `itu_p1203` logger at ERROR silences the reference at the source). Codec stays h264 at
30 fps (the reference mode-0 model supports no VP9; the one-sentence disclosure for metrics-4). `p1203_variants` returns O46 under four inputs:
`p1203_reg` (identical to the registered score; asserted equal to 1e-12), `p1203_1080`, `p1203_ssimres`, `p1203_14` (R14's). Registered
for RP14: `p1203_14` primary, `p1203_reg` reported as the sensitivity. RP13 cannot change: the post-hoc sensitivity on its rows is, after the owner
opens them following the final analysis, `from_findings14.p1203_variants(harness.to_session(res, name))` for every logged session
(**sealed until then; not run**).

### 3.C Protocol integrity (pure functions, tested against the real `TEST_LOOKS.jsonl`)

`check_looks14(looks, kind)` refuses a closed (result or abandoned) or never-logged look; `open_looks` lists logged-unclosed looks;
`check_gate_vs_look(look, later_events, lock_sha256, consts)` refuses unless the committed look binds the current lock hash and constants
(`machines, push_every, order_seed, windows`) or a later `amendment` event names the new lock hash and the changed values;
`owner14(i, M) = (i // 5) % M` and `seed_coverage`; `foreign_windows(shard indices, K, M)` for the status script; `fmt_p` prints
`p < 0.00010` at the 1/10001 floor (with BOOT = 100000 in the R14 claim module: `p < 0.00001`); `failure_row` is the sensitivity imputation.
**Registered failure rule proposed for PREREG_R14**: a window whose session fails is replayed (whole window, same lane, same order) up to 3
times; after the 4th failure the window is **excluded from every slot** and listed with slot and failure class in the report; the sensitivity
analysis imputes the failed slot with the lowest rung and the 1200 s timeout as a stall (`failure_row`, qoe about -392) and must not change the
decision. The 4th-failure rule is decided before any outcome can depend on it, and a failing slot is named in the log (operations-5).

### 3.D Operations (specification of the wiring; the helpers are real and tested)

1. **Launch check (operations-1).** `python from_findings14.py launch-check --events coordinator_events.jsonl --created N` prints `GO k`
   or `STOP reason` (exit 3). It refuses for 6 h after any `429` / `usage_limit_reached` / `rate_limit` in the coordinator's recent
   `create_session` or `send_message` results and above a ceiling of 12 sessions; creation in batches of 4. It never retries or routes around a limit;
   it declines to ask while the account says no. Dry run with a fabricated 429 creates nothing (test `test_launch_check_cli`).
2. **`RP14_WORKER.md` (new file, owner/coordinator to write):** one long background wait per worker (a single `Monitor`/sleep loop on the
   keeper's heartbeat), no periodic model turns, a budget of under 50k tokens per worker per day, forbids committing and opening `gate_run.log`
   or any row file (statistics-7), reports one-line milestones only. Use 10-12 long-lived workers (each machine plays 500-600 windows) instead of
   60 short ones: the usage-limit failure of 2026-11-02 was 49 sessions failing in 46 minutes.
3. **Keeper heartbeat and take-over.** The keeper commits a heartbeat line with each shard push; the coordinator's poller reports a missing
   heartbeat after one cycle and documents the take-over per K (`restore_own` semantics of `rp10_m0_restore.sh`). Not built.
4. **Per-window retry (operations-2).** In a new `realplayer14/play.py`, replace `play.py:52` by
   `res, tries = run_window_with_retry(lambda sid, pol: run_session(decider, sid, pol, job["bw"], job["rtt"], job["n_segments"]), job["order"], f"w{job['i']}", retries=3, log=print)`
   and write `tries` into the row (`"retries"`); the whole window is replayed, so lane pairing is preserved. A persistent failure raises a
   `RuntimeError` naming slot and class, which the failure rule in 3.C turns into an exclusion. Test: `test_retry_keeps_lane_alive` (one injected
   failure -> one retry recorded as `init_fetch`, three slots present, calls `w7-a, w7-b, w7-a-r1, w7-b-r1, w7-c-r1`).
5. **Watchdog.** The `session.py` successor waits with `quiet_watchdog(done, last_player_event, hard_s=1100, quiet_s=180)`: the post-restart
   hang (finding operations-2: 7 of 7 machine-0 timeouts were in the first shard after a restart; `audit_operations.md:119`) fails after 180 s without a player event instead of 1200 s. Test
   `test_quiet_watchdog`. Not wired.
6. **Profiles and disk (operations-4).** Keeper tick: `python from_findings14.py clean-profiles --tmp /tmp --min-age-h 3`; keeper and
   restore script start only if `disk-check --path ... --min-free-gb 10` exits 0 (it exits 4 and the keeper logs the refusal; this machine has
   4 GB free today, `df` shows 91% used).
7. **Failure class in the committed log (operations-5).** The keeper appends `classify_failure(last start block)` and the `sid` to its
   `interruptions.log` line; with the rows' `retries` field every class is countable from committed data.

### 3.E Statistics design rules for PREREG_R14 (text, nothing to run)

One fixed-size look for the browser test (so the early-stopping bias of `statistics_early_stop_bias.py` cannot apply), `owner14`,
BOOT = 100000, the cluster sign-flip p co-reported (from `statistics_sensitivity.py`), NI tests counted separately from superiority tests.

### 3.F Development-data evidence for the browser (rp13risk-2) and the browser pilot

Not run here. On a worker machine (Chromium, mahimahi, rp user, 10 GB free):
`cd /home/user/fc-abr/abr_v2 && python ../realplayer13/pilot13.py --windows step5 --tag r14_pool_rp9 --lanes 8` plays 600 RP9-week windows
with the ML and the six comparators (7 slots, about 15 h on one machine; `pilot13.py:4-7` documents `stepN` and `--slots`). After it,
`rp13risk_gap_v5.py` on the rows gives the per-comparator real-minus-v5 shifts that replace the LEDGER prose. The pilots for the new arms
(`dj`, `cons`, `sb`, `fugu_bc`) need the `realplayer14/` copy of section 3.A; with it the same command with `--slots` extended plays
81 windows (`step37`) for each arm. Acceptance: same rule as 5.

## 4. Dry run (at most 5 development windows), output pasted

Command (from `abr_v2`, about 80 s): `python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --dry`. The 5 evaluation windows
are rp9 positions `0, 163, 861, 1693, 1800`: 163, 861 and 1693 are windows where RobustMPC, MPC and BOLA all stalled (from
`p10_runs/comps_f0.5/rp9_0_3000.jsonl`, development rows), 0 and 1800 are ordinary. **They are plumbing windows, not a sample**: every
number below is about the 5 windows, not about the week. The progress lines and the reference logger's warnings are omitted.

```
== dry run: 5 rp9 eval windows [0, 163, 861, 1693, 1800], fit windows [101, 701, 1301, 1901, 2501]; code and inputs from /home/user/fc-abr (read-only)
== self-tests (pure + repository)
  PASS test_abandoned_look_is_closed :: open before ['s11', 'rp13'], after ['rp13']; s11 and confirm13 refused, rp13 allowed
  PASS test_gate_binds_lock_and_constants :: lock/constant edit refused without an amendment event; accepted with a matching one
  PASS test_owner_rule_covers_all_seeds :: old rule: seeds per machine [1]; new: [5]; 100 windows each
  PASS test_pvalue_floor_label :: p at the 1/10001 floor prints as 'p < 0.00010'
  PASS test_failure_row :: worst-case imputed row qoe -391.6 (sensitivity only; primary rule = exclusion + disclosure)
  PASS test_launch_check_refuses_429 :: 429 -> 0 sessions; ok -> batch 4; ceiling 12 -> 0; old 429 (> 6 h) does not block
  PASS test_launch_check_cli :: fabricated 429 -> 'STOP limit signal at t-5 min (429): wait for the cooldown' (exit 3); clean log -> 'GO 4'; disk guard exit 4 below limit
  PASS test_retry_keeps_lane_alive :: 1 failure -> 1 retry recorded init_fetch, lane alive, 3 slots present; persistent failure raises after 3 tries
  PASS test_failure_classes :: 6 synthetic tracebacks classified
  PASS test_quiet_watchdog :: silent session -> 'quiet' in under 3 s (limit 0.6 s here, 180 s proposed); reporting session -> 'done'; hard limit -> 'timeout'
  PASS test_profile_cleanup_and_disk :: removed ['rp_profile_old1', 'rp_profile_old2']; kept the fresh profile and unrelated dirs; disk guard refuses an impossible 1e9 GB (4 GB free)
  PASS repo_play_parity :: max |difference| over 4 arms x 3 windows x all metrics = 0.0
  PASS repo_dashjs_rule_properties :: fast link: no abandon; slow, buffer 8 s: abandon at 0.54 s to rung 3; buffer 14 s: at 2.04 s; 16 Mb/s rung over 6 Mb/s with 12 s buffer: A1 keeps it, dash.js abandons to rung 4
  PASS repo_p1203_parity_and_silence :: parity exact on 3 sessions; O46 {"top": {"p1203_reg": 4.595, "p1203_1080": 4.595, "p1203_ssimres": 4.29, "p1203_14": 4.595}, "low": {"p1203_reg": 1.857, "p1203_1080": 1.945, "p1203_ssimres": 1.857, "p1203_14": 2.093}, "m
  PASS repo_conservative_selection :: robustmpc: robustmpc|h3|mu16|lowest -> robustmpc|h8|mu16|own; mpc: mpc|h3|mu32|lowest -> mpc|h8|mu24|lowest; bola: bola|bt6|lowest -> bola|bt12|lowest
  PASS repo_binned_ttp_and_sendbuf :: identity at c=1; c=1.3 stretches the top-bin mean time x1.30, mass conserved; send-time buffer limit 10.996 s
[proposal] append-only line for the coordinator to add to TEST_LOOKS.jsonl (NOT appended here): /home/user/fc-abr-r14/pipeline/r14/results_from_findings/TEST_LOOKS_append_s11.jsonl

== fairness-1: tune8 grid on dev6 (physics v4, 1500 windows) and the pre-stated selection rule
  point                            qoe  stalled  rebuf s  stalls
  robustmpc|h3|mu16|lowest      11.412   0.0273   0.5876  0.1207   <- QoE-max (frozen in PREREG9)
  robustmpc|h8|mu16|own         10.818   0.0120   0.5470  0.1040   <- stall-conservative (new)
  mpc|h3|mu32|lowest            12.039   0.1193   0.7435  0.3033   <- QoE-max (frozen in PREREG9)
  mpc|h8|mu24|lowest            11.865   0.0460   0.6208  0.1573   <- stall-conservative (new)
  bola|bt6|lowest               11.461   0.0240   0.5702  0.1187   <- QoE-max (frozen in PREREG9)
  bola|bt12|lowest              10.943   0.0200   0.5681  0.1140   <- stall-conservative (new)

== fairness-3: Fugu TTP bias probe (fit windows -> factors; eval windows before/after)
[probe fit] 5 windows, 480 (size, predicted, actual) pairs
[probe eval, TTP as shipped] 5 windows, 375 (size, predicted, actual) pairs
[probe eval, corrected TTP] 5 windows, 384 (size, predicted, actual) pairs
size bin (packets)      fit n  fit ratio  factor | eval n  ratio before -> after
        <500           131      2.205   1.000 |    142    0.846 -> 0.878
    500-1000            34      1.632   1.000 |     39    1.018 -> 1.116
   1000-2000            44      1.196   1.000 |     38    1.077 -> 1.131
   2000-3200            38      1.174   1.174 |     30    1.023 -> 0.871
   3200-4500            59      1.153   1.153 |     34    1.121 -> 1.025
      >=4500           174      1.347   1.347 |     92    1.235 -> 0.904

== arms: ML r11c seed 0 and every comparator arm, 5 windows, physics v5

== grid: 4 sub-grid points, 5 trainsel windows (code path only)

[grid] physics v5 + A1 on trainsel, 5 windows (v4 dev6 means are in tune8_means; this is the v5 replay)
  grid point                       qoe  stalled  rebuf s  stalls  longest   Mb/s
  robustmpc|h3|mu16|lowest       8.952   0.0000   0.0000  0.0000    0.000   9.77
  robustmpc|h8|mu16|own         10.059   0.0000   0.0000  0.0000    0.000  11.04
  bola|bt6|lowest               10.340   0.0000   0.0000  0.0000    0.000  11.40
  bola|bt12|lowest               9.587   0.0000   0.0000  0.0000    0.000  11.14

[score] 5 windows (rp9), ML = mean of 1 seed(s); per-arm means
  arm                         qoe_lin rebuffer_sstall_count    stalledbitrate_mbps    ssim_db      p1203   p1203_14   abandons
  ml_s0                        7.5623     0.0000     0.0000     0.0000     8.8861    19.1636     3.2735     3.4752     1.2000
  a1_fugu                     -0.2763     7.3431     2.6000     0.6000     6.6927    18.8906     2.1305     2.4874    11.0000
  a1_bba                       4.8026     4.1903     2.2000     0.6000     8.5743    19.4967     2.9173     3.5169    13.6000
  a1_mpc                       5.5327     3.9404     0.8000     0.6000     7.8804    19.0863     3.0026     3.4150     3.8000
  a1_robustmpc                 5.6526     1.5733     0.8000     0.6000     6.9710    18.7118     2.9520     3.1292     1.6000
  a1_bola                      5.9268     1.6875     0.6000     0.6000     7.3747    19.0020     2.9895     3.3321     1.8000
  a1_pensieve_puffer           6.1559     2.3247     0.4000     0.2000     8.0731    19.0196     3.1448     3.5663     2.4000
  dj_fugu                      0.1375     7.1233     3.2000     0.6000     6.7882    19.0525     2.1022     2.7068    11.0000
  dj_bba                       3.8285    10.0184     7.0000     0.6000     8.9061    19.6220     3.2163     3.5847    11.6000
  dj_mpc                       5.7509     3.9047     0.8000     0.6000     8.2420    19.2127     3.2125     3.6058     3.2000
  dj_robustmpc                 5.4320     1.4739     0.4000     0.4000     6.9441    18.7906     2.8963     3.1900     2.2000
  dj_bola                      5.7900     1.4739     0.4000     0.4000     7.3735    19.0227     3.0473     3.5371     1.8000
  dj_pensieve_puffer           5.7758     4.6412     0.8000     0.4000     8.4159    19.0759     3.1697     3.5439     1.4000
  cons_robustmpc_h8            5.6940     1.3235     0.2000     0.2000     7.0890    18.8202     2.9983     3.2295     1.0000
  cons_mpc_h8                  5.7522     2.4797     0.8000     0.6000     7.5078    18.9342     3.0190     3.3986     2.2000
  cons_bola_bt12               5.8676     1.6875     0.6000     0.6000     7.3033    18.9658     2.9526     3.3169     1.6000
  dj_cons_robustmpc_h8         5.7469     1.2615     0.2000     0.2000     7.1253    18.8297     3.0125     3.1924     1.2000
  dj_cons_mpc_h8               5.4287     3.1428     0.6000     0.4000     7.6180    19.0133     3.1088     3.6390     2.8000
  dj_cons_bola_bt12            5.7088     1.4739     0.4000     0.4000     7.2694    18.9675     3.0009     3.4322     1.8000
  sb_bba                       2.7611     4.1661     2.0000     0.6000     6.2857    19.2986     3.0893     3.5403    13.6000
  sb_bola                      5.9268     1.6875     0.6000     0.6000     7.3747    19.0020     2.9895     3.3321     1.8000
  a1_ttp_mpc                   6.0084     4.0799     1.0000     0.6000     8.8433    19.3981     3.1411     3.4810     2.8000
  dj_ttp_mpc                   6.3386     3.4113     0.8000     0.6000     8.9445    19.4170     3.2190     3.5622     2.4000
  a1_fugu_bc                   0.3663     5.5901     2.0000     0.6000     6.6771    18.9602     2.1370     2.7215     9.2000

  set: A1 pool (registered status quo)  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs a1_fugu                lost 0 of 12: none
    vs a1_bba                 lost 3 of 12: p1203_14 -0.042 p0.662, p1203_1080 -0.010 p0.558, ssim_db -0.333 p0.913
    vs a1_mpc                 lost 2 of 12: p1203_14 +0.060 p0.318, p1203_1080 +0.082 p0.309
    vs a1_robustmpc           lost 0 of 12: none
    vs a1_bola                lost 1 of 12: p1203_14 +0.143 p0.318
    vs a1_pensieve_puffer     lost 8 of 12: rebuffer_s +2.325 p0.333, rebuffer_ratio +0.011 p0.333, stall_count +0.400 p0.333, longest_stall_s +2.240 p0.333, stalled +0.200 p0.333, p1203 +0.129 p0.077, p1203_14 -0.091 p0.936, p1203_1080 -0.078 p0.899

  set: dash.js rule  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs dj_fugu                lost 1 of 12: ssim_db +0.111 p0.102
    vs dj_bba                 lost 5 of 12: p1203 +0.057 p0.350, p1203_14 -0.110 p0.706, p1203_1080 -0.083 p0.697, bitrate_mbps -0.020 p0.163, ssim_db -0.458 p0.964
    vs dj_mpc                 lost 4 of 12: p1203 +0.061 p0.283, p1203_14 -0.131 p0.910, p1203_1080 -0.109 p0.845, ssim_db -0.049 p0.137
    vs dj_robustmpc           lost 6 of 12: rebuffer_s +1.474 p0.078, rebuffer_ratio +0.007 p0.078, stall_count +0.400 p0.078, longest_stall_s +1.474 p0.078, stalled +0.400 p0.078, p1203_14 +0.285 p0.068
    vs dj_bola                lost 7 of 12: rebuffer_s +1.474 p0.078, rebuffer_ratio +0.007 p0.078, stall_count +0.400 p0.078, longest_stall_s +1.474 p0.078, stalled +0.400 p0.078, p1203_14 -0.062 p0.869, p1203_1080 -0.017 p0.614
    vs dj_pensieve_puffer     lost 8 of 12: rebuffer_s +4.641 p0.077, rebuffer_ratio +0.022 p0.077, stall_count +0.800 p0.077, longest_stall_s +3.411 p0.077, stalled +0.400 p0.077, p1203 +0.104 p0.077, p1203_14 -0.069 p0.992, p1203_1080 -0.053 p0.933

  set: stall-conservative (A1)  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs cons_robustmpc_h8      lost 8 of 12: rebuffer_s +1.324 p0.333, rebuffer_ratio +0.007 p0.333, stall_count +0.200 p0.333, longest_stall_s +1.324 p0.333, stalled +0.200 p0.333, p1203 +0.275 p0.077, p1203_14 +0.246 p0.077, p1203_1080 +0.256 p0.077
    vs cons_mpc_h8            lost 1 of 12: p1203_14 +0.077 p0.259
    vs cons_bola_bt12         lost 1 of 12: p1203_14 +0.158 p0.153

  set: stall-conservative (dash.js)  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs dj_cons_robustmpc_h8   lost 8 of 12: rebuffer_s +1.262 p0.333, rebuffer_ratio +0.006 p0.333, stall_count +0.200 p0.333, longest_stall_s +1.262 p0.333, stalled +0.200 p0.333, p1203 +0.261 p0.077, p1203_14 +0.283 p0.077, p1203_1080 +0.293 p0.077
    vs dj_cons_mpc_h8         lost 7 of 12: rebuffer_s +3.143 p0.078, rebuffer_ratio +0.015 p0.078, stall_count +0.600 p0.078, longest_stall_s +2.362 p0.078, stalled +0.400 p0.078, p1203_14 -0.164 p0.761, p1203_1080 -0.131 p0.682
    vs dj_cons_bola_bt12      lost 5 of 12: rebuffer_s +1.474 p0.078, rebuffer_ratio +0.007 p0.078, stall_count +0.400 p0.078, longest_stall_s +1.474 p0.078, stalled +0.400 p0.078

  set: send-time buffer BBA/BOLA  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs sb_bba                 lost 3 of 12: p1203_14 -0.065 p0.771, p1203_1080 -0.035 p0.609, ssim_db -0.135 p0.338
    vs sb_bola                lost 1 of 12: p1203_14 +0.143 p0.318

  set: TTP-MPC (fairness-4)  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs a1_ttp_mpc             lost 3 of 12: p1203_14 -0.006 p0.602, p1203_1080 +0.010 p0.434, ssim_db -0.235 p0.570
    vs dj_ttp_mpc             lost 5 of 12: p1203 +0.054 p0.189, p1203_14 -0.087 p0.991, p1203_1080 -0.073 p0.991, bitrate_mbps -0.058 p0.285, ssim_db -0.253 p0.665

  set: bias-corrected Fugu  (tests are claim13's; 'lost' = a registered-type test the ML does not pass; at n=5 windows plumbing only)
    vs a1_fugu_bc             lost 0 of 12: none

== seconds per window per arm (this dry run): ml_s0 1.01, a1_fugu 0.30, dj_fugu 0.30, a1_bba 0.31, dj_bba 0.32, a1_mpc 0.36, dj_mpc 0.37, a1_robustmpc 0.39, dj_robustmpc 0.43, a1_bola 0.37, dj_bola 0.36, a1_pensieve_puffer 0.36, dj_pensieve_puffer 0.37, a1_ttp

[full] 28 arms x 1500 rp9 even windows (13.7 s per window over all arms incl. P.1203 variants) / 3 workers = 1.90 h
[full] grid: 46 points x 1000 trainsel windows x 0.11 s / 3 workers = 0.47 h; probe 0.10 h
[full] estimated wall time on this machine: 2.5 h  (CPU-hours 7.4)
[full] NOTE: ~8 CPU-hours of simulator work; launch it on a machine that is not coordinating RP13, or when the owner agrees
[full] launch (detached, resumable; re-run the same line after any kill):
  cd /home/user/fc-abr/abr_v2 && mkdir -p /home/user/fc-abr-r14/pipeline/r14/results_from_findings && \
  nohup setsid python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --run --stage all --workers 3 \
    > /home/user/fc-abr-r14/pipeline/r14/results_from_findings/run.log 2>&1 < /dev/null &
[full] browser pilot (NOT part of this script; needs a worker machine with Chromium and mahimahi, about 15 h):
  cd /home/user/fc-abr/abr_v2 && python ../realplayer13/pilot13.py --windows step5 --tag r14_pool_rp9 --lanes 8   # 600 RP9-week windows, 7 slots (rp13risk-2)

== dry run done in 77 s; self-tests ALL PASS
```

What the dry run does and does not show:
- It shows the plumbing runs end to end, the tests pass (16/16), the ML rows are unchanged by the bundle (the ML plays only its own rule), the
  dash.js rule moves the comparators in both directions (BBA worse, RobustMPC/BOLA slightly better in stalls), and the P.1203 margin over BBA
  flips sign under the 1080p / study-ladder input on these windows.
- It does **not** show any margin of the week: at n = 5 the minimum possible p is about 0.08 (the "lost" lists are mostly p-value floors, not
  wrong-sign differences; ties at zero stalls count as lost), the TTP bias factors are noise, and the `--stage grid` replay is a code-path check
  on trainsel (dev6's window cache `datasets/puffer/windows6_dev6.npz` is not on this machine: `FileNotFoundError` when loading `dev6`; not verified).

## 5. Expected effect on each primary test, the acceptance rule, and the risk

Direction first: the candidate is unchanged, so its own rows do not move. What moves is what it is compared with, or the metric it is scored on.

| primary test family (R13 pool) | status quo | effect of this bundle | size and reasoning |
|---|---|---|---|
| linear QoE vs MPC / RobustMPC / BOLA / Pensieve / BBA / Fugu | passes (test13 360/360, margins +0.32 to +1.9 vs MPC/RobustMPC) | small loss of margin vs `cons_*` (a more stall-averse setting is lower in QoE: RobustMPC 11.41 -> 10.82 on dev6), neutral to slightly higher for comparators under dash.js (dry: `dj_ttp_mpc` +0.33, `dj_mpc` +0.2 QoE) | QoE lead survives (audit: +1.50 vs RobustMPC h8 on dev6); **QoE vs TTP-MPC is the new weakest QoE test**: margin was +0.013 (RP9), +0.068 (RP10) |
| stall tests (rebuffer s, ratio, count, longest, stalled) vs RobustMPC / BOLA / MPC | thinnest tests of the record (RP10: RobustMPC rebuffer +0.035 s, p 0.0025) | **likely loss of 1-3 stall-count / stalled tests vs `cons_robustmpc_h8`**, shrink under dash.js for RobustMPC/BOLA (dry -6%), but BBA gets worse | audit r9i: stall_count p0.148 and stalled p0.169 MISS vs RobustMPC h8; r11c's own result is what `--stage arms` measures |
| P.1203 vs Fugu / BBA / others | passes under the registered 4K input; vs BBA self-declared weakest (P(pass) 0.64, `audit_rp13risk.md`) | the margin over BBA shrinks by about a third or changes sign under the 1080p / study-ladder input (audit: +0.064/+0.236/+0.147/+0.109 -> -0.032/+0.008/-0.035/+0.028 vs MPC/RobustMPC/BOLA/Pensieve on 400 real windows; dry: +0.356 -> -0.042 vs BBA on 5 windows) | the sign of P.1203 vs BBA is not stable across equally defensible inputs; this item is the biggest risk to the "primary P.1203 test" |
| mean-SSIM NI (0.2 dB) vs BBA/Fugu | passes, headroom 0.05-0.09 dB vs BBA | no change from comparator-side items; a bias-corrected Fugu picks higher rungs only if the TTP was holding it back (dry, 5 hard windows, noisy factors: Fugu QoE -0.28 -> +0.37, ssim_db 18.89 -> 18.96) | the correction is small because Fugu's loss on linear QoE is the SSIM objective, not the TTP |
| startup / bitrate NI | passes with large margins | none | |
| sim-vs-browser | unchanged | the dash.js page variant moves the comparators' browser behaviour: unknown, needs the pilot | |

**Acceptance rule (from section 4 of the brief, made precise for a bundle of comparator-side fixes).**
1. Acceptance of an item into PREREG_R14 as a *measured, disclosed arm* requires only: its tests pass (16/16 here), `R13.lock OK`, and no locked file edited. All hold.
2. Acceptance of a *hardened comparator set as a primary comparator* requires, on rp9's 1500 even windows with the ML as the mean of 5 seeds
   and claim13's recording-clustered bootstrap at alpha 0.05 (the `--stage score` output), that the ML loses **no** test against that set. A set
   where the ML loses a test stays a secondary arm, and the claim wording in the title and verdict is limited accordingly
   ("beats the comparators at their QoE-tuned settings under the A1 rule; against RobustMPC at horizon 8 the stall superiority is not
   established"). This rule is stated here, before the full run exists; the result may not change it.
3. "Weakest margins improved" does not apply to this bundle (comparator-side items cannot improve the ML's margins); the report lists the
   weakest margin per arm family instead, so the paper's claim can be sized to the evidence.
4. The P.1203 input of record for RP14 is R14's (`p1203_14`) with the registered 4K input reported next to it; if they disagree in sign on the
   P.1203-vs-BBA test, that is reported as the result.

Risks: (i) lower apparent margins on stall tests; (ii) the dash.js check spacing (0.25 s) and the bytes-remaining test are my transcription
of v4.7.4 from the audit, not a fresh read of dash.js (not verified); (iii) `BinnedTTP` corrects the mean time only; (iv) fit/eval overlap is
avoided by the odd/even split but the TTP was trained on 2022-01 data and bias on rp9's week (2024-07) mixes bias and drift, as the
finding states; (v) 28 arms x 1500 windows are descriptive and not a registered look, so nothing here can be quoted as a test result.

## 6. Full run, cost and command

`python exp_from_findings.py --full` measures one window per arm and prints (dry-run seconds per window per arm, 3 workers):
28 arms x 1500 windows = 13.7 s per window over all arms (including four P.1203 inputs) -> **1.90 h**; grid 46 points x 1000 trainsel
windows x 0.11 s -> 0.47 h; probe 0.10 h; **about 2.5 h wall on this 4-core machine** (7.4 CPU-hours). It only reads the main checkout (`abr_v2` and the data are imported from `/home/user/fc-abr`) and writes under `results_from_findings/`,
but it is 7.4 CPU-hours of simulator work: under the brief's rule (no heavy compute in the main checkout, which is also the RP13 coordinator),
**I did not run it, and the coordinator should launch it on a machine that is not coordinating RP13 (or when the owner agrees)**:

```
cd /home/user/fc-abr/abr_v2 && mkdir -p /home/user/fc-abr-r14/pipeline/r14/results_from_findings && \
nohup setsid python -B /home/user/fc-abr-r14/pipeline/r14/exp_from_findings.py --run --stage all --workers 3 \
  > /home/user/fc-abr-r14/pipeline/r14/results_from_findings/run.log 2>&1 < /dev/null &
```
Resumable per window and per arm (rows appended per arm; re-running the line after any kill skips what exists). Stages can be run alone:
`--stage probe|arms|grid|score`.

## 7. What is real and what is stub, file by file

- `from_findings14.py` section A: `make_fetch_dashjs` real (check spacing stub), `CONSERVATIVE`/`select_conservative`/`tune8_means`/`spec_from_label` real,
  `SendTimeBuffer` real, `RecordingTTP`/`RecordingPolicy`/`probe_pairs`/`fit_bias`/`BinnedTTP` real. The probe aligns decision k to session
  segment k+1 (the simulator fixes segment 0; an earlier version of this code did not and gave wrong ratios, caught in the dry run).
- Section B: real. Section C: real pure functions; `failure_row` is a stub of the imputation (sensitivity only).
- Section D: real helpers; no browser, keeper, session.py or play.py code is touched or built.
- Section E: arms, `play_arms` (resumable, ProcessPool), `load_rows`: real.
- `exp_from_findings.py`: `--dry` real (ran), `--full` real (prints estimate and commands), `--run` real code path exercised only by `--dry`'s calls
  of the same stage functions with small inputs (stage `arms`/`grid`/`probe`/`score` all executed).
- Not built: the page variant and its parity test, `realplayer14/play.py`, `session.py` successor, `rp14_machine_keeper.sh`, `RP14_WORKER.md`,
  `gate_r14.py`, a retrained TTP, the PREREG_R14 text, the P.1203 sensitivity on RP13's rows.

## 8. Constraints check

Sealed data: not opened (splits `rp9`, `trainsel` only, both in `r13.DEV_SPLITS`; no `windows6_rp13/rp10/s11/confirm13/test13`, no sealed
row files; `TEST_LOOKS.jsonl` and `LEDGER.jsonl` read as allowed). No process signalled; no `pkill`/`pgrep`. No git command run in the
main checkout except `git status --short` (read-only). Written only under `/home/user/fc-abr-r14/pipeline/r14/` and the scratchpad.
