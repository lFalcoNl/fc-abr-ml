# scopus/ — publication directory

## Canonical papers

- `final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`
- `final_versions/Makohon_ABR_IEEE-style_FINAL_20260617.docx` (same content, IEEE layout)

Both carry the verified claims of the frozen isolated run (`backend/heldout_isolated`,
model `968f1aa80453458e`, seeds 8/29/47/61): 10/10 wins at linear QoE mu=R_max
(4.24 vs 2.26/2.99/3.05), -97.6% rebuffering, -92.3% stall events, AUC 0.9989,
Wilcoxon BH-FDR p <= 3.3x10^-7; mu=4.3 sensitivity 6/10 with aggregate p <= 0.021
(disclosed in sections 6.5 and 9). Corrected + armored per the 2026-07-02/03
publication audit (`_work/publication_audit_2026-07-02.md`).

## Evidence

- `heldout_scores.json` — committed deterministic score snapshot (regenerate with
  `python3 scripts/score_linear_qoe.py backend/heldout_isolated`; must match exactly).
- `final_versions/charts_v2/` — the 14 figures embedded in the twins (byte-verified).
- Pinned run artifacts: `../paper_artifacts/` (sha256 MANIFEST).

## History (quarantined — do not cite)

- `_superseded/` — pre-audit drafts and the June-6 generation batch
  (`june6_generation/`, `docx_superseded/`): retired 0-100 QoE metric, cherry-picked
  per-seed selections, fabricated draft numbers. Kept for provenance only; every
  claim in these files is superseded by the canonical twins.
- `predictive_scoped/` — a separate scoped study (predictive-advantage suite),
  not part of the canonical submission.
- `report/` — PhD annual-report documents.
- `work/` — internal working notes of past paper generations (stale; note its
  EVAL_PROTOCOL.md pre-registered different seeds {64,96,160,224} than the final
  8/29/47/61 — the final seed set is documented in REPRODUCE.md and the paper).

## Submission blockers (user actions)

Fill `[Institution]` and `[ORCID]` in both twins; DOI line is `to-be-assigned`.
