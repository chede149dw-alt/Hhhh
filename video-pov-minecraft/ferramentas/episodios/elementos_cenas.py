"""Três quadros de cinema do longa: os 97 bolos, o abraço dos irmãos e o Juca com a água da cidade"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('elementos', sys.argv[1], 6.0, 5); ep.som.trilhas['nada'] = np.zeros_like(ep.som.seco); SK = RAIZ / 'cenas/elementos/skins'; FO, AG, ZF = 8.5, -43.5, -46
ep.hora = [(0, 23330), (1.99, 23330), (2, 18000), (3.99, 18000), (4, 12950)]
ep.plano(0, 2, [(0, (-1.6, -57.9, 1.0)), (2, (-1.4, -57.9, .95))], (12, -59.3, -.2), 47, .3)
ep.plano(2, 4, [(2, (FO + .3, -58.8, ZF - 3.2)), (4, (FO + .2, -58.8, ZF - 3.0))], (FO, -58.7, ZF + 1), 40, .3)
ep.plano(4, 9, [(4, (AG + .5, -59.6, -4.6)), (6, (AG + .4, -59.6, -4.4))], (AG + .5, -57.5, 3), 62, .3)
GESTOS.update(ombro_=lambda t: ([-20, 0, 8], [-46, 0, -74]), caido=lambda t: ([-6, 0, 5], [-6, 0, -5]), abr=lambda t: ([-74, -34, 0], [-74, 34, 0]), solto_=lambda t: ([-30, -30, 0], [-30, 30, 0]), segura_peixe=lambda t: ([-62, -30, 0], [-62, 30, 0]))
sh = ep.ator('shed', bonecos.voce_novo(ep.saida, SK / 'shed.png')); sh.visual['luz'] = 9; sh.onde = [(0, (3.6, 0, -.85)), (1.99, (3.6, 0, -.85)), (2, (FO - 1.7, 0, ZF + 1.9)), (9, (FO - 1.7, 0, ZF + 1.9))]; sh.giro = [(0, 270), (1.99, 270), (2, 205)]; sh.olha = [(0, (16, -10)), (2, (6, 0))]; sh.gestos = [(-1, 9, 'caido')]; sh.vivo = [(0, 4)]
mel = ep.ator('mel', bonecos.moca(ep.saida, SK / 'mel.png'), fase=.5); mel.visual['luz'] = 13; mel.vivo = [(2, 4)]; mel.onde = [(0, (FO + .40, 0, ZF + .5))]; mel.giro = [(0, 176)]; mel.gestos = [(-1, 9, 'ombro_')]; mel.olha = [(0, (6, 26))]; mel.inclina = [(0, 5)]; mel.feliz = [(0, 9)]; mel.triste = [(0, .7)]
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, SK / 'juca.png'), fase=1.); ju.visual['luz'] = 13; ju.vivo = [(2, 9)]; ju.onde = [(0, (FO - .40, 0, ZF + .5)), (3.99, (FO - .40, 0, ZF + .5)), (4, (AG, .55, .2)), (9, (AG, .55, .2))]; ju.giro = [(0, 184), (3.99, 184), (4, 180)]; ju.gestos = [(-1, 3.95, 'caido'), (4.05, 9, 'segura_peixe')]; ju.olha = [(0, (24, -10)), (3.99, (24, -10)), (4, (-6, 0))]; ju.triste = [(0, 1), (3.99, 1), (4, 0)]; ju.bravo = [(0, 0), (3.99, 0), (4, 1)]; ju.espanto = [(0, .3), (3.99, .2), (4, .5)]
def grita(t, k, r):
    if t >= 4: r['pecas']['boca'] = E(1.5, sx=1.15); r['pernas'] = [8, -8]
ju.extra = grita
for n, sk, x, z, g in (('nina', 'nina', FO + 2.0, ZF + 2.3, 160), ('teo', 'explorador', FO + 1.3, ZF + 3.2, 176), ('deco', 'deco', FO - 2.6, ZF + 3.0, 186)):
    im = bonecos.Image.open(SK / f'{sk}.png').convert('RGBA'); q = im.resize((64, 64 * im.height // im.width), 0); base = bonecos.Image.new('RGBA', (64, 64)); base.paste(q, (0, 0))
    if q.height == 32: base.paste(q.crop((0, 16, 16, 32)), (16, 48)); base.paste(q.crop((40, 16, 56, 32)), (32, 48))
    t_ = bonecos.Tela(90); t_.im.paste(base, (0, 0)); v = t_.salvar(ep.saida, n); v['luz'] = 11; v['fino'] = base.crop((54, 20, 56, 32)).getextrema()[3][1] == 0; ep.objeto(n, v, lambda t, k, x=x, z=z, g=g: dict(parado((x, -60, z), g), direito=[-8, 0, 5], esquerdo=[-8, 0, -5], cabeca=[6, 0, 0]) if 2 <= t < 4 else None)
RV = bonecos.rei(ep.saida, SK / 'rei.png'); RV['luz'] = 15; ep.objeto('rei', RV, lambda t, k: dict(parado((AG + 3.3, -55.6, 9.5), 196, dict({n: E(1) for n in ('olD', 'olE', 'boca', 'aro')}, **{f'ca{i}': E(1, rx=26 + 8 * S(t * 3 + i), rz=(i - 2) * -8) for i in range(5)})), direito=[-30, 0, 56], esquerdo=[-30, 0, -56], cabeca=[16, 0, 0]) if t >= 4 else None)
aura(ep, 'cinza', '#ffffff', '#6a6a78', lambda t: (AG + 3.3, -55.9, 9.9), lambda t: 1.3 if t >= 4 else 0, tam=1.7, raios=False)
# ---- água: três fitas subindo em espiral, gotas grandes e o anel no chão
AZ = bonecos.item_solto(ep.saida, 'agua1', 'minecraft:light_blue_stained_glass'); AZ2 = bonecos.item_solto(ep.saida, 'agua2', 'minecraft:blue_stained_glass'); GE = bonecos.item_solto(ep.saida, 'agua3', 'minecraft:blue_ice')
def fita(f0, r0, passo, n, tam):
    def f(t, k):
        if t < 4: return None
        pe = {}
        for i in range(n): u = i / n; a = f0 + u * 7.5 + t * 1.6; R = r0 + 1.9 * u; q = tam * (.55 + .8 * math.sin(math.pi * min(1, u * 1.05))); pe[f'g{i}'] = peca_em(math.cos(a) * R, .15 + passo * u, math.sin(a) * R, q, q * .8, q, 12, math.degrees(-a), 14 * S(i))
        return parado((AG, -60, .4), 0, pe, .55)
    return f
for i in range(3): ep.objeto(f'fa{i}', dict(AZ, luz=15), fita(i * 2.094, 1.5, 7.2, 60, .62)); ep.objeto(f'fb{i}', dict(AZ2, luz=15), fita(i * 2.094 + .25, 1.6, 6.8, 46, .5))
def gotas(t, k):
    if t < 4: return None
    r = random.Random(6); return parado((AG, -60, 1), 0, {f'g{i}': peca_em((q := r.uniform(1.6, 7)) * math.cos(w := r.uniform(0, 6.28)), r.uniform(.2, 8) + .1 * S(t * 2 + i), q * math.sin(w), *[(z := r.uniform(.08, .26))] * 3, r.uniform(0, 90), t * 40 + i * 50, 0) for i in range(80)}, .7)
ep.objeto('gotas', dict(AZ, luz=15), gotas); aura(ep, 'mar', '#a8ecff', '#2a7cf0', lambda t: (AG, -59.45, .3), lambda t: 1.1 if t >= 4 else 0, ondas=[4.0 + i * .7 for i in range(3)], tam=1.05, raios=False)
CV = bonecos.cleber(ep.saida); CV['luz'] = 15; ep.objeto('cleber', CV, lambda t, k: parado((AG, -59.02, -.28), 182, dict(balde=E(1), peixe=E(1, rz=14, dy=1), sD=E(1, rz=-14), sE=E(1, rz=14), oD=E(.3, sx=1), oE=E(.3, sx=1))) if t >= 4 else None)
CV2 = {**CV}
# ---- pedras da Mel caindo devagar
ep.objeto('pedras', dict(bonecos.item_solto(ep.saida, 'pedras', 'minecraft:cobblestone'), luz=10), lambda t, k: parado((FO, -60, ZF + 1.4), 0, {f'g{i}': peca_em(math.cos(i * 2.4) * (1.9 + .2 * (i % 4)), .5 + .22 * i, math.sin(i * 2.4) * (1.7 + .2 * (i % 3)), *[.12 + .07 * (i % 3)] * 3, i * 40, i * 77 + t * 20, 20 * i) for i in range(13)}) if 2 <= t < 4 else None)
r0 = ep.r
for i in range(180):
    t = i / 30
    if t < 2: ep.ev(t, *[f'particula {"white_ash" if j % 3 else "ash"} {r0.uniform(1, 16):.2f} {r0.uniform(-59.5, -55):.2f} {r0.uniform(-5, 5):.2f} 0 0 0' for j in range(9)])
    elif t < 4: i % 5 == 0 and ep.ev(t, f'particula {"flame" if i % 2 else "small_flame"} {FO + r0.uniform(-3, 3):.2f} {r0.uniform(-59.5, -57):.2f} {ZF + r0.uniform(1.5, 4):.2f} 0 .02 0', f'particula white_ash {FO + r0.uniform(-3, 3):.2f} -57 {ZF + r0.uniform(-2, 3):.2f} 0 0 0')
    else: ep.ev(t, *[f'particula ash {AG + r0.uniform(-8, 8):.2f} {r0.uniform(-59, -52):.2f} {r0.uniform(-2, 12):.2f} 0 0 0' for _ in range(6)])
ep.camadas = dict(cor='eq=gamma=1.12', brilho=.5)
# ---- cenário
m = Mundo(57, 23180); F, B_, r = m.F, m.B, m.r; F(-70, -61, -16, 60, -61, 45, 'gray_concrete_powder')
# 97 bolos: a casa escura, a porta arrancada e a fila que some no nascer do sol
F(-7, -61, -5, 2, -61, 5, 'spruce_planks'); F(-7, -60, -5, 2, -56, 5, 'spruce_planks hollow'); F(-6, -60, -4, 1, -57, 4, 'air'); F(2, -60, -1, 2, -58, 1, 'air'); F(2, -60, -2, 2, -57, -2, 'stripped_spruce_log'); F(2, -60, 2, 2, -57, 2, 'stripped_spruce_log'); F(2, -57, -2, 2, -57, 2, 'stripped_spruce_log[axis=z]')
B_(1, -60, 3, 'barrel[facing=up]'); B_(1, -59, 3, 'candle[candles=2,lit=true]'); B_(1, -60, -3, 'bookshelf'); B_(1, -59, -3, 'potted_dead_bush'); B_(1, -57, -4, 'cobweb'); B_(1, -57, 4, 'cobweb'); B_(0, -58, 0, 'light[level=8]')
F(3, -61, -3, 60, -61, 3, 'light_gray_concrete_powder'); n = 0
for i in range(200):
    if n >= 97: break
    x = 5 + i // 2; z = round(1.7 * math.sin(x * .33)) + (1 if i % 2 else -1) * (0 if i % 2 == 0 and x < 6 else 1); n += 1
    B_(x, -60, z, 'candle_cake[lit=true]' if n in (1, 2, 4, 7, 12, 19, 28, 40, 55, 70, 88) else 'candle_cake[lit=false]' if n % 3 else 'cake[bites=0]')
m.entulho(3, -14, 60, 14, 900, lambda x, z: abs(z) < 5); m.floresta(lambda x, z: True, 0)
for x, z, l, p, h, q in ((10, -20, 9, 9, 20, 'stone_bricks'), (10, 9, 9, 9, 24, 'light_gray_concrete'), (25, -23, 10, 11, 30, 'gray_concrete'), (25, 10, 10, 9, 18, 'stone_bricks'), (41, -21, 9, 9, 26, 'light_gray_concrete'), (42, 9, 10, 10, 33, 'gray_concrete')): m.predio(x, z, l, p, h, q)
for x, z in ((8, -5), (15, 5), (22, -5), (31, 5)): F(x, -60, z, x, -57, z, 'spruce_fence'); B_(x, -56, z, 'soul_lantern')
# fortaleza de pedra
c, w = int(FO - .5), ZF; F(c - 9, -61, w - 8, c + 9, -61, w + 10, 'polished_andesite'); F(c - 9, -60, w - 8, c + 9, -50, w + 10, 'deepslate_bricks hollow'); F(c - 8, -60, w - 7, c + 8, -51, w + 9, 'air')
for x in (-6, -2, 2, 6): F(c + x, -60, w + 8, c + x, -51, w + 8, 'polished_deepslate'); B_(c + x, -56, w + 7, 'wall_torch[facing=north]')
F(c - 4, -60, w + 9, c - 4, -56, w + 9, 'orange_wool'); F(c, -60, w + 9, c, -56, w + 9, 'brown_wool'); F(c + 4, -60, w + 9, c + 4, -56, w + 9, 'orange_wool'); F(c - 4, -61, w - 2, c + 4, -61, w + 3, 'packed_mud')
for x, z in ((-4, 5), (4, 5), (-5, 1), (5, 2)): B_(c + x, -60, w + z, 'campfire[lit=true]')
for x, z in ((-3, 6), (3, 6), (-6, 3), (6, 4)): B_(c + x, -60, w + z, 'barrel[facing=up]'); B_(c + x, -59, w + z, 'candle[candles=4,lit=true]')
B_(c, -53, w + 1, 'lantern[hanging=true]'); B_(c, -52, w + 1, 'chain'); B_(c, -58, w - 2, 'light[level=11]'); F(c - 2, -50, w, c + 2, -50, w + 3, 'air')
# rua da batalha: poças, colunas de água subindo dos bueiros, castelo de cinza no fundo
a = int(AG - .5); m.entulho(a - 14, -8, a + 14, 26, 700, lambda x, z: abs(x - a) < 3 and z < 5)
for x, z, l, p, h, q in ((a - 21, 3, 9, 10, 22, 'stone_bricks'), (a + 12, 4, 9, 9, 26, 'gray_concrete'), (a - 24, 17, 11, 10, 34, 'gray_concrete'), (a + 13, 17, 10, 12, 30, 'stone_bricks')): m.predio(x, z, l, p, h, q)
for _ in range(40): x, z = a + r.randint(-9, 9), r.randint(-6, 14); m.P.append(f'execute if block {x} -60 {z} air run setblock {x} -61 {z} water')
for x, z, h in ((a - 7, 7, 13), (a + 7, 6, 15), (a - 9, 13, 18), (a + 10, 12, 17), (a - 4, 12, 11)): F(x, -60, z, x + 1, -60 + h, z + 1, 'light_blue_stained_glass'); F(x, -60, z, x, -60 + h, z, 'water') if False else None
for i in range(9): w = 9 - i; F(a + 3 - w, -60 + i, 17 + i // 2, a + 3 + w, -60 + i, 24, r.choice(['blackstone', 'polished_blackstone', 'deepslate_bricks'])) if i < 7 else None
for x, h in ((a - 6, 20), (a + 12, 24), (a - 2, 14), (a + 8, 16)): F(x, -60, 24, x + 2, -60 + h, 26, 'blackstone'); B_(x + 1, -59 + h, 25, 'soul_lantern')
B_(a, -58, -1, 'light[level=13]'); B_(a, -56, 3, 'light[level=14]'); [B_(a + x, y, z, 'light[level=14]') for x in (-10, 10) for y in (-58, -53, -48) for z in (2, 6, 12)]; B_(a + 3, -55, 7, 'light[level=15]')
ep.cenario = m.fim(); ep.grava('XLIGHT_R=1.10\nXLIGHT_G=1.05\nXLIGHT_B=1.10\nTM_EXPOSURE=1.05\n')
