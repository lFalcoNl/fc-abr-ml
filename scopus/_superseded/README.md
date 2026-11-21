# Superseded / unverified paper drafts — DO NOT SUBMIT

The two Markdown drafts in this directory have been **quarantined** because the
project's own submission audit found that they contain **fabricated, unverifiable
headline numbers**. They are retained only for provenance/history and **must not
be submitted, cited, or used as a source of results.**

## Files

- `final_scopus_paper.md`
- `scopus_draft_paper.md`  (byte-for-byte identical copy of the above)

## Why they are superseded

Per `scopus/final_versions/AUDIT_REPORT.md` (Scopus Submission Audit &
Remediation Report, 2026-06-10, §1 "Reject-severity"), the earlier `.md` drafts:

- Claimed headline figures — **+33.0 % overall, +45.7–54.5 % per baseline,
  +176 % hard, +13.1 % medium, p = 0.0024, 95 % CI [+2.9, +17.7]** — where the
  strings `+176 %`, `54.5 %`, `33.0 %`, `p=0.0024`, `[+2.9,+17.7]`
  **"appear in no data or code file — only in the drafts."**
- Asserted a statistical significance that **does not exist** (true net-QoE
  Wilcoxon p = 0.3394, n.s.; significant in the *wrong* direction under
  Pensieve-linear QoE).
- Referenced a **non-existent metric label** ("QoE v10"); the code
  self-identifies as `qoe_0_100_v9_survival`.
- Used a **wrong QoE formula** (6-factor multiplicative vs the actual 2-factor
  code form) and contained **internally inconsistent result tables** that
  contradicted the v9 data by sign on ≥2 traces.

The audit's verdict on these drafts: **"NOT Scopus-ready — desk-reject risk
(fabricated/unverifiable headline numbers)."**

## What to use instead

The corrected, canonical manuscripts live in `scopus/final_versions/`
(`Makohon_ABR_Scopus-style_FINAL_20260617.docx` / `…IEEE-style…` twins, and the
`Makohon_ABR_HeraldKhNU_v2_20260715.docx` journal submission).

**Correction (2026-07-15 audit, finding C-M2):** an earlier version of this note
said the final versions score with `scripts/paper_metrics.py` over the
`qoe_0_100_v9_survival` metric. That is NOT how the canonical documents are built.
The supervisor rejected the custom survival metric; the final twins and the Herald
v2 recompute every number under the **cited linear QoE** (Yin/Mao, mu = R_max) via
the committed `scripts/score_linear_qoe.py` over the frozen `backend/heldout_isolated`
evidence. `AUDIT_REPORT.md` in `final_versions/` documents the SUPERSEDED v9-survival
drafts and does not apply to the current linear-QoE twins; see
`_work/publication_audit_2026-07-02.md` and `_work/audit_full_20260715/` for the
current audits.

---
*Quarantined 2026-06-25 as part of a reproducibility-hygiene pass. No code,
dataset, model, `.docx`, or `AUDIT_REPORT.md` was modified.*
