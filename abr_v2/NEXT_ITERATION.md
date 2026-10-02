# Launching the next iteration

Everything below is staged and ready; nothing waits on a decision.

## v5: the controller on the same multi-seed protocol as the baselines

```bash
cd abr_v2
PYTHONPATH=src nohup ../.venv-ml/bin/python scripts_train_v5.py artifacts/v5 60 \
  > artifacts/v5_train.log 2>&1 &
```

**Why this and not more model changes.** v4 already carries every model upgrade
identified as legitimate headroom: real VBR sizes through the certificate and
the simulator, the next-segment size and nominal-ratio inputs, the quantile head
trained on the horizon minimum at weight 0.9 instead of 0.26, the beam-search
teacher, and training traces mixing the synthetic generator with real
recordings. The one asymmetry left is the training protocol: Pensieve and the
Comyco-style learner are each trained from three seeds with the best selected on
validation, and the controller was trained from one. That runs AGAINST us, since
a single draw is worse in expectation than the best of three, but it is still an
asymmetry and a reviewer is entitled to see one protocol applied to every
learned model.

**What stays fixed, so v5 is comparable to v4 episode for episode:** the
106 training / 43 evaluation recording split from
`data/real_traces.split_by_recording`, which is process-stable; the synthetic
evaluation seeds; the ladder; and the encode manifest.

## After it lands

```bash
cd abr_v2
PYTHONPATH=src ../.venv-ml/bin/python -m abr.cli --artifacts artifacts/v5 export
PYTHONPATH=src ../.venv-ml/bin/python scripts_report_both.py artifacts/v5
```

The export runs the ONNX parity gate; the report prints both substrates side by
side with paired Wilcoxon, BH-FDR and the clairvoyant headroom for each.

Copy the learned baselines next to the model first, since the roster loads them
from beside it:

```bash
cp artifacts/v4/pensieve.pt artifacts/v4/comyco.pt artifacts/v5/
```

## Browser campaign

```bash
cd abr_v2 && ./scripts_browser_campaign.sh artifacts/v5
```

Requires Docker running. Shapes the real Norway and Belgium traces through
netem inside the container and drives the real Chromium plus HLS.js player.

## Monitoring

`artifacts/watchdog.txt` carries each job's state once a minute: ALIVE with CPU,
QUIET with the log age, FINISHED, or DEAD-WITHOUT-RESULT. The training loop
prints every epoch, so silence now means death rather than work.
