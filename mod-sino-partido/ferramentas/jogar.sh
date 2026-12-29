#!/bin/bash
# Uso: ferramentas/jogar.sh <roteiro> [segundos]  -> joga sozinho e tira fotos em run/fotos/screenshots
cd "$(dirname "$0")/.."
rm -rf run/fotos/saves
LIBGL_ALWAYS_SOFTWARE=1 timeout "${2:-240}" xvfb-run -a -s "-screen 0 1280x720x24" gradle runFotos -Proteiro="$1" $EXTRA --console=plain > "run/$1.log" 2>&1
