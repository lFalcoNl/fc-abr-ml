# Claim to evidence matrix

Each row traces a published claim down to the code that implements it and the
file that evidences it. Verdict is this reviewer's, from the artefacts named,
not from any previous audit's status marks.

Legend: **SUPPORTED** the evidence establishes the claim; **PARTIAL** the
evidence establishes something weaker; **UNSUPPORTED** the code or data
contradicts the claim; **UNVERIFIABLE** no artefact in the repository can
establish it either way.

| # | Claim (paper) | Formula / section | Code | Config | Evidence file | Verdict |
|---|---|---|---|---|---|---|
| 1 | A certified rung cannot stall while the LCB and RTT premises hold | Lemma, Sec 3.2 | `policy/safety.py:certified_stall_s` | `tau_s=0`, `horizon=5` | self-consistent with `eval/simulator.py` | **PARTIAL**. Sound inside the simulator. Rung 0 is exempt from the test (H-01) and segment size is nominal CBR, not `size(r,n)` (H-02). |
| 2 | Miscoverage is a horizon-wide stall-probability budget | Theorem 1, Sec 3.5 | `training/dataset.py:_predictor_target` | `delta=0.2`, `H=5` | `calibration_v22.json` | **UNSUPPORTED**. The quantile head is trained on next-segment throughput, not the horizon minimum (B-01). The reported 0.836 is `lcb_raw_head_coverage`, a one-step quantity. |
| 3 | delta is an operator-facing SLO dial | Corollary, Sec 3.5 | `config.PolicyConfig.delta` | `delta=0.2` deployed | `robustness_delta.json` | **PARTIAL**. The dial exists and monotonically moves the certified set; what it budgets is per-segment, not horizon-wide, until claim 2 is repaired. |
| 4 | Significantly best against all six baselines, every adjusted p <= 0.0004 | Sec 4.1, Tables 2-3 | `eval/stats.py`, `eval/harness.py` | eval seeds {8,29,47,61,13,37,71,91} | `report_final_v22.json`, `sessions_v22.json` | **SUPPORTED at the session level**, reproduced here to 1e-6 including every p-value. **PARTIAL as a general claim**: at the scenario level RobustMPC is p=0.055, 6/10 (H-04). |
| 5 | Lowest total rebuffering in the roster | Sec 4.1, Table 2 | `eval/metrics.py` | mu=16 | `sessions_v22.json` | **SUPPORTED**. Recomputed from raw rebuffering series. |
| 6 | RobustMPC is the strongest classical comparator, optimising QoE under a discounted forecast | Sec 2.1, Tables 2-6 | `policy/classics.py:RobustMPCPolicy` | `discount=0.9` | same | **UNSUPPORTED**. Harmonic mean times 0.9, highest rung under budget. No horizon, no QoE objective, no buffer term (B-02). |
| 7 | Pensieve is a faithful re-implementation trained fairly in-substrate | Sec 3.9 | `policy/pensieve.py`, `training/pensieve_rl.py` | entropy 0.5, A2C | `report_final_v22.json` | **SUPPORTED in structure**: conv encoders, actor-critic, deterministic at eval, same traces and budget. Not independently re-trained by this audit. |
| 8 | BOLA is the canonical buffer-based Lyapunov controller | Sec 2.1 | `policy/classics.py:BOLAPolicy` | `V` from buffer target, `gamma=5` | same | **SUPPORTED**. Log utility, V/gamma, buffer-driven. |
| 9 | The Comyco-style gap measures the certificate's contribution | Sec 4.1 | `training/comyco_il.py` | same input architecture | `sessions_v22.json` | **PARTIAL**. The gap is real and reproduces (+6.801), but the two systems differ in more than the certificate (training target and selection discipline), so it bounds rather than isolates the contribution. |
| 10 | The ablation isolates the learned layer | Sec 4.4 | `fcabr_safe` roster entry | greedy over classical bound | `report_final_v22.json` | **SUPPORTED as stated** (+1.442, reproduced). Changes two things at once (selector and bound), which the paper does say. |
| 11 | Oracle regret 0.453; captured gap 60-98% | Sec 4.5, Table 6 | `eval/oracle.py` exists | - | `oracle_regret_v22.json` | **UNVERIFIABLE**. No script in the repository writes this file; its schema matches no pipeline output (H-06). |
| 12 | Conformal bound holds its coverage target (0.836 vs 0.80) | Sec 4.7, Fig 9 | none found | `delta=0.2` | `calibration_v22.json` | **UNVERIFIABLE**. No Brier/ECE/reliability code exists in `abr_v2` (H-06). The number is also a one-step coverage, not the quantity Theorem 1 needs. |
| 13 | The deployed rule is certificate plus actor with zero hand gates | Sec 3.11, Sec 4.7 | `policy/neural.py`, `fcabrV22Policy.js:156` | `stall_veto_threshold=0.95` deployed, `0.22` in the evidence folder | two disagreeing `contract.json` | **UNSUPPORTED as written**. 0.95 is near-off, not off, and the two contracts disagree (H-03). |
| 14 | Simulator per-chunk dynamics are byte-identical to the browser | Sec 3.7 | `_work/fcabr/browser_v22/xcheck_v22.py` | - | `xcheck_v22_report.json` | **PARTIAL**. Establishes Python/JS parity of the decision function on supplied cases. It does not establish that browser transport reproduces simulator timing; Sec 4.8 is the honest measurement of that gap. |
| 15 | Certified optima are transport-realizable on stable links and collapse with disruption | Sec 4.8, Table 7 | `_work/feasibility/realizability_map/build_delta_map.py` | - | `delta_map_full40.json` | **SUPPORTED**, with a producer script present. Two of 40 pairs fail before measurement and are disclosed. |
| 16 | No figure was AI-generated | Supervisor appendix, item 4 | `figures/generators/*.py` | - | regeneration | **SUPPORTED**. Ten of eleven figures regenerate byte-identically from committed generators; the remaining raw capture's visible interface strings all exist in `frontend/public`. |
| 17 | Evaluation covers 10 network scenarios | Sec 3.8 | `data/scenarios.py`, `data/traces.py` | - | - | **PARTIAL**. Ten parameter settings of a single AR(1)-plus-fade generator; no recorded trace is used anywhere in the evaluation path (M-01). |
| 18 | Cross-layer telemetry anticipates fades a throughput-only bound cannot | Sec 3.3 | `data/traces.py:70-88` | - | - | **PARTIAL**. True in this substrate, where every fade has a deterministic precursor and no precursor is ever false, and where RTT, jitter, loss and cross-traffic are all functions of queue delay (H-05, M-03). |
