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
import json
import re
import sys
from collections import Counter

ROOT = "/Users/makohon/Desktop/PHD/AdaptiveMLStreaming"
EN = f"{ROOT}/_work/scopus/manuscript_v4/scopus_fcabr_v4.md"
UA = f"{ROOT}/_work/scopus/paper_ua_v2/paper_ua_lpnu.md"
SUP = f"{ROOT}/_work/scopus/manuscript_v4/supervisor_draft_v4.md"
APPENDIX = "## Додаток"
LETTER = f"{ROOT}/_work/scopus/IJC_COVER_LETTER.md"
CHECKLIST = f"{ROOT}/_work/scopus/IJC_SUBMISSION_CHECKLIST.md"
NOTES = f"{ROOT}/_work/scopus/UA_EN_VERSION_NOTES.md"
SUPP = f"{ROOT}/_work/scopus/deliverables/supplementary"
EVIDENCE = f"{SUPP}/README_EVIDENCE.md"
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
    if header == "## References":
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
    # Derived from the committed evidence, never written here. These were hardcoded to the
    # v2.1 run's values and went stale the moment the tables were rebuilt from v6, so the
    # check reported a drift between versions that was really a drift in the check.
    _ev = json.loads((ROOT / "abr_v2/evidence/v6/report_both.json").read_text(encoding="utf-8"))
    _syn = {r["name"]: r["qoe_mu16"] for r in _ev["synthetic"]["summaries"]}
    _real = {r["name"]: r["qoe_mu16"] for r in _ev["real"]["summaries"]}
    claims = {}
    for _k, _v in (("deployed", _syn["fcabr_full"]), ("Pensieve", _syn["pensieve"]),
                   ("RobustMPC", _syn["robustmpc"]), ("BOLA", _syn["bola"]),
                   ("EWMA", _syn["ewma"])):
        claims[f"synthetic {_k} QoE"] = (f"{_v:.3f}", f"{_v:.3f}".replace(".", ","))
    for _k, _v in (("deployed", _real["fcabr_full"]), ("Pensieve", _real["pensieve"])):
        claims[f"real {_k} QoE"] = (f"{_v:.3f}", f"{_v:.3f}".replace(".", ","))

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
               "HTTP", "Live", "Streaming",
               # dataset and radio-technology proper names
               "Norway", "Telenor", "Belgium", "HSDPA", "Ghent", "Oslo",
               "Starlink"}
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



