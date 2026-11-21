# F — Significance & Usefulness Audit ("so what?" / "who benefits?")
Reviewer role: senior reviewer assessing SIGNIFICANCE and USEFULNESS.
Target: `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx` (Herald KhNU, Category-Б, 8-seed, n=80).
Date: 2026-07-15. Companion reports: A (evidence/claims), B (repro/code), C (hygiene), D (manuscript quality).

This report deliberately does **not** re-verify numbers (that is A/B's job — verdict: LEGITIMATE, REPRODUCIBLE).
It asks only: *is the contribution worth publishing, who can use it, and does it earn its place in the thesis?*

---

## TL;DR verdict

**PUBLISHABLE and USEFUL for the stated venue (Category-Б).** The paper clears the Category-Б bar
comfortably and, on its honesty and evaluation rigor, sits well above the median for the ABR
literature. The **core result is genuinely significant**: a client-side, in-browser ML controller
that cuts rebuffering ~95% by *anticipating* capacity collapse from cross-layer precursors, where
every production heuristic reacts. That claim is metric-independent, statistically overwhelming, and
honestly bounded.

But the **significance is narrower than the abstract's framing implies**, on four axes a fair
reviewer will press:

1. The headline QoE gain (+36.5%) is **metric-specific** — it collapses to ~parity under the standard
   μ=4.3 weighting. The robust, load-bearing result is rebuffering, not QoE.
2. The contribution is benchmarked **only against classical heuristics** — no learned baseline
   (Pensieve/Oboe) is run, yet the whole novelty argument is "a learned policy does better." Beating
   EWMA/BOLA/MPC is table stakes; the missing learned comparison is the single biggest significance gap.
3. The **cloud-services-deployment link** — the registered dissertation topic — is **asserted at the
   framing level only** ("cloud" appears 11× in title/intro/conclusion, 0× in method or results). The
   technical meat is client-edge ABR, not cloud-side service deployment. Fine for the journal; a real
   seam for thesis integration.
4. The paper's single biggest *selling point* — reproducibility — is **claimed but not delivered**: no
   artifact URL/DOI in the manuscript, and the live tree has drifted off the frozen model/policy, so a
   third party literally cannot rerun from the paper as written. Compounded by there being **no git
   remote and no off-machine backup** (verified: `git remote -v` empty) — the artifact exists on one Mac.

**Two additions would most raise impact:** (1) benchmark against ≥1 learned baseline; (2) publish +
link the pinned reproducibility artifact (repo/DOI). A distant third: an architecture ablation.

---

## 1. Problem importance

### 1a. Is the problem real, current, and important? — YES, unambiguously.

- Video is the dominant Internet-traffic component and ABR is the live control loop behind every
  streaming service. The paper anchors this correctly: rebuffering is "the single largest determinant
  of viewer engagement and abandonment, outweighing absolute bitrate by a wide margin [1], [2]"
  (Dobrian SIGCOMM 2011; Krishnan IMC 2012 — both canonical, correctly-chosen citations). This is not
  a manufactured problem; it is the central QoE problem of the streaming industry.
- The 4K/UHD angle sharpens rather than inflates: "the top of the encoding ladder demands roughly an
  order of magnitude more throughput than high definition." Legitimate — the 8-rung ladder to 16 Mb/s /
  2160p is realistic, and the higher the ceiling, the harder the anticipation problem. Good motivation.
- **Timeliness:** ABR remains an active research area (Pensieve 2017, Oboe 2018, Yan NSDI 2020 all
  cited). The problem is *mature*, not novel — which matters for the significance ceiling (see §3).

### 1b. Is it framed convincingly? — YES, this is a genuine strength.

The "reactive blind spot" argument is the paper's best rhetorical asset and it is tight: all three
production families (rate/buffer/MPC) "forecast reactively, from quantities that have already
occurred," while "the precursors of the collapse are present in network-internal telemetry … one to
several seconds before the throughput itself drops." This is a clean, falsifiable thesis that directly
motivates the method (cross-layer precursor + stall-risk head). The Introduction and "Analysis of
recent research" sections are well-argued and correctly position the three baselines as *strong* so
the comparison is meaningful. Framing quality: high.

### 1c. Does it connect to the cloud-services-deployment dissertation theme? — **WEAK / ASSERTED.** (MAJOR for the thesis; immaterial for the journal.)

Official registered topic (per `dissertation-topic-and-reporting` memory): **«Моделі та методи
розгортання інформаційних сервісів в хмарних середовищах»** (models and methods for *deploying
information services in cloud environments*), спеціальність G5 / ОНП Телекомунікації — a **telecom
cloud-services-deployment** dissertation whose stated tasks are: (1) deployment architectures +
adaptive resource distribution, (2) LSTM load-prediction for *preventive scaling*, (3) containerized
simulation comparing NN vs heuristics, (4) automated deployment with *dynamic worker scaling*.

**What the paper actually contributes maps onto that topic only partially:**

| Dissertation task | This paper | Fit |
|---|---|---|
| (1) Cloud deployment architectures + resource distribution | Not touched | **No** |
| (2) LSTM prediction for preventive scaling | LSTM *is* used, but predicts *network capacity* for a client bitrate pick, not *cloud load* for scaling | Partial (technique overlaps, target does not) |
| (3) Containerized sim, NN vs heuristics | Exactly this — the isolated container testbed comparing the LSTM policy vs 3 heuristics | **Yes** |
| (4) Automated deployment + dynamic worker scaling | Not touched — no server-side/cloud component at all | **No** |

Evidence of the thinness: the word "cloud" appears **11 times in the manuscript, every one of them in
the title, abstract, Introduction, or Conclusion** — and **zero times** in the method, training,
evaluation, or results sections. The concrete cloud content is a single premise sentence ("segments
are encoded, stored and served from cloud and CDN infrastructure, while the decisive bitrate control
runs in the client") plus the deployability claim ("no change to the existing cloud delivery
infrastructure"). The controller neither deploys anything in the cloud nor manages any cloud resource;
it is a **client-edge** decision policy for content that *happens to be* cloud-hosted.

- **For the journal:** irrelevant. Herald KhNU does not require topic-alignment, and "QoE-aware
  delivery of cloud-hosted streaming services" is a perfectly acceptable framing for a standalone
  telecom paper.
- **For the thesis:** this is a real integration risk. The memory itself concedes "the technical
  project (ABR/QoE/LSTM) looks unrelated to the registered topic at first glance," and the intended
  "framing bridge" (QoE-aware adaptive delivery of cloud-delivered services) is exactly the kind of
  bridge a defense committee probes. A committee member can fairly ask: *"how is a client-side bitrate
  picker a method for deploying information services in cloud environments?"* The paper as written does
  not answer that; it relies on the reader accepting the framing sentence. **Recommendation:** add 1–2
  substantive sentences tying the client controller to cloud-side QoE/cost (e.g., stall-averse client
  policy reduces re-request load / CDN egress / retransmission on the cloud side, or frames the
  controller as the client half of an end-to-end cloud-delivery QoE method) so the chapter earns its
  place under dissertation chapter III/IV rather than sitting as an orphan.

**Problem-importance verdict:** the problem is real, current, important, and convincingly framed on
its own terms (HIGH). The tie to the *registered dissertation topic* is genuine only for one of the
four dissertation tasks and is otherwise asserted (WEAK). Severity: **MAJOR for thesis coherence,
NONE for the journal submission.**

---

## 2. Usefulness / impact — who can use this, and how

### 2a. Practitioners — the strongest usefulness claim, but a demonstration not a deployment.

The deployability story is real and differentiated: **in-browser ONNX inference (onnxruntime-web)
inside a real HLS.js player, 4.56 ms/decision, entirely client-side, no server-side inference, no
infrastructure change.** This is a concrete advantage over the research-prototype posture of much of
the learned-ABR literature (Pensieve historically needed a training/serving apparatus). "the deployed
model is identical to the trained model" (ONNX export) is a genuine reproducibility/deployability
virtue. The latency budget argument is sound: 4.56 ms is ~0.5% of the 1 s decision budget, "two orders
of magnitude inside the one-second budget," and horizon-independent unlike MPC's O(rungs^H).

**But** — this is a *plausibility argument for deployability, not a demonstration of it*:
- It runs on one Intel i5-8500B Mac, browser-in-the-loop, against **deterministic generated traces** —
  not a live network, not a real CDN, not real devices, not a production A/B. "Client-deployable" is
  therefore an engineering claim the testbed supports but does not prove at scale.
- Client CPU is reported as 24.7% vs 24.5–24.6% for the classics (Table 3) — i.e. the LSTM adds
  ~negligible marginal CPU on top of video decode. Plausible given the 0.5% duty cycle, but on a
  low-end mobile SoC the story could differ, and the paper does not test that.

Net: a **real and above-average deployability posture** for the ABR literature, correctly the paper's
strongest practical selling point — but scoped honestly (Scope (i)) as a testbed result whose live
validation is future work.

### 2b. Researchers — the reproducible testbed + pre-registered protocol is a real reusable-artifact contribution … that the paper does not actually deliver.

The methodological package is genuinely above the norm: isolated container built from the committed
tree, seeded in-container trace generation, a single committed scorer applied identically to all four
controllers, held-out seeds, a pre-registered 4→8 seed extension, and a 10-scenario failure-mode
taxonomy. Audit A confirms this evidence chain is "unusually strong for a systems paper." **If
released, this is a reusable artifact of real value to other ABR researchers.**

The problem is the gap between claim and delivery (see also A:F-3):
- **No artifact URL or DOI anywhere in the manuscript.** "the released evaluation artifact" is
  referenced but never linked. "a third party can rerun" is therefore **not actionable from the paper.**
- **Testbed drift:** per `REPRODUCE.md`/PROVENANCE the current tree HEAD carries a newer model +
  extended policy, so exact reproduction requires the pinned `paper_artifacts/` snapshot (or an
  uncommitted ~8 GB image tarball) — a nuance the paper omits. So a reader who clones "the committed
  source tree" as the paper describes gets a *different* controller than the paper measured.
- **No git remote / no off-machine backup** (verified this session: `git remote -v` is empty). The
  entire reproducibility artifact — the paper's headline differentiator — exists on a single Mac. A
  disk failure erases the backing for "a third party can rerun."

So the *usefulness-to-researchers* dimension is **latent, not realized**: the rigor exists in the
repo, but the paper neither points to it nor is the repo durably published. This is the single
cheapest, highest-leverage fix in the whole report (§7 W-H, and A:F-3).

### 2c. Are the specific gains operationally meaningful or marginal?

- **Rebuffering −95.3% (80.3 s → 3.75 s), −89.9% stall events:** operationally **very meaningful and
  robust.** This is the metric that drives engagement (per the paper's own [1],[2]), it is
  metric-independent, and audit A confirms it survives delivered-bitrate rescoring. Caveat on framing:
  the "80.3 s classical mean" is a mean of three baselines dominated by the *aggressive* ones
  (RobustMPC 112.7 s, BOLA 109.2 s); the *conservative* classic, EWMA, only stalls 19.0 s, so vs the
  best-stalling classic the reduction is ~80% (19.0→3.75), still large but less than the 95.3%
  headline. Disclosed honestly in Table 3; the headline just uses the most flattering aggregate.
- **QoE +36.5%:** meaningful **at μ=Rmax only.** Under the equally-standard μ=4.3 (Pensieve) weighting
  the suite-aggregate lead shrinks to 4.19 vs 4.11/4.11 (BOLA/MPC) — **~1.9%, i.e. parity** — and the
  CI straddles zero vs the two strongest classics. So the "+36.5%" is a *metric-specific* number, not a
  universal QoE win. Operationally: the QoE advantage is real but fragile; the rebuffering advantage is
  the durable one. The paper discloses this correctly (Results §μ=4.3, Scope (ii)).
- **Bandwidth efficiency (QoE per Mb/s 1.12 vs 0.69–0.70):** a genuine and underused point — the method
  converts bandwidth into experience more efficiently, i.e. it *concedes* mean bitrate (3.71 vs
  4.38/4.35) but wastes far less of it to stalls. This is an operationally attractive property (less
  egress for equal-or-better experience), and it partly repairs the cloud-cost link in §1c if surfaced.

### 2d. Is the honest 9/10 (one near-parity loss) a strength or weakness?

**Both, and net a strength.** As credibility: a paper claiming 10/10 against three strong baselines
invites the "too-good-to-be-true" reflex that (rightly) sinks over-claimed ML-beats-baselines papers.
9/10 with a transparently dissected near-parity loss reads as honest science and pre-empts that
reflex. As universality: it also means the method is **not universally best**, and — pointedly — the
one loss is **Evening Congestion**, i.e. the everyday evening-peak regime, arguably *the* most common
real-world streaming-load scenario. A reviewer can fairly frame it as "wins on exotic hard cases, ties
on the everyday case that matters most for actual deployment." The paper's rebuttal (it is "the only
stall-free method" there, and the loss is within-noise, p=0.38) is fair and lands. Net: the honesty
buys more credibility than the non-universality costs, *provided the reviewer is rigorous rather than
lazy* (see §5).

---

## 3. Contribution non-triviality — real paper or thin demo?

**Real paper, not a demo.** Counting substantive contributions:

1. **Method (core):** five-head LSTM with (a) a cross-layer congestion-precursor input and (b) a
   calibrated per-rung stall-risk head, under a causal safety layer. The *combination* is not present
   in the cited learned baselines ("None of these … carries an explicit, calibrated per-rung estimate
   of stall probability, and none consumes a cross-layer congestion precursor"). Genuine, if
   incremental — it advances one axis (anticipation via precursor + calibrated risk) of a mature area.
2. **Evaluation:** 10-scenario browser-in-the-loop testbed, 8 held-out seeds/scenario, paired
   Wilcoxon + BH-FDR + bootstrap CIs, μ-sensitivity analysis. Above-average rigor for ABR.
3. **Methodological artifact:** the isolated/pre-registered/committed-scorer reproducibility protocol
   (a contribution in itself, modulo §2b delivery gap).
4. **Multi-criterion decision-method comparison** (Table 4): forecasting principle, anticipation,
   worst-case QoE, compute, telemetry use — a useful framing device.
5. **Analysis:** mechanism analysis by scenario class (telemetry-blind cliffs / throughput traps /
   sustained contention) + honest hardest-case (fake-recovery) + the near-parity dissection as "a
   finding about evidence."

That is ~4–5 substantive contributions — **comfortably sufficient for Category-Б, and above the
typical Category-Б bar.** For a Scopus/Q-tier venue it would read as *incremental on method novelty,
carried by evaluation rigor and honesty* — publishable but not high-impact.

**Two caveats that cap the non-triviality:**

- **No architecture ablation in this paper.** The five heads, the precursor, and the safety gates are
  justified by *argument* ("the smallest configuration that fits … without over-fitting"), not by an
  in-text ablation showing each component earns its keep. The stall-risk head's AUC 0.9989 is
  **training-validation AUC, not held-out** (A:N-4), and no counterfactual (policy without the head /
  without the precursor) is run. A methods reviewer *will* ask "does the precursor actually help?"
- **Hand-tuned safety gates are load-bearing.** Algorithm 1 lines 8–12 are hand-specified heuristics
  with magic constants (collapseRate>0.2, b<10, stallRisk>0.15, cap to L[5], 2×, 0.5·bufMax, 0.10). The
  "learned" policy is a learned *core* wrapped in a hand-engineered *scaffold*, and the project history
  is explicit that these gates carry much of the win. The paper is semi-candid ("thin causal safety
  layer") and the Conclusion's future-work item 3 openly targets "model-driven anticipation that would
  let the learned predictor subsume more of the hand-specified safety gates" — honest, but it concedes
  the method is not a clean end-to-end learned policy. A reviewer counting the constants sees tuning.

---

## 4. Results strength, honestly assessed

| Claim | Strength | Honest caveat | Disclosed? |
|---|---|---|---|
| Rebuffering −95.3%, events −89.9% | **Strong, robust, metric-independent** | Headline mean leans on the two aggressive baselines; vs EWMA it is ~−80% | Yes (Table 3 per-baseline) |
| QoE +36.5%, 9/10 wins @ μ=Rmax | Strong at primary metric | Collapses to ~parity (7/10, CI straddles 0) @ μ=4.3 | Yes (Results, Scope ii) |
| p ≤ 4.3×10⁻¹¹ (n=80) | Overwhelming *nominally* | Within-scenario clustering inflates it; cluster-robust n=10 gives p ≤ 0.0039 — still sig., 8 orders weaker | Yes in v2 (per MASTER_AUDIT) |
| +139% to +181% on hard scenarios | Eye-catching | Denominator inflation: 4 baselines <1 Mb/s; real quantity is +1.0–1.2 Mb/s absolute | Yes (Results ¶1, footnotes) |
| Evening +5.2% "win" | — | Reverses to −14.9% on extension seeds → pooled −4.0%; seed-fragile | Yes (dedicated ¶, abstract, conclusion) |
| "third party can rerun" | Repo is genuinely strong | Live tree drifted off frozen model/policy; no artifact link | **Partial** (A:F-3) |

**Would a fair reviewer be convinced for the claims *as stated*?**
- For the **core claim** (stability-optimal, anticipation dramatically cuts rebuffering,
  client-deployable): **yes, convincingly.** The effect is large, robust across metrics, statistically
  real even under the conservative cluster-robust test, and mechanistically explained.
- For **"highest QoE in 9/10"**: yes at the primary metric, appropriately hedged.
- For **"+36.5% QoE advantage"** as a *headline*: a fair reviewer accepts it *because* the μ=4.3 caveat
  is foregrounded; without that disclosure it would read as cherry-picked. The disclosure carries it.

The evidence is **strong for the venue and defensible even at a higher bar**, precisely because each
soft spot (metric-dependence, denominators, reversal, clustering, drift) is disclosed and bounded. The
single strongest scientific behavior on display (per audit A) is the paper *downgrading its own μ=4.3
claim to "parity-or-better" because a bootstrap CI straddles zero* — most papers would print
"significant, p=0.009" and move on. That instinct is what makes the results credible.

---

## 5. Limitations handling — disclosure quality and its risk/reward

**Disclosure quality: exemplary, well above ABR-literature norm.** A dedicated "Scope and limitations"
section enumerates five items (i–v): controlled/deterministic traces (broaden to live captures),
metric-dependence, mean-bitrate concession, non-zero residual rebuffering (3.75 s), and the n=80
clustering non-independence with the cluster-robust fallback (p ≤ 0.0039). Additional caveats are
threaded through Results (denominator inflation with the exact four scenarios; the full Evening
reversal narrative; measurement-validity / closed-loop timing variance). Every disclosed limitation is
paired with a bound or rebuttal (evening → "only stall-free method"; μ=4.3 → "rebuffering holds at
both weights"; clustering → "no conclusion rests on nominal p-magnitudes").

**Is honest disclosure net-positive or does it hand out rejection ammunition?**
- **Net positive for a rigorous reviewer.** The honesty pre-empts the "over-claimed ML paper" reflex
  and builds trust; it is the paper's second-strongest asset after the rebuffering result.
- **Residual risk from a lazy/hostile reviewer:** any disclosed limitation can be lifted verbatim as a
  rejection line ("authors admit the method loses under the standard μ=4.3 weighting"; "authors admit
  the evening-peak case reverses"). Disclosure supplies the quote. This is real but is the *smaller*
  risk — the alternative (getting caught over-claiming) is worse and, for an ML-beats-baselines paper,
  more likely.
- **One imbalance to note:** the *abstract* still leads with the most favorable framing (9/10, +36.5%,
  −95.3%), with the μ=4.3 softening in the body. This is normal and acceptable; and to the paper's
  credit the v2 abstract *does* state the −4.0% evening loss and p=0.38 — unusually honest for an
  abstract. Balance is essentially right.

**Net:** limitations handling is a **strength**, not a liability — provided the paper lands with an
editor/reviewer who weights disclosed-and-bounded limitations correctly. The one hardening move: make
sure the μ=4.3 metric-dependence is unmissable (it is, in Results and Scope) so no reviewer can claim
it was buried.

---

## 6. Usefulness as a PhD artifact

- **Category-Б publication requirement: SATISFIED.** Herald of Khmelnytskyi National University,
  Technical Sciences (ISSN 2307-5732) is a Category-Б fahове journal; a publication here counts toward
  the доктор філософії publication minimum. Companion audit D scores the V2 format compliance 30/30,
  0 technical blockers, XSD PASS — a correctly-formatted Category-Б submission (bilingual head-matter,
  УДК 004.7:004.85, five mandatory sections, 14 native OMML equations, ДСТУ-8302 references, 15 pp in
  the 6–16 range). **As a publication-count deliverable it is unambiguously fit for purpose.**
- **As a credible thesis chapter: substantial content, but the topic-fit seam of §1c is the concern.**
  The content is more than enough for a chapter, and it naturally sits under dissertation chapter III
  («Моделювання та дослідження…») or IV («Практичні аспекти…») as the applied/experimental
  contribution. But the cloud-services-deployment framing is thin, and a defense committee for a
  *telecom cloud-deployment* dissertation may probe the fit. This is manageable with the framing bridge
  the memory already describes plus 1–2 substantive tie-in sentences (§1c, §7 W-C recommendation).
- **Administrative blockers (user-only, not substantive):** placeholders [Установа]/[Науковий ступінь]/
  ORCID/[Institution], native-Ukrainian proofread, submission pack (declaration, anti-plagiarism
  report, Doctor-of-Sciences review, ~1,925 ₴ + 50 ₴ DOI fee), Accepted/Published dates + DOI.
- **Latent risk to the artifact's value (HIGH, practical):** the reproducibility artifact — the
  differentiator that makes this more than "another ABR paper" — has **no git remote and no
  off-machine backup** (verified). If the Mac fails before the artifact is published, the "third party
  can rerun" claim becomes unbackable and the paper's strongest methodological asset evaporates. This
  is administrative, but it is the highest-impact administrative item on the list.

---

## 7. Weaknesses a reviewer will raise on significance grounds (severity-ranked)

Ranked by how damaging to a *significance/acceptance* decision, with whether the paper pre-empts each.

**MAJOR**

- **W-A — No learned baseline in the comparison.** The paper benchmarks only against three *classical*
  heuristics (EWMA/BOLA+tel/RobustMPC), yet its entire thesis is "a *learned* recurrent policy is the
  right solution class." It *cites* Pensieve [6], Oboe [8], Yan [7], HotDASH [9] and then dismisses
  them by assertion ("None … carries a calibrated per-rung stall estimate … cross-layer precursor")
  without running any of them. Beating hand-built heuristics is table stakes; the contribution's
  novelty is *vs other learned methods*, and that comparison is absent. **Pre-empted? NO.** This is the
  single biggest significance gap — survivable at Category-Б, a likely major-revision at a Scopus venue.
- **W-B — Cloud-services-deployment link is asserted, not substantiated** (see §1c). "cloud" is
  framing-only (11× in title/intro/conclusion, 0× in method/results); the contribution is client-edge,
  the dissertation is cloud-side deployment/scaling. **Pre-empted? Partially** — the intro premise
  sentence and "no change to cloud infrastructure" gesture at it, but no substantive tie. MAJOR for
  thesis coherence; NONE for the journal.
- **W-H — Reproducibility claimed but not deliverable from the paper** (see §2b, A:F-3). No artifact
  URL/DOI; live tree drifted off the frozen model/policy; no git remote/backup. Undercuts the paper's
  headline methodological selling point. **Pre-empted? NO** — the paper asserts rerunnability without
  the link or the pinned-artifact caveat.

**MODERATE**

- **W-C — Simulation / single-machine testbed, not real-world deployment.** One Intel i5 Mac,
  browser-in-the-loop, deterministic generated traces; no live network, no CDN, no real devices, no
  production A/B. "Client-deployable" is argued, not demonstrated at scale. **Pre-empted? Partially** —
  framed as browser-in-the-loop with *real* HLS.js/TCP/browser (not pure event-sim), timing variance
  disclosed, and Scope (i) names live-capture breadth as the next step. Acknowledged, not resolved.
- **W-D — Trace realism / "suite designed around the method's strength."** The headline 10-scenario
  suite is a *seeded generator*, and its organizing axis is explicitly "whether the capacity change can
  be anticipated from a cross-layer precursor" — i.e. the exact axis the method is built to exploit. A
  skeptic reads this as a test suite curated to the contribution. **Pre-empted? Partially** — the suite
  spans sanity checks, throughput traps, telemetry-blind cliffs, sustained contention *and* the
  near-parity evening case and the adversarial fake-recovery trap; the honest 9/10 and the evening loss
  argue against outright rigging. But trace *provenance* (synthetic vs real captures) and the
  "designed around anticipation" framing remain attackable. (Note: project history shows a real
  held-out suite exists; this paper's headline uses the generated scenarios.)
- **W-E — No architecture ablation; single model, single run** (see §3). Component contributions
  (precursor, stall-risk head, each safety gate) are unquantified; AUC 0.9989 is train-validation, not
  held-out. **Pre-empted? NO** — design choices asserted, not ablated.

**MINOR**

- **W-F — QoE is a proxy metric; no user study.** The value proposition rests on "rebuffering hurts
  engagement" [1],[2] but perceived quality (MOS/engagement) is never measured — only the linear
  Yin/Pensieve QoE surrogate. **Pre-empted? Adequately by convention** — the metric is standard, its
  choice is defended (ITU-T P.1203 alignment claimed), and user studies are not a norm in ABR. Mild.
- **W-G — Metric-dependence of the QoE win** (μ=4.3 → parity). **Pre-empted? YES**, disclosed
  prominently — listed here only because a reviewer will still raise it.
- **W-I — Hand-tuned safety-gate scaffolding is load-bearing** (see §3). **Pre-empted? Partially** —
  "thin causal safety layer" wording + future-work item 3 concede it.
- **W-J — Browser/hardware-timing variance; cross-hardware reproducibility not shown.** Results are
  "central tendency of the closed-loop system" on one machine. **Pre-empted? Disclosed** as
  measurement-validity, but cross-hardware stability is not demonstrated.

---

## 8. Final verdict

**Is the contribution SIGNIFICANT + USEFUL enough to publish? — YES, for Category-Б (Herald KhNU),
with margin to spare.** The core scientific result — anticipation from cross-layer precursors + a
calibrated per-rung stall-risk head yields a stability-optimal, client-deployable controller that cuts
rebuffering ~95% and does so *robustly across metrics* — is genuinely significant, non-trivial, and
useful to both practitioners (deployable in-browser ONNX) and researchers (the reproducible testbed).
The evaluation rigor and, especially, the honesty of disclosure put it above the median of its field.

**The significance is real but narrower than the abstract's framing suggests**, and rests more on the
*rebuffering* result than on the metric-specific +36.5% QoE headline. The paper is at its most
convincing when it foregrounds the robust rebuffering claim and treats the QoE win as
metric-conditioned (which it does, honestly). A fair reviewer would accept it; a rigorous one would
ask for the missing learned baseline and an ablation.

**The two additions that would most raise impact:**

1. **Benchmark against at least one learned baseline** (Pensieve, or a re-implementation / a strong
   published trace-replayed result). This is the one addition that converts the novelty claim from
   "beats hand-built heuristics" (expected) to "beats learned SOTA" (significant), and it directly
   answers the biggest reviewer objection (W-A). Highest-impact of all.
2. **Publish and link the pinned reproducibility artifact** (public repo + DOI, with the exact model
   sha + policy sha noted in-text), and get it off the single Mac (git remote + backup). This converts
   the paper's strongest methodological selling point from *claimed* to *delivered*, closes A:F-3/W-H,
   and eliminates the catastrophic single-machine loss risk. Lowest cost, second-highest impact.

*(Distant third, if effort allows: a one-figure architecture ablation — precursor on/off, stall-risk
head on/off — to convert the design argument into evidence (W-E). And for the thesis specifically: 1–2
sentences substantively tying the client controller to cloud-side QoE/cost so the chapter fits the
registered topic (W-B/§1c) — cheap, and it repairs the one seam that a defense committee would probe.)*

**Bottom line:** a legitimately publishable, honestly-bounded, useful Category-Б contribution whose
significance is capped — not by any flaw in what it did, but by what it did *not* compare against (a
learned baseline) and by a reproducibility promise it has not yet made good on. Fix those two and the
same work would be defensible at a materially higher venue.
