"""O mundo acabou, e a gente controla os elementos · capítulo 2: o mercado"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from capitulo import *
ep = Episodio('elementos', sys.argv[1], 118.0, 72); som = ep.som; s_ = Trilha(ep); pl = ep.plano; X, ZB = .5, -44.5; b = lambda x, y, z: (x, y, ZB + z)
F_ = [('juca', .30, 'j2', 0, 1.01), ('shed', 1.45, 's2', 0, 2.38), ('shed', 6.9, 's2', 3.5, 5.52), ('juca', 9.8, 'j2', 2.5, 4.39), ('juca', 12.8, 'j2', 5.7, 9.23), ('juca', 22.9, 'j2', 10.19, 12.98), ('shed', 26.2, 's2', 6.37, 7.62), ('juca', 27.9, 'j2', 13.69, 17.3), ('deco', 36.6, 'd2', 0, 3.5), ('shed', 40.5, 's2', 8.57, 9.64), ('deco', 42.1, 'd2', 4.47, 9.2),
      ('shed', 50.2, 's2', 10.57, 13.4), ('juca', 54.8, 'j2', 17.68, 21.45), ('shed', 65.6, 's2', 13.76, 14.99), ('juca', 67.5, 'j2', 21.52, 23.13), ('teo', 78.2, 't2', 0, 3.96), ('teo', 83.4, 't2', 4.54, 8.5), ('shed', 91.2, 's2', 15.93, 17.01, 'A MEL!'), ('juca', 91.17, 'j2', 24.08, 25.35, ''), ('shed', 98.6, 's2', 17.78, 20.0), ('juca', 101.8, 'j2', 25.57, 30.2)]
for f in F_: ep.fala(*f[:5], .13, .2)
A2, CR, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15 = 2.5, 4.4, 6.3, 9.4, 12.6, 14.1, 17.6, 20.6, 22.6, 25.9, 27.7, 28.95, 29.85, 33.4
B1, B2, B3, B4, B5, C1, C2, C3, C4, C5, C6 = 35.6, 40.3, 41.9, 47.1, 49.2, 54.4, 58.2, 62.5, 65.2, 67.2, 69.3
D1, D2, D3, D4, E1, E2, E3, E4, FIM = 72.4, 77.2, 82.6, 89.4, 93.6, 98.0, 107.0, 110.4, 114.0
ep.hora = [(0, 2300), (A13 - .01, 2300), (A13, 18000), (A15 - .01, 18000), (A15, 2400), (D3 - .01, 2600), (D3, 12350), (D4 - .01, 12400), (D4, 2700), (E1 - .01, 2700), (E1, 12620), (FIM, 12760), (999, 12760)]
cz = lambda t: linha(t, (0, 42.0), (CR, 13.0), (99, 13.0)); sx = lambda t: 10 - 1.15 * (t - E1); trk = lambda a, z, f, p=.1: [(a + i * p, f(a + i * p)) for i in range(int((z - a) / p) + 2)]
# ================= câmera
pl(0, A2, trk(0, A2, lambda t: (X - 1.0 + .35 * t, -59.2, cz(t) - 4.3 + .25 * t)), trk(0, A2, lambda t: (X, -58.85, cz(t))), [(0, 62), (A2, 52)], 1.6)
pl(A2, CR, trk(A2, CR, lambda t: (X - 2.3, -59.3, cz(t) - 1.0 - .4 * (t - A2))), trk(A2, CR, lambda t: (X, -58.9, cz(t) + .3)), [(A2, 74), (CR, 68)], 1.8)
pl(CR, A4, [(CR, (X - 3.4, -58.9, 7.4)), (A4, (X - 2.9, -58.6, 7.8))], [(CR, (X, -58.9, 12.2)), (5.0, (X, -58.9, 11.0)), (A4, (X, -59.2, 10.8))], [(CR, 70), (A4, 60)], 1.2)
pl(A4, A5, [(A4, (X - .1, -58.7, 7.9)), (A5, (X - .15, -58.55, 8.4))], [(A4, (X - .5, -58.5, 10.7)), (A5, (X - .5, -58.35, 10.7))], [(A4, 52), (A5, 44)], .6)
pl(A5, A6, [(A5, (X + 3.0, -58.3, 12.6)), (A6, (X + 3.4, -57.6, 13.6))], [(A5, (X + .6, -58.6, 6.5)), (A6, (X + 1.0, -58.1, 5.0))], [(A5, 56), (A6, 68)], .5)
pl(A6, A7, [(A6, (-3.6, -58.2, 6.6)), (A7, (-4.4, -58.4, 5.6))], (-9, -59.3, 1.0), [(A6, 62), (A7, 56)], .5)
pl(A7, A8, [(A7, (8.6, -59.2, 10.2)), (15.6, (8.9, -58.3, 7.4)), (A8, (9.0, -57.75, 5.1))], [(A7, (9.4, -57.2, 2.2)), (A8, (9.5, -57.55, 2.6))], [(A7, 62), (A8, 38)], .4)
pl(A8, A9, [(A8, (-2.6, -58.5, 9.6)), (A9, (-3.0, -58.45, 9.9))], (-4.5, -58.55, 12.1), [(A8, 46), (A9, 40)], .5)
pl(A9, A10, [(A9, (X, -58.8, 12.6)), (A10, (X, -58.7, 11.9))], [(A9, (X, -58.65, 8.6)), (A10, (X, -58.6, 8.6))], [(A9, 50), (A10, 46)], .5)
pl(A10, A11, [(A10, (X - .55, -58.35, 9.7)), (A11, (X - .35, -58.35, 9.6))], (X + .75, -58.42, 8.6), [(A10, 50), (A11, 42)], .7)
pl(A11, A12, [(A11, (X + .55, -58.35, 9.7)), (A12, (X + .4, -58.35, 9.6))], (X - .75, -58.42, 8.6), [(A11, 48), (A12, 42)], .6)
pl(A12, A13, [(A12, (X - .4, -58.6, 9.6)), (A13, (X - .3, -58.6, 9.5))], (X + .75, -58.42, 8.6), [(A12, 46), (A13, 42)], .6)
pl(A13, A14, [(A13, b(-1.6, -58.2, 2.4)), (A14, b(-1.8, -58.2, 2.3))], b(-4.7, -59.0, 0), [(A13, 56), (A14, 52)], .5)
pl(A14, A15, [(A14, b(-.8, -58.9, 2.9)), (A15, b(-1.2, -58.8, 2.7))], [(A14, b(-4.7, -58.3, 0)), (30.6, b(-4.7, -58.75, 0)), (A15, b(-4.7, -58.7, 0))], [(A14, 62), (A15, 48)], .5)
pl(A15, B1, [(A15, (X, -58.75, 12.4)), (B1, (X, -58.7, 11.9))], (X, -58.7, 8.2), [(A15, 48), (B1, 44)], .4)
pl(B1, B2, [(B1, (3.1, -58.1, 21.75)), (B2, (3.6, -58.15, 21.75))], (9.3, -58.75, 21.7), [(B1, 58), (B2, 48)], .5)
pl(B2, B3, [(B2, (7.35, -58.35, 21.4)), (B3, (7.1, -58.35, 21.3))], (5.0, -58.42, 20.95), [(B2, 48), (B3, 42)], .5)
pl(B3, B4, [(B3, (6.9, -58.5, 21.1)), (B4, (7.3, -58.45, 21.25))], (9.3, -58.45, 21.65), [(B3, 52), (B4, 40)], .5)
pl(B4, B5, [(B4, (7.1, -58.5, 21.3)), (B5, (6.75, -58.45, 21.25))], (5.0, -58.42, 20.95), [(B4, 44), (B5, 36)], .5)
pl(B5, C1, [(B5, (1.7, -58.6, 21.2)), (C1, (2.3, -58.55, 21.3))], (5.0, -58.75, 21.7), [(B5, 52), (C1, 48)], .5)
pl(C1, C2, [(C1, (X + 1.3, -59.1, 12.2)), (C2, (X + .8, -59.2, 12.9))], [(C1, (X, -58.55, 15.5)), (C2, (X, -58.4, 15.5))], [(C1, 46), (C2, 42)], .5)
pl(C2, C3, [(C2, (X - 4.0, -59.2, 9.4)), (60.4, (X - .8, -58.9, 8.3)), (C3, (X + 2.4, -58.6, 9.2))], [(C2, (X, -58.0, 15.5)), (59.6, (X, -56.6, 15.5)), (C3, (X, -56.9, 15.5))], [(C2, 58), (59.6, 68), (C3, 62)], .5)
pl(C3, C4, [(C3, (3.5, -58.55, 16.6)), (C4, (3.1, -58.5, 17.1))], (2.5, -58.55, 18.5), [(C3, 50), (C4, 40)], .9)
pl(C4, C5, [(C4, (X - 1.7, -58.55, 13.3)), (C5, (X - 1.85, -58.5, 13.1))], (X - 2.6, -58.42, 11.5), [(C4, 48), (C5, 42)], .5)
pl(C5, C6, [(C5, (X - .42, -58.45, 14.32)), (C6, (X - .30, -58.45, 14.42))], (X + .02, -58.36, 15.5), [(C5, 66), (C6, 60)], .6)
pl(C6, D1, [(C6, (X - 1.3, -58.9, 10.4)), (D1, (X - .8, -58.8, 11.0))], [(C6, (X + .5, -57.9, 16)), (70.3, (X + .4, -58.75, 16)), (D1, (X + .3, -58.8, 15.8))], [(C6, 60), (D1, 46)], .6)
pl(D1, D2, [(D1, (X + .15, -59.0, 9.4)), (D2, (X + .05, -58.9, 10.0))], [(D1, (X, -58.5, 26)), (D2, (X, -58.9, 24))], [(D1, 50), (D2, 46)], .7)
pl(D2, D3, [(D2, (X - .8, -59.25, 14.7)), (D3, (X - .55, -59.2, 14.95))], [(D2, (X, -59.1, 16.6)), (D3, (X, -59.08, 16.6))], [(D2, 50), (D3, 40)], .6)
pl(D3, D4, [(D3, (44.2, -59.4, -47.6)), (D4, (46.4, -58.6, -49.6))], [(D3, (45.5, -57.4, -36)), (86.5, (45.5, -54.6, -34)), (D4, (45.5, -54.0, -34))], [(D3, 60), (D4, 72)], .6)
pl(D4, E1, [(D4, (X, -58.5, 15.9)), (E1, (X, -58.45, 15.3))], (X, -58.48, 13.0), [(D4, 52), (E1, 46)], .6)
pl(E1, E2, [(E1, (17.5, -58.9, 58.9)), (E2, (16.2, -58.2, 58.7))], [(E1, (0, -58.3, 58.6)), (E2, (-6, -57.6, 58.6))], [(E1, 40), (E2, 46)], .5)
pl(E2, E3, trk(E2, E3, lambda t: (sx(t) - 4.6 + .06 * (t - E2), -58.6, 58.5)), trk(E2, E3, lambda t: (sx(t), -58.6, 58.75)), [(E2, 52), (E3, 44)], .6)
pl(E3, E4, [(E3, (sx(E3) + 4.8, -59.1, 58.3)), (E4, (sx(E3) + 4.3, -58.9, 58.4))], [(E3, (sx(E3), -58.7, 58.6)), (E4, (sx(E3) - 8, -58.4, 58.5))], [(E3, 50), (E4, 50)], .5)
pl(E4, FIM + .2, [(E4, (-30.4, -43.9, 65.3)), (FIM + .2, (-29.3, -42.7, 66.6))], [(E4, (-27.5, -43.2, 68.5)), (FIM + .2, (-27.5, -42.5, 68.5))], [(E4, 48), (FIM + .2, 44)], .4)
pl(FIM + .2, 999, (-20, 20, 58), (-60, 24, 58), 60, .1)
for q in ((CR, 2.6, 2.6), (30.5, 1.6, 4), (51.7, .5, 5), (59.0, .8, 3), (69.95, 1.2, 4), (72.85, 1.6, 3), (77.0, .4, 6), (84.5, .7, 1.2)): ep.tremor(*q)
# ================= elenco
sh, ju, dc, te, ml, ag = elenco(ep, 'shed', 'juca', 'deco', 'teo', 'mel', 'agente')
sh.vivo = [(0, A6), (A9, B2 + 14.1), (C1, D3), (D4, E4)]; sh.onde = [(t, (X, -.40, cz(t) + .22)) for t, _ in trk(0, CR - .2, lambda t: 0)] + [(CR, (X, -.38, 13.2)), (CR + .28, (X - .1, .75, 11.9)), (CR + .62, (X - .3, .10, 10.9)), (A4 - .01, (X - .3, .10, 10.9)), (A4, (X - .5, 0, 10.7)), (A6, (X - .5, 0, 10.7)), (A9, (X - .75, 0, 8.6)), (A13 - .01, (X - .75, 0, 8.6)), (A13, (-4.2, .62, ZB)), (A15 - .01, (-4.2, .62, ZB)), (A15, (X - .75, 0, 8.6)), (B1 - .01, (X - .75, 0, 8.6)), (B1, (5.0, 0, 20.95)), (C1 - .01, (5.0, 0, 20.95)), (C1, (X - 2.6, 0, 11.5)), (D1 - .01, (X - 2.6, 0, 11.5)), (D1, (X - 1.15, 0, 13.0)), (E1 - .01, (X - .62, 0, 13.0))] + trk(E1, E3 + .3, lambda t: (sx(t), 0, 57.6)) + [(107.7, (sx(E3 + .3) - .2, 0, 57.6))] + trk(108.1, E4 + .5, lambda t: (sx(E3 + .3) - .6 - 7.5 * (t - 108.1), 0, 57.6))
sh.giro = [(0, 180), (A9 - .01, 180), (A9, 270), (B5 - .01, 270), (B5, 270), (49.9, 8), (C1 - .01, 8), (C1, 326), (D1 - .01, 326), (D1, 0), (E1 - .01, 0), (E1, 90), (999, 90)]
sh.olha = [(0, (0, 0)), (A4, (0, 0)), (7.0, (0, 40)), (7.7, (-6, -40)), (8.4, (0, 0)), (A5, (0, 0)), (A9, (0, 0)), (A15, (0, 0)), (34.3, (0, 0)), (34.6, (0, -62)), (35.4, (0, -62)), (B1, (0, 0)), (B4, (0, 0)), (48.4, (-14, 0)), (B5, (0, 0)), (50.4, (16, 12)), (52.0, (16, 12)), (53.0, (0, 0)), (C1, (-4, 0)), (59.5, (-26, 0)), (C4, (-4, 0)), (66.0, (6, 22)), (C5, (0, 0)), (D1, (0, 0)), (D4, (0, 0)), (89.9, (0, 0)), (90.3, (0, 48)), (90.9, (0, 48)), (91.2, (-6, 0)), (E1, (0, 0)), (E2, (6, 0)), (98.8, (4, 0)), (99.6, (0, 40)), (101.0, (0, 40)), (105.4, (0, 30)), (106.8, (0, 0)), (999, (0, 0))]
sh.gestos = [(.1, CR - .1, 'cabecao'), (CR, 5.2, 'queda'), (6.6, 8.9, 'ombros'), (21.0, 22.0, 'toca_d'), (22.15, A10 + 3, 'cintura'), (A11 + .1, A12, 'ombros'), (40.4, B3, 'ombros'), (B4 + .1, 48.7, 'boca_tapada'), (50.0, C1 - .05, 'olha_mao'), (C1, C4, 'cruza'), (65.4, C5, 'aponta'), (72.9, D2, 'defende'), (91.0, 92.6, 'cabecao'), (98.7, 101.2, 'mao_peito'), (107.0, 107.7, 'cabecao'), (108.0, 999, 'corre2')]
sh.espanto = [(0, 1), (CR, 1), (A4, .3), (6.9, .8), (A5, .5), (A9, 0), (26.0, .5), (A13, 0), (A15, .2), (34.7, .7), (B1, .1), (40.5, 1), (B3, .5), (B4, 1), (48.6, .4), (50.2, .5), (51.7, 1), (C1, .1), (59.4, .9), (C4, .1), (D1, .8), (D4, .6), (91.2, 1), (E1, .1), (104.4, .3), (106.7, 1), (999, 1)]; sh.bravo = [(0, 0), (A11, 0), (26.1, .7), (A13, 0), (A15, .4), (34.6, 0), (C4, 0), (65.5, .7), (C6, 0)]; sh.triste = [(0, 0), (B4, 0), (50.0, .6), (C1, 0), (E1, 0), (98.5, .7), (106.5, .5), (107, 0)]
sh.feliz = [(21.6, 22.5), (91.4, 92.4), (99.8, 100.6)]; sh.inclina = [(0, -8), (CR, 0), (A4, 7), (8.4, -5), (A9, 0), (A15, 0), (B4, 6), (48.5, -4), (B5, 0), (C4, -9), (C6, 0), (D4, 0), (91.2, 5), (E1, 0), (99, 6), (E3, 0)]; sh.pulos = [(91.15, 92.3, .13, 4)]; sh.folego = [(0, 3), (A5, 1.5), (B4, .02), (48.6, .02), (48.7, 4), (B5, 1), (D1, 2), (E1, 1), (E3, 3)]
def do_shed(t, k, r):
    if t < CR: r['pernas'] = [-84, -80]; r['p'][1] += .015 * S(t * 41)
    if CR <= t < A4: u = suave(t, CR, CR + .5); r['tomba'] = [90 * u, 0, 0, 0, 0, 0]; r['pernas'] = [-30 * (1 - u) + 8 * S(t * 19) * (1 - suave(t, 5.2, 5.6)), 20 * (1 - u) - 8 * S(t * 19) * (1 - suave(t, 5.2, 5.6))]
    if A13 <= t < A15: r['tomba'] = [90, 0, 0, 0, 0, 0]; r['pernas'] = [0, 0]; r['cabeca'] = [0, 0, 0]; r['pecas'].update(fechD=E(1), fechE=E(1), corF=NADA, corA=NADA)
sh.extra = do_shed
ju.vivo = [(0, A4), (A5, A6), (A9, A13), (A15, D3), (D4, E4)]; ju.onde = trk(0, CR - .2, lambda t: (X, 0, cz(t) + 1.38)) + [(CR, (X, 0, 14.5)), (4.9, (X + .8, 0, 14.1)), (A4, (X + .8, 0, 14.0)), (A5, (X + .9, 0, 7.4)), (A6, (X + .9, 0, 7.4)), (A9, (X + .75, 0, 8.6)), (B1 - .01, (X + .75, 0, 8.6)), (B1, (4.8, 0, 22.75)), (C1 - .01, (4.8, 0, 22.75)), (C1, (X, 0, 15.5)), (D1 - .01, (X, 0, 15.5)), (D1, (X + 1.15, 0, 13.0)), (E1 - .01, (X + .62, 0, 13.0))] + trk(E1, E3 + .3, lambda t: (sx(t) + .9, 0, 59.6)) + [(107.8, (sx(E3 + .3) + .7, 0, 59.6)), (999, (sx(E3 + .3) + .7, 0, 59.6))]
ju.giro = [(0, 180), (A5 - .01, 180), (A5, 0), (A9 - .01, 0), (A9, 90), (B1 - .01, 90), (B1, 270), (B5, 270), (50.3, 176), (C1 - .01, 176), (C1, 180), (D1 - .01, 180), (D1, 0), (E1 - .01, 0), (E1, 90), (999, 90)]
ju.olha = [(0, (0, 0)), (A5, (-4, 0)), (A15, (0, 0)), (34.35, (0, 0)), (34.65, (0, 62)), (35.4, (0, 62)), (B1, (0, 0)), (51.8, (14, 0)), (53.4, (4, 0)), (C1, (0, 0)), (58.3, (-16, 0)), (C5, (-4, 0)), (67.3, (0, 12)), (C6, (0, 0)), (70.4, (14, 0)), (71.4, (0, 0)), (D1, (0, 0)), (D4, (0, 0)), (90.0, (0, -48)), (90.9, (0, -48)), (91.2, (-6, 0)), (E1, (4, 0)), (101.8, (0, -30)), (105.6, (0, -34)), (106.8, (0, 0)), (999, (0, 0))]
ju.gestos = [(-1, CR, 'empurra'), (4.5, 5.6, 'cabecao'), (A5, A6, 'apresenta'), (21.0, 22.0, 'toca_e'), (22.8, 25.6, 'ombros'), (27.8, A13, 'grita'), (A15, B1, 'cintura'), (53.0, C1, 'cintura'), (C1, 57.4, 'cintura'), (57.5, 67.1, 'agua'), (67.2, 69.6, 'ombros'), (70.0, 71.0, 'cabecao'), (71.1, D1, 'cintura'), (72.9, D2, 'defende'), (91.0, 92.6, 'cabecao'), (E1, E4, 'empurra')]
ju.espanto = [(0, .5), (CR, 1), (A5, .2), (22.8, .2), (23.2, .8), (A12, .7), (A15, .1), (34.6, .4), (B5, .2), (51.7, 1), (53, .2), (C1, 0), (C5, .5), (69.9, 1), (71.4, .2), (D1, .9), (D4, .5), (91.2, 1), (E1, 0), (107.6, .7)]; ju.bravo = [(0, 0), (22.8, .5), (A12, .3), (C1, .3), (C2, .6), (67.3, .8), (C6, 0)]; ju.feliz = [(.2, 2.3), (9.6, 12.4), (21.6, 22.5), (55.6, 58.0), (91.4, 92.4), (103.8, 106.4)]; ju.triste = [(0, 0), (70.3, 0), (71.0, .8), (D1, 0)]
ju.inclina = [(0, 7), (CR, 0), (A5, -5), (A6, 6), (A9, 0), (A12, 5), (B1, 0), (C1, -8), (C2, 0), (C5, 6), (C6, 0), (D4, 0), (91.2, -5), (E1, 0), (102, -6), (E3, 0)]; ju.pulos = [(91.15, 92.3, .13, 4), (9.8, 10.6, .08, 2)]; ju.folego = [(0, 3), (A5, 1.2), (D1, 2), (E1, 1)]
dc.vivo = [(B1, C1)]; dc.onde = [(0, (9.35, -1.7, 21.65)), (36.1, (9.35, -1.7, 21.65)), (36.45, (9.35, 0, 21.65)), (52.0, (9.35, 0, 21.65)), (52.4, (9.35, -1.75, 21.65)), (999, (9.35, -1.75, 21.65))]; dc.giro = [(0, 90)]; dc.gestos = [(36.2, 37.0, 'apresenta'), (37.0, 38.6, 'mostra_d'), (38.7, 40.2, 'mostra_e'), (42.0, 44.0, 'pensa'), (44.6, 47.2, 'cobra')]; dc.inclina = [(0, 0), (B3, 0), (42.4, 9), (44.0, 9), (45, -6)]; dc.feliz = [(38.9, 40.1), (43.2, 43.9), (46.0, 47.1)]; dc.espanto = [(0, .3), (51.6, .3), (51.8, 1)]; dc.olha = [(0, (0, 0)), (B3, (4, 0)), (44, (4, 14)), (51.4, (0, 10)), (999, (0, 10))]; dc.pulos = [(36.45, 37.0, .10, 2)]
te.vivo = [(D1, D4)]; te.onde = [(0, (X, 0, 48.5)), (73.1, (X, 0, 48.5))] + trk(73.2, 76.7, lambda t: (X + .35 * S((t - 73) * 3.1), 0, 47.9 - 8.6 * (t - 73.2))) + [(77.05, (X, -.3, 16.9)), (77.35, (X, -.62, 16.6)), (999, (X, -.62, 16.6))]; te.giro = [(0, 180)]; te.gestos = [(73.0, 76.7, 'corre2'), (76.75, 77.6, 'cai'), (77.7, 80.6, 'joelho'), (80.7, 999, 'mapa')]; te.triste = [(0, .8)]; te.espanto = [(0, .6), (82, .3)]; te.folego = [(0, 4)]; te.olha = [(0, (0, 0)), (77.3, (24, 0)), (78.2, (-10, 0)), (80.8, (-6, 8)), (999, (-6, 0))]; te.inclina = [(0, 8), (77.4, 10), (80, -6)]
def do_teo(t, k, r):
    if t > 77.0: u = suave(t, 77.0, 77.35); r['pernas'] = [-86 * u, -78 * u]
te.extra = do_teo; ep.ev(0, 'item teo mainhand minecraft:map')
ml.vivo = [(D3, D4)]; ml.onde = [(0, (45.5, 0, -43.0))]; ml.giro = [(0, 0)]; ml.gestos = [(D3 + .2, 999, 'ergue')]; ml.olha = [(0, (0, 0)), (84, (-14, 0)), (999, (-26, 0))]; ml.folego = [(0, 2.4)]
ag.vivo = [(E4, FIM + .2)]; ag.onde = [(0, (-27.5, 16.0, 68.5))]; ag.giro = [(0, 136)]; ag.olha = [(0, (18, -22)), (112.0, (18, -22)), (112.8, (0, 0)), (999, (0, 0))]; ag.gestos = [(111.6, 999, 'radio')]
# ================= objetos
KV = bonecos.carrinho(ep.saida); KV['luz'] = 12; KP = {n['nome']: E(1.28, sx=1.28, sz=1.34) for n in KV['pecas']}
def carro(t, k):
    if t < CR: return parado((X, -60 + .02 * abs(S(t * 31)), cz(t)), 90, KP)
    if t < A4: u = suave(t, CR, CR + .35); return dict(parado((X + .6 * u, -60 + .5 * S(3.14 * u), 13.0), 90 + 70 * u, KP), tomba=[0, 0, 80 * u, 0, 0, 0])
    if E1 <= t < E4: return parado((min(sx(t), sx(t)) - .42 if t < E3 + .3 else sx(E3 + .3) - .62, -60 + .012 * abs(S(t * 17)), 59.6), 0, KP)
ep.objeto('carro', KV, carro)
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def cleb(t, k):
    if A5 <= t < B1: return parado((9.5, -58.0, 2.6), 38, peixe_vivo(t))
    if C1 <= t < D3: su = suave(t, 58.4, 59.2) * (1 - suave(t, 69.6, 70.2)); cs = suave(t, 70.0, 70.5); q = peixe_vivo(t, 1, su); q['peixe'] = E(1 - .45 * cs, ry=q['peixe'][1], rz=q['peixe'][2] + 24 * cs); return parado((2.5, -59.0, 18.5), 190, q)
    if E1 <= t < E4: x = (sx(t) if t < E3 + .3 else sx(E3 + .3) - .2) - .42; return parado((x, -59.72 + .012 * abs(S(t * 17)), 59.6), 100, peixe_vivo(t))
ep.objeto('cleber', CV, cleb)
KO = bonecos.coroa(ep.saida); KO['luz'] = 15; ep.objeto('coroa', KO, lambda t, k: (lambda r: r and parado((r['p'][0], r['p'][1] + 1.01 + .02 * S(t * 2), r['p'][2]), r['giro'], dict(aro=E(1, rz=5 + r['pecas']['peixe'][2]))))(cleb(t, k)) if A5 <= t < B1 else None)
CX = [(x * .62 + (y % 2) * .3, .3 + y * .60, z * .62, 1.25) for y in range(4) for x in range(-2 + y // 2, 3 - (y + 1) // 2) for z in (0, 1)]
caixas(ep, 'pilha', 'minecraft:barrel', CX, CR, A5, (X, -60, 11.6)); caixas(ep, 'pilha2', 'minecraft:melon', [(x * .7, .3 + y * .6, 1.3 + z * .1, 1.0) for y in range(3) for x in range(-2, 3) for z in (0,)], CR, A5, (X, -60, 11.2)); caixas(ep, 'latas', 'minecraft:red_concrete', [(0, .7 + .5 * (i % 5), -1.6 + .3 * (i // 5), .5) for i in range(40)], 2.9, CR + .3, (4.2, -60, 23.5), .9); caixas(ep, 'latas2', 'minecraft:yellow_concrete', [(0, .7 + .5 * (i % 5), -1.6 + .3 * (i // 5), .5) for i in range(40)], 2.2, CR + .3, (-3.4, -60, 28.0), .9)
ep.objeto('chapeu', dict(bonecos.item_solto(ep.saida, 'chapeu', 'minecraft:barrel'), luz=13), lambda t, k: (lambda u: parado((X - .5 - .9 * u, -60, 10.7), 0, dict(g0=peca_em(0, 2.18 + 1.0 * u - 3.3 * u * u if u < 1 else .2, 0, 1.35, 1.35, 1.35, 260 * u, 20, 5 + 90 * u))))(min(1, max(0, (t - 8.5) / .8))) if A4 <= t < A5 else None)
GV = bonecos.galinha(ep.saida); GV['luz'] = 14
def galinha(t, k):
    if not A8 <= t < A9: return None
    b_ = suave(t, 18.7, 18.85) * (1 - suave(t, 19.5, 19.7)); a = abs(S(t * 26)) * 105 * b_; return parado((-4.5, -59.0 + .10 * b_ * abs(S(t * 26)), 12.1), 218, dict(oculos=NADA, asaD=E(1, rz=a), asaE=E(1, rz=-a), pescoco=E(1, ry=ch(t, (A8, 0), (17.9, 0), (18.0, 34), (18.4, 34), (18.5, 0), (19.9, 0), (20.0, -30), (20.4, -30)), rx=6 * S(t * 5))))
ep.objeto('galinha', GV, galinha); caixas(ep, 'papeis', 'minecraft:paper', [(.2 * (i % 4), .1 + .1 * (i // 4), -.2 * (i % 3), .8) for i in range(14)], 18.78, A9, (-5.6, -59, 12.6), .9)
VV = bonecos.vaca(ep.saida); VV['luz'] = 14
def vaca(t, k):
    if A14 <= t < A15: u = min(1, max(0, (t - 29.95) / .5)); q = .10 * math.exp(-max(0, t - 30.45) * 5) * abs(S((t - 30.45) * 14)) if t > 30.45 else 0; return parado((-4.75, -55.4 + (-59.06 + 55.4) * u * u + q, ZB), 340, dict(cab=E(1, rx=ch(t, (31.2, 0), (31.5, -18), (32.4, -18), (32.8, 6)), ry=ch(t, (31.0, 0), (31.4, -30)))))
    if A15 <= t < B1: return parado((X + .1, -60, 5.7), 8, dict(cab=E(1, rx=-14 if 34.2 < t < 34.9 else 4 + 4 * S(t * 7))))
ep.objeto('vaca', VV, vaca); ep.objeto('mapa', dict(bonecos.item_solto(ep.saida, 'mapa', 'minecraft:filled_map'), luz=14), lambda t, k: parado((X, -59.52 + .01 * S(t * 3), 15.98), 0, dict(g0=peca_em(0, 0, 0, .62, .62, .62, -48, 0, 0))) if 80.75 <= t < D3 else None)
PV = bonecos.placa(ep.saida, 'preco', dict(a=[('BISCOITO: 3', '#ffffff', 190), ('AR PURO: 10', '#8fe3ff', 190)]), larg=24, alt=11); PV['luz'] = 13; ep.objeto('preco', PV, lambda t, k: parado((7.92, -59.48, 21.65), 90, {**{f'a{i}': E(1) for i in range(5)}}) if A15 <= t < D1 else None)
QV = bonecos.placa(ep.saida, 'reicle', dict(a=[('CLÉBER', '#ffd84a', 250), ('NÃO TOQUE', '#ff6a5a', 170)]), larg=20, alt=9); QV['luz'] = 14; ep.objeto('reicle', QV, lambda t, k: parado((9.5, -59.42, 5.06), 0, {f'a{i}': E(1) for i in range(5)}) if A4 <= t < B1 or D4 <= t < E1 else None)
ep.objeto('potes', dict(bonecos.item_solto(ep.saida, 'potes', 'minecraft:glass'), luz=14), lambda t, k: parado((8.5, -59, 21.65), 0, {f'g{i}': peca_em(0, .16, -.9 + i * .34, .62, .62, .62, 0, 8 * i, 0) for i in range(3)}) if A15 <= t < D1 else None); ep.objeto('biscos', dict(bonecos.item_solto(ep.saida, 'biscos', 'minecraft:cookie'), luz=14), lambda t, k: parado((8.5, -59, 21.65), 0, {f'g{i}': peca_em(.12 * (-1) ** i, .05 + .055 * i, .75 + .05 * S(i), .8, .8, .8, 90, 0, 40 * i) for i in range(6)}) if A15 <= t < D1 else None)
# fogo na mão, água, pedras
def ms(t): r = sh.quadro(ep, t, int(t * QPS)); return onde_mao(r) if r is not SUMIDO else (0, -100, 0)
mf = lambda t: (lambda q: (q[0], q[1] + .10, q[2]))(ms(t))
fogo(ep, 'mfogo', mf, lambda t: (lambda q: (q, q * 1.45))(ch(t, (51.45, 0), (51.7, .74), (52.3, .40), (53.6, .44), (C1, .36))) if 51.45 < t < C1 else None); ep.ev(51.7, *[f'particula flame {ms_[0] + ep.r.uniform(-.2, .2):.2f} {ms_[1] + .3:.2f} {ms_[2] + ep.r.uniform(-.2, .2):.2f} {ep.r.uniform(-.12, .12):.2f} {ep.r.uniform(.05, .2):.2f} {ep.r.uniform(-.12, .12):.2f}' for ms_ in [(4.7, -58.7, 21.6)] for _ in range(34)])
liga = lambda t: suave(t, 58.3, 60.2) * (1 - suave(t, 69.7, 70.05)) if C2 - .3 <= t < D1 else 0
fitas_de_agua(ep, 'agua', lambda t: (X, -60.1, 15.5), liga, 3, 7.6, 1.4, 1.5, .6, 2.1); aura(ep, 'mar', '#a8ecff', '#2a7cf0', lambda t: (X, -60, 15.5), lambda t: ch(t, (58.3, 0), (59.0, 1.3), (61, .7), (69.6, .7), (70.0, 0)) if 58.3 < t < 70.1 else 0, ondas=[59.0, 60.2], tam=1.0, raios=False); gotas_no_ar(ep, 'gotas', (X, -60, 15.5), (58.8, 70.1), 70, 5.2, 7)
ep.ev(69.95, *[f'particula splash {X + ep.r.uniform(-1.6, 1.6):.2f} {ep.r.uniform(-59.8, -56):.2f} {15.5 + ep.r.uniform(-1.6, 1.6):.2f} {ep.r.uniform(-.4, .4):.2f} .3 {ep.r.uniform(-.4, .4):.2f}' for _ in range(110)])
for k in range(int(70.0 * QPS), int(D1 * QPS), 2): ep.ev(k / QPS, *[f'particula falling_water {X + ep.r.uniform(-.4, .4):.2f} {ep.r.uniform(-59.2, -58.1):.2f} {15.5 + ep.r.uniform(-.3, .3):.2f} 0 0 0' for _ in range(2)])
for k in range(int(59.5 * QPS), int(69.6 * QPS), 3): ep.ev(k / QPS, f'particula falling_water {2.5 + ep.r.uniform(-.25, .25):.2f} {ep.r.uniform(-58.4, -58.15):.2f} {18.5 + ep.r.uniform(-.25, .1):.2f} 0 0 0')
ep.objeto('balde_dagua', dict(bonecos.item_solto(ep.saida, 'balde_dagua', 'minecraft:light_blue_stained_glass'), luz=15), lambda t, k: parado((-4.7, -59.0, ZB), 0, {f'g{i}': peca_em(.9 * S(i * 2.4), 2.4 - 8 * max(0, t - 29.0 - .012 * i) ** 1.6, .5 * S(i * 1.7 + 1), .5, .7, .5, i * 30, t * 90, 0) for i in range(26)}, .6) if 29.0 <= t < 29.75 else None)
for j in range(5): ep.ev(29.32 + j * .06, *[f'particula splash {-4.7 + ep.r.uniform(-1, 1):.2f} -58.9 {ZB + ep.r.uniform(-.6, .6):.2f} {ep.r.uniform(-.3, .3):.2f} .3 {ep.r.uniform(-.3, .3):.2f}' for _ in range(24)])
ep.ev(29.98, *[f'bloco {x} {y} {-45 + z} air' for x in (-6, -5, -4) for y in (-56, -55, -54, -53, -52, -51) for z in (-1, 0, 1)]); ep.fumaca(30.02, -4.7, -56.6, ZB, 30, 'poof', 1.1); ep.fumaca(30.5, -4.7, -59.0, ZB, 26, 'poof', 1.0)
ep.fumaca(CR + .05, X, -59.4, 11.8, 40, 'poof', 1.4); ep.fumaca(CR + .2, X, -59.6, 11.6, 22, 'campfire_cosy_smoke', 1.5); ep.ev(CR, *[f'particula crit {X + ep.r.uniform(-1, 1):.2f} {ep.r.uniform(-59.8, -58):.2f} 12.3 {ep.r.uniform(-.7, .7):.2f} {ep.r.uniform(.1, .6):.2f} {ep.r.uniform(-.8, .1):.2f}' for _ in range(50)])
ep.fumaca(36.15, 9.35, -59.2, 21.65, 14, 'poof', .5); ep.fumaca(77.3, X, -59.8, 16.6, 14, 'poof', .6)
for k in range(int(18.78 * QPS), int(19.5 * QPS)): ep.ev(k / QPS, *[f'particula cloud {-4.7 + ep.r.uniform(-.3, .3):.2f} {ep.r.uniform(-58.8, -58.2):.2f} {12.3 + ep.r.uniform(-.3, .3):.2f} {ep.r.uniform(-.5, .1):.2f} {ep.r.uniform(0, .15):.2f} {ep.r.uniform(-.1, .4):.2f}' for _ in range(2)])
ep.ev(72.85, *[f'bloco {x} {y} 46 air' for x in range(-1, 3) for y in range(-60, -56)], *[f'bloco {x} -58 {z} light[level=14]' for x in (0, 1) for z in (43, 38)]); ep.fumaca(72.9, X, -58.6, 45.4, 40, 'poof', 1.8)
# a muralha se erguendo
for j in range(13): t = D3 + .5 + j * .36; ep.ev(t, *[f'bloco {x} {-60 + j} {-34 + dz} {ep.r.choice(["stone_bricks", "stone_bricks", "cracked_stone_bricks", "cobblestone", "andesite", "mossy_stone_bricks"])}' for x in range(30, 62) for dz in (0, 1) if not (x in (45, 46) and j < 4) and (j < 12 or x % 2)], *[f'bloco {x} {-60 + j + 3} {-35 + dz} stone_bricks' for a in (31, 41, 49, 59) for x in range(a - 1, a + 2) for dz in (0, 1, 2) if j < 13]); ep.fumaca(t, 45.5 + ep.r.uniform(-12, 12), -59 + j, -35.5, 10, 'poof', 3.0)
PD = random.Random(4); PQ = [(PD.uniform(-13, 13), PD.uniform(.5, 9), PD.uniform(-6, 5), PD.uniform(.5, 2.4), PD.uniform(0, 3)) for _ in range(64)]
for nm, it, a, z in (('pedrasA', 'minecraft:cobblestone', 0, 26), ('pedrasB', 'minecraft:stone', 26, 46), ('pedrasC', 'minecraft:mossy_cobblestone', 46, 64)): ep.objeto(nm, dict(bonecos.item_solto(ep.saida, nm, it), luz=11), lambda t, k, a=a, z=z: parado((45.5, -60, -37.5), 0, {f'g{i - a}': peca_em(x, .3 + (h + 3 * S(t * .8 + i) * .2) * suave(t, D3 + .3 + at * .5, D3 + 2.6 + at), zz, s, s, s, t * 25 + i * 40, i * 70 + t * 18, i * 13) for i, (x, h, zz, s, at) in list(enumerate(PQ))[a:z]}) if D3 <= t < D4 else None)
for i in range(3): aura(ep, f'terra{i}', '#ffd9a0', '#a8692e', lambda t, i=i: (45.5, -60, -43), lambda t: ch(t, (D3 + .3, 0), (D3 + 1.4, 1.0), (D4, 1.1)) if D3 < t < D4 and i == 0 else 0, ondas=[D3 + .6, D3 + 2.0, D3 + 3.6] if i == 0 else [], tam=1.1, raios=False)
# poeira na luz, cinza lá fora
for k in range(0, int(E1 * QPS), 2):
    t = k / QPS
    if not (A13 <= t < A15 or D3 <= t < D4): ep.ev(t, f'particula white_ash {ep.r.uniform(-6, 7):.2f} {ep.r.uniform(-59.5, -55):.2f} {(cz(t) if t < CR else 12) + ep.r.uniform(-7, 9):.2f} 0 0 0')
cinza(ep, D3, D4, 45.5, -40, 9, 6, 5); cinza(ep, E1, E4, lambda t: sx(min(t, E3)), 58.6, 10, 5, 5); brasas(ep, E1, E4, -4, 58.6, 14, 6, 1); cinza(ep, E4, FIM + .2, -28, 67.5, 4, 4, 4, (-46, -41))
ep.camadas = dict(cor='', brilho=.5, crf=23, linhas=[[0, .5], [A2, A2 + .5], [CR, CR + .5], [30.45, 30.8], [108.0, 108.6]], clarao=[[CR - .02, .04, .3, .55], [72.85, .08, .9, .5], [58.95, .08, .5, .3]], pretos=[[A13 - .12, A13 + .02, .1, .15], [A15 - .12, A15 + .02, .1, .15], [D3 - .25, D3, .22, .3], [D4 - .2, D4, .18, .25], [E1 - .4, E1, .35, .5], [FIM - .6, FIM + 3.9, .6, .3]],
    cores=[cor_(0, A13, 1.24, 1.10), cor_(A13, A15, 1.45, .55, '|colorbalance=rm=.08:gm=.03:bm=-.05'), cor_(A15, D3, 1.24, 1.10), cor_(D3, D4, 1.24, 1.10), cor_(D4, E1, 1.24, 1.10), cor_(E1, E4, 1.16, 1.12), cor_(E4, 999, 1.2, 1.05)])
# ================= cenário
m = Mundo(212, 2300); r = m.r; F, B_ = m.F, m.B
for z0 in (-70, -30, 10, 50): F(-75, -61, z0, 0, -61, z0 + 39, 'gray_concrete_powder'); F(1, -61, z0, 75, -61, z0 + 39, 'gray_concrete_powder')
for z0 in (-70, -40, -10, 20, 50): [F(x0, y, z0, x0 + 27, y + 15, z0 + 29, 'air') for x0 in (-58, -30, -2, 26) for y in (-60, -44)]
[m.morro(x, z, a, h, 0., 2.) for x, z, a, h in ((-92, -55, 15, 26), (-94, 6, 16, 30), (-90, 96, 15, 26), (94, 62, 15, 32), (92, 0, 14, 26), (-40, 98, 13, 28), (8, 99, 12, 36), (52, 98, 13, 30), (20, -92, 11, 24), (72, -86, 14, 26), (45, -20, 9, 9))]
# mercado
F(-16, -61, -4, 17, -61, 46, 'white_concrete'); [F(x, -61, z, x + 1, -61, z + 1, 'light_gray_concrete') for x in range(-16, 17, 2) for z in range(-4, 46, 2) if (x + z) // 2 % 2]; [B_(r.randint(-15, 16), -61, r.randint(-3, 45), r.choice(['gravel', 'cobblestone', 'cracked_stone_bricks', 'gray_concrete_powder', 'andesite'])) for _ in range(230)]
F(-16, -60, -4, 17, -50, 46, 'light_gray_concrete hollow'); F(-15, -60, -3, 16, -60, 45, 'air')
F(-15, -60, -3, -15, -57, 45, 'bricks'); F(16, -60, -3, 16, -57, 45, 'bricks'); F(-15, -60, -3, 16, -57, -3, 'bricks'); F(-15, -56, -3, 16, -56, -3, 'smooth_quartz'); F(-15, -56, -3, -15, -56, 45, 'smooth_quartz'); F(16, -56, -3, 16, -56, 45, 'smooth_quartz')
for z in range(0, 46, 6): F(-15, -51, z, 16, -51, z, 'polished_blackstone'); [F(x, -60, z, x, -51, z, 'smooth_stone') for x in (-14, 15)]
for x, z, a, c in ((-3, 14, 8, 5), (-11, 6, 5, 4), (4, 27, 5, 6), (-7, 34, 6, 4), (8, 3, 5, 4), (-1, 40, 4, 3), (9, 17, 4, 4)): F(x, -50, z, x + a, -50, z + c, 'air'); [F(x + r.randint(-1, a), -50, z + r.choice([-1, c + 1]), x + r.randint(-1, a), -50, z + r.choice([0, c]), 'air') for _ in range(6)]; [[m.se_ar(x + r.randint(0, a), -51 - i, z + r.choice([-1, c + 1]), 'vine[north=true]') for i in range(1)] for _ in range(5)]
for x in (-5, 6):
    for z in (3, 9, 15, 21, 27, 33, 39): B_(x, -52, z, 'chain'); B_(x, -53, z, 'chain'); B_(x, -54, z, 'lantern[hanging=true]' if r.random() < .75 else 'chain')
PROD = ['red_concrete', 'yellow_concrete', 'lime_concrete', 'orange_concrete', 'light_blue_concrete', 'melon', 'pumpkin', 'barrel', 'hay_block', 'honeycomb_block', 'white_wool', 'pink_concrete', 'beehive', 'dried_kelp_block', 'red_glazed_terracotta', 'air', 'air', 'air', 'air', 'air', 'air']
def prateleira(x, z0, z1):
    F(x, -60, z0, x + 1, -60, z1, 'spruce_planks'); F(x, -58, z0, x + 1, -58, z1, 'spruce_slab[type=top]'); F(x, -56, z0, x + 1, -56, z1, 'spruce_slab[type=top]')
    for z in range(z0, z1 + 1):
        for a in (x, x + 1): B_(a, -59, z, r.choice(PROD)); B_(a, -57, z, r.choice(PROD)); r.random() < .3 and B_(a, -55, z, r.choice(['cobweb', 'potted_dead_bush', 'barrel', 'white_candle[candles=2]']))
    for z in (z0, z1): F(x, -60, z, x + 1, -55, z, 'stripped_spruce_log')
for x, a, z in ((-5, 25, 43), (5, 27, 43), (-10, 17, 43), (10, 28, 43), (-14, 14, 30)): prateleira(x, a, z)
for x, z, q in ((-2, 26, 'cobblestone'), (3, 33, 'gravel'), (-2, 38, 'red_concrete'), (3, 40, 'white_wool'), (-7, 18, 'barrel'), (-8, 19, 'melon'), (-7, 21, 'pumpkin'), (7, 12, 'barrel'), (8, 11, 'hay_block'), (-5, 12, 'barrel'), (-6, 12, 'barrel'), (-6, 13, 'hay_block'), (2, 18, 'barrel'), (12, 14, 'melon'), (13, 15, 'barrel'), (13, 10, 'pumpkin')): B_(x, -60, z, q)
# a casa do Juca
F(-13, -60, -2, -6, -60, 5, 'green_carpet'); F(-12, -60, -1, -7, -60, 4, 'lime_carpet'); B_(-10, -60, 0, 'light_blue_bed[facing=north,part=foot]'); B_(-10, -60, -1, 'light_blue_bed[facing=north,part=head]')
for x, y, z, q in ((-11, -60, -1, 'barrel[facing=up]'), (-11, -59, -1, 'lantern'), (-9, -60, -1, 'bookshelf'), (-9, -59, -1, 'potted_oak_sapling'), (-13, -60, 2, 'spruce_stairs[facing=west]'), (-13, -60, 3, 'spruce_stairs[facing=west]'), (-13, -60, -2, 'bookshelf'), (-13, -59, -2, 'bookshelf'), (-12, -60, -2, 'bookshelf'), (-12, -59, -2, 'candle[candles=3,lit=true]'), (-7, -60, -2, 'chest[facing=south]'), (-6, -60, -2, 'crafting_table'), (-6, -59, -2, 'potted_cornflower'), (-9, -60, 3, 'spruce_slab[type=top]'), (-9, -59, 3, 'cake'), (0, -60, 1, 'campfire[lit=true]'), (-2, -60, 1, 'spruce_stairs[facing=west]'), (2, -60, 1, 'spruce_stairs[facing=east]')): B_(x, y, z, q)
for a, b_ in ((-14, -5), (6, 15)):
    for x in range(a, b_ + 1): B_(x, -56, 5, 'chain[axis=x]'); x % 2 and B_(x, -57, 5, 'lantern[hanging=true]' if x % 4 == 1 or x % 4 == -3 else 'soul_lantern[hanging=true]')
for i, c in enumerate(['red', 'yellow', 'lime', 'light_blue', 'orange', 'pink']): F(-13 + i, -57, -2, -13 + i, -56, -2, f'{c}_wool')
# trono do Cléber
F(6, -60, 0, 13, -60, 5, 'smooth_quartz'); F(7, -60, 1, 12, -60, 4, 'quartz_block'); F(8, -59, 1, 10, -59, 3, 'gold_block'); F(9, -59, 2, 9, -59, 2, 'gold_block'); F(8, -58, 0, 10, -55, 0, 'red_wool'); [F(x, -60, 0, x, -54, 0, 'gold_block') for x in (7, 11)]; F(8, -54, 0, 10, -54, 0, 'gold_block'); F(9, -60, 6, 9, -60, 10, 'red_carpet')
for x in (6, 12): F(x, -59, 1, x + 1, -56, 2, 'glass'); F(x, -59, 1, x + 1, -57, 2, 'water'); F(x, -59, 3, x + 1, -56, 3, 'glass'); F(x - (x == 6), -59, 1, x - (x == 6), -56, 2, 'glass'); F(x + 1 + (x == 12), -59, 1, x + 1 + (x == 12), -56, 2, 'glass'); F(x, -60, 1, x + 1, -60, 2, 'sea_lantern'); F(x, -56, 1, x + 1, -56, 2, 'glass')
B_(11, -59, 4, 'soul_lantern'); F(8, -58, 1, 10, -56, 3, 'air')
# barraca do Deco
F(8, -60, 19, 8, -60, 24, 'barrel[facing=west]'); [F(x, -60, z, x, -57, z, 'spruce_fence') for x in (8, 11) for z in (18, 25)]; [F(7, -56, z, 12, -56, z, 'red_wool' if z % 2 else 'white_wool') for z in range(18, 26)]; [B_(7, -57, z, 'red_wall_banner[facing=west]' if False else 'air') for z in range(18, 26)]
for x, y, z, q in ((12, -60, 19, 'chest[facing=west]'), (12, -60, 21, 'bookshelf'), (12, -59, 21, 'bookshelf'), (12, -60, 23, 'barrel'), (12, -59, 23, 'melon'), (12, -58, 23, 'pumpkin'), (12, -59, 20, 'lantern'), (10, -57, 21, 'lantern[hanging=true]'), (8, -59, 24, 'potted_red_tulip'), (8, -59, 19, 'candle[candles=3,lit=true]'), (13, -60, 25, 'hay_block'), (13, -60, 18, 'barrel')): B_(x, y, z, q)
for x, y, z, l in ((0, -57, 9, 10), (0, -56, 3, 9), (-9, -57, 2, 11), (9, -56, 3, 13), (0, -56, 15, 9), (-3, -57, 12, 9), (5, -57, 21, 11), (10, -58, 22, 9), (0, -57, 22, 8), (0, -57, 29, 8), (0, -57, 36, 8), (0, -57, 42, 9), (2, -57, 18, 9)): m.se_ar(x, y, z, f'light[level={l}]')
F(-1, -60, 46, 2, -57, 46, 'dark_oak_planks'); F(-2, -60, 46, -2, -56, 46, 'polished_blackstone'); F(3, -60, 46, 3, -56, 46, 'polished_blackstone'); F(-1, -56, 46, 2, -56, 46, 'polished_blackstone'); F(-1, -60, 26, 2, -57, 45, 'air')
# quarto do Shed, 97 dias atrás (o mesmo do capítulo 1)
w = -45; F(-7, -61, w - 5, 2, -61, w + 5, 'spruce_planks'); F(-7, -60, w - 5, 2, -56, w + 5, 'white_terracotta hollow'); F(-7, -60, w - 5, 2, -59, w + 5, 'birch_planks hollow'); F(-6, -60, w - 4, 1, -57, w + 4, 'air'); F(-7, -56, w - 5, 2, -56, w + 5, 'dark_oak_planks'); [F(-8, -55 + i, w - 6 + i, 3, -55 + i, w + 6 - i, 'dark_oak_planks') for i in range(5)]
B_(-5, -60, w, 'cyan_bed[facing=west,part=foot]'); B_(-6, -60, w, 'cyan_bed[facing=west,part=head]'); F(-4, -60, w - 1, -1, -60, w + 1, 'light_blue_carpet'); F(-3, -58, w - 5, -2, -58, w - 5, 'air')
for x, y, z, q in ((-6, -60, 2, 'barrel[facing=up]'), (-6, -59, 2, 'potted_dead_bush'), (-6, -60, -2, 'spruce_planks'), (-6, -59, -2, 'candle[candles=2,lit=true]'), (-6, -60, -4, 'bookshelf'), (-6, -59, -4, 'bookshelf'), (-5, -60, -4, 'bookshelf'), (1, -60, 3, 'barrel[facing=up]'), (1, -59, 3, 'candle[candles=2,lit=true]'), (1, -60, -3, 'crafting_table'), (-1, -58, 0, 'light[level=11]'), (-4, -57, 1, 'light[level=10]'), (-3, -57, -2, 'light[level=9]')): B_(x, y, w + z, q)
# campo da fortaleza
F(26, -61, -56, 66, -61, -30, 'coarse_dirt'); m.entulho(28, -54, 64, -31, 700, lambda x, z: abs(x - 45) < 4)
for x, z, h in ((33, -44, 3), (37, -50, 2), (55, -45, 4), (58, -51, 2), (52, -39, 2), (38, -39, 2)): F(x, -60, z, x + 1, -60 + h, z + 1, 'stone'); B_(x, -60, z - 1, 'cobblestone'); B_(x + 2, -60, z, 'andesite')
F(43, -60, -46, 48, -57, -36, 'air')
# rua do pôr do sol
F(-70, -61, 53, 30, -61, 65, 'stone'); m.entulho(-60, 51, 26, 66, 1100, lambda x, z: 56 <= z <= 62); F(-66, -60, 55, 26, -56, 63, 'air')
for x, z, l, p, h, q in ((-34, 39, 12, 12, 22, 'gray_concrete'), (-50, 40, 11, 11, 30, 'stone_bricks'), (-64, 41, 10, 10, 18, 'light_gray_concrete'), (24, 38, 12, 14, 26, 'gray_concrete'), (8, 66, 12, 10, 21, 'stone_bricks'), (-8, 66, 12, 10, 28, 'light_gray_concrete'), (-22, 67, 10, 10, 19, 'gray_concrete'), (-46, 66, 11, 10, 25, 'gray_concrete'), (-62, 66, 11, 10, 31, 'stone_bricks')): m.predio(x, z, l, p, h, q)
F(-33, -60, 66, -23, -45, 76, 'stone_bricks'); F(-33, -44, 66, -23, -28, 76, 'air'); [B_(x, -44, 76, r.choice(['stone_brick_slab', 'cobblestone_wall', 'stone_bricks'])) for x in range(-33, -22)]; [B_(-23, -44, z, r.choice(['stone_brick_slab', 'cobblestone_wall'])) for z in range(68, 77)]; B_(-31, -43, 74, 'soul_lantern'); B_(-31, -44, 74, 'cobblestone_wall'); B_(-29, -42, 66, 'light[level=11]')
for x in (12, 0, -13, -27, -42, -56): [(F(x, -60, z, x, -57, z, 'polished_blackstone_wall'), B_(x, -56, z, 'soul_lantern' if (z + x) % 3 else 'lantern')) for z in (54, 64)]
for x, z in ((6, 54), (-8, 64), (-20, 54), (-34, 64)): B_(x, -60, z, 'netherrack'); B_(x, -59, z, 'fire')
ep.cenario = m.fim()
# ================= som
s_.vento(.003); J, T_, CO_, B, sino = s_.J, s_.T, s_.C, s_.B, s_.sino
B(0, 1.0, 46, 1.4); [J('minecart/base', .05 + i * 1.4, .16) for i in range(3)]; s_.perseguicao(0, CR - .1, .4); s_.passos(.1, CR, .2094, .12); vupt(som, 2.2, .08); [J(f'random/glass{1 + i % 3}', 2.25 + i * .17, .05) for i in range(6)]
J('random/explode2', CR, .30); J('mob/zombie/woodbreak', CR + .03, .32); B(CR, 1.4, 42, 1.8); [J(f'dig/wood{1 + i % 4}', CR + .35 + i * .16, .16 - i * .012) for i in range(9)]; sino(5.9, (1568, 1760), .03, 5); J('dig/wood1', 9.25, .2); [sino(5.2 + i * .28, (2093 + 200 * (i % 2),), .02, 12, .3) for i in range(4)]
alegre(som, A5, A8 - .2, .05, .21, 262, .25); sino(9.6, (784, 988, 1175), .06, 3); J('mob/chicken/say1', 17.9, .10); s_.suspense(A8, A9, .03); vupt(som, 18.75, .12, 200, 1800, .8); [J('mob/chicken/hurt1', 18.8, .08), J('mob/chicken/say2', 20.0, .10)]
J('random/successful_hit', 21.35, .22); B(21.38, .5, 70, .5); sino(21.42, (1175, 1568, 1976), .06, 4); alegre(som, 21.6, 27.6, .032, .25, 220); arranha(som, 27.6) if False else None
J('item/bucket/empty1', 29.05, .3); J('random/splash', 29.35, .3); J('mob/zombie/woodbreak', 29.98, .3); vupt(som, 29.95, .07, 300, 1500, .5); J('mob/cow/hurt1', 30.45, .2); B(30.47, 1.0, 50, 1.2); J('mob/cow/say2', 31.4, .20); [T_(28.95, .3, 70)]; doce(som, 31.4, 33.2, .02); J('mob/cow/say1', 34.2, .18); sino(34.9, (392, 370), .05, 4)
J('random/pop', 36.12, .2); J('block/barrel/open1', 36.1, .2); alegre(som, 36.4, 47.0, .045, .2, 294, .3, (0, 3, 7, 3, 8, 7, 3, None, 5, 8, 12, 8, 7, 5, 3, 2)); J('random/orb', 39.9, .10); J('random/orb', 46.8, .14); arranha(som, 47.05); [T_(47.4 + i * .3, .3 + .04 * i, 50) for i in range(4)]; J('random/breath', 48.65, .3)
s_.suspense(49.4, 51.5, .05); J('fire/ignite', 51.5, .3); J('mob/ghast/fireball4', 51.62, .16); B(51.68, .8, 50, 1.0); [J('fire/fire', 51.9 + i * 1.3, .07) for i in range(2)]; J('random/pop', 52.3, .12)
sino(54.6, (523, 659, 784), .05, 3); alegre(som, 54.8, 58.0, .035, .22, 247); J('block/conduit/activate', 58.3, .24); s_.soco(59.0, .9, 44); CO_(58.4, 7.0, [nota(q) for q in (0, 7, 12, 16, 19, 24)], .18, 1.0, 2400); s_.tema(58.9, .30, .05, (12, 16, 19, 24, 28, 24, 19, 16, 12, 16, 19, 24, 31, 28, 24, 19), 12, ((0, 7, 16), (5, 12, 21), (7, 14, 23), (0, 7, 16))); J('ambient/underwater/underwater_ambience', 59, .05); [J('liquid/swim1', 59.4 + i * 1.7, .10) for i in range(4)]
[T_(62.6 + i * .17, .22, 90) for i in range(15)]; [J('random/drink', 63 + i * .7, .07) for i in range(3)]; sino(65.3, (392, 415), .04, 4); CO_(65.2, 4.4, [nota(q) for q in (0, 7, 12)], .07, .4, 1200); J('random/splash', 69.95, .36); B(69.95, .9, 48, 1.4); [J(f'liquid/splash', 70.1, .2)] ; arranha(som, 70.6); [J('ambient/underwater/enter2', 70.0, .10)]
J('mob/zombie/woodbreak', 72.83, .34); J('random/explode3', 72.85, .2); B(72.85, 1.5, 38, 2.0); s_.suspense(73, 78.0, .08); s_.passos(73.2, 76.8, .2094, .12); [T_(73.4 + i * .5, .36, 52) for i in range(7)]; B(77.1, .7, 52, 1.0); J('damage/fallbig', 77.1, .2); s_.suspense(78.2, D3, .05)
CO_(D3, 7.0, [nota(q - 12) for q in (0, 7, 12, 15, 19)], .22, 1.6, 1900); s_.tema(83.0, .42, .05); [J(f'dig/stone{1 + i % 4}', D3 + .5 + i * .36, .20) for i in range(13)]; [T_(D3 + .5 + i * .36, .6, 44) for i in range(13)]; J('ambient/nether/basalt_deltas/long_debris1', D3 + .6, .22); J('ambient/nether/basalt_deltas/long_debris2', D3 + 3.2, .22); B(87.6, 1.2, 38, 1.8)
sino(90.2, (587,), .04, 4); sino(90.7, (698,), .04, 4); s_.soco(91.2, .6, 46); alegre(som, 91.3, 93.3, .06, .16, 330, .4)
CO_(E1, 8.0, [nota(q) for q in (-5, 2, 7, 11, 14)], .12, 2.0, 1500); s_.tema(E1 + .3, .56, .045, (7, 11, 14, 19, 18, 14, 11, 7, 9, 11, 14, 16, 14, 11, 9, 7), 12, ((-5, 2, 11), (-8, 4, 11), (0, 7, 16), (2, 9, 14))); s_.passos(E1, E3 + .2, .42, .07, 'gravel'); [J('minecart/base', E1 + i * 2.6, .035) for i in range(5)]; J('random/fuse', 107.0, .06); arranha(som, 107.1); s_.passos(108.1, E4, .2094, .15, 'gravel'); s_.perseguicao(108.0, E4 - .2, .3); J('liquid/swim2', 109.2, .06)
CO_(E4, 4.2, [nota(q - 24) for q in (0, 6, 7, 13)], .22, 1.0, 700); J('ambient/nether/soulsand_valley/whisper3', E4 + .2, .12); J('random/click', 111.6, .10); [som.por(passa(som.g.normal(0, 1, int(.4 * SR)), 'band', [900, 3400]) * .02, 111.8 + i * .55, 1, .2) for i in range(4)]; s_.soco(FIM + .5, 1.1, 40)
fecha_capitulo(ep, F_, [(FIM + .4, FIM + 3.7, 'CAPÍTULO 3', 74, 470, '#ffb03a'), (FIM + .7, FIM + 3.7, 'O FOGO', 150, 590, '#ffffff')])
