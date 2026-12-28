"""10. O dia que eu paguei"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('juros', sys.argv[1], 88.0, 31); som = ep.som
for f in (('eu', .4, 'e', 0, 5.0), ('mel', 6.7, 'm', .08, 1.75), ('eu', 9.0, 'e', 5.78, 7.8), ('mel', 11.8, 'm', 2.78, 6.85), ('eu', 18.0, 'e', 8.7, 12.95), ('mel', 26.7, 'm', 7.5, 9.1), ('eu', 29.0, 'e', 13.44, 14.06), ('mel', 30.3, 'm', 9.76, 13.62), ('eu', 35.7, 'e', 15.1, 18.7), ('mel', 41.0, 'm', 14.35, 16.45), ('eu', 45.0, 'e', 19.52, 21.16),
          ('juca', 51.7, 'j', .7, 4.66), ('eu', 55.9, 'e', 22.28, 23.1), ('juca', 57.3, 'j', 6.3, 10.05), ('mel', 61.6, 'm', 17.08, 17.92), ('mel', 64.6, 'm', 18.6, 20.35), ('eu', 67.1, 'e', 23.88, 24.95), ('mel', 69.0, 'm', 21.35, 22.36), ('eu', 73.9, 'e2', 0, 2.7), ('mel', 76.8, 'm2', 1.08, 6.6), ('mel', 82.9, 'm', 22.6, 25.95)): ep.fala(*f)
OL, BX = -58.38, 60.; CL_, AB, PU, MA = 47.0, 49.3, 52.1, 72.6          # rosto dela · os dois no pôr do sol · Juca · manhã seguinte
P = lambda l, y, f: (-f, y, .5 + l)                                     # esquerda da imagem, altura, para a frente (o pôr do sol fica à frente)
V_ = lambda ks: [(t, P(*v)) for t, v in ks]
ep.hora = [(0, 12050), (MA - .01, 12350), (MA, 22950), (99, 23000)]
# ---- câmera
ep.plano(0, CL_, V_([(0, (0, OL, -.55)), (4.6, (0, OL, -.55)), (5.4, (0, OL, -.8)), (47, (0, OL, -.85))]),
    V_([(0, (0, -58.95, 1.05)), (4.5, (0, -58.92, 1.05)), (5.2, (0, -58.5, 1.6)), (16.2, (0, -58.48, 1.6)), (17.2, (0, -58.7, 6)), (24.6, (0, -59.05, 14)), (25.4, (0, -58.9, 10)), (26.7, (-.12, -58.55, 1.6)), (35.0, (0, -58.5, 1.6)), (35.9, (0, -58.62, 3)), (36.3, (0, -59.15, 1.0)), (37.4, (0, -59.15, 1.0)), (38.0, (0, -58.55, 3)), (47, (0, -58.46, 3))]),
    [(0, 56), (3.0, 46), (4.6, 50), (5.4, 52), (8.4, 38), (9.2, 50), (11.8, 48), (15.8, 38), (16.8, 54), (22.0, 44), (24.4, 24), (25.0, 26), (26.6, 66), (28.4, 58), (30.4, 50), (34.2, 46), (35.2, 58), (38.4, 50), (40.8, 42), (43.4, 36), (44.8, 50), (47, 44)])
ep.plano(CL_, AB, V_([(CL_, (.1, OL - .02, 1.6)), (AB, (.06, OL - .02, 1.75))]), P(0, -58.44, 2.9), [(CL_, 44), (AB, 34)])
ep.plano(AB, PU, V_([(AB, (2.5, -58.75, -2.9)), (PU, (2.1, -58.7, -2.6))]), V_([(AB, (-.5, -58.9, 1.0)), (51.3, (-.5, -58.9, 1.0)), (51.6, (-.45, -58.9, 1.9)), (PU, (-.45, -58.9, 1.9))]), [(AB, 66), (51.3, 63), (PU, 56)])
ep.plano(PU, MA, V_([(PU, (0, OL, -.6)), (62.4, (0, OL, -.5)), (64.2, (0, OL, -.75)), (MA, (0, OL, -.8))]),
    V_([(PU, (-.95, -58.45, 2.3)), (55.8, (-.95, -58.45, 2.3)), (58.7, (-.95, -58.5, 2.2)), (59.1, (-1.0, -58.52, 1.7)), (61.3, (-1.0, -58.5, 1.7)), (61.65, (.32, -58.48, 2.2)), (62.35, (.32, -58.48, 2.2)), (62.6, (-.95, -59.2, 2.3)), (63.4, (-.95, -59.4, 2.3)), (64.1, (.2, -58.48, 2.0)), (70.2, (.2, -58.48, 2.0)), (71.2, (.1, -58.75, 7)), (MA, (0, -58.8, 12))]),
    [(PU, 60), (55.4, 48), (55.9, 58), (58.6, 54), (59.1, 44), (61.2, 32), (61.6, 52), (62.6, 58), (64.2, 54), (66.4, 44), (67.0, 52), (70.0, 42), (70.8, 52), (MA, 40)])
ep.plano(MA, 99, [(MA, (BX, -58.86, -2.0)), (73.8, (BX, -58.84, -2.0)), (74.3, (BX, -58.62, -2.0)), (88, (BX, -58.58, -1.9))], [(MA, (BX + .07, -58.5, 1.2)), (99, (BX + .07, -58.55, 1.2))], [(MA, 74), (74.4, 66), (76.8, 64), (81.2, 57), (81.6, 66), (88, 60)])
ep.MAOS = dict(ep.MAOS, solta=lambda t: ([-66 + 5 * S(t * 5), -26, 0], [40, 0, 0]), peito=lambda t: ([-58 + 2 * S(t * 3), -32, 0], [-58 + 2 * S(t * 3), 32, 0]))
ep.ev(0, 'item bracos mainhand minecraft:diamond'); ep.ev(2.9, 'item bracos mainhand minecraft:air'); ep.mao(0, 3.3, 'solta'); ep.mao(9.1, 10.9, 'duas'); ep.mao(28.9, 30.0, 'duas'); ep.mao(35.8, 38.4, 'peito'); ep.mao(56.0, 57.2, 'duas'); ep.mao(74.2, 76.4, 'duas')
for q in ((26.75, 1.6, 5), (51.45, 1.8, 5), (55.95, 1.0, 5), (61.65, 1.2, 5), (62.85, .9, 6)): ep.tremor(*q)
GESTOS.update(conta=lambda t: ([-78 - 16 * abs(S(t * 5)), -16, 0], [-54, 24, 0]), feliz=lambda t: ([-34, 0, 40 + 8 * S(t * 9)], [-34, 0, -40 - 8 * S(t * 9)]), chora=lambda t: ([-122 + 5 * S(t * 13), -26, 0], [-60, 20, 0]), bolo=lambda t: ([-58, -4, 0], [-58, 4, 0]))
# ---- a Mel
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png'), calmo=3.0); mel.visual['luz'] = 15
o = lambda l, f: (-f, 0, .5 + l)
mel.onde = [(0, o(0, 1.6)), (16.6, o(0, 1.6)), (17.2, o(0, 2.4)), (23.0, o(0, 13.4)), (23.5, o(0, 13.9)), (25.1, o(0, 13.9)), (26.5, o(0, 2.1)), (26.75, o(0, 1.6)), (34.6, o(0, 1.6)), (35.8, o(0, 2.9)), (AB - .01, o(0, 2.9)), (AB, o(0, 1.9)), (PU - .01, o(0, 1.9)), (PU, o(.32, 2.2)), (70.3, o(.25, 2.0)), (70.7, o(.2, 2.4)), (MA - .01, o(0, 13)), (MA, (BX + .50, 0, 1.25)), (99, (BX + .50, 0, 1.2))]
mel.giro = [(0, 270), (16.1, 270), (17.0, 90), (24.55, 90), (24.95, 270), (34.3, 270), (34.8, 90), (39.6, 90), (41.0, 270), (61.4, 270), (61.75, 225), (63.8, 225), (64.3, 270), (70.05, 270), (70.5, 90), (MA - .01, 90), (MA, 184), (99, 180)]
mel.olha = [(0, (30, 0)), (4.6, (30, 0)), (5.1, (0, 0)), (5.7, (4, 0)), (6.4, (30, 0)), (8.2, (24, 0)), (9.0, (8, 0)), (11.6, (0, 0)), (12.8, (0, 0)), (14.0, (18, 12)), (15.6, (22, 0)), (16.6, (24, 0)), (23.6, (18, 0)), (24.4, (0, 0)), (26.8, (0, 0)), (30.3, (-14, 16)), (31.2, (0, 0)), (34.6, (-4, 0)), (37.9, (0, 0)), (41.0, (6, 0)), (43.0, (0, 0)), (47, (0, 0)), (48.6, (8, 0)), (AB, (4, 0)), (51.3, (4, 0)), (51.5, (0, 40)), (PU, (0, 30)), (61.4, (0, 24)), (61.8, (0, 0)), (64.2, (6, 26)), (65.4, (0, 0)), (67.0, (0, 0)), (68.4, (6, 14)), (69.0, (0, 0)), (MA, (14, 0)), (74.4, (6, 0)), (99, (2, 0))]
mel.inclina = [(0, 7), (4.6, -6), (6.6, 4), (9, 0), (12, 8), (15, 4), (17, 0), (26.6, -7), (28.4, 6), (30.4, 10), (32.4, -8), (34, 9), (34.8, 0), (41.0, 8), (43.2, 5), (47, 0), (48.8, 7), (AB, 0), (PU, 0), (64.4, -8), (66.4, 7), (69.0, 10), (70.2, 0), (MA, -7), (75, 8), (77.4, -8), (79.6, 8), (81.4, -6), (84, 8), (86.5, -8)]
mel.gestos = [(0, 15.5, 'oferece'), (15.7, 16.7, 'abraca'), (16.9, 24.3, 'abraca'), (26.6, 28.6, 'aponta'), (28.8, 30.0, 'cintura'), (30.2, 31.2, 'pensa'), (31.3, 33.0, 'conta'), (33.1, 34.4, 'comemora'), (34.7, 37.8, 'feliz'), (41.0, 43.2, 'dedinhos'), (43.3, CL_, 'dedinhos'), (CL_, AB, 'abraca'), (AB, 51.4, 'dedinhos'), (51.5, 54.6, 'rosto'), (54.7, 61.3, 'rosto'), (61.5, 63.6, 'grita'), (64.2, 67.2, 'costas'), (67.4, 70.1, 'costas'), (70.5, MA - .05, 'feliz'), (MA, 99, 'bolo')]
mel.cor = [(0, .35), (5, .45), (6.6, .15), (16, .1), (26.6, .3), (30, .5), (34, .75), (38, .6), (41, .7), (45, .8), (46.6, 1), (62, 1), (66, .8), (69, .9), (MA, .6)]
mel.triste = [(0, 0), (5.9, 0), (6.9, .8), (9.0, .7), (11.6, .9), (24, .9), (24.6, 0), (41, .5), (44.8, .6), (46.6, .3), (AB, 0)]; mel.bravo = [(0, 0), (26.5, 0), (26.7, .8), (28.8, .5), (30, 0), (61.4, 0), (61.55, 1), (63.8, .3), (64.6, 0)]
mel.espanto = [(0, .2), (4.4, .6), (6, .1), (10, .2), (24.3, 0), (24.6, 1), (26.6, .1), (37.8, .4), (40.8, .5), (43.4, .3), (45.8, .4), (46.5, 1), (AB, .8), (51.4, .8), (51.55, 1), (61.4, .5), (64, 0), (MA, .2)]
mel.feliz = [(4.6, 5.5), (33.2, 34.3), (69.95, 70.4), (77.0, 77.8), (81.5, 82.6), (86.2, 87.5)]; mel.pulos = [(26.75, 27.9, .08, 3), (33.0, 34.3, .10, 4), (34.8, 37.8, .10, 6), (51.45, 51.7, .12, 1), (70.6, MA - .1, .16, 5), (73.0, 73.9, .06, 3), (81.4, 82.8, .10, 4)]; mel.folego = [(0, 1), (24.5, 1), (25.4, 2.6), (30, 1.4), (46, 2.4), (62, 2), (68, 1.2)]
for q in (('excl', 24.5, 25.4), ('cora', 32.9, 34.4), ('excl', 38.0, 39.5), ('excl', 46.4, 46.95), ('cora', 50.0, 51.3), ('veia', 61.55, 63.6), ('cora', 69.4, 70.4)): ep.simbolo('mel', *q)
# ---- quem filma, visto de costas uma vez
sh = ep.ator('eu', bonecos.voce_novo(ep.saida, RAIZ / 'cenas/voce/skin.png'), fase=1.1); sh.visual['luz'] = 13; sh.vivo = [(AB, PU)]; sh.onde = [(0, o(0, -.5))]; sh.giro = [(0, 90)]; sh.inclina = [(0, 4)]; sh.olha = [(0, (2, 0)), (51.45, (2, 0)), (51.65, (0, 34))]
# ---- o baú e o Juca
CHX = (-.95, 2.3); BV = bonecos.bau(ep.saida); BV['luz'] = 13; ESP = ((28.4, 30.0), (34.6, 36.0), (43.5, 44.8), (AB + .2, 51.4), (66.5, 68.2), (70.8, 72.5))      # vezes em que ele espia
def aberto(t):
    a = max([26 * suave(t, x, x + .25) * (1 - suave(t, y - .2, y)) for x, y in ESP] + [0])
    return max(a, 104 * suave(t, 51.42, 51.56) * (1 - suave(t, 62.75, 62.92)))
ep.objeto('bau', BV, lambda t, k: parado((-CHX[1], -60 + .03 * abs(S(t * 30)) * (62.95 < t < 63.6), .5 + CHX[0]), 270, dict(fundo=E(1), tampa=E(1, rx=-aberto(t)), trava=E(1))) if t < MA else None)
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, RAIZ / 'cenas/poderes/juca-skin.png'), fase=.6); ju.visual['luz'] = 13; ju.vivo = [*[(a + .05, b) for a, b in ESP if a != AB + .2], (AB + .25, 62.86), (MA, 99)]
jo = lambda y: (-CHX[1], y, .5 + CHX[0]); ju.onde = [(0, jo(-1.02)), (51.42, jo(-1.02)), (51.62, jo(.42)), (51.85, jo(.12)), (62.5, jo(.12)), (62.84, jo(-1.1)), (MA - .01, jo(-1.02)), (MA, (BX - .54, 0, 1.4)), (99, (BX - .54, 0, 1.36))]
ju.giro = [(0, 270), (MA - .01, 270), (MA, 174), (99, 176)]; ju.andar = False
ju.olha = [(0, (-4, 0)), (PU, (-4, 0)), (53, (0, 0)), (54.2, (18, 0)), (55.8, (0, 0)), (57.2, (14, 0)), (58.6, (0, 0)), (61.3, (0, -30)), (62.4, (0, -30)), (62.6, (0, 0)), (MA, (4, 0))]; ju.inclina = [(0, 0), (51.7, -9), (53.4, 9), (55, -6), (57.4, 0), (59, 9), (60.6, -8), (62, 0), (MA, 8), (75, -8), (77, 9), (80, -6), (83, 8), (86, -7)]
ju.gestos = [(51.45, 53.0, 'comemora'), (53.1, 56.8, 'chora'), (56.9, 58.5, 'lista'), (58.7, 62.4, 'oferece'), (MA, 74.4, 'acena'), (74.6, 76.6, 'cintura'), (76.9, 81.2, 'ombros'), (81.3, 82.9, 'comemora'), (85.0, 87.4, 'acena')]
ju.espanto = [(0, .5), (51.4, .7), (53, .3), (55.9, .6), (57.2, 0), (61.55, 0), (61.65, 1), (MA, .3)]; ju.triste = [(0, 0), (51.4, .7), (56.8, .5), (57.4, 0)]; ju.feliz = [(51.6, 52.7), (54.6, 55.5), (60.2, 61.0), (81.4, 82.6), (86.0, 87.3)]; ju.cor = [(0, .2), (56, .4), (62, 0), (MA, .2)]; ju.pulos = [(58.9, 61.2, .05, 5), (73.0, 74.4, .07, 5), (81.4, 82.8, .12, 4)]
def no_bau(t, k, r):
    if t < 51.42 or 62.5 < t < MA: r['direito'], r['esquerdo'] = [0, 0, -9], [0, 0, 9]
    if t < MA: r['pernas'] = [0, 0]
ju.extra = no_bau
for q in (('cora', 52.2, 54.6), ('excl', 61.7, 62.5)): ep.simbolo('juca', *q)
LV = bonecos.lista(ep.saida); LV['luz'] = 14
def lista(t, k):
    if not PU - .3 <= t < 58.6: return None
    pe = {q['nome']: NADA for q in LV['pecas']}; pe.update({a['nome']: NADA for a in LV['adesivos']}); pe['fol'] = E(.8, rx=-14 + 3 * S(t * 5)); pe['rolo'] = pe['fold'] = E(1); u = suave(t, 56.7, 57.1); return parado(P(-1.18 + .23 * u, -59.0 + .1 * u, 1.78 - .08 * u), 270, pe)
ep.objeto('lista', LV, lista)
CV = bonecos.cleber(ep.saida); CV['luz'] = 14; KV = bonecos.cartola(ep.saida); KV['luz'] = 14
def balde_em(t):
    if 58.55 <= t < 62.84: u = suave(t, 58.55, 58.95); d = suave(t, 62.5, 62.84); return P(-.97, -59.7 + .78 * u - 1.0 * d + .05 * abs(S((t - 58.9) * math.pi * 5 / 2.3)) * (58.9 < t < 61.2), 1.72 + .5 * d), 270
    if t >= MA: return (BX - .06, -59.93 + .16 * abs(S((t - 81.4) * 7)) * (81.4 < t < 82.75), .95), 180
def balde(t, k):
    q = balde_em(t)
    if not q: return None
    pis = .12 if int(t * 10) % 37 == 0 else 1; return parado(*q, dict(peixe=E(1, ry=4 * S(t * 1.7)), sD=E(1, rz=20), sE=E(1, rz=-20), oD=E(pis, sx=1), oE=E(pis, sx=1), nD=E(1, rz=20 * S(t * 5)), nE=E(1, rz=-20 * S(t * 5))))
ep.objeto('balde', CV, balde); ep.objeto('cartola', KV, lambda t, k: parado(*balde_em(t), {n['nome']: E(1) for n in KV['pecas']}) if balde_em(t) else None)
# ---- os dez diamantes na mão dela
QD = [.4 + .1, .4 + 1.2, .4 + 2.44]; rd = random.Random(12); LUG = [((-1) ** i * (.13 + .05 * (i // 2 % 3)), -58.80 + .035 * (i // 4), 1.02 + .07 * (i // 2 % 3 - 1), rd.uniform(0, 360)) for i in range(10)]
def dez(t, k):
    if t >= 15.75: return None
    pe = {}
    for i, (l, y, f, g) in enumerate(LUG):
        u = 1 if i < 7 else (t - QD[i - 7]) / .34
        if u < 0: pe[f'g{i}'] = NADA; continue
        u = min(1, u); q = P(l * u + -.22 * (1 - u), y + .22 * math.sin(math.pi * u) + .1 * (1 - u), f * u + .35 * (1 - u)); pe[f'g{i}'] = peca_em(q[0], q[1] + 60, q[2], .30, .30, .30, 68 + 400 * (1 - u), g, 0)
    return parado((0, -60, 0), 0, pe, .35)
ep.objeto('dez', bonecos.item_solto(ep.saida, 'dez', 'minecraft:diamond'), dez)
# ---- a manhã seguinte
BL = bonecos.bolo(ep.saida, RAIZ / 'cenas/voce/skin.png'); BL['luz'] = 14; ep.objeto('bolo', BL, lambda t, k: parado((BX + .46, -59.02 + .02 * S(t * 2) + vetor(t, [(73, 0), (74.4, 0)]), .56), 0, dict(eixo=E(.62), l0=E(.62), l1=E(.62), l2=E(.62), cora=E(1), cara=E(1), nome=E(1))) if t >= MA else None)
P1 = bonecos.placa(ep.saida, 'p1', dict(a=[('6:00', '#ff5a4a', 330)]), larg=16, alt=9); P1['luz'] = 13; ep.objeto('p1', P1, lambda t, k: parado((BX - .05, -57.32, 2.92), 180, {f'a{i}': E(1) for i in range(5)}) if t >= MA else None)
# ---- efeitos
for q in QD: ep.ev(q + .34, *[f'particula wax_off {-1.0 + ep.r.uniform(-.2, .2):.2f} -58.7 {.5 + ep.r.uniform(-.3, .3):.2f} 0 .08 0' for _ in range(3)])
for i in range(12): ep.fumaca(25.15 + i * .12, -13.9 + i * 1.0, -59.9, .5, 3, 'poof', .2)
for a, b, n, c in ((33.0, 34.4, 7, 1.6), (46.6, AB, 14, 2.6), (AB, 51.3, 16, .8), (52.2, 55.5, 9, 2.2), (69.5, 70.4, 5, 2.0)):
    for i in range(n): ep.ev(a + (b - a) * i / n, f'particula heart {-c + ep.r.uniform(-.5, .5):.2f} {ep.r.uniform(-58.2, -57.6):.2f} {.5 + ep.r.uniform(-.9, .9):.2f} 0 0 0')
for i in range(40): ep.ev(52.0 + i * .1, f'particula splash {-CHX[1] + .35:.2f} -58.35 {.5 + CHX[0] + (-1) ** i * .15:.2f} .12 .22 {(-1) ** i * .1:.2f}')
ep.fumaca(51.45, -2.9, -59.5, -.45, 5, 'poof', .4); ep.fumaca(62.9, -2.1, -59.3, -.45, 8, 'poof', .4)
ep.ev(51.5, *[f'particula cherry_leaves {-2.7 + ep.r.uniform(-.5, .5):.2f} {ep.r.uniform(-59, -57):.2f} {ep.r.uniform(-1.4, .8):.2f} 0 .1 0' for _ in range(30)])
for i in range(230):
    t = i * .315; f = 3 if CL_ < t < PU else 1
    for _ in range(f): ep.ev(t, f'particula cherry_leaves {ep.r.uniform(-9, -2.2):.2f} {ep.r.uniform(-57.4, -55.8):.2f} {ep.r.uniform(-3, 4):.2f} 0 0 0')
for i in range(12): ep.ev(MA + .5 + i * .5, f'particula heart {BX + ep.r.uniform(-1, 1):.2f} -57.7 .9 0 0 0') if i % 2 else None
for i in range(60): ep.ev(81.45 + i * .02, f'particula cherry_leaves {BX + ep.r.uniform(-1.4, 1.4):.2f} -57.2 {ep.r.uniform(.3, 2):.2f} 0 0 0')
for i in range(8): ep.ev(81.5 + i * .16, f'particula heart {BX + ep.r.uniform(-.9, .9):.2f} -57.7 1.3 0 0 0')
ep.camadas = dict(cor='eq=gamma=1.17:saturation=1.14', brilho=.4, linhas=[[26.6, 27.5], [51.45, 52.0], [61.6, 62.4], [81.45, 82.2]], preto=[72.35, 72.75], clarao=[[CL_ - .03, .03, .25, .35]])
# ---- cenário: alameda de cerejeiras que dá num lago, com o sol se pondo no fim
m = Mundo(101, 12050); F, B_ = m.F, m.B; m.volta(-8, 0, menos=(180,)); F(-40, -60, -13, 12, -44, 14, 'air'); F(-40, -61, -13, 12, -61, 14, 'grass_block')
for a in range(-100, -40, 30): [F(a, y, -26, a + 29, y + 7, 27, 'air') for y in (-60, -52, -44)]
F(-100, -61, -26, -41, -61, 27, 'grass_block'); F(-92, -61, -22, -34, -61, 23, 'water'); F(-92, -62, -22, -34, -62, 23, 'sand')
for z in range(-13, 15): j = int(2 + 2 * math.sin(z * .5)); F(-34 - j, -61, z, -33, -61, z, 'grass_block')
F(-33, -61, 0, 10, -61, 1, 'dirt_path'); F(-40, -61, -1, -33, -61, 2, 'spruce_planks'); [F(x, -60, z, x, -60, z, 'spruce_fence') for x in range(-40, -32, 3) for z in (-1, 2)]; [B_(-40, -59, z, 'lantern') for z in (-1, 2)]
m.casa(-14, 7, 8, 6, 3, 'pink_terracotta', 'dark_oak_planks'); m.casa(-26, 7, 8, 6, 3, 'white_terracotta', 'spruce_planks'); m.casa(-17, -13, 8, 6, 3, 'light_blue_terracotta', 'spruce_planks', frente=1); m.casa(-29, -13, 8, 6, 3, 'yellow_terracotta', 'dark_oak_planks', frente=1)
for x in range(-31, 0, 6): m.lampiao(x, -2); m.lampiao(x + 3, 3)
[B_(x, -60, 4, 'oak_fence[east=true,west=true]') for x in range(-30, 1) if x % 6 > 1]; [B_(x, -60, -4, 'oak_fence[east=true,west=true]') for x in range(-30, 1) if x % 6 > 1]
B_(-3, -60, -2, 'barrel[facing=up]'); B_(-3, -59, -2, 'potted_red_tulip'); B_(-4, -60, -2, 'hay_block'); B_(-4, -60, 2, 'flowering_azalea'); B_(-3, -60, 3, 'flowering_azalea')
livre = lambda x, z: -100 < x < 13 and -14 < z < 15 or -96 < x < -33 and -26 < z < 27
m.floresta(livre, 320, 15, 74, -14, 0, ('cherry', 'cherry', 'oak', 'birch', 'cherry', 'spruce')); m.flores(lambda x, z: z in (0, 1) or x < -33 or -30 < x < -5 and (z > 6 or z < -6) or -4 < x < 1 and -2 < z < 2, 560, 18, -10, 0)
for x, z in ((-5, 5), (-8, -5), (-14, 5), (-20, -5), (-25, 5), (-31, -5), (2, -5), (-32, 6)): m.P.append(f'place feature minecraft:cherry {x} -60 {z}')
[F(x, -60, -1, x + 9, -56, 2, 'air') for x in range(-32, 8, 10)]
for x in range(-60, -40, 3): m.P.append(f'setblock {x - m.r.randint(0, 2)} -60 {m.r.randint(-14, 15)} lily_pad')
B_(0, -59, 0, 'light[level=15]'); B_(-1, -58, 0, 'light[level=15]')
# o quarto
b = int(BX); f_ = lambda x, y, z, x2, y2, z2, q: F(b + x, y, z, b + x2, y2, z2, q); g_ = lambda x, y, z, q: B_(b + x, y, z, q); f_(-9, -60, -9, 9, -48, 12, 'air'); f_(-9, -61, -9, 9, -61, 12, 'grass_block')
f_(-4, -61, -5, 4, -61, 4, 'spruce_planks'); f_(-4, -60, -5, 4, -56, 4, 'white_terracotta hollow'); f_(-4, -60, -5, 4, -59, 4, 'birch_planks hollow'); f_(-3, -60, -4, 3, -57, 3, 'air'); f_(-4, -56, -5, 4, -56, 4, 'dark_oak_planks'); [f_(x, -57, -4, x, -57, 3, 'spruce_log[axis=z]') for x in (-3, 3)]
f_(1, -58, 4, 2, -58, 4, 'glass'); f_(-4, -59, 0, -4, -58, 1, 'glass'); f_(4, -59, -1, 4, -58, 0, 'glass'); g_(0, -60, -1, 'cyan_bed[facing=north,part=foot]'); g_(0, -60, -2, 'cyan_bed[facing=north,part=head]'); f_(-1, -60, 0, 1, -60, 2, 'light_blue_carpet'); g_(0, -60, 1, 'white_carpet')
[f_(x, -60, 3, x, -59 + (x == -3), 3, 'bookshelf') for x in (-3, -2)]; g_(2, -60, 3, 'barrel[facing=up]'); g_(2, -59, 3, 'potted_poppy'); g_(3, -60, 3, 'crafting_table'); g_(3, -59, 3, 'lantern'); g_(-3, -60, 1, 'crafting_table'); g_(-3, -59, 1, 'candle[candles=3,lit=true]'); g_(3, -60, 1, 'spruce_stairs[facing=east]')
g_(-1, -60, -2, 'spruce_planks'); g_(-1, -59, -2, 'lantern'); g_(1, -60, -2, 'spruce_planks'); g_(1, -59, -2, 'potted_cornflower'); g_(0, -57, 1, 'lantern[hanging=true]'); g_(0, -57, -2, 'light[level=11]'); [g_(3, y, -3, 'bookshelf') for y in (-60, -59, -58)]
for x, z, a in ((b - 6, 8, 'cherry'), (b + 3, 9, 'cherry'), (b - 8, 0, 'oak'), (b + 8, -1, 'cherry')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
ep.cenario = m.fim()
# ---- som
ambiente(som); alegre(som, .1, 3.0, .04, .25, 262)
for i, q in enumerate(QD): som.sino(q + .34, (1047 * 2 ** (i * 4 / 12), 2093 * 2 ** (i * 4 / 12)), .06, 5)
[som.sino(3.3 + i * .07, (z,), .04, 5) for i, z in enumerate((1047, 1319, 1568, 2093))]; som.sino(6.2, (392, 370), .04, 3)
for i, t in enumerate(np.arange(9.0, 24.0, 2.1)): c = ([0, 3, 7], [-4, 0, 3], [-7, -4, 0], [-5, -1, 2])[i % 4]; som.corda(t, 2.1, [nota(q) for q in c], .045, .7, 1000); [som.sino(t + .5 * j, (nota(q + 12),), .035, 3, 1.4) for j, q in enumerate(c)]
[som.do_jogo(f'step/grass{1 + i % 6}', 17.0 + i * .33, .09 * .93 ** i) for i in range(19)]; som.do_jogo('random/pop', 15.75, .10); arranha(som, 24.45); vupt(som, 24.6, .06)
[som.do_jogo(f'step/grass{1 + i % 6}', 25.15 + i * .1, .04 + .011 * i) for i in range(15)]; alegre(som, 25.1, 26.6, .06, .11, 392); som.batida(26.7, .8, 55, .9); alegre(som, 28.0, 35.4, .046, .22, 262); [som.do_jogo('random/chestopen', a, .035) for a in (28.4, 34.6, 43.5, 66.5, 70.8)]
som.sino(37.9, (1760,), .035, 5); doce(som, 38.4, 45.0, .022); som.sino(46.45, (1568, 2349), .05, 2.4, 1.4)
for i in range(9): u = 46.9 + i * .5; som.tambor(u, .5, 52); som.tambor(u + .15, .32, 48)
doce(som, 46.9, 51.3, .055); som.corda(46.9, 4.4, [nota(q + 12) for q in (0, 4, 7, 11, 14)], .06, 1.0, 1800)
som.do_jogo('random/chestopen', 51.42, .22); som.batida(51.47, .9, 55, 1); vupt(som, 51.42, .08); alegre(som, 51.8, 55.8, .05, .19, 330); arranha(som, 55.75); alegre(som, 57.2, 61.4, .05, .2, 294); som.do_jogo('random/splash', 58.7, .08); [som.sino(59.0 + i * .08, (z,), .05, 4) for i, z in enumerate((784, 988, 1175, 1568))]
som.batida(61.62, .8, 52, 1); som.do_jogo('random/chestclosed', 62.86, .24); [som.sino(63.2 + i * .11, (2637,), .014, 20) for i in range(4)]; doce(som, 64.2, 72.3, .034); [som.do_jogo(f'step/grass{1 + i % 6}', 70.6 + i * .2, .07 * .88 ** i) for i in range(9)]
som.do_jogo('mob/chicken/say2', 73.0, .09); alegre(som, 73.0, 73.9, .05); doce(som, 74.0, 81.3, .034); som.batida(81.48, .8, 55, .9); [som.sino(81.48 + i * .07, (z,), .05, 4) for i, z in enumerate((1047, 1319, 1568, 2093))]; alegre(som, 81.5, 87.5, .055, .2, 294); som.sino(72.9, (1047, 1568), .05, 3)
ep.legendas(); ep.grava('XLIGHT_R=1.38\nXLIGHT_G=1.28\nXLIGHT_B=1.25\nTM_EXPOSURE=1.12\n', eco=.2)
