"""Teste de visual do longa deitado: os quatro na cidade em ruínas"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('elementos', sys.argv[1], 2.0, 5); ep.som.trilhas['nada'] = np.zeros_like(ep.som.seco); SK = RAIZ / 'cenas/elementos/skins'; X = .5; ep.hora = [(0, 12600)]
ep.plano(0, 99, [(0, (X, -59.3, -4.2)), (2, (X, -59.25, -3.9))], (X, -58.0, 3), 60, .3)
a = ep.ator('shed', bonecos.voce_novo(ep.saida, SK / 'shed.png')); a.visual['luz'] = 15; a.onde = [(0, (X, 0, .3))]; a.gestos = [(-1, 9, 'fogo')]; a.bravo = [(0, 1)]; a.olha = [(0, (4, 0))]
b = ep.ator('mel', bonecos.moca(ep.saida, SK / 'mel.png'), fase=.5); b.visual['luz'] = 15; b.onde = [(0, (X + 1.75, 0, .9))]; b.giro = [(0, 172)]; b.gestos = [(-1, 9, 'terra')]; b.bravo = [(0, .7)]
c = ep.ator('juca', bonecos.juca_novo(ep.saida, SK / 'juca.png'), fase=1.); c.visual['luz'] = 15; c.onde = [(0, (X - 1.75, 0, .9))]; c.giro = [(0, 188)]; c.gestos = [(-1, 9, 'agua')]; c.bravo = [(0, .6)]; c.espanto = [(0, .2)]
GESTOS.update(fogo=lambda t: ([-78, 0, 0], [-14, 0, -20]), terra=lambda t: ([-20, 0, 20], [-150, 0, -14]), agua=lambda t: ([-58, 24, 0], [-58, -24, 0]), rei=lambda t: ([-20, 0, 46], [-20, 0, -46]))
RV = bonecos.rei(ep.saida, SK / 'rei.png'); RV['luz'] = 14
ep.objeto('rei', RV, lambda t, k: dict(parado((X + .1, -55.4 + .1 * S(t), 7.2), 180, dict({n: E(1) for n in ('olD', 'olE', 'boca', 'aro')}, sobD=E(1, rz=20), sobE=E(1, rz=-20), **{f'ca{i}': E(1, rx=22 + 8 * S(t * 3 + i), rz=(i - 2) * -7) for i in range(5)})), direito=[-24, 0, 52], esquerdo=[-24, 0, -52], cabeca=[14, 0, 0]))
aura(ep, 'fogo', '#ffb02e', '#ff4a12', lambda t: (X + .36, -58.62, -.36), lambda t: .55, tam=.36, raios=False); aura(ep, 'cinza', '#f4f4ff', '#55555f', lambda t: (X + .1, -55.5, 7.4), lambda t: 1.2, tam=1.5, raios=False)
aura(ep, 'mar', '#5fd0ff', '#1f6fe0', lambda t: (X - 1.62, -59.35, .22), lambda t: .8, tam=.62, raios=False)
CV = bonecos.cleber(ep.saida); CV['luz'] = 15; ep.objeto('cleber', CV, lambda t, k: parado((X - 1.62, -59.62, .22), 184, dict(peixe=E(1), sD=E(1, rz=24), sE=E(1, rz=-24), oD=E(1), oE=E(1))))
ep.objeto('pedras', bonecos.item_solto(ep.saida, 'pedras', 'minecraft:cobblestone'), lambda t, k: parado((X + 1.75, -60, .9), 0, {f'g{i}': peca_em(math.cos(i * 2.4) * (1.0 + .12 * (i % 3)), .35 + .17 * i, math.sin(i * 2.4) * (1.0 + .12 * (i % 3)), *[.26 + .13 * (i % 3)] * 3, i * 40, i * 77, 20 * i) for i in range(12)}))
ep.objeto('barro', bonecos.item_solto(ep.saida, 'barro', 'minecraft:packed_mud'), lambda t, k: parado((X + 1.75, -60, .9), 0, {f'g{i}': peca_em(math.cos(i * 2.4 + 1) * (1.15 - .05 * i), .5 + .3 * i, math.sin(i * 2.4 + 1) * (1.15 - .05 * i), *[.24 + .08 * (i % 2)] * 3, i * 50, i * 33, 15 * i) for i in range(6)}))
for i in range(120): ep.ev(i / 60, *[f'particula {"white_ash" if j % 2 else "ash"} {X + ep.r.uniform(-6, 6):.2f} {ep.r.uniform(-59, -55):.2f} {ep.r.uniform(-2, 8):.2f} 0 0 0' for j in range(5)], f'particula flame {X + .36 + ep.r.uniform(-.1, .1):.2f} -58.6 -.34 0 .03 0', *[f'particula bubble_pop {X - 1.75 + ep.r.uniform(-.4, .4):.2f} {ep.r.uniform(-58.6, -57.9):.2f} .1 0 .2 0' for _ in range(3)])
ep.camadas = dict(cor='eq=gamma=1.12:saturation=.92:contrast=1.06', brilho=.4)
m = Mundo(31, 12600); F, B_ = m.F, m.B; r = m.r
F(-40, -61, -12, 40, -61, 60, 'gray_concrete_powder'); F(-4, -61, -12, 5, -61, 60, 'stone')
for _ in range(700): x, z = r.randint(-14, 15), r.randint(-8, 34); B_(x, -61, z, r.choice(['gravel', 'coarse_dirt', 'cobblestone', 'gray_concrete_powder', 'andesite', 'light_gray_concrete_powder', 'cracked_stone_bricks']))
def predio(x, z, l, p, h, par, jan='glass_pane'):
    F(x, -60, z, x + l, -60 + h, z + p, f'{par} hollow')
    for y in range(-59, -60 + h - 1, 4):
        for a in range(x + 1, x + l, 3): F(a, y, z, a, y + 1, z, 'air' if r.random() < .75 else 'gray_stained_glass')
        for a in range(z + 1, z + p, 3): F(x + l if x < 0 else x, y, a, x + l if x < 0 else x, y + 1, a, 'air' if r.random() < .7 else 'gray_stained_glass')
        F(x + 1, y + 2, z + 1, x + l - 1, y + 2, z + p - 1, 'stone_slab')
    for _ in range(h * 5):                                 # pedaços arrancados do alto
        a, c_ = r.randint(x, x + l), r.randint(z, z + p); y = -60 + h - int(abs(r.gauss(0, h * .28))); F(a, y, c_, a + r.randint(0, 2), y + r.randint(1, 5), c_ + r.randint(0, 2), 'air')
    for _ in range(l * p): a, c_ = r.randint(x - 2, x + l + 2), r.randint(z - 2, z + p); y = -60 + r.randint(0, h); m.P.append(f'execute if block {a} {y} {c_} {par} run setblock {a} {y} {c_} ' + r.choice(['cobblestone', 'cracked_stone_bricks', 'andesite', 'mossy_cobblestone', 'moss_block']))
    for _ in range(26): a, y = r.randint(x, x + l), -60 + r.randint(3, h); n = r.randint(1, 5); [m.se_ar(a, y - q, z - 1, 'vine[south=true]') for q in range(n)]
for x, z, l, p, h, q in ((-15, 6, 9, 10, 22, 'stone_bricks'), (7, 7, 9, 9, 17, 'light_gray_concrete'), (-17, 20, 11, 10, 30, 'gray_concrete'), (8, 20, 10, 12, 27, 'stone_bricks'), (-13, 36, 9, 9, 24, 'light_gray_concrete'), (7, 38, 9, 10, 34, 'gray_concrete'), (-28, 8, 9, 12, 26, 'gray_concrete'), (20, 10, 9, 12, 24, 'light_gray_concrete'), (-3, 50, 8, 8, 20, 'stone_bricks')): predio(x, z, l, p, h, q)
for i in range(5): F(-3 + i, -60, 8 + i // 2, 4 - i // 2, -60 + i, 12, r.choice(['cobblestone', 'stone_bricks', 'cracked_stone_bricks']))
F(-2, -60, 7, 2, -56, 10, 'cobblestone'); F(-1, -60, 6, 1, -57, 6, 'cracked_stone_bricks')
for _ in range(70): x, z = r.randint(-7, 8), r.randint(3, 30); m.se_ar(x, -60, z, r.choice(['cobblestone', 'stone_brick_stairs[facing=west]', 'cobblestone_slab', 'dead_bush', 'cobblestone_wall', 'gravel', 'iron_bars', 'mossy_cobblestone_slab']))
F(-1, -60, -5, 2, -57, 3, 'air')
for x, z in ((-5, 2), (6, 4), (-5, 13), (6, 16)): F(x, -60, z, x, -57, z, 'polished_blackstone_wall'); B_(x, -56, z, 'soul_lantern' if x > 0 else 'chain')
for x, z in ((-4, 5), (4, 7), (-3, 14)): B_(x, -60, z, 'netherrack'); B_(x, -59, z, 'fire')
B_(0, -58, 1, 'light[level=12]'); B_(0, -55, 8, 'light[level=13]')
for x in (-60, -30, 30, 60): m.morro(x, 85, 22, 30, .2, 2.)
for x, z, h in ((3, 1, 1), (4, 2, 2), (3, 3, 3), (1, 3, 1)): F(x, -60, z, x, -61 + h, z, 'packed_mud' if h < 3 else 'cobblestone')
ep.cenario = m.fim(); ep.grava('XLIGHT_R=1.15\nXLIGHT_G=1.05\nXLIGHT_B=1.05\nTM_EXPOSURE=1.05\n')
