#!/usr/bin/env bash
# Mix voice + music, then build the final video: channel intro + main video with watermark.
# Usage: bash finish.sh <folder> <TOTAL seconds> <Output_Name.mp4> [--no-intro]
# Uses assets/brand/intro.mp4 (already watermarked) and assets/brand/watermark.png (top-left, 36,124).
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(dirname "$HERE")"
D="$1"; T="$2"; OUT="$3"; NOINTRO="$4"; cd "$D"
[ -f music.wav ] || python3 music.py
FO=$(python3 -c "print($T-2)")
ffmpeg -v error -y -i vo/rec.mp3 -i music.wav -filter_complex \
"[0:a]highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=200,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=44100,pan=stereo|c0=c0|c1=c0,apad[v];[1:a]volume=0.2[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:$T,afade=t=out:st=$FO:d=2[a]" \
-map "[a]" -c:a aac -b:a 192k mix.m4a
ffmpeg -v error -y -i video.mp4 -i mix.m4a -c copy -shortest -movflags +faststart main.mp4
INTRO="$ROOT/assets/brand/intro.mp4"; WM="$ROOT/assets/brand/watermark.png"
if [ "$NOINTRO" = "--no-intro" ] || [ ! -f "$INTRO" ]; then
  ffmpeg -v error -y -i main.mp4 -i "$WM" -filter_complex "[0:v][1]overlay=36:124[v]" -map "[v]" -map 0:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT"
else
  ffmpeg -v error -y -i "$INTRO" -i main.mp4 -i "$WM" -filter_complex \
  "[0:v]fps=30,format=yuv420p,setsar=1[v0];[1:v]fps=30,format=yuv420p,setsar=1[m];[m][2]overlay=36:124[v1];[0:a]aresample=44100,aformat=channel_layouts=stereo[a0];[1:a]aresample=44100,aformat=channel_layouts=stereo[a1];[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
fi
echo "done: $D/$OUT"
