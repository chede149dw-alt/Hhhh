#!/bin/bash
# Uso: ferramentas/jogar.sh <roteiro> [segundos]  -> joga sozinho; log em run/<roteiro>.log e fotos em run/jogo_<roteiro>/screenshots
# Cada roteiro usa a própria pasta, então dá para rodar dois ao mesmo tempo.
cd "$(dirname "$0")/.."
P="jogo_${1//,/_}"; mkdir -p "run/$P"; rm -rf "run/$P/saves" "run/$P/screenshots"
[ -f "run/$P/options.txt" ] || cp run/fotos/options.txt "run/$P/" 2>/dev/null
LIBGL_ALWAYS_SOFTWARE=1 timeout "${2:-240}" xvfb-run -a -s "-screen 0 1280x720x24" gradle runFotos -Proteiro="$1" -Ppasta="$P" $EXTRA --console=plain > "run/$1.log" 2>&1
