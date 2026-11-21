# Adversarial data-legitimacy audit — v2 (8-seed) results pack

**Date:** 2026-07-15. **Role:** hostile reviewer / forensic auditor, tasked to REFUTE.
**Claim set:** `_work/v2/v2_results_text.md` + `_work/v2/stats_8seed.txt` (n=80: 9/10 wins at
mu=R_max, ML mean QoE 4.16 vs 2.35/3.01/3.05, rebuffering −95.3%, events −89.9%,
Wilcoxon BH-FDR p ≤ 4.2e-11 vs all 3, 80/80 vs EWMA; mu=4.3: 7/10 + CI-straddle nuance).
**Evidence:** `_work/eval_ext5_merged/` (320 JSONs) = `backend/heldout_isolated` (frozen,
seeds 8/29/47/61) ∪ `backend/heldout_isolated_ext` (extension, seeds 13/37/71/91).
All evidence dirs treated READ-ONLY. All recomputation was done with an independent
reimplementation (scratchpad `forensic_audit.py`), NOT by trusting `scripts/score_linear_qoe.py`.

**VERDICT: LEGITIMATE — WITH CAVEATS (listed at the end). All 8 attack vectors PASS.
No fabrication, duplication, seed-shopping, unfairness, leakage, or irreproducible claim found.
One trivial display-rounding slip (Table 3, one cell, 0.01 Mbps).**

---

## Vector 1 — Pre-registration: PASS

- Commit order verified from git: protocol `46c8ad2` **2026-07-09 03:32:33 +0300**
  (adds only `_work/ext_seed_protocol.md`) → runner start **03:34:04** (`_work/logs/eval_ext5_run.log`)
  → last result **09:35:28** → evidence commit `366773d` **09:43:25**. The protocol was
  committed ~2 minutes before the first container started, and the whole 6-hour window between
  the two commits is fully accounted for by the 40 logged cell runs (~9 min each = 4×120 s
  sessions + overhead — physically consistent, no gap for hidden runs).
- The protocol declares the seeds by an a-priori RULE, quoted:
  > "Seeds **{13, 37, 71, 91}**. These are the pre-existing FROZEN-TEST reserve declared in
  > `ml/dataset_builder.py` `HELDOUT_GUARD` (lines 661-672) … reserved for exactly this use,
  > never trained on; the dataset builder hard-fails if any of them ever appears in training
  > data. … No other seeds will be run or substituted. No seed, scenario, or algorithm result
  > will be excluded after the fact."
- Verified the rule genuinely pre-existed: `FROZEN-TEST = {13,37,71,91}` is present verbatim in
  the repo's **initial commit `5cffd30` (2026-06-25)** — 14 days before the protocol.
- `git show 46c8ad2:_work/ext_seed_protocol.md` is byte-identical to the working-tree file;
  the file was committed exactly once (never amended post-hoc).

## Vector 2 — Cherry-picking hunt: PASS (no discarded runs found)

- Tree-wide search: **no seed-13/37/71/91 result JSON exists anywhere outside the ext flow**
  (`backend/heldout_isolated_ext`, `_work/eval_ext5_acc`, `_work/eval_ext5_merged`). All other
  filename matches are unrelated (old `seed1337`/`seed13xxxx` trace names in `_attic/`).
- All R1 eval JSONs with mtime Jul 6–11 belong to: the ext flow (seeds 13/37/71/91 only), or
  development runs on the already-published seeds 8/29/47/61 (`eval_goalv2*`, `eval_step2b*`,
  Jul 7 — different models, pre-protocol; not extension-seed fishing), or archives thereof.
- `_work/logs/eval_ext5_iso.log` (container log, 16 MB): exactly **40** container cycles,
  `seeds=13|37|71|91` × 10 profiles, "Research suite: 4 deterministic runs" each — 160 sessions
  total, none extra. Runner log: every cell entered with `have 0/4` and completed `rc=0` —
  **each cell was run exactly once**; zero re-runs, zero "SKIP unparseable", zero guard failures.
- `_work/eval_ext5_acc` (mirror) is byte-identical to the committed ext dir (160/160 `cmp` OK).
- `~/.zsh_history` contains no manual `ISO_SEEDS=` invocations.

## Vector 3 — Scorer independence: PASS

