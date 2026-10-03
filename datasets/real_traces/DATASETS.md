# Real network-trace datasets

Raw logs are gitignored. `MANIFEST.sha256` records the exact bytes every split was built
from (103 files), and `fetch_expansion.sh` re-downloads the 2026-10-03 expansion and checks
it against that manifest. The loader is `abr_v2/src/abr/data/real_traces.py`.

All four sets record **downlink goodput only** that the simulator can use. RTT, queueing,
jitter, loss and cross traffic are held constant (technology-typical RTT), never synthesised
from the bandwidth series.

## In use since v5: the original split (unchanged)

| key | source | recordings on disk | role |
|---|---|---|---|
| `norway_3g` | `mobile_3g_fade/`, 15 logs of the Simula release below | 15 | train / val / **eval** |
| `belgium_4g` | `mobile_4g_lte/logs_all.zip`, the full Ghent release (40 logs) | 40 | train / val / **eval** |

The held-out suite drawn from these (18 recordings, 43 windows of 240 s) is frozen in
`abr_v2/evidence/data_v11/eval_manifest.json`. It is verified identical to the episodes every
algorithm was scored on in `evidence/v8` and `evidence/v10`, and
`tests/unit/test_real_split_v11.py` fails if it ever moves.

## 1. Norway / Telenor 3G-HSDPA, complete release: ACQUIRED

* Source: https://datasets.simula.no/hsdpa/ (files under
  https://datasets.simula.no/downloads/hsdpa-tcp-logs/, open directory listing, no login)
* Terms: free access; the page asks users to cite the dataset. No formal licence is
  stated, so the raw logs are NOT redistributed in this repository (fetch script instead).
* Citation: H. Riiser, P. Vigmostad, C. Griwodz, P. Halvorsen, "Commute Path Bandwidth Traces
  from 3G Networks: Analysis and Applications", Proc. ACM MMSys 2013, pp. 114-118,
  doi:10.1145/2483977.2483991 (verified on Crossref).
* Content: 86 logs, 11 routes (bus, metro, 3 tram, ferry, 3 car, 2 train), 2010-09 to 2011-04.
  The 15 logs already in `mobile_3g_fade/` are byte-identical members of it. They are detected
  by content and excluded, so eval recordings cannot re-enter as training data.
* Adds **71 new recordings** (69 long enough for a 240 s window): 248 windows, 16.5 h.
* Stored as `norway_hsdpa_full/<route>/report.*.log`, loader key `norway_3g_full`.

## 2. Belgium 4G/LTE, complete release: ALREADY COMPLETE

* Source: https://users.ugent.be/~jvdrhoof/dataset-4g/ (`logs/logs_all.zip`, no login).
* Terms: no licence stated on the page; the authors ask for the citation below.
* Citation: J. van der Hooft, S. Petrangeli, T. Wauters, R. Huysegems, P. Rondao Alface,
  T. Bostoen, F. De Turck, "HTTP/2-Based Adaptive Streaming of HEVC Video Over 4G/LTE
  Networks", IEEE Communications Letters 20(11), 2016, pp. 2177-2180,
  doi:10.1109/LCOMM.2016.2601087 (verified on Crossref; the loader's citation string was
  missing Rondao Alface and misnamed T. Bostoen, now fixed. Both manuscripts were already right).
* The published `logs_all.zip` (sha1 917d69ff...) is byte-identical to our copy: the
  project already used all 40 logs. **Adds 0 recordings.**

## 3. Irish 5G production network (UCC): ACQUIRED (5G set)

* Source: https://github.com/uccmisl/5Gdataset (`5G-production-dataset.zip`, no login)
* Licence: GPL-3.0, the repository licence (copy in `ireland_5g/LICENSE`).
* Citation: D. Raca, D. Leahy, C. J. Sreenan, J. J. Quinlan, "Beyond Throughput, the Next
  Generation: A 5G Dataset with Channel and Context Metrics", Proc. ACM MMSys 2020,
  pp. 303-308, doi:10.1145/3339825.3394938 (verified on Crossref).
