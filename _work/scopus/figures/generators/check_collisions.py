#!/usr/bin/env python3
"""Automated collision audit for every generated figure.

Eyeballing missed real overlaps twice (the flowchart's return path through the box
column, and boxes touching because FancyBboxPatch inflates them beyond their nominal
height). This renders each figure and reports, in figure pixels:
  A. text-vs-text overlaps  (labels colliding with each other)
  B. text spilling outside the axes
Anything reported here is a defect to fix, not a style preference.

Run: .venv-ml/bin/python3 _work/scopus/figures/generators/check_collisions.py
"""
import importlib.util
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("gen", os.path.join(HERE, "gen_paper_figs.py"))
gen = importlib.util.module_from_spec(spec)
sys.modules["gen"] = gen
spec.loader.exec_module(gen)

FIGS = ["fig_flowchart", "fig_architecture", "fig_mu_sweep", "fig_roster",
        "fig_calibration", "fig_per_scenario", "fig_oracle_regret",
        "fig_realizability", "fig_forest"]

# the simplified black-and-white block diagrams live in their own renderer
bw_spec = importlib.util.spec_from_file_location("genbw", os.path.join(HERE, "gen_bw_png.py"))
genbw = importlib.util.module_from_spec(bw_spec)
sys.modules["genbw"] = genbw
bw_spec.loader.exec_module(genbw)

TOL = 1.0          # px of permitted touch before it counts as an overlap
MIN_AREA = 12.0    # ignore hairline intersections of empty-ish labels


def overlap(a, b):
    dx = min(a.x1, b.x1) - max(a.x0, b.x0)
    dy = min(a.y1, b.y1) - max(a.y0, b.y0)
    return dx, dy, (dx * dy if dx > 0 and dy > 0 else 0.0)


def audit(name, module=None, arg=None):
    mod = module or gen
    saved, captured = mod.save, {}

    def capture(fig, out):
        captured["fig"] = fig          # keep the figure instead of closing it

    mod.save = capture
    if arg is None:
        getattr(mod, name)()
    else:
        mod.render(arg)
    mod.save = saved
    fig = captured["fig"]
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()

    problems = []
    for ax in fig.axes:
        texts = [t for t in ax.texts if t.get_text().strip()]
        boxes = []
        for t in texts:
            try:
                boxes.append((t, t.get_window_extent(renderer=rend)))
            except Exception:
                pass
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                dx, dy, area = overlap(boxes[i][1], boxes[j][1])
                if area > MIN_AREA and dx > TOL and dy > TOL:
                    a = boxes[i][0].get_text().replace("\n", " ")[:34]
                    b = boxes[j][0].get_text().replace("\n", " ")[:34]
                    problems.append(f"TEXT/TEXT  {area:7.0f}px  '{a}'  <->  '{b}'")
        ab = ax.get_window_extent(renderer=rend)
        for t, bb in boxes:
            if bb.x0 < ab.x0 - 60 or bb.x1 > ab.x1 + 60:
                problems.append(f"OUTSIDE    '{t.get_text()[:40]}'")
    plt.close(fig)
    return problems


def main():
    total = 0
    targets = [(n, None, None) for n in FIGS]
    targets += [(d["name"], genbw, d) for d in genbw.D.DIAGRAMS]
    for name, module, arg in targets:
        probs = audit(name, module, arg)
        total += len(probs)
        status = "OK" if not probs else f"{len(probs)} ISSUE(S)"
        print(f"{name:22s} {status}")
        for p in probs:
            print("    ", p)
    print("\nTOTAL COLLISIONS:", total)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
