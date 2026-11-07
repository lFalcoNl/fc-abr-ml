# R18 W3 code — PRE-FREEZE, NOT REGISTERED, NOT RUN

These files are **not** the registered R18 draw/CONF code until a freeze commit names them; **no draw, no download, no row** exists. Prereg:
`pipeline/r18/R18_PREREG.md` (v3.1). Branch claude/r18-draw (from claude/r14-w3 30da1848).

## draw18.py (§3 draw; parameterised copy of r17/draw17.py)

THE draw command (coordinator only, after the freeze; FROZEN is written by the coordinator):

    git show origin/claude/r17-kit:realdash14/lists/r17_step0.json > /tmp/r17_step0.json     # the resolved R17 Step 0 list (names-bearing; 10 names, 9 recordings)
    R15_MAIN=/home/user/fc-abr python3 -I pipeline/r14/w3/r18/draw18.py --go --also /tmp/r17_step0.json
    # check first (counts only, no download):  R15_MAIN=/home/user/fc-abr python3 -I pipeline/r14/w3/r18/draw18.py --check --also /tmp/r17_step0.json

`--also` takes the names-bearing `r17_step0.json`; `r17_step0_rp13.json` is index-only (59 bytes, no names) and is covered by the parent
`windows6_rp13.npz` source (d1 resolves it). The R17 Step 0 list is NOT under claude/r14-w1 `realdash14/lists/` (the glob there cannot see it), hence `--also`.

- **Guard:** refuses unless `--go` AND `pipeline/r14/w3/r18/FROZEN`; refuses once `r18/draw/draw18.json` exists; asserts `r17/draw/DRAW17.json` absent.
- **Restart rule (§3):** `DRAW18.json` (month order) is written first. A crash before `draw18.json` exists -> re-run the same command: the order must equal
  `Random(18).shuffle` (asserted), DRAW18.json is reused (derived fields recomputed, `restarts` log appended). `draw18.json` is written last.
- **Pool / parameters:** the 10 Option A months; SEED 18; first week per month; `KEEP_M = 20000` first windows of the week in hash order; every window
  classified on the fly; per month first 200 eligible slow + 200 normal (cross-checked against `draw14.enrich_select`, n = 400).
- **Shortfall (§3), as coded:** pass 1 walks the seeded order over the months' first weeks (next slow windows after their own 200, within the kept 20,000);
  pass 2 walks the seeded order again over full-month extensions (days 08..end, set `r18_YYYY-MMx`), **the short month's own days 08..end included**.
  Still short -> exit with a message that says DRAW18.json (order) remains and no draw18.json/npz/sha256 is written.
- **Sort key (N-20), as coded:** `(seeded month order, extension flag, hash position)`; the prereg sentence says "(seeded month order, hash position)": the CODE
  was left unchanged and the prereg sentence must be amended to "(seeded month order, extension flag, hash position; the first-week windows of a month
  precede its days-08..end extension windows)" (position numbers of the two streams overlap, so the flag is needed for a total order).
- **Outputs (r18/draw/):** `draw18.json` = `{source, n, npz_sha256, windows}`; `draw18_windows.npz`; `draw18_windows.sha256`; `DRAW18.json` incl.
  `natural_slow_share` = slow / classified over the kept 20,000 windows of the ten first weeks (summed over months; counts in `natural_slow_share_counts`).
- **Exclusion sources (N-19):** windows*.npz of R15_MAIN (train6, rp13/rp9 weeks, windows4_dev, windows4_test, ...), cand15/devweek14/browser14 `lists/*.json`
  (incl. confirm14b, holdout14b, stageB14, reserve_fresh, calib/smoke/D300/SEL/conf), `r16/conf_union_recordings.json`, W1 `realdash14/lists/*.json` of
  claude/r14-w1 (the R16 screen lists screen200_* / screen_primary_*; index-only ones resolved by d1 through their parent npz), and `--also` (R17 Step 0).
  **holdout500 / stageB500** have no list file of their own in these sources; they are covered by (i) month-level disjointness (their month 2024-05 is a
  USED_MONTH asserted outside the pool) and (ii) the browser14 lists confirm14b/holdout14b/stageB14 of the same dev weeks. Coordinator: confirm (ii) or give the file.
- **`--check`** prints only `{excluded_recordings_n, sources, months_disjoint_from_used}` plus the d1 per-file counts; no download. It needs the dev box's
  `windows6_rp13.npz` (R15_MAIN=/home/user/fc-abr); on the build container (R15_MAIN without rp13) it stops at d1 with "parent windows6_rp13.npz is not an
  exclusion source" (checked: the failure is that assertion, nothing downloaded). The fetch of claude/r14-w1 needs the ref `origin/claude/r14-w1`.
