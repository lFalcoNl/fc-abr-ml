// Arms of the dash.js harness. Every arm plays through the same unmodified dash.js with the same player settings; only the
// bitrate logic differs:
//   dashjs_throughput : dash.js ThroughputRule (ABRStrategy abrThroughput); dash.js defaults otherwise, incl. AbandonRequestsRule
//   dashjs_bola       : dash.js BolaRule (ABRStrategy abrBola); dash.js defaults otherwise, incl. AbandonRequestsRule
//   svc:<policy>      : a custom quality-switch rule (official custom-rule API) that passes dash.js's measurements to a
//                       decision service and returns the rung it names (RobustMPC / Fugu: Puffer's released code, no abandonment;
//                       the ML: its own custom abandon rule, asked at every whole second of a download)
// The custom rules only move data in and out; every built-in quality and abandon rule is switched off for them.
(function () {
  const FCABR = window.FCABR = {};
  // dash.js 4.7.4 with its own default buffer settings (stableBufferTime 12 s, bufferTimeAtTopQuality 30 s) for ALL arms: nothing
  // is set per arm except the ABR strategy (native arms) or the switch off of the built-in rules (custom-rule arms).
  FCABR.settings = function (arm, cfg) {
    const s = FCABR.armSettings(arm);
    // REPLICATE MODE (review fix 3, descriptive only): fastSwitchEnabled=false for ALL arms, nothing else changes
    if (cfg && cfg.fast_switch === false) s.streaming.buffer = Object.assign({}, s.streaming.buffer, {fastSwitchEnabled: false});
    return s;
  };
  FCABR.armSettings = function (arm) {
    if (arm === "dashjs_throughput") return {streaming: {abr: {ABRStrategy: "abrThroughput"}}};
    if (arm === "dashjs_bola") return {streaming: {abr: {ABRStrategy: "abrBola"}}};
    // dash.js's own DYNAMIC strategy (switches between ThroughputRule and BOLA by buffer level), set explicitly rather than left to the default:
    // descriptive arm (review fix 4), play with --arms ...,dashjs_dynamic
    if (arm === "dashjs_dynamic") return {streaming: {abr: {ABRStrategy: "abrDynamic"}}};
    if (arm.startsWith("svc:")) {
      // No initialBitrate override for ANY arm (coordinator, R14 review): the first segment's rung is dash.js 4.7.4's own default start
      // rung, identical for all five arms; the first-segment rung of every session is logged and compared in play14.
      return {streaming: {abr: {useDefaultABRRules: false}}};
    }
    throw new Error("unknown arm " + arm);
  };

  const bufLen = () => { const b = FCABR.player.getBufferLength("video"); return Number.isFinite(b) ? b : 0; };
  function postSync(path, body) {
    const x = new XMLHttpRequest();
    x.open("POST", path, false);                   // synchronous: dash.js rules return their answer at once
    x.setRequestHeader("Content-Type", "application/json");
    x.send(JSON.stringify(body));
    return JSON.parse(x.responseText);
  }

  FCABR.installRules = function (player, arm, cfg, ctl) {
    FCABR.player = player;
    const E = dashjs.MediaPlayer.events;
    const st = {completed: {}, abandoned: {}, playing: false, firstStart: {}, bufAtReq: {}, check: {}, lastK: {}, lastBytes: {}, attempts: {}};
    FCABR.state = st;
    player.on(E.FRAGMENT_LOADING_STARTED, e => {
      const r = e.request;
      if (!r || r.mediaType !== "video" || r.type !== "MediaSegment") return;
      if (!(r.index in st.firstStart)) st.firstStart[r.index] = +r.requestStartDate || Date.now();
      st.attempts[r.index] = (st.attempts[r.index] || 0) + 1;
      st.bufAtReq[r.index] = bufLen();
    });
    player.on(E.FRAGMENT_LOADING_ABANDONED, e => { if (e.request && e.request.mediaType === "video") st.abandoned[e.request.index] = true; });
    ctl.video.addEventListener("playing", () => { st.playing = true; });
    if (!arm.startsWith("svc:")) return;
    const policy = arm.slice(4);
    const factory = dashjs.FactoryMaker, SwitchRequest = factory.getClassFactoryByName("SwitchRequest");
    st.done = [];                                   // completed segments, in order (index, rung, bytes, times)
    player.on(E.FRAGMENT_LOADING_COMPLETED, e => {
      if (e.error) return;                                   // logged by the page
      const r = e.request;
      if (!r || r.mediaType !== "video" || r.type !== "MediaSegment") return;
      if (st.completed[r.index]) return;                    // replacement download (fast switch): not a new decision point
      st.completed[r.index] = true;
      st.done.push({index: r.index, rung: r.quality, bytes: r.bytesLoaded, start: +r.requestStartDate,
                    first_byte: +r.firstByteDate, end: +r.requestEndDate, abandoned: !!st.abandoned[r.index]});
    });
    let cached = null;                              // one decision per segment (dash.js may ask more than once)
    function QualityRule() {
      const context = this.context;
      function getMaxIndex(rc) {
        const sr = SwitchRequest(context).create();
        if (rc.getMediaType() !== "video") return sr;
        const k = st.done.length;
        if (k >= cfg.n_segments) return sr;                      // end of stream: nothing left to decide
                if (!cached || cached.k !== k) {
          let last = null;
          if (k > 0) {
            const d = st.done[k - 1];
            last = {rung: d.rung, bytes: d.bytes, fetch_s: (d.end - st.firstStart[d.index]) / 1000, final_s: (d.end - d.start) / 1000,
                    ttfb_s: (d.first_byte - d.start) / 1000, abandoned: d.abandoned};
          }
          const t0 = performance.now();
          const ans = postSync("/decide", {sid: ctl.sid, k, buffer_s: bufLen(), playing: st.playing, last});
          cached = {k, rung: ans.rung, check: ans.check, ms: performance.now() - t0};
          if (ans.meta) ctl.extra.meta.candidate = ans.meta;
          // R15 N3 (ML arm only: only fcabr N3 configs put fast_switch in the reply): this decision's dash.js fastSwitch setting, applied BEFORE dash.js prepares the quality
          // change (4.7.4 reads streaming.buffer.fastSwitchEnabled only at StreamProcessor.js:672, synchronously after this rule returns); every new decision sets it explicitly.
          if (typeof ans.fast_switch === "boolean" && cfg.fast_switch !== false) player.updateSettings({streaming: {buffer: {fastSwitchEnabled: ans.fast_switch}}});
          st.check[k] = !!ans.check;
          ctl.extra.decisions.push({k, rung: ans.rung, check: ans.check, buffer_s: bufLen(), ms: cached.ms, fast_switch: ans.fast_switch === undefined ? null : ans.fast_switch});
        }
        if (k === 0) return sr;                      // segment 0: no opinion, dash.js's default start rung plays (same for every arm); the service answer is only bookkeeping
        sr.quality = cached.rung;
        sr.priority = 1;
        sr.reason = {message: `[${policy}] rung ${cached.rung}`};
        return sr;
      }
      return {getMaxIndex};
    }
    QualityRule.__dashjs_factory_name = "FcabrQualityRule";
    player.addABRCustomRule("qualitySwitchRules", "fcabrQuality", factory.getClassFactory(QualityRule));
    if (!policy.startsWith("ml")) return;           // Puffer's algorithms never abandon (as published)
    function AbandonRule() {
      const context = this.context;
      function shouldAbandon(rc) {
        const sr = SwitchRequest(context).create();
        const req = rc.getCurrentRequest();
        if (!req || isNaN(req.index) || !st.check[req.index] || !req.requestStartDate) return sr;
        if (st.abandoned[req.index] || st.completed[req.index]) return sr;                     // the refetch is never abandoned
        const elapsed = (Date.now() - req.requestStartDate.getTime()) / 1000, k = Math.floor(elapsed);
        const ttfb = req.firstByteDate ? (req.firstByteDate - req.requestStartDate) / 1000 : null;
        const last = st.lastK[req.index] || 0;
        const prev = st.lastBytes[req.index] || 0;                 // bytes at the previous progress event of this download
        st.lastBytes[req.index] = req.bytesLoaded;
        if (k < 1 || k <= last) return sr;
        st.lastK[req.index] = k;
        // every whole second since the last check is posted (a second without progress events carries the bytes of the last progress);
        // the answer to an earlier second counts at once (the rule fires at the first progress event after it)
        for (let j = last + 1; j <= k; j++) {
          const bytes = j === k ? req.bytesLoaded : prev;
          const ans = postSync("/progress", {sid: ctl.sid, sec: j, got_kbit: bytes * 8 / 1000, ttfb_s: ttfb, elapsed_s: elapsed,
                                             buffer_s: st.bufAtReq[req.index]});
          ctl.extra.ml_checks.push({index: req.index, k: j, got_kbit: bytes * 8 / 1000, ttfb_s: ttfb, elapsed_s: elapsed, late: j < k, abandon: ans.abandon,
                                    rung: ans.rung, prob: ans.prob === undefined ? null : ans.prob, t: performance.now()});
          if (ans.abandon) {
            sr.quality = ans.rung || 0;
            sr.priority = 1;
            sr.reason = {message: "ml abandon"};
            break;
          }
        }
        return sr;
      }
      return {shouldAbandon};
    }
    AbandonRule.__dashjs_factory_name = "FcabrAbandonRule";
    player.addABRCustomRule("abandonFragmentRules", "fcabrAbandon", factory.getClassFactory(AbandonRule));
  };
})();
