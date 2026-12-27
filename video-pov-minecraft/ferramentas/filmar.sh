#!/bin/bash
# filmar.sh <pasta da cena> [quadros separados por vírgula]  -> <pasta>/quadros/*.png
cd "$(dirname "$0")/../gravador" && mkdir -p run && cp opcoes.txt run/options.txt && rm -rf run/saves
LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a -s "-screen 0 1080x1920x24" gradle runFilmar -Pcena="$1" -Pquadros="$2" 2>&1 | grep -E "\[pov\]|ERROR|Exception|Caused|FAILED|BUILD|What went|Could not|at br\.com"
