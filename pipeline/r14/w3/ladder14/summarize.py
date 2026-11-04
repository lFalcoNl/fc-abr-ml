"""Pilot summary: per-arm means, ML (5-seed mean per window) minus comparator paired differences, 95% window-bootstrap CIs."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "pilot"
ML = [f"ml_s{k}" for k in range(5)]
CMP = ["dashjs_throughput", "dashjs_bola", "robustmpc_vq"]
KEYS = ["yin_qoe", "rebuffer_ratio", "vmaf_mean", "stall_count", "stall_s", "startup_s", "bitrate_kbps", "switches", "p1203", "abandons"]
PRIMARY = KEYS[:3]
B = 10000


def load(arm: str, which: str) -> dict[int, dict]:
    p = OUT / f"{arm}.jsonl"
    return {e["i"]: e[which] for e in map(json.loads, p.read_text().splitlines() if p.exists() else []) if e.get(which)}


def table(which: str) -> dict:
    rows = {a: load(a, which) for a in ML + CMP}
    idx = sorted(set.intersection(*(set(r) for r in rows.values())))
    def col(a: str, k: str) -> np.ndarray:
        return np.array([np.nan if rows[a][i].get(k) is None else rows[a][i][k] for i in idx], float)
    mlm = {k: np.nanmean([col(a, k) for a in ML], axis=0) for k in KEYS}
    rng = np.random.default_rng(14)
    res = {"n_windows": len(idx), "means": {}, "diffs": {}}
    for k in KEYS:
        res["means"][k] = {"ml_5seed": float(np.nanmean(mlm[k])), **{a: float(np.nanmean(col(a, k))) for a in CMP},
                           **{a: float(np.nanmean(col(a, k))) for a in ML}}
        for c in CMP:
            d = mlm[k] - col(c, k)
            ok = ~np.isnan(d)
            dd = d[ok]
            if not len(dd):
                continue
            bm = np.array([dd[rng.integers(0, len(dd), len(dd))].mean() for _ in range(2000)])
            res["diffs"][f"{k}|{c}"] = {"mean": float(dd.mean()), "lo": float(np.percentile(bm, 2.5)), "hi": float(np.percentile(bm, 97.5))}
    return res


def fmt(x: float) -> str:
    return f"{x:.4g}" if abs(x) < 1e4 else f"{x:.0f}"


def main() -> None:
    out, md = {}, ["# ladder14 pilot summary (dev, rp9 positions 0-199, physics v5, real-media ladder)\n"]
    for which, title in (("m", "full session (~100 segments)"), ("m50", "first 50 segments (~100 s)")):
        t = table(which)
        out[which] = t
        md.append(f"\n## {title}, n = {t['n_windows']} windows\n")
        arms = ["ml_5seed", *CMP]
        md.append("| metric | " + " | ".join(arms) + " |\n|---|" + "---|" * len(arms))
        for k in KEYS:
            md.append(f"| {k}{' (primary)' if k in PRIMARY else ''} | " + " | ".join(fmt(t["means"][k][a]) for a in arms) + " |")
        md.append("\nPaired ML(5-seed mean) minus comparator, mean [95% window-bootstrap CI]:\n")
        md.append("| metric | " + " | ".join(CMP) + " |\n|---|" + "---|" * len(CMP))
        for k in KEYS:
            cells = []
            for c in CMP:
                d = t["diffs"].get(f"{k}|{c}")
                cells.append("n/a" if d is None else f"{fmt(d['mean'])} [{fmt(d['lo'])}, {fmt(d['hi'])}]")
            md.append(f"| {k} | " + " | ".join(cells) + " |")
    (OUT / "summary.json").write_text(json.dumps(out, indent=1))
    (OUT / "SUMMARY.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
