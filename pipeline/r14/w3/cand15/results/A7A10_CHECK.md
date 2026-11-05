# A7 + A10 wiring check (run_screen2.py)

The new adapter `run_screen2.py` takes its settings on the command line (`--plan-k`, `--fc-dir`, `--rq-map` set `sim15/settings15.CFG`). It uses fcabr (claude/r14-w6 ef6dbcb8) `manifest.open_run/done_keys/close_run`, `refuse_stray_env` and `scoring.InlineScorer`. The legacy `run_screen.py` with environment variables is unchanged, because runners are already in flight on it.

The check re-ran the pick cell (`variants15_r15s1.json` [0]) on `lists/d300.json` with imod, K76 and the f100 nets and rq map, in 4 shards. Rows went to `runs/m/a7chk_d300_f100k76/`.

| Check | Result |
|---|---|
| Rows equal to the committed three-pass rows (`runs/d300_v2imod_s1f100k76`, run_screen + rescore_main + rescore_v4 + add_split): m, alt, st, metrics, m_mode, name, stratum | **300 of 300 identical** |
| Re-running shard 0 | 0 new rows; resume skips by run_key |
| `R15_PLAN_K=76` in the environment | refused (`refuse_stray_env`) |
| Same output with `--plan-k 50` | refused: the output belongs to run 4383d866ef99, not 04d9858a604a |

The manifest identity is the list, the variant levers, the settings, and the sha256 of the inputs: window list, variants file, the 5 nets, the rq map and the window npz files. It also pins the sha256 of the 68 source files the session loaded (taken after one warm-up session; nothing is written). `env.torch_threads` is 1, the policy inference thread count; it is recorded but not part of the identity.
