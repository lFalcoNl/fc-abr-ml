VERDICT (lens: verdict): NOT READY TO FREEZE

I checked realdash14/r20_verdict.py at 86ab51ae against pipeline/r20/R20_PREREG.md V4. I used a sparse worktree at /home/user/r20_frz_verdict and have since removed it. I read no sealed paths and no pool-month content. I pushed nothing. The refs lf/r20-kit and lf/main were fetched into /home/user/fc-abr and left there.

**What matches the prereg cell by cell**
- **F-slow, 46 cells:** 24 superiority + 22 NI. vs Thr/RMPC/Fugu: 5 superiority + 3 guards each. vs BOLA: stalls NI 0.05. vs Pensieve: switches moved to S1. vs R15: 4 main metrics NI, stalls in S1.
- **Other families:** F-normal has 48 NI cells. S1 has 2 cells, T has 36. Margins: share with a stall 0.02, stalls 0.05, VMAF 0.5, P.1203 0.05, Yin QoE 50; start-up 0.25 s, switches 1.0, VMAF p5 1.0. Tail margins and directions match.
- **Bootstrap:** B 20000, seed 20090, chunks of 500, multinomial default_rng. It is identical to analysis14.Boot (I diffed them). Recordings are resampled within the stratum, and every cell of a stratum uses the same resamples. The recording key `name.split("#")[0]` matches draw20 rec_of.
- **Tests and decisions:** the superiority and NI p formulas, Holm, WON = Holm-rejected and adv > 0 and z >= ZBAR (2.81 / 4.0), and MET = Holm-rejected.
- **Imputation and refusals:** imputation direction per contrast; HARNESS_PERSIST drops the window; a window with no scored arm refuses; the 2 % void rule.
- **Levels and reporting:** SLOW WIN, DO NO HARM, and BIG SUCCESS (best of the 5 released comparators by mean, 20 %, point estimate). Natural mix, sensitivity seeds 20091-20095, cc/sym. N is read from DRAW20_PARAMS (3500/3250/4000/4000). The power_v4.json keys line up with achieved_power.
- **Selftest:** `--selftest` gives SELFTEST PASS (21 synthetic checks; the R19 reproduction was skipped because no R19 report was rebuilt). The committed log pipeline/r20/verdict_selftest.txt shows 25/25 PASS.

**Defects, most severe first**

1. **A superiority cell can be won by silently dropping windows (realdash14/r20_verdict.py:244-247, 264-268).**
   - Why it matters: a missing or NaN metric value on a window whose status is ok is dropped from a superiority cell without any refusal. The completeness check covers NI cells only. Prereg section 3 allows dropping only for HARNESS_PERSIST, so this produces a superiority claim the prereg does not allow.
   - Constructed case (synthetic, null effect, slow stratum): I blanked dashjs_throughput vmaf_mean on the 63 windows where Throughput beat R19n, with status still ok. check_report returns []. The cell goes from adv 0.000, z 0.00, not won to adv +0.117, z 8.93, WON on n=57. Using NaN instead of None on fugu p1203_o46 gives z 11.2, WON.
   - Fix: in run_family, apply the `exp & isnan` refusal to every cell, not only `kind == "NI"`. Also refuse non-finite values in metric() (`math.isfinite`). Add a selftest with a superiority-cell value missing.

2. **Single look is not enforced, and it regresses from R19 (realdash14/r20_verdict.py:502-506).**
   - Why it matters: the marker is checked only inside the caller-chosen `--out`. Nothing checks for the DECISIONS "unblock" line on origin, which prereg section 11 requires before the verdict runs. No marker is committed and pushed before computing. R19 did all of this through pipeline/r19/r19_unseal.py guard() (unblock line, a repo-wide search for earlier outputs, push to claude/r19-unsealed-<kind>).
   - Constructed case: `--mode unseal --out A`, then `--out B` on the same report. Both return 0 and print "slow win True ... big success True".
   - Fix: port r19_unseal.guard as pipeline/r20/r20_unseal.py with:
     - a "R20 <run> verdict unblocked" header line on origin/main DECISIONS;
     - a search for existing r20_verdict.json or markers under pipeline/r20;
     - a commit and plain push of the marker to claude/r20-unsealed-<run>, refusing if that branch exists;
     - a home marker.

     Call it before line 506. Name the marker per run (`R20_UNSEAL_ONCE_MARKER_<run>.json`) so the browser and simulator verdicts do not block each other in one directory. Also list any earlier or aborted markers with their sha, as audit item C2 requires (prereg section 12).

