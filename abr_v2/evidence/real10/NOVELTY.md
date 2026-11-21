# Strict novelty check (2026-10-06)

Candidate contribution: an ABR controller whose risk level is steered online by the realised stall loss.
This gives a distribution-free, long-run, per-network-regime bound on stall frequency. The decisions come
from a chance-constrained MPC over a learned multi-horizon capacity forecast.

**Method.** Web search over Google Scholar, arXiv, ACM DL, IEEE Xplore and Semantic Scholar index pages
(through a search engine), with these queries:
* conformal + bitrate adaptation;
* adaptive conformal inference + video streaming;
* risk control + ABR;
* stall guarantee + ABR;
* chance-constrained MPC + video;
* uncertainty-aware ABR;
* safe RL + ABR;
* rebuffering guarantee;
* distribution-free + ABR;
* learning-augmented ABR;
* group-conditional online conformal.

Each work below was opened (paper page, arXiv page or the authors' repository) to confirm that it exists
and what it does. Where only an index page could be opened, that is said.

## Closest work

| work | venue, year, id | what it does | difference from ours |
|---|---|---|---|
| OSCAR, Zahran, Quinlan, Raca, Sreenan, Halepovic, Sinha, Jana, Gopalakrishnan | ACM MoVid 2016 (workshop of MMSys) | A chance-constrained ABR: P(segment arrives before deadline) > gamma under a Kumaraswamy throughput model fitted online | Its guarantee holds only if the fitted distribution is right. Nothing calibrates the constraint level against realised stalls. **Chance-constrained ABR is therefore NOT new.** |
| SafeSABR, Xie, Zhu, Shao, Fan, Zhang, Yang, Luo | arXiv 2605.23560, 2026 | RL ABR over Starlink with CVaR shaping and a runtime audit against a calibrated capacity lower bound | No formal guarantee. The guard margin was chosen empirically (the paper's own sensitivity table). There is no online calibration on realised stalls. |
| Risk-Aware Safe Throughput Forecasting for Starlink Networks (BG-CFQS; later version D-LACER), Xie, Zhang, Luo, Zhang, Yang, Zhang, Soong | arXiv 2605.09508, 2025/2026 (the html cites Proc. ACM Netw. CoNEXT4); code github.com/luopeng69131/D-LACER | Forecasts throughput under a budget on the overestimation rate. D-LACER adds online, group-conditional risk control of forecast overestimation under delayed feedback. | It controls a FORECAST error, not a decision outcome, and is not an ABR controller. In our closed loop a forecast overestimate need not cause a stall, and a stall can happen without one. **The online, group-conditional idea for throughput forecasts is NOT new.** |
| Fugu (Puffer), Yan, Ayers, Zhu, Fouladi, Hong, Zhang, Levis, Winstein | USENIX NSDI 2020, arXiv 1906.01113 | Learned transmission-time distribution inside stochastic MPC, trained in situ | No risk budget and no guarantee. **Learned probabilistic forecasts inside ABR MPC are NOT new.** |
| Uncertainty-aware robust adaptive video streaming with Bayesian NN and MPC | ACM NOSSDAV 2021, doi:10.1145/3458306.3458872 | A BNN throughput forecast with uncertainty, robust MPC | No calibration guarantee. Only the index page was opened. |
| Kairos | ACM MMSys 2025, doi:10.1145/3712678.3721886, arXiv 2503.14271 | MPC with a streaming-aware throughput predictor | No risk budget. |
| SODA, Chen et al. | ACM SIGCOMM 2024, doi:10.1145/3651890.3672260 | An ABR controller with dynamic-regret and competitive-ratio bounds; under bounded prediction error the buffer never hits the boundary | Its guarantees assume bounded prediction error and a steep buffer cost. It has no learned forecaster and no calibration. **Provable ABR is NOT new;** a distribution-free stall-frequency bound is. |
| BOLA, Spiteri, Urgaonkar, Sitaraman | IEEE INFOCOM 2016, arXiv 1601.06748 | Lyapunov ABR with a near-optimality bound on utility | Its bound concerns utility under its system model, not stall frequency under an arbitrary channel. |
| Conformal Decision Theory, Lekeufack, Angelopoulos, Bajcsy, Jordan, Malik | arXiv 2310.05921 (ICRA 2024 per the authors' site) | Calibrates a decision parameter online against the realised decision loss: (1/T) sum L <= eps + O(1/T), for any data sequence. Applied to robot planning, trading and manufacturing. | **This is the mechanism our online update uses.** It has not been applied to ABR (no ABR hit for "conformal decision" + streaming). |
| Adaptive Conformal Inference Under Distribution Shift, Gibbs, Candes | NeurIPS 2021, arXiv 2106.00170 | The online quantile-level update with a long-run coverage guarantee | The statistical basis. It is about prediction sets, not decisions. |
| Conformal Risk Control, Angelopoulos, Bates, Fisch, Lei, Schuster | ICLR 2024, arXiv 2208.02814 | A finite-sample bound on expected monotone loss for an exchangeable calibration set | We use it offline, for the start level only. |
| Achieving Risk Control in Online Learning Settings, Feldman, Ringel, Bates, Romano | TMLR 2023, arXiv 2205.09095 | Rolling online risk control for general losses | Generic, not ABR. Only the index page was opened. |
| Conformal Policy Control | arXiv 2603.02196, 2026 | Risk-controlled policy improvement by rejection sampling, with medical QA and molecules as applications | Not ABR. A different mechanism. |
| Group-conditional online conformal prediction | e.g. arXiv 2606.00419 | Online coverage within groups, for prediction | It works on prediction sets, not decision losses, and is not ABR. |

## Verdict

Under the rule in REAL_STUDY_PROMPT.md section 2, the work is novel only if no paper combines all three
of these:
* (a) online calibration whose target is the REALISED stall loss;
* (b) a distribution-free long-run guarantee;
* (c) an ABR controller.

No such paper was found. The verdict is **novel as an ABR contribution**. The novelty must be stated
precisely, because each ingredient is known on its own:

* **NOT new:** chance-constrained ABR (OSCAR); learned probabilistic forecasts in ABR MPC (Fugu,
  BNN-MPC, Kairos); quantile forecasting with budget-calibrated lower bounds (BG-CFQS, D-LACER);
  ABR with theoretical bounds (BOLA, SODA); and the online update itself (conformal decision theory,
  ACI).
* **New (the claim):**
  1. The first ABR controller with a distribution-free, closed-loop guarantee on realised stall
     frequency. It works by applying decision-level online risk control (the CDT update) to a
     chance-constrained, learned-forecast MPC, with a risk knob that is monotone in caution and
     extends below the lowest forecast quantile, so the most cautious setting is always reachable.
  2. **Regime-conditional stall budgets.** The guarantee holds separately within each causally
     detected network regime (for example low link level, high variability, after a stall), not
     only on average. Hard regimes therefore cannot hide behind easy ones. Group-conditional online
     control exists for forecasts (D-LACER) and prediction sets, but not for closed-loop ABR
     decisions. The proof extends to overlapping groups when the most cautious active level decides
     the action.
  3. The bound's honest residual term: stalls the most cautious plan could not avoid. It is reported
     per regime.

* **What the paper must not claim:**
  * that chance-constrained or learned-forecast ABR is new;
  * that the online update is new;
  * a per-session guarantee (the bound is per client stream and per regime).
