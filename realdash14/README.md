# realdash14: dash.js harness (W1) - checkpoint 2026-11-04 (owner pause)

Every arm plays through the same unmodified dash.js 4.7.4 (third_party/dashjs, MANIFEST.json: sha256, upstream-diff test) in Chrome for
Testing 141.0.7390.37 (pipeline/r14/browser/fetch_chrome.sh) over mahimahi, on the official H.264 r14-media (branch r14-media).
Arms: dashjs_throughput, dashjs_bola (native, ABRStrategy only); robustmpc, fugu (Puffer released code via the C++ I/O-only shim,
custom ABR rule + decision service, no abandonment); ml (same path; its own custom abandon rule; nets still on the OLD ladder =
UNCALIBRATED on the new media until W3 delivers). Event log = pipeline/r14/metrics/EVENT_LOG_FORMAT.md (+ `buffer_s` per segment_loaded).

## State
- Done: harness, selfcheck (all 5 arms), 8-window smoke, scorer wiring (score_rows.py -> W2 score_session), ssim_table.json, replay parity.
- Replay parity (in-harness decisions vs fresh offline session on the recorded inputs, incl. recorded TCP_INFO): 4 windows:
  Fugu 299/299, ML 270/270 + 24/24 abandon checks, RobustMPC 265/265: 0 disagreements (replay_parity.py).
- RobustMPC investigation (closed): earlier 0.8 % replay gaps came from MY staging bug: /dev/shm/rp/media14 kept a stale copy of the
  locally REBUILT media and its media_spec.json (different bytes/SSIM from the official r14-media). harness14.stage() now verifies every
  staged file against vmaf_table.json sha256 and the spec sizes against the served files, and always refreshes media_spec.json.
  => every run made BEFORE this fix (smoke8b etc.) served the wrong (rebuilt) segments: discard them. Only runs after commit of this
  README are valid.
- dash.js default fastSwitchEnabled re-downloads buffered segments on upward switches (all arms). Kept (unmodified default); decisions
  count only first downloads of an index; score_rows.py scores the last download per index and reports redownload_bytes.
- Not done: pilot (200-300 windows x 5 arms), LEDGER hypothesis/dev_result, launch kit M=50 (runner_setup.sh is a draft, selfcheck not yet
  run through it end to end), analysis14 on pilot rows.

## Resume (fresh machine)
    sh pipeline/realdash14/runner_setup.sh          # packages, mahimahi, media (r14-media), Chrome for Testing, shim build, selfcheck
    cd abr_v2 && export RD14_MEDIA=/home/user/r14official PYTHONPATH=$PWD/src:$PWD/../pipeline:$PWD/../pipeline/r14
    # media_spec.json must be in $RD14_MEDIA: cp ../realdash14/media14/media_spec.json $RD14_MEDIA/
    python3 ../realdash14/harness14.py selfcheck
    # smoke (8 windows x 5 arms, ~25 min on 4 CPUs); ONE run at a time (sockets /tmp/rd14_decider*.sock, port 8800 are shared)
    RD14_CHECKLOG=/tmp/chk python3 ../realdash14/play14.py --week rp9 --windows <json list of indices> --tag smoke --lanes 4 --outdir /tmp/runs
    python3 ../realdash14/score_rows.py /tmp/runs/smoke.jsonl
    RD14_MEDIA_SPEC=$RD14_MEDIA/media_spec.json python3 ../realdash14/replay_parity.py /tmp/chk      # must print DISAGREEMENTS 0
    # then analysis: python3 pipeline/r14/w4/analysis14.py <smoke.scored.jsonl>   (branch claude/r14-w4)
Before any restart: no stale processes (ps for play14/decider14/server14/mm-link/session.py; kill by PID), port 8800 free.
Slices for worker sessions: play14.py --slice k/N.


## Scorer rule (review fix 2, DECISIONS 17:20Z) - what is scored

`score_rows.py` scores each session from its event log with `pipeline/r14/metrics` (main, MANIFEST.sha256) after crediting, per segment, the copy that was
**actually on screen** (`onscreen.py`, shared with sim15). dash.js fast switch (the default) re-downloads buffered segments; each segment's copies are
timed against the playhead rebuilt from `first_frame` and the `waiting`/`playing` events (matches `session_end.media_time_s`).
- **Primary (time-weighted):** `vmaf_mean`, Yin bitrate term (q = nominal ladder rate of the rung on screen, 17:20Z item 6), `yin_qoe_vmaf`, `ssim_db_mean`,
  `puffer_objective`: every copy is weighted by the seconds it was shown. Yin / Puffer **smoothness** and the **whole-segment features (P.1203 O46, switch
  counts, worst-switch step) use the per-segment DOMINANT copy** (the copy shown longest; P.1203 and switch counters take one rendition per segment). `redownload_bytes` /
  `total_bytes` are taken over the unfiltered log (every download).
- **Sensitivities (registered):** `*_strict` (the copy present when the playhead reached the segment; a later replacement gets no credit) and `*_lastdl`
  (the legacy last-download rule; reproduces the pre-fix scores exactly), plus `yin_qoe_bitrate_twsplit` (mid-segment switches counted as switches).
- Also reported: `stall_in_replacement_s` (stall seconds overlapping an in-flight replacement download), `replacement_downloads`, `first_rung`.
- Final-run workers push rows + hashed event logs only (`RD14_BLIND=1`); `launch/merge_score.py --from-logs` verifies `row_sha256` and scores centrally.
PREREG note (for W4c): "Primary VMAF / Yin-bitrate / SSIM terms are time-weighted over the copy on screen; switches, P.1203 and Yin smoothness use the per-segment dominant copy; strict and last-download rules are registered sensitivities."
