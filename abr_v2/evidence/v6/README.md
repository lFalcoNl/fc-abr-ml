# v6 evidence, the locked deployment candidate

Everything the v6 claims rest on, copied out of `artifacts/v6/` because that tree
is gitignored and regenerable while this one is tracked.

## Files

| file | what it is |
|---|---|
| `report_both.json` | the dual-substrate result, written by `scripts_report_both.py` |
| `report_both_v4_for_comparison.json` | the v4 result, so the real-trace movement is checkable |
| `report_both_v5_for_comparison.json` | the v5 result, same purpose |
| `per_episode_real.json` | per-episode real-trace QoE for FC-ABR, Pensieve and EWMA |
| `train_meta.json` | the selected seed, epoch and the four validation-selected knobs |
| `contract.json` | the serve contract the browser player reads |
| `v6_horizon_probe.txt` | the lemma's premise rate at each operating point |
| `CHECKSUMS.txt` | sha256 of the controller graph and both learned baselines |

## The result

Synthetic, n = 80 held-out seed crossings: first at 4.566, significantly ahead of
all six baselines, nearest Pensieve 4.013 at +0.554, p_adj 0.0003. Every pairwise
comparison clears BH-FDR at p_adj <= 0.0012.

Real, n = 43 held-out recording windows: 6.608 against Pensieve 6.719. The -0.111
is not a supported difference, with CI [-0.896, +0.540], p_adj 0.321, median
difference +0.227, rank-biserial +0.220 our way and 29 of 43 episodes won. Against
RobustMPC +0.929 and BOLA +0.868, both significant at p_adj 0.018. EWMA +0.611,
not separable. The defensible word is tied with Pensieve, significantly above the
planners.

## What the numbers do not say

The mean deficit on real traces is one episode. `norway_3g/metro#1` scores -11.97
where Pensieve scores +0.27; it is the recording where 47 percent of samples fall
below the lowest rung, so no rung avoids stalling and what differs is how the fade
is ridden. It carries -0.285 of the 43-episode mean on its own, and the mean
without it is +0.178. That is reported, not excluded: the headline number includes
it.

The certificate's stated horizon budget is not honoured at this operating point.
The premise the safety lemma needs holds 0.508 of the time where delta = 0.20
implies 0.80. See `../../HORIZON_PREMISE.md` for the measurement, the corrected
configuration and the price. The empirical stall outcome stands independently of
the guarantee: 8 stall sessions of 43, joint best in the roster.

## Reproducing

```
cd abr_v2
PYTHONPATH=src ../.venv-ml/bin/python scripts_report_both.py artifacts/v6
PYTHONPATH=src ../.venv-ml/bin/python scripts_per_episode.py artifacts/v6
PYTHONPATH=src ../.venv-ml/bin/python scripts_probe_horizon.py artifacts/v6/model.pt
```

The aggregate was recomputed in a fresh process and matched to three decimals
(6.608 / 6.719 / 5.998). The real split is 25 train, 5 val, 18 eval recordings
with zero pairwise overlap and is identical across processes; synthetic seeds are
disjoint by construction.

## For the record: the real-player rebuffering, and what may not be claimed

In the real-player campaign (`browser_results.json`, 8 paired episodes) the EWMA rate rule
rebuffers LESS than FC-ABR: 58.4 s in total against 103.8 s, across 2 and 3 stalled
episodes. FC-ABR is not the most stall-free controller in the player, and no sentence may
imply it is.

That campaign served every learned controller once per second rather than once per segment,
and ran the certificate on a flat throughput discount instead of the conformal bound. Both
are fixed in the player (996eb28, f8665d6) and the campaign has NOT been re-run. Until it is:
no browser win of any kind is claimed, and when it is re-run, its rebuffering column is
reported as measured, including if EWMA still rebuffers less.
