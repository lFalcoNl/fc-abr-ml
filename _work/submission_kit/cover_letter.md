# Cover Letter — template

> Fill: `[Journal Name]`, `[Editor-in-Chief Name]`, `[Date]`, `[Institution]`, `[ORCID]`,
> suggested-reviewer block, funding line. Everything else is final and matches the
> canonical twins (`scopus/final_versions/Makohon_ABR_Scopus-style_FINAL_20260617.docx`,
> IEEE-style twin has identical content).

---

[Date]

Editor-in-Chief [Editor-in-Chief Name]
[Journal Name]

**Re: Submission of original research manuscript — "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware 4K Ultra-High-Definition Streaming in Cloud Environments"**

Dear [Editor-in-Chief Name / Editors],

I am pleased to submit the above manuscript for consideration as an original research article in [Journal Name].

**Problem and contribution.** Rebuffering — not headline bitrate — is the dominant driver of perceived quality and viewer abandonment in HTTP adaptive streaming, and delivering 4K UHD sharpens the control problem. All three production ABR controller families (rate-based, buffer-based, model-predictive) forecast *reactively*, from quantities that have already occurred, and therefore commit heavy segments into capacity cliffs whose precursors were already visible in network-internal telemetry. The manuscript contributes:

1. **A learned ABR controller with two ingredients absent from all production baselines:** an explicit *cross-layer congestion-precursor* input (queue delay, jitter, loss, RTT trend, cross-traffic) and a *calibrated per-rung stall-risk head* (AUC 0.9989), built on a five-head recurrent (LSTM + attention) policy.
2. **A fully causal, client-side deployment:** the policy runs as in-browser ONNX inference inside a real HLS player at 4.2 ms per decision — two orders of magnitude inside the one-second decision budget — with no server-side inference and no change to delivery infrastructure. A thin causal safety-and-capture layer bounds every action by the measured capacity envelope.
3. **A rigorous, metric-explicit evaluation.** On a ten-scenario browser-in-the-loop testbed (real player, transport stack and browser; deterministic seeded traces; held-out seeds disjoint from training), the controller is scored against three strong production baselines (EWMA throughput, BOLA with telemetry, RobustMPC) under one uniform, literature-standard linear QoE metric (Yin et al., SIGCOMM 2015; also used by Pensieve). It wins **10 of 10 scenarios** and attains mean QoE 4.2 versus 2.3/3.0/3.0. The advantage is statistically significant against every baseline (paired Wilcoxon signed-rank over 40 held-out sessions, Benjamini–Hochberg FDR-corrected p ≤ 3.3×10⁻⁷, bootstrap CIs excluding zero).
4. **A metric-independent stability headline:** total rebuffering reduced **97.6%** (2.0 s vs. an 81.8 s classical mean) and stall events reduced **92.3%**, while retaining the highest mean QoE — a joint quality-and-stability dominance no baseline achieves.

**Transparency of scope.** The manuscript is deliberately explicit about its boundaries rather than scoping them away: a rebuffering-weight sensitivity analysis is disclosed (at the alternative μ = 4.3 weight the per-scenario win count is 6 of 10 while the aggregate QoE advantage remains FDR-significant, p ≤ 0.021); percentages computed over small denominators are flagged with the absolute deltas given alongside; and the suite's hardest adversarial case, won by the narrowest margin, receives its own mechanism analysis (Section 8.1).

**Reproducibility.** Every reported number is produced by an isolated, deterministic container-based procedure: the exact deployed model is pinned by hash (model version 968f1aa80453458e, sha256 manifest), the complete per-session evidence set (160 result files) is preserved, and a single committed deterministic scoring script applies the metric identically to all controllers. The full evidence and reproduction procedure can be made available to reviewers and, upon acceptance, deposited in a public archive with a DOI (see Data Availability).

**Fit to [Journal Name].** The paper sits squarely in [Journal Name]'s scope: it addresses adaptive video streaming and QoE — a core multimedia-networking topic — with a machine-learning method, a systems-level in-browser deployment, and an evaluation methodology (metric-explicit, statistically tested, reproducible) aligned with the journal's standards. <!-- Pick/adapt one: for a networking venue, emphasize cross-layer telemetry, congestion anticipation and client-side deployment in cloud service delivery; for a multimedia venue, emphasize QoE, the ITU-T P.1203-aligned metric, and the quality–stability frontier; for a cloud/services venue, emphasize QoE-aware delivery of a 4K streaming information service in cloud environments. -->

**Declarations.**
- This manuscript is the author's original work, has not been published previously (in whole or in part), and is not under consideration by any other journal or conference.
- All results reported are genuine outputs of the described evaluation; the underlying evidence and artifacts are preserved and available.
- The author declares no conflict of interest.
- Funding: [Funding statement / "This research received no external funding"].
- [If required: ethics statement — the study involves no human subjects, personal data, or animal experiments; all measurements are of software systems on synthetic/testbed network traces.]

**Suggested reviewers** (experts in adaptive streaming, QoE and learned network control; no collaboration or conflict with the author):

1. [Reviewer 1 Name], [Affiliation], [email] — [1-line rationale, e.g., ABR/QoE measurement]
2. [Reviewer 2 Name], [Affiliation], [email] — [1-line rationale, e.g., learned congestion/video control]
3. [Reviewer 3 Name], [Affiliation], [email] — [1-line rationale, e.g., multimedia systems / DASH]
4. [Optional Reviewer 4], [Affiliation], [email] — [rationale]

<!-- Tip: pick from the paper's own reference space (authors of BOLA/MPC/Pensieve-adjacent follow-ups, P.1203/QoE measurement community), excluding anyone with a conflict. Verify current affiliations/emails before submission. -->

**Opposed reviewers** (if the journal asks): [none / list with brief reason].

Thank you for considering this submission. I look forward to the reviewers' feedback.

Sincerely,

**P. Makohon**
Department of Information Systems and Technologies
[Institution]
ORCID: [ORCID]
Email: paulmakohon@icloud.com

---

## Notes for the author (delete before sending)

- The numbers above are the paper-printed values (4.2 vs 2.3/3.0/3.0). Full-precision values from the committed scorer: 4.24 vs 2.26 (EWMA) / 2.99 (RobustMPC) / 3.05 (BOLA+tel). Use whichever precision the journal form asks for, but stay consistent with the manuscript (paper prints one decimal).
- If the venue is double-blind, strip the author block from the manuscript twin and move all identifying statements (this letter, ORCID, repo links) to the submission-system metadata only.
- The UDC line (004.77:004.85:004.738.5) in the docx header is expected by Eastern-European venues; remove it for IEEE/ACM/Elsevier venues.
- If the journal requires a graphical abstract, `scopus/final_versions/charts_v2/fig_architecture.png` (Figure 1) or `fig_gap.png` (Figure 14) are the natural candidates.
