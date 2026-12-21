#!/bin/bash
# uso: worker.sh ID  — pega blocos livres (trava por mkdir) e renderiza
ID=$1
cd /home/user/Hhhh/video-teste
export REMOTION_TMP=/tmp/claude-0/s/146029148161/scratchpad/rtmpw$ID
mkdir -p $REMOTION_TMP out/partes /tmp/claude-0/s/146029148161/scratchpad/locks
B=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
N=4971
for a in $(seq 600 300 4970); do
  b=$((a+299)); if [ $b -ge $N ]; then b=$((N-1)); fi
  o=out/partes/p_$(printf %05d $a).mp4
  [ -f "$o" ] && continue
  mkdir /tmp/claude-0/s/146029148161/scratchpad/locks/$a 2>/dev/null || continue
  echo "W$ID === $a-$b $(date +%T)"
  if npx remotion render src/index.ts BussolaFilme "$o.tmp.mp4" --frames=$a-$b --gl=swangle --concurrency=1 --timeout=900000 --muted --crf=17 --browser-executable=$B --log=error; then
    mv "$o.tmp.mp4" "$o"; echo "W$ID ok $a $(date +%T)"
  else
    echo "W$ID FALHOU $a $(date +%T)"; rmdir /tmp/claude-0/s/146029148161/scratchpad/locks/$a
  fi
done
echo "W$ID FIM $(date +%T)"
