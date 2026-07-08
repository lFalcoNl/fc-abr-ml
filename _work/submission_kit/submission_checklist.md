# Submission Checklist — administrative

Canonical manuscript: `scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`
(IEEE-layout twin: `Makohon_ABR_IEEE-style_FINAL_20260617.docx`, identical content).
All counts below were re-verified directly from the Scopus-style docx on 2026-07-08.

## 1. Blocking placeholders (must be filled in BOTH twins before submission)

- [ ] `[Institution]` — author block, line under "Department of Information Systems and Technologies".
- [ ] `[ORCID]` — same author block. Register (free) at https://orcid.org/register if not yet done;
      format `0000-000X-XXXX-XXXX`. Also enter it in the submission system profile.
- [ ] DOI line `https://doi.org/to-be-assigned` — leave as-is or delete; the journal assigns the DOI.
      (Some Eastern-European venues want the line present; IEEE/ACM/Elsevier templates do not have it.)
- [ ] UDC code `004.77:004.85:004.738.5` — KEEP for Eastern-European venues; REMOVE for
      IEEE/ACM/Elsevier venues (not part of their templates).
- [ ] Author line check: "P. Makohon", email `paulmakohon@icloud.com` — confirm the journal wants
      full given name ("Pavlo/Paul Makohon" [VERIFY preferred form]).

## 2. Manuscript inventory (verified 2026-07-08)

| Item | Verified value | Notes |
|---|---|---|
| Title | "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware 4K Ultra-High-Definition Streaming in Cloud Environments" | Matches PhD topic ("deploying information services in cloud environments"). NOTE: `REPRODUCE.md` quotes an older title variant ("...QoE-Aware Delivery of Streaming Services...") — harmless, but update REPRODUCE.md for consistency. |
| Abstract | **338 words** | Most venues cap 150–250 (IEEE TMM ~250, Elsevier typically ≤250 [VERIFY per venue]). Prepare a ~200-word trim; keep the four numbers: 10/10, 4.2 vs 2.3/3.0/3.0, −97.6%, p ≤ 3.3×10⁻⁷. |
| Keywords | **20** | Far above typical caps (IEEE ~4–8, Elsevier ~6 [VERIFY per venue]). Suggested top-6 cut: adaptive bitrate streaming; quality of experience; rebuffering; LSTM; stall-risk prediction; 4K UHD streaming. Full list preserved below. |
| Sections | 10 numbered + References | 1 Intro; 2 Baselines; 3 ML rationale; 4 Policy (4.1–4.5); 5 Methodology (5.1–5.8); 6 Results (6.1–6.5); 7 Eight-criterion comparison (7.1–7.8); 8 Mechanism analysis (8.1); 9 Scope & limitations; 10 Conclusion. |
| Figures | **15 embedded** (Figure 1–15) | All 15 verified byte-identical (md5) to PNGs in `scopus/final_versions/charts_v2/` on 2026-07-08. NOTE: the 2026-07-02 audit said "14 figures" — count TODAY is 15; the docx was last touched 2026-07-06. `charts_v2/` holds 16 PNGs; `fig_model_architecture.png` is NOT embedded (spare). |
| Figure formats | PNG, embedded in docx | Journals typically require separate figure files at ≥300 dpi on acceptance — the standalone PNGs in `charts_v2/` are the source set [VERIFY resolution meets the target venue's dpi spec]. |
| Tables | **5** (Table 1–5) | Native Word tables (1 scenarios; 2 per-scenario QoE; 3 suite aggregates; 4 multi-criterion; 5 eight-criterion summary). |
| Equations | **14 equation images** (Eqs. 1–14 referenced in text) | RISK: equations are embedded PNG images, not editable OMML/MathType. Many production departments require editable equations at acceptance — budget time to re-typeset if asked [VERIFY per venue]. Source images: `scopus/final_versions/formula_imgs/`. |
| References | **15**, numbered [1]–[15], IEEE-ish style | Includes Yin [2], Pensieve [3], Puffer [4], Oboe [5], BOLA [1], ITU-T P.1203 [7]. Re-format to venue style (ACM/Elsevier styles differ). |
| Length | ~14,700 words extracted (incl. captions/tables) | Roughly 20+ pages typeset [VERIFY against venue page limits; IEEE Access ~no strict limit, TMM has page budget + overlength fees]. |

Full keyword list as in the docx (for the metadata form): 4K ultra-high-definition
streaming, UHD, 2160p, adaptive bitrate streaming, ABR, quality of experience, QoE,
rebuffering, LSTM, learned model-predictive control, stall-risk prediction, congestion
precursor, cross-layer telemetry, HLS, RobustMPC, BOLA, ONNX in-browser inference,
imitation learning, reinforcement learning, video streaming.

## 3. Statements to include (templates)

- [ ] **Ethics / informed consent:** "This study did not involve human participants,
      personal data, or animals. All experiments were performed on a software testbed with
      synthetic, seeded network traces." (No IRB needed.)
- [ ] **Data availability:** "The complete per-session evaluation evidence (160 result
      files), the pinned deployed model (version 968f1aa80453458e) with sha256 manifest,
      the deterministic scoring script, and a step-by-step reproduction procedure are
      preserved in the project repository (`backend/heldout_isolated/`, `paper_artifacts/`,
      `scripts/score_linear_qoe.py`, `REPRODUCE.md`) and will be deposited in a public
      archive with a DOI upon acceptance."
  - [ ] ACTION (recommended before submission): create the public deposit now —
        **Zenodo or OSF**, containing (i) the 160 evidence JSONs + `PROVENANCE.md`,
        (ii) `paper_artifacts/` (model + policy snapshot + MANIFEST.sha256),
        (iii) `scopus/heldout_scores.json`, (iv) `REPRODUCE.md`, (v) the scorer script.
        Zenodo issues a DOI immediately and versions it; cite that DOI in the Data
        Availability statement instead of "upon acceptance". The 7.9 GB Docker image tar
        (`_work/isolated_runner_image_20260623.tar`) fits under Zenodo's 50 GB record
        limit [VERIFY current limit] — optional but the strongest reproducibility anchor.
  - [ ] PREREQUISITE: the repo currently has **no git remote** (audit finding) — push to
        GitHub/GitLab first; GitHub↔Zenodo integration can then mint the DOI from a
        release tag.
