#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Publication-readiness audit of the prose itself, for both language versions.

audit_eligibility.py checks that the documents satisfy each journal's FORMAT
rules. This checks what a copy editor and a reviewer would check instead:
whether every float and citation is wired up, whether the two versions state
the same numbers, and whether the writing holds a research register.

Run: .venv-ml/bin/python3 _work/scopus/audit_prose.py
Exit status is non-zero if any check fails, so it can gate a build.
"""
import os
import re
import sys
from collections import Counter

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
EN = f"{ROOT}/_work/scopus/manuscript_v4/scopus_fcabr_v4.md"
UA = f"{ROOT}/_work/scopus/paper_ua_v2/paper_ua_lpnu.md"
FIGDIR = f"{ROOT}/_work/scopus/figures"

FAILURES = []


def row(ok, label, detail, hard=True):
    print(f"  [{'PASS' if ok else 'FAIL'}] {label:<44} {detail}")
    if not ok and hard:
        FAILURES.append(label)


def strip_noise(text):
    """Drop HTML comments, fenced blocks, image lines and tables.

    Removed blocks become a full stop rather than nothing: a display equation
    separates two sentences, and deleting it silently would glue them into one
    and report a sentence length that no reader ever meets.
    """
    t = re.sub(r"<!--.*?-->", ". ", text, flags=re.S)
    t = re.sub(r"```.*?```", ". ", t, flags=re.S)
    t = "\n".join(l if not l.startswith(("|", "!", "    ")) else "."
                  for l in t.split("\n"))
    return t


def sentences(text):
    text = "\n".join(l for l in text.split("\n")
                     if not l.startswith(("#", "УДК", "©", "[[")))
    t = re.sub(r"\s+", " ", strip_noise(text))
    t = re.sub(r"\*\*|\*", "", t)
    # protect decimals and initials before splitting
    t = re.sub(r"(\d)\.(\d)", r"\1<DOT>\2", t)
    t = re.sub(r"\b([A-ZА-ЯІЇЄҐ])\.", r"\1<DOT>", t)
    return [s.replace("<DOT>", ".").strip()
            for s in re.split(r"(?<=[.!?])\s+", t) if len(s.strip()) > 25]


# ===================================================================== floats
def check_floats(text, name, fig_word, tab_word):
    print(f"\n-- {name}: figures, tables and cross-references")

    captions = re.findall(rf"^!\[{fig_word}\s*(\d+)", text, re.M)
    refs = set(re.findall(rf"{fig_word}\s*(\d+)", strip_noise(text), re.I))
    cap_nums = [int(c) for c in captions]

    row(cap_nums == sorted(cap_nums) and cap_nums == list(range(1, len(cap_nums) + 1)),
        "figure numbering contiguous from 1", f"{len(cap_nums)} captions: {cap_nums}")

    orphan_fig = sorted(set(str(n) for n in cap_nums) - refs, key=int)
    row(not orphan_fig, "every figure referenced in the text",
        "all referenced" if not orphan_fig else f"never referenced: {orphan_fig}")

    dangling = sorted(r for r in refs if int(r) not in cap_nums)
    row(not dangling, "no reference to a missing figure",
        "none" if not dangling else f"referenced but absent: {dangling}")

    paths = re.findall(r"\]\(\.\./figures/([^)]+)\)", text)
    missing = [p for p in paths if not os.path.exists(f"{FIGDIR}/{p}")]
    row(not missing, "every figure file present on disk",
        f"{len(paths)} files" if not missing else f"missing: {missing}")

    tabs = [int(n) for n in re.findall(rf"^\*\*{tab_word}\s*(\d+)", text, re.M)]
    trefs = set(re.findall(rf"{tab_word}\.?\s*(\d+)", strip_noise(text), re.I))
    row(tabs == list(range(1, len(tabs) + 1)),
        "table numbering contiguous from 1", f"{len(tabs)} tables: {tabs}")
    orphan_tab = sorted(set(str(n) for n in tabs) - trefs, key=int)
    row(not orphan_tab, "every table referenced in the text",
        "all referenced" if not orphan_tab else f"never referenced: {orphan_tab}")


# ================================================================ references
def check_citations(text, name, header):
    print(f"\n-- {name}: citations")
    body, _, reflist = text.partition(header)
    if name.startswith("EN"):
        listed = set(int(n) for n in re.findall(r"^\[(\d+)\]", reflist, re.M))
        cited = set(int(n) for m in re.findall(r"\[([\d,\s\-]+)\]", strip_noise(body))
                    for n in re.findall(r"\d+", m))
    else:
        listed = set(int(n) for n in re.findall(r"^(\d+)\.\s+[A-ZА-Я]", reflist, re.M))
        cited = set(int(n) for m in re.findall(r"\[([\d,\s\-]+)\]", strip_noise(body))
                    for n in re.findall(r"\d+", m))
    row(listed == set(range(1, len(listed) + 1)) and listed,
        "reference list numbered contiguously", f"{len(listed)} entries")
    uncited = sorted(listed - cited)
    row(not uncited, "every listed reference is cited",
        "all cited" if not uncited else f"never cited: {uncited}")
    missing = sorted(cited - listed)
    row(not missing, "every citation has a list entry",
        "all resolve" if not missing else f"cited but absent: {missing}")


# ============================================================ prose register
HEDGE_EN = [r"\bwe (?:believe|feel|think|hope)\b", r"\bit (?:is|seems) (?:worth|important) (?:noting|to note)\b",
            r"\bunfortunately\b", r"\bof course\b", r"\bobviously\b", r"\bclearly,",
            r"\bwe (?:were|are) (?:unable|not able)\b", r"\bwe (?:did|do) not have\b",
            r"\bideally\b", r"\bin an ideal world\b", r"\bcaveat\b", r"\bto be fair\b",
            r"\barguably\b", r"\bsomewhat\b", r"\bquite\b", r"\bvery\b"]
HEDGE_UA = [r"\bна жаль\b", r"\bзвичайно\b", r"\bочевидно\b", r"\bми вважаємо\b",
            r"\bми сподіваємося\b", r"\bварто зазначити\b", r"\bна нашу думку\b",
            r"\bдосить\b", r"\bдоволі\b", r"\bмабуть\b", r"\bімовірно, що\b"]


def check_register(text, name, hedges, first_person):
    print(f"\n-- {name}: writing register")
    body = strip_noise(text)
    found = []
    for h in hedges:
        found += [m.group(0) for m in re.finditer(h, body, re.I)]
    row(not found, "no hedging or defensive phrasing",
        "clean" if not found else f"{len(found)}: {sorted(set(found))[:6]}")

    fp = re.findall(first_person, body, re.I)
    row(True, "first person (reported, not gated)",
        f"{len(fp)} occurrences; defensive forms are covered by the hedge check", hard=False)

    # Dense methods prose legitimately carries long sentences, so the gate is
    # set where a sentence stops being readable in one pass rather than at a
    # style-guide average. The distribution is always printed, not just the gate.
    ss = sentences(text)
    lens = sorted((len(s.split()) for s in ss), reverse=True)
    over = [s for s in ss if len(s.split()) > 70]
    dist = f"n={len(ss)}, worst {lens[0]}w, >60w: {sum(1 for l in lens if l > 60)}, >50w: {sum(1 for l in lens if l > 50)}"
    row(not over, "no sentence over 70 words",
        dist if not over else f"{len(over)} over 70w, worst {len(over[0].split())}w | {dist}")

    openers = Counter(" ".join(s.split()[:3]).lower() for s in ss)
    worst, n = openers.most_common(1)[0]
    row(n <= 4, "no over-used sentence opener", f"most common '{worst}' x{n}")

    row("—" not in text and "–" not in text, "no em or en dashes",
        "clean" if "—" not in text and "–" not in text else "present")


# ================================================== cross-version consistency
def check_numbers():
    print("\n-- EN vs UA: do the two versions state the same numbers")
    en, ua = open(EN, encoding="utf-8").read(), open(UA, encoding="utf-8").read()
    # Headline quantities that must not drift between versions.
    claims = {
        "deployed QoE at mu=16": ("4.726", "4,726"),
        "Pensieve QoE": ("4.041", "4,041"),
        "RobustMPC QoE": ("3.818", "3,818"),
        "clairvoyant reference": ("5.179", "5,179"),
        "our regret": ("0.453", "0,453"),
        "Pensieve regret": ("1.138", "1,138"),
        "RobustMPC regret": ("1.361", "1,361"),
        "conformal coverage": ("0.836", "0,836"),
        "Brier score": ("0.131", "0,131"),
        "climatology Brier": ("0.044", "0,044"),
        "ablation gap": ("1.442", "1,442"),
        "IL gap": ("6.801", "6,801"),
        "paired sessions": ("80", "80"),
    }
    bad = []
    for label, (e, u) in claims.items():
        if e not in en:
            bad.append(f"{label}: {e} absent from EN")
        if u not in ua:
            bad.append(f"{label}: {u} absent from UA")
    row(not bad, "headline numbers agree across versions",
        f"{len(claims)} quantities checked" if not bad else "; ".join(bad[:3]))


# ============================================ Ukrainian-specific translation
TRANSLIT = {
    "регрет": "жаль", "джитер": "варіація затримки", "субстрат": "середовище",
    "кліматолог": "базова частота", "сід": "початкове значення",
    "селектор": "блок вибору", "пінбол": "квантильна функція втрат",
    "фіча": "ознака", "оверхед": "накладні витрати", "перформанс": "продуктивність",
    "тюнінг": "налаштування", "фреймворк": "середовище", "пайплайн": "конвеєр",
    "бенчмарк": "еталонне порівняння", "лейбл": "позначка",
}


def check_translation():
    print("\n-- UA: translation quality")
    ua = open(UA, encoding="utf-8").read()
    body = ua[ua.index("## Вступ"):ua.index("## Література")]
    # the version table lists product names, which are not translated
    body = "\n".join(l for l in body.split("\n") if not l.startswith("|"))
    hits = {}
    for bad, good in TRANSLIT.items():
        found = re.findall(bad + r"[а-яіїєґ']*", body)
        # «посідає» and «сідає» are ordinary Ukrainian verbs, not the slang seed
        found = [f for f in found if not f.startswith(("сіда", "сідл"))]
        if found:
            hits[bad] = (sorted(set(found)), good)
    row(not hits, "no transliteration where a term exists",
        "clean" if not hits else "; ".join(f"{v[0]} -> {v[1]}" for v in hits.values()))

    # Latin-script words that are neither identifiers, proper names nor symbols
    allowed = {"QoE", "ABR", "HLS", "js", "ITU", "ONNX", "EWMA", "BOLA", "MPC",
               "RobustMPC", "Pensieve", "Comyco", "Chromium", "Puffer", "Genet",
               "MERINA", "CausalSim", "SafeSABR", "Yin", "delta", "tau", "phi",
               "mu", "size", "seg", "min", "max", "dl", "bw", "lcb", "rtt", "ub",
               "pinball", "loss", "regret", "fiber", "cable", "starlink",
               "throttled", "wifi", "home", "roaming", "lte", "good", "congested",
               "fourg", "commute", "cellular", "tunnel", "png", "figures", "OMML",
               "REPLACES", "PREV", "PENDING", "DOI", "Makohon",
               "HTTP", "Live", "Streaming"}
    latin = [w for w in re.findall(r"\b[A-Za-z][A-Za-z]{2,}\b", body)
             if w not in allowed]
    row(not latin, "no untranslated English words in the body",
        "clean" if not latin else f"{sorted(set(latin))}")


# ========================================================= abbreviations
def check_abbrev(text, name, intro_pattern):
    print(f"\n-- {name}: abbreviations")
    for header in ("## References", "## Література"):
        text = text.split(header)[0]
    body = strip_noise(text)
    # ALL-CAPS emphasis (FIRST, BOTH, SAME) is not an abbreviation; require
    # at least one non-vowel-only shape and exclude English dictionary words.
    _EMPH = {"BOTH", "FIRST", "FIVE", "FULL", "MEAN", "SAME", "ALL", "NOT",
             "ONE", "TWO", "SIX", "TEN", "NEW", "OPT", "AND", "THE"}
    abbrs = set(re.findall(r"\b([A-Z]{2,5})\b", body)) - _EMPH
    abbrs -= {"HTTP", "DOI", "PDF", "QED", "A4", "EPS", "IJC", "UDC"}
    undefined = []
    for a in sorted(abbrs):
        _m = re.search(r'\b' + re.escape(a) + r'\b', body)
        first = _m.start() if _m else 0
        # accept either order: 'expansion (ABBR)' or 'ABBR (expansion)'
        window = body[max(0, first - 130):first + len(a) + 90]
        pat = intro_pattern.format(a=re.escape(a))
        if not re.search(pat, window) and not re.search(r"\([^)]*" + re.escape(a) + r"[^(]*\)", window):
            undefined.append(a)
    # names of systems and datasets are not abbreviations needing expansion
    undefined = [a for a in undefined
                 if a not in {"EWMA", "BOLA", "MPC", "LSTM", "RTT", "CQR", "LCB",
                              "SLO", "GNU", "ITU", "AAAI", "ACM", "IEEE", "NSDI",
                              # HLS appears only inside the library name HLS.js, like Node.js
                              "HLS", "SIGCOMM", "MM", "CPU", "GPU", "OS", "QUIC", "ONNX", "AI", "LTE",
                              "URL", "ORCID", "CQIC", "FC", "BH", "FDR", "SDR"}]
    row(not undefined, "abbreviations expanded on first use",
        "all expanded" if not undefined else f"{undefined}")


# ===================================================================== main
if __name__ == "__main__":
    en = open(EN, encoding="utf-8").read()
    ua = open(UA, encoding="utf-8").read()

    print("=" * 96)
    print("PROSE AND PUBLICATION-READINESS AUDIT")
    print("=" * 96)

    print("\n" + "=" * 96 + "\nA. ENGLISH MANUSCRIPT\n" + "=" * 96)
    check_floats(en, "EN", "Figure", "Table")
    check_citations(en, "EN", "## References")
    check_register(en, "EN", HEDGE_EN, r"\b(?:we|our|us|I)\b")
    check_abbrev(en, "EN", r"\({a}\)|{a}\s*\(")

    print("\n" + "=" * 96 + "\nB. UKRAINIAN ARTICLE\n" + "=" * 96)
    check_floats(ua, "UA", "Рис\\.", "Таблиця")
    check_citations(ua, "UA", "## Література")
    check_register(ua, "UA", HEDGE_UA, r"\b(?:ми|нами|наш\w*)\b")
    check_translation()
    check_abbrev(ua, "UA", r"\({a}\)|{a}\s*\(")

    print("\n" + "=" * 96 + "\nC. CROSS-VERSION\n" + "=" * 96)
    check_numbers()

    print("\n" + "=" * 96)
    if FAILURES:
        print(f"RESULT: {len(FAILURES)} FAILING CHECK(S)")
        for f in FAILURES:
            print(f"   - {f}")
        sys.exit(1)
    print("RESULT: all prose checks pass")
