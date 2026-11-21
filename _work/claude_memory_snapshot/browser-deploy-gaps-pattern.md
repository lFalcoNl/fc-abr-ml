---
name: browser-deploy-gaps-pattern
description: Recurring failure mode: validation-selected or schema-derived values that never cross to the browser player, so the two substrates run different controllers
metadata:
  type: feedback
---

Four separate times a value chosen or derived on the Python side never reached
the browser player, so the campaign was validating a different controller than the
one the results describe. Treat "does this cross the serve contract?" as a
standing check whenever anything in `PolicyConfig` or `features/schema.py` moves.

The four: `resid_window` was validation-selected but absent from the contract
(player used a hardcoded 50); `step_delta` would have let the player calibrate at
the horizon budget while the simulator used the corrected level;
`featuresGenerated.js` sat at 32 features after the schema went to 34, which
failed only after an 8 GB image build; and `real_sizes_kbit` was missing, so the
player fed the model zeros for two of its 34 inputs while the simulator trained on
real VBR sizes.

**Why:** the generator-correctness test wrote a FRESH module to a temp dir and
compared THAT against Python, so it proved the generator right and said nothing
about the file actually served. It stayed green the whole time.

**How to apply:** test the COMMITTED bytes the player loads, not a regenerated
copy (`test_committed_js_module_is_not_stale`). Put preflight refusals in
`scripts_browser_campaign.sh` BEFORE the docker build. Also: `docker compose up`
reuses a container when the compose config is unchanged, and the validated code
arrives via bind mounts, so always `down` plus `--force-recreate` or a campaign
silently re-reports an older run. Related: [[v6-locked-horizon-premise-gap]].
