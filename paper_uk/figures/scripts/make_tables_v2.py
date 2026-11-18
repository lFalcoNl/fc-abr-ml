"""Tables of the revised article, generated from the committed R19 result files (no hand-typed numbers).
Writes the tables between <!-- BEGIN Tn --> / <!-- END Tn --> markers of ../../stattia_fcabr_uk_final.md."""
import re, sys
from pathlib import Path
from common import COMPS, LABEL, browser_gate, load, secondary, sim_gate

ART = Path(__file__).resolve().parents[2] / "stattia_fcabr_uk_final.md"
BG = browser_gate(); BA = BG["analysis"]; BM = secondary(BG); NM = BA["natural_mix"]["metrics"]
SM = sim_gate()["analysis"]["secondary"]["metrics"]
VER = load("r19_verdict.json"); ML = VER["arms"]["ml"]; SIM = load("CONF19_SIM.json")["arms"]["r19n"]
PUA = {"yin_qoe_bitrate": "QoE", "rebuffer_ratio": "частка часу зупинок", "vmaf_mean": "VMAF, середнє"}

def f(x, d=2, sign=False):
    s = f"{x:+.{d}f}" if sign else f"{x:.{d}f}"
    return s.replace(".", ",").replace("-", "−")
def dig(m):
    return {"rebuffer_ratio": 5, "yin_qoe_bitrate": 1, "delivered_bitrate_kbps": 0, "total_bytes": 0, "p1203_o46": 3, "stall_count": 3, "stall_duration_s": 3, "startup_time_s": 3, "switch_count": 2}.get(m, 2)
def ci(c, d): return f"[{f(c[0], d)};\u00a0{f(c[1], d)}]"

def t3():
    rows = ["| № | Алгоритм порівняння | Показник | Середнє FC-ABR | Середнє алгоритму порівняння | Перевага [ДІ] | *h*, браузер | *h*, симулятор | Перевага за природного складу [ДІ] |", "|---|---|---|---|---|---|---|---|---|"]
    for i, p in enumerate(BA["primary"], 1):
        c, m = p["comparator"], p["metric"]; d = dig(m); n = NM[m][c]
        rows.append(f"| Г{i} | {LABEL[c]} | {PUA[m]} | {f(p['ml_mean'], d)} | {f(p['comparator_mean'], d)} | {f(p['advantage'], d, True)} {ci(p['ci95'], d)} | {f(p['z'])} | {f(SIM['z'][c + ':' + m])} | {f(n['mean'], d, True)} {ci(n['ci95'], d)} |")
    return rows

def t4():
    ua = {"startup_time_s": "час запуску, с", "stall_count": "кількість зупинок, шт.", "vmaf_p5": "VMAF, межа найгірших 5 %"}
    sc = {(c["comparator"], c["metric"]): c for c in SIM["ni"]["cells"]}
    rows = ["| Алгоритм порівняння | Показник | Допуск | Перевага, браузер | Нижня межа однобічного ДІ, браузер | Перевага, симулятор | Нижня межа однобічного ДІ, симулятор | Перевага за природного складу (браузер) [ДІ] |", "|---|---|---|---|---|---|---|---|"]
    for c in ML["ni"]["cells"]:
        s = sc[(c["comparator"], c["metric"])]; n = NM[c["metric"]][c["comparator"]]
        rows.append(f"| {LABEL[c['comparator']]} | {ua[c['metric']]} | {f(c['margin'])} | {f(c['advantage'], 3, True)} | {f(c['lower95_onesided'], 3, True)} | {f(s['advantage'], 3, True)} | {f(s['lower95_onesided'], 3, True)} | {f(n['mean'], 3, True)} {ci(n['ci95'], 3)} |")
    return rows

