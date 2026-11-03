/* puffer_adapter: the generic I/O adapter around Puffer's released ABR algorithms (design_default_pool.md section 3).
 *
 * It links the vendored, byte-identical StanfordSNR/puffer@7694567 files (src/abr/{abr_algo,linear_bba,mpc,puffer,
 * puffer_ttp}.cc, src/util/media_formats.cc) against the I/O-only stand-ins in include/ (ws_client.hh, channel.hh,
 * config.h). It constructs the algorithm exactly as Puffer's WebSocketClient::init_abr_algo does
 * (ws_client.cc:206-219: "linear_bba" -> LinearBBA, "mpc"/"robust_mpc" -> MPC, "puffer_ttp" -> PufferTTP), forwards
 * a delivered chunk exactly as WebSocketClient::video_chunk_acked does (ws_client.cc:110-125: Chunk{format, ssim, size,
 * trans_time, cwnd, in_flight, min_rtt, rtt, delivery_rate}), and a decision exactly as serve_video_to_client does
 * (ws_media_server.cc:116-123: set the TCP info, then select_video_format()). The answer is the index of the returned
 * format in vformats(), passed back unchanged. Nothing here clamps, edits or replaces a decision.
 *
 * Protocol: one JSON object per line on stdin, one JSON reply per line on stdout.
 *   {"cmd":"new","abr":"linear_bba|mpc|robust_mpc|puffer_ttp","config":{...abr_config...},
 *    "timescale":90000,"vduration":360360,"formats":["320x180-0",...],
 *    "sizes":[[bytes per format] per segment],"ssim":[[SSIM index per format] per segment],"inspect":false}
 *        -> {"ok":true}     (a new WebSocketClient + Channel + algorithm: one streaming session)
 *   {"cmd":"ack","rung":r,"ssim":s,"size":bytes,"trans_time_ms":t,"tcp":[cwnd,in_flight,min_rtt_us,rtt_us,rate_Bps]}
 *        -> {"ok":true}
 *   {"cmd":"decide","seg":k,"buffer_s":b,"tcp":[...] or null}
 *        -> {"rung":i}      (+ "q":[...] for puffer_ttp when "inspect" was set: Q-values read AFTER the decision)
 *   {"cmd":"step","ack":{...} or null,"decide":{...}} -> as decide (one round trip per chunk)
 *   {"cmd":"ping"} -> {"ok":true,"ttp":true|false}
 * Errors: {"error":"..."} (the session must then be recreated).
 *   puffer_adapter --selftest [model_dir]   decides on canned observations with all built algorithms, prints them.
 */
#include <cstdio>
#include <iostream>
#include <memory>
#include <string>
#include <vector>

#include "json.hpp"
#include "yaml-cpp/yaml.h"

#include "ws_client.hh"
#include "abr_algo.hh"
#include "linear_bba.hh"
#include "mpc.hh"
#ifdef PUFFER_SHIM_TTP
#include "puffer_ttp.hh"
#endif

using namespace std;
using json = nlohmann::json;

#ifdef PUFFER_SHIM_TTP
/* Read-only inspection for the parity report: Puffer's protected get_qvalue (puffer.cc:161-194) evaluated after
 * select_video_format() on the DP tables that round already filled (get_value only reads memoised entries,
 * puffer.cc:196-202). It never runs before or instead of the decision and never changes it. */
class InspectTTP : public PufferTTP
{
public:
  using PufferTTP::PufferTTP;
  vector<double> qvalues()
  {
    vector<double> q;
    for (size_t f = 0; f < num_formats_; f++) {
      q.push_back(is_ban_[1][f] ? NAN : get_qvalue(0, curr_buffer_, 0, f));
    }
    return q;
  }
};
#endif

struct Session
{
  unique_ptr<WebSocketClient> client {};
  shared_ptr<Channel> channel {};
  unique_ptr<ABRAlgo> algo {};
  string abr {};
  bool inspect {false};
};

