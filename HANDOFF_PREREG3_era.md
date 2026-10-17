# FC-ABR hand-off

Written 2 October 2026. Everything below is checkable from this repository; where a
number appears, the file it comes from is named.

## What the result is, in one paragraph

FC-ABR is a learned ABR controller confined to a buffer-reachability stall-freedom
certificate over a conformalized throughput lower bound. On the synthetic held-out suite
(80 paired sessions per controller) it is first and significantly ahead of all six
baselines, the nearest being a fairly trained Pensieve. On real measured Norway 3G and
Belgium 4G traces (43 held-out recording windows) it is statistically indistinguishable
from that Pensieve and significantly ahead of both classical planners. In the real player
(Chromium with HLS.js, 8 replayed episodes) it is statistically indistinguishable from the
whole roster, fifth on the mean and within 0.37 of the leader. The defensible one-line claim
is: **first on synthetic against the whole roster, tied for first on real traces, and not
separable from the roster in the real player.** It is not "beats everything everywhere", and
the papers do not say so.

## Done

**Model.** v6 is the locked deployment candidate. Three training seeds, winner selected
on validation, which is the same protocol the two learned baselines already used.
Train/validation/evaluation split is three-way and disjoint: 90/16/43 real windows from
25/5/18 recordings, synthetic seeds {7,42,123,999} / {5,19,31,53} / {8,13,29,37,47,61,71,91}.

**Results, with the three checks run rather than asserted.** All six baselines are
bit-identical across v4, v5 and v6 to 1e-9 and the learned ones carry the same checkpoint
hashes, so none was weakened. The aggregates reproduce in a fresh process. The split is
process-stable and has zero overlap.

