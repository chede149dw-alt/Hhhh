"""O mundo acabou, e a gente controla os elementos · capítulo 7: o Rei Cinza"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from capitulo import *
ep = Episodio('elementos', sys.argv[1], 114.0, 77); som = ep.som; s_ = Trilha(ep); pl = ep.plano; X = .5
F_ = [('rei', 3.6, 'r7', 0, 3.6), ('mel', 9.0, 'm7', 0, 1.75), ('deco', 14.0, 'd7', 0, 2.5), ('juca', 38.6, 'j7', 0, 2.3), ('juca', 43.4, 'j7', 3.55, 7.5), ('juca', 53.0, 'j7', 8.5, 11.2), ('rei', 57.2, 'r7', 4.5, 7.1), ('shed', 67.6, 's7', 0, 2.05), ('shed', 75.8, 's7', 3.75, 6.6), ('mel', 81.4, 'm7', 3.1, 3.95), ('rei', 99.4, 'r7', 8.02, 12.3), ('shed', 104.8, 's7', 7.55, 10.75)]
for f in F_: ep.fala(*f[:5], .15 if f[0] == 'rei' and f[1] < 90 else .13, .4 if f[0] == 'rei' and f[1] < 90 else .22)
A1, A2, A3, A4, A5, A5b, A5c, A6, A6b, A7, A8, A9, A10, A11, A12, A13, A13b, A14, A14b, A15, A16, A17, A17b, BR, C1, C2, C3, C4, FIM = 3.2, 7.6, 11.0, 13.6, 16.4, 19.6, 22.8, 26.0, 29.0, 31.8, 36.2, 42.6, 47.9, 52.4, 56.0, 60.2, 63.0, 66.6, 70.4, 74.6, 79.6, 83.0, 85.8, 88.2, 90.8, 94.6, 98.4, 104.0, 109.0
trk = lambda a, z, f, p=.1: [(a + i * p, f(a + i * p)) for i in range(int((z - a) / p) + 2)]
ep.hora = [(0, 13600), (BR, 13600), (C1 - .01, 13600), (C1, 22900), (C2, 24100), (C3, 24900), (999, 25100)]
D = 2.0      # altura do estrado
# ================= câmera
pl(0, A1, [(0, (X - 3.4, -58.9, 5.5)), (A1, (X - 2.2, -57.4, 6.6))], [(0, (X + .2, -56.0, 15)), (A1, (X, -55.6, 15))], [(0, 62), (A1, 54)], .6)
pl(A1, A2, [(A1, (X + 1.7, -57.2, 9.0)), (A2, (X + 1.2, -56.8, 9.3))], [(A1, (X, -56.4, 12)), (A2, (X, -56.0, 12))], [(A1, 54), (A2, 42)], .5)
pl(A2, 9.0, [(A2, (X + 3.4, -58.8, -4.0)), (9.0, (X + 2.6, -58.5, -5.2))], [(A2, (X, -57.0, -18)), (9.0, (X, -56.4, -15))], [(A2, 64), (9.0, 58)], 1.3)
pl(9.0, A3, [(9.0, (X + 2.3, -54.9, -13.6)), (10.0, (X + 1.9, -55.0, -10.6)), (A3, (X + 1.6, -56.4, -7.0))], [(9.0, (X, -55.4, -18.8)), (10.0, (X, -55.7, -15.4)), (A3, (X, -57.0, -11.6))], [(9.0, 56), (A3, 50)], .8)      # a Mel surfando, de perto
pl(A3, A4, [(A3, (X + 9.5, -56.0, -4.0)), (A4, (X + 8.0, -55.2, -2.0))], [(A3, (X, -58.6, -3.4)), (A4, (X - 1, -58.6, -1.4))], [(A3, 62), (A4, 56)], 1.2)
pl(A4, A5, [(A4, (-7.6, -58.8, -2.8)), (A5, (-7.2, -58.6, -2.6))], (-5.0, -58.6, .2), [(A4, 54), (A5, 46)], .8)
pl(A5, A5b, [(A5, (X - 5.2, -58.6, .8)), (A5b, (X - 4.6, -57.2, .2))], [(A5, (X, -58.0, 5.0)), (A5b, (X, -57.0, 6.0))], [(A5, 62), (A5b, 58)], 1.1)
pl(A5b, A5c, [(A5b, (X + 2.4, -54.4, -.6)), (A5c, (X + 1.6, -53.2, .4))], [(A5b, (X, -55.0, 4)), (A5c, (X, -55.0, 6.6))], [(A5b, 60), (A5c, 54)], .9)
pl(A5c, A6, [(A5c, (X + 4.6, -59.1, .4)), (A6, (X + 4.2, -58.9, -.4))], [(A5c, (X, -56, 6.6)), (A6, (X - .4, -58.4, 1.2))], [(A5c, 66), (A6, 58)], 1.3)
pl(A6, A6b, [(A6, (7.4, -59.0, -3.8)), (A6b, (7.0, -58.7, -4.4))], [(A6, (9.2, -58.4, .4)), (A6b, (9.4, -57.6, .6))], [(A6, 58), (A6b, 66)], .8)
pl(A6b, A7, [(A6b, (12.8, -57.8, 1.8)), (A7, (12.2, -57.4, 2.2))], [(A6b, (8.4, -58.6, 3.2)), (A7, (8.0, -58.6, 4))], [(A6b, 62), (A7, 58)], 1.0)
pl(A7, A8, [(A7, (6.9, -58.9, -2.6)), (33.0, (6.8, -59.3, -2.2)), (A8, (6.0, -59.55, -1.6))], [(A7, (9.0, -58.0, 1.0)), (33.0, (8.4, -58.6, 1.0)), (33.8, (6.6, -59.7, 1.8)), (A8, (5.9, -59.8, 1.4))], [(A7, 60), (33.8, 46), (A8, 38)], .9)
pl(A8, A9, [(A8, (5.0, -59.3, -1.0)), (A9, (5.1, -59.2, -.6))], [(A8, (6.6, -58.9, 1.5)), (38.0, (6.2, -59.1, 1.7)), (A9, (6.2, -59.05, 1.7))], [(A8, 56), (A9, 42)], .5)
pl(A9, A10, [(A9, (5.2, -59.0, -.9)), (45.6, (4.7, -58.9, -2.2)), (A10, (3.6, -58.4, -5.6))], [(A9, (6.2, -58.9, 1.7)), (45.6, (6.2, -58.4, 1.7)), (A10, (6.2, -57.0, 1.7))], [(A9, 44), (45.6, 56), (A10, 70)], .9)
pl(A10, A11, [(A10, (7.6, -57.4, -8.6)), (A11, (7.0, -56.6, -9.2))], [(A10, (4.6, -56.6, 3)), (49.6, (2.6, -56.4, 6)), (A11, (1.0, -56.8, 10))], [(A10, 66), (A11, 60)], 1.4)
pl(A11, A12, [(A11, (7.5, -58.6, -1.6)), (A12, (7.3, -58.55, -1.2))], (5.75, -58.5, 1.5), [(A11, 54), (A12, 46)], .5)
pl(A12, A13, [(A12, (X - 2.8, -58.6, 3.4)), (A13, (X - 3.8, -58.8, 1.8))], [(A12, (X, -55.6, 11)), (A13, (X, -54.8, 11))], [(A12, 56), (A13, 68)], 1.5)
pl(A13, A13b, [(A13, (X + .9, -59.5, -2.2)), (A13b, (X + .7, -59.5, -1.6))], (X, -59.4, 1.6), [(A13, 44), (A13b, 32)], .5)
pl(A13b, A14, [(A13b, (X - 4.6, -58.8, -8.2)), (A14, (X - 6.0, -57.4, -9.6))], [(A13b, (X, -57.4, 3)), (A14, (X, -54.0, 6))], [(A13b, 60), (A14, 76)], 1.4)
pl(A14, A14b, [(A14, (X + 1.2, -55.6, 12.2)), (A14b, (X + .7, -55.4, 12.9))], (X, -54.75, 15.0), [(A14, 52), (A14b, 36)], .5)
pl(A14b, A15, [(A14b, (X - 2.4, -57.4, 9.6)), (72.4, (X - 3.0, -57.0, 7.4)), (A15, (X - 2.8, -57.9, 4.6))], [(A14b, (X, -55.0, 15)), (72.3, (X + .8, -55.0, 14)), (A15, (X + .8, -57.6, 8.4))], [(A14b, 56), (A15, 58)], 1.0)
pl(A15, A16, [(A15, (X + 1.1, -58.3, 3.4)), (A16, (X + .6, -58.3, 4.2))], (X, -58.4, 6.6), [(A15, 56), (A16, 40)], .5)
pl(A16, A17, [(A16, (X + .2, -59.3, 5.7)), (A17, (X, -59.0, 6.7))], [(A16, (X, -58.6, 2.6)), (A17, (X, -58.3, 2.6))], [(A16, 60), (A17, 64)], .6)
pl(A17, A17b, [(A17, (X + 6.8, -56.4, -1.4)), (A17b, (X + 5.6, -54.6, -3.6))], [(A17, (X, -57.6, 5.4)), (A17b, (X, -57.0, 7.4))], [(A17, 62), (A17b, 66)], 1.1)
pl(A17b, BR, [(A17b, (X - 1.8, -57.4, 9.2)), (BR, (X - 1.1, -57.0, 9.9))], [(A17b, (X, -56.2, 12)), (BR, (X, -55.9, 12))], [(A17b, 56), (BR, 36)], 1.4)
pl(BR, C1, [(BR, (X, -58.6, -9)), (C1, (X, -58.2, -14))], [(BR, (X, -55.4, 12)), (C1, (X, -46, 12))], [(BR, 60), (C1, 74)], 1.6)
pl(C1, C2, [(C1, (X, -46, -34.6)), (C2, (X + 2, -41, -36.6))], [(C1, (X, -40, 0)), (92.2, (X, -36, 0)), (C2, (X, -41, 0))], [(C1, 62), (C2, 70)], .4)
pl(C2, C3, [(C2, (X + 1.9, -58.75, -42.6)), (C3, (X + .5, -58.3, -43.6))], [(C2, (X + 1, -58.8, -36)), (C3, (X + .6, -58.2, -36))], [(C2, 50), (C3, 58)], .3)
pl(C3, C4, [(C3, (X + 1.7, -58.0, 8.8)), (C4, (X + 1.25, -57.7, 9.5))], (X, -57.25, 12.0), [(C3, 48), (C4, 34)], .4)
pl(C4, FIM + .3, [(C4, (X - 2.9, -57.1, 11.9)), (FIM + .3, (X - 3.7, -56.8, 12.2))], [(C4, (X, -57.1, 11.0)), (FIM + .3, (X, -57.0, 10.8))], [(C4, 50), (FIM + .3, 56)], .4)
pl(FIM + .3, 999, (0, 40, 20), (0, 60, 21), 60, .1)
for q in ((A2 + .3, 3.6, 1.8), (12.4, 1.0, 1), (18.2, 1.8, 2.4), (21.8, 1.6, 3), (24.4, 3.0, 2.2), (32.4, 2.0, 3), (46.4, 1.4, .8), (50.6, 3.4, 2), (57.6, 2.6, .8), (63.6, 1.4, .5), (72.0, 1.8, 2.4), (A17 + .4, 1.6, .5), (BR, 5.0, 1.4)): ep.tremor(*q)
# ================= elenco
sh, ju, ml, te, ni, dc, ir, ag = elenco(ep, 'shed', 'juca', 'mel', 'teo', 'nina', 'deco', 'iris', 'agente')
GESTOS.update(preso=lambda t: ([-20 + 3 * S(t * 6), 0, 74], [-20 + 3 * S(t * 6 + 1), 0, -74]), murcho=lambda t: ([-8, 0, 60], [-8, 0, -60]), punhos=lambda t: ([-30 + 3 * S(t * 25), 0, 34], [-30 + 3 * S(t * 23), 0, -34]), golpe_t=lambda t: ([-150 + 100 * abs(S(t * 3.4)), 0, 0], [-150 + 100 * abs(S(t * 3.4)), 0, 0]), lanca=lambda t: ([-94 + 4 * S(t * 17), 8, 0], [-94 + 4 * S(t * 17 + 1), -8, 0]), bate2=lambda t: ([-150 + 90 * abs(S(t * 6)), 0, 0], [-40, 0, -20]), chama=lambda t: ([-96 + 8 * S(t * 3), 0, 6], [-20, 0, -40]), varre=lambda t: ([-90, 60 - 120 * suave(t, .35, .7), 0], [-20, 0, -30]), rugido=lambda t: ([-40 + 6 * S(t * 19), 0, 84], [-40 + 6 * S(t * 19 + 1), 0, -84]), pega=lambda t: ([-60, -26, 0], [-60, 26, 0]), ergue_b=lambda t: ([-84, -20, 0], [-84, 20, 0]), mao_dada=lambda t: ([-78 * suave(t, 0, .9), 0, 0], [-10, 0, -8]), ora=lambda t: ([-40, -20, 0], [-40, 20, 0]))
CORTE_COR = 71.2
def pos_shed(): return [(0, (X, 3.6, 15.0)), (71.6, (X, 3.6, 15.0)), (72.3, (X + 1.6, 4.9, 14.0)), (72.9, (X + 2.2, 3.9, 11.8)), (73.7, (X + 1.0, 1.4, 8.6)), (A15 - .01, (X + .6, 1.0, 7.6)), (A15, (X, 0, 6.6)), (A16 - .01, (X, 0, 6.6)), (A16, (X, 0, 2.6)), (C3 - .01, (X, 0, 2.6)), (C3, (X, 2, 10.4)), (105.4, (X, 2, 10.4)), (107.6, (X - .02, 2, 10.75)), (999, (X - .02, 2, 10.75))]
sg = ep.ator('palido', bonecos.desbotado(ep.saida, sh.visual, 'palido', .06, .92), fase=.4); sg.visual['luz'] = 10; sg.voz = 'shed'
for a in (sh, sg):
    a.onde = pos_shed(); a.giro = [(0, 180), (A16 - .01, 180), (A16, 0), (999, 0)]
sg.vivo = [(1.6, A2), (A12, CORTE_COR)]; sh.vivo = [(0, 1.6), (CORTE_COR, BR + 2.2), (C4, FIM + .3)]
sg.gestos = [(0, 99, 'murcho')]; sg.triste = [(0, 1), (67, .7)]; sg.espanto = [(0, .2)]; sg.olha = [(0, (34, 0)), (A14, (34, 0)), (67.4, (30, 0)), (68.4, (10, 0)), (70, (8, 0))]; sg.folego = [(0, .6), (A14, .8), (70, 2)]; sg.inclina = [(0, 9), (68.4, 3)]; sg.andar = sh.andar = True
sh.gestos = [(0, 1.8, 'preso'), (CORTE_COR - .3, 72.6, 'comemora'), (72.7, A15 - .1, 'solto'), (A15, 77.6, 'punhos'), (77.7, A16, 'mostra_d'), (A16, A17, 'punhos'), (A17, BR + 2.2, 'lanca'), (105.0, 999, 'mao_dada')]; sh.espanto = [(0, 1), (1.6, 1), (CORTE_COR, .3), (A15, 0), (A17, .3), (C4, .1)]; sh.bravo = [(0, 0), (CORTE_COR, .5), (A15, .8), (A17, 1), (BR + 1, .4), (C3, 0)]; sh.olha = [(0, (10, 0)), (A14b, (-10, 0)), (A15, (4, 0)), (A16, (0, 0)), (81.2, (0, 0)), (C4, (10, 0))]; sh.feliz = [(106.4, FIM)]; sh.inclina = [(0, 0), (A15, 0), (77.4, -5), (C4, 4)]; sh.folego = [(0, 3), (CORTE_COR, 2), (C4, 1)]
def solto_no_ar(t, k, r):
    if t < 73.6: r['pernas'] = [10 * S(t * 2.2), -10 * S(t * 2.2)]
sh.extra = sg.extra = solto_no_ar
ml.vivo = [(A2 + .5, A4), (A5, A6), (A16, BR + 2.4), (C4, FIM + .3)]; ml.onde = [(0, (X, 3.4, -24)), (A2 + .5, (X, 3.4, -22))] + trk(A2 + .6, 10.4, lambda t: (X, 3.4 - .5 * suave(t, 9.6, 10.4), -21.5 + 3.4 * (t - A2 - .6))) + [(11.4, (X, 0, -8.6)), (A4, (X, 0, -4)), (A5, (X, 0, 1.0)), (17.9, (X, 0, 1.4)), (A5b - .01, (X, 0, 1.0)), (A5b, (X, 0, 3.0)), (20.3, (X, 4.0, 3.4)), (A5c, (X, 4.6, 4.4)), (24.2, (X, 4.6, 4.4)), (24.7, (X - .4, .4, 1.2)), (25.2, (X - .5, 0, .6)), (A16 - .01, (X - .5, 0, .6)), (A16, (X - 1.5, 0, 2.2)), (C4 - .01, (X - 1.5, 0, 2.2)), (C4, (X - 1.5, 2, 9.0)), (999, (X - 1.5, 2, 9.0))]; ml.giro = [(0, 0), (C4 - .01, 0), (C4, 350)]
ml.gestos = [(A2, 10.6, 'ergue'), (10.7, A4, 'corre2'), (A5, A5b, 'golpe_t'), (A5b, 21.4, 'comemora'), (21.5, A5c, 'golpe_t'), (A5c, 24.3, 'golpe_t'), (24.4, A6, 'defende'), (A16, 81.2, 'punhos'), (81.3, A17, 'comemora'), (A17, BR + 2.4, 'lanca'), (C4, 999, 'costas')]; ml.bravo = [(0, 1), (BR + 1, .4), (C3, 0)]; ml.espanto = [(0, 0), (24.2, .2), (24.5, 1), (A16, 0)]; ml.olha = [(0, (0, 0)), (A5, (-10, 0)), (A5b, (10, 0)), (A16, (0, 0)), (81.3, (0, 30)), (82.4, (0, 0)), (C4, (10, 0))]; ml.feliz = [(106.6, FIM)]; ml.folego = [(0, 3), (A16, 2), (C4, 1)]
ju.vivo = [(A3, A4), (A6, A12), (A16, BR + 2.4), (C4, FIM + .3)]; ju.onde = [(0, (3.4, 0, -12)), (A3, (3.4, 0, -11))] + trk(A3 + .1, A4 - .1, lambda t: (3.4 + .5 * (t - A3), 0, -11 + 4.4 * (t - A3))) + [(A6 - .01, (9.2, 0, .4)), (A6, (9.2, 0, .4)), (A7, (9.2, 0, .8)), (32.45, (9.2, 0, .8)), (32.9, (10.4, .3, -.6)), (33.2, (10.6, -.55, -.9)), (A8 - .01, (10.6, -.55, -.9)), (A8, (9.0, 0, -.2)), (37.6, (6.6, 0, 1.2)), (38.0, (6.2, -.60, 1.75)), (45.4, (6.2, -.60, 1.75)), (46.6, (6.2, 0, 1.7)), (47.6, (6.2, .9, 1.7)), (A11, (6.2, .9, 1.7)), (A11 + .7, (6.2, 0, 1.7)), (A16 - .01, (6.2, 0, 1.7)), (A16, (X + 1.5, 0, 2.2)), (C4 - .01, (X + 1.5, 0, 2.2)), (C4, (X + 1.6, 2, 8.8)), (999, (X + 1.6, 2, 8.8))]
ju.giro = [(0, 0), (A8 - .01, 0), (A8, 60), (37.8, 110), (38.2, 150), (45.6, 150), (46.6, 180), (A10 - .01, 180), (A10, 30), (A11 - .01, 30), (A11, 170), (A12, 170), (A16 - .01, 0), (A16, 0), (C4, 10)]; ju.olha = [(0, (0, 0)), (A8, (20, 0)), (38.0, (42, 0)), (42.8, (42, 0)), (43.4, (30, 0)), (45.4, (0, 0)), (47, (-14, 0)), (A10, (-6, 0)), (A11, (0, 0)), (53.4, (24, 0)), (54.4, (0, 0)), (A16, (0, 0)), (C4, (10, 0))]
ju.gestos = [(A3, A4, 'segura_b'), (A6, 32.4, 'ergue_b'), (32.45, 33.4, 'queda'), (33.5, A8, 'solto'), (A8, 37.6, 'corre2'), (38.0, 45.3, 'pega'), (45.5, 47.8, 'agua'), (A10, A11, 'lanca'), (A11, 53.0, 'maos_olha'), (53.1, A12, 'cabecao'), (A16, A17, 'punhos'), (A17, BR + 2.4, 'lanca'), (C4, 999, 'segura_b')]
GESTOS.update(maos_olha=lambda t: ([-62 + 4 * S(t * 9), -8, 0], [-62 + 4 * S(t * 9 + 1), 8, 0]))
ju.bravo = [(0, .8), (32.4, 0), (A9, .2), (43.4, .6), (45.4, 1), (A11, 0), (A16, 1), (C3, 0)]; ju.espanto = [(0, .1), (32.4, 1), (A8, .9), (A9, .5), (45, .2), (A11, 1), (54, .5), (A16, 0)]; ju.triste = [(0, 0), (A8, .8), (38, 1), (43.6, .6), (45.4, 0)]; ju.feliz = [(53.9, A12), (106.8, FIM)]; ju.folego = [(0, 2.6), (A8, 3), (A9, 2), (A11, 2), (C4, 1)]; ju.pulos = [(54.2, 55.6, .12, 4)]
def do_juca(t, k, r):
    if 32.45 <= t < A8: u = suave(t, 32.45, 33.1); r['tomba'] = [70 * u, 0, 0, 0, .1, 0]; r['pernas'] = [-20, 8]
    if 37.9 <= t < 46: u = suave(t, 37.9, 38.3) * (1 - suave(t, 45.4, 46)); r['pernas'] = [-86 * u, -78 * u]
    if 46.6 <= t < A11 + .6: r['pernas'] = [8 * S(t * 3), -8 * S(t * 3)]
ju.extra = do_juca
for a, x, z, v0 in ((te, -2.8, 0, 1), (ni, 5.6, -1.4, 1), (dc, -4.6, .4, 1), (ir, -1.6, -1.6, 1)):
    a.vivo = [(A3, A5), (C4, FIM + .3)]; a.onde = trk(A3 - .1, A4 - .1, lambda t, x=x, z=z: (x, 0, z - 10.8 + 4.0 * (t - A3 + .1))) + [(A4 + .1, (x, 0, z)), (C4 - .01, (x, 0, z)), (C4, (dict(teo=-3.3, nina=4.3, deco=5.6, iris=-4.6)[a.nome], 2, 6.9)), (999, (dict(teo=-3.3, nina=4.3, deco=5.6, iris=-4.6)[a.nome], 2, 6.9))]; a.giro = [(0, 0)]; a.gestos = [(A3, A4, 'corre2'), (A4, A5, 'bate2'), (C4, 999, 'costas')]; a.bravo = [(0, 1), (C3, 0)]; a.folego = [(0, 3), (C4, 1)]
dc.feliz = [(15.2, 16.2)]; dc.giro = [(0, 0), (A4 - .01, 0), (A4, 20), (15.0, 20), (15.5, 170), (999, 170), ]; dc.giro = [(0, 0), (A4 - .01, 0), (A4, 200), (C4 - .01, 200), (C4, 0)]; dc.gestos = [(A3, A4, 'corre2'), (A4, 15.6, 'mostra_d'), (15.7, A5, 'cobra'), (C4, 999, 'costas')]; ep.ev(0, 'item deco mainhand minecraft:iron_shovel', 'item teo mainhand minecraft:stick')
SO = bonecos.gente(ep.saida, SK / 'soldado.png', 'soldado')
for i in range(6): x = (-8.0, -6.4, -3.4, 1.8, 7.0, 8.4)[i]; z = (-.6, 1.2, 2.2, 1.6, 1.2, -.8)[i]; q = ep.ator(f'sol{i}', dict(SO), fase=i * .37); q.visual['luz'] = 10; q.vivo = [(A3, A5)]; q.onde = trk(A3 - .1, A4 - .1, lambda t, x=x, z=z: (x, 0, z - 11.6 + 4.3 * (t - A3 + .1))) + [(A4 + .1, (x, 0, z)), (999, (x, 0, z))]; q.giro = [(0, 0)]; q.gestos = [(A3, A4, 'corre2'), (A4, A5, 'bate2')]; q.sem_piscar = [(0, 999)]
for i in range(10):
    v = sombra(ep, f'so{i}', i)
    if i < 7: x = (-8.4, -6.2, -4.0, -1.4, 1.4, 6.4, 8.6)[i]; z = (1.4, 3.2, 4.0, 3.0, 3.8, 3.0, 1.2)[i]; v.vivo = [(A3, A5)]; v.onde = trk(A3 - .1, A4 + .1, lambda t, x=x, z=z: (x, 0, z + 3.2 - 1.1 * (t - A3 + .1))) + [(A4 + .3, (x, 0, z + .2)), (999, (x, 0, z + .2))]; v.giro = [(0, 180)]
    else: j = i - 7; m_ = 28.2 + j * 1.0; v.vivo = [(A6, m_)]; v.onde = [(0, ((7.4, 9.6, 11.4)[j], 0, 9.0 + j * .6)), (A6, ((7.4, 9.6, 11.4)[j], 0, 9.0 + j * .6)), (m_, ((7.8, 9.4, 10.8)[j], 0, 4.2)), (999, ((7.8, 9.4, 10.8)[j], 0, 4.2))]; v.giro = [(0, 180)]; vira_cinza(ep, m_, (7.8, 9.4, 10.8)[j], -60, 4.2, 80, .35)
for i in range(4): vira_cinza(ep, 13.9 + i * .6, (-6.2, 6.4, -1.4, 1.4)[i], -60, (3.2, 3.0, 3.0, 3.8)[i], 60, .3)
re_ = rei_cinza(ep); re_.visual['luz'] = 13; re_.vivo = [(0, A6), (A7, A8), (A10, C1)]; re_.onde = [(0, (X, D, 12.0)), (A2, (X, D, 12.0)), (A5, (X, D, 11.0)), (17.4, (X, 1.4, 8.4)), (A5b - .01, (X, .6, 7.6)), (A5b, (X, 3.4, 9.6)), (A5c, (X, 4.2, 8.8)), (24.1, (X, 5.4, 7.8)), (24.45, (X, 3.2, 5.6)), (A6, (X, 3.0, 6.4)), (A7 - .01, (X, 3, 6.4)), (A7, (8.8, 3.4, 7.4)), (32.5, (8.8, 1.4, 3.4)), (33.4, (8.8, 2.0, 4.4)), (A8, (8.8, 2.6, 6)), (A10 - .01, (8.8, 2.6, 6)), (A10, (X, D + .2, 11.4)), (50.5, (X, D + .2, 11.4)), (50.9, (X, D + .4, 12.6)), (A12 - .01, (X, D, 12.4)), (A12, (X, D + .4, 12.0)), (59, (X, D + 1.6, 12.0)), (A15, (X, D + .6, 12.0)), (A17, (X, D + .4, 12.0)), (999, (X, D + .4, 12.0))]
re_.giro = [(0, 0), (.01, 0), (A1, 0), (A1 + .01, 180), (999, 180)]; re_.andar = False; re_.olha = [(0, (-24, 0)), (A1 - .01, (-24, 0)), (A1, (6, 0)), (A5, (8, 0)), (A12, (0, 0)), (999, (6, 0))]; re_.bravo = [(0, .7), (A12, 1)]; re_.gestos = [(0, A1, 'chama'), (A1, A2, 'majestade'), (A5, A5b, 'defende'), (A5b, 24.0, 'chama'), (24.05, A6, 'golpe'), (A7, 32.1, 'defende'), (32.15, 33.2, 'varre'), (A10, 50.5, 'defende'), (50.6, A11, 'cai'), (A12, A14, 'rugido'), (A15, A17, 'defende'), (A17, C1, 'rugido')]
GESTOS.update(majestade=lambda t: ([-30 - 50 * suave(t, 0, .8), 0, 40], [-14, 0, -26])); re_.espanto = [(0, 0), (50.4, 0), (50.6, 1), (A12, 0), (A17, .3), (A17b, 1)]
cor_n = lambda t: (lambda p, g: (p[0] - math.sin(math.radians(g)) * .20, -60 + p[1] + 1.32, p[2] + math.cos(math.radians(g)) * .20))(vetor(t, re_.onde), vetor(t, re_.giro))
nucleo(ep, 'nucleo', cor_n, lambda t: 0 if t >= BR or A6 <= t < A7 or A8 <= t < A10 else ch(t, (0, .9), (A12, .9), (59, 1.5), (A15, 1.1), (A17, 1.2), (BR, 3.4)), .20)
aura(ep, 'cinzas', '#f4f4ff', '#55555f', lambda t: (lambda p: (p[0], -60 + p[1] - .2, p[2]))(vetor(t, re_.onde)), lambda t: 0 if A6 <= t < A7 or A8 <= t < A10 or t > BR else ch(t, (0, .5), (A5b, 1.0), (A7, .9), (A12, .8), (57.4, 2.0), (A14, 1.0), (BR, 1.0)), ondas=[24.45, 57.5, 58.3, 59.2], tam=1.5, raios=False)
# o velho que sobrou
vh = ep.ator('velho', bonecos.gente(ep.saida, SK / 'rei.png', 'velho'), fase=.6); vh.visual['luz'] = 13; vh.voz = 'rei'; vh.vivo = [(C3, FIM + .3)]; vh.onde = [(0, (X, D - .60, 12.0)), (106.4, (X, D - .60, 12.0)), (107.6, (X, D - .1, 12.0)), (999, (X, D, 12.0))]; vh.giro = [(0, 180)]; vh.olha = [(0, (36, 0)), (99.6, (30, 0)), (101.6, (6, 0)), (C4, (20, 0)), (105.4, (-14, 0)), (999, (-6, 0))]; vh.gestos = [(C3, 106.0, 'ora'), (106.2, 999, 'mao_dada')]; vh.triste = [(0, 1), (105.4, .4)]; vh.folego = [(0, 1.3)]; vh.inclina = [(0, 10), (102, 3)]
vh.extra = lambda t, k, r: r.update(pernas=[-86 * (1 - suave(t, 106.6, 107.6)), -78 * (1 - suave(t, 106.6, 107.6))])
# ================= Cléber e a galinha
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def cleb(t, k):
    if A3 <= t < A4 or A6 <= t < 32.45 or C4 <= t < FIM + .3:
        p = vetor(t, ju.onde); g = math.radians(vetor(t, ju.giro)); up = .42 if A6 <= t < 32.45 else 0; return parado((p[0] - math.sin(g) * .55, -60 + p[1] + .58 + up, p[2] + math.cos(g) * .55), vetor(t, ju.giro), peixe_vivo(t, 1.3 if t < 40 else .4, .6 if A6 < t < 32.4 else 0))
    if 32.45 <= t < A10:      # o balde vazio rola, ele cai no chão
        u = min(1, (t - 32.45) / .75); rola = min(1, max(0, (t - 32.45) / 1.2)); return dict(parado((9.0 + 1.6 * rola - 4.4 * rola + 0, -60 + 1.0 * math.sin(3.14 * u) * (u < 1), .9 + 1.6 * rola + 2.0 * rola), 200, dict(peixe=NADA, agua=NADA)), tomba=[0, 0, 90 * u + 300 * rola, 0, 0, 0])
ep.objeto('cleber', CV, cleb)
def so_peixe(t, k):
    if not 32.45 <= t < C4: return None
    u = min(1, max(0, (t - 32.5) / .85)); vivo = suave(t, 48.4, 49.2); q = peixe_vivo(t, 1.0, 0); q.update(balde=E(1), aro=NADA, agua=NADA, alcD=NADA, alcE=NADA)
    if t < A10:
        fr = max(0, 1 - max(0, t - 34) / 5); p = (9.0 - 2.9 * u, -59.95 + 1.5 * math.sin(3.14 * u) + .10 * abs(S(t * 13)) * fr, .9 + .7 * u); q['peixe'] = E(1, rz=88 * u, ry=14 * S(t * 17) * fr); q['balde'] = E(1); q.update(oD=E(.12 if t > 39.5 else 1, sx=1), oE=E(.12 if t > 39.5 else 1, sx=1), sD=E(1, rz=-10), sE=E(1, rz=10)); r = parado(p, 200, q); return r
    if t < A12 or A16 <= t < BR + 2.4: p = (6.2 - .95, -58.9 + .10 * S(t * 2), 1.7 - .5) if t < A12 else (X + 2.6, -58.9 + .10 * S(t * 2), 2.4); return parado(p, 170 if t < A12 else 0, dict(q, peixe=E(1)))
# o balde do modelo some, fica só o peixe
SV = dict(bonecos.cleber(ep.saida)); im_ = [dict(x) for x in SV['pecas']]; SV['pecas'] = [dict(x, tam=[.02, .02, .02]) if x['nome'] in ('balde', 'aro', 'agua', 'alcD', 'alcE') else x for x in im_]; SV['luz'] = 15; ep.objeto('peixe', SV, so_peixe)
ep.objeto('bolha', dict(bonecos.item_solto(ep.saida, 'bolha', 'minecraft:light_blue_stained_glass'), luz=15), lambda t, k: (lambda p: parado(p, t * 40, (lambda q: dict(g0=peca_em(0, 0, 0, 1.9 * q, 1.9 * q, 1.9 * q, 10 * S(t * 2), 0, 10 * S(t * 1.7)), g1=peca_em(0, 0, 0, 1.6 * q, 1.6 * q, 1.6 * q, 45, t * 30, 45)))(.74 if t < A12 else 1), .6))((5.25, -58.75 + .10 * S(t * 2), 1.2) if t < A12 else (X + 2.6, -58.75 + .10 * S(t * 2), 2.4)) if 48.2 <= t < A12 or A16 <= t < BR + 2.4 else None)
GV = bonecos.galinha(ep.saida); GV['luz'] = 15
def galinha(t, k):
    if not (A13 <= t < A14 or A16 <= t < BR + 2.4 or C4 <= t): return None
    z = -2.6 + 1.5 * suave(t, A13, 61.8) * 2.6 if t < A14 else 0; b_ = suave(t, 62.2, 62.5) if t < A14 else suave(t, A17 - .3, A17) if t < C1 else 0; a = 100 * suave(t, 62.0, 62.4) - 45 * b_ * abs(S(t * 22)) if t < A14 else 100 * b_ - 45 * b_ * abs(S(t * 22)); p = (X, -60 + .5 * b_ * suave(t, 62.4, 64), 1.3 + min(0, z - 1.3) * (1 - suave(t, A13, 61.9)) * .8) if t < A14 else (X - 2.9, -60 + .35 * b_, 2.5) if t < C1 else (X + .7, -58, 8.2); an = 1 - suave(t, 61.7, 61.9) if t < A14 else 0
    return parado(p, 0 if t < C1 else 0, dict(oculos=NADA, asaD=E(1, rz=a), asaE=E(1, rz=-a), pD=E(1, rx=40 * S(t * 14) * an), pE=E(1, rx=-40 * S(t * 14) * an), pescoco=E(1, rx=8 * S(t * 14) * an, ry=ch(t, (61.9, 0), (62.0, 0)))))
ep.objeto('galinha', GV, galinha)
# ================= pedra: entrada, colunas, ataques
PD = random.Random(21); MR = ['stone_bricks', 'cobblestone', 'andesite', 'cracked_stone_bricks']
ep.ev(A2 + .3, *[f'bloco {x} {y} {z} air' for x in range(-5, 7) for y in range(-60, -49) for z in (-19, -18) if (x - .5) ** 2 / 30 + (y + 58) ** 2 / 64 < 1.05]); [ep.fumaca(A2 + .3 + j * .05, X, -56.5, -17.4, 20, q, 3.4) for j in range(4) for q in ('poof', 'campfire_cosy_smoke')]
VP = [(PD.uniform(-5, 5), PD.uniform(.4, 9), PD.uniform(3, 12), PD.uniform(-2, 4), PD.uniform(-3, 3), PD.uniform(.7, 2.0), PD.uniform(-300, 300)) for _ in range(60)]
for q, it in enumerate(('polished_blackstone_bricks', 'cobblestone')): ep.objeto(f'parede{q}', dict(bonecos.item_solto(ep.saida, f'parede{q}', f'minecraft:{it}'), luz=9), lambda t, k, q=q: parado((X, -60, -17.6), 0, {f'g{i}': (lambda u: (lambda T: (lambda w: peca_em(x + vx * w, max(s * .22, y + vy * w - 9 * w * w), vz * w, s, s, s, g * w, g * .6 * w, 0))(min(u, T)))((vy + math.sqrt(vy * vy + 36 * y)) / 18))(t - A2 - .3) for i, (x, y, vz, vy, vx, s, g) in enumerate(VP[q * 30:q * 30 + 30])}) if A2 + .3 <= t < A6 else None)
def surfe(t, k):
    if not A2 + .3 <= t < 11.6: return None
    p = vetor(t, ml.onde); h = max(.05, p[1] if t < 10.4 else p[1] * (1 - suave(t, 10.4, 11.2))); pe = {}
    for i in range(54): u = (i % 9 - 4) / 4; j = i // 9; hh = h * (1 - .13 * j) * (1 - .25 * u * u); pe[f'g{i}'] = peca_em(u * 3.6 + .2 * S(i * 7), max(.2, hh - .5 + .25 * S(t * 9 + i)), .9 - j * 1.15 + .2 * S(i * 3), 2.4, 2.2, 2.4, 20 * S(t * 6 + i), i * 37, 14 * S(i))
    return parado((X, -60, p[2]), 0, pe)
ep.objeto('surfe', dict(bonecos.item_solto(ep.saida, 'surfe', 'minecraft:cobblestone'), luz=10), surfe)
for i, t0 in enumerate((16.9, 17.4, 17.9, 18.4, 22.2, 22.6, 23.0)):
    x0 = (X + (-.8, .9, -.5, .4)[i % 4]); alto = i > 3; ini = (x0, -59.4 if not alto else -54.4, 2.2 if not alto else 5.2); fimz = 7.6 if not alto else 9.0; fy = -57.4 if not alto else -55.0
    ep.objeto(f'pedrao{i}', dict(bonecos.item_solto(ep.saida, f'pedrao{i}', 'minecraft:' + ('stone_bricks', 'cobblestone', 'andesite')[i % 3]), luz=11), lambda t, k, t0=t0, ini=ini, fimz=fimz, fy=fy, x0=x0, alto=alto: (lambda u: parado((ini[0] + (X - ini[0]) * u, ini[1] + (fy - ini[1]) * u + 1.6 * math.sin(3.14 * u), ini[2] + (fimz - ini[2]) * u), t * 400, {f'g{j}': peca_em(.4 * S(j * 2.4), .4 * S(j * 1.7 + 1), .4 * S(j * 3.1), 1.5, 1.5, 1.5, j * 50, j * 80, 0) for j in range(5)}))(min(1, (t - t0) / .42)) if t0 <= t < t0 + .44 else None); vira_cinza(ep, t0 + .42, X, fy - .6, fimz, 40, .4)
for h in range(5): ep.ev(A5b + .05 + h * .15, *[f'bloco {x} {-60 + h} {z} {PD.choice(MR)}' for x in (-1, 0, 1, 2) for z in (2, 3, 4) if h < 4 or 1]); 
ep.ev(24.42, *[f'bloco {x} {y} {z} air' for x in (-1, 0, 1, 2) for z in (2, 3, 4) for y in range(-60, -55)]); [ep.fumaca(24.45 + j * .05, X, -58, 3.4, 16, q, 1.8) for j in range(3) for q in ('poof', 'campfire_cosy_smoke')]
ep.objeto('cacos', dict(bonecos.item_solto(ep.saida, 'cacos', 'minecraft:cobblestone'), luz=10), lambda t, k: parado((X, -60, 3.4), 0, {f'g{i}': (lambda u, T: (lambda w: peca_em(vx * w * .9, max(s * .2, y * .45 + 2 + vy * w - 9 * w * w), -vz * .3 * w, s * .7, s * .7, s * .7, g * w, g * w, 0))(min(u, T)))(t - 24.42, (vy + math.sqrt(vy * vy + 36 * (y * .45 + 2))) / 18) for i, (x, y, vz, vy, vx, s, g) in enumerate(VP[:34])}) if 24.42 <= t < A7 else None)
# ================= água
fitas_de_agua(ep, 'agua', lambda t: (6.2, -60.1, 1.7), lambda t: suave(t, 45.4, 47.0) * (1 - suave(t, A11, A11 + .8)) if 45 < t < A12 else 0, 3, 8.5, 1.5, 2.2, .62, 2.6); gotas_no_ar(ep, 'gotas', (6.2, -60, 1.7), (44.2, 50.4), 90, 8, 8)
aura(ep, 'mar', '#a8ecff', '#2a7cf0', lambda t: (6.2, -60, 1.7), lambda t: ch(t, (45.2, 0), (46.4, 1.7), (A10, 1.5), (A12, 0)) if 45.2 < t < A12 else 0, ondas=[46.4, 47.2, 48.4], tam=1.2, raios=False)
for n_, x in (('canalE', -12.5), ('canalD', 13.5)): ep.objeto(n_, dict(bonecos.item_solto(ep.saida, n_, 'minecraft:light_blue_stained_glass'), luz=15), lambda t, k, x=x: (lambda l: parado((0, -60, 0), 0, {f'g{i}': (lambda u: peca_em(x + (6.2 - x) * u, .2 + 5.5 * math.sin(3.14 * min(1, u * .9)) + .3 * S(i + t * 3), -9 + 20 * ((i * .377) % 1) * (1 - u) + (10.7) * u, .85 * l, .85 * l, .85 * l, i * 40 + t * 90, i * 70, 0))((i / 60 + t * .55) % 1) for i in range(60)}, .7))(suave(t, 44.6, 46.4) * (1 - suave(t, A10 + .3, 49.4))) if 44.6 <= t < 49.5 else None)
onda(ep, 'onda', 48.2, 50.6, -3.0, 11.6, X + 1.4, 7.5, 8.5); [ep.ev(50.6 + j * .05, *[f'particula {q} {X + ep.r.uniform(-4, 4):.2f} {ep.r.uniform(-58, -53):.2f} {11.4 + ep.r.uniform(-2, 2):.2f} {ep.r.uniform(-.4, .4):.2f} {ep.r.uniform(.05, .5):.2f} {ep.r.uniform(-.4, .2):.2f}' for q in ['splash'] * 24 + ['cloud'] * 8]) for j in range(8)]
feixes(ep, 'jatos', [(28.2 + j - .55, 28.2 + j + .12, (9.2, -58.5, 1.5), ((7.8, 9.4, 10.8)[j], -58.8, 4.2), 1.3) for j in range(3)], base=(9, -60, 3))
# ================= vento
TR = [(PD.uniform(0, 1), PD.uniform(0, 6.28), PD.uniform(.5, 1.5)) for _ in range(120)]
for nm, it, a, z, tm in (('torA', 'minecraft:white_stained_glass', 0, 50, 1.7), ('torB', 'minecraft:light_gray_stained_glass', 50, 86, 1.9), ('torC', 'minecraft:gray_concrete_powder', 86, 120, 1.2)):
    ep.objeto(nm, dict(bonecos.item_solto(ep.saida, nm, it), luz=13), lambda t, k, a=a, z=z, tm=tm: (lambda q, c: parado(c, 0, {f'g{i - a}': (lambda u: peca_em(math.cos(f + t * (8 - 3 * u)) * (1.4 + 6.0 * u ** 1.2), 17 * u, math.sin(f + t * (8 - 3 * u)) * (1.4 + 6.0 * u ** 1.2), s * tm * q, s * tm * q, s * tm * q, t * 200 + i * 30, i * 60, 20))((u0 + t * .3) % 1) for i, (u0, f, s) in list(enumerate(TR))[a:z]}))(suave(t, 62.4, 63.8) * (1 - suave(t, A14 + 1.6, A14 + 2.6)), (X, -60, 3.0 + 3.0 * suave(t, 63, 66))) if 62.4 < t < A14 + 2.6 else None)
for k in range(int(57.4 * QPS), int(65.5 * QPS)): t = k / QPS; ep.ev(t, *[f'particula {q} {X + ep.r.uniform(-9, 9):.2f} {ep.r.uniform(-60, -53):.2f} {ep.r.uniform(-8, 12):.2f} {ep.r.uniform(-.1, .1):.2f} {ep.r.uniform(-.02, .1):.2f} {-.55 if t < 63 else .1:.2f}' for q in (['white_ash'] * 9 + ['large_smoke'] * 1 if t < 63.4 else ['cloud'] * 3)])
# ================= fogo
def ms(t, l): r = sh.quadro(ep, t, int(t * QPS)); return onde_mao(r, l) if r is not SUMIDO else (0, -100, 0)
fogo(ep, 'peito', lambda t: (X, -55.35, 14.72), lambda t: (lambda q: (q, 1.4 * q))(ch(t, (69.2, 0), (70.0, .10), (70.8, .22), (CORTE_COR, .9), (71.6, 0))) if 69.2 < t < 71.6 else None)
for n_, l in (('fd', 1), ('fe', -1)): fogo(ep, n_, lambda t, l=l: (lambda q: (q[0], q[1] + .08, q[2]))(ms(t, l)), lambda t: (lambda q: (q, q * 1.5))(ch(t, (CORTE_COR, .9), (72.4, 1.0), (A15, .34), (A17, .4), (A17 + .3, .8), (BR, 1.0), (BR + 1, 0))) if CORTE_COR < t < BR + 1 else None, l + 2)
for i in range(10): sg_ = -1 if i % 2 else 1; j = i // 2; fogo(ep, f'asa{i}', lambda t, sg_=sg_, j=j: (lambda p: (p[0] + sg_ * (.5 + .55 * j) * (1 + .06 * S(t * 7)), -60 + p[1] + 1.05 + .42 * j - .10 * j * j + .16 * S(t * 7 - j * .5), p[2] + (.35 + .1 * j if t < A16 else -.95 - .1 * j)))(vetor(t, sh.onde)), lambda t, j=j: (lambda q: ((.75 - .06 * j) * q, (1.35 - .1 * j) * q))(ch(t, (CORTE_COR, 0), (71.9, 1.1), (73.8, 1.0), (A15, .62), (A16, .55), (A17, .8), (BR, 1.0), (BR + .8, 0))) if CORTE_COR < t < BR + .8 else None, i)
ep.ev(CORTE_COR, *[f'particula flame {X + ep.r.uniform(-.3, .3):.2f} {ep.r.uniform(-56, -54.6):.2f} 14.9 {ep.r.uniform(-.4, .4):.2f} {ep.r.uniform(-.2, .4):.2f} {ep.r.uniform(-.5, .1):.2f}' for _ in range(60)])
# correntes de cinza que prendem o Shed
ep.objeto('presas', dict(bonecos.raios_luz(ep.saida, 4), luz=4), lambda t, k: parado((X, -60, 15), 0, {**{f'g{i}': vara((sx * .75, 5.0, 0), (sx * 7, 5.0 + (5.5 if i < 2 else -4.6), 3.0), .30 * (1 - suave(t, CORTE_COR, CORTE_COR + .3))) for i, sx in enumerate((-1, 1, -1, 1))}, **{f'n{i}': NADA for i in range(4)}}, 0) if t < CORTE_COR + .35 else None)
# cor saindo do Shed (abertura) e os quatro elementos no peito do Rei
def fio(t, k):
    if not t < A1: return None
    a, b = (X, -54.9, 14.9), cor_n(t); return parado((0, -60, 0), 0, {f'g{i}': (lambda u, f: peca_em(a[0] + (b[0] - a[0]) * u + .4 * math.sin(3.14 * u) * math.cos(f), 60 + a[1] + (b[1] - a[1]) * u + .4 * math.sin(3.14 * u) * math.sin(f), a[2] + (b[2] - a[2]) * u, .24, .24, .24, t * 200 + i * 30, i * 50, 0))((i / 46 + t * .9) % 1, i * 2.4 + t * 5) for i in range(46)}, 1)
for nm, it in (('fioA', 'orange_concrete'), ('fioB', 'red_concrete')): ep.objeto(nm, dict(bonecos.item_solto(ep.saida, nm, f'minecraft:{it}'), luz=15), (lambda f_: lambda t, k: f_(t + (.03 if nm == 'fioB' else 0), k) if t < A1 - .05 else None)(fio))
ELE = [('eF', 'minecraft:orange_stained_glass', (X, -58.7, 3.4), 0), ('eT', 'minecraft:cobblestone', (X - 1.5, -58.8, 3.0), 1), ('eA', 'minecraft:light_blue_stained_glass', (X + 1.6, -58.7, 3.0), 2), ('eV', 'minecraft:white_stained_glass', (X - 2.9, -59.3, 3.2), 3)]
for nm, it, o, fz in ELE:
    def raio(t, k, o=o, fz=fz):
        if not A17 + .2 <= t < BR: return None
        b = cor_n(t); l = suave(t, A17 + .2 + .2 * fz, A17 + .9 + .2 * fz); pe = {}
        for i in range(56): u = ((i / 56 + t * 1.3) % 1) * l; f = i * .9 + t * 9 + fz * 1.57; R = .55 * math.sin(3.14 * min(1, u)) + .10; s = .55 + .25 * S(i * 3); pe[f'g{i}'] = peca_em(o[0] + (b[0] - o[0]) * u + R * math.cos(f), 60 + o[1] + (b[1] - o[1]) * u + R * math.sin(f), o[2] + (b[2] - o[2]) * u, s, s, s, t * 300 + i * 30, i * 50, 0)
        return parado((0, -60, 0), 0, pe, 1 if fz != 1 else 0)
    ep.objeto(nm, dict(bonecos.item_solto(ep.saida, nm, it), luz=15), raio)
fogo(ep, 'jatoF', lambda t: (lambda b, u: (X + (b[0] - X) * u, -58.9 + (b[1] + 58.9) * u, 3.4 + (b[2] - 3.4) * u))(cor_n(t), (t * 1.6) % 1), lambda t: (1.2, 1.4) if A17 + .4 < t < BR else None)
# a cor volta
cores_no_ceu(ep, 'volta', BR, C1, lambda t: (X, -56 + 60 * suave(t, BR - .5, C1 + .6), 12 - 2 * (t - BR)), dirc=(.04, -.95, .12), tam=.75); cores_no_ceu(ep, 'ceu', C1, C2 + .1, lambda t: vetor(t, [(C1 - 1.0, (X, -30, 14)), (C2 + 1.0, (-46, 40, 60))]), dirc=(.62, -.62, -.45), tam=1.5)
aura(ep, 'estouro', '#ffffff', '#ffd457', lambda t: (X, -58, 12), lambda t: ch(t, (BR, 0), (BR + .12, 2.4), (C1, .8)) if BR < t < C1 else 0, ondas=[BR + .05, BR + .35, BR + .7, BR + 1.2], tam=2.0, raios=True); aura(ep, 'verde', '#d8ffb0', '#58c832', lambda t: (X + .6, -60, -36), lambda t: 0, ondas=[C1 + .4, C1 + 1.0, C2 + .3, C2 + 1.3], tam=3.4, raios=False)
FL = [(PD.randint(-14, 15), PD.randint(-46, -24)) for _ in range(330)]
for i, (x, z) in enumerate(FL): f_ = PD.choice(['poppy', 'dandelion', 'cornflower', 'allium', 'short_grass', 'short_grass', 'oxeye_daisy', 'pink_tulip', 'azure_bluet']); ep.ev(C1 + .5 + min(4.6, .30 * math.dist((x, z), (1, -36))) * .9, f'bloco {x} -61 {z} grass_block', *([] if abs(x - 1.7) < 2.2 and -46 <= z <= -41 else [f'bloco {x} -60 {z} {f_}']))      # sem flor colada na câmera
for d in range(0, 26): ep.ev(C1 + .3 + d * .16, *[f'bloco {x} -61 {z} grass_block' for x in range(-24, 26) for z in range(-60, -21) if d <= math.dist((x, z), (1, -36)) < d + 1 and not (abs(x - .5) < 2)])
ep.ev(BR + .1, *[f'bloco {x} -39 {z} air' for x in range(-12, 14) for z in range(-6, 20)], *[f'bloco {x} -40 {z} air' for x in range(-12, 14) for z in range(-6, 20)]); ep.ev(C1 - .1, *[f'bloco {x} -57 {z} light[level=14]' for x in (-6, 0, 7) for z in (4, 12)])
for k in range(int(C1 * QPS), int(FIM * QPS), 2): t = k / QPS; ep.ev(t, *[f'particula {q} {(X if t > C3 else X + 2) + ep.r.uniform(-6, 6):.2f} {ep.r.uniform(-58, -54) if t > C3 else ep.r.uniform(-60, -56):.2f} {(11 if t > C3 else -37) + ep.r.uniform(-5, 4):.2f} 0 .02 0' for q in ('cherry_leaves', 'end_rod' if k % 8 == 0 else 'glow')])
cinza(ep, 0, BR, X, 6, 10, 10, 6, (-60, -50)); brasas(ep, A14b, BR, X, 6, 5, 6, 2)
ep.simbolo('juca', 'excl', 52.8, 53.6)
BRANCO = '|colorchannelmixer=rr={}:gg={}:bb={}'      # as lanternas azuis deixavam o fogo verde e a pele verde
ep.camadas = dict(cor='', brilho=.6, crf=24, linhas=[[A2 + .3, A2 + .8], [24.4, 24.9], [32.4, 32.8], [48.2, 48.7], [CORTE_COR, CORTE_COR + .5], [A17 + .2, A17 + .7]], clarao=[[1.55, .06, .4, .5], [A2 + .28, .05, .4, .4], [24.42, .04, .3, .4], [50.55, .05, .5, .5], [CORTE_COR - .05, .06, .6, .8], [BR - .25, .30, 2.0, 1.0]], pretos=[[C1 - .1, C1, .08, .5], [C3 - .4, C3 + .05, .35, .6], [FIM - .5, FIM + 4.6, .5, .3]],
    cores=[cor_(0, A9, 1.42, .78, BRANCO.format(1.2, .97, .93)), cor_(A9, A12, 1.42, 1.0, BRANCO.format(1.2, .97, .97)), cor_(A12, A14b, 1.42, .70, BRANCO.format(1.2, .97, .93)), cor_(A14b, A17b, 1.40, 1.12, BRANCO.format(1.5, .90, .82)), cor_(A17b, BR, 1.40, 1.10, BRANCO.format(1.16, .97, .92)), cor_(BR, C1, 1.25, 1.2), cor_(C1, C3, 1.12, 1.22), cor_(C3, 999, 1.18, 1.16)])
# ================= cenário
m = Mundo(217, 13600); r = m.r; F, B_ = m.F, m.B
for z0 in (-70, -30, 10, 50): F(-75, -61, z0, 0, -61, z0 + 39, 'gray_concrete_powder'); F(1, -61, z0, 75, -61, z0 + 39, 'gray_concrete_powder')
for z0 in (-70, -40, -10, 20, 50): [F(x0, y, z0, x0 + 27, y + 15, z0 + 29, 'air') for x0 in (-58, -30, -2, 26) for y in (-60, -44, -28)]
[m.morro(x, z, a, h, 0., 2.) for x, z, a, h in ((-56, 20, 15, 34), (-50, -44, 14, 24), (-36, 62, 17, 40), (56, 30, 15, 36), (54, -34, 14, 26), (34, 66, 16, 38), (0, 74, 15, 30), (-24, -86, 12, 20), (26, -88, 13, 24))]
m.entulho(-26, -58, 28, -22, 900, lambda x, z: abs(x - 1) < 5)
# castelo por fora
F(-21, -61, -19, 22, -61, 27, 'polished_blackstone'); 
for a, b_ in (((-21, -60, -19), (22, -39, -18)), ((-21, -60, 26), (22, -39, 27)), ((-21, -60, -19), (-20, -39, 27)), ((21, -60, -19), (22, -39, 27))): F(*a, *b_, 'polished_blackstone_bricks')
F(-20, -39, -18, 21, -39, 26, 'gray_concrete')
for x, z, h in ((-22, -20, 34), (21, -20, 34), (-22, 26, 40), (21, 26, 40), (-10, -20, 28), (9, -20, 28)):
    F(x, -60, z, x + 3, -60 + h, z + 3, 'deepslate_bricks'); [F(x + i, -60 + h + 1 + i, z + i, x + 3 - i, -60 + h + 4 + i * 3, z + 3 - i, 'polished_blackstone') for i in range(2)]; [B_(x + a, -58 + 6 * j, z - 1, 'soul_lantern' if False else 'polished_blackstone_button[face=wall,facing=north]') for a in (1,) for j in range(4)]
F(-1, -60, -19, 2, -55, -18, 'iron_block' if False else 'polished_basalt'); F(-1, -61, -58, 2, -61, -20, 'polished_blackstone'); [(F(x, -60, z, x, -57, z, 'polished_blackstone_wall'), B_(x, -56, z, 'soul_lantern')) for x in (-3, 4) for z in (-24, -32, -40, -48)]
# por dentro
F(-19, -61, -17, 20, -61, 25, 'polished_blackstone'); [F(x, -61, z, x + 1, -61, z + 1, 'gray_concrete') for x in range(-19, 20, 2) for z in range(-17, 25, 2) if (x + z) // 2 % 2]; F(-1, -61, -17, 2, -61, 10, 'light_gray_concrete')
for x in (-9, -8, 9, 10):
    pass
for x in (-10, 10):
    for z in (-14, -7, 7, 14, 21): F(x, -60, z, x + 1, -40, z + 1, 'polished_basalt'); F(x - 1, -60, z - 1, x + 2, -60, z + 2, 'polished_blackstone'); F(x - 1, -41, z - 1, x + 2, -40, z + 2, 'polished_blackstone')
for x in (-14, 13): F(x, -61, -10, x + 1, -61, 18, 'water'); F(x, -62, -10, x + 1, -62, 18, 'sea_lantern' if False else 'dark_prismarine'); [B_(x, -62, z, 'sea_lantern') for z in range(-8, 18, 5)]
F(-5, -60, 8, 6, -60, 22, 'polished_blackstone'); F(-5, -59, 9, 6, -59, 22, 'polished_blackstone_bricks'); F(-6, -60, 7, 7, -60, 7, 'polished_blackstone_slab'); F(-1, -59, 8, 2, -59, 8, 'polished_blackstone_slab'); F(-1, -58, 21, 2, -52, 22, 'deepslate_tiles'); [F(x, -58, 21, x, -48, 22, 'polished_basalt') for x in (-3, 4)]
for x in (-12, -5, 4, 11): F(x, -54, 26, x + 2, -43, 27, 'white_stained_glass'); F(x, -54, 28, x + 2, -43, 28, 'light[level=15]')
for z in (-10, 0, 10, 18): [F(x, -53, z, x + 1, -44, z + 2, 'light_gray_stained_glass') for x in (-21, 21)]
F(-6, -39, 2, 8, -39, 18, 'air'); [F(-6 + r.randint(-2, 14), -39, 2 + r.randint(-2, 16), -6 + r.randint(-2, 14), -39, 2 + r.randint(-2, 16), 'air') for _ in range(5)]
for x, z in ((-5, -12), (6, -12), (-5, -4), (6, -4), (-7, 6), (8, 6)): B_(x, -60, z, 'polished_blackstone_wall'); B_(x, -59, z, 'soul_lantern')
for x in (-4, 5): F(x, -58, 9, x, -57, 9, 'polished_blackstone_wall'); B_(x, -56, 9, 'soul_lantern')
F(-6, -52, 20, -5, -44, 20, 'gray_wool'); F(6, -52, 20, 7, -44, 20, 'gray_wool')
for x, y, z, l in ((0, -55, -10, 10), (0, -55, 0, 10), (0, -56, 6, 10), (0, -53, 11, 12), (0, -53, 17, 11), (-7, -56, 0, 9), (8, -56, 0, 10), (8, -56, 6, 9), (-7, -56, 8, 8), (9, -57, -4, 9), (0, -48, 10, 11), (0, -57, 3, 10)): m.se_ar(x, y, z, f'light[level={l}]')
ep.cenario = m.fim()
# ================= som
s_.vento(.005); J, T_, CO_, B, sino = s_.J, s_.T, s_.C, s_.B, s_.sino
def epico(a, b, v=.6): s_.perseguicao(a, b, v); [CO_(t, 1.4, [nota(q + (0, -4, -7, -5)[i % 4]) for q in (-12, 0, 7, 12, 15)], v * .24, .04, 2200) for i, t in enumerate(np.arange(a, b, 1.3333))]
B(0, 1.6, 34, 2.2); CO_(0, 3.4, [nota(q - 12) for q in (0, 6, 7, 13)], .26, .1, 2000); vupt(som, .05, .14, 150, 1600, 3); J('mob/ghast/scream1', .1, .10); [J('fire/fire', .1 + i, .14) for i in range(3)]; sino(1.6, (1319, 1245, 880), .06, 2.2, 2.2); s_.suspense(A1, A2, .09, -5); [T_(A1 + i * .7, .45, 40) for i in range(6)]
J('random/explode1', A2 + .3, .5); J('ambient/nether/basalt_deltas/long_debris1', A2 + .3, .4); B(A2 + .3, 1.8, 34, 2.4); [J(f'dig/stone{1 + i % 4}', A2 + .4 + i * .12, .26) for i in range(24)]; epico(A2 + .4, A5, .62); s_.passos(A3, A4, .2094, .16); [J(f'mob/zombie/wood{1 + i % 3}', A4 + i * .28, .10) for i in range(10)]; [J('mob/endermen/death', 13.9 + i * .6, .13) for i in range(4)]
epico(A5, A6, .66); [(J('random/explode2', t + .42, .2), vupt(som, t, .08, 200, 1500, .4), B(t + .42, .7, 48, .9)) for t in (16.9, 17.4, 17.9, 18.4, 22.2, 22.6, 23.0)]; [J(f'dig/stone{1 + i % 4}', A5b + .05 + i * .15, .28) for i in range(5)]; J('mob/enderdragon/growl2', 23.7, .22); J('random/explode1', 24.44, .44); B(24.44, 1.7, 34, 2.2); J('ambient/nether/basalt_deltas/long_debris2', 24.5, .3)
epico(A6, 32.3, .56); [(J('random/splash', 28.2 + i, .24), J('block/conduit/attack1' if False else 'item/bucket/empty1', 27.7 + i, .2), J('mob/endermen/death', 28.25 + i, .14)) for i in range(3)]; J('mob/enderdragon/growl1', A7, .22); vupt(som, 32.1, .18, 150, 2200, .5); J('random/explode4', 32.45, .3); B(32.45, 1.4, 38, 1.8); [J('random/anvil_land', 32.9 + i * .38, .10 - .03 * i) for i in range(3)]; [J('liquid/splash', 33.4, .14)]; [J(f'step/wet_grass{1 + i % 4}' if False else 'mob/slime/small1', 33.5 + i * .5 + .05 * i * i, .10 - .012 * i) for i in range(6)]
CO_(A8 - 1.6, 9.4, [nota(q - 12) for q in (-3, 4, 9, 12)], .10, 2.0, 1000); s_.tema(A8 + .6, .8, .036, (12, 9, 4, 9, 11, 7, 4), 12, ((-3, 4, 12), (-7, 0, 9), (-5, 2, 11), (-8, 4, 11))); s_.passos(A8, 37.7, .2094, .14); [T_(A9 + i * .5 - .014 * i * i, .3 + .04 * i, 46) for i in range(14)]
CO_(44.2, 4.2, [nota(q) for q in (-12, 0, 7, 12, 16, 19)], .22, 3.4, 2800); J('block/conduit/activate', 45.4, .3); [J(f'liquid/swim{1 + i % 4}', 44.8 + i * .4, .2) for i in range(12)]; B(46.4, 1.4, 38, 2); s_.soco(A10, 1.0, 40); s_.tema(A10 + .1, .28, .06, (0, 7, 12, 16, 19, 16, 12, 19, 24, 19, 16, 12, 19, 24, 28, 24), 12, ((0, 7, 16), (5, 12, 21), (7, 14, 23), (0, 7, 16))); som.por(passa(som.g.normal(0, 1, int(2.6 * SR)), 'band', [80, 1400]) * np.linspace(.02, 1, int(2.6 * SR)) ** 2 * .34, 48.0, 1, .4); J('random/splash', 50.6, .5); B(50.6, 1.8, 34, 2.4); J('mob/enderdragon/hit1', 50.62, .24); alegre(som, A11 + .4, A12, .055, .18, 330, .3); sino(52.9, (1175, 1480, 1760), .06, 3)
B(A12 + .1, 1.6, 34, 2.2); J('mob/enderdragon/growl3' if False else 'mob/enderdragon/growl2', A12 + .2, .3); J('random/explode2', 57.5, .3); som.por(passa(som.g.normal(0, 1, int(6 * SR)), 'band', [100, 800]) * np.sin(np.pi * np.linspace(0, 1, int(6 * SR))) * .26, 57.2, 1, .4); s_.suspense(A12, A13, .12, -5)
[J('mob/chicken/step1', A13 + .1 + i * .2, .10) for i in range(8)]; J('mob/chicken/say1', 61.9, .2); T_(62.2, .6, 60); som.por(passa(som.g.normal(0, 1, int(5 * SR)), 'band', [120, 1100]) * np.sin(np.pi * np.linspace(0, 1, int(5 * SR))) * .40, 62.3, 1, .4); J('mob/chicken/hurt1', 62.4, .18); epico(62.6, A14, .6); s_.soco(62.6, .9, 42)
CO_(A14, 5.0, [nota(q - 12) for q in (0, 7, 12, 16)], .12, 2.6, 1500); [sino(66.9 + i * .55, (nota(q + 12),), .05, 3, 1.4) for i, q in enumerate((0, 4, 7, 12, 11, 12, 16))]; J('fire/ignite', 69.3, .14); [T_(69.4 + i * .3, .3 + .08 * i, 50) for i in range(6)]
J('random/explode1', CORTE_COR, .42); J('mob/ghast/fireball4', CORTE_COR, .3); s_.soco(CORTE_COR, 1.2, 38); s_.tema(CORTE_COR + .1, .36, .06, (0, 7, 12, 16, 19, 24, 23, 19, 21, 19, 16, 12), 12, ((0, 7, 16), (5, 12, 21), (7, 14, 23), (0, 7, 16))); [J('fire/fire', 72 + i * 1.3, .09) for i in range(8)]; B(74.2, 1.0, 44, 1.4); s_.suspense(A15, A16, .06)
[T_(A16 + i * .42, .5 + .05 * i, 48) for i in range(8)]; CO_(A16, 3.6, [nota(q - 12) for q in (0, 7, 12, 16)], .2, 2.4, 2200); s_.soco(A17 + .2, 1.2, 36); epico(A17 + .2, BR - .2, .72); s_.tema(A17 + .3, .30, .065, (12, 16, 19, 24, 23, 19, 16, 19, 21, 24, 28, 31, 28, 24, 26, 28), 12, ((0, 7, 16), (5, 12, 21), (7, 14, 23), (9, 16, 24))); J('block/beacon/activate', A17 + .2, .24); [J('fire/fire', A17 + .3 + i * .8, .14) for i in range(6)]; vupt(som, A17b, .16, 200, 3000, 2.4)
J('random/explode1', BR, .6); J('random/explode3', BR + .1, .4); B(BR, 2.2, 30, 3.0); CO_(BR, 3.0, [nota(q) for q in (0, 7, 12, 16, 19, 24)], .26, .1, 3200); J('ui/toast/challenge_complete' if False else 'random/levelup', BR + .8, .10)
s_.tema(C1, .46, .07, (0, 4, 7, 12, 16, 19, 16, 12, 14, 17, 21, 24, 23, 19, 16, 12), 12, ((0, 7, 16), (-3, 4, 12), (5, 12, 21), (7, 14, 23))); CO_(C1, 7.6, [nota(q) for q in (0, 7, 12, 16, 19)], .16, .8, 2400); [J(f'step/grass{1 + i % 6}', C1 + .4 + i * .12, .04) for i in range(40)]; doce(som, C3 + .2, FIM - .4, .036); s_.soco(FIM + .9, .7, 46); alegre(som, FIM + 1, FIM + 4, .03, .22, 262)
fecha_capitulo(ep, F_, [(FIM + .8, FIM + 4.4, 'CAPÍTULO 8', 74, 470, '#ffb03a'), (FIM + 1.1, FIM + 4.4, 'A PRIMEIRA FLOR', 140, 590, '#ffffff')], eco=.38, sala=.5, dur_sala=2.0)
