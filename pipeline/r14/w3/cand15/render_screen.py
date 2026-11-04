"""SCREEN.json -> SCREEN.md.  python3 -I render_screen.py"""
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "results"
d = json.loads((OUT / "SCREEN.json").read_text())
V = d["variants"]


def f(x, n=4):
    return "n/a" if x is None else f"{x:.{n}g}"


def fails(v):
    return (v["primary_of"] - v["primary_passed"]) + v["n_secondary_violations"]


rank = sorted(V, key=lambda k: (fails(V[k]), V[k]["means"]["all"]["rebuffer_ratio"], -V[k]["means"]["all"]["vmaf_mean"]))
L = ["# cand15 screen: replacement-aware ML, 18 variants vs 4 comparators in sim15", "",
     f"Sim: {d['sim']}. {d['n_windows']} windows ({d['n_slow']} slow + {d['n_normal']} normal, pooled 50/50; rp13 week + rp9 minus every recording of reserve_fresh.json), "
     f"ML seed = position % 5, cluster bootstrap by recording, B={d['B']}, seed {d['seed']}, analysis14 {d['analysis14_sha256'][:16]} from {d['analysis14_ref']} "
     "(hash-checked against HASHES14.json), default_tests (12 primaries, Holm).", "",
     "Secondary violations = cells where a comparator is significantly better (95% CI of the ML advantage entirely < 0; startup excluded): pooled secondary metrics (p), "
     "slow/normal regime x (primary+secondary) metrics (r), stall-duration p90/p99/max tails (t). Holm column = analysis14.gate() cross-check (informational). "
     "Failures = (12 - primaries passed) + secondary violations; ranking = fewest failures, then pooled rebuffer ratio, then VMAF. "
     "Variant key `c<repl_scale>_g<guard>_q<qc_s>`; `c0_gnone_q0` is the sw15 baseline.", "",
     "| rank | variant | primaries | sec. viol. (p/r/t) | Holm gate | rebuf slow | rebuf normal | re-dl/session | up-sw/session | mean VMAF | Yin QoE |",
     "|---|---|---|---|---|---|---|---|---|---|---|"]
for j, k in enumerate(rank):
    v, m = V[k], V[k]["means"]
    L.append(f"| {j + 1} | {k}{' (sw15)' if k == 'c0_gnone_q0' else ''} | {v['primary_passed']}/{v['primary_of']} | {v['n_secondary_violations']} "
             f"({len(v['secondary_pooled_losses'])}/{len(v['secondary_regime_losses'])}/{len(v['secondary_tail_losses'])}) | "
             f"{'pass' if v['holm_gate_crosscheck']['pass'] else 'FAIL'} ({v['holm_gate_crosscheck']['n_violations']}) | {f(m['slow']['rebuffer_ratio'])} | "
             f"{f(m['normal']['rebuffer_ratio'])} | {f(m['all']['redownloads_per_session'], 3)} | {f(m['all']['upswitches_per_session'], 3)} | "
             f"{f(m['all']['vmaf_mean'], 4)} | {f(m['all']['yin_qoe_bitrate'], 5)} |")
L += ["", "## Comparators (same sim, same windows)", "",
      "| arm | rebuf slow | rebuf normal | re-dl/session | up-sw/session | mean VMAF | Yin QoE |", "|---|---|---|---|---|---|---|"]
for c, m in d["comparators"].items():
    L.append(f"| {c} | {f(m['slow']['rebuffer_ratio'])} | {f(m['normal']['rebuffer_ratio'])} | {f(m['all']['redownloads_per_session'], 3)} | "
             f"{f(m['all']['upswitches_per_session'], 3)} | {f(m['all']['vmaf_mean'], 4)} | {f(m['all']['yin_qoe_bitrate'], 5)} |")
best = [k for k in rank if V[k]["primary_passed"] == V[k]["primary_of"] and V[k]["n_secondary_violations"] == 0]
L += ["", "## Best", ""]
L.append("Variants with all 12 primaries and no secondary violation: " + (", ".join(best) if best else "none") + ".")
L.append(f"Fewest failures: {rank[0]} ({fails(V[rank[0]])}), then {rank[1]} ({fails(V[rank[1]])}), {rank[2]} ({fails(V[rank[2]])}).")
L += ["", "## Primary tests of the top 3 and of sw15", ""]
for k in dict.fromkeys(rank[:3] + ["c0_gnone_q0"]):
    L += [f"### {k}", "", "| comparator | metric | type | reject | Holm p | estimate/advantage |", "|---|---|---|---|---|---|"]
    for t in V[k]["primary"]:
        est = t.get("advantage", t.get("estimate", t.get("mean")))
        L.append(f"| {t['comparator']} | {t['metric']} | {t['type']} | {t['reject']} | {f(t.get('p_holm'))} | {f(est)} |")
    sl = V[k]["secondary_pooled_losses"] + V[k]["secondary_regime_losses"] + V[k]["secondary_tail_losses"]
    L += ["", "Secondary violations: " + ("none" if not sl else "; ".join(
        f"{x.get('regime', 'pooled' if 'metric' in x and 'tail' not in x else 'tail')}:{x.get('metric', x.get('tail'))} vs {x['comparator']} (adv {f(x['adv'])})" for x in sl)), ""]
(OUT / "SCREEN.md").write_text("\n".join(L))
print("wrote", OUT / "SCREEN.md")
