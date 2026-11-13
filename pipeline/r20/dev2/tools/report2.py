#!/usr/bin/env python3
"""Round 2 report: dev2_result.json and the tables of R20_DEV2_RESULT.md (written to runs2/tables2.md).

  python3 tools2/report2.py FROZEN1[,FROZEN2]      (run from /home/user/r20_work/cand20 after tools2/scoreB.sh for each frozen setting)

Half-A settings: every runs2/<cfg>_A/summ.json. Frozen settings: runs2/<cfg>_B/{score,tails,tails_unseen,tails_vs_r15,tails_vs_r20b,summ}.json.
References: R19n (committed rows), R15 (committed rows, srch_abm_..._batch), R20b (round-1 rows runs/r20b_5_B), the four comparators.
"""
import json, sys
from pathlib import Path

sys.path.insert(0, "/home/user/r20_work/cand20/tools")
import crit  # noqa: E402

ROOT = Path("/home/user/r20_work/cand20")
J = lambda p: json.load(open(ROOT / p))
COMPS = [("dashjs_throughput", "ThroughputRule"), ("dashjs_bola", "BOLA"), ("released_robustmpc", "RobustMPC"), ("released_fugu", "Fugu")]
ORDER = ["any_stall", "stall_count", "stall_s", "over5", "vmaf_mean", "vmaf_p5", "yin_qoe", "p1203", "bitrate_kbps", "switches", "startup_s", "total_MB"]
LAB = {"any_stall": "share with a stall (pt)", "vmaf_mean": "mean VMAF", "p1203": "P.1203 (O.46)", "stall_count": "stalls / session", "startup_s": "start-up (s)",
       "switches": "switches / session", "yin_qoe": "Yin QoE", "stall_s": "stall time (s)", "vmaf_p5": "VMAF p5", "bitrate_kbps": "bitrate (kbit/s)",
       "total_MB": "bytes (MB)", "over5": "share over 5 s stall (pt)"}
DEC = {"any_stall": 2, "vmaf_mean": 3, "p1203": 4, "stall_count": 3, "startup_s": 3, "switches": 2, "yin_qoe": 1, "stall_s": 3, "vmaf_p5": 2, "bitrate_kbps": 0,
       "total_MB": 2, "over5": 2}
PT = {"any_stall", "over5"}


def fmt(r, m, ci=True):
    k, s = DEC[m], (100 if m in PT else 1)
    v = f"{s*r['diff']:+.{k}f}"
    return v + (f" [{s*r['ci_lo']:+.{k}f}, {s*r['ci_hi']:+.{k}f}]" if ci and "ci_lo" in r else "")


def lvl(x, m):
    return f"{(100 if m in PT else 1)*x:.{DEC[m]}f}"


