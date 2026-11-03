# FC-ABR reproducibility artifact: what it contains, how to re-run it, where it comes from, what it cannot show

Written 2026-11-02 (UTC) against the main checkout of `lFalcoNl/fc-abr-ml` at commit `f1c3c35` (branch `main`).
This file lives on the worktree branch `claude/r14-audit`, whose base commit `85eafbe` predates Amendment RP13-1: the
worktree's copies of `pipeline/gate_r13.py` (`MACHINES = 10`) and `pipeline/R13.lock` (sha256 `26778c77...`) are the
pre-amendment ones; `main` has `MACHINES = 60` and `R13.lock` `f5bef5dc...`. Nothing described here was uploaded or
published: this is the package the owner will deposit.

**Status of the evidence at the time of writing.** The real-browser test RP13 is RUNNING. Its look was logged
2026-10-31 18:37:23 UTC (commit `ece3bff`); its execution plan was amended on 2026-11-02 18:42 UTC (Amendment RP13-1,
commit `691ca83`) before any window was played; the coordinator's log says 0 rows had been pushed when the final
poller was started (`p13_runs/rp13_ops/coordinator.log`). It has no result. Every place where its result will go
is marked `<RP13: pending>`. No number in this file is new: every figure is copied from the committed record
(`pipeline/TEST_LOOKS.jsonl`, `pipeline/LEDGER.jsonl`, the reports) or was measured on this machine as stated.

**Verification legend.** `[record]`: read in the committed file or code named. `[run here]`: executed on this machine
today (the coordinating container, 4 vCPUs). `[not verified]`: could not be checked in this session; the session's
network policy blocked `puffer.stanford.edu`, `www.usenix.org`, `developers.zenodo.org`, `help.osf.io`, `osf.io` and
the publishers' sites (DNS refused for the first five; the proxy answered 403 to the others). `[owner]`: the owner
must decide, fill in or confirm.

---

## 1. What the artifact is

