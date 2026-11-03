/* I/O-only stand-in for Puffer's src/media-server/ws_client.hh (StanfordSNR/puffer@7694567, owner Q12 default).
 *
 * The ABR algorithms hold a const reference to their WebSocketClient and read from it only:
 * WebSocketClient::MAX_BUFFER_S, channel(), next_vts(), video_playback_buf(), tcp_info()
 * (puffer.cc:30-31,53,56,71; puffer_ttp.cc:135; mpc.cc:33,65,68,83; linear_bba.cc:21-28). This stand-in keeps those
 * accessors with upstream's signatures and holds the values the harness sets (setters with upstream's names,
 * ws_client.hh:101,107,119). MAX_BUFFER_S keeps upstream's value 15.0 (ws_client.hh:129), which is also the study's
 * buffer cap. TCPInfo is upstream's struct (src/net/socket.hh:81-88). No networking, no decision logic.
 * The extra standard headers below are the ones upstream's own include chain (socket.hh, server_message.hh, ...)
 * provides to the ABR .cc files (assert, fabs, SIZE_MAX, std::get, std::runtime_error), and the nlohmann alias
 * `json` that upstream's ws_client.hh brings in through server_message.hh:9,11 (puffer_ttp.cc:25 uses it). */
#ifndef WS_CLIENT_HH
#define WS_CLIENT_HH

#include <algorithm>
#include <cassert>
#include <climits>
#include <cmath>
#include <cstdint>
#include <memory>
#include <optional>
#include <stdexcept>
#include <string>
#include <tuple>

#include "channel.hh"
#include "json.hpp"
#include "media_formats.hh"
#include "yaml.hh"

using json = nlohmann::json;

struct TCPInfo
{
  uint32_t cwnd;      /* congestion window (packets) */
  uint32_t in_flight; /* packets "in flight" */
  uint32_t min_rtt;   /* minimum RTT in microsecond */
  uint32_t rtt;       /* RTT in microsecond */
  uint64_t delivery_rate;  /* bytes per second */
};

class WebSocketClient
{
public:
  WebSocketClient() = default;
  WebSocketClient(const WebSocketClient & other) = delete;
  const WebSocketClient & operator=(const WebSocketClient & other) = delete;

  std::shared_ptr<Channel> channel() const { return channel_; }
  std::optional<uint64_t> next_vts() const { return next_vts_; }
  double video_playback_buf() const { return video_playback_buf_; }
  std::optional<TCPInfo> tcp_info() const { return tcp_info_; }

  void set_channel(const std::shared_ptr<Channel> & channel) { channel_ = channel; }
  void set_next_vts(const uint64_t next_vts) { next_vts_ = next_vts; }
  void set_video_playback_buf(const double buf) { video_playback_buf_ = buf; }
  void set_tcp_info(const std::optional<TCPInfo> tcp_info) { tcp_info_ = tcp_info; }

  static constexpr double MAX_BUFFER_S = 15.0;  /* seconds */

private:
  std::shared_ptr<Channel> channel_ {};
  std::optional<uint64_t> next_vts_ {};
  double video_playback_buf_ {0};
  std::optional<TCPInfo> tcp_info_ {};
};

#endif /* WS_CLIENT_HH */
