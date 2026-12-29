"""O mundo acabou, e a gente controla os elementos · capítulo 5: o treino"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from capitulo import *
ep = Episodio('elementos', sys.argv[1], 102.0, 75); som = ep.som; s_ = Trilha(ep); pl = ep.plano; X = .5
F_ = [('shed', .25, 's5', 0, 3.1), ('deco', 3.7, 'd5', 0, 9), ('shed', 6.6, 's5', 4.1, 5.4), ('mel', 8.3, 'm5', 0, 4.4), ('juca', 18.4, 'j5', 0, 2.15), ('mel', 21.0, 'm5', 6.76, 9.35), ('mel', 26.8, 'm5', 10.4, 11.55), ('juca', 29.0, 'j5', 3.47, 5.7), ('juca', 36.6, 'j5', 7.05, 8.5), ('shed', 39.0, 's5', 6.16, 9.1), ('mel', 45.8, 'm5', 12.66, 15.36), ('juca', 64.6, 'j5', 9.7, 12.7), ('shed', 69.2, 's5', 9.96, 14.0), ('shed', 88.4, 's5', 14.6, 15.7), ('juca', 89.7, 'j5', 13.85, 14.95)]
for f in F_: ep.fala(*f[:5], .13, .2)
B2, B3, B4, S1, S2, S3, S4, S5, S6, A1, A2, A3, A4, A5, A6, W1, W2, W3, W4, D1, D2, D3, D4, T1, T2, T3, T4, G1, FIM = 2.85, 6.4, 8.0, 12.7, 15.0, 18.2, 20.8, 23.35, 26.2, 28.4, 32.4, 34.2, 36.3, 42.2, 45.5, 48.6, 50.4, 54.9, 58.6, 62.4, 68.6, 74.0, 77.6, 80.6, 84.6, 86.8, 91.4, 93.6, 97.4
trk = lambda a, z, f, p=.1: [(a + i * p, f(a + i * p)) for i in range(int((z - a) / p) + 2)]
ep.hora = [(0, 25600), (D1 - .01, 26400), (D1, 14600), (99, 14900)]
# ================= câmera
pl(0, B2, [(0, (-1.5, -58.5, 13.9)), (B2, (-1.2, -58.5, 13.6))], [(0, (.55, -58.62, 12.2)), (B2, (.5, -58.55, 12.2))], [(0, 52), (B2, 40)], .5)
pl(B2, B3, [(B2, (-2.5, -58.6, 10.8)), (B3, (-2.7, -58.2, 11.4))], [(B2, (.6, -58.5, 14.2)), (4.4, (.6, -58.5, 15.6)), (B3, (.8, -58.7, 15.8))], [(B2, 62), (B3, 52)], 1.2)
pl(B3, B4, [(B3, (.9, -58.4, 13.6)), (B4, (.8, -58.42, 13.3))], (.5, -58.42, 11.6), [(B3, 52), (B4, 44)], .6)
pl(B4, S1, [(B4, (X + .15, -58.4, 13.7)), (9.6, (X + .1, -58.45, 13.9)), (S1, (X + .1, -58.45, 14.2))], (X, -58.5, 17.0), [(B4, 58), (9.6, 54), (S1, 46)], .5)
pl(S1, S2, [(S1, (-1.8, -58.9, 4.9)), (S2, (-2.0, -58.4, 4.5))], [(S1, (.6, -58.6, 10.5)), (S2, (1, -55, 14))], [(S1, 60), (S2, 70)], .9)
pl(S2, S3, trk(S2, S3, lambda t: (-2.6, -58.0 + 13.6 * suave(t, S2 + .1, 17.9), 10.5 + 8.5 * suave(t, S2, 18.0))), trk(S2, S3, lambda t: (1.0, -58.8 + 13.8 * suave(t, S2 + .1, 17.9), 9.2 + 13.0 * suave(t, S2, 18.0))), [(S2, 62), (S3, 54)], .7)
pl(S3, S4, [(S3, (2.9, -43.6, 20.2)), (S4, (3.4, -42.8, 19.4))], (1.0, -43.6, 22.5), [(S3, 58), (S4, 64)], .6)
pl(S4, S5, [(S4, (X + .9, -58.5, 5.1)), (S5, (X + .6, -58.45, 5.5))], (X, -58.42, 7.0), [(S4, 48), (S5, 38)], .5)
pl(S5, S6, [(S5, (3.7, -44.3, 20.3)), (24.55, (3.4, -44.2, 20.5)), (24.56, (4.6, -57.6, 17.2)), (S6, (4.2, -57.9, 17.8))], [(S5, (1.0, -43.8, 22.5)), (24.55, (1.0, -43.8, 22.5)), (24.56, (1.0, -57.6, 22.6)), (S6, (1.0, -58.4, 22.6))], [(S5, 54), (24.55, 46), (24.56, 62), (S6, 52)], .7)
pl(S6, A1, [(S6, (X + .8, -58.55, 5.3)), (A1, (X + .7, -58.5, 5.5))], (X, -58.42, 7.0), [(S6, 46), (A1, 40)], .4)
pl(A1, A2, [(A1, (9.6, -59.0, 13.5)), (A2, (9.1, -58.95, 13.9))], (6.6, -58.4, 14.9), [(A1, 58), (A2, 48)], .5)
pl(A2, A3, [(A2, (6.9, -58.9, 12.4)), (A3, (7.2, -59.0, 12.8))], [(A2, (8.6, -57.6, 15)), (33.0, (8.6, -57.6, 15)), (33.35, (8.6, -59.8, 15)), (A3, (8.6, -59.8, 15))], [(A2, 46), (A3, 40)], .4)
pl(A3, A4, [(A3, (5.3, -58.5, 15.3)), (A4, (5.4, -58.55, 15.7))], (5.5, -58.6, 17.5), [(A3, 48), (A4, 38)], .3)
pl(A4, A5, [(A4, (8.4, -58.4, 13.9)), (38.4, (8.2, -58.4, 14.0)), (38.5, (1.6, -58.4, 14.7)), (A5, (1.4, -58.4, 14.9))], [(A4, (6.6, -58.42, 14.9)), (38.4, (6.6, -58.42, 14.9)), (38.5, (3.9, -58.55, 16.6)), (A5, (3.7, -58.55, 16.5))], [(A4, 46), (38.4, 42), (38.5, 54), (A5, 48)], .5)
pl(A5, A6, [(A5, (9.8, -57.6, 11.6)), (A6, (9.4, -57.4, 11.3))], [(A5, (5.6, -58.9, 15.2)), (A6, (5.4, -58.9, 15.2))], [(A5, 56), (A6, 50)], .4)
pl(A6, W1, [(A6, (5.7, -58.45, 13.7)), (W1, (5.45, -58.45, 13.6))], (4.0, -58.42, 13.4), [(A6, 50), (W1, 42)], .4)
pl(W1, W2, [(W1, (3.3, -58.6, 14.2)), (W2, (3.25, -58.62, 14.6))], (3.0, -58.72, 16.0), [(W1, 46), (W2, 32)], .3)
pl(W2, W3, [(W2, (4.6, -59.2, 7.4)), (W3, (4.4, -58.9, 6.8))], [(W2, (4.8, -58.2, 14)), (52.4, (4.8, -56.4, 16)), (W3, (4.8, -58.0, 14))], [(W2, 60), (52.4, 74), (W3, 62)], .9)
pl(W3, W4, [(W3, (4.4, -58.6, 9.4)), (W4, (4.9, -58.55, 9.9))], (4.9, -58.6, 14.4), [(W3, 56), (W4, 50)], .4)
pl(W4, D1, [(W4, (6.4, -58.5, 11.6)), (D1, (6.9, -58.5, 11.3))], trk(W4, D1, lambda t: (6.2 + .9 * max(0, t - 60.2), -58.45, 14.9 - .4 * max(0, t - 60.2))), [(W4, 44), (D1, 50)], .5)
pl(D1, D2, [(D1, (X + 2.6, -44.6, -4.6)), (D2, (X + 2.0, -44.3, -3.4))], [(D1, (1.2, -44.2, .5)), (D2, (1.3, -44.0, .5))], [(D1, 54), (D2, 44)], .3)
pl(D2, D3, [(D2, (.5, -43.95, -2.4)), (D3, (.35, -43.9, -2.1))], [(D2, (-.2, -43.95, .5)), (D3, (-.25, -43.92, .5))], [(D2, 50), (D3, 42)], .3)
pl(D3, D4, [(D3, (X + .15, -44.1, -3.0)), (D4, (X + .15, -44.0, -2.7))], (X + .15, -44.1, .5), [(D3, 56), (D4, 52)], .3)
pl(D4, T1, [(D4, (X + .1, -43.9, 4.4)), (T1, (X + .1, -43.6, 5.2))], [(D4, (X, -43.4, -6)), (T1, (X, -41.6, -6))], [(D4, 60), (T1, 66)], .3)
pl(T1, T2, [(T1, (2.6, -43.0, -3.0)), (T2, (3.0, -42.6, -3.8))], [(T1, (-4.0, -42.6, 14)), (T2, (-4.0, -41.0, 14))], [(T1, 62), (T2, 72)], 1.0)
pl(T2, T3, [(T2, (3.0, -44.35, -1.5)), (T3, (3.2, -44.35, -1.2))], (4.1, -44.55, .6), [(T2, 46), (T3, 36)], .4)
pl(T3, T4, [(T3, (X + .1, -43.6, -2.5)), (T4, (X + .1, -43.55, -2.1))], (X + .15, -43.6, .6), [(T3, 56), (T4, 50)], .4)
pl(T4, G1, [(T4, (2.9, -44.35, -1.6)), (G1, (3.0, -44.35, -1.4))], (4.1, -44.55, .6), [(T4, 40), (G1, 34)], .4)
pl(G1, FIM + .3, [(G1, (X - 4.6, -59.2, -4.8)), (FIM + .3, (X - 3.6, -58.9, -4.4))], [(G1, (X + .4, -58.3, -12.5)), (FIM + .3, (X + .2, -58.4, -10))], [(G1, 62), (FIM + .3, 56)], .5)
pl(FIM + .3, 999, (0, 40, 20), (0, 60, 21), 60, .1)
for q in ((2.95, 1.8, 3), (23.45, 1.2, 4), (25.5, 1.6, 4), (51.0, .8, .7), (54.2, 2.4, 2.4), (81.4, .9, .5), (91.0, 1.2, 4)): ep.tremor(*q)
# ================= elenco
sh, ju, ml, te, dc, ir = elenco(ep, 'shed', 'juca', 'mel', 'teo', 'deco', 'iris'); T15 = 15 - .62
GESTOS.update(maos_colo=lambda t: ([-46 + 2 * S(t * 2), -18, 0], [-46 + 2 * S(t * 2 + .5), 18, 0]), apoia=lambda t: ([22, 0, 26], [22, 0, -26]), dedo=lambda t: ([-82 + 1.5 * S(t * 9), -4, 0], [-10, 0, -8]), espirra=lambda t: ([-30 - 60 * suave(t, .2, 1.4) + 70 * suave(t, 1.42, 1.5), 0, 20], [-30 - 60 * suave(t, .2, 1.4) + 70 * suave(t, 1.42, 1.5), 0, -20]), onda_g=lambda t: ([-40 - 110 * suave(t, .2, 1.3) + 74 * suave(t, 2.0, 2.2), 0, 14], [-40 - 110 * suave(t, .2, 1.3) + 74 * suave(t, 2.0, 2.2), 0, -14]), risada=lambda t: ([-44 + 6 * S(t * 16), -26, 0], [-44 + 6 * S(t * 16), 26, 0]))
sh.vivo = [(0, S1), (S1, S2), (A1, W1), (W2, W4), (D2 - .01, T2), (T3, T4)]; sh.onde = [(0, (.5, 0, 11.6)), (B4 - .01, (.5, 0, 11.6)), (B4, (-1.1, 0, 13.6)), (S1 - .01, (-1.1, 0, 13.6)), (S1, (-1.8, 0, 9.6)), (S2, (-1.8, 0, 9.6)), (A1, (3.9, 0, 16.9)), (38.4, (3.9, 0, 16.9)), (A5 - .01, (3.4, 0, 16.5)), (A5, (3.0, 0, 16.8)), (W1, (3.0, 0, 16.8)), (W2, (3.3, 0, 13.6)), (W4, (3.3, 0, 13.6)), (D2 - .02, (3.3, 0, 13.6)), (D2 - .01, (-.35, T15, .55)), (T3 - .01, (-.35, T15, .55)), (T3, (-.35, 15, .7)), (999, (-.35, 15, .7))]
sh.giro = [(0, 0), (S1 - .01, 0), (S1, 300), (A1, 300), (38.5, 300), (A5, 280), (W2 - .01, 280), (W2, 180), (D2 - .02, 180), (999, 180)]; sh.olha = [(0, (14, 0)), (2.8, (14, 0)), (3.1, (-10, 0)), (B3, (0, 0)), (B4, (0, 0)), (S1, (-6, 0)), (S2, (-40, 0)), (A1, (0, 0)), (38.6, (24, 10)), (39.6, (0, 0)), (A5, (0, 0)), (44, (0, 30)), (W1, (0, 0)), (W2, (0, 0)), (51.4, (0, 60)), (52.6, (-30, 60)), (54.2, (0, 0)), (56, (0, 26)), (D2, (0, 34)), (69, (0, 38)), (72.2, (0, 38)), (D3, (0, 40)), (D4, (-14, 0)), (T1, (-14, 0)), (81.2, (-6, 0)), (81.8, (0, 110)), (T2, (0, 110)), (T3, (6, 50)), (87.4, (6, 50)), (87.8, (0, 40)), (999, (0, 40))]
sh.gestos = [(0, 3.4, 'dedo'), (3.45, 5.4, 'cai'), (B3 + .1, B4 - .1, 'boca_tapada'), (S1, S2, 'cintura'), (A1, 38.3, 'cruza'), (38.6, A6 + 3, 'segura_b'), (52.0, 54.6, 'cai'), (W3, W4, 'risada'), (D2 - .02, 74.4, 'apoia'), (75.0, 76.2, 'toca_e'), (76.4, T2, 'apoia'), (T3, T4, 'solto')]; sh.espanto = [(0, .4), (2.8, .5), (3.0, 1), (B4, .4), (S1, .3), (S2, .8), (A1, .1), (W2, .3), (52, 1), (W3, .2), (D2 - .02, .1), (81.4, .2), (81.9, 1), (T3, .5), (999, .4)]; sh.triste = [(0, 0), (B3, .8), (B4, 0), (D2 - .02, .4), (D3, 0)]; sh.feliz = [(33.2, 34.0), (W3 + .1, W4), (73.2, 74.0), (75.4, 77.4)]; sh.pulos = [(55.2, 57.6, .06, 7)]; sh.folego = [(0, 1.4), (B2, 3), (B4, 1)]; sh.inclina = [(0, 5), (B2, 0), (69, 6), (T3, 0)]
def senta_wall(t, r, f): r['pernas'] = [-78 + 9 * S(t * 1.6 + f), -78 + 9 * S(t * 1.6 + f + 2.4)]
sh.extra = lambda t, k, r: senta_wall(t, r, 0) if D2 - .02 <= t < T3 - .005 else None
yj = lambda t: linha(t, (15.2, 0), (17.9, 14.95), (99, 14.95)); zj = lambda t: linha(t, (S1, 6.4), (15.2, 7.9), (17.9, 22.5), (99, 22.5))
ju.vivo = [(B4, S4), (S5, S6), (A1, A3), (A4, W1), (W2, T2), (T3, T4)]; ju.onde = [(0, (2.1, 0, 13.6)), (S1 - .01, (2.1, 0, 13.6))] + trk(S1, 17.9, lambda t: (1.0, yj(t), zj(t))) + [(18.1, (1.0, 14.98, 22.5)), (24.65, (1.0, 14.98, 22.5))] + trk(24.7, 25.4, lambda t: (1.0, max(.85, 14.98 - 28 * (t - 24.65) ** 2), 22.5), .05) + [(25.5, (1.0, .85, 22.5)), (S6, (1.0, .85, 22.5)), (A1, (6.7, 0, 14.9)), (60.2, (6.7, 0, 14.9))] + trk(60.3, D1 - .1, lambda t: (6.7 + .9 * (t - 60.2), 0, 14.9 - .4 * (t - 60.2))) + [(D1 - .01, (8.6, 0, 14.0)), (D1, (1.6, T15, .55)), (T3 - .01, (1.6, T15, .55)), (T3, (1.45, 15, .7)), (999, (1.45, 15, .7))]
ju.giro = [(0, 0), (S3 - .01, 0), (S3, 200), (S5, 215), (A1 - .01, 215), (A1, 270), (W2 - .01, 270), (W2, 180), (W4 - .01, 200), (W4, 200), (60.0, 200), (60.4, 296), (D1 - .01, 296), (D1, 180), (999, 180)]; ju.olha = [(0, (0, 0)), (S1, (0, 0)), (S3, (0, 0)), (S5, (0, 0)), (23.7, (0, 0)), (23.9, (44, 0)), (24.2, (44, 0)), (24.4, (0, 0)), (A1, (0, 0)), (31.4, (-20, 0)), (32.8, (-20, 0)), (33.4, (40, 0)), (A4, (0, 10)), (38.4, (0, -20)), (A5, (0, 0)), (44.4, (-10, 0)), (A6, (0, 0)), (W2, (0, 0)), (51.6, (0, -50)), (52.8, (-30, -50)), (54.4, (0, 0)), (W4, (0, 0)), (59.4, (0, 0)), (60.0, (22, 0)), (D1, (24, 0)), (64.4, (24, 0)), (66.4, (6, -10)), (D2, (16, 0)), (72.6, (6, -36)), (D3, (0, -38)), (D4, (-14, 0)), (T1, (-10, 0)), (81.2, (-6, 0)), (81.9, (0, -110)), (T2, (0, -110)), (T3, (6, 62)), (88.9, (6, 62)), (89.3, (0, -30)), (999, (0, -30))]
ju.gestos = [(8.6, 12, 'cintura'), (S1, 17.8, 'corre2'), (S3, S4, 'comemora'), (S5, 24.5, 'solto'), (24.6, S6, 'queda'), (A1, A2 + 1.4, 'onda_g'), (A4 + .1, 38.2, 'ombros'), (A5, 44.9, 'onda_g'), (52.0, 54.6, 'cai'), (W3, W4 + 1.0, 'risada'), (D1, 74.4, 'maos_colo'), (75.0, 76.2, 'toca_d'), (76.4, T2, 'apoia'), (T3, T4, 'solto')]
ju.espanto = [(0, .1), (S3, .2), (S5, .3), (24.0, 1), (S6, 0), (A1, 0), (33.6, .8), (A4, .2), (44.6, .8), (W2, .3), (52, 1), (W3, .1), (D1, 0), (81.4, .2), (82, 1), (T3, .5), (999, .5)]; ju.bravo = [(0, 0), (A1, .9), (33.4, .9), (33.6, 0), (A5, 1), (44.4, 1), (44.7, 0)]; ju.feliz = [(10, 12), (S3 + .2, S4), (W3 + .1, 59.0), (73.0, 74.0), (75.4, 77.4)]; ju.triste = [(0, 0), (A6, .4), (W2, 0), (59.2, 0), (60.0, 1), (D1, 1), (72.4, .7), (73, 0)]; ju.inclina = [(0, 0), (S3, 0), (A1, -7), (33.4, 0), (A4, 6), (A5, -7), (A6, 0), (D1, 6), (D3, 0)]; ju.pulos = [(18.4, 20.4, .12, 5), (55.2, 57.4, .06, 6)]; ju.folego = [(0, 1), (S3, 2.4), (A1, 2), (A6, 1)]
def do_juca(t, k, r):
    if D1 <= t < T3 - .005: senta_wall(t, r, 1.3)
    if S5 <= t < 24.65: r['pernas'] = [0, 0]
    if 24.65 <= t < 25.45: r['tomba'] = [70 * suave(t, 24.65, 25.2), 0, 0, 0, 0, 0]; r['pernas'] = [30 * S(t * 30), -30 * S(t * 30)]
    if 25.45 <= t < S6: r['tomba'] = [84, 0, 0, 0, .1, 0]; r['pernas'] = [-20 + 14 * S(t * 7), -6]
ju.extra = do_juca
ml.vivo = [(B4, S3), (S4, S5), (S6, A1), (A5, W1), (W2, W4)]; ml.onde = [(0, (X, 0, 17.0)), (S1 - .01, (X, 0, 17.0)), (S1, (3.6, 0, 8.2)), (S4 - .01, (3.6, 0, 8.2)), (S4, (X, 0, 7.0)), (A1, (X, 0, 7.0)), (A5, (4.0, 0, 13.4)), (W2, (4.9, 0, 13.2)), (999, (4.9, 0, 13.2))]; ml.giro = [(0, 180), (S1 - .01, 180), (S1, 30), (S4 - .01, 30), (S4, 180), (A1, 180), (A5, 290), (W2 - .01, 290), (W2, 180), (999, 180)]
ml.olha = [(0, (0, 0)), (9.4, (0, -20)), (10.4, (0, 20)), (11, (4, 0)), (S1, (0, 0)), (S2, (-30, 0)), (S4, (-14, 0)), (22.0, (-28, 0)), (22.6, (-28, 0)), (22.95, (34, 0)), (S5, (20, 0)), (S6, (-24, 0)), (27.6, (14, 18)), (A5, (0, 0)), (A6, (0, 0)), (W2, (0, 0)), (51.4, (0, -40)), (52.8, (-34, 0)), (54.2, (0, 0)), (57, (0, 20)), (999, (0, 0))]; ml.gestos = [(8.2, 10.6, 'cintura'), (10.7, 12.4, 'manda'), (S1, S3, 'ergue'), (21.5, S5, 'espirra'), (S6, A1, 'dedinhos'), (A6, W1, 'mao_peito'), (52.0, 54.6, 'cai'), (W3, W4, 'risada')]
ml.bravo = [(0, .6), (12, .5), (S1, .3), (S4, 0)]; ml.espanto = [(0, 0), (S4, .3), (22.6, .5), (S5, .1), (S6, .7), (A5, .2), (52, 1), (W3, .1)]; ml.triste = [(0, 0), (S6, .7), (A1, 0), (A6, .7), (W1, 0)]; ml.feliz = [(22.3, S5), (W3 + .1, W4)]; ml.cor = [(0, 0), (27.0, 0), (27.6, .8), (A1, 0)]; ml.pulos = [(55.1, 57.8, .06, 8)]; ml.folego = [(0, 1), (S1, 2)]
# Deco: cabelo em chamas, depois preto de fumaça
dq = lambda t: .9 * math.sin((t - 3.5) * 7.5); dc.vivo = [(0, B3 + 1.2), (W3, W4)]; dc.onde = [(0, (.5, 0, 15.6)), (3.4, (.5, 0, 15.6))] + trk(3.5, 8.0, lambda t: (.8 + dq(t), 0, 15.9 + .7 * math.cos((t - 3.5) * 7.5)), .1) + [(W3 - .01, (6.0, 0, 16)), (W3, (6.3, 0, 16.0)), (999, (6.3, 0, 16.0))]; dc.giro = [(0, 180), (3.4, 180)] + trk(3.5, 8.0, lambda t: 180 + 40 * S((t - 3.5) * 7.5), .1) + [(W3, 170)]; dc.gestos = [(0, 3.1, 'cruza'), (3.3, 8, 'cabecao'), (W3, W4, 'risada')]; dc.espanto = [(0, .1), (2.9, .2), (3.1, 1), (W3, 0)]; dc.feliz = [(W3 + .1, W4)]; dc.pulos = [(3.3, 8, .10, 14), (55.2, 57.6, .06, 7)]
def mds(t): r = dc.quadro(ep, t, int(t * QPS)); return (r['p'][0], r['p'][1] + 1.92, r['p'][2]) if r is not SUMIDO else (0, -100, 0)
fogo(ep, 'cabelo', mds, lambda t: (lambda q: (.62 * q, .95 * q))(suave(t, 3.0, 3.2)) if 3.0 < t < 7.6 else None)
te.vivo = [(B4, S1), (W3, W4)]; te.onde = [(0, (3.6, 0, 19.4)), (W3 - .01, (3.6, 0, 19.4)), (W3, (1.9, 0, 15.8)), (999, (1.9, 0, 15.8))]; te.giro = [(0, 170)]; te.gestos = [(B4, S1, 'cintura'), (W3, W4, 'risada')]; te.feliz = [(W3 + .1, W4)]; te.pulos = [(55.3, 57.4, .06, 6)]
# soldados cercando
ir.vivo = [(G1, FIM + .3)]; ir.onde = [(0, (X, 0, -11.0)), (G1, (X, 0, -12.4)), (FIM, (X, 0, -9.6))]; ir.giro = [(0, 0)]; ir.gestos = [(G1, 999, 'manda')]; ir.bravo = [(0, 1)]; ir.olha = [(0, (-30, 0))]
SO = bonecos.gente(ep.saida, SK / 'soldado.png', 'soldado')
for i in range(11): x = -11 + i * 2.3 + (.6 if i % 2 else 0); z = -13.8 - 1.6 * (i % 2) - .12 * abs(i - 5) ** 1.5; q = ep.ator(f'sol{i}', dict(SO), fase=i * .37); q.visual['luz'] = 11; q.vivo = [(G1, FIM + .3)]; q.onde = [(0, (x, 0, z)), (G1, (x, 0, z)), (FIM, (x * .9, 0, z + 2.8))]; q.giro = [(0, 0)]; q.gestos = [(G1, 999, 'segura')]; q.sem_piscar = [(0, 999)]; q.olha = [(0, (-20, 0))]; ep.ev(G1 - .1, f'item sol{i} mainhand minecraft:torch')
for i in range(6): x = -10 + i * 4; fogo(ep, f'toc{i}', lambda t, x=x: (x + .9, -59.0, -14.6), lambda t: (.45, .75) if t >= G1 else None, i)
# ================= Cléber, galinha, fogo, água
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def cleb(t, k):
    if A1 <= t < A4 or A4 <= t < 38.75: z_ = 1; p, g = (5.5, -59.0, 17.5), 200
    elif 38.75 <= t < W1 + 6.5: q = vetor(t, sh.onde); gg = math.radians(vetor(t, sh.giro)); z_ = 1 if t < W1 + .5 else 0; p, g = ((q[0] - math.sin(gg) * .55, -59.42, q[2] + math.cos(gg) * .55), 200) if t < W1 else ((3.0, -59.42 + .0, 16.0), 180)
    elif W1 + 6.5 <= t < W4: z_ = 0; p, g = (4.1, -60, 12.6), 180
    else: return None
    q = peixe_vivo(t); ab = suave(t, 49.0, 49.15) if t >= 38.75 else 0
    if z_ or t < 49.2: q.update(oD=E(.10, sx=1), peixe=E(1 + .05 * S(t * 2), rz=10 + 3 * S(t * 1.6)), oE=E(max(.10, ab), sx=1)); q.update(sD=E(1, rz=0), sE=E(1, rz=-22 * ab))
    if 49.8 <= t < 54.6: q = peixe_vivo(t, 1.4, 0); q['peixe'] = E(1.06)
    return parado(p, g, q)
ep.objeto('cleber', CV, cleb); BRW = [(38.75, W1 + .01)]
GV = bonecos.galinha(ep.saida); GV['luz'] = 14
def galinha(t, k):
    if not D1 <= t < G1: return None
    b_ = suave(t, 80.9, 81.1) * (1 - suave(t, 85.0, 85.2)); a = abs(S(t * 26)) * 105 * b_; return parado((4.1, -45.0 + .16 * b_ * abs(S(t * 26)), .6), 180 if t < 85.4 or t > T4 + 1.0 else 180, dict(oculos=NADA, asaD=E(1, rz=a), asaE=E(1, rz=-a), pescoco=E(1, ry=ch(t, (85.5, 0), (85.65, -50), (86.4, -50), (86.5, 0), (T4 + .6, 0), (T4 + .7, 40), (92.6, 40), (92.7, 0)), rx=6 * S(t * 5) * (0 if 85.6 < t < 86.4 else 1))))
ep.objeto('galinha', GV, galinha)
def ms(t): r = sh.quadro(ep, t, int(t * QPS)); return onde_mao(r) if r is not SUMIDO else (0, -100, 0)
fogo(ep, 'dedo', lambda t: (lambda q: (q[0], q[1] + .08, q[2]))(ms(t)), lambda t: (lambda q: (q, q * 1.5))(ch(t, (.4, 0), (1.2, .12), (2.7, .15), (2.9, 1.2), (3.3, 0))) if .4 < t < 3.3 else None)
fogo(ep, 'vela', lambda t: (.5, -58.58, 13.5), lambda t: (.12, .2) if 3.0 < t < S1 else None)
for i in range(9): fogo(ep, f'jato{i}', lambda t, i=i: (.5 + .10 * S(i * 2 + t * 9), -58.72 + .10 * i * .25, 12.4 + 3.2 * min(1, max(0, (t - 2.86 - i * .02) * 4.5)) * (i + 1) / 9), lambda t, i=i: (lambda q: ((.5 + .11 * i) * q, (.6 + .13 * i) * q))(suave(t, 2.86 + i * .015, 2.98 + i * .015) * (1 - suave(t, 3.2 + i * .02, 3.5 + i * .02))) if 2.86 < t < 3.8 else None, i)
ep.ev(2.95, *[f'particula flame .5 -58.4 13.6 {ep.r.uniform(-.12, .12):.2f} {ep.r.uniform(-.05, .2):.2f} {ep.r.uniform(.05, .4):.2f}' for _ in range(50)]); [ep.ev(t, *[f'particula large_smoke {.6 + ep.r.uniform(-.5, .5):.2f} -57.6 {15.9 + ep.r.uniform(-.4, .4):.2f} 0 .05 0' for _ in range(3)]) for t in np.arange(3.2, 8, .1)]
# escada: nasce degrau por degrau, some de uma vez
ESC = [(a, -60 + i, 8 + i) for i in range(15) for a in (0, 1)] + [(a, -61 + i, 8 + i) for i in range(1, 15) for a in (0, 1)] + [(a, -46, 23) for a in (0, 1)]; PD = random.Random(5); MR = ['stone_bricks', 'stone_bricks', 'cracked_stone_bricks', 'cobblestone', 'andesite', 'mossy_stone_bricks']
for i in range(15): t = S1 + .5 + i * .15; ep.ev(t, *[f'bloco {a} {y} {z} {PD.choice(MR)}' for a, y, z in ESC if z == 8 + i or (i == 14 and z == 23)]); ep.fumaca(t, 1.0, -59.4 + i, 8.5 + i, 7, 'poof', .8)
ep.ev(23.42, *[f'bloco {a} {y} {z} air' for a, y, z in ESC]); [ep.fumaca(23.44, 1.0, -59.4 + i, 8.5 + i, 9, 'poof', .8) for i in range(0, 15)]
QP = [(PD.uniform(-.9, .9), i % 15 + PD.uniform(-.3, .3), PD.uniform(-.5, .5), PD.uniform(.5, 1.1), PD.uniform(-200, 200)) for i in range(45)]
ep.objeto('degraus', dict(bonecos.item_solto(ep.saida, 'degraus', 'minecraft:stone_bricks'), luz=11), lambda t, k: parado((1.0, -60, 8.5), 0, {f'g{i}': (lambda u: peca_em(x + x * u, max(s * .2, h + .5 - 9 * u * u), int(h + .5) + z + z * u, s, s, s, g * u, g * .6 * u, 0))(min(t - 23.42, math.sqrt(max(0, h + .5) / 9))) for i, (x, h, z, s, g) in enumerate(QP)}) if 23.42 <= t < A1 else None)
ep.fumaca(25.42, 1.0, -58.8, 22.5, 40, 'poof', 1.4); ep.ev(25.42, *[f'particula composter {1 + ep.r.uniform(-1.5, 1.5):.2f} {ep.r.uniform(-59, -57.6):.2f} {22.5 + ep.r.uniform(-1.5, 1.5):.2f} 0 .1 0' for _ in range(40)])
for k in range(int((S1 + .2) * QPS), int(S3 * QPS), 2): ep.ev(k / QPS, *[f'particula {q} {3.6 + ep.r.uniform(-.8, .8):.2f} {ep.r.uniform(-60, -58.6):.2f} {8.2 + ep.r.uniform(-.8, .8):.2f} 0 .05 0' for q in ('composter', 'crit')])
# a gotinha
ep.objeto('gotinha', dict(bonecos.item_solto(ep.saida, 'gotinha', 'minecraft:light_blue_stained_glass'), luz=15), lambda t, k: parado((8.6, -60, 15.0), 0, dict(g0=(lambda u: peca_em(0, max(.12, 2.45 - .02 * S(t * 30) - 14 * u * u), 0, .26, .34, .26, 0, t * 90, 0) if 2.45 - 14 * u * u > .13 else NADA)(max(0, t - 32.98))), .8) if 32.4 <= t < 34.2 else None); ep.ev(33.4, *[f'particula splash 8.6 -59.85 15.0 {ep.r.uniform(-.1, .1):.2f} .1 {ep.r.uniform(-.1, .1):.2f}' for _ in range(5)])
onda(ep, 'onda', 50.7, 54.2, 31.0, 13.4, 4.8, 8.5, 10.5); aura(ep, 'mar', '#a8ecff', '#2a7cf0', lambda t: (3.0, -60, 16.0), lambda t: ch(t, (49.6, 0), (50.4, 1.2), (53.8, 1.0), (54.4, 0)) if 49.6 < t < 54.4 else 0, ondas=[50.0, 50.8], tam=1.0, raios=False)
for j in range(8): ep.ev(54.15 + j * .05, *[f'particula {q} {4.8 + ep.r.uniform(-4, 4):.2f} {ep.r.uniform(-59.8, -56.5):.2f} {13.4 + ep.r.uniform(-3, 2):.2f} {ep.r.uniform(-.3, .3):.2f} {ep.r.uniform(.05, .4):.2f} {ep.r.uniform(-.4, .1):.2f}' for q in ['splash'] * 24 + ['cloud'] * 5])
for k in range(int(54.5 * QPS), int(D1 * QPS), 2): t = k / QPS; ep.ev(t, *[f'particula falling_water {x + ep.r.uniform(-.35, .35):.2f} {ep.r.uniform(-59.4, -58.1):.2f} {z + ep.r.uniform(-.3, .3):.2f} 0 0 0' for x, z in ((3.3, 13.6), (4.9, 13.2), (6.7, 14.9), (1.9, 15.8), (6.3, 16.0)) if ep.r.random() < .6])
# tornado e o telhado
TR = [(PD.uniform(0, 1), PD.uniform(0, 6.28), PD.uniform(.5, 1.5)) for _ in range(110)]
def tor(t): return (lambda u: (-13 + 9 * S(u * .5) * .4 + 2.2 * u, -60, 22 + 1.5 * u))(max(0, t - 81.0))
for nm, it, a, z, tm in (('torA', 'minecraft:white_stained_glass', 0, 46, 1.5), ('torB', 'minecraft:light_gray_stained_glass', 46, 78, 1.7), ('torC', 'minecraft:spruce_planks', 78, 110, 1.25)):
    ep.objeto(nm, dict(bonecos.item_solto(ep.saida, nm, it), luz=13), lambda t, k, a=a, z=z, tm=tm: (lambda q: parado(tor(t), 0, {f'g{i - a}': (lambda u: peca_em(math.cos(f + t * (7 - 3 * u)) * (1.0 + 7.6 * u ** 1.3), 31 * u, math.sin(f + t * (7 - 3 * u)) * (1.0 + 7.6 * u ** 1.3), 1.45 * s * tm * q, s * tm * q, 1.45 * s * tm * q, t * 200 + i * 30, i * 60, 20))((u0 + t * .22) % 1) for i, (u0, f, s) in list(enumerate(TR))[a:z]}))(suave(t, 81.0, 82.2) * (1 - suave(t, 85.0, 85.9))) if 81.0 < t < 86.0 else None)
for k in range(int(81.2 * QPS), int(85.6 * QPS)): t = k / QPS; p = tor(t); ep.ev(t, *[f'particula cloud {p[0] + ep.r.uniform(-2.5, 2.5):.2f} {ep.r.uniform(-60, -52):.2f} {p[2] + ep.r.uniform(-2.5, 2.5):.2f} {ep.r.uniform(-.2, .2):.2f} .15 {ep.r.uniform(-.2, .2):.2f}' for _ in range(4)])
for i in range(6): ep.ev(82.1 + i * .12, *[f'bloco {x} {-55 + 5 - i} {z} air' for x in range(-19, -7) for z in range(16, 28)])
ep.objeto('telhado', dict(bonecos.item_solto(ep.saida, 'telhado', 'minecraft:spruce_planks'), luz=12), lambda t, k: (lambda u: parado((-13 + 4.5 * u, -54 + 11 * u - 1.4 * u * u, 21.5 - 3.0 * u), 140 * u, {f'g{i}': peca_em(-4 + 1.15 * (i % 8), .5 * abs(3 - (i // 8)) * -1 + 1.6, -3.4 + 1.15 * (i // 8), 2.3, 1.2, 2.3) for i in range(48)}))(t - 82.1) if 82.1 <= t < 86.8 else None)
cinza(ep, D1, G1, X, 0, 7, 5, 2, (-46, -41)); brasas(ep, G1, FIM, X, -14, 10, 3, 3, (-60, -56))
ep.simbolo('juca', 'excl', 23.8, 24.6); ep.simbolo('deco', 'excl', 3.2, 4.2)
ep.camadas = dict(cor='', brilho=.5, crf=23, linhas=[[2.88, 3.4], [23.4, 23.8], [54.2, 54.6]], clarao=[[2.86, .04, .4, .5], [54.17, .05, .5, .35]], pretos=[[D1 - .6, D1 + .1, .55, .8], [G1 - .25, G1, .22, .35], [FIM - .4, FIM + 4.1, .4, .3]], cores=[cor_(0, D1, 1.16, 1.10), cor_(D1, G1, 1.62, 1.12), cor_(G1, 999, 1.55, 1.0)])
# ================= cenário
tx = (RAIZ / 'ferramentas/episodios/capitulo4.py').read_text(); g_ = dict(Mundo=Mundo, X=X, MR=MR, math=math, random=random); exec(tx[tx.index('m = Mundo(214'):tx.index('# o castelo da lembrança')], g_); m = g_['m']; r = m.r; F, B_ = m.F, m.B
for x in range(-24, 26): [F(x, y, 0, x, y, 1, r.choice(MR)) for y in range(-57, -46)]; x % 2 or B_(x, -46, 1, 'stone_bricks'); B_(x, -46, 0, 'stone_bricks'); B_(x, -46, 1, 'stone_bricks')
F(3, -60, 10, 8, -57, 17, 'air'); F(3, -61, 10, 7, -61, 17, 'dirt_path'); B_(5, -60, 17, 'barrel[facing=up]'); F(8, -60, 13, 8, -60, 16, 'air'); F(8, -61, 13, 8, -61, 16, 'water'); F(-2, -60, 21, 3, -60, 24, 'hay_block'); F(-1, -60, 6, 2, -57, 20, 'air'); B_(0, -60, 13, 'stripped_oak_log'); B_(0, -59, 13, 'candle[candles=1,lit=false]')
for x, z in ((-3, 0), (6, 0), (9, 0), (-6, 0)): B_(x, -45, 1, 'soul_lantern' if x % 2 else 'lantern')
for x, y, z, l in ((0, -44, -1, 11), (2, -43, 2, 9), (0, -57, -12, 9), (5, -57, -13, 9), (-6, -57, -13, 9), (-13, -52, 22, 10)): m.se_ar(x, y, z, f'light[level={l}]')
m.P = [p for p in m.P if 'chain[axis=x]' not in p or ' 17 ' not in p]
ep.cenario = m.fim()
# ================= som
s_.vento(.003); J, T_, CO_, B, sino = s_.J, s_.T, s_.C, s_.B, s_.sino
sino(.1, (784, 988), .04, 4); [T_(.3 + i * .5, .22 + .05 * i, 60) for i in range(5)]; J('fire/ignite', .5, .14); J('mob/ghast/fireball4', 2.86, .36); J('fire/ignite', 2.88, .3); B(2.9, 1.2, 44, 1.4); alegre(som, 3.3, 8.0, .055, .14, 330, .4); [J('fire/fire', 3.2 + i * 1.4, .12) for i in range(4)]; J('random/fizz', 7.5, .2)
alegre(som, 8.0, 12.6, .04, .22, 262, .2); [J(f'dig/stone{1 + i % 4}', S1 + .5 + i * .15, .20) for i in range(15)]; J('ambient/nether/basalt_deltas/long_debris2', S1 + .4, .16); s_.passos(S1 + .3, 17.9, .2094, .13); [som.pizz(15.2 + i * .1, 262 * 2 ** (i / 12), .06) for i in range(27)]; s_.soco(18.2, .7, 46)
s_.suspense(20.9, 23.2, .05); J('mob/chicken/hurt1' if False else 'random/break', 23.38, .2); J('ambient/nether/basalt_deltas/long_debris1', 23.42, .3); [J(f'dig/stone{1 + i % 4}', 23.42 + i * .05, .2) for i in range(8)]; sino(23.95, (1319,), .06, 4); sino(24.3, (1047,), .06, 4); vupt(som, 24.6, .12, 200, 2400, .8); J('damage/fallbig', 25.42, .3); B(25.42, 1.0, 50, 1.0); J('step/grass1', 25.5, .3); sino(26.1, (392, 370), .05, 4)
CO_(28.5, 4.4, [nota(q) for q in (0, 7, 12, 16, 19, 24)], .20, 2.6, 2600); [T_(29 + i * .28, .3 + .05 * i, 60) for i in range(12)]; B(31.0, 1.2, 42, 1.6); som.sino(33.4, (2093,), .09, 7, 1.2); [som.sino(34.5 + i * .7, (330 - 40 * (i % 2),), .03, 3) for i in range(3)]; J('random/breath', 35.0, .05); arranha(som, 36.2)
alegre(som, 38.5, 42.0, .03, .24, 247); CO_(A5, 2.6, [nota(q) for q in (0, 7, 12, 16)], .12, 1.6, 2000); [[sino(43.9 + j * .8 + i * .13, (4200,), .014, 30, .08) for i in range(3)] for j in range(2)]; doce(som, A6, W1, .03)
s_.suspense(W1, 50.4, .07); sino(49.05, (587, 622), .07, 3); J('block/conduit/activate', 49.8, .26); CO_(50.4, 4.0, [nota(q) for q in (0, 7, 12, 16, 19, 24)], .24, 2.4, 3000); som.por(passa(som.g.normal(0, 1, int(3.6 * SR)), 'band', [80, 1400]) * np.linspace(.02, 1, int(3.6 * SR)) ** 2 * .30, 50.7, 1, .4); [J(f'liquid/swim{1 + i % 4}', 50.8 + i * .5, .2) for i in range(7)]; J('random/splash', 54.2, .45); B(54.2, 1.6, 38, 2.0); alegre(som, 55.0, 58.8, .06, .17, 330, .35); [J(f'mob/villager/yes{1 + i % 3}', 55.4 + i * .7, .05) for i in range(4)]; sino(59.6, (523, 494), .05, 2.4); CO_(59.4, 3.0, [nota(q) for q in (-3, 0, 4)], .08, 1, 1000)
CO_(D1, 6.4, [nota(q - 12) for q in (-3, 4, 9, 12)], .11, 1.4, 1100); s_.tema(D1 + .4, .62, .036, (9, 12, 16, 12, 11, 7, 4, 7, 9), 12, ((-3, 4, 12), (-5, 2, 11), (-7, 0, 9), (-5, 2, 11))); s_.tema(D2 + .3, .56, .045, (0, 4, 7, 12, 16, 14, 12, 7, 9, 12, 17, 21, 19, 16, 12, 7), 12, ((0, 7, 16), (-3, 4, 12), (-7, 0, 9), (-5, 2, 11))); J('random/successful_hit', 75.35, .2); sino(75.4, (1175, 1568, 1976), .05, 4); [[sino(63 + j * 3.2 + i * .13, (4200,), .008, 30, .08) for i in range(3)] for j in range(5)]
J('mob/chicken/say1', 80.7, .14); J('mob/chicken/hurt1', 80.95, .12); som.por(passa(som.g.normal(0, 1, int(4.8 * SR)), 'band', [120, 900]) * np.sin(np.pi * np.linspace(0, 1, int(4.8 * SR))) * .30, 80.95, 1, .4); [vupt(som, 81.0 + i * .55, .10, 200, 1500, .7) for i in range(8)]; J('mob/zombie/woodbreak', 82.1, .34); [J(f'dig/wood{1 + i % 4}', 82.1 + i * .13, .22) for i in range(8)]; B(82.1, 1.0, 48, 1.2)
sino(85.6, (392, 415), .05, 3); J('mob/chicken/say3', 86.3, .10); som.sino(88.0, (262, 247), .06, 3); J('mob/chicken/say2', 91.6, .14); J('random/explode4', 91.0, .18); J('mob/zombie/woodbreak', 91.0, .28); [J(f'dig/wood{1 + i % 4}', 91.05 + i * .1, .16) for i in range(5)]; J('mob/chicken/plop', 92.4, .14)
CO_(G1, 4.4, [nota(q - 24) for q in (0, 7, 12, 13)], .26, .4, 1000); [T_(G1 + .1 + i * .44, .62, 44) for i in range(9)]; s_.passos(G1, FIM, .44, .14); s_.soco(FIM + .8, 1.1, 40)
fecha_capitulo(ep, F_, [(FIM + .7, FIM + 3.9, 'CAPÍTULO 6', 74, 470, '#ffb03a'), (FIM + 1.0, FIM + 3.9, 'A VERDADE', 150, 590, '#ffffff')], eco=.26, sala=.3, dur_sala=1.3)
