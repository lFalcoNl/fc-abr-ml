# International Journal of Computing (computingonline.net) submission checklist for Paper A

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

## Submission title (READY TO PASTE, 84 characters)
Certified Learned Adaptive Bitrate Control with a Conformal Stall-Freedom Guarantee

## Submission abstract (READY TO PASTE, 175 words, no references; v3 achievability framing)
Learned adaptive-bitrate controllers trade rebuffering for quality and are judged by mean quality of
experience. We ask whether a learned controller can instead carry a formal, online stall-freedom
guarantee, and what the guarantee costs. FC-ABR computes, at every segment, a certified-safe set of
bitrate-ladder rungs by a buffer-reachability recursion over a conformalized lower confidence bound on
throughput, and selects quality only inside that set; a proven lemma reduces stall-freedom to the bound's
coverage. In a reproducible simulator the rebuilt controller is statistically significantly best against
six baselines, including a fairly trained Pensieve and a Comyco-style imitation learner, with the lowest
rebuffering in the field; against a clairvoyant true-future planner it captures 60 to 98 percent of every
baseline's physically winnable gap, with 2.5 to 3.0 times less regret than the strongest baselines, and
its conformal bound holds its coverage target on held-out data. Ported into a real Chromium and HLS.js
player, the certificate holds and the controller is the most stall-free of six, while transport
conservatism prices the guarantee in bitrate. All artifacts are reproducible.

## Submission keywords (READY TO PASTE, 10 of max 10, American spelling)
adaptive bitrate streaming; quality of experience; conformal prediction; stall-freedom guarantee;
imitation learning; HTTP adaptive streaming; cloud video delivery; Pensieve; service-level objective;
oracle regret

## Prepared by the assistant (done)
EPS figure exports (fig_mu_sweep.eps, fig_roster.eps, fig_player_screenshot.eps in _work/scopus/figures/),
PDF supplementary copies of both papers (deliverables/), .docx primary copies with embedded figures.

## Remaining user-side items
Author affiliation, ORCID, platform registration and upload, cover letter, final proofread.
