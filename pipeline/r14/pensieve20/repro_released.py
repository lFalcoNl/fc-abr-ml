"""Reproduction check: the released Pensieve model (pretrain_linear_reward.ckpt) run through this PyTorch port, in the released
test environment (test/fixed_env.py, transliterated to Python 3 only), with the released test loop (test/rl_no_training.py:
6 rungs, 4 s chunks, 48 chunks, linear QoE, seed 42, sampled actions), on the 142 HSDPA test traces.

  python3 -I repro_released.py EXT_DIR OUT_JSON [--order sorted|listdir|ref]

Compares, per trace, with the reference logs log_sim_rl_<trace> of the original TF model (shipped in godka/Pensieve-PPO
src/baselines): bitrate sequence agreement, reward, and the mean QoE.
"""
import json
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "released_py3")]
import pensieve_torch as PT  # noqa: E402
import tfckpt  # noqa: E402

S_INFO, S_LEN, A_DIM = 6, 8, 6
VIDEO_BIT_RATE = [300, 750, 1200, 1850, 2850, 4300]
BUFFER_NORM_FACTOR, CHUNK_TIL_VIDEO_END_CAP, M_IN_K = 10.0, 48.0, 1000.0
REBUF_PENALTY, SMOOTH_PENALTY, DEFAULT_QUALITY, RANDOM_SEED, RAND_RANGE = 4.3, 1, 1, 42, 1000


def load_traces(folder, names):
    T, B = [], []
    for n in names:
        t, b = [], []
        for line in open(os.path.join(folder, n)):
            p = line.split()
            t.append(float(p[0])); b.append(float(p[1]))
        T.append(t); B.append(b)
    return T, B


def main():
    ext, out = Path(sys.argv[1]), Path(sys.argv[2])
    order = sys.argv[sys.argv.index("--order") + 1] if "--order" in sys.argv else "sorted"
    tdir = ext / "ppo/r/src/test"
    names = sorted(os.listdir(tdir)) if order == "sorted" else os.listdir(tdir)
    T, B = load_traces(tdir, names)
    os.chdir(ext / "ppo/r/src")                                   # fixed_env reads ./video_size_<r>; use envivio sizes via symlink-free path
    import fixed_env as env
    env.VIDEO_SIZE_FILE = str(ext / "ppo/r/src/envivio/video_size_")
    net = PT.Pensieve(A_DIM, S_LEN)
    net.load_tf(tfckpt.read(str(ext / "src/test/models/pretrain_linear_reward.ckpt")))

    np.random.seed(RANDOM_SEED)
    net_env = env.Environment(all_cooked_time=T, all_cooked_bw=B)
    last_bit_rate = bit_rate = DEFAULT_QUALITY
    s_batch = [np.zeros((S_INFO, S_LEN))]
    logs, cur = {}, []
    tname = names[net_env.trace_idx]
    video_count = 0
    while True:
        delay, sleep_time, buffer_size, rebuf, chunk_size, next_sizes, end_of_video, remain = net_env.get_video_chunk(bit_rate)
        reward = VIDEO_BIT_RATE[bit_rate] / M_IN_K - REBUF_PENALTY * rebuf - SMOOTH_PENALTY * np.abs(VIDEO_BIT_RATE[bit_rate] - VIDEO_BIT_RATE[last_bit_rate]) / M_IN_K
        last_bit_rate = bit_rate
        cur.append((VIDEO_BIT_RATE[bit_rate], float(rebuf), float(reward)))
        state = np.roll(np.array(s_batch[-1], copy=True), -1, axis=1)
        state[0, -1] = VIDEO_BIT_RATE[bit_rate] / float(np.max(VIDEO_BIT_RATE))
        state[1, -1] = buffer_size / BUFFER_NORM_FACTOR
        state[2, -1] = float(chunk_size) / float(delay) / M_IN_K
        state[3, -1] = float(delay) / M_IN_K / BUFFER_NORM_FACTOR
        state[4, :A_DIM] = np.array(next_sizes) / M_IN_K / M_IN_K
        state[5, -1] = np.minimum(remain, CHUNK_TIL_VIDEO_END_CAP) / float(CHUNK_TIL_VIDEO_END_CAP)
        prob = net.probs(state)[0]
        bit_rate = int((np.cumsum(prob) > np.random.randint(1, RAND_RANGE) / float(RAND_RANGE)).argmax())
        s_batch.append(state)
        if end_of_video:
            logs[tname] = cur
            cur = []
            last_bit_rate = bit_rate = DEFAULT_QUALITY
            s_batch = [np.zeros((S_INFO, S_LEN))]
            video_count += 1
            if video_count >= len(names):
                break
            tname = names[net_env.trace_idx]

    # compare with the reference logs of the original TF model
    ref_dir = ext / "ppo/r/src/baselines"
    agree = tot = 0
    per = {}
    for n, rows in logs.items():
        ref = [l.split() for l in open(ref_dir / f"log_sim_rl_{n}") if l.strip()]
        rb = [int(float(r[1])) for r in ref]; rr = [float(r[-1]) for r in ref]
        mb = [r[0] for r in rows]; mr = [r[2] for r in rows]
        k = min(len(rb), len(mb))
        agree += sum(1 for a, b in zip(rb[:k], mb[:k]) if a == b); tot += k
        per[n] = {"ours_qoe_mean": float(np.mean(mr[1:])), "ref_qoe_mean": float(np.mean(rr[1:])), "ours_qoe_sum": float(np.sum(mr[1:])),
                  "ref_qoe_sum": float(np.sum(rr[1:])), "n": k, "bitrate_agree": sum(1 for a, b in zip(rb[:k], mb[:k]) if a == b) / k}
    o = np.array([v["ours_qoe_mean"] for v in per.values()]); r = np.array([v["ref_qoe_mean"] for v in per.values()])
    res = {"order": order, "traces": len(per), "chunk_bitrate_agreement": agree / tot,
           "qoe_mean_per_chunk_ours": float(o.mean()), "qoe_mean_per_chunk_ref": float(r.mean()),
           "qoe_sum_ours": float(np.mean([v["ours_qoe_sum"] for v in per.values()])), "qoe_sum_ref": float(np.mean([v["ref_qoe_sum"] for v in per.values()])),
           "per_trace_abs_diff_mean": float(np.abs(o - r).mean()), "per_trace_corr": float(np.corrcoef(o, r)[0, 1]),
           "traces_identical": int(sum(1 for v in per.values() if v["bitrate_agree"] == 1.0)), "per_trace": per}
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "per_trace"}, indent=1))


if __name__ == "__main__":
    main()
