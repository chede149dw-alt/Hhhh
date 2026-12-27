"""3. ANIME: o último biscoito"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
from luta import *
ep = Episodio('biscoito', sys.argv[1], 60.6, 5); som = ep.som
for f in (('juca', .75, 'j', 0, 2.5), ('eu', 3.7, 'e', 0, 2.36), ('juca', 8.9, 'j', 3.85, 7.2), ('eu', 12.7, 'e', 3.0, 5.72), ('juca', 16.7, 'j', 8.55, 12.98), ('eu', 21.7, 'e', 6.5, 8.68), ('juca', 24.1, 'j', 13.9, 15.5),
          ('eu', 26.55, 'e', 9.05, 10.9), ('juca', 32.62, 'j', 16.38, 17.8), ('juca', 39.7, 'j', 18.7, 20.76), ('eu', 42.2, 'e', 11.5, 13.33), ('eu', 46.2, 'e', 14.05, 17.08), ('juca', 49.6, 'j', 21.7, 24.77), ('juca', 55.1, 'j', 25.52, 30.44)): ep.fala(*f)
FX = 60.5                                                         # sala do flashback
A, B, C, F0, F1 = 6.1, 8.75, 12.55, 16.0, 25.75                   # duelo de fora · Juca · "HOJE" · flashback
R1, HIT, J1, E1_, CO, GA, NP, KN, BUM, Q = F1, 38.1, 39.5, 42.0, 44.2, 45.0, 46.0, 49.35, 53.1, 54.8; FC = Q - 46.4; P = -3.4
DIA, AURORA = 5200, 11150
ep.hora = [(0, DIA), (A - .01, DIA), (A, AURORA), (C - .01, AURORA), (C, DIA), (F0 - .01, DIA), (F0, 7000), (F1 - .01, 7000), (F1, AURORA), (Q - .01, AURORA + 60), (Q, DIA)]
X = .5; jk = lambda *k: list(k)
# ---- câmera
ep.plano(0, A, [(0, (X, -58.15, -.75)), (.8, (X, -58.2, -.75)), (A, (X, -58.38, -.95))], [(0, (X, -58.95, .5)), (.45, (X, -58.95, .5)), (1.0, (X, -58.42, 2.0)), (3.4, (X, -58.42, 2.0)), (3.8, (X, -58.75, .8)), (4.6, (X, -58.45, 2.0)), (A, (X, -58.45, 2.0))], [(0, 56), (.6, 50), (1.2, 46), (3.2, 34), (3.8, 54), (A, 42)])
ep.plano(A, B, [(A, (-9.6, -58.9, .5)), (B, (-8.8, -58.8, .5))], [(A, (X, -58.5, .5)), (B, (X, -58.6, .5))], [(A, 60), (B, 52)])
ep.plano(B, C, [(B, (X - .5, -59.25, .5)), (C, (X - .1, -59.05, .75))], [(B, (X, -58.25, 2.3)), (C, (X, -58.3, 2.3))], [(B, 62), (C, 46)])
ep.plano(C, F0, [(C, (X, -58.38, -.95)), (F0, (X, -58.38, -.85))], [(C, (X, -58.5, 2.0)), (13.6, (X, -58.45, 2.0)), (14.4, (X, -58.9, .5)), (15.1, (X, -58.45, 2.0)), (F0, (X, -58.42, 2.0))], [(C, 54), (15.2, 48), (F0, 26)])
ep.plano(F0, 21.55, [(F0, (FX + .6, -59.0, -3.0)), (21.55, (FX + .1, -59.0, -2.1))], [(F0, (FX, -59.0, .6)), (21.55, (FX, -59.05, .6))], [(F0, 54), (21.55, 50)])
ep.plano(21.55, F1, [(21.55, (FX + .1, -59.0, -2.3)), (F1, (FX, -59.0, -2.2))], [(21.55, (FX + .05, -58.95, .6)), (24.0, (FX - .05, -58.95, .5)), (24.4, (FX, -59.0, .4)), (F1, (FX, -59.0, .4))], [(21.55, 60), (24.0, 60), (24.4, 48), (F1, 44)])
# ---- a luta: eu saio de z negativo, o Juca de z positivo
C1, H2, H3, H4, SM = 29.3, 30.98, 31.42, 31.92, 34.02; AR = [(35.0, 3.0, -1.6), (35.32, 4.7, 1.5), (35.64, 6.3, -.9), (35.98, 8.0, .4)]
relo = relogio([(C1, .16), (H2, .10), (H3, .10), (H4, .20), (SM, .10), (AR[3][0], .14), (HIT, .22)])
ce = [(R1, P, 0, -3.3, 0, 'normal'), (26.35, P, 0, -3.3, 0, 'guarda'), (26.7, P, 0, -4.1, 0, 'saque'), (28.95, P, 0, -1.9, 0, 'saque', 'c'), (29.12, P, .15, -1.3, 0, 'arma_v'), (C1, P, 0, -.85, 0, 'golpe_v', 'r'), (29.5, P, 0, -.8, 0, 'trava'), (30.1, P, 0, -.8, 0, 'trava'),
      (30.32, P, 0, -1.15, 0, 'arma_h'), (30.48, P, 0, -.75, 0, 'golpe_h', 'r'), (30.72, P, 0, -.8, 0, 'recolhe'), (30.94, P, 0, -.95, 0, 'bloqueia', 'r'), (31.12, P, 0, -1.15, 0, 'bloqueia'), (31.28, P, 0, -1.1, 0, 'recolhe'), (H3, P, 0, -.6, 0, 'estoca', 'r'), (31.6, P, 0, -.6, 0, 'recolhe'), (31.78, P, 0, -.5, -120, 'arma_h', 'l'), (H4, P, 0, -.2, -360, 'golpe_h', 'l'), (32.4, P, 0, -.1, -360, 'firme'),
      (33.5, P, 0, -.1, -360, 'guarda'), (33.68, P, 0, -.1, -360, 'abaixa'), (34.0, P, 1.7, -2.6, -360, 'mortal', 'r'), (34.4, P, 0, -5.0, -360, 'pouso', 'c'), (34.72, P, -.0, -5.0, -360, 'abaixa')]
cj = [(R1, P, 0, 3.3, 180, 'normal'), (26.45, P, 0, 3.3, 180, 'guarda'), (26.8, P, 0, 4.1, 180, 'saque'), (28.95, P, 0, 1.9, 180, 'saque', 'c'), (29.12, P, .15, 1.3, 180, 'arma_h'), (C1, P, 0, .85, 180, 'golpe_h', 'r'), (29.5, P, 0, .8, 180, 'trava'), (30.1, P, 0, .8, 180, 'trava'),
      (30.3, P, 0, 1.0, 180, 'guarda'), (30.42, P, -.28, .95, 180, 'abaixa', 'r'), (30.6, P, -.28, .95, 180, 'abaixa'), (30.82, P, .1, 1.0, 180, 'arma_v'), (H2, P, 0, .65, 180, 'golpe_v', 'r'), (31.2, P, 0, .8, 180, 'recolhe'), (H3 - .04, P, 0, 1.0, 180, 'bloqueia', 'r'), (31.6, P, 0, 1.1, 180, 'bloqueia'), (H4, P, 0, 1.1, 180, 'bloqueia'), (32.0, P, .35, 2.0, 180, 'apanha', 'r'), (32.45, P, 0, 6.2, 180, 'derrapa', 'r'),
      (32.72, P, 0, 6.5, 180, 'abaixa'), (33.2, P + .3, 5.6, 4.6, 180, 'salto', 'r'), (33.68, P + .3, 6.4, 3.4, 180, 'arma_v', 'l'), (SM - .06, P, .5, .7, 180, 'desce', 'c'), (SM, P, -.6, .3, 180, 'crava', 'r'), (34.55, P, -.7, .3, 180, 'crava'), (34.72, P, -.8, .6, 180, 'abaixa')]
for i, (t, y, z) in enumerate(AR):                         # choques no ar
    a, b = ('golpe_h', 'bloqueia') if i % 2 else ('bloqueia', 'golpe_v'); u = -1 if i % 2 else 1
    for c, l, q, g in ((ce, -u, a, -360), (cj, u, b, 180)): g = g + (180 if u < 0 else 0); c += [(t - .12, P, y - .3, z + l * 1.9, g, 'voa', 'l'), (t, P, y, z + l * .62, g, q, 'r'), (t + .10, P, y + .1, z + l * .9, g, q)]
ce += [(36.5, P, 1.2, -4.0, -360, 'mortal', 'c'), (36.68, P, 0, -4.4, -360, 'pouso', 'c'), (37.0, P, 0, -4.6, -360, 'saque'), (37.86, P, 0, -4.75, -360, 'saque'), (HIT, P + .35, 0, -.3, -360, 'golpe_h', 'c'), (HIT + .30, P + .35, 0, 3.0, -360, 'passou', 'r'), (39.15, P + .35, 0, 3.2, -360, 'passou'), (J1 + .05, P + .35, 0, 3.2, -360, 'normal'), (BUM, P + .35, 0, 3.2, -360, 'normal')]
cj += [(36.5, P, 1.2, 4.0, 180, 'mortal', 'c'), (36.68, P, 0, 4.4, 180, 'pouso', 'c'), (37.0, P, 0, 4.6, 180, 'saque'), (37.86, P, 0, 4.75, 180, 'saque'), (HIT, P - .35, 0, .3, 180, 'golpe_h', 'c'), (HIT + .30, P - .35, 0, -3.0, 180, 'passou', 'r'), (39.15, P - .35, 0, -3.2, 180, 'passou'), (J1 + .05, P - .35, 0, -3.2, 180, 'normal'), (BUM, P - .35, 0, -3.2, 180, 'normal')]
Le = Lutador(ce, [(26.75, 29.0), (37.88, HIT)], [(33.7, 34.38, 1), (36.12, 36.66, 1)]); Lj = Lutador(cj, [(26.85, 29.0), (37.88, HIT)], [(36.12, 36.66, 1)])
pe_, pj_ = lambda t: Le.lugar(relo(t)), lambda t: Lj.lugar(relo(t))
def segue(f, dx, dz, a, b, y=-58.95, n=20): return [(a + (b - a) * i / n, (f(a + (b - a) * i / n)[0] + dx, y, f(a + (b - a) * i / n)[2] + dz)) for i in range(n + 1)]
def mira(f, a, b, h=1.25, n=20): return [(a + (b - a) * i / n, (f(a + (b - a) * i / n)[0], f(a + (b - a) * i / n)[1] + h, f(a + (b - a) * i / n)[2])) for i in range(n + 1)]
ep.plano(R1, 26.75, [(R1, (P - 12.6, -59.0, 0)), (26.75, (P - 12.0, -59.0, 0))], (P, -58.7, 0), [(R1, 60), (26.75, 57)])
ep.plano(26.75, 28.0, segue(pe_, .45, 2.6, 26.75, 28.0), mira(pe_, 26.75, 28.0), [(26.75, 60), (28.0, 52)]); ep.plano(28.0, 29.0, segue(pj_, -.45, -2.6, 28.0, 29.0), mira(pj_, 28.0, 29.0), [(28.0, 60), (29.0, 52)])
ep.plano(29.0, 30.12, [(29.0, (P - 5.6, -58.9, .1)), (30.12, (P - 3.9, -58.7, .05))], (P, -58.75, 0), [(29.0, 60), (C1, 60), (C1 + .08, 50), (30.12, 48)])
ep.plano(30.12, 31.74, [(30.12, (P - 4.4, -58.8, -2.3)), (31.74, (P - 4.9, -58.9, -.9))], [(30.12, (P, -58.85, .1)), (31.74, (P, -58.85, .3))], [(30.12, 58), (H2, 58), (H2 + .07, 50), (H2 + .3, 57), (H3, 57), (H3 + .07, 49), (31.74, 58)])
ep.plano(31.74, 32.6, [(31.74, (P - 5.2, -59.35, .4)), (H4 + .1, (P - 5.2, -59.35, .6)), (32.45, (P - 5.6, -59.35, 4.4)), (32.6, (P - 5.6, -59.35, 4.6))], [(31.74, (P, -58.9, .4)), (H4 + .1, (P, -58.9, .8)), (32.45, (P, -59.0, 5.8)), (32.6, (P, -59.0, 6.1))], [(31.74, 58), (H4, 56), (H4 + .08, 68), (32.6, 60)])
ep.plano(32.6, 33.72, [(32.6, (P - 1.5, -59.5, -2.3)), (33.72, (P - 1.35, -59.45, -2.0))], [(32.6, (P, -58.9, 5.5))] + mira(pj_, 32.85, 33.72), [(32.6, 56), (33.2, 62), (33.72, 50)])
ep.plano(33.72, 34.72, [(33.72, (P - 7.8, -57.9, -1.6)), (34.72, (P - 8.2, -57.4, -1.8))], [(33.72, (P, -56.8, .3)), (SM, (P, -58.9, -1.4)), (34.72, (P, -58.8, -2.2))], [(33.72, 62), (SM, 62), (SM + .1, 74), (34.72, 66)])
ep.plano(34.72, 36.3, [(34.72, (P - 8.8, -59.4, .2)), (36.3, (P - 9.3, -58.9, 0))], [(34.72, (P, -58.6, -1)), (35.0, (P, -55.7, -1.2)), (35.32, (P, -54.2, .8)), (35.64, (P, -52.7, -.5)), (35.98, (P, -51.2, .3)), (36.3, (P, -51.4, .3))], [(34.72, 62), (35.98, 58), (36.05, 48), (36.3, 60)])
ep.plano(36.3, 36.95, (P - 10.6, -59.2, 0), [(36.3, (P, -57.2, 0)), (36.68, (P, -58.6, 0))], 84)
ep.plano(36.95, 37.4, [(36.95, (P + .3, -58.8, -1.5)), (37.4, (P + .2, -58.8, -1.8))], (P - .3, -58.6, -4.3), [(36.95, 38), (37.4, 32)]); ep.plano(37.4, 37.84, [(37.4, (P - .3, -58.8, 1.5)), (37.84, (P - .2, -58.8, 1.8))], (P + .3, -58.6, 4.3), [(37.4, 38), (37.84, 32)])
ep.plano(37.84, J1, [(37.84, (P - 8.8, -58.95, 0)), (J1, (P - 9.0, -58.9, 0))], (P, -58.75, 0), [(37.84, 60), (HIT, 60), (HIT + .1, 46), (HIT + .5, 50), (J1, 58)])
ep.plano(J1, E1_, [(J1, (P - .9, -58.8, -5.6)), (E1_, (P - .8, -58.75, -5.4))], (P - .25, -58.6, -3.2), [(J1, 46), (E1_, 40)])
ep.plano(E1_, CO, [(E1_, (P + .9, -58.8, 5.6)), (CO, (P + .8, -58.75, 5.4))], (P + .25, -58.6, 3.2), [(E1_, 46), (CO, 40)])
ep.plano(CO, GA, (P - 9.6, -58.9, 0), (P + 1, -58.6, 0), 72)
ep.plano(GA, NP, [(GA, (-2.6, -58.85, .1)), (NP, (-1.9, -58.75, .2))], (X, -58.5, .5), [(GA, 50), (NP, 42)])
ep.plano(NP, KN, [(NP, (P + 1.5, -58.7, 1.2)), (KN, (P + 1.25, -58.62, 1.7))], (P + .35, -58.45, 3.2), [(NP, 56), (KN, 40)])
ep.plano(KN, (KN + 3.1), [(KN, (P + 1.9, -59.0, -1.2)), ((KN + 3.1), (P + 1.5, -59.05, -1.5))], [(KN, (P - .35, -58.85, -3.2)), ((KN + 3.1), (P - .35, -59.0, -3.2))], [(KN, 62), ((KN + 3.1), 52)])
ep.plano((KN + 3.1), Q, [((KN + 3.1), (-6.6, -59.35, .5)), (Q, (-7.6, -59.2, .5))], [((KN + 3.1), (0, -58.5, .5)), (Q, (-.5, -58.0, .5))], [((KN + 3.1), 40), (BUM - .1, 36), (BUM + .15, 66), (Q, 68)])
ep.plano(Q, 60, [(Q, (-2.5, -59.2, -1.0)), (60, (-2.5, -59.15, -.7))], [(Q, (-2.5, -58.85, 1.7)), (60, (-2.5, -58.8, 1.7))], [(Q, 62), (60.5, 52)])
ep.mao(-.3, 5.4, 'segura'); ep.mao(12.9, 15.4, 'duas'); ep.mao(57.0, 58.8, 'aponta')
for q in ((.32, 1.6, 7), (A + .1, 2.0, 4), (B + .1, 1.0, 4), *[(h, f, 6) for h, f in ((C1, 2.4), (H2, 1.6), (H3, 1.4), (H4, 3.0), (SM, 4.5), (AR[0][0], .8), (AR[1][0], .8), (AR[2][0], .9), (AR[3][0], 2.0))], (HIT, 3.2, 3), (BUM, 4.0, 3), (24.5, 1.6, 5)): ep.tremor(*q)
# ---- quem luta
SK = RAIZ / 'cenas/poderes/juca-skin.png'; dentro = lambda *j: [(a, b) for a, b in j]
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, SK), luz=13); ju.vivo = dentro((0, F0), (F1, 99))
ju.onde = [(0, (X, 0, 1.75)), (A - .01, (X, 0, 1.75)), (A, (X, 0, 2.7)), (B - .01, (X, 0, 2.7)), (B, (X, 0, 2.3)), (C - .01, (X, 0, 2.3)), (C, (X, 0, 1.75)), (F1 - .01, (X, 0, 1.75)), (Q - .01, (X, 0, 1.75)), (Q, (-2.5, 0, 1.75))]
ju.giro = [(0, 180), (KN - .5, 180), (KN - .1, 268), (Q - .01, 268), (Q, 180)]
ju.olha = [(0, (22, 0)), (.45, (22, 0)), (.9, (0, 0)), (A, (4, 0)), (B, (12, 0)), (C, (-4, 0)), (14.3, (0, 0)), (14.7, (26, 0)), (15.2, (-14, 0)), (F1, (6, 0)), (J1, (8, 0)), (43.4, (8, 0)), (44.1, (0, 0)), (44.4, (0, 62)), (KN - .1, (0, 0)), (KN + .6, (-14, -12)), (Q - .01, (-14, 0)), (Q, (6, 0))]
ju.inclina = [(0, 0), (B, 5), (C, 0), (13.5, 11), (15.2, -8), (F1, 0), (J1, 7), (E1_, 0), (Q, -8), (57.4, 10), (59.9, -6)]
ju.gestos = [(0, 3.4, 'aponta'), (3.6, A - .2, 'carga'), (A, C - .1, 'carga'), (C + .2, 14.8, 'solto'), (15.1, F0, 'oferece'), (KN + .3, 52.6, 'oferece'), (BUM, Q - .02, 'cai'), (55.4, 58.0, 'ombros'), (58.3, 60.4, 'acena')]
ju.bravo = [(0, 1), (C - .01, 1), (C, .2), (15.5, 0), (F1, 1), (HIT + .5, .3), (44.2, 0)]; ju.espanto = [(0, 0), (C, .7), (14, .3), (F1, 0), (44.3, 0), (44.4, 1), (KN, .8), (52.2, 1), (Q, .1)]; ju.triste = [(0, 0), (C, 0), (15.2, .8), (F1, 0), (J1, .3), (KN - .1, .1), (KN + .5, 1), (Q - .01, 1), (Q, .3)]
ju.folego = [(0, 1.4), (A, 2.4), (C, .8), (F1, 2.4), (J1, 1.6), (Q, 2)]; ju.feliz = [(41.4, 41.9), (59.3, 60.0)]
eu = ep.ator('eu', bonecos.voce_novo(ep.saida, RAIZ / 'cenas/voce/skin.png'), luz=13, fase=.7); eu.vivo = dentro((A, B), (21.55, F1), (F1, Q)); eu.sem_piscar = [(NP, KN)]
eu.onde = [(0, (X, 0, -1.7)), (21.5, (X, 0, -1.7)), (21.55, (FX + 1.5, 0, -.5)), (22.0, (FX + .62, 0, -.5)), (24.35, (FX + .62, 0, -.5)), (24.5, (FX + .8, .3, -.4)), (25.0, (FX + 3.6, 1.5, .2)), (F1 - .02, (FX + 3.6, 1.5, .2))]
eu.giro = [(0, 0), (21.5, 0), (21.55, 60), (F1 - .02, 60), (F1, 0), (NP - .6, 0), (NP - .1, 172), (BUM, 172)]
eu.olha = [(0, (6, 0)), (21.55, (4, -20)), (23.6, (4, -40)), (24.1, (0, 0)), (F1, (6, 0)), (E1_, (8, 0)), (43.4, (8, 0)), (44.1, (0, 0)), (44.4, (0, -62)), (NP - .1, (0, 0)), (KN, (6, 0))]
eu.inclina = [(0, 0), (21.6, -16), (23.8, -10), (F1, 0), (E1_, -7), (CO, 0)]; eu.gestos = [(A, B, 'carga'), (21.6, 24.2, 'cintura'), (24.35, F1, 'cai'), (NP - .1, KN, 'solto'), (BUM, Q, 'cai')]
eu.bravo = [(0, 1), (21.5, .1), (F1, 1), (HIT + .5, .3), (44.2, 0)]; eu.espanto = [(0, 0), (24.2, 0), (24.4, 1), (F1, 0), (44.3, 0), (44.4, 1), (KN, .9)]; eu.folego = [(0, 2), (21, 1), (F1, 2.4)]
def lutando(L, lado):
    def g(t, k, r):
        if not R1 <= t < Q: return
        cab, gi, d, e = r['cabeca'], r['giro'], r['direito'], r['esquerdo']
        if t < BUM:
            L.veste(relo(t), r); w = suave(t, J1 - .3, J1 + .4)
            if t > J1 - .3: r['cabeca'] = [a + (b - a) * w for a, b in zip(r['cabeca'], cab)]
            if t > CO: u = suave(t, CO, CO + .4); r['giro'] = r['giro'] * (1 - u) + (gi - (360 if L is Le else 0)) * u; r['direito'] = [a + (b - a) * u for a, b in zip(r['direito'], d)]; r['esquerdo'] = [a + (b - a) * u for a, b in zip(r['esquerdo'], e)]
        else: v = t - BUM; p = L.lugar(BUM); q = math.radians(v * 420); r['p'] = [p[0] - 3.2 * v, p[1] + 6.5 * v - 3 * v * v, p[2] + lado * 3 * v]; r['tomba'] = [v * 420, 0, 0, 0, .9 * (1 - math.cos(q)), -.9 * math.sin(q)]
    return g
def do_juca(t, k, r):
    lutando(Lj, -1)(t, k, r)
    if KN + .35 <= t < BUM: u = suave(t, KN + .35, KN + .7); r['p'][1] -= .62 * u; r['pernas'] = [84 * u, 84 * u]
    if t >= Q: r['p'][1] -= .5; r['pernas'] = [-84, -84]
ju.extra = do_juca; eu.extra = lutando(Le, 1)
# o Juca pequeno
kv = dict(bonecos.juca_novo(ep.saida, SK)); kv['tamanho'] = .66; pq = ep.ator('pequeno', kv, luz=12, fase=.3); pq.voz = 'juca'; pq.vivo = dentro((F0, F1)); pq.onde = [(0, (FX - .8, 0, .1)), (24.2, (FX - .8, 0, .1)), (24.45, (FX - .1, 0, .0)), (24.8, (FX - .5, 0, .0))]
pq.giro = [(0, 205), (21.6, 205), (22.2, 215), (24.1, 225), (30, 225)]; pq.olha = [(0, (-16, 26)), (18.6, (-18, 26)), (19.4, (14, 0)), (21.4, (16, 0)), (22.0, (0, -14)), (30, (-10, -10))]; pq.inclina = [(0, 7), (21.4, 9), (22, -5)]
pq.triste = [(0, 1), (23.7, 1), (24.0, 0)]; pq.bravo = [(0, 0), (23.7, 0), (24.0, 1)]; pq.espanto = [(0, 0), (21.7, 0), (21.9, .8), (23.4, .1)]; pq.gestos = [(F0, 18.9, 'dedinhos'), (24.0, 24.45, 'carga'), (24.45, 25.6, 'aponta')]
def calado(t, k, r):
    if t < 21.5: r['pecas']['boca'] = E(.35, sx=.7)
pq.extra = calado
for q in (('veia', .5, 2.4), ('excl', 13.0, 14.6), ('excl', 49.4, 50.4)): ep.simbolo('juca', *q)
ep.simbolo('pequeno', 'veia', 24.0, 25.6, alt=1.98)
# ---- aura
pj = lambda t: ep_p(ju, t); fj = lambda t: ch(t, (0, 0), (2.0, 0), (3.2, .5), (A, .8), (A + .3, 1.4), (B, 1.1), (C - .02, 1.1), (C, 0), (F1 - .01, 0), (F1, .4), (26.6, 1.3), (30, .8), (H4, .9), (33.1, 1.5), (35, 1.0), (36.8, .7), (37.6, 1.9), (HIT, 1.9), (HIT + .5, 0))
def ep_p(a, t):
    p = vetor(t, a.onde); q = (pj_ if a is ju else pe_)(t) if R1 <= t < BUM else p; return tuple(q) if R1 <= t < BUM else (q[0], -60 + q[1], q[2])
fe = lambda t: ch(t, (0, 0), (A - .01, 0), (A, .8), (A + .3, 1.4), (B - .01, 1.1), (B, 0), (F1 - .01, 0), (F1, .4), (26.6, 1.3), (30, .8), (H4, .9), (33.1, 1.5), (35, 1.0), (36.8, .7), (37.6, 1.9), (HIT, 1.9), (HIT + .5, 0))
aura(ep, 'laranja', '#ff7a14', '#8a2c04', pj, fj, (A + .15, B + .1)); aura(ep, 'azul', '#1f7dff', '#0a2f8c', lambda t: ep_p(eu, t), fe, (A + .15,))
MESA = (X, -58.94, .5); TOPO = lambda t: MESA if t < Q else (-2.5, -58.72, 1.72)
aura(ep, 'dourada', '#ffb81e', '#8a5404', lambda t: (TOPO(t)[0], TOPO(t)[1] - .1, TOPO(t)[2]), lambda t: ch(t, (GA - .8, 0), (GA - .7, 1.2), (BUM - .6, 1.2), (BUM, 2.0), (BUM + .5, 1.5), (Q, 1.0)) if t > GA - .8 else 0, (BUM, BUM + .25), .62)
pedrinhas(ep, 'pedras', 'minecraft:cobblestone', lambda t: (X, -60, .5), [(A + .1, C)], 26, (1.6, 5.5), .55); pedrinhas(ep, 'terra', 'minecraft:grass_block', lambda t: (X, -60, .5), [(A + .3, C)], 14, (2.2, 6), .6, 8)
ep.objeto('biscoito', bonecos.item_solto(ep.saida, 'biscoito', 'minecraft:cookie'), lambda t, k: parado((X, -58.94, .5), 0, dict(g0=[90, 0, 0, 0, 23.6 - (4 * abs(S(t * 9)) * math.exp(-(t - .3) * 4) if t > .3 else 0), 0, .62, .62, .62]), 0) if t < F0 or R1 <= t < GA - .75 else None)
def galinha(t, k):
    if t < GA - .85: return None
    p = TOPO(t); bica = GA - .8 < t < BUM - .8 and (t * 1.3) % 1 < .55; b = abs(S(t * 13)) if bica else 0; m = ch(t, (BUM - .8, 0), (BUM - .5, 1), (BUM + .9, 1), (Q, 0)) if t < Q else 0; asa = 1.2 * m + (.35 * abs(S(t * 9)) if t > Q else 0)
    pe = dict(tronco=E(1, rx=16 * b - 12 * m), pescoco=E(1, rx=34 * b - 22 * m), cara=E(1), pD=E(1), pE=E(1), asaD=E(1, rz=70 * asa), asaE=E(1, rz=-70 * asa), oculos=E(.005, sx=.005)); return parado((p[0], p[1] + .02, p[2]), 90 if t < Q else 180, pe)
GV = bonecos.galinha(ep.saida); GV['luz'] = 15; ep.objeto('galinha', GV, galinha)
# sala do flashback: o pote vazio
PV = bonecos.placa(ep.saida, 'rotulo', dict(a=[('BISCOITO', '#ffe9b0', 210)]), larg=11, alt=4); PV['luz'] = 12; ep.objeto('rotulo', PV, lambda t, k: parado((FX, -58.72, .47), 180, {f'a{i}': E(1) for i in range(5)}) if F0 <= t < F1 else None)
# ---- efeitos
for i in range(170): t = A + i * .3; ep.ev(t, f'particula cherry_leaves {ep.r.uniform(-6, 2):.2f} {ep.r.uniform(-57, -55):.2f} {ep.r.uniform(-4, 5):.2f} .1 0 .1') if t < Q else None
for t in (A + .15, B + .1): ep.fumaca(t, X, -59.8, 3, 18, 'poof', 1.4)
ep.ev(B + .12, *[f'bloco {x} -61 {z} {b}' for x, z, b in ((-1, 3, 'cobblestone'), (1, 3, 'coarse_dirt'), (2, 2, 'cobblestone'), (-2, 2, 'coarse_dirt'), (0, 4, 'cobblestone'), (-2, 4, 'cobblestone'), (2, 4, 'coarse_dirt'))])
ep.fumaca(24.4, FX + .6, -59, 0, 10, 'poof', .4); ep.ev(26.0, 'item eu mainhand minecraft:diamond_sword', 'item juca mainhand minecraft:netherite_sword'); ep.ev(KN - .1, 'item eu mainhand minecraft:air', 'item juca mainhand minecraft:air')
for t, y, z, n in ((C1, -58.7, 0, 22), (H2, -58.3, -.2, 14), (H3, -58.8, .3, 12), (H4, -58.7, .5, 26), *[(a, -59 + b + .2, c, 14) for a, b, c in AR], (HIT, -58.7, 0, 30)): faisca(ep, t, P, y, z, n)
for i in range(9): faisca(ep, 29.52 + i * .065, P, -58.45 + ep.r.uniform(-.1, .1), 0, 2, .35)
ep.fumaca(C1 + .02, P, -59.8, 0, 14, 'poof', 1.1); ep.fumaca(H4 + .02, P, -59, .8, 14, 'cloud', .5); ep.fumaca(32.86, P, -59.8, 6.5, 18, 'poof', .8); ep.fumaca(SM, P, -59.6, .3, 26, 'poof', 1.8); ep.fumaca(SM + .03, P, -59.6, .3, 14, 'cloud', 1.4); ep.ev(SM, f'particula explosion_emitter {P} -59.6 .3 0 0 0'); ep.ev(AR[3][0], f'particula gust_emitter_large {P} -51.6 .4 0 0 0'); ep.ev(HIT, f'particula gust_emitter_large {P} -58.8 0 0 0 0')
for i in range(12): ep.fumaca(32.0 + i * .035, P, -59.85, 2.0 + 4.3 * (1 - (1 - i / 12) ** 3), 4, 'poof', .25)
for z in range(2, 7): ep.ev(32.02 + (z - 2) * .05, f'bloco -4 -61 {z} ' + ('coarse_dirt', 'cobblestone')[z % 2])
cratera(ep, SM, P, .3, 2.3, lambda x, z: x < -1)
rastros(ep, 'corte_e', '#2f8dff', '#0a2f8c', Le, [(C1 - .14, .16, 'v'), (30.34, .15, 'h'), (H4 - .15, .16, 'h'), (AR[1][0] - .1, .12, 'h'), (AR[3][0] - .1, .12, 'h'), (HIT - .06, .16, 'h')], relo); rastros(ep, 'corte_j', '#ff7a14', '#8a2c04', Lj, [(C1 - .14, .16, 'h'), (H2 - .13, .15, 'v'), (SM - .14, .16, 'v'), (AR[0][0] - .1, .12, 'v'), (AR[2][0] - .1, .12, 'v'), (HIT - .06, .16, 'h')], relo)
cauda(ep, 'cauda_e', '#2f8dff', '#0a2f8c', lambda t: Le.lugar(t), [(34.74, 36.1), (37.88, HIT + .3)]); cauda(ep, 'cauda_j', '#ff7a14', '#8a2c04', lambda t: Lj.lugar(t), [(33.72, SM), (34.74, 36.1), (37.88, HIT + .3)])
estilhacos(ep, 'cacos', 'minecraft:cobblestone', [(C1, (P, -59.9, 0), .6), (H4, (P, -59.9, .9), .7), (SM, (P, -59.8, .3), 1.5), (HIT, (P, -59.9, 0), 1.0)], 22, .55); estilhacos(ep, 'torrao', 'minecraft:grass_block', [(SM, (P, -59.8, .3), 1.3), (HIT, (P, -59.9, 0), .9)], 14, .7, 9); ep.fumaca(BUM, X, -58.7, .5, 34, 'cloud', 1.4); ep.ev(BUM, 'particula explosion_emitter .5 -58.8 .5 0 0 0')
for i in range(40): t = GA - .6 + i * .18; ep.ev(t, f'particula item{{item:"minecraft:cookie"}} .3 -58.8 .5 -.05 .1 {ep.r.uniform(-.08, .08):.2f}') if False else ep.ev(t, f'particula wax_on {X + ep.r.uniform(-.5, .5):.2f} {-58.6 + ep.r.uniform(-.3, .5):.2f} {.5 + ep.r.uniform(-.5, .5):.2f} 0 .1 0') if t < BUM else None
for i in range(60): t = F0 + i * .15; ep.ev(t, *[f'particula falling_water {FX + ep.r.uniform(-1.4, 1.4):.2f} -57.2 {ep.r.uniform(3.6, 5):.2f} 0 0 0' for _ in range(3)]) if t < F1 else None
ep.camadas = dict(clarao=[[A - .04, .04, .35, .7], [F0 - .06, .08, .5, .9], [F1 - .04, .05, .3, .8], [C1, .03, .2, .5], [H4, .03, .2, .5], [SM - .01, .03, .35, .9], [AR[3][0], .03, .25, .6], [HIT + .05, .03, .6, 1.0], [BUM - .02, .04, .5, 1.0]], brilho=.45, linhas=[[.32, .8], [A + .1, A + .9], [B, B + .8], [26.8, 29.0], [H4 + .05, 32.4], [33.75, SM], [37.86, HIT], [44.4, GA], [NP, NP + .5], [KN + .1, KN + .6], [BUM, BUM + .7]],
    trechos=[[F0, F1, 'colorchannelmixer=.42:.70:.17:0:.36:.62:.15:0:.27:.50:.13,vignette=PI/3.4,noise=alls=16:allf=t,eq=gamma=1.35'], *[[h - .001, h + .034, 'negate,hue=s=0,eq=contrast=2.4'] for h in (C1, H4, SM, HIT)], *[[h + .035, h + .067, 'hue=s=0,eq=contrast=2.6'] for h in (C1, H4, SM, HIT)]])
# ---- cenário
m = Mundo(12, DIA); F, B_ = m.F, m.B; m.volta(0, 0); F(-24, -60, -24, 24, -44, 24, 'air'); F(-24, -61, -24, 24, -61, 24, 'grass_block')
m.morro(46, 0, 22, 24, .5, .8); m.morro(0, 38, 16, 13); m.morro(-14, 42, 14, 10); m.morro(16, 40, 14, 15)
for x in (-1, 0, 1): B_(x, -60, 0, 'spruce_slab[type=top]' if x == 0 else 'spruce_fence'); B_(x, -59, 0, 'red_carpet' if x else 'white_carpet')
# portal vermelho atrás
for z in (-3, 4): F(13, -60, z, 13, -54, z, 'stripped_mangrove_log'); B_(13, -61, z, 'polished_andesite')
F(13, -55, -4, 13, -55, 5, 'stripped_mangrove_log[axis=z]'); F(13, -53, -5, 13, -53, 6, 'mangrove_planks'); F(13, -52, -6, 13, -52, 7, 'deepslate_tile_slab'); [B_(13, -56, z, 'lantern[hanging=true]') for z in (-1, 2)]
F(3, -61, 0, 20, -61, 1, 'stone_bricks'); [m.lampiao(x, z, 1) for x in (6, 10) for z in (-2, 3)]
m.casa(-4, 13, 8, 6, 3, 'white_terracotta', 'dark_oak_planks'); F(0, -61, 6, 1, -61, 12, 'dirt_path'); m.lampiao(-2, 9); m.lampiao(3, 9); B_(-4, -60, 11, 'hay_block'); B_(5, -60, 11, 'barrel[facing=up]')
livre = lambda x, z: (-20 < x < 12 and -17 < z < 21) or (0 < x < 26 and -5 < z < 7) or 50 < x < 72 and -9 < z < 12
m.floresta(livre, 300, 13, 62, 0, 0, ('cherry', 'oak', 'cherry', 'birch', 'spruce')); m.flores(lambda x, z: -19 < x < 1 and abs(z) < 8 or abs(x) < 3 and -3 < z < 5 or -3 < x < 0 or x in (0, 1) and 5 < z < 13 or 2 < x < 21 and z in (0, 1), 700, 20, 0, 0)
for x, z, a in ((9, -8, 'cherry'), (9, 9, 'cherry'), (-9, 12, 'cherry'), (9, 15, 'oak'), (17, -9, 'cherry'), (17, 10, 'cherry')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-2, -60, -14, 3, -55, 8, 'air') if False else None
f = int(FX - .5); F(f - 6, -61, -7, f + 7, -50, 9, 'air'); F(f - 6, -61, -7, f + 7, -61, 9, 'grass_block'); F(f - 3, -61, -5, f + 4, -61, 3, 'dark_oak_planks'); F(f - 3, -60, -5, f + 4, -56, 3, 'spruce_planks hollow'); F(f - 3, -60, -5, f + 4, -60, 3, 'spruce_planks'); F(f - 2, -60, -4, f + 3, -57, 2, 'air')
F(f + 1, -59, 3, f + 2, -58, 3, 'glass'); F(f, -60, 0, f, -60, 0, 'dark_oak_fence') if False else None; B_(f, -60, 1, 'barrel[facing=up]'); B_(f, -59, 1, 'glass'); B_(f, -58, 1, 'spruce_trapdoor[half=bottom]'); B_(f - 1, -60, 2, 'spruce_stairs[facing=south]'); B_(f + 2, -60, 2, 'bookshelf'); B_(f + 2, -60, 1, 'bookshelf'); B_(f - 1, -58, 2, 'light[level=13]'); B_(f - 2, -60, 2, 'barrel[facing=up]'); B_(f - 2, -59, 2, 'cobweb'); B_(f + 3, -57, 2, 'cobweb'); [B_(f + a, -57, b, 'light[level=15]') for a, b in ((0, -1), (-1, -3), (1, 0))]; F(f - 1, -60, -2, f + 1, -60, -1, 'brown_carpet')
ep.cenario = m.fim()
# ---- som
ambiente(som); som.do_jogo('item/shield/block1', .32, .16); som.batida(.34, .7, 50, 1.2); vupt(som, .02, .05)
def tensao(a, b, v=.05, r=98):
    for i, t in enumerate(np.arange(a, b, .22)): som.corda(t, .2, [r * (1, 1, 1.19, 1, 1, 1.33, 1.19, 1)[i % 8]], v, .1, 1500); i % 2 == 0 and som.tambor(t, .34 if i % 8 == 0 else .16, 58)
som.corda(.5, 5.4, [nota(q) for q in (-12, -5, 0)], .05, .5, 900); [som.do_jogo('entity/wind_charge/wind_burst' + str(1 + i % 3), t, .05) for i, t in enumerate((1.2, 3.3, 4.8))]
som.do_jogo('block/beacon/activate', A, .10); som.batida(A + .1, 1.0, 40, 1.8); tensao(A + .2, C - .15); som.do_jogo('random/explode2', B + .08, .08)
arranha(som, C - .05); som.do_jogo('mob/chicken/say1', 15.45, .03)
for i, q in enumerate((0, 3, 7, 12, 10, 7, 3, 5, 8, 12, 8, 5, 3, 7, 10, 7, 2, 5, 7, 11)): som.sino(F0 + .3 + i * .42, (nota(q + 12), nota(q + 24)), .035, 3, 1.1) if F0 + .3 + i * .42 < 21.5 else None
for i in range(5): som.do_jogo(f'ambient/weather/rain{1 + i}', F0 + i * 1.9, .022)
arranha(som, 21.62); som.do_jogo('random/door_open', 21.6, .1); som.do_jogo('dig/wood1', 24.4, .2); vupt(som, 24.4, .07, 400, 3500, .5); som.do_jogo('random/glass1', 24.95, .10); som.do_jogo('mob/cat/hiss1', 25.0, .01)
tensao(F1, 29.2, .05, 110); tensao(30.1, 33.0, .06, 131); tensao(34.7, 36.9, .06, 147); [som.do_jogo(f'step/grass{1 + i % 6}', 26.8 + i * .18, .09) for i in range(13)]; som.do_jogo('item/armor/equip_diamond1', 26.02, .12); som.do_jogo('item/armor/equip_netherite1', 26.12, .12)
def tinido(t, v=1.): som.do_jogo('item/trident/ground_impact' + str(1 + int(t * 9) % 4), t, .12 * v); som.do_jogo('random/anvil_land', t, .05 * v); som.sino(t, (2637, 3951, 5274), .05 * v, 6, .9); som.batida(t, .5 * v, 62, .6)
for t, v in ((C1, 1.4), (H2, .9), (H3, .8), (H4, 1.5), (AR[0][0], .8), (AR[1][0], .8), (AR[2][0], .9), (AR[3][0], 1.5), (HIT, 1.8)): tinido(t, v)
for i, t in enumerate((C1 - .16, 30.33, H2 - .16, H3 - .12, H4 - .18, 33.76, AR[0][0] - .12, AR[1][0] - .12, AR[2][0] - .12, AR[3][0] - .12, HIT - .12)): som.do_jogo(f'entity/player/attack/sweep{1 + i % 7}', t, .12); vupt(som, t, .035)
for i in range(9): som.do_jogo('random/anvil_use', 29.52 + i * .065, .012)
som.do_jogo('entity/player/attack/knockback1', H4 + .03, .2); som.do_jogo('dig/gravel2', 32.1, .14); som.do_jogo('dig/gravel3', 32.3, .10); som.do_jogo('entity/wind_charge/wind_burst2', 32.86, .16); vupt(som, 33.7, .08, 300, 4000, .32); som.do_jogo('item/mace/smash_ground_heavy', SM, .30); som.do_jogo('random/explode3', SM, .16); som.batida(SM, 1.6, 34, 2.2)
som.do_jogo('entity/wind_charge/wind_burst3', 34.72, .13); som.do_jogo('damage/fallsmall', 36.68, .12); som.do_jogo('block/beacon/power1', 36.95, .08); som.corda(36.95, .9, [nota(q) for q in (-12, -5, 1)], .06, .2, 2200); vupt(som, 37.86, .09, 300, 5000, .26); som.do_jogo('item/mace/smash_ground2', HIT, .22); som.batida(HIT, 1.4, 36, 2.2); som.sino(HIT + .02, (2637, 3951, 5274), .09, 2, 2.6)
som.do_jogo('entity/wind_charge/wind_burst1', J1 - .1, .03); som.corda(J1, 4.4, [nota(q) for q in (-12, -5, 3)], .035, .8, 800)
som.do_jogo('mob/chicken/say3', GA - .75, .16); som.do_jogo('mob/chicken/say1', GA + .3, .10); [som.do_jogo(f'random/eat{1 + i % 3}', GA + i * .35, .07) for i in range(4)]
som.corda(GA, 1.1, [nota(q) for q in (0, 4, 7, 12, 16)], .07, .3, 3000); som.sino(GA + .02, (1047, 1568, 2093), .07, 2, 2); som.corda(NP, 3.3, [nota(q) for q in (-9, -3, 0)], .04, .4, 1000); doce(som, KN, 52.4, .035)
som.do_jogo('mob/chicken/say2', BUM - .55, .2); som.do_jogo('mob/chicken/say3', BUM - .05, .26); som.do_jogo('random/explode1', BUM, .24); som.batida(BUM, 1.3, 40, 1.8); som.do_jogo('mob/chicken/plop', Q + .1, .14); alegre(som, Q + .1, 60.2, .045); som.do_jogo('mob/chicken/say1', 59.9, .1)
ep.legendas(); ep.grava('XLIGHT_R=1.05\nXLIGHT_G=1.05\nXLIGHT_B=1.10\n', eco=.25)
