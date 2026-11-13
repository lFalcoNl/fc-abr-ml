"""Retrain Pensieve on the R19 ladder with the released training procedure (sim/multi_agent.py + sim/a3c.py + sim/env.py of
hongzimao/pensieve @1120bb17), re-implemented in PyTorch (pensieve_torch.py; reproduction check in repro_released.py).

Kept at released defaults: S_LEN 8, network (128-unit branches, 128 dense, softmax), A3C with 16 agents, synchronous central
update (16 gradients computed at the same parameters, applied one after the other), GAMMA 0.99, actor lr 1e-4, critic lr 1e-3,
TF1 RMSProp, TRAIN_SEQ_LEN 100, first transition of every batch dropped, terminal R = 0, sampled actions with the RAND_RANGE
1000 rule, linear reward bitrate - REBUF_PENALTY * rebuffer - |d bitrate| (Mbps), REBUF_PENALTY = top bitrate in Mbps,
BUFFER_NORM_FACTOR 10, random trace + random start point per video, multiplicative delay noise U(0.9, 1.1),
entropy weight decayed linearly from 1 to 0.1 over 100,000 iterations (paper Sec. 4.2 / sim/README.md; the code's constant 0.5 is the
value it ships with, see PENSIEVE_PORT.md).

Changed because the setting forces it (R19 ladder / player):
  A_DIM 8 rungs, VIDEO_BIT_RATE = nominal ladder [145 ... 6000] kbps, REBUF_PENALTY 6.0, chunk sizes = media table (first 50 of 76
  segments), chunk length 2 s, video length 50 chunks (TOTAL_VIDEO_CHUNCK and CHUNK_TIL_VIDEO_END_CAP 50), first chunk at rung 2
  (DEFAULT_QUALITY 2: the harness's fixed start rung), playback starts at 2 s buffered, buffer limit = dash.js target used by the player
  (wait before a request until buffer <= 12 s, 30 s while the last rung is the top one) instead of 60 s + 500 ms sleeps,
  network = the trace simulator's download model (sim15 / abr.eval.simulator._download: per-second capacity of the window,
  RTT of the window at the request, looping the 240 s window) instead of mahimahi + 80 ms + 0.95 payload, and sim15's 0.36 s
  dead time before a request whose rung differs from the last one (all arms).  Not modelled in training (the released env has
  neither): dash.js abandonment and fastSwitch replacement; the evaluation simulator applies both, as to every svc arm.

  python3 -I train_r19.py OUTDIR [--epochs 100000] [--val-every 500] [--save-every 5000] [--fastswitch]

--fastswitch (the R20 'pensieve' arm, decided 2026-11-13 ~00:10 UTC, see PENSIEVE_PORT.md): the environment also models sim15's dash.js
fastSwitch replacement, which the R19 player applies to every svc arm (the browser's dash.js 4.7.4 does it by default).
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pensieve_torch as PT  # noqa: E402

torch.set_num_threads(1)

LAD = json.loads((HERE / "ladder_r19.json").read_text())
S_INFO, S_LEN = 6, 8
A_DIM = 8
VIDEO_BIT_RATE = [145, 365, 730, 1100, 2000, 3000, 4500, 6000]          # nominal ladder (media table ladder_kbps), as Pensieve's
REBUF_PENALTY = VIDEO_BIT_RATE[-1] / 1000.0                              # = top bitrate in Mbps (released: 4.3 for 4300 kbps)
SMOOTH_PENALTY = 1
M_IN_K = 1000.0
BUFFER_NORM_FACTOR = 10.0
TOTAL_VIDEO_CHUNK = 50
CHUNK_TIL_VIDEO_END_CAP = 50.0
DEFAULT_QUALITY = 2
NUM_AGENTS = 16
TRAIN_SEQ_LEN = 100
ACTOR_LR, CRITIC_LR = 1e-4, 1e-3
RAND_RANGE = 1000
NOISE_LOW, NOISE_HIGH = 0.9, 1.1
SEG_S = 2.0
STARTUP_S = 2.0
TARGET_S, TOP_TARGET_S = 12.0, 30.0
QC_DELAY_S = 0.36
MAX_DL_S = 600.0
ENT_START, ENT_END, ENT_DECAY_EPOCHS = 1.0, 0.1, 100_000
SIZES_KBIT = [r[:TOTAL_VIDEO_CHUNK] for r in LAD["real_sizes_kbit"]]
SIZES_BYTES = [[k * 125.0 for k in r] for r in SIZES_KBIT]
MAXBR = float(max(VIDEO_BIT_RATE))


def download(cap: list, n: int, t: float, size_kbit: float, rtt_s: float) -> float:
    """abr.eval.simulator._download with tick 1 s and REAL_TIME_PLAYBACK wrap: wall time to move size_kbit from t."""
    rem = size_kbit
    t0 = t
    t += rtt_s
    while rem > 1e-9:
        it = int(t)
        bw = cap[it % n]
        if bw <= 1e-9:
            t += 1.0
            if t - t0 > MAX_DL_S:
                return t - t0
            continue
        avail = max(1e-6, (it + 1) - t)
        d = bw * avail
        if d >= rem:
            t += rem / bw
            rem = 0.0
        else:
            rem -= d
            t = float(it + 1)
        if t - t0 > MAX_DL_S:
            return t - t0
    return t - t0


class Env:
    """One streaming session at a time on R19-setting physics (see module docstring); API of released env.get_video_chunk."""

    def __init__(self, caps, rtts, rng: np.random.RandomState, noise: bool = True, random_start: bool = True, fixed_order: bool = False,
                 fastswitch: bool = False):
        self.caps, self.rtts, self.rng, self.noise, self.random_start, self.fixed_order = caps, rtts, rng, noise, random_start, fixed_order
        self.fastswitch = fastswitch
        self.trace_idx = -1
        self._new_video()

    def _new_video(self):
        self.trace_idx = self.trace_idx + 1 if self.fixed_order else self.rng.randint(len(self.caps))
        self.cap = self.caps[self.trace_idx % len(self.caps)]
        self.rtt = self.rtts[self.trace_idx % len(self.rtts)]
        self.n = len(self.cap)
        self.t = float(self.rng.randint(1, self.n)) if self.random_start else 0.0
        self.buffer = 0.0
        self.playing = False
        self.chunk = 0
        self.last_rung = None
        self.last_dl = [-1] * TOTAL_VIDEO_CHUNK

    def get_video_chunk(self, q: int):
        if self.fastswitch:
            return self._get_chunk_fs(q)
        rebuf = 0.0
        if self.playing:                                                     # wait until the buffer is under the dash.js target
            cap_b = (TOP_TARGET_S if self.last_rung == A_DIM - 1 else TARGET_S) + SEG_S
            if self.buffer + SEG_S > cap_b:
                w = self.buffer + SEG_S - cap_b
                self.t += w
                self.buffer -= w
        else:
            cap_b = (TOP_TARGET_S if self.last_rung == A_DIM - 1 else TARGET_S) + SEG_S
        if self.last_rung is not None and q != self.last_rung:            # sim15 qc_delay_s: dead time of a quality change
            self.t += QC_DELAY_S
            if self.playing:
                rebuf += max(0.0, QC_DELAY_S - self.buffer)
                self.buffer = max(0.0, self.buffer - QC_DELAY_S)
        size_kbit = SIZES_KBIT[q][self.chunk]
        rtt_s = self.rtt[int(self.t) % self.n] / 1000.0
        dl = download(self.cap, self.n, self.t, size_kbit, rtt_s)
        if self.noise:
            dl *= self.rng.uniform(NOISE_LOW, NOISE_HIGH)                     # released env: multiplicative noise on the delay
        self.t += dl
        if not self.playing:
            self.buffer = min(cap_b, self.buffer + SEG_S)
            if self.buffer >= STARTUP_S:
                self.playing = True
        else:
            rebuf += max(0.0, dl - self.buffer)
            self.buffer = min(cap_b, max(0.0, self.buffer - dl) + SEG_S)
        self.last_rung = q
        self.chunk += 1
        remain = TOTAL_VIDEO_CHUNK - self.chunk
        buffer_out = self.buffer
        chunk_bytes = SIZES_BYTES[q][self.chunk - 1]
        end = self.chunk >= TOTAL_VIDEO_CHUNK
        if end:
            self._new_video()
        nxt = [SIZES_BYTES[r][self.chunk] for r in range(A_DIM)]
        return dl * 1000.0, buffer_out, rebuf, chunk_bytes, nxt, end, remain


    def _get_chunk_fs(self, q: int):
        """As get_video_chunk, plus sim15's dash.js fastSwitch REPLACEMENT for a svc arm (sim15._simulate15, Opts.replace=True): on an
        up-switch (q above the last executed rung) while playing, with >= 3 s buffered, the buffered segments from the one covering
        playback + 3 s on are re-requested at q (real transfers that drain the buffer, no new media) before the new segment; the arm's
        cached rung runs through the replacement and the arm sees only the new segment's download; a stall during replacement is
        charged to the next new segment.  Every request passes the same idle wait and 0.36 s quality-change dead time as a new one."""
        rebuf = 0.0
        ptr = self.chunk
        while True:
            cap_b = (TOP_TARGET_S if self.last_rung == A_DIM - 1 else TARGET_S) + SEG_S
            if self.playing and self.buffer + SEG_S > cap_b:
                w = self.buffer + SEG_S - cap_b
                self.t += w
                self.buffer -= w
            idx = ptr
            if self.last_rung is not None and q > self.last_rung and self.playing:
                pos = SEG_S * self.chunk - self.buffer
                cov = int((pos + 1.5 * SEG_S) // SEG_S)
                if 0 <= cov <= self.chunk - 1 and self.last_dl[cov] < q and self.buffer >= 1.5 * SEG_S:
                    idx = cov
            if self.last_rung is not None and q != self.last_rung:
                self.t += QC_DELAY_S
                if self.playing:
                    rebuf += max(0.0, QC_DELAY_S - self.buffer)
                    self.buffer = max(0.0, self.buffer - QC_DELAY_S)
            if idx >= self.chunk:
                break
            rtt_s = self.rtt[int(self.t) % self.n] / 1000.0
            dl = download(self.cap, self.n, self.t, SIZES_KBIT[q][idx], rtt_s)
            if self.noise:
                dl *= self.rng.uniform(NOISE_LOW, NOISE_HIGH)
            self.t += dl
            rebuf += max(0.0, dl - self.buffer)
            self.buffer = max(0.0, self.buffer - dl)
            self.last_dl[idx] = q
            self.last_rung = q
            ptr = idx + 1
        size_kbit = SIZES_KBIT[q][self.chunk]
        rtt_s = self.rtt[int(self.t) % self.n] / 1000.0
        dl = download(self.cap, self.n, self.t, size_kbit, rtt_s)
        if self.noise:
            dl *= self.rng.uniform(NOISE_LOW, NOISE_HIGH)
        self.t += dl
        if not self.playing:
            self.buffer = min(cap_b, self.buffer + SEG_S)
            if self.buffer >= STARTUP_S:
                self.playing = True
        else:
            rebuf += max(0.0, dl - self.buffer)
            self.buffer = min(cap_b, max(0.0, self.buffer - dl) + SEG_S)
        self.last_dl[self.chunk] = q
        self.last_rung = q
        self.chunk += 1
        remain = TOTAL_VIDEO_CHUNK - self.chunk
        buffer_out = self.buffer
        chunk_bytes = SIZES_BYTES[q][self.chunk - 1]
        end = self.chunk >= TOTAL_VIDEO_CHUNK
        if end:
            self._new_video()
        nxt = [SIZES_BYTES[r][self.chunk] for r in range(A_DIM)]
        return dl * 1000.0, buffer_out, rebuf, chunk_bytes, nxt, end, remain


def reward_of(q: int, last: int, rebuf: float) -> float:
    return VIDEO_BIT_RATE[q] / M_IN_K - REBUF_PENALTY * rebuf - SMOOTH_PENALTY * abs(VIDEO_BIT_RATE[q] - VIDEO_BIT_RATE[last]) / M_IN_K


def next_state(prev: np.ndarray, q: int, delay_ms: float, buffer_s: float, chunk_bytes: float, nxt, remain: int) -> np.ndarray:
    s = np.roll(prev, -1, axis=1)
    s[0, -1] = VIDEO_BIT_RATE[q] / MAXBR
    s[1, -1] = buffer_s / BUFFER_NORM_FACTOR
    s[2, -1] = float(chunk_bytes) / float(delay_ms) / M_IN_K
    s[3, -1] = float(delay_ms) / M_IN_K / BUFFER_NORM_FACTOR
    s[4, :A_DIM] = np.array(nxt) / M_IN_K / M_IN_K
    s[5, -1] = min(remain, CHUNK_TIL_VIDEO_END_CAP) / CHUNK_TIL_VIDEO_END_CAP
    return s


def load_windows():
    z = np.load(Path(os.environ.get("SEL_NPZ", "/home/user/r20_work/cand20/tree/pipeline/r14/w3/cand15/lists/sel_windows.npz")))
    sets = z["set"].astype(str)
    tr = np.where(sets == "train6")[0]
    va = np.where(sets != "train6")[0]
    f = lambda ix: ([list(map(float, z["cap"][i])) for i in ix], [list(map(float, z["rtt"][i])) for i in ix])
    return f(tr), f(va), {"train": [str(z["names"][i]) for i in tr], "val": [str(z["names"][i]) for i in va]}


def validate(net: PT.Pensieve, caps, rtts, fastswitch: bool = False) -> dict:
    """released rl_test.py: every validation trace once from its start, no noise, sampled actions (seed 42), reward sum of chunks 1.."""
    rng = np.random.RandomState(42)
    envs = [Env([c], [r], np.random.RandomState(0), noise=False, random_start=False, fixed_order=True, fastswitch=fastswitch) for c, r in zip(caps, rtts)]
    m = len(envs)
    q = [DEFAULT_QUALITY] * m
    last = [DEFAULT_QUALITY] * m
    S = np.zeros((m, S_INFO, S_LEN))
    R = np.zeros((m, TOTAL_VIDEO_CHUNK))
    reb = np.zeros(m)
    for k in range(TOTAL_VIDEO_CHUNK):
        for j, e in enumerate(envs):
            d, b, rb, cb, nx, end, rem = e.get_video_chunk(q[j])
            R[j, k] = reward_of(q[j], last[j], rb)
            reb[j] += rb if k > 0 else 0.0
            last[j] = q[j]
            S[j] = next_state(S[j], q[j], d, b, cb, nx, rem)
        P = net.probs(S)
        for j in range(m):
            q[j] = PT.sample_action(P[j], rng, RAND_RANGE)
    tot = R[:, 1:].sum(1)
    return {"mean": float(tot.mean()), "p5": float(np.percentile(tot, 5)), "median": float(np.median(tot)), "per_chunk": float(R[:, 1:].mean()),
            "rebuf_s": float(reb.mean())}


def loss_fns():
    from torch.func import functional_call, grad, vmap  # noqa: F401

    def actor_loss(p, s, a, td, beta):
        pi = PT.forward(p, "actor", s, A_DIM, True)
        sel = (pi * a).sum(1, keepdim=True)
        return (torch.log(sel) * (-td)).sum() + beta * (pi * torch.log(pi + PT.ENTROPY_EPS)).sum()

    def critic_loss(p, s, R):
        v = PT.forward(p, "critic", s, A_DIM, False)
        return ((R - v) ** 2).mean()
    return vmap(grad(actor_loss), in_dims=(None, 0, 0, 0, None)), vmap(grad(critic_loss), in_dims=(None, 0, 0))


def main():
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    arg = lambda k, d: type(d)(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
    EPOCHS, VAL_EVERY, SAVE_EVERY = arg("--epochs", 100_000), arg("--val-every", 500), arg("--save-every", 5000)
    FS = "--fastswitch" in sys.argv
    (trc, trr), (vac, var), names = load_windows()
    (out / "traces.json").write_text(json.dumps({"n_train": len(trc), "n_val": len(vac), **names}))
    net = PT.Pensieve(A_DIM, S_LEN, seed=42)
    akeys, ckeys = list(net.actor), list(net.critic)
    aopt = TFRMSProp_for(net.actor, akeys, ACTOR_LR)
    copt = TFRMSProp_for(net.critic, ckeys, CRITIC_LR)
    rngs = [np.random.RandomState(i) for i in range(NUM_AGENTS)]            # released: agent i seeds np.random with its id
    envs = [Env(trc, trr, rngs[i], fastswitch=FS) for i in range(NUM_AGENTS)]
    epoch = 0
    ck = out / "last.pt"
    if ck.exists():                                                          # resume
        st = torch.load(ck, weights_only=False)
        net.load_state_dict(st["net"]); aopt.ms = st["ams"]; copt.ms = st["cms"]; epoch = st["epoch"]
        for i, r in enumerate(rngs):
            r.set_state(st["rng"][i])
        for i, e in enumerate(envs):
            e.__dict__.update({k: v for k, v in st["env"][i].items()})
        aopt.params = [net.actor[k] for k in akeys]; copt.params = [net.critic[k] for k in ckeys]
    ga, gc = loss_fns()
    logf = open(out / "log_central.tsv", "a")
    valf = open(out / "log_test.tsv", "a")
    t0 = time.time()
    # per-agent rolling state, as the released agent loop
    last = [DEFAULT_QUALITY] * NUM_AGENTS
    q = [DEFAULT_QUALITY] * NUM_AGENTS
    if epoch == 0:
        valf.write("epoch\tval_mean\tval_p5\tval_median\tval_per_chunk\tval_rebuf_s\twall_s\n")
        logf.write("epoch\tavg_reward\tavg_td\tavg_entropy\tbeta\twall_s\n")
    while epoch < EPOCHS:
        beta = max(ENT_END, ENT_START - (ENT_START - ENT_END) * epoch / ENT_DECAY_EPOCHS)
        aparams = {k: net.actor[k] for k in akeys}
        cparams = {k: net.critic[k] for k in ckeys}
        S = [[np.zeros((S_INFO, S_LEN))] for _ in range(NUM_AGENTS)]
        A = [[q[i]] for i in range(NUM_AGENTS)]
        Rw = [[] for _ in range(NUM_AGENTS)]
        ent = [[] for _ in range(NUM_AGENTS)]
        cur = np.zeros((NUM_AGENTS, S_INFO, S_LEN))
        done = [False] * NUM_AGENTS
        while not all(done):                                                 # one video per agent (50 chunks < TRAIN_SEQ_LEN)
            for i, e in enumerate(envs):
                if done[i]:
                    continue
                d, b, rb, cb, nx, end, rem = e.get_video_chunk(q[i])
                Rw[i].append(reward_of(q[i], last[i], rb))
                last[i] = q[i]
                cur[i] = next_state(S[i][-1], q[i], d, b, cb, nx, rem)
                done[i] = end or len(Rw[i]) >= TRAIN_SEQ_LEN
                e._end = end
            P = net.probs(cur)
            for i in range(NUM_AGENTS):
                if len(S[i]) > len(Rw[i]):
                    continue                                                 # agent already reported this epoch
                q[i] = PT.sample_action(P[i], rngs[i], RAND_RANGE)
                p = P[i]
                ent[i].append(float(-(p[(p > 0) & (p < 1)] * np.log(p[(p > 0) & (p < 1)])).sum()))
                if done[i] and envs[i]._end:
                    last[i] = q[i] = DEFAULT_QUALITY                         # released: default action at the start of the next video
                    S[i].append(None)                                        # marker: batch closed (state appended after report is the zero state)
                elif done[i]:
                    S[i].append(None)
                else:
                    S[i].append(cur[i].copy())
                    A[i].append(q[i])
        # assemble batches: s_batch[1:], a_batch[1:], r_batch[1:]
        sb = np.stack([np.stack(S[i][1:len(Rw[i])]) for i in range(NUM_AGENTS)])          # [16, L, 6, 8]
        ab = np.stack([np.eye(A_DIM)[A[i][1:len(Rw[i])]] for i in range(NUM_AGENTS)])
        rb_ = np.stack([np.array(Rw[i][1:]) for i in range(NUM_AGENTS)])
        term = [envs[i]._end for i in range(NUM_AGENTS)]
        st = torch.from_numpy(sb.astype(np.float32))
        Bn, L = st.shape[0], st.shape[1]
        with torch.no_grad():
            v = PT.forward(cparams, "critic", st.reshape(-1, S_INFO, S_LEN), A_DIM, False).reshape(Bn, L).numpy().astype(np.float64)
        Rb = np.zeros((Bn, L))
        for i in range(Bn):
            Rb[i, -1] = 0.0 if term[i] else v[i, -1]
            for t in range(L - 2, -1, -1):
                Rb[i, t] = rb_[i, t] + PT.GAMMA * Rb[i, t + 1]
        td = Rb - v
        g_a = ga(aparams, st, torch.from_numpy(ab.astype(np.float32)), torch.from_numpy(td.astype(np.float32))[..., None], beta)
        g_c = gc(cparams, st, torch.from_numpy(Rb.astype(np.float32))[..., None])
        for i in range(Bn):                                                  # released: apply the 16 gradients one after the other
            aopt.apply([g_a[k][i] for k in akeys])
            copt.apply([g_c[k][i] for k in ckeys])
        epoch += 1
        if epoch % 10 == 0:
            logf.write(f"{epoch}\t{rb_.sum() / Bn + 0.0:.4f}\t{td.sum() / td.size:.5f}\t{sum(map(sum, ent)) / sum(map(len, ent)):.4f}\t{beta:.4f}\t{time.time() - t0:.0f}\n")
            logf.flush()
        if epoch % VAL_EVERY == 0:
            vr = validate(net, vac, var, FS)
            valf.write(f"{epoch}\t{vr['mean']:.4f}\t{vr['p5']:.4f}\t{vr['median']:.4f}\t{vr['per_chunk']:.5f}\t{vr['rebuf_s']:.4f}\t{time.time() - t0:.0f}\n")
            valf.flush()
        if epoch % SAVE_EVERY == 0 or epoch == EPOCHS:
            stt = {"net": net.state_dict(), "ams": aopt.ms, "cms": copt.ms, "epoch": epoch, "rng": [r.get_state() for r in rngs],
                   "env": [{k: v for k, v in e.__dict__.items() if k in ("trace_idx", "cap", "rtt", "n", "t", "buffer", "playing", "chunk", "last_rung", "last_dl")} for e in envs]}
            torch.save(stt, out / "last.tmp"); os.replace(out / "last.tmp", ck)
            torch.save(net.state_dict(), out / f"nn_model_ep_{epoch}.pt")
    print("TRAIN_DONE", epoch, time.time() - t0, flush=True)


def TFRMSProp_for(d, keys, lr):
    for k in keys:
        d[k].requires_grad_(False)
    return PT.TFRMSProp([d[k] for k in keys], lr)


if __name__ == "__main__":
    main()