**Honest limits, stated in the papers.** The real-trace mean deficit against Pensieve is
one episode, `norway_3g/metro#1`, where 46.7 percent of samples fall below the lowest
rung; it is included in every reported number, not excluded. On the synthetic suite the
count of sessions that stall is not the lowest (28 against Pensieve's 21) even though
total rebuffering is. On `cable` the controller places fourth, behind its own ablation.
The clairvoyant reference rebuffers only 0.1 s across all 21 Norway episodes, so Norway
stalling is a cost of causality, not a physical floor, and the papers say that instead of
claiming unavoidable rebuffering.

**The certificate's stated guarantee is scoped to what was measured.** The lemma's premise
spans the five-segment horizon; the deployed bound is calibrated per step and is accurate
per step (coverage 0.781 synthetic, 0.812 real, target 0.80), but the H-step conjunction
holds 0.508 where delta = 0.20 would imply 0.80. Spending the level across the horizon
raises that to 0.702 and makes the budget honoured from delta_H = 0.30 down, at 1.008 QoE
on validation. Six places in the manuscripts claimed a horizon-wide budget and are now
scoped per step. Measurement: `abr_v2/HORIZON_PREMISE.md`.

**Real-player validation, done and scored.** The full seven-controller roster ran in
Chromium with HLS.js over real HTTP against real encoded segments: 56 runs, 0 failures, 8
episodes completed by every controller. Network conditions were REPLAYED from the measured
recordings, so this is a real player and not a live network; both papers say so in those
words. Both learned baselines run their exported networks, gated on zero argmax
disagreement against the eager models, and the observation builder agrees with the Python
one exactly in float32. Episodes are an even stride across each dataset plus, deliberately,
the metro window that is the controller's worst trace-level episode.

| controller | linear QoE at mu = 16 | Mb/s | stall s | switches | inference ms (mean / p95) |
|---|---:|---:|---:|---:|---:|
| EWMA rate | 3.737 | 6.25 | 58.4 | 9.6 | 0.8 / 2.7 |
| Comyco-style imitation | 3.517 | 8.05 | 127.3 | 6.2 | 1.1 / 6.1 |
| Pensieve (trained) | 3.483 | 7.98 | 126.0 | 6.2 | 1.5 / 69.3 |
| RobustMPC | 3.402 | 7.14 | 82.2 | 11.2 | 13.8 / 100.1 |
| **FC-ABR (deployed)** | **3.369** | 7.67 | 103.8 | 9.2 | 29.0 / 205.1 |
| certificate-only (ablation) | 2.983 | 8.04 | 143.3 | 6.6 | 1.1 / 3.3 |
| BOLA | -6.963 | 7.57 | 376.4 | 12.9 | 1.8 / 8.0 |

What it says, under the same Wilcoxon plus BH-FDR protocol as the trace-level tables:
**no paired difference is significant**, including against BOLA (its bootstrap interval
excludes zero, Wilcoxon does not). With 8 episodes the smallest attainable two-sided p is
0.0078. The ranking differs from the trace-level one and is reported as it came out. Split
by regime it is informative: on scarce Norway the controller is third and beats its own
ablation by +2.251; on abundant Belgium it is fifth and trails the ablation by 1.480, because
there the ablation pins the top rung and wins on smoothness. That is the same regime
dependence the synthetic per-scenario sweep shows. Against Pensieve the browser difference
is -0.114, against -0.111 on the trace-level real suite: a tie on both substrates.

It also corroborates rather than overturns Section 4.9's first-generation finding that the
certificate's simulator advantage shrinks under real transport. Why is not isolated; the two
measured candidates are transport-timing variance and the controller's own inference cost,
about 20 times any other controller's.

**Both manuscripts** carry v6 numbers throughout, with all four audits green.

## Files

### The two papers

| what | path |
|---|---|
| English, Scopus/IJC layout (submission artifact) | `scopus/final_versions/Makohon_ABR_Scopus-style_v4_20260808.docx` |
| English, IEEE layout (alternative) | `scopus/final_versions/Makohon_ABR_IEEE-style_v4_20260808.docx` |
| English source | `_work/scopus/manuscript_v4/scopus_fcabr_v4.md` |
| English reading PDF | `_work/scopus/deliverables/PaperA_v4_FC-ABR_EN.pdf` |
| Ukrainian, LPNU layout (submission artifact) | `scopus/final_versions/Makohon_ABR_UA_LPNU_20260919.docx` |
| Ukrainian source | `_work/scopus/paper_ua_v2/paper_ua_lpnu.md` |
| Ukrainian reading PDF | `_work/scopus/deliverables/PaperB_Deployment_UA.pdf` |

The filenames carry their original dates while the contents are current to 2 October.
Rename on submission if the date matters to the venue. Note also that the Ukrainian DOCX
is the artifact the 12-page cap applies to, and with the real-player subsection added its
estimated length is **11.985 pages, 0.7 lines under the cap**. The estimator is deliberately
conservative, but that margin is too thin to trust: **open the DOCX in Word and confirm the
page count before submitting.** If it is over, the first lever is the scenario paragraph in
the methods section, not the evidence. The reading PDF renders to more pages because it uses
a different stylesheet, so do not judge the cap from it.

### Deployment artifact

| what | path |
|---|---|
| Controller checkpoint | `abr_v2/artifacts/v6/model.pt` |
| Exported graph (served to the browser) | `abr_v2/artifacts/v6/abr.onnx`, sha256 `0e09dc99646922dc...` |
| Serve contract | `abr_v2/artifacts/v6/contract.json` |
| Browser policy | `frontend/public/abr/fcabrV22Policy.js` |
| Feature module (generated, do not hand-edit) | `frontend/public/abr/featuresGenerated.js` |
| Learned-baseline graphs and contract | `abr_v2/artifacts/v6/{pensieve,comyco}.onnx`, `learned_baselines_contract.json` |

### Evidence manifest

Primary evidence is under `abr_v2/evidence/v6/` because `abr_v2/artifacts/` is gitignored.

| file | what it holds |
|---|---|
| `evidence/v6/report_both.json` | both substrates: summaries, paired comparisons with BH-FDR, ceilings |
| `evidence/v6/report_both_v4_for_comparison.json` | the v4 result, so the real-trace movement is checkable |
| `evidence/v6/report_both_v5_for_comparison.json` | the v5 result, same purpose |
| `evidence/v6/per_episode_real.json` | per-episode real-trace QoE for FC-ABR, Pensieve, EWMA |
| `evidence/v6/browser_results.json` | the real-player campaign scored: roster, paired stats with BH-FDR, per-regime split, per-episode |
| `evidence/v6/browser_raw_v6.tar.gz` | all 56 raw testbed session files, per-second telemetry included (2.7 MB) |
| `abr_v2/artifacts/v6/per_scenario_synth.json` | per-scenario synthetic detail behind the sweep claims |
| `evidence/v6/train_meta.json` | selected seed and epoch, and the four validation-selected knobs |
| `evidence/v6/contract.json` | the serve contract as shipped |
| `evidence/v6/v6_horizon_probe.txt` | the lemma's premise rate at each operating point |
| `evidence/v6/CHECKSUMS.txt` | sha256 of the controller graph and both learned baselines |
| `evidence/v6/README.md` | what the result is and what it does not say |
| `abr_v2/HORIZON_PREMISE.md` | the premise measurement and what the papers may claim |
| `abr_v2/BASELINES.md` | each baseline's citation, parameters and the measured effect of each correction |
| `_work/scopus/audit/CITATION_VERIFICATION.md` | every DOI resolved, the one preprint identified |

### Reproducing

```bash
cd abr_v2
PYTHONPATH=src ../.venv-ml/bin/python scripts_report_both.py artifacts/v6
PYTHONPATH=src ../.venv-ml/bin/python scripts_per_episode.py artifacts/v6
PYTHONPATH=src ../.venv-ml/bin/python scripts_probe_horizon.py artifacts/v6/model.pt
mkdir -p /tmp/br && tar xzf evidence/v6/browser_raw_v6.tar.gz -C /tmp/br
PYTHONPATH=src ../.venv-ml/bin/python scripts_score_browser.py /tmp/br /tmp/br/rescored.json
PYTHONPATH=src ../.venv-ml/bin/python -m pytest tests/unit -q
```

Audits, from the repository root:

```bash
.venv-ml/bin/python3 _work/scopus/audit_prose.py
.venv-ml/bin/python3 _work/scopus/audit_eligibility.py
.venv-ml/bin/python3 _work/scopus/audit_figure_provenance.py
.venv-ml/bin/python3 _work/scopus/audit_numbers.py
```

## USER-ONLY actions

These cannot be done from here.

### 1. Author metadata, in both papers

Five placeholders remain, each marked in the source so it cannot be missed:

* `[[PENDING: affiliation, ORCID, e-mail]]` and
  `[[PENDING: acknowledgements, funding, and institutional support]]` in the English source
* `[[PENDING: institution, city, country; ORCID; e-mail]]` and
  `[[PENDING: заклад вищої освіти, місто, країна; ORCID; e-mail]]` in the Ukrainian source
* `[[PENDING: public artifact URL / DOI to be assigned on deposit]]` in the English source

Rebuild after filling them: `_work/v4/build_twins_v4.py` and
`_work/scopus/paper_ua_v2/build_ua_lpnu.py`.

### 2. Off-machine backup and git remote

Nothing is pushed anywhere. There is no configured remote, so every commit in this
history exists only on this Mac. Two things to do: add a remote and push, and copy
`~/Desktop/PHD/FCABR_BACKUP_STAGING_20260802/` plus `abr_v2/artifacts/v6/` off the
machine. The artifacts tree is gitignored by design, so a git push alone does NOT back up
the checkpoints.

### 3. Which venue, and in which order

The standing priority is the Scopus-indexed International Journal of Computing at
computingonline.net, with the checklist at `_work/scopus/IJC_SUBMISSION_CHECKLIST.md`.
Submission there needs two variants the checklist describes: a 90-character title and a
170-word abstract. The current title is 81 characters and the abstract is exactly 175
words, so the abstract needs a 5-word trim at submission and the title is already inside
the cap.

The Ukrainian article is a distinct paper (the deployment cut: SLO tiers, placement,
egress), not a translation, so the two can go out in parallel without self-plagiarism.
The recommendation is to send the English one first, because it carries the mechanism and
the full statistics, and the Ukrainian one is the deployment companion.

### 4. One preprint: keep or drop

`SafeSABR`, EN reference [22] and UA reference [14]. Verified real on arXiv (v1 22 May
2026, v2 27 May 2026), author list matches, no journal version, so it is the only
unrefereed reference in either paper and is now labelled as such.

It is the paper the related-work section calls the most direct foil, so dropping it
removes the closest comparison and a reviewer who knows the area may read that as an
omission. Keeping it means one unrefereed citation in a list of 36. **Recommendation:
keep it, labelled as a preprint, which is what it is now.** Reasoning and the narrowed
claim about it are in `_work/scopus/audit/CITATION_VERIFICATION.md`.

### 5. Two known issues deliberately left open

Both are flagged as separate tasks rather than fixed here, because each touches work the
papers depend on and should not be rushed.

* **Figure legibility.** The charts are generated at 13.6 inches wide and embedded at
  9 cm, so their 10.5 pt labels print at roughly 2.7 pt. Resolution is not the problem
  (over 2000 dpi at printed size); the point size after scaling is. They should be redrawn
  at their printed width.
* **A broken browser baseline.** `hybrid_buffer_throughput` holds 400 kbps with the buffer
  at its 15 s cap on a 40 Mbps link, which its own BBA thresholds contradict. It is not one
  of the paper's six baselines and is excluded from the campaign roster for that reason, so
  no reported number depends on it, but it should be fixed before anyone cites it.
