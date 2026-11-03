# Related work sweep, topic "puffer_fugu": Puffer, Fugu, and the work that evaluates on Puffer data or against Fugu

Written 2026-11-02 for the FC-ABR journal paper (candidate r11c: learned planner + learned chunk-abandonment rule
"abandon11", trained on Puffer traces; comparator pool = faithful port of Fugu/Puffer with real TCP_INFO ("TTP-MPC",
"TTP-MPC6"), BBA, MPC, RobustMPC, BOLA, Pensieve retrained on Puffer; pre-registered, locked, one-look tests on
never-read Puffer weeks; trace-driven simulator (physics v5) and Chromium 141 under mahimahi). RP13 (the browser test)
is RUNNING and has no result; nothing below reports or presumes one.

## 0. Verification status (read this first)

The task required opening every kept reference at its primary page (DOI resolver, arXiv abstract, ACM DL, IEEE
Xplore, USENIX, ITU, publisher or project page). In this session the cloud container's network policy denied every
one of those hosts. Probed and denied (CONNECT 403 from the gateway, i.e. policy denial, or ENOTFOUND): `doi.org`,
`arxiv.org`, `export.arxiv.org`, `ar5iv.labs.arxiv.org`, `www.usenix.org`, `dl.acm.org`, `ieeexplore.ieee.org`,
`www.itu.int`, `puffer.stanford.edu`, `purl.stanford.edu`, `cs.stanford.edu`, `par.nsf.gov`, `dblp.org`,
`dblp.uni-trier.de`, `researchr.org`, `api.crossref.org`, `api.openalex.org`, `unpaywall.org`,
`www.semanticscholar.org`, `scholar.archive.org`, `openreview.net`, `ccronline.sigcomm.org`, `fyy.cs.illinois.edu`,
`greenlv.github.io`, `godka.github.io`, `causalsim.csail.mit.edu`, `engineering.purdue.edu`,
`www.research-collection.ethz.ch`, `networks.cs.northwestern.edu`. Reachable: `github.com` (HTML pages),
`raw.githubusercontent.com`, and WebSearch. (The GitHub API through `gh` is not enabled for third-party repositories
in this session; raw file fetches and HTML pages work.)

Consequences for this file:

- Every **paper** below is marked **UNVERIFIED (primary page not opened)**. Its metadata were cross-checked against
  WebSearch result snippets that quote the publisher's or bibliographic records (USENIX BibTeX, DBLP, Crossref,
  OpenAlex, NSF PAR, the ETH Research Collection, the authors' PDFs) and, where one exists, the authors' own GitHub
  README (opened). Where two sources disagreed, the disagreement is recorded, not resolved.
- The **Puffer web pages** (Data Description, Experiment Results, Terms, FAQ, and the BOLA-BASIC write-up) could not
  be opened at `puffer.stanford.edu`, but their **source templates and script were opened at the project's official
  repository** `StanfordSNR/puffer` (branch `master`, via `raw.githubusercontent.com`), as were the READMEs of
  `StanfordSNR/puffer`, `StanfordSNR/puffer-statistics`, `CausalSim/Unbiased-Trace-Driven-Simulation` (root and
  `abr-puffer`) and `confiwent/merina`. Their content is therefore confirmed from the primary code host, but the
  rendered pages were not opened, so they are also listed as not verified at the primary page, with the GitHub path
  given.
- Before submission the owner (or a session whose network allows the scholarly hosts) must open each primary URL
  below once and confirm authors/title/venue/pages/DOI. No number quoted from a cited paper in this file should
  enter the manuscript without that re-read.

## 1. What the paper already says, and the repository facts that fix the positioning

`paper_uk/stattia_fcabr_uk.md` cites Puffer [6] for two claims: Fugu (MPC with a learned transmission-time predictor,
TTP) beat the classical schemes, and "results obtained in a simulator are often not confirmed in a real network". It
cites CausalSim [10] and Hoffman et al. [29] for the trace-simulation/real gap. Its data section says the traces are
recovered from Puffer's daily logs of sent and acknowledged segments (the `video_sent`/`video_acked` CSVs), cut into
49-segment windows, with sealed weeks drawn at random from never-read months of 2022–2024.

Facts from the repository that the related-work and limitations text must reflect exactly:

1. **The real-browser test is a trace replay, not a deployment.** `pipeline/FINAL_REPORT_2026.md` §5: "The
   real-browser test emulates the network. Real Puffer throughput traces are replayed through mahimahi on cloud
   machines, with one video's encoding ladder. It is not a field deployment." Puffer's own authors (R1) found that
   trace replay in mahimahi did not predict deployment results. So the browser test closes the *player/stack* gap
   (TCP, browser, MSE, abandonment timing) between the simulator and reality, not the *trace-replay* gap (traces
   treated as exogenous, no user behaviour, no congestion response, no CDN or population drift). Pre-registration
   closes the *analyst* gap (selection and overfitting), not the *environment* gap.
2. **The traces come from sessions that Puffer's own schemes controlled.** Each Puffer row carries an `expt_id` that
   maps to the scheme (ABR + congestion control, e.g. Fugu/BBR) that produced it (R2). Replaying such traces under
   another controller is exactly the bias CausalSim (R3) and Veritas (R5) analyse. Every comparator sees the same
   traces, which removes the common part of the bias but not a controller-dependent part.
