# International Journal of Computing (computingonline.net) submission checklist for Paper A

## WHICH MANUSCRIPT TO SUBMIT (updated 2026-09-22)
SUBMIT THE v4 BUILD: scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx, with the
IEEE-style v4 alongside. v4 is the clean journal-scale manuscript, novelty-led: achievability
ceiling, calibration audit and the completed realizability map. Its exact counts are in the
generated table below rather than repeated here, because every hand-copied count in this file had
drifted from the paper. The v3 twins (20260801) remain the extended full-history version, preserved
and tagged v3-publishing-final-20260808; cite or attach as the technical-report companion if
reviewers ask for the complete audit trail.

Supervisor directive: target this Scopus journal FIRST (real reviews, longer process). Two Ukrainian
papers follow: the Lviv Polytechnic article on this same research, and the earlier category-B paper
on cloud-edge deployment, which is a separate contribution.

<!-- BEGIN GENERATED: refreshed by _work/scopus/refresh_checklist.py -->

## Journal requirements vs the manuscript

*(This section is generated from the manuscript; do not edit it by hand.)*

| requirement | journal rule | manuscript status | action |
|---|---|---|---|
| Length | minimum 6-8 pages, no maximum | 12,713 words | OK |
| Title | max 90 characters, no abbreviations | 81 chars, no abbreviations | OK |
| Abstract | 150-175 words, no references | 175 words, three labelled blocks | OK |
| Keywords | max 10, American spelling | 10 listed in the manuscript | OK |
| Sections | numbered 1, 1.1, 1.2 | sections 1-6 with subsections | OK |
| References | minimum 25, [#] brackets | 34 verified, bracketed | OK |
| Figures | EPS preferred, sharp, no GIF/BMP | 11 figures, 13 EPS masters exported | OK |
| Tables | no stated limit | 7 tables | OK |
| Equations | native, not images | 10 native Word equations | OK |
| Language | English only | English | OK |
| Copies | MS Word + PDF | .docx and .pdf both built | OK |
| Fees | none mentioned | n/a | n/a |

## Submission abstract (READY TO PASTE, 175 words, no references)

*(Copied verbatim from the manuscript, so the form and the paper cannot disagree.)*

Relevance. HTTP video delivery turns on one client-side decision: the next bitrate rung. Learned adaptive-bitrate (ABR) controllers raise mean quality of experience (QoE) but accept rebuffering, the strongest measured driver of viewer abandonment. No such controller can state, before fetching a segment, that it will not stall.

Novelty. FC-ABR computes at every segment a certified-safe set of rungs by a buffer-reachability recursion over a conformalized lower confidence bound on throughput, and confines a learned selector to that set. A lemma reduces stall-freedom to that bound's coverage, so its miscoverage level becomes a horizon-wide stall-probability budget. Controllers are also scored by regret against a clairvoyant planner, separating what a scenario offers from what a controller collects.

Practical significance. On a pre-registered held-out protocol the controller is significantly best against six baselines, including a trained Pensieve and a Comyco-style imitation learner, holds the lowest rebuffering, and captures 60 to 98 percent of each baseline's winnable gap. The confidence level is an operator-facing service-level dial, the controller runs in unmodified Chromium with HLS.js, and all artifacts are reproducible.

## Submission keywords (READY TO PASTE, 10 of max 10, American spelling)

adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee; imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level objective; oracle regret

## Artifacts on disk

- Supplementary package `_work/scopus/deliverables/supplementary_fcabr.zip`: 23 files, every headline number mapped to its frozen evidence JSON (README_EVIDENCE.md inside), EPS figures, raw per-session data, and the pre-registration protocol.
- EPS masters (13): fig1_architecture_bw.eps, fig2_flowchart_bw.eps, fig_algorithm.eps, fig_architecture_v22.eps, fig_calibration.eps, fig_flowchart_v22.eps, fig_forest.eps, fig_mu_sweep.eps, fig_oracle_regret.eps, fig_per_scenario.eps, fig_player_screenshot.eps, fig_realizability.eps, fig_roster.eps.
- Primary .docx with embedded figures, and a PDF copy, in `_work/scopus/deliverables/`.

<!-- END GENERATED -->

## Title

TITLE (final, printed on the manuscript, both twins, the supervisor draft and the cover letter, and
pasted verbatim into the platform title field):
Machine Learning-Based Adaptive Bitrate Control for Quality-Aware Cloud Streaming

81 characters, no abbreviations, no formulae: satisfies the journal's title rule with no exception
needed and no divergence between the manuscript and the submission form.

Provenance: the supervisor-mandated wording was "Machine Learning-Based Adaptive Bitrate Control for
QoE-Aware Delivery of Streaming Services in Cloud Environments" (114 characters, abbreviation "QoE").
That form violates the journal rule on two counts, so the title was shortened with the least possible
semantic loss: the abbreviation is spelled out ("QoE-Aware" -> "Quality-Aware"), "Delivery of Streaming
Services in Cloud Environments" contracts to "Cloud Streaming", and the head of the mandated title is
kept verbatim. All four concepts of the mandate survive: machine learning, adaptive bitrate control,
quality-of-experience awareness, cloud streaming.

Closest-wording alternative if the supervisor prefers to keep more of the original phrasing
(76 characters, also compliant, but drops the quality-awareness concept):
Machine Learning-Based Adaptive Bitrate Control for Cloud Streaming Services

## Remaining user-side items
Author affiliation, ORCID and e-mail (the [[PENDING]] fields in the manuscript and in the
drafted cover letter `_work/scopus/IJC_COVER_LETTER.md`), the artifact DOI, platform registration
and upload, and a final proofread.
