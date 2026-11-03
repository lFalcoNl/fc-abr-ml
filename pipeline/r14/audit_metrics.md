## 2. Correctness of every metric

Auditor "metrics", R14, 2026-11-02. Main checkout read at commit 691ca83. Everything below was re-derived from code
and from allowed rows only (dev pilots `realplayer11/runs`, the burned RP9 week `p9_runs/sealed_rp9`, `p8_runs/sealed8`,
the gate's dry run `p13_runs/s13_dry`); no sealed look's rows were opened. Scripts and raw outputs are in
`/tmp/claude-0/-home-user/dc0a7165-d29c-5627-b023-e9a831434174/scratchpad/r14/metrics/` (listed at the end).

**Verdict.** The arithmetic of every registered metric is correct and identical in the simulator and the browser: both
score the same `Session` record with the same two functions (`p4.metrics4` -> `metrics3.metrics14`, and
`metrics13.session_ssim`), the committed values satisfy the stated formulas exactly on 70,600 sessions (linear QoE
= bitrate - 16 (rebuffer + startup)/49 - switches x switch size/49, max deviation 1.8e-15; SSIM-QoE identity 3.6e-15),
the browser rows are reproduced exactly from the raw player logs by an independent re-implementation (10,307 real
sessions), and the simulator's committed dry-run rows are reproduced exactly by replay (33 sessions x 20 metrics).
SSIM-QoE is Puffer's own objective (coefficients 20 and 1, first chunk without the difference term, dB clamp 0-60,
checked against `puffer.hh`/`puffer.cc`/`abr_algo.cc` at the ported commit 7694567). The single browser-only step, the
0.2 s "hiccup" rule, is immaterial and symmetric (excluded waits total 0.2-0.6 s per controller against 47-295 s of
stalls on 1,304 real windows). **The one real problem is the P.1203 primary test:** its score is not a measurement of
the media played but the model's response to an undisclosed scenario fixed in 2026-10-05 code (a 3840x2160 display,
a 144p-2160p resolution ladder, codec h264, no audio). On 250 real RP9-week windows the ML's P.1203 margin over the
comparators shrinks by a third under the study's own SSIM ladder (1080p for 6-16 Mb/s), and on 400 windows it turns
negative against MPC and BOLA and vanishes against RobustMPC under the implementation's default 1920x1080 display. Nothing in PREREG_R13, R13_DESIGN or the reports says so.
The P.1203 superiority claim must be qualified, and R14 should register the P.1203 input (and its sensitivity) explicitly.

### 2.1 metrics-1 (high): the P.1203 primary test depends on an undisclosed display and resolution-ladder assumption that is not the media played; under equally defensible inputs the ML's P.1203 margin shrinks by a third or changes sign

**What the code assumes.** `abr_v2/src/abr/eval/extra_metrics.py` (locked; introduced by commit 076480e, 2026-10-05,
before any sealed look):

```
45: P1203_LADDER = {200: "256x144", 400: "426x240", 800: "640x360", 1500: "854x480", 3000: "1280x720",
46:                 6000: "1920x1080", 10000: "2560x1440", 16000: "3840x2160"}
86:             segs.append({"bitrate": kbps, "codec": "h264", "duration": seg_s, "fps": 30.0,
87:                          "resolution": P1203_LADDER.get(kbps, "1920x1080"), "start": media_t})
91:     return {"I11": {"segments": [], "streamId": 1},
94:             "IGen": {"device": "pc", "displaySize": "3840x2160", "viewingDistance": "150cm"}}
```

The score `p1203` in every row is O46 of this input (`pipeline/metrics3.py:38: "p1203": float(sm.get("p1203_o46",
float("nan")))`). In P.1203 mode 0 the display size enters through the upscaling degradation
(`/usr/local/lib/python3.13/dist-packages/itu_p1203/p1203Pv.py:75-79: scale_factor = display_res / coding_res ...
deg_scal_v = u1 * np.log10(u2 * (scale_factor - 1.0) + 1.0)`): with a 4K display every rung below 16 Mb/s is charged
for upscaling and only the top rung is not. The implementation's own default is full HD
(`p1203_standalone.py:168: logger.warning("No display resolution specified, assuming full HD")`).

