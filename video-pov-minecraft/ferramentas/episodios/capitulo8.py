"""O mundo acabou, e a gente controla os elementos · capítulo 8: a primeira flor"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from capitulo import *
ep = Episodio('elementos', sys.argv[1], 66.0, 78); som = ep.som; s_ = Trilha(ep); pl = ep.plano; X = .5
F_ = [('mel', 13.2, 'm7', 4.95, 6.23), ('shed', 26.2, 's7', 11.0, 12.74), ('mel', 29.4, 'm7', 7.2, 8.33), ('juca', 39.6, 'j7', 12.12, 12.85), ('shed', 41.3, 's7', 14.45, 15.7, 'JUCA!'), ('mel', 41.36, 'm7', 9.3, 10.5, ''), ('juca', 49.4, 'j7', 14.05, 18.8)]
for f in F_: ep.fala(*f[:5], .13, .2)
A2, A3, A4, A5, A6, B1, B2, B3, C1, C2, C3, D1, D2, E1, FIM = 4.0, 8.0, 12.2, 16.0, 20.4, 25.4, 28.6, 32.2, 34.6, 39.2, 40.9, 43.0, 46.0, 48.8, 55.4
trk = lambda a, z, f, p=.1: [(a + i * p, f(a + i * p)) for i in range(int((z - a) / p) + 2)]
ep.hora = [(0, 26400), (C3, 27000), (42.6, 27000), (45.2, 36900), (99, 37100)]; FLOR = (X, -60, 14.5)
# ================= câmera
pl(0, A2, [(0, (X - .55, -59.72, 13.2)), (2.2, (X - .7, -59.5, 12.9)), (A2, (X - 1.0, -59.0, 12.2))], [(0, (X, -59.85, 14.5)), (2.2, (X, -59.6, 14.5)), (A2, (X, -59.3, 14.5))], [(0, 34), (A2, 46)], .4)
pl(A2, A3, trk(A2, A3, lambda t: (X - .6, -58.6 + 11.5 * suave(t, A2, A3 + 1), 9.6 - 7.4 * suave(t, A2, A3 + 1))), [(A2, (X, -59.0, 16)), (A3, (X, -56.0, 34))], [(A2, 56), (A3, 66)], .5)
pl(A3, 9.8, [(A3, (-3.6, -58.7, 30.4)), (9.8, (-.6, -58.6, 30.6))], [(A3, (-1.0, -58.4, 36)), (9.8, (.2, -58.3, 36))], [(A3, 58), (9.8, 56)], .4)
pl(9.8, A4, [(9.8, (.05, -57.9, 23.3)), (A4, (-.15, -58.0, 23.7))], [(9.8, (-.35, -58.6, 26.9)), (A4, (-.35, -58.6, 26.6))], [(9.8, 56), (A4, 48)], .4)      # a Mel trazendo o bolo
pl(A4, A5, [(A4, (X + .1, -58.5, 19.4)), (A5, (X, -58.45, 20.0))], [(A4, (X - .5, -58.75, 24)), (A5, (X - .5, -58.75, 24))], [(A4, 54), (A5, 48)], .4)
pl(A5, A6, [(A5, (X - 1.1, -58.75, 20.9)), (A6, (X - 1.5, -58.7, 21.3))], [(A5, (-2.6, -58.7, 23.4)), (A6, (-2.65, -58.62, 23.4))], [(A5, 52), (A6, 40)], .4)
pl(A6, B1, [(A6, (X + 3.6, -57.6, 16.9)), (B1, (X + 2.2, -57.9, 16.4))], [(A6, (X, -58.8, 23)), (B1, (X, -58.8, 23))], [(A6, 58), (B1, 54)], .4)
pl(B1, B2, [(B1, (1.95, -58.3, 22.7)), (B2, (1.85, -58.32, 22.95))], (1.4, -58.42, 24.8), [(B1, 48), (B2, 42)], .4)
pl(B2, B3, [(B2, (-.95, -58.05, 22.3)), (B3, (-.85, -58.1, 22.7))], (-.3, -58.42, 24.8), [(B2, 46), (B3, 38)], .4)
pl(B3, C1, [(B3, (3.6, -58.15, 20.6)), (C1, (3.6, -58.1, 20.9))], (3.0, -58.12, 23.0), [(B3, 48), (C1, 40)], .3)
pl(C1, C2, [(C1, (-1.4, -58.5, 17.8)), (C2, (-.4, -58.45, 18.3))], [(C1, (2.2, -58.5, 19.6)), (C2, (2.6, -58.3, 19.5))], [(C1, 56), (C2, 44)], .5)
pl(C2, C3, [(C2, (.7, -58.35, 19.1)), (C3, (.9, -58.35, 19.15))], (2.6, -58.38, 19.5), [(C2, 46), (C3, 38)], .4)
pl(C3, D1, [(C3, (X + 1.0, -58.4, 20.4)), (D1, (X + .9, -58.35, 20.7))], (X - .2, -58.5, 24.4), [(C3, 60), (D1, 54)], .8)
pl(D1, D2, [(D1, (X - .6, -59.2, 19.2)), (D2, (X - .3, -59.3, 18.6))], [(D1, (X, -57.6, 24)), (44.4, (X, -51, 30)), (D2, (X, -48, 32))], [(D1, 60), (D2, 74)], 1.2)
pl(D2, E1, [(D2, (X, -57.0, 13.0)), (E1, (X, -58.4, 11.6))], [(D2, (X, -50, 34)), (E1, (X, -52, 34))], [(D2, 70), (E1, 62)], .8)
pl(E1, FIM, [(E1, (X + .2, -58.4, 13.7)), (FIM, (X, -58.35, 14.3))], [(E1, (X + .2, -58.25, 16.6)), (FIM, (X, -58.25, 16.6))], [(E1, 58), (FIM, 52)], .5)
pl(FIM, 999, [(FIM, (X, -59.1, 12.6)), (66, (X, -58.6, 9.2))], [(FIM, (X, -57.0, 24)), (66, (X, -53.6, 34))], [(FIM, 58), (66, 64)], .5)
for q in ((37.7, .3, 8), (43.1, 1.8, .9), (46.2, .9, .5)): ep.tremor(*q)
# ================= elenco
sh, ju, ml, te, ni, dc, ir = elenco(ep, 'shed', 'juca', 'mel', 'teo', 'nina', 'deco', 'iris')
GESTOS.update(leva_bolo=lambda t: ([-62, -14, 0], [-62, 14, 0]), encosta=lambda t: ([-10, 0, 10], [-46, 30, 0]), come=lambda t: ([-112 - 12 * abs(S(t * 9)), -28, 0], [-20, 0, -6]), corre_m=lambda t: ([-60, -36, 0], [-60, 36, 0]), convida=lambda t: ([-86 + 10 * S(t * 5), 0, 30], [-86 + 10 * S(t * 5 + 1), 0, -30]))
SAI = lambda i: 57.4 + .15 * i
def mesa(a, x, z, g, i, x2):
    a.onde = [(0, (x, 0, z)), (FIM - .01, (x, 0, z)), (FIM, (x2, 0, 16.0 + .4 * (i % 2)))] + trk(SAI(i), 66, lambda t: (x2, 0, 16.0 + .4 * (i % 2) + 1.9 * max(0, t - SAI(i)))) ; a.giro = [(0, g), (D1 - .01, g), (D1 + .1, g), (D1 + .8, 0), (FIM, 0), (999, 0)]; a.vivo = [(A3, A4 + .02), (A4, B3 + 2.4), (C1, C2 + .001), (C3, E1), (E1, FIM), (FIM, 67)]; a.olha = [(0, (0, 0)), (C3, (0, 0)), (D1, (0, 0)), (43.8, (-26, 0)), (E1, (-22, 0)), (FIM, (-14, 0)), (999, (-14, 0))]; a.espanto = [(0, .1), (C3 - .2, .1), (C3 + .1, .9), (E1, .8), (FIM, .2)]
mesa(ml, X - .85, 24.8, 180, 1, X - 1.05); mesa(sh, X + .85, 24.8, 180, 0, X); mesa(te, 4.5, 21.9, 120, 3, X + 3.4); mesa(ni, -3.8, 21.4, 255, 4, X - 3.4); mesa(dc, -4.6, 25.2, 220, 5, X - 4.35); mesa(ir, 4.5, 24.9, 140, 6, X + 4.6)
ml.onde = [(0, (X - .85, 0, 27.2)), (A4, (X - .85, 0, 26.6)), (13.0, (X - .85, 0, 24.8))] + ml.onde[1:]; ml.gestos = [(A3, 13.1, 'leva_bolo'), (13.8, 15.6, 'cintura'), (B2, B3, 'dedinhos'), (C3, D1, 'manda'), (43.4, E1, 'defende'), (FIM, 57.4, 'punhos2')]; ml.feliz = [(13.9, 15.8), (30.6, B3), (FIM + .6, 58)]; ml.cor = [(0, 0), (B1, .2), (27.8, .4), (29, 1), (B3 + 1, .4), (C1, 0)]; ml.bravo = [(0, 0), (C3 - .1, 0), (C3 + .1, .9), (D1 + .5, 0)]; ml.olha = [(0, (0, 0)), (13.4, (14, 0)), (14.4, (0, 0)), (B1, (0, -24)), (B2, (8, -10)), (29.2, (12, 20)), (30.6, (4, -26)), (C1, (0, 0)), (C3 - .2, (0, 34)), (D1, (0, 34)), (43.8, (-26, 0)), (E1, (-22, 0)), (999, (-14, 0))]; ml.inclina = [(0, 0), (B2, -5), (B3, 0)]
GESTOS.update(punhos2=lambda t: ([-10 - 20 * suave(t, .2, .9), 0, 26], [-10 - 20 * suave(t, .2, .9), 0, -26]))
sh.gestos = [(A4, A5 + 4, 'comemora') if False else (13.9, 15.4, 'comemora'), (B1 + .3, B2, 'mao_peito'), (C3, D1, 'aponta'), (43.4, E1, 'defende'), (FIM, 57.4, 'punhos2')]; sh.feliz = [(14.0, 15.6), (31, B3), (FIM + .6, 58)]; sh.bravo = [(0, 0), (C3 - .1, 0), (C3 + .1, .8), (D1 + .5, 0)]; sh.triste = [(0, 0), (B1, .2), (B2, 0)]; sh.olha = [(0, (0, 0)), (13.4, (14, 0)), (14.4, (0, 0)), (B1, (4, 0)), (26.4, (4, 0)), (26.9, (0, 26)), (B3, (0, 26)), (C1, (0, 0)), (C3 - .2, (0, 20)), (D1, (0, 20)), (43.8, (-26, 0)), (E1, (-22, 0)), (999, (-14, 0))]; sh.pulos = [(13.9, 14.9, .10, 3)]; sh.inclina = [(0, 0), (26, 5), (B2, 0)]
ju.vivo = [(A3, B3), (B3, B3 + .001), (C1, C3), (D1, 67)]; ju.onde = [(0, (2.9, 0, 23.4)), (C1 - .01, (2.9, 0, 23.4)), (C1, (.6, 0, 20.4)), (35.0, (.6, 0, 20.4))] + trk(35.1, 36.9, lambda t: (.6 + 2.0 * suave(t, 34.8, 37.2), 0, 20.4 - .9 * suave(t, 34.8, 37.2))) + [(37.2, (2.62, 0, 19.5)), (D1 - .01, (2.62, 0, 19.5)), (D1, (2.62, 0, 19.5)), (E1 - .01, (2.4, 0, 19.5)), (E1, (X + .2, 0, 16.5)), (FIM - .01, (X + .2, 0, 16.5)), (FIM, (X + 1.25, 0, 16.3))] + trk(SAI(2), 66, lambda t: (X + 1.25, 0, 16.3 + 1.9 * max(0, t - SAI(2))))
ju.giro = [(0, 130), (C1 - .01, 130), (C1, 270), (36.4, 270), (37.0, 90), (D1, 90), (43.6, 90), (44.2, 0), (E1 - .01, 0), (E1, 180), (FIM - .01, 180), (FIM, 0), (999, 0)]; ju.olha = [(0, (0, 0)), (C1, (0, 0)), (37.2, (0, 20)), (37.75, (0, 0)), (C2, (0, 0)), (39.4, (0, 40)), (40.2, (4, -30)), (C3, (0, 0)), (D1, (0, 0)), (44.4, (-24, 0)), (E1, (0, 0)), (51.0, (-4, 8)), (52.2, (0, -6)), (FIM, (-10, 0)), (999, (-14, 0))]
ju.gestos = [(13.9, 15.4, 'comemora'), (A5, B1, 'come'), (37.1, 37.65, 'encosta'), (37.7, 39.3, 'encosta'), (39.5, C3, 'dedinhos'), (43.4, E1, 'defende'), (E1, 51.9, 'convida'), (52.0, 53.6, 'aponta'), (53.7, FIM, 'acena'), (FIM, 57.4, 'punhos2')]; ju.feliz = [(14.0, 15.6), (A5 + .5, A6), (36.4, 37.6), (53.4, 55.2), (FIM + .6, 58)]; ju.espanto = [(0, .1), (37.6, .1), (37.75, 1), (C3, .9), (E1, .3), (FIM, .2)]; ju.triste = [(0, 0), (C2, .5), (E1, 0)]; ju.pulos = [(13.9, 14.9, .10, 3)]; ju.folego = [(0, 1), (37.7, .05), (39.3, .05), (39.5, 2), (E1, 1.3)]
te.gestos = [(13.9, 15.4, 'comemora'), (A5, B1, 'come'), (43.4, E1, 'defende')]; ni.gestos = [(A3, A4, 'acena'), (13.9, 15.4, 'comemora'), (43.4, E1, 'defende')]; dc.gestos = [(A3, 25, 'mostra_e'), (43.4, E1, 'cabecao')]; ir.gestos = [(13.9, 15.4, 'comemora'), (A5, B1, 'cintura'), (43.4, E1, 'defende')]
for a in (te, ni, dc, ir): a.feliz = [(14.0, 15.6), (21, 23.5)]; a.triste = [(0, 0)]
for a in (sh, ju, ml, te, ni, dc, ir): a.vivo = [(x, y) for x, y in a.vivo if y - x > .05]
vh = ep.ator('velho', bonecos.gente(ep.saida, SK / 'rei.png', 'velho'), fase=.6); vh.visual['luz'] = 13; mesa(vh, -2.7, 23.4, 235, 7, X - 2.2); vh.gestos = [(A5 + .3, A6 - 1.2, 'come'), (43.4, E1, 'defende')]; vh.feliz = [(A6 - 1.6, A6 + .4), (21.4, 24.6)]; vh.triste = [(0, .5), (A5 + 2.4, .5), (A5 + 2.8, 0)]; vh.olha = [(0, (16, 0)), (A5 + 2.4, (18, 0)), (A5 + 3.0, (-6, 0)), (43.8, (-26, 0)), (999, (-14, 0))]
# flor na cabeça do velho, cachecol da turma
ep.objeto('florzinha', dict(bonecos.item_solto(ep.saida, 'florzinha', 'minecraft:pink_tulip'), luz=14), lambda t, k: (lambda p: parado((p[0], -60 + p[1] + 2.18, p[2]), 40, dict(g0=peca_em(0, 0, 0, .8, .8, .8, 0, 0, 0))))(vetor(t, vh.onde)) if A3 <= t < E1 or FIM <= t else None)
# ================= Cléber, galinha, bolo
CV = bonecos.cleber(ep.saida); CV['luz'] = 14; ep.objeto('cleber', CV, lambda t, k: None if t < A3 or E1 <= t < FIM else parado((3.05, -59.0, 23.0) if t < E1 else (X + 1.25, -59.42, 16.86 + 1.9 * max(0, t - SAI(2))), 190 if t < 43.8 else 0, (lambda q: (q.update(oD=E(.35, sx=1), oE=E(.35, sx=1), sD=E(1, rz=0), sE=E(1, rz=0)) if B3 + .6 < t < C1 else None, q)[1])(peixe_vivo(t))))
KO = bonecos.coroa(ep.saida); KO['luz'] = 15; ep.objeto('coroa', KO, lambda t, k: parado((3.05, -57.99 + .02 * S(t * 2), 23.0), 190, dict(aro=E(1, rz=5 + 4 * S(t * 2)))) if A3 <= t < E1 else None)
GV = bonecos.galinha(ep.saida); GV['luz'] = 14
def galinha(t, k):
    if t < A2: return None
    x = -1.6 + (t - A2) * .8; an = 1 if t < A3 else 0; p = (x, -60, 17.0) if t < A3 else (X + .1, -59.0, 22.6) if t < E1 else (X - .4, -60, 14.9) if t < FIM else (X - .5, -60, 15.2 + 1.9 * max(0, t - SAI(0)))
    an = an or t > SAI(0); return parado(p, 270 if t < A3 else 180 if t < FIM else 0, dict(oculos=NADA, asaD=E(1, rz=30 * S(t * 26) * (D1 < t < D1 + 1.4)), asaE=E(1, rz=-30 * S(t * 26) * (D1 < t < D1 + 1.4)), pD=E(1, rx=40 * S(t * 14) * an), pE=E(1, rx=-40 * S(t * 14) * an), pescoco=E(1, rx=8 * S(t * 7))))
ep.objeto('galinha', GV, galinha)
BV = bonecos.bolo(ep.saida, RAIZ / 'cenas/voce/skin.png', escrito='98'); BV['luz'] = 13; BP = {n: E(1) for n in ('cora', 'cara', 'nome')}
ep.objeto('bolo', BV, lambda t, k: None if t < A3 or t >= E1 else (lambda p: parado((p[0], -59.02, p[2] - .62) if t < 13.15 else (X - .35, -59.0, 23.4), 180, BP))(vetor(t, ml.onde)))
PV = bonecos.placa(ep.saida, 'gratis', dict(a=[('BOLO: DE GRAÇA', '#ffd84a', 200)]), larg=26, alt=9); PV['luz'] = 13; ep.objeto('gratis', PV, lambda t, k: parado((-5.4, -58.6, 26.4), 200, {f'a{i}': E(1) for i in range(5)}) if A3 <= t < E1 else None)
NV = bonecos.placa(ep.saida, 'encosta', dict(a=[('NÃO ENCOSTA', '#ff5a4a', 220)]), larg=26, alt=9); NV['luz'] = 13; ep.objeto('encosta', NV, lambda t, k: parado((3.86, -57.25, 19.5), 90, {f'a{i}': E(1) for i in range(5)}) if t < E1 else None)
# ================= a flor
ep.objeto('flor', dict(bonecos.item_solto(ep.saida, 'flor', 'minecraft:poppy'), luz=15), lambda t, k: parado(FLOR, 30 + 12 * S(t * 1.3), dict(g0=(lambda u: peca_em(0, .28 * u + .02, 0, 1.25 * u, 1.25 * u, 1.25 * u, 4 * S(t * 2), 0, 5 * S(t * 1.7)))(max(.01, 1.12 * suave(t, .5, 1.5) - .12 * suave(t, 1.5, 1.9))))) if t < 67 else None)
ep.ev(.5, *[f'particula {q} {X + ep.r.uniform(-.2, .2):.2f} -59.9 {14.5 + ep.r.uniform(-.2, .2):.2f} {ep.r.uniform(-.05, .05):.2f} {ep.r.uniform(.02, .1):.2f} {ep.r.uniform(-.05, .05):.2f}' for q in ['composter'] * 12 + ['crit'] * 6]); ep.ev(1.4, *[f'particula {q} {X + ep.r.uniform(-.4, .4):.2f} {ep.r.uniform(-59.7, -59.2):.2f} {14.5 + ep.r.uniform(-.4, .4):.2f} 0 .03 0' for q in ['glow'] * 8 + ['end_rod'] * 4])
aura(ep, 'verde', '#d8ffb0', '#58c832', lambda t: (X, -60, 14.5), lambda t: 0, ondas=[1.5, 2.6, 4.2, 5.2], tam=2.6, raios=False)
VG = random.Random(4); VIVO = []
for x in range(-5, 7):
    for z in range(-2, 60):
        d = math.dist((x, z), (0, 14)); q = VG.random()
        if q < .62 and not (21 <= z <= 25 and -3 <= x <= 4): VIVO.append((2.0 + d * .16, x, z, VG.random()))
for t0, x, z, q in VIVO: ep.ev(t0, f'execute if block {x} -61 {z} minecraft:water run say' if False else f'bloco {x} -61 {z} {"moss_block" if q < .3 else "grass_block"}', *([f'bloco {x} -60 {z} ' + VG.choice(['poppy', 'dandelion', 'cornflower', 'allium', 'short_grass', 'short_grass', 'oxeye_daisy', 'pink_tulip', 'azure_bluet', 'orange_tulip'])] if q > .60 and not (abs(x - .5) < 2.2 and z < 21) and not (-4 <= x <= 5 and 15 <= z <= 26) and not (z > 27 and abs(x - .5) < 2) else []))
for k in range(int(3 * QPS), 66 * QPS, 2): t = k / QPS; ep.ev(t, *[f'particula {q} {X + ep.r.uniform(-7, 7):.2f} {ep.r.uniform(-59, -52):.2f} {22 + ep.r.uniform(-12, 10):.2f} 0 0 0' for q in (['cherry_leaves', 'cherry_leaves'] + (['glow'] if k % 6 == 0 else []) if t < D1 else ['reverse_portal', 'portal', 'cherry_leaves'])])
# ================= alavanca e o céu roxo
ep.ev(37.7, 'bloco 3 -59 19 lever[face=wall,facing=west,powered=true]'); ep.ev(37.72, *[f'particula crit 3.2 -58.5 19.5 {ep.r.uniform(-.3, .1):.2f} {ep.r.uniform(0, .2):.2f} {ep.r.uniform(-.2, .2):.2f}' for _ in range(12)])
PD = random.Random(8); VT = [(PD.uniform(0, 1), PD.uniform(0, 6.28), PD.uniform(.6, 1.5)) for _ in range(150)]; CC = (X, -36, 56)
for nm, it, a, z, tm in (('vA', 'minecraft:purple_stained_glass', 0, 60, 5.2), ('vB', 'minecraft:magenta_stained_glass', 60, 110, 4.4), ('vC', 'minecraft:light_blue_stained_glass', 110, 150, 3.4)):
    ep.objeto(nm, dict(bonecos.item_solto(ep.saida, nm, it), luz=15), lambda t, k, a=a, z=z, tm=tm: (lambda q: parado(CC, 0, {f'g{i - a}': (lambda u: peca_em(math.cos(f + 9 * u + t * (2.4 - 1.2 * u)) * (2 + 25 * u) * q, math.sin(f + 9 * u + t * (2.4 - 1.2 * u)) * (2 + 25 * u) * .82 * q, 14 * (1 - u) ** 2, s * tm * (.35 + .8 * u) * q, s * tm * (.35 + .8 * u) * q, s * tm * (.35 + .8 * u) * q, t * 60 + i * 30, i * 60 + t * 40, 20))(1 - (u0 + t * .10) % 1) for i, (u0, f, s) in list(enumerate(VT))[a:z]}, .9))(suave(t, 43.2, 46.4)) if t > 43.2 else None)
ep.objeto('olho', dict(bonecos.item_solto(ep.saida, 'olho', 'minecraft:white_stained_glass'), luz=15), lambda t, k: (lambda q: parado((CC[0], CC[1], CC[2] + 13), 0, {f'g{i}': peca_em(0, 0, 0, (7 + 3 * i + S(t * 5 + i)) * q, (7 + 3 * i + S(t * 5 + i)) * q, 1.2, 0, 0, t * 40 + i * 30) for i in range(3)}, 1))(suave(t, 44.0, 47.0)) if t > 44 else None)
aura(ep, 'roxo', '#f0b8ff', '#8a2ce0', lambda t: (X, -60, 34), lambda t: ch(t, (43, 0), (44.5, 1.4), (66, 1.6)) if t > 43 else 0, ondas=[43.1, 44.0, 45.2, 46.6], tam=2.6, raios=True)
ep.simbolo('juca', 'excl', 37.8, 38.8); ep.simbolo('mel', 'cora', 30.3, 32.1); ep.simbolo('juca', 'gota', 39.5, 40.8)
ep.camadas = dict(cor='', brilho=.55, crf=23, linhas=[[43.05, 43.5]], clarao=[[1.35, .1, .7, .25], [43.05, .06, .6, .5]], pretos=[[-1, 0, .01, .9], [64.6, 66.5, 1.0, .1]], cores=[cor_(0, A2, 1.32, 1.18), cor_(A2, D1, 1.36, 1.22), cor_(D1, E1, 1.20, 1.18, '|colorbalance=rs=.05:bs=.12:rm=.05:bm=.08'), cor_(E1, FIM, 1.34, 1.15, '|colorchannelmixer=rr=.88:gg=1.0:bb=1.22|colorbalance=rs=.04:bs=.08:rm=.03:bm=.05'), cor_(FIM, 999, 1.32, 1.18, '|colorchannelmixer=rr=.90:gg=1.0:bb=1.18|colorbalance=rs=.05:bs=.12:rm=.05:bm=.08')])
# ================= cenário: a mesma avenida, viva de novo
m = avenida(); r = m.r; F, B_ = m.F, m.B; m.P[1] = 'time set 2400'
for x, z in ((-4, 10), (5, 9), (-4, 21), (5, 26), (-5, 36), (4, 45)): B_(x, -59, z, 'air'); B_(x, -60, z, 'flowering_azalea')
for x, z in ((-5, 6), (-5, 14), (-5, 22), (-5, 32), (6, 6), (6, 14), (6, 22), (6, 32), (6, 42), (-5, 42)): B_(x, -56, z, 'lantern')
F(-6, -60, -5, 6, -55, -3, 'air'); F(-6, -61, -30, 6, -61, -3, 'grass_block')
for x, z, h in ((-5, 28, 4), (6, 30, 4), (-5, 40, 5), (6, 48, 4), (-5, 52, 5), (6, 12, 4), (-5, 4, 4)):
    B_(x, -61, z, 'dirt'); F(x, -60, z, x, -60 + h, z, 'cherry_log'); 
    for dy, R in ((0, 3), (1, 3), (2, 2), (3, 1)):
        for a in range(-R, R + 1):
            for c in range(-R, R + 1):
                if a * a + c * c <= R * R + 1 and r.random() < .9: m.se_ar(x + a, -60 + h + dy, z + c, 'cherry_leaves[persistent=true]')
for _ in range(900): x = r.choice([-6, 6, -7, 5]); z = r.randint(2, 62); y = r.randint(-58, -36); m.P.append(f'execute if block {x} {y} {z} air if block {x + (1 if x > 0 else -1)} {y} {z} #minecraft:stone_bricks run setblock {x} {y} {z} vine[{"east" if x > 0 else "west"}=true]')
for x, z in ((-5, 8), (6, 18), (-5, 18), (6, 26)): B_(x, -60, z, 'moss_block'); B_(x, -59, z, r.choice(['peony', 'pink_tulip', 'red_tulip', 'white_tulip']))
F(-1, -60, 22, 2, -60, 23, 'spruce_slab[type=top]'); F(3, -60, 23, 3, -60, 23, 'barrel[facing=up]'); [B_(x, -59, 22, q) for x, q in ((-1, 'potted_poppy'), (2, 'potted_cornflower'))]; B_(1, -59, 23, 'candle[candles=3,lit=true]')
F(4, -60, 19, 4, -57, 19, 'stone_bricks'); F(4, -56, 19, 4, -56, 19, 'mossy_stone_brick_slab'); B_(3, -59, 19, 'lever[face=wall,facing=west,powered=false]'); F(-6, -60, 26, -5, -59, 26, 'barrel'); B_(-6, -58, 26, 'cake')
F(-3, -60, 12, 4, -60, 20, 'air'); F(-3, -61, 12, 4, -61, 20, 'stone'); B_(0, -61, 14, 'cracked_stone_bricks'); F(4, -60, 19, 4, -57, 19, 'stone_bricks')
for x in range(-5, 7, 1): B_(x, -52, 30, 'chain[axis=x]'); B_(x, -53, 30, ['red_wool', 'yellow_wool', 'light_blue_wool', 'lime_wool', 'pink_wool', 'orange_wool'][x % 6])
m.P = [p for p in m.P if not ('polished_blackstone' in p and 'fill' in p and ' -62 ' in p and False)]
ep.cenario = m.fim()
# ================= som
J, T_, CO_, B, sino = s_.J, s_.T, s_.C, s_.B, s_.sino; ambiente(som, .0025)
J('dig/stone1', .3, .10); J('block/moss/step1' if False else 'dig/grass1', .5, .20); [sino(.6 + i * .16, (nota(q + 24),), .05, 5, 1.0) for i, q in enumerate((0, 4, 7, 12, 16))]; J('random/orb', 1.45, .12); s_.tema(2.0, .40, .066, (12, 16, 19, 24, 23, 19, 21, 19, 17, 16, 14, 12, 16, 19, 24, 28), 12, ((0, 7, 16), (-3, 4, 12), (5, 12, 21), (7, 14, 23))); CO_(2, 9.6, [nota(q) for q in (0, 7, 12, 16, 19)], .15, 1.6, 2300); [J(f'mob/parrot/idle{1 + i % 5}' if False else 'mob/chicken/say1', 5.0, .07) for i in range(1)]; [sino(4.4 + i * .9 + .1 * j, (3100 + 260 * j,), .012, 16, .3) for i in range(6) for j in range(3)]
alegre(som, 8.4, B1 - .2, .046, .2, 330, .25); sino(13.2, (988, 1319, 1661), .06, 3); J('random/eat1', 17.0, .14); J('random/eat2', 17.5, .14); J('random/eat3', 18.0, .14); sino(18.9, (1319, 1661, 1976), .05, 2.6); J('random/eat1', 21.6, .07)
doce(som, B1, B3 - .3, .04); sino(30.35, (1319, 1568, 1976), .05, 3); som.sino(33.0, (330, 311), .05, 3); J('liquid/swim2', 32.9, .06); alegre(som, C1, 37.4, .04, .22, 294, .2); s_.passos(35.1, 37.0, .36, .06, 'grass')
J('random/wood_click', 37.68, .4); J('random/click', 37.7, .4); [[sino(38.2 + j * .55 + i * .13, (4200,), .012, 30, .08) for i in range(3)] for j in range(2)]; som.sino(39.3, (262, 247), .05, 3); arranha(som, 40.75)
J('random/explode3', 43.05, .3); B(43.05, 1.8, 34, 2.6); J('portal/trigger', 43.2, .16); J('block/end_portal/endportal' if False else 'portal/travel', 44.4, .10); CO_(43.1, 5.7, [nota(q) for q in (0, 3, 6, 10, 13, 15)], .20, 1.6, 2800); s_.suspense(43.1, E1, .09); [T_(43.4 + i * .5, .6, 42) for i in range(11)]
alegre(som, E1, FIM, .04, .2, 330, .25); s_.soco(FIM, 1.0, 40); s_.tema(FIM + .1, .42, .07, (0, 7, 12, 16, 19, 24, 23, 19, 21, 24, 28, 31, 28, 24, 23, 24), 12, ((0, 7, 16), (-3, 4, 12), (5, 12, 21), (7, 14, 23))); s_.perseguicao(FIM + .1, 64.6, .36); CO_(FIM, 9.4, [nota(q) for q in (0, 7, 12, 16, 19)], .16, .8, 2400); s_.passos(57.5, 64.8, .42, .10, 'grass')
fecha_capitulo(ep, F_, [(57.0, 60.4, 'NÃO É O FINAL...', 130, 300, '#ffffff'), (60.6, 64.9, 'É O COMEÇO!', 190, 300, '#ffb03a')], eco=.26, sala=.32, dur_sala=1.4)