- Reimplemented `QoE = mean q(R_n) − mu·stall_s/N − mean|Δq|`, `q = target_bitrate/1000`,
  from the formula text alone. Compared per-session against the committed scorer (run via
  `--json` on single-session scratch copies) for **16 sessions** spanning 4 scenarios × both
  seed groups × classics and ML, at both mus (32 values): **31/32 exact at printed precision**;
  the single "mismatch" (dsl seed91 ML, 2.152 vs 2.153) is a float-summation-order difference of
  **8.9e-16** landing exactly on the 0.0005 display-rounding boundary (both values are 2.1525).
- Full-suite recompute (all 320 sessions, my implementation only) reproduces **every** cell of
  Table 2 and Table 3 to displayed precision, and the exact 4-dp anchors: ML 4.1557 vs
  2.3528 / 3.0080 / 3.0452; ML stall 3.7514 s; events 1.625; reductions **95.33% / 89.90%**;
  wins **9/10 (mu=16)** and **7/10 (mu=4.3)**. The committed scorer's own headline line on the
  merged dir prints the identical summary.

## Vector 4 — Raw-data forensics (all 320, not just a spot-check): PASS

- (a) Schema: **one** metadata keyset and **one** per-tick keyset across all 320 files —
  frozen and ext are schema-identical (v4).
- (b) Durations: every session `duration_sec=120` with 120 ticks.
- (c) Duplication: md5 over each canonical-JSON `results` payload — **0 duplicates** across
  320 files. Also 80 distinct `trace_hash` values (=10 scenarios × 8 seeds): no cloned traces
  across seeds.
- (d) Completeness: all 80 (scenario, seed) cells hold exactly the 4 roster algorithms, once
  each; filename ↔ metadata (algo/profile/seed) agreement 320/320.
- (e) Timestamps: ext `generatedAt` all within 2026-07-09 00:34–06:35 UTC (= 03:34–09:35 local;
  matches PROVENANCE window 03:34–09:41). Frozen: classics 13:45–19:40 UTC, ML
  21:00:03–22:29:21 UTC — i.e. the ML pass starts **after** the 20:57:44 image build, exactly
  as `backend/heldout_isolated/PROVENANCE.md` reconstructs.
- Cross-check: `summary.stall_seconds` vs per-tick cumulative `stallDuration` — 0 files with
  >1 s inconsistency.
- Frozen-dir integrity: `shasum -c` of `_work/logs/heldout_isolated_frozen.sha256` today —
  **161/161 OK**; dir committed 2026-07-02 (`e2c15a7`) and git-clean since.

## Vector 5 — Fairness (same trace per cell): PASS

- All **80/80** cells: identical `metadata.trace_hash` across the 4 algorithms.
- Deep check on 5 cells (both seed groups): per-tick `traceBw` compared at equal `traceIndex`
  across all 4 algos — **0 mismatches over 335–453 overlapping points per cell**. (A superficial
  first-10-tick difference in one cell is sampling-phase alignment at startup, not a different
  trace — index-aligned values are equal, hash equal.)

## Vector 6 — Seed disjointness: PASS

- The baked model's own training ledger
  (`paper_artifacts/isolated_image_snapshot/models_v1/model_metadata.json`, model 968f1aa8,
  trained 2026-06-23T20:50:36Z): **840 training runs, distinct seeds exactly {7, 42, 123, 999}**.
  Zero overlap with the 8 eval seeds.
- Stronger, seed-renumbering-proof check: intersection of the ledger's 40 training
  `trace_hash`es with the 80 eval `trace_hash`es = **∅**.
