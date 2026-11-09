#!/usr/bin/env python3
"""Tables 3-7 of the article, generated from the committed R19 result files (../data) and written in place
between <!-- BEGIN Tn --> / <!-- END Tn --> markers of paper_uk/stattia_r19n_uk.md."""

from __future__ import annotations

import re
from pathlib import Path

from common import COMPS, LABEL, METRIC_UA, browser_gate, load, pct, secondary, sim_gate

ART = Path(__file__).resolve().parents[2] / "stattia_r19n_uk.md"
B, S = browser_gate(), sim_gate()
BM, SM = secondary(B), secondary(S)
V = load("r19_verdict.json")
VM = V["arms"]["ml"]
C = load("CONF19_SIM.json")["arms"]["r19n"]


def f(x: float, d: int = 2) -> str:
    s = f"{x:,.{d}f}".replace(",", " ").replace(".", ",")
    return s.replace("-", "−")


def fp(x: float) -> str:
    return ("+" if x >= 0 else "") + f(x, 1) + " %"


def pv(p: float) -> str:
    return "< 0,001" if p < 0.001 else f(p, 3)


def sig(M, m, c) -> str:
    lo, hi = M[m]["ml_advantage"][c]["ci95"]
    return "↑" if lo > 0 else ("↓" if hi < 0 else "≈")


SH = {"yin_qoe_bitrate": "QoE (Yin)", "rebuffer_ratio": "частка зупинок", "vmaf_mean": "VMAF середнє"}
DEC = {"yin_qoe_bitrate": 1, "rebuffer_ratio": 5, "vmaf_mean": 2}


def t3() -> str:
    rows = ["| № | Порівняння | Показник | R19n | Алгоритм порівняння | Перевага, % | 95 % ДІ переваги | z | p (Холм) |",
            "|---|---|---|---|---|---|---|---|---|"]
    for k, cell in enumerate(VM["primary"], 1):
        c, m = cell["comparator"], cell["metric"]
        d = DEC[m]
        rows.append(
            f"| P{k} | {LABEL[c]} | {SH[m]} | {f(BM[m]['arms']['ml']['mean'], d)} | {f(BM[m]['arms'][c]['mean'], d)} | "
            f"{fp(pct(BM, m, c)[0])} | [{f(cell['ci95'][0], d)}; {f(cell['ci95'][1], d)}] | {f(cell['z'], 2)} | "
            f"{pv(cell['p_holm'])} |")
    return "\n".join(rows)


T4M = [("stall_count", 3), ("worst_stall_s", 3), ("stall_duration_s", 3), ("vmaf_p5", 2), ("p1203_o46", 3),
       ("switch_count", 2), ("startup_time_s", 3), ("delivered_bitrate_kbps", 0), ("total_bytes", 0)]
UNIT = {"worst_stall_s": ", с", "stall_duration_s": ", с", "startup_time_s": ", с", "delivered_bitrate_kbps": ", кбіт/с",
        "total_bytes": ", МБ"}


def tmetrics(M) -> str:
    rows = ["| Показник | R19n (середнє) | " + " | ".join(LABEL[c] for c in COMPS) + " |",
            "|---|---|" + "---|" * len(COMPS)]
    for m, d in T4M:
        mean = M[m]["arms"]["ml"]["mean"]
        if m == "total_bytes":
            mean /= 1e6
            d = 1
        cells = [f"{fp(pct(M, m, c)[0])} {sig(M, m, c)}" for c in COMPS]
        rows.append(f"| {METRIC_UA[m]}{UNIT.get(m, '')} | {f(mean, d)} | " + " | ".join(cells) + " |")
    return "\n".join(rows)


NIM = {"startup_time_s": ("Час запуску, с", 3), "stall_count": ("Кількість зупинок", 3), "vmaf_p5": ("VMAF p5", 2)}


def t6() -> str:
    rows = ["| Порівняння | Показник | Межа | Браузер: перевага | Браузер: нижня 95 % межа | Симулятор: перевага | "
            "Симулятор: нижня 95 % межа | Висновок (Холм) |", "|---|---|---|---|---|---|---|---|"]
    sim = {(c["comparator"], c["metric"]): c for c in C["ni"]["cells"]}
    for cell in VM["ni"]["cells"]:
        c, m = cell["comparator"], cell["metric"]
        s = sim[(c, m)]
        name, d = NIM[m]
        ok = "виконано / виконано" if cell["noninferior_holm"] and s["noninferior_holm"] else "НЕ виконано"
        rows.append(f"| {LABEL[c]} | {name} | {f(cell['margin'], 2)} | {f(cell['advantage'], d)} | "
                    f"{f(cell['lower95_onesided'], d)} | {f(s['advantage'], d)} | {f(s['lower95_onesided'], d)} | {ok} |")
    return "\n".join(rows)


def t7() -> str:
    rows = ["| Сценарій аналізу | Вікон | Мін. z первинних | Первинні (10) | Неменшовартісність (12) | Планка |",
            "|---|---|---|---|---|---|"]
    yes = {True: "так", False: "ні"}
    rows.append(f"| Основний (зареєстрований): найгірше значення для R19n, найкраще для алгоритмів порівняння | "
                f"{VM['n_windows']} | {f(VM['min_z'])} | {yes[VM['bar']['primaries_pass']]} | {yes[VM['bar']['ni_pass']]} | "
                f"{yes[VM['browser_bar_pass']]} |")
    names = {"symmetric_worst_arm_imputation": "Симетрична імпутація найгіршим значенням",
             "complete_case": "Лише повні вікна (complete case)",
             "look1_fugu_whole_window_drop": "Відкидання вікон із відмовою Fugu (правило look 1)"}
    for k, name in names.items():
        s = V["sensitivities"][k]["ml"]
        rows.append(f"| {name} | {s['n_windows']} | {f(s['min_z'])} | {yes[s['primaries_pass']]} | {yes[s['ni_pass']]} | "
                    f"{yes[s['browser_bar_pass']]} |")
    p2 = V["sensitivities"]["ml_and_thr_complete_P2"]["ml"]
    rows.append(f"| P2 (частка зупинок vs ThroughputRule) на вікнах, повних для обох | {p2['n_windows']} | "
                f"{f(p2['P2_z'])} (лише P2) | — | — | — |")
    return "\n".join(rows)


def main() -> None:
    text = ART.read_text()
    for name, body in {"T3": t3(), "T4": tmetrics(BM), "T5": tmetrics(SM), "T6": t6(), "T7": t7()}.items():
        pat = re.compile(rf"(<!-- BEGIN {name} -->\n).*?(<!-- END {name} -->)", re.S)
        assert pat.search(text), name
        text = pat.sub(lambda mt: mt.group(1) + body + "\n" + mt.group(2), text)
    ART.write_text(text)
    print("tables written")


if __name__ == "__main__":
    main()
