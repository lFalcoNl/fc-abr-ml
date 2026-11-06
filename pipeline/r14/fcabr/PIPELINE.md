# Running the R15 pipeline with fcabr

One CLI, `python3 -m fcabr.pipeline <stage>`, run from `pipeline/r14/fcabr`. Each stage below has been checked
against the experimental stack's committed results; the "proof" column says how.

Setup:
- Python 3.13 with numpy, scipy, torch (CPU); `TORCH_THREADS` as registered (A8).
- The experimental-stack checkout of `claude/r14-w3` (`--w3 ROOT`). It provides the sim15 world, the window lists and
  loader, and the scoring code.
- Window data: `R15_SELNPZ` for SEL, or `$R15_MAIN/datasets/puffer/windows6_{rp13,rp9,train6}.npz` for other lists.

Set no `R15_*` behaviour variables: the fcabr configuration carries the forecaster, map, horizon and levers, and a
run refuses to start if one is set. Only `R15_SELNPZ` and `R15_MAIN` are allowed; they are data locations, and the
manifest pins their files.

| stage | command | inputs | outputs | proof |
|---|---|---|---|---|
| screen | `screen --w3 ROOT --list LIST --config CONFIG --shard K/N [--out DIR] [--cache DIR]` | a window list of the stack, an fcabr configuration (`fcabr/configs/*.json`) | `DIR/CONFIG.sKofN.jsonl`: final scored rows (main metrics, V4 primary, switch/rung-mix split) with `run_key`; manifest next to it | D300: 300/300 rows identical to W3's committed final rows |
| collect | `collect SHARD_OUTPUT... --out MERGED.jsonl [--expect N] [--commit MSG]` | the N shard outputs of one run | merged rows (sorted by window) + `MERGED.jsonl.collect.json`; optional single commit | D300 shards merge to W3's 300 rows; refuses changed, missing, mixed or duplicate shards |
| gate | `gate --arm ml=GLOB --arm dashjs_throughput=GLOB --arm dashjs_bola=GLOB --arm released_robustmpc=GLOB --arm released_fugu=GLOB [--ref REF] [--b 10000] --out gate.json` | scored rows per arm, one per window | `gate.json`: analysis14 decision (`gate_holds`), per-test z, min z, full analysis | all 8 E1 cells reproduce W3's `gate.json` (analysis14 at `48258a57`) |
| compare | `compare --runs DIR [--table release\|e1_switch] [--spec SPEC.json] [--out OUT.md]` | scored rows | descriptive markdown (strata/pooled levels, paired deltas, advantages; clustered bootstrap) | byte-identical `REL_BASELINE_R15.md` and `E1_SWITCHPART.md` |
| boot | `boot PLAN.json K N` (or `tools/runner_boot.sh`) | a runner plan: stages (commands with `{k}`/`{n}`), pinned files, push paths, branch | stage markers, outputs, `DONE.kKofN.json` pushed to the plan's branch | unit tests |
| data, bank, train, calibrate | not yet in fcabr | | | wait for W3's R15-0 artifacts |

The scorer is always main's `pipeline/r14/w4/analysis14.py`, loaded by `fcabr.analysis` with its `HASHES14.json` check.
`--ref` loads an older registered version from git, to reproduce a past result.

## Resume and safety

- **Run identity.** A run's identity is the config with the fcabr tree sha, the input and code sha256s, the seed rule,
  the shard and the params. Its sha is the `run_key`. The manifest `<output>.manifest.json` records it, plus the
  commit, torch threads and version, and, at close, the output sha256.
- **Restarting.** Re-running the same command resumes. Windows already written with the same `run_key` are skipped.
  An output that belongs to another run, or has rows but no manifest, is refused; write to a new `--out`.
- **Row cache.** `--cache DIR` serves rows by content: the identity without the shard, plus the window, the trace
  sha256 and the seed. Re-screening an unchanged configuration costs no simulation. A key collision with a different
  row is refused.
- **Runner restarts.** `boot` skips stages whose marker still matches the command and the output sha256s, so a
  restarted runner continues where it stopped. The coordinator polls `git ls-remote` for `DONE` markers and
  resubmits missing shards. `plan_shards` sizes N from measured seconds per window and setup time.

## Typical round

```
for K in 0 1 2 3; do python3 -m fcabr.pipeline screen --w3 $W3 --list sel --config $CFG --shard $K/4 --out runs/$CFG --cache $CACHE & done; wait
python3 -m fcabr.pipeline collect runs/$CFG/$CFG.s?of4.jsonl --out results/$CFG/ml.jsonl --expect 1200
python3 -m fcabr.pipeline gate --arm ml=results/$CFG/ml.jsonl --arm dashjs_throughput=... --arm dashjs_bola=... \
    --arm released_robustmpc=... --arm released_fugu=... --out results/$CFG/gate.json
```
