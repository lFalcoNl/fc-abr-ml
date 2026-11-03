/* I/O-only stand-in for Puffer's src/media-server/channel.hh (StanfordSNR/puffer@7694567, owner Q12 default).
 *
 * Puffer's Channel mmaps encoded chunks and SSIM files from a media directory. The ABR algorithms only READ from it:
 * vformats(), vduration(), timescale(), vready_frontier(), vdata(ts), vssim(ts), vssim(format, ts)
 * (puffer.cc:53-58,62-68,82,88,96; mpc.cc:65-80,97,139-143; linear_bba.cc:24-30). This stand-in holds exactly the
 * values the harness hands it (the study's per-segment sizes and SSIM) and serves them with the upstream accessors'
 * signatures and semantics (std::map::at, i.e. throws for an unknown timestamp/format, as channel.cc:199-217).
 * It computes nothing and never alters a value. */
#ifndef CHANNEL_HH
#define CHANNEL_HH

#include <cstdint>
#include <map>
#include <memory>
#include <optional>
#include <string>
#include <tuple>
#include <vector>

#include "media_formats.hh"

using mmap_t = std::tuple<std::shared_ptr<char>, size_t>;

class Channel
{
public:
  Channel(const std::vector<VideoFormat> & vformats, unsigned int timescale, unsigned int vduration)
    : vformats_(vformats), timescale_(timescale), vduration_(vduration) {}

  const std::vector<VideoFormat> & vformats() const { return vformats_; }

  const std::map<VideoFormat, mmap_t> & vdata(const uint64_t ts) const { return vdata_.at(ts); }
  mmap_t vdata(const VideoFormat & format, const uint64_t ts) const { return vdata_.at(ts).at(format); }
  double vssim(const VideoFormat & format, const uint64_t ts) const { return vssim_.at(ts).at(format); }
  const std::map<VideoFormat, double> & vssim(const uint64_t ts) const { return vssim_.at(ts); }

  unsigned int timescale() const { return timescale_; }
  unsigned int vduration() const { return vduration_; }

  std::optional<uint64_t> vready_frontier() const { return vready_frontier_; }

  /* harness side (I/O): store one segment's size (bytes) and SSIM index per format */
  void set_segment(const uint64_t ts, const VideoFormat & vf, const size_t size_bytes, const double ssim)
  {
    vdata_[ts][vf] = mmap_t {nullptr, size_bytes};
    vssim_[ts][vf] = ssim;
  }
  void set_vready_frontier(const uint64_t ts) { vready_frontier_ = ts; }

private:
  std::vector<VideoFormat> vformats_ {};
  std::map<uint64_t, std::map<VideoFormat, mmap_t>> vdata_ {};
  std::map<uint64_t, std::map<VideoFormat, double>> vssim_ {};
  unsigned int timescale_ {};
  unsigned int vduration_ {};
  std::optional<uint64_t> vready_frontier_ {};
};

#endif /* CHANNEL_HH */
