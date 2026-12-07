#!/usr/bin/env bash
# Mix voice + music and join with the rendered video.
# Usage: bash finish.sh <folder> <TOTAL seconds> <Output_Name.mp4>
set -e
D="$1"; T="$2"; OUT="$3"; cd "$D"
[ -f music.wav ] || python3 music.py
FO=$(python3 -c "print($T-2)")
ffmpeg -v error -y -i vo/rec.mp3 -i music.wav -filter_complex \
"[0:a]highpass=f=80,acompressor=threshold=-20dB:ratio=2.5:attack=10:release=200,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=44100,pan=stereo|c0=c0|c1=c0,apad[v];[1:a]volume=0.2[m];[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:$T,afade=t=out:st=$FO:d=2[a]" \
-map "[a]" -c:a aac -b:a 192k mix.m4a
ffmpeg -v error -y -i video.mp4 -i mix.m4a -c copy -shortest -movflags +faststart "$OUT"
echo "done: $D/$OUT"
