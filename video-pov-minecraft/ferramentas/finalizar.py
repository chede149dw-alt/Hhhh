#!/usr/bin/env python3
"""Junta quadros + título fixo + som. Uso: finalizar.py <pasta da cena> <saida.mp4> "linha 1" "linha 2" """
import subprocess, sys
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
extra, filtro, base = [], '', '0'
if 'preto' in cam: filtro += f"[{base}]drawbox=c=black:t=fill:enable='between(t,{cam['preto'][0]},{cam['preto'][1]})'[p];"; base = 'p'
# "cor": filtro do ffmpeg para clarear ou corrigir a cor da cena
if 'cor' in cam: filtro += f"[{base}]{cam['cor']}[k];"; base = 'k'
# "trechos": [[início, fim, filtro], ...] = filtro só naquele pedaço (tem de aceitar enable). "linhas": [[início, fim], ...] = riscos de velocidade de anime
for a, b, q in cam.get('trechos', []):
    for i, um in enumerate(q.split(',')): filtro += f"[{base}]{um}{':' if '=' in um else '='}enable='between(t,{a},{b})'[u{base}{i}];"; base = f'u{base}{i}'
if 'linhas' in cam:
    import math, random
    e = '+'.join(f'between(t,{a},{b})' for a, b in cam['linhas'])
    for i in range(3):
        r = random.Random(i); im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im)
        for _ in range(95):
            a = r.uniform(0, 6.283); w = r.uniform(.004, .016); m = r.uniform(.78, 1.05); q = lambda ang, k: (540 + math.cos(ang) * 620 * k, 960 + math.sin(ang) * 1000 * k); d.polygon([q(a, m), q(a - w, 2.2), q(a + w, 2.2)], fill=(255, 255, 255, 215) if r.random() < .75 else (12, 12, 20, 200))
        im.save(pasta / f'linhas{i}.png'); filtro += f"movie={pasta / f'linhas{i}.png'}:loop=0,setpts=N/30/TB,format=rgba[mv{i}];[{base}][mv{i}]overlay=shortest=1:enable='({e})*eq(mod(floor(t*14),3),{i})'[w{i}];"; base = f'w{i}'
# "brilho": força = halo em volta do que é muito claro
if 'brilho' in cam:
    filtro += (f"[{base}]format=gbrp,split[b1][b2];[b2]scale=270:480,lutrgb=r='clip((val-196)*4,0,255)':g='clip((val-196)*4,0,255)':b='clip((val-196)*4,0,255)',split[g1][g2];[g1]gblur=5[g1b];[g2]gblur=22[g2b];"
               f"[g1b][g2b]blend=all_mode=screen,scale=1080:1920,format=gbrp[g];[b1][g]blend=all_mode=screen:all_opacity={cam['brilho']}[h];"); base = 'h'
# "clarao": [[começo, sobe em, desce em, força], ...] = a tela estoura em branco
if 'clarao' in cam:
    e = '+'.join(f'{f}*min(1,max(0,(t-{a})/{s}))*max(0,1-max(0,t-{a + s})/{d})' for a, s, d, f in cam['clarao'])
    filtro += f"[{base}]eq=brightness='min(1,{e})':eval=frame[c];"; base = 'c'
if 'visor' in cam:
    extra = ['-loop', '1', '-framerate', '30', '-i', pasta / 'visor.png']
    filtro += f"[3]fps=30[vis];[{base}][vis]overlay=x=0:y='14*sin(t*2.1)':shortest=1:enable='gte(t,{cam['visor']})'[q];"; base = 'q'
# legenda.ass (opcional): palavra por palavra, feita por legenda.py
if (pasta / 'legenda.ass').exists(): filtro += f"[{base}]ass={pasta / 'legenda.ass'}:fontsdir={Path(__file__).resolve().parent / 'fontes'}[l];"; base = 'l'
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', pasta / 'quadros/%05d.png', '-i', pasta / 'titulo.png', '-i', pasta / 'som.wav', *extra,
    '-filter_complex', filtro + f'[{base}][1]overlay=format=auto,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];[2]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,pan=stereo|c0=c0|c1=c0[a]',
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', saida], check=True)
