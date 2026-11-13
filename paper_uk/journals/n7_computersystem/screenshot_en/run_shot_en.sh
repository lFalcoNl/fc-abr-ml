#!/bin/sh
# English-label copy of journals/tit/figs/screenshot/run_shot.sh (uses shot_en.js).
# One real session of the test bench for the screenshot (Fig. "test bench"): the harness's segment server (server14.py) on the
# host, mahimahi (mm-delay + mm-link, drop-tail queue 0.5 s) with a CONSTANT synthetic 3 Mbit/s link (not a Puffer window:
# no experiment data are read), Chrome for Testing 141.0.7390.37 driven by Playwright, unmodified dash.js 4.7.4, native
# ThroughputRule arm. Usage: sh run_shot_en.sh OUT.png [seconds]
set -e
OUT=$(readlink -f "$1"); WAIT=${2:-30}
HERE=$(cd "$(dirname "$0")" && pwd)
KIT=/home/user/r20_kit; MEDIA=/home/user/r14media; CHROME=/home/user/chrome-cft/chrome-linux64/chrome
W=$(mktemp -d /tmp/shot_XXXX); chmod 777 "$W"
python3 - "$W" <<'EOF'
import sys
w = sys.argv[1]
def trace(kbps, path):          # mahimahi: one line per 1500-byte delivery opportunity (ms), file loops
    n = round(kbps / 12)        # packets per second
    open(path, "w").write("".join(f"{max(1, round((i + 1) * 1000 / n))}\n" for i in range(n)))
trace(3000, f"{w}/down.tr"); trace(3000, f"{w}/up.tr")
EOF
sysctl -q -w net.ipv4.ip_forward=1
python3 "$KIT/realdash14/server14.py" --media "$MEDIA" --port 8800 >"$W/server.log" 2>&1 &
SRV=$!
sleep 3
cat >"$W/inner.sh" <<EOF
set -e
python3 -I -c "
import json, sys
sys.path.insert(0, '$KIT/realdash14')
from mpd import build_mpd
m = json.load(open('$MEDIA/media_spec.json'))
m['probe'] = False; m['fast_switch'] = True
open('$W/config.json', 'w').write(json.dumps(m))
open('$W/manifest.mpd', 'w').write(build_mpd(m, 'http://' + __import__('os').environ['MAHIMAHI_BASE'] + ':8800/media', 'shot'))
"
HOME=$W KIT=$KIT CHROME=$CHROME CFG=$W/config.json MPD=$W/manifest.mpd node "$HERE/shot_en.js" "$W/shot.png" $WAIT
EOF
cd "$W"
runuser -u rp -- mm-delay 20 mm-link "$W/up.tr" "$W/down.tr" --downlink-queue=droptail --downlink-queue-args=bytes=187500 -- sh "$W/inner.sh" | tee "$W/info.json"
kill $SRV
cp "$W/shot.png" "$OUT"
cp "$W/info.json" "${OUT%.png}.json"
rm -rf "$W"
