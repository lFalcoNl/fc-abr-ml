#!/bin/sh
# Real-world R14 media: Tears of Steel (Blender Foundation, CC-BY 3.0), 150 s excerpt from the official 1080p release,
# Apple HLS Authoring Spec ladder widths + bitrates; heights follow the film's 2.4:1 aspect (scale=W:-2)
# vmaf_v0.6.1) per frame vs the 1080p source, averaged per 2-s segment later. Idempotent; writes to $OUT.
set -e
OUT=${OUT:-/home/user/r14media}; mkdir -p $OUT; cd $OUT
FF_URL=https://github.com/BtbN/FFmpeg-Builds/releases/download/latest/ffmpeg-master-latest-linux64-gpl.tar.xz
SRC_URL=https://download.blender.org/demo/movies/ToS/tears_of_steel_1080p.mov.zip
START=${START:-300}; DUR=150
if [ ! -x ff/bin/ffmpeg ]; then curl -sSL -o ff.tar.xz $FF_URL; sha256sum ff.tar.xz > ff_archive.sha256; mkdir -p ff; tar -xJf ff.tar.xz -C ff --strip-components=1; rm ff.tar.xz; fi
FF=$OUT/ff/bin/ffmpeg; $FF -hide_banner -filters 2>/dev/null | grep -q libvmaf || { echo "no libvmaf"; exit 1; }
$FF -version | head -1 > ffmpeg.version
if [ ! -s src.mov ]; then
  curl -sSL -o tos.zip $SRC_URL; sha256sum tos.zip > tos_zip.sha256
  python3 -c "import zipfile;z=zipfile.ZipFile('tos.zip');n=[i for i in z.namelist() if i.endswith('.mov')][0];open('full.mov','wb').write(z.read(n))"
  rm tos.zip
  $FF -hide_banner -loglevel error -ss $START -t $DUR -i full.mov -an -c copy -y src.mov; rm full.mov
fi
sha256sum src.mov > src.sha256
LADDER="0:416:234:145 1:640:360:365 2:768:432:730 3:768:432:1100 4:960:540:2000 5:1280:720:3000 6:1280:720:4500 7:1920:1080:6000"
for r in $LADDER; do
  k=${r%%:*}; rest=${r#*:}; w=${rest%%:*}; rest=${rest#*:}; h=${rest%%:*}; b=${rest#*:}
  [ -s r$k/done ] && continue
  mkdir -p r$k
  $FF -hide_banner -loglevel error -y -i src.mov -an -vf scale=$w:-2 -c:v libx264 -preset slow -profile:v high \
      -b:v ${b}k -maxrate $((b*11/10))k -bufsize $((b*2))k -g 48 -keyint_min 48 -sc_threshold 0 -r 24 r$k/full.mp4
  $FF -hide_banner -loglevel error -y -i r$k/full.mp4 -c copy -f dash -seg_duration 2 -use_template 1 -use_timeline 0 \
      -init_seg_name init.mp4 -media_seg_name 'seg$Number$.m4s' r$k/manifest.mpd
  $FF -hide_banner -loglevel error -i r$k/full.mp4 -i src.mov -lavfi \
      "[0:v]scale=1920:800:flags=bicubic,format=yuv420p,setpts=PTS-STARTPTS[d];[1:v]fps=24,format=yuv420p,setpts=PTS-STARTPTS[s];[d][s]libvmaf=model=version=vmaf_v0.6.1:log_fmt=json:log_path=r$k/vmaf.json:n_threads=4" -f null -
  rm -f r$k/full.mp4; echo ok > r$k/done
done
echo "media built"
