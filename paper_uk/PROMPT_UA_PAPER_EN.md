# Prompt: Ukrainian journal article on the FC-ABR (R19n) controller

> Paste everything below the line into a fresh Claude Code session opened on the repository
> `lFalcoNl/fc-abr-ml` (branch `main`, with `claude/r19-results` fetched).

---

## Role and goal

You are a senior scientific editor and research engineer. Write a **full research article in Ukrainian**
for a **Ukrainian professional journal (фахове видання, категорія «Б», спеціальності 121/122/123/172)**.
The article will later be extended into an English Scopus/IEEE paper, so every claim must be
defensible, every number traceable, and the novelty must be real.

- **Sole author:** Макогон Павло (Pavlo Makohon), Національний університет «Львівська політехніка»
  (confirm affiliation, ORCID and e-mail with the author before submission).
  - Write the article entirely as the author's own work: no co-authors, no AI attribution in the byline.
  - Check the target journal's policy on disclosing AI-assisted editing and add a disclosure line if it requires one.
- **Language:** strict academic Ukrainian, scientific style, impersonal or author-plural constructions
  («запропоновано», «встановлено», «нами розроблено»).
  - Use professional terminology consistently. On first use give the Ukrainian term with the
    English term and abbreviation in brackets, e.g. «адаптивне керування бітрейтом (adaptive bitrate, ABR)».
  - Required terms:
    - прогнозне керування з рухомим горизонтом (model predictive control, MPC);
    - імовірнісне (шансове) обмеження (chance constraint);
    - квантильний прогноз пропускної здатності;
    - неменшовартісність (non-inferiority);
    - попередня реєстрація (pre-registration);
    - закриті (запечатані) дані;
    - поправка Холма;
    - бутстреп з кластеризацією;
    - якість сприйняття (QoE);
    - VMAF;
    - ITU-T P.1203;
    - зупинка відтворення (rebuffering/stall);
    - перемикання якості;
    - час запуску (startup time).
- **Tone:** confident and professional. Emphasise the strengths of the work, but state nothing that the data
  does not support. Limitations go in a dedicated subsection and are phrased constructively
  («напрями подальших досліджень»).

## Hard rules (do not break)

1. **Numbers come only from committed files.** Never invent or round away significance.
   - Primary sources:
     - `pipeline/r19/results/browser/r19_verdict.json`
     - `pipeline/r19/results/browser/gate_ml.json` (field `gate.analysis.primary`, `gate.analysis.secondary.metrics`)
     - `pipeline/r19/results/sim/CONF19_SIM.json`, `CONF19_SIM.md`, `gate_r19n/gate.json`, `gate_r15/gate.json`
     - `DECISIONS.md` (the full research history, append-only)
     - `pipeline/r19/` (design, bar, freeze), `paper_uk/stattia_fcabr_uk.md` (existing draft to reuse/replace)
   - Everything lives on branch `claude/r19-results` (commit d95e2a76) and on `main`.
2. **Never open sealed or protected data.** That means any path containing `reserve_fresh`, `holdout500`,
   `holdout14b`, `stageB500`, `stageB14`, `windows4_test`, `stagedata`, `results/stage` or `runs/stage`.
   Do not re-run any confirmatory analysis.
3. **Every figure must be reproducible.**
   - Write the plotting scripts to `paper_uk/figures/scripts/*.py` (matplotlib, 300 dpi, PNG + SVG).
   - Write the images to `paper_uk/figures/`.
   - Fonts must be Cyrillic-capable (DejaVu Sans), with axis labels and legends in Ukrainian.
   - Use greyscale-safe palettes and hatching, because many journals print in black and white.
4. **Do not overclaim.** Allowed: «перевершує чотири поширені алгоритми ABR в емуляції з реальним
   програвачем і реальними мережевими трасами». Not allowed: «найкращий у реальному розгортанні» or
   «перевершує за всіма метриками». The old 80-cell gate was FALSE and must be reported honestly as
   an informational result.
