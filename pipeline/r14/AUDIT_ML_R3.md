# R14 Audit Round 3: ML ABR before freeze

**Scope:** origin/main c99ba833 → b6bd5a62, plus heads of w1, w3, w6, x1, x2 and x3. No protected data was opened.

**Input caveat:** the area results I received end partway through the D5 verdict. Nothing after D5 was received: no remaining Area D items and no later areas. This report covers only A1–D5.

## 1) Blockers and majors to fix before the freeze

No blockers remain after the skeptic pass. C1 was lowered from blocker to major, and B1 from blocker to major.

| ID | Claim | Evidence | Fix | Owner |
|---|---|---|---|---|
| **B1** | The ML arm still ships g8c, which was retired for CONF. The f100 forecaster is committed nowhere, so nobody can check that it is clean. | w6 `fcabr/models/PROVENANCE.json` gives the source as `rc8_g8c_s*.pt`. The k76 config pins those npz files. W1 `decider14.py:179-195` loads DEFAULT_CONFIG. No `progF/lc/models/f100` exists on any branch. | 1. Commit the f100 weights, `f100.json` (with the position-list sha) and `rq_map.json`. 2. Add a test that bank groups are a subset of f100 positions and are disjoint from protected lists. 3. Re-export fcabr and re-pin `files_sha256`. 4. Make freeze14 refuse any g8c source. | W3, then W6 |
| **D3** | fcabr cannot import the map that belongs to f100. Swapping only the weights would pair f100 with g8c's map. | `make_config.py:90` hardcodes `calibration_bins.json` (sha dfac5653, the g8c map). `export_models.py:69-83` exports weights only. `forecaster.py:157` checks only the table shape. | Add `export_models --calibration`. Add a `k76_f100` config that pins both files. Store the forecaster tag in the calibration JSON and have config.py reject a mismatch. | W6 |
| **D1** | The rq calibration map is fitted on the forecaster's own training positions, so coverage is in-sample. P05 decides 81% of disputed decisions. | All 1942 of 1942 `cal_100.json` positions are in the 23977 f100 positions. `calpool.py` draws from the same 0..7999 and 10000..29999 range. No eval_E result is committed. | Run `lc_eval` on eval_E with the f100 map. If slow-window P05 coverage is above ~0.06, refit on out-of-fold PITs (folds by recording) and re-run pick@f100. | W3 |
| **C1** | Sim Fugu rebuilds its TCP clock from policy state. That clock leaves out replacements and the 0.36 s dead time, so it drifts 20+ s on slow windows. Its 12 s cap is also wrong: the sim idles to 14 s, or 32 s at the top rung. R1 inherits the same clock. | `fugu13.py:117-124`. Slow-window replacement time is p50 24.6 s and max 57.5 s, plus ~7.9 s of dead time (`sel_v2 released_fugu`). Slow-window agreement is ORIG 0.658 vs R1 0.659. Affected registered cells: Yin QoE vs Fugu (z 4.78) and rebuffer vs Fugu. | Feed sim15's real `t_req` and the previous transfer's end into the TCP source, and fix the cap. Re-run `fugu_replay`, `fugu_agree` and SEL K76 `released_fugu`, then re-score. If either Fugu cell moves, escalate to blocker. | W3 |
| **C3** | The pick has never run on a slow browser window, so r_ml is unmeasured. Under sym, throughput:rebuffer is z 3.66, below the 4 bar (raw 4.11). The 14:30Z reasoning overlooks this cell. | `partial_report.json` shows slow n=0 and r_ml null. `VALIDATION.md:30,34` uses sw15. `K76.md:7,9`. | Record in DECISIONS one of two rules: freeze gating uses raw z only, or run ~60 burned slow windows (precheck240_slow plus rp9 pilot slow) with fcabr k76 and fit r_ml jointly with r_tput and r_bola. Until then, disclose that r_ml is unmeasured. | Coordinator, then W1 |
| **A1** | gate() handles the 2 excluded cells inconsistently. The regime scan includes them; the pooled scan does not. `pass` also requires all 10 Holm rejections. PREREG §7 steps 4-5 do not say which "gate" they mean, and `score_gate14` uses yet another rule (12 tests, CI-based). | `analysis14.py:726,728,740-743,118`. PREREG lines 198-204 and 286-290. Synthetic probe: FAIL with regime labels, PASS without them, on the same rows. | Record the rule in DECISIONS. Recommended: skip EXCLUDED_CELLS in the regime scan and report them descriptively. Split the output into `primary_all_rejected` and `secondary_ok`, and say in PREREG §7 which one "gate holds" means. Add a test and align `score_gate14`. Do this before any holdout or stage-B look. | Coordinator, then W3 |
| **D4** | The default k76 config has browser parity (w6 2ecf8e00: 65 sessions, 0 mismatches) but no full-SEL bit-identity. The test for it skips. | `results/..._k76/FAST_SUMMARY.json` is missing. Sim identity rests on 16 SEL samples only. | Run `fast_sel.py` on all of W3's K76 rows and commit the result. Repeat `fast_sel` and `browser_parity` for the f100 config. | W6 |
| **D5** | The browser ML arm is chosen by environment variable and falls back silently to candidate14. `frozen.verify` is never called. | `decider14.py` `make_session` and `FcabrSession`. HANDOFF_W1 requires `verify(FROZEN)==[]`. The verdict text was truncated after "holds". | For `ml_s*`, require `RD14_ML=fcabr` and an explicit config, and fail hard otherwise. Assert `verify()==[]`, log `tree_sha256`, and have gate14 refuse rows without it. Merge the w6 k76 config into w1. | W1 |

