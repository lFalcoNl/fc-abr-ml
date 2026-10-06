# Where every number in the paper comes from

Paper: scopus/final_versions/Makohon_ABR_UA_RC-ABR_real10_20261006.docx, built by scripts_real10_paper_docx.py.
No number is typed by hand: the builder formats every value from paper/numbers.json, which
scripts_real10_paper.py computes from the committed evidence below. scripts_real10_paper_check.py re-reads
test/report.md (written by the CI test run, CI run 37482957275) independently and checks 59 items:
numbers.json against the report, the paper text against numbers.json, no em or en dash, and every reference
cited. Run: `PYTHONPATH=src python scripts_real10_paper_check.py <docx>` (exit 0 = all pass).

| paper item | value source | computed by |
|---|---|---|
| Table 1 (scenarios, outage, CoV, median, index, windows) | evidence/real10/scenarios.json (CI run 37448556243) | real_scenarios.manifest |
| Table 2 (competitor parameters) | evidence/real10/BASELINES.md, src/abr/policy/{classics,realworld}.py | by hand from the code (no numbers measured) |
| Table 3, Fig. 2 (QoE by level and pooled, rebuffer, stall sessions, startup, bitrate) | test/rows.json | numbers.json: qoe, metrics |
| Table 4 (paired diffs, 95% CI, sessions won, BH-adjusted p) | test/rows.json; same bootstrap (seed 0, 10000) and BH as report.md | numbers.json: tests |
| Fig. 3, "8 of 10", the two lost scenarios | test/rows.json | numbers.json: qoe[*][scenario], wins, best_comp_per_scenario |
| Secondary metrics paragraph, Fig. 5 | test/rows.json | numbers.json: metrics |
| Table 5 (ablations) | test/rows.json | numbers.json: qoe, wins, metrics |
| Table 6, Fig. 4, stress paragraph | test/rows.json "streams" (stream check of the locked model and the 3 pre-registered stress variants) | numbers.json: streams |
| Development paragraph (alpha 0.015 infeasible, CRC floor, d2 seeds) | dev/d1/rows.json, dev/d2/rows.json (validation only) | numbers.json: dev; CRC bound from dev/d1 log |
| Method constants (alpha, z0, eta, eta_g) | evidence/real10/lock.json | numbers.json: lock |
| Architecture constants (15 quantiles, 10 horizons, 128 hidden, 12 epochs, z range, regimes thresholds) | src/abr/policy/riskctl.py, src/abr/training/capacity.py, real10_specs/dev_d2.json | read from code |