3. **The kit has no R20 report builder for either run, so nothing produces the verdict's input (kit-level; r20_verdict.py:7-9 expects windows.json, scores.jsonl.gz and provenance.json).**
   - realdash14/r19_report.py is hard-wired to claude/r19-* branches and DRAW19. It never writes `env_hardware`, which check_report requires for the browser run (line 434). play20.py writes it per row only.
   - For the simulator there is no scorer or assembler at all: pipeline/r14/w3/r20 has only conf_r20.py and its test.
   - Why it matters: code that sets strata, recordings, failure classes, re-play source and identity would have to be written after the draw. Prereg section 16 then allows changes only as checker-approved defect fixes.
   - Fix: before the freeze, add realdash14/r20_report.py (browser: claude/r20-K, r20R-K, r20H-K; the 7 arms from IDENTITY_R20.json; stratum and month from draw20.json; provenance env_hardware; natural_slow_share from DRAW20.json; draw_files_sha256) and a simulator report or score step (IDENTITY_R20_SIM.json, excluding pensieve_norepl). Test both on the localtest or pilot rows, then pin them in FREEZE_MANIFEST.json (they are not in it now).

4. **The windows are not checked against the registered draw (check_report, r20_verdict.py:414-449).**
   - No launch-line sha check (R19 had `--launch-shas` / launch_mismatch). Stratum labels are not checked against draw20.json, and window ids are not checked for uniqueness.
   - Constructed case: a duplicated window id (window 0 twice, window 1 missing from windows and scores) passes check_report with []. Relabelled strata would also pass.
   - Why it matters: the stratum split decides which family a window feeds.
   - Fix: add `--launch-shas` and require prov.draw_files_sha256 to equal R20_DRAW20_JSON_SHA256 / NPZ. Load draw20.json and require the window set (browser tier for browser, all windows for simulator) and every (i, stratum, month, name) to equal it. Require the ids to be unique.

5. **The "both runs" rule is not encoded (r20_verdict.py:459-461, 513; big_success at 352).**
   - Prereg section 3 / 4.6: any level is claimed only when reached in both runs. The script prints "slow win / do no harm / big success True" from one run; only "R19n wins" carries "(this run)". No step combines the two runs or emits "reached in the browser only" / "reached in the simulator only".
   - Fix: rename the fields to `*_reached_this_run` (big_success too) and say "(this run; a claim needs both runs)" on the print line. Add `--combine BROWSER_JSON SIM_JSON`, which ANDs each level and writes the one-run labels. Also, when the run is void, set big_success_slow.slow_win to False (lines 465-466).

6. **The ARM-failure display required by prereg section 11 is missing, and the accounting hides failures (r20_verdict.py:243).**
   - No per-arm, per-stratum ARM failure rate or >5 % flag is attached to contrasts.
   - When both arms fail, only x_imputed is counted. Constructed: ml and fugu both ARM on window 0 gives acct {'x_imputed': 1, 'y_imputed': 0}.
   - Fix: count x_imputed and y_imputed independently. Add `arm_failure_rate[stratum][arm]` and `over_5pct` to the output and copy the y-arm rate into every cell that uses it.

7. **The imputation pool is not limited to registered arms that played (r20_verdict.py:236, 241-242; check_report 444-448).**
   - `played = scores[i]["arms"]` includes unregistered slots (for example pensieve_norepl or r20) and the score row of an ARM-failed session.
   - Constructed: a failed fugu row plus an unregistered slot with vmaf 999 gives an imputed fugu VMAF of 999, and check_report returns [].
   - In the binding asymmetric policy this only makes things harder for R19n, but it departs from "over the arms that played it" and changes the sym sensitivity.
   - Fix: `played = {s: v for s, v in scores[i]["arms"].items() if s in ARMS and w["arms"][s]["status"] == "ok"}`. In check_report, refuse a score for a session that is not ok, or a score for a slot outside ARMS.

