# R19: fresh, never-read Puffer data for the single draw (availability check, listings only)

Written 2026-11-08 ~11:40Z on branch claude/r19-prereg. Nothing was drawn, downloaded or streamed. No window data (video_sent / video_acked / ssim / any CSV) was fetched or opened.
No sealed or protected data was read (reserve_fresh, holdout500/holdout14b, stageB500/stageB14, windows4_test, stagedata, results/stage, runs/stage).
The R18 draw files on claude/r18-draw (`DRAW18.json`, `draw18.json`: month list, set names, recording names, no trace values) were read for the exclusion bookkeeping.

## 1. Verdict

**Fresh data is available, in sufficient quantity, in one place: the 21 complete Puffer months 2025-01 .. 2026-10 except 2025-12.**
They are month-disjoint from everything ever used, from the R18 draw, and from every R19 development window (the dev windows are R18's).
No repository file, draw file, list or rule names any day of 2025 or 2026. Every training, dev, SEL, CONF and sealed window dates from 2021-07 .. 2024-12.

Other candidates exist but are weaker (§4). The 3 months with a missing first-week day and the "remaining days of the R18 months" are not recommended as the pool.

**One premise of the task is wrong, and it matters for §4.** R18 used NO days-08-to-end extension windows. `DRAW18.json` has `shortfall: []`, and `draw18.json` has 4,000 windows in exactly 10 sets
`r18_2022-05 … r18_2024-11`, 400 each, no `…x` set. (All 10 months had at least 872 slow windows among their first 20,000 kept, against 200 needed.) R18 therefore read only days 01–07 of its 10 months,
and within them only the first 20,000 windows in hash order (`KEEP_M`) of 150k–500k. 3,625 recordings.

## 2. Evidence

### 2.1 What was queried, and from where

| host | what | result |
|---|---|---|
| `storage.googleapis.com` | JSON API object **listing** of the public bucket `puffer-data-release`: `GET /storage/v1/b/puffer-data-release/o?maxResults=1000&fields=nextPageToken,items(name,size,updated,timeCreated)`, 114 pages | 113,486 objects, as of 2026-11-08 ~11:30Z. Names, sizes, dates only. |
| `storage.googleapis.com` | `HEAD` of `slow_watch_times.txt` (a top-level bucket object, not window data) | HTTP 200, headers only |
| `raw.githubusercontent.com` | `GET` of the Puffer project's public `README.md` (documentation) | HTTP 200 |
| **`puffer.stanford.edu`** | `HEAD https://puffer.stanford.edu/data/` | **BLOCKED**: `CONNECT tunnel failed, response 403` from the session's agent proxy. The host is not on this environment's network allowlist. |

Consequence of the block: the Puffer data-release documentation page (schema, data-version notes) could not be read. The bucket itself is reachable, so listing-based availability is complete; schema compatibility of 2025-26 files is NOT verified (open question Q2).
To reproduce: the listing call above, then group objects by the day prefix `YYYY-MM-DDT11_YYYY-MM-DD+1T11/` (the day-key form the existing stream code uses, `…/video_sent_<day>.csv`, `…/video_acked_<day>.csv`).

### 2.2 Candidate pool, per month (from the listing; sizes of the two files the trace rule reads)

Date key = Puffer day starting 11:00 UTC. "Both files > 1 MB" is the completeness test; header-only files are 76 bytes. `updated` is the object's last-modified date: every first-week object was last written the day after its period ended (no later re-upload).

| month | days in month | days listed with both files >1 MB | first-week days | first-week video_sent MB | first-week video_acked MB | smallest day (MB) | last `updated` (first week) |
|---|---|---|---|---|---|---|---|
| 2025-01 | 31 | 31 | 7/7 | 1482 | 619 | 56 | 2025-01-08 |
| 2025-02 | 28 | 28 | 7/7 | 1228 | 505 | 50 | 2025-02-08 |
| 2025-03 | 31 | 31 | 7/7 | 1188 | 493 | 49 | 2025-03-08 |
| 2025-04 | 30 | 30 | 7/7 | 1129 | 468 | 46 | 2025-04-08 |
| 2025-05 | 31 | 31 | 7/7 | 943 | 385 | 36 | 2025-05-08 |
| 2025-06 | 30 | 30 | 7/7 | 949 | 388 | 38 | 2025-06-08 |
| 2025-07 | 31 | 31 | 7/7 | 893 | 363 | 43 | 2025-07-08 |
| 2025-08 | 31 | 31 | 7/7 | 766 | 310 | 37 | 2025-08-08 |
| 2025-09 | 30 | 30 | 7/7 | 1415 | 590 | 44 | 2025-09-08 |
| 2025-10 | 31 | 31 | 7/7 | 1240 | 519 | 38 | 2025-10-08 |
| 2025-11 | 30 | 30 | 7/7 | 1355 | 569 | 39 | 2025-11-08 |
| **2025-12** | 31 | **25** | 7/7 | 1205 | 506 | 14 | 2025-12-08 |
| 2026-01 | 31 | 31 | 7/7 | 1163 | 485 | 31 | 2026-01-08 |
| 2026-02 | 28 | 28 | 7/7 | 1021 | 422 | 24 | 2026-02-08 |
| 2026-03 | 31 | 31 | 7/7 | 917 | 375 | 39 | 2026-03-08 |
| 2026-04 | 30 | 30 | 7/7 | 880 | 360 | 37 | 2026-04-08 |
| 2026-05 | 31 | 31 | 7/7 | 905 | 373 | 34 | 2026-05-08 |
| 2026-06 | 30 | 30 | 7/7 | 1121 | 465 | 40 | 2026-06-08 |
| 2026-07 | 31 | 31 | 7/7 | 1996 | 854 | 46 | 2026-07-08 |
| 2026-08 | 31 | 31 | 7/7 | 930 | 376 | 29 | 2026-08-08 |
| 2026-09 | 30 | 30 | 7/7 | 1215 | 499 | 51 | 2026-09-08 |
| 2026-10 | 31 | 31 | 7/7 | 1598 | 667 | 46 | 2026-10-08 |

- 2025-12: days 2025-12-26 … 12-30 exist as header-only files (76 B each, both kinds). The month is incomplete, and R18's extension path (`stream()` exits on a day with no chunks) would fail on it. Excluded from the pool. (Its first week is fine.)
- 2026-11 is partial (7 days listed, to 2026-11-08) and still being written. Excluded.
- The 21 remaining months: first-week `video_sent` 766–1,996 MB (median 1,129). For comparison, the 2022–2024 months had a median of 833 MB (max 1,859). At the project's calibration of 287 windows/MB, that is about 220k–570k windows per first week, like R18's 150k–500k.
  Download volume if 10 months are streamed: about 16 GB (sent + acked, first weeks); all 21 months: 34 GB.
- Slow share of 2025-26 months is unknown (it needs trace contents). R18's 10 months had 872–2,493 slow windows among the first 20,000 kept (6.8% pooled); R19 needs 200 per month at nominal quota.

### 2.3 Why these months count as "never read"

- `CONF_SOURCES16.md` (claude/r14-w3 a3fa477c), Option B: "months after the established universe (never in any list or rule): 2025-01 .. 2026-10 (22 complete months)". The rule universe of every earlier draw (draw9, draw14 `EXCLUDED`/`never_read()`, RP/R-series draw files) is 2022-01 .. 2024-12.
- Repository search on main (`pipeline/r14/w3`, `pipeline/r14/w4`, `pipeline/*.py` for day-keys `2025-…T11_` / `2026-…T11_`; DECISIONS.md and `pipeline/r18/*.md` for months 2025-01 .. 2025-12): no day-key or month of 2025 or 2026 appears in any draw file, list or rule. The only 2025-26 mention is the CONF_SOURCES16 Option B paragraph (metadata-only: day-1 `video_sent` sizes). The search was not run over every branch (the repository is too large for a full `git grep` in this session); the R18 draw files and R19 packages on the branches named in the prereg were read directly.
- The R18 draw touched only its 10 months (all ≤ 2024-11). R19 development (R19a–n, the 40-window browser smoke) used only R18 windows.
- Caveat about what "never read" can prove: the listing cannot show who read an object. The evidence is the repository record plus the month-level rule "the month is the unit" (CONF_SOURCES16). Any 2025-26 month read outside this repository's records would be undetectable.

## 3. Proposed pool and draw frame (v0 numbers; N, quotas and decisions are superseded by R19_PREREG.md v2 §4: N = 6,000, 300 + 300 per month)

- **Pool P19 = 21 months:** 2025-01 … 2026-10 excluding 2025-12.
- **Month selection:** `order = random.Random(19).sample(sorted(P19), 12)`, written to DRAW19.json before any download. Months 1–10 are the draw months. Months 11–12 are reserves, used only if a draw month's first week has a hard stream failure (a day with no chunks) before any window of that month is selected (logged in DRAW19.json). I deliberately did not evaluate the sample for seed 19; the order is first computed by the frozen script at draw time.
- **Size:** N = 4,000 = 10 months × (200 slow + 200 normal), the first-week rule, KEEP_M = 20,000, same shortfall passes as R18 (pass 1 first weeks, pass 2 days 08–end of the drawn months; none of the 21 months has a defective day 08–end, per §2.2).
  This is the R18 algorithm with one change: the month set is a seeded 10-of-21 sample. Alternative (not proposed): all 21 months, about 190 windows each, at 2× the download.
- **Exclusion set, as R18's:** the R18 recording exclusion set rebuilt by the same code from the same sources (13,817 recordings in R18; training lists lost with the previous account's machine, as disclosed there), PLUS the 3,625 recordings of the R18 draw (`draw18.json`), plus the R17 Step 0 list (`--also`).
  For this pool the exclusion is belt-and-braces: month-level disjointness is complete, and the lost training lists cannot matter because all training and dev data are ≤ 2024-12 (a gap that R18 had to argue around is closed).