3. **"TTP-MPC" is a frozen port of Fugu; Fugu on Puffer is retrained daily.** The Experiment Results page publishes
   the daily retrained TTP model (`puffer-models/puffer-ttp/bbr-YYYYMMDD-1.tar.gz`, R13), and Memento (R6) and
   Gelato (R7) describe Fugu's continual retraining. The manuscript must say which TTP weights the port carries,
   on which period they were trained, and that they are frozen for the tests.
4. **"Pensieve-Puffer" mirrors a variant that Puffer's authors already evaluated**: Pensieve retrained on throughput
   traces sampled from Puffer sessions (R1, added at reviewers' request). Our result on it is a replay result, not a
   deployment result.
5. **Metrics.** Puffer reports time stalled / stall ratio, mean SSIM in dB and SSIM variation per scheme with 95%
   confidence intervals (R1, R13, `puffer-statistics`). Our "Puffer SSIM-QoE" must be defined in the paper in terms
   of these quantities; it is our derivation, not a metric Puffer publishes as a single number.

## 2. The references, most important first

Format: metadata; primary URL(s); what was opened; what they did; what they found about the simulator/real gap;
how our paper must position itself (what they did / what we do differently / what we must not over-claim).

### R1. yan2020puffer — Learning in situ: a randomized experiment in video streaming

- Yan F. Y., Ayers H., Zhu C., Fouladi S., Hong J., Zhang K., Levis P., Winstein K. *Proc. 17th USENIX Symposium on
  Networked Systems Design and Implementation (NSDI '20)*, Santa Clara, CA, February 2020, pp. 495–511. NSDI '20
  Community Award. Preprint arXiv:1906.01113 (its June 2019 v1 carried the title "Continual learning improves
  Internet video streaming" and reported a 9-day study; cite the NSDI version).
- Primary: https://www.usenix.org/conference/nsdi20/presentation/yan (denied); PDF
  https://www.usenix.org/system/files/nsdi20-paper-yan.pdf (denied); arXiv https://arxiv.org/abs/1906.01113
  (denied). Opened: `StanfordSNR/puffer` README (GitHub), which links this paper as "the research paper" and notes
  the Community Award. **UNVERIFIED (primary page not opened).**
- What they did: Puffer, a free live-TV streaming site that randomly assigns each session to an ABR scheme (BBA,
  MPC-HM, RobustMPC-HM, Pensieve, Fugu; all over BBR). Fugu keeps MPC's control loop and replaces the throughput
  predictor with a neural TTP that predicts a distribution of transmission times for a proposed chunk size from
  recent chunk history and TCP_INFO (delivery rate, cwnd, in-flight, RTT, min RTT); it is trained in situ on
  Puffer's own logs and retrained daily. Over the trial year the site streamed 38.6 years of video to 63,508 users.
  Fugu had the lowest stall ratio and the highest SSIM and least SSIM variation of the schemes; sessions assigned to
  Fugu watched 5–9% longer on average, an effect the authors trace to users streaming more than three hours and
  say they "do not fully understand". Metrics: time stalled / stall ratio, mean SSIM (dB), SSIM variation, with
  confidence intervals that need months of randomized data because stalls are rare and heavy-tailed.
- Simulator vs real: the paper states that the emulation-based results of prior work are not indicative of real-world
  performance; on Puffer, simple buffer-based control matched or beat MPC-HM and Pensieve; a Fugu trained in mahimahi
  on FCC traces performed far worse in deployment than in-situ Fugu and than every other scheme; a Pensieve retrained
  on throughput traces sampled from Puffer sessions was added at reviewers' request. The authors stress that
  learning in situ "does not replay throughput traces or require network simulators".
- Positioning: (what they did) a year-long randomized deployment; (what we do differently) a frozen port of Fugu is a
  comparator in a pre-registered trace-replay study with a real browser, no deployment; (must not over-claim) we
  must not call our result a real-world or in-situ result, must not compare our numbers with Puffer's deployed
  stall ratios, and must say that our mahimahi replay is the kind of evaluation this paper found non-predictive;
  our claim is narrower and is about protocol rigor (pre-registration, locks, sealed weeks), not ecological validity.

### R2. puffer2019data — Puffer "Data Description" page (the dataset and its terms)

- Puffer project, Stanford University (StanfordSNR). *Data Description.* https://puffer.stanford.edu/data-description
  (page live since 2019; data posted daily). Source template opened at
  https://github.com/StanfordSNR/puffer/blob/master/src/portal/puffer/templates/puffer/data-description.html (raw
  fetch). Rendered page not opened (host denied). **Not verified at the live page; content confirmed from the
  project's repository.**
- Content (from the template): "we are publishing anonymized data collected on Puffer for the research community to
  investigate"; new data are collected daily and posted to the Experiment Results page, which holds all data since
  January 2019; "A single day of data is several GB"; users are asked to download a small sample first and to
  download from the server only once; questions go to the puffer-stanford Google Group. Files per day:
  `video_sent_X.csv` (time, session_id, index, expt_id, channel, video_ts, format, size, ssim_index, buffer,
  cum_rebuf, and TCP_INFO: cwnd, in_flight, min_rtt, rtt, delivery_rate in bytes/s), `video_acked_X.csv` (same
  identifiers; the time is when the server receives the acknowledgement), `client_buffer_X.csv` (client events
  init/startup/rebuffer/play/timer, buffer, cum_rebuf), `video_size_X.csv`, `ssim_X.csv`; `logs/expt_settings` maps
  each `expt_id` to a scheme (e.g. Fugu/BBR) and its settings. Streams and sessions are grouped by session_id and
  index.
- Terms: the Data Description page carries **no license text, no citation instruction and no usage restriction**
  beyond the request to download once (as of the template on `master`). The site's Terms of Participation
  (`terms-content.html`, opened) govern viewers, not data users: the website is for personal, non-commercial use;
  data "will be used for scientific purposes, including to draft scientific articles" and "will not be provided to
  any third party (except in aggregated data...)"; participants "will not be individually identified". The FAQ
  (opened) says the Stanford IRB determined the project is not human-subjects research and that Puffer "doesn't
  collect any private information about research subjects". The `puffer` repository README has no data license.
- Positioning: the data-availability statement must (a) cite R1 as the dataset reference (the page itself points to
  the paper), (b) name the files and fields used (`video_sent`/`video_acked`, the TCP_INFO columns) and the access
  dates, (c) record that the "download once" request was honoured, (d) state that the data are released
  "for the research community" with no license text on the page at the access date — and **must not invent a
  license** (if the journal requires one, ask the puffer-stanford Google Group), (e) say that each trace carries the
  scheme that generated it (`expt_id`), which is the premise of R3 and R5.

### R3. alomar2023causalsim — CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation

- Alomar A., Hamadanian P., Nasr-Esfahany A., Agarwal A., Alizadeh M., Shah D. *Proc. 20th USENIX NSDI '23*, Boston,
  MA, April 2023, pp. 1115–1147. NSDI '23 Best Paper Award. Preprint arXiv:2201.01811.
- Primary: https://www.usenix.org/conference/nsdi23/presentation/alomar (denied); https://arxiv.org/abs/2201.01811
  (denied). Opened: GitHub `CausalSim/Unbiased-Trace-Driven-Simulation` (root README and `abr-puffer` README). The
  root README says the evaluation covers "both real and synthetic datasets, including more than ten months of real
  data from the Puffer video streaming system"; `abr-puffer` uses about 40 GB of Puffer stream logs filtered by
  puffer-statistics' "slow streams" definition, with left-out policies `linear_bba`, `bola_basic_v1`,
  `bola_basic_v2`, baselines ExpertSim and SLSim, and metrics average SSIM, buffer-distribution earth mover's
  distance and average stall ratio. **UNVERIFIED (primary page not opened).**
- What they found: a replayed trace is not exogenous; the throughput recorded in a session depends on the ABR (and
  congestion control) that ran during collection, so replaying it under a new algorithm is biased. CausalSim learns
  latent conditions and a causal model from the randomized-trial structure of Puffer's data and reports 53% and 61%
  lower error than expert-designed and supervised simulators. On Puffer's BOLA episode (R9) the paper reports that
  BOLA1 had 82% more rebuffering than BBA and BOLA2 12.8% less than BOLA1, and that the biased simulators mispredict
  such effects.
- Positioning: our simulator (physics v5) and the mahimahi replay are expert-style exogenous replays of Puffer
  traces; the limitations section must say so and cite R3; pre-registration does not remove trace bias; the bias is
  shared across comparators because every controller sees the same windows, but it need not be equal for all
  controllers (which is R3's point), so the ordering among comparators is "under replay", not "in deployment".
  Must not call the replays unbiased or causal.

### R4. hoffman2025wild — Into the Wild: Real-World Testing for ML-Based ABR (ABR-Arena)

- Hoffman B., Dietmüller A., Mishra A., Vanbever L. *Proc. PACMI '25 (ACM SOSP 2025 workshop)*, October 2025, DOI
  10.1145/3766882.3767186 (OpenAlex record W4414688303; ETH Research Collection entry dated 2025-10-13, marked "in
  review"). Pages not found.
- Primary: https://doi.org/10.1145/3766882.3767186 (denied). Author PDF seen only as a search snippet
  (ayushmishranet.netlify.app/pdfs/pacmi25-abrarena.pdf). **UNVERIFIED (primary page not opened).** Already cited as
  [29] in the manuscript.
- What they found: testing in a single real-world location has the same generalization problem as lab testing;
  ABR-Arena tests ML ABR in four regions; algorithms trained on Puffer's data may generalize poorly to other
  real-world environments; Puffer is treated as the de facto testing platform. The PDF (per snippets) also notes
  that Fugu's stall ratio on Puffer changed substantially between 2019 and 2025 without retraining and warns of
  survivorship bias (users with better experience stay longer), and says that "Maguro" and "Unagi", trained on
  Puffer data, are currently the best-performing schemes on Puffer (citing a source this sweep could not locate).
- Positioning: our training data, development data, sealed weeks and browser replays are all Puffer; never-read weeks
  protect against analyst overfitting, not against population or CDN shift; the paper must say its evidence is
  single-population and must not claim generalization to other networks or regions; ABR-Arena-style multi-region
  testing is the natural next step. Do not quote Maguro/Unagi numbers; they are not located at a primary source.

### R5. bothra2023veritas — Veritas: Answering Causal Queries from Video Streaming Traces

- Bothra C., Gao J., Rao S., Ribeiro B. *Proc. ACM SIGCOMM 2023*, New York, NY, September 2023, pp. 738–753, DOI
  10.1145/3603269.3604828. Preprint arXiv:2208.12596.
- Primary: https://doi.org/10.1145/3603269.3604828 (denied); https://arxiv.org/abs/2208.12596 (denied).
  **UNVERIFIED (primary page not opened).**
- What they found: counterfactual and interventional questions about a streaming session (e.g. a different buffer
  size or chunk size) are answered without randomized trials by an embedded hidden Markov model that treats the
  achievable bandwidth as a latent variable and uses TCP state (congestion window) to ease inference; on an emulation
  testbed Veritas approaches an oracle and outperforms a common baseline and Fugu, whose associational TTP (per the
  abstract) underestimates chunk download times by 5.8 s for 10% of chunks under intervention.
- Positioning: supports feeding TCP_INFO into prediction (our Fugu port uses the real TCP_INFO of the browser's
  connection) and warns that associational predictors — Fugu's TTP, and equally our learned planner and abandonment
  trigger trained on logs — mis-predict under intervention; we apply no causal correction, so the paper must not
  describe the trigger's probabilities as causal estimates of stall risk, only as a learned classifier evaluated by
  its downstream effect under pre-registered tests.

### R6. dietmuller2024memento — On Sample Selection for Continual Learning: a Video Streaming Case Study (Memento)

- Dietmüller A., Jacob R., Vanbever L. *ACM SIGCOMM Computer Communication Review*, vol. 54, no. 2, April 2024, DOI
  10.1145/3687234.3687237 (DOI per the ETH Research Collection record; open-access copy DOI
  10.3929/ethz-b-000677081, CC BY-SA 4.0). Preprint arXiv:2405.10290.
- Primary: https://doi.org/10.1145/3687234.3687237 (denied); https://ccronline.sigcomm.org/?p=1405 (denied);
  https://arxiv.org/abs/2405.10290 (denied). **UNVERIFIED (primary page not opened).**
- What they found: Memento selects the most informative samples for the daily retraining of Fugu's TTP; deployed on
  Puffer, it reduced stall time by 14%, 3.5 times the gain of random sample selection; the authors argue the method
  transfers to other ML networking tasks.
- Positioning: shows that Puffer accepts third-party schemes and that the live Fugu is a continually retrained,
  moving target; our comparators are frozen ports evaluated on replays, so the paper must write "a port of Fugu's
  TTP-MPC with fixed weights", never "Fugu as deployed"; our abandonment rule is also fixed; continual learning is
  future work, not a feature.

### R7. patel2024gelato — Practically High Performant Neural Adaptive Video Streaming (Plume / Gelato)

- Patel S., Zhang J., Narodytska N., Abdu Jyothi S. *Proceedings of the ACM on Networking*, vol. 2, no. CoNEXT4,
  Article 30, December 2024, 23 pages, DOI 10.1145/3696401. Preprint arXiv:2302.12403 (v1 Feb 2023 "Prioritized
  Trace Selection: Towards High-Performance DRL-based Network Controllers"; v2 Nov 2023 "Plume: A Framework for High
  Performance Deep RL Network Controllers via Prioritized Trace Sampling"; author order differs from the journal).
- Primary: https://doi.org/10.1145/3696401 (denied); https://arxiv.org/abs/2302.12403 (denied).
  **UNVERIFIED (primary page not opened).**
- What they found: Plume identifies and balances skew in trace distributions for DRL training; the resulting ABR
  controller Gelato was deployed on Puffer for more than a year and is reported to outperform the other deployed
  schemes with large stall reductions (the preprint versions give different percentages, 59% and "as much as 75%";
  quote only the journal version after reading it).
- Positioning: an ML ABR validated by live randomized deployment on Puffer is the standard of evidence we do not
  reach; our contribution is a different rigor (pre-registered, locked, one-look, sealed weeks, real browser), and
  the paper must not claim to be the first ML ABR to beat Fugu in the real world, nor compare our replay margins
  with Gelato's deployed margins; Gelato is not in our pre-registered pool, which the paper should state.

### R8. chen2024soda — SODA: An Adaptive Bitrate Controller for Consistent High-Quality Video Streaming

- Chen T., Lin Y., Christianson N., Akhtar Z., Dharmaji S., Hajiesmaili M., Wierman A., Sitaraman R. K. *Proc. ACM
  SIGCOMM 2024*, Sydney, August 2024, DOI 10.1145/3651890.3672260.
- Primary: https://doi.org/10.1145/3651890.3672260 (denied). **UNVERIFIED (primary page not opened).**
- What they found: a controller that optimizes quality, rebuffering and bitrate switching together, evaluated in
  three tiers: large-scale simulation on throughput traces (all traces of the Puffer dataset, plus 4G/5G sets),
  a prototype on the Puffer platform, and production deployment in Amazon Prime Video. Fugu is the strongest
  baseline; the prototype evaluation reports a 30.4% QoE improvement over the baselines and the production
  experiments up to 88.8% less bitrate switching (per the NSF PAR and author copies, as indexed).
- Positioning: the simulation → Puffer prototype → production ladder is the template our paper lacks the top rung
  of; we must present "simulator → real browser under emulated links" as two rungs and not more; SODA's QoE weighs
  switching consistency while ours is MPC's linear QoE and P.1203, so no cross-paper QoE comparison; SODA is not in
  our comparator pool (say so: the pool was fixed before SODA's publication only if the ledger supports that date;
  otherwise simply "not included").

### R9. marx2020bola — Implementing BOLA-BASIC on Puffer: Lessons for the use of SSIM in ABR logic

- Marx E., Yan F. Y., Winstein K. Write-up on the Puffer site dated 12 November 2020 (https://puffer.stanford.edu/bola),
  and arXiv:2011.09611 (submitted 19 November 2020). Not peer-reviewed.
- Primary: https://arxiv.org/abs/2011.09611 (denied); https://puffer.stanford.edu/bola (denied). Opened: the page's
  source template https://github.com/StanfordSNR/puffer/blob/master/src/portal/puffer/templates/puffer/bola.html
  (raw fetch), which gives title, authors and date and the full text. **Not verified at arXiv; content confirmed
  from the project's repository.**
- What they found: BOLA-BASIC implemented on Puffer with SSIM (dB) as utility (v1) and with three changes suggested
  by BOLA's authors (v2: raw SSIM, parameters from the maximum possible utility, highest-utility choice when all
  objectives are negative). "Relative to BBA, both versions improve SSIMdB while increasing stall time"; the two
  versions are "broadly similar"; BOLA's static parameter calculation is "fundamentally incompatible" with a utility
  that varies with content rather than bitrate alone; the authors explicitly do not present this as a comment on
  BOLA's general performance, only on "the surprising complexity possible when using SSIM in even the simplest ABR
  algorithms". (R3 later quantified the same episode on Puffer data.)
- Positioning: our BOLA comparator is a port (`BOLAPolicy`), so the paper must state its utility (bitrate or SSIM),
  parameters and buffer target, and must not use Puffer's BOLA-BASIC episode as evidence about BOLA in general;
  conversely the episode shows that even Puffer's authors found porting a simple algorithm non-trivial, which is the
  fidelity caveat all six of our ports carry.

### R10. nam2021xatu — Xatu: Richer Neural Network Based Prediction for Video Streaming

- Nam Y. S., Gao J., Bothra C., Ghabashneh E., Rao S., Ribeiro B., Zhan J., Zhang H. *Proceedings of the ACM on
  Measurement and Analysis of Computing Systems*, vol. 5, no. 3, Article 44, December 2021, DOI 10.1145/3491056;
  presented at ACM SIGMETRICS/PERFORMANCE 2022 (two-page abstract DOI 10.1145/3489048.3522641).
- Primary: https://doi.org/10.1145/3491056 (denied). **UNVERIFIED (primary page not opened).**
- What they found: a sequence model over chunk-level features (notably time to first byte) with learned,
  interpretable session clustering; 23.8% better prediction than CS2P; improves MPC and FuguABR over their default
  predictors; evaluated on a dataset of about 100K sessions (the snippets do not identify it as Puffer, so do not
  write that Xatu uses Puffer data).
- Positioning: Fugu's TTP is not the ceiling of learned prediction; our pool treats it as the strongest learned
  predictor and omits Xatu-type predictors (state this). Our learned abandonment rule acts on within-download
  progress during a chunk, whereas TTP and Xatu are per-chunk predictors consulted before the request; this is the
  mechanism distinction the paper can claim, nothing about beating Xatu.

### R11. kan2022merina — Improving Generalization for Neural Adaptive Video Streaming via Meta Reinforcement Learning

- Kan N., Jiang Y., Li C., Dai W., Zou J., Xiong H. *Proc. 30th ACM International Conference on Multimedia (MM '22)*,
  Lisbon, October 2022, DOI 10.1145/3503161.3548331 (DOI from the authors' README badge; the README calls it an
  "ACM MM22 Top Rated Paper"). Journal extension "MERINA+" in IEEE TCSVT 2025, DOI 10.1109/TCSVT.2025.3596636.
- Primary: https://doi.org/10.1145/3503161.3548331 (denied). Opened: GitHub `confiwent/merina` README (authors,
  venue, DOI badge, trace sets). **UNVERIFIED (primary page not opened).**
- What they did: meta-RL ABR that adapts fast to unseen throughput dynamics; tested in a Pensieve-style chunk
  simulator on FCC, HSDPA, Oboe and two Puffer trace sets labelled "Puffer-Oct.17-21" and "Puffer-Feb.18-22";
  baselines include BOLA and MPC.
- Positioning: representative of the many papers that use Puffer throughput traces offline, without a player or
  deployment; we add a real browser and a pre-registered protocol but share the trace-replay limitation (R1, R3);
  MERINA is not in our pool, so no claim against it.

### R12. huang2022a2br — Learning Tailored Adaptive Bitrate Algorithms to Heterogeneous Network Conditions (A2BR)

- Huang T., Zhou C., Zhang R.-X., Wu C., Sun L. *IEEE Journal on Selected Areas in Communications*, vol. 40, no. 8,
  pp. 2485–2503, 2022, DOI 10.1109/JSAC.2022.3180804 (volume/pages from a citing reference and DBLP
  `HuangZZWS22`; the authors' PDF is labelled "jsac23" — confirm year at IEEE Xplore).
- Primary: https://doi.org/10.1109/JSAC.2022.3180804 (denied). **UNVERIFIED (primary page not opened).**
- What they did: meta-RL with domain-specific priors; offline meta-policy, online adaptation to personalized
  conditions; trace-driven experiments across vehicles, users, network types and QoE preferences, including the
  Puffer network dataset, with Fugu among the comparators (the PDF, as indexed, says Fugu underperforms A2BR on
  low-speed vehicle traces); testbed experiments on unseen environments; QoE gains of 12–23% reported.
- Positioning: same as R11; additionally shows that using Fugu's TTP-MPC as an offline comparator is standard
  practice, and that every such comparison is a replay of a frozen Fugu, not the deployed one — our paper must say
  the same of "TTP-MPC".

### R13. puffer2019results — Puffer "Experiment Results" page and puffer-statistics (the ongoing randomized experiment)

- Puffer project, Stanford University (StanfordSNR). *Experiment Results.* https://puffer.stanford.edu/results/
  (daily since 2019-01-26); analysis code https://github.com/StanfordSNR/puffer-statistics.
- Opened: the page template `results.html` and script `static/puffer/js/results.js` in `StanfordSNR/puffer`
  (raw fetch) and the `puffer-statistics` README (raw fetch). Rendered page not opened (host denied). **Not
  verified at the live page; structure confirmed from the project's repositories.**
- Content: each daily backup covers 11:00 UTC to 11:00 UTC; the page links the day's five CSVs and the SVG plots for
  the past day, week, two weeks, month and the full contiguous duration, each for all streams and for "slow
  streams" only, from the public bucket `puffer-data-release`, plus the day's retrained TTP model
  (`puffer-models/puffer-ttp/bbr-YYYYMMDD-1.tar.gz`). `puffer-statistics` computes stream and scheme statistics
  (SSIM, stall ratio and others) with 95% confidence intervals; "Averaging is performed only over days on which all
  schemes in the day's experiment were run"; "stall ratio is calculated using random sampling, so results will differ
  slightly across runs"; an "experiment" is the group of schemes from which each session's scheme is drawn, and that
  group changes over time.
- Positioning: the set of schemes running on Puffer changed between 2019 and our sealed weeks (2022–2024), so our
  windows mix sessions produced by different scheme groups; the paper must not quote results-page numbers as
  baselines for our controllers, must say whether any "slow streams"-type filter was applied to our windows (if
  none, say so), and should name the results page as the public source of the raw files.

## 3. Positioning sentences for the manuscript (ready to adapt)

Related work:
- "Puffer [R1] showed in a year-long randomized deployment that Fugu, MPC with an in-situ-trained transmission-time
  predictor, had the lowest stall ratio and highest SSIM among BBA, MPC-HM, RobustMPC-HM and Pensieve, and that the
  emulation results of prior work did not predict these deployment results."
- "Puffer's open data [R2] record, for every chunk, the scheme that controlled the session; CausalSim [R3] and
  Veritas [R5] show that replaying such traces under a different controller is biased because the recorded
  throughput depended on the controller that collected it."
- "Later work validated learned controllers on the Puffer platform itself — Memento's continual-learning sample
  selection [R6], Gelato trained with Plume [R7], and SODA's prototype before its production deployment [R8] —
  while a larger body of work uses Puffer traces offline [R10–R12]. ABR-Arena [R4] found that schemes trained on
  Puffer data may generalize poorly to other regions."

Limitations (must appear):
- "Our browser test replays Puffer throughput traces through mahimahi; it removes the gap between the simulator's
  model and a real browser, TCP stack and player, but it is not a deployment and carries the trace-replay bias
  described by [R1, R3]. Our evidence is confined to Puffer's user population and one encoding ladder [R4]."
- "TTP-MPC is a port of Fugu with fixed weights; the Fugu deployed on Puffer is retrained daily [R1, R6, R13]."
- "Pre-registration and sealed weeks guard against analyst degrees of freedom, not against the environment gap."

## 4. Candidates considered and not kept

- Yan F. Y., *Practical Machine Learning for Sequential Decision Problems on the Internet*, Ph.D. thesis, Stanford,
  2020 (purl.stanford.edu/fv489np6870; host denied): overlaps R1; cite only if the thesis's extended Puffer results
  are needed.
- Su H., Wang S., Yang S., Huang T., Ren X., "Reducing Traffic Wastage in Video Streaming via Bandwidth-Efficient
  Bitrate Adaptation", arXiv:2412.07270 (Dec 2024): builds its test set from Puffer traces with a Transformer
  transmission-time predictor; unrefereed preprint, no venue found; not kept.
- Lv G. et al., Lumos (INFOCOM 2022; TMC 2023 extension): throughput predictor compared with Pensieve/MPC/BBA on the
  authors' own mobile dataset; no Puffer data or Fugu comparison confirmed; not kept.
- Xia Z., Zhou Y., Yan F. Y., Jiang J., Genet (SIGCOMM 2022): no Puffer trace use confirmed from snippets; not kept.
- "Maguro" and "Unagi" (schemes said by R4 to lead the Puffer platform): no primary paper or page located; cite R4
  for the statement or read the Puffer results page before naming them.
- Yan et al., "Continual learning improves Internet video streaming" (arXiv:1906.01113v1, June 2019): the early
  version of R1; cite the NSDI version.
- Hamadanian et al. / NetLLM / SABR / PPO-ABR preprints: no confirmed Puffer evaluation or no refereed venue.

## 5. Reference-list entries in the manuscript's style (English; verify at the primary page before use)

- Yan F. Y., Ayers H., Zhu C., Fouladi S., Hong J., Zhang K., Levis P., Winstein K. Learning in situ: a randomized
  experiment in video streaming. *Proc. 17th USENIX NSDI*. 2020. P. 495–511.
- Puffer project, Stanford University. Data Description. URL: https://puffer.stanford.edu/data-description
  (accessed 2026-11-02 via the project repository).
- Alomar A., Hamadanian P., Nasr-Esfahany A., Agarwal A., Alizadeh M., Shah D. CausalSim: A Causal Framework for
  Unbiased Trace-Driven Simulation. *Proc. 20th USENIX NSDI*. 2023. P. 1115–1147.
- Hoffman B., Dietmüller A., Mishra A., Vanbever L. Into the Wild: Real-World Testing for ML-Based ABR. *Proc. PACMI
  '25 (ACM SOSP workshop)*. 2025. DOI: 10.1145/3766882.3767186.
- Bothra C., Gao J., Rao S., Ribeiro B. Veritas: Answering Causal Queries from Video Streaming Traces. *Proc. ACM
  SIGCOMM*. 2023. P. 738–753. DOI: 10.1145/3603269.3604828.
- Dietmüller A., Jacob R., Vanbever L. On Sample Selection for Continual Learning: a Video Streaming Case Study.
  *ACM SIGCOMM Computer Communication Review*. 2024. Vol. 54, No. 2. DOI: 10.1145/3687234.3687237.
- Patel S., Zhang J., Narodytska N., Abdu Jyothi S. Practically High Performant Neural Adaptive Video Streaming.
  *Proceedings of the ACM on Networking*. 2024. Vol. 2, No. CoNEXT4, Art. 30. DOI: 10.1145/3696401.
- Chen T., Lin Y., Christianson N., Akhtar Z., Dharmaji S., Hajiesmaili M., Wierman A., Sitaraman R. K. SODA: An
  Adaptive Bitrate Controller for Consistent High-Quality Video Streaming. *Proc. ACM SIGCOMM*. 2024. DOI:
  10.1145/3651890.3672260.
- Marx E., Yan F. Y., Winstein K. Implementing BOLA-BASIC on Puffer: Lessons for the use of SSIM in ABR logic.
  arXiv:2011.09611. 2020.
- Nam Y. S., Gao J., Bothra C., Ghabashneh E., Rao S., Ribeiro B., Zhan J., Zhang H. Xatu: Richer Neural Network
  Based Prediction for Video Streaming. *Proc. ACM Meas. Anal. Comput. Syst.* 2021. Vol. 5, No. 3, Art. 44. DOI:
  10.1145/3491056.
- Kan N., Jiang Y., Li C., Dai W., Zou J., Xiong H. Improving Generalization for Neural Adaptive Video Streaming via
  Meta Reinforcement Learning. *Proc. 30th ACM International Conference on Multimedia*. 2022. DOI:
  10.1145/3503161.3548331.
- Huang T., Zhou C., Zhang R.-X., Wu C., Sun L. Learning Tailored Adaptive Bitrate Algorithms to Heterogeneous
  Network Conditions: A Domain-Specific Priors and Meta-Reinforcement Learning Approach. *IEEE Journal on Selected
  Areas in Communications*. 2022. Vol. 40, No. 8. P. 2485–2503. DOI: 10.1109/JSAC.2022.3180804.
- Puffer project, Stanford University. Experiment Results. URL: https://puffer.stanford.edu/results/ ; analysis code:
  https://github.com/StanfordSNR/puffer-statistics (accessed 2026-11-02).

## 6. BibTeX (DOIs and pages as collected above; every entry still to be confirmed at its primary page)

```bibtex
@inproceedings{yan2020puffer,
  author    = {Yan, Francis Y. and Ayers, Hudson and Zhu, Chenzhi and Fouladi, Sadjad and Hong, James and Zhang, Keyi and Levis, Philip and Winstein, Keith},
  title     = {Learning in situ: a randomized experiment in video streaming},
  booktitle = {17th USENIX Symposium on Networked Systems Design and Implementation (NSDI 20)},
  year      = {2020}, pages = {495--511}, address = {Santa Clara, CA}, publisher = {USENIX Association},
  url       = {https://www.usenix.org/conference/nsdi20/presentation/yan}
}
@misc{puffer2019data,
  author = {{Puffer project, Stanford University}}, title = {Puffer: Data Description},
  howpublished = {\url{https://puffer.stanford.edu/data-description}}, year = {2019}, note = {Updated daily; accessed 2026-11-02 via the StanfordSNR/puffer repository}
}
@inproceedings{alomar2023causalsim,
  author    = {Alomar, Abdullah and Hamadanian, Pouya and Nasr-Esfahany, Arash and Agarwal, Anish and Alizadeh, Mohammad and Shah, Devavrat},
  title     = {{CausalSim}: A Causal Framework for Unbiased Trace-Driven Simulation},
  booktitle = {20th USENIX Symposium on Networked Systems Design and Implementation (NSDI 23)},
  year      = {2023}, pages = {1115--1147}, address = {Boston, MA}, publisher = {USENIX Association},
  url       = {https://www.usenix.org/conference/nsdi23/presentation/alomar}
}
@inproceedings{hoffman2025wild,
  author    = {Hoffman, Benjamin and Dietm{\"u}ller, Alexander and Mishra, Ayush and Vanbever, Laurent},
  title     = {Into the Wild: Real-World Testing for {ML}-Based {ABR}},
  booktitle = {Proceedings of the 2025 Workshop on Practical Adoption Challenges of ML for Systems (PACMI '25)},
  year      = {2025}, doi = {10.1145/3766882.3767186}
}
@inproceedings{bothra2023veritas,
  author    = {Bothra, Chandan and Gao, Jianfei and Rao, Sanjay and Ribeiro, Bruno},
  title     = {Veritas: Answering Causal Queries from Video Streaming Traces},
  booktitle = {Proceedings of the ACM SIGCOMM 2023 Conference}, year = {2023}, pages = {738--753}, doi = {10.1145/3603269.3604828}
}
@article{dietmuller2024memento,
  author  = {Dietm{\"u}ller, Alexander and Jacob, Romain and Vanbever, Laurent},
  title   = {On Sample Selection for Continual Learning: a Video Streaming Case Study},
  journal = {ACM SIGCOMM Computer Communication Review}, volume = {54}, number = {2}, year = {2024}, doi = {10.1145/3687234.3687237}
}
@article{patel2024gelato,
  author  = {Patel, Sagar and Zhang, Junyang and Narodytska, Nina and Abdu Jyothi, Sangeetha},
  title   = {Practically High Performant Neural Adaptive Video Streaming},
  journal = {Proceedings of the ACM on Networking}, volume = {2}, number = {CoNEXT4}, articleno = {30}, year = {2024}, doi = {10.1145/3696401}
}
@inproceedings{chen2024soda,
  author    = {Chen, Tianyu and Lin, Yiheng and Christianson, Nicolas and Akhtar, Zahaib and Dharmaji, Sharath and Hajiesmaili, Mohammad and Wierman, Adam and Sitaraman, Ramesh K.},
  title     = {{SODA}: An Adaptive Bitrate Controller for Consistent High-Quality Video Streaming},
  booktitle = {Proceedings of the ACM SIGCOMM 2024 Conference}, year = {2024}, doi = {10.1145/3651890.3672260}
}
@misc{marx2020bola,
  author = {Marx, Emily and Yan, Francis Y. and Winstein, Keith},
  title  = {Implementing {BOLA-BASIC} on {Puffer}: Lessons for the use of {SSIM} in {ABR} logic},
  year   = {2020}, eprint = {2011.09611}, archivePrefix = {arXiv}, note = {Also at \url{https://puffer.stanford.edu/bola}}
}
@article{nam2021xatu,
  author  = {Nam, Yun Seong and Gao, Jianfei and Bothra, Chandan and Ghabashneh, Ehab and Rao, Sanjay and Ribeiro, Bruno and Zhan, Jibin and Zhang, Hui},
  title   = {Xatu: Richer Neural Network Based Prediction for Video Streaming},
  journal = {Proceedings of the ACM on Measurement and Analysis of Computing Systems}, volume = {5}, number = {3}, articleno = {44}, year = {2021}, doi = {10.1145/3491056}
}
@inproceedings{kan2022merina,
  author    = {Kan, Nuowen and Jiang, Yuankun and Li, Chenglin and Dai, Wenrui and Zou, Junni and Xiong, Hongkai},
  title     = {Improving Generalization for Neural Adaptive Video Streaming via Meta Reinforcement Learning},
  booktitle = {Proceedings of the 30th ACM International Conference on Multimedia (MM '22)}, year = {2022}, doi = {10.1145/3503161.3548331}
}
@article{huang2022a2br,
  author  = {Huang, Tianchi and Zhou, Chao and Zhang, Rui-Xiao and Wu, Chenglei and Sun, Lifeng},
  title   = {Learning Tailored Adaptive Bitrate Algorithms to Heterogeneous Network Conditions: A Domain-Specific Priors and Meta-Reinforcement Learning Approach},
  journal = {IEEE Journal on Selected Areas in Communications}, volume = {40}, number = {8}, pages = {2485--2503}, year = {2022}, doi = {10.1109/JSAC.2022.3180804}
}
@misc{puffer2019results,
  author = {{Puffer project, Stanford University}}, title = {Puffer: Experiment Results},
  howpublished = {\url{https://puffer.stanford.edu/results/}}, year = {2019}, note = {Daily since 2019-01-26; analysis code \url{https://github.com/StanfordSNR/puffer-statistics}; accessed 2026-11-02 via the project repositories}
}
```

## 7. Sources opened in this session (for the audit trail)

- https://raw.githubusercontent.com/StanfordSNR/puffer/master/README.md
- https://raw.githubusercontent.com/StanfordSNR/puffer-statistics/master/README.md
- https://raw.githubusercontent.com/StanfordSNR/puffer/master/src/portal/puffer/templates/puffer/data-description.html
- https://raw.githubusercontent.com/StanfordSNR/puffer/master/src/portal/puffer/templates/puffer/results.html
- https://raw.githubusercontent.com/StanfordSNR/puffer/master/src/portal/puffer/templates/puffer/terms-content.html
- https://raw.githubusercontent.com/StanfordSNR/puffer/master/src/portal/puffer/templates/puffer/faq.html
- https://raw.githubusercontent.com/StanfordSNR/puffer/master/src/portal/puffer/templates/puffer/bola.html
- https://raw.githubusercontent.com/StanfordSNR/puffer/master/src/portal/puffer/static/puffer/js/results.js
- https://github.com/StanfordSNR/puffer/tree/master/src/portal/puffer/templates/puffer (directory listing)
- https://github.com/CausalSim/Unbiased-Trace-Driven-Simulation and its `abr-puffer` folder
- https://github.com/confiwent/merina
- WebSearch result snippets (USENIX, DBLP, Crossref, OpenAlex, NSF PAR, ETH Research Collection, authors' PDFs);
  no scholarly host could be opened directly (section 0).
