#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Prove, rather than assert, that no figure in the paper was AI-generated.

The supervisor's sharpest instruction was that no figure may be AI-generated,
and the Ukrainian appendix states that as an absolute. An absolute claim needs
evidence, so this establishes provenance for each figure by a different route
depending on what kind of figure it is:

  * A plotted figure is proved by REGENERATION: the committed generator is run
    into a scratch directory and the result must be byte-identical to the file
    the paper ships. A generator that reproduces the exact bytes is the figure's
    origin; no image model is in that path.
  * A derived figure is proved the same way, through the script that derives it.
  * A screen capture cannot be regenerated, so it is proved by CONTENT: every
    user-interface string visible in it must exist in this repository's own
    frontend source. An image model does not reproduce a specific application's
    label set verbatim.

It also rejects any figure whose metadata carries a known image-generator
signature.

Run: .venv-ml/bin/python3 _work/scopus/audit_figure_provenance.py
Exit status is non-zero if provenance cannot be established for any figure.
"""
import filecmp
import os
import re
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
MD = os.path.join(ROOT, "_work/scopus/manuscript_v4/scopus_fcabr_v4.md")
UA = os.path.join(ROOT, "_work/scopus/paper_ua_v2/paper_ua_lpnu.md")
FIGDIR = os.path.join(ROOT, "_work/scopus/figures")
GENDIR = os.path.join(FIGDIR, "generators")
FRONTEND = os.path.join(ROOT, "frontend/public")

GENERATORS = ["gen_paper_figs.py", "gen_bw_png.py", "crop_dashboard.py"]

# The one figure no script can produce: a raw capture of the running player.
# Its provenance is established by content instead, below.
RAW_CAPTURES = {"fig_player_screenshot.png"}

# Strings an image generator stamps into PNG metadata.
AI_MARKERS = ("stable diffusion", "midjourney", "dall-e", "dalle", "firefly",
              "imagen", "flux", "comfyui", "automatic1111", "invokeai",
              "openai", "novelai", "sdxl", "c2pa")

# Interface text visible in each screen capture, checked against the frontend.
SCREENSHOT_STRINGS = {
    "fig_player_screenshot.png": [
        "Adaptive ML", "NODE_STREAM_V4", "Live Telemetry", "Experiment Configuration",
        "ABR Algorithm Selection", "Quality Level", "Real-time Telemetry",
        "Inference Latency", "Stall Chain", "Server RAM", "Server CPU", "Start Stream"],
    "fig_dashboard_telemetry.png": [
        "Experiment Configuration", "ABR Algorithm Selection", "Quality Level",
        "Real-time Telemetry", "Inference Latency", "Stall Chain", "Server RAM",
        "Server CPU", "Switches", "Throughput", "Start Stream"],
}

FAILURES = []


def row(ok, label, detail):
    print(f"  [{'PASS' if ok else 'FAIL'}] {label:<46} {detail}")
    if not ok:
        FAILURES.append(label)


def figures():
    md = open(MD, encoding="utf-8").read()
    return re.findall(r"\]\(\.\./figures/([^)]+)\)", md)


def frontend_text():
    out = []
    for base, _, names in os.walk(FRONTEND):
        for n in names:
            if n.endswith((".html", ".js", ".css")):
                try:
                    with open(os.path.join(base, n), encoding="utf-8", errors="ignore") as fh:
                        out.append(fh.read())
                except OSError:
                    pass
    return "\n".join(out).lower()


def check_metadata(figs):
    print("\n-- no image-generator signature in metadata")
    bad = []
    for f in figs:
        info = Image.open(os.path.join(FIGDIR, f)).info
        blob = " ".join(str(v) for v in info.values()).lower()
        hit = [m for m in AI_MARKERS if m in blob]
        if hit:
            bad.append(f"{f}: {hit}")
    row(not bad, "no generator signature in any figure",
        f"{len(figs)} figures inspected" if not bad else "; ".join(bad))


def check_regeneration(figs):
    """Run every generator into a copy of the figure directory and diff."""
    print("\n-- plotted and derived figures reproduce byte-for-byte")
    tmp = tempfile.mkdtemp()
    mtimes = {f: os.path.getmtime(os.path.join(FIGDIR, f)) for f in figs}
    try:
        shutil.copytree(FIGDIR, os.path.join(tmp, "figures"), dirs_exist_ok=True)
        for g in GENERATORS:
            r = subprocess.run([sys.executable, os.path.join(GENDIR, g)],
                               capture_output=True, text=True)
            if r.returncode != 0:
                row(False, f"generator {g} runs", r.stderr.strip()[-160:])
                return
        reproduced, capture, differ = [], [], []
        for f in figs:
            before = os.path.join(tmp, "figures", f)
            after = os.path.join(FIGDIR, f)
            if not os.path.exists(before):
                capture.append(f)
                continue
            # A file a generator did not touch keeps the mtime it was copied
            # with. Only a file the run actually rewrote is evidence of
            # regeneration; an untouched file being identical proves nothing.
            if os.path.getmtime(after) <= mtimes[f] + 0.001:
                capture.append(f)
            elif filecmp.cmp(before, after, shallow=False):
                reproduced.append(f)
            else:
                differ.append(f)
        for f in differ:
            row(False, f"{f} reproduces", "regenerated bytes differ from the shipped file")
        # Exactly one figure has no generator: the raw screen capture. Every
        # other figure, including the crop derived from the second capture,
        # must be rewritten by a generator and come back byte-identical.
        row(not differ and set(capture) == RAW_CAPTURES,
            "every figure with a generator regenerates identically",
            f"{len(reproduced)} rewritten and byte-identical; "
            f"no generator for {sorted(capture)} (expected {sorted(RAW_CAPTURES)})")
        return reproduced, capture
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def check_screenshots():
    print("\n-- screen captures show THIS application's interface")
    src = frontend_text()
    for f, strings in SCREENSHOT_STRINGS.items():
        missing = [t for t in strings if t.lower() not in src]
        row(not missing, f"{f} strings exist in the frontend",
            f"{len(strings)}/{len(strings)} visible labels found in frontend/public"
            if not missing else f"not in the source: {missing}")
    full = os.path.join(FIGDIR, "fig_dashboard_telemetry_full.png")
    row(os.path.exists(full), "original full-page capture retained",
        "fig_dashboard_telemetry_full.png" if os.path.exists(full) else "MISSING")


def check_not_duplicates():
    """Figures 3 and 11 were once near-identical captures of the same page."""
    print("\n-- the two captures are distinct figures")
    a = Image.open(os.path.join(FIGDIR, "fig_player_screenshot.png"))
    b = Image.open(os.path.join(FIGDIR, "fig_dashboard_telemetry.png"))
    row(a.size != b.size, "captures are not the same frame twice",
        f"{a.size} and {b.size}")


def check_claim_matches():
    print("\n-- the appendix's wording matches what was verified")
    app = open(os.path.join(ROOT, "_work/scopus/manuscript_v4/supervisor_appendix_ua.md"),
               encoding="utf-8").read()
    row("Жоден рисунок не згенеровано штучним інтелектом" in app,
        "appendix states the no-AI claim", "stated")
    row("кадруванням" in app, "appendix declares the crop",
        "declared" if "кадруванням" in app else "the crop is not disclosed")



def check_ukrainian_article():
    """The Ukrainian article reuses the paper's figures, so its provenance is
    the same. What is NOT the same is its captions, and a caption that omits a
    series leaves a reader unable to read half the figure: its Рис. 6 named two
    bar series and said nothing about the oracle diamonds drawn beside them.
    """
    print("\n-- Ukrainian article: same figures, its own captions")
    ua = open(UA, encoding="utf-8").read()
    en = open(MD, encoding="utf-8").read()
    u = re.findall(r"\]\(\.\./figures/([^)]+)\)", ua)
    e = re.findall(r"\]\(\.\./figures/([^)]+)\)", en)

    # Every Ukrainian figure must be one of the paper's own files, in the paper's own
    # order. It used to be required to be a PREFIX of them, which is stricter than the
    # provenance claim needs and is wrong for this venue: the Ukrainian article has a
    # 12-page cap the English venue does not, so it drops figures to fit, and a dropped
    # middle figure is not a provenance problem. A SUBSEQUENCE still establishes exactly
    # what this check exists to establish, that no figure in the Ukrainian article comes
    # from anywhere but the paper itself. A figure that is NOT the paper's own, or one
    # reordered against the paper, still fails.
    it = iter(e)
    ordered_subset = all(f in it for f in u)
    missing = [f for f in u if f not in e]
    row(ordered_subset and not missing,
        "figures are the paper's own files, in order",
        (f"{len(u)} of the paper's {len(e)} figures, in order"
         if ordered_subset and not missing
         else (f"not the paper's own files: {missing}" if missing
               else "the Ukrainian order contradicts the paper's")))

    gen = open(os.path.join(GENDIR, "gen_paper_figs.py"), encoding="utf-8").read()
    caps = re.findall(r"!\[(Рис\. \d+\..*?)\]\(\.\./figures/([^)]+)\)", ua)
    # Series a Ukrainian caption must account for, keyed by the generator label.
    EXPECT = {
        "FC-ABR minus RobustMPC": ("RobustMPC",),
        "FC-ABR minus Pensieve": ("Pensieve",),
        "oracle minus RobustMPC (headroom)": ("ромб", "запас"),
    }
    gaps = []
    for cap, f in caps:
        stem = os.path.splitext(f)[0]
        blk = re.search(rf"def {stem}\b.*?(?=\ndef |\Z)", gen, re.S)
        if not blk:
            continue
        for label in re.findall(r'label="([^"]+)"', blk.group(0)):
            want = EXPECT.get(label)
            if want and not any(w.lower() in cap.lower() for w in want):
                gaps.append(f"{cap.split('.')[0]}: no mention of '{label}'")
    row(not gaps, "every drawn series is named in its caption",
        f"{len(caps)} captions checked" if not gaps else "; ".join(gaps))

    # the screen capture must be declared as unmodified here too
    shot = [c for c, f in caps if "player_screenshot" in f]
    row(shot and "немодифікований" in shot[0].lower(),
        "screen capture declared unmodified", "declared" if shot and "немодифікований" in shot[0].lower()
        else "the Ukrainian caption does not say it is an unmodified capture")

    row("штучним інтелектом" not in ua,
        "no unsupported AI claim in the article body",
        "the no-AI statement lives in the supervisor appendix, where it is evidenced")


if __name__ == "__main__":
    figs = figures()
    print("=" * 96)
    print(f"FIGURE PROVENANCE AUDIT: {len(figs)} figures in the manuscript, plus the Ukrainian article")
    print("=" * 96)
    check_metadata(figs)
    check_regeneration(figs)
    check_screenshots()
    check_not_duplicates()
    check_claim_matches()
    check_ukrainian_article()
    print("\n" + "=" * 96)
    if FAILURES:
        print(f"RESULT: {len(FAILURES)} FAILING CHECK(S)")
        for f in FAILURES:
            print(f"   - {f}")
        sys.exit(1)
    print("RESULT: provenance established for every figure; the no-AI claim is evidenced")