5. **Commit** the article and figures to a new branch `claude/paper-uk-r19` and record a line in `DECISIONS.md`.
6. **Compare only against what was actually tested.** Every comparison (tables, figures, percentages,
   behaviour timelines, text) uses ONLY the arms measured in R19: **ThroughputRule (dash.js), BOLA
   (dash.js), RobustMPC, Fugu**, plus **R15** as the predecessor (simulator, descriptive).
   - Untested methods (Kairos, BayesMPC, Pensieve, OSCAR, Xatu, CausalSim) may appear **only** in the
     literature review, as context, never as a comparison.
   - Never write or imply that R19n is better than any untested method.

## Required structure (МОН requirements for фахові видання)

1. **УДК** (e.g. 004.85:621.397), title (UA), author block, «Анотація» (UA, 1800+ characters, with the
   key numbers), «Ключові слова» (6–10).
2. **Постановка проблеми** in general and its link to important scientific and practical tasks
   (4K streaming, QoE, the gap between simulation and reality).
3. **Аналіз останніх досліджень і публікацій**:
   - BOLA, MPC/RobustMPC (Yin 2015), Pensieve (Mao 2017), Fugu/Puffer (Yan 2020), CausalSim,
     Kairos (2025, MPC with quantile throughput prediction), BayesMPC, OSCAR, Xatu;
   - for each, one sentence on what it solved and what it left open;
   - this section is context only: no performance comparison with untested methods.
4. **Виділення невирішених раніше частин загальної проблеми**: three gaps. There is no confirmed
   simultaneous advantage over strong baselines, no pre-registered evaluation, and gains are lost between simulator and browser.
5. **Мета статті та завдання дослідження** (numbered task list).
6. **Наукова новизна** (in the canonical Ukrainian form):
   - **вперше** (first):
     - a pre-registered protocol with sealed data, a single unseal and one common criterion
       (10 primary hypotheses with Holm correction plus 12 non-inferiority tests) has been applied to ABR,
       confirming the advantage both in a trace-driven simulator and in a real browser (dash.js);
     - it has been established that the first segment's download in the browser systematically
       underestimates capacity («холодний» старт TCP), so start-up ramp rules tuned in the simulator do
       not transfer to the real player; a transferable rule has been proposed;
   - **удосконалено** (improved): MPC with a chance constraint on the quantile capacity forecast, with a
     ramp rule triggered at the second segment by the measured goodput of the first segment, and with the
     switching penalty waived at the start rung;
   - **набув подальшого розвитку** (developed further): evaluation of ABR algorithms through
     non-inferiority on user-perceived metrics instead of "better on every metric".
7. **Практичне значення** (the controller works in a standard dash.js player as a drop-in rule; low
   computational cost; reproducible open protocol).
8. **Виклад основного матеріалу** (the main body, with subsections):
   1. Дані: Puffer traces, windows, data roles (train / calibration / dev / sealed weeks), selection by a fixed seed.
   2. Архітектура контролера (block diagram), forecaster, planner, constraint, ramp rule.
   3. Дослідницька платформа: simulator plus real Chromium/dash.js, network emulation, the work
      pipeline (block diagram), and parallel execution on 60 workers.
   4. Протокол перевірки: pre-registration, freeze (hash manifest), draw, single unseal, the bar.
   5. Результати: browser and simulator tables, figures, sensitivity analysis.
   6. Аналіз поведінки: timelines for selected sessions (see figures).
   7. Історія розробки: how many variants were tried, what worked and what failed (see below).
   8. Обмеження та загрози валідності.
9. **Висновки і перспективи подальших досліджень** (numbered conclusions with numbers; future work:
   a wider set of comparators in a new pre-registered round, a field trial, ablation, extension to Scopus).
10. **Список використаних джерел** in ДСТУ 8302:2015, plus **References** in APA with transliteration
    (KMU 2010 standard) for Cyrillic sources. Use 25–40 sources and verify every DOI.
11. Extended English abstract (Abstract, 1800+ characters) and English keywords.

## Diagrams and figures (many; each with a Ukrainian caption «Рис. N – …» and a reference in the text)

**Block diagrams** (draw with matplotlib patches or Graphviz/Mermaid, then export to PNG/SVG):
- Fig. 1: general architecture of the system:
  - path: network trace → network emulator → browser (Chromium) → dash.js → R19n rule → HTTP segment server;
  - telemetry flow back into the controller.
