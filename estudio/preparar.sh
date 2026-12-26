#!/bin/bash
# Instala la voz de Kivoo (una vez por máquina)
set -e; cd "$(dirname "$0")"; mkdir -p voz_modelo
python3 -m venv ve && ./ve/bin/pip -q install "sherpa-onnx<1.13" numpy
[ -n "$(ls voz_modelo)" ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_MX-claude-high.tar.bz2 | tar xj -C voz_modelo
mkdir -p voz_grave
[ -n "$(ls voz_grave)" ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_ES-davefx-medium.tar.bz2 | tar xj -C voz_grave