8. **Tail NI cells drop missing values silently (tail_family, r20_verdict.py:294).** `ok = ~isnan(vx - vy)` drops windows that are not HARNESS_PERSIST without refusing. Fix: apply the same completeness refusal as in item 1 before the quantile and mean tail cells.

9. **Selftest gaps (r20_verdict.py:599-603, 553-614).**
   - The "row name r19n" check re-implements the normalisation instead of calling load_report, so it tests nothing.
   - The simulator z bar 4.0 is never exercised.
   - Fix: write the synthetic report to a temp directory and go through load_report and main(--mode verify). Add a case with a superiority cell at z between 2.81 and 4.0 that is won in the browser and not in the simulator. Add regression checks for items 1, 2, 4 and 7.

10. **Stale text (cosmetic, but the file is cited as "implements this file exactly").**
    - Line 45 says "prereg V3".
    - Lines 71-73: REPL_NI is an unused V2 replication constant; delete it.
    - Line 287: the docstring says "r20 ... (42)"; it should be R19n and 36.
    - Lines 347 and 373 say "r20".
    - Line 396 says power_v3.json; the file used is power_v4.json.

Scratch scripts that reproduce cases 1, 2, 3, 4 and 7 and the double unseal: /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/frzv/adv.py and /tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/frzv/twice.py. Run them with /home/user/r20_kit_venv/bin/python -I against a checkout of 86ab51ae at /home/user/r20_frz_verdict (the path is hard-coded in the scripts).

=====

VERDICT (draw lens): NOT READY. The algorithm is correct. The blocker is that the frozen synthetic test fails at 86ab51ae. Three guard hardenings belong in the same edit, because draw20.py cannot change after registration.

What I did: sparse worktree /home/user/r20_frz_draw at 86ab51ae, now removed. I read nothing on the forbidden paths and no trace content of the pool months. I pushed nothing, ran no draw, and never computed the seed-20 order.

CHECKED AND CORRECT
- `draw20.py --check` passes: pool_months_n 8; used sources: R19 draw months 10, R19 substitutes 0, 2025-08 (dry run) 1, R20-ruled months 2. All PINS20 and PINS19 match.
- Pool: the 21 R19 pool months minus the 10 R19 draw months (DRAW19 has no substitutions), minus 2025-08, minus 2025-03 and 2026-10, gives 2025-01, 2025-11, 2026-01, 2026-03, 2026-04, 2026-05, 2026-07, 2026-08. This equals prereg §2, the LISTING20 pool and DECISIONS 2026-11-13 03:02.
  - 2026-01 was an R19 reserve month but was never substituted in, so it is never-read (FRESH_DATA §7/§8).
  - Pensieve was trained on 2022-01 windows (DECISIONS 05:59), a month in D19.USED_MONTHS.
  - The R20 pilots used only R19 windows.
- Recording exclusion: draw18 (3,625 recordings) plus draw19 (5,139), both sha-pinned.
- Seed 20 (shuffle "20:enrich", sets "r20_"). n_months 8, n_reserve 0, KEEP_M 60000, natural-share prefix 20000. Sizes 4000/4000 simulator and 3500/3250 browser match prereg V4 §2 and §9.1.
- Strata and quotas: the same draw14.is_slow (sha 426a8a1d, HASHES14 check). The rule "first quota per stratum in hash order" is R19's; quota() gives an equal 500/500 per month, like R19's fixed 300/300. Shortfall passes, the reserve rule and restart order match draw19.py line for line, and the enrich_select cross-check is kept.
- Browser tier is a subset of the simulator windows by construction and asserted (nb == cap_b). Per month it takes 438/437 slow and 407/406 normal, then fills in (month, extension, hash) order, as prereg step 5 says.
- REGISTERED guard rejects: absent file, short sha, unknown commit, non-ancestor, tag mismatch, prereg missing, draw20.py or params changed.
- Freeze guard requires rc 0 and MATCH. The live `--check-listing` MATCHES LISTING20.json (sha 1dbe1584...). `--feasibility` reproduces FEASIBILITY20.json byte for byte: FEASIBLE, at least 1,836 slow per month against a quota of 500.
- Draw-group files hash to the FREEZE_MANIFEST values.
- The month order is written to DRAW20.json before any download.
- With 0 reserves, an unreadable month or a remaining slow shortfall causes a SystemExit and no draw20.json is written.
- The npz is deterministic. npz and draw20.json sha256 are recorded in DRAW20.json and in the .sha256 files.
- No outcome-dependent choice is possible in the code: listing pinned, order seeded, ties by hash.

