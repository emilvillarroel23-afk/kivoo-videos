#!/bin/bash
# ver3.sh DIR [tiempos] [ancho] [mosaico]: como ver.sh, para escenas 3D de bloques
cd "$(dirname "$0")"; rm -f $1/t[0-9]*.jpg; TS=${2:-$(python3 hoja.py $1)}; for i in 0 1 2 3; do L=$(echo $TS | tr , '\n' | awk "NR%4==$i" | paste -sd,); [ -n "$L" ] && timeout 100 node tres/render3.js $1 0 1 $L 2>&1 | head -8 & done; wait; ffmpeg -v error -y -pattern_type glob -i "$1/t*.jpg" -vf "scale=${3:-270}:-1,tile=${4:-8x4}" -frames:v 1 $1/sheet.png
