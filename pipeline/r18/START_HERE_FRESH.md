# START HERE (fresh Claude, new account, Pro plan): R18 re-test of R15, then the final report and paper

Written 2026-11-06 ~21:30Z by the previous coordinator. It assumes you have NOTHING but this repository: no memory of
earlier chats, no access to the previous account's cloud sessions, workers or task board, and a Pro plan's usage
limits. Read this whole file before acting. Times: `date -u` is truth; report times to the owner in UTC+2.

---------------------------------------------------------------------------------------------------------------------

## 0. Which repo, which branch, which files are current

- **Canonical repo for all work since R14: `lFalcoNl/fc-abr-ml`, branch `main`.** (Older origin `ghostCODERWEB/fc-abr`,
  branch `claude/ml-hard-scenarios-t08iad-8shx0j`, is the pre-R14 history; do not develop there unless the owner says.)
  You need read + push access to `lFalcoNl/fc-abr-ml`. If you cannot push, stop and tell the owner (they must connect
  GitHub / install the Claude GitHub App on that repo).
- **Current files (read these, in order):**
  1. this file;
  2. `pipeline/r18/HANDOFF_R18.md` (detailed state and the review fixes, §4 there is the checklist for the freeze);
  3. `pipeline/r18/R18_PREREG.md` (DRAFT, not frozen; you will revise it);
  4. `DECISIONS.md`: the append-only decision log. Read the entries from `2026-11-06 02:55Z` (R15 freeze) to the end,
     and the R16 rules A1–A12 (~17:50Z–18:06Z);
  5. `pipeline/r15/R15_RESULT.md`, `pipeline/r16/R16_RESULT.md`, `pipeline/r17/R17_PREREG.md` (§5, §8, §9 are the
     design R18 reuses), `pipeline/r17/R17_RESULT.md`;
  6. `pipeline/r18/REVIEW_R18_DRAFT_workflow.txt` (verified review findings, already summarised in HANDOFF §4).
- **Historical, NOT current** (do not take state from them): `CONTINUE_HERE.md`, `HANDOFF.md`, `FINAL_RESULT.md`,
  `PROJECT_STATE.md`, `AUTONOMOUS_GOAL.md`, `CONTINUE_RP9.md`, `pipeline/FINAL_REPORT.md`. Their claims (e.g. PREREG4
  sim pass, RP10 browser pass vs six algorithms) are earlier, different studies; the paper must cite them accurately
  and must also report the later failures (RP13 browser FAIL 58/60 on 4,900 windows; R14 did not qualify; R15 browser
  look 1 FAIL 9/10; R16, R17 negative).
