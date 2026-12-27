#!/bin/bash
# Instala OpenVoice V2 (licencia MIT) en estudio/clon para dar a la voz base el timbre del usuario (solo su propia voz, con su permiso)
set -e; cd "$(dirname "$0")"; mkdir -p clon/ck; cd clon
[ -d src ] || git clone -q --depth 1 https://github.com/myshell-ai/OpenVoice.git src
[ -x micromamba ] || { curl -sL -o micromamba https://github.com/mamba-org/micromamba-releases/releases/latest/download/micromamba-linux-64; chmod +x micromamba; }
[ -x env/bin/python ] || ./micromamba create -y -q -r "$PWD/mroot" -p "$PWD/env" -c conda-forge --override-channels python=3.11 'pytorch=*=cpu*' numpy scipy librosa pysoundfile unidecode inflect
for f in config.json checkpoint.pth; do [ -s ck/$f ] || curl -sfL -o ck/$f https://huggingface.co/myshell-ai/OpenVoiceV2/resolve/main/converter/$f; done
# uso: clon/env/bin/python clon.py voz_base.wav mi_voz/muestra.wav salida.wav