def main():
    frozen = [c for c in sys.argv[1].split(",") if c] if len(sys.argv) > 1 else []
    out = {"round": 2, "rules": "RUNS2.md section 1 (written before the first run)", "half_A_settings": {}, "frozen": {}}
    md = []
    # ---- half-A settings
    md.append("| setting | levers | 4.2 lines failed (half A, amended p99 form) | slow QoE | share (pt) | stalls | VMAF | VMAF p5 | switches | normal share (pt) | E1 | E2 | eligible |")
    md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for d in sorted((ROOT / "runs2").glob("*_A/summ.json"), key=lambda p: p.stat().st_mtime):
        s = json.load(open(d))
        sc = json.load(open(d.parent / "score.json"))
        P = lambda st, n: sc["paired"]["r19n"][st]["metrics"][n]
        cfgj = json.load(open(ROOT / f"tree/pipeline/r14/fcabr/fcabr/variants/configs/r20e/{s['cfg']}.json"))
        lev = {k: cfgj[k] for k in ("idle", "lowcap", "ramp1") if k in cfgj}
        row = {"levers": lev, "fails_42": s["fails_42"], "slow_qoe_pct": s["slow_qoe_pct"], "slow_share_pt": s["slow_share_pt"], "slow_stalls": s["slow_stalls"],
               "slow_vmaf": P("slow", "vmaf_mean")["diff"], "slow_vmaf_p5": P("slow", "vmaf_p5")["diff"], "slow_switches": P("slow", "switches")["diff"],
               "normal_share_pt": 100 * P("normal", "any_stall")["diff"], "E1": s["E1"], "E2": s["E2"], "eligible": s["eligible"], "diag": s["diag"]}
        out["half_A_settings"][s["cfg"]] = row
        md.append(f"| {s['cfg']} | `{json.dumps(lev, separators=(',', ':'))}` | {len(s['fails_42'])}: " + "; ".join(x.split(':')[0] for x in s["fails_42"]) +
                  f" | {s['slow_qoe_pct']:+.2f}% | {s['slow_share_pt']:+.2f} | {s['slow_stalls']:+.3f} | {row['slow_vmaf']:+.3f} | {row['slow_vmaf_p5']:+.3f} | "
                  f"{row['slow_switches']:+.2f} | {row['normal_share_pt']:+.3f} | {s['E1']} | {s['E2']} | {s['eligible']} |")
    md.append("")
    # ---- frozen settings on half B
    for cfg in frozen:
        b = ROOT / f"runs2/{cfg}_B"
        sc, tl = crit.load(b)
        L = crit.lines_42(sc, tl)
        sA = crit.load(ROOT / f"runs2/{cfg}_A")[0]
        signs = crit.half_a_signs(sA)
        summ = json.load(open(b / "summ.json"))
        kill = crit.kill_base(sc, tl)
        un, v15, v20b = (json.load(open(b / f)) for f in ("tails_unseen.json", "tails_vs_r15.json", "tails_vs_r20b.json"))
        passed = all(x["pass"] for x in L) and all(x["pass"] for x in signs) and summ["new_line"]
        out["frozen"][cfg] = {"criterion_4_2_half_B": L, "half_A_signs": signs, "new_line": summ["new_line"], "pass": passed, "kill_base_half_B": kill,
                              "slow_qoe_pct": summ["slow_qoe_pct"], "slow_share_pt": summ["slow_share_pt"], "slow_stalls": summ["slow_stalls"],
                              "strata": {st: {"vs_r19n": tl["strata"][st]["metrics"], "tails": tl["strata"][st]["tails"], "bins": tl["strata"][st]["bins"],
                                              "comparators": tl["strata"][st]["comparators"], "vs_r15": v15["strata"][st]["metrics"],
                                              "vs_r20b": v20b["strata"][st]["metrics"],
                                              "B_unseen": {"n": un["strata"][st]["n"], "vs_r19n": un["strata"][st]["metrics"]}} for st in ("slow", "normal")},
                              "diag": summ["diag"]}
        md.append(f"\n#### {cfg}: pass/fail of each line on half B (plan 4.2 vs R19n, half-A signs, new line)\n")
        md.append("| group | line | value | result |")
        md.append("|---|---|---|---|")
        for x in L + signs:
            md.append(f"| {x['group']} | {x['line']} | {x['value']} | {'pass' if x['pass'] else '**FAIL**'} |")
        md.append(f"| new line | slow Yin QoE >= +7.79 % or (>= +7.29 % and share <= +0.32 pt) | {summ['slow_qoe_pct']:+.2f} %, share {summ['slow_share_pt']:+.2f} pt | "
                  f"{'pass' if summ['new_line'] else '**FAIL**'} |")
        md.append(f"\n**{cfg} overall on half B: {'PASS' if passed else 'FAIL'}.** Base kill rule lines (plan R20a, reported): " +
                  "; ".join(f"{k['line']}: {k['value']} ({'KILL' if k['kill'] else 'no kill'})" for k in kill))
        for st in ("slow", "normal"):
            T = tl["strata"][st]
            md.append(f"\n#### {cfg}, half B, stratum {st} (n = {T['n']}): candidate - reference, paired, 95% CI\n")
            hdr = ["metric", "cand level", "R19n level", "- R19n", "- R15", "- R20b", f"- R19n on B-unseen (n={un['strata'][st]['n']})"] + [f"- {lab}" for _, lab in COMPS]
            md.append("| " + " | ".join(hdr) + " |")
            md.append("|" + "---|" * len(hdr))
            for m in ORDER:
                r = T["metrics"].get(m)
                if r is None:
                    continue
                cells = [LAB[m], lvl(r["cand"], m), lvl(r["ref"], m), fmt(r, m), fmt(v15["strata"][st]["metrics"][m], m), fmt(v20b["strata"][st]["metrics"][m], m),
                         fmt(un["strata"][st]["metrics"][m], m)]
                for k, _ in COMPS:
                    cm = T["comparators"][k]["cand_minus_comp"].get(m)
                    cells.append(fmt(cm, m) if cm else "")
                md.append("| " + " | ".join(cells) + " |")
            tt = T["tails"]
            md.append(f"\np99 stall time: cand {tt['stall_s_p99']['cand']:.2f} s, R19n {tt['stall_s_p99']['ref']:.2f} s; p99 start-up: cand "
                      f"{tt['startup_s_p99']['cand']:.3f} s, R19n {tt['startup_s_p99']['ref']:.3f} s. R15 p99 stall {v15['strata'][st]['tails']['stall_s_p99']['ref']:.2f} s, "
                      f"R20b {v20b['strata'][st]['tails']['stall_s_p99']['ref']:.2f} s.")
    (ROOT / "runs2/tables2.md").write_text("\n".join(md) + "\n")
    json.dump(out, open(ROOT / "dev2_result.json", "w"), indent=1)
    print("wrote runs2/tables2.md and dev2_result.json;", {c: out["frozen"][c]["pass"] for c in frozen})


if __name__ == "__main__":
    main()
