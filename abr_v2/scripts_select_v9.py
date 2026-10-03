#!/usr/bin/env python3
"""Apply V9_SELECTION_RULE.md to the sweep, mechanically. Writes evidence/v9/selection.json."""
import json
from pathlib import Path

d = json.loads(Path("artifacts/v9_sweep.json").read_text())
res, v8k = d["results"], d["v8_knobs"]
v8 = next(r for r in res if r["knobs"] == v8k)


def conservative_key(k):
    # rule 2 order: lower delta, horizon budget on, lower veto, lower max_up, shorter window
    return (k["delta"], not k["horizon_budget"], k["stall_veto_threshold"], k["max_up"], k["resid_window"])


top = max(r["agg_qoe"] for r in res)
tied = [r for r in res if r["agg_qoe"] >= top - 0.01]
best = min(tied, key=lambda r: conservative_key(r["knobs"]))
adopt = best["agg_qoe"] > v8["agg_qoe"] + 0.01 and best["stall_s"] < v8["stall_s"]

print(f"v8 config   {v8k}\n   val QoE {v8['agg_qoe']:.3f} (synthetic {v8['synthetic']['qoe']:.3f}, real "
      f"{v8['real']['qoe']:.3f}); stall {v8['stall_s']:.1f} s (synthetic {v8['synthetic']['stall_s']:.1f}, "
      f"real {v8['real']['stall_s']:.1f})")
print(f"\ntop 8 by validation QoE:")
for r in sorted(res, key=lambda r: -r["agg_qoe"])[:8]:
    print(f"   {r['agg_qoe']:.3f}  stall {r['stall_s']:6.1f}  syn {r['synthetic']['qoe']:.3f} real "
          f"{r['real']['qoe']:.3f}  {r['knobs']}")
print(f"\nselected    {best['knobs']}\n   val QoE {best['agg_qoe']:.3f} (synthetic {best['synthetic']['qoe']:.3f}, "
      f"real {best['real']['qoe']:.3f}); stall {best['stall_s']:.1f} s (synthetic "
      f"{best['synthetic']['stall_s']:.1f}, real {best['real']['stall_s']:.1f})")
print(f"   vs v8: QoE {best['agg_qoe'] - v8['agg_qoe']:+.3f}, stall {best['stall_s'] - v8['stall_s']:+.1f} s "
      f"-> {'ADOPT as v9' if adopt else 'NOT ADOPTED: v8 stands'}")
Path("evidence/v9").mkdir(parents=True, exist_ok=True)
Path("evidence/v9/selection.json").write_text(json.dumps({
    "rule": "V9_SELECTION_RULE.md", "v8_knobs": v8k, "v8_val": v8, "selected": best,
    "n_tied_within_0.01": len(tied), "adopted": adopt}, indent=2))
