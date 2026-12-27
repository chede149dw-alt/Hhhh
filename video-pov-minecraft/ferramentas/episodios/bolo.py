"""2. Sobrou bolo"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('bolo', sys.argv[1], 46.6, 7); som = ep.som
for f in (('mel', .35, 'm', 0, 1.62), ('eu', 2.7, 'e', 0, 2.75), ('mel', 5.6, 'm', 2.85, 3.95), ('eu', 8.0, 'e', 3.7, 6.12), ('mel', 10.6, 'm', 4.45, 5.5), ('eu', 12.7, 'e', 6.85, 8.5), ('mel', 14.6, 'm', 6.02, 8.05),
          ('eu', 20.3, 'e', 9.0, 10.13), ('eu', 22.1, 'e', 10.42, 11.25), ('mel', 23.9, 'm', 8.54, 9.85), ('eu', 29.4, 'e', 12.0, 14.85), ('mel', 32.5, 'm', 10.42, 13.9), ('eu', 37.4, 'e', 16.6, 17.92), ('mel', 40.9, 'm', 14.25, 19.6)): ep.fala(*f)
A, B, C = 23.4, 36.0, 40.5            # close na carinha dela · os onze bolos · fim
ep.hora = [(0, 4200), (60, 4500)]; X = .5
# ---- câmera
ep.plano(0, A, [(0, (X, -58.0, -1.5)), (1.9, (X, -58.0, -1.4)), (2.6, (X, -58.02, -.75)), (17.0, (X, -58.02, -.65)), (20.0, (X, -58.02, -.6)), (21.8, (X, -58.02, -.6)), (22.2, (X, -58.1, -.35)), (A, (X, -58.1, -.3))],
    [(0, (X, -58.3, 2)), (2.4, (X, -58.3, 2)), (2.9, (X, -58.75, 1.5)), (4.6, (X, -58.72, 1.5)), (5.3, (X, -58.15, 2.4)), (6.7, (X, -58.15, 2.4)), (7.1, (X, -58.75, 1.5)), (9.2, (X, -58.75, 1.5)), (10.3, (X, -58.2, 2.4)), (11.6, (X, -58.2, 2.4)), (12.0, (X, -58.78, 1.5)), (13.6, (X, -58.76, 1.5)), (14.4, (X, -58.15, 2.4)), (16.8, (X, -58.15, 2.4)), (17.2, (X, -58.72, 1.5)), (18.4, (X, -58.5, 1.5)), (19.7, (X, -58.3, 1.6)), (20.6, (X, -58.3, 1.6)), (21.8, (X, -58.55, 1.5)), (22.1, (X + .05, -58.85, 1.45)), (A, (X + .05, -58.85, 1.45))],
    [(0, 58), (2.0, 54), (2.8, 60), (5.2, 50), (7.1, 58), (10.2, 48), (12.0, 58), (14.6, 46), (17.2, 60), (21.8, 60), (22.3, 40), (A, 34)])
ep.plano(A, B, [(A, (X, -58.0, .35)), (25.0, (X, -58.0, .45)), (25.4, (X, -58.0, -.45)), (B, (X, -58.0, -.5))],
    [(A, (X, -57.98, 2.4)), (25.0, (X, -57.98, 2.4)), (25.5, (X + .1, -58.8, 1.35)), (28.1, (X + .1, -58.7, 1.35)), (28.6, (X, -58.05, 2.4)), (B, (X, -58.05, 2.4))], [(A, 38), (25.0, 33), (25.5, 58), (28.2, 58), (28.8, 50), (31.9, 42), (32.5, 54), (B, 46)])
ep.plano(B, C, [(B, (X, -58.1, 3.6)), (36.5, (.2, -58.1, 3.85)), (38.8, (.2, -58.1, 3.9)), (C, (.7, -58.0, 4.3))], [(B, (1.6, -58.4, 3.4)), (36.45, (4.4, -58.75, 2.75)), (38.9, (4.4, -58.75, 2.75)), (39.2, (1.8, -59.9, 2.5)), (C, (1.7, -60.3, 2.5))], [(B, 60), (39.0, 60), (39.5, 48), (C, 46)])
ep.plano(C, 60, [(C, (X, -58.0, -.55)), (60, (X, -58.0, -.1))], [(C, (X, -58.2, 2.4)), (60, (X, -58.15, 2.4))], [(C, 54), (46, 46)])
ep.mao(6.95, 8.2, 'duas'); ep.mao(11.8, 13.4, 'duas'); ep.mao(17.1, 20.6, 'segura'); ep.mao(25.3, 28.3, 'minera')
ep.ev(24, 'item bracos mainhand minecraft:diamond_pickaxe'); ep.ev(28.65, 'item bracos mainhand minecraft:air')
ep.tremor(1.15, .5, 6); ep.tremor(19.45, 3.2, 6); ep.tremor(20.95, 1.0, 6); ep.tremor(39.35, 3.4, 4)
# ---- a Mel do lado de fora da janela
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png'))
mel.visual['luz'] = 15; mel.onde = [(0, (X, .5, 2.75)), (.6, (X, .5, 2.42)), (24, (X, .5, 2.4)), (B - .02, (X, .5, 2.4)), (B, (X, .5, 2.4)), (C - .02, (X, .5, 2.4)), (C, (X, .5, 2.42))]
mel.giro = [(0, 180), (B - .02, 180), (B, 205), (C - .02, 205), (C, 180)]
mel.olha = [(0, (0, 46)), (1.6, (-4, 46)), (3.4, (0, 40)), (5.4, (-6, 38)), (6.8, (-4, 34)), (8.6, (0, 6)), (10.2, (0, 40)), (11.6, (-6, 42)), (13.4, (2, 0)), (14.4, (4, -8)), (15.6, (6, 30)), (17, (6, 26)), (18.0, (4, 0)), (A, (0, 0)), (25.2, (2, 0)), (26, (16, 0)), (28.4, (12, 0)), (28.8, (-2, 0)), (32.2, (0, 0)), (B - .02, (0, 0)), (B, (0, 60)), (C - .02, (4, 50)), (C, (0, 0))]
mel.inclina = [(0, -6), (3, 5), (6, -8), (8.6, 8), (10.6, -6), (13, 9), (15, -10), (18, 11), (A, 9), (25, -9), (28.6, 10), (31, 6), (32.6, -10), (34, 9), (B, 0), (C, 9), (43.4, -10), (45.4, 9)]
mel.gestos = [(0, 1.7, 'oferece'), (2.6, 5.3, 'cruza'), (5.5, 7.0, 'cintura'), (10.4, 12.0, 'ombros'), (14.4, 17.0, 'dedinhos'), (17.4, 22.6, 'dedinhos'), (A, 25.4, 'frente'), (25.6, 29.8, 'dedinhos'), (32.4, 34.4, 'comemora'), (34.6, B, 'aponta_e'), (B, C - .02, 'aponta_e'), (C, 43.9, 'frente'), (44.2, 46.5, 'acena')]
mel.bravo = [(0, .5), (7, .4), (8.6, 0), (10.4, .3), (13, 0)]; mel.espanto = [(0, 0), (8.0, 0), (8.6, .8), (10.2, .1), (13.0, .2), (13.6, 1), (15, .3), (17.8, .3), (18.4, .7), (25, .6), (28.8, .9), (31.8, .6), (32.4, .3)]; mel.triste = [(0, 0), (14, 0), (14.6, .6), (17, .2), (A - .1, .1), (A, .7), (31, .7), (32, 0)]
mel.cor = [(0, .1), (8.0, .1), (9, .45), (10.6, .35), (13, .5), (14.2, 1), (17, .8), (A, .75), (30, .7), (32, 1), (B, .8), (C, .5), (46, .6)]
mel.feliz = [(16.0, 16.9), (32.3, 33.9), (45.4, 46.4)]; mel.pulos = [(32.4, 34.3, .10, 5), (28.7, 29.2, .04, 1)]
for q in (('excl', 13.4, 14.5), ('cora', 32.3, 34.2)): ep.simbolo('mel', *q)
# ---- bolos
SK = RAIZ / 'cenas/voce/skin.png'; BV = bonecos.bolo(ep.saida, SK, escrito=sys.argv[2] if len(sys.argv) > 2 else 'CHEDE'); BV['luz'] = 11; ver = {n: E(1) for n in ('cora', 'cara', 'nome')}
def bolo(t, k):
    if B <= t: return parado((X, -59, 1.45), 270 - 180, ver) if t >= C else None
    z = ch(t, (0, 2.0), (.45, 2.0), (1.1, 1.45)); y = -59 + ch(t, (0, .3), (.8, .3), (1.12, 0)); g = ch(t, (6.95, 180), (7.7, 90), (11.8, 90), (12.55, 0), (16.95, 0), (17.35, 180)); pulo = .06 * abs(math.sin(t * 15)) * (entre(t, (6.95, 7.7), (11.8, 12.55)))
    return parado((X, y + pulo, z), g, dict(ver, canto=NADA if t > 17.55 else E(1)))
ep.objeto('bolo', BV, bolo)
def fatia(t, k):
    if not 17.55 < t < B: return None
    p = vetor(t, [(17.55, (X - .16, -59, 1.28)), (18.1, (X - .1, -58.6, 1.0)), (18.8, (X - .06, -58.45, .5)), (19.3, (X - .04, -58.36, .12)), (19.45, (X - .02, -58.33, -.02)), (19.62, (X - .08, -58.45, .4)), (20.75, (X - .08, -58.45, .45)), (20.95, (X - .06, -59, 1.22))])
    s = .5; hit = sum(math.exp(-(t - h) * 14) for h in HIT if t >= h); return parado((p[0], p[1] + .05 * hit, p[2]), 180 + ch(t, (17.6, 0), (19, 40), (19.65, 40), (20.25, 215), (20.75, 215), (20.95, 200)), dict(canto=E(.82, rz=6 * hit)))
HIT = (25.62, 26.05, 26.5, 26.95, 27.4)
FV = bonecos.bolo(ep.saida, SK, 'fatia', 'canto'); FV['luz'] = 12; ep.objeto('fatia', FV, fatia)
MV = bonecos.bolo(ep.saida, SK, 'miga', 'canto'); MV['luz'] = 12; ep.objeto('miga', MV, lambda t, k: parado(vetor(t, [(27.4, (X, -58.75, 1.2)), (27.7, (X + .05, -58.0, .8)), (28.15, (X, -58.05, -.4))]), t * 900, dict(canto=E(.17))) if 27.4 <= t < 28.15 else None)
def fila(i):
    def f(t, k):
        if not B - .02 <= t < C: return None
        x, y, z, g = 2.55 + i * 1.02, -58.94, 2.5, 0; rz = 0
        if i == 0 and t > 38.2: x -= ch(t, (38.2, 0), (38.9, .8), (39.2, 1.0)); y = -58.94 if t < 38.86 else max(-61, -58.94 - 8.2 * (t - 38.86) ** 2); rz = ch(t, (38.8, 0), (39.3, 14))
        return parado((x, y, z), (0, 0, 270)[i % 3], ver)
    return f
for i in range(11): v = dict(BV); ep.objeto(f'b{i}', v, fila(i))
# ---- efeitos
for t in (19.45,) + HIT: ep.ev(t, *[f'particula crit {X + ep.r.uniform(-.1, .1):.2f} {-58.7 + ep.r.uniform(-.05, .1):.2f} {.7 if t < 20 else 1.15} {ep.r.uniform(-.35, .35):.2f} {ep.r.uniform(.1, .4):.2f} {ep.r.uniform(-.2, .2):.2f}' for _ in range(9)])
ep.fumaca(20.95, X, -58.9, 1.2, 8, 'poof', .2); ep.fumaca(1.1, X, -58.95, 1.4, 6, 'poof', .3)
ep.ev(39.36, 'bloco 1 -61 2 air', 'bloco 2 -61 2 coarse_dirt', 'bloco 1 -61 3 cobblestone', 'bloco 0 -61 3 coarse_dirt'); ep.fumaca(39.36, 1.55, -59.8, 2.6, 8, 'poof', .5); ep.fumaca(39.36, 1.55, -59.8, 2.6, 3, 'cloud', .4)
for i in range(7): ep.ev(32.6 + i * .25, f'particula heart {X + ep.r.uniform(-.5, .5):.2f} -57.6 2.3 0 0 0')
# ---- cenário: a cozinha da sua casa por dentro, o quintal da Mel por fora
m = Mundo(8, 4200); F, B_ = m.F, m.B; m.volta(0, 8); F(-22, -60, -12, 26, -44, 24, 'air'); F(-22, -61, -12, 26, -61, 24, 'grass_block')
F(-5, -61, -6, 7, -61, 1, 'oak_planks'); F(-5, -60, -6, 7, -56, 1, 'white_terracotta hollow'); F(-4, -60, -5, 6, -57, 0, 'air'); F(-5, -60, 1, 7, -60, 1, 'stone_bricks'); F(-5, -56, -6, 7, -56, 1, 'dark_oak_planks')
for x in (-5, 7): F(x, -61, 1, x, -56, 1, 'oak_log')
F(0, -59, 1, 0, -58, 1, 'air'); B_(0, -60, 1, 'spruce_planks'); B_(0, -57, 1, 'stripped_oak_log[axis=x]'); [F(x, -59, 1, x, -58, 1, 'stripped_oak_log') for x in (-1, 1)]
for i in range(5): F(-6, -56 + i, -7 + i, 8, -56 + i, 2 - i, 'dark_oak_planks')
B_(-1, -60, 0, 'barrel[facing=up]'); B_(-1, -59, 0, 'potted_red_tulip'); B_(1, -60, 0, 'crafting_table'); B_(1, -59, 0, 'lantern'); B_(2, -60, 0, 'furnace[facing=north,lit=true]'); B_(-2, -60, 0, 'bookshelf'); B_(0, -57, 0, 'light[level=10]'); B_(0, -57, -2, 'lantern[hanging=true]')
B_(0, -57, 3, 'light[level=15]'); B_(0, -60, 2, 'spruce_slab'); B_(0, -60, 3, 'spruce_slab')
# mesa comprida dos onze bolos, embaixo da janela
F(2, -60, 2, 13, -60, 2, 'spruce_slab[type=top]'); [B_(x, -60, 2, 'spruce_planks') for x in (2, 13)]; F(2, -59, 2, 13, -59, 2, 'pink_carpet')
F(3, -58, 1, 4, -58, 1, 'glass'); B_(5, -58, 2, 'wall_torch[facing=south]')
F(8, -61, 2, 14, -61, 2, 'grass_block'); m.lampiao(15, 3); m.lampiao(-3, 5); m.lampiao(4, 6); F(0, -61, 4, 1, -61, 14, 'dirt_path'); F(14, -60, 1, 14, -59, 1, 'air')
m.casa(9, 14, 8, 6, 3, 'white_terracotta', 'spruce_planks', frente=-1); m.morro(-4, 34, 13, 9); m.morro(12, 40, 16, 12); F(-3, -60, 9, -2, -60, 12, 'air'); F(-6, -61, 8, -3, -61, 12, 'farmland[moisture=7]'); F(-6, -60, 8, -3, -60, 12, 'wheat[age=7]'); [B_(x, -60, 7, 'oak_fence[east=true,west=true]') for x in range(-7, -1)]
F(4, -61, 9, 8, -61, 12, 'water'); F(4, -62, 9, 8, -62, 12, 'sand'); [B_(x, -60, z, 'lily_pad') for x, z in ((5, 10), (7, 11), (6, 12))]; B_(3, -60, 14, 'hay_block'); B_(3, -59, 14, 'pumpkin')
livre = lambda x, z: -7 < x < 17 and -9 < z < 24
m.floresta(livre, 300, 13, 60, 2, 6); m.flores(lambda x, z: x in (0, 1) or z < 2 and -7 < x < 9 or z == 2 and 0 < x < 15 or 13 < z < 24 and -6 < x < 6, 620, 18, 4, 8)
for x, z, a in ((-8, 6, 'cherry'), (10, 9, 'cherry'), (17, 5, 'oak'), (20, 1, 'birch'), (-10, 14, 'birch'), (-4, 19, 'cherry'), (5, 20, 'cherry'), (1, 25, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-2, -57, 2, 3, -50, 6, 'air'); F(0, -60, 4, 0, -58, 6, 'air'); B_(0, -57, 3, 'light[level=15]')
ep.cenario = m.fim()
# ---- som
ambiente(som); som.do_jogo('dig/cloth1', 1.12, .12); alegre(som, .2, 6.9, .042); som.do_jogo('dig/cloth2', 7.0, .08); som.do_jogo('dig/cloth3', 11.85, .08)
for t in (8.0, 12.7): som.sino(t - .15, (880, 1320), .035, 5)
alegre(som, 7.6, 11.8, .04, .25, 294); doce(som, 14.2, 17.0, .03); alegre(som, 17.1, 19.2, .035, .25, 220); som.do_jogo('dig/wood1', 17.6, .06)
som.do_jogo('random/anvil_land', 19.45, .13); som.do_jogo('dig/stone2', 19.45, .2); som.batida(19.47, .5, 60, .7); som.do_jogo('dig/stone3', 20.95, .2); som.batida(20.96, .35, 70, .5)
som.corda(21.8, 1.5, [nota(q) for q in (3, 6, 9)], .05, .3, 900); doce(som, A, 25.2, .034)
for t in HIT: som.do_jogo('dig/stone' + str(1 + int(t * 7) % 4), t, .17); som.sino(t, (2093, 3300), .04, 14)
for i in range(4): som.do_jogo(f'random/eat{1 + i % 3}', 28.2 + i * .24, .09); som.do_jogo(f'dig/gravel{1 + i % 4}', 28.2 + i * .24, .07)
doce(som, 28.8, 32.3, .024); alegre(som, 32.4, B, .055, .17, 330); vupt(som, B - .08, .06); som.corda(36.4, 2.4, [nota(q - 5) for q in (0, 3, 6)], .06, .3, 1000); [som.tambor(36.4 + i * .5, .3, 55) for i in range(5)]
som.do_jogo('dig/cloth4', 38.5, .06); vupt(som, 39.0, .05, 300, 1800, .35); som.batida(39.36, 1.0, 45, 1.2); som.do_jogo('random/explode1', 39.36, .12); som.do_jogo('mob/chicken/hurt1', 39.75, .06); alegre(som, C + .1, 46.4, .045)
ep.legendas(); ep.grava('XLIGHT_R=1.05\nXLIGHT_G=1.05\nXLIGHT_B=1.10\n', eco=.18)
