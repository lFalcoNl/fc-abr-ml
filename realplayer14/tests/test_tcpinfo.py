"""tcpinfo.py's struct offsets, checked against the kernel on a loopback transfer (the test its docstring cites):
the SENDER's bytes_acked (offset 120) equals what the receiver read (+1: the SYN), the receiver's bytes_received (128) too, snd_mss (16)
equals TCP_MAXSEG, and cwnd (80), rtt (68), min_rtt (148) and delivery_rate (160) are populated. Linux only.

    cd abr_v2 && FCABR_REPO=<checkout> PYTHONPATH=src:../pipeline python -m pytest ../realplayer14/tests/test_tcpinfo.py -q
"""
from __future__ import annotations

import socket
import struct
import sys
import threading
import time
from pathlib import Path

import pytest

RP = Path(__file__).resolve().parent.parent
if str(RP) not in sys.path:
    sys.path.insert(0, str(RP))

import tcpinfo  # noqa: E402

N = 8_000_000

pytestmark = pytest.mark.skipif(not sys.platform.startswith("linux"), reason="TCP_INFO is Linux")


def transfer() -> tuple[socket.socket, socket.socket, int]:
    """(sender, receiver, bytes read by the receiver) after N bytes crossed the loopback; both sockets left open."""
    srv = socket.socket()
    srv.bind(("127.0.0.1", 0))
    srv.listen(1)
    snd = socket.create_connection(srv.getsockname())
    rcv, _ = srv.accept()
    srv.close()
    t = threading.Thread(target=lambda: snd.sendall(b"\0" * N), daemon=True)
    t.start()
    got = 0
    while got < N:
        got += len(rcv.recv(1 << 20))
    t.join(10)
    return snd, rcv, got


def test_offsets_match_the_kernels_view_of_a_loopback_transfer() -> None:
    snd, rcv, got = transfer()
    try:
        for _ in range(100):                                    # the last ACK may still be in flight
            s = tcpinfo.read(snd)
            if s and s["bytes_acked"] >= N:
                break
            time.sleep(0.02)
        assert got == N and s is not None
        assert N <= s["bytes_acked"] <= N + 1                   # offset 120 on the sender (the kernel counts the SYN too)
        raw_r = rcv.getsockopt(socket.IPPROTO_TCP, socket.TCP_INFO, tcpinfo.SIZE)
        assert struct.unpack_from("Q", raw_r, 128)[0] == N      # bytes_received, offset 128, on the receiver
        raw_s = snd.getsockopt(socket.IPPROTO_TCP, socket.TCP_INFO, tcpinfo.SIZE)
        assert struct.unpack_from("I", raw_s, 16)[0] == snd.getsockopt(socket.IPPROTO_TCP, socket.TCP_MAXSEG)   # snd_mss
        assert s["cwnd"] >= 1.0 and s["cwnd"] == float(struct.unpack_from("I", raw_s, 80)[0])
        assert s["rtt_us"] > 0 and s["min_rtt_us"] > 0 and s["min_rtt_us"] <= s["rtt_us"] + 1e6
        assert s["delivery_rate_Bps"] > 100_000                 # 8 MB over loopback: far above 100 kB/s
        assert s["in_flight"] >= 0.0                            # unacked - sacked - lost + retrans after the ACKs
        f = tcpinfo.fugu5(s)
        assert f[0] == s["delivery_rate_Bps"] / 1500.0 and f[1] == s["cwnd"] and f[3] == s["min_rtt_us"] / 1e6
    finally:
        snd.close()
        rcv.close()


def test_read_returns_none_on_a_closed_socket() -> None:
    s = socket.socket()
    s.close()
    assert tcpinfo.read(s) is None
