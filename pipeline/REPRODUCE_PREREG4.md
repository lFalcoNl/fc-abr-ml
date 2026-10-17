# Reproducing the PREREG4 result

Every number in `FINAL_RESULT.md` comes from committed code under `PREREG4.lock`. `PREREG4_MANIFEST.json` lists the sha256 of every evidence file, checkpoint and data file, plus the commit chain.

## Environment

- Python 3.11.
- `abr_v2/requirements-lock.txt`: torch 2.2.2, numpy 1.26.4, scipy.
- itu-p1203 must be installed. The harness refuses to run without it.

## Check the chain

```bash
python pipeline/lock4.py check
```

- Expected output: `PREREG4.lock OK`.
- Compare the sha256 of each file listed in `pipeline/PREREG4_MANIFEST.json`.
- `pipeline/TEST_LOOKS.jsonl` holds the PREREG4 entries in order:
  1. dev-confirm logged;
  2. dev-confirm result (PASS);
  3. test logged;
  4. test result (PASS).

## Re-derive the reported tables from committed rows (no simulation)

From `abr_v2`:

```bash
gunzip -k ../pipeline/p4_runs/test_c2/*.gz
```

Then evaluate `p4.claim(load_rows([...baselines.jsonl, ...ml.jsonl]), ["ttp_mpc", "pensieve_puffer", "mpc"], seed=4000)` and the same with `seed=4001`. This reproduces `pipeline/p4_runs/test_c2/both_seeds.txt` exactly.

## Re-simulate from data

Each step is deterministic; results match the committed rows.

1. **Windows.** The dev and test windows are committed (`datasets/puffer/windows4_{dev,test}.npz`). The train windows are rebuilt from the public Puffer release with:

   ```bash
   python ../pipeline/puffer4.py build train
   ```

   The rebuilt file must match the manifest hash.

2. **Baselines on dev-select (confirmatory physics).**

   ```bash
   python ../pipeline/p4.py tune --abandon
   ```

   ```bash
   python ../pipeline/p4.py baselines p0ab --abandon
   ```

3. **Learned components** (Puffer TRAIN only):
   - TTP: `python ../pipeline/ttp4_train.py`
   - Pensieve: `python ../pipeline/pensieve4_train.py`
   - RC-ABR forecasters: `python ../pipeline/ml4.py forecast f1`

4. **Candidate.**

   ```bash
   python ../pipeline/ml4.py score c2 --abandon
   ```

   ```bash
   python ../pipeline/phase4.py c2
   ```

5. **The gated looks** (`pipeline/gate4.py run dev-confirm|test c2`). Both are spent: the runner refuses a second test. To re-score without the gate, call `p4.run` on the same windows with the frozen parameters in `p4_runs/p0ab/baselines.json`. The result must reproduce the committed rows exactly.
