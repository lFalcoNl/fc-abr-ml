"""Offline (clairvoyant) planner = upper-bound probe.  Knows the whole capacity trace.
Model (simplifications, stated in the report):
  * link = the simulator's: a request started at t costs rtt(t) + time to move its bytes at the per-second trace capacity (trace wraps after 240 s);
  * 50 segments of 2 s, real segment sizes / VMAF per (rung, segment); sequential requests, no abandonment, no fastSwitch replacement;
  * segment 0 at the fixed start rung, playback starts when it has arrived (startup = its download time), stall when the buffer runs dry;
  * dash.js buffer target as in the simulator: a request waits until buffer <= target, target = 12 s (30 s if the previous rung is the top rung) [capmode 'dash'] or 30 s always ['free30'];
  * a rung change costs 0.36 s of dead time before the request (simulator setting qc_delay_s of the R19 run);
  * DP: backward induction over (segment, wall time 0.5 s grid, buffer 0.5 s grid, previous rung), nearest-grid rounding; the returned plan is then
    rolled forward EXACTLY (continuous time), so every reported number is achieved by a feasible plan in this model (a lower bound of the model optimum).
"""
import numpy as np
SEG = 2.0; K = 50; DT = 0.5; NT = 340; DB = 0.5; NB = 65; QC = 0.36   # QC: dead time of a rung change (simulator R19 setting qc_delay_s)
LAD = np.array([145, 365, 730, 1100, 2000, 3000, 4500, 6000.0])

class Link:
    def __init__(self, cap, rtt):
        self.cap = np.maximum(np.tile(np.asarray(cap, float), 3), 1e-3); self.rtt = np.tile(np.asarray(rtt, float), 3) / 1000.0
        self.cum = np.concatenate([[0.0], np.cumsum(self.cap)]); self.tt = np.arange(len(self.cum), dtype=float)
    def dl(self, t, kbit):          # vectorised in t: duration of a request of kbit started at t
        t = np.asarray(t, float); r = self.rtt[np.minimum(t.astype(int), len(self.rtt) - 1)]
        f0 = np.interp(t + r, self.tt, self.cum)
        return np.interp(f0 + kbit, self.cum, self.tt) - t

def target(prev, mode):
    return 30.0 if (mode == 'free30' or prev == 7) else 12.0

def rollout(link, sizes_kbit, plan_fn, mode='dash', first_rung=2):
    """exact forward roll; plan_fn(k, t, b, prev) -> rung. returns dict"""
    t = 0.0; b = 0.0; prev = first_rung; rungs = []; stall = 0.0; nst = 0; done = []
    for k in range(K):
        if k == 0:
            a = first_rung; d = float(link.dl(t, sizes_kbit[a, 0])); startup = d; t += d; b = SEG
        else:
            w = max(0.0, b - target(prev, mode)); t += w; b -= w
            a = plan_fn(k, t, b, prev)
            if a != prev:
                if QC > b + 1e-9: stall += QC - b; nst += 1
                t += QC; b = max(b - QC, 0.0)
            d = float(link.dl(t, sizes_kbit[a, k]))
            if d > b + 1e-9: stall += d - b; nst += 1
            b = max(b - d, 0.0) + SEG; t += d
        rungs.append(a); prev = a; done.append(t)
    return dict(rungs=rungs, stall_s=stall, stalls=nst, startup_s=startup, t_end=t, done=done)

def solve(link, sizes_kbit, q, lam, mu, mode='dash', first_rung=2):
    """q: (8, K) per-segment quality; maximise sum q - lam |dq| - mu stall.  returns policy array P[k] (NT, NB, 8prev) for k>=1"""
    tg = np.arange(NT) * DT; bg = np.arange(NB) * DB
    Vn = np.zeros((NT, NB, 8)); P = [None] * K
    for k in range(K - 1, 0, -1):
        R = np.empty((2, 2, NT, NB, 8))                               # [target class, rung changed, t, b, a]
        for c, tgt in enumerate(((12.0, 30.0) if mode == 'dash' else (30.0, 30.0))):
            w = np.maximum(0.0, bg - tgt)                             # (NB)
            for ch in (0, 1):
                dead = QC * ch
                t1 = tg[:, None] + w[None, :] + dead; b0 = np.broadcast_to(bg - w, t1.shape)   # (NT, NB)
                st0 = np.maximum(0.0, dead - b0); b1 = np.maximum(b0 - dead, 0.0)
                for a in range(8):
                    d = link.dl(t1, sizes_kbit[a, k]); st = st0 + np.maximum(0.0, d - b1)
                    b2 = np.minimum(np.maximum(b1 - d, 0.0) + SEG, (NB - 1) * DB); t2 = t1 + d
                    ti = np.minimum(np.rint(t2 / DT).astype(int), NT - 1); bi = np.rint(b2 / DB).astype(int)
                    R[c, ch, :, :, a] = q[a, k] - mu * st + Vn[ti, bi, a]
        V = np.empty((NT, NB, 8)); Pk = np.empty((NT, NB, 8), np.int8)
        for prev in range(8):
            c = 1 if prev == 7 else 0
            X = R[c, 1] - lam * np.abs(q[:, k] - q[prev, k - 1])[None, None, :]
            X[:, :, prev] = R[c, 0][:, :, prev] - lam * abs(q[prev, k] - q[prev, k - 1])
            Pk[:, :, prev] = X.argmax(-1); V[:, :, prev] = X.max(-1)
        P[k] = Pk; Vn = V
    return P

def plan_from(P):
    def f(k, t, b, prev):
        return int(P[k][min(int(round(t / DT)), NT - 1), min(int(round(b / DB)), NB - 1), prev])
    return f

def metrics(res, V, sizes_bytes):
    r = np.array(res['rungs']); k = np.arange(K); br = LAD[r]; vm = V[r, k % V.shape[1]]
    return dict(yin_qoe_bitrate=float((br.sum() - np.abs(np.diff(br)).sum() - 3000 * res['stall_s'] - 3000 * res['startup_s']) / K),
                yin_qoe_vmaf=float((vm.sum() - np.abs(np.diff(vm)).sum() - 100 * res['stall_s'] - 100 * res['startup_s']) / K),
                vmaf_mean=float(vm.mean()), nominal_kbps=float(br.mean()), stall_s=float(res['stall_s']), stalls=int(res['stalls']), startup_s=float(res['startup_s']),
                switches=int((np.diff(r) != 0).sum()), switch_kbps=float(np.abs(np.diff(br)).sum()), bytes=float(sizes_bytes[r, k % sizes_bytes.shape[1]].sum()), t_end=float(res['t_end']),
                vmaf_min=float(vm.min()))