DEFECTS
1. [BLOCKER] pipeline/r20/draw/test_draw20.py:119-121 — the test fails at the candidate (`AssertionError: expected a refusal`).
   - Why: since the prereg merge (1351cce9), HEAD contains R20_PREREG.md and identical draw20.py and params. HEAD is therefore a valid registered commit and the expected refusal never happens. KIT_README.md:33 and selfcheck claim TEST_DRAW20_OK, so the frozen kit carries a failing self-test.
   - Fix: build the negative case in the scratch clone instead of using HEAD. After line 141 add a commit that removes the prereg:
     `g("rm","-q","--cached",D.PREREG_REL); g("commit","-q","-m","no prereg"); nop=g("rev-parse","HEAD")`
     then assert `refuse(lambda: D.registered_guard(<file naming nop>))` contains "absent from the registered commit". Or point line 119 at a fixed pre-prereg commit such as 922c0e3d.
2. [BLOCKER, same test] test_draw20.py:140 — `git commit` exits 1 (CalledProcessError).
   - Why: the clone's files are now identical to HEAD, so there is nothing to commit.
   - Fix: `g("commit","-q","--allow-empty","-m","scratch prereg")`. Also pass `-c commit.gpgsign=false` in `g` at line 134, because commit.gpgsign=true is set globally here.
   - Result: with fixes 1 and 2 applied locally, the whole test passes (TEST_DRAW20_OK): guards, outputs, restart byte-identical, shortfall passes 1 and 2, reserve rule.
3. [SHOULD FIX BEFORE FREEZE] draw20.py:184 — the registered guard compares only draw20.py and DRAW20_PARAMS.json with the registered commit.
   - Why: freeze_guard (:193) checks the tree against the current FREEZE_MANIFEST.json, which can itself be regenerated after registration. EXCLUDED_MONTHS_R20.json (which sets the pool and hence the order), LISTING20.json, R20_PREREG.md and the manifest could change after registration, consistently, and both guards would still pass.
   - Fix: `for rel in (SELF_REL, PARAMS_REL, "pipeline/r20/FREEZE_MANIFEST.json", "pipeline/r20/draw/EXCLUDED_MONTHS_R20.json", "pipeline/r20/draw/LISTING20.json", PREREG_REL):`. REGISTERED names the freeze commit (prereg §13.4), which contains all of these. Add a test case: modify the manifest in the clone, expect a refusal.
4. [SHOULD FIX] draw20.py:125 and :140 — the pool is not pinned to exactly 8 months.
   - Why: a missing EXCLUDED_MONTHS_R20.json silently becomes an empty set, and `len(pool) < need` refuses only a pool that is too small. A 10-month pool would sample 8 of 10, including 2025-03 and 2026-10. Today the LISTING20 pool comparison and the manifest catch this, but prereg §2 says "the pool is exactly 8 months" and the tool should assert it.
   - Fix: make EXCL20 mandatory (`raise SystemExit` if absent) and use `if len(pool) != need: raise SystemExit(...)`.
5. [SHOULD FIX] draw20.py:301-305 — on restart, the record copies old["params"], "per_month", "n_sim" and "keep_per_month".
   - Why: the prereg step 4 path (stop, size amendment, re-registration, restart) would leave DRAW20.json reporting the old sizes while the draw uses the new ones.
   - Fix: copy only seed, order and utc_order_written. Rebuild params, per_month, n_sim and keep_per_month from the current p, and append the old values to a "params_history" list in the restarts log.
