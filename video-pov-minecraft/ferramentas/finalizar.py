#!/usr/bin/env python3
"""Junta quadros + título fixo + som. Uso: finalizar.py <pasta da cena> <saida.mp4> "linha 1" "linha 2" """
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
pasta, saida, *linhas = sys.argv[1:]; pasta = Path(pasta)
fonte = Path(__file__).resolve().parents[2] / 'video-teste/public/fonts/inter-latin-800-normal.woff2'
t = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(t); f = ImageFont.truetype(str(fonte), 82)
for i, l in enumerate(linhas):
    d.text((540, 250 + i * 100), l, font=f, fill='white', anchor='mm', stroke_width=9, stroke_fill='black')
t.save(pasta / 'titulo.png')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', pasta / 'quadros/%05d.png', '-i', pasta / 'titulo.png', '-i', pasta / 'som.wav',
    '-filter_complex', '[0][1]overlay=format=auto,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[v];[2]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,pan=stereo|c0=c0|c1=c0[a]',
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '21', '-preset', 'medium', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', saida], check=True)
