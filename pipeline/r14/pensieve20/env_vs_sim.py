"""Diagnostic: the same Pensieve checkpoint in the training environment (no noise, start at t=0, as validation) on R19 windows,
next to the sim15 rows of the same windows.  python env_vs_sim.py CKPT.pt ROWS.jsonl"""
import json, sys
from pathlib import Path
TREE = Path("/home/user/r20_work/cand20/tree"); W3 = TREE / "pipeline/r14/w3"
sys.path[:0] = [str(TREE / "pipeline/r14/fcabr"), str(W3 / "cand15"), "/home/user/r20_work/pensieve/code"]
import numpy as np, torch
import run15, screen
rows = [json.loads(l) for l in open(sys.argv[2])]
screen.set_list("lat_all"); run15.init(); load = screen.loader()
wins = {w["i"]: w for w in json.loads(Path(screen.LIST).read_text())["windows"]}
import train_r19 as T, pensieve_torch as PT
caps, rtts = [], []
for r in rows:
    w = wins[r["i"]]; tr = load(w["set"], w["pos"])
    caps.append([s.bandwidth_kbps for s in tr.samples]); rtts.append([s.rtt_ms for s in tr.samples])
net = PT.Pensieve(8, 8); net.load_state_dict(torch.load(sys.argv[1], weights_only=True))
# per-window stall in the env
rng = np.random.RandomState(42)
envs = [T.Env([c], [r], np.random.RandomState(0), noise=False, random_start=False, fixed_order=True, fastswitch="--fs" in sys.argv) for c, r in zip(caps, rtts)]
m = len(envs); q = [T.DEFAULT_QUALITY] * m; S = np.zeros((m, 6, 8)); reb = np.zeros(m); nst = np.zeros(m); sw = np.zeros(m); last = list(q); kb = np.zeros(m)
for k in range(T.TOTAL_VIDEO_CHUNK):
    for j, e in enumerate(envs):
        d, b, rb, cb, nx, end, rem = e.get_video_chunk(q[j])
        reb[j] += rb; nst[j] += rb > 1e-6; sw[j] += q[j] != last[j]; last[j] = q[j]; kb[j] += T.VIDEO_BIT_RATE[q[j]]
        S[j] = T.next_state(S[j], q[j], d, b, cb, nx, rem)
    P = net.probs(S)
    for j in range(m):
        q[j] = PT.sample_action(P[j], rng)
sim_st = np.array([r["m"]["stall_duration_s"] for r in rows]); sim_n = np.array([r["m"]["stall_count"] for r in rows])
print(json.dumps({"windows": m, "env_stall_s": reb.mean(), "env_stalls": nst.mean(), "env_switches": sw.mean(), "env_kbps": (kb / 50).mean(),
                  "sim_stall_s": sim_st.mean(), "sim_stalls": sim_n.mean(), "sim_switches": np.mean([r["m"]["switch_count"] for r in rows]),
                  "sim_kbps": np.mean([r["m"]["delivered_bitrate_kbps"] for r in rows]), "corr_stall": float(np.corrcoef(reb, sim_st)[0, 1])}))
