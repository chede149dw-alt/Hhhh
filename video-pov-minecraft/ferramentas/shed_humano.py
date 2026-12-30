"""Versões humanas do Shed a partir da skin dele (cabelão, olho amarelo e olho azul). Uso: shed_humano.py <pasta> -> humano1.png ... humano6.png, prontas para usar no jogo"""
import sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True); B = Image.open(R / 'cenas/voce/skin-antiga.png').convert('RGBA')
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); lum = lambda c: (c[0] * .3 + c[1] * .59 + c[2] * .11) / 255
def rampa(cs, u): u = min(.9999, max(0, u)) * (len(cs) - 1); i = int(u); a, b = hx(cs[i]), hx(cs[i + 1]); return tuple(round(x + (y - x) * (u - i)) for x, y in zip(a, b)) + (255,)
BRANCO, PRETO, CAST = ['#8f88a6', '#c6c0d6', '#eeecf6', '#ffffff'], ['#0e0c13', '#1d1a26', '#2f2b3b', '#4a4558'], ['#2c170d', '#4d2b18', '#75452a', '#a06a44']
CLARA, MOR, NEGRA = ['#c98f74', '#e6b395', '#f6cfb4', '#ffe0c9'], ['#96603f', '#bd8259', '#d69d73', '#e8b68d'], ['#5a3522', '#7a4b31', '#93603f', '#ab7650']
# pele, cabelo, mechas (None = sem marca), roupa: função que troca a cor
roupa0 = lambda c, x, y: c
def moletom(cor, cordao):
    def f(c, x, y):
        l = lum(c); torso = 20 <= y < 32 and 16 <= x < 40; braco = (20 <= y < 32 and 40 <= x < 56 or 52 <= y < 64 and 32 <= x < 48) or (16 <= y < 20 and 20 <= x < 36) or (16 <= y < 20 and 44 <= x < 48) or (48 <= y < 52 and 36 <= x < 40)
        if torso and 20 <= x < 28 and (x, y) in ((22, 22), (22, 23), (22, 24)): return hx('#ffd23a') if cordao else c
        if torso and 20 <= x < 28 and (x, y) in ((25, 22), (25, 23), (25, 24)): return hx('#4e8bf0') if cordao else c
        if torso or braco: return rampa(cor, .25 + .5 * (l * .5 + .12 * ((x * 7 + y * 3) % 5) / 4))[:3]
        return c
    return f
V = [('1', CLARA, BRANCO, None, roupa0), ('2', MOR, BRANCO, PRETO, roupa0), ('3', CLARA, PRETO, BRANCO, roupa0), ('4', MOR, CAST, None, roupa0), ('5', NEGRA, BRANCO, None, roupa0), ('6', CLARA, BRANCO, None, moletom(['#17151f', '#26232f', '#383444', '#4b465a'], 1))]
for n, pele, cab, mecha, roupa in V:
    im = B.copy()
    for x in range(64):
        for y in range(64):
            c = B.getpixel((x, y))
            if not c[3]: continue
            c = c[:3]; l = lum(c); cabeca = y < 16; chapeu = cabeca and x >= 32; frente = 9 <= x <= 14 and 11 <= y <= 15; sobre = 32 <= y < 48 and 16 <= x < 40
            maos = 40 <= x < 56 and 27 <= y < 32 or 48 <= x < 52 and 16 <= y < 20 or 32 <= x < 48 and 59 <= y < 64 or 40 <= x < 44 and 48 <= y < 52
            if frente or maos or 16 <= x < 24 and y < 8: k = rampa(pele, (l - .55) / .33)
            elif cabeca or sobre and l > .5: k = rampa(cab, (l - .55) / .42) if l > .5 else rampa(mecha, .2 + l * 1.6) if mecha else rampa(cab, .35 + .4 * ((x + y) % 3) / 2)
            elif (x, y) in ((23, 20), (24, 20)): k = rampa(pele, .4)
            else: k = tuple(roupa(c, x, y)) + (255,)
            im.putpixel((x, y), k)
    p = lambda x, y, c: im.putpixel((x, y), (hx(c) if isinstance(c, str) else c[:3]) + (255,)); s = lambda u: rampa(pele, u)
    for x in range(9, 15):
        for y in range(11, 16): p(x, y, s(.86 if 10 <= x <= 13 and y > 12 else .66))
    for x in (9, 10, 13, 14): p(x, 11, rampa(cab, .12) if cab is not BRANCO else hx('#6d6680'))
    for y, am, az in ((12, '#ffd83a', '#58a4ff'), (13, '#f2a71c', '#2f6fe0')): p(9, y, '#ffffff'); p(14, y, '#ffffff'); p(10, y, am); p(13, y, az)
    f_ = {'5': .02, '2': .07, '4': .07}.get(n, .16); m = tuple(int(a * (1 - f_) + b * f_) for a, b in zip(s(.5)[:3], (255, 60, 80))); p(9, 14, m); p(14, 14, m); b = tuple(int(a * .86 + c_ * .14) for a, c_ in zip(s(.05 if n in '245' else .25)[:3], (170, 50, 70))); p(11, 14, b); p(12, 14, b); p(11, 15, s(.95)); p(12, 15, s(.95))
    # cabelo mais comprido: duas mechas na frente e as costas cobertas
    for x0, pts in ((18, ((18, 36, 42), (19, 36, 44), (20, 36, 45), (21, 36, 41))), (0, ((26, 36, 41), (27, 36, 45), (28, 36, 44), (29, 36, 42))), (0, tuple((x, 36, 45 + (x * 5) % 3) for x in range(32, 40)))):
        for x, a, z in pts:
            for y in range(a, min(z, 48)): im.putpixel((x, y), rampa(cab, .97 - .035 * (y - a) - .26 * ((x * 5 + y // 5) % 4 == 0) - .10 * ((x + y // 3) % 3 == 0)))
    if mecha:
        for pts in (((20, 36), (20, 37), (19, 38), (19, 39), (19, 40), (18, 41)), ((27, 36), (27, 37), (28, 38), (28, 39), (28, 40), (29, 41)), ((33, 36), (33, 37), (33, 38), (34, 39), (34, 40), (34, 41), (34, 42), (35, 43)), ((37, 36), (37, 37), (37, 38), (36, 39), (36, 40), (36, 41))):
            for q, (x, y) in enumerate(pts): im.putpixel((x, y), rampa(mecha, .8 - .05 * q))
    im.save(OUT / f'humano{n}.png')
