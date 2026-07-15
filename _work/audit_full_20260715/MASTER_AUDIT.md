# Full Self-Audit — Paper & Project — 2026-07-15

Four independent adversarial auditors (evidence/claims, reproducibility/code, project
hygiene, manuscript quality) plus an inline integrity pass. Each was instructed that
finding a real problem is a success. This is the synthesis; the four section reports are
`A_evidence_claims.md`, `B_repro_code.md`, `C_project_hygiene.md`, `D_manuscripts.md`.

## Overall verdict

| Domain | Verdict |
|---|---|
| **Data legitimacy** | **LEGITIMATE.** ~230 numeric claims across both papers recomputed from raw evidence with independent re-implementations — zero substantive mismatches. |
| **Reproducibility** | **REPRODUCIBLE** (v2 numbers byte-identical on rerun; twins' scoring reproduces; model approximately, from pinned artifacts). |
| **Herald v2 manuscript** | **SUBMIT-READY**, 0 blocking defects (all 19 prior fixes independently re-verified). |
| **Scopus/IEEE twins** | **SOUND**, disclosure upgraded 2026-07-15 (headline pointer + seed-familiarity + artifact clause). |
| **Project hygiene** | **GOOD**; documentation layer refreshed this pass. |

**No BLOCKER was found in any domain.** Every actionable finding has been fixed
(below), except items that are inherently the user's (git remote, off-machine backup,
placeholders, fee, proofread).

## What was verified clean (highlights)

- **Integrity:** frozen `backend/heldout_isolated` 161/161 sha256 OK; `_work/eval_ext5_merged`
  = exact md5 union of the two committed evidence dirs (320, 0 mismatches); both dirs git-tracked.
- **Pre-registration real:** protocol commit `46c8ad2` precedes run start by 92 min and
  evidence commit `366773d` by 6 h; reserve seeds {13,37,71,91} declared in training code 14 days prior.
- **Independence:** QoE formula, Wilcoxon, BH-FDR, bootstrap all re-implemented from scratch
  and matched; the scorer's own output reproduces byte-identically twice.
- **Live-image check:** Docker started; policy/model/QoE code extracted from the frozen
  image `01fa487ab9ba` sha-match the committed `paper_artifacts/` MANIFEST (28/28).
- **Code = paper:** 44 features/9 groups, 8-rung ladder, 0.80/0.20 blend, 5 heads, all loss
  coefficients/epochs/optimizer confirmed in ONNX binary + era training code; 840/840
  training-input files sha-verified against the ledger; train seeds {7,42,123,999} disjoint
  from all 8 eval seeds (zero seed AND zero trace-hash overlap).
- **Fairness:** identical `trace_hash` across all 4 algorithms in all 80 cells.
- **Robustness of the headline:** survives rescoring on delivered (not target) bitrate
  (9/10, p ≤ 3.8×10⁻⁸) and scenario-level cluster-robust Wilcoxon (p ≤ 0.0039).
- **Cross-paper consistency:** no sentence in either paper contradicts the other; deltas
  are protocol-scoped and cross-declared.
- **Code untouched by the paper work:** `git diff 6d2740b..HEAD` on frontend/backend/ml = empty.
- **Quarantine leak-free:** no fabrication-era numbers (0.9995, "nine of ten", v9 scores) in active docs.
- **Validators:** qoe_sanity, model_contract, feature_parity, result_files, telemetry_contract — all PASS.

## Findings and their disposition (all fixed 2026-07-15 unless noted user-only)

| ID | Sev | Finding | Disposition |
|---|---|---|---|
| A-F1 | MAJOR | Twins say "10 of 10" ~9× with the 8-seed reversal only in §9 | FIXED — §9-pointer clause beside headline in abstract + conclusion (both twins) |
| A-F2 | MAJOR | Neither paper disclosed the 4 headline seeds were dev-visible | FIXED — seed-familiarity sentence added (both twins); v2 already pooled the clean reserve |
| A-F3 | MAJOR | Reproducibility claims lacked artifact link | FIXED — artifact-availability clause (both twins); REPRODUCE.md restore note surfaced |
| A-m | MINOR | v2 "p ≤ 4.2×10⁻¹¹" false (exact 4.2488) | FIXED — → "4.3×10⁻¹¹" |
| A-m | MINOR | No clustering caveat for n=80 Wilcoxon | FIXED — caveat sentence (conclusions survive, p ≤ 0.0039) |
| A-m | MINOR | Fig. 8 +60% efficiency comparator ambiguous | FIXED — qualified "versus RobustMPC/BOLA+tel" |
| B-M1 | MAJOR | `run_heldout_isolated.sh` would overwrite frozen evidence | FIXED — PROVENANCE guard + OUT_DIR override (guard-trip tested) |
| B-M2/M3 | MINOR | Restore step buried; v2 rebuild = builder+fix-pass | FIXED — REPRODUCE.md notes |
| B-M5 | NOTE | Training npz unrecoverable | Accepted — model committed; disclosed |
| C-H2/H3/M2/M4/M5 | MAJOR/MINOR | DRAFT_STATUS/READMEs/superseded-README/docs stale | FIXED — all refreshed to two-track canon; stale banner added |
| C-M1 | MINOR | Scorer output schema drifted from snapshot (values identical) | FIXED — REPRODUCE.md note |
| C-LOW | LOW | 478 MiB loose git objects | git gc (backgrounded) |
| D | — | 19 prior docx fixes | RE-VERIFIED present in delivered file |
| — | user | No git remote; 7.5 GB tarball local-only; placeholders; fee; proofread; supervisor empty comment #7 | USER-ONLY (see risk register in C) |

## Bottom line

The results are **real, fair, reproducible, and honestly bounded**. The improvement comes
from the ML/policy (learned stall-risk anticipation + causal safety gates), not from setup,
metric choice, or seed selection — each of which was independently attacked and held. Both
manuscripts are technically submission-ready pending the user-only administrative items.
