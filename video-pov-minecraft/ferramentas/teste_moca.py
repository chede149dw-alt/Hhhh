#!/usr/bin/env python3
"""Teste sem voz: rosto, piscada, símbolos, placa e legenda da personagem do estilo novo. Uso: teste_moca.py <pasta>"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from estudio import *
from PIL import Image, ImageDraw, ImageFont
import bonecos, legenda
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True); DUR = 13.0; N = int(DUR * QPS); rnd = random.Random(4); som = Som(DUR)
# (quem, começo, fim, palavra) — sem voz: as bocas seguem as palavras
fala = lambda q, t, s, d=.24: [(q, t + i * d, t + (i + 1) * d, w) for i, w in enumerate(s.split())]
FALAS = fala('moca', .5, 'PARADO aí, forasteiro!', .34) + fala('moca', 2.2, 'Entrar custa DEZ diamantes.', .32) + fala('eu', 4.2, 'DEZ? Ele entrou de GRAÇA!', .27) + fala('moca', 6.2, 'Ele MORA aqui.', .3) + fala('moca', 7.2, 'Tu é PROBLEMA.', .32) + fala('eu', 8.7, 'Teu cabelo é BONITO.', .3) + fala('moca', 10.4, 'É... é só CABELO, tonto.', .3)
legenda.escrever(SAIDA, FALAS, dict(moca=('#7a3fb0', .83), eu=('#c22f2f', .72)))
def boca(t): return max([abs(math.sin((t - a) * math.pi / (b - a) * 2)) for q, a, b, _ in FALAS if q == 'moca' and a <= t < b] or [0])
PISCA = [1.62, 3.55, 5.1, 5.35, 7.05, 9.15]; FELIZ = [(3.05, 3.5)]                    # 3 quadros cada; olho fechado de satisfeita quando fala DEZ
def moca(t):
    b = boca(t); k = round(t * QPS); fech = any(round(p * QPS) <= k < round(p * QPS) + 3 for p in PISCA) or any(a <= t < c for a, c in FELIZ) or 11.3 < t < 11.9
    br = ch(t, (0, .7), (1.8, .4), (3, .2), (6.1, .2), (6.3, 1), (8.5, .9), (9.1, 0)); ver = ch(t, (0, 0), (9.0, 0), (9.6, .55), (10.6, 1)); es = ch(t, (4.4, 0), (4.6, .8), (5.6, .4), (6.1, 0), (8.9, 0), (9.05, 1), (10, .5), (10.5, 0))
    on = lambda c: E(1) if c else NADA; pe = dict(fechD=on(fech), fechE=on(fech), corD=on(ver > .15), corE=on(ver > .15), forteD=on(ver > .7), forteE=on(ver > .7), gota=E(1, dy=((t - 9.6) * .5 % 1) * 3) if t > 9.8 else NADA, boca=E(.3 + 1.5 * b + .7 * es * (b < .1), sx=.8 + .3 * b), sobD=E(1, rz=24 * br - 14 * ver, dy=.35 * br - .7 * es), sobE=E(1, rz=-24 * br + 14 * ver, dy=.35 * br - .7 * es), )
    for i in range(4): pe[f'ris{i}'] = on(ver > .85)
    cab = [ch(t, (0, -6), (1.8, 2), (2.6, 8), (4.2, -4), (6.2, 8), (8.6, -2), (9.4, 10), (10.4, 16), (13, 14)) - 9 + b * 3 + ruido(t, 1) * 1.6, ch(t, (0, 0), (6.1, 0), (6.35, -34), (7.0, -30), (7.2, 0), (9.3, 0), (9.9, 34), (11.2, 30), (12.2, 12)) + ruido(t, 2) * 3, ch(t, (0, 0), (.6, 9), (1.6, -7), (2.4, 9), (3.1, 13), (4.3, 0), (4.6, -11), (6.1, 0), (7.3, 11), (8.5, 0), (9.2, -9), (10.6, 12), (13, 8)) + math.sin(t * 6.4) * b * 4]
    d = [ch(t, (0, -30), (.45, -30), (.6, -96), (1.7, -90), (2.1, -38), (2.7, -38), (3.0, -120), (3.6, -110), (4.1, -44), (6.0, -44), (6.25, -84), (7.0, -80), (7.25, -92), (8.4, -84), (9.0, -20), (9.7, -128), (13, -124)) - b * 5, ch(t, (4.0, 0), (4.3, -28), (6, -28), (6.2, 0)), ch(t, (0, 6), (9.0, 6), (9.7, -26), (13, -26)) + (-22 * (6.2 < t < 7.05))]
    e = [ch(t, (0, -8), (1.8, -8), (2.2, -46), (3.8, -40), (4.1, -48), (6.0, -48), (6.4, -10), (13, -10)) - b * 4, ch(t, (4.0, 0), (4.3, 30), (6, 30), (6.2, 0)), -8 - ch(t, (6.2, 0), (6.6, 22), (8.6, 22), (9.2, 0))]
    x, z = ch(t, (0, 0), (9.2, 0), (9.8, .12)), ch(t, (0, 1.0), (.4, 1.0), (.75, .55), (6.9, .55), (7.3, .12), (8.6, .15), (9.3, .55)); return dict(p=[x, -60 + .05 * abs(math.sin(t * 9)) * suave(t, 8.95, 9.0) * (1 - suave(t, 9.3, 9.5)), z], giro=180 + ch(t, (9.1, 0), (9.8, -22), (11.4, -18)), cabeca=cab, direito=d, esquerdo=e, pernas=[0, 0], brilho=0, pecas=pe)
def simb(t, a):
    def s(q, a_, b_, lado, alt=1.98): u = 1 - math.exp(-(t - a_) * 11) * math.cos((t - a_) * 16) if a_ <= t < b_ else 0; u *= 1 - suave(t, b_ - .12, b_); return [0, 14 * math.sin(t * 3), 10 * math.sin(t * 5), 16 * lado, 24 - 16 * (alt + .03 * math.sin(t * 4)), 2.5, max(.005, u * .8), max(.005, u * .8), max(.005, u * .8)]
    return dict(p=a['p'], giro=180, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=dict(excl=s('e', 4.55, 5.8, .40), veia=s('v', 6.3, 8.4, .42), gota=s('g', 10.5, 12.8, -.42), cora=s('c', 9.05, 10.1, .42)))
def camera(t):
    v = ch(t, (4.2, 0), (4.5, 1), (5.5, 1), (5.9, 0)); c = [ruido(t, 11) * .03, -58.42 + ruido(t, 14) * .02 + .02 * math.sin(t * 6) * (t < 1), -2.0 + ch(t, (0, -1.5), (1.5, 0), (8.6, 0), (9.4, .3))]
    m = [.05 + 1.15 * v, -58.62 - .10 * v, .9 + 2.6 * v]; dx, dy, dz = (m[i] - c[i] for i in range(3))
    return [c[0], c[1] - 1.62, c[2], math.degrees(math.atan2(-dx, dz)) + ruido(t, 12) * .8, -math.degrees(math.atan2(dy, math.hypot(dx, dz))) + ruido(t, 13) * .6]
# placa com letra em relevo
def placa(linhas, arq):
    im = Image.new('RGBA', (512, 384)); d = ImageDraw.Draw(im)
    for i in range(6): d.rectangle((0, i * 64, 511, i * 64 + 61), fill=('#a87c4a', '#9c7142', '#b08350')[i % 3]); d.rectangle((0, i * 64 + 58, 511, i * 64 + 63), fill='#7a5630')
    d.rectangle((0, 0, 511, 383), outline='#6b4a28', width=14); im.save(SAIDA / f'{arq}_f.png')
    f = lambda n: ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), n)
    for suf, sombra in (('l', False), ('s', True)):
        im = Image.new('RGBA', (512, 384)); d = ImageDraw.Draw(im); d.fontmode = '1'
        for (s, c, n), y in zip(linhas, (105, 270)): d.text((256, y), s, font=f(n), anchor='mm', fill='#3a2412' if sombra else c, stroke_width=4, stroke_fill='#3a2412' if sombra else c)
        im.save(SAIDA / f'{arq}_{suf}.png')
placa([('ENTRAR: 0', '#ffffff', 84), ('TU: 10', '#ff5a4a', 128)], 'pl'); PX = (-.86, -57.22, 2.4)
imagens = [dict(arquivo='pl_f.png', p=list(PX), giro=0, larg=1.2, alt=.9, brilha=False)] + [dict(arquivo=f'pl_{"l" if i == 5 else "s"}.png', p=[PX[0], PX[1], PX[2] - .02 - i * .012], giro=0, larg=1.2, alt=.9, brilha=i == 5) for i in range(6)]
P = ['time set 3500', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}'); B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
F(-14, -60, 3, 14, -56, 3, 'stone_bricks'); F(-2, -60, 3, 2, -57, 3, 'air')
for x in range(-14, 15, 2): B(x, -55, 3, 'stone_brick_wall')
for x in (-3, 3): F(x - (x < 0), -60, 2, x + (x > 0), -54, 4, 'stone_bricks'); F(x - (x < 0), -53, 2, x + (x > 0), -53, 4, 'dark_oak_slab'); B(x, -56, 1, 'lantern[hanging=false]') if 0 else None
F(-2, -56, 3, 2, -55, 3, 'dark_oak_planks'); 
for x in (-2, 2): F(x, -60, 3, x, -57, 3, 'oak_log')
for x in (-4, 4): B(x, -56, 1, 'cyan_wall_banner[facing=north]')
F(-1, -61, -8, 1, -61, 22, 'dirt_path'); F(-13, -61, 12, 13, -61, 13, 'dirt_path')
for x, z, w in ((-9, 7, 'white_terracotta'), (5, 8, 'white_terracotta'), (-10, 15, 'yellow_terracotta'), (5, 16, 'white_terracotta')):
    F(x, -60, z, x + 5, -57, z + 4, w); F(x + 1, -60, z + 1, x + 4, -57, z + 3, 'air'); [F(a, -60, b, a, -57, b, 'oak_log') for a in (x, x + 5) for b in (z, z + 4)]; F(x + 2, -59, z, x + 3, -58, z, 'glass'); [F(x - 1, -56 + i, z - 1 + i, x + 6, -56 + i, z + 5 - i, ('spruce_planks', 'dark_oak_planks')[i % 2]) for i in range(3)]
for x, z in ((-12, 5), (12, 6), (-7, -5), (8, -4), (0, 25), (-14, 22), (13, 23)): P.append(f'place feature minecraft:{rnd.choice(["oak", "cherry", "birch"])} {x} -60 {z}')
for _ in range(90):
    x, z = rnd.randint(-13, 13), rnd.randint(-9, 1)
    if abs(x) > 1 and not (z > -2 and abs(x) < 4): P.append(f'execute if block {x} -60 {z} air run setblock {x} -60 {z} ' + rnd.choice(['short_grass', 'poppy', 'dandelion', 'azure_bluet', 'cornflower', 'short_grass']))
P += ['gamemode spectator @a', 'kill @e[type=item]']
def aldeao(t, x, z, g): return dict(p=[x, -60, z], giro=g, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas={})
quadros = []
for k in range(N):
    t = k / QPS; a = dict(moca=moca(t)); a['simb'] = simb(t, a['moca']); a['al1'] = aldeao(t, 1.3, linha(t, (0, -1.6), (6.5, 6.5)), 0); a['al2'] = aldeao(t, -3.0, 8.0, 150)
    quadros.append(dict(cam=r4(camera(t)), fov=56, corte=False, atores={n: limpa(v) for n, v in a.items()}, eventos=[], hora=3500))
at = dict(moca=dict(tipo='minecraft:zombie', visual=bonecos.moca(SAIDA, Path(__file__).resolve().parent.parent / 'cenas/moca/skin.png')), simb=dict(tipo='minecraft:zombie', visual=bonecos.simbolos(SAIDA)), al1=dict(tipo='minecraft:villager'), al2=dict(tipo='minecraft:villager'))
at['moca']['visual']['luz'] = 12
json.dump(dict(preparo=P, imagens=imagens, atores=at, quadros=quadros), open(SAIDA / 'cena.json', 'w')); (SAIDA / 'shader_opcoes.txt').write_text('')
som.trilhas['x'] = np.zeros_like(som.seco); som.seco += passa(som.g.normal(0, 1, len(som.n)), 'band', [160, 700]) * .004
for i, t in enumerate(np.arange(.2, DUR - .3, .27)):
    q = [0, 4, 7, 4, 9, 7, 4, None, 0, 5, 9, 5, 12, 9, 5, None][i % 16]
    if q is not None: som.pizz(t, 262 * 2 ** (q / 12), .05)
for t in (4.55, 6.3, 9.05, 10.5): som.do_jogo('random/pop', t, .12)
som.fecha(SAIDA / 'som.wav'); print(N, 'quadros')