- [ ] **Author contributions:** single author — "P.M. conceived the study, designed and
      implemented the system, performed the evaluation, and wrote the manuscript."
      (If the venue uses CRediT: all applicable roles to P.M.)
- [ ] **Funding:** `[Funding statement — fill or "This research received no external funding."]`
- [ ] **Conflict of interest:** "The author declares no conflict of interest."
- [ ] **Acknowledgements:** `[Optional — supervisor / department; the docx currently has
      no Acknowledgements section — add one if the supervisor should be named.]`
- [ ] **AI-assistance disclosure:** many publishers (Elsevier, IEEE, Springer) now require
      disclosing generative-AI use in manuscript preparation [VERIFY venue policy and
      decide wording before submission].

## 4. Submission package contents

- [ ] Manuscript file (pick the twin matching the venue's template; re-templating to the
      venue's official docx/LaTeX template is usually required [VERIFY]).
- [ ] Cover letter (`cover_letter.md` → fill placeholders → PDF/text into the form).
- [ ] Highlights file (`highlights.md`) — Elsevier venues only.
- [ ] Separate figure files (from `charts_v2/`) if the system asks for them.
- [ ] Suggested reviewers (3–5 names) — prepare before starting the web form.
- [ ] Double-blind check: if the venue is double-anonymous, produce an anonymized twin
      (strip author block, email, ORCID, repo URLs; refer to "the authors' prior work" neutrally).
- [ ] Graphical abstract (some Elsevier venues): candidate `charts_v2/fig_architecture.png`.
- [ ] ORCID linked in the editorial system (register: https://orcid.org/register).

## 5. Pre-submission quality gates (from the 2026-07-02 audit — still open)

- [ ] Word-open BOTH twins and spot-check the audit-edited passages render cleanly
      (§3/§7.1 AUC 0.9989; §6.5 stats paragraph; §7.5 "4.40 and 4.32 Mbps"; §7.6
      "18–21%" / "worst per-scenario QoE falls to −1.3"; §8.1 "four-seed mean" sentence;
      §6/§6.5 denominator-inflation disclosures).
- [ ] Supervisor pass (paper has had no external read since the audit fixes).
- [ ] Keep `_work/isolated_runner_image_20260623.tar` (7.9 GB) on an external drive —
      ultimate fallback reproduction environment; it is NOT in git.
- [ ] Push the repository to a remote — the committed evidence currently exists only on
      this machine.
- [ ] Known cosmetic residue (accepted, documented in audit — no action unless a reviewer
      asks): Fig 14 label "+77%" (exact 76.2%); Table 3 ML stall events printed "1.2"
      (scorer's round-half-to-even of 1.25).

## 6. Numbers card (for submission-form fields — full-precision vs printed)

| Claim | Paper prints | Full precision (committed scorer) |
|---|---|---|
| Mean QoE, ML vs EWMA/RobustMPC/BOLA+tel | 4.2 vs 2.3 / 3.0 / 3.0 | 4.24 vs 2.26 / 2.99 / 3.05 |
| Scenario wins (primary weight μ = R_max) | 10/10 | 10/10 (fake_recovery +0.54%, printed +0%) |
| Rebuffering | −97.6% (2.0 s vs 81.8 s) | exact |
| Stall events | −92.3% (ML 1.2) | 92.35%; ML exact 1.25 |
| Stall-risk head | AUC 0.9989 | shipped model 968f1aa80453458e |
| Significance | Wilcoxon BH-FDR p ≤ 3.3×10⁻⁷ (all baselines, n=40) | paired ΔQoE +1.98/+1.25/+1.19 |
| μ = 4.3 sensitivity | 6/10 wins, aggregate FDR p ≤ 0.021 | disclosed §6.5/§9 |
| Decision latency | 4.2 ms/decision, client-side | ~25% CPU (§7.5) |
| Held-out seeds | 8 / 29 / 47 / 61 | disjoint from training seeds |
