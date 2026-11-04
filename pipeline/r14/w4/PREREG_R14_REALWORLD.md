# PREREG_R14: the R14 ML candidate against four released comparators in the unmodified dash.js player (real world)

TEMPLATE. `freeze_draw14.sh` fills every placeholder in braces and writes the result to `pipeline/PREREG_R14.md`; that file
is binding from the commit that writes it together with `pipeline/R14.lock`, which comes before the seed is generated,
before the week is drawn and before any test window is played. **`pipeline/PREREG_R14.md` is the one binding
pre-registration of R14**: this template, `PLAN_REALWORLD.md`, `DECISIONS.md`, `LEDGER.jsonl` and the W3/W4 notes are
the development record (DECISIONS 2026-11-03 21:30Z to 2026-11-04 02:45Z); where they differ from it, it wins, and it is
changed only by a written amendment committed before the change takes effect.

## 1. Hypotheses (primary; DECISIONS 22:20Z)

For each comparator C in {dash.js ThroughputRule, dash.js BOLA, RobustMPC, Fugu}, the ML candidate is better than C on:
- **H1(C)** composite QoE: Yin et al. linear QoE (bitrate form), higher is better;
- **H2(C)** rebuffer ratio, lower is better;
- **H3(C)** mean VMAF of the played segments, higher is better.

12 one-sided superiority tests (4 comparators x 3 metrics), no margins. The claim "the ML significantly beats every
comparator on the three primary metrics" holds only if all 12 are rejected after Holm; each rejected test is also
reported on its own (Holm controls the family-wise error rate at 0.05 over the 12, so each rejection stands alone).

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

- **Player:** dash.js v4.7.4, unmodified (vendored with an upstream-diff test), in Google Chrome for Testing
  141.0.7390.37 linux64 (DECISIONS 23:05Z); one player and one browser for every arm.
- **Buffer:** dash.js v4.7.4 defaults for every arm, unchanged: stableBufferTime 12 s, bufferTimeAtTopQuality 30 s
  (bufferTimeAtTopQualityLongForm 60 s does not apply to the 150-s clip) (DECISIONS 22:45Z). fastSwitchEnabled stays at
  its default (true) for every arm (DECISIONS 02:45Z).
- **Start rule (DECISIONS 02:45Z):** the dash.js native arms (`dashjs_throughput`, `dashjs_bola`) request their first
  segment at dash.js's default initial rung (rung 2 of 0..7 on this ladder, from dash.js's initial bitrate default);
  `robustmpc`, `fugu` and `ml` request their first segment at rung 0. Playback starts once 1 segment is buffered (dash.js
  behaviour, measured), for every arm. No arm is given a warm-up or prior throughput estimate.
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
| `yin_qoe_bitrate` (H1) | Yin, Jindal, Sekar, Sinopoli, ACM SIGCOMM 2015, Sec. 3, Eq. (1)-(5), "Balanced" weights | (sum q(R_k) - 1 * sum abs(q(R_k+1) - q(R_k)) - 3000 * rebuffer_s - 3000 * startup_s) / n, q = delivered segment bitrate in kb/s |
| `rebuffer_ratio` (H2) | CTA-2066 (CTA/WAVE Streaming QoE Events, Properties and Metrics) | stall time / (stall time + played media time), played media time = min(currentTime, 100 s) |
| `vmaf_mean` (H3) | Netflix libvmaf, model vmaf_v0.6.1, per segment and rung against the source (`vmaf_table.json`) | mean of the per-segment VMAF over the played segments with index < 50, each index counted once at the rung of its last download (fastSwitch re-downloads replace the earlier copy) |

- **Stall (CTA-2066):** a stall starts with a `waiting` event after the first frame has been rendered and ends at the
  next `playing` event; stall time is the sum of these intervals within the session. The wait before the first frame is
  startup time (CTA-2066), never a stall. A stall still open when the session ends is counted up to the session end.

**Primary population:** the 12 tests run on the enriched 50/50 sample as played (unweighted window means).
**Natural mix (secondary, descriptive):** every primary and secondary ML advantage reweighted to the week's natural
slow share (window weight = natural share / sample share of its stratum), with 95% CIs from the same resamples
(`analysis14 --natural-slow-share`).

