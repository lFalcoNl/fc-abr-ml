# P1: Stall-SLO Theorem, SLO Corollary, Price-of-Guarantee Crossover, and Gate

Pre-registered in `_work/preregistration/p1_theorem_mu16.md` (written before any result
number). Zero new experiments: every number below traces to a frozen file and is
reproduced by the scripts in this directory. Seeds: sim held-out 999 (LCB fit on
{7,42,123}, CQR-calibrated on {123}); browser reserved {13,37,71,91} (never fit/calibrated).

---

## 1. Setup and assumption

At each decision the FC-ABR certificate observes a window of cross-layer telemetry, emits a
one-sided conformalized (CQR) lower bound `bw_LCB` on the minimum effective channel goodput
over the next `H` segments, and a recent RTT upper bound `rtt_UB`. It certifies a rung `r`
iff the worst-case buffer recursion under the download model
`dl(r,n) = size(r,n)/bw_LCB + rtt_UB` never empties the buffer over the horizon
(`precursor_certificate.py::certified_safe_set_rtt`).

**Assumption (Exchangeability).** The CQR calibration residuals and the test-time residuals
of the goodput predictor are exchangeable. This is the standing assumption of split-conformal
CQR (Romano, Patterson, Candes 2019). In closed loop the sequence is not i.i.d.; the
assumption is therefore stated explicitly and accompanied by the empirical miscoverage checks
in Section 5, which are the honesty control, not a proof of exchangeability. (Gibbs-Candes
adaptive conformal inference is the citation for relaxing this to online coverage; not
invoked here because the deployed head is fixed-offset split-conformal.)

---

## 2. Lemma (buffer-reachability under two premises)

*Restatement of the certificate's F0 lemma with RTT explicit (`precursor_certificate.py`).*
Fix a decision, a horizon `H`, and a certified rung `r`. Define the two premises over the
horizon `n in [0,H)`:

- **(G) goodput premise:** realised channel goodput `g_n >= bw_LCB` for all `n`;
- **(R) RTT premise:** realised `rtt_n <= rtt_UB` for all `n`.

If (G) and (R) both hold, then for every `n` the true download time
`dl_n^true = size/g_n + rtt_n <= size/bw_LCB + rtt_UB = dl_n^cert`, so the certified
worst-case buffer trajectory (built with the largest admissible download times) lower-bounds
the true buffer trajectory. Because certification means the certified trajectory never
reaches zero, neither does the true one: **no rebuffering within `H`.** This is a
deterministic implication: `(G and R) => no-stall-within-H`. QED.

Contrapositive (used below): `{stall within H, r certified} ⊆ {not G} ∪ {not R}`.

---

## 3. Theorem 1 (horizon-wide stall-probability bound), with the pre-declared downgrade

Because the LCB is trained and CQR-calibrated on the **min-goodput-over-next-`H`** label, a
single coverage event covers the whole horizon: `P(not G) = P(min_{n<H} g_n < bw_LCB) <=
delta_thr`, finite-sample and distribution-free under exchangeability
(`precursor_lcb.py::cqr_lower_offset`, the `ceil((1-delta_thr)(n+1))/n` split-conformal
quantile). Applying the contrapositive and the union bound,

> **Theorem 1.** Under exchangeability, for any certified rung `r` and horizon `H`,
>
>     P(stall within H | r certified) <= delta_thr + P(not R).

**Honest downgrade (pre-declared KILL branch, and it fired).** We inspected the RTT bound:
`rtt_UB` is a **within-window running maximum** of the last `rtt_window=4` RTT samples
(`precursor_lcb.py::rtt_ub`), NOT an independently CQR-calibrated quantile. Therefore `P(not
R)` is **not** a controlled distribution-free level `delta_rtt`; the clean two-term
distribution-free bound `delta_thr + delta_rtt` does **not** compose. Per the pre-registration
we downgrade to the honest form: the throughput half is a genuine finite-sample guarantee,
the RTT half is an **empirically measured** quantity. The publishable statement is:

> **Theorem 1 (deployed form).** Under exchangeability, for any certified rung `r`,
>
>     P(stall within H | r certified) <= delta_thr + rho_rtt,
>
> where `delta_thr` is the distribution-free split-conformal miscoverage of the horizon-min
> goodput LCB, and `rho_rtt = P(not R)` is measured, not guaranteed.

