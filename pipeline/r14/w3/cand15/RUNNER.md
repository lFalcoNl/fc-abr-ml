# Running cand15 screen shards on another machine

The screen is 486 windows (243 slow + 243 normal, `lists/screen.json`, sha256 in the commit) x variants.  One window x one ML variant is about 0.7 s, one window x
38 variants about 30 s of one core.  Rows only are pushed (jsonl, a few KB per window); never the media, models or npz.

## What the machine needs (read-only inputs, same bytes as the dev box)
1. This repo, branch `claude/r14-w3`:  `git clone https://github.com/lFalcoNl/fc-abr-ml && cd fc-abr-ml && git checkout claude/r14-w3`
2. The code base worktree `LADDER14_BASE` (default `/home/user/fc-abr-fable`; = origin/claude/r14-fable 8709918 of the pipeline repo: `abr_v2/src`, `pipeline/`, the model files
   `pipeline/p8_models`, `p9_models`, `p10_models`).  The frozen config checks sha256 of the models and of `abr_v2/src`; a mismatch refuses to build.
   `export LADDER14_BASE=/path/to/that/worktree`
3. The main pipeline repo checkout `R15_MAIN` (default `/home/user/fc-abr`, main 9b4981aa): its `pipeline/` (puffer4/puffer6 loaders) and `abr_v2/src`, and the two window files
   `$R15_MAIN/datasets/puffer/windows6_rp13.npz` (sha256 of the dev box: see `sha256sum`, 8621852 bytes) and `windows6_rp9.npz` (4325755 bytes).  `export R15_MAIN=/path`
4. Python 3.13 with numpy, scipy, torch (CPU).  No GPU needed.  Run with `python3 -I`.

## Run (exact commands; K = this machine's shard, N = number of machines or processes)
```
cd fc-abr-ml/pipeline/r14/w3/cand15
export LADDER14_BASE=... R15_MAIN=...
python3 -I test_equiv15.py 2                       # sanity: expects "N/N identical"
nohup setsid nice python3 -I run_screen.py --variants variants15.json --shard K/N > runs_K.log 2>&1 &
# several processes on one machine: use different K of the same N (windows i % N == K); at most 3 per machine
```
`--variants` takes `variants15.json`, an inline comma list of names from it (`c1_g8_q0.36,c1_g8_q0.36_bf8`), or `comparators`.  `--only a,b` filters the file.  Rows are appended to
`runs/<variant>.sKofN.jsonl` (`runs/<variant>.jsonl` if N=1), one line per window; the run is resumable (finished windows are skipped, kill and restart at will).
Variant names: `c<repl_scale>_g<repl_guard>_q<qc_s>` plus `_bf<bola_floor>`, `_su1d<dwell><s|a>` (step_up 1, dwell seconds, scope slow|always), `_ce<chance_eps>`.

## Push (rows only)
```
git checkout -b r14-w3-cand15-runner-K
git add -f pipeline/r14/w3/cand15/runs/*.s${K}of${N}.jsonl
git commit -m "cand15 screen rows, shard K of N" && git push origin r14-w3-cand15-runner-K
```
Do not edit any other file.  Push partial rows as often as wanted (append-only files; each push is a superset of the previous).  Comparator rows (`runs/dashjs_*.jsonl`,
`runs/released_*.jsonl`) are computed once on the dev box and committed to `claude/r14-w3`; do not recompute them.
Scoring (on the dev box): `score_screen.py` merges `runs/*.jsonl` of all branches (copy the files into `runs/`) and runs analysis14 at B=2000.
