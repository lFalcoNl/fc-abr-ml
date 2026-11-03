# Related work sweep, topic "classic_abr": the comparators and their direct relatives

Written 2026-11-02 for the FC-ABR journal paper (candidate r11c: learned planner + learned chunk-abandonment rule
"abandon11", trained on Puffer traces; comparator pool evaluated under pre-registered, locked, one-look tests in the
trace-driven simulator (physics v5) and in Chromium 141 under mahimahi). RP13 is RUNNING and has no result; nothing
below reports or presumes one.

## 0. Verification status (read this first)

The task required opening every kept reference at its primary page (DOI resolver, arXiv abstract, ACM DL, IEEE
Xplore, USENIX, ITU). In this session the network policy of the cloud container denied every one of those hosts:
`doi.org`, `dl.acm.org`, `ieeexplore.ieee.org`, `arxiv.org`, `export.arxiv.org`, `www.usenix.org`, `dashif.org`,
and also the metadata mirrors `api.crossref.org`, `dblp.org`, `api.openalex.org`, `api.semanticscholar.org`,
`web.archive.org`, and the project pages `puffer.stanford.edu`, `web.mit.edu`, `dspace.networks.imdea.org`,
`jonathankua.github.io` (all "ENOTFOUND", i.e. not in the session's allowed domains; the proxy status endpoint
records them as policy denials). Reachable: `github.com`, `raw.githubusercontent.com`, and WebSearch.

Consequences for this file:

