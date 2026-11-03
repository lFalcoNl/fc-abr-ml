// Arms of the dash.js harness. Every arm plays through the same unmodified dash.js with the same player settings; only the
// bitrate logic differs:
//   dashjs_throughput : dash.js ThroughputRule (settings only: BOLA off); dash.js defaults otherwise, incl. AbandonRequestsRule
//   dashjs_bola       : dash.js BolaRule (settings only: ThroughputRule off); dash.js defaults otherwise, incl. AbandonRequestsRule
//   svc:<policy>      : a custom quality-switch rule (official custom-rule API) that passes dash.js's measurements to a
//                       decision service and returns the rung it names (RobustMPC / Fugu: Puffer's released code, no abandonment;
//                       the ML: its own custom abandon rule, asked at every whole second of a download)
// The custom rules only move data in and out; every built-in quality and abandon rule is switched off for them.
(function () {
  const FCABR = window.FCABR = {};
  // identical for every arm (harness level; see third_party/.. comparator_defaults14.json "harness": 15 s buffer as Puffer/the ML)
  const BUFFER_S = 15;
  const PLAYER = {
    streaming: {
      buffer: {bufferTimeDefault: BUFFER_S, bufferTimeAtTopQuality: BUFFER_S, bufferTimeAtTopQualityLongForm: BUFFER_S},
      abr: {initialBitrate: {video: 200}},        // chunk 0 at the lowest rung for every arm (owner Q11)
    },
  };
  FCABR.settings = function (arm) {
    const s = JSON.parse(JSON.stringify(PLAYER));
    if (arm === "dashjs_throughput") s.streaming.abr.rules = {bolaRule: {active: false}};
    else if (arm === "dashjs_bola") s.streaming.abr.rules = {throughputRule: {active: false}};
    else if (arm.startsWith("svc:")) {
      s.streaming.abr.rules = {throughputRule: {active: false}, bolaRule: {active: false}, insufficientBufferRule: {active: false},
                               switchHistoryRule: {active: false}, droppedFramesRule: {active: false}, abandonRequestsRule: {active: false}};
    } else throw new Error("unknown arm " + arm);
    return s;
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
    const st = {playing: false, firstStart: {}, bufAtReq: {}, check: {}, lastK: {}, attempts: {}};
    FCABR.state = st;
    player.on(E.FRAGMENT_LOADING_STARTED, e => {
      const r = e.request;
      if (!r || r.mediaType !== "video" || r.type !== "MediaSegment") return;
      if (!(r.index in st.firstStart)) st.firstStart[r.index] = +r.startDate || Date.now();
      st.attempts[r.index] = (st.attempts[r.index] || 0) + 1;
      st.bufAtReq[r.index] = bufLen();
    });
    ctl.video.addEventListener("playing", () => { st.playing = true; });
    if (!arm.startsWith("svc:")) return;
    const policy = arm.slice(4);
    const factory = dashjs.FactoryMaker, SwitchRequest = factory.getClassFactoryByName("SwitchRequest");
    st.done = [];                                   // completed segments, in order (index, rung, bytes, times)
    player.on(E.FRAGMENT_LOADING_COMPLETED, e => {
      const r = e.request;
      if (!r || r.mediaType !== "video" || r.type !== "MediaSegment") return;
      st.done.push({index: r.index, rung: r.representation.absoluteIndex, bytes: r.bytesLoaded, start: +r.startDate,
                    first_byte: +r.firstByteDate, end: +r.endDate, attempts: st.attempts[r.index] || 1});
    });
    let cached = null;                              // one decision per segment (dash.js may ask more than once)
    function QualityRule() {
      const context = this.context;
      function getSwitchRequest(rc) {
        const sr = SwitchRequest(context).create();
        sr.rule = this.getClassName();
        if (rc.getMediaType() !== "video") return sr;
        const k = st.done.length;
        const reps = rc.getAbrController().getPossibleVoRepresentations(rc.getMediaInfo(), true);
        if (!cached || cached.k !== k) {
          let last = null;
          if (k > 0) {
            const d = st.done[k - 1];
            last = {rung: d.rung, bytes: d.bytes, fetch_s: (d.end - st.firstStart[d.index]) / 1000, final_s: (d.end - d.start) / 1000,
                    ttfb_s: (d.first_byte - d.start) / 1000, abandoned: d.attempts > 1};
          }
          const t0 = performance.now();
          const ans = postSync("/decide", {sid: ctl.sid, k, buffer_s: bufLen(), playing: st.playing, last});
          cached = {k, rung: ans.rung, check: ans.check, ms: performance.now() - t0};
          st.check[k] = !!ans.check;
          ctl.extra.decisions.push({k, rung: ans.rung, check: ans.check, buffer_s: bufLen(), ms: cached.ms});
        }
        sr.representation = reps[cached.rung];
        sr.priority = SwitchRequest.PRIORITY ? SwitchRequest.PRIORITY.STRONG : 1;
        sr.reason = {message: `[${policy}] rung ${cached.rung}`};
        return sr;
      }
      return {getSwitchRequest};
    }
    QualityRule.__dashjs_factory_name = "FcabrQualityRule";
    player.addABRCustomRule("qualitySwitchRules", "fcabrQuality", factory.getClassFactory(QualityRule));
    if (!policy.startsWith("ml")) return;           // Puffer's algorithms never abandon (as published)
    function AbandonRule() {
      const context = this.context;
      function shouldAbandon(rc) {
        const sr = SwitchRequest(context).create();
        sr.rule = this.getClassName();
        const req = rc.getCurrentRequest();
        if (!req || isNaN(req.index) || !st.check[req.index] || !req.startDate) return sr;
        if ((st.attempts[req.index] || 1) > 1) return sr;                     // the refetch is never abandoned
        const k = Math.floor((Date.now() - req.startDate.getTime()) / 1000);
        if (k < 1 || k <= (st.lastK[req.index] || 0)) return sr;
        st.lastK[req.index] = k;
        const ttfb = req.firstByteDate ? (req.firstByteDate - req.startDate) / 1000 : null;
        const ans = postSync("/progress", {sid: ctl.sid, sec: k, got_kbit: req.bytesLoaded * 8 / 1000, ttfb_s: ttfb,
                                           buffer_s: st.bufAtReq[req.index]});
        ctl.extra.ml_checks.push({index: req.index, k, got_kbit: req.bytesLoaded * 8 / 1000, ttfb_s: ttfb, abandon: ans.abandon, rung: ans.rung,
                                  prob: ans.prob === undefined ? null : ans.prob, t: performance.now()});
        if (ans.abandon) {
          const reps = rc.getAbrController().getPossibleVoRepresentations(rc.getMediaInfo(), true);
          sr.representation = reps[ans.rung || 0];
          sr.priority = SwitchRequest.PRIORITY ? SwitchRequest.PRIORITY.STRONG : 1;
          sr.reason = {message: "ml abandon"};
        }
        return sr;
      }
      return {shouldAbandon};
    }
    AbandonRule.__dashjs_factory_name = "FcabrAbandonRule";
    player.addABRCustomRule("abandonFragmentRules", "fcabrAbandon", factory.getClassFactory(AbandonRule));
  };
})();