One machine-learning ABR controller, **r11c** (`pipeline/p11_specs/cand_r11c.json`, sha256
`12e335a706aa8abc43acd984cded33955889279af8a42e1b901a6625244d8868`): the RC-ABR 10 planner of PREREG9's `final9`
with a stall classifier, learned prices and a learned chunk-abandonment rule (`abr.eval.abandon11`, "learned11",
trigger threshold 1.5 x each seed's; five seeds `ml_s0..ml_s4`), trained on Puffer TRAIN days (2022-01-01..14)
`[record: PREREG_R13.md section 1, cand_r11c.json, PREREG_RP10.md section 0]`.

Evaluated against two comparator pools, under pre-registered, hash-locked, one-look tests on Puffer weeks that no
part of the study had read, in two environments `[record]`:
- **trace-driven simulator** (physics v5, `abr.eval.physics5`, fill 0.5): PREREG9 (candidate `final9`, pool
  TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA, Pensieve-Puffer), PREREG_S11 (r11c, stopped unseen), PREREG_R13 looks
  `confirm13` and `test13` (r11c, pool Fugu, BBA, MPC, RobustMPC, BOLA, Pensieve-Puffer);
- **real Chromium 141.0.7390.37 under mahimahi**: RP9 (r10b, FAIL 47 of 48), RP10 (r11c, PASS 48 of 48 at look 2 of 3),
  RP13 (r11c, R13's pool, 6000 windows, one final analysis, `<RP13: pending>`).

Metrics: linear QoE (the study's "qoe_lin"), rebuffer time, rebuffer ratio, stall count, longest stall, share of
windows with a stall, startup, bitrate; from R13 on also ITU-T P.1203 (mode 0 MOS, `p1203`), mean SSIM (`ssim_db`),
Puffer's SSIM-QoE (`ssim_qoe`) and SSIM variation (`ssim_var_db`) `[record: claim13.py, metrics13.py]`.

Statistics `[record: common.clustered_bootstrap, claim13.py, claim_rp9.py, claim_rp10.py, ml8.py]`: one-sided
recording-clustered paired bootstrap of the mean per-window difference, 10,000 resamples, clusters = Puffer
recordings (`common.recording_of`); a test passes when its p < alpha and its mean is on the right side of its
boundary; non-inferiority margins: startup max(10% of the comparator's mean, 0.25 s), bitrate 2% of its mean, mean
SSIM 0.2 dB; intersection-union (the claim passes only if every test passes; no multiplicity correction); one
bootstrap seed decides and a second is reported. RP9/RP10: Lan-DeMets O'Brien-Fleming spending of one-sided 0.05
over three looks (nominal 0.00068, 0.01609, 0.04518) with non-binding futility. R13: one final analysis at 0.05
(browser) and one look per simulator week at 0.05.

Repository `[run here: gh api repos/...]`: https://github.com/lFalcoNl/fc-abr-ml, default branch `main`, **private**
at the time of writing, no license detected by GitHub, 1,552,577 KB. An older mirror, https://github.com/ghostCODERWEB/fc-abr,
is also private. `abr_v2/pyproject.toml` declares `license = "Proprietary (research)"` and `authors = [{name = "P. Makohon"}]`
`[record]`. The repository names the researcher as "P. Makohon" / "Pavlo Makohon" (`README.md`, `CONTINUE_HERE.md`);
this file and `zenodo.json` keep the placeholder `<Owner>` as instructed `[owner: fill in name, affiliation, ORCID]`.

Three things a reader of `pipeline/FINAL_REPORT_2026.md` (written 2026-10-31) and of the Ukrainian paper
`paper_uk/stattia_fcabr_uk.md` must know `[record]`: (i) both describe PREREG9 and RP10 against the pool with
TTP-MPC and TTP-MPC6 (this study's Fugu approximations); (ii) R13 replaced those two with a port of Puffer's Fugu and
added BBA and the SSIM/P.1203 metrics (`R13_DESIGN.md`); (iii) the simulator looks of R13 passed 360 of 360 on both
weeks, and the browser test RP13 is pending. The paper's own note says its reference numbering has gaps and that
references 35-40 "must be checked by DOI" `[record: paper_uk, editing note]`.

## 2. Contents

### 2.1 Code `[record]`

| Path | What it is |
|---|---|
| `abr_v2/src/abr/` | the simulator (`eval/simulator.py`, physics v4 and `eval/physics5.py`), the controllers (`policy/rcabr9.py`, `rcabr10.py`, `stallnet.py`, `classics.py`, `comparators8.py`, `ttp_mpc.py`, `pensieve.py`, `fugu13.py` = Puffer's Fugu port), the abandonment rules (`eval/abandon*.py`, `abandon_rt.py`), metrics (`eval/metrics.py`, `extra_metrics.py`), the clustered statistic (`eval/clustered.py`), training (`training/`); unit tests in `abr_v2/tests/unit/` |
| `pipeline/` | the registrations and their machinery: protocols `PREREG*.md`, `R13_DESIGN.md`, amendments `AMENDMENT_*.md`; locks `*.lock` and `lock*.py`; gates `gate*.py`, `sealed_eval*.py`; claims `claim*.py`, `ml8.py` (Part B target); draws `draw*.py`; data builders `puffer.py`, `puffer4.py`, `puffer5.py`, `puffer6.py`, `puffer8.py`, `puffer13.py`; trainers (`fugu13_train.py`, `ttp*_train.py`, `pensieve*_train.py`, `abandonnet*.py`, `stallnet*.py`); the SSIM table builder `ssim13.py`; runners `r9.py`, `r10.py`, `r11.py`, `r13.py`, `cand13.py`, `specs13.py`, `metrics13.py`; ops scripts `rp*_machine_setup.sh`, `rp*_machine_keeper.sh`, `rp13_final_poller.sh`, `rp*_kill.py`, `rp13_status.sh`; tests `test_*.py`, `tests13/` |
| `realplayer/` | RP1's harness and the media builder `media.py` (VP9 segments padded to the simulator's exact sizes), plus the two restore archives (section 2.8) |
| `realplayer9/`, `realplayer11/`, `realplayer13/` | the real-browser harness of RP9, RP10 and R13 (`harness.py`, `play.py`, `server.py`, `decider.py`, `control.py`, `session.py`, `player.html`; `realplayer13/tcpinfo.py` reads the segment server's TCP_INFO for Fugu); `realplayer11/runs/` holds the development pilots and observe-only runs |
| `.github/workflows/abr_v2.yml` | CI for `abr_v2` (ruff, mypy --strict, unit tests on Python 3.11) |

The R13 lock covers 100+ files `[run here: lock_r13.py check, "R13.lock OK"]`; `lock_r13.files()` lists them
(S11's set, which holds RP10's, RP9's and PREREG9's, plus the R13 files, `p13_specs/*.json`, every file of
`realplayer13/` except `runs/`, and the media as one digest).

### 2.2 Pre-registrations and locks `[record: TEST_LOOKS.jsonl, LEDGER.jsonl, the *.lock files]`

| Registration | Protocol | Lock file; sha256 recorded with its looks | Gate / claim | Candidate (file sha256) |
|---|---|---|---|---|
| PREREG (2026-10-09) | `PREREG.md` | `PREREG.lock`; LEDGER `prereg_committed` d48f4f4 | `sealed_eval.py` / `common.gate` | Lumos5G test data (`fetch_test.sh`) |
| PREREG2 | `PREREG2.md` | `PREREG2.lock`; `prereg2_sha256` b882f2f7... | `sealed_eval2.py` | `c9_ens67` (0986be05...) |
| PREREG3 | `PREREG3.md`, `PREREG3_CLOSED.md` | `PREREG3.lock` | `sealed_eval3.py` / `p3.gate3` | closed |
| PREREG4 | `PREREG4.md`, `PREREG4_MANIFEST.json` | `PREREG4.lock`; 5a6cf91a... | `gate4.py`; `verify_prereg4_claim.py`, `audit_prereg4.py`, `REPRODUCE_PREREG4.md` | `c2` (2befaa30...) |
| PREREG5 | `PREREG5.md` | `PREREG5.lock`; 47af1145... | `gate5.py` / `claim5.py`; `REPRODUCE_PREREG5.md` | `c2r` (ee7ca747...) |
| PREREG6 | `PREREG6.md` | `PREREG6.lock`; 37e626f6... | `gate6.py` / `claim6.py` | `h1` (d6d5cb10...) |
| PREREG7 | `PREREG7.md` | `PREREG7.lock`; f50920a9... | `gate7.py` / `claim7.py` | `h1` |
| RP1 | `PREREG_RP1.md` | `RP1.lock`; 92a8376a... | `gate_rp1.py` | `h1` |
| PREREG8C | `PREREG8C.md`, `PREREG8_PLAN.md` | `PREREG8C.lock`; 80906814... | `gate8.py` / `claim8c.py` | `final8c.json` (48b44dc5...) |
| PREREG8D | `PREREG8D.md` | `PREREG8D.lock`; 64b30062... | `gate8d.py` / `claim8d.py` | `final8c.json` |
| PREREG9 | `PREREG9.md` | `PREREG9.lock`; fb82e43c... (unchanged today) | `gate9.py` / `ml8.target` | `p9_specs/final9.json` (8281ba4b...) |
| RP9 | `PREREG_RP9.md`, `AMENDMENT_RP9_1..5.md` | `RP9.lock`; 7a0b7c04... at logging; today d34b32bd... (re-locked by the amendments; each re-lock is a LEDGER `lock` event) | `gate_rp9.py` / `claim_rp9.py` | `p10_specs/cand_r10b.json` (25dcb7e3...) |
| RP10 | `PREREG_RP10.md` | `RP10.lock`; 18cbaebe... (unchanged today) | `gate_rp10.py` / `claim_rp10.py` | `p11_specs/cand_r11c.json` (12e335a7...) |
| PREREG_S11 | `PREREG_S11.md` | `S11.lock`; 3ca79263... (unchanged today) | `gate_s11.py` / `ml8.target` | `cand_r11c.json` |
| PREREG_R13 | `PREREG_R13.md`, `R13_DESIGN.md`, `AMENDMENT_RP13_1.md`, `RP13_WORKER.md` | `R13.lock`; 26778c77... at logging; f5bef5dc... after Amendment RP13-1 (LEDGER `lock` event 2026-11-02T18:42:43Z, `changed: ["pipeline/gate_r13.py"]`) | `gate_r13.py` / `claim13.py` | `cand_r11c.json` |

`pipeline/LOCK` records the coordinating session (2026-10-14) `[record]`. There is a `gate_rp2.py`/`claim_rp2.py`
pair and `draw9.py` counts 2023-09 as read by "RP2", but no RP2 line exists in `TEST_LOOKS.jsonl` at HEAD; RP2's
status was not determined in this inventory `[record; owner: state it]`.

### 2.3 Draws `[record]`

`p9_runs/draw9.json` (PREREG9), `p9_runs/draw_rp9.json` (RP9), `p11_runs/draw_rp10.json` (RP10, seed 20261028),
`p11_runs/draw_s11.json` (S11, seed 20261031), `p13_runs/draw_r13.json` (R13, seed 20261113, sha256
`2edd5bbb7ecdbe23cded3b1548a53434ca05cfc3bbc56ce8d785cfd994479222`, computed today and equal to the `draw_sha256`
logged with all three R13 looks). Each draw script shuffles the never-read months of 2022-2024 with
`random.Random(SEED)` and takes the first complete month(s) (days 1-7 with non-empty `video_sent` and `video_acked`
files, checked by HTTP HEAD only). `draw_r13.json` records the never-read set (17 months), the shuffled order, and
the three weeks: `confirm13` 2023-11-01, `test13` 2023-02-01, `rp13` 2023-12-01.

### 2.4 Committed rows and look files of every registered look `[record: git ls-files, TEST_LOOKS.jsonl]`

All paths under `pipeline/`. "Tracked" means in git at HEAD `f1c3c35`.

| Registration, look (week, windows) | Decision (as recorded) | Files (tracked unless marked) |
|---|---|---|
| PREREG2 sealed test (Lumos5G) | PASS false (both bootstrap seeds 2000, 2001) | the gate output is embedded in the two `result` lines of `TEST_LOOKS.jsonl`; row files not located in this inventory |
| PREREG4 dev-confirm (1500), test (3000; Puffer 2022-06 per `draw9.py`) | PASS, PASS | `p4_runs/dev-confirm_c2/{baselines.jsonl.gz, ml.jsonl.gz, result.json}`, `p4_runs/test_c2/{baselines.jsonl.gz, ml.jsonl.gz, result.json, both_seeds.txt}` |
| PREREG5 dev-confirm5 (1500, 2022-04-01..07), test5 (3000, 2022-09-01..07) | PASS, PASS | `p4_runs/p5/dev-confirm5_c2r/{rows.jsonl, result.json, TABLES.md}`, `p4_runs/p5/test5_c2r/{rows.jsonl, result.json, TABLES.md}`, comparators `p4_runs/p5/comparators.json` |
| PREREG6 confirm6 (1500, 2022-11-01..07), test6 (3000, 2023-01-01..07) | PASS, PASS | `p6_runs/confirm6_h1/`, `p6_runs/test6_h1/` each `{rows.jsonl, result.json, TABLES.md}`; `p6_runs/comparators6.json` |
| PREREG7 test7 (3000, 2023-03-01..07) | PASS (secondary_PASS false) | `p7_runs/test7_h1/{rows.jsonl, result.json, TABLES.md}` |
| RP1 rp1 (600, 2023-08-01..07, real player) | FAIL | `rp1_runs/{rows.jsonl, rows.jsonl.logs.jsonl.gz, result.json, TABLES.md}` |
| PREREG8C confirm8 (1500, 2023-10) | FAIL, 165 of 192 | `p8_runs/sealed8/{confirm8_rows.jsonl, confirm8_result.json, confirm8_claim8d.json}` |
| PREREG8D test8 (3000, 2024-01) | FAIL, 133 of 137 | `p8_runs/sealed8/{test8_rows.jsonl, test8_result.json}` |
| PREREG9 confirm9 (1500, 2023-05), test9 (3000, 2024-06) | PASS 288/288, PASS 288/288 (second seed PASS) | `p9_runs/sealed9/{confirm9_rows.jsonl, confirm9_result.json, test9_rows.jsonl, test9_result.json}` |
| RP9 looks 1, 2, 3 (1000, 2000, 3000 of 2024-07-01..07) | CONTINUE 36/48, CONTINUE 46/48, FAIL 47/48 (final) | `p9_runs/sealed_rp9/{look1.json, look2.json, look3.json, rows_look2.jsonl, rows_look3.jsonl, rows_switchover.jsonl, look2_descriptive.json, look3_descriptive.json, look3_without_moved.json, shards/}`; plan `p9_runs/rp9_shards.json`; ops `p9_runs/rp9_ops/`. Look 1's rows are the first 1000 rows of `rows_look2.jsonl` (a look scores the first LOOKS[k] windows in order; `claim_rp9.look` slices `rows[:n]`) |
| RP10 looks 1, 2 (2000, 4000 of 2024-04-01..07; 10 machines) | CONTINUE 43/48, PASS 48/48 (final; second seed PASS) | `p11_runs/sealed_rp10/{look1.json, look2.json, rows_look1.jsonl, rows_look2.jsonl, shards/m0..m9.jsonl, shards/m0..m9.logs.jsonl.gz}`; ops `p11_runs/rp10_ops/m0..m9/` |
| PREREG_S11 s11 (3000, 2024-08-01..07) | no result: LEDGER `abandoned` 2026-10-31T00:26:19Z, "owner stopped the r11c simulator look before it finished; no result was computed or seen; partial rows in p11_runs/sealed_s11 were not inspected. The 2024-08 week counts as read (burned)." | `p11_runs/sealed_s11/ml.jsonl` exists on the coordinating machine, NOT tracked, never scored |
| PREREG_R13 confirm13 (1500, 2023-11-01..07), test13 (3000, 2023-02-01..07) | PASS 360/360, PASS 360/360 (second seed 360 each) | `p13_runs/sealed_confirm13/{look.json, rows.jsonl}`, `p13_runs/sealed_test13/{look.json, rows.jsonl}`; dry run (development, RP9's week, 40 windows) `p13_runs/s13_dry/rows.jsonl` |
| PREREG_R13 rp13 (6000, 2023-12-01..07; 60 workers) | `<RP13: pending>` | will be `p13_runs/sealed_rp13/shards/m0..m59.{jsonl, logs.jsonl.gz}` (pushed per segment), then `p13_runs/sealed_rp13/{rows_final.jsonl, final.json}` and one `result` line in `TEST_LOOKS.jsonl` (`gate_r13.cmd_final`) |

Row formats `[record: gate code; run here on the dry rows]`:
- simulator rows of R13: one JSON line per window `{"i", "name", "m": {label: metrics}}`, labels `ml_s0..ml_s4`,
  `fugu`, `bba`, `mpc`, `robustmpc`, `bola`, `pensieve_puffer`; metric keys observed: `abandons, bitrate_mbps,
  capped_downloads, longest_stall_s, p1203, qoe_hd, qoe_lin, qoe_log, rebuffer_ratio, rebuffer_s, ssim_db, ssim_qoe,
  ssim_var_db, stall_count, stalled, startup_s, switch_size_mbps, switches, top_share, wrapped_s`;
- browser rows (RP9, RP10, RP13): `{"i", "name", "real": {slot: metrics}, "sim": {slot: metrics}, ...}`, slot `ml`
  (seed i mod 5 on window i) and the comparators; the player logs are in the `.logs.jsonl.gz` companions;
- PREREG9 rows (`r9.play`): one line per window per spec group, `{"i": i, "row": {"name", "m": {...}}}`; merge the
  `m` dictionaries of the same `i` before scoring (section 3.5).
- `look.json` (R13 simulator): `{"seed_13050": target, "seed_13051": target}` with `target = {"n_windows", "units":
  {"mean", "s0".."s4": {"comparators": {...}, "pass"}}, "passed", "of", "PASS"}`; `lookK.json` (RP9/RP10) and
  `final.json` (RP13): `{"real", "real_second_seed", "sim_not_registered"}`.

### 2.5 LEDGER and TEST_LOOKS `[record]`

- `pipeline/LEDGER.jsonl`: 397 lines at HEAD; every development iteration, decision, freeze, lock, amendment and
  result. Fields present in every line: `event`, `utc`; most lines: `session`, `iteration`, `prereg`, `what`,
  `result`, `verdict`. Event types include `prereg_committed`, `iteration`, `result`, `freeze`, `decision`, `lock`
  (with `lock_sha256`, `reason`, `changed`), `amendment`, `abandoned`. Earlier ledgers: `LEDGER4.jsonl` ..
  `LEDGER7.jsonl`, `LEDGER_RP1.jsonl`.
- `pipeline/TEST_LOOKS.jsonl`: 40 lines at HEAD; one `logged` line per look, written and committed before the look
  runs, with `prereg`, `kind`, `candidate`, `candidate_file_sha256`, the lock's sha256 (`lock_sha256` or
  `prereg<N>_lock_sha256`), the week, the window count and (R13) `draw_sha256`; one `result` line per look with the
  decision, `passed`/`of`, the second seed's decision and `utc`. PREREG2 has two `result` lines for its one look, with `kind` `run` and
  `confirm` (the `confirm` step of `sealed_eval2.py`: same data, second bootstrap seed; its `logged` line has no `kind`). RP9's `logged` line was followed by three
  `result` lines (looks 1-3, `final` only on the third), RP10's by two (final on the second). The rp13 `logged` line
  says `"machines": 10`; Amendment RP13-1 changed the execution to 60 workers without re-logging (its section 4
  explains why: logging is not a look; the fields the gate verifies did not change).
- Coordinator and worker logs of RP13: `p13_runs/rp13_ops/coordinator.log`, `p13_runs/rp13_ops/m0/interruptions.log`
  (machine 0's two aborted shard starts and the account usage-limit interruption of 2026-10-31 18:40 UTC are in it).

### 2.6 Reports and paper `[record]`

`pipeline/FINAL_REPORT_2026.md` (2026-10-31; PREREG9 and RP10), `pipeline/PARTB8_REPORT.md` (sections 8-11: the
controller, R9-R11, RP9, RP10 including its execution deviations in 11c), `pipeline/R13_DESIGN.md`,
`pipeline/PREREG_R13.md`, `pipeline/AMENDMENT_RP13_1.md`, `pipeline/AUDIT_PROMPT_R14.md` (the brief of the audit
running on this worktree), earlier reports (`PHASE*_REPORT.md`, `AUDIT_2026-10-20.md`, `SEALED_AUDIT_c2.md`,
`PLAYER_AUDIT.md`), and the paper draft `paper_uk/stattia_fcabr_uk.md` (Ukrainian, with an English abstract).
`<RP13: pending>`: the final report and the paper must be updated with RP13's result and R13's pool before submission.

### 2.7 Models and tables `[record]`

`pipeline/p9_models/` (abandonment triggers `abandon9*_s0..4.pt`), `p10_models/` (`abandon10_s*.pt`, `stall10_s*.pt`),
`p11_models/` (`abandon11_s*.pt`, `progress_noise.npz`; about 404 MB on disk), `p8_models/`, `p6_models/`,
`p4_models/` (about 691 MB), `p8_runs/comparators8.json` (PREREG9's frozen comparator settings), `p13/fugu_ttp.json`
(Fugu's five TTP networks trained by `fugu13_train.py`; `fugu_ttp.meta.json`: 119 epochs run, best epochs 102-109,
957,600 training rows), `p13/ssim_ladder.json` (the per-segment SSIM table of the ladder), `p13/tcp_stats.json`
(TRAIN TCP-field ratios for the simulator's TCP_INFO estimate), `p8_runs/tune8/` and the development runs.

### 2.8 Browser environment archives `[record: the two READMEs and SHA256SUMS]`

- `realplayer/chromium_1194_archive/chromium-1194.tar.xz.part00..04` (about 122 MB): Playwright's `chromium-1194`
  build, Chromium 141.0.7390.37; the browser binary `chrome-linux/chrome` has sha256
  `85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95` `[run here: the same binary and sha256 are
  installed on this machine]`.
- `realplayer/media_rp9_archive/media_rp9.tar.xz.part00..03` (about 97 MB): the exact `realplayer/media` played
  since RP9 window 1000, media digest `80af4d2ae93853e33537fcf1972de8d3459b5c11f50756341b721d832a922b9d` as locked
  in `RP9.lock` and inherited by RP10, S11 and R13. The README explains why an archive is kept: `media.py`'s VP9
  encode is not byte-reproducible.

### 2.9 What is NOT in the repository `[record: .gitignore, git ls-files]`

- `datasets/puffer/` is gitignored except seven small files (`windows4_*.json/npz`, `windows6_rp9.json/npz`); the raw
  Puffer day files are never stored (streamed and deleted); the built week caches `windows6_<kind>.npz` (4-9 MB
  each) are rebuilt by the gates.
- `realplayer/media/` (restored from the archive), `/opt/pw-browsers/chromium-1194` (restored from the archive).
- RP13's rows: `p13_runs/sealed_rp13/rows.jsonl` and its logs are excluded from git on every machine
  (`.git/info/exclude`, written by `rp13_machine_setup.sh`); only the pushed shards and the final files are tracked.
- S11's partial rows (`p11_runs/sealed_s11/ml.jsonl`), the RP9 and RP10 working rows (`rows.jsonl` of
  `sealed_rp9`, `sealed_rp10`; their content is in `rows_look*.jsonl` and the shards), machine logs other than
  `interruptions.log`.
- Development caches: `pipeline/p4_runs/**/*.jsonl` (except the force-added sealed ones listed above),
  `p4_models/bank_*.npz`, `p8_models/bank8_*.npz`, `datasets/real_traces/lumos5g_artifact/`.

Size `[run here]`: the tracked tree is about 1.93 GB on disk (`git ls-files | du`); the packed git history about
658 MB; the largest components are the model banks (`p4_models` 691 MB, `p11_models` 404 MB), the browser rows
(`sealed_rp10` 160 MB, `sealed_rp9` 123 MB) and the two archives (122 + 97 MB).

## 3. Re-running every analysis from the committed rows (nothing is played)

### 3.0 Environment for analysis only `[record: module imports; run here]`

The claim modules need only Python 3.11+ and numpy: `pipeline/common.py` imports the standard library and numpy;
`claim13.py`, `claim_rp9.py`, `claim_rp10.py` and `ml8.target` import `common` and numpy (`ml8.py` and `r9.py` also
import `concurrent.futures`; `r9.py` imports `ml8` and `specs8`, so count tests inline instead of importing `r9`).
Run from `abr_v2/` with `../pipeline` on `sys.path`, as the gates do. Numbers: `passed`, `of`, `PASS`/`decision` and
every per-test `p`, `diff`, `ci`, `margin` are in the committed look files for comparison. The bootstrap is seeded
(`numpy.random.default_rng(seed)`, 10,000 resamples), so the same code on the same rows is expected to reproduce the
recorded p-values exactly under the same numpy version (deterministic generator; not exercised on the sealed rows in
this session); the pass counts must match in any case; bit-identical p-values under a different numpy version are not
guaranteed `[not verified]`.

A reviewer checks the lock first (4.7 s here): `python3 pipeline/lock_r13.py check` prints `R13.lock OK` `[run here]`.
The locks' checkers of every earlier registration are run the same way (`lock6.py` .. `lock_s11.py`, as
`gate_r13.LOCKS` does). `lock_r13.py check` needs `realplayer/media` restored (the media digest is part of the lock);
without the media it reports a mismatch on `realplayer/media/*` only.

### 3.1 PREREG_R13 simulator looks (confirm13, test13) `[run here on the 40-window dry rows; the sealed rows were not opened]`

```
cd abr_v2 && python3 - <<'EOF'
import json, sys
sys.path.insert(0, "../pipeline")
import claim13
for kind in ("confirm13", "test13"):
    d = f"../pipeline/p13_runs/sealed_{kind}"
    rows = [json.loads(x) for x in open(f"{d}/rows.jsonl") if x.strip()]          # one line per window, in order
    ml = [f"ml_s{k}" for k in range(5)]                                            # sorted(cand13.specs("r11c"))
    comps = {c: c for c in claim13.COMPARATORS}
    t1 = claim13.sim_target(rows, ml, comps, claim13.SEED_DECIDE)                  # 13050 decides
    t2 = claim13.sim_target(rows, ml, comps, claim13.SEED_REPORT)                  # 13051 is reported
    look = json.load(open(f"{d}/look.json"))
    for name, t, l in (("13050", t1, look["seed_13050"]), ("13051", t2, look["seed_13051"])):
        print(kind, name, t["passed"], "of", t["of"], "PASS" if t["PASS"] else "FAIL",
              "matches look.json" if (t["passed"], t["of"], t["PASS"]) == (l["passed"], l["of"], l["PASS"]) else "DIFFERS")
EOF
```

This is `gate_r13.sim_score` without the play step (`gate_r13.py` lines: `sim_score` calls `_sim_play`, then
`claim13.sim_target(rows, sorted(ml), comps, seed)` for both seeds; `cmd_sim` writes `look.json` as
`{"seed_13050": t1, "seed_13051": t2}`). The expected counts are in `TEST_LOOKS.jsonl`: confirm13 360 of 360 and
test13 360 of 360, second seed 360 each `[record]`. Exercised today on `p13_runs/s13_dry/rows.jsonl` (40 development
windows, not a registered look): the command runs in about 4 s and returns a 360-test target.

### 3.2 RP13 browser test `[record: gate_r13.cmd_final; <RP13: pending>]`

When `TEST_LOOKS.jsonl` holds the `rp13` `result` line, `gate_r13.cmd_final` has written
`p13_runs/sealed_rp13/rows_final.jsonl` (the 6000 merged rows in window order) and `final.json`:

```
cd abr_v2 && python3 - <<'EOF'
import json, sys
sys.path.insert(0, "../pipeline")
import claim13
rows = [json.loads(x) for x in open("../pipeline/p13_runs/sealed_rp13/rows_final.jsonl") if x.strip()]
real = [{"name": r["name"], "m": r["real"]} for r in rows]
main_ = claim13.final(real, claim13.SEED_DECIDE)                 # the one registered analysis, alpha 0.05, 60 tests
second = claim13.final(real, claim13.SEED_REPORT)
sim = claim13.final([{"name": r["name"], "m": r["sim"]} for r in rows], claim13.SEED_DECIDE)   # descriptive
f = json.load(open("../pipeline/p13_runs/sealed_rp13/final.json"))
print(main_["decision"], main_["passed"], "of", main_["of"], "| recorded:", f["real"]["decision"], f["real"]["passed"])
print("second seed", second["decision"], "| recorded:", f["real_second_seed"]["decision"])
EOF
```

`claim13.final` refuses fewer than 6000 rows (`ValueError`), so a partial analysis is impossible by construction
`[record; run here through tests13/test_claim13.py]`. To rebuild `rows_final.jsonl` from the shards instead,
`gate_r13.merged_rows()` merges `p13_runs/sealed_rp13/shards/m*.jsonl` and refuses a row whose window is not its
machine's (`owner(i) = i % MACHINES`, 60 after the amendment).

### 3.3 RP10 `[record: gate_rp10.score_look, claim_rp10.look]`

```
cd abr_v2 && python3 - <<'EOF'
import json, sys
sys.path.insert(0, "../pipeline")
import claim_rp10 as claim                                     # LOOKS = (2000, 4000, 6000); RP9's 48 tests and levels
rows = [json.loads(x) for x in open("../pipeline/p11_runs/sealed_rp10/rows_look2.jsonl") if x.strip()]
real = [{"name": r["name"], "m": r["real"]} for r in rows]
look2 = claim.look(real, 1, 10050)                             # look 2 (k = 1), the deciding seed
look2b = claim.look(real, 1, 10051)                            # the reported second seed
look1 = claim.look(real[:2000], 0, 10050)                      # look 1 (k = 0); equals rows_look1.jsonl's analysis
sim = claim.look([{"name": r["name"], "m": r["sim"]} for r in rows], 1, 10050)   # not registered
rec = json.load(open("../pipeline/p11_runs/sealed_rp10/look2.json"))
print(look2["decision"], look2["passed"], "of", look2["of"], "| recorded:", rec["real"]["decision"], rec["real"]["passed"])
print("second seed", look2b["decision"], "| recorded:", rec["real_second_seed"]["decision"])
print("look 1", look1["decision"], look1["passed"])
EOF
```

Recorded `[record]`: look 1 CONTINUE 43 of 48; look 2 PASS 48 of 48 (final), second seed PASS. The nominal levels
and the futility rule are `claim_rp9`'s (`NOMINAL = (0.00068, 0.01609, 0.04518)`, `FUTILITY_P = 0.9`).

### 3.4 RP9 `[record: gate_rp9, claim_rp9.look]`

Same pattern with `import claim_rp9 as claim`, `LOOKS = (1000, 2000, 3000)`, seeds 9950 (decides) and 9951, rows
`p9_runs/sealed_rp9/rows_look3.jsonl` for look 3 (`k = 2`; recorded FAIL, 47 of 48), its first 2000 rows (or
`rows_look2.jsonl`) for look 2 (`k = 1`; CONTINUE 46 of 48) and its first 1000 rows for look 1 (`k = 0`; CONTINUE
36 of 48); compare with `look1.json`, `look2.json`, `look3.json`. Descriptive files promised by the RP9 amendments:
`python3 pipeline/rp9_render.py 3` (renders `look3.json`, reads no rows), `rp9_describe.py 3`, and
`cd abr_v2 && python3 ../pipeline/rp9_sensitivity.py 3` (the 48 tests without the windows Amendment 5 moved;
`look3_without_moved.json`).

### 3.5 PREREG9 `[record: gate9.cmd_run, ml8.target]`

```
cd abr_v2 && python3 - <<'EOF'
import json, sys
sys.path.insert(0, "../pipeline")
import ml8
def rows_of(path, n):                                          # r9.play's file: one line per window per spec group
    done = {}
    for line in open(path):
        if line.strip():
            e = json.loads(line)
            done.setdefault(e["i"], {"name": e["row"]["name"], "m": {}})["m"].update(e["row"]["m"])
    return [done[i] for i in range(n)]
for kind, n in (("confirm9", 1500), ("test9", 3000)):
    rows = rows_of(f"../pipeline/p9_runs/sealed9/{kind}_rows.jsonl", n)
    t = ml8.target(rows, seed=9900)                            # 9900 decides; 9901 is the reported second seed
    passed = sum(v["pass"] for u in t["units"].values() for c in u["comparators"].values() for v in c["tests"].values())
    rec = json.load(open(f"../pipeline/p9_runs/sealed9/{kind}_result.json"))
    print(kind, passed, "PASS" if t["PASS"] else "FAIL", "| recorded:", rec["passed"], "of", rec["of"])
EOF
```

Recorded `[record]`: 288 of 288 on both weeks, second seed PASS. `gate9.cmd_run` restricts `m` to the comparator and
ML labels before scoring (`{k: r["m"][k] for k in [*comps, *ml]}`); if the rows file holds extra labels, apply the
same restriction (`specs8.comparators()` keys plus `ml_s0..ml_s4`).

### 3.6 Earlier registrations `[record: the docstrings; commands not exercised in this session]`

| Registration | Scoring function and seeds (from the gate's docstring) | Rows |
|---|---|---|
| PREREG8D test8 | `claim8d` with bootstrap seed 8810 (result) and 8811 (reported); `claim8d.py --confirm8` re-scores confirm8's spent rows | `p8_runs/sealed8/test8_rows.jsonl`, `confirm8_rows.jsonl` |
| PREREG8C confirm8 | `claim8c`, seed 8800 (result) and a second seed (see `gate8.py`) | `p8_runs/sealed8/confirm8_rows.jsonl` |
| PREREG7 test7 | `claim7`, seeds 9500 (result) and 9501 (confirm) | `p7_runs/test7_h1/rows.jsonl` |
| PREREG6 confirm6, test6 | `claim6.PREREG6_SPEC`; LEDGER P6-confirm6 names bootstrap seeds 8000/8001 | `p6_runs/confirm6_h1/`, `test6_h1/` |
| PREREG5 | `claim5` (see `gate5.py`, `REPRODUCE_PREREG5.md`) | `p4_runs/p5/*/rows.jsonl` |
| PREREG4 | `verify_prereg4_claim.py`, `audit_prereg4.py`, `REPRODUCE_PREREG4.md` | `p4_runs/test_c2/`, `dev-confirm_c2/` |
| RP1 | `gate_rp1.py` (its docstring: bootstrap seed 9700 and a confirm seed) | `rp1_runs/rows.jsonl` |
| PREREG2, PREREG3 | `sealed_eval2.py`, `sealed_eval3.py` (`common.gate`, `p3.gate3`) | see `TEST_LOOKS.jsonl` and `PREREG3_CLOSED.md` |

### 3.7 Checks that need no rows `[run here unless marked]`

1. Lock: `python3 pipeline/lock_r13.py check` -> `R13.lock OK` (4.7 s).
2. Hashes: `sha256sum pipeline/p11_specs/cand_r11c.json pipeline/p13_runs/draw_r13.json pipeline/R13.lock` and compare
   with the `candidate_file_sha256`, `draw_sha256` and `lock_sha256` fields of the R13 lines in `TEST_LOOKS.jsonl`
   (today: candidate and draw equal; the lock differs by design, see section 7, step 6).
3. Order of the record: the script below asserts that for every (prereg, kind) the first `logged` line precedes the
   first `result` line and that no kind has two `final` results. PREREG2's one look is joined under one key because
   its result lines carry `kind` `run` and `confirm` while its `logged` line has none (section 2.5). Output today:
   `40 lines; 19 looks logged; 0 violations []`:
   ```
   python3 - <<'EOF'
   import json
   L = [json.loads(x) for x in open("pipeline/TEST_LOOKS.jsonl") if x.strip()]
   def key(e):                      # PREREG2's one look wrote its results with kinds "run" and "confirm"
       return (e["prereg"], "test" if e["prereg"] == "PREREG2" else e.get("kind", "test"))
   first, bad = {}, []
   for n, e in enumerate(L):
       first.setdefault((key(e), e["event"]), n)
   for (k, ev), n in first.items():
       if ev == "result" and first.get((k, "logged"), 10**9) > n:
           bad.append(k)
   finals = {}
   for e in L:
       if e["event"] == "result" and e.get("final", "final" not in e):
           finals[key(e)] = finals.get(key(e), 0) + 1
   bad += [k for k, c in finals.items() if c > 1 and k[0] != "PREREG2"]
   print(len(L), "lines;", sum(1 for e in L if e["event"] == "logged"), "looks logged;", len(bad), "violations", bad)
   EOF
   ```
4. Git order: `git log --format='%h %ci %s' -- pipeline/TEST_LOOKS.jsonl` shows each look's logging commit before its
   result commit (R13: `77b00a9` confirm13 logged, `8020f56` confirm13 PASS, `7f08957` test13 logged, `b88888b`
   test13 PASS, `ece3bff` rp13 logged, `<RP13: pending>`).
5. Lock history: every LEDGER `lock` event lists `changed` files; a re-written lock must be explained by an amendment
   file (RP9: `AMENDMENT_RP9_1..5.md`; R13: `AMENDMENT_RP13_1.md`, changed `pipeline/gate_r13.py` only).
6. Unit tests of the claim: `cd abr_v2 && python3 -m pytest -q -p no:cacheprovider ../pipeline/tests13/test_claim13.py`
   -> 2 passed (71 s here): a clearly better ML passes all 60 browser tests on 6000 synthetic rows, a worse one
   fails, fewer than 6000 rows are refused, and the simulator target counts 360 tests.
7. Fugu port parity (needs torch): `python3 -c "import sys; sys.path.insert(0,'pipeline/tests13'); import test_fugu13 as t;
   t.test_dp_matches_puffer_cc(); t.test_raw_input_matches_training_rows()"` (run by `rp13_machine_setup.sh`) `[record]`.
8. The draw: `python3 pipeline/draw_r13.py` re-derives the same shuffled order from seed 20261113, but it WRITES
   `p13_runs/draw_r13.json` and needs HTTP HEAD access to the Puffer bucket; run it on a scratch copy and `diff`
   `[record: draw_r13.py docstring; not run]`.

## 4. Reproducing the simulator runs (playing)

**Environment `[run here, this is the coordinating machine that played the R13 simulator looks]`:** Ubuntu 24.04.5,
x86_64, 4 vCPUs, 15 GB RAM, Python 3.13.16, torch 2.14.1+cu130 (CPU used), numpy 2.5.3, scipy 1.18.1, pandas 3.0.5,
PyYAML 6.0.1, pytest 9.1.1, itu-p1203 1.11.0 installed from
`git+https://github.com/itu-p1203/itu-p1203.git@124b07dc4ffdcb11ea45f995476ddcf92e4dc28a` (the pins of
`pipeline/rp9_machine_setup.sh`: `torch==2.14.1 numpy==2.5.3 scipy==1.18.1 pandas==3.0.5 pyyaml pytest`) `[record]`.
Known inconsistency `[record]`: `abr_v2/pyproject.toml` pins `torch==2.2.2`, `numpy<2`, Python 3.11 and
`abr_v2/requirements-lock.txt` lists numpy 1.26.4; the CI workflow uses Python 3.11. The registered runs used the
machine-setup pins above, not pyproject's. A reviewer should use the machine-setup pins.

**Data download `[record: puffer.py, puffer4.py, puffer6.py]`:** the day files are streamed from
`https://storage.googleapis.com/puffer-data-release/<day>/video_sent_<day>.csv` and
`.../<day>/video_acked_<day>.csv`, where `<day>` is `YYYY-MM-DDT11_YYYY-MM-DDT11` (Puffer's day runs 11:00 to 11:00
UTC); only these two files are read; the raw files are streamed gzip-encoded one at a time and deleted
(`puffer4._stream_rows`, `puffer6.build`), and the week cache `datasets/puffer/windows6_<kind>.npz` is kept. The
trace rule is PREREG4's (`puffer4`: per-second capacity from chunk logs, transfer time with the request round trip
removed, 240 s windows, hash order); the sealed splits can be built only with `puffer6.SEALED_OK = True`, which the
gates set after their checks. Time: "about an hour the first time" for a week `[record: RP13_WORKER.md, keeper]`.

**Commands `[record: gate_r13.py docstring]`:**
```
python pipeline/gate_r13.py log-sim confirm13|test13                     # log a simulator look (then commit and push)
cd abr_v2 && python ../pipeline/gate_r13.py dry                          # code path on RP9's week, 40 windows (development)
cd abr_v2 && python ../pipeline/gate_r13.py sim confirm13|test13         # one simulator look each
```
The gate refuses a second run of a look that has a final result (`check_looks`: "a <kind> final result already
exists: one run only"), so the registered looks cannot be re-executed through the gate; that is by design. For a
replication outside the registered record, the same code path is callable from Python into a scratch directory
`[record: gate_r13._week_windows and sim_score exist and take these arguments; not run here (heavy)]`:
```
cd abr_v2 && WORKERS=4 python3 - <<'EOF'
import sys; sys.path.insert(0, "../pipeline"); from pathlib import Path
import gate_r13
wins = gate_r13._week_windows("test13", 3000)            # builds datasets/puffer/windows6_test13.npz if absent (network)
t1, t2 = gate_r13.sim_score(wins, Path("../pipeline/p13_runs/replay_test13"))   # rows.jsonl resumable; two seeds
print(t1["passed"], t1["of"], t2["passed"])
EOF
```
Wall-clock of the registered looks on this 4-vCPU machine, from the `logged` to the `result` timestamps in
`TEST_LOOKS.jsonl` (week build included) `[record]`: confirm13 (1500 windows x 11 controllers) 16:43:26 -> 17:25:34,
about 42 minutes; test13 (3000 windows) 17:26:45 -> 18:36:21, about 70 minutes. The gate's dry run reproduced the
development rows of `r13.py` exactly (8800 values, 0 differences) `[record: PREREG_R13.md section 3]`.

Development runner (open data only): `cd abr_v2 && python pipeline/r13.py play <split> pool|ml|ml:<spec>` and
`python pipeline/r13.py score <split> [--ml <name>]` on `rp9` (RP9's week, burned since R11), `dev6`, `devcheck`,
`trainsel` `[record: r13.py docstring]`. The earlier registrations' runners: `r9.py`, `r10.py`, `r11.py`, `ml8.py`.

**Trained components `[record]`:** the registered weights are committed (section 2.7); retraining is not needed to
re-run anything. To retrain Fugu's TTP: `python pipeline/puffer13.py build` (streams TRAIN's 14 days, one npz per day
under `datasets/puffer/ttp13/`), then `python pipeline/fugu13_train.py train` (resumable; hours on 4 CPUs; the run
stopped at epoch 119 with best held-out epochs 102-109); `python pipeline/puffer13.py stats` rebuilds
`p13/tcp_stats.json`. The SSIM table: `python pipeline/ssim13.py --src <intel-iot-devkit sample-videos>` needs ffmpeg
and the four source clips named in `R13_DESIGN.md` section 3 (licensed CC BY 4.0 according to that note `[not
verified]`). Retraining is not expected to be bit-identical (early stopping on a seeded 5% hold-out, hardware).

## 5. Reproducing the browser runs

**Environment `[record: rp13_machine_setup.sh -> rp9_machine_setup.sh]`:** root on Ubuntu (apt: protobuf,
autotools, iptables, dnsmasq-base, apache2, libssl, cairo, pango, iproute2, xz); mahimahi built from source at
`https://github.com/ravinet/mahimahi` commit `f1346c38c415abfc98626dd82450f49a57033603` (installs setuid `mm-link`,
`mm-delay`; runs as the unprivileged user `rp`, created by the script); the Python pins of section 4; the media
restored from `realplayer/media_rp9_archive` when `lock_rp9.py check` fails; Chromium restored from
`realplayer/chromium_1194_archive` to `/opt/pw-browsers/chromium-1194/` and verified by sha256 (any other
`chromium-*` build is moved aside so the harness picks this one); every lock checked; the R13 rows kept out of git;
the Fugu parity tests and a loopback TCP_INFO read; ends with `RP13 machine setup OK`. 45-60 minutes per machine.
`sysctl net.ipv4.ip_forward=1` is set by the keeper; the media and Chromium are staged in `/dev/shm/rp`.

**Harness `[record: realplayer13/harness.py docstring]`:** one mahimahi shell per session (`mm-delay D` with D = half
the window's median RTT, then `mm-link` with a 200 Mbit/s uplink and the trace's downlink: each second's capacity
becomes evenly spaced 1500-byte delivery opportunities, a zero-capacity second delivers nothing; drop-tail downlink
queue of half a second at the window's median capacity, 64 kB to 4 MB; a warm-up at 200 Mbit/s during which the
player loads, so trace second 0 is the first media request; the window repeats if the session outlasts it). Inside
the shell `session.py` serves the player page on loopback and runs headless Chromium as a plain process with a fresh
profile; the segment server (`server.py`) runs on the host and, for Fugu, records its socket's TCP_INFO per request;
the controllers run in a long-lived `decider.py` per lane behind a Unix socket (torch loaded once). A comparator
abandons with the page's rule A1; the ML runs its own rule, asked every whole second of a download. The player log is
turned into the simulator's `Session` and scored by the same metrics code (`metrics4`, `metrics13`). The media are
VP9 segments padded to the simulator's exact byte sizes (`realplayer/media.py`; 320x180, encoder bitrate at most
500 kbit/s, so the decode load does not distort timing on shared vCPUs; the SSIM metrics therefore use the table of
`p13/ssim_ladder.json`, not this picture; disclosed in `R13_DESIGN.md` section 3).

**Commands `[record: gate_r13.py docstring, RP13_WORKER.md]`:**
```
sh pipeline/rp13_machine_setup.sh                                                # on every machine, from the repository root
python pipeline/gate_r13.py log-rp                                               # coordinator: log the browser test; commit, push
setsid nohup sh pipeline/rp13_machine_keeper.sh K > /dev/null 2>&1 < /dev/null & # worker K: runs gate_r13.py shard --machine K --lanes 8
setsid nohup sh pipeline/rp13_final_poller.sh > /dev/null 2>&1 < /dev/null &    # coordinator: gate_r13.py final every 20 min
sh pipeline/rp13_status.sh                                                       # counts only (shards pushed, missing workers)
python3 pipeline/rp13_kill.py                                                    # stop this machine's RP13 processes (PIDs from /proc, never pkill -f)
```
Window i is played by worker i mod 60 (Amendment RP13-1; 10 before it), 8 lanes per machine, in segments of 50
windows per machine ending at 3000 and 6000 windows, each segment pushed as `shards/mK.*`; every window is played; the
final analysis runs once when all 6000 rows are on `main`. The gate refuses to play unless every lock matches, the
committed `TEST_LOOKS.jsonl` holds the `rp13` look for this candidate's sha256 with the current draw's sha256, and no
final result exists; a worker's shard is refused if it holds another worker's window.

**Time cost `[record: AMENDMENT_RP13_1.md section 3; TEST_LOOKS timestamps]`:** about 25 minutes per window per lane
and 8 lanes per machine, so 6000 windows take about 31 h of play on 10 machines and about 5.2 h on 60, plus about 2 h of setup and week build
(setup 45-60 minutes; the first week build about an hour); RP10's 4000 windows on 10 machines took from 2026-10-29 13:44 UTC
(look logged) to 2026-10-30 22:51 UTC (look 2), interruptions included (`PARTB8_REPORT.md` section 11c lists them).

**Replication outside the registered record:** `realplayer13/play.py`'s `play(windows, slots, lanes, out_path,
order_seed=..., only=...)` is what the gate calls `[record: gate_r13.cmd_shard]`; `realplayer13/pilot13.py` plays
chosen windows of RP9's (development) week against R13's pool and is the documented entry point for pilots
(`cd abr_v2 && python ../realplayer13/pilot13.py --windows step75 --tag r11c_pool [--ml r11c] [--lanes 8]`).
A browser replication is not expected to be numerically identical (real timing); the registered comparison is paired
within window and within machine, which is why the per-window difference, not the absolute level, is the statistic.

## 6. Data source and terms

**Source `[record: pipeline/puffer.py BUCKET, draw*.py, R13_DESIGN.md]`:** the public data release of Puffer
(Stanford University), read as the daily `video_sent_<day>.csv` and `video_acked_<day>.csv` files of the Google
Cloud Storage bucket `https://storage.googleapis.com/puffer-data-release`, for the days named in the draws and
protocols. Puffer's data description page: `https://puffer.stanford.edu/data-description/`. The Fugu comparator is a
port of `https://github.com/StanfordSNR/puffer` at commit `7694567` (`R13_DESIGN.md` section 2). Fugu's TTP was
retrained on Puffer TRAIN days 2022-01-01..14 with Puffer's recipe (`fugu13_train.py`).

**Terms of use `[not verified]`:** the data description page could not be opened in this session (the host is outside
the session's allowed network domains), and no copy of its terms exists in the repository (grep for
`puffer.stanford.edu`, `data-description`, `Creative Commons`, `CC BY` found nothing relevant). A web-search summary
(not a primary-page read, not a quotation) reported that the page says the anonymized data is published alongside the
research paper with new data posted daily, that the essential CSV files are `video_sent_X.csv`, `video_acked_X.csv`
and `client_buffer_X.csv`, and that a Terms of Use on the account sign-up page covers use of the website; the summary
found no data-license statement. `[owner]`: open `https://puffer.stanford.edu/data-description/`, copy the exact terms
and the requested citation into this section with the retrieval date, and confirm with the Puffer team if the terms
do not state whether derived per-window metrics (the committed rows carry window names derived from Puffer's
anonymized session identifiers) may be redistributed; if in doubt, deposit the rows under restricted access
(section 9).

**Citation `[not verified: the USENIX page could not be opened; copied from the paper's reference list, paper_uk
reference 6]`:** Yan F. Y., Ayers H., Zhu C., Fouladi S., Hong J., Zhang K., Levis P., Winstein K. Learning in situ:
a randomized experiment in video streaming. Proc. USENIX NSDI, 2020. `https://www.usenix.org/conference/nsdi20/presentation/yan`.
Other sources named in the record, all `[not verified]` in this session: mahimahi (Netravali et al., USENIX ATC
2015; paper_uk reference 36), ITU-T P.1203 (reference implementation `itu-p1203` 1.11.0), the Chromium project
(the Playwright `chromium-1194` build), dash.js (rule A1, BOLA as the player runs it), the intel-iot-devkit
`sample-videos` repository (SSIM table source; "CC BY 4.0" per `R13_DESIGN.md`).

**Puffer months read by the study (the "burned" list) `[record: draw9.py, draw_rp9.py, draw_rp10.py, draw_s11.py,
draw_r13.json, TEST_LOOKS.jsonl, LEDGER]`:** 2022-01 (TRAIN), 2022-02 (dev6), 2022-03 (PREREG3 dev), 2022-04
(dev5), 2022-06 (PREREG3/4 test), 2022-07 (devcheck), 2022-09 (test5), 2022-11 (confirm6), 2023-01 (test6), 2023-02
(test13), 2023-03 (test7), 2023-05 (confirm9), 2023-08 (RP1), 2023-09 (RP2), 2023-10 (confirm8), 2023-11 (confirm13),
2023-12 (rp13, being played), 2024-01 (test8), 2024-04 (RP10), 2024-06 (test9), 2024-07 (RP9; development data since
R11), 2024-08 (S11, burned unseen). Never read, per `draw_r13.json` minus its three weeks: 2022-05, 2022-08, 2022-10,
2022-12, 2023-04, 2023-06, 2023-07, 2024-02, 2024-03, 2024-05, 2024-09, 2024-10, 2024-11, 2024-12 (14 months; the
R14 draw must come from these and exclude anything the R14 audit reads).

## 7. The integrity chain `[record: gate_r13.py, lock_r13.py, draw_r13.py, LEDGER, TEST_LOOKS, git log]`

1. **Freeze and lock.** The protocol (`PREREG_R13.md`, `R13_DESIGN.md`), the candidate file, every module the gate
   imports (simulator, policies, rules, metrics, statistics, comparators and their checkpoints, the TTP weights, the
   SSIM table, the harness `realplayer13/`, the media digest), the draw script and the gate itself are hashed into
   `R13.lock` by `python pipeline/lock_r13.py write <reason>`, which appends a LEDGER `lock` event with the lock's
   own sha256 and the list of changed files. Commit `c2c8919` "R13.lock written before any R13 week is drawn".
2. **Draw after the lock.** `draw_r13.py` (seed 20261113) reads file metadata only (HTTP HEAD) and writes
   `draw_r13.json` (commit `7477b9e`). No data file is downloaded by the draw.
3. **Log before play.** `gate_r13.py log-sim <week>` / `log-rp` append a `logged` line to `TEST_LOOKS.jsonl` with the
   candidate's sha256, the lock's sha256, the draw's sha256, the week and the window count; the line is committed and
   pushed before anything runs (commits `77b00a9`, `7f08957`, `ece3bff`).
4. **The gate refuses otherwise.** `gate_r13._checks` runs every lock checker (`lock6` .. `lock_r13`), reads the
   COMMITTED `TEST_LOOKS.jsonl` (`git show HEAD:pipeline/TEST_LOOKS.jsonl`), requires a `logged` line of this kind for
   this candidate's sha256 and the current draw's sha256, and refuses if a final result of this kind exists. `sim
   test13` also requires a committed `confirm13` PASS. `shard`/`final` require the `rp13` look.
5. **Play once, score once.** Rows are appended to disk as they finish (resumable after a crash) and are not read
   until the score; the score is computed with the deciding seed and the second seed, written (`look.json` /
   `final.json`), appended to `TEST_LOOKS.jsonl` as a `result` line and committed together with the rows in one
   commit (`8020f56`, `b88888b`; `<RP13: pending>`). One look per sealed week; a stopped look burns its week (S11).
6. **Amendments.** A deviation is written as an amendment before it takes effect; if it touches a locked file, the
   lock is re-written and the LEDGER `lock` event names the changed files (Amendment RP13-1, 2026-11-02 18:42 UTC,
   before any window was played: `gate_r13.py` constants `MACHINES` 10 -> 60 and `PUSH_EVERY` 500 -> 3000;
   `R13.lock` 26778c77... -> f5bef5dc...; LEDGER `amendment` event `R13-amend-1`). The `logged` rp13 line keeps
   `"machines": 10`.
7. **What a reviewer can verify** (section 3.7): the lock matches today; the candidate and draw hashes in the looks
   match the files; the logging commit of each look precedes its result commit; each lock change is explained by an
   amendment; the claim code behaves as specified on synthetic rows.

**Limits of the chain (disclosed):** the record is self-attested: the owner controls the git history, and no
independent timestamp exists for the R13 freeze (the OSF registration proposed for R14 adds one; a Zenodo deposit
dates the package after the fact). The lock protects against unnoticed edits, not against a coordinated rewrite.
The week cache `datasets/puffer/windows6_rp13.npz` was built on the coordinating machine on 2026-10-31 (first,
aborted shard; 0 rows), which is reading the trace data into a file, not into any analysis `[record: file time,
m0/interruptions.log]`. The amendment edited a locked file after the look was logged; its scope (two constants, the
machine assignment) is not an input to any statistic `[record: AMENDMENT_RP13_1.md section 2]`.

## 8. Known limitations

- **RP13 has no result.** `FINAL_REPORT_2026.md`, the paper draft and this file predate it; `<RP13: pending>` marks
  every place. If RP13 fails, the record stays as it is and the failure is reported (PREREG_R13 section 6).
- **The repository is private and unlicensed** (section 1); `abr_v2/pyproject.toml` says "Proprietary (research)".
  A deposit needs a license decision and either a public repository or a direct upload `[owner]`.
- **Data terms unverified** in this session (section 6) `[owner]`.
- **Version pins differ** between `abr_v2/pyproject.toml` (torch 2.2.2, numpy < 2, Python 3.11) and the machines that
  produced the registered results (torch 2.14.1, numpy 2.5.3, Python 3.13.16) `[record; run here]`.
- **Simulator Fugu** receives trace-estimated TCP_INFO, not a TCP stack's (`R13_DESIGN.md` 2d); the browser is the
  only environment with real TCP_INFO. **The browser media** is a decode-light stand-in whose SSIM is read from a
  table measured on other footage (`R13_DESIGN.md` 3). **Comparators run under dash.js rule A1**, the ML under its own
  rule; `FINAL_REPORT_2026.md` section 5 says most of the stall advantage comes from the abandonment rule.
- **One week per test; emulated network; one video's ladder; cloud machines**: not a field deployment
  (`FINAL_REPORT_2026.md` section 5).
- **The ML loses Puffer's SSIM-QoE to Fugu** (secondary metric; -0.293 on confirm13, -0.144 on test13, LEDGER
  result lines) `[record]`.
- **Operational deviations** of RP10 (`PARTB8_REPORT.md` 11c) and RP13 (Amendment RP13-1; the first RP13 launch was
  lost to the account's weekly usage limit with 0 windows) are part of the record.
- **Not everything is in git:** S11's partial rows, the working `rows.jsonl` files, the raw data; RP2's status is
  undocumented in `TEST_LOOKS.jsonl`; PREREG2's row files were not located.
- **This session could not open any external page**; every citation and every statement about Zenodo's and OSF's
  forms below is from the repository or from general knowledge and must be checked on the live sites.

## 9. The Zenodo deposit: instructions for the owner (manual, through the web interface)

No script and no API call is used; everything below is done by hand on `https://zenodo.org`. The field names and
the exact look of the form are from general knowledge of Zenodo and are `[not verified]` in this session: follow the
live form; `pipeline/zenodo.json` holds the prepared values (Zenodo's deposit-metadata layout) to paste from.

**Before the deposit `[owner]`:**
1. Wait for RP13's final analysis and update `FINAL_REPORT_2026.md`, the paper and this file (replace every
   `<RP13: pending>`). Decide what is deposited: the whole repository at a tagged commit (recommended: the sealed rows,
   locks, LEDGER and TEST_LOOKS are inside it) or a subset.
2. Choose the license(s) (code, documents, derived data may differ) and add a `LICENSE` file to the repository;
   `zenodo.json` carries the placeholder `<LICENSE-TO-BE-CONFIRMED>`.
3. Settle the Puffer terms (section 6). If redistribution of the derived rows is not clearly allowed, deposit them as
   a restricted-access part or leave them in the (then public) repository only.
4. Tag the deposited commit (for example `r13-final`), record the tag and commit hash in `LEDGER.jsonl`.
5. Make the repository public, or build an archive locally: `git archive --format=tar.gz -o fc-abr-<tag>.tar.gz <tag>`
   from a clean clone (about 2 GB; the two restore archives and the sealed rows are tracked, so they are included;
   check Zenodo's current per-record size limit on the site before uploading `[not verified]`).

**On zenodo.org:**
6. Log in; "New upload". Upload the archive file (or, once the repository is public, enable it under the GitHub
   integration in your Zenodo account settings and create a GitHub release, which deposits automatically).
7. Resource type: Software. Title, description, keywords, version, language and the related works: paste from
   `pipeline/zenodo.json`. Creators: replace `<Owner>` with the full name, affiliation and ORCID. Add the journal
   article's DOI as a related work ("is supplement to") when it exists, and the OSF registration of R14 when it exists.
8. License: the one chosen in step 2. Access: open (or restricted for the rows if step 3 requires it; Zenodo also
   offers an embargo).
9. Save the draft, read it once more, then Publish. Publishing mints a version DOI and a concept DOI (the latter
   resolves to the latest version); files cannot be changed after publishing, only a new version can be added, so
   publish only after RP13 is in. Write the DOI into `FINAL_REPORT_2026.md`, the paper and `LEDGER.jsonl`.
10. After RP13 or R14 add results, create a new version of the same record (concept DOI unchanged).

## 10. The R14 registration

`pipeline/OSF_REGISTRATION_R14.md` is the OSF "Preregistration" template filled for the next test from
`PREREG_R13.md`'s structure, with placeholders where R14 is not frozen (candidate, pool, exact test list, machines,
seeds, weeks), and the order of operations: freeze and lock, register on OSF, record the OSF URL and timestamp in
`LEDGER.jsonl`, then draw.

## Appendix A. Hashes at HEAD f1c3c35 `[run here: sha256sum]`

| File | sha256 |
|---|---|
| `pipeline/R13.lock` (after Amendment RP13-1) | `f5bef5dce30a81c79ad3860742ee44be4c5c1709e3a3a6e0a2cbc74e8c0c7e5f` |
| `pipeline/S11.lock` | `3ca79263a1e5946163264abbcacbb4e57a2019c017df6c530996b43a58ff7c58` |
| `pipeline/RP10.lock` | `18cbaebe6b803d2103dcfc615ee2b416f1dcdb53e0ff25d26b59268e355fe094` |
| `pipeline/RP9.lock` (after Amendments RP9-1..5) | `d34b32bdaf9a039fa8600217f4b600ac439984eb8f7111e5a4af62420c85147f` |
| `pipeline/PREREG9.lock` | `fb82e43c40ab6d6f8f5118aaea14b0ffdacb890f48cae911f279166f93ab5847` |
| `pipeline/p11_specs/cand_r11c.json` | `12e335a706aa8abc43acd984cded33955889279af8a42e1b901a6625244d8868` |
| `pipeline/p9_specs/final9.json` | `8281ba4bd8f8cccbc7ce1283d8e0f0ba95286b1588c53fcc7c7c751117de1b2c` |
| `pipeline/p13_runs/draw_r13.json` | `2edd5bbb7ecdbe23cded3b1548a53434ca05cfc3bbc56ce8d785cfd994479222` |
| `/opt/pw-browsers/chromium-1194/chrome-linux/chrome` (Chromium 141.0.7390.37) | `85918a9937192b78da8edb51c38a7af4920ac6bd9ba19939ecb0bb724d5a1a95` |
| `realplayer/media/*` digest (as recorded in `RP9.lock` and the archive README) | `80af4d2ae93853e33537fcf1972de8d3459b5c11f50756341b721d832a922b9d` |

## Appendix B. The registered looks in order (`TEST_LOOKS.jsonl`, 40 lines) `[record]`

| UTC (logged -> result) | Registration, kind | Windows | Decision |
|---|---|---|---|
| 2026-10-13 19:07 -> (two results) | PREREG2 (c9_ens67) | Lumos5G | PASS false, both seeds |
| 2026-10-16 22:57 -> 23:34 | PREREG4 dev-confirm (c2) | 1500 | PASS |
| 2026-10-17 10:59 -> 12:21 | PREREG4 test (c2) | 3000 | PASS |
| 2026-10-17 22:01 -> 22:36 | PREREG5 dev-confirm5 (c2r) | 1500 | PASS |
| 2026-10-17 22:54 -> 2026-10-18 00:09 | PREREG5 test5 (c2r) | 3000 | PASS |
| 2026-10-18 21:27 -> 21:54 | PREREG6 confirm6 (h1) | 1500 | PASS |
| 2026-10-18 21:55 -> 22:37 | PREREG6 test6 (h1) | 3000 | PASS |
| 2026-10-19 06:38 -> 07:29 | PREREG7 test7 (h1) | 3000 | PASS (secondary false) |
| 2026-10-19 17:48 -> 2026-10-20 05:30 | RP1 rp1 (h1, real player) | 600 | FAIL |
| 2026-10-22 10:14 -> 10:43 | PREREG8C confirm8 (final8c) | 1500 | FAIL 165/192 |
| 2026-10-22 11:18 -> 12:05 | PREREG8D test8 (final8c) | 3000 | FAIL 133/137 |
| 2026-10-23 21:01 -> 21:27 | PREREG9 confirm9 (final9) | 1500 | PASS 288/288 |
| 2026-10-23 21:27 -> 22:20 | PREREG9 test9 (final9) | 3000 | PASS 288/288 |
| 2026-10-24 19:11 -> 10-26 22:55, 10-28 09:50, 10-28 14:08 | RP9 rp9 (r10b, real player), looks 1-3 | 1000, 2000, 3000 | CONTINUE 36/48, CONTINUE 46/48, FAIL 47/48 |
| 2026-10-29 13:44 -> 10-30 06:49, 10-30 22:51 | RP10 rp10 (r11c, real player), looks 1-2 | 2000, 4000 | CONTINUE 43/48, PASS 48/48 (final) |
| 2026-10-30 23:45 -> none | PREREG_S11 s11 (r11c) | 3000 | abandoned unseen (LEDGER) |
| 2026-10-31 16:43 -> 17:25 | PREREG_R13 confirm13 (r11c) | 1500 | PASS 360/360 |
| 2026-10-31 17:26 -> 18:36 | PREREG_R13 test13 (r11c) | 3000 | PASS 360/360 |
| 2026-10-31 18:37 -> `<RP13: pending>` | PREREG_R13 rp13 (r11c, real browser, 60 workers) | 6000 | `<RP13: pending>` |