- **Test:** `python3 -I pipeline/r14/w3/r18/test_draw18.py` (stream/exclusion monkeypatched, real sha-checked draw14, scratch dir): (a) DRAW17 present refuses
  and writes nothing; (b) draw18.json carries n + npz_sha256; (c) crash after the order -> restart reproduces the order and the draw files byte-identically to an
  uninterrupted run, tampered order refuses, re-run after draw18.json refuses; (d) natural_slow_share = kept slow / kept classified; shortfall (one month at
  3% slow) fills 4000 / 2000. The pass-2 extension path is not covered by the synthetic test.

## conf_r18.py (§5 runner) and score_r18_sim.py (sealed scorer)

    python3 -I pipeline/r14/w3/r18/conf_r18.py lists                      # r18/draw/draw18.json + sha -> cand15/lists (sha checked)
    FCABR_PATH=<freeze>/pipeline/r14/fcabr R15_MAIN=/home/user/fc-abr R18C_CONFIG=<freeze config> \
      python3 -I pipeline/r14/w3/r18/conf_r18.py preflight                # 8 SEL windows, frozen R15 via fcabr == committed SEL rows (needs /home/user/sel_windows.npz)
    ... conf_r18.py rows none_j0 K/N [ml|comps|all]                       # one shard K of N per container; default part all; no K/N = all N=4 locally
    ... conf_r18.py count                                                  # counts only
    python3 -I pipeline/r14/w3/r18/score_r18_sim.py --unblocked           # SEALED: needs the DECISIONS header "R18 verdict unblocked" on origin/main

- **Both ML arms** (`r15` = frozen R15, `r18c`) go through `r16/run_fcabr_fid.py ... screen` with the empty profile `r18/none_profile.json` (= fcabr fast-sel,
  imod `i % 5`, one run) on `lists/draw18.json`; R18c config from env `R18C_CONFIG` (default F1 `..._batch_bf0.15_g1.5`; the freeze entry names it; if equal to the
  R15 config only `r15` runs). Rows: `cand15/runs/m/conf_r18_none_j0/<config>.s<K>of<N>.jsonl` (+ manifest). Comparators (Thr + RobustMPC, BOLA `--bola-fix`,
  Fugu mode c) = cand15 `run_screen2` / `r16/run_fugu_c.py`, once, shared by both ML arms. Shards of different N may be mixed in one directory only if windows do not
  overlap in identical content (a duplicate window with different content aborts).
- **Blind:** the runner computes and prints no score; `count` prints counts only.
- **Scorer:** per ML slot writes `gate14/results/R18_CONF_none_<slot>/` (ml = that arm + the same four comparator rows), `score_gate14 --expect-n 4000 --b 10000`
  (analysis14 asserted 19fbb188); sim bar = gate_holds AND min z >= 4. Then the descriptive paired R18c - R15 table (dVMAF, dYin, dRebuffer; pooled / slow / normal;
  recording-clustered paired bootstrap via analysis14.Boot, B 10000, seed 14050; two-sided 95% CI and one-sided 95% bounds) and the "R18c better than R15" label of §4b.3.
  Outputs `r18/CONF18_SIM.json` / `.md`. Tests: `test_score_r18_sim.py` (synthetic random rows, 8 windows, B 200, stand-in dir).
- **Wiring test done (burned SEL, 8 windows, no R18 data):** preflight 8/8 identical; both ML slots x 2 shards wrote 8 rows each. The comparator jobs need the dev
  box's full third_party (dash.js tgz, puffer-models): not available on the build container, so comps were not run there (code path = conf_r15's, unchanged).
- **Runtime (from committed row `secs`, no new measurement):** ML ~1.5 s (SEL, 1200 windows) to ~3.3 s (R15 CONF, 600 windows, 4 shards parallel) per window per
  arm in the cand15 port, i.e. ~0.4-0.9 CPU-h per 1,000 windows per ML arm (~0.1-0.23 h wall on 4 shards); fcabr R15 has identical decisions, R18c (F1 buffer floor)
  is expected within the same range (no figure committed). Two ML arms x 4,000 windows = 3.4-7.4 CPU-h. Comparators ~0.3 s per window together (Fugu 0.25, others <0.05):
  ~20 CPU-min for 4,000 windows.
