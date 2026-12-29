#!/usr/bin/env python3
"""Monta um capítulo do longa (1920x1080): cor de cinema por cena, brilho, vinheta, barras, legendas e letreiros.
Uso: finalizar_filme.py <pasta> <saida.mp4>. Em camadas.json: "cores": [[a, b, filtro], ...], "clarao", "pretos": [[a, b, entra, sai], ...]"""
import json, subprocess, sys
from pathlib import Path
from efeitos_quadro import assar
P, saida = Path(sys.argv[1]), sys.argv[2]; c = json.loads((P / 'camadas.json').read_text()); N = len(list((P / 'quadros').glob('*.png'))); F = Path(__file__).resolve().parent / 'fontes'
f = "[0]format=gbrp"
for a, b, q in c.get('cores', []): f += ',' + ','.join(f"{x}{':' if '=' in x else '='}enable='between(t,{a},{b - .001})'" for x in q.split('|'))
f += (f",format=gbrp,split[b1][b2];[b2]scale=480:270,format=gbrp,lutrgb=r='clip((val-188)*4,0,255)':g='clip((val-188)*4,0,255)':b='clip((val-188)*4,0,255)',split[g1][g2];[g1]gblur=5,format=gbrp[g1b];[g2]gblur=26,format=gbrp[g2b];[g1b][g2b]blend=all_mode=screen,scale=1920:1080,format=gbrp[g];[b1][g]blend=all_mode=screen:all_opacity={c.get('brilho', .5)}"
      ",format=gbrp,vignette=PI/7,format=gbrp")       # tudo em RGB: em YUV a mistura mancha as cores
if c.get('clarao'): e = '+'.join(f'{q}*min(1,max(0,(t-{a})/{s}))*max(0,1-max(0,t-{a + s})/{d})' for a, s, d, q in c['clarao']); f += f",eq=brightness='min(1,{e})':eval=frame"
for a, b, e, s in c.get('pretos', []):
    if b > N / 30 - 1.2: b = N / 30 + 9        # o preto do fim fica até a emenda com o próximo capítulo
    if a >= 0: f += f",fade=t=out:st={a}:d={e}:enable='between(t,{a},{b})'"      # começo negativo = o vídeo já abre no preto
    f += f",fade=t=in:st={b}:d={s}:enable='between(t,{b},{b + s})'"
f += f",drawbox=y=0:h=66:w=iw:c=black:t=fill,drawbox=y=ih-66:h=66:w=iw:c=black:t=fill,ass={P / 'legenda.ass'}:fontsdir={F},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v]"
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', P / 'som.wav', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=13,aresample=48000,pan=stereo|c0=c0|c1=c0', P / 'som_pronto.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', assar(P, c) / '%05d.png', '-i', P / 'som_pronto.wav', '-filter_complex', f, '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-crf', str(c.get('crf', 21)), '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-t', str(N / 30), '-movflags', '+faststart', saida], check=True)
from conferir_som import confere
confere(P / 'som.wav', saida)
