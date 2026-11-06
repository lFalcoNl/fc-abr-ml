# PREREG_R14: the R14 ML candidate against four released comparators in the unmodified dash.js player (real world)

TEMPLATE. `freeze_draw14.sh` fills every placeholder in braces and writes the result to `pipeline/PREREG_R14.md`; that file
is binding from the commit that writes it together with `pipeline/R14.lock`, which comes before the seed is generated,
before the week is drawn and before any test window is played. **`pipeline/PREREG_R14.md` is the one binding
pre-registration of R14**: this template, `PLAN_REALWORLD.md`, `DECISIONS.md`, `LEDGER.jsonl` and the W3/W4 notes are
the development record (DECISIONS 2026-11-03 21:30Z to 2026-11-04 17:20Z; the 17:20Z entry applies the hostile
reviewer panel `pipeline/r14/REVIEW_PANEL_R14.md`); where they differ from it, it wins, and it is
changed only by a written amendment committed before the change takes effect.

## 1. Hypotheses (primary; DECISIONS 22:20Z, all-superiority family of 14:50Z, narrowed to 10 tests 2026-11-05 14:10Z)

For each comparator C in {dash.js ThroughputRule, dash.js BOLA, RobustMPC, Fugu}, the ML candidate is better than C on:
- **H1(C)** composite QoE: Yin et al. linear QoE (bitrate form), higher is better;
- **H2(C)** rebuffer ratio, lower is better;
- **H3(C)** mean VMAF of the played segments, higher is better.

**Registered primary family (AMENDED by DECISIONS 2026-11-05 14:10Z, owner, before any confirmatory data was read):**
10 one-sided superiority tests, no margins, Holm over the 10 at family-wise 0.05:
- H1(C) Yin QoE vs all 4 comparators (dash.js ThroughputRule, dash.js BOLA, RobustMPC, Fugu);
- H2(C) rebuffer ratio vs dash.js ThroughputRule, RobustMPC and Fugu;
- H3(C) mean VMAF vs dash.js ThroughputRule, dash.js BOLA and RobustMPC.

The two cells the ML does not win on development data, **mean VMAF vs Fugu** and **rebuffer ratio vs dash.js BOLA**,
are not in the family: they are reported descriptively with the same estimator (advantage, 95% CI, unadjusted one-sided
p), outside Holm, never part of the claim (`analysis14` `excluded_cells`). The freeze bar of section 7 (z >= 4 on SEL
and CONF, z >= 2.5 in the reserve_fresh browser re-check) applies to the 10. This narrows the 14:50Z family of 12
superiority tests (4 comparators x 3 metrics; DECISIONS 14:50Z withdrew the non-inferiority families of 04:50Z and
14:35Z). **The claim is these 10 tests only** (DECISIONS 17:20Z item 4): the "no comparator significantly better on any
secondary / regime / tail" rule is the ML's pre-freeze acceptance gate, not a registered claim; the full secondary
table is reported, losses included. Each rejected test is also reported on its own (Holm controls the family-wise error
rate at 0.05 over the 10).

**Claim population (DECISIONS 17:20Z item 7):** the 10 tests are about the **enriched 50/50 sample** of section 4 (50%
constrained ("slow") windows; natural share about 5%), not about the natural mix of Puffer sessions. The main results
table and the abstract give, for every primary test, the pooled estimate (the tested one), the slow and normal strata,
and the natural-mix estimate (section 5), each with its 95% CI.

**Smallest effects of interest (interpretive labels only, never a test; DECISIONS 17:20Z item 7):** mean VMAF: 2 VMAF
points (for scale: about 6 VMAF points = 1 just-noticeable difference); rebuffer ratio: reported as stall seconds per
hour of session (advantage x 3600); Yin QoE: reported as % of the comparator's mean. Each primary advantage is labelled
with these; only VMAF has a numeric threshold ("clears / below 2 points").