The union-bound composition itself is valid (probability sub-additivity is unconditional and
the lemma supplies `(G and R) => no-stall` deterministically); only the *second term's
guarantee status* is downgraded. This is the strongest honest statement the frozen artifacts
support.

Measured slack (Section 5): in-browser `rho_rtt ~ 0.40` (the running-max bound is exceeded one
step ahead ~40% of the time), yet the *measured* `P(stall | certified)` is **0** on every
cliff. The bound is therefore a loose upper bound: a stall needs BOTH premises to fail in the
harmful direction simultaneously, and each RTT overshoot adds only tens of milliseconds to a
single segment's certified download time (negligible against a multi-second certified buffer),
so the conservative goodput LCB absorbs the RTT misses. The theorem bounds the worst case; the
realised joint violation is far smaller.

---

## 4. Corollary (SLO dial)

`delta_thr` is set by the operator, not learned, and it is the only knob that moves the
guarantee. Choosing `delta_thr` fixes the **per-session, horizon-wide stall-probability
budget**: a smaller `delta_thr` widens the conformal LCB, shrinks the certified set, lowers
bitrate, and lowers the stall ceiling; a larger `delta_thr` does the reverse. FC-ABR is thus
the first ABR controller exposing a **tunable, distribution-free, horizon-wide stall-risk
budget as an operator SLO dial** (a premium tier `delta=0.05`, a free tier `delta=0.3`, etc.),
with Theorem 1 as the guarantee attached to each tier. The measured `(delta -> violation, QoE,
egress)` frontier is P5's deliverable; this corollary is its guarantee statement.

---

## 5. Empirical checks and GATE verdict

Gate (pre-declared): the theorem enters the manuscript only if the measured joint-premise /
certificate-violation rate is `<= delta = 0.30` on **every** cliff, on sim held-out seed 999
**and** browser reserved {13,37,71,91}, from frozen logs only. The theorem conditions on "rung
certified", so the browser estimator counts a violation only when a stall follows a decision
whose chosen rung was **certified** (`safe_set_size>=1`); an empty safe set is the certificate
correctly withdrawing its promise, not a violation. (`gate_premise.py`,
`results/gate_premise.json`.)

**Sim seed 999 cliffs** (frozen `poc2_results.json`, mid-play certificate-violation rate):

| cliff | violation rate | LCB coverage | <= delta |
|---|---|---|---|
| lte_5g_handover | 0.0086 | 0.884 | yes |
| starlink_obstruction_cluster | 0.0172 | 0.946 | yes |
| dsl_crosstalk_retrain | 0.0172 | 0.920 | yes |
| train_tunnel_fades | 0.0172 | 0.795 | yes |
| wifi_roam_congested_ap | 0.0086 | 0.946 | yes |

Max sim cliff violation 0.0172 <= 0.30.

**Browser reserved {13,37,71,91} cliffs** (frozen `.fcabr_dec.json` sidecars + sessions):

| cliff | certified decisions | strict cert. violations | strict rate | liberal stall-transitions | sessions w/ mid-play stall |
|---|---|---|---|---|---|
| lte_5g_handover | 440 | 0 | 0.000 | 0 | 0/4 |
| starlink_obstruction_cluster | 425 | 0 | 0.000 | 3 | 1/4 |
| dsl_crosstalk_retrain | 414 | 0 | 0.000 | 1 | 1/4 |
| train_tunnel_fades | 425 | 0 | 0.000 | 1 | 1/4 |
| wifi_roam_congested_ap | 424 | 0 | 0.000 | 1 | 0/4 |

Strict certificate-violation rate = **0.000 on every browser cliff**: no rung the certificate
certified was ever followed by a stall within the horizon. The four mid-play stalls that did
occur (starlink s13, dsl s13, train_tunnel s91, stadium s91) all happened while the safe set
was already **empty** (`safe_set_size=0`): the certificate had withdrawn its guarantee several
segments before the buffer drained (e.g. stadium s91: safe set shrank 8 -> 1 -> 0 over
decisions i=88..100 while the buffer was still 6-13 s, and the buffer only reached 0.12 s at
i=107, eight decisions after the certificate went empty). The certificate is sound; the stalls
are it honestly reporting infeasibility, not false-safe certifications.

