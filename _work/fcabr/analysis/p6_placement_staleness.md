# P6. Decision-loop placement: certificate validity vs decision staleness (sim)

OPUS_MAX_PLAN item P6 (systems-2), sim part. First placement-VALIDITY characterization
of the FC-ABR stall-freedom certificate. Registered dissertation task 1
(deployment architectures) made experimental.

Pre-registration (LOCKED before any run): `_work/preregistration/p6_placement_staleness.md`.
Script: `_work/fcabr/analysis/p6_placement_staleness.py`.
Raw results: `_work/fcabr/analysis/p6_placement_staleness_results.json` (primary grid),
`_work/fcabr/analysis/p6_placement_staleness_results_extended.json` (primary + pre-declared extended).
Sim held-out: seed 999, unseen offsets [17,41,73,101], n=40 episodes per L per config
(1160 mid-play chunks per point). Metric mu = 4.3 (sim default) for QoE; the primary
signal, certificate-violation rate, is mu-independent.

## 1. Tick-granularity finding (judge-flagged feasibility bottleneck)

Measured directly from the trace files and the simulator: the channel trace resolution is
**1000 ms per sample** (the `t` field increments by 1 s), and the decision cadence is
**per chunk = 4004 ms** (segment duration 4.004 s, 30 chunks per session). Both far exceed the
edge range (10-50 ms) the placement question asks about.

Consequence, exactly as pre-committed:

- The **decision-STATE-staleness** component (which chunk-epoch state the policy reads) is
  **null below the ~4 s chunk interval**: the policy receives a fresh observation only once per
  chunk, so a stale copy of that state at any L <= 300 ms (indeed up to ~4000 ms) is the same
  observation. This component is **unrepresentable in the chunk sim** and is deferred to the
  Phase-2 browser shim (fine-grained event-driven loop).
- The **action-APPLICATION-latency** component (the L-second pre-download wait, its buffer drain,
  and the trace advance) **is representable in continuous float arithmetic at any L** and is what
  this sim measures. The sim claim is restricted to this channel accordingly.

The staleness injection is a faithful additive extension: `StaleEnv(stale_s=0)` reproduces the
frozen `PrecursorEnv` byte-for-byte (max |diff| = 0.00e+00 on rebuffer + QoE across all 40
episodes, all four config x tier cells). At L > 0 the only change is the prepended L-second wait.

## 2. Staleness curves

