# PREREG6 code review: why RC-ABR 5 trails the Fugu approximation on QoE, and what is fixed

Scope: the data pipeline (`puffer4.py`), the simulator's measurement path (`abr/eval/simulator.py`), the controller
(`abr/policy/rcabr.py`, `rcabr5.py`), its forecaster and training (`abr/training/capacity.py`, `rcabr_train.py`,
`abr/policy/lookahead.py`), and the comparator TTP-MPC (`abr/policy/ttp_mpc.py`). Locked PREREG5 files are not
edited. The fixes live in new modules: `abr/policy/rcabr6.py`, `abr/training/capacity6.py`, `pipeline/ml6.py`.

## The symptom (PREREG5 sealed test)

RC-ABR 5 streams 0.159 Mb/s less than TTP-MPC. That costs 0.159 QoE, and its smoother play (+0.084) and fewer
stalls (+0.012) recover only part of it: QoE -0.063 net. It stalls in half as many sessions, so it is too
conservative, not too weak.

## Findings

| # | where | finding | effect | fix in RC-ABR 6 |
|---|---|---|---|---|
| G1 | `lookahead.causal_features`, `rcabr.py` (`use_rtt=False`) | The forecaster sees only raw goodputs = size / (download time including the RTT). A small segment on a fast link measures far below the link rate (800 kbit, 10 Mb/s, 50 ms RTT: 6.2 Mb/s). Past segment sizes and the RTT are not inputs, so the net cannot tell a slow link from a small segment. TTP-MPC gets both (`history_features`: past sizes, transmission times, RTT, min RTT). | The forecast is noisier and wider at low and mid rungs, so plans are conservative, and the controller is slow to climb after a low-rung start or a fade. | `features6`: RTT-corrected transfer goodputs (size / max(dl - RTT, 0.5 dl), the same correction the trace builder applies), past sizes, RTT and min RTT. This is information parity with TTP-MPC, not new information. |
| G2 | `riskctl.TAUS` and `rcabr.scenario_weights` | The quantile grid stops at 0.9. With the midpoint rule, the 0.9 quantile carries all the probability above 0.85 (weight 0.15), so the expected QoE replaces the whole upper tail with the 0.9 value. | Expected capacity, and so expected QoE of high rungs, is biased low: a systematic pull toward lower bitrate. | `TAUS6` adds 0.95, 0.98 and 0.99. The top scenario now carries 1.5%. |
| G3 | `rcabr.py` | Four settings (online risk update, terminal value, stall-onset cost, clean-session cap) are inert in the frozen candidate (eta = 1e-9, zeros, inf) but still run on every decision. | Dead code and confusing documentation; no effect on results. | Removed. RC-ABR 6 has three settings: horizon, risk quantile, startup rule. |
| G4 | `ml5.py`, `rcabr5.py` docstrings | They describe exploratory loop-3 sweeps, not the confirmatory code. | Readability only. | Listed in `CODE_NOTES_PREREG5.md` (locked files). |

## Checked and found sound

- **Simulator measurement path.** Download time includes one RTT, and the policy sees the last completed
  download's RTT (physics v4).
- **The trace builder's transfer-time correction.** It matches the RTT-corrected goodput used in G1.
- **TTP-MPC.** Its DP is an exact expected-objective backward induction over a 0.25 s buffer grid with
  size-conditioned transmission-time distributions. It is a strong comparator, and it is not changed.
- **Leakage.** Puffer's logged TCP state (delivery_rate, cwnd) is NOT used. The capacity trace is built from the
  same logged transfers, so it would leak the trace into the input (`PREREG6_PLAN.md`, section 3).
