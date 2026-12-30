"""ELA MUDOU DE ESCOLA · parte 2: ELA ME CHAMOU PRA CASA DELA. Ritmo calmo: tomadas longas, pose parada, câmera que escolhe o melhor ângulo."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola
from escola import uniforme, recolore, boneca, lugar, senta
Brilho.calma = 1
CORES.update(mel=('#e03bd0', .80), eu=('#df3528', .72), juca=('#1fa35a', .80), luna=('#8a0f3c', .80))
DUR = 119.0; ep = Episodio('escola2', sys.argv[1], DUR, 88); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('mel', .5, 'mel', 0, 1.98), ('eu', 3.1, 'eu', 0, 1.95), ('mel', 5.7, 'mel', 3.45, 6.45), ('luna', 9.6, 'luna', 0, 1.0), ('mel', 11.1, 'mel', 7.38, 8.88), ('luna', 13.1, 'luna', 2.4, 3.56), ('luna', 15.0, 'luna', 4.75, 9.65), ('mel', 20.4, 'mel', 9.66, 11.2), ('luna', 22.4, 'luna', 10.75, 12.2), ('mel', 24.4, 'mel', 12.1, 14.35), ('luna', 27.1, 'luna', 13.12, 14.35),
         ('eu', 29.0, 'eu', 3.1, 5.95), ('mel', 33.7, 'mel', 15.2, 18.35), ('juca', 39.4, 'juca', 0, 3.42), ('luna', 45.3, 'luna', 15.3, 17.95), ('juca', 48.4, 'juca', 4.3, 5.98), ('luna', 50.5, 'luna', 18.6, 19.55), ('juca', 51.9, 'juca', 6.6, 8.85), ('eu', 55.0, 'eu', 6.88, 8.42),
         ('juca', 62.6, 'juca2', 0, 2.66), ('luna', 65.6, 'luna', 20.5, 21.68), ('juca', 68.0, 'juca2', 3.85, 7.05), ('luna', 71.6, 'luna2', 0, 1.1), ('juca', 73.1, 'juca2', 8.15, 9.6), ('juca', 76.0, 'juca', 9.62, 13.75), ('luna', 80.4, 'luna', 22.3, 23.52), ('juca', 87.0, 'juca', 14.6, 16.65), ('luna', 91.2, 'luna', 24.3, 26.85),
         ('eu', 100.2, 'eu', 9.3, 11.45), ('luna', 103.6, 'luna', 27.88, 29.78), ('mel', 107.0, 'mel2', 0, 2.8), ('luna', 110.6, 'luna2', 2.1, 4.75)]
for f in FALAS: ep.fala(*f, .13, .14)
H = lambda o: (lambda x, y, z: (o[0] + x, y - 60, o[1] + z)); K0, CA, S0, CF = (60, -62), (-30, -84), (-60, 40), (16, -74); k_, a_, s_, f_ = map(H, (K0, CA, S0, CF))
NOITE = 17200; ep.hora = [(0, 2300), (58.39, 2300), (58.4, NOITE), (97.3, NOITE), (97.31, 2300), (999, 2300)]
T = dict(tres=9.3, dois=14.7, atras=28.6, olham=32.1, vai=36.9, juca=38.4, vira=43.6, convite=47.9, saem=54.6, fora=58.4, entra=61.4, mural=66.9, senta=74.2, faca=81.8, volta=85.0, olho=89.2, somb=90.6, preto=93.75, dia=97.6, ele=102.4, mel=105.8, prato=110.2, fim=113.6, fecha=116.4)
# ---------------------------------------------------------------- câmeras
P = lambda a, b, *r: ep.plano(a, b, *r); M = .28
P(0, T['tres'], [(0, k_(.3, 1.62, .1)), (9.3, k_(.3, 1.62, .25))], [(0, k_(.50, 1.32, 2.2)), (5, k_(.50, 1.32, 2.2)), (8, k_(.20, 1.36, 2.6)), (9.3, k_(.20, 1.36, 2.6))], [(0, 78), (9.3, 72)], M)
P(T['tres'], T['dois'], [(9.3, k_(2.55, 1.50, 2.35)), (14.7, k_(2.35, 1.48, 2.45))], [(9.3, k_(-.1, 1.22, 2.72)), (14.7, k_(-.1, 1.26, 2.74))], [(9.3, 72), (14.7, 66)], M)
P(T['dois'], T['atras'], [(14.7, k_(0, 1.60, -.35)), (28.6, k_(0, 1.58, -.05))], [(14.7, k_(0, 1.22, 2)), (28.6, k_(0, 1.24, 2))], [(14.7, 72), (28.6, 66)], M)
P(T['atras'], T['olham'], [(28.6, k_(.05, 1.85, 4.5)), (32.1, k_(0, 1.80, 4.2))], k_(0, 1.18, .2), [(28.6, 60), (32.1, 56)], M)
P(T['olham'], T['juca'], [(32.1, k_(0, 1.60, .0)), (38.4, k_(0, 1.60, .0))], [(32.1, k_(0, 1.32, 2)), (36.2, k_(0, 1.32, 2)), (37.6, k_(-.6, 1.36, 3)), (38.4, k_(-.6, 1.36, 3))], [(32.1, 66), (38.4, 66)], M)
P(T['juca'], T['vira'], [(38.4, k_(.75, 1.55, 5.7)), (43.6, k_(.55, 1.55, 5.4))], [(38.4, k_(-.30, 1.30, 2.6)), (43.6, k_(-.36, 1.34, 2.6))], [(38.4, 62), (43.6, 56)], M)
P(T['vira'], T['convite'], [(43.6, k_(-.35, 1.50, 2.1)), (47.9, k_(-.40, 1.50, 2.5))], [(43.6, k_(-.62, 1.44, 3.7)), (47.9, k_(-.62, 1.46, 3.7))], [(43.6, 64), (47.9, 54)], M)
P(T['convite'], T['saem'], [(47.9, k_(2.65, 1.52, 1.75)), (54.6, k_(2.45, 1.50, 1.75))], [(47.9, k_(-.4, 1.16, 1.62)), (54.6, k_(-.4, 1.18, 1.62))], [(47.9, 70), (54.6, 67)], M)
P(T['saem'], T['fora'], [(54.6, k_(.4, 1.62, .4)), (58.4, k_(.4, 1.62, .4))], [(54.6, k_(-.3, 1.30, 4)), (58.4, k_(-.3, 1.32, 8))], [(54.6, 64), (58.4, 50)], M)
P(T['fora'], T['entra'], [(58.4, f_(5.2, 1.7, -17.5)), (61.4, f_(5.0, 1.8, -15.5))], [(58.4, f_(4.2, 4.0, 2)), (61.4, f_(4.2, 3.6, 2))], [(58.4, 60), (61.4, 56)], .2)
P(T['entra'], T['mural'], [(61.4, a_(-2.4, 1.6, 4.3)), (66.9, a_(-2.1, 1.55, 3.8))], [(61.4, a_(.5, 1.2, -.9)), (66.9, a_(.4, 1.22, -.9))], [(61.4, 70), (66.9, 64)], .2)
P(T['mural'], T['senta'], [(66.9, a_(-.2, 1.55, 1.7)), (74.2, a_(-.35, 1.55, 1.1))], [(66.9, a_(-.75, 1.52, -3.6)), (74.2, a_(-.70, 1.50, -3.6))], [(66.9, 74), (74.2, 68)], .2)
P(T['senta'], T['faca'], [(74.2, a_(-.5, 1.42, 4.3)), (81.8, a_(-.45, 1.42, 3.7))], [(74.2, a_(.35, 1.12, -.5)), (81.8, a_(.45, 1.15, -.6))], [(74.2, 60), (81.8, 54)], .2)
P(T['faca'], T['volta'], [(81.8, a_(4.55, 1.72, -2.95)), (85, a_(4.35, 1.66, -2.95))], a_(1.9, 1.24, -3.05), [(81.8, 56), (85, 50)], .2)
P(T['volta'], T['olho'], [(85, a_(-.55, 1.36, 3.9)), (89.2, a_(-.5, 1.36, 3.4))], [(85, a_(.15, 1.16, 0)), (89.2, a_(.05, 1.20, 0))], [(85, 56), (89.2, 50)], .2)
P(T['olho'], T['somb'], [(89.2, a_(.72, 1.66, .95)), (90.6, a_(.64, 1.64, .75))], a_(-.02, 1.50, -.72), [(89.2, 50), (90.6, 42)], .2)
P(T['somb'], T['dia'], [(90.6, a_(.25, 1.78, .55)), (93.8, a_(.75, 1.76, .5))], [(90.6, a_(4, 1.72, .30)), (93.8, a_(4, 1.80, .28))], 58, .2)
P(T['dia'], T['ele'], [(97.6, s_(3.55, 1.35, .15)), (102.4, s_(3.70, 1.30, .45))], [(97.6, s_(4.85, .75, 1.75)), (102.4, s_(4.85, .78, 1.75))], [(97.6, 56), (102.4, 48)], M)
P(T['ele'], T['mel'], [(102.4, s_(1.6, 1.34, -1.62)), (105.8, s_(1.6, 1.34, -1.62))], [(102.4, s_(3.0, 1.38, -.35)), (105.8, s_(3.0, 1.40, -.35))], [(102.4, 66), (105.8, 56)], M)
P(T['mel'], T['prato'], [(105.8, s_(2.75, 1.58, .35)), (110.2, s_(2.95, 1.55, .6))], [(105.8, s_(4.75, 1.15, 2.3)), (110.2, s_(4.7, 1.20, 2.3))], [(105.8, 62), (110.2, 56)], M)
P(T['prato'], T['fim'], [(110.2, s_(4.3, 1.50, 1.9)), (113.6, s_(4.15, 1.50, 1.55))], [(110.2, s_(3.1, 1.32, -.55)), (113.6, s_(3.1, 1.36, -.55))], [(110.2, 58), (113.6, 50)], M)
P(T['fim'], 999, [(113.6, s_(3.75, 1.52, .75)), (116.5, s_(3.85, 1.52, 1.0))], s_(4.98, 1.46, 2.55), [(113.6, 52), (116.5, 42)], M)
POVS = ((0, T['tres']), (T['dois'], T['atras']), (T['olham'], T['juca']), (T['saem'], T['fora']), (T['ele'], T['mel'])); pov = lambda t: any(a <= t < b for a, b in POVS)
# ---------------------------------------------------------------- poses paradas
GESTOS.update(entrega=lambda t: ([-66, -13, 0], [-66, 13, 0]), cruzado=lambda t: ([-52, -46, -4], [-40, 48, 4]), solta=lambda t: ([4, 0, 13], [4, 0, -13]), atras_=lambda t: ([26, 0, -12], [26, 0, 12]), seg_e=lambda t: ([2, 0, 16], [-70, -4, 0]), seg_d=lambda t: ([-70, 4, 0], [2, 0, -16]), nuca=lambda t: ([-158, 0, -14], [2, 0, -18]), cochicha=lambda t: ([-118, -30, 0], [2, 0, -14]), abre_c=lambda t: ([-10, 0, 52], [-10, 0, -52]), escreve=lambda t: ([-52 + 2.5 * S(t * 5), -16 + 3 * S(t * 3), 0], [-46, 14, 0]), mexe=lambda t: ([-58, -12, 0], [-50, 12, 0]), pega_f=lambda t: ([-72, -8, 0], [-30, 6, 0]), esconde=lambda t: ([24, 0, -10], [4, 0, -12]), ergue=lambda t: ([-168, 0, 0], [2, 0, -12]), prato_=lambda t: ([-64, -16, 0], [-64, 16, 0]), mesa_=lambda t: ([-50, -14, 0], [-46, 14, 0]), anda_=lambda t: ([2, 0, 9], [2, 0, -9]))
sk = RAIZ / 'cenas'; NS = sk / 'escola1/skins'; U = lambda s, n, g, pe, **k: uniforme(s, SA / f'u_{n}.png', g, pe, **k)
# ---- Mel
MV = boneca(SA, U(sk / 'moca/skin.png', 'mel', True, '#b9a494'), 'mel'); mel = brilho(ep, 'mel', MV, luz=14)
mel.onde = lugar((0, [(0, k_(.35, 0, 2.15)), (14.6, k_(.35, 0, 2.15)), (T['dois'], k_(.62, 0, 2.0)), (36.0, k_(.62, 0, 2.0)), (38.4, k_(1.1, 0, 5.6))]), (T['mel'], s_(5.0, 0, 2.55)))
mel.giro = [(0, 180), (11.0, 180), (11.9, 22), (14.69, 22), (14.7, 160), (28.5, 160), (31.4, 160), (31.9, 180), (35.4, 180), (36.3, 352), (105, 352), (105.1, 158), (999, 158)]
mel.olha = [(0, (0, 12)), (3, (2, 16)), (5.5, (2, 16)), (6.2, (8, 24)), (8.8, (8, 20)), (9.6, (0, 0)), (14.69, (0, 0)), (14.7, (0, -26)), (28, (0, -26)), (31.4, (0, -26)), (32, (0, 0)), (105, (0, 0)), (105.2, (26, 10)), (109.4, (26, 10)), (110.6, (2, 0)), (999, (2, 0))]
mel.inclina = [(0, -5), (3, 4), (6, 8), (9.3, 0), (15, 3), (24.4, -6), (28.6, 3), (32.1, 9), (34, -4), (106, -5), (113, 3), (999, 3)]
mel.gestos = [(-1, 5.6, 'entrega'), (5.7, 11.0, 'entrega'), (11.05, 14.65, 'entrega'), (14.7, 33.4, 'seg_e'), (33.5, 36.0, 'cruzado'), (36.05, 40, 'anda_'), (105, 999, 'solta')]
mel.vivo = [(0, 38.4), (T['mel'], 999)]; mel.cor = [(0, .15), (5.5, .15), (6.2, 1), (9, .8), (11, .1), (999, .1)]; mel.feliz = []; mel.sem_piscar = [(113.6, 999)]
# ---- Luna
LV = boneca(SA, escola.olho_aberto(U(NS / 'luna.png', 'luna', True, '#fbeaec', cabelo='preto_rosa', so_cima=True)), 'luna', '#fdf4f5', '#2a1820', escola.luna_extras, 51); luna = brilho(ep, 'luna', LV, luz=14)
luna.onde = lugar((0, [(0, k_(-.75, 0, 17)), (9.2, k_(-.42, 0, 3.75)), (13.9, k_(-.42, 0, 3.75)), (14.69, k_(-.5, 0, 3.0)), (14.7, k_(-.62, 0, 3.2)), (15.6, k_(-.62, 0, 2.0)), (38.3, k_(-.62, 0, 2.0))]), (T['juca'], k_(-.50, 0, 3.75)), (T['convite'], [(47.9, k_(-.95, 0, 2.6)), (54.5, k_(-.95, 0, 2.6))]), (T['saem'], [(54.6, k_(-.75, 0, 2.4)), (58.5, k_(-.62, 0, 8.4))]),
                  (T['entra'], [(61.4, a_(1.35, 0, -.6)), (66.8, a_(1.35, 0, -.6))]), (T['mural'], a_(.35, 0, -1.7)), (T['senta'], [(74.2, a_(1.75, 0, -2.45)), (85.0, a_(1.75, 0, -2.45)), (89.1, a_(.0, 0, -.72)), (97, a_(.0, 0, -.72))]), (T['dia'], [(97.6, s_(3.15, 0, -.45)), (999, s_(3.15, 0, -.45))]))
luna.giro = [(0, 180), (14.69, 180), (14.7, 200), (28.61, 200), (31.4, 200), (31.9, 180), (36.4, 180), (38.39, 180), (38.4, 360), (43.59, 360), (43.6, 188), (47.89, 188), (47.9, 200), (54.59, 200), (54.6, 360), (61.39, 360), (61.4, 330), (66.89, 330), (66.9, 150), (74.19, 150), (74.2, 180), (83.8, 180), (85.0, 360), (85.4, 390), (88.6, 372), (89.2, 360), (97.59, 360), (97.6, 482), (105.79, 482), (105.8, 335), (999, 335)]
luna.olha = [(0, (4, 0)), (14.69, (4, 0)), (14.7, (0, 26)), (28, (0, 26)), (31.4, (0, 26)), (32, (0, 0)), (36.4, (0, 0)), (37.6, (0, -18)), (38.39, (0, -18)), (38.4, (0, 0)), (41.2, (0, 0)), (42.6, (4, -10)), (43.59, (4, -10)), (43.6, (2, 0)), (54.59, (2, 0)), (54.6, (0, 0)), (56.4, (0, 0)), (57.2, (0, 64)), (58.4, (0, 64)), (61.4, (4, 0)), (74.2, (20, 0)), (81.8, (26, 0)), (84, (26, 0)), (85.4, (10, 0)), (89.2, (12, 0)), (97.6, (2, 0)), (999, (2, 0))]
luna.inclina = [(0, 0), (9.2, 0), (10.4, 11), (14.6, 11), (14.7, 0), (19.4, 7), (22.4, -7), (27.1, 10), (32.1, -9), (38, -9), (43.6, 0), (45.4, 10), (47.8, 10), (47.9, 5), (61.4, 7), (66.9, -5), (71.6, 9), (74.2, 0), (89.2, 0), (90.6, 13), (97.6, 9), (103.6, -9), (110.2, 10), (113, 14), (999, 14)]
luna.gestos = [(-1, 14.65, 'atras_'), (14.7, 33.4, 'seg_d'), (33.45, 38.3, 'entrega'), (38.4, 58.4, 'atras_'), (61.4, 66.8, 'abre_c'), (66.9, 74.1, 'atras_'), (74.2, 81.7, 'mexe'), (81.8, 84.6, 'pega_f'), (84.7, 90.5, 'esconde'), (90.6, 97, 'ergue'), (97.6, 105.7, 'atras_'), (105.8, 999, 'prato_')]
luna.cor = [(0, 0), (9.2, 0), (10, .4), (27, .5), (44, 0), (45.2, .7), (58, .7), (61.4, .5), (80, .4), (85, 0), (97.6, .5), (103.6, .8), (110, .6), (113.4, 0), (999, 0)]; luna.feliz = [(27.3, 28.5), (45.6, 46.8), (50.6, 51.6), (65.7, 66.7), (103.8, 105.2), (111.6, 112.9)]; luna.vivo = [(0, T['fora']), (T['entra'], 999)]; luna.sem_piscar = [(0, 9.2), (38.4, 45.4), (56.8, 58.4), (81.8, 97), (112.9, 999)]
VAZIO = ((2, 9.4), (21.2, 24.2), (41.6, 45.2), (56.8, 58.4), (71.4, 74.2), (86.6, 97), (112.95, 999))
def luna_x(t, k, r):
    v = any(a <= t < b for a, b in VAZIO)
    for n in ('vazD', 'vazE'): r['pecas'][n] = E(1) if v else NADA; r['pecas'][n + 'l'] = E(1)
luna.extra = luna_x
# ---- Juca
JV = boneca(SA, U(sk / 'poderes/juca-skin.png', 'juca', False, '#d2b6ae', cabelo=None), 'juca', '#d2b6ae', '#1c1a18', semente=48); juca = brilho(ep, 'juca', JV, luz=14)
juca.onde = lugar((0, [(37.4, k_(-.7, 0, -4.2)), (39.2, k_(-.45, 0, .75))]), (T['convite'], [(47.9, k_(-.35, 0, 1.05)), (54.5, k_(-.35, 0, 1.05))]), (T['saem'], [(54.6, k_(.05, 0, 2.4)), (58.5, k_(.15, 0, 8.4))]), (T['entra'], [(61.4, a_(.0, 0, .55)), (66.8, a_(.0, 0, .55))]), (T['mural'], a_(-.72, 0, -1.55)), (T['senta'], a_(-.2, 0, .35)))
juca.giro = [(0, 0), (39.2, 0), (39.8, 300), (47.89, 300), (47.9, 380), (54.59, 380), (54.6, 360), (61.39, 360), (61.4, 385), (63, 385), (66.89, 385), (66.9, 196), (70.9, 196), (71.6, 214), (74.19, 214), (74.2, 360), (999, 360)]
juca.olha = [(0, (0, 0)), (38.3, (0, 0)), (40, (6, 0)), (47.89, (6, 0)), (47.9, (0, 0)), (61.4, (-4, -24)), (64, (-4, 24)), (65.6, (0, -10)), (66.9, (-6, 0)), (70.8, (-6, 0)), (71.7, (0, -30)), (74.1, (0, -30)), (74.2, (22, 0)), (86.9, (22, 0)), (87.4, (6, 0)), (999, (12, 0))]
juca.inclina = [(0, 0), (39.4, -6), (42, 4), (48.4, 8), (51.9, -7), (62.6, 5), (68, 9), (73, -4), (76, -5), (78.6, 6), (87, -6), (999, 0)]
juca.gestos = [(37, 39.2, 'anda_'), (39.3, 43.6, 'cochicha'), (47.9, 51.7, 'solta'), (51.8, 54.5, 'festa_c'), (54.6, 58.4, 'anda_'), (61.4, 66.8, 'abre_c'), (66.9, 71, 'nuca'), (71.1, 74.1, 'solta'), (74.2, 97, 'escreve')]; GESTOS.update(festa_c=lambda t: ([-10, 0, 124], [-10, 0, -124]))
juca.vivo = [(37.6, T['fora']), (T['entra'], T['dia'])]; juca.feliz = [(52, 53.6), (73.4, 74.2)]; juca.extra = senta((T['senta'], T['dia'])); juca.cor = [(0, .1), (999, .1)]
# ---- Shed em terceira pessoa
VS = boneca(SA, U(sk / 'voce/skin.png', 'shed', False, '#f8d2b8', cabelo='shed'), 'shed3', '#f4cbb0', '#4a4258', semente=44); shed = brilho(ep, 'shed', VS, luz=14); shed.voz = 'eu'
shed.onde = lugar((0, k_(0, 0, -.1)), (T['tres'], k_(.5, 0, .0)), (T['atras'], k_(0, 0, .15)), (T['juca'], k_(.38, 0, .95)), (T['convite'], k_(.15, 0, .30)), (T['dia'], s_(1.6, 0, -1.6)))
shed.giro = [(0, 0), (38.39, 0), (38.4, 60), (43.5, 60), (47.9, 24), (54, 24), (97.59, 24), (97.6, 300), (999, 300)]; shed.vivo = [(T['atras'], T['olham']), (T['juca'], T['vira']), (T['convite'], T['saem']), (T['mel'], 999)]
shed.gestos = [(28, 32.1, 'nuca'), (38.4, 54.5, 'solta'), (97, 999, 'mesa_')]; shed.inclina = [(0, 0), (29, 6), (38.4, -4), (47.9, 5), (999, 0)]; shed.cor = [(0, .5), (999, .4)]; shed.extra = senta((T['dia'], 999)); shed.olha = [(0, (0, 0)), (38.4, (0, 0)), (41.5, (0, 6)), (999, (0, 0))]
# ---------------------------------------------------------------- turma: longe no corredor e na sala
TURMA = [('azul', True, '#f6ead8', 'azul'), ('kai', False, '#fdf1ea', None), ('noah', False, '#8f7268', None), ('leo', False, '#fde3da', None), ('tigre', False, '#f3e6e8', None), ('flora', True, '#fbe3d8', 'claro'), ('morgana', True, '#f3ecf2', 'escuro'), ('diaba', True, '#f4f2f2', 'branco'), ('gata', True, '#fbf7f8', 'branco'), ('coelha', True, '#fdf3ee', 'palido')]
LONGE = dict(kai=(1.1, 20, 200, 0), leo=(.2, 20.6, 60, 0), flora=(-1.9, 26, 90, 0), gata=(-.9, 26.4, 270, 0), tigre=(1.2, 31, 0, 1), morgana=(-1.2, 34, 180, 1)); LUG = dict(kai=(-1.6, 1.0), leo=(1.6, 1.0), noah=(4.8, -1.6), tigre=(-4.8, -1.6), flora=(-1.6, -4.2), morgana=(4.8, -4.2), diaba=(-4.8, -4.2), gata=(-4.8, 1.0), coelha=(-1.6, -1.6))
for i, (n, g, pe, cb) in enumerate(TURMA):
    if n == 'azul': continue
    u_ = U(NS / f'{n}.png', n, g, pe, cabelo=cb, completa=n in ('flora', 'coelha', 'diaba')); v = bonecos.gente(SA, u_, n); escola.em_hd(SA, n, u_); v['luz'] = 14; fz = i * 1.9
    def f(t, k, n=n, fz=fz):
        base = dict(brilho=0, pecas={}, respira=ar(t / 3.4 + fz))
        if t < T['fora'] and n in LONGE: x, z, gi, an = LONGE[n]; z += an * (3.5 * S(t * .12 + fz)); p = an * 20 * S(t * 4 + fz); return dict(base, p=list(k_(x, 0, z)), giro=gi + 6 * S(t * .5 + fz), cabeca=[3 * S(t * .9 + fz), 8 * S(t * .4 + fz), 2 * S(t * .7)], direito=[-6 - p * .7, 0, 8], esquerdo=[-6 + p * .7, 0, -8], pernas=[p, -p])
        if t >= T['dia'] and n in LUG and not (n == 'leo' and t < 0): x, z = LUG[n]; olha = 14 * suave(t, 106, 108); return dict(base, p=list(s_(x, -.30, z)), giro=0, cabeca=[12 + 2 * S(t * .9 + fz) - olha * .6, 7 * S(t * .4 + fz) - (olha * 1.6 if x < 4 else 0), 0], direito=[-50 + 4 * S(t * 1.8 + fz), -14, 0], esquerdo=[-46, 14, 0], pernas=[-84, -84])
        return None
    ep.objeto(n, v, f)
# ---------------------------------------------------------------- objetos
def pecinhas(nome, bloco, pecas, f, luz=None):
    v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = True; luz and v.__setitem__('luz', luz)
    def g(t, k):
        q = f(t)
        if q is None: return None
        p, gi, tb = q; return dict(parado(p, gi, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(ro or (0, 0, 0))) for i, (x, y, z, a, b, c, *ro) in enumerate(pecas)}), **(dict(tomba=tb) if tb else {}))
    ep.objeto(nome, v, g)
def caderno(t):
    if t < 38.3:
        def frente(a, d=.70, y=1.10): q = vetor(t, a.onde); g = math.radians(vetor(t, a.giro)); return [q[0] - math.sin(g) * d, -60 + q[1] + y, q[2] + math.cos(g) * d]
        u = suave(t, 15.0, 15.8); p = [x + (y - x) * u for x, y in zip(frente(mel), k_(0, 1.10, 1.40))]; gi = vetor(t, mel.giro) if t < 14.7 else 180
        if t > 33.4: w = suave(t, 33.4, 34.2); p = [x + (y - x) * w for x, y in zip(p, frente(luna))]
        return p, gi + 2 * S(t * 1.1), [-14, 0, 2.5 * S(t * 1.4) if 16 < t < 33 else 0, 0, 0, 0]
pecinhas('cad_a', 'light_blue_concrete', [(0, 0, 0, .28, .36, .05)], caderno); pecinhas('cad_b', 'white_concrete', [(.014, 0, 0, .275, .335, .04)], caderno); pecinhas('cad_c', 'yellow_concrete', [(0, .12, .02, .16, .06, .02)], caderno)
def faca(t):
    if T['senta'] <= t < 83.3: return a_(2.42, 1.10, -3.30), 90, [90, 0, 0, 0, 0, 0]
    if t < T['somb'] and t >= 83.3:
        r = luna.quadro(ep, t, round(t * QPS)); g = math.radians(r['giro']); d = r['direito']; q = math.radians(d[0]); lx, lz = -math.cos(g) * .34, -math.sin(g) * .34; fr = .66 * math.sin(-q); return [r['p'][0] + lx - math.sin(g) * fr, r['p'][1] + 1.38 - .66 * math.cos(q), r['p'][2] + lz + math.cos(g) * fr], r['giro'], [d[0] + (30 if t < 84.6 else 0), 0, 0, 0, 0, 0]
pecinhas('faca_a', 'iron_block', [(0, -.33, 0, .022, .42, .10), (0, -.57, .018, .018, .07, .062)], faca); pecinhas('faca_b', 'dark_oak_planks', [(0, -.02, 0, .046, .22, .066)], faca)
prato = lambda t: (s_(3.33, 1.02, .02), 335, None) if t >= T['mel'] else None
fatia = lambda t: (s_(4.88, .75, 1.72), 200, None) if t >= T['dia'] else None          # a fatia na carteira do Juca, com uma mordida
for n, f, m_ in (('pr', prato, 0), ('ft', fatia, 1)):
    z, c = (0, .27) if not m_ else (.045, .18); pecinhas(n + 'a', 'white_concrete', [(0, 0, 0, .40, .018, .40)], f); pecinhas(n + 'b', 'pink_concrete', [(0, .055, z, .17, .085, c), (0, .165, z, .17, .085, c)] + ([(.05, .03, -.12, .05, .035, .05), (-.04, .03, -.15, .03, .03, .03)] if m_ else []), f); pecinhas(n + 'c', 'white_wool', [(0, .11, z, .175, .03, c + .005), (0, .222, z, .18, .035, c + .01)], f); pecinhas(n + 'd', 'red_concrete', [(0, .265, z + .05, .055, .055, .055)], f)
MU = escola.desenhos(SA, dict(shed=sk / 'voce/skin.png', nina=NS / 'nina.png', azul=NS / 'azul.png', juca=sk / 'poderes/juca-skin.png'), 88, 32); MU['luz'] = 13; ep.objeto('mural', MU, lambda t, k: parado(a_(-1.62, 1.78, -3.96), 0, dict(mur=[0, 0, 0, 0, 0, 0, 1, 1, 1])) if T['entra'] <= t < T['dia'] else None)
SB = escola.sombra(SA); SB['luz'] = 6
def sombra_(t, k):
    if not T['somb'] <= t < T['dia']: return None
    u = suave(t, 90.6, 92.2); b = 150 * (1 - u) + 20 * u + 8 * S(t * 2.2) * .3; b = b - 0 if t < 93.55 else b + 95 * min(1, (t - 93.55) / .14); s = 1 + .10 * suave(t, 90.6, 93.5); return dict(parado(a_(4.93, .55, .35), 90, dict(tab=[0, 0, 0, 0, 0, 0, s, s, 1], braco=[0, 0, b, 0, 0, 0, 1, 1, 1], sc=[0, 0, 0, 0, 0, 0, 1, 1, 1], sb=[0, 0, 0, 0, 0, 0, 1, 1, 1])))
ep.objeto('sombra', SB, sombra_)
for q in (('mel', 'cora', 6.4, 8.4, .30, 2.0, .26), ('luna', 'cora', 45.6, 47.3, .26, 2.02, .18), ('juca', 'excl', 48.4, 49.6, .34, 1.98, .28)): icone(ep, *q)
BR = dict(pega=lambda t: ([-62, -20, 0], [-20, 0, -6])); quem_filma(ep, SA / 'u_shed.png', BR, [(3.2, 5.2, 'pega')], lambda t: (-78, -78, .2) if t >= T['dia'] else (0, 0, 0), lambda t: not pov(t) or t >= T['ele'])
# ---------------------------------------------------------------- cenário
m = Mundo(13, 2300); mo = escola.Movel(m); escola.corredor_janelas(m, mo, *K0); escola.casa_da_luna(m, mo, *CA); escola.vila_da_luna(m, mo, *CF); escola.sala_de_aula(m, mo, *S0, 3)
longe = lambda x, z: (50 < x < 84 and -74 < z < -12) or (-40 < x < -20 and -94 < z < -72) or (4 < x < 36 and -96 < z < -58) or (-76 < x < -40 and 26 < z < 56)
m.P += m.luzes; m.floresta(longe, 110, 18, 90, 0, -20, ('cherry', 'oak', 'birch', 'cherry')); ep.cenario = m.fim(); print('móveis', mo.n)
for i in range(110): ep.ev(i * .53, *[f'particula cherry_leaves {K0[0] + R.uniform(4, 12):.2f} {-60 + R.uniform(3, 7):.2f} {K0[1] + R.uniform(-2, 24):.2f} 0 0 0' for _ in range(3)])
ep.camadas = dict(cor=f"eq=gamma=1.04:saturation=1.08:contrast=1.03", brilho=.30, pretos=[[57.9, 58.4, .5, .5], [T['preto'], T['dia'], .03, .5], [113.0, 113.08, .03, .05], [114.6, 114.68, .03, .05], [T['fecha'], 999, .05, .1]])
# ---------------------------------------------------------------- som
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'band', [200, 900]) * .003
alegre(som, .0, 9.2, .042, .30, 262, .08); som.corda(9.2, 5.4, [nota(q - 12) for q in (0, 3, 7)], .05, 1.0, 700); [som.pizz(14.8 + i * .6, f, .034) for i, f in enumerate((392, 370, 392, 311, 392, 370, 330, 311, 294, 311, 330, 311, 294, 277, 262, 277, 294, 277, 262, 247, 262, 247))]
alegre(som, 28.7, 36.6, .038, .30, 262, .08); alegre(som, 38.6, 41.4, .036, .30, 294, .06); som.corda(41.4, 6.2, [nota(q - 24) for q in (0, 1, 7)], .10, 1.6, 560); som.sino(42.6, (1480, 1568), .03, 4); alegre(som, 48.2, 56.6, .040, .30, 294, .08); som.corda(56.6, 5.2, [nota(q - 24) for q in (0, 1, 6)], .11, 1.2, 520)
[j('ambient/weather/rain' + str(1 + i % 2), 58.5 + i * 1.5, .0) for i in ()]; [som.sino(61.6 + i * 1.15, (nota(q + 24),), .026, 3, 1.4) for i, q in enumerate((0, 3, 7, 8, 7, 3, 2, 3, 0, 3, 7, 8, 7, 3, 2, -1, 0, 3, 7, 8, 7, 3, 2))]          # caixinha de música
for a in np.arange(61.6, 93.2, 1.0): som.pizz(a, 1900, .006)          # relógio
j('item/sword/slash' if False else 'item/armor/equip_iron1', 83.3, .10); som.corda(84.6, 9.1, [nota(q - 24) for q in (0, 1, 6, 7)], .15, 5.0, 760); [som.tambor(85.6 + i * .92, .14 + i * .018, 44) for i in range(9)]; [j('step/wood' + str(1 + i % 4), 85.5 + i * .95, .05) for i in range(4)]
som.batida(T['preto'], 1.0, 40, 1.6); j('entity/player/attack/strong1' if False else 'random/wood_click', T['preto'] + .02, .16); [j('random/wood_click', 94.5 + i * (.16 - i * .008), .06 - i * .006) for i in range(7)]; [j('random/eat' + str(1 + i % 3), 95.7 + i * .30, .022) for i in range(4)]
[som.sino(97.7 + i * .16, (1318, 1760), .04, 5, .5) for i in range(4)]; [som.pizz(98.6 + i * .5, f, .036) for i, f in enumerate((330, 311, 294, 277, 262, 247))]; som.corda(102.3, 11.0, [nota(q - 24) for q in (0, 1, 7)], .09, 2.0, 540); [som.pizz(106.4 + i * .62, f, .03) for i, f in enumerate((784, 740, 784, 622, 784, 740, 659, 622, 587, 554))]
for a in (113.0, 114.6): j('random/click', a, .09)
som.corda(113.6, 2.8, [nota(q - 24) for q in (0, 1, 6, 7)], .16, 1.4, 860); [som.tambor(113.8 + i * .55, .24, 42) for i in range(5)]; som.batida(T['fecha'], 1.0, 38, 1.8)
[j('step/stone' + str(1 + i % 4), 36.3 + i * .42, .05) for i in range(5)]; [j('step/stone' + str(1 + i % 4), 54.9 + i * .45, .05) for i in range(8)]
tons(ep, [[0, T['fora'], .60, 1.20, 1.08, [1.09, 1.02, .95]], [T['fora'], T['entra'], .72, 1.25, 1.08, [1.0, 1.0, 1.15]], [T['entra'], T['dia'], .60, 1.18, 1.08, [1.18, 1.0, .92]], [T['dia'], T['fim'], .74, 1.16, 1.06, [1.06, 1.02, 1.0]], [T['fim'], 999, .92, 1.08, 1.10, [1.06, .97, .99]]])
legendas(ep)
def ltr(a, b, t, k, y, c): return f'Dialogue: 2,{legenda.tempo(a)},{legenda.tempo(b)},luna,{{\\pos(540,{y})\\fs{k}\\1c{legenda.cor(c)}\\fad(180,200)}}{t}'
arq = SA / 'legenda.ass'; arq.write_text(arq.read_text() + '\n'.join((ltr(96.0, 97.5, 'no dia seguinte...', 92, 960, '#ffffff'), ltr(116.7, 118.9, 'PARTE 3', 190, 860, '#ffffff'), ltr(117.0, 118.9, 'não come o bolo', 100, 1060, '#ff5c86'))) + '\n')
ep.grava(SHADER + 'RAIN_PUDDLES=0\nREFLECTION_RES=1.0\nBLOCK_REFLECT_QUALITY=3\nCOLORED_LIGHTING=128\nSSAO_I=120\nLIGHTSHAFT_QUALI_DEFINE=3\nTM_EXPOSURE=1.0\nXLIGHT_R=0.90\nXLIGHT_G=1.00\nXLIGHT_B=1.30\n', eco=.22)