Primary object = **GUARANTEE** certificate (delta=0.20, H=5, max_up=3): the multi-step
buffer-reachability stall-freedom certificate with 0 mid-play violations at L=0. Secondary =
HEADLINE (delta=0.30, H=1, max_up=7), the weak single-step aggressive operating point.
Both LCB tiers swept (precursor = cross-layer telemetry; thr = throughput-only).
"violR" = certificate-violation rate (fraction of mid-play chunks that stalled; every FC-ABR
stall is a certificate violation because chosen rung is always inside the certified-safe set).
"rebuf_s" = total stall seconds/session (includes cold-start); "midRbf" = mid-play stall seconds
(the certificate's actual claim). "trViol" = number of the 10 traces with any mid-play violation.

### 2a. GUARANTEE precursor (PRIMARY object, multi-step certificate)

| L (ms) | placement            | violR   | viol | rebuf_s | midRbf  | QoE   | Mb/s | trViol |
|-------:|----------------------|--------:|-----:|--------:|--------:|------:|-----:|-------:|
| 0      | client               | 0.0000  | 0    | 0.624   | 0.000   | 4.110 | 4.91 | 0      |
| 10     | edge PoP near        | 0.0000  | 0    | 0.634   | 0.000   | 4.132 | 4.92 | 0      |
| 25     | edge PoP mid         | 0.0000  | 0    | 0.649   | 0.000   | 4.116 | 4.92 | 0      |
| 50     | edge PoP far         | 0.0000  | 0    | 0.674   | 0.000   | 4.120 | 4.92 | 0      |
| 100    | cloud same-region    | 0.0000  | 0    | 0.724   | 0.000   | 4.052 | 4.89 | 0      |
| 200    | cloud cross-region   | 0.0000  | 0    | 0.823   | 0.000   | 3.897 | 4.86 | 0      |
| 300    | cloud far            | 0.0000  | 0    | 0.921   | 0.000   | 3.787 | 4.81 | 0      |
| 500    | (extended)           | 0.0138  | 16   | 1.252   | 5.014   | 3.582 | 4.76 | 1      |
| 750    | (extended)           | 0.0448  | 52   | 2.063   | 27.192  | 3.218 | 4.58 | 2      |
| 1000   | (extended)           | 0.0681  | 79   | 3.124   | 59.499  | 2.914 | 4.40 | 5      |
| 1500   | (extended)           | 0.1603  | 186  | 5.526   | 135.042 | 2.460 | 4.07 | 8      |
| 2000   | (extended)           | 0.2500  | 290  | 10.041  | 295.648 | 1.625 | 3.85 | 10     |

monotone = True. Zero-violation plateau across the whole primary grid (0-300 ms). First mid-play
certificate violation at **500 ms**; violation rate stays under the certificate's own budget
delta=0.20 until **2000 ms**.

### 2b. GUARANTEE throughput-only (multi-step certificate, Pensieve information tier)

| L (ms) | violR  | viol | rebuf_s | midRbf  | QoE   | Mb/s | trViol |
|-------:|-------:|-----:|--------:|--------:|------:|-----:|-------:|
| 0      | 0.0009 | 1    | 0.629   | 0.182   | 3.569 | 4.44 | 1      |
| 10     | 0.0009 | 1    | 0.640   | 0.236   | 3.596 | 4.46 | 1      |
| 25     | 0.0009 | 1    | 0.657   | 0.305   | 3.567 | 4.47 | 1      |
| 50     | 0.0009 | 1    | 0.682   | 0.311   | 3.592 | 4.46 | 1      |
| 100    | 0.0009 | 1    | 0.732   | 0.321   | 3.563 | 4.46 | 1      |
| 200    | 0.0009 | 1    | 0.831   | 0.308   | 3.532 | 4.45 | 1      |
| 300    | 0.0009 | 1    | 0.929   | 0.337   | 3.474 | 4.41 | 1      |
| 500    | 0.0138 | 16   | 1.252   | 5.014   | 3.293 | 4.32 | 1      |
| 750    | 0.0500 | 58   | 2.162   | 31.160  | 3.056 | 4.23 | 2      |
| 1000   | 0.0664 | 77   | 3.120   | 59.366  | 2.813 | 4.13 | 4      |
| 1500   | 0.1440 | 167  | 5.478   | 133.151 | 2.304 | 3.96 | 8      |
| 2000   | 0.2181 | 253  | 9.835   | 287.422 | 1.425 | 3.75 | 10     |

monotone = True. Flat violation rate (one residual pre-existing violation) across the entire
primary grid; knee at 500 ms; budget breach at 2000 ms. Same placement verdict as the precursor
tier: the multi-step certificate is staleness-robust through the cloud-origin range.

### 2c. HEADLINE precursor (secondary, weak single-step certificate H=1, max_up=7)

| L (ms) | violR  | viol | rebuf_s | midRbf  | QoE   | Mb/s | trViol |
|-------:|-------:|-----:|--------:|--------:|------:|-----:|-------:|
| 0      | 0.0078 | 9    | 0.791   | 6.678   | 4.849 | 6.12 | 6      |
| 10     | 0.0095 | 11   | 1.031   | 15.872  | 4.779 | 6.10 | 6      |
| 25     | 0.0060 | 7    | 0.829   | 7.209   | 4.792 | 6.08 | 6      |
| 50     | 0.0043 | 5    | 0.756   | 3.268   | 4.801 | 6.08 | 4      |
| 100    | 0.0078 | 9    | 0.845   | 4.842   | 4.697 | 6.04 | 4      |
| 200    | 0.0112 | 13   | 1.063   | 9.583   | 4.505 | 5.96 | 8      |
| 300    | 0.0310 | 36   | 1.139   | 8.750   | 4.323 | 5.85 | 9      |
| 500    | 0.1069 | 124  | 2.026   | 35.982  | 3.920 | 5.65 | 10     |
| 750    | 0.1534 | 178  | 3.374   | 79.639  | 3.392 | 5.41 | 10     |
| 1000   | 0.1698 | 197  | 4.906   | 130.781 | 2.981 | 5.18 | 10     |
| 1500   | 0.3207 | 372  | 8.611   | 258.449 | 2.230 | 4.64 | 10     |
| 2000   | 0.4026 | 467  | 14.623  | 478.941 | 1.216 | 4.28 | 10     |

monotone = False (small-count noise below 100 ms: 5-11 violations out of 1160). The single-step
H=1 certificate has almost no worst-case slack, so it starts leaking earlier and noisier: a clear
departure by 300 ms, heavy violation by 500 ms. (thr tier 2d is qualitatively identical:
0.0095 at L=0 rising to 0.348 at 2000 ms, monotone above 100 ms.)

Full four-cell JSON incl. HEADLINE_thr is in the results files; every point published, no exclusions.

## 3. Gate verdict (against the pre-registered gate)

The pre-registered gate offered two pre-committed outcomes. The result lands on a clean
combination of both, which the pre-registration anticipated (flat within the primary grid, with the
extended range locating X):

- Within the **LOCKED primary grid (0-300 ms)** the primary multi-step certificate
  (GUARANTEE, both tiers) is **FLAT**: certificate-violation rate is invariant (0.0000 precursor,
  0.0009 thr) from client through edge PoP to far cloud-origin. This is the pre-committed
  **reportable negative for the primary range**: cloud-side placement within ~300 ms of decision
  staleness is **validity-preserving** for the stall-freedom certificate.
- The pre-declared **extended range** then yields the pre-committed **positive**: a **MONOTONE**
  violation-rate curve with an **identifiable threshold X**. For the primary object
  (GUARANTEE_precursor): the last zero-violation point is **300 ms**, the first mid-play violation
  appears at **X_knee = 500 ms**, and the certificate first breaches its own SLO budget delta=0.20
  at **X_budget = 2000 ms**. The curve is monotone non-decreasing throughout.

Both LCB tiers agree on the multi-step certificate. The weak single-step HEADLINE certificate
degrades earlier (departure by 300 ms), which is expected and is itself an architecture finding:
horizon depth H buys staleness tolerance (a deeper worst-case reachability recursion leaves more
slack for placement latency to consume before the buffer floor is touched).

## 4. Deployment rule (the P6 deliverable)

> The FC-ABR multi-step buffer-reachability stall-freedom certificate (H=5) tolerates decision
> staleness up to **300 ms** with **zero** certificate violations, covering client-side, edge-PoP,
> and same/cross-region cloud-origin placement. The certificate begins to be violated only beyond
> **~500 ms** of one-way decision staleness and stays within its own stall-risk budget delta=0.20
> until **~2000 ms**. **Therefore inference may be placed at the client, at an edge PoP, or at a
> cloud origin within ~300 ms of the client without invalidating the stall-freedom guarantee;
> only far / inter-continental placement beyond ~500 ms of one-way decision staleness erodes it.**
>
> *Scope of this rule (do not lift the box without it):* it is measured on the action-APPLICATION-latency
> channel only (the late-applied decision draining the buffer). The decision-STATE-staleness channel (the
> policy reading an older epoch-state) is unrepresentable below the ~4 s chunk cadence in this chunk sim
> and is deferred to the Phase-2 browser shim (see Section 1 and Section 5). The 0 to 300 ms flat plateau
> is therefore partly guaranteed by construction (a 300 ms buffer drain is far smaller than the H=5
> reachability slack), so the rule is a validity floor, not a claim that state-staleness is harmless.

This is a placement-VALIDITY rule, not a placement-performance rule, and the distinction is the
finding's substance. Certificate VALIDITY (violation rate) is preserved flat to 300 ms, but
certificate COST is not free: even inside the validity-preserving range, mean QoE degrades
monotonically (precursor GUARANTEE 4.11 -> 3.79 from L=0 to 300 ms) and total session stall seconds
rise (0.62 -> 0.92 s), driven entirely by **cold-start** latency (the empty-buffer first chunk
absorbs the L-second wait; mid-play stall stays 0). So cloud placement keeps the guarantee but adds
a startup-latency and slight quality tax that grows with distance, whereas client/edge placement
pays neither. The operator reading: place the certificate at client or edge for cost-optimality;
cloud-origin placement up to ~300 ms is safe (guarantee intact) at a bounded, measured startup tax.

## 5. Honesty notes and scope

- Seed discipline: sim held-out seed 999 (LCB fit on {7,42,123}, CQR-calibrated on {123}; 999
  unseen by the LCB, the exact sim held-out of the frozen FC-ABR headline). The evaluation seeds
  {8,29,47,61} are hard-blocked by the loader leakage guard and absent from `traces_train`, so
  seed 999 is the correct and only loadable sim held-out for this chunk harness; the reserved
  browser seeds {13,37,71,91} are the deferred Phase-2 confirmation, not run here.
- The fine-grained edge-range points (10-50 ms) are represented only through the action-latency
  channel; the state-staleness channel at that granularity is deferred to the Phase-2 browser shim
  (per the tick-granularity finding, section 1). The sim claim is stated accordingly.
- Wording throughout is "first placement-VALIDITY characterization", never "first placement study".
- Every grid point run is published; no point was added to the primary claim after seeing results;
  the extended range was declared in the pre-registration before the run purely to locate X.
