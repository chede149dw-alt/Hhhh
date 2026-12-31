"""AVENTURAS DE JUCA, MEL E SHED · Ano Novo: O JUCA SOLTOU TUDO ANTES. Movimento novo: cotovelo, um braço por vez, parado."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola
from escola import uniforme, boneca, lugar
Brilho.calma = 1; Brilho.mola = (13., 1.0); Brilho.quieto = 1
CORES.update(mel=('#e03bd0', .84), eu=('#df3528', .90), juca=('#1fa35a', .84))
DUR = 70.5; ep = Episodio('anonovo', sys.argv[1], DUR, 91); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('mel', .15, 'mel', 0, 3.5), ('juca', 5.0, 'juca', 0, 2.5), ('mel', 9.9, 'mel', 4.95, 6.8), ('juca', 12.3, 'juca', 3.45, 4.3), ('eu', 13.6, 'eu', .5, 1.95), ('juca', 15.4, 'juca', 5.2, 7.35), ('juca', 19.9, 'juca', 8.28, 9.45), ('juca', 21.3, 'juca', 9.6, 12.72), ('mel', 24.8, 'mel', 8.08, 10.4), ('juca', 27.35, 'juca', 13.18, 14.02),
         ('eu', 29.5, 'eu', 3.2, 5.15), ('juca', 31.75, 'juca', 14.7, 15.2), ('mel', 32.8, 'mel', 11.42, 12.35), ('mel', 33.95, 'mel', 13.46, 14.3), ('mel', 35.1, 'mel', 15.3, 16.18), ('mel', 41.9, 'mel', 17.0, 18.35), ('eu', 45.0, 'eu', 5.95, 8.6), ('juca', 48.0, 'juca', 16.1, 18.45), ('mel', 51.3, 'mel', 19.55, 22.15), ('eu', 56.5, 'eu', 9.12, 11.2), ('mel', 59.1, 'mel', 22.98, 25.8), ('juca', 62.9, 'juca', 18.82, 22.0), ('eu', 66.9, 'eu', 11.76, 13.2)]
for f in FALAS: ep.fala(*f, .13, .14)
V = lambda x, y, z: (x, y - 60, z); ep.hora = [(0, 18000), (999, 18000)]; ESTOURA = 36.1
T = dict(juca=4.6, dois=9.5, pilha=17.3, papel=19.7, grita=24.6, cai=28.2, ih=31.3, conta=32.5, fogos=36.05, frente=44.3, abraco=50.9, pedido=56.2, foguete=62.4, fim=66.5)
# ---------------------------------------------------------------- câmeras (quase paradas, como no vídeo de referência)
P = lambda a, b, *r: ep.plano(a, b, *r); M = .5
P(0, T['juca'], [(0, V(.12, 1.60, .0)), (4.6, V(.12, 1.60, .15))], [(0, V(.15, 1.50, 2.3)), (3.9, V(.15, 1.50, 2.3)), (4.6, V(-1.0, 1.42, 4.0))], [(0, 72), (4.6, 68)], M)
P(T['juca'], T['dois'], [(4.6, V(.12, 1.60, .0)), (9.5, V(.10, 1.60, -.2))], [(4.6, V(-2.0, 1.45, 4.6)), (6.6, V(-.35, 1.35, 2.6)), (9.5, V(.05, 1.34, 2.6))], [(4.6, 72), (9.5, 74)], M)
P(T['dois'], T['pilha'], [(9.5, V(.08, 1.60, -.30)), (17.3, V(.08, 1.60, -.12))], V(.05, 1.34, 2.6), [(9.5, 75), (17.3, 71)], M)
P(T['pilha'], T['papel'], [(17.3, V(.3, 1.60, .2)), (19.7, V(.3, 1.60, .1))], [(17.3, V(-3.6, 1.0, 4.4)), (18.2, V(-3.7, 1.5, 4.6)), (19.7, V(-3.7, 1.75, 4.6))], [(17.3, 72), (19.7, 76)], M)
P(T['papel'], T['grita'], [(19.7, V(-.10, 1.58, .15)), (24.6, V(-.05, 1.56, .35))], [(19.7, V(-.12, 1.30, 2.8)), (24.6, V(.0, 1.32, 2.9))], [(19.7, 68), (24.6, 64)], M)
P(T['grita'], T['cai'], [(24.6, V(.15, 1.56, .55)), (28.2, V(.15, 1.56, .45))], [(24.6, V(.25, 1.34, 2.6)), (28.2, V(.20, 1.34, 2.6))], [(24.6, 66), (28.2, 70)], M)
P(T['cai'], T['ih'], [(28.2, V(.35, .95, 1.35)), (29.4, V(.32, .75, 1.45)), (31.3, V(-.25, .62, 1.7))], [(28.2, V(1.12, .80, 2.9)), (28.9, V(1.02, .30, 2.85)), (29.4, V(.92, .16, 2.9)), (31.3, V(-.55, .28, 3.35))], [(28.2, 60), (31.3, 62)], M)
P(T['ih'], T['conta'], [(31.3, V(-.55, 1.56, .55)), (32.5, V(-.58, 1.56, .75))], V(-.65, 1.46, 2.5), [(31.3, 56), (32.5, 50)], .2)
P(T['conta'], T['fogos'], [(32.5, V(.35, 1.58, .55)), (36.05, V(.35, 1.58, .75))], V(.45, 1.46, 2.7), [(32.5, 66), (36.05, 60)], M)
P(T['fogos'], T['frente'], [(36.05, V(.0, 1.45, -2.6)), (44.3, V(.0, 1.60, -3.1))], [(36.05, V(-1.0, 3.2, 8)), (37.4, V(0, 5.6, 10)), (44.3, V(0, 5.9, 10))], [(36.05, 78), (44.3, 80)], .4)
P(T['frente'], T['abraco'], [(44.3, V(.0, 1.50, 5.6)), (50.9, V(.0, 1.50, 5.2))], [(44.3, V(0, 1.22, 2.3)), (50.9, V(0, 1.26, 2.3))], [(44.3, 76), (50.9, 74)], M)
P(T['abraco'], T['pedido'], [(50.9, V(-.20, 1.52, 5.0)), (56.2, V(.0, 1.46, 4.8))], [(50.9, V(-.25, 1.32, 2.3)), (53.6, V(0, 1.28, 2.3)), (56.2, V(0, 1.26, 2.3))], [(50.9, 68), (56.2, 62)], M)
P(T['pedido'], T['foguete'], [(56.2, V(.10, 1.60, .10)), (62.4, V(.12, 1.60, .45))], [(56.2, V(.12, 1.62, 2.3)), (62.4, V(.14, 1.56, 2.3))], [(56.2, 70), (62.4, 62)], M)
P(T['foguete'], T['fim'], [(62.4, V(.3, 1.55, .3)), (66.5, V(.3, 1.55, .1))], [(62.4, V(-2.0, 1.3, 4.6)), (63.3, V(-2.0, 1.5, 4.6)), (64.6, V(-2.0, 7.0, 5.6)), (66.5, V(-1.6, 13.0, 9.0))], [(62.4, 66), (66.5, 72)], .4)
P(T['fim'], 999, [(66.5, V(.0, 1.50, -2.0)), (70.5, V(.0, 1.60, -2.6))], [(66.5, V(0, 4.9, 10)), (70.5, V(0, 5.4, 10))], [(66.5, 74), (70.5, 78)], .4)
sk = RAIZ / 'cenas'; U = lambda s, n, g, pe, **k: uniforme(s, SA / f'u_{n}.png', g, pe, casaco='#f3f1ea', gravata='#d9a02c', **k)          # todo mundo de branco e dourado
# ---- Mel
MV = boneca(SA, U(sk / 'moca/skin.png', 'mel', True, '#b9a494', baixo='#d8b25a'), 'mel'); mel = brilho(ep, 'mel', MV, luz=13)
mel.onde = lugar((0, V(.25, 60 - 60, 2.35)), (T['juca'], V(.66, 0, 2.62)), (T['papel'], V(.66, 0, 3.1)), (T['grita'], [(24.6, V(.60, 0, 3.2)), (25.3, V(.28, 0, 2.55)), (28.1, V(.28, 0, 2.55))]), (T['cai'], V(.45, 0, 2.7)), (T['fogos'], V(.95, 0, 2.2)), (T['frente'], V(-.86, 0, 2.3)), (T['abraco'], [(50.9, V(-.80, 0, 2.3)), (53.2, V(-.80, 0, 2.3)), (54.0, V(-.56, 0, 2.18)), (56.1, V(-.56, 0, 2.18))]), (T['pedido'], V(.14, 0, 2.3)), (T['fim'], V(.45, 0, 2.2)))
mel.giro = [(0, 180), (3.9, 180), (4.59, 220), (4.6, 236), (6.4, 214), (7.4, 180), (9.5, 180), (9.9, 196), (12.2, 196), (12.8, 180), (17.29, 190), (17.3, 180), (19.7, 200), (24.59, 200), (24.6, 200), (28.19, 190), (28.2, 180), (32.49, 180), (32.5, 180), (36.04, 180), (36.05, 0), (44.29, 0), (44.3, 0), (45.4, -26), (50.89, -26), (50.9, -4), (53.2, -4), (54.0, -38), (56.19, -38), (56.2, 180), (62.39, 180), (62.4, 0), (999, 0)]
mel.olha = [(0, (0, 0)), (4.6, (0, 0)), (9.9, (2, 14)), (12.2, (2, 12)), (17.2, (0, 0)), (19.7, (6, 0)), (24.6, (-2, 0)), (32.5, (-4, 0)), (36.0, (-4, 0)), (36.05, (0, 0)), (37.2, (-26, 0)), (44.29, (-26, 0)), (44.3, (-8, 0)), (56.19, (0, 0)), (56.2, (0, 0)), (59.0, (0, 0)), (61, (6, 0)), (66.5, (-30, 10)), (999, (-30, 10))]
mel.inclina = [(0, 4), (2.1, -4), (9.9, 7), (13, -4), (21, 0), (24.8, -6), (26.4, 5), (32.8, 3), (34, -3), (35.1, 4), (42, 6), (45, 0), (51.3, 5), (54, 14), (56.2, -5), (59.1, 7), (999, 7)]
mel.gestos = [(-1, 2.0, 'abertos'), (2.05, 4.5, 'ponta_d'), (4.6, 9.4, 'solto_2'), (9.5, 12.6, 'cintura_2'), (12.7, 17.2, 'solto_2'), (17.3, 21.1, 'solto_2'), (21.2, 24.5, 'maozinhas'), (24.6, 26.6, 'abertos'), (26.65, 28.1, 'maozinhas'), (28.2, 32.4, 'solto_2'), (32.5, 33.85, 'ponta_d'), (33.9, 35.0, 'ponta_e'), (35.05, 36.0, 'festa_2'), (36.05, 41.7, 'solto_2'), (41.8, 44.2, 'maozinhas'), (44.3, 50.8, 'solto_2'), (50.9, 53.1, 'no_peito'), (53.2, 56.1, 'abraco_2'), (56.2, 59.0, 'solto_2'), (59.05, 62.3, 'no_peito'), (66.5, 999, 'no_peito')]
mel.vivo = [(0, T['pilha']), (T['papel'], T['cai']), (T['conta'], T['foguete']), (T['fim'], 999)]; mel.cor = [(0, .15), (20.8, .15), (21.6, 1), (28, 1), (33, .3), (50, .3), (54, .8), (59, .8), (999, .9)]; mel.feliz = [(42.4, 44.2), (54.2, 56.1), (61.2, 62.3)]
# ---- Juca
JV = boneca(SA, U(sk / 'poderes/juca-skin.png', 'juca', False, '#d2b6ae', cabelo=None, baixo='#d8d2c4'), 'juca', '#d2b6ae', '#1c1a18', semente=48); juca = brilho(ep, 'juca', JV, luz=13)
juca.onde = lugar((0, [(4.6, V(-4.4, 0, 8.6)), (6.6, V(-.58, 0, 2.6))]), (T['papel'], V(-.38, 0, 2.6)), (T['grita'], V(-.70, 0, 2.7)), (T['ih'], V(-.65, 0, 2.5)), (T['fogos'], V(-.95, 0, 2.3)), (T['frente'], V(.86, 0, 2.3)), (T['abraco'], [(50.9, V(.86, 0, 2.3)), (53.0, V(.86, 0, 2.3)), (53.8, V(.58, 0, 2.18)), (56.1, V(.58, 0, 2.18))]), (T['foguete'], [(62.4, V(-2.0, .62, 4.6)), (63.05, V(-2.0, .62, 4.6)), (63.7, V(-2.0, 2.4, 4.65)), (64.6, V(-2.0, 7.4, 5.6)), (66.5, V(-1.6, 17.0, 10.0))]))
juca.giro = [(0, 215), (6.2, 212), (7.0, 180), (9.5, 180), (10.0, 164), (12.2, 164), (12.8, 180), (17.29, 180), (17.3, 180), (19.7, 180), (24.59, 180), (24.6, 160), (28.19, 160), (31.3, 180), (36.04, 180), (36.05, 0), (44.3, 0), (45.4, 24), (48.0, 10), (50.89, 10), (50.9, 20), (53.0, 20), (53.8, 38), (56.19, 38), (62.4, 180), (66.5, 180)]
juca.olha = [(0, (0, 0)), (12.3, (0, 0)), (15.4, (-4, 0)), (19.7, (14, 0)), (24.5, (14, 0)), (24.6, (-2, 0)), (31.3, (6, 26)), (31.9, (0, 0)), (36.05, (0, 0)), (37.2, (-26, 0)), (44.29, (-26, 0)), (44.3, (-2, 0)), (62.4, (0, 0)), (999, (0, 0))]
juca.inclina = [(0, 0), (7, 5), (12.3, -6), (15.4, 7), (19.9, 5), (22, -5), (27.3, 10), (31.3, 0), (45, 6), (48, -6), (54, -13), (62.4, 0), (999, 0)]
juca.gestos = [(4.5, 7.9, 'carrega'), (7.95, 9.4, 'cintura_2'), (9.5, 12.2, 'solto_2'), (12.25, 15.2, 'ponta_e'), (15.3, 17.2, 'abertos'), (19.6, 24.5, 'le_2'), (24.6, 27.2, 'abertos'), (27.25, 28.1, 'no_peito'), (31.3, 32.4, 'cabeca_2'), (36.05, 38.4, 'cabeca_2'), (38.5, 44.2, 'festa_2'), (44.3, 47.8, 'solto_2'), (47.85, 50.8, 'festa_2'), (50.9, 52.9, 'solto_2'), (52.95, 56.1, 'abraco_2'), (62.3, 63.0, 'cintura_2'), (63.05, 67, 'festa_2')]
juca.vivo = [(4.6, T['pilha']), (T['papel'], T['cai']), (T['ih'], T['conta']), (T['fogos'], T['pedido']), (T['foguete'], T['fim'])]; juca.cor = [(0, .15), (999, .25)]; juca.feliz = [(8.2, 9.3), (16.4, 17.2), (27.3, 28.1), (49.2, 50.6), (54.0, 56.1)]
def senta_f(t, k, r):
    if T['foguete'] <= t < T['fim']: r['pernas'] = [-66, -66]; r['joelho'] = [58, 58]; u = max(0, t - 63.05); r['tomba'] = [0, 9 * S(u * 7) * min(1, u), 10 * S(u * 9) * min(1, u * 2), 0, 0, 0]; r['p'][1] -= .55
juca.extra = senta_f; juca.andar = True
# ---- Shed
VS = boneca(SA, U(sk / 'voce/skin.png', 'shed', False, '#f8d2b8', cabelo='shed', baixo='#d8d2c4'), 'shed3', '#f4cbb0', '#4a4258', semente=44); shed = brilho(ep, 'shed', VS, luz=13); shed.voz = 'eu'
shed.onde = lugar((0, V(0, 0, 2.2)), (T['frente'], V(0, 0, 2.2)), (T['abraco'], [(50.9, V(0, 0, 2.2)), (53.2, V(0, 0, 2.2)), (54.0, V(0, 0, 2.42)), (56.1, V(0, 0, 2.42))]), (T['fim'], V(-.45, 0, 2.2))); shed.giro = [(0, 0), (44.3, 0), (45.2, -30), (47.6, -30), (48.4, -20), (50.89, -10), (50.9, 0), (999, 0)]; shed.olha = [(0, (0, 0)), (36.05, (0, 0)), (37.2, (-26, 0)), (44.29, (-26, 0)), (44.3, (0, 0)), (66.49, (0, 0)), (66.5, (-30, -8)), (999, (-30, -8))]
shed.inclina = [(0, 0), (45, 6), (48, -5), (54, 4), (66.9, -8), (999, -8)]; shed.gestos = [(36, 44.2, 'solto_2'), (44.3, 47.7, 'oferta_e'), (47.8, 53.2, 'solto_2'), (53.3, 56.1, 'abraco_2'), (66.4, 999, 'cintura_2')]; shed.vivo = [(T['fogos'], T['pedido']), (T['fim'], 999)]; shed.cor = [(0, .2), (53, .2), (54, .6), (999, .3)]; shed.feliz = [(54.4, 56.1)]
# ---------------------------------------------------------------- objetos
def pecinhas(nome, bloco, pecas, f, luz=None, brilha=False):
    v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = not brilha; luz and v.__setitem__('luz', luz)
    def g(t, k):
        q = f(t)
        if q is None: return None
        p, gi, tb = q; return dict(parado(p, gi, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(ro or (0, 0, 0))) for i, (x, y, z, a, b, c, *ro) in enumerate(pecas)}), **(dict(tomba=tb) if tb else {}))
    ep.objeto(nome, v, g)
QD = lambda a, t: a.quadro(ep, t, round(t * QPS)); meio = lambda a, t: [(x + y) / 2 for x, y in zip(mao_de(QD(a, t)), mao_de(QD(a, t), 'esquerdo'))]
# a caixa que o Juca traz, e a pilha
FOG = ('red', 'light_blue', 'yellow', 'lime', 'magenta', 'orange'); CX = [(0, 0, 0, .62, .40, .44)]; FX = [(0, .02, 0, .64, .09, .46), (0, .02, .0, .10, .41, .455)]
def caixa_j(t):
    if T['juca'] <= t < T['pilha']:
        p = meio(juca, min(t, 7.95)); u = suave(t, 7.95, 8.4); g = math.radians(vetor(t, juca.giro)); return [p[0] - .10 * math.sin(g) + (-1.25 - p[0]) * u, p[1] + .10 + (-60 + .20 - p[1] - .10) * u, p[2] + .10 * math.cos(g) + (2.35 - p[2]) * u], vetor(t, juca.giro), None
fg = lambda n: [(-.20 + .20 * (n % 3), .30, -.10 + .20 * (n // 3), .085, .30, .085), (-.20 + .20 * (n % 3), .48, -.10 + .20 * (n // 3), .05, .08, .05)]
pecinhas('cxa', 'red_concrete', CX, caixa_j); pecinhas('cxb', 'white_concrete', FX, caixa_j); [pecinhas(f'cxf{n}', FOG[n] + '_concrete', fg(n), caixa_j) for n in range(6)]
PIL = [(-3.0 - .74 * i, .20 + .42 * k, 4.0 + .56 * q) for k in range(5) for i in range(4 - k // 2) for q in range(3 - k // 2)]; antes = lambda t: (V(0, 0, 0), 0, None) if 17.2 <= t < ESTOURA + .5 else None
Y0 = lambda L: [(x, y, z, a, b, c) for x, y, z, a, b, c in L]
for h in range(2): pecinhas(f'pila{h}', 'red_concrete', [(x, y, z, .62, .40, .44) for i, (x, y, z) in enumerate(PIL) if i % 2 == h], antes)
pecinhas('pilb', 'white_concrete', [(x, y + .02, z, .64, .09, .46) for x, y, z in PIL], antes)
for n in range(6): pecinhas(f'pilf{n}', FOG[n] + '_concrete', [q for i, (x, y, z) in enumerate(PIL) if i % 6 in (n, (n + 2) % 6) for q in ((x - .18, y + .32, z, .10, .30, .10), (x + .18, y + .34, z - .08, .10, .34, .10))], antes)
# papel do pedido
BP = escola.bilhete(SA, 'pedido', ('que a gente', 'nunca se', 'separe'), 6.2, 7.0)
def papel_f(t, k):
    if T['papel'] <= t < T['grita']: p = meio(juca, t); return dict(parado([p[0], p[1] + .16, p[2] - .10], 180, dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])), tomba=[-8, 0, 0, 0, 0, 0])
    if T['grita'] <= t < T['cai']: p = mao_de(QD(mel, t)); return parado([p[0], p[1] + .08, p[2] - .10], 180, dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1]))
ep.objeto('pedido', BP, papel_f)
# vela, pavio e faísca
def vela(t):
    if t < 28.45: return V(1.30, .97, 2.93), 0, None
    if t < 40: u = min(1, (t - 28.45) / .42); return V(1.30 - .30 * u, .97 - .92 * u * u, 2.93 - .10 * u), 0, [0, 0, 92 * u, 0, 0, 0]
pecinhas('vela', 'white_concrete', [(0, .09, 0, .08, .18, .08)], vela); pecinhas('chama', 'shroomlight', [(0, .22, 0, .05, .09, .05)], vela, 15, True)
PV = [(.98, 2.84), (.35, 3.1), (-.5, 3.35), (-1.6, 3.5), (-2.7, 3.9)]
def no_pavio(u): u = min(.9999, max(0, u)) * (len(PV) - 1); i = int(u); a, b = PV[i], PV[i + 1]; return a[0] + (b[0] - a[0]) * (u - i), a[1] + (b[1] - a[1]) * (u - i)
fa = lambda t: (t - 28.95) / (ESTOURA - 28.95); PX = [no_pavio((i + .5) / 40) for i in range(40)]
v_ = bonecos.item_solto(SA, 'pavio', 'minecraft:gray_wool'); v_['apagado'] = True; ep.objeto('pavio', v_, lambda t, k: None if t > ESTOURA or t < 19 else parado(V(0, 0, 0), 0, {f'g{i}': peca_em(x, .015, z, .15 * 2, .03 * 2, .035 * 2) if (i + .5) / 40 > fa(t) else NADA for i, (x, z) in enumerate(PX)}))
pecinhas('faisca', 'shroomlight', [(0, 0, 0, .055, .055, .055), (0, 0, 0, .085, .03, .03), (0, 0, 0, .03, .085, .03)], lambda t: (lambda q: (V(q[0], .06, q[1]), t * 400, None))(no_pavio(fa(t))) if 28.95 <= t < ESTOURA else None, 15, True)
for i in range(int((ESTOURA - 28.95) * 16)): t = 28.95 + i / 16; q = no_pavio(fa(t)); ep.ev(t, f'particula {"electric_spark" if i % 4 else "small_flame"} {q[0]:.2f} {-59.92:.2f} {q[1]:.2f} {R.gauss(0, .05):.3f} {R.uniform(.01, .06):.3f} {R.gauss(0, .05):.3f}')
# último caixote com o foguete grande
def foguetao(t):
    if t < T['foguete']: return None
    if t < T['fim']: r = juca.quadro(ep, t, round(t * QPS)); return [r['p'][0], r['p'][1] + .28, r['p'][2] + .02], 0, r.get('tomba')
pecinhas('fogt_a', 'red_concrete', [(0, .0, .34, .30, 1.0, .30)], foguetao); pecinhas('fogt_b', 'white_concrete', [(0, .18, .34, .32, .12, .32), (0, -.22, .34, .32, .12, .32)], foguetao); pecinhas('fogt_c', 'yellow_concrete', [(0, .56, .34, .20, .14, .20), (0, .67, .34, .10, .10, .10), (.20, -.42, .34, .12, .24, .05), (-.20, -.42, .34, .12, .24, .05)], foguetao)
for i in range(80):
    t = 62.5 + i * .05; r_ = juca.onde; q = vetor(t, r_); n = 3 if t > 63.05 else 1
    if t < 66.5: ep.ev(t, *[f'particula {"flame" if z % 2 else "firework"} {q[0] + R.gauss(0, .06):.2f} {-60 + q[1] - .55:.2f} {q[2] + .34:.2f} {R.gauss(0, .03):.3f} {R.uniform(-.22, -.05):.3f} {R.gauss(0, .03):.3f}' for z in range(n)], *( [f'particula campfire_cosy_smoke {q[0]:.2f} {-60 + q[1] - .8:.2f} {q[2] + .34:.2f} {R.gauss(0, .01):.3f} .01 {R.gauss(0, .01):.3f}'] if i % 2 == 0 and t > 63 else []))
# ---------------------------------------------------------------- fogos
CORF = ('FF4A5A,FFD34A', '5AD1FF,FFFFFF', 'FF7AD9,FFFFFF', '7CFF6A,FFF27A', 'FFB03A,FF4A3A', 'B48CFF,FF9AE8', 'FFE27A,FFFFFF')
def solta(t, x, y, z, forma='LARGE_BALL', c=None, vol=.10):
    ep.ev(t, f'fogos {x:.1f} {-60 + y:.1f} {z:.1f} {forma} {c or R.choice(CORF)}'); j('fireworks/' + ('largeblast1' if forma == 'LARGE_BALL' else 'blast1'), min(DUR - 1.5, t + .10), vol, 1, .8); R.random() < .4 and j('fireworks/twinkle1', min(DUR - 2, t + .5), vol * .35, 1, .8)
    for i in range(9): u = i / 9; ep.ev(max(ESTOURA, t - .8 + u * .8), f'particula firework {x * (.35 + .65 * u) - 2.4 * (1 - u):.1f} {-60 + y * u ** .8:.1f} {4.5 + (z - 4.5) * u:.1f} 0 .02 0')
for i in range(26): t = ESTOURA + .15 + i * .035; ep.ev(t, *[f'particula firework {R.uniform(-5, -2.8):.2f} {-60 + R.uniform(.5, 2.2):.2f} {R.uniform(3.8, 5.4):.2f} {R.gauss(0, .10):.3f} {R.uniform(.2, .7):.3f} {R.gauss(0, .10):.3f}' for _ in range(8)], *[f'particula campfire_cosy_smoke {R.uniform(-5, -2.8):.2f} -59.6 {R.uniform(3.8, 5.4):.2f} {R.gauss(0, .02):.3f} .04 {R.gauss(0, .02):.3f}' for _ in range(2)])
for i in range(8): j('fireworks/launch1', ESTOURA + .05 + i * .09, .10, 1, .5)
t = ESTOURA + .9
while t < 44.6: solta(t, R.uniform(-13, 13), R.uniform(9, 17) if R.random() < .6 else R.uniform(24, 30), R.uniform(24, 34), R.choice(('LARGE_BALL', 'LARGE_BALL', 'BURST', 'STAR')), None, .085); t += R.uniform(.18, .38)
while t < 62: solta(t, R.uniform(-12, 12), R.uniform(12, 24), R.uniform(24, 34), R.choice(('LARGE_BALL', 'BURST')), None, .045); t += R.uniform(.55, 1.1)
solta(67.9, -3.5, 19, 24, 'LARGE_BALL', 'FF4A5A,FF9AB8', .16); [solta(68.3 + i * .32, R.uniform(-10, 10), R.uniform(10, 22), 28, 'LARGE_BALL', None, .08) for i in range(6)]
# 2027 no céu, feito de luzinhas
DIG = {'2': ('01110', '10001', '00001', '00110', '01000', '10000', '11111'), '0': ('01110', '10001', '10001', '10001', '10001', '10001', '01110'), '7': ('11111', '00001', '00010', '00100', '01000', '01000', '01000')}
for i, (d, b) in enumerate(zip('2027', ('gold_block', 'sea_lantern', 'pink_concrete', 'lime_concrete'))):
    PXs = [(c, l) for l in range(7) for c in range(5) if DIG[d][l][c] == '1']; cx = (1.5 - i) * 5.0; v = bonecos.item_solto(SA, f'dig{i}', 'minecraft:' + b); v['luz'] = 15; t0 = 38.5 + i * .42
    def f(t, k, PXs=PXs, cx=cx, t0=t0):
        if not (t0 <= t < 44.3 or t >= 68.0): return None
        a = t0 if t < 50 else 68.0 + (t0 - 38.5) * .4
        if t < a: return None
        u = 1 - math.exp(-(t - a) * 7); return parado((0, -60, 26), 0, {f'g{n}': peca_em(cx + (2 - c) * .86 * u, 18.6 + (3 - l) * .86 * u, 0, *([(1.62 + .10 * S(t * 7 + n * 2.1)) * u] * 3), 0, 0, 0) for n, (c, l) in enumerate(PXs)})
    ep.objeto(f'dig{i}', v, f); solta(t0, cx, 18.6, 26.5, 'LARGE_BALL', None, .10)
# relógio da torre
def visor(n, txt, cor, de, ate):
    im = Image.new('RGBA', (720, 300), '#14161f'); d = ImageDraw.Draw(im); d.rectangle([6, 6, 713, 293], outline='#e8c15a', width=14); d.text((360, 152), txt, font=escola.fonte_(196), anchor='mm', fill=cor); v = escola.papel(SA, n, im, 78, 32.5); v['luz'] = 15; ep.objeto(n, v, lambda t, k: parado(V(-6.5, 14.5, 29.86), 180, dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])) if de <= t < ate else None)
visor('rel1', '23:59', '#ffe27a', 0, 39.1); visor('rel2', '00:00', '#7cff9a', 39.1, 999)
for q in (('mel', 'excl', 2.1, 3.4, .32, 2.0, .24), ('eu', 'gota', 45.2, 47.2, .30, 2.0, .20), ('mel', 'veia', 24.7, 26.4, .32, 2.02, .24), ('juca', 'cora', 27.3, 28.1, .30, 2.0, .22), ('mel', 'cora', 60.0, 62.2, .32, 2.02, .26)): icone(ep, 'shed' if q[0] == 'eu' else q[0], *q[1:])
# ---------------------------------------------------------------- cenário: deque no lago, vila do outro lado
m = Mundo(17, 18000); F, B = m.F, m.B; mo = escola.Movel(m); cu, tx = mo.cubo, mo.texto
F(-34, -62, 9, 34, -62, 26, 'black_concrete'); F(-34, -61, 9, 34, -61, 26, 'water'); F(-34, -62, -8, -9, -62, 9, 'black_concrete'); F(-34, -61, -8, -9, -61, 9, 'water'); F(9, -62, -8, 34, -62, 9, 'black_concrete'); F(9, -61, -8, 34, -61, 9, 'water')
F(-8, -61, -6, 8, -61, 8, 'spruce_planks'); F(-8, -61, 8, 8, -61, 8, 'stripped_spruce_log[axis=x]')
for x in range(-8, 9, 4): F(x, -60, 8, x, -59, 8, 'spruce_fence') if abs(x) != 0 else None; B(x, -58, 8, 'lantern') if x else None
F(-8, -60, 8, -4, -60, 8, 'spruce_fence'); F(4, -60, 8, 8, -60, 8, 'spruce_fence')
for x in (-8, 8): F(x, -60, -6, x, -60, 8, 'spruce_fence'); F(x, -60, 0, x, -57, 0, 'spruce_fence'); B(x, -56, 0, 'lantern')
LU = ('red', 'yellow', 'lime', 'light_blue', 'pink', 'orange')
for i in range(27): u = i / 26; x = -7.9 + 16 * u; y = 3.7 - 1.0 * math.sin(math.pi * u * 2 % math.pi); cu(x, y, 8.2, .10, .14, .10, LU[i % 6] + '_stained_glass' if False else LU[i % 6] + '_concrete', 0, 15); cu(x, y + .14, 8.2, .62, .02, .02, 'black_wool')
[F(x, -58, 8, x, -57, 8, 'spruce_fence') for x in ()]; [cu(x, 0, 8.2, .16, 4.0, .16, 'stripped_dark_oak_log') for x in (-7.9, 0, 7.9) if x]
# mesa da ceia
cu(1.95, .86, 3.3, 1.5, .08, .95, 'white_concrete'); [cu(1.95 + a, 0, 3.3 + b, .09, .86, .09, 'spruce_planks') for a in (-.40, .65) for b in (-.30, .38)]; cu(1.95, .945, 3.3, .5, .01, .97, 'gold_block')
cu(2.35, .95, 3.2, .34, .26, .34, 'brown_terracotta'); cu(2.35, 1.21, 3.2, .28, .07, .28, 'orange_terracotta'); [cu(2.26 + .08 * (k % 3), 1.28, 3.12 + .08 * (k // 3), .04, .03, .04, 'red_concrete') for k in range(7)]
[cu(1.92 + .07 * (k % 3) + .03 * (k // 6), .95 + .06 * (k // 6), 3.5 + .07 * (k // 3 % 2), .07, .07, .07, 'purple_concrete') for k in range(12)]; [(cu(x, .95, 2.98, .06, .10, .06, 'white_stained_glass'), cu(x, 1.05, 2.98, .10, .16, .10, 'yellow_stained_glass')) for x in (1.95, 2.15, 2.5)]
# vila do outro lado
F(-60, -61, 27, 60, -61, 90, 'grass_block')
for x, z, l, p, h, pa, te in ((-26, 32, 8, 7, 4, 'white_terracotta', 'dark_oak_planks'), (4, 33, 9, 7, 5, 'spruce_planks', 'red_terracotta'), (16, 31, 7, 7, 4, 'white_terracotta', 'spruce_planks'), (27, 34, 8, 7, 4, 'birch_planks', 'dark_oak_planks'), (-16, 42, 8, 7, 5, 'birch_planks', 'red_terracotta'), (8, 45, 8, 7, 5, 'white_terracotta', 'dark_oak_planks'), (-37, 36, 8, 7, 4, 'spruce_planks', 'red_terracotta')):
    m.casa(x, z, l, p, h, pa, te); F(x + 1, -58, z + 3, x + l - 1, -58, z + 3, 'glowstone'); m.lampiao(x + l // 2 + 1, z - 3, 2)
F(-9, -60, 30, -5, -42, 34, 'stone_bricks'); F(-10, -41, 29, -4, -41, 35, 'dark_oak_planks'); F(-9, -40, 30, -5, -40, 34, 'dark_oak_planks'); F(-8, -39, 31, -6, -39, 33, 'dark_oak_planks'); B(-7, -38, 32, 'lantern'); F(-9, -55, 30, -9, -55, 30, 'lantern')
for y in (-56, -52): B(-7, y, 29, 'wall_torch[facing=north]')
for x in range(-30, 31, 6): m.lampiao(x, 28, 1)
m.morro(-34, 86, 26, 40, .4, .74); m.morro(12, 96, 30, 48, .4, .7); m.morro(48, 84, 24, 36, .4, .76)
livre = lambda x, z: -36 < x < 36 and -10 < z < 28 or -12 < x < -2 and 26 < z < 40 or abs(x) < 40 and 28 < z < 52
m.floresta(livre, 150, 20, 74, 0, 14, ('spruce', 'oak', 'spruce', 'cherry')); ep.cenario = m.fim(); print('móveis', mo.n)
# ---------------------------------------------------------------- acabamento
ep.camadas = dict(cor='eq=gamma=1.05:saturation=1.10:contrast=1.03', brilho=.42, clarao=[[ESTOURA + .05, .08, .7, .5], [t0 := 40.0, .06, .4, .07], [41.3, .06, .4, .06], [67.9, .06, .6, .16]])
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'low', 420) * .004 * (.6 + .4 * np.sin(som.n * .9)); [som.do_jogo('mob/cricket' if False else 'ambient/underwater/enter1', 0, 0) for _ in ()]
[j('step/wood' + str(1 + i % 4), 4.7 + i * .24, .07) for i in range(8)]; j('random/wood_click', 8.35, .20); som.batida(17.35, .6, 50, 1.2); j('item/book/open_flip1', 19.8, .12); j('item/book/open_flip2', 25.3, .14); j('random/wood_click', 28.86, .22); j('random/fuse', 28.95, .12); j('random/fuse', 32.4, .13); j('random/fuse', 62.45, .13)
som.batida(ESTOURA + .02, 1.0, 40, 2.2); j('fireworks/launch1', 63.0, .24, 1, .6); som.sino(39.1, (784, 1046, 1318), .06, 2, 2.4)
from episodios.anonovo_musica import compoe; compoe(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS])
tons(ep, [[0, 999, .66, 1.18, 1.08, [.82, .99, 1.30]]]); legendas(ep)
def ltr(a, b, t, k, y, c): return f'Dialogue: 2,{legenda.tempo(a)},{legenda.tempo(b)},mel,{{\\pos(540,{y})\\fs{k}\\1c{legenda.cor(c)}\\fad(160,200)}}{t}'
arq = SA / 'legenda.ass'; arq.write_text(arq.read_text() + '\n'.join((ltr(68.2, 70.45, 'FELIZ 2027!', 170, 1500, '#ffe27a'),)) + '\n')
ep.grava(SHADER + 'RAIN_PUDDLES=0\nREFLECTION_RES=1.0\nBLOCK_REFLECT_QUALITY=3\nCOLORED_LIGHTING=128\nSSAO_I=110\nTM_EXPOSURE=1.0\nXLIGHT_R=0.72\nXLIGHT_G=0.98\nXLIGHT_B=1.42\n', eco=.18)
