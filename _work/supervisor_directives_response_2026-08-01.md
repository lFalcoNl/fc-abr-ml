# Supervisor directives (relayed 2026-07-31): verification against the v3 build, 2026-08-01

Scope: the five directives from the supervisor's latest message, verified point by point against the
rebuilt v3 twins (`scopus/final_versions/Makohon_ABR_IEEE-style_v3_20260801.docx`,
`scopus/final_versions/Makohon_ABR_Scopus-style_v3_20260801.docx`) and their source manuscript
(`_work/scopus/manuscript/scopus_fcabr_v2.md`). The 21 earlier inline comments have their own
disposition file (`_work/supervisor_comments_response_2026-07-11.md`); items #9 (native equations)
and #14 (detailed flowchart) that remained open there are closed by this build.

## 1. Two intelligent controllers, described in detail BEFORE the comparison: DONE

- Trained Pensieve (deep RL): full functional description in Section 4.2 (state, encoders, actor-critic
  procedure, reward, convergence gate, honest deviations) and a second "how it functions" block at the
  top of Section 5.5, before any result table.
- Comyco-style imitation learner: full functional description in Section 5.5 (instant-solver expert,
  DAgger aggregation, same encoder as Pensieve so the paradigms differ by learning rule alone),
  placed before Tables 3a/3b.
- Both learned baselines are in the headline comparison (Tables 3a/3b/3c/3d) with fairness protocol
  (same traces, matched budgets, best-of-3 seeds on validation, collapsed-run discipline disclosed).
- Consistency fix made during this pass: a stale sentence in Threats ("We did not compare against
  Comyco...") now correctly scopes to the browser roster only; the conclusion's future-work list
  likewise.

## 2. Reproducibility detail (exact versions): DONE (upgraded to a table)

Section 4.1 now carries Table A, "Exact software and hardware environment (all versions pinned for
reproduction)": host hardware (Mac mini 2018, i5-8500B, 16 GB, no GPU), macOS 15.7.7 (24G720),
Debian 12 image with Docker Engine 29.2.1, Chromium 148.0.7778.215, HLS.js 1.6.15, Puppeteer 24.40.0,
Node.js 20.19.2 (host 22.11.0), CPython 3.11.15, PyTorch 2.2.2, ONNX 1.16.2, ONNX Runtime 1.18.1,
NumPy 1.26.4, SciPy 1.17.1, pytest 9.1.1, ruff 0.16.0, mypy 2.3.0. The prose keeps the
determinism story (BLAKE2b process-stable trace hashing, per-command manifests).

## 3. Real HLS.js player screenshot + screenshots of research stages: DONE

- Figure 1: real screen capture of the running HLS.js player in Chromium (experiment panel + live
  telemetry), caption states "Screen capture of the running system, unmodified".
- Figure 7 (added this pass): real screen capture of the experiment-configuration and real-time
  telemetry dashboard during a browser session, i.e. the research stage as the operator sees it.
- Both captures were taken by the testbed's own Puppeteer harness against the live system.

## 4. MANDATORY: all figure labels legible at 100%, NO AI-GENERATED FIGURES, dashed-line legends: DONE

Full provenance of every figure in the v3 twins (none is AI-generated):

| figure | content | how it was produced |
|---|---|---|
| Figure 1 | HLS.js player during a live session | real Puppeteer screen capture, unmodified |
| Figure 2 | v2.2 flowchart of Algorithm 1, 4 decision diamonds | matplotlib patches drawn by committed script; PNG 300 dpi + EPS vector |
| Figure 3 | v2.2 training / selection / runtime architecture | matplotlib patches drawn by committed script; PNG 300 dpi + EPS vector |
| Figure 4 | complete-roster result bars | matplotlib, plotted deterministically from report_final_v22.json; hatch patterns distinguish bars |
| Figure 5 | mu-sweep line chart | matplotlib from robustness_mu.json; every series has a DISTINCT dashed / dotted / dash-dot line style plus marker (the dashed-legend directive) |
| Figure 6 | calibration audit (reliability + coverage) | matplotlib from calibration_v22.json; dashed curve, dotted diagonal, hatched bar |
| Figure 7 | telemetry dashboard | real Puppeteer screen capture, unmodified |

Legibility: Figures 2 and 3 were regenerated with print-aware geometry (canvas within ~8 in for a
6.2 in print width) so labels land at an effective ~8 pt or larger at 100% zoom; Figures 4 to 6 use
large explicit font sizes; screenshots are embedded at full resolution. Line-style distinguishability
never relies on color alone.

Update 2026-08-08 (scaling without quality loss): all five programmatic figures were regenerated at
600 dpi (4700 to 8100 px wide; 765 to 1267 effective ppi at the 6.2 in embed width), so they stay
sharp under deep zoom in Word, and every figure also ships an EPS VECTOR master (the format the
journal requests for production, infinitely scalable). The generator is committed at
_work/scopus/figures/generators/gen_paper_figs.py and self-checks its numbers against the frozen
evidence. Screenshots remain at capture-native resolution (a screenshot's definition is fixed at
capture; both are embedded unscaled at full pixel density).

## 5. Language split + Scopus priority at IJC: DONE

- English Scopus line (priority): the v3 Scopus-style twin follows the International Journal of
  Computing author rules: title 83 characters (max 90), abstract exactly 175 words (rule 150-175),
  10 keywords in American spelling (max 10), numbered sections, 34 bracketed references (min 25),
  EPS figure exports prepared, Word plus PDF copies. Checklist: `_work/scopus/IJC_SUBMISSION_CHECKLIST.md`.
- Ukrainian category-B line (secondary, per the directive): Paper B
  (`_work/scopus/paperB/paperB_deployment_ua.md`, deliverables in `_work/scopus/deliverables/`)
  is written in Ukrainian; the Herald KhNU v2 manuscript remains available.

## Closed remainders from the 21-comment list

- #9 native equation-editor formulas: both v3 twins embed 7 native OMML display equations
  (certified download bound, buffer recursion, split-conformal offset + learned bound, stall-budget
  theorem, linear QoE, pinball loss, oracle regret + captured share). Verified programmatically:
  7 oMath objects per twin, structure parsed back cleanly.
- #14 detailed flowchart: Figure 2 (four decision diamonds matching Algorithm 1 line by line) plus
  Figure 3 (architecture with seed-discipline lanes).

## Also in this build (new lead novelty, user-directed)

Achievability-ceiling framing as Section 5.7 (oracle regret 0.453 vs Pensieve 1.138 / RobustMPC 1.361;
captured gap 60 to 98 percent; residual cells proven oracle-thin) plus the calibration audit (deployed
conformal bound coverage 0.836 at 0.80 target; auxiliary stall-risk head fails reliability and is
excluded by validation, reported as a negative finding). Abstract, introduction, contribution 7, and
conclusion carry the framing. All quantities are re-scorings of frozen v2.2 evidence; no new held-out
execution and no retraining.
