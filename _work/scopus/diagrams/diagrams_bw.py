"""Single source of truth for the two simplified black-and-white block diagrams.

The advisor asked for the article's block diagrams redrawn in the plainest possible
form: no colour fills, no gradients, no shadows, no 3D, no icons; plain rectangular
blocks, thin even lines, straight (axis-aligned) arrows, one label font, legible in
grayscale print. The geometry is declared ONCE here, in centimetres with the origin
at the top-left and y growing downwards, and is consumed by two renderers:

  generators/gen_bw_png.py        -> PNG (300 dpi) + EPS, for embedding in the articles
  generators/build_diagrams_pptx.py -> native PowerPoint rectangles, connectors and
                                       text boxes, one slide per diagram, editable

Declaring the geometry once means the figure in the paper and the editable PowerPoint
cannot drift apart. A self-check (assert_layout) refuses any overlapping blocks.

All block outlines are 0.75 pt black on white; every edge is drawn as a sequence of
axis-aligned segments, so no arrow is ever diagonal.
"""

CANVAS_W, CANVAS_H = 16.0, 24.0        # cm; <= the text width of both target journals
# Each diagram gets a canvas trimmed to its own content plus a 0.6 cm margin.
# A shared 24 cm canvas made both figures taller on the page than their
# drawings need, and page height is the binding constraint at the UA venue.
MARGIN = 0.6
BLOCK_LW_PT = 0.75                      # thin even line
FONT = "Times New Roman"
FS_BLOCK = 9.0                          # pt, block labels
FS_STAGE = 9.5                          # pt, stage headings (same face, not bold)
FS_EDGE = 8.0                           # pt, branch labels


def _stack(groups, top=0.9, block_h=1.35, gap=0.50, group_gap=0.80, head_h=0.60):
    """Stack labelled groups of single-column blocks; returns (labels, blocks)."""
    labels, blocks, y = [], [], top
    for head, texts in groups:
        labels.append({"text": head, "x": 1.15, "y": y + head_h / 2, "align": "left",
                       "size": FS_STAGE, "bold": False})
        y += head_h + 0.30
        for t in texts:
            blocks.append({"id": t[0], "text": t[1], "cx": 8.55, "cy": y + block_h / 2,
                           "w": 12.6, "h": block_h})
            y += block_h + gap
        y = y - gap + group_gap
    return labels, blocks



def _wrap_blocks(blocks):
    """Wrap each label to its box, so no text can ever overflow its rectangle.

    Times New Roman averages ~0.42 em per character; at FS_BLOCK the usable width is
    the box width less a 0.35 cm inner padding. Explicit newlines are preserved.
    """
    import textwrap
    char_cm = 0.42 * FS_BLOCK / 72.0 * 2.54
    for b in blocks:
        cols = max(8, int((b["w"] - 0.35) / char_cm))
        out = []
        for para in b["text"].split("\n"):
            out.extend(textwrap.wrap(para, width=cols) or [""])
        b["text"] = "\n".join(out)
        b["lines"] = len(out)
        assert max(len(l) for l in out) <= cols, (b["id"], out)
    return blocks


def assert_layout(d):
    """No two blocks may overlap, and nothing may leave the canvas."""
    bs = d["blocks"]
    for i in range(len(bs)):
        a = bs[i]
        assert a["cx"] - a["w"] / 2 >= -0.01 and a["cx"] + a["w"] / 2 <= CANVAS_W + 0.01, a["id"]
        assert a["cy"] - a["h"] / 2 >= -0.01 and a["cy"] + a["h"] / 2 <= CANVAS_H + 0.01, a["id"]
        for j in range(i + 1, len(bs)):
            b = bs[j]
            dx = min(a["cx"] + a["w"] / 2, b["cx"] + b["w"] / 2) - max(a["cx"] - a["w"] / 2, b["cx"] - b["w"] / 2)
            dy = min(a["cy"] + a["h"] / 2, b["cy"] + b["h"] / 2) - max(a["cy"] - a["h"] / 2, b["cy"] - b["h"] / 2)
            assert not (dx > 0.02 and dy > 0.02), f"{a['id']} overlaps {b['id']}"
    return d


