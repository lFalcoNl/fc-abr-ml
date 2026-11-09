# R19 independent audit: result (PRELIMINARY, in progress)

Status: **partial**. Written 2026-11-10 ~01:10 UTC+2 after the account hit its weekly usage limit (resets
2026-11-14 21:00 UTC). This file records what has been verified so far so nothing is lost; it is updated as
checks finish. Sections marked PENDING are not done. No result or claim was changed. Nothing was unsealed or re-run.

## 1. Does the PASS stand?

**So far, yes, with no blocker.** The checks that have finished (2, 3, 4, 8) confirm the simulator PASS exactly, a
clean protocol order, and correct numbers in the article. The browser recompute (check 1) and leakage (check 5),
comparator fairness (6) and operations (7) are still pending; the final answer waits for them.

| Check | State | Headline |
|---|---|---|
| 1 Browser recompute | PENDING (running) | — |
| 2 Simulator recompute | DONE | **REPRODUCES exactly**: own code, documented bootstrap scheme (B 10000, seed 19050) gives 0.0 difference on every z, NI bound and Holm p for r19n and r15; an independent B 2000 draw moves z by ≤ 1.61 and the bar still passes. 6 arms × 6000 rows, same windows, no duplicates. No Fugu rows from before the x1 fix (manifest commit and code hashes match ba313d26 = afe3fcdf). |
| 3 Protocol and timeline | DONE | **In order**: bar 08:19Z → NI bar replaces 80-cell 08:23Z → R19n selected 11:25Z → freeze 15:51–15:54Z → draw 21:59Z (2026-11-08) → sim rows 01:32Z → blind completeness 12:27Z → last replay row 13:50Z → verdict unblocked 14:06Z → results 15:28Z (2026-11-09). R19_PREREG.md (blob 4d80986b) and r19_bar.py (blob fd55fef8) byte-identical from freeze to unseal; 238/238 manifest files match. Post-freeze diffs touch no statistic. Markers contain no outcome. No rows after verdict unblocked (120 branch tips match provenance). |
| 4 Bar and statistics | DONE | Bar registered before freeze and draw: **legitimate as registered**. Three MAJOR findings (below) await the refuter. |
| 5 Leakage | PENDING | — |
| 6 Comparator fairness | PENDING | — |
| 7 Operations (replays, reassigns) | PENDING | — |
| 8 Paper numbers and claims | DONE | ~335 numbers checked, **0 mismatches**. Disclosure gaps and over-claims listed below. |
| 9 Format and venue | PENDING | — |
| 10 Algorithmic novelty | PENDING | — |
| 11 Methodological novelty | PENDING | — |
| 12 External validity | PENDING | — |
| Refutation of majors | PENDING (started, interrupted) | — |

## 2. Findings by severity (from completed checks)

### Blocker
None found so far.

### Major

| # | Finding | Evidence | Status |
|---|---|---|---|
| M1 | **NI margins were set after the R18 and R19-dev numbers on the same metrics were known, and R15 itself meets them.** cecfb15d (08:19Z 11-08) set 0.25 s / 0.05 stalls / 1.0 VMAF. Already on record: R18 browser startup −0.070/−0.072 s vs Thr/BOLA, stall_count vs BOLA +0.042 [−0.035, 0.111], vmaf_p5 vs Fugu +0.70 (browser) and −0.40 (sim); dev vmaf_p5 vs Fugu −0.32…−0.92. In the simulator R19n − R15 startup = 0 [0, 0] and R15's slot passes the R19 bar (min z 11.00). Prereg §9.5 states the margins were chosen after NI scores were computed. | check 4; DECISIONS cecfb15d, 31f0925a; R18 gate_ml.json c7f28aa2; sim gate_r15 | awaiting refuter |
| M2 | **Browser startup tail is significantly worse than Thr and BOLA.** p99 6.72 vs 5.54 s: −1.18 s [−1.88, −0.48] vs Thr; ≈ −1.10 s vs BOLA; p90 −34 ms. Under the old 80-cell rule: 6 browser violations, 2 simulator. DECISIONS 17:35 and the article do not list the tail violations. | check 4; gate_ml.json gate.analysis.gate.violations, secondary.tails | awaiting refuter |
| M3 | **Effects at the natural network mix are small.** With ~96 % normal windows, VMAF advantage is +0.31 / +0.51 / +0.50 / +0.025 (Thr / BOLA / RobustMPC / Fugu); rebuffer ratio vs Thr +0.00034. The quality gains come mostly from the oversampled slow stratum; stall and rebuffer gains are real. The paper must report natural-mix figures next to pooled ones. | check 4; gate_ml.json gate.analysis.natural_mix | awaiting refuter |
| M4 | **Article disclosures missing**: replays (~94 windows re-played on r19H) and reassigned slices not described; Fugu port caveats (released TTP model, emulator parity, 30 imputed-best timeouts) absent; excluded-cell results not given (BOLA rebuffer z 1.99, CI includes 0; Fugu VMAF z 22.99); 3 of 6 browser 80-cell violations (startup p90 vs Thr/BOLA, p99 vs Thr) not named; Ukrainian abstract omits byte and bitrate losses; Fig. 8 input `data/sim_per_window.csv.gz` not committed. | check 8 | confirmed by direct reading |
| M5 | **Over-claims in the article** (exact fixes in §3). | check 8 | confirmed |

