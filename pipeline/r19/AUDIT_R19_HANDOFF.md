# R19 audit handoff: what to check before publishing

Written 2026-11-09 by a second coordinator session (the one that ran R13–R17 and wrote the R18 handoff). The owner asked
for a full, independent audit of the R19 PASS, its novelty and its readiness for publication. The audit was designed
and launched here twice, but every auditor stopped at once on the account's weekly usage limit (resets 2026-11-11
20:00 UTC), so **no audit result exists yet**. This file hands the audit over. Read `HANDOFF_R19.md` first; its
section 1 rules are binding.

## 1. Status

| Item | State |
|---|---|
| R19 verdict | PASS in browser and simulator, single look (DECISIONS 2026-11-09 17:35 UTC+2; results on `claude/r19-results` d95e2a76) |
| Independent recompute of R19 | **Not done** (R18 had one; it agreed exactly) |
| Audit of protocol, fairness, leakage, paper, novelty | **Not done** |
| Ukrainian article | Draft on `claude/paper-uk-r19` ef3f00bc; not audited |

## 2. What was already spot-checked here (light, not an audit)

- Every branch and commit named in `HANDOFF_R19.md` exists at the stated hash.
- The result files it lists are on `claude/r19-results`; `r19_verdict.json` records B 10000, seed 19050, frozen_n 6000,
  z bar 2.81, r19_bar sha 578522f8…, and accounting 6000 windows with imputations ml 3, robustmpc 2, fugu 30.
- Browser rows carry `tree_sha256` 4c6f982e… on the ML arm (one row looked at).
- The article draft reports R18 as FAIL, R15's failed first browser look, and a bootstrap clustered by recording.

## 3. Known gaps in `HANDOFF_R19.md` (fix or keep in mind)

1. It says the bar was set "before any data". Precisely: before any **R19 confirmatory** data, but **after** R18 failed
   on 40–70 ms of startup time, and in order not to fail on such gaps. The paper must say this plainly.
2. It does not say which data is now used up: the R18 windows (2022–2024 months) were the R19 development set; the
   R19 windows (2025–26 pool) are played. A later round needs a list of what is still never-read.
3. `paper_uk/` holds two articles: the older `stattia_fcabr_uk.md` (superseded) and `stattia_r19n_uk.md` (current,
   branch only).
4. The branch map omits `claude/final-report-r18` and `claude/r15-paper-uk`.
5. The mirror `ghostCODERWEB/fc-abr` was not updated after 2026-11-06.

## 4. The audit to run (12 independent checks, then an adversarial re-check of every serious finding)

Rules for every auditor: read-only (no commits, no checkouts of row branches into the main tree, no pushes); never
open sealed paths (HANDOFF_R19 §1); never run `r19_unseal.py` or `r19_verdict.py --mode unseal`; no new browser or
simulator runs; report only what was verified, with file, field, commit and number.

Where things are: frozen kit `claude/r19-kit` (prereg `pipeline/r19/R19_PREREG.md`, `r19_bar.py`,
`realdash14/r19_report.py`, `realdash14/r19_verdict.py`); browser rows `claude/r19-<K>`, `claude/r19R-<K>`
(reassigned slices 5, 48–59), `claude/r19H-<K>` (replays), file `realdash14/runs/r19/*.jsonl`; simulator rows
`r19-sim`; candidate code `claude/r19-sim` (`pipeline/r14/fcabr`); review `claude/r19-review`; unseal markers
`claude/r19-unsealed-*`.

