# HANDOFF_W1: from the Fable R14 session (session_01DiwyE24NoSTbHSzsEbVvJB, branch claude/r14-fable) to the real-world-plan session

Written 2026-11-03 21:10Z on the owner's switch to PLAN_REALWORLD.md (DECISIONS.md 21:30Z on main). Everything below is committed on
claude/r14-fable (main merged in up to 26869652). Records: STATE.json `fable_session`, DECISIONS.md (entries 14:40Z..21:02Z),
LEDGER.jsonl (R14F-dev-1/2, R14F-dev-pool-parity results; R14F-dev-3 and R14F-dev-sabre-parity hypotheses unused), AUDIT_R14F.md.

## 1. Built and tested (carries over to the real-world plan)
- **Vendored upstream code, unmodified, pinned**: `third_party/manifest14.json` (108 files: URL, commit, sha256 each) written by
  `pipeline/r14/vendor14.py` (`init|fetch|verify|verify --online`). Puffer StanfordSNR/puffer@7694567162669c9067123bcf09c7f1a712f42e7e
  (linear_bba, mpc, robust_mpc, puffer_ttp + the util headers they include; channel/socket/ws_media_server for reference only),
  dash.js Dash-Industry-Forum/dash.js@a9a8542cd7e6257116be4046ebf16ac49e1cec91 (14 source files; npm tarball dashjs@5.2.1),
  Pensieve hongzimao/pensieve@1120bb173958dc9bc9f2ebff1a8fe688b6f4e93c (12 files), Fugu released TTP `bbr-20220115-1.tar.gz`
  (gs://puffer-models/puffer-ttp/, 60 members). Tarballs are NOT in git (`.gitignore` *.tgz/*.tar.gz): run
  `python pipeline/r14/vendor14.py fetch && python pipeline/r14/vendor14.py verify` on a fresh clone.
  Test: `cd pipeline && python3 -m pytest -q -p no:cacheprovider r14/test_vendor14.py` (fails on one flipped byte / missing / extra file).
- **C++ I/O-only adapter** `third_party/puffer_shim/` (CMakeLists.txt, include/{ws_client.hh,channel.hh,config.h} stand-ins that only
  store and serve values, adapter.cc): compiles the vendored .cc files where they sit, unchanged; JSON lines over stdin/stdout, process
  kept alive per arm. Build: `python pipeline/r14/released14.py build` (writes `third_party/puffer_shim/build/stamp14.json`, sha256 of
  inputs + binary; build/ is gitignored). `build/puffer_adapter --selftest` -> SELFTEST OK for all 4 algorithms.
  Needs: `apt-get install -y libyaml-cpp-dev nlohmann-json3-dev cmake g++`; libtorch from the installed torch 2.14.1 wheel
  (`python -c 'import torch;print(torch.utils.cmake_prefix_path)'`, CPU lib). Disclosed build facts: compiled as C++20 (torch headers),
  `<filesystem>` instead of the experimental header.
- **`pipeline/r14/released14.py`**: `PufferArm` (abr_v2 Policy protocol `abr_v2/src/abr/policy/base.py:42-57`; no fetch_rule, no
  wrapper), `build_released(name)` reads only `pipeline/comparator_defaults14.json` (registered: fugu, bba, mpc, robustmpc; dashjs and
  pensieve listed, not registered; every parameter with value, source file:line at the pin, class), `fetch_none` (no abandonment:
  Puffer's published behaviour), `observation_from_state` / `observation_from_browser` (unit conversion only), `bind_sim` (SimTCP for
  Fugu as `from_findings14.py:808-810`), `parity`. Latency median/p99 ms over 200 windows: fugu 1.49/17.9, bba 0.03/0.74, mpc 0.05/3.5,
  robustmpc 0.09/3.4.
  Tests (13 pass): `cd pipeline && python3 -m pytest -q -p no:cacheprovider r14/test_vendor14.py r14/test_defaults14.py r14/test_released14.py`
  (build integrity + vendored files byte-identical after build, selftest, 2000-observation pass-through, prohibited wrappers, unit round-trip).
- **Parity, rp9 200 windows** (`pipeline/r14/results_released14/parity_rp9.md`, LEDGER R14F-dev-pool-parity dev_result): disagreements
  per 1000 decisions of our ports vs the released code: BBA 0.0; Fugu 19.5 (183/187 on the last segment, released code shortens its
  lookahead `puffer.cc:66-68`; 0.4 mid-session; Q gaps median 1.4e-5, max 0.316); MPC 411; RobustMPC 513. So no earlier MPC/RobustMPC
  margin (RP13, D1-D3) transfers to the released arms.
- **Claim/statistics (T3)**: `pipeline/claim14.py` Holm family (PRIMARY_METRICS qoe_lin, rebuffer_s vs each `comparators()`; secondary
  tests never decide; PER_SEED_RULE direction; `holm`, `holm_decide`, `power_table`), `pipeline/test_claim14.py` (30 pass),
  `pipeline/prereg14_check.py` (OK), `pipeline/r14/power14.py` -> `pipeline/r14/results_power/{shrinkage_rp13,power_r14}.md`:
  RP13 browser-vs-sim shrinkage per comparator/metric (recording-clustered CI), power tables, 230 s lane-time per slot-window from the
  RP13 logs, N(K) table for an 8 h look on 50 machines. Numbers are for the OLD pool; rerun for the new one.
- **Phase B gate/harness fixes** (review_phaseB.md H1-H3, M1-M5, L1-L11 except L5): verified; sweep `pipeline/r14f/TESTS.md` 28/29
  PASS, item 15's 6 failures are environmental and identical on main (onnxscript missing; datasets/real_traces zip absent).
- **Burned RP13-week window cache**: `datasets/puffer/windows6_rp13.{npz,json}` (6000 windows, sha256 90dceff0...16c9f7, commit
  ba219389); load via puffer6 with FIRST_DAY["rp13"]=dt.date(2023,12,1), KEEP6 6000, SEALED_OK True. train6 cache built locally only.
- **Dev results**: R14F-dev-1 the trigger carries the ML's gains (planner QoE Shapley share -0.09); R14F-dev-2 all r11c variants
  rejected; T1 (other session) REJECT; D1-D4 (coordinator) done. **Candidate stays r11c** (`pipeline/p11_specs/cand_r11c.json`).

## 2. Half-done (stopped on the switch; files on disk, tests may not pass)
- **T4 speed-ups**: `gate_r14.py build-cache` (`cmd_build_cache`, WEEK_CACHE `pipeline/p14/week_cache`, CACHE_REC/META), keeper
  `install-cache`, `pipeline/test_gate_r14_cache.py`, RP14_WORKER.md pre-setup rewrite, launch_checklist_r14.md: the agent was mid-way
  ("fix my test cuts"); run `python3 -m pytest -q pipeline/test_gate_r14_cache.py` and the gate self-test before trusting them.
- **Sabre BOLA-E** (`pipeline/r14/sabre14.py`, `vendor_sabre14.py`, `third_party/manifest_sabre14.json`, sabre@09b03bb0, results in
  `pipeline/r14/results_sabre14/parity_rp9.md`): runs; shadow disagreement 804/1000 vs our BOLA port; Sabre's own BOLA-E abandons
  5.55 times per window on our media (QoE 9.6 vs 13.0): its player model does not match ours. Superseded by dash.js BOLA.
- **Wiring never done** (design `pipeline/r14f/design_default_pool.md` section 6 + the T2 report in STATE.json `wiring_pending`):
  from_findings14 rule "none"/build_released/bind_sim/arms_def; claim14.comparators() = released14.registered(); gate pool_specs via
  build_released + hash refusal; realplayer14 control.py make_policy/bind + player.html rule "none"; rp14_machine_setup.sh apt + build
  + fetch; lock_r14 coverage of manifest14.json, puffer_shim/** (not build/), comparator_defaults14.json, released14.py.
- PREREG_R14.md: sections 3/8 are T3's Holm draft for the old pool; section 2 (pool) and register rows D2-D5/D9 are stale.

## 3. Open questions for the owner (design sections 5, 7.5)
Q4 Fugu's TCP_INFO in a browser/dash.js setting (served by our segment server's tcpinfo?); Q5 Fugu on chunks outside its training
range; Q6 dash.js player buffer/startup defaults vs the harness's 15 s/6 s; Q7 dash.js 5.2.1 vs 4.7.4; Q11 chunk-0 rule for every arm.

## 4. Gotchas
- Network: `gh api` is blocked for the upstream repos (403); `raw.githubusercontent.com/<repo>/<commit>/<path>`, `git ls-remote`, npm,
  PyPI, apt and storage.googleapis.com work; `download.pytorch.org` is blocked (torch comes from PyPI).
- libtorch: use the torch wheel's cmake prefix; C++20 is required by torch 2.14 headers; the npm dash.js tarball ships only dist/
  (a Node shim needs the raw source files from GitHub).
- Locks: `python pipeline/lock_rp10.py check`, `lock_s11.py check`, `lock_r13.py check` must print OK before/after any work (they do now).
  Never open sealed_* rows except the burned RP13 (LEDGER burn event); never rerun a sealed look; LEDGER hypothesis line before any run.
- Merging main into this branch conflicts in DECISIONS.md/STATE.json/LEDGER.jsonl every time; keep both sides (LEDGER is append-only).
- `realplayer/media` must be restored from `realplayer/media_rp9_archive` for the locks to pass on a fresh machine.
