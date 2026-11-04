#!/usr/bin/env python3
"""Render D2_REPORT.md tables from results/d2_stalls.json (numbers only; the prose in D2_REPORT.md is hand-written around them)."""
import json
import sys
from pathlib import Path

H = Path(__file__).resolve().parent
d = json.loads((H / "results" / "d2_stalls.json").read_text())
ARMS = ["ml", "dashjs_throughput", "dashjs_bola", "robustmpc", "fugu"]


def f(x, n=3):
    return "-" if x is None else (f"{x:.{n}f}" if isinstance(x, float) else str(x))


out = []
P = out.append
P("### T1. Stalls per arm (per session; official CTA-2066 = all waiting->playing; true = buffer_s < 1 at waiting)\n")
P("| arm | windows | stall count (official) | stall s (official) | true stalls | true stall s | hiccup s | sessions with a true stall | slow: true s | normal: true s |")
P("|---|---|---|---|---|---|---|---|---|---|")
for a in ARMS:
    x = d["arms"][a]
    P(f"| {a} | {x['all']['sessions']} | {f(x['all']['stall_count_all'])} | {f(x['all']['stall_s_all'])} | {f(x['all']['stall_count_true'])} | {f(x['all']['stall_s_true'])} | {f(x['all']['stall_s_hiccup'])} | {f(x['all']['sessions_with_true_stall'])} | {f(x['slow']['stall_s_true'])} | {f(x['normal']['stall_s_true'])} |")
P("\n### T2. Requests: buffer at request, rung vs throughput, fast-switch replacement\n")
P("| arm | B0 median (s) | B0 p10 (s) | share requests with B0<4 s | rung bitrate / last-segment thr, median | share >1 | rung bitrate / dash.js safe thr (0.9 x window), median | share >1 | mean rung | share rung > ThroughputRule | replacements/session | replacement byte share | replacement time share | share first requests after gap>1 s |")
P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for a in ARMS:
    x = d["arms"][a]["all"]
    P(f"| {a} | {f(x['b0_quantiles']['0.5'],1)} | {f(x['b0_quantiles']['0.1'],1)} | {f(x['share_request_b0_lt4'])} | {f(x['rung_over_last_thr']['median'])} | {f(x['rung_over_last_thr']['share_gt_1'])} | {f(x['rung_over_safe_avg_thr']['median'])} | {f(x['rung_over_safe_avg_thr']['share_gt_1'])} | {f(x['mean_rung'],2)} | {f(x['share_rung_above_ThroughputRule'])} | {f(x['replacements_per_session'],2)} | {f(x['replacement_byte_share'])} | {f(x['replacement_time_share'])} | {f(x['share_first_requests_with_gap_gt1s'])} |")
P("\nSlow windows only (where the stalls are):\n")
P("| arm | B0 median (s) | share requests with B0<4 s | share rung > ThroughputRule | mean rung | rung bitrate / dash.js safe thr, median | share >1 |")
P("|---|---|---|---|---|---|---|")
for a in ARMS:
    x = d["arms"][a]["slow"]
    P(f"| {a} | {f(x['b0_quantiles']['0.5'],1)} | {f(x['share_request_b0_lt4'])} | {f(x['share_rung_above_ThroughputRule'])} | {f(x['mean_rung'],2)} | {f(x['rung_over_safe_avg_thr']['median'])} | {f(x['rung_over_safe_avg_thr']['share_gt_1'])} |")
P("\n### T3. Up-switch bursts (consecutive replacement downloads after an up-switch)\n")
P("| arm | bursts/session | P(true stall within burst+4 s) | segments replaced | burst time (s) | median buffer at burst | share bursts with new rung > ThroughputRule rung | P(stall) if rung > rT | P(stall) if rung <= rT |")
P("|---|---|---|---|---|---|---|---|---|")
for a in ARMS:
    b = d["bursts"][a]["all"]
    P(f"| {a} | {f(b['bursts_per_session'],2)} | {f(b['p_true_stall_per_burst'])} | {f(b['mean_segments_replaced'],2)} | {f(b['mean_burst_time_s'],2)} | {f(b['median_buffer_at_burst'],1)} | {f(b['share_new_rung_above_ThroughputRule'])} | {f(b['p_stall_if_rung_above_rT'])} | {f(b['p_stall_if_rung_le_rT'])} |")
