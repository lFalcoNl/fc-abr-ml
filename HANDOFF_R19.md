# HANDOFF: FC-ABR, from R13 to the R19 PASS and the Ukrainian paper draft

Read this file first. Then read the last ~400 lines of `DECISIONS.md`, which is the append-only source of truth.
The older `HANDOFF.md` describes the PREREG5 era in a different repository and is superseded for current work.

- **Repository:** `lFalcoNl/fc-abr-ml`, branch `main`.
- **Owner:** Pavlo Makohon (PhD work). Single author on all papers.
- **Time zone for owner updates:** UTC+2.
- **State at handoff (2026-11-09, ~21:45 UTC+2):** R19 confirmatory test **PASSED** in the browser and the simulator. A Ukrainian article draft exists on `claude/paper-uk-r19`. Nothing is running. No scheduled tasks are pending.

---

## 1. Binding rules (still in force; never break)

- **Never read sealed or protected data.** That means any path containing `reserve_fresh`, `holdout500`, `holdout14b`, `stageB500`, `stageB14`, `windows4_test`, `stagedata`, `results/stage` or `runs/stage`.
- **Never rerun a sealed look.** One draw only. Never change a claim, bar, size or rule after seeing data.
- **R19 is closed.** Its unseal markers exist: `claude/r19-unsealed-verdict-3` and `claude/r19-unsealed-sim-2`. Do not run `r19_unseal.py` or `r19_verdict.py --mode unseal` again.
- **Never change R15** (tree `b92fedba`) or **R19n** (tree `4c6f982e`, frozen package `freeze/r19n`).
- **Record every decision in `DECISIONS.md`.** It is append-only, dated, in UTC+2.
- **No force-push** and no history rewrites.
- **Do not delete or rename remote branches.** The auto-mode classifier denied it, and only the owner can allow it.
- **Do not work around refused commands** and do not change permissions.
- **No model identifiers** in commits, code or papers.
- **Comparisons in papers use only the tested arms:** ThroughputRule (dash.js), BOLA (dash.js), RobustMPC and Fugu, plus R15 as the predecessor (simulator, descriptive). Untested methods (Kairos, BayesMPC, Pensieve, OSCAR, Xatu, CausalSim) may appear only in the literature review.
- **Owner preferences:** work autonomously, keep usage lean, give short status updates, and answer in tables when asked.

---

## 2. What was done (chronological summary; details in `DECISIONS.md`)

| Phase | Dates (2026) | What happened | Outcome |
|---|---|---|---|
| RP13 / R14 | 11-03 → 11-05 | Real-world plan. Real video content with VMAF. Browser = Chrome for Testing 141 + dash.js. Primary family narrowed to 10 tests. Three deep audit rounds of the ML code. | R14 **did not qualify**, stopped before CONF |
| R15 | 11-05 → 11-06 | More training data. Candidate N3c-B3 frozen (tree b92fedba). | Simulator CONF single look **PASS** (11-06 03:19Z). Browser reserve_fresh look **FAIL** on the gate (11-06 08:41Z) |
| R16 | 11-06 | Browser-faithful candidate screen. C1b and C4 killed by their registered simulator rules. | **Closed NEGATIVE**: no candidate passed |
| R17 | 11-06 | Targeted buffer-floor fix. | **Stopped at Step 0**: the stall excess did not reproduce |
| R18 | 11-06 → 11-07 | R15 re-tested on never-read data as a full arm. 40 browser workers, 5 arms. | Won all 10 primaries. **Failed** the strict 80-cell gate (pooled startup vs ThroughputRule and BOLA) |
| R19 dev loop | 11-08 | Goal: remove every R15 weak spot. 14 labels R19a–R19n; 13 run (R19j never was), 12 with a full dev check. Key finding: the k=1 start ramp worked in the simulator but **not in the browser**, because the cold first download under-reads capacity. Fixed by triggering at k=2. | **R19n selected** |
| R19 bar | 11-08 | Owner: allow a 0.5 VMAF tolerance; "win the major meaningful metrics, not everything". The bar was set **before any data** (DECISIONS 31f0925a): 10 primaries Holm-rejected (browser z ≥ 2.81, simulator z ≥ 4) plus 12 non-inferiority cells (startup ≤ 0.25 s, stall_count ≤ 0.05, vmaf_p5 ≤ 1.0, vs 4 comparators). The 80-cell gate became informational only. | Registered |
| R19 freeze, draw, run | 11-08 → 11-09 | Kit frozen (FROZEN marker f4a70807). Draw: N = 6000 browser + 6000 simulator, B = 10000, seed 19050. 60 browser workers, reassigned slices (r19R) and replays (r19H). Blind completeness 6000/6000. 35 arm timeouts (ml 3, robustmpc 2, fugu 30), 0 harness or identity failures. | VERIFY PASS |
| Post-freeze tooling fixes (disclosed) | 11-09 | r19R report fix (84f93b7b). Unseal guard fixes 1–3 (0fbbcc50, 558d504f, fa87dddc). Three unseal attempts aborted **before any computation**. One scipy install retry. All recorded. | No outcome affected |
| **R19 verdict** | 11-09 17:35 UTC+2 | Single look. Results on `claude/r19-results` (d95e2a76); DECISIONS a92615c8. | **PASS: browser and simulator** |
| Ukrainian paper | 11-09 | Prompt `paper_uk/PROMPT_UA_PAPER_EN.md` (main) run in a child session. | Draft on `claude/paper-uk-r19` (ef3f00bc); DECISIONS f6466ce9 |