# --------------------------------------------------------------- Figure 1
_ARCH_GROUPS = [
    ("TRAINING  (training seeds only)", [
        ("T1", "640 domain-randomised traces\n(16 jittered realisations per scenario and seed)"),
        ("T2", "True-future lookahead teacher\nlabels 111,360 decisions"),
        ("T3", "Two-layer LSTM, five training seeds\nheads: actor, stall risk, multi-quantile throughput"),
    ]),
    ("SELECTION AND FREEZE  (validation seeds)", [
        ("S1", "Validation-only selection of every decision parameter\n(epoch, confidence, up-cap, veto; deployed seed)"),
        ("S2", "Frozen checkpoint and ONNX export\n(numerical parity gate)"),
    ]),
    ("RUNTIME  (frozen; held-out evaluation)", [
        ("R1", "Telemetry window: 10 steps x 32 cross-layer features"),
        ("R2", "Quantile head: raw lower quantile of throughput"),
        ("R3", "Online conformal correction: lower confidence bound"),
        ("R4", "Buffer-reachability certificate: certified-safe set"),
        ("R5", "Selection inside the certified set: rung to fetch"),
    ]),
]
_a_labels, _a_blocks = _stack(_ARCH_GROUPS)
ARCHITECTURE = assert_layout({
    "name": "fig1_architecture_bw",
    "title": "Figure 1. Training, selection and runtime stages of the controller",
    "labels": _a_labels,
    "blocks": _wrap_blocks(_a_blocks),
    # straight vertical arrows between consecutive blocks
    "edges": [{"pts": [(a["cx"], a["cy"] + a["h"] / 2), (b["cx"], b["cy"] - b["h"] / 2)],
               "label": ""}
              for a, b in zip(_a_blocks, _a_blocks[1:])],
})


# --------------------------------------------------------------- Figure 2
# Every block is a plain rectangle (the advisor asked for rectangular blocks, so the
# four decision points are rectangles holding a question, with the branch condition
# carried on the outgoing arrow instead of by a diamond).
_CX, _LX, _RX, _EX = 6.60, 3.85, 9.35, 13.25      # centre, left branch, right branch, escape
_WIDE, _DEC, _BR, _ESC = 10.60, 6.00, 4.90, 4.80
_H, _GAP, _TOP = 1.25, 0.62, 0.90

_FLOW_ROWS = [
    ("F1", "c", "Segment boundary: telemetry window, buffer level, phase flag", _WIDE),
    ("F2", "c", "Network forward pass: rung scores and raw throughput quantile", _WIDE),
    ("F3", "c", "Residual window has at least n_min samples?", _DEC),
    ("F4", "b", ("Lower bound = raw quantile minus\nconformal correction",
                 "Lower bound = classical\nharmonic-mean bound"), _BR),
    ("F6", "c", "Roll the worst-case buffer forward over the horizon, for every rung", _WIDE),
    ("F7", "c", "Playback has started?", _DEC),
    ("F8", "b", ("Certify a rung if its worst-case\ndownload never exceeds the buffer",
                 "Startup fill: buffer only grows,\nno stall is possible"), _BR),
    ("F10", "c", "Certified-safe set of rungs", 7.00),
    ("F11", "c", "Only the fallback rung certified?", _DEC),
    ("F13", "c", "Choose the highest-scoring rung inside the certified-safe set", 10.00),
    ("F14", "c", "Does the chosen rung exceed the previous rung by more than the cap?", _DEC),
    ("F16", "c", "Fetch the rung; after the download, append the residual", _WIDE),
]

_blocks, _y, _rowy = [], _TOP, {}
for rid, kind, text, w in _FLOW_ROWS:
    cy = _y + _H / 2
    _rowy[rid] = cy
    if kind == "c":
        _blocks.append({"id": rid, "text": text, "cx": _CX, "cy": cy, "w": w, "h": _H})
    else:
        _blocks.append({"id": rid + "L", "text": text[0], "cx": _LX, "cy": cy, "w": w, "h": _H})
        _blocks.append({"id": rid + "R", "text": text[1], "cx": _RX, "cy": cy, "w": w, "h": _H})
    _y += _H + _GAP
_blocks.append({"id": "F12", "text": "Fetch the lowest rung\n(the certificate withdraws)",
                "cx": _EX, "cy": _rowy["F11"], "w": _ESC, "h": _H})
_blocks.append({"id": "F15", "text": "Limit the rise to the\nsmoothness cap",
                "cx": _EX, "cy": _rowy["F14"], "w": _ESC, "h": _H})

_B = {b["id"]: b for b in _blocks}
def _b(i): return _B[i]["cy"] + _B[i]["h"] / 2          # bottom edge
def _t(i): return _B[i]["cy"] - _B[i]["h"] / 2          # top edge


