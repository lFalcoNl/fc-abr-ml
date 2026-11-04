"""Step A report from diag/dec_new.jsonl, dec_old.jsonl and the ood_*.npz files -> diag/DIAG.md, diag/diag.json."""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE / "diag"
TOP = 7
TOPKBPS = 5902.2


def rows(tag: str) -> list[dict]:
    return [json.loads(x) for x in (OUT / f"dec_{tag}.jsonl").read_text().splitlines() if x.strip()]


def decisions() -> list[dict]:
    out = []
    for r in rows("new"):
        n, nl = len(r["rungs"]), len(r["log"])
        cap = np.array(r["cap"])
        for j, d in enumerate(r["log"]):
            k = n - nl + j
            t = int(d["t"])
            nxt = cap[np.arange(t, t + 10) % len(cap)]
            out.append({**d, "i": r["i"], "k": k, "rung": r["rungs"][k], "bola": r["bola"][k], "n10": float(nxt.mean()), "m10": float(nxt.min())})
    return out


def blocker(d: dict) -> str:
    cf = d["cf"]
    if not d["chance"][TOP]:
        return "chance_constraint" + ("" if cf["nochance"] == TOP else "+other")
    if cf["noprice"] == TOP:
        return "stall_price"
    if cf["mu0"] == TOP:
        return "dp:stall_weight"
    if cf["sw0"] == TOP:
        return "dp:switch_weight"
    if cf["cap30"] == TOP:
        return "dp:cap30"
    if cf["nofilt_noprice"] == TOP:
        return "dp:mixed(price+filters)"
    return "dp:other(value of top still lower)"


def ood() -> dict:
    import torch
    import r1common as C
    C.init()
    sp = C.ml_specs(seeds=(0,))["ml_s0"]
    P = C.L.BASE
    fc = torch.load(P / sp["net_path"], map_location="cpu", weights_only=False)["state"]
    tt = np.load(P / sp["ttp_net"])
    st = torch.load(P / sp["stall_net"], map_location="cpu", weights_only=False)
    ab = torch.load(P / sp["abandon_net"], map_location="cpu", weights_only=False)
    ref = {"fc": (fc["mu"].numpy(), fc["sd"].numpy()), "ttp": (tt["mu"], tt["sd"]), "d32": (np.asarray(st["mu"]), np.asarray(st["sd"]))}
    ref[f"d{len(ab['mu'])}"] = (np.asarray(ab["mu"]), np.asarray(ab["sd"]))
    res = {}
    for tag in ("new", "old"):
        fs = sorted(OUT.glob(f"ood_{tag}_*.npz"))
        if not fs:
            continue
        acc: dict[str, list] = {}
        for f in fs:
            z = np.load(f)
            for k in z.files:
                acc.setdefault(k, []).append(z[k])
        for k, v in acc.items():
            x = np.concatenate(v)
            mu, sd = ref[k]
            if x.shape[1] != len(mu):
                continue
            zz = (x - mu) / np.maximum(sd, 1e-6)
            res.setdefault(k, {})[tag] = {"n": len(x), "mean": zz.mean(0).tolist(), "sd": zz.std(0).tolist(),
                                          "out3": (np.abs(zz) > 3).mean(0).tolist(), "out5": (np.abs(zz) > 5).mean(0).tolist(),
                                          "absmax": np.abs(zz).max(0).tolist(), "any3": float((np.abs(zz) > 3).any(1).mean())}
    return res


