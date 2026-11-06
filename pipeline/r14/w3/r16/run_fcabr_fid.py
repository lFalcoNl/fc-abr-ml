"""R16 browser-proxy evaluator for fcabr cells (C2..C4 sessions): fcabr's own screen stage (python3 -m fcabr.pipeline screen ...) with sim15's screen
options replaced by a browser-fidelity profile (r16/profiles/final_j<m>.json: its "common" fields + its "ml" arm fields), exactly as cand15/screen._fid
does for the W3 screen.  The ML instance rule (imod), scoring and manifests are fcabr's.  Comparator rows of the same profile/member come from W3.
  python3 -I r16/run_fcabr_fid.py --fidelity PROFILE.json screen --w3 W3_ROOT --list sel --config CONFIG [--shard K/N] [--out DIR]
(FCABR_PATH or the default fcabr checkout must be importable; use a separate --out per profile member.)"""
import dataclasses
import json
import os
import runpy
import sys
from pathlib import Path

# Sessions are played in this (main) process; fcabr's InlineScorer spawns a clean scoring worker that re-imports this file as
# __mp_main__ and must NOT import run15/sim14 (score_main asserts that), so everything runs only under __main__.
if __name__ == "__main__":
    W3 = Path(__file__).resolve().parents[1]
    i = sys.argv.index("--fidelity")
    prof_path = Path(sys.argv[i + 1])
    prof = json.loads(prof_path.read_text())
    del sys.argv[i:i + 2]
    sys.path.insert(0, os.environ.get("FCABR_PATH", "/home/user/fc-abr-w6/pipeline/r14/fcabr"))
    sys.path.insert(0, str(W3 / "cand15"))
    import run15 as R  # noqa: E402

    R.SCREEN_OPTS_V2 = dataclasses.replace(R.SCREEN_OPTS_V2, **prof.get("common", {}), **prof.get("arms", {}).get("ml", {}))
    # the profile is part of the run identity (manifest run_key + every row's run_key): rows of different profiles can't share an output
    import hashlib  # noqa: E402
    import fcabr.pipeline.manifest as FM  # noqa: E402
    assert "fcabr.pipeline.screen" not in sys.modules
    assert "--cache" not in sys.argv, "RowCache is content-keyed without the profile: not allowed under a fidelity profile"
    fid = {"fidelity_sha256": hashlib.sha256(prof_path.read_bytes()).hexdigest(),
           "fidelity_profile": prof,
           "screen_opts_v2": {k: getattr(R.SCREEN_OPTS_V2, k) for k in ("stall_floor_s", "dl_scale", "overhead_s", "start_delay_s",
                                                                        "gap_s", "gap1_s", "gap2_s", "qc_delay_s")}}
    _identity = FM.identity

    def identity(*a, params=None, **k):
        return _identity(*a, params={**(params or {}), **fid}, **k)
    FM.identity = identity
    import fcabr.pipeline.screen as FS  # noqa: E402
    FS.identity = identity
    print("fidelity:", {k: getattr(R.SCREEN_OPTS_V2, k) for k in ("stall_floor_s", "dl_scale", "overhead_s", "start_delay_s", "gap_s", "gap1_s", "gap2_s")}, flush=True)
    sys.argv = ["fcabr.pipeline"] + sys.argv[1:]
    runpy.run_module("fcabr.pipeline", run_name="__main__")
