#!/bin/bash
# exportar.sh DIR SALIDA.mp4 : fotogramas ya hechos + audio -> MP4 (estilo ilustrado)
cd "$(dirname "$0")"; ffmpeg -v error -y -framerate 30 -i $1/f/%04d.jpg -i $1/a.wav -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -crf 26 -maxrate 6M -bufsize 12M -preset veryfast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart -shortest "$2"; ls -la "$2"
