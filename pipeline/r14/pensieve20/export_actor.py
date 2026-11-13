"""Export the actor of a trained checkpoint (nn_model_ep_<N>.pt) to pensieve20/pensieve_r19_actor.npz + meta, and check that the
numpy forward of pensieve20.py equals the torch forward on 2000 random states.
  python3 -I export_actor.py CKPT.pt OUTDIR"""
import hashlib, io, json, sys
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "pensieve20")]
import pensieve_torch as PT
import train_r19 as T

ck, out = Path(sys.argv[1]), Path(sys.argv[2])
sd = torch.load(ck, weights_only=True)
act = {k: v.numpy().astype(np.float32) for k, v in sd.items() if k.startswith("actor/")}
buf = io.BytesIO(); np.savez(buf, **act); raw = buf.getvalue()
(out / "pensieve_r19_actor.npz").write_bytes(raw)
meta = {"source_checkpoint": ck.name, "actor_npz_sha256": hashlib.sha256(raw).hexdigest(), "video_bit_rate_kbps": T.VIDEO_BIT_RATE,
        "rebuf_penalty": T.REBUF_PENALTY, "chunk_til_video_end_cap": T.CHUNK_TIL_VIDEO_END_CAP, "total_video_chunks": T.TOTAL_VIDEO_CHUNK,
        "default_quality": T.DEFAULT_QUALITY, "sizes_kbit_first": [r[0] for r in T.SIZES_KBIT], "s_info": 6, "s_len": 8, "a_dim": T.A_DIM,
        "released_code": "hongzimao/pensieve@1120bb173958dc9bc9f2ebff1a8fe688b6f4e93c", "trainer": "r20_work/pensieve/code/train_r19.py"}
(out / "pensieve_r19_meta.json").write_text(json.dumps(meta, indent=1))
import pensieve20 as P
pol = P.PensievePolicy(T.LAD["real_sizes_kbit"], 50, weights=out / "pensieve_r19_actor.npz")
net = PT.Pensieve(8, 8); net.load_state_dict({**sd})
rng = np.random.RandomState(0)
S = rng.rand(2000, 6, 8) * rng.choice([0.1, 1, 3], size=(2000, 1, 1))
pt = net.probs(S); pn = np.stack([pol.probs(s) for s in S])
print("max |numpy - torch| prob:", float(np.abs(pt - pn).max()), "argmax agree:", float((pt.argmax(1) == pn.argmax(1)).mean()))