### Minor

- 84f93b7b changed row selection after the freeze (reads only slice K's own file; blind, disclosed; statistics untouched). (check 3)
- Unseal guard fix 3 allows a chain of re-arms (-2…-9) and extends re-arming to sim; single-look now rests on discipline. No -verdict-4 or -sim-3 exists. (check 3)
- af84a055 ran the real scorer past its guard; the "min z 102.83" record cannot be found in any tree; scratch head has no scored rows. (check 3)
- DECISIONS header times differ from commit times by −36…+32 min; commit times are binding. (checks 3, 4)
- 09:20 entry kept gate_holds in the bar; 10:40 reversed it 25 min later. (check 4)
- "Tightest cell" in the 17:35 entry is wrong for Fugu vmaf_p5 (headroom 1.755 in the browser). (check 4)
- Simulator rows carry no timestamps; Fugu-fix ordering rests on manifest commit and code hashes. (check 2)
- afe3fcdf is reachable only from a remote-tracking ref; DECISIONS names a branch that does not exist locally. (check 2)
- Scored sim rows live only on origin/r19-sim, not on claude/r19-results. (check 2)
- Article: "175 dated entries" vs 168 headings; "headers of four files read" vs one allowed; the 2025-08 dry run and the scipy retry not disclosed; hard-coded bar constants in figure scripts; Fig. 4 labels R19m "F" while Table 8 says dev-ready; L292 «найкращий із 12» should read "the only candidate that transfers to the browser". (check 8)

## 3. Exact wording fixes the article needs (from check 8; Ukrainian)

| Line | Current | Replace with |
|---|---|---|
| 17, 56 | «Вперше встановлено… систематично недооцінює… через «холодний» старт TCP» | «На 40 вікнах розробки показано, що правило з перевіркою на першому сегменті в браузері майже не спрацьовує; ймовірна причина — повільний старт TCP» |
| 54 | «Вперше… застосовано попередньо зареєстрований протокол» | «Наскільки відомо автору, уперше…» |
| 225 | «симулятор правильно передбачає напрям і величину ефектів» | «напрями ефектів здебільшого збігаються (89/92), величини можуть відрізнятися» |
| 286 | «жоден не… перезапущено з іншим правилом» | «зміни правил після невдач розкрито (п. 7)» |
| 37 | «у доступних публікаціях немає підтвердженої одночасної переваги…» | «нам не відомі публікації, що…» |

Required additions:
- Bar-change disclosure (check 4 wording): «Після того як R15 не виконав зареєстрований критерій R18 (сукупний час запуску +70 мс проти ThroughputRule і BOLA), 80-клітинкове правило з нульовим допуском замінено 12 перевірками неменшовартісності. Допуски (0,25 с; 0,05 зупинки; 1,0 VMAF) встановлено після того, як були відомі результати R18 і розробки R19; сам R15 їм відповідає. Критерій зафіксовано до розіграшу даних R19 (заморожування 2026-11-08 15:54Z, розіграш 21:59Z). За старим правилом R19n не проходить в обох середовищах.»
- Startup tail: p99 −1.18 s vs ThroughputRule and ≈ −1.10 s vs BOLA in the browser (significant); list all 6 browser and 2 simulator old-gate violations.
- Natural-mix results next to pooled results (VMAF +0.31/+0.51/+0.50/+0.025; rebuffer vs Thr +0.00034; QoE and stall figures PENDING from refuter).
- Replays and reassigned slices; imputation count (ml 3, robustmpc 2, fugu 30); Fugu caveats; excluded-cell results; byte/bitrate losses in the Ukrainian abstract; scipy retry.
- Commit `data/sim_per_window.csv.gz` or its generator output so Fig. 8 is reproducible.

## 4. Novelty: PENDING (checks 10, 11)

Interim position from the coordinator's earlier search (not yet audited): algorithmic novelty is incremental
(close to Fugu, Kairos 2025, BayesMPC); «вперше» for the pre-registered sealed protocol needs the hedge «наскільки
відомо автору»; the cold-first-download finding rests on 40 dev windows and must be stated as an observation with a
likely cause, not a first discovery.

## 5. Go / no-go: NOT YET DECIDED

Current reading: **no-go for submission until** (a) check 1 reproduces the browser PASS, (b) checks 5–7 find no leakage
or selective replay, (c) the refuter has ruled on M1–M3, and (d) the article receives the §3 fixes and the missing
disclosures, then is shortened to ≤ 20 pages. If (a)–(c) come back clean the expected decision is **go after
revision**.

## 6. Remaining steps

1. Finish checks 1, 5, 6, 7 (resumable agents; work saved in scratch).
2. Refuter on M1–M3; final critic on what nobody checked.
3. Checks 9–12.
4. Update this file to final; DECISIONS.md entry.
5. Revise the article on `claude/paper-uk-r19` (wording, disclosures, length); no number or claim changed beyond the fixes above.
