#!/usr/bin/env python3
"""Write pipeline/SPLITS.json: the recording-level train / dev / test split of the research loop.

* train: the training recordings of the real10 split (evidence/real10/scenarios.json, "train"), the
  recordings every admissible forecaster was trained on.
* dev: every window this project has already scored outside training: the v4 development pool
  (v1 validation, v2 external, v1 test, Irish 4G; names from a committed v4 dev run) and the eb0711a GPS
  pool. eb0711a windows whose recording is a train recording stay in train (6 recordings): no recording
  is on two sides.
* test: the Lumos5G traces (pipeline/fetch_test.sh), never acquired or scored by this project before.
  Scenarios come from bandwidth only (common.assign_scenarios). Only counts are printed here.

Run once, before PREREG.md is committed; afterwards SPLITS.json never changes.
"""
from __future__ import annotations

import json
from collections import Counter

from common import (ABR, BANDS, LUMOS_COMMIT, PIPE, assign_scenarios, load_json, lumos_recordings, recording_of,
                    sha256_text, windows_of)


def norm(rec: str) -> str:
    """dataset/recording-stem: the loaders and manifests spell mode folders differently."""
    parts = rec.split("|")[0].split("#")[0].split("/")
    return f"{parts[0]}/{parts[-1]}"


def main() -> None:
    if (PIPE / "SPLITS.json").exists():
        raise SystemExit("SPLITS.json exists and is frozen")
    real10 = load_json(ABR / "evidence/real10/scenarios.json")
    train_raw = sorted({r for s in real10["scenarios"] for r in s["split"]["train"]})
    # Irish 5G pieces are named by session plus content digest in the real10 manifest and by session plus
    # piece index elsewhere: their train / dev separation is checked by digest (dev_eval.check_digests)
    # the first time the raw data is loaded; a dev window whose digest is a train digest is excluded then.
    train = sorted({norm(r) for r in train_raw if not r.startswith("ireland_5g/")})

    dev_rows = load_json(ABR / "evidence/real10/v4/dev/v4_d23_xf/rows.json")["rows"]
    dev_v4 = sorted({r["name"] for r in dev_rows})
    gps = load_json(ABR / "evidence/gps_scenarios/scenarios.json")
    gps_wins = sorted({w["window"] for w in gps["pool"]})
    tr = set(train)
    gps_dev = [w for w in gps_wins if norm(w) not in tr]
    gps_moved = sorted({norm(w) for w in gps_wins if norm(w) in tr})
    dev = sorted(set(dev_v4) | set(gps_dev))
    clash = {norm(w) for w in dev} & tr
    assert not clash, f"dev windows from train recordings: {sorted(clash)[:5]}"

    recs = lumos_recordings()
    wins = windows_of(recs)
    sc = assign_scenarios(wins)
    test = [{"window": w.name, **sc[w.name]} for w in wins]
    test_names = sorted(t["window"] for t in test)
    test_recs = sorted({recording_of(n) for n in test_names})
    assert not ({norm(r) for r in test_recs} & (tr | {norm(w) for w in dev}))

    out = {
        "created": "2026-10-09",
        "train": {"recordings": train_raw, "source": "abr_v2/evidence/real10/scenarios.json split.train",
                  "rule": "Irish 5G pieces are identified by content digest; any dev window of a train digest "
                          "is excluded from dev at the first raw-data load (dev_eval.check_digests)"},
        "dev": {"windows": dev, "n_windows": len(dev), "n_recordings": len({norm(w) for w in dev}),
                "sources": {"v4_dev_pool": "abr_v2/evidence/real10/v4/dev/v4_d23_xf/rows.json",
                            "eb0711a_gps_pool": "abr_v2/evidence/gps_scenarios/scenarios.json"},
                "eb0711a_recordings_kept_in_train": gps_moved},
        "test": {"dataset": "Lumos5G Verizon 4G/5G traces, SIGCOMM'21 artifact", "commit": LUMOS_COMMIT,
                 "windows": test, "n_windows": len(test), "n_recordings": len(test_recs),
                 "sha256_window_list": sha256_text("\n".join(test_names)),
                 "scenario_rule": "common.assign_scenarios, bands " + json.dumps(BANDS)},
    }
    (PIPE / "SPLITS.json").write_text(json.dumps(out, indent=1))
    per = Counter(t["scenario"] for t in test)
    print(f"train {len(train_raw)} recordings; dev {len(dev)} windows; test {len(test)} windows / {len(test_recs)} "
          f"recordings; windows per test scenario {dict(sorted(per.items(), key=lambda x: int(x[0][1:])))}")


if __name__ == "__main__":
    main()