- Fig. 2: internal structure of the R19n controller:
  - forecaster: quantile capacity scenarios, weights (0.2, 0.3, 0.5);
  - MPC planner over the horizon, with the chance constraint (no stall on the 10th-percentile capacity curve), using real segment sizes;
  - ramp module (trigger at k = 2: goodput of segment 1 > 1.5× the top rung, OR the forecast exceeds 3× the top rung and goodput ≥ 6000 kbps; active for 2 ≤ k ≤ 8);
  - output: the quality rung.
- Fig. 3: research pipeline: data → training → dev checks → freeze (hash manifest) → draw of sealed
  windows → parallel browser runs (60 workers) and simulator → blind completeness check → single unseal → verdict.
- Fig. 4: research timeline, as a Gantt or step chart:
  - rounds R1 … R19 with dates taken from `DECISIONS.md`;
  - the R19a–R19n dev iterations;
  - the freeze, the draw and the unseal;
  - colour or hatching for PASS, FAIL and KILLED.

**Comparison charts** (browser test, 6000 windows, 5139 recordings; mark p < 0.001):
- Fig. 5: bar chart of the % improvement of R19n over each comparator (ThroughputRule, BOLA, RobustMPC, Fugu)
  for QoE, rebuffer ratio, VMAF mean, VMAF p5, P.1203, stall count and switch count, with 95% CIs.
- Fig. 6: forest plot of the 10 primary hypotheses (z-statistic, threshold z = 2.81) for the browser and the
  simulator side by side (simulator threshold z = 4).
- Fig. 7: forest plot of the 12 non-inferiority tests (lower 95% bound against the margin; startup 0.25 s,
  stall count 0.05, VMAF p5 1.0).
- Fig. 8: CDFs of QoE, stall time and VMAF p5 per session for all 5 algorithms.
- Fig. 9: "slow" vs "normal" networks (stratified results, `strata_primary`, `ni_by_stratum_descriptive`).
- Fig. 10: simulator vs browser consistency (scatter plot of the effects in both settings), as evidence of transferability.
- Fig. 11: R19n vs R15 (descriptive, simulator): what the new rules changed.
- Fig. 12: radar or heat map of the 20 metrics × 4 comparators (green = significantly better,
  grey = no difference, red = significantly worse), showing the strengths and the honest trade-offs.

**Behaviour comparison (timelines)**:
- Fig. 13–15: for 2–3 representative sessions (one slow network, one fast network, one with a sharp capacity drop), stacked panels over time:
  - (a) network capacity;
  - (b) the chosen rung or bitrate for R19n, Fugu, BOLA and RobustMPC;
  - (c) the buffer level, with stall moments marked.
- Data source: per-segment logs in the unsealed R19 browser rows, if they contain segment traces. Check the
  row schema first. Otherwise replay the same public dev-week trace through the simulator for all arms.
- Choose the sessions by a rule fixed in advance (e.g. the median-QoE session of each stratum), not by
  looking for the prettiest picture. State the rule in the text.
- Describe the behaviour in words:
  - R19n ramps up quickly after the second segment;
  - it reacts in advance to a capacity drop and avoids stalls;
  - it switches less often (55–70% fewer switches).

**Data-handling figure**:
- Fig. 16: data flow and roles: train, calibration, dev, sealed weeks and the R19 draw.
  - Show that the test data was never seen during development.
  - Include the sha256 hashes of the draw in a table rather than in the figure.

## Tables

- Table 1: characteristics of the tested algorithms only (ThroughputRule, BOLA, RobustMPC, Fugu, R15, R19n).
  - Columns: forecast type, constraint type, evaluated in a real browser, pre-registration, sealed data.
- Table 2: the R19 bar and design (N = 6000 + 6000, B = 10000, seed 19050, thresholds, margins).
- Table 3: browser results, primary hypotheses (means, % improvement, 95% CI, z, Holm p).
- Table 4: browser results, user-perceived metrics:
  - stalls, worst stall, stall time, VMAF p5, P.1203, switches, startup, bitrate, bytes;
  - % against each comparator.
