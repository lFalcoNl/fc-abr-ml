// English-label copy of journals/tit/figs/screenshot/shot.js (only the panel labels differ).
// Screenshot of the real test-bench page (realdash14/player.html, byte-identical in the r19 and r20 kits) during a real
// dash.js 4.7.4 session in Chrome for Testing 141.0.7390.37, run inside a mahimahi shell (see run_shot.sh).
// The script serves the same files as realdash14/session.py (player page, pinned dash.js, arms.js, config, MPD), opens the
// page with the native ThroughputRule arm, lets the session run, and then adds a small read-only panel that prints values
// taken live from the dash.js API (version, rung, bitrate, buffer, media time) next to the video. Nothing is drawn by hand.
const http = require("http");
const fs = require("fs");
const path = require("path");
const { chromium } = require("/opt/node-tools/node_modules/playwright");

const KIT = process.env.KIT || "/home/user/r20_kit";
const OUT = process.argv[2];
const WAIT_S = +(process.argv[3] || 30);
const files = {
  "/player": [fs.readFileSync(path.join(KIT, "realdash14/player.html")), "text/html"],
  "/dash.js": [fs.readFileSync(path.join(KIT, "third_party/dashjs/dash.all.min.js")), "application/javascript"],
  "/arms.js": [fs.readFileSync(path.join(KIT, "realdash14/arms.js")), "application/javascript"],
  "/config": [fs.readFileSync(process.env.CFG), "application/json"],
  "/manifest.mpd": [fs.readFileSync(process.env.MPD), "application/dash+xml"],
};
let done = null;
const srv = http.createServer((req, res) => {
  if (req.method === "POST") {
    let b = ""; req.on("data", c => (b += c));
    req.on("end", () => { if (req.url === "/done") done = b; res.writeHead(200, {"Content-Type": "application/json"}); res.end("{}"); });
    return;
  }
  const f = files[req.url.split("?")[0]];
  if (!f) { res.writeHead(404); res.end("{}"); return; }
  res.writeHead(200, {"Content-Type": f[1], "Cache-Control": "no-store"}); res.end(f[0]);
}).listen(8700, "127.0.0.1");

(async () => {
  const browser = await chromium.launch({executablePath: process.env.CHROME,
    args: ["--autoplay-policy=no-user-gesture-required", "--mute-audio"]});
  const page = await browser.newPage({viewport: {width: 470, height: 118}, deviceScaleFactor: 3});
  const startAt = Date.now() + 1500;
  await page.goto(`http://127.0.0.1:8700/player?sid=shot&arm=dashjs_throughput&n=76&start_at=${startAt}&play_s=0`);
  await page.waitForTimeout(WAIT_S * 1000);
  const bver = browser.version();
  const info = await page.evaluate((bver) => {
    const p = window.player, v = document.getElementById("v");
    const q = p.getQualityFor("video"), list = p.getBitrateInfoListFor("video");
    const box = document.createElement("pre");
    box.style.cssText = "position:absolute;left:180px;top:8px;margin:0;font:14px/1.3 'DejaVu Sans Mono',monospace;color:#000";
    const r = list[q], uk = x => x.toFixed(1);
    box.textContent = [
      `dash.js ${p.getVersion()}, ThroughputRule`,
      `rung ${q + 1}/8: ${Math.round(r.bitrate / 1000)} kbit/s, ${r.width}×${r.height}`,
      `buffer ${uk(p.getBufferLength("video"))} s`,
      `media time ${uk(v.currentTime)} s`,
      `Chrome for Testing ${bver}`,
    ].join("\n");
    document.body.style.margin = "8px";
    document.body.appendChild(box);
    return {q, bitrate: r.bitrate, buffer: p.getBufferLength("video"), t: v.currentTime, ua: navigator.userAgent,
            version: p.getVersion(), w: v.videoWidth, h: v.videoHeight, paused: v.paused, browser: bver};
  }, bver);
  await page.screenshot({path: OUT});
  console.log(JSON.stringify(info));
  await browser.close();
  srv.close();
})().catch(e => { console.error(e); process.exit(1); });