static unique_ptr<ABRAlgo> make_algo(const WebSocketClient & c, const string & name, const YAML::Node & cfg,
                                     bool inspect)
{
  if (name == "linear_bba") return make_unique<LinearBBA>(c, name, cfg);
  if (name == "mpc") return make_unique<MPC>(c, name, cfg);
  if (name == "robust_mpc") return make_unique<MPC>(c, name, cfg);
#ifdef PUFFER_SHIM_TTP
  if (name == "puffer_ttp") {
    if (inspect) return make_unique<InspectTTP>(c, name, cfg);
    return make_unique<PufferTTP>(c, name, cfg);
  }
#else
  (void) inspect;
#endif
  throw runtime_error("abr not built into this adapter: " + name);
}

static optional<TCPInfo> tcp_from(const json & j)
{
  if (j.is_null()) return nullopt;
  return TCPInfo {j.at(0).get<uint32_t>(), j.at(1).get<uint32_t>(), j.at(2).get<uint32_t>(), j.at(3).get<uint32_t>(),
                  j.at(4).get<uint64_t>()};
}

static void cmd_new(Session & s, const json & j)
{
  vector<VideoFormat> vf;
  for (const auto & f : j.at("formats")) vf.emplace_back(f.get<string>());
  const unsigned int ts = j.at("timescale").get<unsigned int>(), dur = j.at("vduration").get<unsigned int>();
  auto ch = make_shared<Channel>(vf, ts, dur);
  const auto & sizes = j.at("sizes");
  const auto & ssim = j.at("ssim");
  if (sizes.size() != ssim.size() || sizes.empty()) throw runtime_error("sizes/ssim tables differ or are empty");
  for (size_t k = 0; k < sizes.size(); k++) {
    for (size_t r = 0; r < vf.size(); r++) {
      ch->set_segment(k * dur, vf[r], sizes.at(k).at(r).get<size_t>(), ssim.at(k).at(r).get<double>());
    }
  }
  ch->set_vready_frontier((sizes.size() - 1) * (uint64_t) dur);
  s.client = make_unique<WebSocketClient>();
  s.channel = ch;
  s.client->set_channel(ch);
  s.client->set_next_vts(0);
  s.abr = j.at("abr").get<string>();
  s.inspect = j.value("inspect", false);
  YAML::Node cfg = YAML::Load(j.value("config", json::object()).dump());
  s.algo = make_algo(*s.client, s.abr, cfg, s.inspect);
}

static void cmd_ack(Session & s, const json & a)
{
  const auto & vf = s.channel->vformats();
  /* upstream takes the chunk's TCP fields from the TCP info saved at its send (ws_client.cc:114-120) and fails
   * without one; linear_bba / mpc never read them, so for those an absent value is passed as zeros */
  const auto t = tcp_from(a.at("tcp"));
  if (!t && s.abr.rfind("puffer_ttp", 0) == 0) throw runtime_error("puffer_ttp ack needs the chunk's TCP info");
  const auto tcp = t.value_or(TCPInfo {0, 0, 0, 0, 0});
  s.algo->video_chunk_acked({vf.at(a.at("rung").get<size_t>()), a.at("ssim").get<double>(),
                             a.at("size").get<unsigned int>(), a.at("trans_time_ms").get<uint64_t>(),
                             tcp.cwnd, tcp.in_flight, tcp.min_rtt, tcp.rtt, tcp.delivery_rate});
}

static json cmd_decide(Session & s, const json & d)
{
  s.client->set_next_vts(d.at("seg").get<uint64_t>() * s.channel->vduration());
  s.client->set_video_playback_buf(d.at("buffer_s").get<double>());
  s.client->set_tcp_info(tcp_from(d.value("tcp", json())));
  const VideoFormat f = s.algo->select_video_format();
  const auto & vf = s.channel->vformats();
  json out;
  for (size_t i = 0; i < vf.size(); i++) {
    if (vf[i] == f) { out["rung"] = i; break; }
  }
  if (!out.contains("rung")) throw runtime_error("returned format not in vformats");
#ifdef PUFFER_SHIM_TTP
  if (s.inspect) {
    if (auto * t = dynamic_cast<InspectTTP *>(s.algo.get())) {
      json q = json::array();
      for (double v : t->qvalues()) q.push_back(std::isnan(v) ? json() : json(v));
      out["q"] = q;
    }
  }
#endif
  return out;
}