6. [MINOR] draw20.py:19 — the docstring of the frozen tool still says "simulator 8,000 slow + 4,000 normal, browser 3,250 + 2,000 ... (prereg V3.2)".
   - Fix: "simulator 4,000 slow + 4,000 normal, browser 3,500 slow + 3,250 normal, KEEP_M 60,000 (prereg V4)".
7. [MINOR] draw20.py:373-386 — prereg step 4 says every shortfall step is logged in DRAW20.json, but this does not hold if a crash interrupts the passes.
   - Why: pass-1 and pass-2 entries are not written until the end, and NoChunks during the pass-2 extension stream is not caught.
   - Fix: `rec_path.write_text(...)` after each extra, and wrap `eligible(month, 1)` in try/except NoChunks that writes the record and raises SystemExit.
8. [MINOR] draw20.py:105-107, 132, 356, 410-413 — the guards and final checks are `assert`s, which are disabled under `python -O`.
   - Fix: replace them with explicit `raise SystemExit`, at least params(), pool20 and the final N/browser/disjointness checks.
9. [MINOR, test coverage] test_draw20.py — freeze_guard and main(guards=True) are never exercised (guards=False bypasses both), and the final shortfall refusal (short > 0) is not tested.
   - Fix: run main(guards=True) once in the scratch clone with a REGISTERED and a stub manifest check, and add a case where every month and extension share is near 0, expecting the refusal and no draw20.json.
10. [MINOR, docs] pipeline/r20/KIT_README.md — two stale passages.
    - :50 still says "name the final r20 overlay (if not r20b_5) ... commit FROZEN", but R20b was dropped and draw20 checks no FROZEN marker; prereg §13 relies on the freeze commit plus REGISTERED.
    - :29 says enrich_select is used alone not because the strata are unequal, but they are now equal (4000/4000).
    - Fix: align both with prereg §13 and V4.
11. [MINOR] draw20.py:231 — feasibility reads pipeline/r14/w3/r19/LISTING19.json, which is neither in PINS20 nor in the manifest.
    - Fix: add it to make_freeze_manifest.py GROUPS["draw_inputs_pinned"].

AFTER THE EDITS
- Re-run `python3 -I pipeline/r20/draw/test_draw20.py` and confirm TEST_DRAW20_OK.
- Regenerate pipeline/r20/FREEZE_MANIFEST.json (the draw20.py, test and README shas change) and confirm `--check` prints MATCH.
- Then freeze. DRAW20_PARAMS.json, EXCLUDED_MONTHS_R20.json, LISTING20.json and FEASIBILITY20.json need no change.

=====

VERDICT (lens: browser run path and blindness): NOT READY TO FREEZE

I reviewed commit 86ab51ae in a sparse worktree at /home/user/r20_frz_run, which I have since removed. Nothing was pushed or drawn. I opened no sealed path and no pool-month trace content. One thing first: the branch claude/r20-kit has moved on to fc5f1f09 ("candidate 2", prereg V4.1). That commit descends from 86ab51ae and only changes R20_PREREG.md and FREEZE_MANIFEST.json, so every defect below is still present at the new tip.

WHAT PASSED
- `make_freeze_manifest.py --check`: FREEZE_MANIFEST MATCH, exit 0. `--status`: 281 files, 0 missing.
- `r20_kit_identity.py`:
  - `--arms` returns the 7 arms (ml, r15, dashjs_throughput, dashjs_bola, robustmpc, fugu, pensieve); `--pending` is empty.
  - `--check-frozen`: FROZEN OK (ml 4c6f982ecdcc, r15 b92fedbae67c).
  - `--candidate-overlay`: null.
  - Pensieve actor sha256 is 8c4672d4…, the adapter 669d7abf… and the meta 6aa0568b… all match the table.