- **Asserts to add:** `min(P19) > "2024-12"`; `P19 ∩ (USED_MONTHS ∪ R18 months ∪ {2023-09}) = ∅`; every first-week day of every drawn month present in a committed LISTING19.json (§5).

## 4. The other candidates, and why not

| candidate | status (evidence) | verdict |
|---|---|---|
| **Remaining days 08–end of the 10 R18 months** | Untouched in fact (R18 had no shortfall, §1). Listing: 22–24 usable days per month, but 2023-06 has only 16 (the bucket ends at 2023-06-23). | Day-disjoint, but NOT month-disjoint: breaks the project rule "the month is the unit (any day of a used month counts as used)". Same months, same season and load patterns, directly adjacent to the R18 dev windows that R19 was tuned on; recordings that span a day boundary would need the name exclusion. Reserve only, if the owner overrides the month rule. |
| **2023-07, 2024-10, 2024-12** (the 3 months with a missing first-week day) | Never read (CONF_SOURCES16). Listing: 2023-07 day 01 absent and day 02 truncated (video_sent 1.1 MB, video_acked 0.45 MB): 5 usable first-week days, 346 MB. 2024-10 day 04 absent, day 05 8 MB, day 06 header-only: 5 usable days, 591 MB. 2024-12 day 04 absent: 6 days, 1,316 MB. | Month-disjoint and in the 2022-24 population, but only 3 months: a pool of 3 would put about 667 slow + 667 normal windows into each, versus 10-way diversity in R18. Usable as a supplement (e.g., 3 of the 10 months) if the owner wants a 2022-24-population component, at the cost of changing the first-week definition (5-6 days). Not recommended as the pool. |
| **2023-09** | Complete in the listing (30 days, first week 1,126 MB). Status contradictory: `draw14.EXCLUDED` and `draw9.READ` mark it used ("RP2 (gate_rp2)"); `PREREG8_PLAN.md` says "Reserved for a real-player RP2"; but `gate_rp2.py` builds from 2023-08-01..07, and no LEDGER line mentions an RP2 read of 2023-09. R18 excluded it ("never documented", AUDIT_R16 H7). | Keep excluded. The owner could rule it fresh; the evidence cannot. |
| **2026-11** | 7 days listed, still being written. | Excluded (incomplete). |
| **Option C** (2020-06, 2021-01) | Present in the bucket; older software, ~5× less traffic (CONF_SOURCES16). | Not considered. |

