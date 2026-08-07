# International Journal of Computing (computingonline.net) submission checklist for Paper A

## WHICH MANUSCRIPT TO SUBMIT (updated 2026-08-08)
SUBMIT THE v4 BUILD: scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx (IEEE-style v4
alongside). v4 is the clean journal-scale manuscript (12.2k words, single-generation, novelty-led:
achievability ceiling + calibration audit + completed realizability map; 6 tables, 7 figures, 7 native
equations, citation set cross-checked bidirectionally). The v3 twins (20260801) remain the extended
full-history version, preserved and tagged v3-publishing-final-20260808; cite or attach as the
technical-report companion if reviewers ask for the complete audit trail.

Supervisor directive: target this Scopus journal FIRST (real reviews, longer process); the UA category-B
paper follows after.

## Journal requirements (fetched from the submission guidelines) vs Paper A status

| requirement | journal rule | Paper A status | action |
|---|---|---|---|
| Length | minimum 6-8 pages, no maximum for substantial work | ~19.7k words (long paper) | OK, journal accepts long papers |
| Title | max 90 characters, no abbreviations/formulae | current title ~200 chars | WRITE submission title variant (<= 90 chars) |
| Abstract | 150-175 words, no references | current ~450 words | WRITE condensed submission abstract |
| Keywords | max 10, American spelling | not yet listed in Paper A | ADD keyword list |
| Sections | numbered 1, 1.1, 1.2 | already numbered | OK |
| References | minimum 25, [#] brackets, full metadata | 34 verified refs, bracketed | OK |
| Figures | EPS preferred, sharp, no GIF/BMP | PNG 300 dpi generated | export EPS variants at submission |
| Language | English only | English | OK |
| Copies | MS Word + PDF supplementary | .docx rendered | export PDF at submission |
| Fees | none mentioned | n/a | n/a |

## Title

OFFICIAL in-paper title (user directive 2026-08-04, printed on both v3 twins and in the cover letter):
Machine Learning-Based Adaptive Bitrate Control for QoE-Aware Delivery of Streaming Services in Cloud Environments

CONFLICT TO RESOLVE AT UPLOAD: the official title is 114 characters and contains the abbreviation
"QoE"; the journal's form rule says max 90 characters and no abbreviations. If the platform enforces
the rule, use the compliant fallback below in the title FIELD (the manuscript itself keeps the
official title) or clear the exception with the editor.

Compliant fallback (83 characters, no abbreviations):
Certified Learned Adaptive Bitrate Control with a Conformal Stall-Freedom Guarantee

## Submission abstract (READY TO PASTE, 175 words, no references; matches both v3 twins)
Learned adaptive-bitrate controllers trade rebuffering for quality and are judged by mean quality of
experience. We ask whether a learned controller can instead carry a formal, online stall-freedom
guarantee, and what it costs. FC-ABR (feasibility-certified adaptive bitrate control) computes, at every
segment, a certified-safe set of bitrate-ladder rungs by a buffer-reachability recursion over a
conformalized lower confidence bound on throughput, and selects quality only inside that set; a proven
lemma reduces stall-freedom to the bound's coverage. In a reproducible simulator the rebuilt controller
is significantly best against six baselines, including a fairly trained Pensieve and a Comyco-style
imitation learner, with the field's lowest rebuffering; against a clairvoyant true-future planner it
captures 60 to 98 percent of every baseline's physically winnable gap, with 2.5 to 3.0 times less regret
than the strongest baselines, and its conformal bound holds its coverage target on held-out data. Ported
into a real Chromium and HLS.js player, the certificate holds and the controller is the most stall-free
of six, while transport conservatism prices the guarantee in bitrate. All artifacts are reproducible.

## Submission keywords (READY TO PASTE, 10 of max 10, American spelling)
adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee;
imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level objective;
oracle regret

## Supplementary evidence package (NEW, ready to upload alongside the manuscript)
_work/scopus/deliverables/supplementary_fcabr.zip: 18 files, every headline number mapped to its
frozen evidence JSON (README_EVIDENCE.md inside), all EPS figures, raw per-session data, and the
pre-registration protocol. Strengthens reviewer trust without waiting for the on-acceptance deposit.

## Prepared by the assistant (done)
EPS figure exports (fig_mu_sweep.eps, fig_roster.eps, fig_player_screenshot.eps in _work/scopus/figures/),
PDF supplementary copies of both papers (deliverables/), .docx primary copies with embedded figures.

## Remaining user-side items
Author affiliation, ORCID, platform registration and upload, cover letter, final proofread.