def main() -> None:
    D = decisions()
    md, js = ["# Step A: why does RC-ABR 10 (r11c seed 0) stay below the top rung? (even pilot windows 0..199, real media)\n"], {}
    nw = len({d["i"] for d in D})
    fast = [d for d in D if d["n10"] > 2 * TOPKBPS]
    below = [d for d in D if d["rung"] < TOP]
    md.append(f"Windows {nw} (even positions among pilot 0..199), playing decisions {len(D)} (startup-fill decisions have no scores and are rung 0).")
    md.append(f"- ML below top: {len(below)}/{len(D)} = {len(below) / len(D):.3f}; BOLA below top at the same segment index: "
              f"{np.mean([d['bola'] < TOP for d in D]):.3f}")
    md.append(f"- Decisions with next-10-s mean trace throughput > 2x top bitrate ({2 * TOPKBPS:.0f} kb/s): {len(fast)}/{len(D)}")
    fb = [d for d in fast if d["rung"] < TOP]
    md.append(f"- ... of which ML below top: {len(fb)} = {len(fb) / max(1, len(fast)):.3f}; BOLA below top: {np.mean([d['bola'] < TOP for d in fast]):.3f}")
    js.update(n_windows=nw, n_dec=len(D), below=len(below), fast=len(fast), fast_below=len(fb))
    bc = Counter(blocker(d) for d in fb)
    md.append("\n## Blocker of the top rung, ML-below-top decisions with fast link (exclusive, in this order)\n")
    md.append("| blocker | n | share |\n|---|---|---|")
    for k, v in bc.most_common():
        md.append(f"| {k} | {v} | {v / max(1, len(fb)):.3f} |")
    js["blockers_fast_below"] = dict(bc)
    allb = Counter(blocker(d) for d in below)
    md.append("\nSame, all ML-below-top decisions (any link):\n\n| blocker | n | share |\n|---|---|---|")
    for k, v in allb.most_common():
        md.append(f"| {k} | {v} | {v / max(1, len(below)):.3f} |")
    js["blockers_all_below"] = dict(allb)
    md.append("\nNon-exclusive: share of fast-link below-top decisions where removing ONE thing would make the top rung the argmax\n")
    md.append("| counterfactual | share flips to top |\n|---|---|")
    for k in ("nochance", "noprice", "nolow", "nofilt_noprice", "nofilt_price", "mu0", "mu0_nofilt", "sw0", "sw0_nofilt", "cap30", "cap30_nofilt"):
        md.append(f"| {k} | {np.mean([d['cf'][k] == TOP for d in fb]):.3f} |")
        js.setdefault("cf_flip", {})[k] = float(np.mean([d["cf"][k] == TOP for d in fb]))
    md.append("\nFilter state of the top rung over fast-link below-top decisions: chance_ok share %.3f; stall-classifier p (cap 1.0, never blocks): median %.4f, p90 %.4f; "
              "price=458*p median %.2f, p90 %.2f; value gap (best allowed value - top value) median %.2f" % (
                  np.mean([d["chance"][TOP] for d in fb]), np.median([d["p"][TOP] for d in fb]), np.percentile([d["p"][TOP] for d in fb], 90),
                  np.median([d["price"][TOP] for d in fb]), np.percentile([d["price"][TOP] for d in fb], 90),
                  np.median([max(x - 0 for x in [d["v"][d["rung"]] - d["price"][d["rung"]]]) - (d["v"][TOP] - d["price"][TOP]) for d in fb])))
    dl = np.array([d["dl"][TOP] for d in fast])
    md.append(f"\nTop rung forecast median download time / segment (s; segment 2 s), fast link: median {np.median(dl):.3f}, p90 {np.percentile(dl, 90):.3f}, "
              f"p99 {np.percentile(dl, 99):.3f}; share > 1 s: {np.mean(dl > 1):.3f}. Buffer (s) at those decisions: median {np.median([d['buf'] for d in fast]):.1f}, "
              f"p10 {np.percentile([d['buf'] for d in fast], 10):.1f}, p90 {np.percentile([d['buf'] for d in fast], 90):.1f}.")
    md.append("\n## ML vs BOLA share at top rung by playing-decision index within the fast-link set\n")
    md.append("| segment index k | n | ML at top | BOLA at top | mean ML rung | mean BOLA rung |\n|---|---|---|---|---|---|")
    for lo, hi in ((0, 6), (6, 12), (12, 20), (20, 40), (40, 70), (70, 100)):
        s = [d for d in fast if lo <= d["k"] < hi]
        if s:
            md.append(f"| {lo}-{hi - 1} | {len(s)} | {np.mean([d['rung'] == TOP for d in s]):.3f} | {np.mean([d['bola'] == TOP for d in s]):.3f} | "
                      f"{np.mean([d['rung'] for d in s]):.2f} | {np.mean([d['bola'] for d in s]):.2f} |")
    steady = [d for d in fast if d["k"] >= 20]
    sb = [d for d in steady if d["rung"] < TOP]
    md.append(f"\nSteady state (k >= 20, fast link): ML below top {len(sb)}/{len(steady)} = {len(sb) / max(1, len(steady)):.3f}; blockers: {dict(Counter(blocker(d) for d in sb))}")
    md.append("Rung histogram, fast link, ML: " + str(dict(sorted(Counter(d['rung'] for d in fast).items()))) + "; BOLA: " + str(dict(sorted(Counter(d['bola'] for d in fast).items()))))
    ls = [d for d in below if d["n10"] <= 2 * TOPKBPS]
    md.append(f"\nSlow-link (<= 2x top) decisions: {len(ls)}; of which RCABR10 low-rung cap active on some low rung: {sum(any(d['drains']) for d in ls)}; "
              f"chance forbids top: {sum(not d['chance'][TOP] for d in ls)}")
    js["steady_below"] = [len(sb), len(steady)]
    o = ood()
    names = {"fc": [f"lr{j}" for j in range(8)] + [f"lsize{j}" for j in range(8)] + ["loglvl", "spread", "rtt", "rttmin", "hist"] + ["q10", "q50", "q90", "sdlg", "dipshare", "since", "ndl"],
             "ttp": [f"{n}{j}" for j in range(8) for n in ("ltp", "lsize", "dl")] + ["rtt", "rttmin", "n", "lsize_cand"]}
    names["d32"] = names["fc"] + ["start/10", "log(size/(lvl*seg))", "r/7", "rtt/100"]
    md.append("\n## Input distribution vs the nets' training mu/sd (z = (x-mu)/sd); share |z|>3, mean z; new media vs the old media (same windows, same policy)\n")
    for key, nm in o.items():
        md.append(f"\n### {key} (n new {o[key].get('new', {}).get('n')}, n old {o[key].get('old', {}).get('n')}); any column |z|>3: new {o[key].get('new', {}).get('any3', float('nan')):.3f}, old {o[key].get('old', {}).get('any3', float('nan')):.3f}\n")
        nn = names.get(key, [f"c{j}" for j in range(len(nm['new']['mean']))])
        md.append("| col | meanz new | meanz old | out3 new | out3 old | absmax z new |\n|---|---|---|---|---|---|")
        for j, c in enumerate(nn[: len(nm["new"]["mean"])]):
            a, b = nm["new"], nm.get("old")
            if a["out3"][j] > 0.02 or abs(a["mean"][j]) > 1 or (b and abs(b["mean"][j]) > 1):
                md.append(f"| {c} | {a['mean'][j]:.2f} | {b['mean'][j] if b else float('nan'):.2f} | {a['out3'][j]:.3f} | {b['out3'][j] if b else float('nan'):.3f} | {a['absmax'][j]:.1f} |")
    js["ood"] = o
    md.append(attribution())
    (OUT / "DIAG.md").write_text("\n".join(md) + "\n")
    (OUT / "diag.json").write_text(json.dumps(js, indent=1))
    print("\n".join(md))


