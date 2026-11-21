# Supervisor-style audit of the real-scenario paper (2026-10-06)

Each question a strict reviewer would ask, with the answer and where it is checked.

| question | answer | evidence |
|---|---|---|
| Are the scenarios real, and chosen without looking at results? | Yes. Three public measurement sets (Norway 3G, Belgium 4G, Ireland 5G), bytes pinned by SHA-256. Difficulty was computed from bandwidth alone and committed before any controller ran. | scenarios.json, MANIFEST.sha256, real_scenarios.py, CI run 37448556243 |
| Is there leakage between train, validation and test? | No. The split is by recording, and overlap is asserted by name and by content hash. | real_scenarios.split, tests/unit/test_real_scenarios.py |
| Was the test set used for tuning? | No. Development d1 to d4 used validation only. The rule and lock (with SHA-256 of models, code and rule) were committed before the one test run, and the script refuses a rerun. | DEVELOPMENT.md, RULE.md, lock.json, git history (95a1f94 before 5ec8307) |
| Are the competitors real and fairly configured? | Seven deployed or reference algorithms, none learned, with published defaults. Buffer thresholds are scaled by one stated rule, and the simplifications are listed. | BASELINES.md, realworld.py, tests/unit/test_realworld.py |
| Could a weak baseline inflate the win? | The claim is against the best competitor in each scope. FESTIVE and BBA-0 are weak in this setting (stated in the paper's limitations), but RobustMPC, BOLA and dash.js Throughput are strong, and the margin over the best one (+1.30 QoE, CI [+1.03; +1.59]) carries the claim. | Table 4 |
| Multiple comparisons? | Benjamini-Hochberg over all 28 pre-registered tests, with Wilcoxon as a check. Easy has n = 4, and the paper states the Wilcoxon floor of 0.125. | report.md |
| Seed luck? | All three forecaster seeds win 8/10 on validation and on test, with pooled QoE within 0.07 of each other. | Table 5, DEVELOPMENT.md d2 |
| Is the novelty real? | A strict search found no ABR controller with online risk control on the realised stall loss and a distribution-free bound, and none with per-regime bounds. What is NOT new is stated in the paper: the chance constraint (OSCAR), learned forecasts in MPC (Fugu), and the update rule itself (CDT, ACI). | NOVELTY.md, paper section "Аналіз сучасних джерел" |
| Is the online control actually doing anything? | Not within a 4-minute session at alpha 3%. The paper says so and credits the online control only with the stream results: with a 2x optimistic forecast, 3.3% stalls against 10.9% for the fixed level, and regime budgets at least halve stalls after a stall and at low buffer. | Table 6, Fig. 4, RULE.md "What may be claimed" |
| Are the theorems correct? | They are algebraic bounds for any loss sequence (the CDT argument), with the bottom-clip residual counted explicitly. They are tested on adversarial and simulated streams, and checked on the test streams. | tests/unit/test_riskctl.py (test_online_update_bound, test_regime_bounds_hold_on_a_stream) |
| Are losses and weaknesses hidden? | No. The paper reports the two lost scenarios, more quality switches, slightly lower bitrate and utilisation, the ties on QoE with mu 4.3 and P.1203, the infeasible alpha 1.5%, and the simulator-only evaluation. | paper "Де саме виникає перевага", "Обмеження", "Хід розробки" |
| Do the numbers in the text match the data? | Yes. Every number is generated from numbers.json, and 59 automated checks pass against the CI report. | NUMBERS_MAP.md, scripts_real10_paper_check.py |
| Are the references real? | Yes. Every new reference was opened on a publisher, repository, dblp, OpenAlex or arXiv page; the others come from the supervisor drafts. All 28 are cited, and no citation is out of range. | REFERENCES.md, check script |
| Are there em or en dashes? | None. | check script |

Open items for the author:
* Affiliation, ORCID and e-mail placeholders ([[PENDING]]).
* The page layout could not be rendered in the build environment (LibreOffice there cannot open any .docx, including the original template). Open the file in Word and check figure sizes and the table widths before submission.
* The SODA reference has no page range; the hls.js reference is a repository.
