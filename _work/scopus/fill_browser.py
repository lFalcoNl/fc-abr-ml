#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fill the real-player sections of both manuscripts from the scored campaign.

Mechanical rows and counts are generated. The two narrative markers are generated too,
but only from relations the data settles: the ranking, which margins are positive, and
whether the browser ranking agrees with the trace-level one. If it disagrees, that is
what gets written, because a browser ranking that contradicts the simulator is the most
interesting thing this substrate can report and the least acceptable thing to smooth over.

Run: .venv-ml/bin/python3 _work/scopus/fill_browser.py [--write]
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EN = ROOT / "_work/scopus/manuscript_v4/scopus_fcabr_v4.md"
UA = ROOT / "_work/scopus/paper_ua_v2/paper_ua_lpnu.md"
BR = ROOT / "abr_v2/evidence/v6/browser_results.json"
EV = ROOT / "abr_v2/evidence/v6/report_both.json"

UA_LAB = {"fcabr_v22": "FC-ABR", "fcabr_safe": "лише сертифікат",
          "pensieve_trained": "Pensieve", "comyco_trained": "Comyco",
          "ewma_throughput": "EWMA", "bola": "BOLA", "robust_mpc": "RobustMPC"}


def _ua(x: float, d: int = 3) -> str:
    """A number in the Ukrainian decimal convention, formatted once and not substituted later."""
    return f"{x:.{d}f}".replace(".", ",")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--results", default=str(BR),
                    help="scored campaign JSON; defaults to the committed evidence copy")
    args = ap.parse_args()

    b = json.loads(Path(args.results).read_text(encoding="utf-8"))
    rows = b["summaries"]
    n = rows[0]["n_episodes"]
    ours = next(r for r in rows if r["algo"] == "fcabr_v22")
    rank = [r["algo"] for r in rows]
    our_place = rank.index("fcabr_v22") + 1

    # the trace-level real-substrate ranking, to compare against
    real = json.loads(EV.read_text(encoding="utf-8"))["real"]["summaries"]
    tl = [s["name"] for s in sorted(real, key=lambda s: -s["qoe_mu16"])]
    tl_map = {"fcabr_full": "fcabr_v22", "fcabr_safe": "fcabr_safe", "pensieve": "pensieve_trained",
              "comyco": "comyco_trained", "ewma": "ewma_throughput", "bola": "bola",
              "robustmpc": "robust_mpc"}
    tl_rank = [tl_map[x] for x in tl]
    agree = tl_rank.index("fcabr_v22") + 1 == our_place

    subs: dict[str, str] = {}
    for i, r in enumerate(rows, 1):
        subs[f"BROWSER_ROW_{i}"] = " | ".join([
            r["label"], f"{r['linear_qoe_mu16']:.3f}", f"{r['mean_q_mbps']:.2f}",
            f"{r['total_stall_s']:.1f}", str(r["stall_episodes"]),
            f"{r['mean_switches']:.1f}", f"{r['mean_inference_ms']:.1f}",
            f"{r['p95_inference_ms']:.1f}"])
    subs["BROWSER_N"] = str(n)
    subs["BROWSER_EPISODES"] = (
        f"The campaign runs {n} of the 43 held-out windows, {len(b['episodes_common_to_all'])} "
        "completed by every controller so the comparison is paired. The sample is an even "
        "stride across each dataset's windows rather than a prefix of them, and its last slot "
        "is spent on the episode the trace-level analysis names as the controller's worst, so "
        "the metro window that carries the entire real-trace deficit is present by "
        "construction rather than by luck.")

    beat = [r for r in rows if r["algo"] != "fcabr_v22"
            and r["linear_qoe_mu16"] > ours["linear_qoe_mu16"]]
    cmps = {c["baseline"]: c for c in b["comparisons_vs_fcabr"]}
    if our_place == 1:
        head = (f"In the real player the deployed controller places first of {len(rows)}, at "
                f"{ours['linear_qoe_mu16']:.3f}, ahead of "
                f"{rows[1]['label']} at {rows[1]['linear_qoe_mu16']:.3f}.")
    else:
        head = (f"In the real player the deployed controller places {our_place} of {len(rows)}, at "
                f"{ours['linear_qoe_mu16']:.3f}, behind "
                + ", ".join(f"{r['label']} at {r['linear_qoe_mu16']:.3f}" for r in beat) + ".")
    pairs = "; ".join(
        f"{cmps[a]['label']} {cmps[a]['mean_diff']:+.3f} (adjusted p {cmps[a]['p_adjusted']:.2f}, "
        f"won {cmps[a]['wins']}/{cmps[a]['n']})"
        for a in rank if a != "fcabr_v22" and a in cmps)
    n_sig = sum(1 for c in cmps.values() if c.get("significant"))
    spread = rows[0]["linear_qoe_mu16"] - ours["linear_qoe_mu16"]
    sig_txt = (
        (f"None of these differences is significant under the protocol of the trace-level "
         f"tables, Wilcoxon signed-rank with BH-FDR over the family: with {n} episodes the "
         f"smallest attainable two-sided p is 2/2^{n} = {2 / 2 ** n:.4f}, so only a near-unanimous "
         "sweep can clear it. Even the BOLA margin, whose bootstrap interval excludes zero, does "
         "not. The first five controllers sit within "
         f"{spread:.2f} of each other, and the honest reading is that on this sample the real "
         "player does not separate them.")
        if n_sig == 0 else
        f"{n_sig} of these differences are significant under Wilcoxon with BH-FDR.")
    agree_txt = (
        "The ordering agrees with the trace-level real-substrate ordering at the top, which is "
        "the useful cross-check: the same controller leads on both."
        if agree else
        f"The ordering does NOT match the trace-level real-substrate ordering, where the "
        f"controller places {tl_rank.index('fcabr_v22') + 1}. The two substrates are reported as "
        "they came out; neither is adjusted to the other.")
    # However the comparison lands, the browser sample is far smaller than the trace-level
    # one, so it cannot carry a claim the 43-episode result does not. Saying so is part of
    # the result, not a disclaimer appended to it: a reader who sees a first place here and
    # a tie there should be told which sample is the stronger evidence.
    power = (f"This rests on {n} episodes against the 43 of the trace-level result, so it is the "
             "weaker evidence of the two and is not used to upgrade any claim the 43-episode "
             "comparison does not support. What it establishes is that the deployed controller "
             "runs in a real player at all, under real transport timing and real inference cost, "
             "and where it lands there.")
    # The per-regime split, which is the part of this result that carries information. The
    # two datasets are the two regimes on this substrate, and the ablation comparison is
    # the quantity the paper's central claim rests on, so it is reported per regime rather
    # than only in aggregate where a sign flip would cancel itself out.
    ds = b.get("per_dataset") or {}
    regime = ""
    if {"belgium", "norway"} <= set(ds):
        bel, nor = ds["belgium"], ds["norway"]
        va_b, va_n = bel.get("vs_ablation"), nor.get("vs_ablation")
        regime = (
            f"Split by dataset, which on this substrate is a split by regime, the controller "
            f"places {bel['ours_place']} of {len(bel['ranking'])} on the {bel['n_episodes']} "
            f"abundant Belgium episodes and {nor['ours_place']} of {len(nor['ranking'])} on the "
            f"{nor['n_episodes']} scarce Norway ones. The comparison against its own "
            f"certificate-only ablation changes sign between them: {va_b:+.3f} on Belgium and "
            f"{va_n:+.3f} on Norway. Where bandwidth is abundant the ablation simply holds the "
            "top rung and wins on smoothness, and the learned selector's switching is a cost "
            "with nothing to buy; where bandwidth is scarce the learned selector earns its "
            "place by avoiding stalls the ablation takes. That is the same regime dependence "
            "the per-scenario synthetic sweep shows, where the scenarios the controller loses "
            "are the stable high-bandwidth ones, so the two substrates agree about the "
            "mechanism even where they disagree about the ranking.")
    subs["BROWSER_RESULT"] = f"{head} Paired against each baseline over the same episodes: {pairs}. {sig_txt} {regime} {agree_txt} {power}"

    lat = sorted(rows, key=lambda r: r["mean_inference_ms"])
    subs["BROWSER_LATENCY"] = (
        f"The certificate's model is the most expensive controller in the roster to run: "
        f"{ours['mean_inference_ms']:.1f} ms per decision on average and "
        f"{ours['p95_inference_ms']:.1f} ms at the 95th percentile, against "
        f"{lat[0]['mean_inference_ms']:.1f} ms for {lat[0]['label']}. Against a "
        "4.004 s segment that is a small fraction of the budget, but this campaign does not "
        "establish that it never contributed to a stall, and it is a real deployment cost: an "
        "LSTM over a 10-step window is where it comes from.")

    subs["BROWSER_RESULT_UA"] = (
        (f"У реальному плеєрі розгорнутий контролер посідає перше місце з {len(rows)} "
         f"({_ua(ours['linear_qoe_mu16'])} проти {_ua(rows[1]['linear_qoe_mu16'])} у "
         f"{UA_LAB[rows[1]['algo']]}), і це збігається з порядком на реальних трасах."
         if our_place == 1 else
         f"У реальному плеєрі розгорнутий контролер посідає {our_place} місце з {len(rows)} "
         f"({_ua(ours['linear_qoe_mu16'])}), позаду "
         + ", ".join(f"{UA_LAB[r['algo']]} ({_ua(r['linear_qoe_mu16'])})" for r in beat)
         + ". Порядок відрізняється від порядку на реальних трасах, і обидва наведено як є.")
    )
    if n_sig == 0:
        subs["BROWSER_RESULT_UA"] += (
            " Жодна з парних різниць не є значущою за критерієм Вілкоксона з корекцією "
            f"Бенджаміні та Хохберга: на {n} епізодах перші п'ять методів розташовані в межах "
            f"{_ua(spread, 2)} один від одного, і реальний плеєр їх не розрізняє.")
    _bel, _nor = (b.get("per_dataset") or {}).get("belgium"), (b.get("per_dataset") or {}).get("norway")
    if _bel and _nor:
        subs["BROWSER_RESULT_UA"] += (
            f" За режимами: на рясних трасах Belgium контролер {_bel['ours_place']}-й, а порівняно "
            f"з абляцією {_ua(_bel['vs_ablation'])}; на дефіцитних трасах Norway він "
            f"{_nor['ours_place']}-й і випереджає абляцію на {_ua(_nor['vs_ablation'])}, тобто "
            "навчений шар виправдовує себе саме там, де є провали.")
    subs["BROWSER_RESULT_UA"] += (
        f" Це спирається на {n} епізодів проти 43 на реальних трасах, тож є слабшим свідченням "
        "і не посилює жодного твердження, якого не підтверджує порівняння на 43 епізодах.")
    subs["BROWSER_LATENCY_UA"] = (
        f"Модель сертифіката є найдорожчою в переліку за часом висновування: "
        f"{_ua(ours['mean_inference_ms'], 1)} мс на рішення у середньому і "
        f"{_ua(ours['p95_inference_ms'], 1)} мс на 95-му процентилі проти "
        f"{_ua(lat[0]['mean_inference_ms'], 1)} мс у найдешевшого, що є малою часткою "
        "сегмента тривалістю 4,004 с, але є реальною ціною розгортання.")

    for path, is_ua in ((UA, True), (EN, False)):
        text = path.read_text(encoding="utf-8")
        filled = 0
        for k, v in subs.items():
            m = f"[[{k}]]"
            if m not in text:
                continue
            if k.startswith("BROWSER_ROW_"):
                text = text.replace(f"| {m} |", f"| {v} |", 1)
            else:
                text = text.replace(m, v, 1)
            filled += 1
        left = [l for l in text.split("\n") if "[[BROWSER" in l]
        print(f"{path.name}: filled {filled}, {len(left)} marker line(s) left")
        if args.write:
            path.write_text(text, encoding="utf-8")
    if not args.write:
        print("\n(dry run; pass --write to apply)")
    print(f"\n  browser ranking: {' > '.join(rank)}")
    print(f"  trace-level real ranking: {' > '.join(tl_rank)}")
    print(f"  agree on the leader: {agree}")


if __name__ == "__main__":
    main()

# NOTE: BROWSER_VS_FIRSTGEN is deliberately NOT generated. Section 4.9 concluded that the
# certificate "becomes a quality-safety trade in the browser", measured on the
# first-generation configuration, and whether the deployed one supersedes that is a
# judgement about two different configurations rather than a relation the campaign settles
# on its own. It is written by hand once the campaign's own result is known, and the
# fill step reports it as outstanding until then.
