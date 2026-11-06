# R16 C2: browser-aware risk calibration (coverage of the ML's lower quantiles)

Registered first: `LEDGER_C2.jsonl` at 9b6d3bf8, before any measurement. Data: burned calib300 only (claude/r14-w1-calib-0..21, frozen R15 ML arm, dff65713 kit). Traces: r16-w3-calibdata (sha 33736661…). Split: W3 `r16/calib300_split.json` (by recording, Random(16100); A = fit, B = validate). No CONF, reserve_fresh, holdout500 or stageB500 rows were read.

## Method
- I replayed every ML session through the frozen fcabr R15 tree (W1 tree; `frozen.verify` == [], tree b92fedba).
  - Of 17275 decisions, 17159 replayed identically; 17100 of those have a logged segment-k request.
  - The analysis ran with a numpy stand-in for torch, because torch is not installable here.
- **Unit:** slow-stratum ML decisions only. A has 5426 requests over 101 windows; B has 5310 requests over 99 windows.
- **Predicted request time per scenario q (P05, P20, P50):** `ttp.transfer_time` on the risk model's scenario path, with rtt = the last download's rtt. This is the planner's own model.
- **Two actual times per request:**
  - browser = request end − start;
  - sim-transport = the same size and start offset (from play_request) on the trace's capacity and rtt.
- **e_q** = the share of requests whose actual time exceeds the predicted time under scenario q.

## Coverage (exceedance), slow windows
| half | measure | P05 | P20 | P50 |
|---|---|---|---|---|
| A | sim-transport | .0437 | .1694 | .4438 |
| A | browser | .0529 | .2031 | .5046 |
| A | browser, C2a | .0503 | .1893 | .4388 |
| A | browser, C2b | .0433 | .1526 | .4388 |
| **B** | sim-transport | .0505 | .1868 | .4614 |
| **B** | browser | .0597 | .2222 | .5094 |
| **B** | browser, C2a | .0550 | .2083 | .4574 |
| **B** | browser, C2b | .0460 | .1736 | .4574 |

- **Browser minus sim, with a window bootstrap 95% CI:**
  - A: P05 +.009 [.004, .014], P20 +.034 [.022, .044].
  - B: P05 +.009 [.004, .014], P20 +.035 [.024, .046].
- The browser under-covers more than the sim does, so kill rule (i) does not fire.
- **Fit on A, by the registered rules:**
  - o = median(browser − sim-transport) = **0.0188 s** (B: 0.0203 s).
  - c = **0.96** on the P05 and P20 rates.
- **|browser − sim| on B, P05 / P20:**

  | | P05 | P20 |
  |---|---|---|
  | none | .0092 | .0354 |
  | C2a | .0045 | .0215 |
  | C2b | .0045 | .0132 |

  - C2b minus none on B: P05 [−.013, +.005] (the CI includes 0); P20 [−.041, −.0003].
  - Kill rule (ii) does not fire. Both variants survive on coverage.

## Caveats
- **The sim-transport alignment is approximate.** It assumes the trace starts at play_request. Shifting it by ±0.5 s moves sim e_P05 on B from .035 to .059 and e_P20 from .143 to .207.
  - The P05 gap is within that alignment uncertainty.
  - The P20 gap holds: the browser's .222 is above sim e_P20 at every shift tried.
- **Coverage is not stalls.** c = 0.96 and 19 ms are small changes to the planner. Whether they move browser stalls is for W3's browser-proxy evaluator (cells 11-12) to show.
- **The overhead is smaller than W1's ~53 ms.** Mine is the median per-request time over the trace's ideal transport, which is a different definition.

## Package
- **Code:** `pipeline/r14/fcabr/fcabr/variants/browser_risk.py`, with variant overlays in `variants/configs/c2a.json` and `c2b.json`.
- **What it does:**
  - adds the overhead to the planner's rtt only; the forecaster still sees the measured rtt;
  - multiplies the P05 and P20 scenario paths by c.
- **Off is bit-identical:** neutral values return the plain controller.
- **The frozen tree is unchanged:** the new files sit in a subpackage, which the manifest does not hash.
- **Test:** `tests/test_browser_risk.py`.
- **Config names:**
  - C2a = `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_bro0.0188`
  - C2b = `..._batch_bro0.0188_lrs0.96`
- **To install:** copy `fcabr/variants/` and the test into the W6 fcabr tree; `build_controller(seed, variant_json)`.

## Integration (W3 cells 11-12)
- The branch now holds the complete fcabr tree: the W1 tree, frozen-verified (`verify` == []), plus `fcabr/variants/`.
- `fcabr.pipeline screen --config <name>` accepts the two variant names, through `variants.browser_risk.build_named`.
  - For variant names, the run identity's tree hash is sha256(base tree, overlay, module).
  - For plain names, rows and identity are unchanged: same tree hash, and `Controller.build` as before. This is tested.
- The only edits to existing files are in `fcabr/pipeline/screen.py` and `fcabr/pipeline/manifest.py`. The frozen manifest does not hash that subpackage.
- `tests/test_units.py` has failures and errors, the same as on the unmodified W1 tree: missing gitignored f100/g8c npz (AUDIT_R15 must-fix 4).

## Real-torch check (after torch became installable)
- `tests/test_browser_risk.py` passes 5/5 with real torch 2.15.
- The numpy stand-in used for the coverage analysis differs from torch in the forecaster outputs by at most 7.6e-6 (log-capacity units), over 2000 random feature vectors.
- That difference is negligible for the exceedance rates. It may account for part of the 116/17275 non-identical replays (W3's torch replay had 47/8623 on half A).
