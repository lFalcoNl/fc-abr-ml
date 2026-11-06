# R18 candidate A: browser-calibrated forecaster map

Registered in DECISIONS.md (2026-11-06 21:52Z, R18 do-no-harm screen, candidate A). Frozen R15
(`srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree b92fedba) with ONLY
`forecast.calibration` replaced by a level-bin PIT map refitted on burned real-browser R15 sessions. Weights, planner,
risk model, objective, player and every other parameter are R15's.

* Variant: `<base>_brcal` = `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch_brcal`
* Identity (`named_r18.tree_sha256`): `f57854845bff8ca46b4a071bd0a06a4e26fa7f318847a2f7a6620d49cd327678`
  (rule of `named.tree_sha256` for overlay families: sha256 over sha256(base frozen tree), sha256(overlay file),
  sha256(family module `variants/brcal.py`)). Base: `fcabr.frozen.verify(base) == []`, `freeze.py --check` FROZEN OK.
* Files (all new; no existing file under `pipeline/r14/fcabr/fcabr/` and no frozen config was touched):
  `fcabr/data/calibration_r150_browser_bins.json` (sha256 `adc72d09...f6af`, pinned by the overlay),
  `fcabr/variants/brcal.py`, `fcabr/variants/configs/brcal/r18_candA.json`, `fcabr/variants/named_r18.py`,
  `tests/test_brcal.py`, `pipeline/r18/candA/fit_browser_calibration.py`.
* Deviation: `fcabr/variants/named.py` was not edited (add-only rule), so `named.resolve` does not know the new family.
  Use `fcabr.variants.named_r18` (same API: `resolve`, `variants`, `build_named`, `tree_sha256`; earlier names delegate to
  `named`). To fold it into `named`, add `brcal` to `named._BY_FIELD` (its overlay has a `name` field) - the identity hash
  is the same formula.

## How the original maps were fitted (mirrored)

`claude/r14-w3:pipeline/r14/w3/recal15/{rq.py,fit_bins.py,collect.py}`: raw sorted quantile table T (15 x 12) of the
decision; `z_j = log(max(R_j, 1) / level)`; PIT `p_j = Q_j^-1(z_j)` through the piecewise-linear quantile curve (probit tails)
on a fine grid of levels (ties to the middle, clamped to [1e-4, 1-1e-4]); `h_j(tau) = quantile(PITs of column j, TAUS)`;
bins = terciles (1/3, 2/3) of the forecaster level over the calibration decisions; one map per bin; 6-decimal rounding.
`fit_browser_calibration.py` copies `pit` verbatim (curve from `fcabr.forecaster.quantile_curve`, identical to `rq.qcurve`)
and uses the same quantile calls. Differences: data source and target (below), and `nanquantile` because a long horizon is
dropped near the session end. The original collected tables over the sim's playing decisions; here every logged decision
k >= 1 is used.

## Data

calib300 burned browser logs: branches `claude/r14-w1-calib-0..21`, files
`realdash14/runs/calib/calib_rp13_K.jsonl.logs.jsonl.gz` and `calib_rp9_K.jsonl.logs.jsonl.gz`, extracted with
`git cat-file -p` into `/home/user/candA_data/` (outside the repo). Only the `ml` slot is read (the R15 arm, policy
`ml_s{i % 5}`, `play14.py` line 107): seed `i % 5` selects `models/forecaster_r150_s{seed}.npz` of the R15 package
(the same weights the decider used). No other path or file was opened.

* windows: 300 (rp13 239, rp9 61), 44 files; ML decisions k >= 1 logged: 17275; used in the fit: 17008 (the 267 others
  are each session's last decision, which has no following request, so no target at any horizon);
* decisions per bin: b0 5666, b1 5670, b2 5672; thresholds 3621.6 and 19038.7 kbit/s (R15's: 6316 and 46071);
* valid decisions per horizon (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 40, 48 s): 17008, 16864, 16704, 16594, 16298, 16012,
  15395, 14773, 13557, 12361, 11172, 9946.

sha256 of every input file:

| file | sha256 |
|---|---|
| calib_rp13_0.jsonl.logs.jsonl.gz | `1f4d31d15f2c02d429e5b746c61ab7d8cde822b0b4863d173ca68ad789bbb0d9` |
| calib_rp13_1.jsonl.logs.jsonl.gz | `4a7f5d5064763e8acf3325b6ad4559b1a42ac22150758fc46933872a5f887271` |
| calib_rp13_10.jsonl.logs.jsonl.gz | `d455d36b238d7a98c945980f32aef774f402cad1825164ac73be8ca3efcb275a` |
| calib_rp13_11.jsonl.logs.jsonl.gz | `c7615be93e2e92e9e90a52b902f08473955e1ab5a110003a877c1247517d8d34` |
| calib_rp13_12.jsonl.logs.jsonl.gz | `1df372adbbd98d91a8cca02b91c44af2c3a1dd3fd2d3e57106763fce101997aa` |
| calib_rp13_13.jsonl.logs.jsonl.gz | `aed7412468880e08fc39fdd7b145a24b6de5de136a1940822aa3e8340833ec22` |
| calib_rp13_14.jsonl.logs.jsonl.gz | `7cd3b6f9dfeca6697b284cad4017737e9fbe32e06047b3e24da0defa008114f5` |
| calib_rp13_15.jsonl.logs.jsonl.gz | `34be73c33e4f3bd57ff6e2bb7f03caf86444e8d40dfca9df4ecaa0951252134c` |
| calib_rp13_16.jsonl.logs.jsonl.gz | `de9b1d9f20415768dfde251f6f2d9d64f019929fa3c334fb4da53e7d0cedafcf` |
| calib_rp13_17.jsonl.logs.jsonl.gz | `b7ca08d2274b3f038b6b0e56d43e3aee6952a6e0a55ac3511bc3599cbff1d7c6` |
| calib_rp13_18.jsonl.logs.jsonl.gz | `6ed3beb5471d6df9c6d9d72d00bace1a167b0f0a327df0f2cec1e290b41abadd` |
| calib_rp13_19.jsonl.logs.jsonl.gz | `e03a7c209d28ffc2d2f9c1560a65107ec3a63a566e5712fc95061f7157d3255f` |
| calib_rp13_2.jsonl.logs.jsonl.gz | `751789b77fcd42148d5d3ce8def91a8087447f554764f3f7f26d4b0ed77e2589` |
| calib_rp13_20.jsonl.logs.jsonl.gz | `bad21faeff5e507bbaf2395ca0124261cd5acc080b5fb82ff75bd7a949061f9f` |
| calib_rp13_21.jsonl.logs.jsonl.gz | `4e1a2c4e4adab3c9dd1b7ebb10a940fb0c9754760bd4520ef2a7e095d962bb23` |
| calib_rp13_3.jsonl.logs.jsonl.gz | `44a9534e46b32efada946306fdfd3a124756d357d31c68e48bc65f10aa7a4208` |
| calib_rp13_4.jsonl.logs.jsonl.gz | `de9e2ae60217e7153e50c9c4d6f62daba934493c96781193a0d86ac20345cfbf` |
| calib_rp13_5.jsonl.logs.jsonl.gz | `c4f680278bd7ce1329da81d823d79e98cbd6b34963db240c63da11b636b434e6` |
| calib_rp13_6.jsonl.logs.jsonl.gz | `da46997cb779b2103f49240953c76a8ec6d3b39580ff9a78de1802e19218f089` |
| calib_rp13_7.jsonl.logs.jsonl.gz | `ab0418331b1b75b08628ed40decc7f22e6fb518ad6bfeee48c710908888adb07` |
| calib_rp13_8.jsonl.logs.jsonl.gz | `6b3e3536a5b8e4da5e84530c142d3806608973df189101b1a2fbb429b1ed1891` |
| calib_rp13_9.jsonl.logs.jsonl.gz | `b790c3bb8eaa8996cc9d6d0c9eaf5187becf8c67761e3c39f5decfb6358c18ae` |
| calib_rp9_0.jsonl.logs.jsonl.gz | `dddbbdff3f33ca11da88dc1f26ed9a0df950fd6fd785ceed1252537c206d4183` |
| calib_rp9_1.jsonl.logs.jsonl.gz | `6505e34dadb9c25187ed10991b54357b3b912293a74dadb9c9f141c102a437d4` |
| calib_rp9_10.jsonl.logs.jsonl.gz | `309c1b1436adbb9ad5ce43477c19a0793efd2e0d7be650063e6a0e65b76ddc10` |
| calib_rp9_11.jsonl.logs.jsonl.gz | `2ef5dcbb057909832f28d72dc26733fd92b8efa33b882dd5af87893a6c0cd84f` |
| calib_rp9_12.jsonl.logs.jsonl.gz | `f6c730788c0eff51c9b9e5f0f5f0c8f1512e9f2b27544d8566673efa66464910` |
| calib_rp9_13.jsonl.logs.jsonl.gz | `25f3ed35af06eaeb93c6458ecbddf9f7e708ac9bb30d02b2b44011a29679dd5e` |
| calib_rp9_14.jsonl.logs.jsonl.gz | `678b5dfcccef4177905e7de18d3c9ab69832eff39ae11515bb636b0c6e1dde9c` |
| calib_rp9_15.jsonl.logs.jsonl.gz | `d2f08a5bcc9c89a4663f3547981a125edbc8208d9c09224138b488e5277b5e01` |
| calib_rp9_16.jsonl.logs.jsonl.gz | `222b5478103248dd323e06820edbdcb225fd7360a6b79f927b5a89805aab5bf1` |
| calib_rp9_17.jsonl.logs.jsonl.gz | `7d6d0070e42c1ea7d054488481b669dd76ad62fbda8f7d5278fc96be927ed897` |
| calib_rp9_18.jsonl.logs.jsonl.gz | `21e955f6b1d044c3c7380666d22be710e3297f54ce17fb90ec58ea6cf2344af4` |
| calib_rp9_19.jsonl.logs.jsonl.gz | `0282913dcc127209d4162c1dc3fe78677d8af6db9741a11b250d91f331687f64` |
| calib_rp9_2.jsonl.logs.jsonl.gz | `fae19fe7d83d3e8c10979b29a20c9841f77bbb5673c70c8875aef41329fb517a` |
| calib_rp9_20.jsonl.logs.jsonl.gz | `1f922af9ac44d681e306050b7247955e2c5c90d975b2285cebd85fb91e7daf9b` |
| calib_rp9_21.jsonl.logs.jsonl.gz | `6876e90abcef53efd668e86c5e719309e3597912ab1bba2f18ae782d51e8a8b5` |
| calib_rp9_3.jsonl.logs.jsonl.gz | `8fb180b2197f3c826c06cc8334d7e1f17cf7766065366353b0fca0e5d31d0537` |
| calib_rp9_4.jsonl.logs.jsonl.gz | `86655fa386b2626edb27e8e6e3c0b9fbe3f47b4e1a41b8e520d47be281eb20b7` |
| calib_rp9_5.jsonl.logs.jsonl.gz | `7f24608f5adab4d7711f43cf666f0d5f5940c4a167ff53798bcd9254c9551e19` |
| calib_rp9_6.jsonl.logs.jsonl.gz | `d896fadf6f1c0b78b01f6a63aa9b4decfd7e0dc1d38d319aa7e96d712c25877e` |
| calib_rp9_7.jsonl.logs.jsonl.gz | `434834a6bc7b8e9aabf97f54e2834e2a74d00453746879143a1a4e32e8110370` |
| calib_rp9_8.jsonl.logs.jsonl.gz | `22adcd72c21f6a9e35d5486b8bb51744fbfa2675ed75964c2d6ff64be8bd44d4` |
| calib_rp9_9.jsonl.logs.jsonl.gz | `f6b489c81f980e6d408d2467fdfca391e43fae80eee7605c89917a14530d4f5f` |

## History reconstruction (exact)

At `/decide` k the page sends `last = st.done[k-1]` of `realdash14/arms.js`: the FIRST completion of each segment index
(fastSwitch replacement downloads are skipped), with `fetch_s = (end - firstStart)/1000`, `final_s = (end - start)/1000`,
`ttfb_s = (first_byte - start)/1000`, `bytes`. `decider14` -> `DeciderSession.record` -> `BrowserSession.record` turns it into
`Download(size_kbit = bytes*8/1000, time_s = fetch_s, rtt_ms = ttfb_s*1000, goodput = size/final_s)`, and the controller adds
the `last` of every decision it is asked about to its `History`. The logs contain the same quantities: `extra.requests`
(pushed by `player.html` on the same `FRAGMENT_LOADING_COMPLETED` event, in completion order: index, rung, bytes, start,
first_byte, end) and `extra.decisions` (k). `fit_browser_calibration.py` rebuilds `History` at decision k from the first
completion of each index for the decisions made so far. `firstStart = start` because no abandonment occurs in the ML arm
(R15 is `abandon.rule never`; asserted: `extra.abandons` empty in all 300 sessions). The float chain
`ttfb_s*1000/1000*1000` is replayed. Check (`--parity 40`): the frozen R15 controller replayed on the reconstructed
Observations (buffer from `extra.decisions`; `playing` approximated as request end >= first `playing` event) reproduces the
logged rung in 2298 of 2298 decisions of the first 40 sessions (3 of 3 sessions: 186/186), which also confirms the seed rule.
Only approximation: none for the History; `playing` in the parity check only.

## Target (browser-realised goodput, per horizon j)

Decision k: `t0` = start of the first request that begins at or after the end of segment k-1's download (the request this
decision triggers; the planner's own origin is the decision plus the wait down to the buffer target).
`R_j = sum(size_kbit) / sum(transfer_s)` over every request (replacements included) with start in `[t0, t0 + grid_s[j])`,
with `transfer_s = max(dl - ttfb, 0.5 dl, 1 ms)`, exactly the denominator of the features' goodput
(`forecaster.transfer_goodputs`), so target and level are in the same units. This differs from the suggested "end - start"
summed time: using it would put the round-trip into the target but not into the level/forecast (the planner adds the RTT
separately in its transfer model). Horizon j is dropped for a decision if `t0 + grid_s[j]` is past the end of the last logged
request of the session. `z = log(max(R,1)/level)`, PIT in the decision's raw table.
Caveats: a 1-2 s window usually contains one request, so the short-horizon target is that request's goodput (mixed with
replacement downloads); the horizons are not independent samples.

## Tests (pipeline/r14/fcabr)

* `freeze.py <base> --check`: FROZEN OK; `fcabr.frozen.verify(base) == []`.
* `tests/test_brcal.py` (5 passed): base frozen; derived config differs from the base only in name, `forecast.calibration`
  and the `files_sha256` entry; with the base's own map swapped in, the variant code path gives decisions, values,
  fastSwitch and replacements bit-identical to the base on a 29-decision synthetic session (seeds 0 and 3); the variant
  loads, decides, and its maps differ from the base's, are 15 x 12 and monotone in tau.
* `pytest -q tests` full suite (24 s): 89 passed, 5 skipped, 7 failed + 40 errors, all `FileNotFoundError` for
  `fcabr/data/traj_pool_n1p.npz` (absent from this branch, pre-existing, unrelated to this change); the buffer_floor,
  buffer_margin, refill and browser_risk tests pass (25 passed).

## Rebuild

    python3 -I pipeline/r18/candA/fit_browser_calibration.py /home/user/candA_data OUT.json [--parity N]