---

## 3. R19 results (verified against committed files)

**Browser (binding; 6000 windows, 5139 recordings).** R19n vs ThroughputRule / BOLA / RobustMPC / Fugu; a positive % means R19n is better.

| Metric | Thr | BOLA | RobustMPC | Fugu |
|---|---|---|---|---|
| QoE (Yin, bitrate) | +7.5% | +9.5% | +17.1% | +12.3% |
| Stall count | −36% | −18% | −71% | −85% |
| VMAF p5 | +7.1% | +14.9% | +8.5% | +1.1% |
| P.1203 MOS | +7.7% | +9.1% | +13.0% | +14.1% |
| Switches | −55% | −58% | −69% | −70% |
| Startup | 5.6% slower | 5.5% slower | 10.0% faster | 11.5% faster |

- **Primaries:** 10/10 rejected; min z = 8.24 (rebuffer vs Thr) against a threshold of 2.81. **NI:** 12/12 pass.
- **Sensitivities:** complete-case, worst-arm imputation and Fugu-drop all pass.
- **Simulator:** min z = 11.42 (threshold 4.0); NI 12/12 pass. R15 slot (descriptive): min z 11.00.
- **Informational 80-cell gate: FALSE in both settings.**
  - Browser: 74/76 secondary cells. Losses: delivered bitrate vs Fugu −19.7 kbps; total bytes vs BOLA, about 0.5 MB more.
  - Simulator: 73/76. Losses: vs Fugu on bitrate −56 kbps, VMAF p5 −0.43 (inside the 1.0 margin) and SSIM abs change.
- **R19n − R15 in the simulator:**
  - better: QoE +29, VMAF +0.06, fewer switches;
  - worse: worst switch step +0.22 rungs, total bytes +185 kB.

**Result files** (branch `claude/r19-results`):
- `pipeline/r19/results/browser/{r19_verdict.json, gate_ml.json}`. Per-cell means and CIs are under `gate.analysis.primary` and `gate.analysis.secondary.metrics`.
- `pipeline/r19/results/sim/{CONF19_SIM.json, CONF19_SIM.md, gate_r19n/gate.json, gate_r15/gate.json}`.

**Method correction** (DECISIONS f6466ce9): R19n's "chance constraint" is a **penalty form**, not a hard rule. The planner works over P05/P20/P50 capacity scenarios with a stall penalty of 40 per second and weight 0.5 on P05. The ramp lever: weights (0.2, 0.3, 0.5); the start-rung switch cost is waived; the trigger at k=2 fires when segment-1 goodput > 1.5× the top rung, OR the forecast > 3× the top rung AND goodput ≥ 6000 kbps; it is active for 2 ≤ k ≤ 8.

---

## 4. Novelty position (agreed with owner)

- **Algorithmic novelty is incremental.** A learned quantile forecast plus MPC is close to Fugu, Kairos (2025) and BayesMPC.
- **Real novelty** (Ukrainian «наукова новизна» form):
  - **вперше** (first): a pre-registered, sealed-data, single-unseal protocol for ABR, confirmed in both the simulator and a real browser under one criterion;
  - **вперше** (first): the cold-first-download finding — browser start-up ramp rules tuned in a simulator do not transfer;
  - **удосконалено** (improved): MPC with a k=2 ramp rule and the start-rung switch-cost waiver;
  - **набуло подальшого розвитку** (developed further): evaluating ABR by non-inferiority on the metrics users perceive.
