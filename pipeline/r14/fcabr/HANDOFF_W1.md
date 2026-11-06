# fcabr in the browser decider (W1)

The frozen candidate is a configuration of this package. `fcabr/frozen/<config>.json` pins the code, config, data
and models; `fcabr.frozen.verify(<config>)` returns `[]` only on the frozen tree. Its dependencies are Python 3.13,
numpy, scipy and torch (CPU). It never imports `abr_v2` or anything from W3's tree.

## Session object for `realdash14/decider14.py`

Replace `CandidateSession` for `ml_s<k>` (k = 0..4, the seed) with `fcabr.adapters.DeciderSession`:

```python
import sys; sys.path.insert(0, "<repo>/pipeline/r14/fcabr")
from fcabr.adapters import DeciderSession
from fcabr.config import CONFIGS
from fcabr.controller import Controller
from fcabr.frozen import verify

FROZEN = "<config name>"                       # given in the hand-off message
assert verify(FROZEN) == [], "fcabr tree differs from the frozen manifest"

def make_ml_session(seed: int) -> DeciderSession:     # for policy "ml_s<seed>" in decider14.make_session
    return DeciderSession(Controller.build(seed, CONFIGS / f"{FROZEN}.json"))
```

`DeciderSession` (fcabr/adapters.py) has the surface that `realplayer13/decider.answer` and
`realdash14/decider14.handle` use:
- `record(Download)`, `decide(buffer_s, playing)`, `checking`, `check(sec, got_kbit, ttfb_s, buffer_s)`;
- `rule` (= "ml"), `meta`, `policy` (the Controller; `policy.k` = next segment);
- `abandon`: the rule object, with `abandon.refetch` and `abandon.net.prob(batch)` returning an array, so the
  probability log `p[0]` works.

There is no `ps`. The error print in `handle` reads `ms.ps.segment_index`, so use
`getattr(ms, "ps", None)` there, or `ms.policy.k`.

The configuration's video length must cover the session. The default `srch_abm_rqbins1_never_j2_k76` plans to
segment 76, and `decide` raises a clear `ValueError` past it. A 50-segment config is for the 50-segment simulator
only.

What the wrapper relies on (all as in W1's `MeasuredSession`):
- `/decide` comes once per new segment; replacements are not decision points;
- `last` is the previous download as delivered (rung after any abandonment, bytes, fetch_s incl. the abandoned
  attempt, final_s, ttfb_s);
- `/progress` comes every whole second (`sec` = 1, 2, ...) with `buffer_s` = buffer at the request.

With `abandon.rule = "never"`, `check` always answers False. `checking` stays True above rung 0 while playing, so
the page keeps the ML rule (no dash.js A1).

Parity: `tests/equivalence/browser_parity.py` sends identical call sequences to this session and to W3's
Candidate15 behind W1's `MeasuredSession`. Results are in `tests/equivalence/results/<config>/BROWSER_PARITY.json`.

## R15 N3: fastSwitch per decision

With a configuration that sets `planner.fast_switch_action` (e.g. `srch_abm_rqbins1_never_j2_k76_f100_fs_swk5.15`),
each decision also chooses dash.js fastSwitch for its request. `DeciderSession.fast_switch` is that setting for the
request just decided (always True for segment 0 and for configurations without N3). The wrapper adds it to the
`/decide` reply, e.g. in `realdash14/decider14.py` next to `meta`:

    if body["path"] == "/decide" and hasattr(ms, "fast_switch"):
        reply["fast_switch"] = bool(ms.fast_switch)

and the page sets it before dash.js prepares the quality change (W1: 4.7.4 reads
`streaming.buffer.fastSwitchEnabled` only at StreamProcessor.js:672), inside the ML rule's `getMaxIndex`:

    if ("fast_switch" in reply) player.updateSettings({streaming: {buffer: {fastSwitchEnabled: reply.fast_switch}}});

The simulator reads the same value as `SimPolicy.last_fast_switch` (sim15 `_fast_switch`). A request with fastSwitch
off records no replacement in the controller's rung record.
