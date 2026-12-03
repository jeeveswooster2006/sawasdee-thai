#!/bin/bash
# add_sub.sh in.mp4 out.mp4 [short|long] [start_seconds]
# Overlays the Like / Subscribe / bell pop-up (PNG frames in fr/, 30 fps, 4.2 s).
D=$(cd "$(dirname "$0")" && pwd)
IN="$1"; OUT="$2"; MODE="${3:-short}"; ST="${4:-1.5}"
if [ "$MODE" = long ]; then F="scale=675:-1"; X=1225; Y=830; else F="null"; X=100; Y=1500; fi
ffmpeg -v error -y -i "$IN" -framerate 30 -itsoffset "$ST" -i "$D/fr/f%03d.png" \
 -filter_complex "[1:v]format=rgba,$F[o];[0:v][o]overlay=$X:$Y:eof_action=pass:format=auto[v]" \
 -map "[v]" -map 0:a? -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -c:a copy -movflags +faststart "$OUT"