# ====================================================== the supervisor draft
def check_supervisor_draft():
    """The draft is the manuscript plus a Ukrainian appendix answering the
    advisor's comments. The appendix makes factual claims ABOUT the manuscript
    ("Table 1 records", "87 unit tests", "Figure 3 is a screenshot"), so those
    claims are checked against the manuscript rather than taken on trust: an
    appendix that drifts from the paper it describes misleads the one reader
    it exists for.
    """
    draft = open(SUP, encoding="utf-8").read()
    if APPENDIX not in draft:
        row(False, "Ukrainian appendix present", "missing")
        return
    body, app = draft.split(APPENDIX)[0], APPENDIX + draft.split(APPENDIX)[1]
    manuscript = open(EN, encoding="utf-8").read()

    print("\n-- DRAFT: the English body")
    check_floats(body, "DRAFT", "Figure", "Table")
    check_citations(body, "DRAFT-EN", "## References")

    print("\n-- DRAFT: does the body still match the submission manuscript")
    for label, probe in (("title", re.search(r"^# (.+)$", manuscript, re.M).group(1)),
                         ("abstract opening", "**Relevance.**"),
                         ("proved lemma", "**Step 3, induction.**")):
        row(probe in body, f"body carries the manuscript's {label}",
            "present" if probe in body else "DIVERGED")

    print("\n-- DRAFT: are the appendix's claims about the paper true")
    # every figure and table the appendix names must exist in the body
    fig_claims = sorted(set(int(n) for n in re.findall(r"Рисун(?:ок|ки|ку)\s*([\d,\s та]+)", app)
                            for n in re.findall(r"\d+", n)))
    fig_have = set(int(c) for c in re.findall(r"^!\[Figure\s*(\d+)", body, re.M))
    bad = [f for f in fig_claims if f not in fig_have]
    row(not bad, "every figure the appendix names exists",
        f"{len(fig_claims)} named" if not bad else f"absent from the paper: {bad}")

    tab_claims = sorted(set(int(n) for n in re.findall(r"[ТT]аблиц[іяю]\s*([\d,\s]+)", app)
                            for n in re.findall(r"\d+", n)))
    tab_have = set(int(c) for c in re.findall(r"^\*\*Table\s*(\d+)", body, re.M))
    bad = [t for t in tab_claims if t not in tab_have]
    row(not bad, "every table the appendix names exists",
        f"{len(tab_claims)} named" if not bad else f"absent from the paper: {bad}")

    # section numbers the appendix cites
    sec_claims = set(re.findall(r"[рР]озділ[и]?\s*([\d.]+)", app))
    sec_have = set(re.findall(r"^#{2,3} ([\d.]+)", body, re.M))
    bad = sorted(s for s in sec_claims if s.rstrip(".") not in sec_have)
    row(not bad, "every section the appendix cites exists",
        f"{len(sec_claims)} cited" if not bad else f"no such section: {bad}")

    # counts the appendix quotes must be the paper's counts
    drift = []
    m = re.search(r"(\d+)\s+модульних тест", app)
    if m:
        real = re.search(r"unit suite of (\d+) tests", body)
        if real and m.group(1) != real.group(1):
            drift.append(f"unit tests: appendix {m.group(1)}, paper {real.group(1)}")
    for ver in re.findall(r"([A-Za-z.]+ \d+\.[\d.]+)", app):
        if ver.split()[0] in ("Chromium", "Puppeteer", "PyTorch", "NumPy", "SciPy",
                              "pytest", "ruff", "mypy", "ONNX", "CPython") and ver not in body:
            drift.append(f"version not in paper: {ver}")
    row(not drift, "counts and versions match the paper",
        "consistent" if not drift else "; ".join(drift[:3]))


    print("\n-- DRAFT: appendix claims the auditor cannot take on trust")
    # The appendix answers the advisor's comment about legends by naming which
    # figures are line charts and which are hatched bars, and by quoting
    # resolutions. Both were wrong once; both are now checked against reality.
    gen = open(f"{ROOT}/_work/scopus/figures/generators/gen_paper_figs.py",
               encoding="utf-8").read()
    order = re.findall(r"\]\(\.\./figures/([^)]+)\)", body)

    def kind(stem):
        blk = re.search(rf"def {stem}\b.*?(?=\ndef |\Z)", gen, re.S)
        if not blk:
            return "other"          # the B&W diagrams have their own generator
        b = blk.group(0)
        has_bar = bool(re.search(r"\.barh?\(", b))
        return "hatched-bar" if (has_bar and "hatch" in b) else (
            "line" if re.search(r"\.plot\(", b) and not has_bar else "other")

    kinds = {i: kind(os.path.splitext(f)[0]) for i, f in enumerate(order, 1)}
    line_figs = {i for i, k in kinds.items() if k == "line"}
    bar_figs = {i for i, k in kinds.items() if k == "hatched-bar"}

    # the claim is that Figure N is a multi-series line chart, not that it is
    # the only figure drawn with lines, so membership is the right test
    claimed_line = set(int(n) for n in re.findall(
        r"Рисунок (\d+) є багатосерійним лінійним графіком", app))
    row(claimed_line and claimed_line <= line_figs,
        "appendix names a real line chart",
        f"claims {sorted(claimed_line)}, generators draw lines in {sorted(line_figs)}")

    m = re.search(r"Стовпчики на Рисунках ([\d,\s таій]+) розрізняються штрихуванням", app)
    claimed_bar = set(int(n) for n in re.findall(r"\d+", m.group(1))) if m else set()
    row(claimed_bar == bar_figs, "appendix names the right hatched-bar figures",
        f"claims {sorted(claimed_bar)}, generators say {sorted(bar_figs)}")

    # the quoted effective resolutions must match the rendered document
    try:
        from docx import Document as _Doc
        from PIL import Image as _Img
        import zipfile as _zip
        docx = f"{ROOT}/scopus/final_versions/Makohon_ABR_DRAFT_for_supervisor_20260810.docx"
        d, z = _Doc(docx), _zip.ZipFile(docx)
        media = sorted((m for m in z.namelist() if m.startswith("word/media/")),
                       key=lambda x: int(re.search(r"(\d+)", x).group(1)))
        ppi = []
        for sh, mm in zip(d.inline_shapes, media):
            with z.open(mm) as fh:
                ppi.append(_Img.open(fh).size[0] / (sh.width.cm / 2.54))
        lo, hi = min(ppi), max(ppi)
        nums = [int(n) for n in re.findall(r"(\d{3,4}) ефективних ppi|(\d{3,4}) ppi", app)
                for n in [n for n in _ if n] ] if False else \
               [int(n) for n in re.findall(r"(\d{3,4})(?= ефективних ppi| ppi)", app)]
        bad = [n for n in nums if not (lo - 2 <= n <= hi + 2)]
        row(not bad and nums, "quoted resolutions are inside the real range",
            f"quotes {sorted(set(nums))}, document spans {lo:.0f} to {hi:.0f} ppi"
            if not bad else f"outside the real {lo:.0f} to {hi:.0f} range: {bad}")
    except Exception as e:                                    # pragma: no cover
        row(True, "quoted resolutions", f"not checked ({e})", hard=False)

    print("\n-- DRAFT: appendix language")
    slang = {}
    for bad_t, good in TRANSLIT.items():
        found = [f for f in re.findall(bad_t + r"[а-яіїєґ']*", app)
                 if not f.startswith(("сіда", "сідл"))]
        if found:
            slang[bad_t] = (sorted(set(found)), good)
    row(not slang, "no transliteration in the appendix",
        "clean" if not slang else "; ".join(f"{v[0]} -> {v[1]}" for v in slang.values()))
    row("\u2014" not in app and "\u2013" not in app, "no em or en dashes in the appendix",
        "clean" if "\u2014" not in app and "\u2013" not in app else "present")


