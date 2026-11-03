# PREREG_R14: the R14 ML candidate against four released comparators in the unmodified dash.js player (real world)

TEMPLATE. `freeze_draw14.sh` fills every placeholder in braces and writes the result to `pipeline/PREREG_R14.md`; that file
is binding from the commit that writes it together with `pipeline/R14.lock`, which comes before the seed is generated,
before the week is drawn and before any test window is played. Development record: `LEDGER.jsonl` (R14 stage 0),
`DECISIONS.md` (2026-11-03 21:30Z to 22:45Z), `PLAN_REALWORLD.md`.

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
(DECISIONS 21:55Z). If the candidate has S seeds, window i is played by seed i mod S, and that play is the "ml" arm of
window i.

## 3. Comparators, player and buffer

| Arm (analysis name) | Code | Pin | How it runs |
|---|---|---|---|
| `dashjs_throughput` | dash.js ThroughputRule (with dash.js's AbandonRequestsRule, as shipped) | dash.js v4.7.4 | native in the player, defaults |
| `dashjs_bola` | dash.js BOLA (with AbandonRequestsRule) | dash.js v4.7.4 | native in the player, defaults |
| `robustmpc` | Puffer RobustMPC, released code | Puffer commit 7694567 | decision service, I/O-only shim, no abandonment |
| `fugu` | Puffer Fugu, released code + released TTP model | Puffer commit 7694567, model bbr-20220115-1 | decision service, I/O-only shim, no abandonment |
| `ml` | the candidate of section 2 | hashes above | decision service, same shim path |

- **Player:** dash.js v4.7.4, unmodified, in Chromium; one player for every arm.
- **Buffer:** dash.js v4.7.4 defaults for every arm, unchanged: stableBufferTime 12 s, bufferTimeAtTopQuality 30 s
  (bufferTimeAtTopQualityLongForm 60 s does not apply to the 150-s clip) (DECISIONS 22:45Z). Puffer's arms were designed
  for a 15-s cap; their released code runs as-is and receives the real buffer level (disclosed).
- **Start:** every arm starts at rung 0.
- **Pinned files** (vendored comparator code, upstream-diff test, harness, decision services; sha256):

{PINNED_HASHES}

## 4. Media and network

- **Media:** Tears of Steel excerpt (Blender Foundation, CC-BY), 150 s, Apple HLS ladder 145-6000 kb/s, 8 rungs
  (416x174 .. 1920x800), 2-s segments; exact bytes on branch `r14-media` commit {MEDIA_COMMIT}, fetched with
  `fetch_media.sh` (sha256 of every segment checked against `pipeline/r14/media/vmaf_table.json`, sha256
  {VMAF_TABLE_SHA256}).
- **Network:** Puffer real-user throughput recordings of the drawn week (section 6), PREREG4's trace rule
  (`puffer6`), windows in hash order; the first {N} windows; replayed with mahimahi (f1346c3).
- **Paired design:** every window is played by all 5 arms; the arms of window i play in the order
  `draw14.arm_order(SEED, i)`.

## 5. Metrics (sources and versions) and analysis

Per window and arm, from dash.js's public playback events (`pipeline/r14/metrics/score_session.py`, W2, its
`"primary"` dict):

| Metric | Source | Definition here |
|---|---|---|
| `yin_qoe_bitrate` (H1) | Yin, Jindal, Sekar, Sinopoli, ACM SIGCOMM 2015, Sec. 3, Eq. (1)-(5), "Balanced" weights | (sum q(R_k) - 1 * sum abs(q(R_k+1) - q(R_k)) - 3000 * rebuffer_s - 3000 * startup_s) / n, q = delivered segment bitrate in kb/s |
| `rebuffer_ratio` (H2) | CTA-2066 (CTA/WAVE Streaming QoE Events, Properties and Metrics) | stall time / (stall time + played media time); stalls = `waiting` after first frame until `playing` |
| `vmaf_mean` (H3) | Netflix libvmaf, model vmaf_v0.6.1 (precomputed per segment and rung against the source) | mean VMAF of the segments played |

**Secondary (reported for every arm with 95% CIs; not part of the claim):** ITU-T P.1203 MOS (itu-p1203 reference
implementation, mode 0, O46), stall count, stall time, startup time (CTA-2066), delivered bitrate, quality switches
(count, magnitude), Yin QoE with VMAF as the quality term, worst stall, worst-segment VMAF, VMAF p5; tails across
windows: p90 / p99 / max stall time, p99 / max startup; per network regime (rule of
`pipeline/r14/w3/mining/mine_rp13.py`): ML advantage on the 3 primary metrics with 95% CIs (the per-regime and tail
non-inferiority checks of DECISIONS 21:40Z are reported here, not tested).

**Analysis:** `pipeline/r14/w4/analysis14.py` (sha256 {ANALYSIS_SHA256}), run once on all played windows:
- per-window advantage, positive = ML better (rebuffer ratio: comparator minus ML);
- statistic: mean advantage; recording-clustered paired bootstrap (recordings resampled with replacement),
  B = 10000, seed 14050; p = (1 + #{bootstrap means <= 0}) / (B + 1);
- Holm step-down over the 12 tests, family-wise alpha 0.05, one-sided;
- secondary: means and differences with two-sided 95% percentile CIs from the same resamples (tails: 2000).
- Windows: a window enters only if all 5 arms produced all 3 primary metrics (`--allow-incomplete`); the number
  dropped is reported per arm; if more than 2% of the {N} windows are dropped this is reported as a deviation.
- The same code judged the ML's development gate (DECISIONS 22:35Z).

## 6. Sample size and data

- **N = {N} windows**, from `pipeline/r14/w4/power14.py` on the development holdout (burned weeks only): the smallest
  multiple of 100 (50 machines x 2 segments) with >= 90% Holm-adjusted power on every one of the 12 tests, cap 6000.
  Power result: {POWER_SUMMARY}
- **Week:** {WEEK}. Draw rule (`pipeline/r14/w4/draw14.py`): every month of 2022-2024 except those read, reserved,
  drawn or burned by any earlier study here:

{EXCLUDED_MONTHS}

  The remaining (never-read) months are shuffled with `random.Random(SEED)`; the week is days 1-7 of the first month
  in that order whose days 1-7 all have non-empty `video_sent` and `video_acked` files (file metadata only, HTTP HEAD).
- **SEED:** {SEED}

## 7. Execution

- 50 machines (coordinator + 49 runners). Window i is played by machine (i // 5) % 50; segment 0 = windows i < N/2,
  segment 1 = the rest; each machine pushes its rows and player logs after each segment
  (`pipeline/r14/w4/freeze/windows/mNN.json`). Every window is played; no early stopping; no interim look.
- The analysis runs once, when all windows are pushed; no row is inspected before it.

## 8. Rules

Nothing is re-run, re-chosen or re-tuned after the look; the claim is not changed after any result; the result is
reported whatever it shows, with every earlier result (RP10 pass, RP13 fail). The files in `pipeline/R14.lock` are not
edited (`python pipeline/r14/w4/freeze14.py verify-lock`), nor those of the earlier locks. Any deviation is an
amendment written before it takes effect.
