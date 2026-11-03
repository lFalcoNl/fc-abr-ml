# W4: R14 analysis, power, pre-registration and one-command freeze/draw

| File | What |
|---|---|
| `analysis14.py` | single-look analysis: 12 one-sided paired superiority tests (ML vs 4 comparators x Yin QoE, rebuffer ratio, VMAF), recording-clustered bootstrap B=10000 seed 14050, Holm alpha 0.05; secondary means/differences/tails/regimes with 95% CIs; JSON + markdown. Same code for the dev gate and the final look. |
| `power14.py` | smallest N (multiple of 100 = 50 machines x 2 segments, cap 6000) with >= 90% Holm-adjusted power on every one of the 12 tests, by resampling dev recordings; lists tests that cannot reach it. `--effect-scale` for a conservative plan. |
| `PREREG_R14_REALWORLD.md` | the prereg template (placeholders filled by the freeze). |
| `draw14.py` | excluded months (every month read/reserved/drawn/burned, with source), seeded draw of a never-read week (metadata only), per-machine window lists (owner (i//5)%50, 2 segments, per-window arm order). |
| `freeze14.py` | checks (W4 code vs `HASHES14.json`, candidate/pinned/media/power sha256 vs `freeze14.json`, N, earlier locks, run-once), prereg fill + `pipeline/R14.lock`, seed (OS randomness), lock verify. |
| `freeze_draw14.sh` | one command: checks -> commit prereg+lock -> commit seed -> draw -> commit window lists; pushes after each commit; refuses a dirty tree or any hash mismatch. |
| `tests/test_w4.py` | all tests incl. an offline end-to-end freeze in a throwaway repo (`FREEZE14_FULL=1` adds the 2000-sim null check). |

## Freeze in minutes (coordinator, after the dev gate passes)
1. `python pipeline/r14/w4/power14.py HOLDOUT_ROWS.jsonl --out pipeline/r14/w4/power_holdout.json` (dev holdout rows, analysis14 row format).
2. Copy `freeze14.example.json` to `freeze14.json`; fill candidate, pinned (dash.js bundle, vendored Puffer code + TTP model, harness, metrics code), media commit (`git rev-parse origin/r14-media`), vmaf_table and power sha256, N (= power result N). Commit, push.
3. `bash pipeline/r14/w4/freeze_draw14.sh`.

Notes: the earlier locks (lock_rp10/s11/r13) report `realplayer/media/*` when RP9's old media are absent (never committed); `freeze14.py` accepts exactly that one entry when the directory is absent, any other mismatch refuses. For machines to get equal shares under (i//5)%50 with 2 segments, N should be a multiple of 500 (a multiple of 100 gives shares differing by one block of 5).
