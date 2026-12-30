"""Acabamento da foto de perfil: fundo levemente desfocado, contorno branco nos personagens, brilhinhos. Uso: foto_acabamento.py <fotos> <recortes> <quadro> <saida.png>"""
import sys, random, math
import numpy as np
from PIL import Image, ImageFilter, ImageChops, ImageDraw, ImageEnhance
ft, fr, k, saida = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
ab = lambda d, n: Image.open(f'{d}/quadros/{n:05d}.png').convert('RGB'); im = ab(ft, k); W = im.width
d = np.abs(np.array(ab(fr, k), 'i') - np.array(ab(fr, k + 150), 'i')).max(2) > 6; m = Image.fromarray((d * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))
# buraquinhos entre os bonecos viram parte do contorno só quando são pequenos
suave = m.filter(ImageFilter.GaussianBlur(.8)); larga = m.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 127 else 0).filter(ImageFilter.GaussianBlur(1.2))
f = ImageEnhance.Brightness(ImageEnhance.Color(im.filter(ImageFilter.GaussianBlur(5))).enhance(1.12)).enhance(1.10); som = Image.new('L', im.size); som.paste(larga.filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(v * .45)), (0, 14))
f = Image.composite(Image.new('RGB', im.size, (70, 20, 80)), f, som); r = random.Random(k); br = Image.new('RGB', im.size); q = ImageDraw.Draw(br)
for _ in range(64):
    a, R = r.uniform(0, 6.28), W * r.uniform(.24, .5); x, y, s = int(W / 2 + math.cos(a) * R), int(W / 2 + math.sin(a) * R), r.choice((4, 5, 6, 8, 11)); q.rectangle((x - s, y - s, x + s, y + s), fill=r.choice(('#ffffff', '#ffe3f3', '#fff2b8')))
f = ImageChops.screen(ImageChops.screen(f, br), br.filter(ImageFilter.GaussianBlur(16)))
p = ImageEnhance.Contrast(ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.13)).enhance(1.12)).enhance(1.04); o = Image.composite(Image.new('RGB', im.size, 'white'), f, larga); o = Image.composite(p, o, suave); o.save(saida)
