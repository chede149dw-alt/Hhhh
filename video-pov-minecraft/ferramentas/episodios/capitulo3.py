"""O mundo acabou, e a gente controla os elementos · capítulo 3: o fogo"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from capitulo import *
ep = Episodio('elementos', sys.argv[1], 87.0, 73); som = ep.som; s_ = Trilha(ep); pl = ep.plano; X = .5
F_ = [('juca', .30, 'j3', 0, 1.75), ('juca', 2.35, 'j3', 2.84, 5.63), ('shed', 6.0, 's3', 0, 2.39), ('shed', 10.0, 's3', 4.06, 5.84), ('shed', 17.0, 's1', 0, 1.6), ('shed', 24.0, 's3', 7.01, 9.29), ('juca', 31.5, 'j3', 6.98, 8.35), ('juca', 42.2, 'j3', 9.55, 11.9), ('shed', 47.6, 's3', 10.63, 14.0), ('juca', 52.8, 'j3', 12.94, 17.28), ('juca', 63.3, 'j3', 17.33, 19.7), ('rei', 72.9, 'r3', 1.55, 5.6), ('rei', 78.2, 'r3', 6.51, 8.95)]
for f in F_: ep.fala(*f[:5], .15 if f[0] == 'rei' else .13, .45 if f[0] == 'rei' else .2)
P2, P3, P4, P5, P6, P7, P8, P9, P10, P11, PO, P12, P13, P14, P15, P15b, P16, R1, R2, R3, FIM = 5.4, 9.4, 12.4, 15.2, 18.6, 19.8, 23.0, 27.5, 30.0, 33.2, 34.4, 37.0, 41.0, 45.4, 52.2, 57.2, 61.6, 66.4, 72.0, 77.4, 82.2
BUM, AP, PO2 = 19.9, 36.4, 35.45           # explosão · a onda apaga
ep.hora = [(0, 13250), (999, 13400)]; zr = lambda t: linha(t, (0, 58), (P2 + .6, 58 - 6.2 * (P2 + .6)), (99, 20)); zf = lambda t: linha(t, (12.2, 34), (15.0, 17.2), (99, 17.2)); trk = lambda a, z, f, p=.1: [(a + i * p, f(a + i * p)) for i in range(int((z - a) / p) + 2)]
# ================= câmera
pl(0, 2.6, trk(0, 2.6, lambda t: (X - .5 + .2 * t, -59.25, zr(t) - 5.6 + .1 * t)), trk(0, 2.6, lambda t: (X + .1, -58.7, zr(t))), [(0, 60), (2.6, 54)], 1.6)
pl(2.6, P2, trk(2.6, P2, lambda t: (X + 3.4, -58.9, zr(t) - 2.6 + .35 * (t - 2.6))), trk(2.6, P2, lambda t: (X + .5, -58.7, zr(t) + .8)), [(2.6, 62), (P2, 56)], 1.5)
pl(P2, P3, [(P2, (X - .9, -58.9, 28.6)), (P3, (X - .7, -58.7, 30.2))], [(P2, (X - .3, -58.7, 34)), (P3, (X - .8, -58.45, 34))], [(P2, 60), (P3, 46)], .9)
pl(P3, P4, [(P3, (X - 2.0, -58.55, 35.9)), (P4, (X - 1.75, -58.5, 35.7))], [(P3, (X - .8, -58.42, 34)), (P4, (X - .8, -58.42, 34))], [(P3, 50), (P4, 44)], .6)
pl(P4, P5, trk(P4, P5, lambda t: (X + 1.6, -53.5, zf(t) - 3.6)), trk(P4, P5, lambda t: (X, -59.5, zf(t) + 1.8)), [(P4, 66), (P5, 62)], 1.4)
pl(P5, P6, [(P5 + i * .2, (X + math.sin(1.0 + i * .085) * (4.9 - .06 * i), -55.4 - .09 * i, 17.2 - math.cos(1.0 + i * .085) * (4.9 - .06 * i))) for i in range(19)], (X, -58.7, 17.2), [(P5, 60), (P6, 46)], .8)
pl(P6, P7, [(P6, (X - 1.7, -58.75, 14.5)), (P7, (X - 1.35, -58.65, 14.9))], [(P6, (X + .1, -58.6, 16.9)), (P7, (X + .15, -58.45, 17.0))], [(P6, 58), (P7, 42)], .8)
pl(P7, P8, [(P7, (X + .9, -58.35, -.6)), (P8, (X + .7, -58.2, .1))], [(P7, (X, -57.4, 17.2)), (P8, (X, -57.0, 17.2))], [(P7, 54), (P8, 60)], .9)
pl(P8, P9, [(P8, (X - .9, -58.9, 14.0)), (P9, (X - .6, -58.7, 14.7))], [(P8, (X, -58.6, 17.2)), (P9, (X, -58.45, 17.2))], [(P8, 60), (P9, 44)], 1.2)
pl(P9, P10, [(P9, (X - 4.2, -52.4, 3.2)), (P10, (X - 2.6, -48.6, 1.4))], [(P9, (X, -57.6, 17.2)), (P10, (X, -57.8, 17.2))], [(P9, 60), (P10, 66)], .6)
pl(P10, P11, [(P10, (X - .7, -59.2, 10.6)), (P11, (X - .4, -59.0, 9.0))], [(P10, (X + .1, -58.6, 6.2)), (P11, (X, -58.6, 6.2))], [(P10, 56), (P11, 50)], 1.1)
pl(P11, PO, [(P11, (X + .5, -58.6, 8.5)), (PO, (X + .3, -58.65, 8.0))], (X, -58.52, 6.76), [(P11, 48), (PO, 38)], .9)
pl(PO, PO2, [(PO, (X + 2.2, -56.2, -1.6)), (PO2, (X + 1.2, -51.6, -2.2))], [(PO, (X, -58.6, 9)), (PO2, (X, -57.2, 14))], [(PO, 62), (PO2, 72)], .9)
pl(PO2, P12, [(PO2, (X + 1.0, -58.95, 22.9)), (P12, (X + .8, -58.7, 22.2))], [(PO2, (X, -57.0, 14.5)), (AP, (X, -57.0, 15)), (P12, (X, -58.6, 17.2))], [(PO2, 64), (P12, 52)], 1.3)
pl(P12, P13, [(P12, (X - 1.7, -59.1, 13.4)), (P13, (X - 1.2, -59.0, 14.3))], [(P12, (X, -59.1, 17.2)), (P13, (X, -59.05, 17.2))], [(P12, 56), (P13, 46)], .5)
pl(P13, P14, [(P13, (X + 2.3, -58.9, 19.7)), (P14, (X + 2.1, -58.75, 19.4))], [(P13, (X + .4, -58.6, 15.2)), (P14, (X + .5, -58.6, 15.2))], [(P13, 52), (P14, 44)], .5)
pl(P14, P15, [(P14, (X + .5, -59.0, 21.4)), (P15, (X - .2, -58.85, 22.3))], [(P14, (X, -59.1, 25.4)), (P15, (X - .5, -58.8, 25.4))], [(P14, 52), (P15, 42)], .4)
pl(P15, P15b, [(P15, (X + .3, -58.8, 22.6)), (P15b, (X + .6, -58.75, 23.0))], [(P15, (X + .25, -58.8, 25.4)), (P15b, (X + .3, -58.75, 25.4))], [(P15, 56), (P15b, 50)], .4)
pl(P15b, P16, [(P15b, (X, -59.3, 28.8)), (P16, (X, -59.0, 29.6))], [(P15b, (X, -57.6, 20)), (59.0, (X, -56.0, 20)), (P16, (X, -55.6, 20))], [(P15b, 60), (P16, 66)], .4)
pl(P16, R1, [(P16, (X + .1, -58.9, 22.5)), (R1, (X + .05, -58.85, 22.2))], [(P16, (X, -58.95, 25.4)), (R1, (X, -58.9, 25.4))], [(P16, 48), (R1, 46)], .6)
pl(R1, R2, [(R1, (-5.7, -42.35, 18.3)), (R2, (-6.0, -42.38, 18.5))], [(R1, (-7.6, -42.55, 19.6)), (R2, (-7.6, -42.5, 19.6))], [(R1, 46), (R2, 34)], .3)
pl(R2, R3, [(R2, (-5.3, -43.7, 21.9)), (R3, (-5.7, -42.9, 21.6))], [(R2, (-8.0, -42.5, 20.4)), (R3, (-8.0, -41.95, 20.4))], [(R2, 52), (R3, 40)], .4)
pl(R3, FIM + .3, [(R3, (-4.6, -43.5, 21.2)), (FIM + .3, (-3.6, -43.0, 21.4))], [(R3, (-8.2, -42.5, 20.4)), (FIM + .3, (-9, -42.4, 20.6))], [(R3, 58), (FIM + .3, 64)], .4)
pl(FIM + .3, 999, (0, 40, 20), (0, 60, 21), 60, .1)
for q in ((BUM, 4.0, 1.8), (24.0, .9, .4), (28.0, .8, 1.0), (34.6, .8, .9), (AP, 3.2, 2.4), (62.3, .5, 6), (79.0, .5, 1.5)): ep.tremor(*q)
# ================= Shed e Juca
sh, ju = elenco(ep, 'shed', 'juca'); BZ = 25.45
sh.vivo = [(0, P10), (PO, R1)]; sh.onde = trk(0, P2, lambda t: (X - 1.15, 0, zr(t) + .5)) + [(P2 + .15, (X - .8, 0, 35.2)), (6.1, (X - .8, 0, 34.0)), (12.1, (X - .8, 0, 34.0))] + trk(12.2, 15.0, lambda t: (X - .8 * (1 - suave(t, 12.4, 14.6)), 0, zf(t))) + [(15.3, (X, 0, 17.2)), (P14 - .01, (X, 0, 17.2)), (P14, (X - 1.08, -.17, BZ)), (999, (X - 1.08, -.17, BZ))]
sh.onde = [(t, p) if not P7 + .2 <= t < P12 else (t, p) for t, p in sh.onde]
sh.giro = [(0, 180), (P2 + .3, 180), (P2 + .75, 0), (P2 + .76, 0), (P3, 0), (11.75, 0), (12.4, 180), (P5, 180), (P14 - .01, 180), (P14, 180), (999, 180)]
sh.olha = [(0, (0, 0)), (P2, (0, 0)), (6.2, (0, 20)), (7.0, (0, 0)), (P3, (0, 0)), (10.0, (0, 0)), (10.4, (8, 24)), (11.6, (4, 24)), (11.9, (0, 0)), (P5, (0, 0)), (15.7, (0, 50)), (16.3, (0, -50)), (16.9, (0, 0)), (P7, (0, 0)), (P8, (-6, 0)), (24.8, (-4, -30)), (26.6, (0, 20)), (P12, (26, 0)), (39.4, (26, 0)), (40.4, (18, 14)), (P13, (0, 14)), (43.0, (-16, 18)), (P14, (26, 0)), (47.2, (28, 0)), (49.4, (6, 34)), (51.8, (6, 34)), (P15, (0, 34)), (P15b, (-20, 0)), (P16, (0, 12)), (62.1, (0, 14)), (62.4, (0, 0)), (999, (0, 0))]
sh.gestos = [(0, P2, 'corre2'), (P2 + .5, 8.6, 'defende'), (9.9, 11.8, 'dedinhos'), (12.2, 15.0, 'corre2'), (15.3, 16.9, 'render'), (17.0, 18.6, 'defende'), (18.7, BUM - .1, 'defende'), (BUM, P9, 'solta_fogo'), (P9, AP, 'solta_fogo'), (AP + .1, P14 - .05, 'joelho'), (P14, 52, 'maos_colo'), (P15, P15b, 'maos_colo'), (P15b, P16, 'solto'), (P16, 62.3, 'solto'), (62.35, 63.2, 'cai'), (63.4, R1, 'maos_colo')]
GESTOS.update(solta_fogo=lambda t: ([-52 + 6 * S(t * 21), 0, 62], [-52 + 6 * S(t * 23 + 1), 0, -62]), maos_colo=lambda t: ([-46 + 2 * S(t * 2), -18, 0], [-46 + 2 * S(t * 2 + .5), 18, 0]), escala=lambda t: ([-66, -20, 0], [-66, 20, 0]), toca_flor=lambda t: ([-62 * suave(t, .2, 1.6), 8, 0], [-10, 0, -14]), majestade=lambda t: ([-30 - 50 * suave(t, 0, .8), 0, 40], [-14, 0, -26]))
sh.espanto = [(0, .9), (P2, .3), (P3, .4), (10.2, 1), (P5, .9), (P7, 1), (AP, .9), (P12 + 1.5, .5), (P13, .4), (P14, .4), (P15, .2), (P15b, .1), (62.2, .1), (62.35, 1), (63.6, .4), (999, .1)]; sh.bravo = [(0, 0), (P2 + .3, .7), (8.6, .7), (P3, 0), (16.9, 0), (17.1, .9), (P7, .2), (999, 0)]; sh.triste = [(0, 0), (P8, 0), (P8 + .4, .8), (AP, .8), (P14, 1), (P15, .9), (55.5, .4), (P15b, 0)]
sh.feliz = [(54.9, 57.1), (59.6, 60.6), (64.4, R1)]; sh.inclina = [(0, 0), (P3, 5), (P5, 0), (P12, 6), (P14, 5), (P15, 6), (56, -4), (P16, 0)]; sh.folego = [(0, 3), (P3, 2.4), (P4, 3), (P8, 4), (P12, 3), (P13, 1.6), (P14, .9)]
def do_shed(t, k, r):
    if AP <= t < P14: r['p'][1] = -60.60; r['pernas'] = [-86, -78]
    if BUM + .1 <= t < AP: f_ = .30 * suave(t, BUM + .1, P8 + .5); r['p'][1] = -60 + f_ + .05 * S(t * 17); r['pernas'] = [7 * S(t * 13), -9 * S(t * 12)]
    if P14 <= t: r['pernas'] = [-84 + 3 * S(t * 1.3), -82 + 3 * S(t * 1.1 + 1)]
sh.extra = do_shed
ju.vivo = [(0, P3), (P7, P8), (P10, P12 + .02), (P13, R1)]; ju.onde = trk(0, P2, lambda t: (X + 1.2, 0, zr(t) + .9)) + trk(P2 + .1, P3, lambda t: (X + 1.35, 0, 37.0 - 6.2 * (t - P2 - .1))) + [(P7 - .01, (X + 1.3, 0, 2.6)), (P7, (X + 1.35, 0, 2.6)), (P10 - .01, (X + 1.35, 0, 3.0)), (P10, (X, 0, 1.2))] + trk(P10 + .1, 30.9, lambda t: (X, 0, 1.2 + 5.8 * (t - P10 - .1))) + [(31.1, (X, 0, 6.1)), (P13 - .01, (X, 0, 6.1)), (P13, (X + .75, 0, 12.6)), (42.0, (X + .7, 0, 15.2)), (P14 - .01, (X + .7, 0, 15.2)), (P14, (X + 1.10, -.17, BZ)), (999, (X + 1.10, -.17, BZ))]
ju.giro = [(0, 180), (P7 - .01, 180), (P7, 0), (P13 - .01, 0), (P13, 0), (P14 - .01, 8), (P14, 180), (999, 180)]; ju.gestos = [(0, P3, 'empurra'), (P7, BUM, 'solto'), (BUM + .05, P8, 'defende'), (P10, 31.2, 'segura_b'), (31.4, P12, 'ergue_b'), (P13, P14 - .05, 'segura_b'), (P14, 52.6, 'maos_colo'), (52.8, 55.2, 'mostra_e'), (55.3, P15b, 'mao_peito'), (P15b, 62.4, 'maos_colo'), (63.2, 65.6, 'ombros')]
GESTOS.update(ergue_b=lambda t: ([-52 - 32 * suave(t, .1, .8), -20, 0], [-52 - 32 * suave(t, .1, .8), 20, 0]))
ju.olha = [(0, (0, 0)), (2.6, (0, 0)), (3.0, (0, 60)), (4.4, (0, 60)), (4.8, (0, 0)), (P2, (0, 0)), (P7, (0, 0)), (P10, (0, 0)), (P13, (6, 0)), (42.0, (22, 0)), (P14, (0, 0)), (47, (4, -24)), (51, (6, -36)), (P15b - .1, (4, -36)), (P15b, (-20, 0)), (P16, (0, 0)), (62.6, (0, -30)), (63.3, (10, -30)), (65, (0, -30)), (999, (0, 0))]
ju.espanto = [(0, .9), (P2, .8), (P7, .6), (BUM, 1), (P10, .5), (31.4, .3), (P13, .2), (P14, .1), (62.3, .1), (62.5, .9), (999, .2)]; ju.bravo = [(0, 0), (31.0, 0), (31.4, .9), (P13, 0), (63.0, 0), (63.3, .6), (65.6, 0)]; ju.feliz = [(43.6, 45.2), (55.6, 57.1), (59.0, 60.4), (65.2, R1)]; ju.triste = [(0, 0), (P14, .4), (52, .2), (P15b, 0)]; ju.inclina = [(0, 4), (P7, 8), (P10, 0), (P13, 0), (P14, -4), (52.8, -7), (P15b, 0), (P16, 0)]; ju.folego = [(0, 3), (P13, 2.4), (P14, 1)]
def do_juca(t, k, r):
    if P14 <= t: r['pernas'] = [-82 + 3 * S(t * 1.5 + 2), -84 + 3 * S(t * 1.2)]
ju.extra = do_juca
# carrinho e Cléber
KV = bonecos.carrinho(ep.saida); KV['luz'] = 12; KP = {n['nome']: E(1.28, sx=1.28, sz=1.34) for n in KV['pecas']}
def carro(t, k):
    if t < P3: p = vetor(t, ju.onde); return parado((p[0], -60 + .02 * abs(S(t * 31)), p[2] - 1.32), 90, KP)
    if P7 <= t < P8: return parado((X + 2.7, -60, 2.9), 60, KP)
    if P14 <= t < R1: return parado((X + 3.1, -60, 26.1), 20, KP)
ep.objeto('carro', KV, carro)
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def cleb(t, k):
    if t < P3: p = vetor(t, ju.onde); return parado((p[0], -59.72 + .02 * abs(S(t * 31)), p[2] - 1.32), 180, peixe_vivo(t))
    if P7 <= t < P8: return parado((X + 2.7, -59.72, 2.9), 0, peixe_vivo(t))
    if P10 <= t < P12 or P13 <= t < P14:
        p = vetor(t, ju.onde); u = suave(t, 31.4, 32.2) if t < P12 else 0; su = suave(t, 33.0, 33.9) if t < P12 else 0; return parado((p[0], -59.42 + .42 * u, p[2] + .52 + .06 * u), 0, peixe_vivo(t, 1 + .5 * su, .7 * su))
    if P14 <= t < R1: q = peixe_vivo(t); a = suave(t, 61.8, 62.1) * (1 - suave(t, 62.9, 63.3)); q['peixe'] = E(1 + .12 * a, ry=q['peixe'][1] * (1 - a), rx=-10 * a); return parado((X, -59.5, BZ), 180 - 62 * a, q)
ep.objeto('cleber', CV, cleb)
# ================= Sombras
RA = [(-80, 4.7), (-20, 5.0), (14, 4.4), (48, 5.0), (150, 4.4), (212, 4.8)]
for i in range(6):
    v = sombra(ep, f'so{i}', i); la = (-2.6, 1.9, -.8, 3.1, 2.4, -3.3)[i]; at = (3.6, 4.4, 5.2, 5.0, 6.4, 6.0)[i]; an, R = RA[i]; an = math.radians(an); p1 = (X + math.sin(an) * R, 0, 17.2 - math.cos(an) * R); w = lambda t, i=i: .22 * S(t * 3.1 + i * 2.1)
    v.vivo = [(0, BUM + .12), (R3, FIM + .3)]; v.onde = trk(0, P2, lambda t: (X + la * .8 + w(t), 0, zr(t) + at + .9), .2) + trk(P2 + .2, P4 - .2, lambda t: (X + la * .85, 0, 48 + at * .7 - 1.25 * (t - P2)), .2) + trk(P4, 14.9, lambda t: (X + la * .75 + w(t), 0, zf(t) + at + .6), .2) + [(15.6, p1), (P6, tuple(a + (c - a) * .20 for a, c in zip(p1, (X, 0, 17.2))))]
    if i == 2: v.onde += [(18.75, (X + .1, 0, 13.4)), (19.2, (X, 1.15, 14.7)), (19.7, (X, .95, 15.5)), (BUM + .12, (X, .8, 15.7))]
    f_ = (-9.6 - (i % 3) * 1.0, 16, 18.6 + .9 * i - (.6 if i > 2 else 0)); v.onde += [(R3 - .01, v.onde[-1][1]), (R3, f_), (999, f_)]
    g1 = math.degrees(math.atan2(-(X - p1[0]), 17.2 - p1[2])); v.giro = [(0, 180), (14.6, 180), (15.6, g1 % 360), (BUM + .2, g1 % 360), (R3 - .01, g1 % 360), (R3, 270), (999, 270)]; v.inclina = [(0, 0), (16, (-1) ** i * 14), (BUM, 0), (R3, 0), (80, (-1) ** i * 12)]
    v.gestos = [(-1, 18.7, 'sombra'), (18.75, BUM + .2, 'cai'), (R3, 999, 'caido')] if i == 2 else [(-1, BUM + .2, 'sombra'), (R3, 999, 'caido')]
    def olhos(t, k, r, i=i):
        if t >= R3: a = suave(t, 79.3 + i * .16, 79.5 + i * .16); r['pecas'].update({n_: (E(1.2 * a, sx=1.2) if a > .03 else NADA) for n_ in ('olD', 'olE')}); r['pecas']['riso'] = NADA
    v.extra = olhos; q = v.onde[-4][1] if i != 2 else (X, 0, 15.6); vira_cinza(ep, BUM + .1, p1[0] * .8 + X * .2 if i != 2 else X, -60, (p1[2] * .8 + 17.2 * .2) if i != 2 else 15.6, 80, .45)
# ================= Rei Cinza
re_ = rei_cinza(ep); re_.vivo = [(R1, FIM + .3)]; re_.onde = [(0, (-8.55, 16.0, 20.35)), (R2 - .01, (-8.55, 16.0, 20.35)), (R2, (-8.0, 16.0, 20.4)), (999, (-8.0, 16.0, 20.4))]; re_.giro = [(0, 242), (R2 - .01, 242), (R2, 296), (R3 - .01, 296), (R3, 276), (999, 276)]; re_.olha = [(0, (22, 0)), (R2, (14, 0)), (72.8, (0, 0)), (999, (2, 0))]; re_.gestos = [(R1 + .2, R2 - .1, 'toca_flor'), (R2, 77.2, 'solto'), (78.0, 999, 'majestade')]; re_.visual['luz'] = 14; re_.bravo = [(0, .6)]; re_.inclina = [(0, 0), (74, 0), (76, 6), (R3, 0), (80, -5)]
nucleo(ep, 'nucleo', lambda t: (lambda p, g: (p[0] - math.sin(math.radians(g)) * .20, -60 + p[1] + 1.32, p[2] + math.cos(math.radians(g)) * .20))(vetor(t, re_.onde), vetor(t, re_.giro)), lambda t: 0 if t < R1 else ch(t, (R1, .5), (69.5, .5), (70.2, 1.1), (R2, .7), (78, .7), (79, 1.25), (FIM, 1.0)), .20)
ep.ev(69.4, 'bloco -8 -43 19 potted_wither_rose'); ep.ev(69.4, *[f'particula {q} {-7.5 + ep.r.uniform(-.15, .15):.2f} {-42.4 + ep.r.uniform(-.2, .2):.2f} {19.5 + ep.r.uniform(-.15, .15):.2f} {ep.r.uniform(-.05, 0):.3f} {ep.r.uniform(0, .06):.3f} {ep.r.uniform(0, .05):.3f}' for q in ['white_ash'] * 14 + ['smoke'] * 8 + ['dust{color:[1.0,0.15,0.1],scale:0.8}'] * 0])
ep.objeto('cor_da_flor', dict(bonecos.item_solto(ep.saida, 'cor_da_flor', 'minecraft:red_concrete'), luz=15), lambda t, k: parado((-7.5, -42.45, 19.5), 0, {f'g{i}': (lambda u: peca_em((-.85 * u) + .10 * S(i * 2 + t * 6) * (1 - u), .12 + .30 * math.sin(3.14 * u) + .06 * S(i * 3) - .02 * u, (.82 * u) + .10 * S(i * 1.3 + t * 7) * (1 - u), .11 * (1 - .4 * u), .11 * (1 - .4 * u), .11 * (1 - .4 * u), t * 200 + i * 30, i * 50, 0) if 0 < u < 1 else NADA)(min(1, max(0, (t - 69.2 - i * .035) / .8))) for i in range(18)}, 1) if 69.2 <= t < 70.8 else None)
# ================= fogo
def ms(t): r = sh.quadro(ep, t, int(t * QPS)); return (onde_mao(r), onde_mao(r, -1)) if r is not SUMIDO else ((0, -100, 0),) * 2
for n_, l in (('fd', 0), ('fe', 1)): fogo(ep, n_, lambda t, l=l: (lambda q: (q[0], q[1] + .05, q[2]))(ms(t)[l]), lambda t, l=l: (lambda q: (q, q * 1.5))(ch(t, (18.85, 0), (19.05, .36), (19.6, .55), (BUM, 1.0), (P8, .72), (AP - .1, 1.0), (AP, 0)) if l == 0 else ch(t, (BUM - .1, 0), (BUM + .2, .9), (P8, .72), (AP - .1, 1.0), (AP, 0))) if 18.85 < t < AP else None, l * 3)
explosao_fogo(ep, 'boom', BUM, (X, -60, 17.2), 3.4, 8.)
for i in range(15):
    a = i * .419 + .15; g = 1.25 + .55 * (i % 3); RR = lambda t, i=i: (2.6 + .7 * (i % 3)) + 1.5 * suave(t, P8, P10)
    fogo(ep, f'roda{i}', lambda t, a=a, RR=RR: (X + math.cos(a) * RR(t), -60.05, 17.2 + math.sin(a) * RR(t)), lambda t, g=g, i=i: (lambda q: (g * q, g * 1.7 * q))(suave(t, 21.5, 23.0) * (.8 + .75 * suave(t, P8 + 1, P11)) * (1 - suave(t, AP - .15, AP + .05)) * (.02 if P8 <= t < P9 and i == 10 else .45 if P8 <= t < P9 and S(a) < -.55 else .02 if PO2 - .04 <= t and S(a) > -.1 else 1)) if 21.5 < t < AP + .05 else None, i)
for i, (x, y, z) in enumerate(((-6.4, -57, 14), (-6.4, -55, 19), (6.2, -57, 16), (6.2, -54, 21), (-6.4, -52, 23), (6.2, -51, 14))): fogo(ep, f'predio{i}', lambda t, x=x, y=y, z=z: (x, y, z), lambda t, i=i: (lambda q: (1.9 * q, 3.6 * q))(suave(t, 25.5 + i * .5, 27.5 + i * .5) * (1 - suave(t, AP - .1, AP + .5))) if 25.5 < t < AP + .5 else None, i * 2)
aura(ep, 'furia', '#ffd36a', '#ff4a10', lambda t: (X, -59.75, 17.2), lambda t: ch(t, (BUM + 1.5, 0), (P8, 1.0), (P10, 1.5), (AP, 0)) if BUM + 1.5 < t < AP else 0, ondas=[24.0, 25.6, 27.6, 28.8], tam=1.15, raios=False)
brasas(ep, 0, P7, X, 24, 5, 20, 2); brasas(ep, BUM + .4, AP, X, 15, 6, 8, 7, (-60, -53)); cinza(ep, 0, P3, X, lambda t: zr(t), 6, 8, 4); cinza(ep, P3, P9, X, 20, 7, 9, 4); cinza(ep, P12, R1, X, 20, 7, 8, 5); cinza(ep, R1, FIM, -8, 20.4, 4, 4, 5, (-46, -40))
L_ = [(0, 17), (3, 15), (-3, 19), (0, 21), (0, 12)]; ep.ev(BUM + 2.6, *[f'bloco {a} -57 {c} light[level=15]' for a, c in L_], 'bloco 0 -57 8 light[level=13]'); ep.ev(AP + .02, *[f'bloco {a} -57 {c} air' for a, c in L_], 'bloco 0 -57 8 air', *[f'bloco {int(.5 // 1) + dx} -59 {17 + dz} air' for dx, dz in ((0, 0), (4, 0), (-4, 0), (0, 4), (0, -4))])
# ================= a onda do Cléber
onda(ep, 'onda', PO - .1, AP, 1.5, 17.6, X, 4.6, 7.4); aura(ep, 'mar', '#a8ecff', '#2a7cf0', lambda t: (X, -60, 6.2), lambda t: ch(t, (33.2, 0), (34.2, 1.4), (35.4, 1.0), (P12, 0)) if 33.2 < t < P12 else 0, ondas=[33.9, 34.4], tam=1.0, raios=False); gotas_no_ar(ep, 'gotas', (X, -60, 6.2), (33.2, 35.6), 60, 4, 5)
for j in range(9): ep.ev(AP + j * .05, *[f'particula {q} {X + ep.r.uniform(-3.5, 3.5):.2f} {ep.r.uniform(-59.8, -56.5):.2f} {17.2 + ep.r.uniform(-3.5, 3.5):.2f} {ep.r.uniform(-.3, .3):.2f} {ep.r.uniform(.05, .4):.2f} {ep.r.uniform(-.3, .3):.2f}' for q in ['splash'] * 22 + ['cloud'] * 9 + ['campfire_cosy_smoke'] * 3])
for k in range(int((AP + .4) * QPS), int((P14 + 1) * QPS), 3): t = k / QPS; ep.ev(t, *[f'particula {q} {X + ep.r.uniform(-4, 4):.2f} {ep.r.uniform(-60, -59.4):.2f} {17.2 + ep.r.uniform(-4, 4):.2f} 0 {ep.r.uniform(.02, .07):.3f} 0' for q in (['campfire_cosy_smoke'] if k % 9 == 0 else []) + ['cloud'] * (2 if t < 40 else 1)]); t < P14 and ep.ev(t, f'particula falling_water {X + ep.r.uniform(-.35, .35):.2f} {ep.r.uniform(-59.6, -58.8):.2f} {17.2 + ep.r.uniform(-.3, .3):.2f} 0 0 0')
ep.objeto('jato', dict(bonecos.item_solto(ep.saida, 'jato', 'minecraft:light_blue_stained_glass'), luz=15), lambda t, k: parado((X, -59.02, BZ - .12), 0, {f'g{i}': (lambda u: peca_em(-1.02 * u, .30 * u + .22 * math.sin(3.14 * u), -.10 * u + .03 * S(i * 9), .17, .17, .17, t * 300, i * 40, 0) if 0 < u < 1 else NADA)(((t - 62.1) * 3.6 - i * .11)) for i in range(24)}, .8) if 62.1 <= t < 63.2 else None)
for j in range(12): ep.ev(62.4 + j * .055, *[f'particula splash {X - 1.08 + ep.r.uniform(-.2, .2):.2f} {-58.62 + ep.r.uniform(-.2, .2):.2f} {BZ - .3:.2f} {ep.r.uniform(-.2, .2):.2f} .2 {ep.r.uniform(-.3, 0):.2f}' for _ in range(5)])
cores_no_ceu(ep, 'ceu', P15b - .3, P16, lambda t: vetor(t, [(P15b - 2.5, (46, 34, -86)), (P16 + 1.0, (-22, -8, -88))]), dirc=(.80, .50, -.16), tam=2.6)
ep.fumaca(P2 + .55, X - .8, -59.8, 34.3, 10, 'poof', .4)
ep.camadas = dict(cor='', brilho=.55, crf=23, linhas=[[0, .5], [2.6, 3.0], [12.4, 12.9], [18.75, 19.2], [BUM, BUM + .5], [34.4, 34.9]], clarao=[[BUM - .03, .04, .5, .85], [AP - .03, .05, .9, .7], [24.0, .05, .3, .2], [70.2, .05, .4, .2]], pretos=[[P14 - .3, P14, .28, .5], [R1 - .5, R1 + .1, .45, .7], [FIM - .5, FIM + 4.5, .5, .3]],
    cores=[cor_(0, P7, 1.24, 1.10), cor_(P7, AP, 1.14, 1.12), cor_(AP, P14, 1.38, 1.0), cor_(P14, R1, 1.42, 1.08), cor_(R1, 999, 1.42, .72)])
# ================= cenário
m = avenida(); F, B_ = m.F, m.B; m.P[1] = 'time set 13250'
F(-2, -60, 25, 3, -60, 25, 'smooth_stone_slab'); B_(4, -60, 25, 'cobblestone'); B_(0, -58, 22, 'light[level=10]'); B_(1, -57, 28, 'light[level=7]'); B_(-2, -58, 24, 'light[level=8]')
F(-17, -44, 18, -6, -36, 23, 'air'); F(-6, -45, 18, -6, -45, 23, 'cracked_stone_bricks'); B_(-8, -44, 19, 'chiseled_stone_bricks'); B_(-8, -43, 19, 'potted_poppy'); B_(-7, -42, 21, 'light[level=13]'); B_(-10, -42, 18, 'light[level=9]'); B_(-6, -42, 18, 'light[level=12]'); [B_(x, -44, z, q) for x, z, q in ((-13, 18, 'cobblestone_wall'), (-14, 23, 'cobblestone'), (-12, 23, 'cobblestone_slab'), (-15, 19, 'soul_lantern'), (-11, 23, 'dead_bush'))]
for z in (60, 48, 38, 28): B_(0, -57, z, 'light[level=8]')
ep.cenario = m.fim()
# ================= som
s_.vento(.006); J, T_, CO_, B, sino = s_.J, s_.T, s_.C, s_.B, s_.sino
B(0, 1.2, 44, 1.6); s_.perseguicao(0, P3 - .6, .5); s_.passos(.05, P2, .2094, .14); [J('minecart/base', .1 + i * 1.5, .14) for i in range(6)]; [J(f'mob/endermen/idle{1 + i % 5}', .6 + i * .8, .10) for i in range(6)]; J('mob/enderdragon/growl1', .1, .10); s_.suspense(0, P3, .08); J('mob/ghast/scream1', 4.6, .09)
s_.suspense(P3, P4, .07); sino(10.0, (392, 370), .05, 4); [T_(9.6 + i * .7, .35, 48) for i in range(4)]; arranha(som, 11.9); s_.perseguicao(P4 - .2, P5, .5); s_.passos(12.3, 15.0, .2094, .15); s_.suspense(P5, P6, .10); [T_(15.3 + i * .33, .3 + .04 * i, 50) for i in range(10)]; J('mob/endermen/scream1', 18.72, .22); vupt(som, 18.7, .12, 200, 2200, .7); J('fire/ignite', 18.86, .32); CO_(18.8, 1.1, [nota(q) for q in (0, 1, 6, 7)], .17, .9, 3000)
J('random/explode1', BUM, .5); J('mob/ghast/fireball4', BUM, .3); B(BUM, 1.8, 34, 2.6); CO_(BUM, 3.6, [nota(q - 12) for q in (0, 7, 12, 15, 19)], .24, .05, 2600); J('mob/endermen/death', BUM + .1, .16); J('mob/endermen/death', BUM + .3, .10)
[J('fire/fire', BUM + .5 + i * .8, .10 + .015 * i) for i in range(18)]; s_.perseguicao(P8, AP - .3, .34); s_.suspense(P8, AP, .11, 1); [J('mob/ghast/fireball4', t, .16) for t in (24.0, 25.6, 27.6, 28.8)]; [B(t, .8, 44, 1.2) for t in (24.0, 25.6, 27.6, 28.8)]; CO_(P9, 2.6, [nota(q) for q in (0, 3, 7, 12, 15)], .17, 1.2, 2200); s_.passos(30.1, 31.0, .2094, .16)
J('block/conduit/activate', 33.2, .26); J('mob/elder_guardian/curse' if False else 'block/beacon/power1', 33.3, .14); CO_(33.2, 3.2, [nota(q) for q in (0, 7, 12, 16, 19, 24)], .24, 1.8, 3000); [J(f'liquid/swim{1 + i % 4}', 34.3 + i * .35, .22) for i in range(6)]; som.por(passa(som.g.normal(0, 1, int(2.2 * SR)), 'band', [80, 1400]) * np.linspace(.02, 1, int(2.2 * SR)) ** 2 * .30, 34.3, 1, .4); J('random/splash', AP, .45); B(AP, 1.7, 36, 2.4); J('random/fizz', AP + .12, .34); J('random/fizz', AP + .5, .2)
[som.sino(38 + i * .9, ((1568, 1319, 1760, 1175)[i % 4],), .018, 6, .8) for i in range(4)]; J('random/fizz', 38.6, .06); [J('block/pointed_dripstone/drip_water1' if False else 'liquid/swim2', 39.5, .03)]; s_.passos(P13 + .1, 42.0, .42, .10); sino(44.3, (1175, 1480, 1760), .05, 3.4)
doce(som, P14 + .4, P15b - .2, .032); s_.tema(P15b, .27, .055, (0, 7, 12, 16, 19, 16, 12, 7, 9, 16, 21, 24, 23, 19, 16, 12), 12, ((0, 7, 16), (-3, 4, 12), (-7, 0, 9), (-5, 2, 11))); CO_(P15b, 4.6, [nota(q) for q in (0, 7, 12, 16, 19)], .10, 1.2, 1700); vupt(som, 57.4, .04, 600, 3200, 3.6)
J('liquid/swim3', 62.1, .18); J('random/splash', 62.4, .16); sino(62.4, (988, 932), .05, 5); alegre(som, 63.2, R1 - .5, .045, .2, 294)
CO_(R1, 6.2, [nota(q - 24) for q in (0, 1, 7, 12)], .24, 2.0, 700); J('ambient/nether/soulsand_valley/whisper1', R1 + .4, .12); J('ambient/cave/cave13', 67.4, .10); [T_(67 + i * 1.1, .4, 40) for i in range(5)]; sino(69.4, (1319, 1245, 880), .06, 2.2, 2.2); J('mob/wither/ambient1', 69.6, .07) if False else None; vupt(som, 69.2, .06, 200, 900, 1.4)
B(R2, 1.4, 36, 2.4); CO_(R2, 9.8, [nota(q - 24) for q in (0, 7, 12, 13, 19)], .24, .8, 1000); s_.suspense(R2 + .2, FIM, .08, -5); [T_(R3 + i * .55, .5, 40) for i in range(9)]; [J(f'mob/endermen/idle{1 + i % 5}', 79.3 + i * .16, .10) for i in range(6)]; B(79.0, 1.4, 34, 2.4); J('mob/enderdragon/growl2', 80.6, .16); s_.soco(FIM + .9, 1.2, 40)
fecha_capitulo(ep, F_, [(FIM + .8, FIM + 4.4, 'CAPÍTULO 4', 74, 470, '#ffb03a'), (FIM + 1.1, FIM + 4.4, 'A FORTALEZA', 150, 590, '#ffffff')], eco=.34, sala=.42, dur_sala=1.8)
