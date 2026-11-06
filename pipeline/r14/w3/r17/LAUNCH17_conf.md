# R17 job 3: simulator CONF launch sequence (R17_PREREG §5/G8/G13), prepared before freeze

On the coordinator's freeze word (winner W = fcabr variant name, FC = its identity commit, N_S, Tier G size, Step 0 list path):
1. `touch r17/FROZEN`; LEDGER line; `python3 -I r17/draw17.py --go --n-s N_S --tier-g G [--also STEP0.json]` (draw17.py 219c4166).
2. `python3 -I r17/make_conf17.py` -> cand15/lists/conf17.json + conf17_windows.sha256, r17/draw/conf17_windows.npz.
   Commit the draw outputs (lists, DRAW17.json, sha files) to claude/r14-w3 BEFORE any confirmation session runs; push the npz alone to
   branch r17-w3-conf17data (file conf17_windows.npz at the root; never the realdash14 tree).
3. Winner rows: one runner session per profile (final_j0, final_j2, none_j0):
   `bash pipeline/r14/w3/r17/runner17c.sh c_win <W> <FC> "<profile>"` (R16 runner prompt, done marker R17_RUNNER_DONE).
   Rows -> branches r17-w3-conf-c_win-<profile>.
4. Comparators locally: `nohup bash pipeline/r14/w3/r17/local_comps17.sh > /tmp/lc17.log 2>&1 &` -> runs/m/r17conf_comps_<profile>.
5. G13: nothing is scored or read until the coordinator unblocks; then `python3 -I r17/conf17_score.py c_win --unblocked`
   -> r17/CONF17_SIM.md/.json (final = evaluator: gate_holds AND secondary_ok, Holm over 10, analysis14 19fbb188 asserted; none descriptive).
Plumbing: make_conf17 checked on a 6+4 window mock tier pair from dev4 (scratch only); conf17_score refuses without --unblocked.
