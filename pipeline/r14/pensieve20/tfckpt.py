"""Minimal reader of a TensorFlow V2 checkpoint bundle (.index SSTable + .data-00000-of-00001) without TensorFlow.
Only what the released Pensieve checkpoint needs: uncompressed blocks, float32 tensors, one data shard."""
import struct
import numpy as np

MAGIC = 0xdb4775248b80fb57


def _varint(b, p):
    r = s = 0
    while True:
        c = b[p]; p += 1
        r |= (c & 0x7f) << s; s += 7
        if c < 0x80:
            return r, p


def _block(buf, off, size):
    blk = buf[off:off + size]
    assert buf[off + size] == 0, "compressed block not supported"
    nrest = struct.unpack("<I", blk[-4:])[0]
    end = len(blk) - 4 - 4 * nrest
    p, key, out = 0, b"", []
    while p < end:
        sh, p = _varint(blk, p); ns, p = _varint(blk, p); vl, p = _varint(blk, p)
        key = key[:sh] + blk[p:p + ns]; p += ns
        out.append((key, blk[p:p + vl])); p += vl
    return out


def _pb(b):
    """protobuf wire decode -> {field: [values]} (varint ints, bytes for length-delimited, ints for fixed)."""
    p, out = 0, {}
    while p < len(b):
        tag, p = _varint(b, p); f, wt = tag >> 3, tag & 7
        if wt == 0:
            v, p = _varint(b, p)
        elif wt == 2:
            l, p = _varint(b, p); v = b[p:p + l]; p += l
        elif wt == 5:
            v = struct.unpack("<I", b[p:p + 4])[0]; p += 4
        elif wt == 1:
            v = struct.unpack("<Q", b[p:p + 8])[0]; p += 8
        else:
            raise ValueError(wt)
        out.setdefault(f, []).append(v)
    return out


def read(prefix):
    idx = open(prefix + ".index", "rb").read()
    data = open(prefix + ".data-00000-of-00001", "rb").read()
    assert struct.unpack("<Q", idx[-8:])[0] == MAGIC
    foot = idx[-48:]
    p = 0
    _, p = _varint(foot, p); _, p = _varint(foot, p)        # metaindex handle
    io, p = _varint(foot, p); isz, p = _varint(foot, p)     # index handle
    tensors = {}
    for _, h in _block(idx, io, isz):
        q = 0
        bo, q = _varint(h, q); bs, q = _varint(h, q)
        for k, v in _block(idx, bo, bs):
            if k == b"":
                continue                                    # BundleHeaderProto
            e = _pb(v)
            dtype = e.get(1, [0])[0]
            dims = [_pb(d).get(1, [0])[0] for d in _pb(e[2][0]).get(2, [])] if 2 in e else []
            off, size = e.get(4, [0])[0], e.get(5, [0])[0]
            if dtype != 1:                                  # DT_FLOAT only
                continue
            tensors[k.decode()] = np.frombuffer(data[off:off + size], dtype="<f4").reshape(dims).copy()
    return tensors


if __name__ == "__main__":
    import sys
    for k, v in sorted(read(sys.argv[1]).items()):
        print(k, v.shape, float(np.abs(v).mean()))
