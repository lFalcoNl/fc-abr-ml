# IJC cover letter (draft, prepared 2026-08-02; fill the [[PENDING]] fields before upload)

To the Editors of the International Journal of Computing (computingonline.net)

Dear Editors,

Please consider the enclosed manuscript, "Machine Learning-Based Adaptive Bitrate Control for QoE-Aware
Delivery of Streaming Services in Cloud Environments", for publication in the International Journal of
Computing.

The paper asks whether a learned adaptive-bitrate controller can carry a formal, online stall-freedom
guarantee, and what that guarantee costs. Its contributions are: (i) FC-ABR, a controller that confines
every bitrate decision to a certified-safe set computed by a buffer-reachability recursion over a
conformalized lower confidence bound on throughput, with a proven lemma reducing stall-freedom to the
bound's coverage; (ii) a complete-roster evaluation in a reproducible simulator in which the rebuilt
controller is statistically significantly best against six baselines after multiple-comparison
correction, including a fairly trained Pensieve and a Comyco-style imitation learner, with the lowest
rebuffering in the field; (iii) an achievability-ceiling analysis that credits the controller only with
the share of the physically winnable gap it captures (60 to 98 percent of every baseline's gap, with 2.5
to 3.0 times less clairvoyant-oracle regret than the strongest learned and classical baselines),
together with a calibration audit of the safety bound (measured coverage 0.836 at the 0.80 target) that
also reports an auxiliary risk head's failed reliability curve as a negative finding; and (iv) an honest
sim-to-real characterization in a real Chromium and HLS.js player, where the certificate holds, the
controller is the most stall-free of six, and the bitrate cost of the guarantee is quantified rather
than hidden.

The manuscript is original, has not been published previously, and is not under consideration by any
other journal. All numerical claims trace to frozen evidence files; the evaluation pipeline reproduces
from a single command; and the complete artifact bundle is prepared for public deposit on acceptance.
The author declares no conflict of interest.

Sincerely,

Makohon P. I.
[[PENDING: affiliation, ORCID, e-mail]]
[[PENDING: date of submission]]
