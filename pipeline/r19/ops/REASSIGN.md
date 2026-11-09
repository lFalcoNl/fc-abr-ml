# R19 slice reassignment (slices whose own worker session never started: 48–59; plus 5 if its worker stays silent)
A worker that reported `R19-N done` is given ONE missing slice S. It runs, as ONE Bash call (run_in_background true, timeout 7200000), repeated in ≤ 2 h pieces until R19_RUN_DONE:
cd /home/user/fc-abr-ml && git merge-base --is-ancestor 988e062347236d34910d6d20672cc2357738de52 HEAD && R19_BR=r19R R19_DRAW19_JSON_SHA256=cd9a1ff22d9e8751647e704cfe90842cd44d8ef6e47485038c9d08dd783a768e R19_DRAW19_NPZ_SHA256=9d1c1df2d7c629ab33a345c85bc3bfa184ace8e836983dcf1b29b2d890190305 RD14_MEDIA=/home/user/r14media sh pipeline/realdash14/r19_run.sh S 60 > /tmp/r19runR_S.out 2>&1; grep -h "R19_" /tmp/r19runR_S.out | tail -5
Rows go to claude/r19R-S. Same kit, same draw, same slice rule (list id % 60 == S); only the worker session differs. Assignment log below (appended by the coordinator).
- 48 → worker 8 (session_01HMsBgY2QKM5Ey5PVLbdBYo), 05:03 UTC+2
- 49 → worker 9 (session_01HMsBgXWWEPEbjFFkAwM2dU), 05:03
- 50 → worker 27 (session_01HMsBgWqde54y8kuHkSLZfJ), 05:03
- 51 → worker 7 (session_01HMsBgZGY9gTvTmsBdjNWDX), 05:04
- 52 → worker 20 (session_01HMsBgVbQ7P7U7iveJ2Sc3G), 05:04
- 53 → worker 44 (session_01HMsBgZtuvAV2BCmSvhEAAJ), 05:04
- 54 → worker 30 (session_01HMsBgVSNPdbrTPg8EHyDTr), 05:04
- 55 → worker 47 (session_01HMsBgVx7YFrq4jd3Y8VSha), 05:04
- 56 → worker 23 (session_01HMsBgWGUr7DGnMZB2DTqZ7), 05:06
- 57 → worker 11 (session_01HMsBgZUg9xp31bLrzLGytG), 05:06
- 58 → worker 28 (session_01HMsBgYHQhtWGuhpFmMRWCx), 05:06
- 59 → worker 46 (session_01HMsBgXPypeGVZLBK641Bfy), 05:06
- 5: own worker held its run for a human go-ahead and was archived unstarted (no claude/r19-5 rows); slice 5 → next worker that reports done
- 58: worker 28 declined (nothing run); 58 → worker 45 (session_01HMsBgVNBd5kW8yYKykiLou), 05:07
- 5 → worker 13 (session_01HMsBgZErTRCBH35Dbaqif7), 05:07
- spares done: 32, 37

## Replays (r19H, WORKER_SETUP §D), 2026-11-09 14:45 UTC+2
w2: 0–3 · w14: 4–7 · w17: 8–11 · w21: 12–15 · w24: 16–19 · w25: 20–23 · w31: 24–27 · w32: 28–31 · w34: 32–35 · w37: 36–39 · w38: 40–43 · w39: 44–47 · w40: 48–51 · w7: 52–55 · w9: 56–59
