# Audit E — Novelty & Prior-Art (hostile PC-reviewer read)

**Reviewer role:** program-committee member, expert in adaptive bitrate streaming (ABR) and learned ABR.
**Date:** 2026-07-16
**Artifacts audited:**
- `scopus/final_versions/Makohon_ABR_HeraldKhNU_v2_20260715.docx` (the main paper, "P1"; 15 references)
- `_work/new_paper_draft.md` (companion/extension draft, "P2"; 8 indicative references)

**Method:** contribution/novelty text extracted verbatim from both files, then each claim grounded against the primary ABR literature via web search (Pensieve, MPC/RobustMPC, BOLA, BBA, Oboe, Fugu/Puffer, Comyco, MERINA/Genet, CausalSim, piStream/CQIC, safe-RL/shielding). Sources listed at the end.

**One-line verdict:** *Solid, unusually honest incremental engineering. Novelty is fine for Category-Б (Herald KhNU) after two overclaims are softened and ~6 citations are added; thin-to-borderline for Scopus Q3/Q4 (needs a learned-ABR baseline); reject-on-novelty for Q1/Q2. The single freshest idea is the companion's "certify-then-replay" realizability check, and it is narrow.*

---

## STEP 1 — Claimed contributions (verbatim)

### P1 (Herald KhNU) — Introduction contributions list
> "This paper contributes: (i) an explicit machine-learning formulation of ABR forecasting and the argument for a learned recurrent policy as the appropriate solution class; (ii) a five-head LSTM policy whose defining features are a cross-layer congestion-precursor input and a calibrated per-rung stall-risk head, deployed causally as in-browser ONNX inference under a thin causal safety layer; (iii) a rigorous, metric-explicit evaluation against three strong production baselines on a ten-scenario closed-loop testbed, over eight held-out trace seeds per scenario (80 paired sessions) with paired significance tests; (iv) a multi-criterion comparison of the learned policy with the alternative decision methods."

### P1 — the load-bearing novelty sentence (Related Work)
> "None of these, however, carries an explicit, calibrated per-rung estimate of stall probability, and none consumes a cross-layer congestion precursor; each classical family, in turn, advances one axis of the problem while sharing the reactive-forecast blind spot."

(The "these" = Pensieve [6], Yan/Puffer in-situ [7], Oboe [8], HotDASH [9].)

