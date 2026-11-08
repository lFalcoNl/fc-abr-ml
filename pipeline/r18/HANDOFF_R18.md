# HANDOFF: R18 (full, blind re-test of frozen R15) → the next coordinator session

Written 2026-11-06 21:15Z by the outgoing coordinator (session_01N7LgNujEPt2h6HbLCt3xfW). Repo: lFalcoNl/fc-abr-ml,
branch main (local work branch main-fix; push with `git push https://github.com/lFalcoNl/fc-abr-ml.git HEAD:main`).

## 1. Where things stand (one paragraph)

R15 (frozen N3c-B3, tree b92fedba) is the project's final controller. It passed the simulator CONF 10/10 (min z 7.93)
but its first real-browser look (reserve_fresh, N=297) failed 9/10: rebuffer vs ThroughputRule tied (z 0.33). R16
(4 variants, negative) and R17 (stopped at Step 0: the targeted stall excess was replay noise) are closed. **The owner
then decided (DECISIONS 20:50Z entry, verbatim quotes there): re-test R15 on never-read data, "full tests against
everyone", "long and full", then the final report and paper.** That is R18. **State now: DRAFT pre-registration
committed (ef454716, pipeline/r18/R18_PREREG.md), reviewed, NOT frozen. Nothing drawn, downloaded or played.**

## 2. Your immediate job (in order)

1. **Revise R18_PREREG.md** with the review findings (§4 below), then freeze it (one commit + DECISIONS "R18 FREEZE"
   entry whose header is the commit time). The freeze commit is the registration; ef454716 has no standing.
2. Send the freeze commit to W1, W3 and R16-V2 (§3). W1 builds claude/r18-kit (ETA ~90 min); W3 commits draw18.py +
   conf_r18.py; R16-V2 signs off the kit and draw18 and registers its verdict tolerance.
3. Write `r18/FROZEN` only after kit + draw18 sign-off. W3 runs the single draw (seed 18), commits list + npz + sha;
   R16-V2 re-checks disjointness. Data-only commit of the tier files onto claude/r18-kit (R16-V2 checks the diff is
   data-only).
4. Launch line in DECISIONS (kit commit, both draw-file sha256s, slice count N, slice→worker map), then dispatch to
   ~90 workers (§3). Sim CONF runs in parallel at W3.
5. Track completeness by row counts/row_sha256 only. Nobody reads outcomes until both runs are complete and you
   write "R18 verdict unblocked". Then W1 verdict + R16-V2 independent recompute → R18_RESULT.md, DECISIONS, board.
6. Final report (task M6: pipeline/FINAL_REPORT_2026.md exists — update) and the paper (Ukrainian paper first;
   publication package task). Both R15 looks + R18 + R16/R17 negatives are reported, whatever R18 shows.

## 3. People / sessions (send with mcp claude-code-remote send_message)

