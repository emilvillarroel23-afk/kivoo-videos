#!/bin/bash
# Instala Qwen3-TTS (licencia Apache 2.0) en estudio/natural: voces naturales creadas desde una descripción
cd "$(dirname "$0")/natural" || exit 1
baja(){ m=$1; curl -s "https://huggingface.co/api/models/Qwen/$m" | python3 -I -c "import json,sys;[print(f['rfilename']) for f in json.load(sys.stdin)['siblings'] if not f['rfilename'].startswith('.')]" | while read -r f; do [ -s "$m/$f" ] || { mkdir -p "$m/$(dirname "$f")"; curl -sfL --retry 4 --retry-delay 20 -o "$m/$f" "https://huggingface.co/Qwen/$m/resolve/main/$f" || echo "FALLO $f"; }; done; echo "OK $m"; }
baja Qwen3-TTS-12Hz-1.7B-VoiceDesign & 
[ -x micromamba ] || { curl -sL -o micromamba https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-linux-64; chmod +x micromamba; }
[ -x env/bin/python ] || ./micromamba create -y -q -r "$PWD/mroot" -p "$PWD/env" -c conda-forge --override-channels python=3.11 'pytorch=2.10.*=cpu*' 'torchaudio=2.10.*=cpu*' librosa pysoundfile sox pip 'numpy<2.4' >/dev/null || echo FALLO env
env/bin/python -m pip install -q transformers==4.57.3 accelerate==1.12.0 onnxruntime einops sox && env/bin/python -m pip install -q --no-deps qwen-tts || echo FALLO pip
wait; baja Qwen3-TTS-12Hz-1.7B-Base; echo LISTO
