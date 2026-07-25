# Certify-then-replay: the realizability-map methodology (P3)

For the DP companion paper (`_work/new_paper_draft.md`, Section 4) and T2 manuscript Section 4.4.
Written 2026-07-23. Pre-registration: `_work/preregistration/p3_realizability_map.md`.
Style: no em dash, no en dash.

This file is the methodological spine that unifies two previously separate measurements of
simulator generosity into a single instrument. It defines the realizability gap, states the
two-phase certify-then-replay protocol, positions the open-loop DP-replay collapse and the
closed-loop FC-ABR premium flip as two readings of the same instrument, and situates the work
against CausalSim and Into-the-Wild.

---

## 1. The realizability gap

For a scenario-seed state s, let a schedule be certified sim-optimal when an exact clairvoyant
dynamic program over the evaluation dynamics returns it with a two-sided numerical bracket that
pins its value to within a proof tolerance of the true continuous-buffer optimum. Define

  Delta(s) = V_sim(s) - V_browser(s)

where V_sim(s) is the certified sim-optimal linear QoE (mu = R_max = 16) and V_browser(s) is the
linear QoE of the identical rung schedule replayed decision-for-decision inside the real
browser / HLS.js testbed. Delta(s) is not a modelling residual and not a policy's regret: both
terms are evaluated for the SAME clairvoyant plan, so Delta(s) isolates exactly the value that
the simulator promises and real transport does not deliver. Delta(s) >= 0 whenever the simulator
is optimistic (the common case); a scenario with Delta(s) ~ 0 is one whose dynamics the simulator
reproduces faithfully, which is itself a reportable finding about which physics the sim gets right.

The bracket is the proof tolerance, not an error bar on Delta. V_sim(s) is certified as
dp_lower(s) <= V_sim(s), OPT(s) <= dp_upper(s); the reported bracket is dp_upper(s) - V_sim(s).
Grid refinement (h = 0.01 -> 0.005) is the pre-registered remedy when a pair exceeds the 0.01 QoE
target bracket; a residual that does not shrink under refinement is reported as an
objective-quantization floor, not a buffer-grid artifact (see the map for the three office_wifi_easy
pairs, whose 0.0167 residual is one smoothness-term step and is 0.11% of V_sim ~ 15.83).

## 2. Two-phase protocol: certify, then replay

Phase 1 (this deliverable, open-loop, CPU only). Compute the exact clairvoyant optimum for every
(scenario, seed) with a certified two-sided bracket, and emit the optimal rung schedule per pair.
Executed over all 10 held-out scenarios x seeds {8, 29, 47, 61} = 40 pairs at mu = 16, grid_h = 0.01,
with --stability brackets. Result: `dp_full_grid.json` + 40 trajectories under `dp_trajectories/`;
the V_sim map is `v_sim_map.md` / `v_sim_map.json`.

Phase 2 (deferred, closed-loop, browser). Replay each certified schedule tick-by-tick in the
unmodified testbed via `frontend/public/abr/dpReplay.js` reading `dp_schedules.json`, measure
V_browser(s), and publish the full 40-pair Delta map. The replay policy is clairvoyant by design,
is barred from every comparison roster / paper table / training set, and exists only to measure
what a provably optimal plan is worth once real fragment delivery, buffer dynamics and switch
latency are in the loop. Phase-2 integrity contract (pre-registered): schedule followed
decision-for-decision, manifest-diff verified, discarded sessions counted and reported; if
integrity fails > 20% of sessions the browser arm stops and the open-loop CPU map is published
with the failure analysis.

## 3. One instrument, two independent readings of simulator generosity

The certify-then-replay instrument already has two independent measurements in hand; P3 unifies
them and extends the first from 2 scenarios to all 40 pairs.