| Role | Session | Notes |
|---|---|---|
| W1 (browser kit, verdict) | session_01DiwyE2XRVe9BGL64DKtF3w | Sent R18 scoping (20:43Z): plan r18_run.sh / converter / retry / r18_report.py / r18_verdict.py; per-session ~121–126 s, ~40 s/session/worker at 4 lanes → 20,000 sessions ≈ 2.5 h on 90 workers (+setup, re-plays: plan 3–3.5 h). Waiting for freeze; kit stays local until then. W1's box once held sealed holdout500/stageB500 rows → the verdict must run in a fresh checkout with sealed_guard (see §4 H). |
| W3 (draw, sim CONF) | session_01DiwyE4e6dnFJUcwPwZBN52 | Wrote r18/draw18.py and r18/conf_r18.py locally, NOT committed (20:45Z message). Asked which sim evaluator is binding (answer: plain, §4 B2). ML sim ≈ 3.3 h per profile on a 4-shard runner; comparators local ~15 min. Disk 2.8 GB. Asked earlier for OK to delete 2 clean worktrees (/home/user/fc-abr-w3l34, /home/user/fc-abr-w3b, ~270 MB): owner has not answered; allow only LEDGER-listed re-downloadable deletions. |
| R16-V2 (blind checker) | session_01DiwyE3wfn7jZADxLFEzqac | Draft review = claude/r16-v2 CHECKS2 §R18-0/1 (6c4fe69b): B1–B3 blocking, S1–S8 should-fix (§4). Will sign off kit, draw18, register tolerance after freeze. |
| W6 (variants) | session_01DiwyE2DFbm52mogS76upxj | Not needed for R18 (no model change). |
| R17 workers (45, haiku) | pipeline/r18/handoff/r17_worker_ids.json (K → session) | Fresh containers from claude/r17-kit (sealed paths removed). Setup-ready list in handoff/r17_worker_state.json (36 listed + #40 reported ready 20:36Z; #31 failed setup; #19 classifier-blocked once). Idle. Must re-run sealed_guard on r18-kit before playing (S8). |
| Fresh workers | create ~45–50 more with mcp create_session from claude/r18-kit; prompt template handoff/r17_worker_prompt.txt (adapt to r18) | Target ~90 playing + ~10% spare. |
| R16 workers (45) | scratchpad ids.json (old) | **Never use for R18** (held R15 stage data). Idle; archiving awaits owner. |

Board (task manager): https://claude.ai/artifact/4c8Qz8jvh9SYkaQUCU1coV — db docs `meta/board` (v33) and
`tasks/r18` (v1). Update with ArtifactData (pin if_version). Times are reported to the owner in UTC+2.

## 4. Review findings to fold in before freeze

Sources: R16-V2 CHECKS2 §R18-0/1 (claude/r16-v2 6c4fe69b) and a 41-agent adversarial review (4 lenses + skeptics),
verified findings in pipeline/r18/REVIEW_R18_DRAFT_workflow.txt. Outgoing coordinator's resolutions:

- **B1 failure rules (blocking; the asymmetric imputation below is CONFIRMED by R16-V2, CHECKS2 §R18-2, claude/r16-v2 1f190676).** Carry the 18:06Z classification exactly: HARNESS only on exact pre-playback
  messages or a zero-media-request log; "player error"/"produced no result" = ARM unless the log proves zero
  requests; anything else UNCLASSIFIED → report refuses. play14 already retries HARNESS in-lane (3 attempts);
  attempts==3 → HARNESS_PERSIST, final, complete case, counted, >2% = deviation. ARM failures are **never
  re-played**. Recommended conservative imputation (only makes passing harder; disclose as a tightening of R17 C1):
  ML ARM failure → ML gets the window's WORST value across the 5 arms per metric; comparator ARM failure (incl. Fugu
  "did not finish in 1100 s") → that comparator gets the window's BEST value across the 5 arms per metric (direction
  per metric from analysis14's metric table; applied to every metric analysis14 reads, before analysis14, which stays
  unmodified at 19fbb188). Sensitivities: R17 C1 symmetric worst-arm imputation; look-1 rule (Fugu 3 attempts then
  whole-window drop); complete case; P2 on all windows where ML and Thr are both complete. (If you prefer exact
  look-1 comparability for Fugu, keep R15's real 3-attempt Fugu-only re-play with separate branches — but then
  implement it; the kit currently has no Fugu re-play step.)
- **Sessions never played** (worker reclaimed / usage-limit pause) → re-played on any eligible worker on
  r18H-<slice>, only the listed (window, arm) sessions, K1 single-source provenance (A3). Verdict refuses unless every
  one of the 20,000 (window, arm) pairs is a row or a classified failure (incomplete run = void).
- **IDENTITY.** Any ML session refused by the frozen-manifest check, or any ML row whose (config, tree_sha256,
  frozen_verified) ≠ (R15 config, b92fedba…, True) = IDENTITY_FAIL: never ARM, never imputed; voids that worker's
  slice, which is re-played elsewhere. Restore ML identity collection in the verdict (deleted in ba8ff586; formerly
  0696442f:realdash14/r17_confirm_verdict.py:57).
- **B2 sim evaluator (blocking).** Binding = R15's registered CONF procedure: plain simulator (run_screen2 fidelity
  none, one run, imod seeds, plan-k 76, R15-0 fc-dir/rq-map, BOLA --bola-fix, Fugu mode-c), gate_holds + z ≥ 4 on
  all 10. Final profile (members 0+2) = descriptive only, may be omitted if compute runs out (reported). Name which
  ML implementation the sim uses (conf_r15 used the cand15 N3c-B3 port) and cite/obtain equivalence evidence with the
  frozen fcabr tree on burned windows before launch. **W3 answered (21:17Z):** sim ML = cand15 run_screen2 N3c-B3 @ R15-0, K76 (the conf_r15 path, rows conf_r15_r150k76); equivalence evidence: W3 LEDGER 2026-11-06T04:02:26Z / audit 7a585c0b §5.1 (fcabr fast_sel frozen config reproduces R15 CONF rows 600/600, st_sha256 04574ca9, and N3c-B3 held-out 4800/4800, baf4d2aa; gate14/results/fast_sel_audit/) plus the R16/R17 fcabr preflights (bit-identical on 8 SEL windows). conf_r18.py binding = none_j0; ML ≈ 3.3 h at 4 shards. W3 commits an R18-parameterised runner+scorer (list, N=4,000).