- Branches you will need (fetch them: `git fetch origin <branch>`):
  - `claude/r17-kit` (browser kit; ba8ff586 kit, 66af6293 R17 Step 0 output),
  - `claude/r18-kit-wip` (W1's unfinished R18 kit, PRE-FREEZE, NOT REGISTERED): **pushed at 593da638** (from
    claude/r17-kit ba8ff586). Read `README_R18_WIP.md` there first. Done: play14 --order-hash-prefix, materialize
    whitelist, r18_run.sh, r18_tier_convert (+test), r18_report, r18_verdict (+test). NOT done: report/verdict never
    run end-to-end (only syntax + helper tests), sensitivities not coded, tier file names not aligned with draw18,
    HANDOFF §4 fixes not folded in (the README lists these TODOs).
  - `claude/r14-w3` (data draw + simulator scripts). **W3's PRE-FREEZE R18 code is pushed: commit 30da1848,
    `pipeline/r14/w3/r18/{draw18.py, conf_r18.py, README.md}`** (not registered, never run; README = usage, guard,
    parameters as coded, synthetic test, sim-ML equivalence evidence). Also draw17.py 6dc372e0 and
    CONF_SOURCES16.md a3fa477c (the never-read month inventory),
  - `claude/r16-v2` (independent checker's notes CHECKS2.md, incl. §R18-0/1/2).

## 1. The project in one minute

- PhD project (owner: Makohon Pavlo / FalcoN): an ML adaptive-bitrate (ABR) controller for video streaming that must
  beat released ABR algorithms under **pre-registered, blind, single-look** tests, in a simulator built on Puffer
  network traces and in a **real browser** (Chrome for Testing 141 + dash.js 4.7.4 + mahimahi network emulation).
  The Ukrainian paper comes first.
- **R15** = the frozen ML controller: N3c-B3, fcabr config
  `srch_abm_rqbins1_never_j2_k76_r150_fs_swk9.7_rdk0.000529_swr_tbk0.000126_batch`, tree_sha256 `b92fedba…`,
  forecaster R15-0, planning horizon K=76. Never change it.
- **Comparators (arms):** dash.js ThroughputRule ("Thr"), dash.js BOLA, Puffer RobustMPC ("RMPC"), Puffer Fugu.
- **The 10 primaries** (one-sided superiority, ML better), analysis14 at sha 19fbb188, recording-clustered paired
  bootstrap: Yin QoE vs all 4; rebuffer ratio vs Thr, RMPC, Fugu; mean VMAF vs Thr, BOLA, RMPC. BOLA rebuffer and
  Fugu VMAF are descriptive only. 80 secondary cells; `gate_holds` = all 10 Holm-rejected AND `secondary_ok`.
- **Results so far:** R15 simulator CONF passed 10/10 (min z 7.93). R15 real-browser look 1 (reserve_fresh, N=297)
  FAILED 9/10: rebuffer vs Thr tied (z 0.33); all other cells z 6.9–16.1. R16 tried 4 fixes (negative); R17 found the
  targeted stall excess was replay noise (stopped). So R15 is the best controller on QoE and VMAF, but its stall edge
  over ThroughputRule in the browser is unproven.

## 2. What the owner asked for (verbatim, 2026-11-06 ~20:40–20:55Z)

"R15 re-test on never-read data and wrapping up with the final report and paper" · "Run full tests for r15 agains
everyone" · "test must be long and full". That is **R18**: R15's second registered browser look, on never-read data,
against all four comparators, all 10 primaries, plus the simulator CONF on the same windows. Then the final report and
the paper, which report R15's failed look 1 next to R18 whatever R18 shows.

## 2b. Owner amendment (21:50Z): inherit the best design + only-improving fixes

Read `pipeline/r18/R18_CANDIDATE_POLICY.md`. R18's arm = frozen R15 plus at most 2 small off-by-default fixes that
pass a registered do-no-harm screen on burned data; if none passes, R18 tests frozen R15 unchanged. This step comes
after the capacity check and BEFORE the freeze (the frozen identity table names the chosen arm).

## 3. Status at handoff

- Draft pre-registration committed (ef454716) and reviewed by an independent checker (R16-V2: CHECKS2 §R18-0/1/2) and a
  41-agent review. **All findings accepted; none folded into the draft yet.** HANDOFF_R18.md §4 says exactly how.
- **Nothing has been drawn, downloaded or played for R18.** The never-read months are untouched.
- Previous workers (W1 kit, W3 draw/sim, R16-V2 checker, ~45 browser workers) belong to the previous account. You
  cannot message them. Their R18 work is in the repo only if they pushed it (branches above). Rebuild what is missing.

## 4. FIRST: check your capacity, then pick the size (owner decision if it must shrink)

The draft design ("Full") = 4,000 windows × 5 arms = **20,000 real-browser sessions** (~121–126 s each; one browser
worker container runs ~4 lanes ≈ 40 s of wall time per session) ⇒ ~222 worker-hours ⇒ ~90 parallel cloud workers for
~3 h, plus a ~3.3 h simulator ML run. That was sized for the previous account. **On a Pro plan this is very likely not
feasible** (usage limits; the previous, larger account still hit its 5-hour limit with ~90 sessions).

1. Find out what you can actually run: how many parallel Claude Code cloud sessions this account allows, their usage
   budget, and whether one container can run the browser kit (`pipeline/realdash14/runner_setup.sh` needs apt,
   pip, github.com, raw/objects.githubusercontent.com, download.pytorch.org; the draw needs the Puffer data bucket
   storage.googleapis.com/puffer-data-release). Do a 1-window smoke test on a burned window before anything else.
2. Compute the wall time for the options below with YOUR measured throughput and present them to the owner in one
   short message, with a recommendation. **The size must be fixed before the freeze; never after any R18 data.**
   - **Full** (owner's ask): 4,000 windows (2,000 slow + 2,000 normal) × 5 arms = 20,000 sessions.
   - **Two-tier** (R17's design, all 10 primaries kept): Tier S = 2,000 slow windows × {R15, Thr} (P2 only) +
     Tier G = 500 windows (250 slow + 250 normal) × 5 arms (the other 9 primaries; R15 look-1 z values project to
     ≥ 8.9 at n=500) = 6,500 sessions (~3× cheaper).
   - Anything smaller than Tier S = 1,690 slow windows loses the ~90% power target for P2 (see §5); do not go below it
     without telling the owner that P2 would then be underpowered even under the optimistic estimate.
3. If the owner does not answer and Full is infeasible, do NOT freeze a smaller design on your own; wait (owner said
   "long and full"). If Full is feasible, proceed.

## 5. The R18 design you will freeze (summary; full fixes in HANDOFF_R18.md §4)

- **Data:** 10 complete never-read Puffer months (2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2024-02,
  2024-03, 2024-09, 2024-11), first week of each, 200 slow + 200 normal per month (slow = draw14.is_slow, sha 426a8a1d),
  one exact algorithm = W3's draw18.py as pushed (30da1848): month order Random(18), first KEEP_M = 20,000 windows of
  each first week in hash order, 200 slow + 200 normal per month via enrich_select, recordings of earlier lists
  excluded, **several windows per recording allowed (no one-per-recording rule; the bootstrap is recording-clustered,
  so this is valid; state it in the prereg)**, shortfall rule as coded, analysis order Random("18:enrich"), list id
  0..3999. Make the prereg text match the code exactly, recordings disjoint from every earlier list. Seed 18, ONE draw only, the draw
  script refuses without `--go` and `r18/FROZEN`. It is a different population from R15's earlier looks (disclose).
- **Browser:** all arms on every window (Full) in a seeded per-window order sha256("18:"+list_id), blind rows
  (RD14_BLIND=1) with row_sha256, frozen ML identity asserted on every ML row, Chrome/torch identity single-valued.
- **Failures (confirmed by the checker):** HARNESS only on exact pre-playback messages / zero-media-request logs
  (play14 retries in-lane, attempts==3 ⇒ final, complete case, counted, >2% deviation). ARM failures are never
  re-played: a failed **ML** session gets the window's **worst** value across the arms per metric; a failed
  **comparator** session (incl. Fugu "did not finish in 1100 s") gets the window's **best** value; applied to every
  metric before an unmodified analysis14. IDENTITY_FAIL (ML not the frozen tree) voids the worker's slice (re-play
  elsewhere). Sessions never played (container lost) are re-played; the verdict refuses unless every (window, arm) is
  a row or a classified failure. Sensitivities: symmetric worst-arm imputation, look-1 Fugu drop rule, complete case.
- **Bar:** browser QUALIFIES iff gate_holds AND every one of the 10 primaries has analysis14 z ≥ **2.81** (stricter
  than look 1's 2.5 because this is a second look; intersection-union, so P(pass on some look | a primary null)
  ≤ ~0.0062 + 0.0025). Simulator: R15's registered plain CONF procedure (run_screen2, no fidelity profile, one run,
  imod seeds, K76, R15-0, BOLA --bola-fix, Fugu mode-c) on the same windows, gate_holds and z ≥ 4 on all 10. R15
  qualifies only if both pass. One FG.gate call, analysis14 19fbb188, B = 10,000, seed 14050, frozen_n = N drawn.
- **Power (register it):** P2 (rebuffer vs Thr) ≈ 0.90 at 2,000 slow windows if the R16 burned estimate (−0.00301) is
  right, ≈ 0.05 if R15's fresh look-1 estimate (−0.00058) is right. State plainly that P2 may well fail.
- **Wording rule:** on failure write "R15 does not qualify (look 1 failed P2, z 0.33, N=297; R18 failed <cells>)"
  with every cell descriptive; never claim VMAF vs Fugu or BOLA stalls; on pass "R15 qualifies on all 10 registered
  primaries in R18 (browser + simulator), after a failed first browser look (disclosed)".

## 6. Order of work

1. Capacity check + smoke test (§4); owner message if Full is infeasible.
2. Revise R18_PREREG.md with HANDOFF §4 and §5 above; get an **independent review** (a fresh subagent or second
   session that has not seen your reasoning, told to refute) ; fix; then **freeze**: one commit + a DECISIONS.md
   entry "R18 FREEZE" whose header time is the commit time. The freeze commit is the registration.
3. Kit: start from `claude/r18-kit-wip` if it exists, else from `claude/r17-kit` ba8ff586; implement HANDOFF §4
   (five-arm single tier, failure rules, identity, verdict script with the exact bar). Tests on synthetic data and a
   burned-window smoke. Independent check of the kit by a separate session/subagent (the "blind checker" role).
4. Draw script: from `pipeline/r14/w3/r18/draw18.py` if pushed, else adapt draw17.py; commit it; independent check;
   write `r18/FROZEN`; run the single draw; commit list + npz + sha256 (data-only commit onto the kit branch).
5. DECISIONS launch line (kit commit, draw-file sha256s, slice count, workers), then run browser slices and the
   simulator CONF. Track only counts and hashes.
6. Only when both runs are complete: write "R18 verdict unblocked" in DECISIONS, run the frozen verdict, have the
   independent checker recompute with its own code and a tolerance it registered BEFORE unblinding, write
   `pipeline/r18/R18_RESULT.md`.
7. Final report (`pipeline/FINAL_REPORT_2026.md`, update) and the paper (Ukrainian first; drafts under `paper_uk/`,
   `_work/scopus/paper_ua_v2/`, publication plans in `_work/PUBLICATION_PLAN*.md`).

## 7. Rules (binding; the owner set them)

- **Never read sealed or protected data:** reserve_fresh rows, holdout500/holdout14b, stageB500/stageB14,
  windows4_test, the R15-played holdout500/stageB500 rows (permanently SEALED), any CONF rows before a look. Paths
  containing `stagedata`, `results/stage`, `runs/stage` are off limits. Never rerun a sealed look. Never change a
  claim, bar, size or rule after seeing any R18 outcome. Nobody reads R18 outcomes before the unblock entry.
- Option A never-read months stay never-read except for the one registered R18 draw.
- No `git push --force`, no history rewrites; no `pkill -f`/`pgrep -f`; do not modify permissions/settings to get
  around a refusal and do not retry or work around a refused command; no model identifiers in commits.
- Every decision goes into DECISIONS.md (append-only; correct mistakes with a new line, never by rewriting).
- Run autonomously; ask the owner only for genuine owner decisions (size if Full is infeasible; deleting anything;
  anything touching sealed data). Keep usage lean: use small/cheap models for mechanical workers, avoid idle polling.
- Earlier owner preferences: at least 40 workers and parallel sessions when available (on Pro use what is feasible and
  say so); keep a visible status (the old board artifact belongs to the previous account: create your own status page
  or keep `pipeline/r18/STATUS.md` updated).

## 8. Open owner questions inherited (do not act without an answer)

Archiving the previous account's idle sessions and W3's worktree deletion are moot on a new account. Keep/destroy
R16-V's interim files (claude/r16-v scratch) is still open: leave them alone.
