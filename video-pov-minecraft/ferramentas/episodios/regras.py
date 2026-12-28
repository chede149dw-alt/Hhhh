"""6. As regras do Juca"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('regras', sys.argv[1], 50.4, 17); som = ep.som
for f in (('juca', .55, 'j', 0, 4.68), ('eu', 7.6, 'e', 1.0, 3.12), ('juca', 10.1, 'j', 5.86, 8.2), ('eu', 13.2, 'e', 4.28, 5.95), ('mel', 15.2, 'm', .08, 1.62), ('juca', 17.3, 'j', 8.98, 10.52), ('eu', 19.0, 'e', 6.36, 8.12), ('mel', 24.6, 'm', 2.74, 5.02), ('juca', 27.5, 'j', 11.44, 12.72),
          ('eu', 29.5, 'e', 9.2, 11.1), ('eu', 32.0, 'e', 12.18, 14.95), ('juca', 37.8, 'j', 13.55, 15.18), ('mel', 39.8, 'm', 5.78, 8.12), ('juca', 44.2, 'j', 16.1, 18.18), ('juca', 47.0, 'j', 19.14, 21.8)): ep.fala(*f)
L1, V1, A2, A3, PX, B4 = 5.3, 7.45, 12.75, 21.2, 29.1, 31.2        # a lista no chão · volta · Mel · vaca · o peixe · cinco passos
X, G = .5, 30.5
ep.hora = [(0, 4600), (60, 5200)]
# ---- câmera
ep.plano(0, L1, [(0, (X, -58.38, -.9)), (L1, (X, -58.38, -.8))], [(0, (X, -58.5, 1.7)), (3.2, (X, -58.45, 1.7)), (4.4, (X, -59.3, .9)), (L1, (X, -59.9, -.1))], [(0, 54), (3.0, 48), (L1, 58)])
ep.plano(L1, V1, [(L1, (X + .5, -58.3, -1.2)), (V1, (X + .9, -57.6, -12.5))], [(L1, (X, -60, -5)), (V1, (X, -59.6, -19))], 60)
ep.plano(V1, A2, [(V1, (X, -58.38, -.9)), (A2, (X, -58.38, -.6))], [(V1, (X, -58.42, 1.7)), (A2, (X, -58.38, 1.7))], [(V1, 52), (10.0, 50), (11.0, 44), (A2, 28)])
ep.plano(A2, A3, [(A2, (G, -58.38, -.9)), (16.9, (G, -58.38, -.8)), (17.2, (G, -58.38, -1.0)), (A3, (G, -58.38, -1.0))], [(A2, (G, -58.5, 3.6)), (16.9, (G, -58.45, 3.6)), (17.25, (G + .55, -58.5, 2.0)), (18.8, (G + .55, -58.5, 2.0)), (A3, (G + .5, -58.45, 2.0))], [(A2, 44), (15.0, 36), (16.9, 28), (17.2, 58), (19, 56), (A3, 46)])
ep.plano(A3, PX, [(A3, (G, -58.38, -1.0)), (22.9, (G, -58.38, -.9)), (23.3, (G, -58.38, -1.25)), (PX, (G, -58.38, -1.2))], [(A3, (G + .25, -58.5, 2.6)), (22.1, (G + .25, -58.5, 2.6)), (22.5, (G - .8, -58.75, 2.2)), (22.9, (G - .8, -58.75, 2.2)), (23.25, (G - .5, -58.2, 2.3)), (24.4, (G - .4, -58.3, 2.3)), (24.8, (G - .12, -58.35, 2.4)), (27.0, (G - .12, -58.35, 2.4)), (27.5, (G - .85, -58.05, 2.3)), (PX, (G - .92, -57.9, 2.2))], [(A3, 46), (22.5, 42), (22.9, 36), (23.2, 66), (27, 62), (27.6, 54), (PX, 44)])
ep.plano(PX, B4, [(PX, (G - .95, -57.72, .15)), (B4, (G - .95, -57.7, .35))], (G - .95, -57.68, 1.78), [(PX, 42), (B4, 32)])
ep.plano(B4, 42.35, [(B4, (G, -58.38, -1.5)), (32.0, (G, -58.38, -1.5))] + [(32.0 + i * .52 + d, (G, -58.38 - .05 * (d > 0 and d < .3), -1.5 - .62 * (i + (d > 0)))) for i in range(5) for d in (.12, .4)] + [(42.35, (G, -58.38, -4.6))],
    [(B4, (G + .1, -58.5, 2.2)), (34.7, (G, -58.6, 2.2)), (35.4, (G + .1, -58.55, 2.2)), (37.5, (G + .45, -58.45, -1.6)), (37.9, (G + .02, -58.5, 0)), (39.3, (G + .02, -58.5, 0)), (39.7, (G + .45, -58.42, -2.4)), (42.35, (G + .45, -58.42, -2.4))], [(B4, 60), (34.7, 48), (35.4, 44), (37.5, 54), (37.9, 52), (39.4, 50), (39.8, 48), (41.4, 42), (42.35, 34)])
ep.plano(42.35, 60, [(42.35, (G - .5, -58.38, -.6)), (50.4, (G - .5, -58.38, -.3))], [(42.35, (G - .66, -58.5, 2.1)), (50.4, (G - .66, -58.45, 2.1))], [(42.35, 60), (44.0, 56), (46.4, 46), (46.9, 58), (50.4, 53)])
ep.mao(7.7, 9.8, 'duas'); ep.mao(13.0, 14.6, 'tchau'); ep.mao(18.9, 20.8, 'duas'); ep.mao(32.0, 34.4, 'duas'); ep.MAOS = dict(ep.MAOS, tchau=lambda t: ([-112, -12, 14 * S(t * 12)], [40, 0, 0]), rende=lambda t: ([-112 + 2 * S(t * 3), -16, 12], [-112 + 2 * S(t * 3 + 1), 16, -12]))
for q in ((17.22, 1.6, 5), (22.95, 1.8, 5)): ep.tremor(*q)
# ---- o Juca
JU = RAIZ / 'cenas/poderes/juca-skin.png'; ju = ep.ator('juca', bonecos.juca_novo(ep.saida, JU), fase=.6); ju.visual['luz'] = 14; ju.vivo = [(0, A2), (17.1, A3), (22.86, 60)]
VX = G - 1.0
ju.onde = [(0, (X, 0, 1.7)), (A2 - .01, (X, 0, 1.7)), (A2, (G + 1.0, -1.3, 2.0)), (17.1, (G + 1.0, -1.3, 2.0)), (17.25, (G + 1.0, .25, 2.0)), (17.45, (G + 1.0, 0, 2.0)), (A3 - .01, (G + 1.0, 0, 2.0)), (A3, (VX, -1.3, 2.35)), (22.86, (VX, -.9, 2.35)), (23.05, (VX, 1.0, 2.35)), (23.25, (VX, .72, 2.35)), (26.95, (VX, .72, 2.35)), (27.3, (VX, .72, 2.35)), (B4 - .01, (VX, .72, 2.35)), (B4, (G - .7, 0, 2.3)), (37.6, (G - .7, 0, 2.3)), (42.3, (G - .6, 0, 2.2)), (60, (G - .55, 0, 2.0))]
ju.giro = [(0, 180), (A2 - .01, 180), (A2, 196), (A3 - .01, 196), (A3, 172), (60, 176)]
ju.olha = [(0, (16, 0)), (.5, (12, 0)), (1.9, (0, 0)), (2.6, (14, 0)), (3.0, (0, 0)), (V1, (0, 0)), (10.0, (0, 0)), (11.4, (8, 0)), (A2, (0, 0)), (17.3, (0, 0)), (17.6, (0, -34)), (18.3, (0, 26)), (18.8, (0, 0)), (23, (0, 0)), (24.6, (0, -38)), (27.0, (4, -30)), (27.5, (0, 0)), (B4, (0, 0)), (35.0, (0, -20)), (35.6, (0, -24)), (37.6, (0, -26)), (39.3, (0, -22)), (42.3, (20, 0)), (42.8, (24, 14)), (43.3, (24, -14)), (43.8, (24, 10)), (44.2, (0, 0)), (46.2, (16, 0)), (46.9, (0, 0))]
ju.inclina = [(0, 0), (3, 6), (5, 0), (V1, -6), (10.3, 0), (11.6, 9), (17.3, -7), (19, 8), (23, 7), (25, -6), (27.5, 8), (B4, 0), (37.8, -7), (42.4, 0), (44.4, 13), (46.6, 5), (48.4, -8), (50, 8)]
ju.gestos = [(0, L1, 'carrega'), (V1, 9.9, 'carrega'), (10.1, A2, 'carrega'), (17.1, A3, 'mede'), (22.9, 24.5, 'comemora'), (24.7, 27.1, 'ombros'), (27.2, B4, 'oferece'), (B4, 37.6, 'cruza'), (37.75, 39.5, 'aponta_e'), (42.35, 44.1, 'procura'), (44.2, 46.5, 'cabeca'), (46.9, 48.9, 'ombros'), (49.0, 50.4, 'acena')]
GESTOS.update(mede=lambda t: ([-84 + 2 * S(t * 4), -30, 0], [-84 + 2 * S(t * 4), 40, 0]), procura=lambda t: ([-70 + 16 * S(t * 17), -14, 0], [-70 + 16 * S(t * 17 + 2), 14, 0]), cabeca=lambda t: ([-146 + 3 * S(t * 7), -20, 0], [-14, 0, -8]))
ju.bravo = [(0, .8), (V1, .6), (10.2, 1), (A3 - .01, 1), (A3, .4), (24.6, .3), (27.5, .5), (B4, .9), (37.7, 1), (39.6, .8), (42.4, 0)]; ju.espanto = [(0, 0), (22.9, .5), (24.6, .8), (27, 0), (35.4, 0), (36.6, .6), (37.9, .6), (42.4, .7), (44.0, 1), (46.4, .5), (47, .2)]; ju.triste = [(0, 0), (42.3, 0), (42.8, .8), (46.6, .5), (47, 0)]; ju.feliz = [(27.9, 28.9), (49.2, 50.0)]; ju.pulos = [(37.8, 39.2, .10, 4)]
# ---- a Mel
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png')); mel.visual['luz'] = 14; mel.vivo = [(A2, PX), (B4, 42.35)]
mel.onde = [(0, (G, 0, 3.6)), (A3 - .01, (G, 0, 3.6)), (A3, (G + .75, 0, 2.6)), (B4 - .01, (G + .75, 0, 2.6)), (B4, (G + .75, 0, 2.2)), (35.5, (G + .75, 0, 2.2))] + [(35.5 + i * .42 + d, (G + .75 - .06 * (i + (d > 0)), .07 * (0 < d < .2), 2.2 - .9 * (i + (d > .2)) - .45 * (0 < d < .3))) for i in range(5) for d in (.08, .18, .34)] + [(60, (G + .45, 0, -2.3))]
mel.giro = [(0, 180), (A3 - .01, 180), (A3, 186), (60, 180)]
mel.olha = [(0, (10, 0)), (13.6, (0, 0)), (15.0, (8, 20)), (16.4, (4, 0)), (17.1, (2, 0)), (17.5, (0, -40)), (A3, (0, 0)), (22.3, (0, 0)), (22.6, (6, 40)), (24.4, (-8, 44)), (27.2, (-6, 44)), (PX, (-6, 40)), (B4, (0, 0)), (34.6, (4, 0)), (34.9, (0, 42)), (35.3, (0, 42)), (35.5, (4, 0)), (39.4, (0, 0)), (40.0, (-4, 0)), (41.6, (-4, 0)), (42.3, (0, 10))]
mel.inclina = [(0, 6), (15, -9), (16.6, 7), (17.3, 0), (A3, -8), (24.5, 0), (B4, 8), (34.8, 0), (35.6, -7), (38, 5), (40, 13), (42.3, 9)]
mel.gestos = [(A2, 15.0, 'costas'), (15.1, 17.1, 'dedinhos'), (17.2, 20.8, 'ombros'), (A3, 22.4, 'acena'), (24.55, 27.0, 'grita'), (27.2, PX, 'cintura'), (B4, 35.3, 'costas'), (39.6, 42.35, 'costas')]
mel.cor = [(0, .2), (13.4, .3), (15.2, .8), (17.1, .8), (18, .5), (A3, .4), (24.6, .7), (B4, .4), (37.4, .6), (40, .8), (42.3, .9)]; mel.espanto = [(0, 0), (13.2, .4), (17.1, 0), (17.3, 1), (19.4, .4), (22.5, .2), (23, 1), (24.5, .2), (34.8, 0), (39.8, .3)]; mel.bravo = [(0, 0), (19.6, 0), (20.2, .7), (A3, 0), (24.4, .2), (24.6, 1), (PX, .8), (B4, .2), (34.7, .3), (35.4, 0)]
mel.triste = [(0, 0), (B4, 0), (31.3, .8), (34.7, .7), (35.3, 0)]; mel.feliz = [(16.55, 17.0), (35.4, 36.6), (41.2, 42.0)]
for q in (('cora', 15.6, 17.05), ('excl', 17.3, 18.4), ('veia', 24.6, 27.2), ('cora', 40.6, 42.3)): ep.simbolo('mel', *q)
for q in (('veia', .7, 2.4), ('veia', 10.4, 12.7), ('excl', 37.8, 39.2), ('excl', 44.2, 45.6)): ep.simbolo('juca', *q)
# ---- lista, trena, balde, vaca
LV = bonecos.lista(ep.saida); LV['luz'] = 13
def lista(t, k):
    pe = {q['nome']: NADA for q in LV['pecas']}; pe.update({a['nome']: NADA for a in LV['adesivos']})
    if t < A2: b = .012 * S(t * 7); pe['fol'] = E(1, rx=-16); pe['rolo'] = pe['fold'] = E(1); p = (X, -59.25 + b, 1.18); n = linha(t, (1.2, 0), (V1 - .4, 21)); y0 = 23.6 - (p[1] + 60) * -16
    elif 42.35 <= t: pe['fol'] = E(1, rx=-16 + 4 * S(t * 13)); pe['rolo'] = pe['fold'] = E(1); p = (G - .58, -59.15 + .03 * S(t * 11), 1.62); n = 0
    else: return None
    if n > 0:
        for i in range(22):
            u = min(1, max(0, n - i))
            if u > .02: pe[f't{i}'] = [0, 0, 0, 0, (p[1] + 60) * 16 + 1.2 + .5 * S(i * 1.7) - 1.4, 6, 1, u * 1.15, 1]; pe[f'd{i}'] = E(1) if u > .98 else NADA
    return parado(p, 180, pe)
ep.objeto('lista', LV, lista)
TV = bonecos.trena(ep.saida); TV['luz'] = 14; ep.objeto('trena', TV, lambda t, k: parado((G + .75, -58.95, 1.55), 180 + 22, dict(caixa=E(1), tampa=E(1), fita=[0, 0, 0, 0, -1.5, 2, 1, 1, .001 + 1.6 * suave(t, 17.3, 17.6)])) if 17.2 < t < A3 else None)
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def balde(t, k):
    if 27.15 <= t < B4: p = (VX + .05, -58.62 + .5 * suave(t, 27.15, 27.5) - .3, 1.78); g = 180
    elif B4 <= t < 42.35: p = (G - 1.35, -60, 1.9); g = 172
    elif t >= 42.35: p = (G - 1.14, -59.6, 1.8); g = 180 + ch(t, (44.3, 0), (45.0, 150), (46.7, 150), (47.1, 0))
    else: return None
    b = 24 if t < 44.3 else 6; pis = 1 if int(t * 10) % 37 else .12; return parado(p, g, dict(peixe=E(1, ry=5 * S(t * 1.7), rz=4 * S(t * 2.3), dy=.3 * S(t * 3)), sD=E(1, rz=b), sE=E(1, rz=-b), oD=E(pis, sx=1), oE=E(pis, sx=1), nD=E(1, rz=22 * S(t * 6)), nE=E(1, rz=-22 * S(t * 6))))
ep.objeto('balde', CV, balde)
VV = bonecos.vaca(ep.saida); VV['luz'] = 14; ep.objeto('vaca', VV, lambda t, k: parado((VX, -60, 2.35), 236, dict(cab=E(1, rx=14 * max(0, S(t * 2.2)) + (-16 if t > 22.9 else 0), ry=ch(t, (22.0, 0), (22.5, -18))))) if A3 <= t < B4 else None)
P5 = bonecos.placa(ep.saida, 'p5', dict(a=[('5 BLOCOS', '#ffffff', 190)]), larg=16, alt=7); P5['luz'] = 13; ep.objeto('p5', P5, lambda t, k: parado((G - .28, -59.55, -1.0), 180, {f'a{i}': E(1) for i in range(5)}) if B4 <= t < 38 else None)
# ---- efeitos
ep.fumaca(17.2, G + 1.0, -59.2, 2.0, 12, 'poof', .35); ep.ev(17.15, *[f'particula cherry_leaves {G + 1 + ep.r.uniform(-.6, .6):.2f} {ep.r.uniform(-59.4, -58):.2f} 1.8 0 .1 0' for _ in range(22)]); ep.fumaca(22.95, VX, -58.7, 2.2, 10, 'poof', .35)
for i in range(5): ep.ev(15.6 + i * .28, f'particula heart {G + ep.r.uniform(-.6, .6):.2f} -57.9 3.4 0 0 0')
for i in range(4): ep.ev(40.8 + i * .3, f'particula heart {G + .45 + ep.r.uniform(-.5, .5):.2f} -57.8 -2.5 0 0 0')
for i in range(70): ep.ev(A2 + i * .5, f'particula cherry_leaves {G + ep.r.uniform(-2, 2):.2f} -56.8 {ep.r.uniform(0, 4):.2f} 0 0 0')
for i in range(12): ep.ev(29.2 + i * .16, f'particula splash {VX + ep.r.uniform(-.2, .2):.2f} -58.35 1.75 0 .1 0')
ep.camadas = dict(cor='eq=gamma=1.10:saturation=1.10', brilho=.25, linhas=[[17.22, 17.9], [22.95, 23.5], [29.2, 30.0], [37.8, 38.6]])
# ---- cenário
m = Mundo(41, 4600); F, B_ = m.F, m.B; m.volta(14, 0); F(-13, -60, -26, 46, -44, 20, 'air'); F(-13, -61, -26, 46, -61, 20, 'grass_block')
F(0, -61, -24, 0, -61, 8, 'dirt_path'); m.casa(-4, 8, 8, 6, 3, 'white_terracotta', 'spruce_planks'); F(-12, -61, -12, 12, -61, -9, 'water'); F(-12, -62, -12, 12, -62, -9, 'sand'); F(-1, -60, -13, 1, -60, -8, 'spruce_slab') if False else F(0, -61, -12, 0, -61, -9, 'spruce_planks'); [F(x, -61, -12, x, -61, -9, 'spruce_planks') for x in (-1, 1)]
[F(x, -60, z, x, -60, z, 'spruce_fence') for x in (-2, 2) for z in (-13, -8)]; [B_(x, -59, z, 'lantern') for x in (-2, 2) for z in (-13, -8)]; m.lampiao(-2, 5); m.lampiao(3, 5)
[B_(x, -60, 4, b) for x, b in ((-3, 'flowering_azalea'), (4, 'flowering_azalea'))]; B_(3, -60, 3, 'barrel[facing=up]'); B_(3, -59, 3, 'potted_red_tulip')
g = 30; F(g, -61, -7, g, -61, 9, 'dirt_path'); F(g - 1, -61, 0, g + 1, -61, 5, 'dirt_path'); B_(g + 1, -60, 1, 'air'); [B_(g + 1, -60, 2, 'air')]; B_(g + 2, -60, 1, 'flowering_azalea_leaves[persistent=true]'); B_(g + 2, -60, 2, 'azalea_leaves[persistent=true]'); B_(g + 2, -60, 3, 'flowering_azalea_leaves[persistent=true]')
m.casa(g - 9, 12, 8, 6, 3, 'pink_terracotta', 'dark_oak_planks'); m.casa(g + 3, 13, 8, 6, 3, 'light_blue_terracotta', 'spruce_planks'); m.lampiao(g - 2, 6); m.lampiao(g + 3, 6); [B_(x, -60, 8, 'oak_fence[east=true,west=true]') for x in (*range(g - 7, g - 1), *range(g + 2, g + 8))]; B_(g - 3, -60, 4, 'hay_block'); B_(g - 4, -60, 4, 'hay_block'); B_(g - 3, -59, 4, 'pumpkin')
livre = lambda x, z: (-13 < x < 47) and (-27 < z < 21)
m.floresta(livre, 320, 15, 66, 15, 0); m.flores(lambda x, z: abs(x) < 2 or -13 < z < -7 or z > 7 and -6 < x < 6, 420, 14, 0, -4); m.flores(lambda x, z: abs(x - g) < 2 or z > 11, 460, 14, g, 2)
for x, z, a in ((-7, 3, 'cherry'), (8, 4, 'cherry'), (-8, -18, 'oak'), (8, -17, 'cherry'), (g - 7, 4, 'cherry'), (g + 7, 5, 'cherry'), (g, 14, 'cherry'), (g - 8, -6, 'birch'), (g + 9, -4, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-1, -60, -22, 1, -56, 3, 'air'); F(g - 2, -60, -7, g + 1, -56, 7, 'air'); [B_(g + 1, -60, z, 'flowering_azalea') for z in (6,)]
ep.cenario = m.fim()
# ---- som
ambiente(som); som.do_jogo('item/book/open_flip1', .35, .16); alegre(som, .3, 5.2, .042, .25, 220); [som.do_jogo(f'item/book/open_flip{1 + i % 3}', 1.3 + i * .42, .05) for i in range(9)]; alegre(som, L1, V1 - .1, .06, .125, 330); vupt(som, L1, .05, 300, 2500, .5)
arranha(som, V1 - .05); alegre(som, V1 + .4, 9.9, .04); som.batida(11.45, .9, 46, 1.2); som.corda(10.1, 2.5, [nota(q - 12) for q in (0, 3, 6)], .06, .5, 900)
doce(som, A2 + .1, 17.0, .036); arranha(som, 17.12); som.do_jogo('dig/grass1', 17.15, .22); som.batida(17.22, .7, 60, .7); som.do_jogo('item/spyglass/use', 17.4, .1); alegre(som, 17.8, 21.1, .05, .2, 294)
doce(som, A3 + .1, 22.7, .03); som.do_jogo('mob/cow/say2', 22.45, .16); som.do_jogo('random/pop', 22.95, .22); som.batida(22.95, .8, 58, .8); som.do_jogo('mob/cow/hurt1', 23.3, .08); alegre(som, 23.6, 29.0, .048, .2, 262)
som.do_jogo('liquid/swim1', 27.3, .08); som.corda(PX, 2.0, [nota(q - 12) for q in (0, 1, 6)], .07, .3, 1100); [som.tambor(PX + .05 + i * .5, .3, 56) for i in range(4)]; som.do_jogo('ambient/underwater/additions/bubbles2', 29.6, .03)
for i in range(5): som.do_jogo(f'step/grass{1 + i}', 32.3 + i * .52, .13); som.pizz(32.3 + i * .52, 330 * 2 ** (-i * 2 / 12), .07); som.do_jogo(f'step/grass{1 + i}', 35.75 + i * .42, .13); som.pizz(35.75 + i * .42, 262 * 2 ** (i * 2 / 12), .08)
alegre(som, 37.75, 39.5, .055, .17, 330); doce(som, 39.8, 42.3, .034); [som.do_jogo(f'item/book/open_flip{1 + i % 3}', 42.4 + i * .19, .10) for i in range(9)]; som.sino(44.05, (392, 370), .05, 3); som.sino(46.35, (294, 277), .04, 3); alegre(som, 46.9, 50.2, .046)
ep.legendas(); ep.grava('XLIGHT_R=1.05\nXLIGHT_G=1.05\nXLIGHT_B=1.08\n', eco=.18)