- **B3 selection (blocking).** One exact algorithm (W3's draw18 implements most of it — make the text match the code):
  (a) months = the 10 complete Option A months (2022-05, 2022-08, 2022-10, 2022-12, 2023-04, 2023-06, 2024-02,
  2024-03, 2024-09, 2024-11); month order = random.Random(18).shuffle(sorted(months)), written to DRAW18.json before
  any download; (b) per month: days 01–07, PREREG4/puffer6 trace rule, puffer6 hash order, first KEEP = 20,000
  windows (W3's number — confirm), each classified by draw14.is_slow; recordings: W3's draw18 (claude/r14-w3 30da1848) allows several windows per recording (no one-per-recording rule; valid because the bootstrap is recording-clustered; say so in the prereg) and applies
  G11 recording exclusions; (c) take the first 200 slow + first 200 normal in hash order; (d) shortfall: deficit
  filled from the next months in the seeded order (next eligible in hash order beyond their quota, first week), then
  full months; (e) analysis order = random.Random("18:enrich").shuffle over all 4,000; list id = position 0..3999;
  window_id for arm order = that decimal list id: order = permutation seeded by sha256("18:"+str(id)) (W1 adds a
  prefix parameter to play14 with a test); (f) slices: play14 --slice K/N is strided (id % N == K); N fixed in the
  launch line. Delete the claims "draw14.enrich_select" and "same population as R15's looks": R15's looks were drawn
  by build_selconf.py/build_reserve.py from 2023-12 (+2024-07/2022-01); R18 is a different population (disclose).
- **Bar wording (S1).** z ≥ 2.81 applies to analysis14's z field (advantage / bootstrap SD), not its bootstrap p.
  QUALIFIES needs all 10 → intersection-union test; P(R15 passes the browser bar on some look | a primary is null)
  ≤ ≈0.0062 (look 1) + 0.0025 (R18) ≈ 0.0087. Drop the "0.05/(10×2) Bonferroni" claim. Disclose: secondary_ok at
  N=4,000 is much stricter than at 297; sim z ≥ 4 at N=4,000 is looser in effect size than at CONF's 600.
- **Power (S2).** Register: P2 power ≈ 0.90 under the burned R16 estimate (N_req 1,444 × ((2.81+1.2816)/(2.5+1.2816))²
  ≈ 1,690 slow; outcome-informed); ≈ 0.05 under the fresh reserve_fresh estimate (projected z ≈ 1.21 at N=4,000;
  90% power would need ~22,800 slow). State plainly that P2 is likely to fail if the fresh estimate is right.
  Achieved power for the report = A4 formula at bar 2.81 with R18's SE_boot at the two named effects (−0.00301,
  −0.00058); no observed-effect power.
- **Verdict call (S5).** One FG.gate call on the single five-arm tier: analysis14 19fbb188, B = 10,000, seed 14050
  (as R15's looks), default_tests(), rows without a 'regime' key, frozen_n = 4000 with natural_slow_share from the
  draw record, never allow_incomplete; no Tier-S SV.boot and no popping of Thr rebuffer (R17 code). Drop/imputation
  accounting computed by the verdict script itself (analysis14's drop_deviation flag is always False via gate()),
  denominator 4,000, per arm and cause. Refusals: missing session, identity failure, env value not single-valued,
  ML first-rung mismatch > 2%. R16-V2 gets the same seed for bit-level reproduction.
- **Kit (S4, S6).** r18-kit = r17-kit ba8ff586 + five-arm single tier + fixes of R16-V2's R17-8 C1–C4 (retry-all,
  draw→runner npz/ids/stratum mismatch, once-only unseal guard) + restored identity. Fugu mode/adapter commit, BOLA
  variant, RobustMPC build, Chrome binary hashed in the kit and equal to R15's looks; differences of the decider path
  vs dff65713 (fcabr build_named) disclosed. draw18 writes npz_sha256 + n into the tier JSON; converter refuses if
  absent. Disclose that sealed blobs remain in r17-kit history; materialize extracts only pinned files.
- **Hygiene (S7, S8, H).** Assert DRAW17.json absent (R17 never drew). Disjointness = all R17 G11 lists + R17 Step 0
  list (+ name R17 screen lists, never created). Reused R17 workers re-run sealed_guard and hold only burned Step 0
  rows. Verdict runs in a fresh checkout of r18-kit + r18 row branches with sealed_guard asserting no holdout500 /
  stageB500 / stagedata paths. 2023-09 is not used (its status in CONF_SOURCES16 was never documented).
- **§0 wording.** Quote A12 verbatim (DECISIONS: "Whether R15 itself may be re-tested on never-read data is an owner
  decision. The default is no."): the owner exercised the reserved decision, reversing its default. List what the
  08:41Z entry said and R18 reverses: "No re-pick and no re-look" and "The time-fit N, draw, build week and final run
  do not happen for R15". R18 omits two items registered for R15's final run (DECISIONS 2026-11-04 17:20Z and line ~235: the fastSwitch-off
  descriptive replicate and the natural-mix column): include the natural-mix column; decide on the fastSwitch-off
  replicate (descriptive 6th arm on a subsample, or disclosed omission). Fix the DECISIONS 20:50Z header (commit was
  20:42Z) with a correction line, not by rewriting history.
- **§2 claim wording.** Replace the fixed failure sentence with a rule: on failure write "R15 does not qualify (look 1
  failed P2 z 0.33, N=297; R18 failed <cells / sim bar>)", all cells descriptive, no superiority wording outside the
  10 primaries or for any failed primary; never claim VMAF vs Fugu or BOLA stalls. On pass: "R15 qualifies on all
  10 registered primaries in R18 (browser + sim), after a failed first browser look (disclosed)".
- **§7.** Add: R16-V2 sign-off of draw18.py before FROZEN; W3 sim runner/scorer commit before FROZEN; the data-only
  tier commit; the launch line with both draw-file shas.

## 5. Standing rules (owner, binding)

- Never read confirm/sealed/protected data: CONF before its look, reserve_fresh rows, holdout500/holdout14b,
  stageB500/stageB14, windows4_test, R15-played holdout500/stageB500 rows (SEALED). Never rerun a sealed look. Never
  change a claim after a result. Option A months stay never-read except the one registered R18 draw.
- No permission self-modification; do not retry or work around classifier denials. No `pkill -f`/`pgrep -f`. No
  force-push. No model identifiers in commits. Commit trailers: "Co-Authored-By: Claude Opus 5.5
  <noreply@anthropic.com>" plus your own Claude-Session line.
- Run autonomously ("No ask run autonomously"); minimum 40 workers; use multiple sessions in parallel; keep the board
  updated on every change; report times in UTC+2 (`date -u` for truth); keep shared usage lean (a 5-hour usage limit
  paused all sessions ~20:00–20:20Z once).
- Open owner questions (do not act without an answer): W3 worktree deletion; keep/destroy R16-V's interim files;
  archiving the 45 R16 + idle R17 workers.

## 6. Key files

DECISIONS.md (all decisions; read the R15 entries 02:55Z–08:41Z, R16 A1–A12 ~17:50Z–18:06Z, R17 entries, R18 20:50Z) ·
pipeline/r18/R18_PREREG.md (draft) · pipeline/r18/REVIEW_R18_DRAFT_workflow.txt · pipeline/r15/R15_RESULT.md ·
pipeline/r16/R16_RESULT.md · pipeline/r17/R17_PREREG.md (§5, §8 G1–G13, §9) · pipeline/r17/R17_RESULT.md ·
pipeline/r14/w4/analysis14.py (19fbb188) · draw14.py (426a8a1d) · branches claude/r17-kit (ba8ff586, 66af6293),
claude/r14-w3 (draw17 6dc372e0, LEDGER b106d67e, CONF_SOURCES16 a3fa477c), claude/r16-v2 (CHECKS2, 6c4fe69b) ·
pipeline/FINAL_REPORT_2026.md.
