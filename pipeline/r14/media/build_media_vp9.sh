#!/bin/sh
# VP9 variant of build_media.sh (fallback when the browser has no H.264): same source cut, same ladder widths/bitrates (Apple HLS
# authoring spec), same GOP (48 @ 24 fps -> 2-s segments), libvpx-vp9, fMP4 DASH (seg$Number$.m4s + init.mp4), VMAF per frame as build_media.sh.
# Needs OUT with src.mov and ff/bin/ffmpeg (from build_media.sh). Idempotent per rung.
set -e
OUT=${OUT:-/home/user/r14media}; cd $OUT; FF=$OUT/ff/bin/ffmpeg
LADDER="0:416:234:145 1:640:360:365 2:768:432:730 3:768:432:1100 4:960:540:2000 5:1280:720:3000 6:1280:720:4500 7:1920:1080:6000"
for r in $LADDER; do
  k=${r%%:*}; rest=${r#*:}; w=${rest%%:*}; rest=${rest#*:}; b=${rest#*:}
  [ -s v$k/done ] && continue
  mkdir -p v$k
  $FF -hide_banner -loglevel error -y -i src.mov -an -vf scale=$w:-2 -c:v libvpx-vp9 -b:v ${b}k -maxrate $((b*11/10))k -bufsize $((b*2))k \
      -g 48 -keyint_min 48 -auto-alt-ref 0 -deadline good -cpu-used 2 -row-mt 1 -threads 4 -tile-columns 2 -r 24 v$k/full.webm
  $FF -hide_banner -loglevel error -y -i v$k/full.webm -c copy -f dash -dash_segment_type mp4 -seg_duration 2 -use_template 1 -use_timeline 0 \
      -init_seg_name init.mp4 -media_seg_name 'seg$Number$.m4s' v$k/manifest.mpd
  $FF -hide_banner -loglevel error -i v$k/full.webm -i src.mov -lavfi \
      "[0:v]scale=1920:800:flags=bicubic,format=yuv420p,setpts=PTS-STARTPTS[d];[1:v]fps=24,format=yuv420p,setpts=PTS-STARTPTS[s];[d][s]libvmaf=model=version=vmaf_v0.6.1:log_fmt=json:log_path=v$k/vmaf.json:n_threads=4" -f null -
  rm -f v$k/full.webm; echo ok > v$k/done
done
echo "vp9 media built"
