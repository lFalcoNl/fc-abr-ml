# Audit round 3: is this the most advanced ML we can make?

Runs only after round 2 (W3), the data learning curve (W3) and the explorers X1-X3 have reported. Inputs: AUDIT_ML_DEEP.md, AUDIT_ML_DEEP_R2.md, W3 LEDGER + results (claude/r14-w3), X1/X2/X3 LEDGERs + results (claude/r14-x1..x3), DECISIONS.md.

Question: is the final pick the most advanced ML ABR this project can build under the fair rules, or is there a specific, untried, technically justified lever with a credible expected gain?

Checks (each with file:line or data evidence; 2 skeptics per major claim):
1. Completeness map. Every lever family, marked tested (cell, effect, CI), argued out (why), or untried:
   - forecaster: data volume (learning curve), inputs/features (incl. Fugu-input parity), ensembling, architecture/capacity, loss weighting, calibration, on-policy training;
   - decision: receding-horizon search, terminal value, imitation of the clairvoyant oracle, RL fine-tuning, risk structure (lam frontier);
   - player mechanics: abandonment, fastSwitch replacement chains, startup ramp, horizon binding.
2. Headroom. Re-run the oracle gap decomposition on the final pick: how much of the remaining VMAF-vs-Fugu and rebuffer-vs-BOLA gap is forecast information vs decision vs mechanics, and how much any untried lever could plausibly recover.
3. Literature check. Published ABR methods and techniques (e.g. Pensieve, Comyco, Fugu, Oboe, MERINA, Genet, CausalSim, and recent work): any technique applicable here, not yet tried, with evidence of gains on similar traces.
4. Validity. No leakage (training only on train6/burned data, cross-fitted), no protected data touched, fair comparator treatment, registered estimator used, selection-noise exposure from many screens on the same SEL windows.
5. Code quality. The fcabr package implements exactly the final pick (bit-identical sim, browser parity), is clean and documented.

Verdict (required): "most advanced we can make: YES" with the evidence, or "NO" with a ranked list of untried levers (expected gain, cost, probability). If NO, those levers run before any freeze. If YES, the loop stops and the project moves to the 12-test scoring, CONF and the freeze.
