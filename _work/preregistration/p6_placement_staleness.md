# Pre-registration: P6 decision-loop placement, certificate validity vs decision staleness

Date 2026-07-23. OPUS_MAX_PLAN item P6 (systems-2). Written and saved BEFORE any sweep is run.
This is the single most title-relevant experiment for the registered dissertation topic
(«Моделі та методи розгортання інформаційних сервісів в хмарних середовищах»), Chapter I
deployment-architecture task made experimental.

## Research question

Where must the FC-ABR certificate physically live? The certificate (buffer-reachability
stall-freedom lemma fed by the precursor CQR-LCB) is computed on the buffer/telemetry state
sampled at a decision epoch and confines quality to a certified-never-stall set. If inference is
placed away from the client (edge PoP, cloud origin), the decision is computed on state that is
L milliseconds old and the chosen action reaches the player L ms late. We measure whether, and
at what staleness threshold X, this placement latency invalidates the stall-freedom certificate.

## Staleness grid (LOCKED, no post-hoc points inside the primary claim)

Primary grid L (one-way decision staleness, milliseconds):

    L = 0        client-side inference (no staleness, reference)
    L = 10       edge PoP (near)
    L = 25       edge PoP (mid)
    L = 50       edge PoP (far)
    L = 100      cloud origin (near / same-region)
    L = 200      cloud origin (mid / cross-region)
    L = 300      cloud origin (far / inter-continental)

Pre-declared EXTENDED range, run ONLY to locate the threshold X if the primary grid is flat or
still rising at 300 ms (declared now, before any run, so it is not post-hoc selection):

    L_ext = 500, 750, 1000, 1500, 2000 ms

The extended range never changes the primary claim; it only reports where the knee sits if it
lies beyond the cloud-origin range. All points that are run are published.

## Staleness injection model (faithful to "compute on state L old, apply action late")

At each per-chunk decision epoch the policy evaluates the LCB + certificate on the buffer b0 and
telemetry history AS OBSERVED at the epoch, and picks a rung. The resulting request reaches the
player L seconds late: the trace read head advances by L, delay accrues L, and the buffer is
charged L of drain BEFORE the RTT + download of the chosen chunk. The certificate is computed with
NO knowledge of L (placement latency is exogenous transport/serving latency the controller does
not model; it is distinct from the network RTT already carried in the trace and already bounded by
rtt_ub). This is the chunk-granularity realization of "decision computed on state L old, action
applied late": the controller commits to a rung under a buffer that is L ms staler than the buffer
the download actually starts against, so the certified worst-case trajectory no longer lower-bounds
the true one by exactly the unbudgeted staleness term (up to H*L over the horizon).

## Feasibility check reported (judge-flagged bottleneck)

The sim tick granularity is reported in the deliverable. Trace channel resolution is 1 s samples;
the decision cadence is per chunk (segment 4.004 s). Both far exceed the edge range (10-50 ms).
Consequence, pre-committed: the DECISION-STATE-staleness component (which chunk-epoch state the
policy reads) is null below the ~4 s chunk interval, because the policy receives a fresh observation
only once per chunk; it is UNREPRESENTABLE in this sim and is deferred to the Phase-2 browser shim.
The ACTION-APPLICATION-latency component (the L-second pre-download wait and its buffer drain) IS
representable in the continuous float buffer/delay arithmetic at any L, and is what this sim
measures. If the tick check confirms this, the sim claim is RESTRICTED to the action-latency channel
and the fine-grained state-staleness points are explicitly deferred to the browser shim. Wording
throughout: "first placement-VALIDITY characterization", never "first placement study".

## Metrics (declared, all reported at every L, no metric selection after seeing results)

1. Certificate-violation rate = fraction of mid-play chunks that stalled (rebuf > 1e-3 s). Because
   FC-ABR only ever selects rungs inside the certified-safe set (downward-closed set, chosen <= top),
   every mid-play stall is a certificate violation. PRIMARY metric.
2. Stall seconds: total rebuffering seconds per session (and mid-play-only rebuffering).
3. QoE: linear QoE per chunk (Pensieve eq.5, sim default mu=4.3; the mu-independent primary signal
   is the violation-rate curve).

## Certificate configuration (declared)

Primary object = the GUARANTEE operating point (delta=0.20, H=5, max_up=3): the multi-step
stall-freedom certificate with ~0 mid-play violations at L=0. Its violation onset under staleness is
the whole question. Secondary = HEADLINE (delta=0.30, H=1, max_up=7) reported alongside.
Both the precursor-LCB and the throughput-only-LCB certificates are swept.

## Seed discipline

Sim held-out = seed 999 (in TRAIN_SEEDS but the LCB was fit on {7,42,123} and CQR-calibrated on
{123} only, so 999 is unseen by the LCB; this is the exact sim held-out used by the frozen FC-ABR
headline poc2). The evaluation seeds {8,29,47,61} are hard-blocked by the loader's leakage guard and
have no traces under traces_train, so they are not loadable in this chunk harness; seed 999 is the
correct and only available sim held-out. Unseen offsets [17,41,73,101], n=40 episodes per L per
config. Browser confirmation on reserved {13,37,71,91} is the deferred Phase-2 item, not run here.

## GATE (pre-declared, cannot soften after data)

- PASS (positive result): a MONOTONE non-decreasing certificate-violation-rate curve in L with an
  identifiable staleness threshold X (the smallest L at which mid-play violation rate first exceeds
  the certificate's target budget delta, or, if it stays under delta, first departs materially from
  its L=0 value by >= 1 percentage point and keeps rising). Deployment rule reported:
  "LCB staleness beyond X ms invalidates the stall-freedom certificate, therefore inference must be
  client/edge-placed."
- FLAT (pre-committed EQUALLY REPORTABLE NEGATIVE): if the violation-rate and stall curves are flat
  across the entire primary grid (and the extended range), report the negative
  "the certificate tolerates decision staleness up to <max L tested> ms, so cloud-side placement is
  validity-preserving" as an architecture result of equal standing. A flat curve is NOT a failure.

## KILL

- The browser shim is out of scope for this sim item; if in Phase 2 the shim cannot be made
  faithfully additive in the event-driven loop (staleness injection changing more than timing),
  downgrade to sim-only with the limitation stated (per plan). Nothing about the sim result is
  gated on the browser arm.

## Honesty guardrails

- Full table published at every L for both LCB tiers, both certificate configs, no exclusions.
- No grid point is added to the PRIMARY claim after seeing results; the extended range is declared
  here, before the run, purely to locate X if it exceeds the cloud range.
- The threshold X, once read off, is reported with its definition; the curve is published whether it
  is monotone, flat, or non-monotone (a non-monotone curve is reported as-is with discussion).
