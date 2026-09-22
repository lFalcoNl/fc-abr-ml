#!/usr/bin/env python3
"""Derive Figure 11 from the full-page capture, reproducibly.

Figures 3 and 11 were two captures of the same page seconds apart: same
controller, same layout, differing only in the telemetry values that had
ticked over. Figure 11's caption described it as the configuration and
telemetry panels, which is a part of that page, so the figure is now that
part. The crop is computed here rather than done by hand, so Figure 11 is
derivable from its source like every other figure in the paper, and the
original full-page capture is kept beside it as fig_dashboard_telemetry_full.

Run: .venv-ml/bin/python3 _work/scopus/figures/generators/crop_dashboard.py
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
FIGDIR = os.path.dirname(HERE)
SRC = os.path.join(FIGDIR, "fig_dashboard_telemetry_full.png")
DST = os.path.join(FIGDIR, "fig_dashboard_telemetry.png")

# configuration card through the end of the telemetry grid, in source pixels
BOX = (520, 1340, 2360, 2312)


def main():
    src = Image.open(SRC)
    if src.size != (2880, 2320):
        raise SystemExit(f"unexpected capture size {src.size}; the crop box assumes 2880x2320")
    crop = src.crop(BOX)
    crop.save(DST)
    print({"source": os.path.basename(SRC), "box": BOX, "result": crop.size})


if __name__ == "__main__":
    main()