if __name__ == "__main__":
    main()


def attribution() -> str:
    """Where the ML-minus-BOLA nominal-rung-bitrate deficit sits, over ALL decisions of the session (startup fill included)."""
    import ladder14 as L
    br = np.array(L.BITRATES_KBPS)
    R = rows("new")
    parts = {"startup fill (k=0..2, ML always rung 0: policy not consulted before playback)": [], "playing, fast link, k<12": [], "playing, fast link, k>=12": [], "playing, slow link (<=2x top)": []}
    n = 0
    for r in R:
        cap = np.array(r["cap"])
        ns = len(r["rungs"]) - len(r["log"])
        for k in range(len(r["rungs"])):
            n += 1
            dlt = br[r["rungs"][k]] - br[r["bola"][k]]
            if k < ns:
                parts["startup fill (k=0..2, ML always rung 0: policy not consulted before playback)"].append(dlt)
                continue
            t = int(r["log"][k - ns]["t"])
            fast = cap[np.arange(t, t + 10) % len(cap)].mean() > 2 * TOPKBPS
            parts["playing, fast link, k<12" if fast and k < 12 else "playing, fast link, k>=12" if fast else "playing, slow link (<=2x top)"].append(dlt)
    lines = ["\n## Where the ML(seed 0)-minus-BOLA nominal-rung bitrate deficit sits (all %d decisions of %d even windows, kb/s per decision; negative = ML lower)\n" % (n, len(R)),
             "| subset | n | share of decisions | contribution kb/s |\n|---|---|---|---|"]
    for k, v in parts.items():
        lines.append(f"| {k} | {len(v)} | {len(v) / n:.3f} | {sum(v) / n:.1f} |")
    lines.append(f"| total | {n} | 1 | {sum(sum(v) for v in parts.values()) / n:.1f} |")
    return "\n".join(lines)