- IDENTITY_R20_SIM: the Pensieve sim_adapter sha is e6171b16… and its tree_sha256 recomputes to 868d2b31…, both matching. pensieve_norepl uses actor 6ff060fa…, which matches its meta, and it is wired through extra_keys.
- `r20_harness_check.py`: only decider14.py and session.py changed; nothing unexpected.
- `test_fcabr_accel.py`: FCABR_ACCEL_IDENTITY_OK (800 batches, 155,056 elements, bitwise equal) under numba 0.61.2 and numpy 2.2.6. `install()` raises if the kernel differs, so the decider will not start; the lane dies, play20 calls `os._exit(3)` and the run prints R20_RUN_FAILED. It refuses as intended.
- `test_conf_r20.py`: UNIT_OK.
- Arm order: `r20_slices.hash_order` takes the sorted slots and shuffles them with a seed of sha256("20:"+id). It is deterministic and the same for re-plays.
- Warm-up runs for every arm when RD14_WARMUP=1. R20_WARMUP=0 is refused outside local-test mode.
- Rows carry kit_sha, slice_sha256, ml_configs, env (Chrome/torch), env_hardware, warmup_on, candidate_overlay=null, and per arm the warm-up record with fcabr_accel (module sha, numba version). ML slots also carry tree_sha256 and config; Pensieve carries weights_sha256.
- Blind mode removes the summary from rows and from the log.
- The completeness checker reads only i, rep, order and error/harness_error.

DEFECTS

1. [BLOCKER] Nothing in the frozen kit builds the verdict's input for either run.
   - Where: realdash14/r20_verdict.py:415-450 (check_report) needs DIR/windows.json, scores.jsonl.gz and a provenance.json containing verdict_input, arms, env_values, env_hardware, identity_table.ml.tree_sha256 and natural_slow_share.
   - No R20 tool produces these. realdash14/r19_report.py is hard-wired to the r19/r19R/r19H prefixes, IDENTITY_R19.json and draw19, and it is not in the R20 manifest. pipeline/r14/w3/r19/score_r19_sim.py, the R19 simulator scorer, is not adapted to the R20 row keys and is not pinned either.
   - Why it matters: the step from rows to report decides failure classes (ok / ARM / HARNESS_PERSIST / IDENTITY_FAIL), which branch each window is taken from, de-duplication of re-plays and reassigned slices, and how simulator rows map to metrics (released_robustmpc→robustmpc and so on). All of that changes outcomes, and none of it is frozen. The browser verdict refuses anyway without env_hardware in the provenance.
   - Fix:
     - Port r19_report.py to realdash14/r20_report.py: PREFIXES ("r20","r20R","r20H"), r20_kit_identity as the identity source, draw20.json, the 7 arms. It must copy env_hardware and kit_sha from the rows into the provenance, write identity_table and natural_slow_share (from DRAW20.json), and keep R19 K1, DUP_POLICY=first and IDENTITY_FAIL.
     - Port score_r19_sim.py to pipeline/r14/w3/r20/score_r20_sim.py: keys from IDENTITY_R20_SIM, with pensieve_norepl output as descriptive only.
     - Test both on synthetic data, add both to GROUPS in make_freeze_manifest.py, regenerate and re-check.