static json handle(Session & s, const json & j)
{
  const string cmd = j.at("cmd").get<string>();
  if (cmd == "ping") {
#ifdef PUFFER_SHIM_TTP
    return {{"ok", true}, {"ttp", true}};
#else
    return {{"ok", true}, {"ttp", false}};
#endif
  }
  if (cmd == "new") { cmd_new(s, j); return {{"ok", true}}; }
  if (!s.algo) throw runtime_error("no session: send new first");
  if (cmd == "ack") { cmd_ack(s, j); return {{"ok", true}}; }
  if (cmd == "decide") return cmd_decide(s, j);
  if (cmd == "step") {
    if (!j.at("ack").is_null()) cmd_ack(s, j.at("ack"));
    return cmd_decide(s, j.at("decide"));
  }
  throw runtime_error("unknown cmd " + cmd);
}

static int selftest(const string & model_dir)
{
  /* canned observation: 8 formats, 20 segments of 4.004 s, sizes/SSIM increasing with the rung */
  const int n_seg = 20;
  const vector<double> kbps {200, 400, 800, 1500, 3000, 6000, 10000, 16000};
  json formats = json::array(), sizes = json::array(), ssim = json::array();
  const vector<string> res {"320x180", "480x270", "640x360", "960x540", "1280x720", "1920x1080", "1920x1080",
                            "1920x1080"};
  for (size_t r = 0; r < kbps.size(); r++) formats.push_back(res[r] + "-" + to_string(r));
  for (int k = 0; k < n_seg; k++) {
    json zr = json::array(), sr = json::array();
    for (size_t r = 0; r < kbps.size(); r++) {
      zr.push_back((size_t) (kbps[r] * 4.004 * 1000 / 8 * (1.0 + 0.05 * ((k + r) % 3))));
      sr.push_back(0.93 + 0.008 * r);
    }
    sizes.push_back(zr);
    ssim.push_back(sr);
  }
  vector<string> algos {"linear_bba", "mpc", "robust_mpc"};
#ifdef PUFFER_SHIM_TTP
  algos.push_back("puffer_ttp");
#endif
  int bad = 0;
  for (const auto & a : algos) {
    Session s;
    json cfg = json::object();
    if (a == "puffer_ttp") cfg["model_dir"] = model_dir;
    handle(s, {{"cmd", "new"}, {"abr", a}, {"config", cfg}, {"timescale", 90000}, {"vduration", 360360},
               {"formats", formats}, {"sizes", sizes}, {"ssim", ssim}, {"inspect", a == "puffer_ttp"}});
    cout << a << ":";
    /* chunk 0 delivered at rung 0 in 1.2 s (the harness's chunk-0 rule), then decisions at three buffer levels */
    const json tcp = {200, 0, 40000, 60000, 1250000};
    json ack = {{"rung", 0}, {"ssim", 0.93}, {"size", sizes[0][0]}, {"trans_time_ms", 1200}, {"tcp", tcp}};
    for (int k = 1; k <= 3; k++) {
      json r = handle(s, {{"cmd", "step"}, {"ack", ack},
                          {"decide", {{"seg", k}, {"buffer_s", 2.0 + 5.0 * (k - 1)}, {"tcp", tcp}}}});
      const int rung = r.at("rung").get<int>();
      cout << " seg" << k << "->" << rung;
      if (r.contains("q")) cout << " q=" << r["q"].dump();
      if (rung < 0 || rung >= (int) kbps.size()) bad++;
      ack = {{"rung", rung}, {"ssim", ssim[k][rung]}, {"size", sizes[k][rung]}, {"trans_time_ms", 900}, {"tcp", tcp}};
    }
    cout << endl;
  }
  cout << (bad ? "SELFTEST FAIL" : "SELFTEST OK") << " (" << algos.size() << " algorithms)" << endl;
  return bad ? 1 : 0;
}

int main(int argc, char * argv[])
{
  ios::sync_with_stdio(false);
  if (argc >= 2 && string(argv[1]) == "--selftest") {
    try {
      return selftest(argc >= 3 ? argv[2] : "");
    } catch (const exception & e) {
      cout << "SELFTEST ERROR " << e.what() << endl;
      return 2;
    }
  }
  Session s;
  string line;
  while (getline(cin, line)) {
    if (line.empty()) continue;
    json out;
    try {
      out = handle(s, json::parse(line));
    } catch (const exception & e) {
      out = {{"error", e.what()}};
    }
    cout << out.dump() << '\n' << flush;
  }
  return 0;
}
