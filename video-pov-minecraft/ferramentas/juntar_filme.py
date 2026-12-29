#!/usr/bin/env python3
"""Emenda os capítulos no filme completo, sem perder qualidade: a imagem é copiada, só o som é refeito numa faixa contínua (sem estalo na emenda).
Uso: juntar_filme.py <saida.mp4> <cap1.mp4> <cap2.mp4> ..."""
import subprocess, sys, tempfile
from pathlib import Path
saida, caps = sys.argv[1], [Path(p).resolve() for p in sys.argv[2:]]
info = lambda p: [x.split(',') for x in subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=codec_name,width,height,r_frame_rate,nb_frames', '-of', 'csv=p=0', p], text=True).split()][0]
I = [info(p) for p in caps]; assert len({tuple(i[:4]) for i in I}) == 1, f'capítulos com formatos diferentes: {I}'
with tempfile.TemporaryDirectory(dir=Path(saida).resolve().parent) as d:
    l = Path(d) / 'l.txt'; l.write_text(''.join(f"file '{p}'\n" for p in caps)); ent = [x for p in caps for x in ('-i', p)]
    f = ''.join(f"[{k}:a]aresample=48000,apad,atrim=0:{int(i[4]) / 30:.5f},afade=t=in:d=0.02,afade=t=out:st={int(i[4]) / 30 - .05:.5f}:d=0.05,asetpts=N/SR/TB[a{k}];" for k, i in enumerate(I)) + ''.join(f'[a{k}]' for k in range(len(I))) + f'concat=n={len(I)}:v=0:a=1[a]'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', *ent, '-f', 'concat', '-safe', '0', '-i', l, '-filter_complex', f, '-map', f'{len(caps)}:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', saida], check=True)
t = 0
for p, i in zip(caps, I): print(f'{int(t // 60)}:{int(t % 60):02d} {p.stem}'); t += int(i[4]) / 30
print(f'total {int(t // 60)}:{int(t % 60):02d}; quadros {sum(int(i[4]) for i in I)} / {info(saida)[4]}')
