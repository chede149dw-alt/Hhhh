"""Desenha skins de frente, de lado e de costas. Uso: ver_skin.py saida.png skin1.png skin2.png ..."""
import sys
from PIL import Image
def vista(arq, lado='f'):
    s = Image.open(arq).convert('RGBA'); k = s.width // 64; velha = s.height * 2 == s.width; im = Image.new('RGBA', (16 * k, 32 * k)); fino = not velha and s.crop((54 * k, 20 * k, 56 * k, 32 * k)).getextrema()[3][1] == 0; a = 3 if fino else 4
    def P(u, v, w, h, d, x, y): im.alpha_composite(s.crop((int(u + (d if lado == 'f' else 2 * d + w)) * k, (v + d) * k, int(u + (d if lado == 'f' else 2 * d + w) + w) * k, (v + d + h) * k)), (x * k, y * k))
    dr = lado == 'f'; L = [((0, 16, 4, 12, 4), 4 if dr else 8, 20), ((16, 48, 4, 12, 4) if not velha else (0, 16, 4, 12, 4), 8 if dr else 4, 20), ((16, 16, 8, 12, 4), 4, 8), ((40, 16, a, 12, 4), 4 - a if dr else 12, 8), ((32, 48, a, 12, 4) if not velha else (40, 16, a, 12, 4), 12 if dr else 4 - a, 8), ((0, 0, 8, 8, 8), 4, 0)]
    if not velha: L += [((0, 32, 4, 12, 4), 4 if dr else 8, 20), ((0, 48, 4, 12, 4), 8 if dr else 4, 20), ((16, 32, 8, 12, 4), 4, 8), ((40, 32, a, 12, 4), 4 - a if dr else 12, 8), ((48, 48, a, 12, 4), 12 if dr else 4 - a, 8)]
    L.append(((32, 0, 8, 8, 8), 4, 0))
    for q, x, y in L: P(*q, x, y)
    return im
if __name__ == '__main__':
    o, *f = sys.argv[1:]; im = Image.new('RGB', (560 * len(f), 540), '#8d99a8')
    for i, a in enumerate(f):
        for j, l in enumerate('ft'): q = vista(a, l).resize((256, 512), 0); im.paste(q, (i * 560 + 12 + j * 272, 14), q)
    im.save(o)
