# build_week14.py: the pinned week builder (DECISIONS 18:10Z)

    python pipeline/r14/w4/build_week14.py --week START_DATE --seed SEED --n N [--replicate 250] --out DIR

`--week`, `--seed`, `--n`, `--out` are required. The script reads exactly the 7 days START..START+6 (Puffer
`video_sent` / `video_acked`, `T11_` day files), never lists or discovers weeks, and refuses to start a day with < 2 GB free.
It does not check the week against the burned/never-read list: the caller (freeze procedure) owns that.

## What it does
1. Per day: stream both CSVs to `DIR/_stream` (sha256, size and Puffer's `x-goog-hash` recorded), `puffer.chunks_of_day`,
   `puffer4.session_windows4` (240 s windows, `puffer/<sid>#<piece>.<k>`), delete the CSVs. Same code as `puffer6.build`.
2. Hash order = `puffer._order_key` (sha256 of `sid#piece.k`); every window of the week is classified with
   `draw14.is_slow` (first 100 s, float32 capacity as in the windows6 caches) and `draw14.enrich_select(flags, N, SEED,
   replicate_each)` runs unchanged. Memory: full data is kept only for the first N/2 + replicate_each windows of each
   stratum (bounded heaps); all other windows keep their first 100 s for classification.
3. Writes only the selected windows (contract agreed with W1):
   - `sel14_<week>.npz`: `ids` int32 (= enrich_select `i`: 0..N-1 main in analysis order, N.. replicate), `names`, `cap`/`rtt`
     float64 [M,240], `rtt_filled_s`, `hash_pos` int64, `stratum`, `total_windows`; rows sorted by id (row = id).
   - `sel14_<week>.json`: week, N, seed, replicate_each, status, fallback, n_slow, n_normal, natural_slow_share, windows_seen,
     replicate {n_slow, n_normal, short}, rule, draw14/builder sha256, builder commit, npz_sha256, and `map`
     [{id, row, name, hash_pos, stratum, replicate}].
   - `manifest14_<week>.json`: sha256 of npz, json, this script, draw14.py, and every day file (bytes, sha256, md5 header).
4. Refuses (writes nothing, non-zero exit) unless `enrich_select` returns status ok with fallback false.

`select_and_write(windows_iter, week, n, seed, replicate_each, out_dir)` is the pure core; it takes an iterator of
`(name, cap, rtt, filled)` in hash order (selected windows need full data, deeper ones may pass `rtt=None`).

## Guarantees
Same week + seed + N + inputs -> byte-identical npz / json / manifest (npz written with fixed zip timestamps; no clock or
randomness except `random.Random(f"{seed}:enrich")` inside draw14). The npz sha256 is in the json and the manifest;
`builder_commit` is informational, `builder_sha256` is the pin.

## Self-test (burned RP13 week 2023-12-01..07 only): `selftest_week14.py`
Full streamed build, `--week 2023-12-01 --seed 14 --n 40 --replicate 250`, run twice (separate output dirs):
- 468,736 windows seen = puffer6's recorded `seen` for rp13; 540 rows (20+20 main, 250+250 replicate, short=false, fallback false).
- All 540 selected windows lie in hash positions < 6000, and name, cap, rtt, rtt_filled_s are bit-identical to the same
  row of `datasets/puffer/windows6_rp13.npz` (sha256 90dceff0...).
- Run A vs run B: npz, json and manifest byte-identical (npz sha256 cc56ef04...c7a3cb).
- `selftest_week14.py npzfeed` (select_and_write fed from the rp13 cache, N=40, replicate 100) also byte-identical across 2 runs.
- Cost: 2.2 GB downloaded in total, at most one day's two CSVs (~0.5 GB) on disk at a time; peak RAM about 7 GB (the
  per-day chunk dict); ~12 min per week on 4 CPUs. Output 0.8 MB.
Caveat: RP13 has few slow windows in its first 6000 (279), so the N=250 / full replicate selection was not exercised
beyond the first 6000; the whole-week path (which is what a final week uses) was exercised with N=40.
