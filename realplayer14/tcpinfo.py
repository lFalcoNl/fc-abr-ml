"""Linux TCP_INFO of a socket, the five fields Puffer's Fugu reads (``TCPSocket::get_tcp_info`` in
github.com/StanfordSNR/puffer ``src/net/socket.cc``): cwnd, in_flight = unacked - sacked - lost + retrans (packets),
min_rtt and rtt (microseconds), delivery_rate (bytes/s). Offsets are those of ``struct tcp_info`` in
``linux/tcp.h`` (checked in ``tests/test_tcpinfo.py`` against bytes_acked on a loopback transfer)."""
from __future__ import annotations

import socket
import struct
from typing import Any

SIZE = 232


def read(sock: Any) -> dict[str, float] | None:
    """The five fields, or None if the socket is closed."""
    try:
        b = sock.getsockopt(socket.IPPROTO_TCP, socket.TCP_INFO, SIZE)
    except OSError:
        return None
    if len(b) < 168:
        return None

    def u(o: int) -> int:
        return struct.unpack_from("I", b, o)[0]
    return {"cwnd": float(u(80)), "in_flight": float(u(24) - u(28) - u(32) + u(36)), "min_rtt_us": float(u(148)),
            "rtt_us": float(u(68)), "delivery_rate_Bps": float(struct.unpack_from("Q", b, 160)[0]),
            "bytes_acked": float(struct.unpack_from("Q", b, 120)[0])}


def fugu5(t: dict[str, float]) -> tuple[float, float, float, float, float]:
    """ttp.py's raw units: delivery_rate / 1500, cwnd, in_flight, min_rtt (s), rtt (s)."""
    return (t["delivery_rate_Bps"] / 1500.0, t["cwnd"], t["in_flight"], t["min_rtt_us"] / 1e6, t["rtt_us"] / 1e6)
