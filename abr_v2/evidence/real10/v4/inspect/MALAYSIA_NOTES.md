# Malaysian candidate test data: bandwidth-only facts (no controller has run on it)

Recorded 2026-10-08 from the Download rows of Mendeley 8vvn3k3hmz (sha256 6d5b4b03...374c, CC BY 4.0).

* 24,020 Download rows at about 0.5 s. Throughput is quantized: the most common values are 2.46 (2,114
  rows), 2.55, 2.48 and 1.23 Mb/s, i.e. steps of about 1.23 Mb/s (one ~150 KiB read per 0.5 s sample).
  16% of rows lie in 2.40 to 2.50 Mb/s; 24% are above 3 Mb/s; the 90th percentile is 7.9 to 18.6 Mb/s per
  operator. Read as receive-buffer quantization of a real download, not a server cap. Resampling to 1 s
  halves the step but does not remove it; this will be stated with any result on this set.
* Gaps over 3 s start a new session. 240 s windows: 40 in all, by operator x mobility mode (9 groups):
  A-BRT 3, A-Canopy 8, A-Shuttle 7, B-BRT 3, B-Canopy 6, B-Shuttle 2, C-BRT 3, C-Canopy 6, C-Shuttle 2.
  By radio system of the window as well (majority of rows), 12 cells, 4 of them with a single window.
* The second candidate (Mendeley dx5xyyfz2y, CC BY 4.0, verified locally) has only 1,469 s of
  download-test rows, scattered, median about 0.5 Mb/s: it cannot form 240 s windows and is not used as
  test data.
* Consequence: 10 scenarios with 2 easy / 3 medium / 5 hard cannot be formed without splitting the data
  artificially. The scenario rule will be fixed from these bandwidth facts only, before any controller
  runs on the set, and stated as a limitation (about 40 windows: a small test).