T5M = [("yin_qoe_bitrate", "QoE (Інь), ум. од."), ("p1203_o46", "ITU-T P.1203, бал"), ("vmaf_mean", "VMAF, середнє"), ("vmaf_p5", "VMAF, межа найгірших 5 %"), ("rebuffer_ratio", "Частка часу зупинок"), ("stall_count", "Кількість зупинок"), ("stall_duration_s", "Тривалість зупинок, с"), ("switch_count", "Кількість перемикань"), ("startup_time_s", "Час запуску, с"), ("delivered_bitrate_kbps", "Доставлена бітова швидкість, кбіт/с"), ("total_bytes", "Обсяг даних, МБ")]
PRIM = {(p["comparator"], p["metric"]) for p in BA["primary"]}
NI = {(c["comparator"], c["metric"]) for c in ML["ni"]["cells"]}
def t5():
    rows = ["| Показник | FC-ABR | Найкращий з аналогів | Різниця, вибірка 50/50 [ДІ] | Різниця, природний склад [ДІ] | Висновок |", "|---|---|---|---|---|---|"]
    for m, name in T5M:
        lb = BM[m]["lower_better"]; arms = BM[m]["arms"]; k = 1e-6 if m == "total_bytes" else 1.0; d = dig(m) if m != "total_bytes" else 2
        best = (min if lb else max)(COMPS, key=lambda c: arms[c]["mean"])
        a = BM[m]["ml_advantage"][best]; n = NM[m][best]
        lo, hi = a["ci95"]
        if m == "startup_time_s": st = "гірше (у межах 0,25 с)"
        elif (best, m) in PRIM and lo > 0: st = "перевага (первинна гіпотеза)"
        elif (best, m) in NI: st = "не поступається (у межах допуску)"
        elif lo > 0: st = "краще (описово)"
        elif hi < 0: st = "гірше (описово)"
        else: st = "без значущої різниці (описово)"
        rows.append(f"| {name} | {f(arms['ml']['mean'] * k, d)} | {LABEL[best]}: {f(arms[best]['mean'] * k, d)} | {f(a['mean'] * k, d, True)} {ci([lo * k, hi * k], d)} | {f(n['mean'] * k, d, True)} {ci([n['ci95'][0] * k, n['ci95'][1] * k], d)} | {st} |")
    return rows

def t6():
    t = BA["secondary"]["tails"]; arms = ["ml"] + COMPS
    ua = {"startup_time_s_p90": "Запуск у найгірших 10 % сеансів, с", "startup_time_s_p99": "Запуск у найгіршому 1 % сеансів, с", "startup_time_s_max": "Запуск, найдовший, с", "stall_duration_s_p90": "Зупинки в найгірших 10 % сеансів, с", "stall_duration_s_p99": "Зупинки в найгіршому 1 % сеансів, с", "stall_duration_s_max": "Зупинки, найдовші, с"}
    rows = ["| Показник | FC-ABR | ThroughputRule | BOLA | RobustMPC | Fugu | Різниця з ThroughputRule [ДІ] | Різниця з BOLA [ДІ] |", "|---|---|---|---|---|---|---|---|"]
    for k, name in ua.items():
        adv = t[k]["ml_advantage"]
        rows.append(f"| {name} | " + " | ".join(f(t[k]['arms'][a]['value']) for a in arms) + f" | {f(adv['dashjs_throughput']['value'], 2, True)} {ci(adv['dashjs_throughput']['ci95'], 2)} | {f(adv['dashjs_bola']['value'], 2, True)} {ci(adv['dashjs_bola']['ci95'], 2)} |")
    return rows

T7_STRATA = (("pooled", "усі"),)  # the base article prints the pooled rows only; add ("slow", "повільні"), ("normal", "нормальні") for all strata

def t7():
    d = load("qoe_decomposition.json")["strata"]
    many = len(T7_STRATA) > 1
    rows = [("| Мережі " if many else "") + "| Алгоритм порівняння | Перевага за QoE | Бітова швидкість | Перемикання | Тривалість зупинок | Час запуску |", ("|---" if many else "") + "|---|---|---|---|---|---|"]
    for st, name in T7_STRATA:
        for c in COMPS:
            b, sw, rb, su, tot = d[st]["advantage"][c]
            rows.append((f"| {name} " if many else "") + f"| {LABEL[c]} | {f(tot, 0, True)} | {f(b, 0, True)} | {f(sw, 0, True)} | {f(rb, 0, True)} | {f(su, 0, True)} |")
    return rows

TABLES = {"T3": t3, "T4": t4, "T5": t5, "T7": t7}
if __name__ == "__main__":
    if "--print" in sys.argv:
        for k, fn in TABLES.items(): print(k); print("\n".join(fn())); print()
    else:
        s = ART.read_text()
        for k, fn in TABLES.items():
            s, n = re.subn(rf"(<!-- BEGIN {k} -->\n).*?(<!-- END {k} -->)", lambda mo: mo.group(1) + "\n".join(fn()) + "\n" + mo.group(2), s, flags=re.S)
            assert n <= 1, k  # a table whose markers are absent from the text is skipped
        ART.write_text(s); print("tables written")
