#!/bin/bash
# prova3d.sh PASTA_HISTORIA "A:70 B:290 C:380,460" SAIDA.jpg : quadros de prova em baixa resolução, lado a lado (~15 s por quadro)
H=$(realpath "$1"); O=$(realpath -m "$3"); T=$(mktemp -d); cd "$(dirname "$0")/../motor3d/motor" || exit 1; export CPU=1; I=(); mkdir -p "$T/k"
for x in $2; do c=${x%%:*}; q=${x##*:}
  python3 bl.py -b --factory-startup -P cena3.py -- "$H" "$c" "$T/$c" 32 4 "$q" > "$T/log_$c.txt" 2>&1
  grep -q Traceback "$T/log_$c.txt" && { echo "ERRO cenário $c"; tail -12 "$T/log_$c.txt"; }
  python3 compoe.py "$H" "$c" "$q" 0.6 "$T" "$T/k" 2 2>&1 | grep -vE "Fontconfig|^$|0 erros"; for f in "$T/k/$c"/q*.jpg; do [ -f "$f" ] && I+=(-i "$f"); done; done
n=$((${#I[@]}/2)); [ $n -eq 0 ] && exit 1; [ $n -eq 1 ] && { cp "${I[1]}" "$O"; exit; }
F=""; for ((i=0;i<n;i++)); do F+="[$i]scale=430:-1[s$i];"; done; for ((i=0;i<n;i++)); do F+="[s$i]"; done
ffmpeg -y -v error "${I[@]}" -filter_complex "${F}hstack=$n" "$O"; echo "ok: $O"; rm -rf "$T"