### P2 (companion draft) — four contributions (verbatim, abridged)
1. **"A feasibility-certification methodology for ABR evaluation"** — "an exact dynamic-programming clairvoyant bound over the evaluation dynamics, with a proven numerical bracket … *cross-validated by replaying the optimal schedule in the real browser testbed*." Two-sided outcome (refutes a false ceiling on home_evening; falsifies a bound's realizability on fake_recovery).
2. **"A regime-aware learned controller"** — "a 256-unit, 5-head LSTM … whose aggregate log-QoE is significantly above *all three* classical baselines over 70 held-out sessions."
3. **"An empirical win-rule"** — "the learned controller wins *robustly* … on medium-severity, survivable disruptions with learnable precursors … and loses on severe/abrupt fades."
4. **"A negative result on scenario-coverage retraining"** — "near-perfect training-seed fit … yet fails to transfer across trace realizations … a conservation-of-wins pattern that establishes a generalization ceiling for per-scenario fitting under closed-loop dynamics."

---

## STEP 2 — Claim → nearest prior art → verdict

### P1-(i): "ML formulation of ABR + argument for a learned recurrent policy as the solution class"
**Nearest prior art:** Pensieve (Mao et al., SIGCOMM 2017) established learned ABR as a policy class and is cited. Recurrent/sequence ABR policies are common (MERINA uses a GRU encoder; many DRL-ABR variants use LSTM/GRU).
**Verdict: NOT NOVEL / OVERCLAIMED as a "contribution."** Formulating ABR as sequential decision-making under uncertainty and arguing for a learned recurrent policy is a decade-old, textbook framing. This is background, not a contribution. A reviewer will strike (i) from the contributions list.

### P1-(ii-a): "cross-layer congestion-precursor input"
**Nearest prior art:**
- **piStream** (Xie & Zhang, MobiCom 2015) — physical-layer-informed ABR: reads LTE PHY resource-utilization to anticipate bandwidth and drive DASH rung choice.
- **CQIC** (Lu et al., HotMobile 2015) — cross-layer capacity estimation from LTE CQI for streaming/transport.
- **abrcc** (Nica et al.) — "cross-layer adaptive bitrate streaming algorithms on top of QUIC and DASH.js."
**Overlap:** The *idea* of feeding lower-layer / network-internal signals to ABR to see a collapse coming is exactly piStream/CQIC. P1's Eq. (6) precursor (queue delay, jitter, loss, RTT-trend, cross-traffic, relative to a slow baseline) is a **transport/application-observable** construction rather than PHY/CQI (which needs SDR/radio access), so the *specific feature* is different and arguably more deployable.
**Verdict: INCREMENTAL-BUT-DEFENSIBLE on the specific feature construction; the sentence "none consumes a cross-layer congestion precursor" is FALSE and OVERCLAIMED.** piStream/CQIC are uncited and directly contradict it. Must cite them and reword to "prior cross-layer ABR relies on radio/PHY signals (piStream, CQIC); we use transport-observable precursors computable in-browser."

### P1-(ii-b): "calibrated per-rung stall-risk head"
**Nearest prior art:** **Fugu** (Yan et al., NSDI 2020 — *cited by P1 as [7]*). Fugu's Transmission-Time Predictor is a neural net that outputs a **probability distribution over discretized chunk transmission times** (21 bins). That distribution *is* a calibrated rebuffer-risk estimate; the paper shows the probabilistic (uncertainty-aware) version is precisely what makes Fugu work (the point-estimate ablation had ~5× worse rebuffering). Buffer-starvation/stall prediction as an ABR component also appears in DeepBuffer-style buffer-aware DRL ABR (INFOCOM '23) and future-information QoE-ABR work.
**Overlap:** Large. Predicting stall/transmission-time risk probabilistically to drive rung selection is the core of Fugu. P1's twist is packaging it as an explicit **per-rung** stall-probability classifier head, co-trained with the policy, with a calibration/AUC claim (0.9989).
**Verdict: INCREMENTAL; the claim "none carries an explicit, calibrated per-rung estimate of stall probability" is OVERCLAIMED against Fugu (which P1 itself cites).** P1 mischaracterizes Fugu as merely "learns a transmission-time predictor," burying that this predictor is exactly a probabilistic stall-risk estimator. An ABR-expert reviewer will catch this immediately. Defensible re-framing: "per-rung, co-trained with the policy, and calibrated" — a design refinement of Fugu's idea, not a first.

### P1-(ii-c): "thin causal safety layer" (stall-risk veto, over-commit cap, capture climb, danger clamp)
**Nearest prior art:** Safe-RL via **shielding / action masking** for RL controllers, including ABR-specific safety layers ("in Pensieve-style systems, a safety layer infers lower/upper bitrate bounds and backs off if the choice is outside the safe set"); "Worst-Case Discovery and Runtime Protection for RL-Based Network Controllers." Rate-capping/over-commit guards are standard in production ABR.
**Verdict: NOT NOVEL as a concept; INCREMENTAL engineering.** Wrapping a learned policy in a runtime shield that can only lower the rung is an established pattern. The specific four-gate composition is bespoke tuning, not a scientific novelty. Defensible as engineering, but should not be sold as new.

### P1-(iii): "rigorous, metric-explicit evaluation, held-out seeds, paired significance"
**Nearest prior art:** Puffer (Yan et al., NSDI 2020) set the modern bar for rigorous ABR evaluation (real-world RCT, statistical CIs). Held-out evaluation and paired tests are good practice, not a contribution.
**Verdict: GOOD PRACTICE, not novelty.** This is a genuine *strength* of the paper (the honesty and provenance are unusually good) but it is methodological rigor, not a scientific contribution. Frame as "evaluation discipline," not "contribution."

### P1-(iv): "multi-criterion comparison"
**Verdict: NOT NOVEL.** Standard results presentation.

---