2. [BLOCKER] FREEZE_MANIFEST leaves out the simulator engine and models that R19 pinned.
   - Where: pipeline/r20/make_freeze_manifest.py:18-50. R19's group w3_copied_from_r18_draw (159 files) was dropped. Unpinned now:
     - pipeline/r14/w3/sim14/{sim14,dashjs14,firstdl14,candidate14,score14}.py and sim14/frozen/*
     - sim15/{sim15,settings15,score15,score_main,onscreen}.py and sim15/metrics_main/*
     - cand15/{screen,run15,candidate15,abandon15,rcabr15*,fcf1_15,stage0}.py
     - progF/lc/models/r150/{rc8_lc_s0-4.pt,rq_map.json,…} and progF/f1/*
     - r16/profiles/*, recal15/*, released_l14/*, ladder14/*
   - Why it matters: conf_r20.py:212 and sim_adapter.py:29-31 pass progF/lc/models/r150 as --fc-dir and --rq-map, and run_screen2.py and run_pensieve.py import screen, run15, sim15 and sim14. Every simulator arm's outcome depends on these files, yet they can change after the freeze while `--check` still says MATCH.
   - Fix: add the group "w3_engine": the file list of pipeline/r19/W3_COPY_MANIFEST.json, as R19's generator does, plus pipeline/r14/w3/r19/score_r19_sim.py or its R20 successor. Regenerate the manifest.

3. [HIGH] FREEZE_MANIFEST leaves out code that the browser decider imports for the Pensieve and released arms.
   - Where: realdash14/decider14.py:172-195 and realplayer13/control.py import abr.config, abr.eval.simulator (PlayerState, build_state), abr.policy.lcb from abr_v2/src, and p4.sim_config from pipeline/p4.py. r20_run.sh:59 puts abr_v2/src on PYTHONPATH. None of these files is in the manifest, and the fcabr frozen check does not cover them.
   - Why it matters: Pensieve's state vector and ladder, and the released arms' MeasuredSession, are built by this unpinned code.
   - Fix: add DIR_GROUPS "abr_v2_src": "abr_v2/src" and the file "pipeline/p4.py". Also add "third_party/itu_p1203": score_rows.py:21 uses it to compute P.1203 O.46, a primary metric, and it is not pinned. Regenerate.

4. [HIGH] Re-play and source rules in realdash14/r20_complete.py differ from R19.
   - Where: r20_complete.py:94-96 and 113-118.
   - Replay candidates are every window that is not complete, which includes windows with an arm_error. R19 never re-plays an ARM failure, and prereg §11 says only never-played sessions are re-played.
   - The source chosen for a window is "the first complete row in the order r20, r20R, r20H". So a window with an ARM failure on r20 that later comes back clean on r20R or r20H is replaced. That is selection driven by outcomes: ARM failures are the 1100 s timeouts seen on slow windows in pilot 2, and they should be imputed per contrast.
   - Never-played windows of a slice that pushed no rows go to "unassigned.json". The RUN_WORKER §D procedure (`r20_run.sh S W` with a numeric S) cannot play that file.
   - Fix:
     - Replay candidates = best state in {never_played, missing_arm} only.
     - Source = the first branch in the order r20, r20R, r20H holding a row with every arm present, whether as a result or a classified error (R19 K1).
     - Work out jobs_of from r20_slices.split(expected(...), W) instead of from pushed rows.
     - Correct the docstring (lines 10-13) and RUN_WORKER.md §D to match.

5. [HIGH] Reassigned slices replay windows that were already played.
   - Where: pipeline/realdash14/r20_run.sh:54 and realdash14/play20.py:87-98. RowSync restores rows only from claude/r20R-K, so a reassigned slice plays every window of slice K again, including windows already rowed on claude/r20-K. Together with defect 4, the second play can replace the first.
   - Fix: when BR=r20R, read the (i,rep) set from origin/claude/r20-K's realdash14/runs/r20/r20-K.jsonl and pass it to r20_slices.py as an exclusion (new --exclude-rows option), so only unplayed windows are reassigned. Alternatively, allow REASSIGN only for slices with zero rows, and state that in RUN_WORKER.md §C.

6. [HIGH] A worker can report R20_RUN_DONE while its rows never reached origin.
   - Where: r20_run.sh:63-65 checks only the local rows file. A push failure in play20.py:134 ("row push failed (rows stay local)"), including on the final tick(last=True), still ends in R20_RUN_DONE, and the container is then thrown away.
   - Fix: before printing DONE, run `git fetch origin claude/$BR-$K` and `r20_complete.py --jobs "$JOBS" --rows <(git show FETCH_HEAD:realdash14/runs/r20/$TAG.jsonl)`. Print DONE only if both the local and the remote check pass; otherwise print R20_RUN_FAILED "rows not on origin".

7. [MEDIUM] The accel setup silently changes numpy and always reports success.
   - Where: pipeline/realdash14/r20_accel_setup.sh:6-7.
   - runner_setup.sh:55 pins numpy==2.5.3. Installing "numba==0.61.2 llvmlite==0.44.0" with dependencies makes pip downgrade numpy to 2.2.6 (a pip dry-run confirms this). numba 0.61.2 refuses to import with numpy 2.5 ("Numba needs NumPy 2.2 or less").
   - So every arm runs on a numpy that differs from R19 and from runner_setup's pin. This is not recorded: env_identity has Chrome and torch only, env_hardware has no numpy.
   - Line 7 runs `python3 test_fcabr_accel.py | tail -1` under `set -e` with no pipefail, so a failed identity test still prints "R20 accel OK", which RUN_WORKER step 3b accepts.
   - Fix:
     - Install the declared environment explicitly: `pip install numba==0.61.2 llvmlite==0.44.0 numpy==2.2.6`.
     - Replace line 7 with `OUT=$(cd abr_v2 && PYTHONPATH=... python3 ../realdash14/tests/test_fcabr_accel.py) && echo "$OUT" | grep -q FCABR_ACCEL_IDENTITY_OK || { echo "R20 accel FAILED"; exit 1; }`.
     - Add numpy.__version__ to play20.env_hardware(), and have r20_run.sh refuse unless numpy==2.2.6 and numba==0.61.2.
     - Disclose numpy 2.2.6 (R19 ran on 2.5.3) in KIT_README and the prereg.

8. [MEDIUM] r20_run.sh trusts whatever FREEZE_MANIFEST.json sits in the tree.
   - Where: r20_run.sh:33-34. It checks only that pipeline/r20/REGISTERED exists, then compares the regenerated manifest with the manifest file in the working tree. A later commit that edits code and rewrites the manifest still gives MATCH. Only the coordinator's kitsha protects the run.
   - Fix: parse REGISTERED as draw20.py does (prereg_commit <sha>), require `git merge-base --is-ancestor <sha> HEAD`, and require `git show <sha>:pipeline/r20/FREEZE_MANIFEST.json` to be byte-identical to the file in the tree before running `--check`.

9. [LOW] One environment variable can turn off the latency kernel in the confirmatory run.
   - Where: r20_run.sh:17 uses `RD14_FCABR_ACCEL=${RD14_FCABR_ACCEL:-1}`, so RD14_FCABR_ACCEL=0 in the environment disables the kernel and changes browser timing.
   - Fix: outside R20_LOCALTEST, force `export RD14_FCABR_ACCEL=1`, or refuse when it is set to anything else.

10. [LOW] A failure check that can never fire.
    - Where: r20_run.sh:43. `export R20_CANDIDATE_OVERLAY=$(...) || {...}` takes its exit status from export, so the `||` branch never runs. Lines 41-42 have no check at all.
    - Fix: assign first (`CO=$(python3 -I realdash14/r20_kit_identity.py --candidate-overlay) || { echo ...; exit 1; }`), then export. Do the same for lines 41-42.

11. [LOW] One damaged row line stops resuming for good.
    - Where: play20.py:225 does `json.loads` on every line of the local rows file. If a kill mid-write leaves a truncated last line, the resume raises ValueError, which is not caught. Every rerun then fails the same way, and the worker reports "stuck".
    - Fix: skip a final line that does not parse and truncate the file to its last complete line (the logs .gz needs the same treatment), or rebuild the file from the branch tip.

12. [LOW] A later merge of the simulator rows would break the manifest check.
    - Where: make_freeze_manifest.py:49 makes DIR_GROUP sim_preflight_dev_rows = pipeline/r14/w3/cand15/runs/m. That is also where SIM_SHARD step 5 commits the R20 simulator rows (conf_r20_none_j0). If those rows are ever merged onto the branch where `--check` runs (replays, verdict), the check reports DIFFERS.
    - Fix: list the three dev-row directories explicitly (conf_r18_none_j0, conf_r19_r19n, sel_s2d_r150k76) instead of the whole runs/m tree.

Blindness: no breach found in the run path. Error text and error counts only are printed; rows hold no summary; the per-decision dec logs and the event-log .gz are pushed as in R19 and are covered by the worker rule against reading them.

Cleanup: I removed /home/user/r20_frz_run and the numba/numpy installs in the scratchpad. The only leftover is an untracked .git-sparse file in /home/user/fc-abr, which can be deleted.