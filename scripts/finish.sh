#!/usr/bin/env bash
# Mix voice + music, add the watermark, and add the channel branding.
# Usage: bash finish.sh <folder> <TOTAL seconds> <Output_Name.mp4> [HOOK seconds | --intro | --no-intro]
#   HOOK seconds (Shorts, the default plan): the hook plays first, then the 3 s logo sting
#        (assets/brand/sting.mp4) is cut in at HOOK seconds, then the rest of the video.
#        Pick HOOK in the pause right after the hook sentence.
#   --intro    : full 26.5 s channel intro before the video (long YouTube videos, trailer).
#   --no-intro : no intro and no sting.
# Watermark assets/brand/watermark.png goes top-left (36,124) on the main video only
# (intro and sting already carry it).
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(dirname "$HERE")"
D="$1"; T="$2"; OUT="$3"; MODE="$4"; cd "$D"
[ -f music.wav ] || python3 music.py
FO=$(python3 -c "print($T-2)")
ffmpeg -v error -y -i vo/rec.mp3 -i music.wav -filter_complex \
"[0:a]highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=200,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=44100,pan=stereo|c0=c0|c1=c0,apad[v];[1:a]volume=0.2[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:$T,afade=t=out:st=$FO:d=2[a]" \
-map "[a]" -c:a aac -b:a 192k mix.m4a
ffmpeg -v error -y -i video.mp4 -i mix.m4a -c copy -shortest -movflags +faststart main.mp4
INTRO="$ROOT/assets/brand/intro.mp4"; STING="$ROOT/assets/brand/sting.mp4"; WM="$ROOT/assets/brand/watermark.png"
ENC="-c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart"
NV="fps=30,format=yuv420p,setsar=1"; NA="aresample=44100,aformat=channel_layouts=stereo"
if [ "$MODE" = "--no-intro" ]; then
  ffmpeg -v error -y -i main.mp4 -i "$WM" -filter_complex "[0:v][1]overlay=36:124[v]" -map "[v]" -map 0:a $ENC "$OUT"
elif [ "$MODE" = "--intro" ]; then
  ffmpeg -v error -y -i "$INTRO" -i main.mp4 -i "$WM" -filter_complex \
  "[0:v]$NV[v0];[1:v]$NV[m];[m][2]overlay=36:124[v1];[0:a]$NA[a0];[1:a]$NA[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" $ENC "$OUT"
else
  H="${MODE:-2.5}"
  ffmpeg -v error -y -i main.mp4 -i "$STING" -i "$WM" -filter_complex \
  "[0:v]$NV,split[m1][m2];[m1]trim=0:$H,setpts=PTS-STARTPTS[h0];[m2]trim=start=$H,setpts=PTS-STARTPTS[r0];\
[h0][2]overlay=36:124[h];[r0][2]overlay=36:124[r];[1:v]$NV[s];\
[0:a]$NA,asplit[x1][x2];[x1]atrim=0:$H,asetpts=PTS-STARTPTS,afade=t=out:st=$(python3 -c "print(max($H-0.15,0))"):d=0.15[ha];\
[x2]atrim=start=$H,asetpts=PTS-STARTPTS,afade=t=in:d=0.3[ra];[1:a]$NA[sa];\
[h][ha][s][sa][r][ra]concat=n=3:v=1:a=1[v][a]" -map "[v]" -map "[a]" $ENC "$OUT"
fi
echo "done: $D/$OUT"
