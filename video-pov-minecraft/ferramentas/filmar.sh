#!/bin/bash
# SHADER=1 na frente liga os shaders.
# filmar.sh <pasta da cena> [quadros separados por vírgula]  -> <pasta>/quadros/*.png
cd "${GRAV:-$(dirname "$0")/../gravador}" && mkdir -p run && cp opcoes.txt run/options.txt && rm -rf run/saves
[ -n "$LONGE" ] && sed -i "s/^renderDistance:.*/renderDistance:$LONGE/" run/options.txt      # LONGE=12: enxerga mais longe (mundo visto do alto)
if [ -d "$1/pacote" ]; then rm -rf run/resourcepacks/cena; mkdir -p run/resourcepacks; cp -r "$1/pacote" run/resourcepacks/cena; sed -i "/^resourcePacks:/d" run/options.txt; echo 'resourcePacks:["vanilla","fabric","file/cena"]' >> run/options.txt; fi      # texturas só desta cena
EXTRA=""; TELA=1080x1920; [ -n "$DEITADO" ] && TELA=1920x1080 && EXTRA="-Plargura=1920 -Paltura=1080"      # DEITADO=1: vídeo de YouTube
if [ -n "$SHADER" ]; then
  EXTRA="$EXTRA -Pshader=1"; mkdir -p run/shaderpacks run/config; cp baixados/ComplementaryReimagined.zip run/shaderpacks/
  printf 'enableShaders=true\nshaderPack=ComplementaryReimagined.zip\nmaxShadowRenderDistance=32\ndisableUpdateMessage=true\n' > run/config/iris.properties
  cat shader_opcoes.txt "$1/shader_opcoes.txt" > run/shaderpacks/ComplementaryReimagined.zip.txt 2>/dev/null   # a cena pode ter as suas
fi
# a nuvem troca de processador: cache de shader feito em outro derruba o jogo (erro 132). Um cache para cada modelo.
export MESA_SHADER_CACHE_DIR="$HOME/.cache/mesa_$(grep -m2 -E 'model name|^flags' /proc/cpuinfo | md5sum | cut -c1-8)"
LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a -s "-screen 0 ${TELA}x24" gradle runFilmar -Pcena="$1" -Pquadros="$2" $EXTRA 2>&1 | grep -E "\[pov\]|ERROR|Exception|Caused|FAILED|BUILD|What went|Could not|at br\.com"