## 5. What the draw script must also do about availability (no download needed now)

`draw19.py --check-listing`: read only the bucket listing (size, date), assert the 14 first-week objects of each pool month are present with size > 1 MB, and write `LISTING19.json` (object name → size, updated) with its sha256 into the freeze entry.
This pins the availability evidence to the freeze, so a later disappearance or re-upload of an object is detectable. Run it again immediately before the draw and compare.

## 6. Risks and open questions

- **Q1. Population shift.** 2025-26 months are a different Puffer era than the 2022-24 months on which the simulator, the forecaster training (2021-07 .. 2022-01) and R18 were built. The traffic volume is similar (§2.2), but the slow share, session lengths and any server or client change are unknown. A shift can only help or hurt the bar through the data; it is also the most prospective test available. Owner decision: accept 2025-26 (recommended), or add the 3 defective-week 2022-24 months as a component.
- **Q2. Schema.** The trace rule reads `video_sent` and `video_acked`. I could not confirm the 2025-26 CSV schema: `puffer.stanford.edu` is blocked and reading even a header means opening window data, which this task forbids. If the owner permits it, a header-only range read (first 1–2 KB) of ONE first-week file of ONE pool month (no sampled rows used) would settle it before the freeze. Without it, a schema break would surface during the draw (month order written, first stream fails), the reserve rule would substitute months, and a break in all months would void the draw. Put differently: the draw exits cleanly, but the single draw would then have to be redone, which the prereg forbids unless the owner pre-authorises a restart.
- **Q3.** Whether to exclude 2025-12 (proposed) or handle its header-only tail in code. The proposal excludes it; this changes nothing else.
- **Q4.** 10-of-21 sample vs all 21 months (see §3).

