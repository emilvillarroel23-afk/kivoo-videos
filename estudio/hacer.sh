#!/bin/bash
# hacer.sh DIR SALIDA.mp4 : voz + música + fotogramas + video
set -e; cd "$(dirname "$0")"; D=$1; O=$(realpath -m "$2"); mkdir -p $D/f; rm -f $D/f/*.jpg
./ve/bin/python voz.py $D/guion.json $D; python3 mezcla.py $D
for i in 0 1 2 3; do node render.js $D $i 4 & done; wait
ffmpeg -v error -y -framerate 30 -i $D/f/%04d.jpg -i $D/a.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 18 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -shortest "$O"
