"""R15 N1' (srch_traj) port check: fcabr ``..._traj16`` against W3's srch_traj on a fixed SEL set (both stacks).

. env (FCABR_W3 = a checkout with srch_traj, FCABR_EXTRA_LEVERS='{"srch_traj": 16}', f100/K76 variables)
python3 -I tests/equivalence/traj_check.py N_PER_STRATUM      -> results/<config>/TRAJ_CHECK.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import stacks  # noqa: E402


def main() -> int:
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 12
    ws = stacks.setup()["windows"]
    pick = [w for st in ("slow", "normal") for w in [w for w in ws if w["stratum"] == st][:n]]
    rows = []
    for w in pick:
        r = stacks.compare(w, w["i"] % 5)  # imod instance
        rows.append(r)
        print(w["i"], w["stratum"], r["identical"], r["first_diff"], flush=True)
    out = {
        "variant": stacks.VARIANT,
        "extra_levers": stacks.EXTRA_LEVERS,
        "config": stacks.CONFIG,
        "windows": [r["i"] for r in rows],
        "sessions": len(rows),
        "identical": sum(r["identical"] for r in rows),
        "decisions_compared": sum(r["n_decisions"] for r in rows),
        "not_identical": [r["i"] for r in rows if not r["identical"]],
    }
    d = HERE / "results" / stacks.CONFIG
    d.mkdir(parents=True, exist_ok=True)
    (d / "TRAJ_CHECK.json").write_text(json.dumps(out, indent=1) + "\n")
    print("TRAJ CHECK", {k: v for k, v in out.items() if k != "windows"})
    return 0 if out["identical"] == out["sessions"] else 1


if __name__ == "__main__":
    sys.exit(main())
