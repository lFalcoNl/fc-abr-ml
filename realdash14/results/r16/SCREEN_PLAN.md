# R16 browser candidate screen: plan (written before any run)

**Purpose.** Screen R16 candidates directly in the browser (sim twin failed its held-out check). Burned data only, observe-only (non-blind). Nothing here touches reserve_fresh, holdout500, stageB500 or CONF rows.

## Arms (same windows, same run, paired)
ML configs (W3 branch claude/r16-browser-kit d8a4cde7; base B = `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, frozen tree b92fedba unchanged): `r15`=B (fresh control), `c1a`=B_bm0.3, `c1b`=B_bm0.6 (dropped first if capacity is short), `c2a`=B_bro0.0188, `c4`=B_rfB4_m0.2. Comparators ThroughputRule and BOLA play once per window (in the r15 run). 7 arms per window.
Verification: base `fcabr.frozen.verify(B)==[]` and each variant's identity hash (`variants/named.py tree_sha256`) logged per arm in `extra.meta.candidate` (config, tree_sha256, frozen_verified). The report refuses a run whose logs lack it.

## Windows
Universe: rp13 + rp9 windows6 (burned). Slow rule = W4 `draw14.is_slow` (m8 < 1500 kbps or median < 6000 kbps). **Only 419 slow windows exist in the burned weeks; 243 after excluding reserve_fresh recordings; calib300 already holds 200 of them.** So strict-slow windows outside calib300: **43** (29 with a recording also absent from calib300). The target >=150 is not reachable with the strict slow rule.
Proposed PRIMARY set (`realdash14/lists/screen_primary_{rp13,rp9}.json`, classes in `screen_primary_meta.json`): windows of rp13/rp9 that are slow or **near-slow** (m8 < 2250 or median < 9000, i.e. within 1.5x of the slow thresholds), NOT in calib300, recording NOT in calib300, reserve_fresh recordings excluded: **232 windows (rp13 160, rp9 72; 29 strict slow + 203 near-slow; 188 recordings)**. Near-slow windows are a relaxation of the registered stratum and are reported separately from the 29 strict-slow ones.
**CONF overlap:** I cannot compute the 67-window CONF overlap (CONF windows are protected, I do not read them). Please send the overlapping window names/recordings or intersect with `screen_primary_meta.json` (name, recording per window); I drop them before the run (expected primary n ~ 232 - overlap).
SECONDARY (only with spare capacity, reported separately): calib300's 200 slow windows (`screen200_{rp13,rp9}.json`). The "half B" subset needs W3's split (not known to me): send the id list or I report both halves by id parity if you prefer.

## Noise floor (R15 control)
The R15 control is replayed on the same windows in the same run. Earlier R15 browser runs on the same windows exist only for the calib300 windows (calib300 R15 run, tree hash not logged there); so the noise floor (run-to-run spread, R15 vs R15) is measured on the SECONDARY set when it is played, and for the primary set only against the r15 arm's own paired bootstrap. If the secondary is not played the floor cannot be stated for the primary windows.

## Reported per candidate
ML-Thr and ML-BOLA rebuffer (slow, recording-clustered paired bootstrap B=4000, 95% CI, z), candidate-minus-R15 (rebuffer, VMAF), VMAF, browser rho (browser/sim rebuffer, needs W3's sim twin rows for those windows). Strict-slow and near-slow reported separately. Rows per arm, missing windows (3-attempt failure rule NOT applied: burned, missing windows are listed).

## Cost (estimate)
Per arm-session ~32 worker-seconds (4 lanes, measured: 161 s per window per 5-arm machine); near-slow sessions end ~120-130 s, strict slow up to ~190 s. Primary 232 windows x 7 arms = 1624 sessions = **~870 worker-minutes** (~20 min on 45 workers; 6 arms without c1b: ~750). Secondary 200 x 7 = 1400 sessions = ~750 worker-minutes. Known risk: Fugu is not in this screen (the 1100 s stall does not affect it).

## Job lines (final names after the kit commit)
`SCREEN_LIST=screen_primary SCREEN_CFGS="r15=B c1a=B_bm0.3 c1b=B_bm0.6 c2a=B_bro0.0188 c4=B_rfB4_m0.2" sh pipeline/realdash14/screen_run.sh K N` on N workers, K=0..N-1, each pushing claude/r14-w1-screen-K. Report: `python realdash14/screen_report.py --workers N --labels r15,c1a,c1b,c2a,c4 --list screen_primary --out DIR`.

## Update (coordinator decisions 14:33Z, W3 overlap file claude/r14-w3 cae3c248)
- PRIMARY after dropping the 14 windows on CONF recordings: **218 windows (rp13 149, rp9 69): 24 strict slow + 194 near-slow, 176 recordings**; reported strict-slow, near-slow and pooled.
- SECONDARY = calib300's 200 slow windows (`screen200_*`), played too, reported separately: half B (W3 `calib300_split.json`, sha e223cef5; 99 of its 150 ids are among the 200 slow, `calib300_halfB_slow_ids.json`) is the less contaminated subset; it also gives the R15-vs-R15 noise floor.
- Total arm-sessions: (218 + 200) x 7 = 2926 = ~1560 worker-minutes (~35 min on 45 workers).

## Analysis registration (DECISIONS 2026-11-06 14:40Z, main 55a781c9) and how the tools implement it
- Primary metric: rebuffer ratio, candidate - R15, paired per window, recording-clustered bootstrap, B = 4000, **seed 16**, pooled over all primary windows; strict-slow and near-slow groups reported separately (`--groups realdash14/lists/screen_primary_groups.json`). **Complete cases per (candidate, comparator) pair; rows and missing windows per arm are reported** (`missing_per_arm` in screen.json).
- PASS only if (a) pooled primary candidate-R15 rebuffer 95% CI entirely < 0, (b) VMAF loss vs R15 (pooled primary) <= 0.1, (c) primary ML-Thr rebuffer advantage not worse than R15's, (d) secondary (calib300 half B) candidate-R15 point estimate not positive. Winner = largest pooled primary gain (biased upward, development evidence only). `realdash14/screen_verdict.py PRIMARY/screen.json SECONDARY/screen.json` applies exactly this.
- Classification inputs are committed per window: `screen_primary_meta.json` has m8_kbps, median_kbps, strict_slow, near_slow_1.5x (rules in its header). Recording exclusion: the 14 windows on CONF recordings are dropped (W3 cae3c248); W3's union of all CONF-type lists (1,496 recordings, 48e223fd) is checked against the 218 (0 shared per R16-V).
- Noise floor: `--earlier-r15 /tmp/.../calib_final/browser.scored.jsonl` gives new-R15 minus old-R15 (calib300 run) on the secondary windows (tree hash of the old run unrecorded).
- Job lines: primary `SCREEN_LIST=screen_primary sh pipeline/realdash14/screen_run.sh K N` (branch claude/r14-w1-screen-K); secondary `SCREEN_LIST=screen200 SCREEN_BR=screen2 sh pipeline/realdash14/screen_run.sh K N` (branch claude/r14-w1-screen2-K). Reports: `python realdash14/screen_report.py --workers N --labels r15,c1a,c1b,c2a,c4 --list screen_primary --groups realdash14/lists/screen_primary_groups.json --out DIR` (secondary: `--prefix screen2 --list screen200 --groups realdash14/lists/screen200_groups.json --earlier-r15 browser.scored.jsonl`).

## Audit implementation (DECISIONS 17:50Z, items A1-A9): tools
- `screen_report.py --set primary|secondary --out DIR [--identity-table T.json | --allow-unregistered-identity] [--earlier-r15 F]`: fetches every branch separately (rc recorded), single source per window (screen-K, else screenR-K, never mixed), HARNESS/ARM/UNCLASSIFIED classification, re-play list, row_sha256, identity + frozen_verified + first_rung check, A6 diagnostic (cpu_busy is not logged), provenance.json (tips, report commit, command, input hashes). Writes windows.json.
- `screen_verdict.py PRIMARY_DIR [SECONDARY_DIR] [--desc c4] [--sim sim.json] [--earlier-r15 F] --out F`: refuses unless verdict_input OK and 610/200 windows (half-B 99); ARM failures imputed (worst rebuffer/VMAF of the window over the 7 arms); rules (a)-(d) + ARM-failure count; DESC = {c1b} + override (default c4 until cleared); advancement (strict-slow ML-Thr < 0, required N <= 1200 from the upper-80% bound of ML-Thr); sensitivities (complete-case, excluding reassigned slices -> fragile flag, play-position terciles, rp_218 vs w4dev_392 with heterogeneity); rho descriptive with CI (`sim_prepare.py` builds the sim file from W3's twin branches).
- Tests: `realdash14/tests/test_screen_verdict.py` (synthetic only). No real screen outcome has been read by W1.
