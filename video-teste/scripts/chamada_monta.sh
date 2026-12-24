#!/bin/bash
# Junta as partes do filme 5 com o áudio e faz as conferências (quadros, volume, preto, congelado, silêncio) em paralelo.
set -e
cd "$(dirname "$0")/../out"
N=3389; P=120
: > chamada_partes/lista.txt
for ((a=0;a<N;a+=P)); do
  f=chamada_partes/p_$(printf %05d $a).mp4; q=$P; [ $((a+P)) -gt $N ] && q=$((N-a))
  n=$(ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$f" | tr -d ,)
  [ "$n" = "$q" ] || { echo "PARTE RUIM $f: $n de $q"; exit 1; }
  echo "file 'p_$(printf %05d $a).mp4'" >> chamada_partes/lista.txt
done
ffmpeg -v error -y -f concat -safe 0 -i chamada_partes/lista.txt -i ../public/chamada/filme_audio.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart chamada-filme.mp4
ffmpeg -v error -y -i chamada-filme.mp4 -vf scale=720:1280 -c:v libx264 -crf 23 -preset fast -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart chamada-filme-leve.mp4
ffprobe -v error -count_packets -show_entries stream=codec_name,nb_read_packets,duration,width,height -of csv=p=0 chamada-filme.mp4
ls -la chamada-filme*.mp4
ffmpeg -hide_banner -i chamada-filme.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | tail -14 | grep -E "I:|Peak:" &
ffmpeg -hide_banner -i chamada-filme.mp4 -vn -af silencedetect=noise=-45dB:d=0.6 -f null - 2>&1 | grep silence_ &
ffmpeg -hide_banner -i chamada-filme-leve.mp4 -an -vf "blackdetect=d=0.1:pix_th=0.08,freezedetect=n=0.0005:d=0.4" -f null - 2>&1 | grep -E "black_|freeze_" &
wait || true
echo conferido
