"""9. O Cléber SUMIU"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('cleber', sys.argv[1], 78.6, 29); som = ep.som
for f in (('juca', 1.0, 'j', 0, 2.95), ('eu', 4.4, 'e', .16, 2.52), ('juca', 7.2, 'j', 4.5, 7.85), ('eu', 11.0, 'e', 3.64, 5.24), ('juca', 13.0, 'j', 8.7, 12.15), ('eu', 19.1, 'e', 6.2, 8.24), ('juca', 21.5, 'j', 12.88, 15.02), ('juca', 25.6, 'j', 15.78, 18.12), ('juca', 29.7, 'j', 18.76, 21.0), ('juca', 32.7, 'j', 21.86, 23.52),
          ('juca', 35.9, 'j', 24.12, 27.15), ('eu', 39.4, 'e', 9.12, 11.5), ('eu', 43.0, 'e', 12.32, 15.16), ('juca', 46.3, 'j', 27.84, 31.42), ('eu', 50.3, 'e', 15.94, 17.2), ('juca', 56.0, 'j', 32.22, 34.98), ('eu', 62.0, 'e', 17.9, 20.4), ('juca', 65.0, 'j', 35.62, 39.5), ('juca', 74.4, 'j', 39.7, 42.2)): ep.fala(*f)
X, G = .5, 40.5; VA, PR, PG, BA, S3 = 24.9, 32.0, 35.1, 42.6, 69.3          # vaca · prova · pegada · balde · volta para a sala
OL = -58.72                                                             # quem filma está sentado e amarrado
ep.hora = [(0, 18000), (VA - .01, 18000), (VA, 11200), (S3 - .01, 11500), (S3, 18000)]
# ---- câmera
ep.plano(0, VA, [(0, (X, OL, -1.25)), (VA, (X, OL, -1.2))], [(0, (X, -59.55, -.35)), (.75, (X, -59.5, -.35)), (1.25, (X, -58.35, 1.6)), (4.0, (X, -58.3, 1.6)), (12.6, (X, -58.35, 1.6)), (16.6, (X, -58.35, 1.6)), (16.9, (X + 1.5, -58.1, 3.8)), (17.7, (X - .2, -57.7, 3.8)), (18.6, (X - 1.6, -58.1, 3.8)), (19.0, (X, -58.35, 1.6)), (VA, (X, -58.35, 1.6))],
    [(0, 72), (.7, 70), (1.25, 56), (3.6, 40), (4.3, 54), (7.2, 54), (10.3, 46), (12.8, 54), (15.6, 48), (16.9, 66), (18.6, 66), (19.1, 52), (23.4, 38), (VA, 36)])
ep.plano(VA, PR, [(VA, (G, OL, -1.5)), (PR, (G, OL, -1.4))], [(VA, (G + .15, -58.6, 2)), (27.9, (G + .15, -58.6, 2)), (28.2, (G + .75, -58.8, 2)), (29.3, (G + .75, -58.8, 2)), (29.6, (G - .2, -58.5, 1.4)), (31.6, (G - .2, -58.5, 1.4)), (PR, (G + .75, -58.8, 2))], [(VA, 66), (28.0, 62), (28.3, 46), (29.3, 34), (29.6, 54), (31.3, 44), (PR, 44)])
ep.plano(PR, PG, [(PR, (G, OL, -1.4)), (PG, (G, OL, -1.4))], [(PR, (G - .9, -59.5, 1.2)), (32.6, (G - .9, -59.5, 1.2)), (33.0, (G - .4, -58.9, 1.4)), (34.4, (G - .4, -58.7, 1.5)), (PG, (G + 1.2, -58.0, 3))], [(PR, 44), (32.6, 40), (33.0, 66), (PG, 66)])
ep.plano(PG, BA, [(PG, (G, OL, -1.3)), (BA, (G, OL, -1.3))], [(PG, (G, -59.3, .8)), (36.3, (G, -59.4, .6)), (37.0, (G, -59.7, .35)), (38.6, (G, -59.7, .35)), (39.2, (G, -58.4, 1.4)), (41.2, (G, -58.5, 1.4)), (41.6, (G, -59.65, .5)), (BA, (G, -59.4, .7))], [(PG, 60), (36.9, 46), (38.6, 38), (39.3, 52), (41.4, 44), (BA, 52)])
ep.plano(BA, S3, [(BA, (G, OL, -1.3)), (S3, (G, OL, -1.2))], [(BA, (G, -58.4, 1.4)), (43.8, (G, -58.4, 1.4)), (44.4, (G, -59.0, 1.1)), (46.0, (G, -59.0, 1.1)), (46.4, (G, -58.55, 1.4)), (51.6, (G, -58.6, 1.3)), (55.6, (G, -58.65, 1.2)), (56.0, (G, -58.4, 1.4)), (59.4, (G, -58.4, 1.4)), (59.8, (G, -58.75, 1.1)), (61.6, (G, -58.72, 1.1)), (62.0, (G, -58.4, 1.4)), (S3, (G, -58.35, 1.4))],
    [(BA, 54), (44.4, 44), (45.9, 38), (46.5, 54), (51.5, 50), (55.4, 30), (55.9, 60), (59.5, 54), (59.9, 36), (61.6, 28), (62.1, 56), (65, 54), (S3, 32)])
ep.plano(S3, 99, [(S3, (X, OL, -1.35)), (99, (X, OL, -1.3))], [(S3, (X, -58.4, 1.7)), (70.6, (X, -58.4, 1.7)), (71.2, (X + 1.15, -58.85, 1.6)), (73.6, (X + 1.15, -58.85, 1.6)), (74.2, (X, -58.4, 1.7)), (99, (X, -58.4, 1.7))], [(S3, 72), (70.6, 70), (71.3, 48), (73.5, 34), (74.2, 64), (78.6, 56)])
for q in ((.5, .8, 6), (33.05, 1.2, 5), (53.4, .5, 4), (56.1, 1.6, 5), (69.35, .8, 6)): ep.tremor(*q)
# cordas: ficam na frente de quem filma o vídeo inteiro
KD = bonecos.cordas(ep.saida); KD['luz'] = 11
def corda(t, k):
    c = ep.camera(t, k)[0]; g = math.radians(c[3]); s_ = math.radians(0); return parado((c[0] - math.sin(g) * .52, OL - .60 + .012 * S(t * 1.9), c[2] + math.cos(g) * .52), c[3] + 180, {n['nome']: E(1) for n in KD['pecas']})
ep.objeto('corda', KD, corda)
# ---- o Juca detetive
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, RAIZ / 'cenas/poderes/juca-skin.png', True), fase=.6); ju.visual['luz'] = 12
ju.onde = [(0, (X, 0, 1.75)), (.9, (X, 0, 1.62)), (6.6, (X, 0, 1.62)), (7.2, (X, 0, 1.85)), (VA - .01, (X, 0, 1.85)), (VA, (G - .45, 0, 1.45)), (PR - .01, (G - .45, 0, 1.45)), (PR, (G + .9, 0, 1.6)), (32.7, (G + .8, 0, 1.6)), (33.5, (G - .3, 0, 1.4)), (34.4, (G - .2, 0, 1.6)), (PG - .01, (G - .2, 0, 1.6)), (PG, (G, 0, 1.35)), (BA, (G, 0, 1.4)), (S3 - .01, (G, 0, 1.4)), (S3, (X, 0, 1.75)), (99, (X, 0, 1.75))]
ju.giro = [(0, 180), (VA - .01, 180), (VA, 262), (28.8, 262), (29.5, 178), (PR - .01, 178), (PR, 120), (32.6, 90), (33.4, 40), (33.8, 180), (PG, 180), (99, 180)]
ju.olha = [(0, (12, 0)), (1.0, (6, 0)), (4.4, (0, 0)), (7.1, (26, -8)), (9.0, (20, -8)), (9.8, (0, 0)), (12.8, (0, 0)), (16.4, (0, 0)), (19.0, (0, 0)), (21.4, (18, 0)), (22.6, (4, 0)), (VA, (4, 0)), (PR, (8, 0)), (33.6, (0, 0)), (PG, (46, 0)), (38.4, (44, 0)), (39.0, (0, 0)), (41.3, (0, 0)), (41.7, (44, 0)), (BA, (0, 0)), (44.2, (0, 0)), (45.4, (30, 0)), (46.4, (4, 0)), (48.2, (24, 0)), (50.2, (0, 0)), (51.8, (0, 0)), (53.4, (38, 0)), (55.6, (38, 0)), (56.0, (0, 0)), (57.6, (22, 0)), (59.4, (26, 0)), (62, (0, 0)), (64.9, (0, 0)), (S3, (4, 0)), (70.9, (0, 40)), (73.8, (0, 40)), (74.3, (0, 0))]
ju.inclina = [(0, 0), (2.4, 9), (4.4, -5), (7.2, 0), (13, 0), (15.6, 14), (19, 6), (22.6, 12), (VA, 0), (26.8, 8), (30, -9), (PG, 0), (37.4, 7), (40.8, 12), (43.5, -6), (47, 9), (51, 0), (56.4, -10), (58.4, 12), (62.4, 0), (66.8, 9), (S3, 0), (75, -8), (77, 9)]
GESTOS.update(mesa=lambda t: ([-52, 0, 14], [-52, 0, -14]), anota=lambda t: ([-70 + 5 * S(t * 19), -26 + 6 * S(t * 23), 0], [-62, 24, 0]), chora=lambda t: ([-122 + 5 * S(t * 13), -26, 0], [-122 + 5 * S(t * 13 + 1), 26, 0]), lupa=lambda t: ([-66 + 2 * S(t * 3), -8, 0], [-10, 0, -8]), balde=lambda t: ([-10, 0, 8], [-46 + 2 * S(t * 2), 6, 0]), colo=lambda t: ([-62, -34, 0], [-62, 34, 0]))
ju.gestos = [(.3, 4.2, 'mesa'), (4.4, 6.9, 'cruza'), (7.1, 10.5, 'anota'), (11, 12.8, 'cintura'), (13.0, 14.2, 'comemora'), (14.3, 16.6, 'chora'), (18.9, 21.2, 'chora'), (21.5, 24.8, 'dedinhos'), (VA, 28.6, 'aponta'), (29.5, 31.9, 'costas'), (PR, 34.2, 'corre'), (PG, 38.9, 'lupa'), (39.2, 41.2, 'ombros'), (41.4, BA, 'cintura'), (BA, 46.0, 'balde'), (46.2, 55.8, 'colo'), (56.0, 58.6, 'colo'), (58.7, 61.8, 'colo'), (62, 64.8, 'colo'), (65, S3, 'colo'), (S3, 71.0, 'mesa'), (74.3, 76.2, 'ombros'), (76.4, 78.4, 'acena')]
ju.bravo = [(0, 1), (4.3, .8), (10.8, .6), (12.9, 0), (VA - .01, 0), (VA, .9), (31.9, .9), (PR, 1), (PG, .5), (38.9, 0), (64.9, 0), (65.2, .9), (S3, 1), (74.2, .3)]; ju.espanto = [(0, 0), (13, .8), (14.6, .3), (39.2, .2), (40.6, .8), (41.8, 1), (BA, .4), (44.6, .6), (53.4, .2), (54.8, 1), (59, .4), (62, .2)]; ju.triste = [(0, 0), (12.9, 1), (VA - .01, 1), (VA, 0), (46, 0), (46.6, .9), (55.6, .7), (56.0, 0)]
ju.feliz = [(5.0, 5.3), (15.0, 16.5), (57.2, 58.9)]; ju.pulos = [(33.0, 34.2, .10, 5), (56.0, 58.4, .12, 7)]; ju.folego = [(0, 1), (13, 2.2), (VA, 1), (33, 2.4), (PG, 1), (56, 2)]; ju.cor = [(0, 0), (56, .4), (62, .1)]
def passo_(t, k, r):
    if 41.55 <= t < BA: r['pernas'] = [-32 * suave(t, 41.55, 41.8), 0]
ju.extra = passo_
for q in (('veia', 1.6, 4.0), ('excl', 13.0, 14.2), ('veia', 32.7, 34.4), ('excl', 41.75, BA), ('excl', 54.9, 55.9), ('cora', 56.3, 59.2), ('veia', 65.2, 68.8)): ep.simbolo('juca', *q, alt=2.25)
LV = bonecos.lupa(ep.saida); LV['luz'] = 14; ep.objeto('lupa', LV, lambda t, k: parado(vetor(t, [(PG, (G - .22, -59.05, .72)), (36.4, (G - .22, -59.05, .72)), (37.0, (G - .02, -59.35, -.15)), (38.6, (G - .02, -59.35, -.15)), (39.0, (G - .3, -59.1, .75))]), 180, dict({f'r{i}': E(1) for i in range(12)}, cabo=E(1), vidro=E(1))) if PG <= t < 39.2 else None)
# ---- balde do Cléber
CV = bonecos.cleber(ep.saida); CV['luz'] = 13
def balde(t, k):
    if t < BA: return None
    if t >= S3: p, g = (X - 1.05, -59.0, 1.35), 172
    else: p = vetor(t, [(BA, (G + .42, -59.55, 1.22)), (46.0, (G + .42, -59.55, 1.22)), (46.5, (G, -59.27, .98)), (99, (G, -59.27, .98))]); g = 180 + (20 * S((t - 56.2) * 9) if 56.2 < t < 58.6 else 0)
    if t >= 56 and t < 58.6: p = [p[0], p[1] + .12 * abs(S((t - 56) * math.pi * 7 / 2.4)), p[2]]
    sobe = suave(t, 53.2, 54.9) if t < S3 else 1; pis = .12 if int(t * 10) % 31 == 0 else 1
    return parado(p, g, dict(peixe=E(.22 + .78 * sobe, sx=.6 + .4 * sobe, dy=4 * (1 - sobe), rz=4 * S(t * 2.1), ry=5 * S(t * 1.6)), sD=E(1, rz=24), sE=E(1, rz=-24), oD=E(pis, sx=1), oE=E(pis, sx=1), nD=E(1, rz=20 * S(t * 5)), nE=E(1, rz=-20 * S(t * 5))))
ep.objeto('balde', CV, balde)
CH = bonecos.chapeu(ep.saida); CH['luz'] = 13; pecas_ch = {n['nome']: E(1) for n in CH['pecas']}
ep.objeto('ch1', CH, lambda t, k: parado((X - 1.05, -59.0 + .98, 1.35), 172, dict(eixo=E(.62))) if t >= S3 else None)
# ---- vaca e galinha, suspeitas; no fim, todos de detetive
VV = bonecos.vaca(ep.saida); VV['luz'] = 13
def vaca(t, k):
    if VA <= t < PG: return parado((G + .75, -60, 2.3), 200, dict(cab=E(1, rx=6 * S(t * 7) * (t < 29.4) + 4, ry=ch(t, (28.8, 0), (29.9, 0), (30.6, 52), (31.6, 52), (PR, 20)))))
    return parado((X + .1, -60, 3.2), 180, dict(cab=E(1, rx=4 * S(t * 3)))) if t >= S3 else None
ep.objeto('vaca', VV, vaca); ep.objeto('ch2', dict(CH), lambda t, k: parado((X + .1, -58.98 + .02 * S(t * 3), 2.62), 180, dict(eixo=E(.9))) if t >= S3 else None)
GV = bonecos.galinha(ep.saida); GV['luz'] = 14
def galinha(t, k):
    base = dict(cara=E(1), pD=E(1), pE=E(1), oculos=E(.005, sx=.005))
    if PR <= t < PG:
        u = t - 33.35; b = abs(S(t * 13)) if t < 33.2 else 0; foge = u > 0; p = (G - .9, -60, 1.2) if not foge else (G - .9 + 1.5 * u, -60 + 1.9 * u, 1.2 + 1.5 * u); a = 1.2 * abs(S(t * 22)) if foge else 0
        return parado(p, 190 if not foge else 320, dict(base, tronco=E(1, rx=16 * b), pescoco=E(1, rx=36 * b), asaD=E(1, rz=80 * a), asaE=E(1, rz=-80 * a)))
    if t >= S3: v = ch(t, (71.4, 0), (72.2, 46), (73.0, 46), (73.4, 0)); return parado((X + 1.15, -59.0, 1.45), 186, dict(base, tronco=E(1), pescoco=E(1, ry=v), asaD=E(1, rz=10), asaE=E(1, rz=-10)))
ep.objeto('galinha', GV, galinha); ep.objeto('ch3', dict(CH), lambda t, k: parado((X + 1.15, -59.0 + .82, 1.32), 186 - ch(t, (71.4, 0), (72.2, 46), (73.0, 46), (73.4, 0)), dict(eixo=E(.5))) if t >= S3 else None)
ep.objeto('escondido', bonecos.item_solto(ep.saida, 'escondido', 'minecraft:cookie'), lambda t, k: parado((X + 1.42, -58.96, 1.62), 0, dict(g0=[74, 20, 0, 0, 23.4, 0, .42, .42, .42], **{f'g{i}': [80, i * 60, 0, -3 - 2.2 * (i % 3), 23.7, 3 + 1.6 * (i % 2), .07, .07, .07] for i in range(1, 7)})) if t >= S3 else None)
PV = bonecos.placa(ep.saida, 'prova', dict(a=[('PROVA', '#ff5a4a', 230)]), larg=11, alt=6); PV['luz'] = 13; ep.objeto('prova', PV, lambda t, k: parado((G - .9, -59.75, .82), 180, {**{f'a{i}': E(1) for i in range(5)}, 'tab': E(1, rx=-24)}) if PR <= t < PG else None)
PE_ = bonecos.pegada(ep.saida); PE_['luz'] = 13; ep.objeto('pegada', PE_, lambda t, k: parado((G, -59.985, .1), 180, dict(tab=E(1, rx=-90), f=E(1))) if PG - .5 <= t < BA else None)
# ---- cartazes
KV = bonecos.cartaz(ep.saida); KV['luz'] = 11
for i, (x, y, z, g, r_) in enumerate(((X + 1.9, -58.2, 3.93, 180, -4), (X + 1.0, -57.6, 3.93, 180, 6), (X - .1, -57.45, 3.93, 180, -3), (X - 1.1, -57.7, 3.93, 180, 5), (X - 2.0, -58.3, 3.93, 180, -7), (X + 1.1, -58.7, 3.93, 180, 3), (X - 1.2, -58.75, 3.93, 180, -2))): ep.objeto(f'k{i}', dict(KV), lambda t, k, x=x, y=y, z=z, g=g, r_=r_: parado((x, y, z), g, dict(tab=E(1, rz=r_), f=E(1))) if t < VA or t >= S3 else None)
for i, (x, y, z, g) in enumerate(((G + 2.5, -58.2, 3.9, 180), (G - 2.5, -58.3, 3.9, 180), (G - 1.5, -58.2, 5.92, 180), (G + 1.4, -58.0, 6.9, 180), (G - .2, -57.6, 8.9, 180))): ep.objeto(f'j{i}', dict(KV), lambda t, k, x=x, y=y, z=z, g=g, i=i: parado((x, y, z), g, dict(tab=E(1, rz=(4, -5, 6, -3, 2)[i]), f=E(1))) if VA <= t < S3 else None)
# ---- efeitos
luz_ = lambda t, n: ep.ev(t, f'bloco 0 -58 0 ' + (f'light[level={n}]' if n else 'air')); luz_(.45, 14); luz_(.55, 3); luz_(.68, 14); luz_(S3, 3); luz_(S3 + .15, 14); luz_(78.1, 0)
for i in range(26): ep.ev(14.3 + i * .09, f'particula splash {X + (-1) ** i * .16:.2f} -58.35 1.35 {(-1) ** i * .12:.2f} .25 -.05')
for i in range(12): ep.ev(19.0 + i * .18, f'particula splash {X + (-1) ** i * .16:.2f} -58.4 1.5 {(-1) ** i * .1:.2f} .2 -.05')
ep.fumaca(33.3, G - .9, -59.8, 1.4, 4, 'poof', .3)
for i in range(20): ep.ev(53.3 + i * .07, f'particula splash {G + ep.r.uniform(-.2, .2):.2f} -58.7 .98 0 .15 0')
for i in range(9): ep.ev(56.2 + i * .3, f'particula heart {G + ep.r.uniform(-.6, .6):.2f} -57.8 1.2 0 0 0')
for i in range(16): ep.ev(PR + .1 + i * .07, f'particula wax_off {G - .9 + ep.r.uniform(-.2, .2):.2f} -59.6 .95 0 .05 0')
ep.camadas = dict(cor='eq=gamma=1.16:saturation=1.05', brilho=.4, linhas=[[1.0, 1.4], [32.75, 33.5], [54.9, 55.5], [56.05, 56.8]], preto=[78.12, 78.7], preto2=[0, .42])
# ---- cenário
m = Mundo(91, 18000); F, B_ = m.F, m.B; m.volta(30, 2); F(-9, -60, -9, 10, -46, 10, 'air'); F(-9, -61, -9, 10, -61, 10, 'grass_block'); F(20, -60, -14, 60, -44, 22, 'air'); F(20, -61, -14, 60, -61, 22, 'grass_block')
F(-4, -61, -5, 5, -61, 4, 'dark_oak_planks'); F(-4, -60, -5, 5, -55, 4, 'spruce_planks hollow'); F(-4, -60, -5, 5, -60, 4, 'dark_oak_planks hollow'); F(-3, -60, -4, 4, -56, 3, 'air'); F(-4, -55, -5, 5, -55, 4, 'dark_oak_planks')
F(-1, -60, 0, 1, -60, 0, 'spruce_slab[type=top]'); [B_(x, -60, 0, 'dark_oak_planks') for x in (-1, 1)]; B_(-1, -60, 1, 'barrel[facing=up]'); B_(1, -60, 1, 'barrel[facing=up]'); B_(0, -56, 0, 'chain'); B_(0, -57, 0, 'lantern[hanging=true]')
F(3, -60, 3, 4, -58, 3, 'bookshelf'); F(-3, -60, 3, -3, -59, 3, 'bookshelf'); B_(-3, -58, 3, 'candle[candles=2,lit=true]'); B_(4, -60, 1, 'lectern[facing=west]'); B_(-3, -60, 0, 'cauldron'); B_(-3, -56, 3, 'cobweb'); B_(4, -56, 3, 'cobweb'); B_(1, -59, 0, 'candle[candles=1,lit=true]') if False else None
# a praça da investigação
g = 40; F(g - 8, -61, -1, g + 9, -61, 3, 'dirt_path'); F(g, -61, -12, g, -61, 9, 'dirt_path'); m.casa(g - 13, 7, 8, 7, 3, 'white_terracotta', 'spruce_planks'); m.casa(g + 6, 7, 8, 7, 3, 'pink_terracotta', 'dark_oak_planks'); m.casa(g - 4, 9, 8, 6, 4, 'light_blue_terracotta', 'oak_planks')
[F(x, -60, 4, x, -57, 4, 'oak_log') for x in (g - 3, g + 2)]; [F(x - 1, -57, 3, x + 1, -55, 5, 'oak_leaves[persistent=true] keep') for x in (g - 3, g + 2)]; F(g - 2, -60, 6, g - 2, -57, 6, 'spruce_planks'); F(g + 1, -60, 7, g + 1, -57, 7, 'spruce_planks'); m.lampiao(g - 5, 5); m.lampiao(g + 5, 5); B_(g + 3, -60, 3, 'hay_block'); B_(g + 4, -60, 3, 'hay_block'); B_(g + 3, -59, 3, 'hay_block'); B_(g - 4, -60, 4, 'barrel[facing=up]'); B_(g - 4, -59, 4, 'potted_red_tulip')
F(g - 1, -61, 0, g + 1, -61, 1, 'coarse_dirt')
livre = lambda x, z: (-11 < x < 12 and -11 < z < 12) or (20 < x < 60 and -14 < z < 22)
m.floresta(livre, 320, 14, 66, 28, 2); m.flores(lambda x, z: abs(x - g) < 3 and z < 9 or -2 < z < 4 or z > 6 and abs(x - g) < 15, 420, 17, g, 2)
for x, z, a in ((g - 9, 3, 'cherry'), (g + 9, 4, 'cherry'), (g + 14, -4, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(g - 1, -60, -4, g + 1, -57, 3, 'air'); [F(x, -60, 4, x, -57, 4, 'oak_log') for x in (g - 3, g + 2)]
B_(g, -59, 0, 'light[level=15]'); B_(g + 1, -57, 0, 'light[level=15]'); B_(g - 1, -58, 0, 'light[level=13]'); ep.cenario = m.fim()
# ---- som
def noir(a, b, v=.05):
    n = (0, 3, 7, 10, 12, 10, 7, 3); base = 98
    for i, t in enumerate(np.arange(a, b, .42)): som.pizz(t, base * 2 ** (n[i % 8] / 12), v * 1.5); i % 4 == 2 and som.sino(t, (base * 4 * 2 ** (n[(i + 3) % 8] / 12),), v * .35, 3)
    for i, t in enumerate(np.arange(a, b, 1.68)): som.corda(t, 1.5, [base * 2 ** (q / 12) for q in ((0, 7, 15), (-2, 5, 14), (-4, 3, 12), (-5, 2, 11))[i % 4]], v * .8, .4, 900)
som.do_jogo('random/click', .42, .16); som.do_jogo('random/click', .66, .12); som.batida(.45, .6, 50, 1.2); noir(.7, 12.7); [som.do_jogo('item/book/open_flip' + str(1 + i % 3), 7.4 + i * .55, .06) for i in range(5)]
for i, q in enumerate((0, -1, -3, -5, -7, -8)): som.corda(13.0 + i * .95, 1.1, [nota(q), nota(q - 12)], .06, .15, 1700)
vupt(som, 16.75, .05); som.batida(16.95, .7, 52, 1); doce(som, 18.9, 23.4, .022); [som.sino(23.7 + i * .11, (2637,), .016, 20) for i in range(4)]; [som.sino(24.3 + i * .11, (2637,), .016, 20) for i in range(4)]
ambiente(som, .003); noir(VA, PR, .04); som.do_jogo('mob/cow/say1', 28.2, .20); som.do_jogo('mob/cow/say3', 31.4, .05); [som.do_jogo(f'random/eat{1 + i % 3}', PR + .05 + i * .2, .08) for i in range(3)]; alegre(som, 32.6, 34.9, .06, .125, 330); som.do_jogo('mob/chicken/hurt1', 33.35, .2); som.do_jogo('mob/chicken/say2', 34.1, .1); vupt(som, 33.35, .06)
noir(PG, 39.0, .05); som.sino(37.0, (1319, 1976), .04, 4); alegre(som, 39.3, 41.4, .03, .3, 196); som.batida(41.8, .9, 50, 1); arranha(som, 41.75); noir(BA, 46.0, .035)
for i, q in enumerate((0, 3, 7, 3, 5, 8, 12, 8)): som.sino(46.3 + i * .48, (nota(q + 12),), .035, 3, 1.2)
som.corda(51.6, 3.4, [nota(q - 12) for q in (0, 1, 6, 7)], .10, 3.0, 1500); [som.tambor(51.8 + i * .4, .2 + i * .04, 50) for i in range(8)]; som.do_jogo('liquid/swim2', 53.3, .10); som.batida(54.95, 1.1, 46, 1.2); som.corda(55.95, 3.2, [nota(q) for q in (0, 4, 7, 12, 16)], .09, .2, 3000); doce(som, 56.0, 59.5, .045); arranha(som, 59.55)
[som.sino(60.4 + i * .11, (2637,), .016, 20) for i in range(4)]; alegre(som, 62.0, 64.6, .03, .25, 220); som.batida(65.0, .9, 46, 1.2); noir(65.0, S3 - .1, .06); som.do_jogo('random/click', S3, .16); som.do_jogo('random/click', S3 + .15, .12); som.batida(S3 + .02, .8, 50, 1.2); noir(S3 + .2, 73.9, .05); som.do_jogo('mob/cow/say2', 70.2, .06); som.do_jogo('mob/chicken/say1', 71.7, .12); som.sino(72.2, (1568, 1661), .05, 3); alegre(som, 74.2, 78.0, .045); som.do_jogo('random/click', 78.1, .16); som.do_jogo('mob/chicken/say3', 78.25, .10)
ep.legendas(); ep.grava('XLIGHT_R=1.22\nXLIGHT_G=1.16\nXLIGHT_B=1.14\nTM_EXPOSURE=1.12\n', eco=.24)