**What the media are.** `realplayer/media/manifest.json`: `"resolution": "320x180"`, `"codec": "vp09.00.31.08"`,
`"encode_kbps": [120, 240, 480, 500, 500, 500, 500, 500]` (the same picture from rung 3 up, padded to the ladder's
sizes; `pipeline/ssim13.py:7-9`). The study's own quality table assigns other resolutions to the same bitrates:
`ssim13.py:36: RES = ((320, 180), (480, 270), (640, 360), (960, 540), (1280, 720), (1920, 1080), (1920, 1080),
(1920, 1080))`, i.e. 6, 10 and 16 Mb/s are all 1080p for SSIM but 1080p, 1440p and 2160p for P.1203. The two
primary quality metrics of one study assume two different ladders, and neither is the one on the wire.

**Disclosure.** `PREREG_R13.md:38-39` registers "ITU-T P.1203 (mode 0)"; `R13_DESIGN.md:111` says "the ITU-T P.1203
score (`p1203`, mode 0 MOS, already computed for every session)"; `PREREG3.md:59` "as in Amendment 1";
`AMENDMENT_1.md:32-33` "P.1203 = O46 of the pinned itu-p1203 package". No document names the display size, the
resolution ladder, the codec or the audio assumption (`grep -n -i 'display\|3840\|2160\|144p\|audio' pipeline/*.md *.md` ->
nothing outside this audit's prompt).

**Measured effect** (real browser sessions, burned RP9 week, `p9_runs/sealed_rp9/rows.jsonl.logs.jsonl.gz`, first
250 windows with all 7 controllers; sessions rebuilt with `realplayer13/harness.to_session`, P.1203 recomputed with
the pipeline's `p1203_input` and then with one field changed; `p1203_mapping.py`):

```
250 real RP9-week windows; stored p1203 reproduced exactly for every (window, slot) under the pipeline mapping
  pipeline  means ml 4.175 bola 4.019 robustmpc 3.925 ttp_mpc 4.204 | ML minus: bola +0.1562 robustmpc +0.2501 ttp_mpc -0.0289
  ssim_res  means ml 3.991 bola 3.890 robustmpc 3.817 ttp_mpc 4.020 | ML minus: bola +0.1001 robustmpc +0.1732 ttp_mpc -0.0296
  disp1080  means ml 4.249 bola 4.276 robustmpc 4.242 ttp_mpc 4.299 | ML minus: bola -0.0271 robustmpc +0.0072 ttp_mpc -0.0502
```

`ssim_res` = the SSIM table's resolutions with the 4K display; `disp1080` = the pipeline's ladder on the
implementation's default 1920x1080 display. The ML's advantage over the buffer-based controllers (BOLA, RobustMPC),
which is what the registered superiority test measures, is +0.156 / +0.250 under the registered input, +0.100 /
+0.173 under the study's own SSIM ladder, and -0.027 / +0.007 under the default display. The 4K assumption rewards
whoever sits at 16 Mb/s most often (RP9 real means: the ML 14.17 Mb/s, BOLA 12.92, RobustMPC 12.03, MPC 13.26). With the media's
real resolution (320x180 at every rung) O46 is 1.855-1.857 for every session, whatever the controller did
(`p1203_experiment.py`, 12 sessions): the P.1203 result is entirely a statement about the assumed ladder.

The extended run (`p1203_mapping2.py 400`: the first 400 RP9-week windows that hold all seven RP9 controllers, five
inputs; the ML is r10b, RP9's candidate) gives the same picture for every comparator:

```
400 real RP9-week windows (sealed_rp9 logs, burned week); stored p1203 reproduced exactly under the pipeline input
  pipeline(4K display,144p-2160p)    means ml 4.163 ttp_mpc 4.197 ttp_mpc6 4.190 mpc 4.099 robustmpc 3.927 bola 4.016 pensieve_puffer 4.054
                                     ML minus ttp_mpc -0.0337 ttp_mpc6 -0.0266 mpc +0.0639 robustmpc +0.2358 bola +0.1474 pensieve_puffer +0.1091
  ssim_res(4K display,180p-1080p)    means ml 3.976 ttp_mpc 4.011 ttp_mpc6 4.010 mpc 3.944 robustmpc 3.817 bola 3.886 pensieve_puffer 3.894
                                     ML minus ttp_mpc -0.0350 ttp_mpc6 -0.0342 mpc +0.0320 robustmpc +0.1588 bola +0.0897 pensieve_puffer +0.0815
  disp1080(144p-2160p)               means ml 4.236 ttp_mpc 4.293 ttp_mpc6 4.292 mpc 4.268 robustmpc 4.228 bola 4.271 pensieve_puffer 4.208
                                     ML minus ttp_mpc -0.0570 ttp_mpc6 -0.0567 mpc -0.0323 robustmpc +0.0082 bola -0.0349 pensieve_puffer +0.0276
  disp1080+ssim_res                  means ml 4.239 ttp_mpc 4.298 ttp_mpc6 4.298 mpc 4.275 robustmpc 4.244 bola 4.284 pensieve_puffer 4.220
                                     ML minus ttp_mpc -0.0589 ttp_mpc6 -0.0588 mpc -0.0360 robustmpc -0.0042 bola -0.0447 pensieve_puffer +0.0198
  audio128(pipeline)                 means ml 4.091 ttp_mpc 4.128 ttp_mpc6 4.120 mpc 4.023 robustmpc 3.835 bola 3.930 pensieve_puffer 3.974
                                     ML minus ttp_mpc -0.0366 ttp_mpc6 -0.0286 mpc +0.0680 robustmpc +0.2566 bola +0.1614 pensieve_puffer +0.1176
```

Under the registered input the ML beats MPC, RobustMPC, BOLA and Pensieve on P.1203 (+0.06 to +0.24); on the
implementation's default 1920x1080 display it loses to MPC and BOLA (-0.03, -0.03) and ties RobustMPC (+0.008); with
the SSIM ladder as well it loses to RobustMPC too (-0.004). The audio assumption (last row) moves every mean by
-0.07 and the differences by at most 0.02. (The ML loses P.1203 to TTP-MPC in every variant; TTP-MPC is not in R13's
pool and P.1203 was not a registered test in RP9/RP10.)

**Why it matters for the ML winning honestly.** P.1203 is one of the seven primary superiority metrics (6 of RP13's 60
tests, 36 of a simulator look's 360). confirm13/test13 passed it with mean differences of +0.03 against BBA and MPC
(`p13_runs/sealed_confirm13/look.json`, unit "mean": p1203 vs bba +0.028, vs mpc +0.031; test13 +0.053, +0.043),
and the browser pilots put the weakest RP13 test at P.1203 vs BBA (+0.024, LEDGER R13-freeze). Margins of that size
are far smaller than the swing produced by the display assumption alone (400 real windows: 0.23 MOS against
RobustMPC, 0.18 against BOLA, 0.10 against MPC), which is also larger than every registered P.1203 margin of
confirm13/test13 except the one against Fugu (+1.24). The
registered result is not p-hacked (the input predates every look and is locked), but a reviewer can rightly say that
"superior on ITU-T P.1203" here means "superior under a 4K-display, 2160p-top-rung scenario that the SSIM analysis of
the same paper contradicts", and that under the implementation's default display the ML would have lost P.1203 to MPC and BOLA
on RP9's real data. It is also the most likely way RP13 fails or passes P.1203 vs BBA for a reason unrelated to ABR.

**Fix (new files only; RP13 cannot change).**
1. Disclosure now: a paragraph in the RP13 report and in `AUDIT_R14.md` stating the exact P.1203 input (mode 0,
   device pc, display 3840x2160, ladder 144p-2160p, h264, 30 fps, no audio -> O21 = 5) and that the media played are
   320x180 VP9; and a labelled post-hoc sensitivity of the RP13 P.1203 tests recomputed from the player logs
   (`rows_final.jsonl` holds no rungs, `shards/m*.logs.jsonl.gz` do) under the 1080p display and the SSIM ladder.
2. For R14, `pipeline/metrics14.py` with `p1203_input14(session)`: resolutions = `ssim13.RES` (one ladder for both
   quality metrics), display 1920x1080 (the implementation's default and the range P.1203 was validated on), the
   audio assumption explicit (`"O21"` given as a constant, see 2.2), and PREREG_R14 naming these fields and
   registering the 4K variant as a reported sensitivity. The locked `extra_metrics.py` is not edited; `r14.play_one`
   adds the new key next to the old one.
3. Test: `tests14/test_p1203_input.py` asserting `set(P1203_LADDER14.values()) == set(f"{w}x{h}" for w, h in
   ssim13.RES)`, display == "1920x1080", and O46 of three fixed synthetic sessions equal to stored fixtures; plus a
   check that the ML-vs-comparator P.1203 differences on the 40 dry-run windows are reported under both inputs.

### 2.2 metrics-2 (medium): P.1203 is scored with audio assumed perfect and constant (O21 = 5.0); the implementation warns about it at every call, the pipeline's attempt to silence the warning does not work, and no report discloses it

**Evidence.** `extra_metrics.py:91: "I11": {"segments": [], "streamId": 1}`. The reference implementation then has
no audio scores and substitutes a constant: `itu_p1203/p1203Pq.py:188-191`:

```
        if not self.has_audio:
            duration = O22_len
            logger.warning("O21 has no scores, will assume constant high quality audio.")
            self.O21 = np.full(duration, 5.0)
```

`extra_metrics.py:106-110` wraps the call in `contextlib.redirect_stdout(...)`, `redirect_stderr(...)`, but the
package's logger was built with `logging.StreamHandler()` at import (`itu_p1203/log.py`), which binds the original
`sys.stderr`; the redirect changes `sys.stderr` and not the handler's stream. Every scored session therefore prints
`WARNING - p1203Pq - O21 has no scores, will assume constant high quality audio.` to the real stderr: my replay of
the gate's code path (`sim_reproduce.py`, below) printed one such line per session, and `p1203_experiment.py`
captured the same text from the logger. The result dict has no `O21` key (`O21 returned: absent in result`).
`grep -n -i 'audio\|O21' pipeline/*.md *.md` finds nothing outside `AUDIT_PROMPT_R14.md`.

**Size.** With an AAC-LC 128 kbit/s audio track declared instead (`I11` one segment), O46 falls by 0.09 on the 12
pilot sessions (mean 3.549 -> 3.460) and by 0.07 on the 400 RP9 windows (4.163 -> 4.091); the level shifts, the
comparison does not (ML-minus-comparator differences move by at most 0.02, `audio128` row of the table in 2.1). So this is a disclosure and hygiene finding, not a fairness one:
the paper must call the metric "P.1203 mode 0, video-only, audio quality fixed at MOS 5", and the ~42,000 warning
lines that RP13's 60 machines will emit (6000 windows x 7 sessions) are avoidable noise in the gate logs.

**Fix.** Disclose as above. In `metrics14.py`, pass the assumption explicitly (`"O21": [5.0] * duration` in the input,
which the implementation accepts, `p1203_standalone.py:129-130`) or keep `I11` empty and set
`logging.getLogger("itu_p1203").setLevel(logging.ERROR)` once; test that scoring a session emits no log record
(`caplog`) and that O46 is unchanged against `extra_metrics.p1203_o46` on fixed sessions.

### 2.3 metrics-3 (low): the SSIM table is locked but not regenerable, and the numbers quoted for it are the 60-segment means while sessions use 49 segments

**Evidence.** `pipeline/p13/ssim_ladder.json` records `clips` (file names and start offsets), the ffmpeg version string
and `encoded_kbps`, but no checksum of the four source clips (external, github.com/intel-iot-devkit/sample-videos,
`ssim13.py:37-38`) nor of the encodes; the encodes and the lossless source live in `/tmp/ssim13` (`ssim13.py:34`) and
are not committed. The table itself is in the lock (`R13.lock:182`), so every test that uses it is reproducible
given the table, but the table's derivation cannot be repeated bit for bit by a third party (the clips' content could
change upstream). The 14.2-21.0 dB range quoted for the table (`AUDIT_PROMPT_R14.md:62`; the file's `mean_db`: 14.19 ... 21.04)
is the mean over 60 segments. A session plays chunks 0..48 (`metrics13.py:29: q = [t[r][k % n_seg]
...]`, 49 chunks in both environments), whose means are 14.66 ... 21.51 dB:

```
python3 - (ssim table) -> max |db - (-10 log10(1-ssim))| = 0.0
mean_db over first 49 segments per rung: [14.66, 15.8, 16.81, 18.32, 19.12, 20.46, 21.0, 21.51]
segments with an SSIM inversion (higher rung, lower dB): 4  [(34, 2, 20.05, 20.04), (40, 2, 19.07, 19.06), (42, 2, 18.58, 18.57), (43, 2, 18.0, 17.99)]
```

The four inversions (rung 2 below rung 1 by 0.01 dB) matter only for the BBA port, which picks "the highest rung under
the size" (`fugu13.py:272-273`, `decide: return int(ok.max())`) where Puffer's `linear_bba.cc` picks the highest SSIM;
the deviation is 0.01 dB in 4 of 60 segments, in BBA's favour on bitrate, and negligible.

**Fix.** A new `pipeline/p14/ssim_ladder_provenance.json` with sha256 of the four clips as downloaded, of the lossless
concatenation and of the eight encodes, written by a small `ssim14_provenance.py` (no change to the locked table);
the paper quotes the 49-segment means or says "60-segment means". Test: `test_ssim_table.py` recomputing `db` from
`ssim`, asserting the 49-segment means, and asserting `len(t[0]) == 60 >= 49`.

### 2.4 metrics-4 (low): bitrate-type inputs are nominal rung bitrates while the bytes on the wire are 7.6-20.4% heavier; P.1203 is told h264 at 30 fps for a VP9 29.97 fps stream

**Evidence.** `metrics3.py:26: rates = [session.ladder.bitrates_kbps[r] / 1000.0 ...]` and `extra_metrics.py:82:
kbps = session.ladder.bitrates_kbps[rung]`, against `abr_v2/src/abr/config.py:56-58: "The real encodes are 7.6 to
20.4 percent HEAVIER than nominal on every rung"`; `realplayer/media/manifest.json` codec `vp09.00.31.08`,
`segment_duration_s 4.004` (120 frames at 29.97); `extra_metrics.py:86: "codec": "h264", ... "fps": 30.0` (the
implementation accepts only h264, `p1203Pv.py:502-509`). Identical in both environments, so no fairness effect; the
"bitrate" non-inferiority test (margin 2% of the comparator's mean, `claim13.py:28`) and P.1203's bitrate term are
tests on nominal values. **Fix:** one sentence in the metric definitions of the paper; optionally a descriptive
"delivered Mbit/s" column from the server log bytes in R14's report.

### What I checked and found sound

- **Linear QoE** (`metrics3.py:16-21`, `_qoe`: `sum(q)/n - (mu*sum(rebuf) + mu*startup)/n - smooth`, mu 16, smooth =
  sum|dq|/n, n = 49) matches the registered description "linear QoE with stall weight 16 and startup priced"
  (`PREREG9.md:142`). Re-derived on every committed row I was allowed to read (`identity_check.py`): 70,600 sessions
  (realplayer11 pilots 1,776; sealed_rp9 real+sim 18,298; sealed8 confirm8 16,500 and test8 33,000; s13_dry 440),
  `max|qoe_lin - identity(N=49)| = 1.78e-15`, `max|rebuffer_ratio - rebuffer/(rebuffer + 49 x 4.004)| = 0`, no
  violation of stalled == (stall_count > 0), longest <= rebuffer, p1203 in [1, 5]. That the identity holds with N = 49
  on every session also shows n = 49 everywhere: `simulator.n_segments_for` gives 49 for the 240 s windows
  (`puffer.py:29 WINDOW_S = 240`, `config.py:334 VIDEO_MARGIN_S = 40.0`; printed by `sim_reproduce.py`), the browser
  plays `n_segments=49` (`realplayer13/play.py:77`).
- **Stall metrics, startup, bitrate, switches** (`metrics3.py:30-48`): `stall_count` = segments with rebuffer > 1e-6,
  `longest_stall_s = max(stalls)` (excludes startup), `stalled` = any, `rebuffer_s` excludes startup, `startup_s`
  separate, `bitrate_mbps` = mean nominal rung rate. Browser side: `realplayer13/harness.py:232-245 to_session`
  (identical to realplayer11's; `diff` shows only the socket name and the sanity roster) builds the same `Session`:
  rungs = delivered rung after any abandonment (as the simulator's `StepResult.rung`, `simulator.py:92`), rebuffer of
  segment k = stalls that began while k was in flight (`player.html:120,133`), startup = first request to first
  "playing" (`player.html:122-123`). Independent re-implementation from the raw logs (`rederive_real.py`,
  `rederive_real2.py`): 1,179 pilot sessions and 9,128 RP9 real sessions, all 49 segments long, every stored real
  metric reproduced (max deviation 7.1e-15 on qoe_lin/bitrate, 0 on all stall metrics, startup, switches, abandons).
- **The browser-only "hiccup" rule** (`harness.py:66 STALL_BUFFER_S = 0.2`, `:227-229 stalls_of`): a "waiting" with
  >= 0.2 s buffered is not rebuffering. On 1,304 RP9 real windows the excluded waits are 62-206 per controller, almost
  all with >= 5 s buffered (append-time events), total 0.22-0.56 s per controller against stall totals of 47.5 (ML)
  to 294.5 s (Pensieve); the longest excluded wait is 0.17 s; the ML-minus-comparator mean rebuffer difference is
  the same to four decimals at thresholds 0.2 / 0.5 / 1.0 / 2.0 s / none (e.g. vs RobustMPC -0.0163 at every
  threshold, -0.0162 with none). The stored `hiccups` counts match the logs exactly (0 mismatches).
- **Real vs simulated startup**: the definitions agree, the browser adds a constant harness overhead: RP9 means
  0.718-0.726 s real against 0.302 s simulated for every controller (Pensieve 0.726/0.399), i.e. +0.42 s for all
  (connection set-up, TTFB, first "playing"). It cancels in every paired test and is below the 0.25 s floor only as a
  difference; worth one sentence in the report for the risk section.
- **P.1203 pipeline mechanics**: `p1203_input` (`extra_metrics.py:66-94`) turns startup > 0.05 s into a stall at
  media time 0 and each segment's rebuffer > 0.05 s into a stall at k x 4.004 s, in both environments; sub-0.05 s
  stalls are rare and not asymmetric (RP9 real: ML 0 of 23, BOLA 1 of 32, RobustMPC 0 of 32, MPC 8 of 172,
  Pensieve 9 of 242; `short_stalls.py`); no segment ever carries two stalls. `metrics4` fails loud on NaN
  (`p4.py:61-66`), `p4.py:55-58` refuses to run without itu-p1203. The package is pinned by commit on every machine
  (`rp9_machine_setup.sh:27: git+...itu-p1203.git@124b07dc...  # 1.11.0`; this machine's `direct_url.json` carries
  the same commit). The stored `p1203` of 1,000 real sessions was reproduced exactly by re-scoring the rebuilt
  sessions (`p1203_mapping.py` asserts it).
- **SSIM per segment and the SSIM metrics** (`metrics13.py:26-35`): chunk k uses column k mod 60 of the table at the
  delivered rung in both environments (`r13.py:65 {**metrics4(s), **session_ssim(s)}`;
  `realplayer13/play.py:35-40 _real_metrics ... {**metrics4(s), **session_ssim(s)}`), the same indexing as the
  simulator's real sizes (`simulator.py:165 row[ps.segment_index % len(row)]`) and Fugu's planner
  (`fugu13.py:164-165`). `ssim_qoe = ssim_db - 48/49 x ssim_var_db - 20 x rebuffer_s/49` holds on all 440 dry-run
  sessions (3.6e-15). The table's dB column equals -10 log10(1 - ssim) clamped to [0, 60] exactly (max difference
  0.0), as Puffer's `abr_algo.cc:6-11`.
- **SSIM-QoE is Fugu's objective**: `puffer.hh:22-23 REBUFFER_LENGTH_COEFF = 20; SSIM_DIFF_COEFF = 1`;
  `puffer.cc get_qvalue: ans = curr_ssims_[i][curr_format]; if (not (is_init_ and i == 0)) ans -= ssim_diff_coeff_ *
  fabs(...); ... - rebuffer_length_coeff_ * real_rebuffer` (fetched from StanfordSNR/puffer at 7694567 into the
  scratch directory); `fugu13.py:44-45` and `metrics13.py:18,33-35` use the same constants and the same first-chunk
  rule. Startup is in neither (Puffer's planner starts with a chunk already acknowledged). Puffer publishes SSIM,
  SSIM variation and stall time separately; the per-chunk mean "SSIM-QoE" is this study's aggregation of Fugu's
  objective and is labelled as such (`R13_DESIGN.md:115-116`).
- **Same code in both environments**: `metrics4` + `session_ssim` on a `Session` in `r13.play_one` and in
  `realplayer13/play._real_metrics`; `claim13.TESTS`/`SECONDARY` keys (`claim13.py:27-31`) are all produced by both.
  Replaying windows 0-2 of the burned RP9 week through `r13.play_one` for the 11 specs of the dry run reproduced
  `p13_runs/s13_dry/rows.jsonl` exactly (`sim_reproduce.py`: 33 sessions, 20 metrics each, worst difference 0.0).
- **Claim-level checks that touch metrics**: NI margins as registered (`claim13.py:28`: startup max(10%, 0.25 s),
  bitrate 2%, ssim_db 0.2 dB; test13 look.json shows margins 0.25 / 0.199 / 0.2 against Fugu).

### Not verified / open

- The R13 real-player pilots that justified the metric list (`realplayer13/runs/r11c_pool.jsonl`,
  `pipeline/p13_runs/rp9/score_r11c.json`, `score_r13a.json`) are marked "(local)" in the LEDGER and are not in the
  repository; `realplayer13/runs` does not exist here. The browser SSIM/P.1203 path was therefore exercised on
  realplayer11 logs through realplayer13's identical `to_session`, not on R13 pilot rows. The R14 pipeline should
  commit pilot rows (they are development data).
- The SSIM table cannot be regenerated here (no clips, no network to the clips, no hashes): its values were checked
  for internal consistency only.
- P.1203 was not executed on the worker machines; the pin was read, not run there.
- Sealed rows (confirm13, test13, RP10, S11, RP13) were not opened; `look.json` files were read for the margins only.
- The P.1203 sensitivity was measured on RP9's week (r10b, RP9's pool) because no R13-pool browser rows are in the
  repository; the direction of the effect (the 4K display rewards the highest-bitrate controller) does not depend on
  the pool, but the RP13 margins under other inputs are not known until the RP13 logs are scored post hoc.

### Commands run (scratch directory `.../scratchpad/r14/metrics/`)

- `identity_check.py`: the QoE / rebuffer-ratio / SSIM-QoE identities on every allowed rows file (output quoted above).
- `rederive_real.py`, `rederive_real2.py <rows.jsonl>`: independent metrics from the player logs, hiccup statistics,
  real-vs-sim means (robust reader for the multi-member gzip logs, after Python's `gzip` failed on
  `r10b_extra2` and `sealed_rp9` with `invalid block type`, the same cut members `gate_rp9.log_lines` handles).
- `sim_reproduce.py 0 1 2` (run from `/home/user/fc-abr/abr_v2`): replay against `s13_dry/rows.jsonl`.
- `p1203_experiment.py`, `p1203_mapping.py 250`, `p1203_mapping2.py 400`: the P.1203 input variants.
- `short_stalls.py`: sub-0.05 s stalls and multi-stall segments per controller.
- `curl` of `src/abr/puffer.{cc,hh}`, `src/abr/abr_algo.{cc,hh}`, `src/scripts/helpers.py` at puffer commit 7694567.