* Content used: the 21 **file-download** sessions (16 driving, 5 static), Cork, 2019-12 to
  2020-02, logged by G-NetTrack Pro at about 1 Hz; `DL_bitrate` in kbit/s.
* NOT used: the 62 Netflix / Amazon Prime sessions. A streaming client idles between
  segment requests, so its logged rate is app-limited, and the off-periods would appear as
  fades that the channel never had.
* Cleaning (in `_parse_5g_csv`): the first row of each second is the sample (extra same-
  second rows report a rate over a near-zero interval). Gaps of 4 s or less are held at the
  last rate (the maximum gap in the data is 4 s). Idle rows (State `I`, all zero rate,
  download stopped) are dropped and split the recording into pieces. Pieces never cross the
  train/val boundary, because the split is by parent recording.
* Adds **21 recordings** (76 pieces): 143 windows, 9.5 h.
* Stored as `ireland_5g/`, loader key `ireland_5g`, RTT constant 45 ms (NSA 5G rides an LTE
  anchor; same value as the Belgium LTE set, not tuned).

## 4. Lumos5G (UMN mmWave 5G): USER-ONLY STEP, not acquired

* Source: https://ieee-dataport.org/open-access/lumos5g-dataset (doi:10.1145/3419394.3423629)
* Licence: CC BY 4.0, which permits research use.
* Blocker: IEEE DataPort serves the files ("Lumos5G-v1.0.zip", 1.53 MB) only after an
  IEEE account login ("LOGIN TO ACCESS DATASET FILES"). Per instructions this is left to the
  user. If downloaded to `datasets/real_traces/lumos5g/`, it still needs a converter (format
  not inspected, since the files could not be opened without the login).
* Caution: mmWave throughput sits mostly far above our 16 Mbit/s top rung. It adds little
  to the below-lowest-rung regime that drives the held-out losses (see FEASIBILITY_v11.md).

## 5. FCC Measuring Broadband America: NOT ACQUIRED (unsuitable, and blocked)

* Source: https://www.fcc.gov/reports-research/reports/measuring-broadband-america (raw
  releases, e.g. `data-raw-2016-jun.tar.gz`, 2.49 GB). US-government public data, "as is".
* Why not used:
  1. The raw data has no continuous throughput time series: each row is the AVERAGE of
     one web-get test, and a unit runs these tests roughly hourly. The "FCC traces" in the ABR
     literature (Pensieve) concatenate those per-test averages into 5 s slots
     (`traces/fcc/load_webget_data.py` in hongzimao/pensieve). That makes the second-to-
     second dynamics artificial. Training a fade predictor on stitched hour-apart samples
     would teach it a channel that does not exist. Fixed broadband also rarely falls below
     200 kbit/s.
  2. Access: fcc.gov returns HTTP 403 to scripted requests, and data.fcc.gov does not resolve
     from this machine. The only reachable copy is the Wayback Machine mirror of the official
     URL.
* If wanted anyway (for example as a calm-link regularizer), this is a user decision: download
  the 2.49 GB archive and use only `curr_webget*.csv`, labelled as stitched, not continuous.

## Expanded split (`expanded_train_val_suites`, switch `ABR_REAL_SPLIT=expanded`)

The original train/val windows are kept verbatim, as the leading entries. Each expansion
dataset sends 15% of its parent recordings to validation (blake2b-stable shuffle, seed
20261003) and the rest to training. Evaluation is untouched.

| | recordings | windows (240 s) | hours |
|---|---|---|---|
| train, original | 25 | 90 | 6.0 |
| train, expanded | 101 | 420 | 28.0 |
| val, original | 5 | 16 | 1.07 |
| val, expanded | 19 | 77 | 5.13 |
| **eval (unchanged)** | **18** | **43** | **2.87** |

Zero overlap holds by recording name and by bandwidth-content digest, at window and at
recording level (asserted in code and in `tests/unit/test_real_split_v11.py`). The same
routes recur on both sides (for example, the metro route has 17 logs from different days),
as they already did in the original split. Recordings are disjoint; routes are not.