- Table 5: simulator results (the same layout).
- Table 6: non-inferiority, 12 cells × 2 settings.
- Table 7: sensitivity analysis (complete-case, worst-arm imputation, Fugu window drop).
- Table 8: development history (see next section).

## Development history: "how many variants, what worked, what failed"

Reconstruct this only from `DECISIONS.md` (167+ dated entries) and write it as a positive
engineering narrative («ітеративна інженерна методологія з контрольованими рішеннями»).

- **Count** the rounds and variants:
  - main rounds: R1–R5, R9, R11, R13–R19;
  - R18c;
  - R19 dev iterations R19a–R19n (14 variants);
  - killed candidates such as C4 in R16.
- **Table 8** columns: round | what was tried | key metric | outcome (PASS / FAIL / KILLED) | lesson learned.
- **Facts that must appear** (verify each against `DECISIONS.md`):
  - R15 passed its simulator confirmatory look (2026-11-06), then failed the browser look on reserve data.
  - R16 closed negative: no candidate passed the screen.
  - R18 won all primaries but failed the strict 80-cell gate on pooled startup against ThroughputRule and BOLA.
  - In R19 dev (R19a–R19n), the k = 1 ramp trigger worked in the simulator but failed in the browser.
    This is the cold first-download finding, fixed in R19n by moving the trigger to k = 2.
  - The owner set a 0.5 VMAF tolerance. The evaluation bar was changed **before** any data was seen: the
    80-cell all-metrics gate was replaced by primaries plus non-inferiority.
  - R19n then passed the single-look confirmation in both the browser and the simulator (2026-11-09).
- Frame the failures as part of rigour: every negative result was registered and published, none was hidden
  or re-run. This is itself a strength of the work.
- Add the operational facts in a short paragraph («інженерна реалізація»):
  - 60 parallel browser workers;
  - 6000 + 6000 runs;
  - 35 recorded arm timeouts, 0 harness or identity failures;
  - post-freeze tooling fixes disclosed;
  - an unseal guard against repeated looks.

## Limitations (mandatory, constructive)

- Emulation with real traces and a real player, not a field trial with users.
- Comparators: four widely used ones (ThroughputRule, BOLA, RobustMPC, Fugu); conclusions apply to these only.
- Trade-offs:
  - startup about 70 ms (≈ 5.6%) slower than ThroughputRule and BOLA, within the margin;
  - about 0.8% more data than BOLA;
  - about 0.5% lower delivered bitrate than Fugu in the browser, and slightly worse smoothness and VMAF p5 against Fugu in the simulator, within the margin.
- The informational 80-cell gate = FALSE (74/76 browser, 73/76 simulator secondary cells).

## Key numbers (verify against the files before use)

**Browser, R19n vs ThroughputRule / BOLA / RobustMPC / Fugu (+ = R19n better):**
- QoE: +7.5% / +9.5% / +17.1% / +12.3%
- Stall count: −36% / −18% / −71% / −85%
- VMAF p5: +7.1% / +14.9% / +8.5% / +1.1%
- P.1203: +7.7% / +9.1% / +13.0% / +14.1%
- Switches: −55% / −58% / −69% / −70%
- Startup: −5.6% / −5.5% (slower) / +10.0% / +11.5% (faster)
- Primaries: min z = 8.24 (threshold 2.81); 12/12 non-inferiority tests pass.

**Simulator:** min z = 11.42 (threshold 4.0); 12/12 non-inferiority tests pass.

## Output

- `paper_uk/stattia_r19n_uk.md`: the full article in Markdown, with figure and table references.
- `paper_uk/stattia_r19n_uk.docx`: built with pandoc. Formatting:
  - Times New Roman 14, 1.5 spacing, margins of 20 mm;
  - figures in the text with captions under them;
  - table captions above the tables.
- `paper_uk/figures/` (PNG + SVG) and `paper_uk/figures/scripts/`.
- `paper_uk/NUMBERS_TRACE.md`: for every number in the article, give the source file and JSON path.
- Length: 12–20 pages, 12–16 figures, 6–8 tables.
- Run a final self-check:
  - every number traced;
  - no sealed paths read;
  - no overclaim;
  - the novelty section uses «вперше / удосконалено / набуло подальшого розвитку»;
  - the reference list is complete.
