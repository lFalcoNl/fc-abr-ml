# V12 PLAN: location-aware FC-ABR (strict, gated)

Written 3 October 2026 while v11 finishes. This is a PLAN, not the selection rule. The binding
rule is `V12_SELECTION_RULE.md`, committed before any v12 training (Gate G2).

No plan can guarantee a win. This one targets the one identified cause of the loss and stops
early, at fixed gates, if the data says the headroom is not there.

---------------------------------------------------------------------------------------------

## 0. Why v6 to v11 could not win, and why v12 can

* The loss on real traces is driven by fades from a healthy link. They are NOT predictable from
  throughput history: AUC 0.56 to 0.63, below throughput level alone (0.71 to 0.73).
  More data and more training cannot create information that is not in the inputs.
* Every real log carries GPS (Norway: `ts ms lat lon bytes dt`; Belgium: same layout), and the
  routes REPEAT: Norway bus 17 trips, metro 17, ferry 16, tram ljabru 15+8, train 5.
  Dead zones (tunnels, fjord crossings, cell edges) sit at the same places on every trip.
* A coverage map built from PAST trips gives causal foresight: "a dead zone is 300 m ahead".
  This is deployable (phones know location; the dataset authors proposed location-based
  bandwidth lookup themselves; citation to be verified on Crossref before use).

## 1. Definition of a win (unchanged, fixed now)

Significant (BH-FDR adjusted p < 0.05) advantage in mean corrected QoE (startup-priced, mu = 16)
over the BEST baseline on the frozen 43-window REAL held-out suite
(`evidence/data_v11/eval_manifest.json`). Target: +10% (6.91 if Pensieve stays at 6.278).
The best baseline is the maximum over ALL baselines, INCLUDING the location-aware ones below.
Synthetic substrate has no GPS: it is reported unchanged and NOT claimed as a v12 win.

## 2. Fairness: competitors get the same map

A win that comes only from extra information is not an ML win. So:

| baseline | v12 version |
|---|---|
| RobustMPC | **MPC-geo**: MPC whose throughput forecast is the map's lower quantile along the projected path |
| Pensieve | **Pensieve-geo**: retrained, same split, same map features in its state, canonical anneal, plateau gate (amendment 1 rules) |
| BOLA, EWMA, Comyco, fcabr_safe, Pensieve | kept as in v11 |

The ML must beat the best of all of them. Pensieve-geo is the true opponent.

## 3. Leakage controls (unit-tested)

1. The map is built ONLY from train + val recordings. A test asserts no eval recording
   (by name and bandwidth sha256 from `eval_manifest.json`) contributes a single point.
2. During training, each training recording's features come from a map built WITHOUT that
   recording (leave-one-recording-out), so the model never sees its own future.
3. Features are strictly causal: current position, speed and heading only; the projection
   forward uses the map, never the trace's own future.
4. Coverage is reported per eval window (fraction of route covered by the map). Windows with
   no map coverage are KEPT in the eval (feature = "unknown"), never dropped.

## 4. Gates and timeline (Intel 6-core estimates; M1 about 1.5x faster)

| gate | when | work | pass criterion | if FAIL |
|---|---|---|---|---|
| **G0** | tonight, about 2 h | v11 finishes, verdict read, evidence committed | v11 significant real win | continue to G1 (v11 result reported as is) |
| **G1** | +3 h | feasibility on train/val ONLY: fade AUC with map features vs level-only, leave-one-recording-out | healthy-fade AUC >= 0.80 AND >= level-only + 0.07, on >= 3 routes | **STOP v12.** Report v8/v10/v11 honestly; the "fades are not predictable, even with location" finding becomes part of the paper |
| **G2** | +1 h | write and COMMIT `V12_SELECTION_RULE.md` (features, seeds, rounds, selection rule, baselines, test) | committed before any training | no training starts |
| **G3** | +4 h | implement map builder, causal features, MPC-geo, Pensieve-geo state; unit tests incl. leakage tests; full test suite green | all tests pass; ONNX parity on new input | fix, do not proceed |
| **G4** | +6 h (parallel) | DAgger 3 seeds (7, 42, 123) from v11/v8 weights with map features; Pensieve-geo 3 seeds; Comyco-geo optional | all baselines plateau (gate in merge script) | extend the unplateaued baseline, never score early |
| **G5** | +1 h | validation selection by the committed rule; adoption requires val > max(v11, every baseline on val) + 0.01 | selection.json committed | held-out still scored once and reported |
| **G6** | +1 h | held-out scored ONCE: faithful + legacy metric, both substrates, stall reliability, per-window coverage | win definition, section 1 | report tie/loss honestly; v8 fallback stands |
| **G7** | day 2 | if WIN: update EN + UA papers, integrity audit, rerun browser campaign before any real-player claim | audit clean | claims limited to simulation |

Total to a verdict: about 16 to 18 h of wall clock, mostly unattended training.

## 5. Model design (what changes vs v11)

* Input: v11 features + map features for horizons 4, 8, 12, 20 s:
  map lower quantile (q10) and median of throughput at the projected position, distance to
  next known dead zone, map confidence (number of past trips, distance to nearest map point).
* Certificate: the conformal lower bound becomes min(conformal LB, map q10 where confidence is
  high). Conformal calibration is redone on val with the new predictor so coverage holds.
  This is where the stall cut should come from: bank buffer BEFORE known dead zones, climb
  freely where the map says the route is clear.
* Teacher: unchanged clairvoyant DP (startup-priced, H = 10). The student now has inputs that
  can actually explain the teacher's anticipatory moves.

## 6. What we will NOT do (any of these voids the result)

* Tune anything on held-out, look at held-out before G6, or score it twice.
* Drop or reweight eval windows, change the metric or mu, or switch the win definition.
* Stop a baseline mid-climb, or give the ML features the baselines are denied.
* Use eval recordings in the map. Use future samples of the same trace.
* Write or update papers before G6 says WIN.

## 7. Risks (stated up front)

* Route coverage of eval recordings may be thin (Norway train route: 5 trips; Belgium routes
  unknown until G1). Thin coverage means the map helps less exactly where it is needed.
* 2010 to 2011 Norway and 2016 Belgium networks: maps are recording-era-consistent, fine for
  the claim, but it is a dataset property, not a guarantee for today's networks.
* Pensieve-geo may use the map as well as our model does. Then it is an honest tie with a
  better-informed field, and that is what gets reported.
* 43 windows is a small sample; a real +5% may still not reach p < 0.05.