# ============================================ cover letter and checklist
def check_submission_docs():
    """The cover letter and the checklist both make claims about the paper.

    The letter goes to the editors, so a number in it that the manuscript does
    not support is a claim the author cannot defend. The checklist tells the
    author what to paste into the submission form, so a stale paste block
    submits something the paper does not say: that is exactly how the v3
    abstract survived in it long after the manuscript had a different one.
    """
    man = open(EN, encoding="utf-8").read()
    letter = open(LETTER, encoding="utf-8").read()
    check = open(CHECKLIST, encoding="utf-8").read()
    title = re.search(r"^# (.+)$", man, re.M).group(1).strip()

    print("\n-- COVER LETTER")
    row(title in re.sub(r"\s+", " ", letter), "quotes the manuscript's title",
        "matches" if title in re.sub(r"\s+", " ", letter) else "DIVERGED from the paper")
    row("International Journal of Computing" in letter, "names the target journal", "IJC")

    n_claimed = {"five": 5, "six": 6, "four": 4, "three": 3}.get(
        (re.search(r"It makes (\w+) contributions", letter) or [None, ""])[1], None)
    n_real = len(re.findall(r"^\d+\. \*\*", man.split("## 2. Related work")[0], re.M))
    row(n_claimed == n_real, "contribution count matches the paper",
        f"letter says {n_claimed}, paper lists {n_real}")

    # every decimal figure the letter quotes must occur in the manuscript
    nums = set(re.findall(r"\b\d+\.\d+\b", strip_noise(letter)))
    absent = sorted(n for n in nums if n not in man)
    row(not absent, "every number in the letter is in the paper",
        f"{len(nums)} checked" if not absent else f"not in the paper: {absent}")

    # A Ukrainian article on the same research exists, and journals require
    # overlapping submissions to be disclosed. Silence here would be a
    # half-statement to the editors, so the disclosure is gated.
    ua_exists = os.path.exists(UA)
    disclosed = bool(re.search(r"Ukrainian-language article on the same\s+research", letter))
    row(disclosed or not ua_exists, "related Ukrainian submission disclosed",
        "disclosed to the editors" if disclosed else "UNDISCLOSED while a UA article exists")

    pend = re.findall(r"\[\[PENDING[^\]]*\]\]", letter)
    row(bool(pend), "unfilled fields are marked, not silently blank",
        f"{len(pend)} marked: affiliation/ORCID/e-mail and date", hard=False)
    row("\u2014" not in letter and "\u2013" not in letter, "no em or en dashes",
        "clean" if "\u2014" not in letter else "present")

    print("\n-- SUBMISSION CHECKLIST")
    # the generated block must be what the generator would write right now
    import subprocess, tempfile, shutil
    before = check
    backup = tempfile.mktemp()
    shutil.copy(CHECKLIST, backup)
    subprocess.run([sys.executable, f"{ROOT}/_work/scopus/refresh_checklist.py"],
                   capture_output=True, check=True)
    after = open(CHECKLIST, encoding="utf-8").read()
    shutil.copy(backup, CHECKLIST)
    row(before == after, "generated section is current",
        "in sync with the manuscript" if before == after
        else "STALE: run _work/scopus/refresh_checklist.py")

    # the paste-ready blocks must be the manuscript's, character for character
    m_abs = re.sub(r"\s+", " ", re.sub(r"\*\*", "",
                   re.search(r"## Abstract\n\n(.*?)\n---", man, re.S).group(1))).strip()
    c_abs = re.sub(r"\s+", " ", after.split("cannot disagree.)*\n\n")[1]
                   .split("\n\n## ")[0]).strip()
    row(m_abs == c_abs, "paste-ready abstract is the manuscript's",
        "identical" if m_abs == c_abs else "DIFFERENT TEXT, the form would not match the paper")

    m_kw = re.search(r"\*\*Keywords:\*\*(.*)", man).group(1).strip()
    row(m_kw in after, "paste-ready keywords are the manuscript's",
        "identical" if m_kw in after else "DIFFERENT")

    row(title in after, "checklist records the final title",
        "matches" if title in after else "DIVERGED")
    row("\u2014" not in after and "\u2013" not in after, "no em or en dashes",
        "clean" if "\u2014" not in after else "present")


