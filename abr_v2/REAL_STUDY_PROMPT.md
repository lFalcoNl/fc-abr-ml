# Master prompt: real-scenario ABR study, strict novelty check, and a Ukrainian publication

Give this whole file to an agent working in the `fc-abr` repository (branch of the current study). It is
self-contained. Every number that ends up in the paper must come from a committed file produced by a run
this prompt describes. If something cannot be done, the agent says so and stops that step; it never fills
the gap with an estimate.

---

## 0. Standing rules (apply to every step)

1. No fabrication, no metric gaming, no hiding losses, no invented citations. Every claim in the paper
   points to a committed file (JSON or Markdown report) or a CI run log.
2. No tuning on test data. The test split is fixed and committed before any training. The selection
   rule (which model, which settings) is committed before the test set is scored, and the test set is
   scored once. A rerun on the same test set after changing anything is not allowed; a new
   pre-registered test set is.
3. Baselines are never weakened: each runs with its published default parameters, and any parameter
   that must be adapted to our ladder is adapted by a rule written down before scoring.
4. Only the proposed controller may be learned. Every competitor is a real-world algorithm (section 3).
   A learned academic controller (Pensieve) may appear only as a clearly labelled reference row.
5. Never modify `scopus/final_versions/*FINAL*`, `paper_artifacts/`, `backend/heldout_isolated*`.
6. No em or en dashes in documents.
7. Real datasets are downloaded only by `datasets/real_traces/fetch_core.sh` and
   `fetch_expansion.sh` and verified against `MANIFEST.sha256`. If the local network blocks the
   hosts, run the study in GitHub Actions (a workflow that fetches, trains, scores and uploads the
   reports) and commit the reports with the CI run URL.

## 1. Build the real scenarios (2 easy, 5 medium, 5 hard; 12 in total)

The request named "10 scenarios: 2 easy, 5 medium, 5 hard". Those counts add up to 12, so the counts per
level are kept and the total is 12. If the owner confirms 10, drop the two medium scenarios with the
fewest test windows.

Source: only measured traces, no synthetic generator.

| dataset | recordings | candidate scenario groups |
|---|---|---|
| Norway/Telenor 3G-HSDPA (Riiser et al., MMSys 2013, doi:10.1145/2483977.2483991) | 86 logs, 11 routes | bus, metro, tram (3 routes), ferry, car (3 routes), train (2 routes) |
| Belgium 4G/LTE (van der Hooft et al., IEEE Comm. Letters 2016, doi:10.1109/LCOMM.2016.2601087) | 40 logs | foot, bicycle, bus, tram, train, car |
| Irish 5G (Raca et al., MMSys 2020, doi:10.1145/3339825.3394938) | 21 download sessions | driving, static |

Procedure (write it as code, `abr_v2/src/abr/data/real_scenarios.py`, with a unit test):

1. A scenario is (dataset, mobility mode or route). Read the mode or route from the file path or the
   dataset's own metadata; never from the bandwidth.
2. Cut every recording into non-overlapping 240 s windows (`real_traces.windows`).
3. Compute a difficulty index for each candidate scenario from bandwidth alone, before any controller
   runs. Use the mean rank of three numbers per scenario:
   * outage share: seconds below 300 kbit/s;
   * coefficient of variation of the 1 s goodput;
   * minus the median goodput.
4. Keep candidates with at least 6 windows. Rank by the index. The 2 lowest are easy, the 5 highest
   are hard, and the 5 nearest the middle are medium. Write the table (scenario, windows,
   recordings, three numbers, index, level) to `evidence/real12/scenarios.md` and commit it.
5. Split each scenario by RECORDING into train 60%, validation 20% and test 20%, at least 2 test
   recordings, using a fixed blake2b-seeded shuffle. Record the split as a manifest with content
   digests, and assert no recording appears on two sides. Commit the manifest before training.
