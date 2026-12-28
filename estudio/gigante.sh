#!/bin/bash
# gigante.sh ARCHIVO.wav...: voz de gigante (más lenta, más grave y con eco corto). Aplicar una sola vez a cada archivo de DIR/voces/
for f in "$@"; do r=$(ffprobe -v error -show_entries stream=sample_rate -of csv=p=0 "$f"); ffmpeg -nostdin -v error -y -i "$f" -af "asetrate=$r*0.88,aresample=$r,atempo=0.8,bass=g=5:f=110,aecho=0.9:0.75:55|110:0.22|0.1" "$f.t.wav" && mv "$f.t.wav" "$f"; done