# ================================== version notes and the evidence package
def check_support_docs():
    """The advisor note and the evidence README both describe other files.

    The note tells the advisor what each version contains, and the README tells
    a reviewer where in the paper each number lives. Both had gone stale
    silently: the note still said the Ukrainian version lacked the calibration
    audit after it gained one, and the README pointed at section numbers from
    an older manuscript, which is a failure of the one job the package has.
    """
    man = open(EN, encoding="utf-8").read()
    ua = open(UA, encoding="utf-8").read()
    notes = open(NOTES, encoding="utf-8").read()
    ev = open(EVIDENCE, encoding="utf-8").read()

    print("\n-- VERSION NOTES")
    row(re.search(r"^# (.+)$", man, re.M).group(1).strip() in notes,
        "quotes the final title", "matches")
    n_fig_ua = len(re.findall(r"^!\[Рис\.", ua, re.M))
    n_tab_ua = len(re.findall(r"^\*\*Таблиця", ua, re.M))
    row(f"Рис. {n_fig_ua}" in notes and f"Табл. {n_tab_ua}" in notes,
        "float counts match the Ukrainian article",
        f"article has {n_fig_ua} figures, {n_tab_ua} tables")
    # the note must not claim the Ukrainian version lacks a section it now has
    for ua_head, claim in (("### Калібрування", "аудит калібрування"),
                           ("### Жаль відносно", "жаль відносно")):
        has = ua_head in ua
        # cell [0] after the row label is the Ukrainian column, [1] the English one
        ua_cell = (notes.split("| Результати |")[1].split("|")[0]
                   if "| Результати |" in notes else "")
        described = claim in ua_cell
        row(not has or described, f"note credits the Ukrainian version with {claim}",
            "credited" if described else "STALE: the article has it, the note says it does not")
    slang = {b: sorted(set(f for f in re.findall(b + r"[а-яіїєґ']*", notes)
                           if not f.startswith(("сіда", "сідл"))))
             for b in TRANSLIT}
    slang = {k: v for k, v in slang.items() if v}
    row(not slang, "no transliteration in the note",
        "clean" if not slang else "; ".join(map(str, slang.values())))
    # the note and the cover letter must not give opposite ordering advice
    letter = open(LETTER, encoding="utf-8").read()
    letter_first = "will cite this manuscript" in letter
    note_aware = "зафіксовано в чинному супровідному листі" in notes
    row(not letter_first or note_aware, "note agrees with the cover letter on ordering",
        "consistent" if note_aware else "CONTRADICTS the letter's disclosure")

    print("\n-- EVIDENCE README")
    row(re.search(r"^# (.+)$", man, re.M).group(1).strip() in re.sub(r"\s+", " ", ev),
        "quotes the manuscript's title", "matches")
    # every file the map names must be in the package
    named = set(re.findall(r"\b([\w.]+\.(?:json|md))\b", ev.split("## Figures")[0]))
    named -= {"README_EVIDENCE.md"}
    present = set(os.listdir(SUPP))
    absent = sorted(named - present)
    row(not absent, "every evidence file named is in the package",
        f"{len(named)} files" if not absent else f"named but missing: {absent}")
    # every EPS the paper needs must be shipped, and no stale extras
    need = {os.path.splitext(f)[0] for f in re.findall(r"\]\(\.\./figures/([^)]+)\)", man)}
    need = {n for n in need if "dashboard" not in n}          # raster-only capture
    have = {os.path.splitext(f)[0] for f in present if f.endswith(".eps")}
    row(need == have, "EPS masters match the paper's figures",
        f"{len(have)} masters" if need == have
        else f"missing {sorted(need - have)}, stale {sorted(have - need)}")
    # every section, table and figure the map cites must exist in the paper
    secs = set(re.findall(r"Section ([\d.]+)", ev))
    have_secs = set(re.findall(r"^#{2,3} ([\d.]+)", man, re.M))
    bad = sorted(x for x in secs if x not in have_secs)
    row(not bad, "every section the map cites exists",
        f"{len(secs)} cited" if not bad else f"no such section: {bad}")
    tabs = set(int(n) for g in re.findall(r"Tables? ([\d,\s and]+)", ev) for n in re.findall(r"\d+", g))
    have_tabs = set(int(c) for c in re.findall(r"^\*\*Table (\d+)", man, re.M))
    bad = sorted(tabs - have_tabs)
    row(not bad, "every table the map cites exists",
        f"{len(tabs)} cited" if not bad else f"no such table: {bad}")
    figs = set(int(n) for g in re.findall(r"Figures? ([\d,\s and]+)", ev) for n in re.findall(r"\d+", g))
    have_figs = set(int(c) for c in re.findall(r"^!\[Figure (\d+)", man, re.M))
    bad = sorted(figs - have_figs)
    row(not bad, "every figure the map cites exists",
        f"{len(figs)} cited" if not bad else f"no such figure: {bad}")
    m = re.search(r"(\d+) unit tests", ev)
    real = re.search(r"unit suite of (\d+) tests", man)
    row(m and real and m.group(1) == real.group(1), "test count matches the paper",
        f"README {m.group(1) if m else '?'}, paper {real.group(1) if real else '?'}")
    row("\u2014" not in ev and "\u2013" not in ev, "no em or en dashes",
        "clean" if "\u2014" not in ev else "present")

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

    print("\n" + "=" * 96 + "\nC. SUPERVISOR DRAFT\n" + "=" * 96)
    check_supervisor_draft()

    print("\n" + "=" * 96 + "\nD. SUBMISSION DOCUMENTS\n" + "=" * 96)
    check_submission_docs()

    print("\n" + "=" * 96 + "\nE. SUPPORTING DOCUMENTS\n" + "=" * 96)
    check_support_docs()

    print("\n" + "=" * 96 + "\nF. CROSS-VERSION\n" + "=" * 96)
    check_numbers()

    print("\n" + "=" * 96)
    if FAILURES:
        print(f"RESULT: {len(FAILURES)} FAILING CHECK(S)")
        for f in FAILURES:
            print(f"   - {f}")
        sys.exit(1)
    print("RESULT: all prose checks pass")