P("\nT3b. P(stall) per burst by new-rung bitrate / dash.js safe throughput (n in brackets):\n")
P("| arm | <0.5 | 0.5-0.7 | 0.7-0.9 | 0.9-1.0 | >1.0 |")
P("|---|---|---|---|---|---|")
for a in ("ml", "dashjs_throughput", "dashjs_bola", "robustmpc"):
    r = d["bursts"][a]["all"]["by_ratio_bitrate_over_safe_thr"]
    P(f"| {a} | " + " | ".join(f"{f(c['p_stall'],2)} ({c['n']})" for c in r) + " |")
P("\n### T4. Attribution of true-stall seconds per session (ordered rules, see d2_stalls.py docstring)\n")
causes = ["replacement", "abandon_refetch", "over_prediction", "aggressive", "missed_abandon", "other"]
for name in ("all", "slow", "normal"):
    P(f"\n{name} windows\n")
    P("| arm | true stall s/session | " + " | ".join(causes) + " |")
    P("|---|---|" + "---|" * len(causes))
    for a in ("ml", "dashjs_throughput", "dashjs_bola"):
        at = d["attribution"][a][name]
        P(f"| {a} | {f(at['stall_s_per_session'])} | " + " | ".join(f"{f(at['by_cause'].get(c, {}).get('s_per_session', 0.0))} ({at['by_cause'].get(c, {}).get('n', 0)})" for c in causes) + " |")
P("\nCell = stall seconds per session (number of stalls).\n")
P("Within `replacement`: sub-split by the up-switch that triggered the burst (s/session):\n")
P("| arm | trigger rung > ThroughputRule rung | trigger rung <= ThroughputRule rung |")
P("|---|---|---|")
for a in ("ml", "dashjs_throughput", "dashjs_bola"):
    r = d["attribution"][a]["all"]["replacement_cause_split_s_per_session"]
    P(f"| {a} | {f(r['trigger_rung_above_ThroughputRule'])} | {f(r['trigger_rung_le_ThroughputRule'])} |")
P("\nExcess ML minus ThroughputRule by cause (s/session, all windows):\n")
P("| cause | ML | ThroughputRule | BOLA | ML - Thr | ML - BOLA |")
P("|---|---|---|---|---|---|")
g = lambda a, c: d["attribution"][a]["all"]["by_cause"].get(c, {}).get("s_per_session", 0.0)
for c in causes:
    P(f"| {c} | {f(g('ml',c))} | {f(g('dashjs_throughput',c))} | {f(g('dashjs_bola',c))} | {f(g('ml',c)-g('dashjs_throughput',c))} | {f(g('ml',c)-g('dashjs_bola',c))} |")
tot = lambda a: d["attribution"][a]["all"]["stall_s_per_session"]
P(f"| total | {f(tot('ml'))} | {f(tot('dashjs_throughput'))} | {f(tot('dashjs_bola'))} | {f(tot('ml')-tot('dashjs_throughput'))} | {f(tot('ml')-tot('dashjs_bola'))} |")
P("\nNon-exclusive flags (stall seconds per session on stalls that carry the flag):\n")
P("| flag | ML | ThroughputRule | BOLA |")
P("|---|---|---|---|")
keys = list(d["attribution"]["ml"]["all"]["flags_stall_seconds_total_nonexclusive"])
for k in keys:
    P(f"| {k} | " + " | ".join(f(d["attribution"][a]["all"]["flags_stall_seconds_total_nonexclusive"][k] / d["arms"][a]["all"]["sessions"]) for a in ("ml", "dashjs_throughput", "dashjs_bola")) + " |")
