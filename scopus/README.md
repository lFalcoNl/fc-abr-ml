# scopus/ — publication directory

## Canonical papers (two venue tracks)

**Journal submission (Herald KhNU, Category-B) — 8-seed primary:**
- `final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx` (v2)

Held-out evidence = 8 seeds (pre-declared 8/29/47/61 + pre-registered reserve
13/37/71/91) x 10 scenarios x 4 algorithms, `_work/eval_ext5_merged` (= union of
`backend/heldout_isolated` + `backend/heldout_isolated_ext`, both frozen): **9/10 wins**
at linear QoE mu=R_max (4.16 vs 2.35/3.01/3.05), -95.3% rebuffering, -89.9% stall
events, AUC 0.9989, Wilcoxon BH-FDR p <= 4.3x10^-11; mu=4.3 sensitivity 7/10.
Evening-congestion reverses to -4% (near-parity, p=0.38), reported openly. Journal-
formatted (bilingual head-matter, native OMML equations, ДСТУ-8302 refs); all 21
supervisor comments closed; self-audited 2026-07-15 (`_work/audit_full_20260715/`).

**Scopus-style / IEEE-style twins — 4-seed pre-declared protocol:**
- `final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`
- `final_versions/Makohon_ABR_IEEE-style_FINAL_20260617.docx` (same content, IEEE layout)

Carry the verified claims of the frozen isolated run (`backend/heldout_isolated`,
model `968f1aa80453458e`, seeds 8/29/47/61): 10/10 wins at linear QoE mu=R_max
(4.24 vs 2.26/2.99/3.05), -97.6% rebuffering, -92.3% stall events, AUC 0.9989,
Wilcoxon BH-FDR p <= 3.3x10^-7; mu=4.3 sensitivity 6/10 with aggregate p <= 0.021
(disclosed in sections 6.5 and 9). Section 9 carries the pre-registered 8-seed
robustness extension (confirms 9/10). Corrected + armored per the 2026-07-02/03
publication audit (`_work/publication_audit_2026-07-02.md`) and the 2026-07-11
supervisor-comment pass. The two tracks are mutually consistent — every delta
(10/10 vs 9/10, 97.6% vs 95.3%) is protocol-scoped and cross-declared.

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

- Herald v2: fill `[Установа]`, `[Науковий ступінь / посада]`, ORCID, `[Institution]`,
  Accepted/Published dates, DOI suffix; native Ukrainian proofread of the анотація;
  submission pack (declaration, plagiarism report, review, fee ~1,925 UAH + 50 UAH DOI).
- Twins: fill `[Institution]` and `[ORCID]`; DOI line is `to-be-assigned`.
