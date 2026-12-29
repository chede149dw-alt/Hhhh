"""O mundo acabou, e a gente controla os elementos · abertura e capítulo 1"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from filme import *
from cenario import Mundo
ep = Episodio('elementos', sys.argv[1], 160.4, 71); som = ep.som; SK = RAIZ / 'cenas/elementos/skins'
F_ = (('shed', 3.4, 's1', 0, 1.6), ('shed', 10.4, 's1', 2.6, 5.05), ('shed', 22.7, 's1', 6.4, 9.8), ('shed', 29.4, 's1', 10.95, 14.85), ('shed', 34.0, 's1', 15.75, 17.15), ('shed', 40.4, 's1', 18.3, 20.3), ('shed', 45.4, 's1', 21.1, 22.5), ('shed', 52.0, 's1', 23.45, 27.0), ('shed', 56.9, 's1', 27.9, 30.95), ('shed', 61.4, 's1', 31.95, 34.3), ('shed', 66.0, 's1', 35.2, 37.45), ('shed', 82.2, 's1', 38.3, 39.95), ('shed', 88.0, 's1', 40.65, 42.7), ('shed', 92.4, 's1', 43.5, 45.55),
      ('iris', 103.0, 'i1', 0, 1.95), ('shed', 110.8, 's1', 46.4, 48.65), ('iris', 114.9, 'i1', 3.28, 5.75), ('iris', 118.4, 'i1', 6.86, 11.4), ('shed', 123.7, 's1', 49.1, 50.75), ('iris', 125.8, 'i1', 12.05, 13.3), ('agente', 128.2, 'a1', 0, 3.2), ('shed', 135.35, 's1', 51.05, 53.2), ('juca', 146.7, 'j1', 0, 1.45), ('shed', 148.8, 's1', 53.35, 54.48), ('juca', 151.8, 'j1', 2.45, 4.95))
for f in F_: ep.fala(*f, .13, .2)
X, ZB, C = .5, -44.5, -44.5                # avenida · casa dos bolos · poço
A2, A3, A4, A5, TIT, PRE = 2.4, 4.95, 6.6, 9.4, 13.4, 16.6
Q1, Q2, Q3, Q4, Q5, Q6, Q7, Q8, Q9, Q10, Q11, Q12 = 18.4, 22.0, 26.2, 28.6, 33.4, 35.6, 43.4, 47.0, 51.6, 56.4, 60.4, 65.2
R1, R2, R3, R4, R5, R6, R7, R8, R9 = 70.8, 75.0, 79.2, 84.4, 87.8, 90.5, 92.3, 95.8, 99.2
T1, T2, T3, T4, T5, T6, T7, T8, T9 = 102.6, 105.0, 109.2, 114.2, 117.9, 123.5, 127.5, 131.5, 134.6
V1, V2, V3, V4, FIM = 136.6, 141.2, 146.2, 150.4, 156.4
ep.hora = [(0, 13250), (Q1 - .01, 13250), (Q1, 23050), (Q6 - .01, 23150), (Q6, 23300), (Q12, 23380), (R1 - .01, 23400), (R1, 24350), (R4, 24600), (R6, 24650), (T1, 24900), (T8, 25100), (V1 - .01, 25150), (V1, 18000), (99999, 18000)]
pl = ep.plano; b = lambda x, y, z: (x, y, ZB + z)
# ================= câmera
corre0 = lambda t: linha(t, (0, 36), (2.5, 19.5), (3.1, 17.2), (99, 17.2))
pl(0, A2, [(t / 10, (X - 1.1, -59.45 + .02 * t, corre0(t / 10) - 5.2 + .05 * t)) for t in range(26)], [(t / 10, (X, -58.75, corre0(t / 10))) for t in range(26)], [(0, 58), (A2, 50)], 1.6)
pl(A2, A3, [(A2, (X + 2.9, -59.4, 14.9)), (A3, (X - .5, -59.6, 14.0))], [(A2, (X, -58.6, 17.2)), (A3, (X, -58.7, 17.2))], [(A2, 66), (A3, 58)], .8)
pl(A3, A4, [(A3, (X - 2.9, -59.2, 14.3)), (A4, (X - 2.3, -59.0, 14.8))], [(A3, (X + .2, -58.5, 16.0)), (5.7, (X + .1, -58.4, 16.2)), (A4, (X + .1, -58.5, 16.8))], [(A3, 64), (A4, 46)], .5)
pl(A4, A5, [(A4, (X + 1.4, -59.0, 8.2)), (A5, (X - 1.0, -57.6, 8.8))], (X, -58.2, 17.2), [(A4, 66), (A4 + .5, 76), (A5, 56)], 1.2)
pl(A5, TIT, [(A5, (X - 1.15, -58.7, 14.7)), (TIT, (X - .7, -58.55, 15.1))], [(A5, (X + .15, -58.55, 17.2)), (12.0, (X + .1, -58.5, 17.2)), (TIT, (X + .05, -58.42, 17.2))], [(A5, 42), (TIT, 34)], .7)
pl(TIT, Q1, [(TIT, (X, -47, 4)), (PRE, (X + .5, -25, -5)), (Q1, (X + .5, -23, -7))], [(TIT, (X, -47, 40)), (PRE, (X + 1, -19, 60)), (Q1, (X + 1, -18, 60))], [(TIT, 62), (Q1, 66)], .3)
cores_no_ceu(ep, 'ceu', TIT, Q1, lambda t: vetor(t, [(TIT - 1.5, (34, 26, 92)), (Q1, (-14, -6, 88))]), tam=1.8)
pl(Q1, Q2, [(Q1, b(.6, -57.35, 3.9)), (Q2, b(-.2, -57.7, 3.3))], [(Q1, b(-4.6, -59.2, 0)), (Q2, b(-4.8, -59.1, 0))], [(Q1, 48), (Q2, 40)], .4)
pl(Q2, Q3, [(Q2, b(-1.5, -58.75, 1.0)), (Q3, b(-1.8, -58.72, .8))], b(-4.5, -58.75, 0), [(Q2, 46), (Q3, 38)], .5)
pl(Q3, Q4, [(Q3, b(-1.2, -58.2, 4.2)), (Q4, b(-.6, -58.2, 4.1))], [(Q3, b(-2.8, -58.9, 0)), (Q4, b(.3, -58.8, 0))], 58, .6)
pl(Q4, Q5, [(Q4, b(.15, -58.4, .1)), (Q5, b(.45, -58.4, .05))], [(Q4, b(1.9, -58.42, 0)), (Q5, b(1.9, -58.42, 0))], [(Q4, 52), (Q5, 40)], .9)
pl(Q5, Q6, [(Q5, b(1.55, -58.5, .75)), (Q6, b(1.6, -58.5, .7))], b(.0, -58.45, 0), [(Q5, 50), (Q6, 42)], .4)
pl(Q6, Q7, [(Q6, b(-2.7, -58.0, 1.05)), (37.5, b(-2.0, -57.95, 1.0)), (Q7, b(-1.1, -57.9, .95))], [(Q6, b(3, -58.8, 0)), (37.4, b(12, -59.3, -.2)), (Q7, b(12, -59.3, -.2))], [(Q6, 58), (37.6, 50), (Q7, 46)], .4)
pl(Q7, Q8, [(Q7, b(7.6, -59.62, -1.5)), (Q8, b(7.2, -59.55, -1.2))], [(Q7, b(4.2, -58.8, .1)), (Q8, b(4.2, -58.9, .1))], [(Q7, 56), (Q8, 48)], .5)
pl(Q8, Q9, [(Q8, b(4.6, -57.6, 2.2)), (Q9, b(4.0, -46.6, 3.4))], [(Q8, b(12, -59.6, 0)), (Q9, b(24, -60, -1))], [(Q8, 60), (Q9, 60)], .4)
xb = lambda t: linha(t, (Q9, 15.0), (55.2, 27.5), (55.9, 28.4), (99, 28.4))
pl(Q9, Q10, [(Q9 + i * .1, b(xb(Q9 + i * .1) + 4.4, -59.0 + .008 * i, 2.3)) for i in range(49)], [(Q9 + i * .1, b(xb(Q9 + i * .1), -58.9, 0)) for i in range(49)], [(Q9, 56), (54.4, 56), (55.0, 46), (Q10, 42)], .8)
pl(Q10, Q11, [(Q10, b(30.4, -58.6, .9)), (Q11, b(30.1, -58.55, .75))], b(28.4, -58.42, 0), [(Q10, 48), (Q11, 34)], .5)
pl(Q11, Q12, [(Q11, b(49.4, -59.15, -2.6)), (Q12, b(49.8, -59.15, -2.3))], [(Q11, b(52.4, -59.0, .4)), (Q12, b(52.3, -59.05, .2))], [(Q11, 52), (Q12, 44)], .4)
pl(Q12, R1, [(Q12, b(51.7, -58.7, -1.3)), (68.2, b(51.9, -58.75, -1.0)), (R1, b(52.0, -58.7, -.9))], [(Q12, b(53.4, -59.75, .2)), (68.0, b(53.6, -59.8, .3)), (68.6, b(54.75, -59.85, 1.9)), (R1, b(54.75, -59.8, 1.9))], [(Q12, 52), (68.0, 42), (68.7, 46), (R1, 34)], .8)
pl(R1, R2, [(R1, (X - 3.4, -59.75, .5)), (R2, (X - 2.4, -59.7, 2.2))], [(R1, (X, -55.5, 30)), (R2, (X, -56, 30))], [(R1, 70), (R2, 66)], .5)
pl(R2, R3, [(R2, (X + 7.5, -40.5, 14)), (R3, (X + 4.0, -44.0, 18))], [(R2, (X, -60, 22)), (R3, (X, -60, 25))], [(R2, 56), (R3, 50)], .4)
zc = lambda t: linha(t, (R1, 8.0), (R2, 13.0), (R3, 19.5), (82.0, 23.6), (R4, 24.6), (R5, 29.5), (99, 29.5))
pl(R3, R4, [(R3, (X + .9, -58.9, 26.6)), (R4, (X + .6, -58.75, 28.0))], [(R3, (X, -58.7, 19.5)), (R4, (X, -58.55, 24.6))], [(R3, 48), (R4, 42)], .7)
pl(R4, R5, [(R4, (X - .95, -58.0, 21.4)), (R5, (X - .75, -58.15, 26.7))], [(R4, (X + .3, -58.7, 40)), (R5, (X + .3, -58.7, 40))], [(R4, 50), (R5, 40)], .7)
pl(R5, R6, [(R5, (X + 1.35, -58.05, 40.1)), (R6, (X + 1.1, -58.1, 39.9))], [(R5, (X - .1, -58.6, 30)), (R6, (X - .1, -58.6, 30))], [(R5, 40), (R6, 34)], .4)
pl(R6, R7, [(R6, (X, -58.45, 36.2)), (R7, (X, -58.42, 36.6))], (X + .3, -58.3, 38.6), [(R6, 48), (91.0, 44), (R7, 26)], 1.2)
zf = lambda t: linha(t, (R7, 28.5), (R8, 13.0), (R9, 2.6), (99, 2.6))
pl(R7, R8, [(R7 + i * .1, (X - 1.0, -59.35, zf(R7 + i * .1) - 5.0)) for i in range(36)], [(R7 + i * .1, (X, -58.75, zf(R7 + i * .1))) for i in range(36)], [(R7, 58), (R8, 52)], 1.8)
zg = lambda t: linha(t, (R8, 20.0), (R9, 5.0))
pl(R8, R9, [(R8 + i * .1, (X - 4.9, -58.9, zg(R8 + i * .1) + .8)) for i in range(35)], [(R8 + i * .1, (X + .4, -58.8, zg(R8 + i * .1) + .4)) for i in range(35)], 54, 1.5)
pl(R9, T1, [(R9, (X + 2.4, -55.2, 14.8)), (T1, (X + 1.4, -56.3, 13.0))], [(R9, (X, -58.6, 4)), (T1, (X, -58.8, 3))], [(R9, 52), (T1, 42)], .6)
pl(T1, T2, [(T1, (X + 2.0, -45.9, 9.4)), (T2, (X + 2.6, -45.7, 10.0))], [(T1, (X + 6.8, -44.6, 13.2)), (T2, (X + 6.7, -44.5, 13.1))], [(T1, 34), (T2, 19)], .5)
pl(T2, T3, [(T2, (X - 3.6, -59.6, -1.2)), (T3, (X - 1.6, -59.4, -1.6))], [(T2, (X + .8, -56.2, 9)), (T3, (X + .6, -57.2, 9))], [(T2, 76), (T3, 70)], 1.2)
pl(T3, T4, [(T3, (X + 1.5, -58.0, 9.4)), (T4, (X + 1.15, -58.2, 8.3))], [(T3, (X - .3, -58.2, 3.4)), (T4, (X, -58.6, 2.8))], [(T3, 60), (T4, 44)], .6)
pl(T4, 115.75, [(T4, (X + 1.15, -58.6, 4.7)), (115.75, (X + .95, -58.6, 4.45))], (X - .18, -58.52, 2.7), [(T4, 42), (115.75, 32)], .6)
pl(115.75, T5, [(115.75, (X + .5, -58.42, 4.0)), (T5, (X + .35, -58.42, 4.3))], (X - .15, -58.42, 6.3), [(115.75, 44), (T5, 34)], .5)
pl(T5, T6, [(T5, (X - 4.2, -58.7, 3.0)), (T6, (X - 3.4, -58.65, 3.4))], [(T5, (X, -58.6, 4.0)), (T6, (X, -58.6, 4.1))], [(T5, 46), (T6, 38)], .5)
pl(T6, 125.6, [(T6, (X + .75, -58.5, 5.2)), (125.6, (X + .7, -58.5, 5.1))], (X, -58.5, 2.6), [(T6, 44), (125.6, 40)], .8)
pl(125.6, T7, [(125.6, (X + .6, -58.4, 3.7)), (T7, (X + .45, -58.42, 4.0))], (X - .15, -58.45, 5.6), [(125.6, 54), (T7, 42)], .8)
pl(T7, T8, [(T7, (X - 1.9, -42.9, 14.8)), (T8, (X - 2.6, -42.75, 15.4))], (X - 7.0, -42.55, 19.4), [(T7, 42), (T8, 22)], .4)
ze = lambda t: linha(t, (T8, 3.2), (133.6, 14.2), (134.4, 17.5), (99999, 17.5))
pl(T8, T9, [(T8 + i * .1, (X - 1.0, -59.25, ze(T8 + i * .1) + 5.6)) for i in range(32)], [(T8 + i * .1, (X, -58.75, ze(T8 + i * .1))) for i in range(32)], [(T8, 58), (T9, 50)], 1.6)
pl(T9, V1, [(T9, (X + 3.2, -55.6, 13.4)), (V1, (X + 1.4, -54.2, 15.6))], [(T9, (X, -59.6, 17.5)), (V1, (X, -62.5, 17.5))], [(T9, 62), (V1, 56)], 1.)
pl(V1, V2, [(V1, (C + 2.6, -56.6, -4.6)), (V2, (C - 1.8, -57.4, -5.2))], [(V1, (C, -42, .5)), (138.6, (C, -48.5, .4)), (V2, (C, -54.6, .3))], [(V1, 30), (138.2, 36), (V2, 62)], .5)
pl(V2, V3, [(V2, (C - 2.4, -58.3, -5.8)), (V3, (C + .2, -57.7, -6.1))], [(V2, (C, -56.0, 0)), (V3, (C, -56.6, 0))], [(V2, 60), (V3, 48)], .5)
pl(V3, 148.4, [(V3, (C - 1.2, -58.35, 2.2)), (148.4, (C - .9, -58.4, 3.0))], (C + .5, -58.55, 9), [(V3, 46), (148.4, 32)], .5)
pl(148.4, V4, [(148.4, (C + .55, -57.2, 1.42)), (V4, (C + .42, -57.2, 1.34))], (C, -56.92, 0), [(148.4, 66), (V4, 60)], .6)
pl(V4, FIM + .3, [(V4, (C - 4.6, -58.9, .9)), (FIM + .3, (C - 3.6, -58.75, .9))], [(V4, (C, -58.4, 1.6)), (152.4, (C, -58.7, 1.2)), (FIM + .3, (C, -58.75, .95))], [(V4, 60), (FIM, 46)], .5)
pl(FIM + .3, 999, (C, -40, -30), (C, -40, 10), 60, .1)
for q in ((2.55, .8, 5), (A4, 3.2, 2.2), (36.35, 2.0, 4), (90.75, 1.4, 4), (99.3, .7, 5), (105.4, 1.0, 5), (106.3, 1.0, 5), (107.2, 1.2, 5), (108.1, 1.4, 4), (109.5, .7, 6), (134.35, 1.6, 2.5), (135.2, 3.0, 2.6), (140.6, 1.6, 3)): ep.tremor(*q)
ep.MAOS = dict(ep.MAOS, cristal=lambda t: ([-74 + 2 * S(t * 2), -18, 0], [40, 0, 0]))
# ================= Shed
GESTOS.update(cabecao=lambda t: ([-150, -10, 0], [-150, 10, 0]), corre2=lambda t: ([62 * S(t * 15), 0, 8], [-62 * S(t * 15), 0, -8]), defende=lambda t: ([-94, -10, 0], [-40, 0, -24]), espreguica=lambda t: ([-168 + 6 * S(t * 7), 0, -14], [-168 + 6 * S(t * 7 + 1), 0, 14]), olha_mao=lambda t: ([-80 + 2 * S(t * 5), 2, 0], [-10, 0, -8]), caido=lambda t: ([-8, 0, 6], [-8, 0, -6]), chuta=lambda t: ([-60, 0, 0], [-60, 0, 0]), conta=lambda t: ([-86 + 5 * S(t * 4), 6 * S(t * 2), 0], [-12, 0, -8]), joelho=lambda t: ([-46, -16, 0], [-46, 16, 0]), queda=lambda t: ([-140 + 12 * S(t * 5), 0, 40], [-140 + 12 * S(t * 5 + 2), 0, -40]), flutua=lambda t: ([-40 + 6 * S(t * 1.4), 0, 60], [-40 + 6 * S(t * 1.4 + 1), 0, -60]), render=lambda t: ([-150, 0, -10], [-150, 0, 10]), radio=lambda t: ([-128, -20, 0], [-6, 0, -6]), mira=lambda t: ([-84, 6, 0], [-78, 34, 0]), manda=lambda t: ([-92 + 4 * S(t * 9), 0, 0], [-10, 0, -10]), sombra=lambda t: ([-88 + 10 * S(t * 7), 0, 8], [-80 + 10 * S(t * 6 + 2), 0, -8]))
sh = ep.ator('shed', bonecos.voce_novo(ep.saida, SK / 'shed.png'), fase=.4); sh.visual['luz'] = 13
sh.vivo = [(0, TIT), (Q1, Q4), (Q5, Q12), (R1, R6), (R7, T1), (T2, T7), (T8, V1 + .02), (V1 + .02, V3), (V3, FIM + .3)]
n = lambda *k: list(k)
sh.onde = [(t / 10, (X, 0, corre0(t / 10))) for t in range(32)] + n((TIT, (X, 0, 17.2)), (Q1 - .01, (X, 0, 17.2)), (Q1, (-4.2, .62, ZB)), (Q2 - .01, (-4.2, .62, ZB)), (Q2, (-4.5, -.02, ZB)), (Q3 - .01, (-4.5, -.02, ZB)), (Q3, (-3.6, 0, ZB)), (Q4, (.4, 0, ZB)), (Q5 - .01, (.4, 0, ZB)), (Q5, (.0, 0, ZB)), (Q6 - .01, (.0, 0, ZB)), (Q6, (.7, 0, ZB)), (36.9, (.7, 0, ZB)), (39.6, (3.6, 0, ZB - .85)), (Q7 - .01, (3.6, 0, ZB - .85)), (Q7, (3.9, 0, ZB + .1)), (44.4, (4.2, 0, ZB + .1)), (Q8, (4.2, 0, ZB + .1)), (Q9 - .01, (9.5, 0, ZB + .3))) + [(Q9 + i * .1, (xb(Q9 + i * .1), 0, ZB)) for i in range(49)] + n((Q11 - .01, (28.4, 0, ZB)), (Q11, (52.1, -.60, ZB + .7)), (R1 - .01, (52.1, -.60, ZB + .7))) + [(R1 + i * .4, (X, 0, zc(R1 + i * .4))) for i in range(43)] + n((R6, (X, 0, 29.5)), (R7 - .01, (X, 0, 29.5))) + [(R7 + i * .1, (X, 0, zf(R7 + i * .1))) for i in range(35)] + [(R8 + i * .1, (X + .4, 0, zg(R8 + i * .1))) for i in range(1, 34)] + n((R9, (X, 0, 2.6)), (T8 - .01, (X, 0, 2.6))) + [(T8 + i * .1, (X - .62 * suave(T8 + i * .1, T8, T8 + .4) * (1 - suave(T8 + i * .1, 132.6, 133.5)), 0, ze(T8 + i * .1))) for i in range(32)] + n((135.2, (X, 0, 17.5)), (V1 - .01, (X, -7.5, 17.5)), (V1, (C, 26, .5)), (138.6, (C, 13, .4)), (140.5, (C, 3.4, .2)), (141.2, (C, 2.5, 0)), (V3, (C, 1.6, 0)), (V4, (C, 1.45, 0)), (152.8, (C, 0, .0)), (999, (C, 0, .0)))
sh.giro = [(0, 180), (TIT, 180), (Q1, 270), (Q6, 270), (Q12, 270), (Q12 + .01, 270), (R1, 0), (R6, 0), (R7, 180), (R9 - .01, 180), (R9, 180), (R9 + .7, 0), (T8, 0), (133.7, 0), (134.5, 180), (135, 330), (V1 - .01, 330), (V1, 180), (V3 - .01, 200), (V3, 200), (148.39, 200), (148.4, 120), (149.0, 350), (V4 - .01, 350), (V4, 350), (999, 354)]
sh.olha = [(0, (0, 0)), (.55, (0, 0)), (1.0, (0, 88)), (1.25, (0, 88)), (1.7, (0, 0)), (A2, (0, 0)), (2.9, (4, -50)), (3.4, (4, 40)), (4.2, (4, 0)), (5.3, (-4, 0)), (6.5, (0, 0)), (A5, (24, 18)), (12.9, (24, 18)), (13.3, (4, 10)), (Q2, (10, 0)), (22.4, (-22, 0)), (23.5, (-16, 0)), (24.2, (0, 0)), (24.8, (0, 40)), (25.4, (0, -40)), (26.1, (0, 0)), (Q5, (4, 0)), (34.5, (4, 0)), (35.0, (0, -16)), (Q6, (0, 0)), (39.8, (6, 0)), (41.6, (-6, -14)), (Q7, (20, 0)), (44.6, (32, -6)), (46.0, (34, -6)), (Q8, (10, 0)), (Q9, (22, 26)), (53, (22, -26)), (54.2, (22, 26)), (55.2, (10, 0)), (Q10, (0, 0)), (59.4, (12, 0)), (Q11, (26, 0)), (63.4, (30, 0)), (Q12, (-6, 0)), (R1, (-6, 0)), (73, (-12, 30)), (75, (-8, -30)), (R3, (-6, 34)), (81.4, (-6, -34)), (82.2, (-4, 0)), (R4, (0, 0)), (R7, (0, 0)), (93.2, (0, 0)), (93.6, (0, 70)), (94.2, (0, 0)), (R9 + .8, (0, 0)), (100.8, (0, 40)), (101.6, (0, -40)), (T2, (-10, 0)), (107, (-20, 20)), (T3, (0, 0)), (113.4, (0, -20)), (T4, (24, 10)), (117.6, (24, 10)), (T5, (0, 0)), (T8, (0, 0)), (134.5, (24, 0)), (135.2, (0, 0)), (V1, (0, 0)), (V3, (0, 0)), (V4, (4, 0)), (152.6, (0, 0))]
sh.inclina = [(0, 0), (A3, 0), (Q2, 8), (24.4, -6), (Q5, 0), (34.9, 0), (35.3, 14), (Q6, 0), (Q7, 8), (Q10, -5), (Q11, 7), (R1, 0), (R5, 7), (R7, 0), (T3, 6), (T5, -4), (V1, 0), (V4, 9), (155, -5)]
sh.gestos = [(0, 2.9, 'corre2'), (3.0, 5.2, 'render'), (5.25, 9.3, 'defende'), (A5, TIT, 'olha_mao'), (22.2, 23.7, 'espreguica'), (24.4, 26.1, 'ombros'), (34.6, 35.5, 'ombros'), (36.1, 36.7, 'chuta'), (40.0, Q7, 'caido'), (45.2, 46.8, 'aponta'), (Q9, 55.4, 'conta'), (56.9, 59.6, 'cabecao'), (Q11, Q12, 'joelho'), (81.9, 84.2, 'grita'), (87.9, 90.3, 'aponta'), (R7, R9, 'corre2'), (99.6, T1, 'render'), (T2, 108.8, 'render'), (110.6, 113.2, 'comemora'), (T4, 117.8, 'olha_mao'), (T5, 123.4, 'ombros'), (123.6, 125.4, 'ombros'), (T8, 134.3, 'corre2'), (135.15, V2, 'queda'), (V2, V4 + 1.6, 'flutua'), (154.2, 156.2, 'acena')]
sh.bravo = [(0, 0), (4.2, 0), (5.3, .9), (A5, 0), (33.9, 0), (34.6, .4), (Q6, 0), (123.5, 0), (123.8, .7), (T8, 0)]; sh.espanto = [(0, .9), (4, .6), (A5, 1), (13, .6), (Q1, 0), (Q6, .2), (39.8, 1), (43, .7), (45, .4), (54.4, .3), (55.0, 1), (59, .8), (Q11, .2), (65, .3), (R1, .3), (88, .4), (R7, 1), (T3, .1), (T4, .2), (115.4, 1), (T5, .7), (T8, 1), (V3, .5), (148.6, 1), (V4, .4), (999, .1)]
sh.triste = [(0, .4), (Q1, 0), (40, .5), (56.8, .5), (Q11, 1), (Q12, .8), (R1, .5), (R4, .2), (T3, 0), (T5, .5), (V4, 0)]; sh.feliz = [(Q1, Q2 + .2), (22.4, 23.7), (63.0, 64.6), (111.4, 112.4), (V2, 144.6), (154.0, 155.6)]; sh.pulos = [(110.8, 112.2, .10, 4), (54.95, 55.2, .10, 1)]; sh.folego = [(0, 3), (A5, 2.6), (Q1, .7), (Q6, 1), (R7, 3), (T3, 2.2), (T8, 3), (V1, 1.6), (999, 1)]
SX = 0
def do_shed(t, k, r):
    if Q1 <= t < Q2: r['tomba'] = [90, 0, 0, 0, 0, 0]; r['pernas'] = [0, 0]; r['cabeca'] = [0, 0, 0]
    if Q2 <= t < Q3: r['pernas'] = [-84, -84]
    if Q11 <= t < R1: r['pernas'] = [-86, -78]
    if 36.1 <= t < 36.75: r['pernas'] = [-86 * suave(t, 36.15, 36.33) * (1 - suave(t, 36.45, 36.7)), 0]
    if V1 <= t < V2: u = suave(t, 139.4, V2); r['tomba'] = [70 * (1 - u) + 20 * S(t), 24 * S(t * .9) * (1 - u), 40 * (1 - u) * S(t * .7), 0, .5, 0]; r['pernas'] = [14 * S(t * 3), -14 * S(t * 3)]
    if V2 <= t < V4 + 2: r['tomba'] = [14 * S(t * .9) * (1 - suave(t, V4 + .4, V4 + 1.8)), 0, 7 * S(t * .7) * (1 - suave(t, V4 + .4, V4 + 1.8)), 0, .1, 0]; r['pernas'] = [10 * S(t * 1.2), -10 * S(t * 1.2)]
sh.extra = do_shed
def mao_shed(t): r = sh.quadro(ep, t, int(t * QPS)); return onde_mao(r) if r is not SUMIDO else (0, -100, 0)
mf = lambda t: (lambda q: (q[0], q[1] + .10, q[2]))(mao_shed(t))
fogo(ep, 'maofogo', mf, lambda t: (lambda q: (q, q * 1.5))(ch(t, (5.72, 0), (5.95, .45), (6.35, .62), (A4, 1.1), (A5, .46), (TIT, .42))) if 5.72 < t < TIT else (lambda q: (q, q * 1.4))(ch(t, (113.9, 0), (114.5, .22), (117.6, .40), (T8, .34), (T8 + .3, .5), (V1, .3))) if 113.9 < t < V1 else None)
fogo(ep, 'maofogo2', mf, lambda t: (lambda q: (q * 1.5, q * 1.0))(ch(t, (5.8, 0), (6.1, .34), (A4, .9), (A5, .3), (TIT, .28))) if 5.8 < t < TIT else None, 4)
# ================= Sombras
VU = bonecos.vulto(ep.saida); VU['luz'] = 0; r_ = random.Random(5)
def sombra(i):
    v = ep.ator(f'so{i}', dict(VU), fase=i * .37, luz=0); v.sem_piscar = [(0, 999)]; v.gestos = [(-1, 999, 'sombra')]; v.calmo = 2.2; return v
RA = [(-80, 4.7), (-20, 5.0), (14, 4.4), (48, 5.0), (150, 4.4), (212, 4.8)]
MORRE = (105.5, 106.3, 107.1, 107.9, 108.5, 106.7)
for i in range(6):
    v = sombra(i); la = (-2.6, 1.9, -.8, 3.1, 2.4, -3.3)[i]; at = (3.4, 4.6, 6.4, 5.6, 7.6, 7.0)[i]; an, R = RA[i]; an = math.radians(an); p1 = (X + math.sin(an) * R, 0, 17.2 - math.cos(an) * R)
    v.vivo = [(0, A4 + .10), (R7 + .2, T1), (T2, MORRE[i] + .1)]
    k0 = [(j / 5, (X + la * .8 + .22 * S(j * .62 + i * 2.1), 0, corre0(j / 5) + at + .35 * S(j * .45 + i * 1.7))) for j in range(13)] + [(3.6, p1), (A3, tuple(a + (c - a) * .18 for a, c in zip(p1, (X, 0, 17.2))))]
    if i == 2: k0 += [(5.35, (X + .1, 0, 13.2)), (5.8, (X, 1.15, 14.6)), (6.4, (X, .9, 15.7)), (A4 + .1, (X, .8, 15.9))]
    v.onde = k0 + [(R7, (X + la * .7, 0, zf(R7) + at + 1.6))] + [(R7 + j * .25, (X + la * .8, 0, zf(R7 + j * .25) + at + 1.4)) for j in range(1, 15)] + [(R8 + j * .25, (X + 1.2 + la * .5, 0, zg(R8 + j * .25) + at + .4)) for j in range(1, 13)]
    e = (X + (-4.0, -2.4, -.8, .9, 2.5, 4.1)[i], 0, (8.2, 7.0, 7.7, 6.9, 7.8, 8.6)[i]); v.onde += [(R9, (e[0], 0, 13)), (T1, e), (T2, (e[0], 0, e[2] - .3)), (109, (e[0] * .85 + X * .15, 0, e[2] - 1.0))]
    g1 = math.degrees(math.atan2(-(X - p1[0]), 17.2 - p1[2])); v.giro = [(0, 180), (2.5, 180), (3.6, g1 % 360), (A4 + .2, g1 % 360), (R7, 180), (999, 180)]; v.inclina = [(0, 0), (4.2, (-1) ** i * 14), (A4, 0), (R9, 0), (101, (-1) ** i * 16), (105, 0)]; v.andar = True
    if i == 2: v.gestos = [(-1, 5.3, 'sombra'), (5.35, A4 + .2, 'cai'), (R7, 999, 'sombra')]
    vira_cinza(ep, A4 + .08, v.onde[14][1][0] if i != 2 else X, -60, v.onde[14][1][2] if i != 2 else 15.8, 80, .45)
    vira_cinza(ep, MORRE[i], e[0], -60, e[2] - .5, 90, .3)
# o "moço" parado na névoa
mo = sombra(9); mo.vivo = [(R4, R7)]; mo.onde = [(0, (X + .3, 0, 38.6))]; mo.giro = [(0, 0)]; mo.gestos = [(-1, 999, 'caido')]; mo.olha = [(0, (10, 0)), (90.55, (10, 0)), (90.8, (0, 180)), (999, (0, 180))]; mo.inclina = [(0, 0), (90.9, 0), (91.4, 18), (999, 18)]
def olhos(t, k, r): a = suave(t, 90.62, 90.78); r['pecas'] = {n_: (E(1.2) if a > .5 else NADA) for n_ in ('olD', 'olE')}; r['pecas']['riso'] = E(1, sx=suave(t, 91.1, 91.6)) if t > 91.1 else NADA; r['respira'] = 0
mo.extra = olhos
# ================= soldados, Íris e o Agente
SO = bonecos.gente(ep.saida, SK / 'soldado.png', 'soldado'); IR = bonecos.gente(ep.saida, SK / 'comandante.png', 'comandante', [(2, 4, 1, 2, '#c9b9dc'), (5, 4, 1, 2, '#c9b9dc')], (7, '#7a3a4e')); AG = bonecos.gente(ep.saida, SK / 'agente.png', 'agente', [(1, 5, 2, 1, '#f3d9c4'), (5, 5, 2, 1, '#f3d9c4')], (7, '#6a4038'))
TOPO = ((6.6, 11.0, 6.0), (6.6, 11.0, 16.4), (-7.0, 14.0, 8.0), (-7.0, 14.0, 15.0)); CHAO = ((3.6, 5.0), (3.1, 8.2), (-2.7, 5.2), (-2.9, 8.4))
for i in range(4):
    s_ = ep.ator(f'sol{i}', dict(SO), fase=i * .5); s_.visual['luz'] = 13; x, y, z = TOPO[i]; cx, cz = CHAO[i]; s_.vivo = [(T1, T7), (T8, V1)]; t0 = 109.0 + i * .18
    s_.onde = [(0, (X + x, y, z)), (t0, (X + x, y, z)), (t0 + .28, (X + (x + cx) / 2, y + 1.2, (z + cz) / 2)), (t0 + .75, (X + cx, 0, cz)), (T8 - .01, (X + cx, 0, cz)), (T8 + .3, (X + cx, 0, cz + .8)), (134.6, (X + cx * .95, 0, 12.6 + (i % 2) * .8)), (999, (X + cx * .95, 0, 12.9 + (i % 2) * .8))]; g = math.degrees(math.atan2(-(0 - x), 7 - z)) % 360; g2 = math.degrees(math.atan2(-(0 - cx), 2.6 - cz)) % 360
    s_.giro = [(0, g), (t0, g), (t0 + .7, g2), (T8, g2), (T8 + .35, 360 if g2 > 180 else 0), (999, 360 if g2 > 180 else 0)]; s_.gestos = [(T1, 109, 'mira'), (109.05 + i * .18, 109.7 + i * .18, 'comemora'), (T4, T7, 'mira'), (T8, 134.6, 'corre2')]; s_.sem_piscar = [(0, 999)]; ep.ev(0, f'item sol{i} mainhand minecraft:spyglass')
ir = ep.ator('iris', IR, fase=.9); ir.visual['luz'] = 14; ir.vivo = [(T1, T7), (T8, V1)]; ir.onde = [(0, (X + 6.7, 14.0, 13.1)), (109.3, (X + 6.7, 14.0, 13.1)), (109.6, (X + 4, 15.0, 9.6)), (110.2, (X - .15, 0, 6.6)), (T4, (X - .15, 0, 6.4)), (T5 - .01, (X - .15, 0, 5.8)), (T5, (X - .1, 0, 5.6)), (T8 - .01, (X - .1, 0, 5.6)), (T8, (X + .35, 0, 5.5)), (T8 + .4, (X + 1.25, 0, 5.2)), (132.7, (X + 1.3, 0, 5.3)), (134.6, (X + 1.0, 0, 9.4)), (999, (X + 1.0, 0, 9.4))]
ir.giro = [(0, 124), (109.3, 124), (110.0, 180), (T8 - .01, 180), (T8, 150), (T8 + .75, 20), (133.0, 0)]; ir.olha = [(0, (16, 0)), (T2, (16, 0)), (110, (0, 0)), (115.0, (10, -8)), (117.6, (0, 0)), (999, (0, 0))]; ir.gestos = [(102.9, 105.2, 'manda'), (109.4, 110.2, 'cai'), (110.6, 114.4, 'costas'), (T4, 118.2, 'cruza'), (118.4, 123.4, 'aponta'), (125.7, 127.6, 'manda'), (T8 + .05, T8 + .8, 'cai'), (132.6, 134.5, 'corre2'), (134.6, 999, 'aponta')]; ir.espanto = [(0, 0), (T8 - .01, 0), (T8, 1), (132.6, .2)]; ir.bravo = [(0, 1), (999, 1)]
ag = ep.ator('agente', AG, fase=.2); ag.visual['luz'] = 10; ag.vivo = [(T7, T8)]; ag.onde = [(0, (X - 7.0, 16.0, 19.4))]; ag.giro = [(0, 236)]; ag.olha = [(0, (10, 14)), (129.4, (10, 14)), (131, (2, -4))]; ag.gestos = [(T7, T8 + 1, 'radio')]; ag.inclina = [(0, -6), (131, 4)]
FX = []
for i in range(6): s_ = (0, 2, 1, 3, 1, 2)[i]; x, y, z = TOPO[s_]; e = ep.atores[f'so{i}'].onde; o = (X + x * .94, -60 + y + 1.35, z); FX.append((MORRE[i] - .42, MORRE[i] + .28, o, (lambda t, i=i: (lambda p: (p[0], -59.2, p[2]))(vetor(t, ep.atores[f'so{i}'].onde))), 2.6))
feixes(ep, 'feixe', FX)
for i, m in enumerate(MORRE): p = vetor(m, ep.atores[f'so{i}'].onde); a, c = math.floor(p[0]), math.floor(p[2]); ep.ev(m - .3, f'bloco {a} -59 {c} light[level=15]'); ep.ev(m + .3, f'bloco {a} -59 {c} air')
# ================= Juca, Cléber e a água
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, SK / 'juca.png'), fase=1.); ju.visual['luz'] = 12; ju.vivo = [(V3, FIM + .3)]; ju.onde = [(0, (C + .5, 0, 9.4)), (V4 - .01, (C + .5, 0, 9.0)), (V4, (C, 0, 5.2)), (151.9, (C, 0, 2.7)), (153.4, (C, 0, 2.05)), (999, (C, 0, 1.95))]; ju.giro = [(0, 176), (999, 178)]; ju.gestos = [(V3, 151.4, 'segura_b'), (151.6, 999, 'segura_b')]; GESTOS.update(segura_b=lambda t: ([-52, -20, 0], [-52, 20, 0])); ju.espanto = [(0, .2)]; ju.feliz = [(152.2, 153.2), (154.4, 156.2)]; ju.inclina = [(0, 8), (V4, -6), (153, 5), (155, -3)]; ju.triste = [(0, 0), (151, .4), (999, .2)]
ep.ev(0, 'bloco -44 -58 9 air'); LZ = [(-45, -57, 8)]
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def peixe(t, k):
    if not V3 <= t < FIM + .3: return None
    p = vetor(t, ju.onde); pis = .12 if int(t * 10) % 34 == 0 else 1; return parado((p[0] - .02, -59.42 + .02 * S(t * 3), p[2] - .52), 176, dict(peixe=E(1, ry=5 * S(t * 1.6), rz=4 * S(t * 2)), sD=E(1, rz=22), sE=E(1, rz=-22), oD=E(pis, sx=1), oE=E(pis, sx=1), nD=E(1, rz=30 * S(t * 6)), nE=E(1, rz=-30 * S(t * 6))))
ep.objeto('cleber', CV, peixe)
liga = lambda t: suave(t, 137.6, 140.6) * (1 - suave(t, V4 + .6, V4 + 2.6)) if V1 <= t < V4 + 3 else 0
fitas_de_agua(ep, 'agua', lambda t: (C, -60.2, .1), liga, 3, 8.5, 1.5, 1.7, .6, 1.9)
aura(ep, 'mar', '#a8ecff', '#2a7cf0', lambda t: (C, -60 + max(-.3, vetor(t, sh.onde)[1] - .5), 0), lambda t: ch(t, (139.6, 0), (140.6, 1.5), (142.5, .8), (V4 + .6, .6), (V4 + 2.2, 0)) if 139.6 < t < V4 + 2.4 else 0, ondas=[140.55, 141.0], tam=1.0, raios=False)
gr = random.Random(6); GT = [(gr.uniform(.8, 6), gr.uniform(0, 6.28), gr.uniform(.2, 7), gr.uniform(.05, .20)) for _ in range(70)]
def gotas(t, k):
    if not 139.8 <= t < V4 + 3: return None
    l = min(suave(t, 139.8, 141), 1 - suave(t, V4 + 1, V4 + 2.8)); return parado((C, -60, 0), 0, {f'g{i}': peca_em(q * math.cos(w), h * l + .12 * S(t * 1.7 + i), q * math.sin(w), z * l, z * l, z * l, i * 30, t * 40 + i * 50, 0) for i, (q, w, h, z) in enumerate(GT)}, .7)
ep.objeto('gotas', dict(bonecos.item_solto(ep.saida, 'gotas', 'minecraft:light_blue_stained_glass'), luz=15), gotas)
# ================= objetos: porta, bilhete, cristal, pegadas, 6:00
DV = bonecos.porta(ep.saida); DV['luz'] = 9
def porta(t, k):
    if not Q1 <= t < Q8: return None
    q = suave(t, 36.32, 36.75); q = q * q; return parado((2.5 - .1, -60, ZB), 90, dict(fol=E(1, rx=-90 * q)))
ep.objeto('porta', DV, porta)
BL = bonecos.placa(ep.saida, 'bilhete', dict(a=[('SHED,', '#ffffff', 190), ('NÃO SAI.', '#ff6a5a', 210), ('- MEL', '#ffd84a', 170)]), larg=11, alt=8); BL['luz'] = 13; ep.objeto('bilhete', BL, lambda t, k: parado((2.24, -58.4, ZB), 90, {**{f'a{i}': E(1) for i in range(5)}, 'tab': E(1, rz=-4)}) if Q1 <= t < 36.32 else None)
P6 = bonecos.placa(ep.saida, 'p6', dict(a=[('6:00', '#ff5a4a', 330)]), larg=14, alt=8); P6['luz'] = 14; ep.objeto('p6', P6, lambda t, k: parado((-4.6, -57.5, ZB - 4.42), 0, {f'a{i}': E(1) for i in range(5)}) if Q1 <= t < Q7 else None)
ep.objeto('cristal', dict(bonecos.item_solto(ep.saida, 'cristal', 'minecraft:amethyst_shard'), luz=15), lambda t, k: parado((54.75, -59.80 + .03 * S(t * 2), ZB + 1.9), 0, dict(g0=[20, t * 40, 30, 0, 24, 0, .42, .42, .42]), .8) if Q12 <= t < R1 else None)
PG = bonecos.pegada(ep.saida); PG['luz'] = 9
for i in range(9): ep.objeto(f'pg{i}', dict(PG), lambda t, k, i=i: parado((54.2 + i * .62, -59.985, ZB + .5 + .17 * (-1) ** i + .06 * i), 90, dict(tab=E(.62, rx=-90, sx=.62), f=E(1))) if Q11 <= t < R1 else None)
# ================= efeitos
explosao_fogo(ep, 'boom', A4, (X, -60, 17.2), 2.9, 8.)
cinza(ep, 0, TIT, X, 14, 7, 9, 4); brasas(ep, 0, A4, X, 22, 5, 10, 2); brasas(ep, A4 + .4, TIT, X, 16, 5, 5, 5); cinza(ep, TIT, Q1, X, 10, 12, 14, 6, (-58, -46))
for k in range(int(Q1 * QPS), int(Q6 * QPS), 2): ep.ev(k / QPS, f'particula white_ash {ep.r.uniform(-6, 1.5):.2f} {ep.r.uniform(-59.5, -57):.2f} {ZB + ep.r.uniform(-4, 4):.2f} 0 0 0')
ep.ev(36.34, *[f'bloco 2 {y} {-45 + z} air' for y in (-60, -59, -58) for z in (-1, 0, 1)]); ep.fumaca(36.4, 2.6, -59.0, ZB, 26, 'poof', .9); ep.fumaca(36.8, 3.6, -59.8, ZB, 26, 'campfire_cosy_smoke', 1.0); ep.ev(36.36, *[f'particula crit {2.6} {ep.r.uniform(-60, -57.5):.2f} {ZB + ep.r.uniform(-1.4, 1.4):.2f} .4 .1 {ep.r.uniform(-.2, .2):.2f}' for _ in range(20)])
cinza(ep, Q6, Q9, 12, ZB, 11, 6, 7); cinza(ep, Q9, Q11, 26, ZB, 9, 6, 7); cinza(ep, Q11, R1, 52, ZB, 5, 5, 4)
cinza(ep, R1, R7, X, lambda t: zc(t) + 5, 8, 10, 8); cinza(ep, R7, T1, X, lambda t: (zf(t) if t < R8 else zg(t)), 6, 7, 5); cinza(ep, T1, V1, X, 9, 8, 10, 5, (-60, -48))
for i in range(5): ep.ev(134.3 + i * .18, *[f'particula {q} {X + ep.r.uniform(-2, 2):.2f} -59.9 {17.5 + ep.r.uniform(-2, 2):.2f} 0 .06 0' for q in ('campfire_cosy_smoke', 'poof', 'large_smoke', 'crit', 'crit')])
BUR = [(dx, dz) for dx in range(-2, 3) for dz in range(-2, 3) if abs(dx) + abs(dz) < 4]
ep.ev(134.35, *[f'bloco {dx} -61 {17 + dz} {"cracked_stone_bricks" if (dx + dz) % 2 else "cobbled_deepslate"}' for dx, dz in BUR]); ep.ev(135.18, *[f'bloco {dx} {y} {17 + dz} air' for dx, dz in BUR for y in (-61, -62, -63)], *[f'bloco {dx} -64 {17 + dz} black_concrete' for dx, dz in BUR]); ep.fumaca(135.22, X, -60, 17.5, 40, 'poof', 1.8); ep.fumaca(135.3, X, -60, 17.5, 16, 'campfire_cosy_smoke', 1.6)
QB = random.Random(3); PQ = [(QB.uniform(-1.8, 1.8), QB.uniform(-1.8, 1.8), QB.uniform(0, .35), QB.uniform(.35, .8)) for _ in range(16)]
ep.objeto('cacos', bonecos.item_solto(ep.saida, 'cacos', 'minecraft:cobblestone'), lambda t, k: parado((X, -60, 17.5), 0, {f'g{i}': peca_em(a, .1 + 1.6 * (t - 135.18) - 6.5 * max(0, t - 135.18 - at) ** 2, c, s, s, s, t * 160 + i * 40, i * 70, t * 90) for i, (a, c, at, s) in enumerate(PQ)}) if 135.18 <= t < V1 else None)
for k in range(int(V1 * QPS), int(FIM * QPS), 2): t = k / QPS; ep.ev(t, f'particula {"bubble_pop" if k % 4 else "glow"} {C + ep.r.uniform(-4, 4):.2f} {ep.r.uniform(-60, -53):.2f} {ep.r.uniform(-4, 6):.2f} 0 .03 0', *([f'particula white_ash {C + ep.r.uniform(-2, 2):.2f} {ep.r.uniform(-56, -46):.2f} {ep.r.uniform(-2, 2):.2f} 0 0 0'] if k % 3 == 0 else []))
ep.ev(140.5, *[f'particula splash {C + ep.r.uniform(-1.4, 1.4):.2f} {ep.r.uniform(-57.5, -56):.2f} {ep.r.uniform(-1.4, 1.4):.2f} {ep.r.uniform(-.4, .4):.2f} .4 {ep.r.uniform(-.4, .4):.2f}' for _ in range(60)])
ep.camadas = dict(cor='', brilho=.55, crf=23, linhas=[[.0, .5], [5.2, 5.75], [A4, A4 + .5], [90.7, 91.5], [R7, 93.0], [135.2, 135.9]], clarao=[[A4 - .03, .04, .45, .85], [36.33, .10, 1.3, .55], [140.5, .08, .5, .35]] + [[m - .02, .04, .22, .28] for m in MORRE],
    pretos=[[16.0, 18.4, .7, 1.2], [25.95, 26.2, .2, .2], [59.9, 60.4, .4, .5], [70.2, 70.8, .5, .7], [136.2, 136.75, .3, .6], [155.6, 159.9, .8, .3]],
    cores=[[0, Q1, 'eq=gamma=1.24:contrast=1.06:saturation=1.10'], [Q1, Q6, 'eq=gamma=1.40:contrast=1.06:saturation=1.05'], [Q6, Q8, 'eq=gamma=1.20:contrast=1.06:saturation=1.10'], [Q8, Q9, 'eq=gamma=1.35:contrast=1.06:saturation=1.10'], [Q9, R1, 'eq=gamma=1.14:contrast=1.06:saturation=1.06'], [R1, T1, 'eq=gamma=1.27:contrast=1.06:saturation=1.05'], [T1, T2, 'eq=gamma=1.40:contrast=1.06:saturation=1.08'], [T2, T7, 'eq=gamma=1.12:contrast=1.06:saturation=1.06'], [T7, V1, 'eq=gamma=1.10:contrast=1.06:saturation=1.04'], [V1, 140.2, 'eq=gamma=1.55:contrast=1.06:saturation=1.10'], [140.2, 161, 'eq=gamma=1.35:contrast=1.06:saturation=1.14']])
# ================= cenário
m = Mundo(211, 13250); r = m.r; F, B_ = m.F, m.B; POCAS = []
for z0 in (-70, -30, 10, 50): F(-75, -61, z0, 0, -61, z0 + 39, 'gray_concrete_powder'); F(1, -61, z0, 75, -61, z0 + 39, 'gray_concrete_powder')
for z0 in (-70, -40, -10, 20, 50): [F(x0, y, z0, x0 + 27, y + 15, z0 + 29, 'air') for x0 in (-58, -30, -2, 26) for y in (-60, -44)]; F(-58, -61, z0, 54, -61, z0 + 29, 'gray_concrete_powder')
[m.morro(x, z, a, h, 0., 2.) for x, z, a, h in ((-92, -55, 15, 26), (-94, 15, 16, 34), (-90, 70, 17, 30), (94, 62, 15, 32), (92, 18, 14, 22), (-40, 98, 13, 28), (8, 99, 12, 36), (52, 98, 13, 30), (-30, -98, 12, 22), (20, -99, 11, 26))]
# avenida
F(-5, -61, -6, 5, -61, 72, 'stone'); m.entulho(-13, -6, 14, 66, 1500, lambda x, z: abs(x) < 4)
for x, z, l, p, h, q in ((-15, 3, 9, 9, 13, 'stone_bricks'), (6, 3, 9, 7, 10, 'light_gray_concrete'), (6, 11, 9, 5, 13, 'stone_bricks'), (6, 17, 10, 10, 23, 'gray_concrete'), (-17, 13, 11, 9, 15, 'gray_concrete'), (-16, 23, 10, 10, 26, 'light_gray_concrete'), (6, 28, 9, 11, 19, 'stone_bricks'), (-15, 34, 9, 10, 20, 'stone_bricks'), (7, 40, 10, 10, 30, 'gray_concrete'), (-17, 45, 11, 11, 32, 'gray_concrete'), (6, 51, 10, 10, 22, 'light_gray_concrete'), (-14, 57, 9, 9, 24, 'light_gray_concrete'), (-29, 8, 10, 12, 27, 'gray_concrete'), (20, 6, 10, 12, 30, 'gray_concrete'), (20, 24, 10, 12, 34, 'stone_bricks'), (-31, 26, 11, 12, 36, 'stone_bricks'), (-4, 66, 10, 8, 26, 'gray_concrete')): m.predio(x, z, l, p, h, q)
F(6, -50, 3, 15, -50, 9, 'stone_bricks'); F(6, -49, 3, 15, -44, 9, 'air'); F(6, -47, 11, 15, -47, 16, 'stone_bricks'); F(6, -46, 11, 15, -40, 16, 'air'); F(6, -50, 15, 10, -50, 17, 'stone_bricks'); F(6, -49, 16, 10, -45, 17, 'air')
F(-15, -47, 3, -7, -47, 12, 'stone_bricks'); F(-15, -46, 3, -7, -40, 12, 'air'); F(-17, -47, 13, -6, -47, 17, 'stone_bricks'); F(-17, -46, 13, -6, -40, 17, 'air'); F(-17, -45, 18, -6, -45, 23, 'gray_concrete'); F(-17, -44, 18, -6, -36, 23, 'air'); F(-10, -60, 19, -7, -46, 22, 'gray_concrete')
F(-6, -60, -5, 6, -56, -3, 'cobblestone'); [B_(r.randint(-6, 6), -55, r.randint(-5, -3), r.choice(['cobblestone', 'cobblestone_slab', 'stone_brick_stairs'])) for _ in range(14)]; F(-3, -60, -2, 4, -60, -2, 'cobblestone_slab') if False else None
for z in (6, 14, 22, 32, 42, 54): [(F(x, -60, z, x, -57, z, 'polished_blackstone_wall'), B_(x, -56, z, 'soul_lantern' if (z + x) % 4 else 'chain')) for x in (-5, 6)]
for x, z in ((-4, 10), (5, 9), (-4, 21), (5, 26), (-5, 36), (4, 45)): B_(x, -60, z, 'netherrack'); B_(x, -59, z, 'fire')
for x, z, l, k_ in ((-3, 5, 3, 2), (1, 10, 2, 3), (-4, 14, 2, 4), (2, 23, 3, 2), (-3, 27, 2, 3), (1, 32, 3, 3), (-4, 40, 3, 4)): POCAS.append((x, z, l, k_))
for x, z, l in ((3, 21, 3), (-4, 29, 3), (3, 38, 3)): F(x, -60, z, x + 1, -60, z + l, 'light_gray_concrete'); F(x, -59, z + 1, x + 1, -59, z + 2, 'gray_stained_glass'); [B_(a, -60, c, 'black_concrete') for a in (x - 1, x + 2) for c in (z, z + l)] if False else None
F(-2, -60, -2, 3, -57, 62, 'air'); F(-1, -61, 0, 2, -61, 60, 'stone'); [B_(r.randint(-3, 3), -61, r.randint(0, 60), r.choice(['cracked_stone_bricks', 'cobblestone', 'gravel', 'andesite', 'gray_concrete_powder'])) for _ in range(170)]
for x, z, l, k_ in POCAS: F(x, -61, z, x + l - 1, -61, z + k_ - 1, 'water'); F(x, -62, z, x + l - 1, -62, z + k_ - 1, 'polished_blackstone')
for z in (3, 9, 17): B_(0, -57, z, 'light[level=9]')
B_(5, -44, 11, 'light[level=14]'); B_(-4, -42, 16, 'light[level=12]')
# casa e os 97 bolos
w = -45; F(3, -61, w - 4, 60, -61, w + 4, 'light_gray_concrete_powder'); m.entulho(3, w - 14, 60, w + 14, 900, lambda x, z: abs(z - w) < 5)
for x, z, l, p, h, q in ((10, -20, 9, 9, 20, 'stone_bricks'), (10, 9, 9, 9, 24, 'light_gray_concrete'), (25, -23, 10, 11, 30, 'gray_concrete'), (25, 10, 10, 9, 18, 'stone_bricks'), (41, -21, 9, 9, 26, 'light_gray_concrete'), (42, 9, 10, 10, 33, 'gray_concrete')): m.predio(x, w + z, l, p, h, q)
F(-7, -61, w - 5, 2, -61, w + 5, 'spruce_planks'); F(-7, -60, w - 5, 2, -56, w + 5, 'white_terracotta hollow'); F(-7, -60, w - 5, 2, -59, w + 5, 'birch_planks hollow'); F(-6, -60, w - 4, 1, -57, w + 4, 'air'); F(-7, -56, w - 5, 2, -56, w + 5, 'dark_oak_planks'); [F(x, -57, w - 4, x, -57, w + 4, 'spruce_log[axis=z]') for x in (-6, -2)]
[F(-8, -55 + i, w - 6 + i, 3, -55 + i, w + 6 - i, 'dark_oak_planks') for i in range(5)]; F(-5, -55, w + 3, -5, -49, w + 3, 'bricks'); F(2, -60, w - 2, 2, -57, w - 2, 'stripped_spruce_log'); F(2, -60, w + 2, 2, -57, w + 2, 'stripped_spruce_log'); F(2, -57, w - 2, 2, -57, w + 2, 'stripped_spruce_log[axis=z]'); F(2, -60, w - 1, 2, -58, w + 1, 'spruce_planks'); F(2, -60, w, 2, -59, w, 'air')
B_(-5, -60, w, 'cyan_bed[facing=west,part=foot]'); B_(-6, -60, w, 'cyan_bed[facing=west,part=head]'); F(-4, -60, w - 1, -1, -60, w + 1, 'light_blue_carpet'); F(-3, -58, w - 5, -2, -58, w - 5, 'air'); F(-7, -58, w + 2, -7, -58, w + 3, 'air')
for x, y, z, q in ((-6, -60, 2, 'barrel[facing=up]'), (-6, -59, 2, 'potted_dead_bush'), (-6, -60, -2, 'spruce_planks'), (-6, -59, -2, 'candle[candles=2,lit=true]'), (-6, -60, -4, 'bookshelf'), (-6, -59, -4, 'bookshelf'), (-5, -60, -4, 'bookshelf'), (1, -60, 3, 'barrel[facing=up]'), (1, -59, 3, 'candle[candles=2,lit=true]'), (1, -60, -3, 'crafting_table'), (1, -59, -3, 'potted_dead_bush'), (-1, -60, 4, 'spruce_stairs[facing=south]'), (1, -57, -4, 'cobweb'), (1, -57, 4, 'cobweb'), (-6, -57, 4, 'cobweb'), (-5, -57, -4, 'cobweb'), (-1, -58, 0, 'light[level=9]'), (-4, -57, 1, 'light[level=8]'), (0, -58, -1, 'light[level=7]')): B_(x, y, w + z, q)
n_ = 0
for i in range(200):
    if n_ >= 96: break
    x = 5 + i // 2; z = round(1.7 * math.sin(x * .33)) + (1 if i % 2 else -1); n_ += 1; B_(x, -60, w + z, 'candle_cake[lit=true]' if n_ in (1, 2, 4, 7, 12, 19, 28, 40, 45, 47, 55, 70, 88, 93, 94, 95, 96) else 'candle_cake[lit=false]' if n_ % 3 else 'cake[bites=0]')
F(48, -60, w - 4, 54, -60, w - 1, 'air'); F(52, -60, w - 3, 54, -60, w + 3, 'air'); B_(54, -58, w + 1, 'light[level=11]'); B_(51, -58, w - 1, 'light[level=9]'); B_(53, -60, w, 'cake[bites=4]'); B_(51, -60, w + 2, 'candle_cake[lit=true]')
for x, z in ((8, -5), (15, 5), (22, -5), (31, 5), (40, -5), (49, 5)): F(x, -60, w + z, x, -57, w + z, 'spruce_fence'); B_(x, -56, w + z, 'soul_lantern')
# poço debaixo da cidade
c = int(C - .5); F(c - 12, -61, -12, c + 12, -61, 14, 'deepslate'); F(c - 12, -60, -12, c + 12, -36, 14, 'deepslate hollow'); F(c - 11, -60, -11, c + 11, -48, 13, 'air'); F(c - 11, -47, -11, c + 11, -37, 13, 'air'); F(c - 2, -36, -2, c + 2, -34, 2, 'air')
for _ in range(420): x, y, z = r.choice([c - 11, c + 11, c - 10, c + 10]), r.randint(-60, -38), r.randint(-11, 13); B_(x, y, z, r.choice(['deepslate', 'cobbled_deepslate', 'tuff', 'smooth_basalt', 'deepslate_diamond_ore', 'calcite']))
for _ in range(300): x, y, z = r.randint(c - 11, c + 11), r.randint(-60, -38), r.choice([-11, 13, 12, -10]); (abs(x - c - 1) > 2 or y > -56) and B_(x, y, z, r.choice(['deepslate', 'cobbled_deepslate', 'tuff', 'smooth_basalt', 'amethyst_block']))
for _ in range(34): a = r.uniform(0, 6.28); q = r.uniform(5.5, 10); x, z = int(c + math.cos(a) * q), int(1 + math.sin(a) * q); h = r.randint(1, 5); (abs(x - c) > 3 or z < -6) and F(x, -60, z, x, -60 + h, z, r.choice(['pointed_dripstone[vertical_direction=up]', 'amethyst_block', 'deepslate', 'tuff'])) if h > 9 else (abs(x - c) > 3 and (F(x, -60, z, x, -60 + h, z, r.choice(['amethyst_block', 'deepslate', 'smooth_basalt', 'tuff'])), B_(x, -59 + h, z, r.choice(['amethyst_cluster[facing=up]', 'candle[candles=3,lit=true]', 'amethyst_cluster[facing=up]']))))
F(c - 4, -61, -4, c + 4, -61, 4, 'water'); F(c - 4, -62, -4, c + 4, -62, 4, 'dark_prismarine'); [B_(c + a, -62, z, 'sea_lantern') for a, z in ((-3, -3), (3, -2), (-2, 3), (2, 2), (0, 0), (-4, 0), (4, 4))]; F(c - 6, -61, -6, c + 6, -61, 6, 'prismarine_bricks replace deepslate')
F(c, -60, 13, c + 2, -58, 16, 'air'); F(c - 1, -61, 17, c + 3, -56, 17, 'black_concrete'); F(c - 1, -61, 7, c + 3, -61, 13, 'polished_deepslate')
for x, y, z, l in ((0, -50, 0, 15), (0, -42, 0, 15), (1, -46, 1, 15), (0, -54, 1, 13), (0, -56, 5, 8), (-6, -56, -5, 9), (6, -56, 3, 9)): B_(c + x, y, z, f'light[level={l}]')
for x, z in ((-7, 6), (7, 8), (-8, -4), (8, -3)): B_(c + x, -60, z, 'soul_lantern')
ep.cenario = m.fim()
# ================= som
som.seco += passa(som.g.normal(0, 1, len(som.n)), 'band', [90, 520]) * (.006 + .004 * np.sin(som.n * .5) * np.sin(som.n * .23)) * np.interp(som.n, [0, Q1 - .1, Q1, Q6, Q6 + .3, V1, V1 + .2, 161], [1, 1, .25, .25, 1, 1, .4, .3])       # vento
J = som.do_jogo; T_ = som.tambor; CO_ = som.corda
def pe(a, b, passo, v=.09, tipo='stone'): [J(f'step/{tipo}{1 + i % 4}', t, v) for i, t in enumerate(np.arange(a, b, passo))]
def suspense(a, b, v=.07, f=0): [CO_(t, 2.3, [nota(q - 12 + f) for q in ((0, 3, 7), (-1, 3, 6), (-4, 0, 3), (-5, -1, 2))[i % 4]], v, .8, 800) for i, t in enumerate(np.arange(a, b, 2.0))]
def perseguicao(a, b, v=.4):
    for i, t in enumerate(np.arange(a, b, .1667)): T_(t, v * (1 if i % 8 in (0, 3, 6) else .35), 58 if i % 4 == 0 else 92); i % 2 == 0 and som.pizz(t, 110 * 2 ** ((0, 0, 3, 0, 5, 0, 6, 3)[i // 2 % 8] / 12), v * .22)
def tema(a, passo, v, notas=(0, 7, 12, 14, 15, 14, 12, 7, 8, 7, 5, 3, 5, 7, 3, 0), oit=12):
    for i, q in enumerate(notas): som.sino(a + i * passo, (nota(q + oit), nota(q + oit) * 2.0), v, 2.6, 1.8); i % 4 == 0 and CO_(a + i * passo, passo * 4.2, [nota(z) for z in ((0, 7, 15), (-4, 3, 12), (-7, 0, 8), (-5, 2, 11))[i // 4 % 4]], v * 1.6, .8, 1100)
som.batida(0, 1.1, 46, 1.4); perseguicao(0, 5.1, .5); pe(.10, 2.7, .2094, .15); J('mob/enderdragon/growl1', .15, .10); J('mob/ghast/scream1', 1.2, .08); suspense(0, 5, .10); [J(f'mob/endermen/idle{1 + i}', 2.8 + i * .5, .09) for i in range(4)]; vupt(som, 5.2, .12, 200, 2200, .7); J('mob/endermen/scream1', 5.25, .2); J('fire/ignite', 5.78, .3); CO_(5.6, 1.0, [nota(q) for q in (0, 1, 6, 7)], .16, .9, 3000)
J('random/explode1', A4, .5); J('mob/ghast/fireball4', A4, .3); J('mob/enderdragon/hit1', A4 + .05, .2) if False else None; som.batida(A4, 1.7, 36, 2.4); CO_(A4, 3.4, [nota(q - 12) for q in (0, 7, 12, 15, 19)], .22, .05, 2600); [J('fire/fire', A4 + .4 + i * 1.6, .10) for i in range(4)]; J('mob/endermen/death', A4 + .1, .14)
suspense(A5, 13.2, .05); [T_(10.0 + i * .9, .3, 48) for i in range(4)]
som.batida(TIT, 1.5, 38, 2.2); CO_(TIT, 3.6, [nota(q - 12) for q in (0, 7, 12, 15, 19, 24)], .24, .3, 2200); J('ambient/cave/cave13', TIT + .3, .07); som.batida(17.0, .8, 40, 1.6)
J('ambient/nether/soulsand_valley/wind2', Q1, .03); [som.sino(19.0 + i * .5, (1568,), .02, 14, .3) for i in range(6)]; som.sino(21.0, (1047, 1319), .05, 3); [J(f'step/wood{1 + i % 6}', Q3 + .3 + i * .36, .10) for i in range(6)]; suspense(24.5, 33.0, .035); som.sino(34.7, (392, 370), .05, 4); arranha(som, 35.0)
J('mob/zombie/wood2', 36.3, .3); J('mob/zombie/woodbreak', 36.36, .34); som.batida(36.36, 1.1, 48, 1.6); J('dig/wood2', 36.75, .25); CO_(37.0, 7.0, [nota(q) for q in (0, 7, 12, 16)], .11, 2.4, 1500); CO_(39.6, 4.4, [nota(q) for q in (-4, 3, 8, 15)], .12, 1.2, 1700); pe(37.2, 39.6, .4, .08, 'gravel')
tema(44.0, .52, .045); tema(52.4, .52, .05); som.batida(54.7, .7, 46, 1.2); CO_(54.7, 5.4, [nota(q) for q in (-4, 3, 8, 12, 15)], .13, .5, 1500); tema(60.6, .62, .055, (12, 14, 15, 19, 15, 14, 12, 10, 8, 7, 8, 12, 10, 7, 3, 0)); pe(Q9, 55.2, .3, .08, 'gravel'); [J('fire/fire', 44 + i * 3, .018) for i in range(9)]
som.sino(68.7, (1760, 2217, 2637), .05, 2.4, 2.); J('block/amethyst/resonate2', 68.8, .10)
suspense(R1, R6 - .3, .06); J('ambient/cave/cave3', 73, .07); J('ambient/nether/basalt_deltas/long_debris1', 77, .10); pe(R3, R4, .42, .08); [som.fala('nada', 82.2 + d, som_v := ep.V / 's1.mp3', 38.3, 39.95, .13 * v, .9) for d, v in ()]; pe(R4, R5, .4, .08); J('ambient/cave/cave7', 85.2, .08); [T_(86 + i * .9, .28 + i * .03, 46) for i in range(5)]
J('mob/endermen/scream2', 90.74, .32); CO_(90.72, 1.5, [nota(q) for q in (13, 14, 19, 20, 25)], .24, .02, 4500); som.batida(90.75, 1.4, 38, 1.6); perseguicao(R7, T1 - .4, .5); pe(R7, R9, .2094, .13); suspense(R7, T1, .09); J('mob/ghast/moan3', 95.2, .10); J('mob/enderdragon/growl2', 99.6, .16); som.batida(99.3, .9, 44, 1.4); [T_(100 + i * .32, .3 + i * .05, 50) for i in range(8)]
som.batida(T1, 1.2, 40, 1.8); CO_(T1, 6.6, [nota(q - 5) for q in (0, 7, 12, 16, 19)], .20, .2, 2400)
for mm in MORRE: J('block/beacon/power1', mm - .42, .13); J('random/explode2', mm, .22); J('mob/endermen/death', mm + .03, .13); som.batida(mm, .8, 50, 1.0)
perseguicao(T2, 108.9, .34); [J('step/stone3', 109.75 + i * .18, .22) for i in range(4)]; som.batida(110.2, .7, 52, .8); alegre(som, 110.6, 113.3, .045, .2, 262); arranha(som, 113.5); suspense(T4, T7, .06); som.sino(114.4, (330, 311), .05, 2); [T_(118.4 + i * 1.0, .3, 46) for i in range(9)]; som.batida(125.8, 1.0, 44, 1.4)
CO_(T7, 4.4, [nota(q - 24) for q in (0, 6, 7, 13)], .20, 1.4, 700); J('ambient/nether/soulsand_valley/whisper3', T7 + .1, .10); J('random/click', 128.0, .10); J('random/click', 131.3, .10)
perseguicao(T8, 134.4, .5); pe(T8, 134.4, .2094, .14); J('ambient/underwater/additions/earth_crack', 134.3, .3); J('dig/stone1', 134.4, .3); J('random/explode4', 135.18, .3); J('ambient/nether/basalt_deltas/long_debris2', 135.2, .3); som.batida(135.2, 1.5, 36, 2.0); vupt(som, 135.4, .10, 150, 1200, 1.3)
vupt(som, V1, .05, 120, 700, 3.4); CO_(V1 + .2, 4.2, [nota(q - 12) for q in (0, 7, 14)], .10, 1.8, 900); J('ambient/underwater/enter2', 138.0, .14); J('liquid/swim3', 138.8, .14); J('random/splash', 140.5, .3); J('block/conduit/activate', 140.2, .24); som.batida(140.55, 1.1, 48, 1.8); CO_(140.6, 6.0, [nota(q) for q in (3, 10, 15, 19, 22)], .17, .5, 2200); tema(141.4, .44, .055, (15, 19, 22, 26, 27, 26, 22, 19)); J('ambient/underwater/underwater_ambience', 139.8, .05); J('block/conduit/ambient', 142.5, .08)
som.sino(146.4, (587, 698), .04, 3); som.sino(148.7, (1175, 1480, 1760), .06, 3); tema(150.2, .40, .055, (3, 7, 10, 15, 12, 10, 7, 10, 15, 19, 15, 22)); J('random/splash', 152.6, .14); J('liquid/swim1', 154.6, .08); som.batida(FIM + .4, 1.2, 40, 2.0); CO_(FIM + .4, 3.4, [nota(q - 12) for q in (0, 7, 12, 16, 19)], .2, .2, 2000)
# ================= legendas e letreiros
P_ = {a: json.loads((ep.V / f'{a}.json').read_text()) for a in {f[2] for f in F_}}; FA = []
for q, t, a, de, ate in F_:
    ws = [z for z in P_[a] if de - .05 <= z[1] < ate]; FA.append((q, t + ws[0][1] - de, t + ws[-1][2] - de + .35, ' '.join(z[0] for z in ws)))
legenda.filme(ep.saida, FA, dict(shed='#c22f2f', iris='#3b57c9', agente='#2a2a30', juca='#1f7a4a'), [(13.7, 16.5, 'O MUNDO ACABOU', 170, 500, '#ffffff'), (14.6, 16.5, 'E A GENTE CONTROLA OS ELEMENTOS', 62, 640, '#ffb03a'), (16.95, 18.5, 'TRÊS DIAS ANTES', 96, 540, '#ffffff'), (156.7, 159.9, 'CAPÍTULO 2', 74, 470, '#ffb03a'), (157.0, 159.9, 'O MERCADO', 150, 590, '#ffffff')])
ep.som.trilhas.setdefault('nada', np.zeros_like(som.seco)); ep.grava('XLIGHT_R=1.12\nXLIGHT_G=1.07\nXLIGHT_B=1.10\nTM_EXPOSURE=1.06\n', eco=.34, dur_sala=1.8, sala=.42)
