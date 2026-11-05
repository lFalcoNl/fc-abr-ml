"""X3 sweep table (LEDGER_X3 sections 1, 2, 4 + A2): per variant, Screen B on D300 paired vs B0 (and vs the g8c pick) and Screen A on held-out E.
  python3 -I sweep_table.py V1,V2,...      -> results/SWEEP.md, results/sweep.json"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "w3" / "recal15"))
import score_x3 as SX  # noqa: E402
import fit_bins as FB  # noqa: E402
import rq  # noqa: E402

PICK = SX.P40
H = [int(np.flatnonzero(rq.GRID == g)[0]) for g in (2, 3, 4, 6, 8, 12, 16)]
TAUS = np.asarray(rq.TAUS, float)
KAPPA = json.loads((HERE / "results" / "validation.json").read_text())["kappa"]


def offline(V, mapfile):
    d = dict(np.load(SX.OUT / "models" / V / "E_tables.npz"))
    m = json.loads(Path(mapfile).read_text())
    cal = FB.apply_bins(d["table"].astype(float), FB.bin_of(d["lvl"], m["bins"]), {k: np.asarray(v, float) for k, v in m["h"].items()})
    z = np.log(np.maximum(d["R"].astype(float), 1.0) / d["lvl"][:, None])[:, H]
    q = cal[:, :, H]
    e = z[:, None, :] - q
    pin = np.maximum(TAUS[None, :, None] * e, (TAUS[None, :, None] - 1) * e)
    slow = d["stratum"] == 1
    p50 = q[:, int(np.flatnonzero(np.isclose(TAUS, 0.5))[0]), :]
    out = {}
    for s, sel in (("pooled", np.ones(len(z), bool)), ("slow", slow)):
        out[s] = {"pin": float(pin[sel].mean()), "pin_low": float(pin[sel][:, TAUS <= 0.2 + 1e-9].mean()), "mae50": float(np.abs(z - p50)[sel].mean()),
                  **{f"cov_{k}": float((z < q[:, int(np.flatnonzero(np.isclose(TAUS, t))[0]), :])[sel].mean()) for k, t in (("P05", .05), ("P20", .2), ("P50", .5))}}
    return out


def main():
    vs = sys.argv[1].split(",")
    D = [w["i"] for w in json.loads((HERE / "lists" / "D300.json").read_text())["windows"]]
    keys = [(i, i % 2) for i in D]
    g8 = SX.rows(str(SX.VAL / "sel_v2ms" / f"{PICK}.sd*.jsonl"))
    R = {V: SX.rows(str(SX.OUT / "rows" / V / "*.jsonl")) for V in ["B0"] + [v for v in vs if v != "B0"]}
    off = {"G8C": offline("G8C", HERE.parent / "w3" / "recal15" / "rq_map_bins_x1.json")}
    for V in R:
        off[V] = offline(V, SX.OUT / "models" / V / "rq_map.json")
    res = {"kappa": KAPPA, "variants": {}}
    L = ["# X3 forecaster training-variant sweep (D300 screen, 2 seeds; LEDGER_X3)\n",
         f"S = dVMAF - {KAPPA:.0f} dReb (pooled 50/50). Paired per window, 95% recording-clustered bootstrap. Offline: held-out E (339 windows, 42 slow), "
         "after each variant's own rq map; horizons 2-16 s; w_eq = 1 - MAE50_slow / MAE50_slow(g8c).\n",
         "| variant | S vs B0 [95%] | dVMAF vs B0 (slow) | dReb vs B0 (slow) | S vs g8c pick | slow pinball | slow low-tail pin | slow cov P05/P20/P50 | w_eq slow | pooled pinball |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for V in R:
        if len([k for k in keys if k in R[V]]) < len(keys):
            L.append(f"| {V} | incomplete ({len(R[V])} rows) |")
            continue
        sb = SX.stat(SX.paired(R[V], R["B0"], keys), D)
        sg = SX.stat(SX.paired(R[V], g8, keys), D)
        Sb, Sg = SX.S_of(sb, KAPPA), SX.S_of(sg, KAPPA)
        o = off[V]["slow"]
        weq = 1 - o["mae50"] / off["G8C"]["slow"]["mae50"]
        res["variants"][V] = {"vs_B0": {k: {x: v[x] for x in ("pooled", "slow", "normal", "lo", "hi")} for k, v in sb.items()}, "S_vs_B0": Sb,
                              "vs_g8c": {k: {x: v[x] for x in ("pooled", "slow", "normal", "lo", "hi")} for k, v in sg.items()}, "S_vs_g8c": Sg,
                              "offline": off[V], "w_eq_slow": weq}
        L.append(f"| {V} | {Sb['S']:+.3f} [{Sb['lo']:+.3f}, {Sb['hi']:+.3f}] | {sb['vmaf']['pooled']:+.3f} ({sb['vmaf']['slow']:+.3f}) | "
                 f"{sb['reb']['pooled']:+.5f} ({sb['reb']['slow']:+.5f}) | {Sg['S']:+.3f} [{Sg['lo']:+.3f}, {Sg['hi']:+.3f}] | {o['pin']:.4f} | {o['pin_low']:.4f} | "
                 f"{o['cov_P05']:.3f}/{o['cov_P20']:.3f}/{o['cov_P50']:.3f} | {weq:+.3f} | {off[V]['pooled']['pin']:.4f} |")
    o = off["G8C"]
    L.append(f"| g8c (pick's nets, reference) | | | | | {o['slow']['pin']:.4f} | {o['slow']['pin_low']:.4f} | {o['slow']['cov_P05']:.3f}/{o['slow']['cov_P20']:.3f}/"
             f"{o['slow']['cov_P50']:.3f} | 0 | {o['pooled']['pin']:.4f} |")
    res["g8c_offline"] = o
    (HERE / "results" / "SWEEP.md").write_text("\n".join(L) + "\n")
    (HERE / "results" / "sweep.json").write_text(json.dumps(res, indent=1, default=float))
    print("\n".join(L))


if __name__ == "__main__":
    main()