(i) Open-loop DP-replay collapse. Replaying the certified-OPTIMAL schedule measures the ceiling of
the deployed testbed directly, with no policy confound. The existing 2-scenario result (Section 4.5
of the draft) is the seed of this reading: home_evening certified 9.65 replays to 8.68 in-browser
(Delta ~ 0.97, still above the +25% bar, so the headroom is real), while fake_recovery certified
4.68 collapses to -0.38 with 37 to 53 s of rebuffering (Delta ~ 5.06, the sim optimum is fiction
under real transport). Phase 2 extends this from those 2 scenarios to the full 40-pair Delta map,
including the non-collapsing pairs, which are the finding about which dynamics the sim gets right.

(ii) Closed-loop FC-ABR premium flip. The same simulator generosity is visible without a
clairvoyant plan, through the deployed FC-ABR controller: its selected bitrate is 94% of trained
Pensieve in simulation but only 53% in the browser, and the mu = R_max QoE verdict between the two
flips sign across the sim-to-browser boundary. This is the closed-loop reading of the identical
underlying quantity: value the simulator credits that real transport withholds.

Framed together: (i) is the open-loop, policy-free upper-bound reading and (ii) is the closed-loop,
policy-in-the-loop reading of one instrument. A ceiling that (i) certifies as reachable licenses
controller work on that scenario; a ceiling that (i) shows unrealizable tells a controller author
to stop chasing a sim number, and (ii) quantifies how much of that generosity a real learned
controller actually inherits.

## 4. Positioning against prior art

CausalSim (NSDI 2023) de-biases the trace-driven simulator itself so that off-policy replay is
counterfactually valid: they REMOVE the bias from the inputs. We do the complementary thing: we
leave the testbed exactly as deployed and instead BOUND the sim-to-real gap with a certificate and
ATTRIBUTE it per scenario (physics vs simulator generosity), using the certified-optimal schedule
as a policy-free probe. Bounding-and-attributing and de-biasing are orthogonal: a CausalSim-corrected
simulator would be expected to shrink Delta(s), and the realizability map is exactly the measurement
that would show whether it did.

Into-the-Wild (ETH, 2025) makes the deployment gap the headline for learned networking controllers
and explicitly calls for root-cause attribution: they MEASURE that the gap exists. We ATTRIBUTE it,
mechanistically and per scenario, because the clairvoyant schedule removes the policy as a confound
(any residual gap is the environment, not the controller) and the certificate removes sub-optimality
as a confound (the plan is provably the best the sim admits). The realizability map is the
attribution artifact their measurement asks for, instantiated in ABR.

Certified sim-to-real control theory (stochastic simulation-gap function work, 2026; verify exact
titles and IDs before citing) has, on the two independent asset sweeps run for this project, no
networking / ABR instantiation. The novelty claim is the composition, not any single piece:
certified clairvoyant DP bound + real-client schedule replay + per-scenario physics-vs-generosity
attribution, presented as a reusable pre-publication check ("certify the ceiling before explaining
it, replay the optimum before promising it").

## 5. What Phase 2 consumes (handoff)

Schedules: `_work/feasibility/realizability_map/dp_schedules_full40.json` (40 pairs, staged this
phase; see the readiness note in the P3 summary). Format is the flat contract dpReplay.js already
reads: top-level keys `<profile>_seed<seed>` -> array of 120 rung values in kbps drawn from the
8-rung ladder [200,400,800,1500,3000,6000,10000,16000], plus a `_meta` block carrying per-pair
inSimLinearQoE_mu16, inSimStall_s, bracket, stability_delta and trace_hash. dpReplay.decide()
resolves (profile, seed) from window.__EXPERIMENT_CONFIG__ and maps the 1 s tick via
window.traceReplay.position(). Two of the 8 pairs overlapping the frozen 2-scenario
`frontend/public/abr/dp_schedules.json` (home_evening seeds 29 and 61) carry a marginally different
but equi-optimal-within-bracket schedule from the current DP run; Phase 2 must adopt the full-40
file deliberately and re-note the 2-scenario replay under the new schedule, not silently overwrite
the frozen file that backs the already-published 2-scenario result.