**Secondary (reported for every arm with 95% CIs; not part of the claim):** ITU-T P.1203 MOS (vendored reference
implementation, mode 0, O46), stall count, stall time, startup time (CTA-2066), delivered bitrate, quality switches
(count, magnitude), Yin QoE with VMAF as the quality term, worst stall, worst-segment VMAF, VMAF p5, worst segment
bitrate, worst switch step, re-downloaded bytes (fastSwitch); tails across windows: p90 / p99 / max of stall time and of
startup time; per network regime (rule of `pipeline/r14/w3/mining/mine_rp13.py`): ML advantage on every metric with 95%
CIs. **Secondary, regime and tail rule (DECISIONS 02:45Z, 02:50Z):** one family of cells (every secondary metric x
comparator pooled, every regime x metric x comparator, and the p90/p99 stall-time and startup tails x comparator), each
with the one-sided p that the comparator is better, from the normal approximation with the paired cluster-bootstrap SD
of the advantage (tails: of comparator_q - ML_q); Holm across the whole family at family-wise 0.05. "ML not worse"
holds where no cell is rejected; the uncorrected cells at 0.05 and the percentile-count p-values are reported too.
These are the dev-gate rules; in the final look they are reported, not part of the claim.

**Analysis:** `pipeline/r14/w4/analysis14.py` (sha256 {ANALYSIS_SHA256}), run once on all played windows:
- per-window advantage, positive = ML better (rebuffer ratio: comparator minus ML);
- statistic: mean advantage; recording-clustered paired bootstrap (recordings resampled with replacement),
  B = 10000, seed 14050; p = (1 + #{bootstrap means <= 0}) / (B + 1);
- Holm step-down over the 12 tests, family-wise alpha 0.05, one-sided;
- secondary: means and differences with two-sided 95% percentile CIs from the same resamples (tails: 2000);
  a secondary metric missing for every window and arm stops the analysis (scorer fault), except P.1203 if and only if an
  amendment written before the look says it cannot be computed;
- worst-case sensitivity (descriptive): the 12 tests again with each comparator's best replicate where a window was
  replayed (section 7) and the ML's worst seed where more than one seed was played;
- windows: a window enters only if all 5 arms produced all 3 primary metrics (`--allow-incomplete`); every dropped
  window is reported with its arm and cause; if more than 2% of the {N} windows are dropped this is reported as a
  deviation;
- the same code judged the ML's development gate (DECISIONS 22:35Z, 02:45Z).

## 6. Sample size, power and data

- **N = {N} windows** ({N}/2 slow, {N}/2 normal), from `pipeline/r14/w4/power14.py` with the **joint criterion**
  (DECISIONS 02:45Z) on the **50/50 slow/normal mix** (stratified resampling, `--mix slow=0.5,normal=0.5`): the
  smallest multiple of 500 (50 machines x 2 segments x blocks of 5), cap 6000, at which the simulated probability that
  ALL 12 primary tests are rejected after Holm is >= 0.9 and stays >= 0.9 at every larger multiple of 500. **Power source:**
  scored browser rows of the passing candidate (stage B) or of the confirm set; or simulator rows only with each test's
  mean advantage multiplied by the RP13 simulator-vs-browser shrinkage (effect scale < 1; `freeze14.py` refuses effect
  scale 1.0 on simulator rows). ML row = seed i mod 5. Power result: {POWER_SUMMARY}
- **Week:** {WEEK}. Draw rule (`pipeline/r14/w4/draw14.py`): every month of 2022-2024 except those read, reserved,
  drawn or burned by any earlier study here (a test checks that this list contains every week of every `draw*.json`
  and of `pipeline/TEST_LOOKS.jsonl`):

{EXCLUDED_MONTHS}

  The remaining (never-read) months are shuffled with `random.Random(SEED)`; the week is days 1-7 of the first month
  in that order whose days 1-7 all have non-empty `video_sent` and `video_acked` files (file metadata only, HTTP HEAD).
- **SEED:** {SEED}

## 7. Stage B, confirm set and execution

- **Dev week (DECISIONS 02:40Z):** 2024-05-01..07, drawn by `draw_devweek14.py` (seed committed first, LEDGER, added to
  the excluded months; commits d65d623, 7629790), is the dev-holdout + confirm-set + stage-B week, with the same 50/50
  composition and slow rule as the test; holdout, confirm set and stage B are disjoint windows of it, each read only
  under its rule. The test week is drawn later from the 13 months that remain never-read.
- **Before the freeze (DECISIONS 02:45Z):** (a) holdout hygiene: dev-holdout windows whose recording was read in any
  dev round are dropped and refilled, the list hash committed before the first holdout look; (b) the gate (section 5)
  passes on the dev holdout in the simulator; (c) the confirm set (dev-week windows not in the holdout) is
  scored exactly once, on the passing candidate only; (d) **stage B:** a browser pilot of the passing candidate on
  300-500 dev-holdout windows in this harness, which passes only if all 12 primary point estimates favour the ML and no
  comparator is significantly better (section 5 rule). A failed stage B or confirm set sends the candidate back to
  development; no test week is touched. None of these rows is test data.
- **Machines:** 50 (coordinator + 49 runners). Window i is played by machine (i // 5) % 50; segment 0 = windows i < N/2,
  segment 1 = the rest; each machine pushes its rows and player logs after each segment
  (`pipeline/r14/w4/freeze/windows/mNN.json`). Every window is played; no early stopping; no interim look.
- **Failures and retries:** a session (window, arm) fails if the browser or decision service crashes, the harness
  self-check of the machine fails, mahimahi does not start, or `currentTime` does not reach 100 s within the harness
  timeout. A failed session is retried up to 2 more times, at once, on the same machine, same window and same arm; the
  first attempt that completes is the session's result (never the best of several); every failed attempt is logged with
  its cause and reported per arm. A window whose session still fails after 3 attempts is dropped for all 5 arms
  (section 5). A completed session is never re-run, whatever its metrics.
- **Machine replacement:** a machine that dies or fails its self-check is replaced by a fresh runner built by the same
  `runner_setup.sh` with the environment of section 4 and a passing self-check; the replacement takes the same window
  list, keeps every row the old machine pushed, and plays only the windows with no pushed row. Replacements are logged
  (machine, time, windows affected).
- The analysis runs once, when all windows are pushed; no row is inspected before it (the harness checks completeness
  only: counts, not metrics).

## 8. Limitations (disclosed with the result)

- Fugu runs with its released 2022 TTP model (bbr-20220115-1), trained on Puffer's own 2022 traffic and player, not
  retrained for this ladder, buffer or player; RobustMPC and Fugu run as released (untuned), and both dash.js rules at
  their defaults (untuned). The ML was developed and tuned on the burned weeks (rp9, RP13) in this harness and its
  simulator, i.e. it is the only arm tuned for this setting.
- Puffer's RobustMPC and Fugu were designed for Puffer's 15-s buffer cap (WebSocketClient::MAX_BUFFER_S) and receive the
  real dash.js buffer level (up to 30 s); how their released code handles levels above 15 s (clamp) is as released.
- dash.js fastSwitchEnabled (default) re-downloads buffered segments after an upward switch for every arm; VMAF counts
  the last download of each index, re-downloaded bytes are reported.
- One film excerpt, one ladder, 100-s sessions, network emulation of recorded throughput (mahimahi), one browser; the
  result speaks to this setting, not to every network, content or player.
- The comparators' Puffer decisions pass through an I/O-only shim (0 replay disagreements against the released code on
  the parity check) rather than Puffer's own server.

## 9. Rules

Nothing is re-run, re-chosen or re-tuned after the look; the claim is not changed after any result; the result is
reported whatever it shows, with every earlier result (RP10 pass, RP13 fail). The files in `pipeline/R14.lock` are not
edited (`python pipeline/r14/w4/freeze14.py verify-lock`), nor those of the earlier locks. Any deviation is an
amendment written before it takes effect.