- **Wording:** say «перевершує чотири поширені алгоритми ABR в емуляції з реальним програвачем і реальними мережевими трасами» (outperforms four widely used ABR algorithms in real-player, real-trace emulation). Do NOT say "best in real deployment" or "better on all metrics".
- **Plan:** Ukrainian paper first (фахове видання, category B), then an extended Scopus version. The Scopus version needs ≥ 30% new material: new pre-registered comparators (Kairos, BayesMPC), an ablation study and possibly a field trial. It must cite the Ukrainian paper.

---

## 5. Ukrainian paper draft: status and open items

- **Branch:** `claude/paper-uk-r19` (ef3f00bc).
- **Files:** `paper_uk/stattia_r19n_uk.{md,docx}`, 16 figures with scripts in `paper_uk/figures/`, 8 tables, `NUMBERS_TRACE.md` (104/104 numbers traced).
- **Checked by the coordinator:** no sealed paths in the diff; untested methods appear only in the literature review.

**Open items**, in suggested order:
1. **Length is 32 pages against a 12–20 target.** Suggested cuts:
   - merge Figs. 13–15 into one;
   - compress the development-history section;
   - move the English abstract and APA list to the end-matter, or trim them to the journal's needs.
2. **Author block placeholders:** affiliation department, ORCID and e-mail. The affiliation is assumed to be Lviv Polytechnic; confirm with the owner.
3. **Add 2–4 Ukrainian subject-matter sources.** The child session could not reach Ukrainian repositories.
4. **Re-verify DOIs:**
   - re-check Yin, Bentaleb, Koenker and Efron;
   - add DOIs for Dobrian, FESTIVE and BayesMPC;
   - check proceedings page ranges.
5. **AI-disclosure line**, if the chosen journal requires one. An HTML reminder comment is in the article.
6. After the owner approves, merge into main or keep on the branch, as the owner decides. **Do not open a PR unless asked.**

Data caveats already stated in the article:
- Fig. 8 distributions use the simulator rows, because the browser has no committed per-session metrics.
- Behaviour timelines (Figs. 13–15) come from the first browser slice's segment logs (97/100 sessions recovered). Sessions were chosen by a trace-only rule fixed in advance.

---

## 6. Other possible next steps (only on owner request)

- **Independent recompute of the R19 verdict** from the committed rows (planned earlier, deferred to save usage). It must not use the unseal path; it recomputes from the same report.
- **Final report** (`FINAL_RESULT.md`) and README update with the R19 PASS, disclosing:
  - the post-freeze tooling fixes;
  - the three aborted pre-computation unseal attempts;
  - the scipy retry;
  - gate_holds = False.
- **Scopus extension (R20):** a new pre-registered round with additional comparators. It must start with a new design entry in DECISIONS.md before any data.

---

## 7. Infrastructure notes

- **Child sessions** are created with `create_session` (source `https://github.com/lFalcoNl/fc-abr-ml`).
  - Capacity is limited: archive finished sessions to free slots.
  - The R19 worker map is in `pipeline/r19/ops/workers.json`; most are archived.
- **`pip install scipy`** can hang under a short timeout. Use `timeout 900 pip install --only-binary=:all: scipy`.
- **Results directories are git-ignored.** Use `git add -f` for result files.
- **Branch map:**

| Branch | Contents |
|---|---|
| `claude/r19-kit` | frozen kit, fa87dddc |
| `claude/r19-sim` | R19n candidate package, e4379287 |
| `r19-sim` | simulator rows |
| `claude/r19-K`, `claude/r19R-S`, `claude/r19H-S` | browser rows |
| `claude/r19-results` | results |
| `claude/paper-uk-r19` | Ukrainian paper |
| `claude/r19-unsealed-*` | unseal markers |

## Prompt for the next Claude session

> You are continuing the FC-ABR PhD project (repository lFalcoNl/fc-abr-ml, branch main). Read `HANDOFF_R19.md`, then the last ~400 lines of `DECISIONS.md`. Follow every rule in section 1 of the handoff. R19 is closed and passed, so do not unseal or rerun anything. Ask the owner which open item from sections 5 and 6 to do first. If they don't say, start with item 1 in section 5: shorten the Ukrainian article on `claude/paper-uk-r19` to 20 pages without changing any number or claim. Record each decision in `DECISIONS.md` and give the owner short updates in UTC+2.