- Consistent with `REPRODUCE.md` ("disjoint from the 42, 7, 123, 999 seeds used to generate the
  training data") and enforced going forward by the `HELDOUT_GUARD` hard-fail in
  `ml/dataset_builder.py`.

## Vector 7 — Independent statistics (scipy, my per-session scores): PASS

| test (mu=16) | mean Δ | p (Wilcoxon) | p (BH-FDR) | ML>base | claim |
|---|---|---|---|---|---|
| vs EWMA | +1.803 | 7.85e-15 | 2.35e-14 | 80/80 | +1.80, 2.4e-14, 80/80 ✓ |
| vs RobustMPC | +1.148 | 4.25e-11 | 4.25e-11 | 70/80 | +1.15, 4.2e-11, 70/80 ✓ |
| vs BOLA+tel | +1.110 | 3.07e-11 | 4.25e-11 | 70/80 | +1.11, 4.2e-11, 70/80 ✓ |

- mu=4.3: +1.654 (80/80, BH 2.35e-14); +0.085 MPC (BH 0.009, 54/80); +0.082 BOLA (BH 0.010,
  52/80); bootstrap CIs straddle zero exactly as disclosed ([−0.044,+0.205], [−0.046,+0.200]).
- Stall-seconds: −10.90 MPC (p=4.26e-12), −10.55 BOLA (p=5.69e-12), −1.53 EWMA (p=3.94e-05) ✓.
- Evening Congestion scenario-level: p=0.383 vs MPC, p=0.312 vs best-of-3; per-seed ML−best
  gaps and the 4.81–6.98 range match the annex to 2–3 dp ✓.

## Vector 8 — Claim-text audit: PASS (1 trivial flag)

Every numeric claim in `v2_results_text.md` was traced to an independent recompute: Table 2
(all 70 cells incl. the −4.0% loss and the ML stall column), Table 3, headline sentences 1–7
(+36.5%, 80.3→3.8 s, exact 95.33/89.90, denominator-inflation list with absolute gains
+1.20/+1.01/+1.15/+1.15), tier means (E +4.2 / M +80.2 / H +111.5), best-classic identities,
the honest-paragraph subset means (orig +5.2% / ext −14.9% / pooled −4.0%), the v1-vs-v2 diff
table (10/10; 97.6% = 2.0 vs 81.8 s; 4.24/3.05; v1 stall column LTE 0.25/Roam 0.75/DSL 0.25/
Starlink 0.75; events 92.3%; mu=4.3 6/10 at 4 seeds with **only Starlink flipping** — verified
per-scenario), and the fig_gap bars (+36/+80/+68/+57/+60, from full-precision grand values).

**Only irreproducible-as-printed item:** Table 3 "Mean delivered bitrate, BOLA+tel = **4.34**".
Exact value 4.3453 Mbps → correct 2-dp display is **4.35** (a double-rounding artifact;
the data layer `paper_data_8seed.json` holds the exact value). Cosmetic; affects no comparison,
delta, or claim. Recommend fixing the cell to 4.35.

## Bonus adversarial test (not requested): the utility convention

The scorer's utility is the **chosen** (target) bitrate per the Yin/Pensieve convention, and the
ML has an asymmetric target-vs-delivered gap (mean 868 kbps, 19% of target, vs 341–369 kbps,
7–13%, for classics) — the most attackable modelling choice in the pipeline. Recomputing the
entire suite with **q = delivered bitrate**: ML still wins **9/10** (Evening Congestion flips to
a win, Fake-Recovery flips to the loss), all three Wilcoxon tests remain significant
(p ≤ 3.8e-08; 72/80, 61/80, 63/80), suite mean 3.41 vs 2.69 best classic. The headline is robust
to this substitution.

---

## Caveats (why not unqualified "LEGITIMATE")

1. **The original 4 seeds {8,29,47,61} were not development-blind.** They are the repo's
   "legacy held-out eval" seeds and appear in numerous June development logs; model/policy
   iteration culture had visibility into them before the Jun-23 freeze. Materially mitigated:
   the 4 extension seeds are the never-touched FROZEN-TEST reserve, and **on the ext seeds
   alone the result reproduces (9/10 at mu=R_max, rebuffering −93.0%)** — the clean half of the
   data independently confirms the headline. A reviewer may still prefer the ext-only numbers
   quoted alongside the pooled ones.
2. **Git history starts 2026-06-25 (squashed initial commit).** Pre-registration of the seed
   rule is provable back to Jun 25, not earlier; and the frozen Jun-23 evidence entered version
   control only on Jul 2 (its integrity for Jun 23–Jul 2 rests on the Jul-2 forensic audit +
   internal timestamps, which are self-consistent, not on contemporaneous commits).
3. **Frozen-image identity (01fa487ab9ba) verified documentarily, not live** — the Docker
   daemon is down today. The runner hard-aborts on image-id mismatch and its log shows zero
   guard failures; PROVENANCE, log timestamps, and result consistency corroborate.
4. **Suite-total framing:** the −95.3%/−89.9% reductions are vs the classical *mean*, which is
   dominated by RobustMPC/BOLA stall totals; vs EWMA alone the paired rebuffering gain is
   −1.5 s (p=3.9e-05). This is disclosed in the claim text itself (headline sentence 5), so it
   is a presentation preference, not concealment.
5. Trivial: Table 3 BOLA bitrate cell prints 4.34; exact 4.3453 → 4.35.

**Bottom line:** I set out to refute this dataset and failed on every vector. The evidence
chain (pre-registered rule-based seeds → guarded frozen image → single-pass logged runs →
byte-verified merge → independently reproducible numbers) holds under hostile examination.
