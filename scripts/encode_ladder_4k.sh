#!/bin/bash
# Encode an 8-rung HLS ladder spanning 144p -> 2160p(4K) from the REAL 4K source
# backend/hls/masterUSA.mp4 (3840x2160 H.264 ~30fps). H.264 throughout (HLS.js/MSE
# compatible). True CBR per rung so segment size == ladder bitrate (accurate ABR/QoE
# download-time simulation). Segments are key-frame aligned across renditions (time-based
# forced keyframes) for clean ABR switching.
# Output: backend/hls_v2_4k/  (does NOT touch the working backend/hls until verified)
set -e
cd "$(dirname "$0")/.."
SRC=backend/hls/masterUSA.mp4
OUT=backend/hls_v2_4k
DUR=240          # seconds used (>= 2x the 120s playback for buffer-ahead margin)
SEG=4            # segment duration (s); keyframes forced every SEG seconds
mkdir -p "$OUT"
[ -f "$SRC" ] || { echo "SOURCE MISSING: $SRC"; exit 1; }
echo "source: $(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$SRC") , first ${DUR}s"

# name res            kbps   label   codec(avc1)
LADDER=(
 "v0 256x144   200    144p   avc1.42c015"
 "v1 426x240   400    240p   avc1.42c01e"
 "v2 640x360   800    360p   avc1.4d401e"
 "v3 854x480   1500   480p   avc1.4d401f"
 "v4 1280x720  3000   720p   avc1.4d4020"
 "v5 1920x1080 6000   1080p  avc1.640028"
 "v6 2560x1440 10000  1440p  avc1.640032"
 "v7 3840x2160 16000  2160p  avc1.640033"
)

echo "[1/2] encoding 8 renditions (CBR) ..."
for row in "${LADDER[@]}"; do
  set -- $row; name=$1; res=$2; br=$3; label=$4
  mkdir -p "$OUT/$name"
  ffmpeg -y -v error -t "$DUR" -i "$SRC" \
    -vf "scale=${res/x/:}:flags=lanczos,format=yuv420p" \
    -c:v libx264 -preset veryfast \
    -b:v "${br}k" -minrate "${br}k" -maxrate "${br}k" -bufsize "$((br*2))k" \
    -x264-params "nal-hrd=cbr:force-cfr=1:keyint=120:min-keyint=120:scenecut=0" \
    -force_key_frames "expr:gte(t,n_forced*$SEG)" -an \
    -hls_time "$SEG" -hls_playlist_type vod \
    -hls_segment_filename "$OUT/$name/segment_%03d.ts" "$OUT/$name/index.m3u8"
  nseg=$(ls "$OUT/$name"/*.ts 2>/dev/null | wc -l | tr -d ' ')
  actual=$(ffprobe -v error -select_streams v:0 -show_entries format=bit_rate -of csv=p=0 "$OUT/$name/index.m3u8" 2>/dev/null || echo "?")
  echo "    $label ($res @ ${br}k): $nseg segments, $(du -sh "$OUT/$name" | cut -f1), measured_brate=${actual}"
done

echo "[2/2] master.m3u8 ..."
{
  echo "#EXTM3U"
  echo "#EXT-X-VERSION:3"
  for row in "${LADDER[@]}"; do
    set -- $row; name=$1; res=$2; br=$3; label=$4; codec=$5
    bw=$((br*1000)); avg=$((br*1000*92/100))
    echo "#EXT-X-STREAM-INF:BANDWIDTH=${bw},AVERAGE-BANDWIDTH=${avg},RESOLUTION=${res},CODECS=\"${codec}\""
    echo "${name}/index.m3u8"
  done
} > "$OUT/master.m3u8"

echo "DONE. ladder 144p(200k)..2160p/4K(16000k) from masterUSA.mp4. master at $OUT/master.m3u8"
du -sh "$OUT"