P("\n### T5. Abandonment\n")
P("| arm | abandons/session | median buffer at abandon (s) | median elapsed at abandon (s) | median delay abandon->refetch request (s) | share refetch delay > 3 s | share followed by a true stall within 8 s |")
P("|---|---|---|---|---|---|---|")
for a in ("ml", "dashjs_throughput", "dashjs_bola"):
    x = d["abandon_stats"][a]
    P(f"| {a} | {f(x['abandons_per_session'])} | {f(x['median_buffer_at_abandon'],2)} | {f(x['median_elapsed_s_at_abandon'],2)} | {f(x['median_refetch_delay_s'],2)} | {f(x['share_refetch_delay_gt_3s'])} | {f(x['share_followed_by_true_stall_8s'])} |")
P("\n### T6. ML planner forecast vs actual download time (first downloads, k>=2, replayed rung == logged rung)\n")
P(f"Replay parity (rung replayed == rung logged): {d['ml_replay_parity']['match']}/{d['ml_replay_parity']['decisions']} = {d['ml_replay_parity']['share']:.4f}. P50 = rtt + size/(median capacity forecast of the next segment), P10 = same with the 0.1 capacity quantile. Error = actual download time D - P50.\n")
P("| gap since previous request | n | mean D (s) | mean P50 (s) | mean error D-P50 (s) | median D/P50 | p90 D/P50 | share D > 1.5 P50 | share D > P10 (nominal ~0.10) | share D > buffer |")
P("|---|---|---|---|---|---|---|---|---|---|")
for r in d["ml_forecast_error_by_gap"]["all"]:
    P(f"| {r['gap_bin']} | {r['n']} | {f(r['mean_D_s'])} | {f(r['mean_P50_s'])} | {f(r['mean_err_s (D-P50)'])} | {f(r['median_D_over_P50'])} | {f(r['p90_D_over_P50'])} | {f(r['share_D_gt_1.5xP50'])} | {f(r['share_D_gt_P10 (pessimistic forecast beaten)'])} | {f(r['share_D_gt_b0 (download longer than buffer)'],4)} |")
P("\nSlow windows only:\n")
P("| gap | n | mean error (s) | median D/P50 | p90 D/P50 | share D > P10 | share D > buffer |")
P("|---|---|---|---|---|---|---|")
for r in d["ml_forecast_error_by_gap"]["slow"]:
    P(f"| {r['gap_bin']} | {r['n']} | {f(r['mean_err_s (D-P50)'])} | {f(r['median_D_over_P50'])} | {f(r['p90_D_over_P50'])} | {f(r['share_D_gt_P10 (pessimistic forecast beaten)'])} | {f(r['share_D_gt_b0 (download longer than buffer)'],4)} |")
P("\nDownloads that were the culprit of a true stall vs all other first downloads:\n")
P("| group | n | median D/P50 | mean D-P50 (s) | share D > P10 | median gap before (s) | median buffer at request (s) | median planner p_stall of chosen rung |")
P("|---|---|---|---|---|---|---|---|")
for k, x in d["ml_forecast_error_stall_vs_not"].items():
    P(f"| {k} | {x['n']} | {f(x['median_D_over_P50'])} | {f(x['mean_D_minus_P50_s'])} | {f(x['share_D_gt_P10'])} | {f(x['median_gap_before_s'],3)} | {f(x['median_b0'],1)} | {f(x['median_p_stall_chosen'],4)} |")
P("\n### T7. Largest ML true stalls (attributed)\n")
P("| window i | t_wait (s) | stall (s) | cause | why | culprit idx | rung | MB | dl (s) | B0 (s) | gap before (s) | replacement s in prior 10 s | rung ThroughputRule | P10 (s) |")
P("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for s in sorted([s for s in d["stalls"]["ml"] if s["true"]], key=lambda s: -s["dur"])[:25]:
    P(f"| {s['i']} | {f(s['t_wait'],1)} | {f(s['dur'],2)} | {s['cause']} | {s.get('why','')} | {s.get('index','-')} | {s.get('rung','-')} | {f(s.get('bytes',0)/1e6,2)} | {f(s.get('dl'),2)} | {f(s.get('b0'),1)} | {f(s.get('gap_before'),2)} | {f(s.get('rep_s_before'),1)} | {s.get('r_T','-')} | {f(s.get('P10'),2)} |")
(H / "results" / "d2_tables.md").write_text("\n".join(out) + "\n")
print("\n".join(out))
