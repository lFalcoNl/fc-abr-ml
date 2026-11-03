"""Development smoke without mahimahi (unshaped loopback): plays one arm through dash.js and prints the event summary.
    python realdash14/dev_nolink.py <arm> [--media DIR] [--n 20]
"""
import argparse, glob, json, subprocess, sys, tempfile, threading, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import session as S
from mpd import build_mpd

ap = argparse.ArgumentParser(); ap.add_argument("arm"); ap.add_argument("--media", default="/tmp/claude-0/mm/media")
ap.add_argument("--n", type=int, default=20); ap.add_argument("--decider", default="")
a = ap.parse_args()
srv = subprocess.Popen([sys.executable, str(HERE / ("server14.py" if (Path(a.media) / "media_spec.json").exists() else "../realplayer13/server.py")), "--media", a.media, "--port", "8800"])
time.sleep(25)
man = json.loads((Path(a.media) / ("media_spec.json" if (Path(a.media) / "media_spec.json").exists() else "manifest.json")).read_text())
class Fake:
    def write(self, s): pass
    def flush(self): pass
    def readline(self): return '{"rung":0,"check":false}'
dec = Fake()
if a.decider:
    import socket
    sk = socket.socket(socket.AF_UNIX); sk.connect(a.decider); dec = sk.makefile("rw")
    dec.write(json.dumps({"policy": a.arm.split(":",1)[1], "sid": "dev"}) + "\n"); dec.flush(); dec.readline()
files = {"/player": ((HERE / "player.html").read_bytes(), "text/html"), "/dash.js": (S.DASH_JS.read_bytes(), "application/javascript"),
         "/arms.js": ((HERE / "arms.js").read_bytes(), "application/javascript"), "/config": (json.dumps(man).encode(), "application/json"),
         "/manifest.mpd": (build_mpd(man, "http://127.0.0.1:8800/media", "dev").encode(), "application/dash+xml")}
res = {}; done = threading.Event()
httpd = S.serve(files, dec, done, res)
import os; chrome = os.environ.get("RD14_CHROME") or "/home/user/chrome-cft/chrome-linux64/chrome" or sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))[-1]
url = f"http://127.0.0.1:8700/player?sid=dev&arm={a.arm}&n={a.n}&start_at={int(time.time()*1000)+6000}"
p = subprocess.Popen([chrome, *S.CHROME_FLAGS, f"--user-data-dir={tempfile.mkdtemp()}", url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ok = done.wait(300); p.terminate(); srv.terminate()
if not ok: print("TIMEOUT"); sys.exit(1)
if "error" in res: print("ERROR", res["error"]); sys.exit(1)
seg = sorted((e for e in res["events"] if e["type"] == "segment_loaded"), key=lambda e: e["index"])
print("rungs", "".join(str(e["rung"]) for e in seg), "types", sorted({e["type"] for e in res["events"]}))
print("seg0", seg[0] if seg else None); print("extra keys", {k: (len(v) if isinstance(v, list) else v) for k, v in res["extra"].items()})
print("first events", res["events"][:6])
json.dump(res, open("/tmp/claude-0/dev_nolink_res.json", "w"))