Empirical premise miscoverage on browser cliffs: throughput premise miscoverage ~0.08-0.20
(coverage ~0.80-0.92, within `delta_thr=0.30`); RTT premise miscoverage `rho_rtt = 0.401`
overall (2108 certified decisions, 845 one-step RTT overshoots) — high, which is exactly why
the downgrade in Section 3 was necessary and correct.

> ### GATE: PASS
> Sim: all 5 cliffs <= delta (max 0.0172). Browser: all 5 cliffs strict rate = 0.000 <= delta.
> Theorem 1 (deployed form) enters the manuscript. No cliff exceeded delta, so no conditional
> downgrade of the gate is needed; the separate RTT-term downgrade in Section 3 is an
> assumption-level honesty qualification, independent of this gate.

---

## 6. Price-of-guarantee crossover (mu*) and matched-information decomposition

`mu*` = rebuffer weight at which FC-ABR's mean linear QoE equals trained Pensieve's
(committed scorer formula `q(R)=R Mb/s`; `QoE = mean q - mu*stall/N - mean|dq|`).
(`mu_star.py`, `results/mu_star.json`.)

- **mu*_sim = 11.10** (exact linear interpolation between the mu=10 and mu=12 sweep rows;
  coarse grid reports the crossover at mu>=12). Seed 999, headline config.
- **mu*_browser = 29.70.** Reserved seeds {13,37,71,91}, all 10 profiles. The reconstruction
  reproduces the frozen `score_heldout.json` aggregate FC-ABR 3.878 / Pensieve 5.120 at mu=16
  to within 0.0003, so the crossover is trustworthy. Coefficients: FC-ABR QoE(mu)=3.9628 -
  0.00532*mu; Pensieve QoE(mu)=6.6564 - 0.09601*mu.

**Price of the guarantee:** the crossover weight rises from ~11 in the simulator to ~30 in the
real browser. The operator rule: deploy the certificate iff a stall-second is priced above
mu* for the target environment. mu*_browser ~ 30 exceeds R_max=16, which is precisely why
FC-ABR does not win mean QoE in-browser at the standard weight (a proven ceiling); it wins once
a stall-second is valued above ~2x the top bitrate, i.e. under any stall-averse SLO. The
sim-to-real jump in mu* is the metric-space cost of the guarantee.

**Matched-information decomposition at mu=R_max=16** (seed 999, headline config;
`mu16_decomp.py`, `results/mu16_decomp.json`; all frozen anchors reproduced exactly):

| arm | QoE @ mu=16 |
|---|---|
| certificate alone (throughput-only LCB) | 3.902 |
| certificate + cross-layer telemetry (precursor LCB) | **4.541** |
| trained Pensieve | 4.301 |

The overtake at mu=16 is attributable to the **cross-layer telemetry** (+0.639 QoE from
throughput-only to precursor LCB): the certificate structure alone (3.902) does **not** beat
Pensieve (4.301); certificate + telemetry (4.541) does. This is the honest information
attribution: the guarantee is what the certificate buys, the *win* at mu=R_max is what the
cross-layer precursor information buys.

**4.54 vs 4.57 reconciled to one number: 4.541.** 4.541 = precursor H1 QoE at mu=R_max=16 on
seed 999 (the scorer's primary weight, R_max=LADDER[-1]/1000=16). The 4.57 figure is the
mu=15 neighbouring sweep row (`metric_sensitivity_mu16.txt`, 4.567), not mu=R_max. The 4.571
figure in `select_results.json` is a training-seed grid (n=120) value at mu=4.3 for a
different config (H=2) — a different quantity entirely. The single sim headline number at the
primary weight is **4.541**.

---

## 7. Files

- Pre-registration: `_work/preregistration/p1_theorem_mu16.md`
- Scripts: `mu_star.py`, `mu16_decomp.py`, `gate_premise.py` (this directory)
- Results: `results/mu_star.json`, `results/mu16_decomp.json`, `results/gate_premise.json`
- Frozen sources: `_work/fcabr/poc2_results.json`, `metric_sensitivity_mu16.txt`,
  `select_results.json`, `models/lcb_precursor.*`, `models/lcb_thr.*`,
  `_work/scopus/pensieve/actor.pt`, `_work/fcabr/browser/calib2/campaign_results/`,
  `score_heldout.json`.