def _split(dec, nxt, lab_l, lab_r):
    """Decision -> two branch boxes -> merge into the next centre block, orthogonally."""
    ym = (_b(dec) + _t(nxt + "L")) / 2
    yj = (_b(nxt + "L") + _t(_MERGE[nxt])) / 2
    return [
        {"pts": [(_CX, _b(dec)), (_CX, ym), (_LX, ym), (_LX, _t(nxt + "L"))], "label": lab_l},
        {"pts": [(_CX, _b(dec)), (_CX, ym), (_RX, ym), (_RX, _t(nxt + "R"))], "label": lab_r},
        {"pts": [(_LX, _b(nxt + "L")), (_LX, yj), (_CX, yj), (_CX, _t(_MERGE[nxt]))], "label": ""},
        {"pts": [(_RX, _b(nxt + "R")), (_RX, yj), (_CX, yj), (_CX, _t(_MERGE[nxt]))], "label": ""},
    ]


_MERGE = {"F4": "F6", "F8": "F10"}
_edges = [
    {"pts": [(_CX, _b("F1")), (_CX, _t("F2"))], "label": ""},
    {"pts": [(_CX, _b("F2")), (_CX, _t("F3"))], "label": ""},
    *_split("F3", "F4", "yes", "no"),
    {"pts": [(_CX, _b("F6")), (_CX, _t("F7"))], "label": ""},
    *_split("F7", "F8", "yes", "no"),
    {"pts": [(_CX, _b("F10")), (_CX, _t("F11"))], "label": ""},
    {"pts": [(_CX + _DEC / 2, _rowy["F11"]), (_EX - _ESC / 2, _rowy["F11"])], "label": "yes"},
    {"pts": [(_CX, _b("F11")), (_CX, _t("F13"))], "label": "no"},
    {"pts": [(_CX, _b("F13")), (_CX, _t("F14"))], "label": ""},
    {"pts": [(_CX + _DEC / 2, _rowy["F14"]), (_EX - _ESC / 2, _rowy["F14"])], "label": "yes"},
    {"pts": [(_CX, _b("F14")), (_CX, _t("F16"))], "label": "no"},
    # the two escapes rejoin the final block down a shared right-hand gutter
    {"pts": [(_EX + _ESC / 2, _rowy["F11"]), (15.70, _rowy["F11"]), (15.70, _rowy["F16"]),
             (_CX + _WIDE / 2, _rowy["F16"])], "label": ""},
    {"pts": [(_EX, _b("F15")), (_EX, _rowy["F16"]), (_CX + _WIDE / 2, _rowy["F16"])], "label": ""},
    # return path in its own left gutter
    {"pts": [(_CX - _WIDE / 2, _rowy["F16"]), (0.55, _rowy["F16"]), (0.55, _rowy["F1"]),
             (_CX - _WIDE / 2, _rowy["F1"])], "label": "", "dashed": True},
]

FLOWCHART = assert_layout({
    "name": "fig2_flowchart_bw",
    "title": "Figure 2. Per-segment decision procedure of the controller",
    "labels": [{"text": "next segment", "x": 0.30, "y": (_rowy["F1"] + _rowy["F16"]) / 2,
                "align": "left", "size": FS_EDGE, "bold": False, "rotate": 90}],
    "blocks": _wrap_blocks(_blocks),
    "edges": _edges,
})

DIAGRAMS = [ARCHITECTURE, FLOWCHART]


def canvas_height(d):
    """Height this diagram actually needs: its lowest block plus a margin."""
    return round(max(b["cy"] + b["h"] / 2 for b in d["blocks"]) + MARGIN, 2)


def shift_to_top(d):
    """Move the drawing up so its top margin equals MARGIN, then trim below."""
    top = min(b["cy"] - b["h"] / 2 for b in d["blocks"])
    dy = top - MARGIN
    if abs(dy) < 0.005:
        return canvas_height(d)
    for b in d["blocks"]:
        b["cy"] -= dy
    for e in d.get("edges", []):
        for k in ("y0", "y1", "ly"):
            if k in e and e[k] is not None:
                e[k] -= dy
    for l in d.get("labels", []):
        if "y" in l:
            l["y"] -= dy
    return canvas_height(d)


for _d in DIAGRAMS:
    _d["canvas_h"] = shift_to_top(_d)