### P2-1: "feasibility-certification methodology (exact DP bound + certified bracket + browser replay)"
**Nearest prior art:**
- **Offline-optimal DP as a ceiling is textbook.** Yin et al. (SIGCOMM 2015) compute offline optimal as an upper bound; BOLA (Spiteri et al.) reports being "within 84–95% of offline optimal"; the offline DP optimum "given full knowledge of bandwidth in advance" is the standard benchmark line in the ABR literature. **Comyco** (Huang et al., ACM MM 2019) uses an offline "instant solver" (N-step lookahead over a virtual player) as the imitation teacher — i.e., a DP-style optimum already drives a shipped learned policy.
- **CausalSim** (Alomar et al., NSDI 2023, Best Paper) formalizes exactly the failure the companion demonstrates: trace-driven simulators are biased, and replaying an intervention (here, an optimal schedule) in sim over-states real performance. The companion's fake_recovery "4.68 → −0.38" collapse is a concrete instance of CausalSim's thesis.
**What is actually novel here:** the **certify-then-replay realizability check** — exporting the sim-DP-optimal schedule and replaying it *tick-by-tick in the deployed browser/HLS.js player* to measure how much of the certified optimum survives real transport. I found **no direct prior art** for that specific check applied to an ABR DP optimum. The "certified two-sided numerical bracket" (floor/ceil buffer discretization + monotonicity proof, brackets ≤ 0.007) is incremental numerical rigor on the standard DP.
**Verdict: INCREMENTAL-BUT-DEFENSIBLE, with one genuinely fresh twist (the replay).** But as written the section reads naive because it does not cite Comyco (DP teacher) or CausalSim (sim-bias) — the two works it most needs. Cite them and the contribution survives as "a lightweight, replay-validated feasibility check," not "a new methodology."

### P2-2: "regime-aware 5-head LSTM controller, aggregate advantage (n=70)"
**Nearest prior art:** Pensieve/Comyco/MERINA (learned ABR); P1 itself.
**Verdict: INCREMENTAL.** Architecturally a variant of P1's model; the "regime-aware runtime" is three hand-tuned heuristic gates on top of the model (capacity-climb, buffer-tiered cap, DP-informed duty-cycle). The scientific value is the *honest* aggregate stats and the disclosed +1.4 s stall cost vs. RobustMPC, not the architecture. Defensible as an engineering result; not a novelty.

### P2-3: "empirical win-rule"
**Nearest prior art:** No single paper states this rule; it is a characterization/analysis contribution. Related in spirit to Oboe's "different ABRs win in different network states" and to Puffer's regime observations.
**Verdict: INCREMENTAL-BUT-DEFENSIBLE.** A modest, honest scoping contribution (learned control wins on survivable, precursor-announced disruptions; loses on abrupt fades). Useful, descriptive, not deep.

### P2-4: "negative result on scenario-coverage retraining / conservation of wins / generalization ceiling"
**Nearest prior art:** Weak cross-environment generalization of learned ABR is a *known, actively-worked* problem:
- **MERINA** (Kan et al., ACM MM 2022) and **MERINA+** — meta-RL specifically to *fix* generalization to unseen network dynamics.
- **Genet** (Xia et al., SIGCOMM 2022) — automatic curriculum generation to improve generalization of networking RL.
- **Puffer** — simulator-trained policies fail to transfer to the wild.
- Recent plasticity/generalization work ("Silent Neuron Theory … for DRL in Adaptive Video Streaming," 2025).
**Verdict: INCREMENTAL-BUT-DEFENSIBLE, and slightly OVERCLAIMED.** The *specific* controlled, seed-disjoint, acceptance-gated negative result with the "conservation of wins" framing is a modestly novel empirical artifact. But "establishes a generalization ceiling for per-scenario fitting" is too strong: MERINA/Genet exist precisely to move that ceiling, and the study did **not** test meta-RL, curriculum, or domain-randomization-beyond-noise. The honest claim is "naïve scenario-coverage retraining under our gate did not transfer" — not a universal ceiling.

---

## STEP 3 — The killer question, answered honestly

