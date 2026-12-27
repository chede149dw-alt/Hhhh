"""1. Ela me cobra TODO dia"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
X = json.loads(open(f'{__file__.rsplit("/", 3)[0]}/cenas/cobra/vozes/x.json').read()); X = (0, X[-1][2] + .15)
ep = Episodio('cobra', sys.argv[1], 52.3); som = ep.som
for f in (('mel', .3, 'm', 0, 2.7), ('eu', 3.1, 'e', .25, 3.2), ('mel', 6.5, 'm', 4.1, 5.95), ('mel', 11.25, 'm', 7.1, 7.9), ('eu', 12.25, 'e', 4.0, 6.5), ('mel', 14.95, 'm', 9.0, 10.5), ('mel', 20.1, 'm', 12.5, 13.1), ('eu', 20.95, 'e', 7.25, 9.5), ('mel', 23.3, 'm', 13.6, 16.3),
          ('eu', 27.0, 'e', 10.2, 12.95), ('mel', 30.0, 'm', 16.75, 18.65), ('eu', 32.3, 'e', 13.8, 16.24), ('mel', 35.8, 'm', 19.2, 21.35), ('mel', 41.3, 'm', 22.0, 23.4), ('mel', 46.6, 'm', 24.3, 29.04)): ep.fala(*f)
A, B, C, D_, E_ = 9.2, 17.4, 26.2, 43.4, 52.3     # quarto, mina, rio, casa, quarto de novo
ep.hora = [(0, 22900), (A - .01, 22900), (A, 5000), (B - .01, 5000), (B, 6500), (C - .01, 6500), (C, 10800), (D_ - .01, 11300), (D_, 18500)]

# ---- câmera
ep.plano(0, A, [(0, (0, -58.86, -1.75)), (3.1, (0, -58.84, -1.75)), (3.5, (.05, -58.55, -1.75)), (A, (0, -58.55, -1.7))], [(0, (0, -58.45, .4)), (3.0, (0, -58.45, .4)), (3.4, (0, -58.55, .4)), (4.7, (0, -58.5, .4)), (5.05, (-1.3, -57.75, 1.8)), (5.75, (-1.3, -57.75, 1.8)), (6.2, (0, -58.5, .4)), (A, (0, -58.46, .4))], [(0, 50), (6.4, 56), (8.3, 50), (A, 44)])
ep.plano(A, B, [(A, (48.5, -58.38, -1.0)), (11.1, (48.5, -58.38, -.9)), (11.35, (48.5, -58.36, -1.55)), (B, (48.5, -58.38, -1.35))], [(A, (48.5, -58.7, 1)), (11.0, (48.5, -58.6, 1)), (11.3, (48.5, -58.52, 1.8)), (B, (48.5, -58.55, 1.5))], [(A, 58), (14.6, 56), (B, 48)])
ep.plano(B, C, [(B, (-48, -58.35, .2)), (19.5, (-48, -58.35, .2)), (19.8, (-48, -58.35, -.35)), (C, (-48, -58.4, -.2))], [(B, (-48, -59.9, 4)), (19.2, (-48, -59.9, 3.4)), (19.9, (-48, -59.05, 2.3)), (21.4, (-48, -59.05, 2.3)), (21.8, (-48.6, -58.9, 12)), (22.5, (-47.4, -58.9, 12)), (22.9, (-48, -59.0, 2.3)), (C, (-48, -58.95, 2.2))], 58)
ep.plano(C, D_, [(C, (0, -58.38, -50)), (35.5, (0, -58.38, -50)), (37, (0, -58.38, -50.15)), (39.5, (0, -58.38, -49.6)), (D_, (0, -58.38, -49.5))], [(C, (0, -58.6, -47.9)), (27.1, (.1, -58.7, -47.9)), (27.5, (.42, -59.65, -48.55)), (29.5, (.42, -59.65, -48.55)), (29.9, (0, -58.6, -47.9)), (37.8, (0, -58.6, -47.9)), (38.6, (1.6, -58.7, -45.5)), (39.8, (3.5, -58.6, -42.2)), (D_, (3.65, -58.6, -42.2))], [(C, 56), (35.0, 56), (35.7, 46), (37.6, 54), (40.2, 54), (41.4, 32), (D_, 30)])
ep.plano(D_, 60, [(D_, (0, -59.0, -1.75)), (45.8, (0, -58.95, -1.72)), (60, (0, -58.85, -1.65))], [(D_, (.5, -59.1, .2)), (44.6, (.70, -59.0, .1)), (60, (.72, -58.92, .1))], [(D_, 54), (60, 46)])
ep.mao(3.3, 6.3, 'duas'); ep.mao(A, 11.05, 'minera'); ep.mao(12.3, 14.5, 'duas'); ep.mao(B, 20.8, 'pesca'); ep.mao(21.2, 22.9, 'aponta'); ep.mao(27.5, 29.4, 'aponta'); ep.mao(32.6, 35.0, 'duas')
ep.ev(A, 'item bracos mainhand minecraft:iron_pickaxe'); ep.ev(11.2, 'item bracos mainhand minecraft:air'); ep.ev(B, 'item bracos mainhand minecraft:fishing_rod'); ep.ev(21.0, 'item bracos mainhand minecraft:air')
ep.tremor(3.15, 2.2, 5); ep.tremor(11.1, 1.4, 5); ep.tremor(12.25, 1.6, 6); ep.tremor(19.6, 1.0, 5)

# ---- a Mel
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png'))
mel.onde = [(0, (0, 0, .42)), (A - .02, (0, 0, .42)), (A, (48.5, 0, 3.4)), (11.0, (48.5, 0, 2.6)), (11.3, (48.5, 0, 1.75)), (14.8, (48.5, 0, 1.75)), (B - .02, (48.5, 0, 1.7)), (B, (-48, -3.6, 2.6)), (19.45, (-48, -3.2, 2.6)), (19.85, (-48, -.62, 2.3)), (20.3, (-48, -.78, 2.3)), (C - .02, (-48, -.75, 2.25)),
            (C, (0, 0, -47.9)), (37.7, (0, 0, -47.9)), (38.7, (2.6, 0, -45.4)), (39.5, (4.3, 0, -42.4)), (39.9, (4.0, 0, -41.0)), (40.4, (3.0, 0, -41.0)), (40.6, (3.0, 0, -41.2)), (41.1, (4.15, 0, -41.5)), (42.5, (4.15, 0, -41.5)), (42.95, (2.9, 0, -41.2)), (D_ - .02, (2.9, 0, -41.2)), (D_, (.95, -.46, .05)), (60, (.95, -.46, .05))]
mel.giro = [(0, 180), (B, 180), (37.6, 180), (37.95, 318), (39.4, 330), (39.9, 420), (40.3, 450), (40.6, 516), (42.5, 516), (42.8, 440), (D_ - .02, 440), (D_, 150), (60, 150)]
mel.olha = [(0, (24, 0)), (3.0, (22, 0)), (3.5, (8, 0)), (6.4, (6, 0)), (A, (6, 0)), (11.2, (4, 0)), (14.8, (2, 6)), (16.4, (4, 0)), (19.9, (-10, 0)), (23.2, (-12, 24)), (24.4, (-14, 0)), (24.75, (-30, 0)), (24.95, (22, 0)), (25.6, (-10, 0)), (C, (2, 0)), (27.3, (2, 0)), (27.7, (26, -10)), (29.4, (26, -10)), (29.8, (0, 34)), (31.0, (8, 30)), (32.2, (0, 0)), (35.2, (0, 0)), (35.8, (-6, 0)), (37.7, (0, 0)), (40.6, (0, 0)), (41.2, (8, 6)), (D_ - .02, (4, 0)), (D_, (32, 6)), (46.3, (32, 6)), (46.8, (0, 0)), (60, (0, 0))]
mel.inclina = [(0, 10), (2.9, -8), (3.6, 0), (6.4, 12), (A, 14), (11.3, 0), (12.3, 10), (15, -12), (17, -8), (20, 9), (23.2, -9), (25.5, 6), (C, 0), (27.4, 10), (29.9, -12), (32.4, 11), (35.6, 0), (41.2, 14), (D_ - .02, 10), (D_, 22), (46.3, 22), (46.8, 8), (48.6, -9), (50.4, 10)]
mel.gestos = [(.35, 2.7, 'cobra'), (3.2, 6.2, 'costas'), (6.4, 9.1, 'cintura'), (11.25, 12.4, 'oferece'), (14.9, 17.2, 'ombros'), (19.9, 21.0, 'oferece'), (23.3, 24.6, 'costas'), (24.7, 25.3, 'rosto'), (27.6, 29.6, 'solto'), (29.9, 31.9, 'costas'), (33.0, 35.7, 'dedinhos'), (35.85, 37.7, 'grita'), (41.1, 42.5, 'dedinhos'), (D_, 46.4, 'abraca'), (46.8, 48.7, 'aponta'), (50.6, 52.2, 'acena')]
mel.bravo = [(0, .1), (6.3, .3), (6.6, .9), (9, .8), (A, .5), (11.3, .9), (12.4, .2), (B, 0), (20, .4), (20.8, 0), (35.5, 0), (35.9, .9), (37.8, .5), (39, 0)]
mel.espanto = [(0, .5), (2.6, .2), (3.4, 0), (11.2, .4), (12, 0), (27.3, 0), (27.6, .9), (29.7, .7), (31, .2), (35.0, .2), (35.3, 1), (36.2, 0), (46.5, 0), (47, .3), (50, .1)]
mel.triste = [(0, 0), (29.8, 0), (30.2, .6), (32, .5), (35.6, .2), (36, 0), (40.8, 0), (41.2, .7), (43, .6), (D_, 0)]
mel.cor = [(0, 0), (23, 0), (23.6, .25), (26, .15), (27.4, .3), (29.9, .7), (32, .6), (35.3, .75), (35.9, 1), (38, .9), (41.2, 1), (43.3, 1), (D_, .55), (52, .6)]
mel.feliz = [(2.2, 2.75), (15.9, 16.9), (24.72, 25.15), (30.4, 31.2), (42.0, 42.6), (D_, 46.45), (50.3, 51.0)]; mel.pulos = [(.3, 1.1, .10, 2), (24.75, 25.0, .22, 1), (35.85, 37.5, .07, 4)]
mel.folego = [(0, 1), (19.8, 1), (20, 2.2), (22.5, 1.2), (35, 1.2), (36, 2.3), (39, 1.6), (D_, .7)]
def sentada(t, k, r):
    if t >= D_: r['pernas'] = [-84, -84]
mel.extra = sentada
for q in (('veia', 6.6, 8.6), ('excl', 27.6, 29.2), ('veia', 35.9, 37.6), ('cora', 41.4, 42.7)): ep.simbolo('mel', *q)

# ---- objetos
def bolsa(t, k):
    if not C <= t < 38.2: return None
    x, z = .42, -48.55
    if t > 37.6: u = suave(t, 37.6, 38.1); x, z = .42 - .2 * u, -48.55 + .8 * u
    return parado((x, -60, z), 180 + 14, dict(tampa=E(1, rx=ch(t, (C, 0), (26.9, 0), (27.4, 138), (29.55, 138), (29.7, 0)))))
def pedras(t, k):
    if not 27.0 <= t < 29.68: return None
    r = random.Random(2); u = suave(t, 27.1, 27.5); return parado((.42, -60, -48.55), 0, {f'g{i}': [70 + r.uniform(-30, 30), r.uniform(0, 360), 0, 16 * r.uniform(-.22, .22), 24 - 16 * (.40 + r.uniform(0, .17) * u), -16 * r.uniform(-.13, .13), .20 * u + .001, .20 * u + .001, .20 * u + .001] for i in range(22)}, 1)
ep.objeto('bolsa', bonecos.bolsa(ep.saida), bolsa); ep.objeto('pedras', bonecos.item_solto(ep.saida, 'pedras', 'minecraft:diamond'), pedras)
P1 = bonecos.placa(ep.saida, 'p1', dict(a=[('6:00', '#ff5a4a', 330)]), larg=16, alt=9); P1['luz'] = 13; ep.objeto('p1', P1, lambda t, k: parado((-1.85, -57.35, 2.92), 180, {f'a{i}': E(1) for i in range(5)}) if t < A or t >= D_ else None)
P2 = bonecos.placa(ep.saida, 'p2', dict(a=[('MEUS 10', '#ffffff', 210)]), larg=10, alt=6); P2['luz'] = 12; ep.objeto('p2', P2, lambda t, k: parado((.5, -59.32, -.5), 180, {**{f'a{i}': E(1) for i in range(5)}, 'tab': E(1, rx=-18)}) if t >= D_ else None)

# ---- efeitos
for t in (9.5, 9.85, 10.2, 10.55, 10.9): ep.ev(t, *[f'particula crit {48.5 + ep.r.uniform(-.3, .3):.2f} {-58.6 + ep.r.uniform(-.3, .3):.2f} .85 {ep.r.uniform(-.2, .2):.2f} .1 -.2' for _ in range(4)])
ep.ev(11.08, 'bloco 48 -59 1 air', 'bloco 48 -60 1 air'); ep.fumaca(11.08, 48.5, -58.8, .9, 22, 'poof', .5)
for i in range(16): ep.ev(19.45 + i * .03, *[f'particula splash {-48 + ep.r.uniform(-.7, .7):.2f} -60.0 {2.4 + ep.r.uniform(-.5, .5):.2f} {ep.r.uniform(-.3, .3):.2f} .5 {ep.r.uniform(-.3, .3):.2f}' for _ in range(6)])
for i in range(60): ep.ev(20 + i * .1, f'particula falling_water {-48 + ep.r.uniform(-.35, .35):.2f} {ep.r.uniform(-59.6, -58.3):.2f} {2.25 + ep.r.uniform(-.25, .1):.2f} 0 0 0')
for i in range(26): ep.ev(B + i * .08, f'particula fishing {-48 + ep.r.uniform(-.2, .2):.2f} -60.02 {4 + ep.r.uniform(-.2, .2):.2f} 0 0 0')
ep.fumaca(24.95, -48, -58.7, 1.8, 8, 'cloud', .2); ep.fumaca(29.62, .42, -59.4, -48.5, 8, 'poof', .2); ep.fumaca(38.1, .3, -59.8, -47.5, 8); ep.fumaca(42.8, 3.2, -59.8, -41.6, 8)
for i in range(5): ep.ev(41.6 + i * .3, f'particula heart {4.2 + ep.r.uniform(-.5, .5):.2f} -57.9 -41.6 0 0 0')

# ---- cenário
m = Mundo(5, 3500); F, B_ = m.F, m.B
m.volta(0, -22); F(-7, -60, -8, 7, -50, 14, 'air'); F(-7, -61, -8, 7, -61, 14, 'grass_block'); F(-82, -60, -9, -27, -48, 18, 'air'); F(-82, -61, -9, -27, -61, 18, 'grass_block'); [F(-82, y, 18, -27, y + 9, 46, 'air') for y in (-60, -50, -40, -30)]; F(-82, -61, 18, -27, -61, 46, 'grass_block'); m.morro(-50, 44, 17, 11); m.morro(-70, 38, 14, 9); m.morro(-28, 40, 13, 10); m.morro(-52, 74, 26, 40, .38, .70); F(-12, -60, -62, 12, -46, -30, 'air'); F(-12, -61, -62, 12, -61, -30, 'grass_block')
# quarto
F(-4, -61, -5, 4, -61, 4, 'spruce_planks'); F(-4, -60, -5, 4, -56, 4, 'white_terracotta hollow'); F(-4, -60, -5, 4, -59, 4, 'birch_planks hollow'); F(-3, -60, -4, 3, -57, 3, 'air'); F(-4, -56, -5, 4, -56, 4, 'dark_oak_planks'); [F(x, -57, -4, x, -57, 3, 'spruce_log[axis=z]') for x in (-3, 3)]
F(1, -58, 4, 2, -58, 4, 'glass'); F(-4, -59, 0, -4, -58, 1, 'glass'); F(4, -59, -1, 4, -58, 0, 'glass'); [F(x, -59, 3, x, -57, 3, 'air') for x in (0,)]
B_(0, -60, -1, 'cyan_bed[facing=north,part=foot]'); B_(0, -60, -2, 'cyan_bed[facing=north,part=head]'); F(-1, -60, 0, 1, -60, 2, 'light_blue_carpet'); F(0, -60, 1, 0, -60, 1, 'white_carpet')
[F(x, -60, 3, x, -59 + (x == -3), 3, 'bookshelf') for x in (-3, -2)]; B_(-3, -57, 3, 'air'); B_(2, -60, 3, 'barrel[facing=up]'); B_(2, -59, 3, 'potted_poppy'); B_(3, -60, 3, 'chest[facing=west]'); B_(3, -59, 3, 'lantern'); B_(-3, -60, 1, 'crafting_table'); B_(-3, -59, 1, 'candle[candles=3,lit=true]'); B_(3, -60, 1, 'spruce_stairs[facing=east]')
B_(1, -60, 0, 'spruce_stairs[facing=south]'); B_(-1, -60, -2, 'spruce_planks'); B_(-1, -59, -2, 'lantern'); B_(1, -60, -2, 'spruce_planks'); B_(1, -59, -2, 'potted_cornflower'); F(0, -57, 1, 0, -57, 1, 'lantern[hanging=true]'); B_(0, -57, -2, 'light[level=9]'); [B_(3, y, -3, 'bookshelf') for y in (-60, -59, -58)]
B_(1, -60, 0, 'air'); B_(0, -60, 0, 'light_blue_carpet')
# mina
F(38, -61, -10, 60, -61, 12, 'stone'); F(38, -60, -10, 60, -52, 12, 'stone'); F(47, -60, -9, 49, -58, 0, 'air'); F(46, -60, 3, 51, -57, 7, 'air'); F(48, -60, 2, 48, -58, 2, 'air')
for _ in range(260):
    x, y, z = m.r.randint(43, 54), m.r.randint(-61, -56), m.r.randint(-9, 8); m.P.append(f'execute unless block {x} {y} {z} air run setblock {x} {y} {z} ' + m.r.choice(['andesite', 'tuff', 'cobblestone', 'coal_ore', 'iron_ore', 'gold_ore', 'diamond_ore', 'deepslate', 'mossy_cobblestone', 'gravel'] if y > -61 else ['gravel', 'cobblestone', 'andesite']))
F(47, -60, 1, 49, -58, 1, 'stone'); B_(47, -59, 1, 'diamond_ore'); B_(49, -58, 1, 'iron_ore'); B_(49, -60, 1, 'coal_ore'); B_(47, -57, 1, 'gold_ore'); B_(48, -59, 1, 'cracked_stone_bricks'); B_(48, -58, 1, 'diamond_ore')
for z in (-6, -1): F(47, -60, z, 47, -58, z, 'oak_fence'); F(49, -60, z, 49, -58, z, 'oak_fence'); F(47, -57, z, 49, -57, z, 'oak_planks'); B_(48, -58, z, 'lantern[hanging=true]')
for x, z in ((46, 5), (51, 5), (48, 6)): B_(x, -60, z, 'lantern')
B_(48, -57, 2, 'light[level=12]'); F(48, -60, -9, 48, -60, -1, 'rail')
# rio
F(-80, -63, 2, -28, -61, 15, 'water'); F(-80, -64, 2, -28, -64, 15, 'sand')
for x in range(-80, -27):
    j = round(1.2 * math.sin(x * .4) + 1.0); j > 0 and not -50 <= x <= -46 and F(x, -63, 2, x, -61, 1 + j, 'grass_block'); k = round(1.6 * math.sin(x * .25 + 1)); F(x, -63, 14 + k, x, -61, 17, 'grass_block')
F(-49, -61, -4, -47, -61, 1, 'spruce_planks'); [F(x, -61, 0, x, -59, 0, 'spruce_fence') for x in (-50, -46)]; [B_(x, -58, 0, 'lantern') for x in (-50, -46)]; B_(-49, -60, -2, 'barrel[facing=up]'); B_(-49, -59, -2, 'potted_dandelion')
for _ in range(26): x, z = m.r.randint(-68, -34), m.r.randint(4, 13); abs(x + 48) > 2 and m.P.append(f'execute if block {x} -61 {z} water run setblock {x} -60 {z} lily_pad')
# sua casa por fora
F(-1, -61, -58, 1, -61, -44, 'dirt_path'); m.casa(-5, -43, 7, 6, 3, 'white_terracotta', 'dark_oak_planks'); 
for x, z in ((-3, -52), (3, -52), (-3, -46), (4, -47)): m.lampiao(x, z)
F(-9, -61, -46, -6, -61, -42, 'farmland[moisture=7]'); F(-9, -60, -46, -6, -60, -42, 'wheat[age=7]'); [F(a, -60, b, c, -60, d, 'oak_fence') for a, b, c, d in ((-10, -47, -5, -47), (-10, -47, -10, -41))]; B_(5, -60, -44, 'hay_block'); B_(6, -60, -44, 'hay_block'); B_(5, -59, -44, 'pumpkin'); B_(6, -60, -46, 'barrel[facing=up]')
livre = lambda x, z: (abs(x) < 6 and abs(z) < 7) or (36 < x < 62 and -12 < z < 14) or (-82 < x < -26 and -5 < z < 18) or (abs(x) < 11 and -62 < z < -34)
m.floresta(livre, 300, 12, 62, 0, -22); m.flores(lambda x, z: (abs(x) < 6 and abs(z) < 7) or abs(x) < 2 or -6 < x < 4 and -45 < z < -35 or x < -5 and -48 < z < -40, 420, 16, 0, -48); m.flores(lambda x, z: -51 < x < -45 or 1 < z < 16, 260, 16, -48, 4)
for x, z, a in ((-9, -37, 'cherry'), (8, -38, 'oak'), (11, -46, 'cherry'), (-13, -50, 'birch'), (-56, 20, 'cherry'), (-42, 20, 'oak'), (-48, 23, 'cherry'), (-38, 19, 'birch')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
ep.cenario = m.fim()

# ---- som
ambiente(som); som.do_jogo('mob/chicken/say2', 4.6, .03, .6); alegre(som, .1, 9.0, .045)
for t in (9.5, 9.85, 10.2, 10.55, 10.9): som.do_jogo(f'dig/stone{1 + int(t * 10) % 4}', t, .11)
som.do_jogo('dig/stone1', 11.08, .2); som.batida(11.1, .5, 60, .8); alegre(som, 11.3, 17.2, .05, r=247); alegre(som, B + .1, 18.6, .03, .3); som.do_jogo('liquid/swim1', 20.2, .06); alegre(som, 20.4, 26.0, .045)
alegre(som, C + .1, 29.5, .045); som.do_jogo('dig/wood1', 29.62, .12)
for i, f in enumerate((1047, 1319, 1568, 2093)): som.sino(27.55 + i * .07, (f, f * 2.01), .05, 4)
doce(som, 29.9, 35.2, .028); alegre(som, 35.8, 37.9, .055, .17, 330); doce(som, 40.6, 43.2, .03); som.sino(45.0, (523, 784), .04, 3); doce(som, D_ + .2, 46.4, .024); alegre(som, 46.6, 52.1, .045)
gr = passa(som.g.normal(0, 1, len(som.n)), 'band', [4300, 4800]) * (np.sin(2 * np.pi * 19 * som.n) > 0) * (np.sin(2 * np.pi * .8 * som.n) > -.1); som.seco += gr * .008 * som.curva((0, 1), (3, .6), (9.1, .6), (9.2, 0), (43.3, 0), (43.5, 1), (53, 1))
for i in range(12): som.do_jogo(f'step/grass{1 + i % 6}', 37.9 + i * .14, .05, .8, .1)
# ---- a pescaria: dois segundos e meio a mais, para você puxar achando que é peixe
G = 2.5; ep.abre(19.4, G); ep.fala('eu', 18.75, 'x', *X)
P0 = 21.3                                   # o puxão
ep.maos = [q for q in ep.maos if q[2] != 'pesca'] + [(B, 18.6, 'pesca'), (18.6, P0 + .1, 'puxa'), (P0 + .1, 23.2, 'pesca')]
ep.MAOS = dict(ep.MAOS, pesca=lambda t: ([-62 + 3 * S(t * 1.6), -2, 0], [40, 0, 0]), puxa=lambda t: ([-60 - 16 * abs(S(t * 7)) - 8 * t, -4, 6 * S(t * 23)], [40, 0, 0]))
i = next(i for i, p in enumerate(ep.planos) if p[0] == B); a, b, c, m_, f_, g_ = ep.planos[i]
ep.planos[i] = (a, b, [(B, (-48, -58.35, .2)), (18.6, (-48, -58.35, .2)), (P0 - .1, (-48, -58.4, .05)), (P0 + .2, (-48, -58.3, -.55)), (22.3, (-48, -58.35, -.35)), (b, (-48, -58.4, -.2))],
    [(B, (-48, -59.9, 4)), (18.5, (-48, -59.9, 3.6)), (P0 - .05, (-48, -59.7, 3.2)), (P0 + .28, (-48, -57.9, 2.7)), (P0 + .75, (-48, -59.05, 2.3)), (23.9, (-48, -59.05, 2.3)), (24.3, (-48.6, -58.9, 12)), (25.0, (-47.4, -58.9, 12)), (25.4, (-48, -59.0, 2.3)), (b, (-48, -58.95, 2.2))], f_, g_)
mel.onde = [k for k in mel.onde if not B <= k[0] < 23] + [(B, (-48, -3.6, 3.2)), (P0 - .02, (-48, -3.4, 3.2)), (P0 + .30, (-48, .55, 2.75)), (P0 + .42, (-48, .62, 2.65)), (P0 + .75, (-48, -.75, 2.3)), (P0 + 1.1, (-48, -.78, 2.3))]; mel.onde.sort(key=lambda k: k[0])
mel.gestos = [q for q in mel.gestos if not 21 < q[0] < 23.2] + [(P0, P0 + .75, 'cai'), (P0 + 1.0, 23.6, 'oferece')]; mel.espanto += [(P0 - .1, 0), (P0, 1), (P0 + 1, .3)]; mel.espanto.sort(key=lambda k: k[0]); mel.pulos.append((P0, P0 + .01, 0, 1))
ep.evs = [e for e in ep.evs if not (19 < e[0] < 23 and 'splash' in e[1])]; ep.treme = [q for q in ep.treme if not 21 < q[0] < 23]; ep.tremor(18.7, .5, 1.2); ep.tremor(P0, 1.6, 4)
for t0, n in ((18.7, 60), (P0, 26), (P0 + .72, 26)):
    for i in range(n): ep.ev(t0 + i * (.043 if n == 60 else .012), *[f'particula {"splash" if n < 60 or j else "bubble_pop"} {-48 + ep.r.uniform(-.6, .6):.2f} -59.98 {(3.2 if t0 < P0 + .5 else 2.4) + ep.r.uniform(-.5, .5):.2f} {ep.r.uniform(-.3, .3):.2f} .5 {ep.r.uniform(-.3, .3):.2f}' for j in range(4)])
for i in range(22): ep.ev(P0 + .05 + i * .03, *[f'particula falling_water {-48 + ep.r.uniform(-.5, .5):.2f} {ep.r.uniform(-59.2, -57.6):.2f} {2.6 + ep.r.uniform(-.4, .3):.2f} 0 0 0' for _ in range(3)])
som.do_jogo('random/splash', 18.62, .10); som.do_jogo('entity/bobber/retrieve1', P0, .14); som.do_jogo('liquid/heavy_splash', P0 + .74, .2); vupt(som, P0, .06, 300, 2600, .4)
for i in range(16): som.tambor(18.75 + i * .16, .12 + i * .035, 70)
ep.legendas(); ep.grava('XLIGHT_R=0.90\nXLIGHT_G=1.10\nXLIGHT_B=1.50\n', eco=.25)