6. A short sentence per scenario says what it is (for example "Oslo metro, 3G, tunnels and
   handovers").

## 2. Strict novelty validation (do this before building anything new)

1. State the candidate contribution in one sentence. The current one is
   `abr_v2/evidence/hard/CONTRIBUTION.md`: online conformal risk control of a chance-constrained,
   learned-forecast MPC, giving a distribution-free bound on long-run stall frequency.
2. Search at least: Google Scholar, arXiv (cs.NI, cs.MM, cs.LG, eess.SY), ACM DL (MMSys, NOSSDAV,
   SIGCOMM, CoNEXT, IMC), IEEE Xplore (INFOCOM, TMM, JSAC, ICME, TON) and Semantic Scholar. Use the
   queries "conformal" + "bitrate adaptation", "adaptive conformal inference" + "video streaming",
   "risk control" + "ABR", "stall guarantee" + "ABR", "chance-constrained MPC" + "video",
   "uncertainty-aware ABR", "safe RL" + "ABR", "rebuffering guarantee".
3. For every hit that touches the claim, record title, venue, year and DOI or arXiv id. Confirm each
   one exists (open its page or Crossref). Note what it does and the difference from ours, in a table
   in `evidence/real12/NOVELTY.md`.
4. Verdict rules:
   * Novel only if no paper combines (a) an online calibration whose target is the realised
     stall or QoE loss, (b) a distribution-free long-run guarantee, and (c) an ABR controller.
   * If a paper already does it, the contribution must be rebuilt. Pick the strongest remaining gap,
     state it, and repeat this section until the verdict is "novel".
   * The agent may fully redesign the controller if needed.
5. Also list what is NOT new, for example quantile forecasting and MPC for ABR. The paper must say
   it.

## 3. Real-world competitors

Implement each one faithfully, from its paper or the open-source player code, in
`abr_v2/src/abr/policy/realworld.py`, with a test per algorithm against a hand-computed decision:

| competitor | source | deployed in |
|---|---|---|
| BBA-0 (buffer-based) | Huang et al., SIGCOMM 2014 | Netflix experiment |
| BOLA | Spiteri et al., INFOCOM 2016 | dash.js |
| dash.js DYNAMIC (BOLA + throughput rule, switching on buffer) | Spiteri et al., MMSys 2018 | dash.js default |
| Throughput rule (safety factor 0.9) | dash.js `ThroughputRule` | dash.js |
| hls.js EWMA (fast and slow half-life, take the minimum) | hls.js `EwmaBandWidthEstimator` | hls.js default |
| FESTIVE | Jiang et al., CoNEXT 2012 | reference |
| RobustMPC | Yin et al., SIGCOMM 2015 | reference, widely used |

Parameters are the published defaults, scaled to our ladder and buffer only by a rule written in
`evidence/real12/BASELINES.md` before scoring.

## 4. Teach the ML until it wins (development data only)

1. Train on the real TRAIN recordings of the 12 scenarios. The synthetic generator may be used for
   pretraining only, and that must be disclosed.
2. Select everything (architecture, features, horizon, alpha, eta, calibration) on the VALIDATION
   recordings only. Log every configuration tried, with its validation score, in
   `evidence/real12/DEVELOPMENT.md`, including the failures.
3. Train each learned component with at least 3 seeds. Report the mean and the spread on
   validation. The selected checkpoint is chosen by a rule fixed in advance (best validation score,
   or median seed), never by test performance.
4. Keep improving on validation until the model beats every competitor there in at least 10 of the 12
   scenarios, and pooled, with margin. If after a real effort it cannot, say so and report what
   limits it. Never touch the test split for that.
5. Ablations to keep: learned forecast replaced by a classical one; online control off; the chance
   constraint off.

## 5. Pre-register and run the test once

1. Commit `evidence/real12/RULE.md` and `evidence/real12/lock.json` (every model file with sha256)
   before scoring. The rule defines the following.
   * Primary metric: linear QoE (mu = 16, startup priced).
   * Secondary metrics: every metric in `abr/eval/extra_metrics.py`, including ITU-T P.1203 O46.
   * Tests: paired t-test per scenario and pooled vs each competitor, Benjamini-Hochberg over all
     tests, Wilcoxon as a check.
   * Win: significantly better than every competitor pooled; per-scenario wins counted and
     reported.
   * The stall-budget stream test: realised stall share vs the bound, with online control on and
     off.
2. Run the test once (in CI if the datasets cannot be fetched locally). Commit the JSON and Markdown
   reports and the CI run URL. Report every scenario, including losses.
3. Effect sizes: mean difference with a 95% bootstrap confidence interval, percent of baseline, and
   sessions won.

## 6. The Ukrainian publication (only after section 5 is committed)

1. Study the house style of the existing papers before writing:
   * `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx`: Herald of Khmelnytskyi National
     University, bilingual head matter, OMML equations, DSTU 8302 references.
   * `scopus/final_versions/Makohon_ABR_DRAFT_for_supervisor_20260810.docx`.
   * Their audit notes in `scopus/` and `_work/`.

   Copy their structure, never their numbers.
2. Write a full paper in Ukrainian, as a new file (never overwrite a FINAL), with these parts:
   * title;
   * UDC;
   * abstract and keywords in Ukrainian and English;
   * introduction;
   * related work (from NOVELTY.md, with an explicit "what is new" paragraph);
   * problem statement;
   * method, with the forecaster, the chance-constrained MPC, the online risk control and the
     theorem with proof;
   * experimental setup: the 12 scenarios with the difficulty table, the split, the competitors with
     parameters, metrics and statistics;
   * results: the per-scenario table, pooled tests, secondary metrics, the stall-budget test and
     ablations;
   * discussion and threats to validity, with every limitation from the reports;
   * conclusions;
   * references in DSTU 8302, every one verified.
3. Every number in the paper is copied from a committed report, with a table mapping each number
   to its source file (`evidence/real12/NUMBERS_MAP.md`). A script re-reads the reports and checks
   that each mapped number appears in the text.
4. Figures: per-scenario QoE bars with confidence intervals, a stall-share vs alpha plot, and a
   difficulty-index table, generated by a committed script from the reports.
5. Before delivery, run a supervisor-style audit against the paper:
   * every claim has evidence;
   * no test-set tuning;
   * baselines are faithful;
   * the novelty table is complete;
   * the statistics are correct;
   * the language is clean.

   Fix what it finds, then deliver the .docx and a one-page summary of claims, evidence and
   limitations.
