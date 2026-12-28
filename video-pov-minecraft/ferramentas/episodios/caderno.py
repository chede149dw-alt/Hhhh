"""5. A DESCOBERTA: ela é irmã do Juca"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('caderno', sys.argv[1], 50.8, 13); som = ep.som
for f in (('eu', 1.9, 'e', 0, 3.3), ('mel', 6.1, 'm', 0, .72), ('mel', 7.1, 'm', .9, 2.05), ('eu', 9.0, 'e', 4.28, 5.1), ('eu', 10.2, 'e', 5.4, 6.92), ('juca', 12.05, 'j', 0, 2.52), ('eu', 14.9, 'e', 7.66, 10.0), ('juca', 17.6, 'j', 3.7, 5.34), ('juca', 19.7, 'j', 6.08, 7.82),
          ('juca', 23.8, 'j', 8.66, 10.6), ('mel', 25.85, 'm', 2.84, 4.3), ('juca', 27.4, 'j', 11.2, 14.2), ('mel', 33.0, 'm', 5.23, 7.4), ('eu', 35.6, 'e', 10.78, 12.42), ('mel', 40.2, 'm', 8.36, 10.75), ('eu', 45.4, 'e', 13.4, 18.35)): ep.fala(*f)
X = 1.0; ABRE, FOTO, VOLTA, BATE, FRESTA, FECHA, CAI = 1.45, 8.5, 11.8, 38.0, 39.5, 42.9, 43.6
AL = [(30.0, 0), (30.75, 1), (31.45, 2)]                      # travesseiro, travesseiro, cama
ep.hora = [(0, 9000), (60, 9900)]
# ---- câmera
OLHO = (X, -58.36, -2.1)
ep.plano(0, FOTO, [(0, OLHO), (5.2, (X, -58.36, -2.0)), (FOTO, (X, -58.36, -1.75))], [(0, (X, -58.75, 0)), (1.6, (X, -58.6, .5)), (2.0, (X + .1, -58.42, 1.2)), (FOTO, (X + .1, -58.42, 1.2))], [(0, 56), (1.9, 54), (5.4, 48), (FOTO, 34)])
ep.plano(FOTO, VOLTA, [(FOTO, (X, -58.2, 4.6)), (VOLTA, (X, -58.1, 5.4))], (X, -57.95, 7.8), [(FOTO, 56), (VOLTA, 42)])
ep.plano(VOLTA, BATE + 5.35, [(VOLTA, (X, -58.36, -2.35)), (23.6, (X, -58.36, -2.3)), (31.9, (X, -58.36, -2.4)), (32.6, (X, -58.36, -1.75)), (BATE - .1, (X, -58.36, -1.75)), (BATE + .2, (X, -58.36, -2.2)), (39.6, (X, -58.38, -2.0)), (41, (X + .1, -58.4, -1.6)), (60, (X + .1, -58.4, -1.6))],
    [(VOLTA, (X, -58.4, 1.2)), (12.3, (X - .1, -58.42, 1.2)), (14.7, (X - .1, -58.42, 1.2)), (15.2, (X, -58.42, 1.2)), (17.7, (X - .08, -58.42, 1.2)), (19.8, (X - .12, -58.42, 1.2)), (23.6, (X - .1, -58.42, 1.2)), (25.7, (X - .1, -58.4, 1.2)), (26.0, (X + .12, -58.42, 1.2)), (27.2, (X + .12, -58.42, 1.2)), (27.6, (X, -58.42, 1.2)), (31.8, (X, -58.42, 1.2)), (32.6, (X + .15, -58.42, 1.1)), (BATE, (X + .15, -58.42, 1.1)), (BATE + .3, (X, -58.6, 0)), (39.4, (X, -58.6, 0)), (39.8, (X + .5, -58.5, .6)), (60, (X + .5, -58.5, .6))],
    [(VOLTA, 58), (14.6, 54), (15.3, 60), (19.5, 52), (21.5, 50), (23.6, 42), (23.8, 58), (25.8, 50), (26.0, 52), (27.4, 58), (31.9, 58), (33, 46), (35.4, 36), (37.4, 34), (37.9, 50), (38.2, 58), (39.7, 50), (42.6, 38), (43, 50)])
ep.plano(BATE + 5.35, 60, [(43.35, (X, -58.36, -2.2)), (45.3, (X, -58.45, -2.0)), (60, (X, -58.6, -1.85))], [(43.35, (X, -58.6, 0)), (44.0, (X, -59.85, -.85)), (60, (X, -59.85, -.85))], [(43.35, 56), (44.2, 50), (50.8, 38)])
ep.mao(-.3, 1.15, 'bate_porta'); ep.mao(2.2, 4.9, 'aponta'); ep.mao(15.2, 17.0, 'duas'); ep.mao(46.6, 48.8, 'aponta'); ep.MAOS = dict(ep.MAOS, bate_porta=lambda t: ([-84 - 16 * max(0, S((t - .3) * 18.5)), -8, 0], [40, 0, 0]))
for q in ((ABRE, .4, 6), (AL[0][0] + .22, 1.0, 6), (AL[1][0] + .22, 1.2, 6), (AL[2][0] + .25, 2.6, 4), (BATE, 2.8, 4), (CAI + .45, .6, 7)): ep.tremor(*q)
# ---- a Mel
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png')); mel.visual['luz'] = 14; mel.vivo = [(0, FOTO), (VOLTA, 60)]
PM = (X + .1, 0, 1.15); mel.onde = [(0, PM), (12.0, PM), (12.35, (X + .42, 0, 1.15)), (AL[0][0] - .5, (X + .42, 0, 1.15)), (32.1, (X + .42, 0, 1.15)), (32.7, (X + .12, 0, 1.05)), (BATE + .4, (X + .12, 0, 1.05)), (FRESTA - .3, (X + 1.35, 0, .85)), (39.8, (X + .74, 0, .8)), (FECHA - .1, (X + .74, 0, .8)), (FECHA + .2, (X + 1.5, 0, 1.2))]
mel.giro = [(0, 180), (12.1, 180), (12.5, 172), (25.8, 172), (26.1, 118), (31.9, 112), (32.4, 180), (37.3, 180), (BATE, 180), (39.4, 172), (60, 172)]
mel.olha = [(0, (4, 0)), (1.5, (10, 0)), (2.2, (-4, 0)), (5.4, (-2, 0)), (8.0, (10, 20)), (FOTO, (10, 20)), (VOLTA, (6, 0)), (12.4, (4, -36)), (14.6, (4, -36)), (15.2, (12, 10)), (17.6, (14, 14)), (19.7, (8, 0)), (21.6, (2, 0)), (23.7, (4, -34)), (25.8, (0, -10)), (28, (0, -6)), (32.4, (14, 0)), (33.6, (8, 24)), (35.5, (6, 16)), (37.1, (-4, 0)), (39.6, (6, 0)), (60, (4, 0))]
mel.inclina = [(0, 9), (1.6, 7), (2.4, 0), (6.0, 0), (7.5, -7), (FOTO, 8), (VOLTA, 0), (17.6, -7), (21, 5), (32.6, 8), (35.4, -8), (37.1, 0), (39.6, 13), (60, 11)]
mel.gestos = [(1.3, 2.2, 'solto'), (2.4, 5.8, 'solto'), (6.9, FOTO, 'dedinhos'), (15.0, 19.6, 'costas'), (19.8, 23.7, 'dedinhos'), (23.8, 25.7, 'rosto'), (25.8, 27.4, 'grita'), (27.5, 29.7, 'grita'), (29.75, 30.2, 'joga'), (30.5, 30.95, 'joga'), (31.05, 31.7, 'joga2'), (32.3, 35.4, 'dedinhos'), (35.6, 37.2, 'costas'), (37.3, BATE, 'oferece'), (39.7, 42.8, 'solto')]
GESTOS.update(acena_e=lambda t: ([-8, 0, 6], [-152, 0, 10 - 15 * S(t * 13)]), joga=lambda t: ([-170 + 420 * min(t, .24), -14, 0], [-30, 0, -10]), joga2=lambda t: ([-172 + 260 * min(t, .4), -8, 0], [-172 + 260 * min(t, .4), 8, 0]))
mel.bravo = [(0, 0), (25.7, 0), (25.9, 1), (31.9, 1), (32.5, .3), (39.5, .4), (42.5, .5)]; mel.espanto = [(0, 0), (1.6, .1), (2.0, 1), (6.0, .9), (8, .5), (12.1, .9), (14, .3), (19.8, .4), (23.7, .4), (23.9, 1), (25.8, .4), (32.4, .3), (37.1, .3), (37.25, 1), (39.6, .1)]; mel.triste = [(0, 0), (6.6, .5), (14.9, .6), (23.5, .7), (25.7, 0), (32.4, .5), (37, .5), (39.6, 0)]
mel.cor = [(0, 0), (2.0, .1), (3, .4), (7, .6), (12.2, .55), (19.7, .6), (23.8, .75), (24.4, 1), (39, 1), (60, .8)]; mel.folego = [(0, .8), (2, .2), (6, 1), (24, 1.8), (30, 2.8), (33, 2.4), (36, 1.4)]; mel.feliz = [(.9, 1.75), (24.6, 25.7), (33.2, 34.6)]; mel.sem_piscar = [(2.0, 5.9), (21.5, 23.7)]; mel.pulos = [(2.05, 2.3, .08, 1), (26.0, 29.6, .06, 9)]
# ---- o Juca
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, RAIZ / 'cenas/poderes/juca-skin.png'), fase=.6); ju.visual['luz'] = 14; ju.vivo = [(VOLTA, BATE)]
PJ = (X - .42, 0, 1.2); ju.onde = [(0, (X - 1.6, 0, 1.45)), (11.95, (X - 1.6, 0, 1.45)), (12.25, PJ), (AL[0][0] + .2, PJ), (AL[0][0] + .34, (X - .55, 0, 1.3)), (AL[1][0] + .2, (X - .46, 0, 1.25)), (AL[1][0] + .36, (X - .62, 0, 1.4)), (AL[2][0] + .22, (X - .5, 0, 1.3)), (AL[2][0] + .55, (X - 1.7, .5, 1.9)), (60, (X - 2.2, 0, 2.0))]
ju.giro = [(0, 188), (60, 188)]
ju.olha = [(0, (0, 0)), (17.5, (0, 0)), (17.8, (0, 40)), (18.5, (0, 10)), (19.7, (0, 0)), (20.9, (-4, 0)), (21.5, (0, 0)), (21.75, (0, 46)), (22.4, (0, 46)), (22.65, (0, -4)), (23.2, (0, -4)), (23.45, (0, 46)), (23.75, (0, 0)), (24.8, (0, 40)), (25.4, (0, 0)), (27.4, (0, 0)), (28.6, (0, 34)), (29.6, (0, 0)), (60, (0, 0))]
ju.inclina = [(0, 24), (12.0, 24), (12.5, 8), (13.6, -8), (17.6, 0), (20.4, 13), (21.4, 9), (23.7, 0), (28.4, -9), (29.6, 6)]
ju.gestos = [(12.3, 14.5, 'acena_e'), (15.6, 17.2, 'ombros'), (17.6, 19.4, 'oferece'), (19.8, 23.6, 'cintura'), (23.8, 25.6, 'aponta_e'), (25.9, 27.2, 'ombros'), (27.45, 30.1, 'comemora'), (30.25, 31.6, 'cai'), (31.7, BATE, 'cai')]
ju.espanto = [(0, 0), (19.6, 0), (21, .5), (23.7, .7), (23.85, 1), (25.6, .4), (27.4, .3), (30.1, .3), (30.25, 1)]; ju.feliz = [(13.4, 14.4), (28.9, 29.7), (30.2, 30.6), (30.95, 31.3), (31.65, 40)]; ju.pulos = [(12.1, 12.5, .08, 1), (27.4, 29.8, .09, 8)]
def cai(t, k, r):
    h = sum(math.exp(-(t - a - .22) * 7) * min(1, (t - a - .22) * 20) for a, _ in AL if t > a + .22); r['cabeca'][0] -= 34 * h
    if t > AL[2][0] + .22: u = suave(t, AL[2][0] + .22, AL[2][0] + .6); r['tomba'] = [70 * u, 0, 30 * u, 0, 0, 0]
ju.extra = cai
for q in (('excl', 2.0, 3.6), ('excl', 23.85, 25.4), ('veia', 25.95, 29.9), ('excl', 37.15, 37.9), ('veia', 40.3, 42.7)): ep.simbolo('mel', *q)
ep.simbolo('juca', 'excl', 23.8, 25.3)
# ---- o que voa: dois travesseiros e a cama
def voa(i, esc, item, nome):
    a = AL[i][0]
    def f(t, k):
        if not a - .28 < t < a + .95: return None
        p = vetor(t, [(a - .28, (X + .75, -57.9, 1.1)), (a, (X + .7, -57.95, 1.0)), (a + .22, (X - .34, -58.4, .98)), (a + .5, (X - .75, -58.7 if i < 2 else -58.2, .75 if i < 2 else 1.6)), (a + .95, (X - 1.1, -59.9 if i < 2 else -59.2, .6 if i < 2 else 3))]); u = max(0, t - a)
        return parado(p, 0, dict(g0=[u * 500, 20, 40 + u * 700, 0, 24, 0, *esc]))
    ep.objeto(nome, bonecos.item_solto(ep.saida, nome, item), f)
voa(0, (.95, .55, .6), 'minecraft:white_wool', 'trav1'); voa(1, (.95, .55, .6), 'minecraft:pink_wool', 'trav2'); voa(2, (1.7, 1.7, 1.7), 'minecraft:bookshelf', 'estante')
# retrato, placa da casa e o caderno
RT = bonecos.retrato(ep.saida, 'retrato', RAIZ / 'cenas/moca/skin.png', RAIZ / 'cenas/poderes/juca-skin.png', 'cod'); RT['luz'] = 14; ep.objeto('retrato', RT, lambda t, k: parado((X, -58.0, 7.93), 180, dict(foto=E(1), tab=E(1, rz=2.5))))
PC_ = bonecos.placa(ep.saida, 'pcasa', dict(a=[('CASA DO JUCA', '#ffffff', 200)]), larg=17, alt=5); PC_['luz'] = 14; ep.objeto('pcasa', PC_, lambda t, k: parado((X, -57.55, -.12), 180, {f'a{i}': E(1) for i in range(5)}))
CD = bonecos.caderno(ep.saida, 'SHED'); CD['luz'] = 14
def cad(t, k):
    if t < CAI: return None
    v = t - CAI; y = max(-59.93, -56.6 - 9 * v * v); no = y <= -59.93; q = suave(t, CAI + .6, CAI + .9); pulo = .12 * abs(S((v - .6) * 9)) * math.exp(-(v - .6) * 6) if no else 0
    return parado((X, y + pulo, -.85), 180, dict(tab=E(1, rx=-68 if no else -68 - 360 * (1 - v / .61)), capa=E(1)))
ep.objeto('caderno', CD, cad)
# ---- efeitos
def porta(t, a, b): ep.ev(t, *[f'bloco {x} {y} 0 spruce_door[facing=south,half={h},hinge={g},open={"true" if o else "false"}]' for x, g, o in ((0, 'right', a), (1, 'left', b)) for y, h in ((-60, 'lower'), (-59, 'upper'))])
porta(ABRE, 1, 1); porta(BATE, 0, 0); porta(FRESTA, 0, 1); porta(FECHA, 0, 0)
ep.fumaca(BATE, X, -59.4, -.25, 7, 'poof', .8); ep.fumaca(AL[2][0] + .26, X - .5, -59, 1.4, 16, 'cloud', .5)
for a, _ in AL[:2]: ep.fumaca(a + .22, X - .4, -58.4, .9, 7, 'poof', .2)
for i in range(5): ep.ev(CAI + .7 + i * .45, f'particula heart {X + (-1) ** i * ep.r.uniform(.42, .55):.2f} -59.75 {-.35 + ep.r.uniform(-.1, .1):.2f} 0 0 0')
ep.camadas = dict(cor='eq=gamma=1.22:saturation=1.12', brilho=.25, linhas=[[23.85, 24.7], [30.2, 30.5], [30.95, 31.25], [31.67, 32.0]])
# ---- cenário
m = Mundo(31, 9000); F, B_ = m.F, m.B; m.volta(0, -4); F(-15, -60, -20, 17, -44, 16, 'air'); F(-15, -61, -20, 17, -61, 16, 'grass_block')
F(-4, -61, 0, 5, -61, 8, 'spruce_planks'); F(-4, -60, 0, 5, -56, 8, 'light_blue_terracotta hollow'); F(-3, -60, 1, 4, -57, 7, 'air'); F(-4, -60, 0, 5, -60, 0, 'stone_bricks'); F(-4, -56, 0, 5, -56, 8, 'spruce_planks'); [F(x, -60, z, x, -56, z, 'spruce_log') for x in (-4, 5) for z in (0, 8)]
F(0, -60, 0, 1, -59, 0, 'air'); [B_(x, -59, 0, 'glass') for x in (-2, 3)]; [B_(x, -58, 0, 'glass') for x in (-2, 3)]; F(-1, -60, 0, -1, -58, 0, 'stripped_birch_log'); F(2, -60, 0, 2, -58, 0, 'stripped_birch_log'); F(-1, -58, 0, 2, -58, 0, 'stripped_birch_log[axis=x]'); [B_(x, -57, -1, 'light[level=15]') for x in (0, 1)]; B_(0, -59, -3, 'light[level=13]')
for x, g in ((0, 'right'), (1, 'left')): B_(x, -60, 0, f'spruce_door[facing=south,half=lower,hinge={g}]'); B_(x, -59, 0, f'spruce_door[facing=south,half=upper,hinge={g}]')
for i in range(5): F(-5, -56 + i, -1 + i, 6, -56 + i, 9 - i, 'dark_oak_planks')
F(-3, -60, 7, -3, -58, 7, 'bookshelf'); F(4, -60, 7, 4, -58, 7, 'bookshelf'); B_(-2, -60, 7, 'barrel[facing=up]'); B_(-2, -59, 7, 'potted_blue_orchid'); B_(3, -60, 7, 'crafting_table'); B_(3, -59, 7, 'lantern'); F(0, -60, 7, 1, -60, 7, 'spruce_stairs[facing=south]'); F(-1, -60, 2, 2, -60, 5, 'light_blue_carpet'); F(0, -60, 3, 1, -60, 4, 'white_carpet')
B_(0, -57, 4, 'lantern[hanging=true]'); [B_(x, -57, z, 'light[level=14]') for x, z in ((0, 1), (1, 2), (0, 6), (3, 5))]; F(-3, -60, 3, -3, -60, 5, 'spruce_stairs[facing=west]'); B_(4, -60, 3, 'furnace[facing=west,lit=true]'); B_(4, -59, 3, 'cauldron'); [B_(x, -58, 7, 'spruce_trapdoor[facing=north,half=top]') for x in (-2, 3)]
B_(-2, -58, -1, 'wall_torch[facing=north]') if False else None; [B_(x, -58, -1, 'wall_torch[facing=north]') for x in (-1, 2)]; [B_(x, -60, -1, b) for x, b in ((-3, 'flowering_azalea'), (-2, 'potted_oxeye_daisy'), (-1, 'barrel[facing=up]'), (3, 'potted_cornflower'), (4, 'azalea'), (2, 'barrel[facing=up]'))]; B_(-1, -59, -1, 'potted_dandelion'); B_(2, -59, -1, 'potted_red_tulip'); F(0, -60, -1, 1, -60, -1, 'brown_carpet')
F(0, -61, -16, 1, -61, -1, 'dirt_path'); m.lampiao(-2, -4); m.lampiao(3, -4)
livre = lambda x, z: -12 < x < 14 and -18 < z < 13
m.floresta(livre, 260, 14, 60, 0, -4); m.flores(lambda x, z: x in (0, 1) or z >= -1 and -6 < x < 7, 420, 15, 0, -6)
for x, z, a in ((-9, 2, 'cherry'), (10, 3, 'oak'), (-7, -9, 'birch')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-3, -60, -5, 4, -55, -2, 'air'); m.lampiao(-2, -4); m.lampiao(3, -4)
ep.cenario = m.fim()
# ---- som
ambiente(som)
for t in (.12, .46, .8): som.do_jogo('dig/wood' + str(1 + int(t * 9) % 4), t, .2); som.batida(t, .25, 90, .4)
som.do_jogo('random/door_open', ABRE, .13); alegre(som, 2.0, 5.2, .035, .25, 220); som.sino(5.45, (880,), .03, 9); som.sino(5.8, (880,), .03, 9); som.do_jogo('mob/chicken/say1', 5.6, .02); doce(som, FOTO, 11.7, .03)
vupt(som, VOLTA, .05); alegre(som, 12.0, 19.4, .045); [som.tambor(t, .3, 70) for t in (19.9, 20.5, 21.1)]
for t in (21.6, 22.5, 23.3): som.sino(t, (1320, 1980), .035, 12); vupt(som, t, .02)
som.corda(21.5, 2.2, [nota(q - 12) for q in (0, 1, 3)], .06, 1.6, 1200); som.batida(23.82, 1.0, 46, 1.2); som.do_jogo('random/orb', 23.82, .08); alegre(som, 24.0, 29.9, .055, .16, 330)
for i, (a, _) in enumerate(AL): vupt(som, a, .06); som.do_jogo('dig/cloth' + str(1 + i), a + .22, .22); som.do_jogo('damage/hit' + str(1 + i), a + .23, .12)
som.do_jogo('random/explode1', AL[2][0] + .26, .12); som.batida(AL[2][0] + .25, 1.0, 50, 1.0); doce(som, 32.6, 37.2, .032); som.do_jogo('random/door_close', BATE, .26); som.batida(BATE, .9, 60, .9)
[som.sino(38.7 + i * .22, (700,), .012, 14) for i in range(3)]; som.do_jogo('random/door_open', FRESTA, .08, .8); som.do_jogo('random/door_close', FECHA, .14); vupt(som, CAI, .04, 300, 2000, .5); som.do_jogo('dig/cloth2', CAI + .61, .2); som.do_jogo('item/spyglass/use', CAI + .62, .08)
for i, q in enumerate((0, 4, 7, 12)): som.sino(CAI + .85 + i * .1, (nota(q + 24),), .04, 4)
alegre(som, 45.2, 50.6, .045)
ep.legendas({'Perai...': 'Peraí...'}); ep.grava('XLIGHT_R=1.05\nXLIGHT_G=1.05\nXLIGHT_B=1.08\n', eco=.2)
