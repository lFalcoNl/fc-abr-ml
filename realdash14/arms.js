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
  // R19 B0: every synchronous call is timed (page clock, ms) and kept in extra.sync (path, k/sec, start t, duration), for every service arm.
  function postSync(path, body, extra) {
    const t0 = performance.now();
    const x = new XMLHttpRequest();
    x.open("POST", path, false);                   // synchronous: dash.js rules return their answer at once
    x.setRequestHeader("Content-Type", "application/json");
    x.send(JSON.stringify(body));
    const out = JSON.parse(x.responseText);
    if (extra) (extra.sync = extra.sync || []).push({p: path, k: body.k === undefined ? null : body.k, sec: body.sec === undefined ? null : body.sec, t: t0, ms: performance.now() - t0});
    return out;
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
    // R19 B1 (ALL service arms alike: ml, robustmpc, fugu; the native dash.js arms are untouched). dash.js asks the quality rule for decision k=1 from its schedule
    // timer right after segment 0 has been appended, and the rule's /decide is a synchronous XHR: it blocks the main thread in the window between "segment 0 loaded"
    // and the first presented frame (ML ~28 ms, RobustMPC / Fugu ~200 ms at their first call). B1 takes the call out of that window: after the append of segment 0
    // the schedule timer is cleared and restarted from the first-frame callback (page: FCABR.firstFrame, safety timer 400 ms). The decision itself is unchanged
    // (same service call, same fields; buffer_s and playing are read when the rule runs, i.e. just after the first frame). cfg.b1 === false switches it off.
    const b1 = ctl.extra.b1 = {on: cfg.b1 !== false, captured: false, armed: false, held: false, cleared_t: null, released_t: null, release_reason: null, leak: false, error: null};
    let schedCtl = null, ffDone = false;
    const captureSC = rc => {
      if (schedCtl || !b1.on) return;
      try {
        const sc = rc.getScheduleController && rc.getScheduleController();
        if (sc && sc.clearScheduleTimer && sc.startScheduleTimer) { schedCtl = sc; b1.captured = true; }
      } catch (err) { b1.error = String(err); }
    };
    const releaseSchedule = why => {
      if (!b1.held || b1.released_t !== null) return;
      b1.released_t = performance.now(); b1.release_reason = why;
      try { schedCtl.startScheduleTimer(0); } catch (err) { b1.error = String(err); }
    };
    FCABR.firstFrame = () => { ffDone = true; releaseSchedule("first_frame"); };
    player.on(E.BYTES_APPENDED_END_FRAGMENT, e => {
      if (!b1.on || !b1.armed || b1.held || ffDone || e.mediaType !== "video" || e.segmentType !== "MediaSegment" || e.index !== 0) return;
      // dash.js re-arms its schedule timer (setTimeout 0) while handling this very event; a microtask runs after all of the event's listeners and before that timer
      Promise.resolve().then(() => {
        if (ffDone || b1.held) return;
        try { schedCtl.clearScheduleTimer(); b1.held = true; b1.cleared_t = performance.now(); setTimeout(() => releaseSchedule("safety"), 400); }
        catch (err) { b1.error = String(err); }
      });
    });
    player.on(E.FRAGMENT_LOADING_STARTED, e => {
      const r = e.request;
      if (r && r.mediaType === "video" && r.type === "MediaSegment" && r.index === 1 && b1.held && b1.released_t === null) b1.leak = true;   // segment 1 left before the first frame: the hold failed
    });
    player.on(E.FRAGMENT_LOADING_COMPLETED, e => {
      if (e.error) return;                                   // logged by the page
      const r = e.request;
      if (!r || r.mediaType !== "video" || r.type !== "MediaSegment") return;
      if (st.completed[r.index]) return;                    // replacement download (fast switch): not a new decision point
      st.completed[r.index] = true;
      if (r.index === 0 && b1.on && schedCtl && !ffDone) b1.armed = true;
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
          const t0 = performance.now(), bSent = bufLen(), pSent = st.playing;     // R19 B0: the values the service is given are the ones logged
          const ans = postSync("/decide", {sid: ctl.sid, k, buffer_s: bSent, playing: pSent, last}, ctl.extra);
          cached = {k, rung: ans.rung, check: ans.check, ms: performance.now() - t0};
          if (ans.meta) ctl.extra.meta.candidate = ans.meta;
          // R15 N3 (ML arm only: only fcabr N3 configs put fast_switch in the reply): this decision's dash.js fastSwitch setting, applied BEFORE dash.js prepares the quality
          // change (4.7.4 reads streaming.buffer.fastSwitchEnabled only at StreamProcessor.js:672, synchronously after this rule returns); every new decision sets it explicitly.
          if (typeof ans.fast_switch === "boolean" && cfg.fast_switch !== false) player.updateSettings({streaming: {buffer: {fastSwitchEnabled: ans.fast_switch}}});
          st.check[k] = !!ans.check;
          ctl.extra.decisions.push({k, t: t0, rung: ans.rung, check: ans.check, buffer_s: bSent, playing: pSent, dbg: ans.dbg || null, ms: cached.ms, fast_switch: ans.fast_switch === undefined ? null : ans.fast_switch});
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
    if (!policy.startsWith("ml")) {                 // Puffer's algorithms never abandon (as published)
      if (!b1.on) return;
      function CaptureRule() {                      // B1 only: reads the schedule controller from the rule context at segment 0's progress events; never an opinion (= no abandon rule at all)
        const context = this.context;
        return {shouldAbandon: rc => { captureSC(rc); return SwitchRequest(context).create(); }};
      }
      CaptureRule.__dashjs_factory_name = "FcabrCaptureRule";
      player.addABRCustomRule("abandonFragmentRules", "fcabrCapture", factory.getClassFactory(CaptureRule));
      return;
    }
    function AbandonRule() {
      const context = this.context;
      // R19 fix A (ML arm of the R19 candidate only, cfg.fix_a): segment 0 (index 0, the first request and its refetch) is handled by dash.js 4.7.4's own
      // AbandonRequestsRule, built exactly as dash.js builds it (dashMetrics, MediaPlayerModel, Settings of the player's context; same settings as the dash.js arms:
      // minLengthToAverage 5, graceTimeThreshold 500, abandonMultiplier 1.8, bandwidthSafetyFactor 0.9, stableBufferTime 12 s). dash.js's AbrController then aborts,
      // switches and enters its ABANDON_LOAD state as for the dash.js arms. Every later segment keeps the ML rule below.
      let dashRule = null;
      function dashAbandon() {
        if (dashRule) return dashRule;
        let mpm, settings, impl = "factory";
        try {
          mpm = factory.getSingletonFactoryByName("MediaPlayerModel")(context).getInstance();
          settings = factory.getSingletonFactoryByName("Settings")(context).getInstance();
          if (!mpm || !settings || typeof mpm.getStableBufferTime !== "function" || typeof settings.get !== "function") throw new Error("factory instances unusable");
        } catch (err) {                                    // same values read from the public player settings
          impl = "shim";
          mpm = {getStableBufferTime: () => player.getSettings().streaming.buffer.stableBufferTime};
          settings = {get: () => player.getSettings()};
        }
        dashRule = factory.getClassFactoryByName("AbandonRequestsRule")(context).create({dashMetrics: player.getDashMetrics(), mediaPlayerModel: mpm, settings});
        const a = settings.get().streaming.abr;
        ctl.extra.fixa = {impl, params: Object.assign({}, a.abrRulesParameters.abandonRequestsRule, {bandwidthSafetyFactor: a.bandwidthSafetyFactor, stableBufferTime: mpm.getStableBufferTime()}), fired: null};
        return dashRule;
      }
      function shouldAbandon(rc) {
        captureSC(rc);
        const req0 = rc.getCurrentRequest();
        if (cfg.fix_a && req0 && req0.index === 0) {
          const res = dashAbandon().shouldAbandon(rc);
          if (res && res.quality > -1 && ctl.extra.fixa && !ctl.extra.fixa.fired) ctl.extra.fixa.fired = {t: performance.now(), quality: res.quality, throughput: res.reason && res.reason.throughput};
          return res;
        }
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
                                             buffer_s: st.bufAtReq[req.index]}, ctl.extra);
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
