#!/bin/bash
# Instala la voz de Kivoo (una vez por máquina)
set -e; cd "$(dirname "$0")"; mkdir -p voz_modelo
python3 -m venv ve && ./ve/bin/pip -q install "sherpa-onnx<1.13" numpy pyworld "setuptools<81"
[ -n "$(ls voz_modelo)" ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_MX-claude-high.tar.bz2 | tar xj -C voz_modelo
mkdir -p voz_grave
[ -n "$(ls voz_grave)" ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-es_ES-davefx-medium.tar.bz2 | tar xj -C voz_grave
# voces nuevas (ver voces.json)
for n in kokoro-multi-lang-v1_0 vits-piper-es_ES-sharvard-medium vits-piper-es_AR-daniela-high vits-piper-es_MX-ald-medium; do mkdir -p voces/$n; [ -n "$(ls voces/$n)" ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/$n.tar.bz2 | tar xj -C voces/$n; done