> *Pensieve already did learned ABR; Puffer showed learned ABR barely beats simple methods in the wild (BBA rivals MPC-HM). What is this paper's real, defensible delta?*

Ranked most→least novel/defensible:

1. **(P2) The "certify-then-replay" realizability check** — *the freshest idea in the whole body of work.* Taking a provably-optimal offline schedule and replaying it in the real player to separate "physics ceiling" from "simulator fiction" is not standard practice and I found no direct prior art. It is a small, clean methodological contribution that dovetails with CausalSim. **But it is narrow** (two scenarios, one testbed, a diagnostic-only policy) and currently under-cited.
2. **(c) The reproducible isolated browser-in-the-loop testbed + pre-registered multi-seed protocol + honest metric-dependence disclosure** — a real strength as *rigor/reproducibility*, but weak as *novelty*: browser/DASH.js/HLS.js in-the-loop testbeds are common (Puffer is literally a browser deployment; abrcc runs on DASH.js), and Puffer already set the rigor bar (in the wild, no less). This is "done right," not "done first."
3. **(d) The exact-DP certified bracket** — incremental numerical rigor over the textbook offline-optimal ceiling.
4. **(a) The 5-head architecture (calibrated per-rung stall-risk head + congestion-precursor input)** — each ingredient has a clear predecessor: Fugu's probabilistic TTP for stall risk; piStream/CQIC for cross-layer input. A tasteful recombination, not a new mechanism.
5. **(b) The causal safety-and-capture layer** — least novel; hand-tuned shielding gates, and shielding/action-masking of RL controllers is established.
   *(Alongside, the generalization negative result is an honest-analysis contribution of similar weight to #2/#3.)*

**Plainly stated:** the **core is incremental engineering plus unusually honest evaluation, not fundamental novelty.** There is no new algorithmic mechanism that the ABR field did not already have in some form. The most defensible *original* seed is the certify-then-replay check (companion), and it needs development to carry a paper on its own. The main paper's honest, correct, well-scoped comparison is publishable, but its headline novelty sentence ("none carries a calibrated per-rung stall-risk estimate / none consumes a cross-layer precursor") is false against Fugu and piStream/CQIC and will draw a rejection if left unamended at a venue with ABR expertise.

---

## STEP 4 — Related-work completeness (must-add citations)

P1 already cites Pensieve[6], Yan/Puffer[7], Oboe[8], HotDASH[9], BOLA[3], BBA[4], Yin/MPC[5] — so the *core* classical + a few learned works are present. The gaps are the works that **directly contradict or pre-empt the novelty claims**:

| Missing work | Why it must be cited | Severity |
|---|---|---|
| **piStream** (Xie & Zhang, MobiCom 2015) | First cross-layer/PHY-informed ABR — directly pre-empts the "cross-layer congestion precursor" novelty claim. | **CRITICAL** |
| **CQIC** (Lu et al., HotMobile 2015) | Cross-layer capacity estimation for streaming; same claim. | **CRITICAL** |
| **Fugu / probabilistic TTP** (Yan et al., NSDI 2020) — *already ref [7] but must be re-cast* | Its probabilistic transmission-time predictor **is** a calibrated stall/rebuffer-risk estimator; the "no one has a calibrated per-rung stall-risk head" claim must be softened against it, not brushed aside. | **CRITICAL** |
| **Comyco** (Huang et al., ACM MM 2019) | Imitation from an offline DP/lookahead teacher — pre-empts both the companion's DP-optimum framing and P1's "counterfactual action-value labels from lookahead/DP teachers." | **HIGH** |
| **CausalSim** (Alomar et al., NSDI 2023, Best Paper) | Formalizes the sim-bias / sim-to-real gap the companion's replay demonstrates; the replay result is an instance of it. | **HIGH** (companion) |
| **MERINA** (Kan et al., ACM MM 2022) + **Genet** (Xia et al., SIGCOMM 2022) | State-of-the-art *solutions* to the exact generalization problem the companion reports as a "ceiling"; the negative result must engage them. | **HIGH** (companion) |
| **CS2P** (Sun et al., SIGCOMM 2016) | Data-driven throughput prediction; contextualizes the predictor head. (Companion draft lists it; P1 omits.) | **MEDIUM** |
| One **safe-RL / shielding** reference | Supports the "causal safety layer" framing and pre-empts a "this is just shielding" objection. | **MEDIUM** |

**Bottom line for STEP 4:** the task's worry ("reviewer rejects on missing Puffer/Oboe") is partly unfounded — Puffer and Oboe *are* cited. The real exposure is **piStream/CQIC and the mischaracterization of Fugu**, which sit directly on top of P1's two headline novelty claims, plus **Comyco/CausalSim/MERINA/Genet** for the companion.

---

## STEP 5 — Venue calibration

**(i) Herald KhNU (Category Б, Ukrainian technical journal):**
**Publishable — likely fine, conditional on X.** Category Б asks for a competent, correct, well-evaluated engineering contribution with a clear delta over named baselines; it does not demand world-first novelty. This paper clears that bar comfortably on rigor and honesty. **X = (a) add piStream/CQIC and reword the "none consumes a cross-layer precursor" sentence; (b) reword the stall-risk claim to acknowledge Fugu's probabilistic predictor; (c) demote contributions (i)/(iv) from "contributions" to "background/analysis."** With those, novelty is appropriate and defensible for the venue.

**(ii-a) Scopus Q3/Q4 (mid-tier IEEE-Access / telecom-journal class):**
**Borderline — needs Y.** Beyond the Category-Б fixes, **Y = compare against at least one *learned* ABR baseline (Pensieve, Comyco, or MERINA), not only EWMA/BOLA/RobustMPC.** A learned-ABR paper that benchmarks only against classical heuristics is the single most common Scopus reviewer complaint here; it makes the "learned beats classical" headline look like a strawman given Pensieve (2017). Add that + the missing citations and it is plausibly acceptable at Q3/Q4.

**(ii-b) Scopus Q1/Q2 (SIGCOMM / NSDI / ACM MM / INFOCOM / IEEE-ACM ToN):**
**Reject-on-novelty as-is; would need Z.** The space is occupied by Pensieve, Fugu/Puffer, Comyco, Oboe, MERINA, Genet, CausalSim. The only Q1-plausible seed is the certify-then-replay idea, and it is under-developed (single testbed, two scenarios, emulated single machine — whereas Puffer set the bar at real-world deployment). **Z = either (1) develop the certify-then-replay realizability method into a standalone, multi-testbed, deployment-grounded methodology contribution positioned explicitly against CausalSim; or (2) a genuinely new controller mechanism with learned baselines and real-world traffic.** Not reachable by editing; it is a scope/novelty gap.

**Companion (P2) note:** P2 is *more* novel than P1 (the replay check + the acceptance-gated negative result). It is the better Scopus bet *if* it (a) cites Comyco/CausalSim/MERINA/Genet, (b) drops "establishes a generalization ceiling" to "naïve coverage-retraining did not transfer under our gate," and (c) stops leaning on P1 as a prerequisite. As a standalone methods-and-negative-results paper it could target a Q3/Q4 or a good workshop.

---

## Severity-ranked findings

1. **[BLOCKER for any ABR-expert venue] False/overclaimed novelty sentence.** "None … carries an explicit calibrated per-rung stall-risk estimate, and none consumes a cross-layer congestion precursor" is contradicted by **Fugu** (probabilistic TTP = stall-risk estimator, cited as [7]) and **piStream/CQIC** (cross-layer ABR, uncited). Fix wording + add citations. Cheap to fix; fatal if left.
2. **[MAJOR] No learned-ABR baseline.** The learned policy is compared only to EWMA/BOLA/RobustMPC. For Scopus this reads as a strawman; add Pensieve/Comyco/MERINA as a baseline.
3. **[MAJOR, companion] DP-optimum framing ignores its own lineage.** Offline-optimal DP as a ceiling is textbook (Yin, BOLA "84–95% of offline optimal", Comyco's instant solver); the section must cite these and CausalSim or it looks unaware of the field. The salvageable novelty (replay realizability) survives once positioned correctly.
4. **[MAJOR, companion] "Generalization ceiling" overclaim.** MERINA/Genet exist to move that ceiling and were not tested; downgrade the claim.
5. **[MINOR] Contributions (i)/(iv) of P1 are not contributions** (background + standard results presentation); a reviewer will strike them, weakening the apparent novelty count from 4 to ~2.
6. **[MINOR] Safety-layer framing** should acknowledge shielding/action-masking prior art to avoid a "this is just a shield" swipe.

## Final verdict

**Is the novelty legitimately publishable, and where?**
Yes — as a **solid incremental contribution**. It is **fine for Category-Б (Herald KhNU)** once the two overclaims are softened and piStream/CQIC/Comyco are added; the evaluation discipline is genuinely above average and the honesty (disclosed losses, metric dependence, denominator caveats) is a real asset. It is **thin for Scopus Q3/Q4** without a learned-ABR baseline, and **not competitive at Scopus Q1/Q2** on novelty. The honest characterization the task asked for is exactly right: **"solid incremental engineering with unusually honest evaluation — fine for Category-Б, thin for top Scopus."** The one idea with headroom to grow into something more is the companion's **certify-then-replay realizability check**, and it is currently too narrow and too lightly cited to carry a top-tier paper.

---

## Sources

- Mao, Netravali, Alizadeh. *Neural Adaptive Video Streaming with Pensieve.* ACM SIGCOMM 2017.
- Yin, Jindal, Sekar, Sinopoli. *A Control-Theoretic Approach for Dynamic Adaptive Video Streaming over HTTP (MPC/RobustMPC).* ACM SIGCOMM 2015.
- Spiteri, Urgaonkar, Sitaraman. *BOLA: Near-Optimal Bitrate Adaptation.* IEEE INFOCOM 2016. (https://arxiv.org/pdf/1601.06748 — "within 84–95% of offline optimal")
- Huang, Johari, McKeown, Trunnell, Watson. *A Buffer-Based Approach (BBA).* ACM SIGCOMM 2014.
- Akhtar et al. *Oboe: Auto-tuning Video ABR Algorithms to Network Conditions.* ACM SIGCOMM 2018.
- Yan et al. *Learning in situ: a randomized experiment in video streaming (Fugu/Puffer).* USENIX NSDI 2020. (https://puffer.stanford.edu/static/puffer/documents/puffer-paper.pdf — probabilistic TTP; BBA vs MPC-HM finding)
- Huang et al. *Comyco: Quality-Aware Adaptive Video Streaming via Imitation Learning.* ACM MM 2019. (https://arxiv.org/pdf/1908.02270 — offline instant-solver teacher)
- Xie, Zhang. *piStream: Physical Layer Informed Adaptive Video Streaming over LTE.* ACM MobiCom 2015. (https://xyzhang.ucsd.edu/papers/XXie_MobiCom15_piStream.pdf)
- Lu et al. *CQIC: Revisiting Cross-Layer Congestion Control for Cellular Networks.* ACM HotMobile 2015.
- Nica et al. *abrcc — cross-layer ABR on QUIC + DASH.js.* (https://github.com/danalex97/abrcc)
- Alomar et al. *CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation.* USENIX NSDI 2023 (Best Paper). (https://www.usenix.org/system/files/nsdi23-alomar.pdf)
- Kan et al. *Improving Generalization for Neural Adaptive Video Streaming via Meta Reinforcement Learning (MERINA).* ACM MM 2022. (https://dl.acm.org/doi/10.1145/3503161.3548331); MERINA+ (https://discovery.ucl.ac.uk/id/eprint/10212381/)
- Xia et al. *Genet: Automatic Curriculum Generation for Learning Adaptation in Networking.* ACM SIGCOMM 2022.
- Sun et al. *CS2P: Data-Driven Throughput Prediction.* ACM SIGCOMM 2016.
- Safe-RL / shielding & runtime protection for RL network controllers: *Safe RL via Shielding* (https://arxiv.org/html/2405.18180v3); *Worst-Case Discovery and Runtime Protection for RL-Based Network Controllers* (https://arxiv.org/pdf/2605.04373).
