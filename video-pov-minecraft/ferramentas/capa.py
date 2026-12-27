#!/usr/bin/env python3
"""Capa 1080x1920 a partir de um quadro. Uso: capa.py <quadro.png> <saida.png> "linha 1" "linha 2" ..."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageEnhance, ImageFont
q, saida, *linhas = sys.argv[1:]
im = Image.open(q).convert('RGB')
im = im.crop((60, 215, 60 + 900, 215 + 1600)).resize((1080, 1920), Image.LANCZOS)     # tira a barra de itens
im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.12)).enhance(1.15)
d = ImageDraw.Draw(im)
fonte = str(Path(__file__).resolve().parents[2] / 'video-teste/public/fonts/inter-latin-800-normal.woff2')
y = 270
for i, l in enumerate(linhas):
    n = 150
    while d.textlength(l, font=ImageFont.truetype(fonte, n)) > 940: n -= 2
    d.text((540, y), l, font=ImageFont.truetype(fonte, n), fill='#FFD84A' if i == len(linhas) - 1 else 'white', anchor='mm', stroke_width=14, stroke_fill='black')
    y += int(n * 1.12)
im.save(saida)
