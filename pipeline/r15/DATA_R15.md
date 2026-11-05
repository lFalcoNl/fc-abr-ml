# R15 training data extension: train15x

DECISIONS 2026-11-05 15:36Z (owner): clean extension outside every protected or drawable month.

## Days
2021-07-01..2021-12-31 and 2022-01-15..2022-01-31 (Puffer day files `<d>T11_<d+1>T11`, bucket puffer-data-release).
201 days requested; 200 read. `2022-01-31T11_2022-02-01T11` is 404 for both files (start of the Feb-2022 outage),
skipped and recorded. `2021-08-05` is a partial day (2.3 MB vs 106 MB median compressed), used as is.
No other month of the 2022-2024 draw universe was read (2022-01 is already EXCLUDED as the TRAIN month).

## Rule
`train15x.py` calls puffer4/puffer6's locked functions unchanged: `chunks_of_day`, `session_windows4` (trace rule,
240-s windows, RTT fill with the session's first RTT), `_order_key` (sha256 hash order), `_stream_rows`.
Per month: windows of protected recordings dropped, then the first 15000 in hash order kept (cap).
Only difference from `puffer6.build`: a missing/empty day is skipped and recorded instead of fatal.

Protected recordings (names only, from origin/claude/r14-w3 @12978af, as `progF/lc/lc_lists.protected_recs`):
cand15/lists/conf.json, sel.json, browser14/lists/reserve_fresh.json, devweek14/lists/{confirm14b,holdout14b,stageB14}.json
-> 4505 recordings (`protected_recs.json`). Windows dropped by the filter: 0 in every month; protected recordings in
the kept windows: **0**. No SEL/CONF/protected window data was opened.

## Counts (MANIFEST15x.json has per-day counts, per-chunk sha256 and names sha256)
| month | branch | windows seen | kept | recordings | slow (R14 draw14.is_slow) | slow share |
|---|---|---|---|---|---|---|
| 2021-07 | r15-data-2021-07 | 609891 | 15000 | 9445 | 894 | 0.060 |
| 2021-08 | r15-data-2021-08 | 485935 | 15000 | 8855 | 891 | 0.059 |
| 2021-09 | r15-data-2021-09 | 927789 | 15000 | 10696 | 1079 | 0.072 |
| 2021-10 | r15-data-2021-10 | 1145125 | 15000 | 10873 | 1023 | 0.068 |
| 2021-11 | r15-data-2021-11 | 1060238 | 15000 | 10559 | 1044 | 0.070 |
| 2021-12 | r15-data-2021-12 | 970039 | 15000 | 10467 | 1312 | 0.088 |
| 2022-01 (15..30) | r15-data-2022-01 | 577262 | 15000 | 7978 | 1375 | 0.092 |
| total | | 5776279 | 105000 | 68873 | 7618 | 0.073 |

Duplicate window names: 0. Recordings in two months: 0.

## Files
Each branch `r15-data-<yyyy-mm>` holds `pipeline/r15/data/train15x_<yyyy-mm>_c{0,1,2}.npz` (5000 windows each, hash
order, ~7.3 MB) and the month record `train15x_<yyyy-mm>.json`. npz keys as `windows6_*.npz`: names, cap (kb/s,
float64, 240 per window), rtt (ms), rtt_filled_s, total_windows (= windows seen in the month).
Chunk sha256 (first 16 hex; full values in MANIFEST15x.json):
2021-07 877226d567140bea fee25e73d4773f4d a8cb826a54a6b567 · 2021-08 32c4ea8bf226da47 4446f387a77a64f0 c6a7fe1873a64f81 ·
2021-09 5f47bcb7e3100b3f 02ad1b4e5eb2eca4 59c810b40edc062e · 2021-10 4714755f1c25c926 31ed087499f3042b 77a6cc24f27b3ddc ·
2021-11 9ac14ab5f12bb63d 579bfbc8571c37df a49461e9a5a46521 · 2021-12 c3d6097d1fa8c593 e33401e0918b509a 0edd95788657c9c4 ·
2022-01 99d3d21fa22fe934 5998bd07609b4fbc 666dd66e0bd3c408

## Loading as a train6-compatible bank (W3 lc_train)
```
cd pipeline/r15
python3 -I load15x.py fetch DIR                              # fetch the 7 branches' chunks into DIR, sha256-verified
python3 -I load15x.py extend windows6_train6.npz DIR OUT.npz # train6 positions 0..29999 unchanged, then train15x
```
OUT has the windows6 keys plus `src` (0 train6 / 1 train15x) and `month`; train15x positions start at 30000, month
order 2021-07..2022-01, hash order within a month. Any train15x window whose recording also occurs in the given train6
file is dropped and counted (none expected: different days; a session crossing 2022-01-15 11:00 is the only possible
case). Pass the lc-zeroed train6 (make_train6_lc.py) if protected train6 positions must stay zeroed. Point
CACHE/windows6_train6.npz (or the loader `forecast8._bank_part` uses) at OUT and add positions 30000.. to the pool;
cross-fit/subsets by recording as in lc_lists.py. `load15x.load(DIR)` returns train15x alone as arrays.

Memory note: build months at most 2 in parallel on a 15 GB container (4 in parallel was OOM-killed on the big days).
