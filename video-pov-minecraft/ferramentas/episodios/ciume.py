"""4. Eu NÃO tô com ciúme"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
from luta import estilhacos
ep = Episodio('ciume', sys.argv[1], 48.6, 11); som = ep.som
for f in (('eu', 3.0, 'e', 0, 2.2), ('mel', 6.0, 'm', 1.81, 2.6), ('eu', 8.0, 'e', 3.25, 4.88), ('mel', 10.3, 'm', 4.97, 6.12), ('eu', 12.5, 'e', 5.72, 8.32), ('mel', 15.7, 'm', 6.98, 10.42), ('eu', 23.9, 'e', 9.12, 10.3),
          ('eu', 26.5, 'e', 11.12, 13.0), ('mel', 28.9, 'm', 11.4, 12.4), ('eu', 31.0, 'e', 13.75, 16.8), ('eu', 34.6, 'e', 17.43, 19.95), ('mel', 38.2, 'm', 13.25, 15.2), ('mel', 43.3, 'm', 16.92, 21.05)): ep.fala(*f)
A, D_, C, G = 2.45, 21.7, 23.6, 60.5      # viro para a Mel · porta de casa · dentro da casa · x da casa
R1, R2 = 18.0, 19.25                       # raios
ep.hora = [(0, 5600), (15.6, 5600), (17.2, 13400), (D_ - .01, 13500), (D_, 5200), (60, 5400)]
# ---- câmera
ep.plano(0, A, [(0, (.5, -58.35, -.9)), (A, (.5, -58.38, -.95))], [(0, (.55, -58.65, 1.4)), (1.7, (.55, -58.6, 1.4)), (A, (.2, -58.5, 1.4))], [(0, 56), (1.0, 50), (A, 44)])
ep.plano(A, D_, [(A, (.4, -58.38, -.95)), (7, (.3, -58.38, -.95)), (12.3, (.2, -58.38, -.95)), (15, (-.1, -58.38, -.95)), (15.6, (.1, -58.38, -.95)), (20, (.35, -58.38, -.95)), (D_, (.35, -58.38, -.95))],
    [(A, (-1.2, -58.4, .6)), (2.75, (-2.7, -58.45, -.9)), (3.6, (-1.0, -58.75, -.95)), (4.6, (-1.0, -58.75, -.95)), (5.1, (-2.7, -58.45, -.95)), (6.75, (-2.7, -58.45, -.95)), (7.0, (-2.3, -58.8, -.85)), (7.7, (-2.3, -58.8, -.85)), (8.1, (-2.7, -58.4, -.95)), (11.2, (-2.7, -58.4, -.95)), (11.45, (-4.9, -57.9, -1.6)), (12.1, (-4.9, -57.9, -1.6)), (12.5, (-2.7, -58.4, -.95)), (19.5, (-2.7, -58.35, -.95)), (19.9, (-1.6, -58.52, -.9)), (20.9, (-1.6, -58.52, -.9)), (21.4, (-2.7, -58.4, -.95)), (D_, (-2.7, -58.4, -.95))],
    [(A, 62), (3, 52), (5.2, 46), (6.7, 40), (7.0, 44), (8.1, 48), (10.2, 40), (10.4, 52), (11.4, 54), (12.6, 48), (15, 36), (15.6, 56), (19.5, 60), (20, 54), (D_, 48)])
ep.plano(D_, C, [(D_, (G, -58.38, -8.2)), (22.5, (G, -58.38, -6.6)), (C, (G, -58.3, -6.9))], (G, -58.75, -4), [(D_, 56), (C, 64)])
ep.plano(C, 60, [(C, (G, -58.3, -3.2)), (26.2, (G, -58.35, -2.2)), (41.9, (G, -58.38, -2.1)), (60, (G, -58.38, -1.9))],
    [(C, (G - 2.4, -58.6, .5)), (24.7, (G + 1.8, -58.0, .8)), (25.5, (G + 1.6, -58.0, .8)), (26.2, (G + 1.05, -58.45, .1)), (30.2, (G + 1.05, -58.45, .1)), (30.8, (G - .35, -57.9, 2.2)), (32.6, (G - .35, -58.0, 2.2)), (34.2, (G - .35, -59.05, 1.5)), (37.0, (G - .35, -59.0, 1.5)), (37.6, (G + 1.05, -58.45, .1)), (40.4, (G + 1.05, -58.5, .1)), (40.9, (G + .9, -58.65, .0)), (42.6, (G + 1.05, -58.45, .1)), (60, (G + 1.05, -58.42, .1))],
    [(C, 68), (25.5, 66), (26.4, 50), (30.2, 44), (30.9, 66), (32.6, 66), (34.3, 46), (37.0, 40), (37.7, 48), (40, 36), (41, 52), (43, 50), (48, 42)])
ep.mao(.9, A, 'segura'); ep.mao(A, 5.0, 'mostra'); ep.mao(12.6, 15.0, 'aponta'); ep.mao(19.6, 21.2, 'queimada'); ep.mao(22.2, 22.9, 'aponta'); ep.mao(40.3, 41.7, 'mostra')
ep.MAOS = dict(ep.MAOS, mostra=lambda t: ([-78 + 3 * S(t * 3), -16, 0], [40, 0, 0]), queimada=lambda t: ([-58 + 3 * S(t * 9), 4, 0], [40, 0, 0]))
ep.ev(1.35, 'item bracos mainhand minecraft:poppy'); ep.ev(5.6, 'item bracos mainhand minecraft:air'); ep.ev(17.0, 'item bracos mainhand minecraft:poppy'); ep.ev(R2 + .02, 'item bracos mainhand minecraft:dead_bush'); ep.ev(D_, 'item bracos mainhand minecraft:air'); ep.ev(39.9, 'item bracos mainhand minecraft:poppy'); ep.ev(41.35, 'item bracos mainhand minecraft:air')
for q in ((6.9, .8, 7), (10.55, 2.6, 4), (R1, 2.2, 4), (R2, 3.2, 4), (22.75, 2.0, 4)): ep.tremor(*q)
# ---- a aldeã
def alde(t, k):
    if t > A: return None
    f = suave(t, .15, .6) * (1 - suave(t, 1.6, 2.0)); fala = abs(S(t * 13)) * .5 if .2 < t < 1.1 else 0
    return parado((.55, -60, 1.5), 180, dict(cara=E(1, rx=6 * S(t * 3) + 14 * f, ry=5 * S(t * 1.3)), nariz=E(1, rx=-8 * fala), bracos=E(1, rx=-16 * f), tronco=E(1, rx=5 * f)))
AV = bonecos.aldeao(ep.saida, 'aldea', 'fletcher'); AV['luz'] = 14; ep.objeto('aldea', AV, alde)
ep.objeto('florzinha', bonecos.item_solto(ep.saida, 'florzinha', 'minecraft:poppy'), lambda t, k: parado(vetor(t, [(0, (.55, -58.95, 1.05)), (.8, (.55, -58.8, .75)), (1.35, (.35, -58.85, -.1))]), 0, dict(g0=[0, 0, 8 * S(t * 4), 0, 22, 0, .5, .5, .5])) if t < 1.35 else None)
# ---- a Mel
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png')); mel.visual['luz'] = 14
M1, M2 = (-2.7, 0, -.95), (G + 1.05, 0, .15)
mel.onde = [(0, (2.35, -.62, 6.7)), (.5, (2.35, -.48, 6.7)), (A - .01, (2.35, -.5, 6.7)), (A, M1), (D_ - .01, M1), (D_, M2), (60, M2)]
mel.giro = [(0, 165), (A - .01, 165), (A, 270), (D_ - .01, 270), (D_, 172), (60, 172)]
mel.olha = [(0, (0, 0)), (A, (0, 0)), (5.0, (4, 0)), (5.8, (0, 0)), (7.0, (10, 0)), (8, (0, 0)), (9.6, (0, 34)), (10.2, (-4, 0)), (12.2, (2, 0)), (13.2, (0, 22)), (15.0, (0, 0)), (17.6, (6, 0)), (D_, (0, 0)), (27.4, (2, 0)), (28.7, (-10, 44)), (30.4, (-10, 44)), (31.4, (0, 30)), (33.5, (6, 30)), (36.6, (10, 26)), (38.1, (20, 30)), (40.2, (24, 8)), (40.9, (8, -6)), (42.2, (18, 0)), (43.2, (0, 0))]
mel.inclina = [(0, 0), (A, 0), (5.8, -4), (8, 9), (10.2, 0), (12.6, -7), (15.4, 0), (16.4, -9), (17.4, 9), (D_, 0), (26.6, 9), (28.8, -10), (31, 6), (37.9, 13), (40.4, 6), (43.2, -8), (45.4, 10), (47.4, -9)]
mel.gestos = [(A, 6.9, 'xicara'), (7.0, 8.0, 'solto'), (8.4, 10.1, 'costas'), (10.2, 11.6, 'punhos'), (12.3, 15.4, 'costas'), (15.6, 16.6, 'ombros'), (16.6, D_ - .05, 'punhos'), (D_, 28.4, 'costas'), (28.7, 30.6, 'ombros'), (31, 37.4, 'dedinhos'), (37.9, 40.2, 'rosto'), (40.6, 41.4, 'oferece'), (41.5, 43.0, 'abraca'), (43.4, 45.9, 'aponta'), (46.6, 48.5, 'acena')]
GESTOS.update(xicara=lambda t: ([-66 + 1.5 * S(t * 2), -18, 0], [-10, 0, -8]), punhos=lambda t: ([-26 + 3 * S(t * 41), 0, 16], [-26 + 3 * S(t * 43), 0, -16]))
mel.bravo = [(0, 1), (A - .01, 1), (A, 0), (5.2, 0), (5.7, .5), (7, .9), (8.2, .1), (10.0, .2), (10.2, 1), (12.4, .2), (15.2, .3), (15.7, 1), (D_ - .01, 1), (D_, 0)]
mel.espanto = [(0, .3), (A, .5), (3.2, .3), (5.4, 0), (12.6, 0), (14.7, 0), (15.0, 1), (16, .2), (D_, .4), (30.3, .2), (30.9, 1), (33, .7), (37.8, .4), (40.5, .4), (40.9, 1), (42.5, .4), (43.4, .2)]
mel.triste = [(0, 0), (30.8, 0), (34.6, .3), (37.9, .7), (40.6, .4), (41.2, 0)]
mel.cor = [(0, 0), (14.6, .1), (15.1, .7), (17, .5), (D_, .2), (28.7, .35), (31, .6), (34.6, .8), (37.6, 1), (40.6, 1), (43.4, .7), (48, .6)]
mel.feliz = [(8.5, 10.0), (29.75, 30.4), (38.0, 40.1), (41.6, 42.9), (47.2, 48.3)]; mel.pulos = [(40.75, 41.1, .12, 1), (15.0, 15.25, .06, 1)]; mel.folego = [(0, 1), (10, 1), (10.4, 2.4), (12, 1), (15.5, 2.6), (D_, 1), (37, 1.8)]
for q in (('veia', .7, A - .05), ('veia', 5.9, 7.6), ('veia', 10.3, 11.9), ('excl', 14.95, 15.7), ('veia', 15.9, 19.8), ('excl', 30.85, 32.0), ('cora', 40.9, 42.9)): ep.simbolo('mel', *q)
# xícara, flor no cabelo
XV = bonecos.caneca(ep.saida); XV['luz'] = 14; ep.objeto('xicara', XV, lambda t, k: parado((-2.02 + .012 * S(t * 60) * suave(t, 5.6, 6.9), -58.98 + .03 * S(t * 2), -.72), 90, dict(copo=E(.74), cafe=E(1), faixa=E(1))) if A <= t < 6.9 else None)
estilhacos(ep, 'cacos', 'minecraft:quartz', [(6.9, (-2.0, -58.85, -.72), .35), (10.55, (-4.6, -58.0, -1.6), .5), (R1, (-4.6, -58.2, .6), .6)], 14, .28)
def no_cabelo(t, k):
    if t < D_: return None
    r = mel.quadro(ep, t + DESL, k); g = math.radians(r['giro']); a = math.radians(r['cabeca'][2]); x, y = -.27, .37; x, y = x * math.cos(a) + y * math.sin(a), -x * math.sin(a) * -1 + y * math.cos(a)
    return parado((r['p'][0] - x * math.cos(g), r['p'][1] + 1.5 + y, r['p'][2] - x * math.sin(g)), r['giro'], dict(g0=[0, 0, 24, 0, 24, -4.35, .4, .4, .4]))
ep.objeto('nocabelo', bonecos.item_solto(ep.saida, 'nocabelo', 'minecraft:poppy'), no_cabelo)
# aura de raiva e raios
aura(ep, 'raiva', '#ff2e4a', '#7a0a1c', lambda t: (M1[0], -60, M1[2]), lambda t: ch(t, (10.1, 0), (10.3, .7), (11.6, 0), (15.7, 0), (16.6, .9), (R1, 1.4), (20.6, .8), (21.4, 0)) if 10 < t < D_ else 0)
RV = bonecos.energia(ep.saida, 'raio', '#d9d2ff', '#6a5ae0')
def raio(t, k):
    h = next((h for h in (R1, R1 + .18, R2, R2 + .16) if h <= t < h + .12), None)
    if h is None: return None
    r = random.Random(int(h * 100) + k // 2); x, z = (-3.9, .12) if h < 18.5 else (-3.9, -2.0); P = [(r.uniform(-.7, .7) * min(1, i / 2), 11 * i / 8, r.uniform(-.7, .7) * min(1, i / 2)) for i in range(9)]; pe = {q['nome']: NADA for q in RV['pecas']}
    for i, (a, b) in enumerate(zip(P, P[1:])): pe[f'l{i * 2}'] = risco(a, b, .8); pe[f'l{i * 2 + 1}'] = risco(a, b, 1.9)
    return parado((x, -60, z), 0, pe, 1)
ep.objeto('raio', RV, raio)
# avalanche na porta
estilhacos(ep, 'av1', 'minecraft:poppy', [(22.75, (G, -58.9, -4.6), .8)], 22, .7, 3); estilhacos(ep, 'av2', 'minecraft:cornflower', [(22.8, (G, -58.6, -4.6), .9)], 20, .7, 4); estilhacos(ep, 'av3', 'minecraft:oxeye_daisy', [(22.85, (G, -58.3, -4.6), .7)], 20, .7, 5)
# a flor gigante e o bilhete
ep.objeto('gigante', bonecos.item_solto(ep.saida, 'gigante', 'minecraft:poppy'), lambda t, k: parado((G - .35, -60, 2.35), 180, dict(g0=[0, 0, 2.5 * S(t * 1.6), 0, 24 - 16 * 2.0, 0, 3.6, 3.6, 3.6])) if t >= C else None)
PV = bonecos.placa(ep.saida, 'bilhete', dict(a=[('A MINHA', '#ffffff', 190), ('É MAIOR', '#ff9ac0', 200)]), larg=14, alt=9); PV['luz'] = 14; ep.objeto('bilhete', PV, lambda t, k: parado((G - .35, -59.22, 1.5), 180, {**{f'a{i}': E(1) for i in range(5)}, 'tab': E(1, rx=-12)}) if t >= C else None)
# ---- efeitos
ep.fumaca(6.9, -2.15, -59.0, -.5, 2, 'poof', .1); ep.fumaca(10.55, -4.7, -58, -1.6, 12, 'poof', .5); ep.fumaca(R1, -4, -59.6, .12, 8, 'cloud', .4); ep.fumaca(R2, -3.9, -59.6, -2.0, 8, 'cloud', .4); None
for i in range(7): ep.ev(R2 + .3 + i * .28, 'particula smoke -.55 -59.0 -.62 0 .015 0')
ep.ev(10.55, *[f'bloco -5 {y} {z} {b}' for y, z, b in ((-58, -2, 'cracked_stone_bricks'), (-57, -2, 'cobblestone'), (-58, -1, 'cobblestone'), (-59, -2, 'cobblestone'), (-58, -3, 'cracked_stone_bricks'), (-57, -1, 'cracked_stone_bricks'))]); ep.ev(R1, *[f'bloco -5 {y} {z} {b}' for y, z, b in ((-58, 0, 'cobblestone'), (-57, 0, 'cracked_stone_bricks'), (-59, 0, 'cobblestone'), (-59, -1, 'cracked_stone_bricks'))])
ep.ev(22.7, f'bloco 60 -60 -4 spruce_door[facing=south,half=lower,open=true]', f'bloco 60 -59 -4 spruce_door[facing=south,half=upper,open=true]')
for i in range(40): ep.ev(22.75 + i * .02, f'particula cherry_leaves {G + ep.r.uniform(-.8, .8):.2f} {ep.r.uniform(-59.5, -57.8):.2f} {ep.r.uniform(-5.4, -4.6):.2f} 0 0 -.1')
for i in range(110): ep.ev(C + i * .22, f'particula cherry_leaves {G + ep.r.uniform(-3, 3):.2f} -56.8 {ep.r.uniform(-1.5, 3):.2f} 0 0 0')
for i in range(6): ep.ev(41 + i * .25, f'particula heart {G + 1.05 + ep.r.uniform(-.5, .5):.2f} -57.8 .1 0 0 0')
for i in range(8): ep.ev(37.9 + i * .22, f'particula poof {G + 1.05 + ep.r.uniform(-.2, .2):.2f} -58.0 .1 0 .06 0')
ep.camadas = dict(cor='eq=gamma=1.16:saturation=1.10', brilho=.3, clarao=[[R1, .03, .22, .6], [R2, .03, .25, .75]], linhas=[[10.3, 11.1], [17.9, 19.3]])
# ---- cenário 1: o jardim
m = Mundo(21, 5600); F, B_ = m.F, m.B; m.volta(0, 0); F(-16, -60, -14, 16, -46, 24, 'air'); F(-16, -61, -14, 16, -61, 24, 'grass_block')
m.casa(-12, -5, 7, 8, 3, 'white_terracotta', 'dark_oak_planks', frente=1); F(-5, -59, 1, -5, -58, 2, 'glass'); B_(-4, -58, -3, 'wall_torch[facing=east]'); [B_(-4, -60, z, b) for z, b in ((-4, 'barrel[facing=up]'), (1, 'flowering_azalea'), (2, 'azalea'), (-3, 'potted_fern'))]; B_(-4, -59, -4, 'potted_red_tulip')
[B_(-4, -60, z, b) for z, b in ((-2, 'flowering_azalea'), (-1, 'potted_allium'), (0, 'barrel[facing=up]'))]; B_(-4, -59, 0, 'potted_pink_tulip'); [B_(-4, y, z, 'vine[west=true]') for y, z in ((-57, 1), (-58, 1), (-57, 0), (-57, -3), (-59, 1))]; [B_(-4, -57, z, 'spruce_trapdoor[facing=east,half=top]') for z in (-2, -1)]; [B_(-4, -56, z, b) for z, b in ((-2, 'potted_red_tulip'), (-1, 'potted_cornflower'))]; F(-5, -60, -5, -5, -60, 3, 'stone_bricks'); [F(-5, -60, z, -5, -57, z, 'oak_log') for z in (-3, 1)]
F(-3, -61, -2, 1, -61, 1, 'dirt_path'); F(0, -61, 2, 1, -61, 12, 'dirt_path'); [B_(x, -60, 5, b) for x, b in ((1, 'flowering_azalea_leaves[persistent=true]'), (2, 'azalea_leaves[persistent=true]'), (3, 'flowering_azalea_leaves[persistent=true]'), (4, 'azalea_leaves[persistent=true]'))]; [B_(x, -60, 5, 'flowering_azalea_leaves[persistent=true]') for x in (-1, -2, -3)]
B_(3, -60, 1, 'spruce_fence'); B_(3, -59, 1, 'white_carpet'); m.lampiao(-2, 3); m.lampiao(5, 3); F(3, -61, 9, 8, -61, 13, 'water'); F(3, -62, 9, 8, -62, 13, 'sand'); B_(5, -60, 11, 'lily_pad'); m.casa(-8, 15, 7, 6, 3, 'pink_terracotta', 'spruce_planks'); m.casa(5, 17, 7, 6, 3, 'light_blue_terracotta', 'oak_planks')
livre = lambda x, z: (-15 < x < 13 and -9 < z < 25) or abs(x - 60) < 16 and -26 < z < 14
m.floresta(livre, 260, 13, 60, 0, 2); m.flores(lambda x, z: x < 2 and -4 < z < 3 or x in (0, 1) and z < 13 or 13 < z or x < -4 and z < 4, 520, 14, 0, 6)
for x, z, a in ((8, 6, 'cherry'), (-9, 9, 'cherry'), (0, 21, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-1, -60, 0, 2, -56, 4, 'air'); F(2, -60, 6, 2, -57, 7, 'air')
# ---- cenário 2: a casa lotada
f = 60; F(f - 13, -60, -25, f + 13, -46, 13, 'air'); F(f - 13, -61, -25, f + 13, -61, 13, 'grass_block'); F(f - 4, -61, -4, f + 4, -61, 5, 'moss_block'); F(f - 4, -60, -4, f + 4, -55, 5, 'birch_planks hollow'); F(f - 4, -60, -4, f + 4, -60, 5, 'oak_planks hollow'); F(f - 3, -60, -3, f + 3, -56, 4, 'air'); [F(x, -60, z, x, -55, z, 'oak_log') for x in (f - 4, f + 4) for z in (-4, 5)]
B_(f, -60, -4, 'spruce_door[facing=south,half=lower]'); B_(f, -59, -4, 'spruce_door[facing=south,half=upper]'); [B_(f + a, -58, -4, 'glass') for a in (-2, 2)]; [B_(f + a, -59, -4, 'glass') for a in (-2, 2)]; [B_(f + a, -58, -5, 'wall_torch[facing=north]') for a in (-1, 1)]
for i in range(5): F(f - 5, -55 + i, -5 + i, f + 5, -55 + i, 6 - i, 'dark_oak_planks')
F(f, -61, -20, f, -61, -5, 'dirt_path'); m.lampiao(f - 2, -8); m.lampiao(f + 2, -8); [B_(f + a, -60, -5, b) for a, b in ((-3, 'flowering_azalea'), (-2, 'potted_pink_tulip'), (2, 'potted_allium'), (3, 'flowering_azalea'))]
r = m.r; ALTAS = ('peony', 'rose_bush', 'sunflower', 'lilac'); BAIXAS = ('poppy', 'dandelion', 'cornflower', 'allium', 'oxeye_daisy', 'pink_tulip', 'red_tulip', 'orange_tulip', 'white_tulip', 'azure_bluet', 'lily_of_the_valley', 'blue_orchid')
for x in range(f - 3, f + 4):
    for z in range(-3, 5):
        if abs(x - f) <= 1 and z < 1 or x == f + 1 and z <= 1: B_(x, -60, z, r.choice(['pink_petals[flower_amount=4]', 'pink_petals[flower_amount=3]'])); continue
        if x in (f - 1, f) and z < 3 or (x, z) == (f - 1, 2): B_(x, -60, z, r.choice(BAIXAS)); continue
        if z >= 3 or abs(x - f) == 3:
            h = 1 + (z == 4) + (abs(x - f) == 3 and z > 0); F(x, -60, z, x, -61 + h, z, 'moss_block'); y = -60 + h
        else: y = -60
        if r.random() < .55: a = r.choice(ALTAS); B_(x, y, z, a + '[half=lower]'); B_(x, y + 1, z, a + '[half=upper]')
        else: B_(x, y, z, r.choice(BAIXAS))
for x in range(f - 3, f + 4):
    for z in range(-3, 5):
        if r.random() < (.75 if abs(x - f) == 3 or z in (-3, 4) else .22): B_(x, -56, z, r.choice(['flowering_azalea_leaves[persistent=true]', 'cherry_leaves[persistent=true]'])); r.random() < .3 and B_(x, -57, z, 'spore_blossom')
for y in range(-59, -56):
    for z in range(-2, 4):
        for x in (f - 4, f + 4): r.random() < .5 and B_(x, y, z, r.choice(['flowering_azalea_leaves[persistent=true]', 'cherry_leaves[persistent=true]']))
    for x in range(f - 3, f + 4): r.random() < .5 and B_(x, y, 5, 'flowering_azalea_leaves[persistent=true]')
F(f - 2, -55, -2, f + 2, -51, 3, 'air'); F(f - 2, -55, -2, f + 2, -55, 3, 'glass'); [B_(x, -58, z, 'light[level=15]') for x, z in ((f, 0), (f + 2, -1), (f - 2, 0))]
[B_(f + a, y, b, 'light[level=14]') for a, y, b in ((0, -57, -2), (2, -57, 0), (-2, -57, 1))]; F(f - 1, -59, 2, f, -57, 2, 'air')
m.floresta(lambda x, z: livre(x, z) or x < 30, 160, 17, 50, f, -6); m.flores(lambda x, z: abs(x - f) < 2 or z > -6, 260, 12, f, -14)
for x, z, a in ((f - 8, -7, 'cherry'), (f + 8, -6, 'cherry')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
ep.cenario = m.fim()
# ---- som
ambiente(som); alegre(som, .1, 5.6, .045); som.do_jogo('mob/villager/yes1', .25, .12); som.do_jogo('random/pop', 1.35, .1); vupt(som, A, .06)
[som.sino(5.7 + i * .16, (740 + 25 * i,), .012, 8) for i in range(7)]; som.do_jogo('random/glass2', 6.9, .16); som.corda(7.0, 3.1, [nota(q - 12) for q in (0, 1, 6)], .06, .5, 900)
som.do_jogo('random/explode2', 10.55, .12); som.do_jogo('dig/stone2', 10.55, .22); som.batida(10.55, 1.0, 44, 1.2); [som.tambor(12.2 + i * .55, .18 + i * .03, 58) for i in range(6)]
som.corda(15.7, 5.4, [nota(q - 12) for q in (0, 3, 6, 9)], .10, 1.2, 1500); [som.tambor(15.8 + i * .28, .2 + i * .012, 54) for i in range(17)]
for h in (R1, R2): som.do_jogo('ambient/weather/thunder' + ('1' if h == R1 else '2'), h, .22); som.do_jogo('random/explode4', h, .10); som.batida(h, 1.0, 40, 1.6)
som.do_jogo('random/fizz', R2 + .1, .08); arranha(som, 21.1)
som.do_jogo('random/door_open', 22.68, .14); [som.do_jogo(f'step/grass{1 + i % 6}', 22.75 + i * .07, .12) for i in range(12)]; som.batida(22.78, .7, 60, .8)
alegre(som, C + .1, 28.8, .045, .25, 294); som.do_jogo('entity/wind_charge/wind_burst1', 29.7, .03); alegre(som, 30.9, 37.3, .04, .25, 247); som.sino(34.4, (1047, 1568), .05, 4); doce(som, 37.6, 43.0, .034); som.do_jogo('random/fizz', 37.95, .05); som.do_jogo('random/pop', 41.35, .12); alegre(som, 43.2, 48.4, .048)
# ---- o pedaço do meio: ele sai, e a Mel tem dez minutos
Q0, DESL = 21.55, 12.6; ep.abre(Q0, DESL); FORA, POE = 26.5, 30.35; ks = lambda l, n: sorted([k for k in l if not Q0 <= k[0] < Q0 + DESL - .02] + n, key=lambda k: k[0])
ep.fala('eu', 22.0, 'x', 0, 3.3); ep.fala('mel', 25.0 - .35, 'n', 0, 3.62) if False else ep.fala('mel', 24.9 - .1, 'n', .05, .98); ep.fala('mel', 25.75, 'n', 1.05, 3.62)
FORA = 28.55; POE = 31.9; ep.abre(28.5, 3.3); DESL += 3.3; ep.fala('mel', POE, 'n', 4.25, 7.25)
FIM = Q0 + DESL
ep.hora = ks(ep.hora, [(Q0, 13400), (22.6, 13000), (24.2, 5600), (FORA - .01, 5600), (FORA, 1500), (FIM - .02, 5150)])
i = next(i for i, p in enumerate(ep.planos) if p[0] == A); a, b, c, m_, f_, g_ = ep.planos[i]; cam = lambda l, v: [k for k in l if k[0] <= Q0] + [(FORA, v)]
ep.planos[i] = (a, FORA, cam(c, (.35, -58.38, -.95)), [k for k in m_ if k[0] <= Q0] + [(22.3, (-2.7, -58.4, -.95)), (FORA, (-2.7, -58.4, -.95))], [k for k in f_ if k[0] < Q0] + [(Q0, 52), (24.6, 50), (27.6, 38), (FORA, 36)], g_)
ep.planos.insert(i + 1, (FORA, FIM, [(FORA, (G, -58.25, -12.6)), (POE, (G, -58.3, -12.0)), (FIM, (G, -58.35, -10.6))], [(FORA, (G, -58.75, -5)), (FIM, (G, -58.75, -5))], [(FORA, 60), (POE, 54), (FIM, 48)], .6))
ep.maos = [q for q in ep.maos if not Q0 <= q[0] < FIM]; ep.mao(22.2, 24.6, 'duas'); ep.ev(Q0, 'item bracos mainhand minecraft:air')
PASSA = [(FORA + .15 + i * .78, (1, -1)[i % 2]) for i in range(4)]; on_, gi_, ge_ = [(Q0, M1), (FORA - .01, M1)], [(Q0, 270), (FORA - .01, 270)], [(22.0, 24.6, 'costas'), (24.8, 28.4, 'acena')]
for t0, l in PASSA:
    fora = (G + 4.6 * l, 0, -6.9); on_ += [(t0, fora), (t0 + .24, (G + .2 * l, 0, -5.7)), (t0 + .38, (G, 0, -2.6)), (t0 + .42, (G, 0, -2.6)), (t0 + .56, (G - .2 * l, 0, -5.7)), (t0 + .77, (G - 4.6 * l, 0, -6.9))]; gi_ += [(t0, 90 * l + (0 if l > 0 else 360)), (t0 + .20, 70 * l + (0 if l > 0 else 360)), (t0 + .30, 0 if l > 0 else 360), (t0 + .40, 0 if l > 0 else 360), (t0 + .46, 180), (t0 + .54, 180), (t0 + .60, 90 * l + (0 if l > 0 else 360)), (t0 + .77, 90 * l + (0 if l > 0 else 360))]; ge_ += [(t0, t0 + .36, 'carrega'), (t0 + .46, t0 + .7, 'corre')]
EMP = [POE + .55, POE + 1.45, POE + 2.35]                   # três empurrões, no ritmo do "entra"
on_ += [(POE - .25, (G + 3.0, 0, -8.4)), (POE + .1, (G + .55, 0, -7.6))]; gi_ += [(POE - .25, 60), (POE + .1, 8)]
for e in EMP: on_ += [(e - .25, (G + .55, 0, -7.7)), (e, (G + .5, 0, -6.9)), (e + .25, (G + .55, 0, -7.4))]
on_ += [(FIM - 1.15, (G + .5, 0, -6.2)), (FIM - .75, (G + .4, 0, -5.9)), (FIM - .4, (G + 1.2, 0, -6.6)), (FIM - .02, (G + 4.6, 0, -7.4))]; gi_ += [(EMP[2] + .3, 8), (EMP[2] + .55, 178), (FIM - .55, 184), (FIM - .3, 270), (FIM - .02, 270)]
ge_ += [(POE, EMP[2] + .2, 'zumbi'), (EMP[2] + .55, FIM - .5, 'dedinhos'), (FIM - .4, FIM - .02, 'corre')]
mel.onde, mel.giro = ks(mel.onde, on_), ks(mel.giro, gi_); mel.gestos = [q for q in mel.gestos if not Q0 - .3 <= q[0] < FIM - .02] + ge_; mel.gestos = [(x, min(y, Q0) if x < Q0 else y, n) for x, y, n in mel.gestos]
mel.bravo = ks(mel.bravo, [(Q0, .8), (22.3, 0), (POE, 0), (POE + .3, .8), (EMP[2] + .3, 0), (FIM - .03, 0)]); mel.cor = ks(mel.cor, [(Q0, .5), (24, .35), (FIM - .03, .2)]); mel.espanto = ks(mel.espanto, [(Q0, .2), (22.4, .4), (24.6, .1), (FIM - .03, .3)]); mel.olha = ks(mel.olha, [(Q0, (0, 0)), (24.8, (4, 0)), (28.3, (0, 0)), (POE, (0, 0)), (FIM - .03, (0, 0))]); mel.inclina = ks(mel.inclina, [(Q0, 0), (22.6, -9), (24.8, 11), (27.6, -8), (FORA, 0), (FIM - .03, 0)])
mel.feliz += [(25.0, 25.7), (27.2, 28.3), (EMP[2] + .7, FIM - .5)]; mel.folego = ks(mel.folego, [(Q0, 1.6), (FORA, 2.4), (FIM - .03, 1)]); mel.triste = ks(mel.triste, [(Q0, 0), (FIM - .03, 0)]); mel.simb = None
ep.simb = [q if not (q[0] == 'mel' and q[2] < Q0 < q[3]) else (*q[:3], Q0, *q[4:]) for q in ep.simb]; ep.simbolo('mel', 'veia', POE + .4, EMP[2] + .2); ep.simbolo('mel', 'cora', 27.3, 28.4)
for n, (item, dx, dy) in enumerate((('poppy', -.25, .05), ('cornflower', .2, .2), ('allium', 0, .42), ('oxeye_daisy', -.12, .62), ('pink_tulip', .3, .5))):
    def braçada(t, k, dx=dx, dy=dy):
        p = next((p for p in PASSA if p[0] - .01 <= t < p[0] + .39), None)
        if not p: return None
        o = vetor(t, mel.onde); g = math.radians(vetor(t, mel.giro)); return parado((o[0] - math.sin(g) * .55 + math.cos(g) * dx, -59.15 + dy, o[2] + math.cos(g) * .55 + math.sin(g) * dx), 0, dict(g0=[0, 30 * dx * 10, 40 * dx, 0, 24, 0, .75, .75, .75]))
    ep.objeto(f'bra{n}', bonecos.item_solto(ep.saida, f'bra{n}', 'minecraft:' + item), braçada)
def empurra(t, k):
    if not POE - .25 <= t < EMP[2] + .12: return None
    z = vetor(t, [(POE - .25, -7.2), (POE + .1, -6.1)] + [x for i, e in enumerate(EMP[:2]) for x in ((e - .03, -6.1 + .3 * i), (e + .1, -5.8 + .3 * i))] + [(EMP[2] - .03, -5.5), (EMP[2] + .12, -4.0)]); u = math.exp(-min((t - e) for e in EMP if t >= e) * 9) if t >= EMP[0] else 0; esm = 1 - .45 * suave(t, EMP[2] - .03, EMP[2] + .1)
    return parado((G + (3.0 * (1 - suave(t, POE - .25, POE + .1))), -60, z), 180, dict(g0=[6 * u, 0, 5 * S(t * 9) + 14 * u * S(t * 40), 0, 24 - 16 * 1.45, 0, 2.7 * esm * (1 + .12 * u), 2.7 * (1 - .10 * u), 2.7]))
ep.objeto('empurrada', bonecos.item_solto(ep.saida, 'empurrada', 'minecraft:poppy'), empurra)
DZ = bonecos.placa(ep.saida, 'dez', dict(a=[('10 MINUTOS', '#ffd21f', 185), ('DEPOIS', '#ffffff', 175)]), larg=24, alt=12); DZ['luz'] = 14; ep.objeto('dez', DZ, lambda t, k: parado((G, -59.62 - 1.2 * suave(t, POE - .7, POE - .35) + .12 * abs(S((t - FORA) * 9)) * math.exp(-(t - FORA) * 5), -9.6), 180, {f'a{i}': E(1) for i in range(5)}) if FORA <= t < POE - .3 else None)
pt = lambda t, o: ep.ev(t, *[f'bloco 60 {y} -4 spruce_door[facing=south,half={h},open={o}]' for y, h in ((-60, 'lower'), (-59, 'upper'))]); pt(FORA - .3, 'true'); pt(EMP[2] + .42, 'false')
for t0, l in PASSA: [ep.fumaca(t0 + d, G + x * l, -59.85, z, 4, 'poof', .25) for d, x, z in ((.05, 3.4, -6.7), (.2, .8, -5.9), (.62, -1.2, -6.1), (.72, -3.4, -6.7))]; ep.ev(t0 + .2, *[f'particula cherry_leaves {G + ep.r.uniform(-1, 1):.2f} -58.6 {ep.r.uniform(-6.2, -5.2):.2f} 0 0 0' for _ in range(6)])
for e in EMP: ep.fumaca(e, G, -59.7, -5.0, 6, 'poof', .4); ep.tremor(e, .5, 7)
ep.fumaca(EMP[2] + .1, G, -59, -4.6, 12, 'poof', .5)
alegre(som, 24.7, 28.4, .045, .25, 294); alegre(som, FORA, POE - .1, .06, .1, 392); arranha(som, FORA - .06); [som.do_jogo(f'step/grass{1 + i % 6}', FORA + .15 + i * .098, .09) for i in range(32)]; [vupt(som, t0 + d, .035) for t0, _ in PASSA for d in (.02, .44)]; som.sino(FORA + .05, (880, 1320), .05, 4)
[(som.batida(e, .6, 66, .5), som.do_jogo('dig/wood' + str(1 + i), e, .2)) for i, e in enumerate(EMP)]; [som.tambor(POE + .1 + i * .225, .2, 60) for i in range(10)]; som.do_jogo('random/pop', EMP[2] + .1, .22); som.do_jogo('random/door_close', EMP[2] + .42, .16); som.sino(EMP[2] + .75, (1568, 2093), .05, 4)
ep.camadas['clarao'] = [[R1, .03, .22, .6], [R2, .03, .25, .75]]
ep.legendas({'"A': '"A', 'era': 'Era'}); ep.grava('XLIGHT_R=1.00\nXLIGHT_G=1.05\nXLIGHT_B=1.12\n', eco=.2)
