"""11. Como é ser amigo do Juca (aventura solta, câmera de fora e em primeira pessoa)"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('amigo', sys.argv[1], 78.6, 37); som = ep.som      # o título é falado na abertura de 3 segundos, montada à parte (abertura.py)
for f in (('juca', 3.1, 'j', 0, 2.5), ('eu', 6.0, 'e', 3.3, 5.95), ('juca', 9.0, 'j', 3.74, 5.52), ('juca', 12.9, 'j', 6.5, 8.06), ('eu', 15.4, 'e', 7.0, 8.2), ('juca', 17.0, 'j', 9.06, 10.34), ('eu', 19.5, 'e', 9.13, 11.6), ('juca', 22.4, 'j', 11.2, 11.92),
          ('juca', 27.0, 'j', 12.76, 14.2), ('juca', 30.0, 'j', 14.85, 16.74), ('juca', 35.9, 'j', 18.3, 20.14), ('eu', 39.7, 'e', 12.52, 14.2), ('juca', 41.9, 'j', 20.8, 22.12), ('mel', 44.6, 'm', 0, 2.15), ('juca', 48.1, 'j', 22.68, 25.95), ('eu', 53.6, 'e', 15.13, 17.65), ('juca', 57.2, 'j', 26.2, 27.74),
          ('eu', 62.6, 'e', 18.57, 19.4), ('eu', 63.9, 'e', 19.65, 22.1), ('juca', 70.7, 'j', 28.33, 29.12), ('juca', 72.6, 'j', 29.45, 33.3)): ep.fala(*f)
X, ZB, C, T, PL = .5, -40, -45.5, 48.5, 28.5; OL = -58.38               # centro · quarto · trilha do creeper · casa na árvore · o que sobrou da casa
P1, S2, P2, S3, P3, BUM, S4, P4, S5, REV, FORA, DUO, OBS, TER, ROS, FIM = 2.75, 12.2, 14.6, 24.6, 28.3, 33.1, 38.4, 41.6, 47.4, 50.75, 54.0, 56.3, 60.9, 67.4, 70.2, 72.3
ep.hora = [(0, 1200), (S2 - .01, 1300), (S2, 4200), (S5 - .01, 5200), (S5, 11950), (99, 12250)]
b = lambda x, y, z: (X + x, y, ZB + z)
# ---- câmera
def pl(a, z, cam, alvo, fov, mao=1.): ep.plano(a, z, cam, alvo, fov, mao)
pl(0, P1, [(0, b(1.0, -57.15, -3.8)), (P1, b(.75, -57.25, -3.5))], [(0, b(-.35, -59.3, .4)), (P1, b(-.4, -59.2, .9))], [(0, 72), (P1, 66)], .6)
pl(P1, S2, [(P1, b(0, -58.86, -1.9)), (5.6, b(0, -58.84, -1.9)), (6.0, b(0, -58.55, -1.8)), (S2, b(0, -58.55, -1.7))], [(P1, b(-.7, -58.7, 2)), (S2, b(-.75, -58.65, 2.4))], [(P1, 62), (5.6, 54), (6.1, 60), (8.0, 52), (9.0, 46), (10.4, 52), (S2, 58)])
pl(S2, P2, [(S2, (X + .1, -58.75, -2.4)), (P2, (X + .05, -58.72, -2.0))], (X, -58.8, 1.2), [(S2, 64), (P2, 59)], .7)
pl(P2, S3, [(P2, (X - .5, -58.42, .2)), (S3, (X - .5, -58.42, .2))], [(P2, (X - .15, -59.0, .75)), (16.5, (X - .15, -59.0, .75)), (16.95, (X + .5, -58.5, .95)), (18.4, (X + .5, -58.5, .95)), (18.9, (X + 2.6, -58.85, 5.2)), (21.4, (X - .1, -58.85, 5.2)), (21.9, (X + .3, -58.55, 1.2)), (S3, (X + .3, -58.55, 1.2))], [(P2, 58), (16.4, 46), (17.0, 62), (18.4, 56), (19.0, 44), (21.3, 40), (22.0, 64), (S3, 58)])
pl(S3, P3, [(S3, (C + .35, -58.9, -2.7)), (26.3, (C + .3, -58.9, -2.2)), (26.75, (C + .55, -59.5, -1.7)), (P3, (C + .5, -59.45, -1.35))], [(S3, (C, -58.8, 3)), (26.3, (C, -58.75, 2)), (26.8, (C - .1, -58.55, .6)), (P3, (C - .1, -58.5, .5))], [(S3, 56), (26.2, 58), (26.8, 66), (P3, 58)], .7)
pl(P3, BUM, [(P3, (C, OL, 2.0)), (BUM, (C, OL, 1.9))], [(P3, (C, -58.5, 0)), (30.6, (C, -58.5, 0)), (31.2, (C, -58.9, -1.2)), (BUM, (C, -58.75, -1))], [(P3, 58), (29.9, 48), (31.2, 60), (32.4, 44), (BUM, 30)])
pl(BUM, S4, [(BUM, (C, -58.9, -1.9)), (S4, (C + .05, -58.85, -1.6))], (C, -58.95, 1.5), [(BUM, 62), (35.6, 54), (S4, 46)], .6)
pl(S4, P4, [(S4, (X + .15, -58.7, -2.0)), (P4, (X, -58.65, -1.6))], (X, -58.75, 1.2), [(S4, 65), (P4, 64)], .6)
pl(P4, S5, [(P4, (X - .5, OL, -.3)), (S5, (X - .5, OL, -.4))], [(P4, (X + .45, -58.45, 1.0)), (43.4, (X + .45, -58.45, 1.0)), (43.85, (X - 1.4, -58.65, 4.3)), (S5, (X - 1.4, -58.6, 4.3))], [(P4, 60), (43.2, 46), (43.9, 72), (46.0, 64), (S5, 62)])
pl(S5, 50.3, [(S5, (T + .7, -58.6, -4.4)), (50.3, (T + .5, -58.7, -1.9))], [(S5, (T, -58.7, -8)), (50.3, (T, -58.65, -5))], [(S5, 56), (50.3, 58)], .7)
pl(50.3, FORA, [(50.3, (T, OL, -4.6)), (FORA, (T, OL, -4.2))], [(50.3, (T, -56.6, 9)), (FORA, (T, -55.2, 9))], [(50.3, 62), (FORA, 72)])
pl(FORA, DUO, [(FORA, (T + .5, -58.9, -8.6)), (DUO, (T + .2, -57.6, -9.4))], [(FORA, (T, -56.6, 5)), (DUO, (T, -55.9, 5))], [(FORA, 64), (DUO, 64)], .6)
pl(DUO, OBS, [(DUO, (T + .1, -58.8, -1.3)), (OBS, (T + .1, -58.72, -1.5))], (T, -58.72, -5), [(DUO, 56), (OBS, 52)], .6)
pl(OBS, TER, [(OBS, (T, OL, -4.0)), (TER, (T, OL, -4.0))], [(OBS, (T - 1, -54.1, 7)), (61.9, (T - 1, -54.1, 7)), (62.4, (T + 1.6, -53.6, 7)), (63.6, (T + 1.6, -53.6, 7)), (64.1, (T, -52.6, 7)), (66.0, (T, -52.6, 7)), (66.7, (PL + 4, -58.6, 3)), (TER, (PL, -59.2, 3.5))], [(OBS, 60), (61.3, 22), (62.3, 20), (63.5, 20), (64.0, 50), (65.8, 44), (66.7, 40), (TER, 30)])
pl(TER, ROS, [(TER, (PL + 6.2, -56.6, -3.4)), (ROS, (PL + 3.2, -58.2, -.6))], [(TER, (PL, -59.6, 3)), (ROS, (PL, -59.4, 2.9))], [(TER, 58), (ROS, 40)], .6)
pl(ROS, FIM, [(ROS, (T, OL, -4.4)), (FIM, (T, OL, -4.4))], (T + .05, -58.5, -2.7), [(ROS, 50), (FIM, 36)])
pl(FIM, 99, [(FIM, (T + .1, -58.9, -5.4)), (99, (T + .1, -58.88, -5.2))], [(FIM, (T, -58.0, -2)), (99, (T, -57.9, -2))], [(FIM, 66), (99, 62)], .7)
ep.MAOS = dict(ep.MAOS, palma=lambda t: ([-68 + 2 * S(t * 3), -22, 0], [40, 0, 0]))
ep.mao(6.2, 8.3, 'aponta'); ep.mao(P2 - .3, 16.6, 'palma'); ep.mao(19.4, 21.4, 'aponta'); ep.mao(31.6, BUM, 'duas'); ep.mao(63.9, 66.0, 'aponta')
for q in ((10.95, .8, 6), (31.3, .7, 3), (BUM, 3.2, 3.5), (77.35, 1.4, 6)): ep.tremor(*q)
GESTOS.update(segredo=lambda t: ([-10, 0, 8], [-106 + 2 * S(t * 4), 20, 0]), toca_d=lambda t: ([-84, 0, 0], [-6, 0, -8]), toca_e=lambda t: ([-6, 0, 8], [-84, 0, 0]), guia=lambda t: ([-12, 0, 8], [-40, 0, -58]), leva=lambda t: ([-62, 30, 0], [-62, -30, 0]), puxa=lambda t: ([-84 + 9 * S(t * 13), 8, 0], [-84 + 9 * S(t * 13), -8, 0]), parte=lambda t: ([-66, -34 + 40 * suave(t, .5, .8), 0], [-66, 34 - 40 * suave(t, .5, .8), 0]), come=lambda t: ([-112 - 12 * abs(S(t * 9)), -28, 0], [-20, 0, -6]), heroi=lambda t: ([-88, 62, 0], [-88, -62, 0]), jura=lambda t: ([-66, -44, 0], [-150, 0, 8]), cochicha=lambda t: ([-128 + 2 * S(t * 4), -14, 0], [-16, 0, -8]), cobre=lambda t: ([-99, -25, 0], [-99, 25, 0]), ombro=lambda t: ([-20, 0, 6], [-20, 0, -6]), abraco=lambda t: ([-20, 0, 8], [-46, 0, -72]), assobia=lambda t: ([22, 0, -10], [22, 0, 10]))
SE = lambda z=.72: (X, -.16, z)
# ---- o Juca
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, RAIZ / 'cenas/poderes/juca-skin.png'), fase=.6); ju.visual['luz'] = 13
ju.vivo = [(0, 11.35), (S2, BUM), (S4, 50.3), (FORA, OBS), (ROS, 99)]
J2 = (X + .5, -.13, 1.15); JE = (T - .42, 0, -4.9)
ju.onde = [(0, b(-.9, 0, 2.62)), (1.55, b(-.9, 0, 2.62)), (1.85, b(-.75, 0, 1.85)), (P1 - .02, b(-.75, 0, 1.85)), (P1, b(-.85, 0, 1.75)), (10.3, b(-.85, 0, 1.75)), (10.9, b(-1.0, 0, 3.2)), (11.3, b(-1.0, 0, 4.9)), (S2 - .01, b(-1, 0, 5)), (S2, J2), (S3 - .01, J2), (S3, (C - .42, 0, 2.6)), (26.2, (C - .42, 0, .9)), (26.75, (C - .42, 0, .9)), (27.05, (C, .32, .55)), (27.3, (C, 0, .45)), (P3, (C, 0, .45)), (30.9, (C, 0, .45)), (31.35, (C + .75, 0, 1.0)), (31.7, (C + 1.2, 0, 2.3)), (BUM, (C + 1.2, 0, 2.6)), (S4 - .01, (C, 0, 2.6)), (S4, J2), (S5 - .01, J2),
           (S5, (T - .46, 0, -7.1)), (50.2, (T - .46, 0, -4.7)), (FORA - .01, (T - .46, 0, -4.7)), (FORA, JE), (DUO - .01, JE), (DUO, (T - .52, 0, -4.9)), (58.8, (T - .52, 0, -4.9)), (59.15, (T - .44, 0, -4.9)), (59.6, (T - .44, 0, -4.9)), (60.0, (T - .52, 0, -4.9)), (OBS, (T - .52, 0, -4.9)), (ROS - .01, (T, 0, -2.7)), (ROS, (T, 0, -2.7)), (FIM - .01, (T, 0, -2.7)), (FIM, (T - .42, 0, -2.6)), (99, (T - .42, 0, -2.6))]
ju.onde = [(t, (v[0], v[1], v[2])) for t, v in ju.onde]
ju.giro = [(0, 0), (1.9, 0), (2.4, 60), (P1 - .02, 60), (P1, 150), (3.4, 178), (10.3, 178), (10.75, 180), (S2 - .01, 180), (S2, 180), (P2 - .01, 180), (P2, 150), (S3 - .01, 150), (S3, 180), (P3 - .01, 180), (P3, 180), (29.62, 180), (29.85, 0), (31.0, 0), (31.3, 90), (BUM - .01, 90), (S4 - .01, 180), (S4, 180), (P4 - .01, 176), (P4, 152), (S5 - .01, 152), (S5, 0), (FORA - .01, 0), (FORA, 0), (DUO - .01, 0), (DUO, 0), (58.8, 0), (59.15, -76), (59.6, -76), (60.0, 0), (OBS - .01, 0), (OBS, 180), (99, 180)]
ju.olha = [(0, (4, 0)), (P1, (0, 40)), (3.1, (-2, 0)), (6.0, (2, 0)), (6.6, (10, 26)), (7.4, (10, 26)), (8.4, (0, 0)), (10.2, (0, 0)), (S2, (20, 10)), (14.0, (0, -26)), (P2, (0, 0)), (17.0, (0, 0)), (21.8, (0, 0)), (22.0, (0, -30)), (22.6, (0, 0)), (23.2, (0, 34)), (23.9, (0, -30)), (S3, (0, 24)), (25.8, (0, 0)), (26.3, (12, 0)), (27.0, (-8, 0)), (P3, (4, 0)), (28.9, (4, 0)), (29.75, (6, 0)), (30.9, (6, 0)), (31.2, (0, 0)), (S4, (0, 28)), (P4, (0, 0)), (43.0, (0, 0)), (S5, (4, -34)), (49.2, (4, -34)), (49.7, (-4, 0)), (FORA, (-26, 0)), (DUO - .01, (-26, 0)), (DUO, (-10, 0)), (57.0, (-2, -34)), (58.8, (-2, -34)), (59.15, (0, 18)), (59.6, (0, 18)), (60.0, (-4, 0)), (ROS, (6, 0)), (70.5, (6, 24)), (71.4, (0, -16)), (FIM, (0, 0))]
ju.inclina = [(0, 8), (P1, 0), (4.2, 9), (6.1, -6), (9.0, 8), (S2, 0), (14, 9), (17, -8), (22.1, 14), (23.2, -14), (23.9, 12), (S3, 0), (27, -6), (P3, 0), (S4, -9), (P4, 8), (43, -4), (S5, 8), (FORA, 0), (DUO, 0), (57.4, 4), (59.0, 0), (60.2, -5), (ROS, 6), (71.6, -8), (FIM, 0), (74, 9), (76, -8), (78, 6)]
ju.gestos = [(0, 1.6, 'puxa'), (1.7, 11.3, 'leva'), (S2, 14.5, 'parte'), (14.6, 19.0, 'come'), (22.0, 24.4, 'ombros'), (S3, 26.2, 'solto'), (26.5, 28.2, 'heroi'), (P3, 29.6, 'heroi'), (29.9, 31.2, 'heroi'), (S4, P4 - .1, 'solto'), (P4, 43.4, 'jura'), (S5, 49.9, 'guia'), (49.95, 50.3, 'comemora'), (FORA, DUO - .1, 'cintura'), (DUO, 57.0, 'cintura'), (58.95, 59.6, 'toca_d'), (59.9, OBS, 'costas'), (ROS, FIM - .1, 'assobia'), (FIM, 74.3, 'comemora'), (74.5, 76.0, 'aponta'), (76.1, 77.3, 'acena'), (77.5, 78.6, 'rosto')]
ju.espanto = [(0, .3), (P1, 1), (4.0, .4), (6.1, .5), (8.4, 0), (22, .8), (24, .4), (S3, 0), (26.2, 1), (26.9, 0), (29.0, .2), (29.6, 1), (31, 1), (S4, .2), (43, .2), (S5, 0), (70.3, .5), (72, .2), (77.3, 0), (77.45, 1)]; ju.bravo = [(0, 0), (26.7, 0), (27, 1), (29.0, .8), (29.6, 0)]; ju.triste = [(0, 0), (29.6, .9), (S4 - .01, .9), (S4, 0), (ROS - .01, 0), (ROS, .6), (FIM, 0)]; ju.cor = [(0, 0), (ROS - .01, 0), (ROS, .5), (FIM, .2)]
ju.feliz = [(4.6, 5.5), (17.6, 18.6), (42.6, 43.4), (58.0, 58.6), (59.3, 60.6), (73.0, 74.2), (76.2, 77.2)]; ju.pulos = [(27.35, 27.9, .05, 1), (FIM, 74.2, .10, 4)]; ju.folego = [(0, 1.4), (P1, 1), (26, 2.4), (33, 1), (S5, 1)]
def do_ju(t, k, r):
    if entre(t, (S2, S3), (S4, S5)): r['pernas'] = [-84, -84]
    if P2 <= t < 19: r['pecas']['boca'] = E(.5 + .7 * abs(S(t * 11)), sx=1.1)
ju.extra = do_ju
# ---- o Shed (só quando a câmera está de fora)
SK = RAIZ / 'cenas/voce/skin.png'; sh = ep.ator('eu', bonecos.voce_novo(ep.saida, SK), fase=1.3); sh.visual['luz'] = 13; sh.vivo = [(0, P1), (S2, P2), (S3, P3), (S4, P4), (S5, 50.3), (FORA, OBS), (FIM, 99)]
H2 = (X - .5, -.13, 1.15); sh.onde = [(0, b(0, .62, -.18)), (P1 + .01, b(0, .62, -.18)), (S2, H2), (S3 - .01, H2), (S3, (C + .42, 0, 2.7)), (26.2, (C + .42, 0, 1.1)), (26.9, (C + .42, 0, 1.5)), (P3, (C + .42, 0, 1.6)), (S4 - .01, H2), (S4, H2), (S5 - .01, H2), (S5, (T + .4, 0, -7.2)), (50.2, (T + .4, 0, -4.8)), (FORA - .01, (T + .4, 0, -4.8)), (FORA, (T + .42, 0, -4.9)), (DUO - .01, (T + .42, 0, -4.9)), (DUO, (T + .52, 0, -4.9)), (58.8, (T + .52, 0, -4.9)), (59.15, (T + .44, 0, -4.9)), (59.6, (T + .44, 0, -4.9)), (60.0, (T + .52, 0, -4.9)), (OBS, (T + .52, 0, -4.9)), (FIM - .01, (T + .42, 0, -2.6)), (FIM, (T + .42, 0, -2.6))]
sh.giro = [(0, 0), (P1, 0), (S2, 180), (S5 - .01, 180), (S5, 0), (58.8, 0), (59.15, 76), (59.6, 76), (60.0, 0), (OBS, 0), (FIM - .01, 180), (FIM, 180)]
sh.olha = [(0, (0, 0)), (S2, (10, -20)), (13.6, (24, -14)), (P2, (24, 0)), (S3, (0, -24)), (25.8, (0, 0)), (26.4, (10, 0)), (S4, (4, -30)), (P4, (4, -34)), (S5, (0, 0)), (FORA, (-26, 0)), (DUO - .01, (-26, 0)), (DUO, (-10, 0)), (57.6, (-2, 32)), (58.8, (-2, 32)), (59.15, (0, -18)), (59.6, (0, -18)), (60.0, (-4, 0)), (FIM, (0, -20)), (74, (0, 0)), (77.35, (0, 0)), (77.6, (-6, 62))]; sh.inclina = [(0, 0), (S2, 0), (13.6, 8), (S4, -12), (41.0, -9), (S5, 0), (DUO, 0), (60.2, 5), (FIM, 0), (74.8, -8), (76.6, 8)]
sh.gestos = [(S2, P2, 'frente'), (S3, 26.2, 'solto'), (26.4, P3, 'ombros'), (S4, P4, 'segredo'), (S5 - .2, 50.3, 'rosto'), (FORA, DUO, 'frente'), (58.95, 59.6, 'toca_e'), (59.9, OBS, 'cruza'), (FIM, 74.0, 'cintura'), (74.4, 77.2, 'acena')]
sh.espanto = [(0, 0), (S2, 0), (13.7, 0), (14.1, .8), (S3, 0), (26.2, 1), (P3, .8), (S4, .1), (FIM, .1), (77.35, .1), (77.5, 1)]; sh.bravo = [(0, 0), (14.0, 0), (14.4, .4), (S3, 0)]; sh.feliz = [(0, P1), (59.3, 60.6), (76.0, 77.0)]; sh.triste = [(0, 0)]
def do_sh(t, k, r):
    if t < P1: r['tomba'] = [90, 0, 0, 0, 0, 0]; r['pernas'] = [0, 0]; r['direito'] = [0, 0, 4]; r['esquerdo'] = [0, 0, -4]; r['cabeca'] = [0, 0, 0]; r['pecas']['boca'] = E(.35 + .25 * S(t * 2.2), sx=.7)
    if entre(t, (S2, S3), (S4, S5)): r['pernas'] = [-84, -84]
sh.extra = do_sh
# ---- os dois pretos de fumaça
jf = ep.ator('jucaf', bonecos.fuligem(ep.saida, ju.visual, 'juca_f'), fase=.6); sf = ep.ator('shedf', bonecos.fuligem(ep.saida, sh.visual, 'voce_f'), fase=1.3); jf.voz, sf.voz = 'juca', 'nada'
for a, l in ((jf, -.42), (sf, .42)): a.visual['luz'] = 11; a.vivo = [(BUM, S4)]; a.onde = [(0, (C + l, 0, 1.5))]; a.giro = [(0, 180)]; a.sem_piscar = [(BUM, 34.4)]; a.espanto = [(0, .9), (34.6, .9), (35.2, .2)]
jf.olha = [(0, (0, 0)), (34.9, (0, 0)), (35.5, (0, 26)), (36.9, (0, 26)), (37.4, (0, 0))]; sf.olha = [(0, (0, 0)), (36.2, (0, 0)), (36.8, (4, -30)), (S4, (4, -34))]; sf.bravo = [(0, 0), (36.4, 0), (36.9, .9)]; jf.gestos = [(35.7, 37.6, 'ombros')]; jf.feliz = [(36.6, 37.6)]; jf.inclina = [(0, 0), (35.6, 0), (36.2, 9)]
CO_ = ('excl', 'veia', 'cora')
for q in (('juca', 'excl', P1 + .05, 4.2), ('eu', 'veia', 14.0, P2 - .02), ('juca', 'excl', 21.95, 23.2), ('juca', 'excl', 26.1, 26.9), ('juca', 'excl', 29.7, 30.9), ('eu', 'excl', 77.45, 78.5)): ep.simbolo(*q)
# ---- a turma que ouviu tudo
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png')); mel.visual['luz'] = 14; mel.vivo = [(P2, 18.0), (P4, S5), (FIM, 99)] if False else [(P4, S5)]
mel.onde = [(0, (X - 1.15, 0, 4.4))]; mel.giro = [(0, 186)]; mel.olha = [(0, (6, 0))]; mel.inclina = [(0, 10), (44.4, 10), (45.4, -8), (47, 8)]; mel.gestos = [(0, 44.4, 'cochicha'), (44.6, 47.4, 'acena')]; mel.cor = [(0, .6)]; mel.feliz = [(46.2, 47.2)]; mel.espanto = [(0, .5), (44.4, .2)]
VV = bonecos.vaca(ep.saida); VV['luz'] = 14; ep.objeto('vaca', VV, lambda t, k: parado((X - 2.5, -60, 5.1), 176, dict(cab=E(1, rx=5 * S(t * 3) - 6, ry=-14))) if P4 <= t < S5 else None)
GV = bonecos.galinha(ep.saida); GV['luz'] = 14
def galinha(t, k):
    base = dict(cara=E(1), pD=E(1), pE=E(1), oculos=E(.005, sx=.005), tronco=E(1), asaD=E(1, rz=8), asaE=E(1, rz=-8))
    if P4 <= t < S5: return parado((X - .45, -59.0, 3.9), 182, dict(base, pescoco=E(1, ry=12 * S(t * 2))))
    if t >= S5: return parado((PL, -59.44 - .06, 2.9), 214, dict(base, tronco=E(1 + .04 * S(t * 2.4)), pescoco=E(1, rx=34 + 3 * S(t * 2.4)), pD=NADA, pE=NADA))
ep.objeto('galinha', GV, galinha)
CV = bonecos.cleber(ep.saida); CV['luz'] = 14; KV = bonecos.carrinho(ep.saida); KV['luz'] = 13; carro_x = lambda t: X + 3.2 - 5.4 * linha(t, (18.4, 0), (22.6, 1))
def balde(t, k):
    pis = .12 if int(t * 10) % 37 == 0 else 1; pe = dict(peixe=E(1, ry=5 * S(t * 1.7), rz=3 * S(t * 2)), sD=E(1, rz=22), sE=E(1, rz=-22), oD=E(pis, sx=1), oE=E(pis, sx=1), nD=E(1, rz=20 * S(t * 5)), nE=E(1, rz=-20 * S(t * 5)))
    if 18.0 <= t < 22.7: return parado((carro_x(t) - .27, -59.72 + .02 * abs(S(t * 17)), 5.2), 180, pe)
    if P4 <= t < S5: return parado((X - 1.95, -59.0, 3.95), 176, pe)
    if S5 <= t: return parado((T + 1.9, -55.0 + 1.0, 6.35), 180, pe)
ep.objeto('balde', CV, balde); ep.objeto('carro', KV, lambda t, k: parado((carro_x(t), -59.9 + .02 * abs(S(t * 17)), 5.2), 180, {n['nome']: E(1) for n in KV['pecas']}) if 18.0 <= t < 22.7 else None)
JV = bonecos.janela(ep.saida); JV['luz'] = 14; JP = {n['nome']: E(1) for n in JV['pecas']}
for i, (dx, dz, rz) in enumerate(((.42, .02, 9), (.30, .20, -7))): ep.objeto(f'jan{i}', dict(JV), lambda t, k, dx=dx, dz=dz, rz=rz: parado((carro_x(t) + dx, -59.38 + .03 * abs(S(t * 17)), 5.2 + dz), 180, dict(JP, eixo=E(1, rz=rz))) if 18.0 <= t < 22.7 else None)
DV = bonecos.porta(ep.saida); DV['luz'] = 13
def porta(t, k):
    if t < 1.55: return parado(b(-1.0, -60, 3.95), 0, dict(fol=E(1, rz=2.2 * S(t * 26) * suave(t, .1, .4))))
    if t < P1: u = suave(t, 1.55, 1.9); p = b(-1.0 + .15 * u, -60 + .35 * u, 3.95 - 1.55 * u); return parado(p, ch(t, (1.9, 0), (2.4, 60)), dict(fol=E(1, rz=10 * u)))
    if t < 11.35: z = vetor(t, ju.onde)[2]; bat = 1 if 10.85 < t < 11.0 else 0; return parado((ju.quadro(ep, t, k)['p'][0] - .66, -59.78 + .03 * S(t * 3), z + .24), 178, dict(fol=E(1, rz=-9 + 8 * bat + 1.5 * S(t * 2.3))))
    if t >= S5: q = suave(t, 77.0, 77.35) if t < 77.35 else 1; return parado((T - 1, -55, 6.92), 180, dict(fol=E(1, rx=-88 * q * q)))
    return None
ep.objeto('porta', DV, porta)
# ---- biscoito
BI = 'minecraft:cookie'
def bisc(t, k):
    if S2 <= t < P2: u = suave(t, 12.75, 13.05); pe = dict(g0=peca_em(X + .5 + .16 * u, 1.02, .62, .55, .55, .55, 0, 0, 14 * u), g1=peca_em(X + .5 - ch(t, (12.75, .1), (13.05, .22), (13.7, .22), (14.1, .82)), 1.0, .62, .11, .11, .11)); return parado((0, -60, 0), 0, pe)
    if P2 <= t < 16.8: return parado((0, -60, 0), 0, dict(g0=peca_em(X - .33, 1.035, .72, .10, .10, .10, 74, 30, 0), g1=NADA))
    if 16.8 <= t < 18.7: q = 1 - .75 * linha(t, (16.8, 0), (18.6, 1)); return parado((0, -60, 0), 0, dict(g0=peca_em(X + .42, 1.36 + .02 * S(t * 18), .74, .5 * q, .5 * q, .5 * q, 0, -20, 0), g1=NADA))
ep.objeto('biscoito', bonecos.item_solto(ep.saida, 'biscoito', BI), bisc)
# ---- creeper
WV = bonecos.creeper(ep.saida); WV['luz'] = 14
def creeper(t, k):
    if not 25.0 <= t < BUM: return None
    z = ch(t, (25.0, -3.6), (26.2, -2.6), (P3 - .02, -2.5)) if t < P3 else ch(t, (P3, -1.6), (31.2, -1.4), (32.5, .55)); an = 26 * S(t * 11) * (1 if (t < 26.2 or 31.2 < t < 32.5) else 0); inc = suave(t, 32.2, BUM) * .22; pul = 1 + inc * (1 + .3 * S(t * 40)); x = C + .55 if t < P3 else C
    pe = dict(tronco=E(pul, sx=pul, sz=pul), cara=E(pul, sx=pul, sz=pul, rz=5 * S(t * 2)), pa=E(1, rx=an), pd=E(1, rx=an), pb=E(1, rx=-an), pc=E(1, rx=-an), palpD=NADA, palpE=NADA, sobD=E(1, rz=14), sobE=E(1, rz=-14), boca=E(1), **{n + s: NADA for n in ('aroD', 'aroE') for s in ('', 'b', 'c', 'd')}, ponte=NADA)
    return parado((x, -60, z), 0, pe, .9 * (int(t * 9) % 2) if t > 32.0 else 0)
ep.objeto('creeper', WV, creeper)
# ---- placas
PC_ = bonecos.placa(ep.saida, 'pc', dict(a=[('SHED + JUCA', '#ffd84a', 210)]), larg=30, alt=6) if False else bonecos.placa(ep.saida, 'pc', dict(a=[('SHED + JUCA', '#ffd84a', 200)]), larg=26, alt=6); PC_['luz'] = 14; ep.objeto('pc', PC_, lambda t, k: parado((T, -51.95, 6.75), 180, {f'a{i}': E(1) for i in range(5)}) if t >= S5 else None)
P6 = bonecos.placa(ep.saida, 'p6', dict(a=[('6:00', '#ff5a4a', 330)]), larg=16, alt=9); P6['luz'] = 13
ep.objeto('p6', P6, lambda t, k: parado(b(.6, -57.3, 3.92), 180, {f'a{i}': E(1) for i in range(5)}) if t < S2 else (parado((T + 1.6, -52.6, 6.88), 180, {**{f'a{i}': E(1) for i in range(5)}, 'tab': E(1, rz=6)}) if t >= S5 else None))
P7 = bonecos.placa(ep.saida, 'p7', dict(a=[('CASA DO SHED', '#ffffff', 170)]), larg=17, alt=5); P7['luz'] = 13; ep.objeto('p7', P7, lambda t, k: parado((PL + 2.4, -59.3, -.2), 200, {**{f'a{i}': E(1) for i in range(5)}, 'tab': E(1, rz=-12)}) if t >= S5 else None)
# ---- efeitos
for i in range(5): ep.ev(.25 + i * .25, *[f'particula crit {X - 1 + ep.r.uniform(-.5, .5):.2f} {ep.r.uniform(-59.6, -58.2):.2f} {ZB + 3.7} {ep.r.uniform(-.2, .2):.2f} .1 -.2' for _ in range(3)])
ep.fumaca(1.6, X - 1, -59.2, ZB + 3.8, 12, 'poof', .5); ep.fumaca(10.95, X - 1, -58.4, ZB + 3.8, 6, 'poof', .3); ep.fumaca(12.95, X + .5, -58.95, .6, 3, 'crit', .1)
for i in range(9): ep.ev(16.9 + i * .18, f'particula crit {X + .42 + ep.r.uniform(-.1, .1):.2f} -58.7 .72 0 .05 -.1')
for i in range(16): ep.ev(31.4 + i * .1, f'particula smoke {C + ep.r.uniform(-.3, .3):.2f} -58.6 {ep.r.uniform(-.2, .4):.2f} 0 .06 0')
ep.ev(BUM, f'particula explosion_emitter {C} -59 .4 0 0 0', *[f'bloco {int(C - .5) + dx} -61 {z} {q}' for dx, z, q in ((0, 0, 'air'), (-1, 0, 'air'), (1, 0, 'coarse_dirt'), (0, -1, 'air'), (0, 1, 'coarse_dirt'), (-1, 1, 'coarse_dirt'), (-1, -1, 'coarse_dirt'), (1, -1, 'air'), (1, 1, 'coarse_dirt'), (-2, 0, 'coarse_dirt'), (0, -2, 'coarse_dirt'))])
for i in range(34): ep.ev(BUM + .25 + i * .14, f'particula {"campfire_cosy_smoke" if i % 2 else "large_smoke"} {C + (-1) ** i * .42 + ep.r.uniform(-.2, .2):.2f} {-58.1 + ep.r.uniform(-.2, .2):.2f} 1.5 0 {.02 if i % 2 else .05} 0')
for i in range(40): ep.ev(REV + i * .12, f'particula {"wax_off" if i % 2 else "cherry_leaves"} {T + ep.r.uniform(-3, 3):.2f} {ep.r.uniform(-55, -51):.2f} {ep.r.uniform(5, 7):.2f} 0 .02 0')
ep.ev(59.22, *[f'particula crit {T + ep.r.uniform(-.06, .06):.2f} -58.62 -4.75 {ep.r.uniform(-.25, .25):.2f} {ep.r.uniform(-.1, .3):.2f} {ep.r.uniform(-.1, .2):.2f}' for _ in range(9)])
for i in range(80): ep.ev(S5 + i * .39, f'particula cherry_leaves {T + ep.r.uniform(-4, 4):.2f} {ep.r.uniform(-56, -53):.2f} {ep.r.uniform(-5, 3):.2f} 0 0 0')
for i in range(12): ep.ev(TER + i * .3, f'particula campfire_cosy_smoke {PL + 2.5} -57.2 6.5 0 .05 0')
ep.fumaca(77.35, T - 1, -54.8, 5.2, 10, 'poof', .5)
ep.camadas = dict(cor='eq=gamma=1.13:saturation=1.12', brilho=.35, linhas=[[P1, 3.5], [26.95, 28.2], [29.75, 30.4], [32.3, BUM], [77.35, 77.9]], clarao=[[BUM - .04, .04, .7, 1.0]], preto=[50.2, REV])
# ---- cenário
m = Mundo(113, 1200); F, B_ = m.F, m.B
for x in range(-84, 90, 28): m.morro(x + m.r.randint(-4, 4), 44 + m.r.randint(0, 5), m.r.randint(14, 18), m.r.randint(9, 14))
for x in range(-90, 100, 45): m.morro(x + m.r.randint(-6, 6), 84, m.r.randint(24, 28), m.r.randint(36, 48), .38, .71)
for x in (-60, -30, 0, 30, 60): m.morro(x, -74, 16, 12)
m.morro(-78, 6, 18, 14)
# quarto
f_ = lambda x, y, z, x2, y2, z2, q: F(x, y, ZB + z, x2, y2, ZB + z2, q); g_ = lambda x, y, z, q: B_(x, y, ZB + z, q); f_(-4, -61, -5, 4, -61, 4, 'spruce_planks'); f_(-4, -60, -5, 4, -56, 4, 'white_terracotta hollow'); f_(-4, -60, -5, 4, -59, 4, 'birch_planks hollow'); f_(-3, -60, -4, 3, -57, 3, 'air'); f_(-4, -56, -5, 4, -56, 4, 'dark_oak_planks'); [f_(x, -57, -4, x, -57, 3, 'spruce_log[axis=z]') for x in (-3, 3)]
f_(-1, -60, 4, -1, -59, 4, 'air'); f_(1, -58, 4, 2, -58, 4, 'glass'); f_(-4, -59, 0, -4, -58, 1, 'glass'); f_(4, -59, -1, 4, -58, 0, 'glass'); g_(0, -60, -1, 'cyan_bed[facing=north,part=foot]'); g_(0, -60, -2, 'cyan_bed[facing=north,part=head]'); f_(-1, -60, 0, 1, -60, 2, 'light_blue_carpet'); g_(0, -60, 1, 'white_carpet')
g_(-3, -60, 3, 'bookshelf'); g_(-3, -59, 3, 'potted_poppy'); g_(2, -60, 3, 'barrel[facing=up]'); g_(2, -59, 3, 'potted_cornflower'); g_(3, -60, 3, 'crafting_table'); g_(3, -59, 3, 'lantern'); g_(-3, -60, 0, 'bookshelf'); g_(-3, -59, 0, 'candle[candles=3,lit=true]'); g_(3, -60, 1, 'spruce_stairs[facing=east]'); g_(-1, -60, -2, 'spruce_planks'); g_(-1, -59, -2, 'lantern'); g_(1, -60, -2, 'spruce_planks'); g_(0, -57, 1, 'lantern[hanging=true]'); g_(0, -57, -2, 'light[level=12]'); [g_(3, y, -3, 'bookshelf') for y in (-60, -59, -58)]
f_(-2, -61, 5, 0, -61, 14, 'dirt_path')
# jardim: banco, trilho, casa da Mel
F(-1, -60, 1, 1, -60, 1, 'spruce_slab'); F(-9, -61, 5, 10, -61, 5, 'gravel'); F(-9, -60, 5, 10, -60, 5, 'rail[shape=east_west]'); F(-1, -61, -3, 1, -61, 0, 'dirt_path'); F(-3, -60, 3, -1, -60, 3, 'oak_fence') if False else None
B_(-1, -60, 3, 'barrel[facing=up]'); B_(-2, -60, 3, 'barrel[facing=up]'); B_(3, -60, 2, 'flowering_azalea'); B_(-4, -60, 2, 'flowering_azalea'); m.casa(-10, 11, 8, 6, 3, 'pink_terracotta', 'dark_oak_planks'); m.casa(3, 11, 8, 6, 3, 'light_blue_terracotta', 'spruce_planks'); m.lampiao(3, 7); m.lampiao(-5, 7)
# trilha
c = int(C - .5); F(c - 1, -61, -14, c + 1, -61, 16, 'dirt_path'); m.lampiao(c - 3, 5); m.lampiao(c + 3, 1); [B_(c + dx, -60, z, q) for dx, z, q in ((-3, 1, 'flowering_azalea'), (3, 5, 'azalea'), (-3, 9, 'mossy_cobblestone'), (3, 8, 'hay_block'), (-4, -3, 'mossy_cobblestone'))]
# casa na árvore
q = 48; F(q, -61, -14, q, -61, 6, 'dirt_path'); F(q - 1, -61, -8, q + 1, -61, 4, 'dirt_path'); F(q - 1, -60, 9, q + 1, -45, 11, 'oak_log'); F(q - 4, -56, 5, q + 4, -56, 12, 'spruce_planks'); F(q - 4, -55, 5, q + 4, -55, 12, 'spruce_fence'); F(q - 3, -55, 6, q + 3, -55, 11, 'air'); F(q - 1, -55, 5, q, -55, 5, 'air')
[F(x, -60, z, x, -57, z, 'oak_log') for x in (q - 4, q + 4) for z in (5, 12)]; F(q + 2, -60, 4, q + 2, -56, 4, 'ladder[facing=north]'); B_(q + 2, -55, 5, 'air')
F(q - 3, -55, 7, q + 3, -52, 11, 'white_terracotta'); F(q - 3, -55, 7, q + 3, -55, 11, 'birch_planks'); [F(x, -55, z, x, -52, z, 'stripped_oak_log') for x in (q - 3, q + 3) for z in (7, 11)]; F(q - 2, -55, 8, q + 2, -52, 10, 'air'); F(q - 1, -55, 7, q - 1, -54, 7, 'air') ; F(q + 1, -54, 7, q + 2, -53, 7, 'glass_pane[east=true,west=true]'); B_(q, -53, 9, 'lantern'); B_(q - 1, -53, 7, 'white_terracotta'); B_(q, -53, 8, 'light[level=14]')
for i in range(4): F(q - 4 + (0), -51 + i, 6 + i, q + 4, -51 + i, 12 - i, 'dark_oak_planks')
[B_(x, -54, 5, 'lantern') for x in (q - 4, q + 4)]; [B_(x, -57, 5, 'lantern[hanging=true]') for x in (q - 2, q, q + 3)]; B_(q - 3, -55, 6, 'potted_red_tulip'); B_(q + 3, -55, 6, 'potted_cornflower'); B_(q + 1, -55, 6, 'barrel[facing=up]')
for y, r_ in ((-49, 4), (-48, 6), (-47, 6), (-46, 5), (-45, 4), (-44, 2)):
    for z in range(-r_, r_ + 1): w = int(math.sqrt(r_ * r_ - z * z) + .5); F(q - w, y, 10 + z, q + w, y, 10 + z, 'oak_leaves[persistent=true] keep')
[B_(q + dx, -50, 5, 'oak_leaves[persistent=true]') for dx in (-5, 5)]; [F(q + dx, -50, 7, q + dx, -48, 7, 'oak_leaves[persistent=true] keep') for dx in (-5, 5, 6)]
F(q - 1, -58, -3, q - 1, -58, -3, 'light[level=12]')
# o que sobrou da casa do Shed
p = int(PL - .5); F(p - 4, -61, -1, p + 4, -61, 8, 'coarse_dirt'); 
for _ in range(34): B_(p + m.r.randint(-4, 4), -61, m.r.randint(-1, 8), m.r.choice(['spruce_planks', 'dirt', 'spruce_planks', 'grass_block']))
B_(p, -60, 3, 'cyan_bed[facing=north,part=foot]'); B_(p, -60, 2, 'cyan_bed[facing=north,part=head]') ; F(p - 1, -60, 4, p + 1, -60, 5, 'light_blue_carpet'); [B_(x, -60, z, 'stripped_oak_log') for x, z in ((p - 4, 8), (p + 4, 8), (p - 4, -1))]; B_(p - 4, -59, 8, 'stripped_oak_log'); F(p + 2, -60, 6, p + 2, -59, 6, 'bricks'); B_(p + 2, -58, 6, 'campfire[lit=true]'); B_(p + 1, -60, 2, 'lantern'); B_(p - 2, -60, 1, 'potted_red_tulip')
F(q - 1, -61, -2, p + 6, -61, -1, 'dirt_path')
def livre(x, z): return abs(x) < 12 and -5 < z < 20 or abs(x) < 9 and -48 < z < -22 or c - 5 < x < c + 6 and -16 < z < 18 or 20 < x < 60 and -16 < z < 18
m.floresta(livre, 420, 6, 82, 0, 0); m.flores(lambda x, z: abs(x) < 2 and z < 6 or z == 5 or z > 9, 300, 12, 0, 2); m.flores(lambda x, z: abs(x - c) < 2, 380, 14, c, 2); m.flores(lambda x, z: abs(x - q) < 2 or abs(x - p) < 6 and -2 < z < 9 or z in (-1, -2), 520, 20, 40, 0); m.flores(lambda x, z: -3 < x < 2 or abs(x) < 6 and z < -34, 200, 11, 0, -29)
for x, z, a in ((c - 5, 3, 'cherry'), (c + 5, 4, 'oak'), (c - 6, 10, 'oak'), (c + 6, 11, 'cherry'), (c - 5, -9, 'birch'), (c + 5, -8, 'oak'), (-8, 3, 'cherry'), (8, 3, 'cherry'), (q - 9, 12, 'cherry'), (q + 9, 9, 'cherry'), (q + 8, -3, 'birch'), (q - 6, -13, 'cherry'), (q + 6, -13, 'oak'), (p - 9, 8, 'oak'), (p, 14, 'cherry'), (p - 8, -5, 'cherry'), (-6, -31, 'cherry'), (5, -30, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-3, -60, -4, 2, -56, 2, 'air keep') if False else None
ep.cenario = m.fim()
# ---- som
ambiente(som); som.do_jogo('mob/chicken/say2', .1, .05); [som.do_jogo(f'dig/wood{1 + i % 4}', .25 + i * .25, .12) for i in range(5)]; som.do_jogo('block/wooden_door/open1', 1.55, .2); som.do_jogo('random/pop', 1.6, .2); arranha(som, P1 - .05); alegre(som, 3.0, 10.8, .042); som.do_jogo('dig/wood2', 10.95, .26); som.batida(10.95, .5, 70, .7); som.do_jogo('step/grass2', 11.4, .1)
alegre(som, S2, 14.0, .045, .25, 294); som.do_jogo('dig/gravel2', 12.95, .12); som.sino(P2 + .3, (392, 370), .05, 3); [som.do_jogo(f'random/eat{1 + i % 3}', 16.85 + i * .22, .11) for i in range(8)]
som.do_jogo('minecart/base', 18.3, .10); [som.sino(18.5 + i * .6, (1568, 1661), .018, 9) for i in range(6)]; alegre(som, 18.9, 21.8, .035, .3, 220); [som.do_jogo('note/bell', t, .04) for t in ()]; arranha(som, 21.9); alegre(som, 22.8, 24.4, .045, .17, 294)
alegre(som, S3, 25.4, .04); som.corda(25.4, 1.4, [nota(q - 12) for q in (0, 1, 6)], .08, .9, 1100); som.do_jogo('mob/creeper/say1', 25.9, .16); [som.do_jogo(f'step/grass{1 + i % 6}', S3 + i * .3, .07) for i in range(5)]
vupt(som, 26.7, .08); som.corda(26.95, 1.4, [nota(q) for q in (0, 4, 7, 12)], .13, .05, 3200); [som.tambor(26.95 + i * .2, .5, 60) for i in range(7)]; som.batida(26.97, .8, 50, 1)
som.do_jogo('mob/creeper/say2', 28.8, .18); arranha(som, 29.6); alegre(som, 31.0, 31.9, .06, .11, 392); som.do_jogo('random/fuse', 31.5, .22); [som.tambor(31.6 + i * .17 - i * i * .003, .2 + i * .04, 66) for i in range(9)]; som.do_jogo('random/explode1', BUM, .42); som.batida(BUM, 1.4, 38, 1.8)
[som.sino(34.0 + i * .11, (2637,), .016, 20) for i in range(4)]; [som.sino(34.7 + i * .11, (2637,), .016, 20) for i in range(4)]; alegre(som, 36.0, 38.2, .035, .3, 196)
doce(som, S4, 43.3, .026); vupt(som, 43.4, .07); som.batida(43.85, .6, 60, .7); [som.pizz(43.9 + i * .1, 523 * 2 ** (z / 12), .07) for i, z in enumerate((0, 4, 7))]; som.do_jogo('mob/cow/say3', 46.3, .08); som.do_jogo('mob/chicken/say1', 46.8, .08); alegre(som, 46.4, 47.3, .04, .17, 330)
[som.do_jogo(f'step/grass{1 + i % 6}', S5 + .1 + i * .28, .08) for i in range(10)]; doce(som, S5, 50.6, .03); som.corda(REV, 3.6, [nota(q) for q in (0, 4, 7, 12, 16)], .11, .3, 2800); [som.sino(REV + i * .09, (z,), .05, 3) for i, z in enumerate((784, 988, 1175, 1568, 1976, 2349))]; doce(som, 51.6, 62.0, .042)
som.do_jogo('dig/cloth2', 59.2, .3); som.batida(59.22, .25, 160, .5); som.do_jogo('random/pop', 59.22, .12); som.sino(62.3, (392, 370), .05, 3); [som.tambor(62.4 + i * .55, .3, 52) for i in range(8)]; som.corda(63.6, 3.0, [nota(q - 12) for q in (0, 1, 6)], .07, 1.2, 1000); arranha(som, 66.7); [som.sino(67.7 + i * .11, (2637,), .015, 20) for i in range(4)]; som.do_jogo('mob/chicken/say3', 68.6, .14); som.batida(67.4, .7, 50, .9)
alegre(som, 71.5, 77.2, .052, .2, 294); som.do_jogo('block/wooden_door/open2', 76.95, .16); som.do_jogo('dig/wood3', 77.35, .3); som.batida(77.36, .9, 55, 1.1); som.do_jogo('mob/chicken/hurt1', 77.7, .10)
ep.legendas(); ep.grava('XLIGHT_R=1.18\nXLIGHT_G=1.14\nXLIGHT_B=1.14\nTM_EXPOSURE=1.08\n', eco=.18)