## 2) Minor items

- **A2 (stale):** the freeze14 change for N=min(3000,P,T) is now committed as b6bd5a62. Only wording is left: report "underpowered" when achieved power is below 0.99.
- **A3:** add `boot_sd` and z (B=10000) to the primary and excluded rows in analysis14, and use them for every z bar.
- **A4:** w1 and w6 still carry the 12-test analysis14. Score only via the loader pinned to main, assert 10 primaries, merge main, and fix the W3 docstrings.
- **A5:** check the power approximation by bootstrap at the frozen N (≥500 sims) and use the lower of the two.
- **A6:** add the excluded cells to `main_table`, the strata and the sensitivity outputs, labelled as outside Holm.
- **B2:** sim K50 runs are symmetric across arms. Make R15_PLAN_K default to 76 or be required, run pick@f100@K76, and label K50 rows as screens.
- **B3:** sim Fugu uses near-oracle TCP information, but this is conservative against the ML and R1 showed no effect. Disclose it. R2 is optional.
- **B4:** ttp_mpc behaviour learned on train6, including SEL/CONF recordings, shapes the banks. Swap it for mpc8 or retrain it on the clean pool, and drop the trigger nets from the never-abandon config.
- **B5:** add holdout14/confirm14 to PROTECTED in `lc_lists` and `calpool`, and assert they are disjoint.
- **B6:** re-validate the V4 margin on fresh burned windows and report z under the strict and time-weighted variants.
- **C2:** on normal windows the sim misses most stalls and re-downloads. Note it as a limitation, and compute a paired ML-minus-throughput browser-vs-sim contrast on burned windows.
- **C4:** the Puffer trace RTT already includes queueing. Measure the rtt/min_rtt KS distance before changing anything.
- **C5:** the browser feeds TTFB as rtt_ms while the sim feeds trace RTT. Pass a simulated TTFB in sim.
- **C6:** `checking` should return False when the rule is never. Add bridge latency as a sensitivity run.
- **C7:** svc arms decide before the idle wait in sim. Move the call after it, behind an option.
- **C8:** draw the quality-change dead time from the empirical distribution, and use r_bola for the BOLA cells.
- **D2:** guard R15_PLAN_K in `lc_runner.sh`, widen its git-add glob, and rename `variants15_k76.json`.

## 3) Lever completeness map

| Lever | Status |
|---|---|
| Planner (srch_abm), never-abandon, j2 | Evaluated. fcabr matches W3 exactly where tested. |
| Horizon K76 | Evaluated on g8c only (+0.019 VMAF). Not evaluated on f100. |
| Clean forecaster f100 | Learning curve run at K50. Weights not committed. |
| rq calibration | In-sample. Out-of-fold calibration untried. |
| TCP_INFO input (X1 B1) | Killed before any result. |
| lam frontier, rw-soft, X2 HZ, X3 G14 | Screened at K50 against g8c or a pending f100. |
| Clean behaviour policy for banks | Untried. |
| RTT/TTFB-consistent input | Untried. |
| Decide after idle wait | Untried. |

**Most advanced we can make: NO.** The candidate that would actually ship, f100 at K76 with its own map, has never been evaluated.

Ranked untried levers:
1. pick@f100@K76 with the f100 map, on SEL imod.
2. Out-of-fold rq calibration.
3. Re-judge the lam and rw-soft frontier against item 1. Optional under the registration.
4. Bank behaviour mpc8 instead of the learned ttp_mpc.
5. TTFB-consistent RTT input.
6. Svc decide timing after the idle wait.

## 4) Message for W3 (ML)

> W3: before any gate or CONF:
> (1) Commit f100: weights, f100.json with the position-list sha, and rq_map. Add a disjointness test against every protected list (B1).
> (2) Run lc_eval on eval_E with the f100 map. If slow P05 coverage is above ~0.06, refit out-of-fold by recording (D1).
> (3) Run pick@f100@K76 imod on SEL 1200 as the baseline. Guard R15_PLAN_K in lc_runner and widen its glob (D2/B2).
> (4) Fix SimTCP so it uses sim15's real request and transfer times and the true cap. Re-run fugu_agree and SEL K76 released_fugu, then re-score the two Fugu cells (C1).
> (5) Align score_gate14 to the 10-test family and to the gate rule the coordinator records (A1). Add boot_sd and z to analysis14 (A3).
> Hand f100 and rq_map to W6 for the k76_f100 export.