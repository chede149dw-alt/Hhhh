"""ELA MUDOU DE ESCOLA · parte 2: ELA ME CHAMOU PRA CASA DELA. Ritmo calmo: tomadas longas, pose parada, câmera que escolhe o melhor ângulo."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola
from escola import uniforme, recolore, boneca, lugar, senta
Brilho.calma = 1
CORES.update(mel=('#e03bd0', .80), eu=('#df3528', .72), juca=('#1fa35a', .80), luna=('#8a0f3c', .80))
DUR = 109.0; ep = Episodio('escola2', sys.argv[1], DUR, 88); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('mel', .5, 'mel', 0, 1.98), ('eu', 3.1, 'eu', 0, 1.95), ('mel', 5.7, 'mel', 3.45, 6.45), ('eu', 9.9, 'eu2', 0, 2.52), ('mel', 12.8, 'mel3', 0, 1.6), ('eu', 14.7, 'eu2', 3.36, 4.45), ('mel', 16.8, 'mel3', 2.62, 5.8), ('eu', 20.5, 'eu2', 5.22, 6.7), ('mel', 24.0, 'mel3', 6.45, 9.95),
         ('juca', 30.6, 'juca3', 0, 2.65), ('eu', 33.6, 'eu2', 7.02, 7.6), ('juca', 36.0, 'juca3', 3.36, 4.8), ('juca', 39.2, 'juca3', 5.35, 8.5), ('eu', 42.8, 'eu2', 8.14, 10.0), ('juca', 45.1, 'juca3', 8.94, 10.95),
         ('juca', 51.8, 'juca2', 0, 2.66), ('juca', 54.9, 'juca3', 11.34, 13.3), ('luna', 57.9, 'luna', 20.5, 21.68), ('juca', 60.2, 'juca2', 8.15, 9.6), ('juca', 74.0, 'juca', 14.6, 16.65), ('luna', 78.0, 'luna3', .1, 2.55), ('eu', 87.6, 'eu', 9.3, 11.45), ('luna', 91.0, 'luna', 27.88, 29.78), ('mel', 95.2, 'mel2', 0, 2.8)]
for f in FALAS: ep.fala(*f, .13, .14)
H = lambda o: (lambda x, y, z: (o[0] + x, y - 60, o[1] + z)); K0, CA, S0, CF = (60, -62), (-30, -84), (-60, 40), (16, -74); k_, a_, s_, f_ = map(H, (K0, CA, S0, CF))
NOITE = 17200; ep.hora = [(0, 2300), (38.19, 2300), (38.2, 11400), (47.89, 11400), (47.9, NOITE), (82.6, NOITE), (82.61, 2300), (999, 2300)]
T = dict(arm=9.3, abre=16.2, tranca=23.5, sussurro=29.5, convite=38.2, fora=47.9, entra=50.8, mural=57.3, senta=63.0, faca=68.5, volta=71.9, somb=77.0, preto=81.2, dia=85.0, ele=90.2, mel=94.2, bilhete=99.0, fim=102.0, fecha=106.3)
# ---------------------------------------------------------------- câmeras
P = lambda a, b, *r: ep.plano(a, b, *r); M = .28
P(0, T['arm'], [(0, k_(.3, 1.60, .1)), (9.3, k_(.3, 1.60, .25))], [(0, k_(.40, 1.34, 2.2)), (9.3, k_(.15, 1.38, 2.6))], [(0, 78), (9.3, 72)], M)
P(T['arm'], T['abre'], [(9.3, k_(-2.42, 1.52, 2.5)), (16.2, k_(-2.40, 1.50, 2.5))], [(9.3, k_(0, 1.26, 2.52)), (16.2, k_(0, 1.28, 2.52))], [(9.3, 86), (16.2, 82)], .2)
P(T['abre'], T['tranca'], [(16.2, k_(1.75, 1.52, 2.55)), (23.5, k_(1.55, 1.50, 2.62))], [(16.2, k_(-.75, 1.24, 2.70)), (23.5, k_(-.75, 1.28, 2.72))], [(16.2, 66), (23.5, 60)], M)
P(T['tranca'], T['sussurro'], [(23.5, k_(.2, 1.56, 1.25)), (29.5, k_(.12, 1.54, 1.42))], [(23.5, k_(-.75, 1.36, 3.25)), (29.5, k_(-.95, 1.38, 3.25))], [(23.5, 64), (29.5, 58)], M)
P(T['sussurro'], T['convite'], [(29.5, k_(.75, 1.55, 5.7)), (38.2, k_(.68, 1.55, 5.5))], [(29.5, k_(-.12, 1.28, 2.6)), (38.2, k_(-.10, 1.32, 2.6))], [(29.5, 62), (38.2, 56)], M)
P(T['convite'], T['fora'], [(38.2, k_(2.55, 1.52, .95)), (47.9, k_(2.35, 1.50, .92))], [(38.2, k_(-.3, 1.20, .86)), (47.9, k_(-.3, 1.22, .88))], [(38.2, 60), (47.9, 56)], M)
P(T['fora'], T['entra'], [(47.9, f_(5.2, 1.7, -17.5)), (50.8, f_(5.0, 1.8, -14.8))], [(47.9, f_(4.2, 4.0, 2)), (50.8, f_(4.4, 3.4, 2))], [(47.9, 60), (50.8, 54)], .2)
P(T['entra'], T['mural'], [(50.8, a_(-2.4, 1.6, 4.3)), (57.3, a_(-2.1, 1.55, 3.8))], [(50.8, a_(.5, 1.2, -.9)), (57.3, a_(.4, 1.22, -.9))], [(50.8, 70), (57.3, 64)], .2)
P(T['mural'], T['senta'], [(57.3, a_(-.2, 1.55, 1.7)), (63.0, a_(-.3, 1.55, 1.35))], [(57.3, a_(-.75, 1.52, -3.6)), (63.0, a_(-.72, 1.50, -3.6))], [(57.3, 74), (63.0, 70)], .2)
P(T['senta'], T['faca'], [(63.0, a_(-.5, 1.42, 4.3)), (68.5, a_(-.45, 1.42, 3.8))], [(63.0, a_(.05, 1.12, -.5)), (68.5, a_(.05, 1.15, -.6))], [(63.0, 60), (68.5, 54)], .2)
P(T['faca'], T['volta'], [(68.5, a_(3.75, 1.95, -2.55)), (71.9, a_(3.65, 1.92, -2.6))], a_(2.15, 1.02, -3.12), [(68.5, 40), (71.9, 36)], .1)
P(T['volta'], T['somb'], [(71.9, a_(-.55, 1.30, 3.3)), (77.0, a_(-.5, 1.30, 2.9))], [(71.9, a_(.15, 1.10, 0)), (77.0, a_(.12, 1.14, 0))], [(71.9, 52), (77.0, 48)], .2)
P(T['somb'], T['dia'], [(77.0, a_(.25, 1.78, .55)), (81.3, a_(.75, 1.76, .5))], [(77.0, a_(4.4, 1.28, .22)), (81.3, a_(4.4, 1.38, .22))], [(77.0, 50), (81.3, 47)], .2)
P(T['dia'], T['ele'], [(85.0, s_(3.55, 1.35, .15)), (90.2, s_(3.70, 1.30, .45))], [(85.0, s_(4.85, .75, 1.75)), (90.2, s_(4.85, .78, 1.75))], [(85.0, 56), (90.2, 48)], M)
P(T['ele'], T['mel'], [(90.2, s_(2.4, 1.36, .75)), (94.2, s_(2.35, 1.35, .55))], [(90.2, s_(1.52, 1.10, -1.7)), (94.2, s_(1.50, 1.12, -1.7))], [(90.2, 58), (94.2, 54)], M)
P(T['mel'], T['bilhete'], [(94.2, s_(2.75, 1.58, .35)), (99.0, s_(2.95, 1.55, .6))], [(94.2, s_(4.75, 1.15, 2.3)), (99.0, s_(4.7, 1.20, 2.3))], [(94.2, 62), (99.0, 56)], M)
P(T['bilhete'], T['fim'], [(99.0, s_(4.42, 1.66, .95)), (102.0, s_(4.46, 1.64, 1.05))], s_(4.80, 1.16, 1.98), [(99.0, 58), (102.0, 54)], .1)
P(T['fim'], 999, [(102.0, s_(3.75, 1.52, .75)), (106.5, s_(3.85, 1.52, 1.0))], [(102.0, s_(5.15, 1.44, 2.6)), (106.5, s_(5.2, 1.44, 2.6))], [(102.0, 56), (106.5, 50)], M)
pov = lambda t: t < T['arm']
# ---------------------------------------------------------------- poses paradas
GESTOS.update(entrega=lambda t: ([-66, -13, 0], [-66, 13, 0]), cruzado=lambda t: ([-52, -46, -4], [-40, 48, 4]), solta=lambda t: ([4, 0, 13], [4, 0, -13]), atras_=lambda t: ([26, 0, -12], [26, 0, 12]), seg_e=lambda t: ([2, 0, 16], [-70, -4, 0]), seg_d=lambda t: ([-70, 4, 0], [2, 0, -16]), nuca=lambda t: ([-158, 0, -14], [2, 0, -18]), cochicha=lambda t: ([-118, -30, 0], [2, 0, -14]), abre_c=lambda t: ([-10, 0, 52], [-10, 0, -52]), escreve=lambda t: ([-52 + 2.5 * S(t * 5), -16 + 3 * S(t * 3), 0], [-46, 14, 0]), mexe=lambda t: ([-58, -12, 0], [-50, 12, 0]), pega_f=lambda t: ([-72, -8, 0], [-30, 6, 0]), esconde=lambda t: ([24, 0, -10], [4, 0, -12]), ergue=lambda t: ([-168, 0, 0], [2, 0, -12]), prato_=lambda t: ([-64, -16, 0], [-64, 16, 0]), mesa_=lambda t: ([-50, -14, 0], [-46, 14, 0]), anda_=lambda t: ([2, 0, 9], [2, 0, -9]))
sk = RAIZ / 'cenas'; NS = sk / 'escola1/skins'; U = lambda s, n, g, pe, **k: uniforme(s, SA / f'u_{n}.png', g, pe, **k)
# ---- Mel
MV = boneca(SA, U(sk / 'moca/skin.png', 'mel', True, '#b9a494'), 'mel'); mel = brilho(ep, 'mel', MV, luz=14)
mel.onde = lugar((0, k_(.35, 0, 2.15)), (T['arm'], k_(-.40, 0, 3.12)), (T['abre'], k_(-.70, 0, 3.25)), (T['mel'], s_(5.0, 0, 2.55)))
mel.giro = [(0, 180), (9.29, 180), (9.3, 100), (16.19, 100), (16.2, 214), (23.49, 214), (23.5, 205), (85, 205), (85.1, 158), (999, 158)]
mel.olha = [(0, (-9, 6)), (5.5, (-9, 6)), (6.2, (-4, 20)), (8.8, (-4, 18)), (9.29, (-9, 6)), (9.3, (4, 0)), (12.6, (4, 0)), (13.2, (2, 26)), (16.19, (2, 26)), (16.2, (18, 0)), (19.4, (18, 0)), (20.3, (-2, 0)), (23.5, (-4, 0)), (27.6, (-4, 0)), (28.5, (0, -30)), (85, (0, 0)), (94.3, (26, 10)), (98, (26, 10)), (98.6, (16, 0)), (102, (16, 0)), (103.0, (-10, 0)), (999, (-10, 0))]
mel.inclina = [(0, -5), (3, 4), (6, 8), (9.3, 0), (13, 7), (16.2, 0), (19, -5), (24, 4), (28, 0), (94.4, -5), (102, 3), (999, 3)]
mel.gestos = [(-1, 9.25, 'entrega'), (9.3, 16.15, 'cruzado'), (16.2, 29.5, 'entrega'), (94, 98.2, 'solta'), (98.25, 999, 'entrega')]
mel.vivo = [(0, T['sussurro']), (T['mel'], 999)]; mel.cor = [(0, .15), (5.5, .15), (6.2, 1), (9, .8), (11, .1), (999, .1)]; mel.feliz = []; mel.sem_piscar = [(102, 999)]
# ---- Luna
LV = boneca(SA, escola.olho_aberto(U(NS / 'luna.png', 'luna', True, '#fbeaec', cabelo='preto_rosa', so_cima=True)), 'luna', '#fdf4f5', '#2a1820', escola.luna_extras, 51); luna = brilho(ep, 'luna', LV, luz=14)
# ela quase não aparece: sempre no canto, atrás de alguma coisa, ou só um pedaço
luna.onde = lugar((0, k_(-2.60, 0, 14.7)), (T['arm'], k_(4.9, 0, 2.55)), (T['tranca'], [(23.5, k_(-2.60, 0, 6.5)), (27.3, k_(-2.60, 0, 6.5)), (28.3, k_(-3.2, 0, 6.5))]), (T['sussurro'], k_(-.13, 0, 4.72)), (T['fora'], [(47.9, f_(6.5, 0, 1.1)), (49.3, f_(6.5, 0, 1.1)), (50.2, f_(7.6, 0, 1.1))]),
                  (T['entra'], a_(3.85, 0, -1.2)), (T['mural'], a_(.92, 0, -1.7)), (T['senta'], [(63.0, a_(1.75, 0, -2.45)), (71.89, a_(1.75, 0, -2.45)), (71.9, a_(1.9, 0, -.95)), (73.5, a_(1.9, 0, -.95)), (76.4, a_(.98, 0, -.8))]), (T['dia'], s_(.42, 0, -2.3)), (T['fim'], s_(5.55, 0, 5.4)))
luna.giro = [(0, 180), (9.29, 180), (9.3, 90), (23.49, 90), (23.5, 200), (29.49, 200), (29.5, 190), (47.89, 190), (47.9, 180), (50.79, 180), (50.8, 405), (57.29, 405), (57.3, 500), (62.99, 500), (63.0, 540), (71.89, 540), (71.9, 460), (74.5, 440), (76.4, 380), (84.99, 380), (85, 345), (101.9, 345), (102, 520), (999, 520)]
luna.olha = [(0, (2, 0)), (999, (2, 0))]
luna.inclina = [(0, 0), (9.3, 0), (9.31, 9), (23.5, 9), (23.51, -10), (29.5, 0), (47.9, 0), (50.8, 9), (63, 0), (75, 0), (76.6, 11), (90.2, 6), (102, 13), (999, 13)]
luna.gestos = [(-1, 62.9, 'atras_'), (63.0, 69.2, 'mexe'), (69.3, 71.85, 'pega_f'), (71.9, 80, 'esconde'), (85, 999, 'atras_')]
luna.cor = [(0, 0), (999, 0)]; luna.feliz = []; luna.vivo = [(2.6, 8.6), (11.0, T['abre']), (T['tranca'], T['convite']), (T['fora'], 81.2), (T['ele'], T['mel']), (104.62, 105.5)]; luna.sem_piscar = [(0, 999)]
VAZIO = ((0, 999),)
def luna_x(t, k, r):
    v = any(a <= t < b for a, b in VAZIO)
    for n in ('vazD', 'vazE'): r['pecas'][n] = E(1) if v else NADA; r['pecas'][n + 'l'] = E(1)
luna.extra = luna_x
# ---- Juca
JV = boneca(SA, U(sk / 'poderes/juca-skin.png', 'juca', False, '#d2b6ae', cabelo=None), 'juca', '#d2b6ae', '#1c1a18', semente=48); juca = brilho(ep, 'juca', JV, luz=14)
juca.onde = lugar((0, [(29.5, k_(-.75, 0, -1.6)), (30.6, k_(-.45, 0, .75))]), (T['convite'], k_(-.30, 0, 1.40)), (T['entra'], a_(.0, 0, .55)), (T['mural'], a_(-.72, 0, -1.55)), (T['senta'], a_(-.2, 0, .35)))
juca.giro = [(0, 0), (30.4, 0), (31.0, 300), (34.6, 300), (35.2, 330), (38.19, 330), (38.2, 220), (47.89, 220), (50.8, 385), (54.6, 385), (55.6, 345), (57.29, 345), (57.3, 176), (58.2, 176), (59.2, 238), (61.8, 238), (62.6, 190), (62.99, 190), (63.0, 360), (999, 360)]
juca.olha = [(0, (0, 0)), (29.5, (0, 0)), (31, (4, 0)), (38.19, (4, 0)), (38.2, (12, 0)), (42.4, (12, 0)), (43, (-3, 0)), (50.79, (-3, 0)), (50.8, (-8, -20)), (53, (-8, 20)), (54.6, (-6, 0)), (57.3, (-6, 0)), (62.99, (-4, 0)), (63.0, (18, 0)), (73.6, (18, 0)), (74.3, (0, 0)), (999, (2, 0))]
juca.inclina = [(0, 0), (30.8, -6), (33.4, 4), (39.4, 7), (43, -4), (45.4, 8), (51.8, 6), (55, -8), (58, 0), (60.2, 8), (63.4, 5), (68, -4), (74, 7), (999, 0)]
juca.gestos = [(29, 30.6, 'anda_'), (30.7, 34.4, 'cochicha'), (34.5, 38.1, 'solta'), (38.2, 47.8, 'seg_n'), (50.8, 54.6, 'abre_c'), (54.7, 57.2, 'nuca'), (57.3, 62.9, 'solta'), (63.0, 82, 'escreve')]; GESTOS.update(seg_n=lambda t: ([-10, 0, 14], [-74, 14, 0]))
juca.vivo = [(T['sussurro'], T['fora']), (T['entra'], 82)]; juca.feliz = [(39.4, 41.2), (46, 47.4), (60.8, 62.4)]; juca.extra = senta((T['senta'], 82)); juca.cor = [(0, .1), (999, .1)]
# ---- Shed em terceira pessoa
VS = boneca(SA, U(sk / 'voce/skin.png', 'shed', False, '#f8d2b8', cabelo='shed'), 'shed3', '#f4cbb0', '#4a4258', semente=44); shed = brilho(ep, 'shed', VS, luz=14); shed.voz = 'eu'
shed.onde = lugar((0, k_(0, 0, -.1)), (T['arm'], k_(-.45, 0, 1.92)), (T['abre'], k_(-.78, 0, 2.10)), (T['sussurro'], k_(.38, 0, .95)), (T['convite'], k_(-.25, 0, .15)), (T['dia'], s_(1.6, 0, -1.6)))
shed.giro = [(0, 0), (9.29, 0), (9.3, 82), (16.19, 82), (16.2, 326), (29.49, 326), (29.5, 60), (38.19, 60), (38.2, 322), (84.99, 322), (85, 345), (90.3, 345), (91.4, 345), (999, 345)]; shed.vivo = [(T['arm'], T['tranca']), (T['sussurro'], T['fora']), (T['ele'], 999)]
shed.gestos = [(9.3, 11.1, 'pega_f'), (11.15, 16.15, 'entrega'), (16.2, 20.4, 'solta'), (20.45, 23.4, 'nuca'), (29, 47.8, 'solta'), (85, 999, 'mesa_')]; shed.inclina = [(0, 0), (9.4, 5), (14.6, -6), (20.5, 8), (29.5, -4), (33.6, 7), (42.8, -7), (91, 4), (999, 0)]; shed.cor = [(0, .4), (999, .4)]; shed.extra = senta((T['dia'], 999)); shed.olha = [(0, (0, 0)), (9.3, (10, 0)), (13, (4, 0)), (16.2, (4, 0)), (34.8, (-4, 0)), (38.2, (2, 0)), (85, (2, 0)), (92, (2, 14)), (999, (2, 14))]
# ---------------------------------------------------------------- turma: longe no corredor e na sala
TURMA = [('azul', True, '#f6ead8', 'azul'), ('kai', False, '#fdf1ea', None), ('noah', False, '#8f7268', None), ('leo', False, '#fde3da', None), ('tigre', False, '#f3e6e8', None), ('flora', True, '#fbe3d8', 'claro'), ('morgana', True, '#f3ecf2', 'escuro'), ('diaba', True, '#f4f2f2', 'branco'), ('gata', True, '#fbf7f8', 'branco'), ('coelha', True, '#fdf3ee', 'palido')]
LONGE = dict(kai=(1.1, 20, 200, 0), leo=(.2, 20.6, 60, 0), flora=(-1.9, 26, 90, 0), gata=(-.9, 26.4, 270, 0), tigre=(1.2, 31, 0, 1), morgana=(-1.2, 34, 180, 1)); LUG = dict(kai=(-1.6, 1.0), leo=(1.6, 1.0), noah=(4.8, -1.6), tigre=(-4.8, -1.6), flora=(-1.6, -4.2), morgana=(4.8, -4.2), diaba=(-4.8, -4.2), gata=(-4.8, 1.0), coelha=(-1.6, -1.6))
for i, (n, g, pe, cb) in enumerate(TURMA):
    if n == 'azul': continue
    u_ = U(NS / f'{n}.png', n, g, pe, cabelo=cb, completa=n in ('flora', 'coelha', 'diaba')); v = bonecos.gente(SA, u_, n); escola.em_hd(SA, n, u_); v['luz'] = 14; fz = i * 1.9
    def f(t, k, n=n, fz=fz):
        base = dict(brilho=0, pecas={}, respira=ar(t / 3.4 + fz))
        if t < T['fora'] and n in LONGE: x, z, gi, an = LONGE[n]; z += an * (3.5 * S(t * .12 + fz)); p = an * 20 * S(t * 4 + fz); return dict(base, p=list(k_(x, 0, z)), giro=gi + 6 * S(t * .5 + fz), cabeca=[3 * S(t * .9 + fz), 8 * S(t * .4 + fz), 2 * S(t * .7)], direito=[-6 - p * .7, 0, 8], esquerdo=[-6 + p * .7, 0, -8], pernas=[p, -p])
        if t >= T['dia'] and n in LUG and not (n == 'leo' and t < 0): x, z = LUG[n]; olha = 14 * suave(t, 95, 97); return dict(base, p=list(s_(x, -.30, z)), giro=0, cabeca=[12 + 2 * S(t * .9 + fz) - olha * .6, 7 * S(t * .4 + fz) - (olha * 1.6 if x < 4 else 0), 0], direito=[-50 + 4 * S(t * 1.8 + fz), -14, 0], esquerdo=[-46, 14, 0], pernas=[-84, -84])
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
def frente(a, t, d=.70, y=1.10): q = vetor(t, a.onde); g = math.radians(vetor(t, a.giro)); return [q[0] - math.sin(g) * d, -60 + q[1] + y, q[2] + math.cos(g) * d]
def caderno(t): return (frente(mel, t), 180 + 2 * S(t * 1.1), [-14, 0, 0, 0, 0, 0]) if t < T['arm'] else None
def rosa(t):          # o caderno sem nome, que apareceu no armário trancado
    if T['arm'] <= t < T['abre']: u = suave(t, 10.6, 11.6); a = k_(-1.70, .98, 2.5); return [x + (y - x) * u for x, y in zip(a, frente(shed, t, .62, 1.08))], 262, [-60 + 34 * u, 0, 0, 0, 0, 0]
    if T['abre'] <= t < T['sussurro']: return frente(mel, t), vetor(t, mel.giro), [-20, 0, 0, 0, 0, 0]
pecinhas('ros_a', 'pink_concrete', [(0, 0, 0, .28, .36, .05)], rosa); pecinhas('ros_b', 'white_concrete', [(.014, 0, 0, .275, .335, .04)], rosa); pecinhas('ros_c', 'red_concrete', [(-.03, .04, .026, .05, .05, .01), (.03, .04, .026, .05, .05, .01), (0, .0, .026, .09, .06, .01), (0, -.04, .026, .04, .04, .01)], rosa)
pecinhas('armario', 'cyan_concrete', [(0, .0, -.44, .60, 2.2, .06), (0, .0, .44, .60, 2.2, .06), (0, -.62, 0, .60, .05, .88)], lambda t: (k_(-2.05, 1.55, 2.5), 0, None) if T['arm'] <= t < T['abre'] else None)
pecinhas('cad_a', 'light_blue_concrete', [(0, 0, 0, .28, .36, .05)], caderno); pecinhas('cad_b', 'white_concrete', [(.014, 0, 0, .275, .335, .04)], caderno); pecinhas('cad_c', 'yellow_concrete', [(0, .12, .02, .16, .06, .02)], caderno)
def faca(t):
    if T['senta'] <= t < 70.4: return a_(2.42, 1.10, -3.30), 90, [90, 0, 0, 0, 0, 0]
    if 70.4 <= t < T['somb']:
        r = luna.quadro(ep, t, round(t * QPS)); g = math.radians(r['giro']); d = r['direito']; q = math.radians(d[0]); lx, lz = -math.cos(g) * .34, -math.sin(g) * .34; fr = .66 * math.sin(-q); return [r['p'][0] + lx - math.sin(g) * fr, r['p'][1] + 1.38 - .66 * math.cos(q), r['p'][2] + lz + math.cos(g) * fr], r['giro'], [d[0] + (30 if t < 71.9 else 0), 0, 0, 0, 0, 0]
pecinhas('faca_a', 'iron_block', [(0, -.33, 0, .022, .42, .10), (0, -.57, .018, .018, .07, .062)], faca); pecinhas('faca_b', 'dark_oak_planks', [(0, -.02, 0, .046, .22, .066)], faca)
prato = lambda t: (s_(3.33, 1.02, .02), 335, None) if False else None
fatia = lambda t: (s_(4.88, .75, 1.72), 200, None) if t >= T['dia'] else None          # a fatia na carteira do Juca, com uma mordida
for n, f, m_ in (('pr', prato, 0), ('ft', fatia, 1)):
    z, c = (0, .27) if not m_ else (.045, .18); pecinhas(n + 'a', 'white_concrete', [(0, 0, 0, .40, .018, .40)], f); pecinhas(n + 'b', 'pink_concrete', [(0, .055, z, .17, .085, c), (0, .165, z, .17, .085, c)] + ([(.05, .03, -.12, .05, .035, .05), (-.04, .03, -.15, .03, .03, .03)] if m_ else []), f); pecinhas(n + 'c', 'white_wool', [(0, .11, z, .175, .03, c + .005), (0, .222, z, .18, .035, c + .01)], f); pecinhas(n + 'd', 'red_concrete', [(0, .265, z + .05, .055, .055, .055)], f)
MU = escola.desenhos(SA, dict(shed=sk / 'voce/skin.png', nina=NS / 'nina.png', azul=NS / 'azul.png', juca=sk / 'poderes/juca-skin.png'), 88, 32); MU['luz'] = 13; ep.objeto('mural', MU, lambda t, k: parado(a_(-1.62, 1.78, -3.96), 0, dict(mur=[0, 0, 0, 0, 0, 0, 1, 1, 1])) if T['entra'] <= t < T['dia'] else None)
SB = escola.vulto(SA, SA / 'u_luna.png')
def braco_somb(t): u = suave(t, 77.5, 80.0); return -28 - 142 * u + 3 * S(t * 2.4) + 95 * min(1, max(0, (t - 81.02) / .16))
def sombra_(t, k):          # de lado, encostada na parede: o corpo dela de verdade, todo preto
    if not T['somb'] <= t < T['dia']: return None
    u = suave(t, 77.5, 80.2); r = luna.quadro(ep, t, k); return dict(r, p=list(a_(4.45, 0, .05)), giro=14, cabeca=[6 - 8 * u, 0, 3 * u], direito=[braco_somb(t), 0, 4], esquerdo=[8 - 6 * u, 0, -5], pernas=[-7, 9], tomba=[2 - 5 * u, 0, 0, 0, 0, 0], pecas={n: E(1) for n in ('saia', 'saia2', 'cabelo', 'cabelo2')})
ep.objeto('sombra', SB, sombra_)
def faca_somb(t):
    if not T['somb'] <= t < T['dia']: return None
    d = braco_somb(t); q = math.radians(d); g = math.radians(14); fr = .66 * math.sin(-q); lx, lz = -math.cos(g) * .34, -math.sin(g) * .34; p = a_(4.45, 1.38 - .66 * math.cos(q), .05); return [p[0] + lx - math.sin(g) * fr, p[1], p[2] + lz + math.cos(g) * fr], 14, [d + 58, 0, 0, 0, 0, 0]
pecinhas('somb_f', 'black_concrete', [(0, -.40, 0, .03, .52, .13), (0, -.70, .025, .03, .12, .08), (0, -.02, 0, .05, .24, .08), (0, -.14, 0, .05, .04, .17)], faca_somb, 0)
BA = escola.bilhete(SA, 'bil1', ('lição lá', 'em casa?', 'tem BOLO')); BB = escola.bilhete(SA, 'bil2', ('Mel...', 'quer um', 'pedaço?'))
ep.objeto('bil1', BA, lambda t, k: parado([a + b for a, b in zip(frente(juca, t, .66, 1.16), (0, 0, .28))], 262, dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])) if T['convite'] <= t < T['fora'] else None)
ep.objeto('bil2', BB, lambda t, k: dict(parado(s_(4.78, 1.10, 1.98), 162, dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])), tomba=[-26, 0, 0, 0, 0, 0]) if t >= 98.3 else None)
for q in (('mel', 'cora', 6.4, 8.4, .30, 2.0, .26), ('juca', 'excl', 39.3, 40.6, .34, 1.98, .28)): icone(ep, *q)
BR = dict(pega=lambda t: ([-62, -20, 0], [-20, 0, -6])); quem_filma(ep, SA / 'u_shed.png', BR, [(3.2, 5.2, 'pega')], lambda t: (-78, -78, .2) if t >= T['dia'] else (0, 0, 0), lambda t: not pov(t) or t >= T['ele'])
# ---------------------------------------------------------------- cenário
m = Mundo(13, 2300); mo = escola.Movel(m); escola.corredor_janelas(m, mo, *K0); escola.casa_da_luna(m, mo, *CA); escola.vila_da_luna(m, mo, *CF); escola.sala_de_aula(m, mo, *S0, 3)
longe = lambda x, z: (50 < x < 84 and -74 < z < -12) or (-40 < x < -20 and -94 < z < -72) or (4 < x < 36 and -96 < z < -58) or (-76 < x < -40 and 26 < z < 56)
m.P += m.luzes; m.floresta(longe, 110, 18, 90, 0, -20, ('cherry', 'oak', 'birch', 'cherry')); ep.cenario = m.fim(); print('móveis', mo.n)
for i in range(110): ep.ev(i * .53, *[f'particula cherry_leaves {K0[0] + R.uniform(4, 12):.2f} {-60 + R.uniform(3, 7):.2f} {K0[1] + R.uniform(-2, 24):.2f} 0 0 0' for _ in range(3)])
ep.camadas = dict(cor=f"eq=gamma=1.04:saturation=1.08:contrast=1.03", brilho=.30, pretos=[[37.7, 38.8, .4, .4], [47.5, 47.9, .4, .5], [T['preto'], T['dia'], .03, .5], [103.4, 103.48, .03, .05], [104.55, 104.70, .03, .05], [105.45, 105.60, .03, .05], [T['fecha'], 999, .05, .1]])
# ---------------------------------------------------------------- som
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'band', [200, 900]) * .003
alegre(som, .0, 9.0, .042, .30, 262, .08); som.corda(9.2, 7.0, [nota(q - 12) for q in (0, 3, 7)], .045, 1.4, 700); [som.pizz(9.6 + i * .62, f, .030) for i, f in enumerate((392, 370, 392, 311, 392, 370, 330, 311, 294, 311))]
j('random/door_open', 9.35, .12); alegre(som, 16.4, 22.6, .036, .30, 262, .08); som.corda(23.4, 6.0, [nota(q - 24) for q in (0, 1, 7)], .10, 1.6, 560); som.sino(27.2, (1480, 1568), .03, 4)
som.corda(29.6, 4.6, [nota(q - 24) for q in (0, 1, 6)], .08, 1.4, 540); [som.sino(34.5 + i * .13, (1318, 1760), .06, 5, .5) for i in range(9)]; alegre(som, 38.8, 47.2, .040, .30, 294, .08)
[som.sino(48.4 + i * 1.15, (nota(q + 24),), .026, 3, 1.4) for i, q in enumerate((0, 3, 7, 8, 7, 3, 2, 3, 0, 3, 7, 8, 7, 3, 2, -1, 0, 3, 7, 8, 7, 3, 2))]          # caixinha de música
for a in np.arange(50.9, 80.9, 1.0): som.pizz(a, 1900, .006)          # relógio
j('item/armor/equip_iron1', 70.4, .10); som.corda(71.6, 9.5, [nota(q - 24) for q in (0, 1, 6, 7)], .15, 5.0, 760); [som.tambor(72.6 + i * .94, .13 + i * .018, 44) for i in range(9)]; [j('step/wood' + str(1 + i % 4), 73.6 + i * .95, .06) for i in range(4)]
som.batida(T['preto'], 1.0, 40, 1.6); j('random/wood_click', T['preto'] + .02, .16); [j('random/wood_click', 81.9 + i * (.16 - i * .008), .06 - i * .006) for i in range(7)]; [j('random/eat' + str(1 + i % 3), 83.0 + i * .30, .022) for i in range(4)]
[som.sino(85.1 + i * .16, (1318, 1760), .04, 5, .5) for i in range(4)]; [som.pizz(86.0 + i * .5, f, .036) for i, f in enumerate((330, 311, 294, 277, 262, 247))]; som.corda(90.0, 12.0, [nota(q - 24) for q in (0, 1, 7)], .09, 2.0, 540); [som.pizz(94.6 + i * .62, f, .03) for i, f in enumerate((784, 740, 784, 622, 784, 740, 659, 622, 587, 554))]
for a in (103.4, 104.55, 105.45): j('random/click', a, .09)
som.corda(102.0, 4.3, [nota(q - 24) for q in (0, 1, 6, 7)], .16, 1.8, 860); [som.tambor(102.4 + i * .6, .24, 42) for i in range(6)]; som.batida(T['fecha'], 1.0, 38, 1.8); j('item/book/open_flip1', 98.9, .14)
[j('step/stone' + str(1 + i % 4), 29.6 + i * .26, .05) for i in range(4)]
tons(ep, [[0, T['fora'], .60, 1.20, 1.08, [1.09, 1.02, .95]], [T['fora'], T['entra'], .72, 1.25, 1.08, [1.0, 1.0, 1.15]], [T['entra'], T['faca'], 1.0, 1.20, .92, [.96, .94, 1.0]], [T['faca'], T['somb'], 1.25, 1.24, .90, [.94, .90, 1.0]], [T['somb'], T['dia'], 1.5, 1.28, .95, [1.0, .86, 1.0]], [T['dia'], T['fim'], .74, 1.16, 1.06, [1.06, 1.02, 1.0]], [T['fim'], 999, .92, 1.08, 1.10, [1.06, .97, .99]]])
legendas(ep)
def ltr(a, b, t, k, y, c): return f'Dialogue: 2,{legenda.tempo(a)},{legenda.tempo(b)},luna,{{\\pos(540,{y})\\fs{k}\\1c{legenda.cor(c)}\\fad(180,200)}}{t}'
arq = SA / 'legenda.ass'; arq.write_text(arq.read_text() + '\n'.join((ltr(37.9, 39.0, 'depois da aula...', 92, 960, '#ffffff'), ltr(83.2, 84.9, 'no dia seguinte...', 92, 960, '#ffffff'), ltr(106.7, 108.9, 'PARTE 3', 190, 860, '#ffffff'), ltr(107.0, 108.9, 'não come o bolo', 100, 1060, '#ff5c86'))) + '\n')
ep.grava(SHADER + 'RAIN_PUDDLES=0\nREFLECTION_RES=1.0\nBLOCK_REFLECT_QUALITY=3\nCOLORED_LIGHTING=128\nSSAO_I=120\nLIGHTSHAFT_QUALI_DEFINE=3\nTM_EXPOSURE=1.0\nXLIGHT_R=0.90\nXLIGHT_G=1.00\nXLIGHT_B=1.30\n', eco=.22)