**Claim wording rules (fixed now; DECISIONS 17:20Z):**
- If all 10 are rejected, the result is stated in this wording and no stronger one (the panel's defensible wording):
  "Within unmodified dash.js 4.7.4 at its default settings, on recorded Puffer throughput replayed with mahimahi and
  enriched to 50% constrained windows (natural share ~5%), a frozen player-aware model-predictive controller with
  learned predictors was significantly better than dash.js's ThroughputRule and BOLA rules and Puffer's released
  RobustMPC and Fugu (through a once-per-segment bridge) on Yin QoE, on rebuffer ratio except against BOLA, and on mean
  VMAF except against Fugu; pre-registered single look, 10 one-sided Holm-corrected tests." It is reported together
  with the two excluded cells (descriptive, outside Holm), the natural-mix effects, which effects clear
  the smallest effect of interest, the fastSwitch-off replicate and the `dashjs_dynamic` arm (section 3).
- If fewer than 10 are rejected, the claim is not made; each rejected test is reported on its own, with the same
  population and setting qualifiers, and the result is called a failure of the registered claim.
- Never "dash.js" alone: always "dash.js's ThroughputRule" / "dash.js's BOLA rule" (the player default is the Dynamic
  rule, run only as the descriptive `dashjs_dynamic` arm). Never "real-world networks": "recorded Puffer throughput
  replayed with mahimahi". Never "beats Puffer": "Puffer's released RobustMPC and Fugu through a once-per-segment
  bridge". Natural-mix and per-stratum estimates are descriptive and never called significant.
- The title follows the ablation rule committed by W3 before the look (DECISIONS 17:20Z item 8); the word "learned"
  or "ML" in the title only as that rule allows.

## 2. Candidate

The frozen ML candidate (files and sha256):

{CANDIDATE_HASHES}

It runs through the dash.js custom ABR rule and the local decision service, the same path as RobustMPC and Fugu
(DECISIONS 21:55Z), built from the same frozen config as the simulator candidate (sim -> decider parity 0 disagreements,
DECISIONS 02:45Z). The candidate has 5 seeds; **window i is played by seed i mod 5** and that play is the `ml` arm of
window i (one seed per window, in the gate and in this analysis; the mean over seeds is never used for a test).

## 3. Comparators, player, buffer and start

| Arm (analysis name) | Code | Pin | How it runs |
|---|---|---|---|
| `dashjs_throughput` | dash.js ThroughputRule (with dash.js's AbandonRequestsRule, as shipped) | dash.js v4.7.4 | native in the player, defaults |
| `dashjs_bola` | dash.js BOLA (with AbandonRequestsRule) | dash.js v4.7.4 | native in the player, defaults |
| `robustmpc` | Puffer RobustMPC, released code | Puffer commit 7694567 | decision service, I/O-only shim, no abandonment |
| `fugu` | Puffer Fugu, released code + released TTP model | Puffer commit 7694567, model bbr-20220115-1 | decision service, I/O-only shim, no abandonment |
| `ml` | the candidate of section 2 | hashes above | decision service, same shim path |
| `dashjs_dynamic` (descriptive, outside Holm) | dash.js's default Dynamic rule (abrDynamic set explicitly) | dash.js v4.7.4 | native in the player, defaults |

- **Descriptive arm `dashjs_dynamic` (DECISIONS 17:20Z item 9):** dash.js 4.7.4's default ABR (the Dynamic rule
  switching between ThroughputRule and BOLA), set explicitly, plays every main window and every replicate window in the same look as a 6th arm
  (`draw14.arm_order6`, order randomized with the others); the ML's advantage over it on the 3 primaries is reported with 95% CIs and unadjusted one-sided p,
  outside the Holm family, never part of the claim.
- **fastSwitch-off replicate (DECISIONS 17:20Z item 3; descriptive, outside Holm):** 500 extra windows, **disjoint from the
  main sample**: the next 250 slow and the next 250 normal windows of the drawn week in hash order after the main
  sample's (`draw14.enrich_select(..., replicate_each=250)`, put in order by `random.Random(f"{seed}:replicate")`; window
  ids N..N+499), played by all 5 arms + `dashjs_dynamic` with `fastSwitchEnabled=false` (frozen ML unchanged) in the same
  look, as segment "r" (replicate position p on machine (p // 5) % 50, 10 per machine); fewer than 250 left in a stratum
  = all that are left, reported; the 12 advantages are reported with 95%
  CIs, per stratum too, whatever they show (`analysis14 --fastswitch-off`). Per arm, the stall seconds inside
  replacement bursts (stalls overlapping a fastSwitch re-download of a buffered index) are reported from the main run.
- **Puffer bridge (disclosed):** RobustMPC and Fugu run inside dash.js 4.7.4 through a once-per-new-segment bridge with
  no re-download feedback and no abandonment; only the ML planner models fastSwitch. The Puffer arms receive the r14
  SSIM table (`pipeline/r14/media/ssim_table.json`), checked before the freeze.

- **Player:** dash.js v4.7.4, unmodified (vendored with an upstream-diff test), in Google Chrome for Testing
  141.0.7390.37 linux64 (DECISIONS 23:05Z); one player and one browser for every arm.
- **Buffer:** dash.js v4.7.4 defaults for every arm, unchanged: stableBufferTime 12 s, bufferTimeAtTopQuality 30 s
  (bufferTimeAtTopQualityLongForm 60 s does not apply to the 150-s clip) (DECISIONS 22:45Z). fastSwitchEnabled stays at
  its default (true) for every arm (DECISIONS 02:45Z).
- **Start rule (DECISIONS 17:20Z item 1; replaces 02:45Z and withdraws the 03:03Z "ML chooses its own chunk-0 rung"):**
  every arm, including `ml`, `robustmpc`, `fugu` and `dashjs_dynamic`, requests its first segment at dash.js 4.7.4's
  default initial rung (rung 2 of 0..7 on this ladder, from dash.js's initial bitrate default); no per-arm initialBitrate
  override exists. The first-segment rung of every session is checked (any session whose segment 0 is not rung 2 fails
  the harness self-check and is reported). Playback starts once 1 segment is buffered (dash.js behaviour, measured), for
  every arm. No arm is given a warm-up or prior throughput estimate. Registered sensitivity: the 10 primary tests on segments
  1..49 only (segment 0 left out of VMAF and the Yin bitrate terms), descriptive.
- **Pinned files** (vendored comparator code, upstream-diff test, every tracked file of `realdash14/`,
  `realplayer13/harness.py`, decision services, metrics code; sha256):

{PINNED_HASHES}

- **Metric code commits:** `score_session` = the commit of `pipeline/r14/metrics/score_session.py`, `p1203` = the commit
  of the vendored ITU-T P.1203 reference implementation (`third_party/itu_p1203`, itu-p1203 1.11.0, sha256-pinned);
  the freeze checks that the pinned working-tree files equal those commits:

{COMMITS}

## 4. Media, session, network and environment

- **Media:** Tears of Steel excerpt (Blender Foundation, CC-BY), 150 s, Apple HLS ladder 145-6000 kb/s, 8 rungs
  (416x174 .. 1920x800), 2-s segments, H.264; exact bytes on branch `r14-media` commit {MEDIA_COMMIT}, fetched with
  `fetch_media.sh` (sha256 of every segment checked against `pipeline/r14/media/vmaf_table.json`, sha256
  {VMAF_TABLE_SHA256}).
- **Session horizon K = 50 (DECISIONS 02:45Z):** every arm plays segment indices 0..49 = 100 s of media. The MPD keeps
  76 segments so no arm sees end-of-stream; the browser session ends when `currentTime >= 100 s` (a session that does not
  get there within the harness timeout is a failure, section 7); the scorer counts only indices < 50 and uses
  media_s = min(currentTime, 100 s).
- **Network:** Puffer real-user throughput recordings of the drawn week (section 6), PREREG4's trace rule
  (`puffer6`), windows in hash order, replayed with mahimahi. **Enriched sample (DECISIONS 02:35Z):** each eligible
  window is classified from its trace alone (no playback) by the rule fixed on burned data (`draw14.SLOW_RULE`):
  **slow** iff, on the first 100 s of its per-second capacity series, the minimum 8-s moving mean is < 1500 kb/s or
  the median is < 6000 kb/s; otherwise **normal** (burned rp9 week: 4.7% slow, 95% CI about 3.9-5.4%; hash-order
  quarters 3.7-5.6%). The sample is the first {N}/2 slow and the first {N}/2 normal windows in hash order
  (`draw14.enrich_select`), put in analysis order by `random.Random(f"{seed}:enrich")` (seed = SEED); window i is position i in that
  order. **Fallback:** if the week has fewer than {N}/2 slow windows, all S slow windows and the first S normal ones
  are taken (N_eff = 2S, reported as a deviation); **minimum:** if S < 500 the week is replaced by the next complete
  month in the draw order (trace features only, before any play). The natural slow share of the week (share of slow
  windows in the hash-order prefix scanned) is recorded with the selection.
- **Paired design:** every window (slow or normal) is played by all 5 arms; the arms of window i play in the order
  `draw14.arm_order(SEED, i)`.
- **Environment (binding; `freeze14.json` "environment", checked by `freeze14.py`):**

{ENVIRONMENT}

  Every machine is built by `pipeline/realdash14/runner_setup.sh` with these versions and passes its 1-window self-check
  of all 5 arms before its first test window. The analysis runs with the python / numpy listed here.
- **Lanes:** each machine plays `lanes` browser sessions in parallel (the number above, the same on every machine). A
  lane plays one (window, arm) session at a time; the order of a window's 5 arms is randomized per window
  (`arm_order`), so CPU and network-emulation contention between lanes falls on every arm alike.

## 5. Metrics (sources and versions) and analysis

Per window and arm, from dash.js's public playback events (`pipeline/r14/metrics/score_session.py`, its `"primary"`
dict), on segment indices 0..49:

| Metric | Source | Definition here |
|---|---|---|
| `yin_qoe_bitrate` (H1) | Yin, Jindal, Sekar, Sinopoli, ACM SIGCOMM 2015, Sec. 3, Eq. (1)-(5), "Balanced" weights | (sum q(R_k) - 1 * sum abs(q(R_k+1) - q(R_k)) - 3000 * rebuffer_s - 3000 * startup_s) / n, q = the **nominal ladder rate** in kb/s of the rung on screen (DECISIONS 17:20Z item 6), weighted by the copy-on-screen rule below |
| `rebuffer_ratio` (H2) | CTA-2066 (CTA/WAVE Streaming QoE Events, Properties and Metrics) | stall time / (stall time + played media time), played media time = min(currentTime, 100 s) |
| `vmaf_mean` (H3) | Netflix libvmaf, model vmaf_v0.6.1, per segment and rung against the source (`vmaf_table.json`) | mean over the played segments with index < 50 of the per-segment VMAF, each segment's VMAF being the time-weighted mean over the copies actually on screen (copy-on-screen rule below) |

- **Copy-on-screen scoring rule (primary; DECISIONS 17:20Z item 2):** the playhead is rebuilt from `first_frame` and
  the `waiting` / `playing` events (it matches `session_end`'s media time to about 1 ms). For each index k < 50 this
  gives the wall-clock interval during which media [2k, 2k+2) s was on screen. Each downloaded copy of index k (the
  first download and every fastSwitch re-download) is credited with the part of that interval after its download
  completed and before a later copy of k completed; the segment's VMAF, its Yin bitrate q and its P.1203 input are the
  time-weighted mean over its copies. The same rule is used by the browser scorer and by sim15. **Registered
  sensitivities** that bracket it: *last-download* (each index once, at the rung of its last download, whenever it
  arrived: the pre-17:20Z rule) and *strict in-time* (each index at the rung of the latest copy completed before its
  playback started). The 10 primary tests are re-run under each, descriptive. Burned rows are re-scored under the rule and the
  change per arm is reported.

- **Stall (CTA-2066):** a stall starts with a `waiting` event after the first frame has been rendered and ends at the
  next `playing` event; stall time is the sum of these intervals within the session. The wait before the first frame is
  startup time (CTA-2066), never a stall. A stall still open when the session ends is counted up to the session end.

**Primary population:** the 10 primary tests run on the enriched 50/50 sample as played (unweighted window means); this is
the claim population (section 1).
**Natural mix (secondary, descriptive):** every primary and secondary ML advantage reweighted to the week's natural
slow share (window weight = natural share / sample share of its stratum), with 95% CIs from the same resamples
(`analysis14 --natural-slow-share`).

**Secondary (reported for every arm with 95% CIs; not part of the claim):** ITU-T P.1203 MOS (vendored reference
implementation, mode 0, O46), stall count, stall time, startup time (CTA-2066), delivered bitrate, quality switches
(count, magnitude), Yin QoE with VMAF as the quality term, worst stall, worst-segment VMAF, VMAF p5, worst segment
bitrate, worst switch step, re-downloaded bytes (fastSwitch, `redownload_bytes`), total downloaded bytes
(`total_bytes`, descriptive since DECISIONS 2026-11-06 02:01Z), SSIM dB mean (`ssim_db_mean`, Puffer's SSIM dB of
`pipeline/r14/media/ssim_table.json`), mean |dSSIM dB| between consecutive played segments (`ssim_db_abs_change`, descriptive since DECISIONS 2026-11-05 18:12Z) and
its switching part (`ssim_db_switch_part`, section 7), and Puffer's own objective (`puffer_objective`:
(sum SSIM dB - 1 * sum |dSSIM dB| - 20 * stall_s) / n, coefficients SSIM_DIFF_COEFF = 1 and REBUFFER_LENGTH_COEFF = 20
as released, StanfordSNR/puffer@7694567 `src/abr/puffer.hh:22-23` and `src/abr/mpc.hh:21-22`; startup is not in
Puffer's per-chunk objective) (DECISIONS 17:20Z items 5, 6); tails across windows: p90 / p99 / max of stall time and of
startup time; per network regime (rule of `pipeline/r14/w3/mining/mine_rp13.py`): ML advantage on every metric with 95%
CIs. **Secondary, regime and tail rule (DECISIONS 02:45Z, 02:50Z):** one family of cells (every secondary metric x
comparator pooled, every regime x metric x comparator, and the p90/p99 stall-time and startup tails x comparator), each
with the one-sided p that the comparator is better, from the normal approximation with the paired cluster-bootstrap SD
of the advantage (tails: of comparator_q - ML_q); Holm across the whole family at family-wise 0.05. "ML not worse"
holds where no cell is rejected; the uncorrected cells at 0.05 and the percentile-count p-values are reported too.
These are the ML's pre-freeze acceptance-gate rules (DECISIONS 17:20Z item 4); in the final look they are reported,
not part of the claim, losses included.

**Yin-weight sensitivity (registered, descriptive; DECISIONS 17:20Z item 6):** the 4 Yin tests re-run with Yin et al.'s
Sec. 7 weight presets: Balanced (lambda 1, mu = mu_s = 3000; the primary), Avoid Instability (lambda 3, mu = mu_s =
3000), **Avoid Rebuffering (lambda 1, mu = mu_s = 6000)**, and the delivered-bytes q (pre-17:20Z form); advantage, 95% CI
and unadjusted one-sided p per comparator, outside the Holm family, reported whatever they show.

**Analysis:** `pipeline/r14/w4/analysis14.py` (sha256 {ANALYSIS_SHA256}), run once on all played windows:
- per-window advantage, positive = ML better (rebuffer ratio: comparator minus ML);
- statistic: mean advantage; recording-clustered paired bootstrap (recordings resampled with replacement),
  B = 10000, seed 14050; p = (1 + #{bootstrap means <= 0}) / (B + 1);
- Holm step-down over the 10 primary tests, family-wise alpha 0.05, one-sided (DECISIONS 2026-11-05 14:10Z); the 2
  excluded cells (mean VMAF vs Fugu, rebuffer ratio vs dash.js BOLA) with the same estimator, unadjusted, outside Holm;
- secondary: means and differences with two-sided 95% percentile CIs from the same resamples (tails: 2000);
  a secondary metric missing for every window and arm stops the analysis (scorer fault), except P.1203 if and only if an
  amendment written before the look says it cannot be computed;
- worst-case sensitivity (descriptive): the 10 primary tests again with each comparator's best replicate where a window was
  replayed (section 7) and the ML's worst seed where more than one seed was played;
- **run integrity (DECISIONS 17:20Z item 10):** the analysis runs with `--freeze-seed-file
  pipeline/r14/w4/freeze/seed14.json` and refuses any input other than exactly windows 0..{N}-1; a window may lack an
  arm only if that session is recorded as failed after 3 attempts with its cause (section 7, `failed_sessions`); any
  other gap means the run is incomplete, and an incomplete run is void (reported as void, never analysed in part);
  `--allow-incomplete` is refused in this mode; windows dropped by the 3-attempt rule are reported with arm and cause,
  and more than 2% of the {N} windows dropped is reported as a deviation;
- main table (section 1): pooled, per-stratum and natural-mix estimates (`--natural-slow-share` = the draw record's
  natural slow share; required in the final look) with the smallest-effect-of-interest labels;
- the same code judged the ML's development gate (DECISIONS 22:35Z, 02:45Z).

## 6. Sample size, power and data

- **N = {N} windows** ({N}/2 slow, {N}/2 normal). **N rule (DECISIONS 2026-11-05 14:09Z; owner deadline: R14 done by
  00:05Z on 2026-11-06): N = min(3000, P, T).** P = the smallest multiple of 500 up to 3000 at which
  `pipeline/r14/w4/power14.py` (**joint criterion**, DECISIONS 02:45Z; **50/50 slow/normal mix**, stratified
  resampling, `--mix slow=0.5,normal=0.5`; grid `--step 500 --cap 3000`) gives a simulated probability that ALL 10
  primary tests are rejected after Holm of **>= 0.99** that stays >= 0.99 at every larger grid N up to 3000 (DECISIONS
  15:00Z rule 1 target; the 14:10Z cap of 3000 replaces the 12000 cap); if no grid N reaches 0.99, P is ignored. T = the
  largest multiple of 500 that fits the measured worker throughput times the time remaining before the run deadline
  2026-11-05 23:30Z (`freeze14.json` "time_cap": windows per hour over the whole fleet, the time of the measurement,
  windows reserved for the same deadline such as the replicate block; `freeze14.py check` recomputes T and refuses
  any other value). The achieved joint power over the 10 at N is recorded in the power summary below and in
  `freeze/seed14.json`, and reported with the result; **there is no refusal on achieved power** (a result below the 0.99
  target is reported as such). `freeze14.py` refuses N other than min(3000, P, T), N not a multiple of 500, and N > 3000.
  **Power source:** scored browser rows only (stage B + the reserve_fresh
  browser re-check, section 7), with each test's mean advantage multiplied by the RP13-style browser shrinkage (effect
  scale < 1). `freeze14.py` refuses simulator power rows at any effect scale and refuses an effect scale >= 1 (or none)
  for any source (DECISIONS 17:20Z item 5). The family is not narrowed after any result. ML row = seed i mod 5. Power
  result: {POWER_SUMMARY}
- **Week:** {WEEK}. Draw rule (`pipeline/r14/w4/draw14.py`): every month of 2022-2024 except those read, reserved,
  drawn or burned by any earlier study here (a test checks that this list contains every week of every `draw*.json`
  and of `pipeline/TEST_LOOKS.jsonl`):

{EXCLUDED_MONTHS}

  The remaining (never-read) months are shuffled with `random.Random(SEED)`; the week is days 1-7 of the first month
  in that order whose days 1-7 all have non-empty `video_sent` and `video_acked` files (file metadata only, HTTP HEAD).
- **SEED:** {SEED}

  Seed source: `freeze14.json` "seed_source", fixed before the freeze and named above: **"drand"** (DECISIONS 17:20Z
  item 10, preferred) or **"os"** (the fallback while the drand beacon API is unreachable from the coordinator:
  `secrets.randbits(31)`, generated after the prereg commit, committed and pushed before the draw).
  drand procedure (DECISIONS 17:20Z item 10): `freeze14.json` names, before the freeze, a League of Entropy drand chain and a
  round whose publication time lies after the moment of the freeze check (`freeze14.py check` refuses a past round);
  nothing is fetched before the prereg commit. After that commit `freeze_draw14.sh` waits for the round, fetches its
  beacon from `https://api.drand.sh/<chain_hash>/public/<round>` (or a mirror), and `freeze14.py seed` refuses a beacon
  of another round, one whose randomness is not sha256(signature), or a round published before the prereg commit. The
  beacon (round, randomness, BLS signature) is committed with the seed; anyone can verify the signature against the
  chain's public key. A public deposit of this file before the seed (Zenodo / OpenTimestamps) needs the owner and is
  asked for separately.

## 7. Path to the look, stage B, confirm set and execution

**The path, in this order (DECISIONS 15:00Z, 17:20Z item 5; replaces the 02:45Z description):**
1. **SEL** (simulator, sim15, copy-on-screen scorer, start rule of section 3): the candidate is picked by the best minimum
   one-sided z across the 10 primary tests (calibrated comparators, plateau preference); every one of the 10 must have
   z >= 4 (DECISIONS 2026-11-05 14:10Z: the bar applies to the 10; the 2 excluded cells are reported).
   Selection uses SEL only; the ablation table (DECISIONS 17:20Z item 8) is computed on SEL only.
2. **CONF** (simulator, the confirm set, scored exactly once on the picked candidate only): every one of the 10 must have
   z >= 4. **If CONF fails, the study stops and the result is reported; there is no re-pick** (DECISIONS 17:20Z item 5,
   settling the conflict between the 14:50Z brief and DECISIONS 15:00Z rule 2 in favour of stopping).
3. **reserve_fresh browser check:** a fresh 150 slow + 150 normal browser re-check on never-used reserve windows of the
   dev week, in this harness; every one of the 10 point estimates must favour the ML with z >= 2.5. A failure stops and is
   reported; no re-pick.
4. **Dev-week holdout look:** the gate (section 5) on the dev holdout must hold (holdout hygiene: windows whose recording
   was read in any dev round are dropped and refilled, the list hash committed before the first holdout look). A failure stops
   and is reported; no re-pick.
5. **Stage B:** a browser pilot of the same candidate on 300-500 dev-holdout windows in this harness; passes only if all
   10 point estimates favour the ML and the gate holds. Its rows (with the reserve_fresh rows) are the power source of
   section 6. A failure stops and is reported; no re-pick.
6. **Freeze** (`freeze_draw14.sh`): prereg + lock, then the drand seed, then the draw (section 6).
7. **Final look:** every window of the drawn sample by all 5 arms + `dashjs_dynamic`, plus the fastSwitch-off
   replicate (section 3); analysed once (section 5).

**"The gate holds"** (steps 4 and 5; audit R3 A1, DECISIONS 2026-11-05 14:34Z) means `gate_holds` of
`analysis14.gate()`: `primary_all_rejected` (all 10 registered primaries Holm-rejected) AND `secondary_ok` (no comparator
significantly better after Holm on the secondary / regime x metric / p90-p99 tail family of section 5). The 2 excluded
cells (fugu:vmaf_mean, dashjs_bola:rebuffer_ratio) are skipped in every scan of the gate and reported descriptively only.
So are the secondary / regime / tail cells that measure the same dimension as those two (`EXCLUDED_SECONDARY`, DECISIONS
2026-11-05 14:54Z, fixed before any confirmatory data): vs fugu vmaf_p5, worst_segment_vmaf, delivered_bitrate_kbps,
worst_segment_bitrate_kbps, ssim_db_mean, p1203_o46, yin_qoe_vmaf (picture-quality level); vs dashjs_bola stall_count,
stall_duration_s, worst_stall_s and the stall_duration_s p90/p99 tails (stalling). The gate's smoothness cell
(DECISIONS 2026-11-05 18:12Z, owner, "smoothness in the gate = real switching"; decided before any confirmatory data,
disclosed) is `ssim_db_switch_part` (lower better) against every comparator: per session, the mean |dSSIM dB| between
consecutive played segments minus the same-rung content variation, i.e. (1/(n-1)) times the sum of |dSSIM dB| over the
consecutive played pairs whose rung differs (`score_session.ssim_db_split`, the split of W3 Stage 0, claude/r14-w3
138f64b5; switch part + rung-mix part = `ssim_db_abs_change` exactly). switch_count and switch_magnitude_rungs stay gate
cells. `ssim_db_abs_change` (mostly which rungs are played: the ML - Fugu gap on SEL is entirely its rung-mix part) is
reported against every comparator but is outside the gate (`DESCRIPTIVE_SECONDARY`).

**Data use (DECISIONS 2026-11-06 02:01Z, owner, "picture quality over data use"; decided on development data only,
before any confirmatory data, disclosed; reverses the 01:08Z choice to price total data):** `total_bytes` against every
comparator is reported descriptively (pooled and per regime) and is outside the gate in every scan
(`DESCRIPTIVE_SECONDARY`, listed in `excluded_cells_descriptive`); it is the cost of playing higher quality.
`redownload_bytes` (avoidable waste) stays a gate cell against every comparator. All other gate cells are unchanged.

None of the rows of steps 1-5 is test data. The dev week (DECISIONS 02:40Z): 2024-05-01..07, drawn by
`draw_devweek14.py` (seed committed first, LEDGER, added to the excluded months; commits d65d623, 7629790), holds the
dev holdout, the confirm set, the reserve and the stage-B windows as disjoint sets, each read only under its rule, with
the same 50/50 composition and slow rule as the test. The test week is drawn later from the months that remain
never-read.

- **Machines:** 50 (coordinator + 49 runners). Window i (list position i of `freeze/list14.json`) is played by machine
  (i // 5) % 50; a machine's own positions (N/50 of them), in list order, form ceil(N/3000) segments of 60 (segment s =
  own positions [60 s, 60 s + 60); the last one shorter when N is not a multiple of 3000); then segment "r" (its 10 replicate windows). Arm orders: `freeze/windows/mKK.json`. During the run each machine pushes **only metric-free rows** (window, arm, attempt, completion
  flag, sha256 of the event log) after each segment (`pipeline/r14/w4/freeze/windows/mNN.json`); the event logs are
  pushed and scored only when every window is complete. Every window is played; no early stopping; no interim look.
- **Run integrity (DECISIONS 17:20Z item 10):** the media are fetched by the pinned `r14-media` commit and every segment
  is checked against `vmaf_table.json`'s sha256 before the first window; every session asserts
  `net.ipv4.tcp_congestion_control = bbr` (a session without it fails); mahimahi is built from the pinned commit only
  (no apt fallback). **An incomplete run is void:** if any (window, arm) session has neither a completed row nor a
  recorded 3-attempt failure, the run is not analysed and is reported as void; `analysis14.py` refuses any N other than
  the frozen N.
- **Failures and retries:** a session (window, arm) fails if the browser or decision service crashes, the harness
  self-check of the machine fails, mahimahi does not start, the first-segment rung is not rung 2, bbr is not active, or
  `currentTime` does not reach 100 s within the harness timeout. A failed session is retried up to 2 more times, at
  once, on the same machine, same window and same arm; the first attempt that completes is the session's result (never
  the best of several); every failed attempt is logged with its cause and reported per arm. A window whose session still
  fails after 3 attempts is recorded in `failed_sessions` and dropped for all 5 arms (section 5). A completed session is
  never re-run, whatever its metrics.
- **Machine replacement:** a machine that dies or fails its self-check is replaced by a fresh runner built by the same
  `runner_setup.sh` with the environment of section 4 and a passing self-check; the replacement takes the same window
  list, keeps every row the old machine pushed, and plays only the windows with no pushed row. Replacements are logged
  (machine, time, windows affected).
- The analysis runs once, when all windows are pushed; no row is inspected before it (the harness checks completeness
  only: counts, not metrics).

## 8. Limitations (disclosed with the result)

Copied verbatim from the hostile reviewer panel's disclose-only list (`pipeline/r14/REVIEW_PANEL_R14.md`, DECISIONS
17:20Z: "Disclose-only items are copied verbatim into the paper's limitations"):

- All 13 earlier registrations and 22 result events from TEST_LOOKS, with a robustness line at 0.05/14.
- The tuning budget: 42 SEL variants, the rounds, and 89% of SEL/CONF slow windows coming from train6 (in-sample for the nets).
- One film, whose per-segment VMAF the planner reads.
- Fugu runs its released 2022 model, not retrained in situ.
- The switch from dash.js 5.2.1 to 4.7.4 (commit 71a9f839).
- Emulation, not real-world networks: fixed RTT, capacity rebuilt from Puffer chunks, windows of at least 240 s.
- The "parity" result is a determinism check on 4 windows.

Also disclosed (panel item 3 disclosure, verbatim): "RobustMPC and Fugu run inside dash.js 4.7.4 through a
once-per-new-segment bridge with no re-download feedback and no abandonment; only the ML planner models fastSwitch.
Without replacement, RobustMPC's slow-window rebuffer (0.0056) is level with the ML's (0.0047)."

And (DECISIONS 16:00Z, 17:20Z):
- The comparators are the generic, released, default-configured algorithms (dash.js 4.7.4 ThroughputRule and BOLA with
  dash.js defaults; Puffer RobustMPC and Fugu at pin 7694567 with the released Fugu model), not tuned to these traces,
  video or player; only the ML was tuned (development data, number of design rounds and burned weeks disclosed).
- Puffer's RobustMPC and Fugu were designed for Puffer's 15-s buffer cap (WebSocketClient::MAX_BUFFER_S) and receive the
  real dash.js buffer level (up to 30 s); how their released code handles levels above 15 s (clamp) is as released.
- The claim population is the enriched 50/50 sample; the natural-mix estimates are descriptive.
- One ladder, 100-s sessions, one browser; the result speaks to this setting, not to every network, content or player.

## 9. Rules

Nothing is re-run, re-chosen or re-tuned after the look; the claim is not changed after any result; the result is
reported whatever it shows, with every earlier result (RP10 pass, RP13 fail). The files in `pipeline/R14.lock` are not
edited (`python pipeline/r14/w4/freeze14.py verify-lock`), nor those of the earlier locks. Any deviation is an
amendment written before it takes effect.
