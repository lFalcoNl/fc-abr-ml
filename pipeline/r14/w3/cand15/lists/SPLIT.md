# SEL / CONF pools (cand15/lists), committed before any run

Builder: `build_selconf.py` (seeds: recording split 15090; window picks 15091 SEL / 15092 CONF). Pool = rp9 (3000) + RP13 (6000) + train6 positions 0-7999 and 10000-29999,
minus every recording of `browser14/lists/reserve_fresh.json` (excluded windows: rp9 196, rp13 208, train6 0). 16,060 recordings; split by recording 2/3 SEL (10,707) / 1/3 CONF (5,353).
Slow rule W4b on the first 100 s. One window per recording; slow first, then the same number of normal windows from other recordings.

| list | sha256 | slow | normal | recordings | slow by set (rp9/rp13/train6) | normal by set |
|---|---|---|---|---|---|---|
| sel.json | `c72ca198f6b2401d4330a1d70602353fe1b6c27e39a41fb448cc2e91263b38fe` | 600 | 600 | 1200 | 16/51/533 | 88/129/383 |
| conf.json | `b4f26682a192f7621f17766188825f194688048e0a4aeed74da5c6a65172a687` | 300 | 300 | 600 | 6/26/268 | 47/64/189 |

Targets met in full (1091 / 512 slow recordings were available). No recording is in both lists. ML seed = position % 5.
Caveat: slow windows are 89% train6 (the ML nets' training data, in-sample for the learned planner; comparators are unaffected); `set` field is rp9, rp13 or train6.

## train6 provenance (hygiene check requested by the coordinator)
* Days: Puffer 2022-01-01T11 .. 2022-01-15T11, i.e. the 14 TRAIN days 2022-01-01..14 (`windows6_train6.json` `days`; `pipeline/puffer.py:43` `SPLITS3["train"] = _days("2022-01-01", 14)`;
  `pipeline/puffer6.py:41-43` build uses `SPLITS3["train"]`; docstring `puffer6.py:13`: "train6: TRAIN's days (2022-01-01 to 14), the first 30000 windows in hash order").
  File `datasets/puffer/windows6_train6.npz` sha256 `491a57ff43329fa4b16e09dad32d598bff223b12155609b79f8294eadd594499` (equals r14-w3-data `SHA256SUMS`); 30,000 windows, seen 429,737.
* Already read / trained on, all of it: positions 0..7999 and 10000..29999 are the training windows of every learned component: `pipeline/PREREG8_PLAN.md:9`
  ("train6 | 2022-01-01..14 | positions 0..7999, 10000..29999 | training (all learned models)"); `pipeline/p8_models/pensieve8.json` line 3 (`"train": "train6 0..7999, 10000..29999"`);
  `rc8_g8c.json` ("28000 TRAIN windows"); abandon nets: `pipeline/abandonnet9.py:15`, `abandonnet10.py:14`, `abandonnet11.py:11` (bank = train6 0..7999 and 10000..29999); p10 stall/abandon nets come from the same banks
  (`stallnet10.py:38` per `retrain/PLAN_RETRAIN.md:81`). Positions 8000..9999 (TRAIN-select, development selection, `PREREG8_PLAN.md:10`) are NOT in the pool.
* No train6 window is from a never-read month, and none is from 2024-05: the only months are 2022-01 (train6), 2023-12 (rp13, `puffer6.FIRST_DAY["rp13"]=2023-12-01`) and 2024-07 (rp9, 2024-07-01..07, `retrain/PLAN_RETRAIN.md:100`).
  The 2024-05 dev week is not in any pool file. Recording overlap check: 10,798 train6 recordings, 0 shared with rp9 and 0 with rp13.
* Nothing dropped for provenance.
* Caveat on the evidence: I did not open the model training logs themselves beyond the json/docstring citations above (no DATA_SPLITS/EXCLUDED file exists under that name in the pipeline/ tree for p8-p10; the `_work/` hits were old unrelated docs).
