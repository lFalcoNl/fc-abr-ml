# Player event log format (W1 dash.js harness -> W2 metrics)

One JSON file per session: a list of event objects, ordered by `t`. `t` = milliseconds on one monotonic clock
(`performance.now()`), same clock for all events. All other fields as below. Only public dash.js / HTMLMediaElement
events are used (no player modification).

| `type` | extra fields | emitted when (dash.js / DOM source) |
|---|---|---|
| `play_request` | - | the user-level play action: harness calls `player.play()` / `attachSource` + autoplay (first only) |
| `first_frame` | - | first video frame rendered (`requestVideoFrameCallback`, fallback `loadeddata`+`playing`) |
| `playing` | - | video element `playing` (start of play and every resume after a stall/seek/pause) |
| `waiting` | - | video element `waiting` after `first_frame` (stall start; dash.js `BUFFER_EMPTY`) |
| `pause` / `seek` | - | video `pause` / `seeking` (time not counted as stall; harness should not emit them) |
| `quality_change` | `from_rung`, `to_rung` (int, 0 = lowest) | dash.js `QUALITY_CHANGE_RENDERED` (rendered, not requested) |
| `segment_loaded` | `index` (int, 0-based = DASH segment number - 1; 2-s segments), `rung`, `bytes` (int, response body incl. padding as on the wire), `media_duration_s`, `t_request_ms` | dash.js `FRAGMENT_LOADING_COMPLETED` (`t` = completion) |
| `session_end` | `media_time_s` (video.currentTime at end) | harness end of window |

Rules: exactly one `play_request`, `first_frame`, `session_end`. A stall is the interval from a `waiting`
(after `first_frame`) to the next `playing` (or to `session_end`). Time before `first_frame` is startup, never a stall.
Segments with `index*media_duration_s >= media_time_s` at `session_end` were fetched but not played and are
excluded from delivered bitrate and VMAF means.
Example: `[{"t":0,"type":"play_request"},{"t":820,"type":"first_frame"},{"t":820,"type":"playing"},...]`.