- Every **paper** below is marked **UNVERIFIED (primary page not opened)**. Its metadata were cross-checked only
  against WebSearch result snippets that quote publisher or bibliographic records (researchr/dblp BibTeX, NSF PAR,
  university repositories, authors' PDFs) and, where available, the authors' own GitHub README. For the references
  that the manuscript already carries (BBA, MPC, BOLA, Pensieve, FESTIVE, CS2P, Comyco, Puffer, Bentaleb, Oboe) the
  project's own ledger `_work/scopus/manuscript/citation_verification.md` (2026-07-27) records an earlier web
  verification; that ledger is corroboration, not this sweep's verification.
- The **dash.js source artefacts** were opened at their primary host (GitHub, pinned release tags) and are
  **VERIFIED**.
- Before submission the owner (or a session whose network allows the scholarly hosts) must open each DOI URL listed
  below once and confirm authors/title/venue/pages. No number quoted from a cited paper in this file should enter
  the manuscript without that re-read; content summaries here are from the sweep author's knowledge of the papers
  plus the abstracts quoted in search results.

## 1. What the paper already says (context for positioning)

`paper_uk/stattia_fcabr_uk.md` groups classic ABR into throughput-based (FESTIVE), buffer-based (BBA, BOLA) and
hybrid (MPC, RobustMPC); learned ABR into RL (Pensieve), imitation (Comyco) and learned prediction (CS2P); cites
Bentaleb's survey; and says the comparators "run with the standard abandonment rule of the dash.js player (A1)".

Two facts from the repository that the related-work section must reflect exactly:

1. **A1 is a re-implementation, not dash.js.** `abr_v2/src/abr/eval/abandon.py` (docstring: "dash.js
   AbandonRequestsRule semantics at dash.js defaults", PREREG4 section 3.6) and `realplayer11/player.html` implement
   A1 themselves: checked at every whole second of a download from 1.0 s, during playback only, for a rung above the
   lowest; `est` = bits delivered / time since the request was sent (TTFB included); abandon if
   `projected > 1.8 x segment duration` AND `projected remaining time > buffer left`; refetch at the highest lower
   rung whose size downloads within the remaining buffer at `0.9 x est`, else the lowest rung; at most one abandonment
   per segment. The browser harness is a minimal MSE page in Chromium 141 that asks a Python decision service for
   each rung; dash.js itself is not running. The comparators' bitrate logic is the project's port (Puffer's code for
   Fugu, BBA; `BOLAPolicy`; `mpc8`/`robustmpc8`; the PREREG4 Pensieve checkpoint), not dash.js's rules.
2. **dash.js's actual rule differs in details** (verified from the pinned source, section 3 below): it also requires
   the buffer to be at or below the stable/default buffer time (12 s in v4.7.4, 18 s in v5.2.1), at least 5 (v4.7.4)
   or 6 (v5.2.1) throughput samples and more than 500 ms since the first byte; it computes throughput from the
   progress trace (v5 excludes the latency sample); it abandons when the estimated download time of the whole segment
   is at least 1.8 x the segment duration, without comparing with the buffer left; it refetches at the quality the ABR
   controller deems optimal for the measured throughput (v4.7.4: times the 0.9 bandwidth safety factor), and only if
   the bytes still to download exceed the full size of that alternative. dash.js's default ABR is the DYNAMIC
   combination of its throughput and BOLA rules with InsufficientBufferRule and SwitchHistoryRule active, with
   AbandonRequestsRule as an additional rule.

So the manuscript should say: "the comparators play under a player-side abandonment rule modelled on dash.js's
AbandonRequestsRule at its default parameters (duration multiplier 1.8, bandwidth safety factor 0.9), re-implemented
in our player (rule A1)". It must not say that the comparators ran inside dash.js, nor that A1 is dash.js's rule
byte for byte, nor that dash.js's default ABR is "BOLA".

RP10's comparator pool: TTP-MPC, TTP-MPC6, MPC, RobustMPC, BOLA, Pensieve-Puffer. RP13's pool (R13_DESIGN.md,
written before any R13 week was drawn): Fugu (port of Puffer's own code), BBA (Puffer's `linear_bba.cc`), BOLA (as
dash.js runs it: Lyapunov rule with dash.js's throughput safeguard), MPC, RobustMPC, Pensieve-Puffer. Oboe, HotDASH
and Comyco were excluded for lack of released code that runs on this ladder and player without re-engineering.

## 2. The references, most important first

Format: key; authors; title; venue; year; URL(s); status; what they did / what we do differently / what we must not
over-claim.

### 2.1 yin2015mpc. UNVERIFIED (primary page blocked)

Xiaoqi Yin, Abhishek Jindal, Vyas Sekar, Bruno Sinopoli. "A Control-Theoretic Approach for Dynamic Adaptive Video
Streaming over HTTP." Proc. ACM SIGCOMM 2015, London, pp. 325-338. DOI 10.1145/2785956.2787486.
URL (to open): https://doi.org/10.1145/2785956.2787486 . Cross-checked: search snippets quoting the Scopus record and
researchr; CMU-hosted PDF listed; manuscript ledger entry [1].

- They did: formulated ABR as model predictive control over a short horizon of chunks with a throughput predictor
  (harmonic mean of recent chunks), defined the linear QoE (bitrate utility minus rebuffering minus switching
  penalty minus startup), proposed MPC, RobustMPC (prediction discounted by the recent maximum prediction error) and
  a table-driven FastMPC; implemented in dash.js and evaluated by trace-driven emulation.
- We: use their linear QoE as the primary metric (so the metric favours no comparator in particular, but is the one
  MPC optimises), run MPC and RobustMPC as comparators at PREREG9's frozen settings (`mpc8`, `robustmpc8`), and our
  planner is itself a horizon planner (dynamic programming with a learned transmission-time distribution and stall
  constraints), i.e. a descendant of MPC with a learned predictor.
- Must not over-claim: no novelty in horizon planning as such; the "MPC" we beat is a port with this study's
  parameters (horizon, discount, buffer handling after the audit's planning fixes), not the authors' dash.js code;
  QoE gains are measured in a metric the authors defined, which we should state openly.

### 2.2 huang2014bba. UNVERIFIED (primary page blocked)

Te-Yuan Huang, Ramesh Johari, Nick McKeown, Matthew Trunnell, Mark Watson. "A Buffer-Based Approach to Rate
Adaptation: Evidence from a Large Video Streaming Service." Proc. ACM SIGCOMM 2014, Chicago, pp. 187-198.
DOI 10.1145/2619239.2626296.
URL (to open): https://doi.org/10.1145/2619239.2626296 . Cross-checked: ACM copyright header in the authors' PDF and
researchr BibTeX quoted in search results; dblp listing (SIGCOMM 2014: 187-198); manuscript ledger entry [4].

- They did: argued that in steady state the buffer occupancy alone suffices to pick the rate (rate map with reservoir
  and cushion, throughput used only at startup), and evaluated on real Netflix users; the paper is the canonical
  buffer-based ABR and was Puffer's control arm ("linear BBA").
- We: in RP13 BBA enters the pool as Puffer's `linear_bba.cc` runs it (lowest chunk below 20% of the 15 s buffer,
  largest above 80%, in between the highest-SSIM chunk under a size that grows linearly with the buffer); in RP10 it
  was not in the pool. Our stall-metric claims are against this BBA variant on a 15 s buffer, which is a different
  operating point from the paper's long (minutes) client buffers.
- Must not over-claim: BBA is "hard to beat in the wild" (Puffer); beating BBA on QoE while matching its stalls is the
  substantive bar; do not describe BBA's original deployment numbers without re-reading the paper; do not call BOLA
  "the buffer-based baseline" as if it represented BBA (R13_DESIGN says BOLA alone does not).

### 2.3 spiteri2016bola. UNVERIFIED (primary page blocked)

Kevin Spiteri, Rahul Urgaonkar, Ramesh K. Sitaraman. "BOLA: Near-Optimal Bitrate Adaptation for Online Videos."
Proc. IEEE INFOCOM 2016, San Francisco, pp. 1-9. DOI 10.1109/INFOCOM.2016.7524428. Preprint arXiv:1601.06748 (the
link given in dash.js's `BolaRule.js` header, verified).
URL (to open): https://doi.org/10.1109/INFOCOM.2016.7524428 . Cross-checked: researchr BibTeX, NSF PAR record and the
UMass-hosted PDF listed in search results; manuscript ledger entry [3].

- They did: cast ABR as utility maximisation solved online with Lyapunov optimisation using only the buffer level,
  with a time-average utility within O(1/V) of optimal and no throughput prediction; BOLA-O/BOLA-U variants.
- We: run BOLA "as dash.js runs it" (`BOLAPolicy`: the Lyapunov rule in segments plus dash.js's throughput safeguard,
  buffer target frozen in PREREG8 on development data); BOLA is the comparator with the lowest stall share after the
  ML in simulation and (with RobustMPC) in RP10, but the lowest QoE.
- Must not over-claim: BOLA's guarantee concerns its own utility, not our linear QoE or stalls; our configuration
  (segment-based variant, buffer target chosen by us, under A1) is not the paper's, and dash.js's production rule is
  BOLA-E/DYNAMIC (2.7), not plain BOLA.

### 2.4 mao2017pensieve. UNVERIFIED (primary page blocked)

Hongzi Mao, Ravi Netravali, Mohammad Alizadeh. "Neural Adaptive Video Streaming with Pensieve." Proc. ACM SIGCOMM
2017, Los Angeles, pp. 197-210. DOI 10.1145/3098822.3098843. Code: https://github.com/hongzimao/pensieve (opened;
README cites "Neural Adaptive Video Streaming with Pensieve, SIGCOMM '17" and lists baselines bb, mpc, robustMPC,
BOLA, Festive, rate-based, offline optimal).
URL (to open): https://doi.org/10.1145/3098822.3098843 . Cross-checked: Princeton publication record and PDF, MIT
project page listed in search results; manuscript ledger entry [2].

- They did: trained an A3C policy in a chunk-level simulator on throughput traces, with the linear QoE as reward;
  reported 12-25% QoE gains over the best existing scheme in their evaluation, with trace-driven and real-network
  tests via a dash.js-based player.
- We: compare against "Pensieve-Puffer", the project's PREREG4 checkpoint of the Pensieve architecture retrained on
  Puffer traces (the practice Puffer's authors introduced); our planner is not an end-to-end RL policy but a planner
  over a learned transmission-time distribution plus a learned abandonment trigger.
- Must not over-claim: the comparator is a retrained port, not the published model or the authors' code on their
  traces; Pensieve-Puffer's weak stall numbers (highest rebuffer in both environments) say something about RL ABR
  under this ladder and player, not about Pensieve in general; our training also used traces, so the "sim-to-real"
  caveat the literature raised against Pensieve applies to us, which is why the browser test exists.

### 2.5 dashjs2026abandonrequestsrule. VERIFIED (source opened at GitHub, pinned tags)

Dash Industry Forum. dash.js reference client, `src/streaming/rules/abr/AbandonRequestsRule.js` and
`src/core/Settings.js`. Release v5.2.1 (latest on the releases page, dated 17 Aug; the page shows day and month only)
and release v4.7.4 (20 Feb). BSD licence.
URLs opened: https://raw.githubusercontent.com/Dash-Industry-Forum/dash.js/v5.2.1/src/streaming/rules/abr/AbandonRequestsRule.js ,
https://raw.githubusercontent.com/Dash-Industry-Forum/dash.js/v5.2.1/src/core/Settings.js ,
https://raw.githubusercontent.com/Dash-Industry-Forum/dash.js/v4.7.4/src/streaming/rules/abr/AbandonRequestsRule.js ,
https://raw.githubusercontent.com/Dash-Industry-Forum/dash.js/v4.7.4/src/core/Settings.js ,
https://github.com/Dash-Industry-Forum/dash.js/releases . The documentation page
https://dashif.org/dash.js/pages/usage/abr/abandon-request-rule.html was listed by search but could not be opened.

Verbatim defaults. v5.2.1 `Settings.js`: `abandonRequestsRule: { active: true, priority: SwitchRequest.PRIORITY.DEFAULT,
parameters: { abandonDurationMultiplier: 1.8, minSegmentDownloadTimeThresholdInMs: 500, minThroughputSamplesThreshold: 6 } }`;
`bufferTimeDefault: 18`; `throughputRule`, `bolaRule`, `insufficientBufferRule`, `switchHistoryRule` all `active: true`;
`droppedFramesRule`, `l2ARule`, `loLPRule` `active: false`. v4.7.4 `Settings.js`: `abrRulesParameters.abandonRequestsRule:
{ graceTimeThreshold: 500, abandonMultiplier: 1.8, minLengthToAverage: 5 }`, `bandwidthSafetyFactor: 0.9`,
`ABRStrategy: Constants.ABR_STRATEGY_DYNAMIC`, `stableBufferTime: 12`, `additionalAbrRules: { insufficientBufferRule: true,
switchHistoryRule: true, droppedFramesRule: true, abandonRequestsRule: true }`.

Logic (v5.2.1): returns no switch if `bufferLevel > stableBufferTime`; evaluates only when
`request.traces.length >= minThroughputSamplesThreshold`, more than `minSegmentDownloadTimeThresholdInMs` since the first
byte, and `bytesLoaded < bytesTotal`; throughput from the traces skipping the first (latency) entry; no switch if the
estimated total download time `< request.duration * abandonDurationMultiplier` or already at the lowest quality;
otherwise `abrController.getOptimalRepresentationForBitrate(mediaInfo, throughputInKbit, true)` and a switch only
`if (remainingBytesToDownload > totalBytesForOptimalRepresentation)`; one abandonment per request (`abandonDict`).
v4.7.4 differs in names (`measuredBandwidthInKbps` averaged over samples, new quality for
`measuredBandwidthInKbps * bandwidthSafetyFactor`, `bytesRemaining > estimateOtherBytesTotal`).

- We: A1 mirrors the multiplier 1.8 and the 0.9 safety factor but is our own implementation (section 1), evaluated
  per second, during playback only, with an extra "projected remaining time exceeds buffer left" condition and a
  "fits in the remaining buffer" refetch rule instead of dash.js's throughput-optimal representation. The ML's rule
  replaces A1 with a learned per-second trigger (plus a rate-stability test), and the ablation in PREREG9 shows most
  of the stall gain comes from using in-download progress.
- Must not over-claim: cite dash.js as the origin of the heuristic and the source of the default parameters, not as
  the software under test; say "rule A1, modelled on dash.js's AbandonRequestsRule"; state that dash.js's own rule
  also gates on buffer level and sample count; pin the version in the bibliography (v4.7.4 for the parameter names
  A1 copied, v5.2.1 as current).

### 2.6 yan2020puffer. UNVERIFIED (primary page blocked); cross-topic (Puffer/Fugu sweep covers it in depth)

Francis Y. Yan, Hudson Ayers, Chenzhi Zhu, Sadjad Fouladi, James Hong, Keyi Zhang, Philip Levis, Keith Winstein.
"Learning in situ: a randomized experiment in video streaming." Proc. 17th USENIX NSDI 2020, pp. 495-511.
ISBN 978-1-939133-13-7. Code: https://github.com/StanfordSNR/puffer (opened; README calls Puffer a Stanford study
applying ML to video streaming and links the NSDI 2020 paper as a Community Award winner).
URL (to open): https://www.usenix.org/conference/nsdi20/presentation/yan . Cross-checked: USENIX BibTeX, NSF PAR and
arXiv:1906.01113 listed in search results; manuscript ledger entry [6].

- They did: ran a randomized controlled trial on real users (MPC-HM, RobustMPC-HM, Pensieve retrained on Puffer data,
  BBA, Fugu), found the simple buffer-based scheme hard to beat and emulator results not predictive of the field, and
  proposed Fugu: a transmission-time predictor (TTP) trained in situ on the deployment's own data with TCP_INFO
  features, driving classical MPC-style control.
- We: train on Puffer's public traces; our planner borrows the TTP idea (distribution of segment transmission time);
  RP13 compares against a port of Puffer's own Fugu with real TCP_INFO (replacing the TTP-MPC approximations of RP10),
  and against Puffer's BBA and the retrained Pensieve; the browser test replays Puffer traces through mahimahi.
- Must not over-claim: our browser test is an emulation of recorded Puffer links on cloud machines with one encoding
  ladder, not an in-situ randomized deployment; Fugu in our pool is a port, trained by us on traces, not Puffer's
  live-trained model; we must not claim to "beat Fugu as deployed".

### 2.7 spiteri2018dashjs. UNVERIFIED (primary page blocked)

Kevin Spiteri, Ramesh Sitaraman, Daniel Sparacio. "From Theory to Practice: Improving Bitrate Adaptation in the DASH
Reference Player." Proc. ACM MMSys 2018, Amsterdam. DOI 10.1145/3204949.3204953. Extended version: ACM Trans.
Multimedia Comput. Commun. Appl. 15(2s), Article 67, 2019. DOI 10.1145/3336497.
URLs (to open): https://doi.org/10.1145/3204949.3204953 , https://doi.org/10.1145/3336497 . Cross-checked: UMass- and
Akamai-hosted PDFs, NSF PAR record quoted in search results (Excellence in DASH Award, MMSys 2018).

- They did: described the engineering of dash.js's ABR: BOLA-E (BOLA with placeholder buffer for startup and low
  latency), DYNAMIC (switch between BOLA and the throughput rule by buffer level) and FAST SWITCHING (replace already
  buffered low-quality segments); these became dash.js's default.
- We: this is the citation for "what dash.js's standard ABR is", and the reason our BOLA comparator is described as
  "BOLA as dash.js runs it" with a throughput safeguard; it also explains why the dash.js throughput rule was dropped
  from the pool (dominated by RobustMPC in earlier looks).
- Must not over-claim: dash.js's default is DYNAMIC, not pure BOLA; FAST SWITCHING (post-download replacement) is a
  different mechanism from abandonment (in-download abort) and must not be conflated with A1 or with our trigger.

### 2.8 spiteri2020bola. UNVERIFIED (primary page blocked)

Kevin Spiteri, Rahul Urgaonkar, Ramesh K. Sitaraman. "BOLA: Near-Optimal Bitrate Adaptation for Online Videos."
IEEE/ACM Transactions on Networking 28(4):1698-1711, 2020. DOI 10.1109/TNET.2020.2996964.
URL (to open): https://doi.org/10.1109/TNET.2020.2996964 . Cross-checked: NSF PAR record and library catalogue records
quoted in search results (vol. 28, no. 4, pp. 1698-1711, online June 2020).

- Archival journal version of 2.3 with the full analysis and the dash.js deployment discussion; cite it alongside or
  instead of the INFOCOM version if the venue prefers journals. Same positioning as 2.3.

### 2.9 akhtar2018oboe. UNVERIFIED (primary page blocked)

Zahaib Akhtar, Yun Seong Nam, Ramesh Govindan, Sanjay Rao, Jessica Chen, Ethan Katz-Bassett, Bruno Ribeiro, Jibin
Zhan, Hui Zhang. "Oboe: Auto-tuning Video ABR Algorithms to Network Conditions." Proc. ACM SIGCOMM 2018, Budapest.
DOI 10.1145/3230543.3230558. Traces: https://github.com/USC-NSL/Oboe (opened; README gives this citation, Akhtar and
Nam as equal contributors).
URL (to open): https://doi.org/10.1145/3230543.3230558 . Cross-checked: Purdue-hosted PDF and SIGCOMM 2018 listings
quoted in search results; manuscript ledger lists Akhtar among verified classics.

- They did: showed that ABR parameters tuned offline per network state (throughput mean/variance) and switched at run
  time improve BOLA, MPC, a commercial ABR and Pensieve.
- We: run every comparator at one frozen configuration (Puffer's or this study's development-data choice), not
  Oboe-tuned; R13_DESIGN excludes Oboe for lack of code that runs on this ladder/player without re-engineering.
- Must not over-claim: FINAL_REPORT already says the comparators are in "their standard player, not their best possible
  configuration"; the paper must keep that sentence and cite Oboe as the evidence that tuning can move a comparator's
  results; "beats six algorithms" means "beats six fixed configurations".

### 2.10 sun2016cs2p. UNVERIFIED (primary page blocked)

Yi Sun, Xiaoqi Yin, Junchen Jiang, Vyas Sekar, Fuyuan Lin, Nanshu Wang, Tao Liu, Bruno Sinopoli. "CS2P: Improving
Video Bitrate Selection and Adaptation with Data-Driven Throughput Prediction." Proc. ACM SIGCOMM 2016, Florianopolis,
pp. 272-285. DOI 10.1145/2934872.2934898.
URL (to open): https://doi.org/10.1145/2934872.2934898 . Cross-checked: BibSonomy BibTeX, dblp listing and Macquarie
repository record quoted in search results; manuscript ledger entry [13].

- They did: learned throughput prediction from session features (clustering similar sessions, HMM within a session) on
  about 20 million iQIYI sessions and fed it to MPC, improving initial selection and adaptation.
- We: also put a learned predictor (transmission-time distribution, TTP-style) under a planner; our predictor is
  per-segment and trained on Puffer traces, our planner adds stall-risk constraints, and the abandonment rule is the
  part CS2P and Fugu do not have.
- Must not over-claim: learned throughput/transmission-time prediction feeding a classical controller is CS2P's and
  Fugu's idea; our contribution is the combination with a learned in-download abort and the pre-registered test, not
  the predictor.

### 2.11 jiang2012festive. UNVERIFIED (primary page blocked)

Junchen Jiang, Vyas Sekar, Hui Zhang. "Improving Fairness, Efficiency, and Stability in HTTP-based Adaptive Video
Streaming with FESTIVE." Proc. ACM CoNEXT 2012, Nice, pp. 97-108. DOI 10.1145/2413176.2413189.
URL (to open): https://doi.org/10.1145/2413176.2413189 . Cross-checked: OpenAlex record (via search snippet) and the
Conviva-hosted PDF; manuscript ledger entry [20].

- They did: the reference throughput-based client (harmonic-mean estimate, randomized scheduling, stateful and delayed
  bitrate updates) designed for fairness, efficiency and stability among competing players.
- We: FESTIVE is cited as the throughput-based class in the taxonomy; it is not in the locked pool (the dash.js
  throughput rule and EWMA stood for that class in development and were dominated by RobustMPC).
- Must not over-claim: our tests run one player per emulated link; multi-client fairness and stability, FESTIVE's
  actual objective, are outside our evidence and the paper must say so.

### 2.12 huang2019comyco. UNVERIFIED (primary page blocked)

Tianchi Huang, Chao Zhou, Rui-Xiao Zhang, Chenglei Wu, Xin Yao, Lifeng Sun. "Comyco: Quality-Aware Adaptive Video
Streaming via Imitation Learning." Proc. 27th ACM International Conference on Multimedia (MM '19), Nice, 2019.
DOI 10.1145/3343031.3351014. Preprint arXiv:1908.02270.
URL (to open): https://doi.org/10.1145/3343031.3351014 . Cross-checked: search snippets quoting the ACM citation (MM
'19, Article 4, 9 pages) and the arXiv abstract; manuscript ledger entry [7].

- They did: trained an ABR policy by imitating an instant optimal solver (quality-aware, VMAF-based reward), reporting
  far fewer samples and less training time than RL and better quality than Pensieve at equal rebuffering.
- We: Comyco is the imitation-learning relative of our offline-trained planner; excluded from the pool (no code that
  runs on this ladder/player without re-engineering, which would make it our approximation).
- Must not over-claim: do not describe Comyco as beaten; our perceptual metrics (SSIM, SSIM-QoE, P.1203) are
  secondary and were not optimised by the comparators we include.

### 2.13 bentaleb2019survey. UNVERIFIED (primary page blocked)

Abdelhak Bentaleb, Bayan Taani, Ali C. Begen, Christian Timmerer, Roger Zimmermann. "A Survey on Bitrate Adaptation
Schemes for Streaming Media over HTTP." IEEE Communications Surveys & Tutorials 21(1):562-585, 2019 (online Aug 2018).
DOI 10.1109/COMST.2018.2862938.
URL (to open): https://doi.org/10.1109/COMST.2018.2862938 . Cross-checked: researchr, Scinapse, Ozyegin and AAU
repository records quoted in search results; manuscript ledger entry [19].

- They did: the standard taxonomy of HTTP adaptive streaming ABR (client-side throughput-, buffer-, mixed- and
  learning-based; server-side; network-assisted) with QoE models and open problems.
- We: use the taxonomy to frame the pool; its ML section predates Puffer, so for learned ABR after 2019 cite 2.14.
- Must not over-claim: attribute categories to the survey exactly; do not cite it for claims about Fugu or about
  sim-to-real gaps, which it does not cover.

### 2.14 peroni2025survey. UNVERIFIED (primary page blocked)

Leonardo Peroni, Sergey Gorinsky. "An End-to-End Pipeline Perspective on Video Streaming in Best-Effort Networks: A
Survey and Tutorial." ACM Computing Surveys 57(12), 2025 (Dec 2025; 47 pages). DOI 10.1145/3742472. Preprint
arXiv:2403.05192 (v1 March 2024, v4 later).
URL (to open): https://doi.org/10.1145/3742472 . Cross-checked: IMDEA Networks repository record (DOI and date 2025-12)
and library records (Vol. 57 Issue 12, p1-47) quoted in search results; the CSUR page itself was not opened, so the
volume/issue are the least certain metadata in this file.

- They did: a 2025 survey of the whole streaming pipeline that reviews 200+ papers and classifies ABR designs by
  methodology (intuition, theory, machine learning), the most recent broad reference on learned ABR.
- We: cite as the up-to-date learned-ABR survey; it supports the statement that learned ABR has mostly been validated
  on data its authors saw, which motivates our pre-registration.
- Must not over-claim: it is a general survey, not a benchmark; do not attribute specific rankings of ABR algorithms to
  it.

### 2.15 kua2017survey. UNVERIFIED (primary page blocked)

Jonathan Kua, Grenville Armitage, Philip Branch. "A Survey of Rate Adaptation Techniques for Dynamic Adaptive Streaming
over HTTP." IEEE Communications Surveys & Tutorials 19(3):1842-1866, 2017. DOI 10.1109/COMST.2017.2685630.
URL (to open): https://doi.org/10.1109/COMST.2017.2685630 . Cross-checked: search snippets quoting the IEEE record and
the author's preprint page (`jonathankua.github.io`, not reachable).

- They did: the earlier taxonomy of client-, server- and in-network rate adaptation grouped by feedback signals, with
  traffic-characterisation studies.
- We: optional second survey for the classic classes; 2.13 covers the same ground with ML included, so keep 2.15 only
  if the venue wants two independent surveys.
- Must not over-claim: nothing specific; it predates all learned ABR in our pool.

## 3. Candidates considered and not kept

- Huang, Johari, McKeown, Trunnell, Watson, "Confused, Timid, and Unstable: Picking a Video Streaming Rate is Hard"
  (IMC 2012): BBA's motivation; redundant with 2.2 for this paper.
- Mao et al. "Real-world video adaptation with reinforcement learning" (ICML 2019 RL4RealLife workshop): workshop
  version of Pensieve's real-world follow-up; not needed.
- Du et al., "Survey on reinforcement learning based adaptive bit rate algorithm for mobile video streaming services"
  (Journal on Communications, 2021, in Chinese): found by search; venue not verifiable here and not accessible to most
  reviewers; dropped in favour of 2.14.
- Nishat, Gnawali, Abdelhadi, "Adaptive Bitrate Video Streaming for Wireless nodes: A Survey" (arXiv:2008.00087):
  wireless focus, preprint only; dropped.
- dash.js wiki "ABR Logic" (GitHub wiki): describes dash.js v1.5 and is historical; the pinned source (2.5) is the
  citable artefact. The `dashif.org` documentation page for the abandon request rule exists but could not be opened.

## 4. Sentences the manuscript should change (classic_abr scope only)

1. "Порівнювані алгоритми працюють зі стандартним правилом переривання програвача dash.js (A1)" -> "... з правилом
   переривання A1, що відтворює семантику правила AbandonRequestsRule програвача dash.js за його типовими параметрами
   (множник 1,8; коефіцієнт безпеки 0,9) у нашому програвачі". Add one sentence listing the deviations (section 1).
2. Where the paper names "six algorithms", name the configurations: Puffer's BBA (RP13), BOLA as dash.js runs it, MPC
   and RobustMPC at this study's frozen settings, Pensieve retrained on Puffer, Fugu ported from Puffer's code (RP13)
   or the TTP-MPC approximations (RP10). Keep FINAL_REPORT's sentence that these are standard, not best-tuned,
   configurations, citing Oboe.
3. Cite dash.js as software with a pinned version (2.5), separately from the paper that describes its ABR (2.7).
4. RP13 results: placeholders only until the single final analysis is read.
