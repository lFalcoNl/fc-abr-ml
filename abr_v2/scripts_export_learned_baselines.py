#!/usr/bin/env python3
"""Export the trained Pensieve and Comyco checkpoints to ONNX for the real player.

Why this exists. The browser already carried a file called pensievePolicy.js, but it
is a weights-free re-implementation of the published DECISION RULE, not the network
the trace-level evaluation reports. Running that and labelling it Pensieve would put
a different controller in the table under the same name, so the browser campaign ran
without either learned baseline and the comparison stopped one short of the roster.

Both learned baselines share one architecture: cli._roster loads pensieve.pt and
comyco.pt through the same load_pensieve into the same PensievePolicy, and they
differ only in how they were trained. One exporter and one browser policy therefore
serve both.

The export is gated on numeric parity against the eager model over random inputs,
and the emitted contract carries every scale the observation builder uses so the
player cannot drift from PensieveObs.

Run: PYTHONPATH=src ../.venv-ml/bin/python scripts_export_learned_baselines.py artifacts/v6
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import torch

from abr.config import Config
from abr.policy import pensieve as pz
from abr.training.pensieve_rl import load_pensieve


class _Wrapped(torch.nn.Module):
    """Actor logits only: the critic is a training artefact the player never reads."""

    def __init__(self, net: pz.PensieveNet) -> None:
        super().__init__()
        self.net = net

    def forward(self, tp, dl, sizes, scalars):  # noqa: ANN001, D102
        logits, _ = self.net(tp, dl, sizes, scalars)
        return logits


def export_one(ckpt: Path, out_onnx: Path, n_rungs: int) -> dict:
    """Export one checkpoint and return its parity record."""
    net, meta = load_pensieve(str(ckpt))
    wrapped = _Wrapped(net).eval()
    tp = torch.rand(1, pz.K_HIST)
    dl = torch.rand(1, pz.K_HIST)
    sizes = torch.rand(1, n_rungs)
    scalars = torch.rand(1, 3)
    torch.onnx.export(
        wrapped, (tp, dl, sizes, scalars), str(out_onnx),
        input_names=["tp", "dl", "sizes", "scalars"], output_names=["actor_logits"],
        dynamic_axes={k: {0: "batch"} for k in ("tp", "dl", "sizes", "scalars", "actor_logits")},
        opset_version=17,
    )
    import onnxruntime as ort

    sess = ort.InferenceSession(str(out_onnx), providers=["CPUExecutionProvider"])
    worst = 0.0
    disagreements = 0
    rng = np.random.default_rng(0)
    for _ in range(64):
        a = torch.tensor(rng.random((1, pz.K_HIST)), dtype=torch.float32)
        b = torch.tensor(rng.random((1, pz.K_HIST)), dtype=torch.float32)
        c = torch.tensor(rng.random((1, n_rungs)), dtype=torch.float32)
        d = torch.tensor(rng.random((1, 3)), dtype=torch.float32)
        with torch.no_grad():
            want = wrapped(a, b, c, d).numpy()
        got = sess.run(["actor_logits"], {"tp": a.numpy(), "dl": b.numpy(),
                                          "sizes": c.numpy(), "scalars": d.numpy()})[0]
        worst = max(worst, float(np.abs(want - got).max()))
        # the player acts on the ARGMAX, so disagreement there is what would change a decision
        disagreements += int(want.argmax() != got.argmax())
    return {"checkpoint": ckpt.name, "onnx": out_onnx.name, "max_abs_logit_diff": worst,
            "argmax_disagreements_of_64": disagreements, "meta": meta}


def main() -> None:
    art = Path(sys.argv[1] if len(sys.argv) > 1 else "artifacts/v6")
    cfg = Config()
    dst = Path("../frontend/public/models")
    dst.mkdir(parents=True, exist_ok=True)
    n_rungs = cfg.ladder.n_rungs

    records = []
    # Optional "slug=checkpoint" arguments export named, versioned graphs (e.g.
    # pensieve_v12=artifacts/v12_baselines/pensieve.pt); without them, the two fixed names.
    named = [a.split("=", 1) for a in sys.argv[2:] if "=" in a]
    pairs = [(Path(c), s) for s, c in named] or [(art / "pensieve.pt", "pensieve"), (art / "comyco.pt", "comyco")]
    art.mkdir(parents=True, exist_ok=True)
    for ckpt, slug in pairs:
        ckpt_name = ckpt.name
        if not ckpt.exists():
            print(f"  skip {ckpt_name}: absent")
            continue
        rec = export_one(ckpt, art / f"{slug}.onnx", n_rungs)
        records.append(rec)
        print(f"  {slug}: max |logit diff| {rec['max_abs_logit_diff']:.2e}, "
              f"argmax disagreements {rec['argmax_disagreements_of_64']}/64")
        if rec["argmax_disagreements_of_64"] != 0:
            raise SystemExit(f"BLOCKER: {slug} ONNX disagrees with the eager model on a decision")

    # one contract for both: the architecture and every scale PensieveObs applies, so the
    # player's observation builder is pinned to the Python one rather than re-derived
    contract = {
        "schema_version": 1,
        "arch": "PensieveNet actor (conv1d x3 + fc scalars), actor logits only",
        "k_hist": pz.K_HIST,
        "scales": {"tp_kbps": pz._TP_SCALE, "download_s": pz._DL_SCALE,
                   "size_kbit": pz._SIZE_SCALE, "buffer_s": pz._BUF_SCALE,
                   "nominal_chunks": pz._NOMINAL_CHUNKS},
        "ladder": {"bitrates_kbps": list(cfg.ladder.bitrates_kbps),
                   "segment_duration_s": cfg.ladder.segment_duration_s},
        # Pensieve was trained on NOMINAL chunk sizes (bitrate * duration), not the real
        # VBR manifest the certificate uses, so the player must mirror that or it would be
        # feeding the network inputs it never saw.
        "sizes_are_nominal": True,
        "inputs": ["tp", "dl", "sizes", "scalars"],
        "outputs": ["actor_logits"],
        "parity": records,
    }
    (art / "learned_baselines_contract.json").write_text(json.dumps(contract, indent=2))
    for rec in records:
        slug = rec["onnx"].replace(".onnx", "")
        (dst / f"{slug}_trained.onnx").write_bytes((art / rec["onnx"]).read_bytes())
    (dst / "learned_baselines_contract.json").write_text(json.dumps(contract, indent=2))
    print(f"[export] {len(records)} learned baseline(s) deployed to {dst}")


if __name__ == "__main__":
    main()
