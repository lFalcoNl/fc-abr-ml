"""Read JSON lines from an appended gzip file that may hold a truncated member (a container restart mid-write)."""
import json
import zlib


def lines(path):
    raw = open(path, "rb").read()
    pos, out = 0, []
    while pos < len(raw):
        d = zlib.decompressobj(16 + zlib.MAX_WBITS)
        try:
            text = d.decompress(raw[pos:])
            text += d.flush()
            consumed = len(raw) - pos - len(d.unused_data)
        except zlib.error:
            text = b""
            nxt = raw.find(b"\x1f\x8b\x08", pos + 1)
            consumed = (nxt - pos) if nxt > 0 else len(raw) - pos
        for ln in text.decode(errors="replace").splitlines():
            try:
                out.append(json.loads(ln))
            except json.JSONDecodeError:
                pass
        pos += max(1, consumed)
    return out