| # | Check | The question it must answer |
|---|---|---|
| 1 | Browser recompute | Own code (not the kit's statistics) from the raw rows: 10 primaries, 12 margin tests, accounting, 5139 recordings, every window once, ML tree hash on every row. Max difference in z against `r19_verdict.json`. Does the PASS survive without the replay rows and without imputation? |
| 2 | Simulator recompute | Same for `CONF19_SIM.json`, plus R19n − R15. Were any rows from before the "missing Fugu dependency" fix kept? |
| 3 | Protocol and timeline | True order of bar, freeze, draw, run, unseal from commit dates. Is the prereg and `r19_bar.py` byte-identical from freeze to unseal? Read every post-freeze diff (84f93b7b, 0fbbcc50, 558d504f, fa87dddc): could any change a statistic or row selection? Do the aborted-attempt markers (`-verdict`, `-verdict-2`, `-sim`) contain any outcome? |
| 4 | Bar and statistics | Is replacing the 80-cell gate with 12 margin tests after R18 legitimate, and how must it be disclosed? Were the margins (0.25 s, 0.05 stalls, 1.0 VMAF p5) chosen after seeing dev numbers on the same metrics? What do the excluded cells (BOLA rebuffer, Fugu VMAF) show? Exact losing cells under the old gate. Are the wins practically meaningful? |
| 5 | Leakage | What trained the forecaster and tuned R19n; was any of the 2025–26 pool read before the freeze; recording-level overlap between training, dev and the draw; one draw only; note that the draw lists months such as 2026-06 and 2026-09 — confirm what the pool really is. |
| 6 | Comparator fairness | Are ThroughputRule and BOLA the unmodified dash.js 4.7.4 rules under the same player settings as the ML arm? RobustMPC source and weights. Fugu: real model or re-implementation, trained on what, and why 30 timeouts (27 in R18) — is it systematically slow in this harness? Is service latency charged equally? |
| 7 | Operations | Reassigned slices and replays: was the replay trigger outcome-blind, arm-symmetric and registered before the run? For windows with both an original and a replay row, does choosing the replay favour the ML arm? Any row committed after "verdict unblocked"? Per-slice outliers. |
| 8 | Paper numbers and claims | Re-trace every table number and 40+ text numbers to the result JSON. List over-claims. Check each required disclosure is present (see §5) and quote the sentence. Do figure scripts plot from committed files? |
| 9 | Paper format and venue | Check against current category B requirements (structure, УДК, abstracts, references, length; draft is ~32 pages vs 12–20). Concrete cut plan. 4–6 verified candidate journals with scope, fees, AI-use policy. Verify 12+ references; add 3–5 real Ukrainian sources. |
| 10 | Algorithmic novelty | Literature search 2014–2026 (RobustMPC, Fugu, BayesMPC, Kairos, SODA, quantile and uncertainty-aware ABR, startup-phase work). Which R19n parts are known; a fair one-sentence novelty statement; which comparators a Scopus reviewer will call missing. |
| 11 | Methodological novelty | Is «вперше» defensible for (a) a pre-registered, sealed, single-unseal ABR protocol (Puffer ran a randomised trial), (b) the cold-first-download finding (TCP slow start bias on the first segment is widely known), (c) non-inferiority evaluation of ABR? How much evidence backs (b) in the repo — an ablation, or one smoke test? Safer wording. |
| 12 | External validity | How the trace becomes a link; one video or several; ladder; session length; per-stratum results; tails; bytes and decision cost; simulator vs browser effect sizes. The limitations the paper must state. |

Then: for each finding rated blocker or major, a separate agent tries to refute it from the sources; a final critic
lists what nobody checked. Write the outcome to `pipeline/r19/AUDIT_R19_RESULT.md` and a DECISIONS.md entry.

## 5. Disclosures the article must contain (check 8 verifies each)

R15 failed its first browser look; R18 failed its own bar; the bar was changed after R18 and the old gate is False for
R19n (with the losing cells); R19n was developed on the R18 windows over 14 labels; the owner's 0.5 VMAF tolerance;
post-freeze tooling fixes and three aborted unseal attempts; replays and reassigned slices; imputation rule; excluded
cells; startup slower than ThroughputRule and BOLA; byte and bitrate losses; trace-driven emulation, not a field
trial; content and ladder limits; Fugu port caveats; simulator data used where browser per-session data is absent.

## 6. Decision rule after the audit

- No blocker and recomputes agree → fix the article per checks 8–11, shorten it, then submit.
- A recompute disagrees, or leakage/selective replay is confirmed → stop, record it in DECISIONS.md, and report to the
  owner before any publication step. Nothing is re-run or re-scored to "repair" R19.

## 7. Prompt for the next Claude session

> You are continuing the FC-ABR PhD project (repository lFalcoNl/fc-abr-ml, branch main). Read `HANDOFF_R19.md`, then
> `pipeline/r19/AUDIT_R19_HANDOFF.md`, then the last ~400 lines of `DECISIONS.md`. Follow every rule in section 1 of
> the handoff: R19 is closed, never unseal or rerun it, never read sealed data, no force-push.
>
> Task: run the independent audit in section 4 of `AUDIT_R19_HANDOFF.md` before any publication step. Do the two
> recomputes first (checks 1 and 2), then checks 3–7, then the paper and novelty checks 8–12. Use separate read-only
> agents per check, have a second agent try to refute every blocker or major finding, and keep usage lean (if the
> account limit is close, do checks 1–4 and 8 first and tell me what is left). Write
> `pipeline/r19/AUDIT_R19_RESULT.md` with: does the PASS stand; a table of findings by severity; the exact wording
> fixes the article needs; whether the novelty claims are defensible; and a go / no-go for submission with the
> remaining steps. Record the outcome in `DECISIONS.md`, do not change any result or claim, and give me short updates
> in UTC+2.
