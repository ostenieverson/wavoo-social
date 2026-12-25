#!/bin/bash
# empacota_pc.sh PASTA_HISTORIA SAIDA.zip : gera a trilha e monta o pacote (~4 MB) que o PC renderiza (vai em D:\Source\reels-3d\fila\<slug>.zip)
# Texturas, fontes e marca nao vao no zip: o PC completa com as do projeto do Joel. Se a historia usar textura nova (fora de skill\motor\tex), acrescente-a ao zip.
set -e; R=$(realpath "$(dirname "$0")/.."); H=$(realpath "$1"); O=$(realpath -m "$2"); T=$(mktemp -d); mkdir -p "$(dirname "$O")"
cp -r "$H" "$T/historia"; cp -r "$R/motor3d/motor" "$R/motor3d/comum" "$R/motor3d/LICENSE" "$T/"; python3 "$R/motor3d/motor/som/som.py" "$T/historia" | tail -1
ffmpeg -y -v error -i "$T/historia/som/mix.wav" -sample_fmt s16 -compression_level 12 "$T/historia/som/mix.flac"
cd "$T"; rm -f "$O"; zip -qr -9 "$O" motor comum historia LICENSE -x "*__pycache__*" "historia/som/*.wav" "historia/voz.mp3" "motor/tex/*" "motor/passa/*" "motor/fontes/*" "comum/fontes/*" "comum/marca/*"
rm -rf "$T"; ls -la "$O"