## 7. Schema read (added with R19_PREREG v2; permitted by DECISIONS 2026-11-08 13:50, Q2)

One object, `2025-03-01T11_2025-03-02T11/video_sent_2025-03-01T11_2025-03-02T11.csv`, was range-read for its first 1,024 bytes, twice (the first attempt printed the raw gzip prefix, unreadable; the second decompressed the prefix in memory and printed only the header line). No row was printed, stored or used.
The file is gzip-compressed, as `puffer4._stream_rows` expects (it detects the `1f 8b` magic). Header:

`time (ns GMT),session_id,index,expt_id,channel,video_ts,format,size,ssim_index,cwnd,in_flight,min_rtt,rtt,delivery_rate,buffer,cum_rebuf`

`chunks_of_day` reads `time (ns GMT)`, `session_id`, `index`, `video_ts`, `size`, `rtt`, `delivery_rate` from `video_sent`: all present. Follow-up header reads (approved by the coordinator after the first report; same method: 1,024-byte gzip prefix, decompressed in memory, only the first line printed):

| object | header |
|---|---|
| `2025-03-01…/video_acked_…csv` | `time (ns GMT),session_id,index,expt_id,channel,video_ts,buffer,cum_rebuf` |
| `2026-10-01…/video_sent_…csv` | identical to the 2025-03 `video_sent` header above |
| `2026-10-01…/video_acked_…csv` | identical to the 2025-03 `video_acked` header |

`chunks_of_day` needs `time (ns GMT)`, `session_id`, `index`, `video_ts` from `video_acked`: all present. All four files are gzip. Total object reads in the R19 preparation: five 1 KB prefixes of four objects (the 2025-03 `video_sent` twice). Not checked: other days and months, row contents. The `--check-listing` run (1,276 objects, sha256 928c698c…) read listings only.

## 8. M7 dry run on ONE day of a month outside the draw (added with R19_PREREG v4; DECISIONS 2026-11-08 14:20)

- **Month choice.** `random.Random(19).sample(sorted(POOL), 12)` was computed only to pick a pool month that is NOT among the 12 (10 draw months + 2 reserves). The complement has 9 months: 2025-01, 2025-08, 2025-11, 2026-03, 2026-04, 2026-05, 2026-07, 2026-08, 2026-10 (the 12-month order itself was not printed or kept; the month was chosen after the seed-19 order was computed, only its membership was used). **2025-08** was taken (a mid-pool month with a complete listing; not a boundary month).
- **What was read.** One day, `2025-08-10T11_2025-08-11T11`: `video_sent` and `video_acked` of that day, streamed with `draw19.stream()` / `puffer4.session_windows4` from the kit tree (pins checked), `draw14.is_slow` applied on the fly, run 2026-11-08. Nothing was drawn, selected or stored; no per-window value was printed or kept. Printed counts only:
  42,943 windows seen; 20,000 kept (KEEP_M) in 1,591 distinct recordings; slow 2,393 / normal 40,550 over all windows; 1,104 slow among the kept; every kept window has 240 samples in `cap` and in `rtt`; 0 non-finite `cap`, 0 non-positive `cap`, 0 non-finite `rtt`; 20,000 / 20,000 window names well-formed.
- **Consequence.** Parse, unit and shape defects of the 2025-26 CSVs would have shown here; none did (one day, so this does not prove every day is clean; the reserve rule of R19_PREREG §4 is unchanged).
- **2025-08 is now a USED month.** It is listed in `pipeline/r14/w3/r19/EXCLUDED_MONTHS.json`. `draw19.py` asserts that no excluded month is in the seed-19 order (it is not, by construction) and `test_draw19.py` checks the same on the registered file. Any later draw must not use it. The seed-19 sample is taken over the same 21-month pool as registered (removing 2025-08 from the pool would change the sample), so the draw months are unchanged by this dry run.
- Total reads in the R19 preparation: the five 1 KB header prefixes of §7 and this one day of 2025-08 (two files). The draw months were not read.
