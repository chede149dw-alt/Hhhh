#!/usr/bin/env python3
"""Junta quadros + título fixo + som. Uso: finalizar.py <pasta da cena> <saida.mp4> "linha 1" "linha 2" """
import os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
pasta, saida, *linhas = sys.argv[1:]; pasta = Path(pasta)
fonte = Path(__file__).resolve().parents[2] / 'video-teste/public/fonts/inter-latin-800-normal.woff2'
t = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(t); n = 82
linhas = [l for l in linhas if l]
while linhas and max(d.textlength(l, font=ImageFont.truetype(str(fonte), n)) for l in linhas) > 900: n -= 2     # nunca corta nas bordas
f = ImageFont.truetype(str(fonte), n)
for i, l in enumerate(linhas):
    d.text((540, 250 + i * 100), l, font=f, fill='white', anchor='mm', stroke_width=9, stroke_fill='black')
t.save(pasta / 'titulo.png')
# camadas.json (opcional): {"preto": [início, fim], "visor": início} põe um apagão e o visor.png por cima da cena
import json
cam = json.loads((pasta / 'camadas.json').read_text()) if (pasta / 'camadas.json').exists() else {}
from efeitos_quadro import assar
extra, filtro, base = [], '', '0'
for n in ('preto', 'preto2'):
    if n in cam: filtro += f"[{base}]drawbox=c=black:t=fill:enable='between(t,{cam[n][0]},{cam[n][1]})'[{n}];"; base = n
# "cor": filtro do ffmpeg para clarear ou corrigir a cor da cena
if 'cor' in cam: filtro += f"[{base}]{cam['cor']}[k];"; base = 'k'
# "brilho": força = halo em volta do que é muito claro
if 'brilho' in cam:
    filtro += (f"[{base}]format=gbrp,split[b1][b2];[b2]scale=270:480,lutrgb=r='clip((val-196)*4,0,255)':g='clip((val-196)*4,0,255)':b='clip((val-196)*4,0,255)',split[g1][g2];[g1]gblur=5[g1b];[g2]gblur=22[g2b];"
               f"[g1b][g2b]blend=all_mode=screen,scale=1080:1920,format=gbrp[g];[b1][g]blend=all_mode=screen:all_opacity={cam['brilho']}[h];"); base = 'h'
# "clarao": [[começo, sobe em, desce em, força], ...] = a tela estoura em branco
if 'clarao' in cam:
    e = '+'.join(f'{f}*min(1,max(0,(t-{a})/{s}))*max(0,1-max(0,t-{a + s})/{d})' for a, s, d, f in cam['clarao'])
    filtro += f"[{base}]eq=brightness='min(1,{e})':eval=frame[c];"; base = 'c'
# "pretos": [[começo, fim, escurece em, clareia em], ...] = apagão e luz piscando, por baixo da legenda
if 'pretos' in cam:
    e = '+'.join(f"min(1,max(0,(t-{a})/{max(s, .01)}))*min(1,max(0,1-(t-{b})/{max(d, .01)}))" for a, b, s, d in cam['pretos'])
    filtro += f"[{base}]eq=brightness='-min(1,{e})':contrast='1-.9*min(1,{e})':saturation='1-min(1,{e})':eval=frame[pt];"; base = 'pt'
if 'visor' in cam:
    extra = ['-loop', '1', '-framerate', '30', '-i', pasta / 'visor.png']
    filtro += f"[3]fps=30[vis];[{base}][vis]overlay=x=0:y='14*sin(t*2.1)':shortest=1:enable='gte(t,{cam['visor']})'[q];"; base = 'q'
# legenda.ass (opcional): palavra por palavra, feita por legenda.py
if (pasta / 'legenda.ass').exists(): filtro += f"[{base}]ass={pasta / 'legenda.ass'}:fontsdir={Path(__file__).resolve().parent / 'fontes'}[l];"; base = 'l'
# o som é tratado à parte: dentro do mesmo filtro, quando um quadro mudava de formato o ffmpeg recomeçava tudo e perdia segundos de áudio
if (pasta / 'musica.wav').exists():          # trilha em estéreo (trilha.py), já baixinha por baixo das falas
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', pasta / 'som.wav', '-i', pasta / 'musica.wav', '-filter_complex', '[0]pan=stereo|c0=c0|c1=c0[a];[a][1]amix=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', pasta / 'som_pronto.wav'], check=True)
else: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', pasta / 'som.wav', '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,pan=stereo|c0=c0|c1=c0', pasta / 'som_pronto.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', assar(pasta, cam) / '%05d.png', '-i', pasta / 'titulo.png', '-i', pasta / 'som_pronto.wav', *extra,
    '-filter_complex', filtro + f'[{base}][1]overlay=format=auto,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]',
    '-map', '[v]', '-map', '2:a', *(['-force_key_frames', os.environ['CORTES']] if os.environ.get('CORTES') else []), '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-t', str(len(list((pasta / 'quadros').glob('*.png'))) / 30), '-movflags', '+faststart', saida], check=True)

# confere: imagem e som inteiros e no lugar
from conferir_som import confere
confere(pasta / 'som.wav', saida)
