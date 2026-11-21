# IJC cover letter (draft, prepared 2026-08-02; fill the [[PENDING]] fields before upload)

To the Editors of the International Journal of Computing (computingonline.net)

Dear Editors,

Please consider the enclosed manuscript, "Machine Learning-Based Adaptive Bitrate Control for Quality-Aware Cloud Streaming", for publication in the International Journal of
Computing.

The paper asks whether a learned adaptive-bitrate controller can carry a formal, online stall-freedom
guarantee, and what that guarantee costs. It makes five contributions. First, the FC-ABR mechanism: a
controller that confines every bitrate decision to a certified-safe set computed by a
buffer-reachability recursion over a conformalized lower confidence bound on throughput, with a proven
lemma reducing stall-freedom to the bound's coverage and a horizon-wide stall-probability budget exposed
as an operator service-level dial. Second, a pre-registered complete-roster evaluation in which the
controller is statistically significantly best against six baselines after multiple-comparison
correction, including a fairly trained Pensieve and a Comyco-style imitation learner, with the field's
lowest rebuffering and replication across five training seeds. Third, an achievability-ceiling analysis
that credits the controller only with the share of the physically winnable gap it captures (60 to 98
percent of every baseline's gap, with 2.5 to 3.0 times less clairvoyant-oracle regret than the strongest
learned and classical baselines) and bounds the residual losses as oracle-thin. Fourth, a calibration
audit of the safety bound (measured coverage 0.836 at the 0.80 target) that also reports an auxiliary
risk head's failed reliability curve as a negative finding. Fifth, a realizability instrument for the
simulator-to-reality gap: certified dynamic-programming optima replayed tick-by-tick in a real Chromium
and HLS.js player across the whole evaluation grid, 38 of its 40 pairs completing and the remaining two
reported as failing the player's startup gate rather than dropped. Simulator optima prove
transport-reachable on stable links and collapse progressively as disruption deepens, which prices the
guarantee's real cost instead of hiding it.

The manuscript is original, has not been published previously, and is not under consideration by any
other journal. In the interest of full disclosure: a shorter Ukrainian-language article on the same
research is in preparation for a national journal, as required by the author's doctoral programme. It
presents the same results in condensed form and in another language, contains no material beyond what
is reported here, and will cite this manuscript. I will follow whatever sequencing or disclosure the
Editors prefer, and will not proceed with it if the Editors consider it incompatible with their
policy. All numerical claims trace to frozen evidence files; a supplementary package accompanying
this submission maps every headline number to the evidence file it comes from and includes the raw
per-session records so any claim can be re-scored independently. The evaluation pipeline reproduces from
a single command, and the complete artifact bundle is prepared for public deposit on acceptance. The
author declares no conflict of interest.

Sincerely,

Makohon P. I.
[[PENDING: affiliation, ORCID, e-mail]]
[[PENDING: date of submission]]
