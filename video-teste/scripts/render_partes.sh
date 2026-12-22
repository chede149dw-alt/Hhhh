#!/bin/bash
# Render paralelo em blocos: render_partes.sh <Composição> <total de quadros> <pasta de saída> <ID do trabalhador>
# Cada trabalhador pega o próximo bloco livre (trava por mkdir) e renderiza com o próprio navegador.
COMP=$1; N=$2; OUT=$3; ID=$4; P=${P:-300}
cd "$(dirname "$0")/.."
TMPB=${TMPB:-/tmp/remotion-trab}
export REMOTION_TMP=$TMPB/w$ID
mkdir -p "$REMOTION_TMP" "$OUT" "$OUT/.locks"
B=${CHROME:-/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell}
for ((a=0; a<N; a+=P)); do
  b=$((a+P-1)); if [ $b -ge $N ]; then b=$((N-1)); fi
  o=$OUT/p_$(printf %05d $a).mp4
  [ -f "$o" ] && continue
  mkdir "$OUT/.locks/$a" 2>/dev/null || continue
  echo "W$ID === $a-$b $(date +%T)"
  if npx remotion render src/index.ts $COMP "$o.tmp.mp4" --frames=$a-$b --gl=swangle --concurrency=1 --timeout=900000 --muted --crf=17 --browser-executable=$B --log=error; then
    mv "$o.tmp.mp4" "$o"; echo "W$ID ok $a $(date +%T)"
  else
    echo "W$ID FALHOU $a $(date +%T)"; rmdir "$OUT/.locks/$a"
  fi
done
echo "W$ID FIM $(date +%T)"
