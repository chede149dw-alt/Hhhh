"""ELA MUDOU DE ESCOLA · parte 3: FOI A MEL? Dois dias depois. A vilã não aparece: só alguém sem rosto mexendo no armário da Mel."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola
from escola import uniforme, recolore, boneca, lugar, senta
Brilho.calma = 1
CORES.update(mel=('#e03bd0', .80), eu=('#df3528', .90), prof=('#a9702c', .84))
DUR = 108.0; ep = Episodio('escola3', sys.argv[1], DUR, 89); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('prof', .7, 'prof', 0, 7.5), ('eu', 9.9, 'eu', 0, 2.5), ('mel', 12.9, 'mel', 0, 3.2), ('mel', 20.2, 'mel', 4.25, 5.95), ('eu', 22.1, 'eu', 3.38, 5.2), ('mel', 24.4, 'mel', 6.90, 8.8), ('mel', 28.2, 'mel', 9.78, 11.0),
         ('eu', 30.5, 'eu', 5.38, 8.3), ('mel', 34.2, 'mel', 11.88, 14.1), ('eu', 36.8, 'eu', 8.88, 10.1), ('mel', 39.7, 'mel', 14.98, 16.5), ('eu', 46.9, 'eu', 10.82, 12.45), ('eu', 52.3, 'eu', 13.4, 16.25), ('mel', 56.4, 'mel', 17.46, 19.05), ('eu', 58.8, 'eu', 16.9, 19.2), ('mel', 62.0, 'mel', 20.0, 21.65),
         ('eu', 84.6, 'eu', 19.72, 22.9), ('mel', 88.0, 'mel', 22.34, 23.5), ('prof', 90.5, 'prof', 8.58, 12.3), ('mel', 95.3, 'mel', 24.25, 28.05)]
for f in FALAS: ep.fala(*f, .13, .14)
H = lambda o: (lambda x, y, z: (o[0] + x, y - 60, o[1] + z)); K0, S0 = (60, -62), (-60, 40); k_, s_ = map(H, (K0, S0))
NOITE = 17200; ep.hora = [(0, 2300), (66.49, 2300), (66.5, NOITE), (76.29, NOITE), (76.3, 2300), (999, 2300)]
T = dict(geral=4.6, dois=9.6, garfo=17.0, bolo=20.6, bil=30.0, cora=33.9, letra=43.0, cara=49.3, perg=51.5, resp=58.3, seg=61.6, mao=63.9, noite=66.5, dentro=71.0, manha=76.4, chao=81.4, acusa=84.2, dire=90.0, chora=94.8, quieto=98.9, leva=101.6, fecha=104.8)
# ---------------------------------------------------------------- câmeras
P = lambda a, b, *r: ep.plano(a, b, *r); M = .28
P(0, T['geral'], [(0, k_(-1.05, 1.56, 2.35)), (4.6, k_(-.35, 1.54, 2.25))], [(0, k_(-2.5, 1.52, 2.45)), (4.6, k_(-2.5, 1.46, 2.2))], [(0, 58), (4.6, 62)], .2)
P(T['geral'], T['dois'], [(4.6, k_(1.65, 1.62, 6.0)), (9.6, k_(1.45, 1.60, 5.6))], [(4.6, k_(-1.0, 1.22, 2.4)), (9.6, k_(-1.0, 1.24, 2.4))], [(4.6, 60), (9.6, 56)], M)
P(T['dois'], T['garfo'], [(9.6, k_(1.75, 1.52, 2.55)), (17, k_(1.55, 1.50, 2.62))], [(9.6, k_(-.75, 1.24, 2.70)), (17, k_(-.75, 1.30, 2.72))], [(9.6, 66), (17, 59)], M)
P(T['garfo'], T['bolo'], [(17, s_(3.65, 1.42, 2.75)), (20.6, s_(3.80, 1.36, 2.6))], [(17, s_(4.86, 1.02, 1.5)), (20.6, s_(4.86, 1.02, 1.55))], [(17, 50), (20.6, 42)], .15)
P(T['bolo'], T['bil'], [(20.6, s_(2.30, 1.52, 1.80)), (30, s_(2.45, 1.50, 1.85))], [(20.6, s_(4.8, 1.12, 1.82)), (30, s_(4.8, 1.16, 1.95))], [(20.6, 78), (30, 72)], M)
P(T['bil'], T['cora'], [(30, s_(4.25, 1.56, 3.0)), (33.9, s_(4.30, 1.54, 2.75))], [(30, s_(4.95, 1.26, .9)), (33.9, s_(4.95, 1.28, .9))], [(30, 56), (33.9, 52)], M)
P(T['cora'], T['letra'], [(33.9, s_(5.0, 1.52, .75)), (43, s_(4.85, 1.50, 1.05))], [(33.9, s_(4.6, 1.34, 2.75)), (40.9, s_(4.6, 1.38, 2.75)), (43, s_(4.3, 1.36, 3.4))], [(33.9, 58), (43, 52)], M)
P(T['letra'], T['cara'], [(43, s_(4.86, 1.80, .98)), (49.3, s_(4.86, 1.68, 1.08))], [(43, s_(4.86, .78, 1.68)), (49.3, s_(4.86, .78, 1.68))], [(43, 56), (49.3, 48)], .15)
P(T['cara'], T['perg'], [(49.3, s_(4.55, 1.40, 2.6)), (51.5, s_(4.58, 1.40, 2.4))], s_(4.95, 1.42, .9), [(49.3, 46), (51.5, 40)], .2)
P(T['perg'], T['resp'], [(51.5, k_(.95, 1.60, .25)), (58.3, k_(.85, 1.58, .55))], [(51.5, k_(-.1, 1.30, 3.4)), (58.3, k_(-.05, 1.34, 3.4))], [(51.5, 60), (58.3, 52)], M)
P(T['resp'], T['seg'], [(58.3, k_(-.75, 1.56, 4.5)), (61.6, k_(-.65, 1.55, 4.2))], [(58.3, k_(.0, 1.32, 1.6)), (61.6, k_(.0, 1.34, 1.6))], [(58.3, 58), (61.6, 54)], M)
P(T['seg'], T['mao'], [(61.6, k_(.5, 1.52, 2.05)), (63.9, k_(.45, 1.52, 2.15))], k_(.06, 1.42, 3.8), [(61.6, 52), (63.9, 47)], M)
P(T['mao'], T['noite'], [(63.9, k_(-.55, 1.12, 5.2)), (66.5, k_(-.50, 1.08, 5.0))], [(63.9, k_(.22, .98, 3.8)), (66.5, k_(.28, .92, 3.8))], [(63.9, 48), (66.5, 38)], .15)
P(T['noite'], T['dentro'], [(66.5, k_(1.2, 1.7, 9.0)), (71, k_(.9, 1.6, 7.6))], [(66.5, k_(-1.5, 1.15, 3.5)), (71, k_(-1.6, 1.15, 3.5))], [(66.5, 52), (71, 46)], .2)
P(T['dentro'], T['manha'], [(71, k_(-2.42, 1.18, 3.5)), (76.4, k_(-2.42, 1.18, 3.5))], k_(0, 1.06, 3.5), [(71, 82), (76.4, 80)], .12)
P(T['manha'], T['chao'], [(76.4, k_(1.7, 1.55, 5.4)), (81.4, k_(1.3, 1.45, 5.0))], [(76.4, k_(-1.9, 1.05, 2.9)), (81.4, k_(-1.8, .95, 2.95))], [(76.4, 58), (81.4, 52)], M)
P(T['chao'], T['acusa'], [(81.4, k_(-.35, 1.25, 3.95)), (84.2, k_(-.5, 1.1, 3.9))], k_(-1.72, .24, 3.42), [(81.4, 50), (84.2, 42)], .15)
P(T['acusa'], T['dire'], [(84.2, k_(1.85, 1.50, 2.75)), (90, k_(1.65, 1.48, 2.80))], [(84.2, k_(-.85, 1.10, 2.95)), (90, k_(-.85, 1.14, 2.98))], [(84.2, 72), (90, 66)], M)
P(T['dire'], T['chora'], [(90, k_(-1.15, 1.62, 1.85)), (94.8, k_(-1.05, 1.60, 2.1))], [(90, k_(-.1, 1.38, 6.0)), (94.8, k_(-.05, 1.42, 6.2))], [(90, 60), (94.8, 52)], M)
P(T['chora'], T['quieto'], [(94.8, k_(-.55, 1.54, 1.95)), (98.9, k_(-.60, 1.53, 2.25))], [(94.8, k_(-.72, 1.40, 3.95)), (98.9, k_(-.72, 1.42, 3.95))], [(94.8, 52), (98.9, 46)], M)
P(T['quieto'], T['leva'], [(98.9, k_(-.35, 1.50, 3.95)), (101.6, k_(-.45, 1.50, 3.6))], k_(-.85, 1.42, 2.0), [(98.9, 48), (101.6, 42)], M)
P(T['leva'], 999, [(101.6, k_(-1.35, 1.66, .55)), (104.9, k_(-1.30, 1.62, .75))], [(101.6, k_(-.15, 1.18, 6.0)), (104.9, k_(-.05, 1.20, 7.5))], [(101.6, 62), (104.9, 56)], M)
# ---------------------------------------------------------------- poses paradas
GESTOS.update(entrega=lambda t: ([-66, -13, 0], [-66, 13, 0]), cruzado=lambda t: ([-52, -46, -4], [-40, 48, 4]), solta=lambda t: ([4, 0, 13], [4, 0, -13]), atras_=lambda t: ([26, 0, -12], [26, 0, 12]), seg_e=lambda t: ([2, 0, 16], [-70, -4, 0]), seg_d=lambda t: ([-70, 4, 0], [2, 0, -16]), nuca=lambda t: ([-158, 0, -14], [2, 0, -18]), cochicha=lambda t: ([-118, -30, 0], [2, 0, -14]), abre_c=lambda t: ([-10, 0, 52], [-10, 0, -52]), escreve=lambda t: ([-52 + 2.5 * S(t * 5), -16 + 3 * S(t * 3), 0], [-46, 14, 0]), mexe=lambda t: ([-58, -12, 0], [-50, 12, 0]), pega_f=lambda t: ([-72, -8, 0], [-30, 6, 0]), esconde=lambda t: ([24, 0, -10], [4, 0, -12]), ergue=lambda t: ([-168, 0, 0], [2, 0, -12]), prato_=lambda t: ([-64, -16, 0], [-64, 16, 0]), mesa_=lambda t: ([-50, -14, 0], [-46, 14, 0]), anda_=lambda t: ([2, 0, 9], [2, 0, -9]))
GESTOS.update(garfo=lambda t: ([-96 + 30 * suave(t, .6, 2.9), 0, 0], [2, 0, -14]), mostra=lambda t: ([-78, 6, 0], [2, 0, -14]), tapa=lambda t: ([-70, 20, 0], [2, 0, -14]), poe=lambda t: ([-62, -10, 0], [-62, 10, 0]), triste=lambda t: ([-34, -34, 0], [-34, 34, 0]))
sk = RAIZ / 'cenas'; NS = sk / 'escola1/skins'; U = lambda s, n, g, pe, **k: uniforme(s, SA / f'u_{n}.png', g, pe, **k)
# ---- Mel
MV = boneca(SA, U(sk / 'moca/skin.png', 'mel', True, '#b9a494'), 'mel'); mel = brilho(ep, 'mel', MV, luz=14)
mel.onde = lugar((0, k_(-.95, 0, 3.15)), (T['dois'], k_(-.70, 0, 3.25)), (T['garfo'], s_(4.6, 0, 2.95)), (T['bolo'], [(20.6, s_(4.6, 0, 2.75)), (41.2, s_(4.6, 0, 2.75)), (42.9, s_(4.0, 0, 4.4))]), (T['perg'], k_(.1, 0, 3.8)), (T['acusa'], [(84.2, k_(-.72, 0, 3.95)), (101.7, k_(-.72, 0, 3.95)), (104.9, k_(-.35, 0, 7.6))]))
mel.giro = [(0, 100), (8.4, 100), (9.59, 118), (9.6, 214), (16.99, 214), (17, 180), (20.59, 180), (20.6, 172), (26.2, 172), (26.8, 130), (27.5, 172), (41.0, 178), (41.9, 372), (51.4, 372), (51.5, 180), (84.19, 180), (84.2, 204), (90.0, 204), (90.8, 340), (94.79, 340), (94.8, 180), (101.6, 180), (102.3, 356), (999, 356)]
mel.olha = [(0, (-4, 0)), (9.59, (-4, 0)), (9.6, (-4, 0)), (16.99, (-4, 0)), (17, (10, 0)), (22, (-4, 0)), (26.2, (14, 0)), (27.8, (0, 0)), (28.2, (-2, 44)), (29.2, (-2, -40)), (29.99, (-2, -30)), (30, (0, 0)), (34, (-8, 0)), (35.6, (-8, 0)), (37.4, (-4, 26)), (40.8, (-4, 22)), (43, (0, 0)), (51.5, (-6, 0)), (55.4, (-6, 0)), (56.2, (-2, 32)), (58.2, (-2, 30)), (61.6, (-6, 0)), (63.9, (-6, 0)), (84.2, (22, 0)), (87.6, (22, 0)), (88.2, (-6, 0)), (94.8, (-7, 0)), (99, (-7, 0)), (999, (8, 0))]
mel.inclina = [(0, 0), (12.9, -5), (15.5, 4), (20.6, 0), (24.4, -5), (28.2, 6), (34.2, -5), (37.4, 7), (39.7, 6), (51.5, 0), (56.4, 6), (62, -5), (88, 0), (95.3, 8), (999, 6)]
mel.gestos = [(-1, 9.55, 'solta'), (9.6, 16.9, 'cruzado'), (17, 20.55, 'tapa'), (20.6, 21.6, 'tapa'), (21.65, 26.1, 'cruzado'), (26.15, 27.3, 'pega_f'), (27.4, 33.9, 'solta'), (33.95, 36.7, 'abre_c'), (36.8, 42.9, 'vergonha'), (51.5, 66.4, 'atras_'), (84.2, 87.9, 'solta'), (88.0, 94.7, 'abre_c'), (94.8, 101.6, 'triste'), (101.7, 999, 'anda_')]
mel.vivo = [(0, T['letra']), (T['perg'], T['noite']), (T['acusa'], 999)]; mel.cor = [(0, .1), (33.9, .2), (34.6, 1), (43, 1), (51.5, .1), (62, .3), (84.2, .1), (999, .1)]; mel.feliz = []; mel.sem_piscar = []
# ---- Shed
VS = boneca(SA, U(sk / 'voce/skin.png', 'shed', False, '#f8d2b8', cabelo='shed'), 'shed3', '#f4cbb0', '#4a4258', semente=44); shed = brilho(ep, 'shed', VS, luz=14); shed.voz = 'eu'
shed.onde = lugar((0, k_(-.95, 0, 1.95)), (T['dois'], k_(-.78, 0, 2.10)), (T['garfo'], s_(5.2, 0, .95)), (T['bil'], s_(4.95, 0, .9)), (T['perg'], k_(.1, 0, 1.6)), (T['manha'], [(76.4, k_(-.55, 0, -.6)), (78.4, k_(-.80, 0, 1.7))]), (T['acusa'], k_(-.85, 0, 2.0)))
shed.giro = [(0, 82), (9.59, 82), (9.6, 326), (16.99, 326), (17, 0), (20.59, 0), (20.6, 8), (29.99, 8), (30, 14), (51.49, 14), (51.5, 0), (76.39, 0), (76.4, 0), (79.0, 0), (79.8, 38), (84.19, 38), (84.2, 335), (98.89, 335), (98.9, 344), (999, 350)]
shed.olha = [(0, (-4, 0)), (9.6, (-2, 0)), (17, (18, 0)), (20.6, (4, 0)), (22, (16, 0)), (24, (-2, 0)), (30, (-4, 0)), (49.3, (16, 0)), (50.4, (2, 0)), (51.5, (-2, 0)), (76.4, (0, 0)), (79.4, (0, 0)), (80.0, (18, 0)), (84.1, (18, 0)), (84.2, (-2, 0)), (98.9, (-6, 0)), (100.2, (6, 8)), (999, (6, 8))]
shed.inclina = [(0, 0), (9.9, 7), (13, -3), (22.1, 8), (30.5, -6), (36.8, 6), (49.4, 7), (52.3, 0), (58.8, -5), (84.6, 0), (99, 0), (100.4, 7), (999, 7)]
shed.gestos = [(-1, 9.8, 'solta'), (9.9, 16.9, 'nuca'), (17, 20.35, 'garfo'), (20.4, 24, 'larga'), (24.1, 29.9, 'solta'), (30, 34.5, 'mostra'), (49, 76, 'solta'), (76.4, 78.5, 'anda_'), (78.6, 999, 'solta')]
shed.vivo = [(T['geral'], T['cora']), (T['cara'], T['seg']), (T['mao'], T['noite']), (T['manha'], T['chora']), (T['quieto'], 999)]; shed.cor = [(0, .3), (999, .3)]; shed.sem_piscar = [(98.9, 100.6)]
# ---- Diretora
PV = boneca(SA, U(recolore(sk / 'moca/skin.png', SA / 'p0.png', '#8b817a', '#4c4540', None, None, '#e3bfa6'), 'prof', True, '#e3bfa6', casaco='#a98a63', baixo='#5a4636', gravata='#f4f4f8', prof=True), 'prof', '#e3bfa6', '#3a332f', escola.prof_extras, 53); PV['tamanho'] = 1.06; prof = brilho(ep, 'prof', PV, luz=14)
prof.onde = lugar((0, k_(0, 0, 6.4)), (T['leva'], [(101.6, k_(.25, 0, 5.6)), (104.9, k_(.35, 0, 8.6))])); prof.giro = [(0, 180), (101.59, 180), (101.6, 180), (102.4, 358), (999, 358)]; prof.gestos = [(80, 92.1, 'cruzado'), (92.2, 95, 'pede'), (101.6, 999, 'anda_')]; prof.vivo = [(T['dire'], T['chora']), (T['leva'], 999)]; prof.olha = [(0, (-2, 0)), (999, (-2, 0))]; prof.inclina = [(0, 0), (999, 0)]
# ---- alguém sem rosto: todo de preto, de capuz e luva; nada nele diz quem é
QV = escola.vulto(SA, sk / 'poderes/juca-skin.png', 'alguem'); QV['luz'] = 3
def alguem(t, k):
    if not T['noite'] <= t < T['manha']: return None
    a = suave(t, 67.6, 69.2); b = suave(t, 71.6, 73.4) - suave(t, 74.0, 75.2)
    if t < T['dentro']: return dict(p=list(k_(-1.72, 0, 3.55)), giro=90, cabeca=[8, -26 * suave(t, 69.4, 70.3), 0], direito=[-30 - 46 * a, 0, 6], esquerdo=[-22, 0, -6], pernas=[0, 0], pecas={}, brilho=0, respira=ar(t / 3))
    return dict(p=list(k_(-1.02 - .16 * b, 0, 3.5)), giro=90, cabeca=[10, 0, 0], direito=[-30 - 44 * b, -8, 4], esquerdo=[-30 - 44 * b, 8, -4], pernas=[0, 0], pecas={}, brilho=0, respira=ar(t / 3))
ep.objeto('alguem', QV, alguem)
# ---------------------------------------------------------------- turma
TURMA = [('azul', True, '#f6ead8', 'azul'), ('kai', False, '#fdf1ea', None), ('noah', False, '#8f7268', None), ('leo', False, '#fde3da', None), ('tigre', False, '#f3e6e8', None), ('flora', True, '#fbe3d8', 'claro'), ('morgana', True, '#f3ecf2', 'escuro'), ('diaba', True, '#f4f2f2', 'branco'), ('gata', True, '#fbf7f8', 'branco'), ('coelha', True, '#fdf3ee', 'palido')]
LONGE = dict(kai=(1.1, 20, 200, 0), leo=(.2, 20.6, 60, 0), flora=(-1.9, 26, 90, 0), gata=(-.9, 26.4, 270, 0), tigre=(1.2, 31, 0, 1), morgana=(-1.2, 34, 180, 1)); LUG = dict(kai=(-1.6, 1.0), leo=(1.6, -4.2), noah=(4.8, -4.2), tigre=(-4.8, -1.6), flora=(-1.6, -4.2), coelha=(-1.6, -1.6))
for i, (n, g, pe, cb) in enumerate(TURMA):
    if n not in LONGE and n not in LUG: continue
    u_ = U(NS / f'{n}.png', n, g, pe, cabelo=cb, completa=n in ('flora', 'coelha', 'diaba')); v = bonecos.gente(SA, u_, n); escola.em_hd(SA, n, u_); v['luz'] = 14; fz = i * 1.9
    def f(t, k, n=n, fz=fz):
        base = dict(brilho=0, pecas={}, respira=ar(t / 3.4 + fz))
        if T['garfo'] <= t < T['perg']:
            if n not in LUG: return None
            x, z = LUG[n]; olha = suave(t, 20.4, 21.2) - suave(t, 24, 25); return dict(base, p=list(s_(x, -.30, z)), giro=0, cabeca=[12 - 12 * olha, 7 * S(t * .4 + fz) + (-34 if x < 4 else 0) * olha, 0], direito=[-50 + 4 * S(t * 1.8 + fz), -14, 0], esquerdo=[-46, 14, 0], pernas=[-84, -84])
        if n in LONGE and not T['noite'] <= t < T['manha']: x, z, gi, an = LONGE[n]; z += an * (3.5 * S(t * .12 + fz)); p = an * 20 * S(t * 4 + fz); return dict(base, p=list(k_(x, 0, z)), giro=gi + 6 * S(t * .5 + fz), cabeca=[3 * S(t * .9 + fz), 8 * S(t * .4 + fz), 2 * S(t * .7)], direito=[-6 - p * .7, 0, 8], esquerdo=[-6 + p * .7, 0, -8], pernas=[p, -p])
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
FIG = dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1]); corredor = lambda t: t < T['garfo'] or t >= T['perg']
def colado(nome, v, f): ep.objeto(nome, v, lambda t, k: (lambda q: None if q is None else dict(parado(q[0], q[1], FIG), **(dict(tomba=q[2]) if len(q) > 2 and q[2] else {})))(f(t)))
CJ, CN = escola.cartaz(SA, 'cart_j', sk / 'poderes/juca-skin.png', 'Juca'), escola.cartaz(SA, 'cart_n', NS / 'nina.png', 'Nina', True)
for i, (z, y, g) in enumerate(((2.5, 1.50, 270), (1.5, 1.42, 268.5), (4.6, 1.46, 271), (-.5, 1.50, 270), (.5, 1.44, 269))): colado(f'cj{i}', CJ, lambda t, z=z, y=y, g=g: (k_(-2.455, y, z), g) if corredor(t) else None)
for i, (z, y) in enumerate(((2.02, 1.18), (-.05, 1.16))): colado(f'cn{i}', CN, lambda t, z=z, y=y: (k_(-2.47, y, z), 271, [0, 0, 7, 0, 0, 0]) if corredor(t) else None)
# a mão de cada um: o objeto fica no lugar da mão, já na conta da pose
def na_mao(a, t, lado='direito', d=.66):
    r = a.quadro(ep, t, round(t * QPS)); g = math.radians(r['giro']); q = math.radians(r[lado][0]); s = -1 if lado == 'direito' else 1; fr = d * math.sin(-q); return [r['p'][0] + s * math.cos(g) * .34 - math.sin(g) * fr, r['p'][1] + 1.38 - d * math.cos(q), r['p'][2] + s * math.sin(g) * .34 + math.cos(g) * fr], r['giro']
def garfo(t):
    if not T['garfo'] <= t < T['bolo'] + .6: return None
    u = max(0, t - 20.42); p, g = na_mao(shed, min(t, 20.42)); return [p[0] + 1.6 * u, p[1] + 2.4 * u - 4 * u * u, p[2] - .9 * u], g, [28 + 900 * u, 0, 500 * u, 0, 0, 0]
pecinhas('garfo_a', 'iron_block', [(0, -.04, 0, .03, .30, .03), (0, -.22, 0, .11, .05, .03), (-.045, -.28, 0, .02, .10, .025), (0, -.28, 0, .02, .10, .025), (.045, -.28, 0, .02, .10, .025)], garfo)
def fatia(t):
    if not T['garfo'] <= t < 27.25: return None
    u = max(0, min(1, (t - 26.55) / .62)); a, b = s_(4.86, .75, 1.72), s_(3.62, .42, 2.72); return [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u + 2.2 * u * (1 - u), a[2] + (b[2] - a[2]) * u], 200 + 160 * u, [150 * u, 0, 0, 0, 0, 0]
pecinhas('fta', 'white_concrete', [(0, 0, 0, .40, .018, .40)], fatia); pecinhas('ftb', 'pink_concrete', [(0, .055, .045, .17, .085, .18), (0, .165, .045, .17, .085, .18), (.05, .03, -.12, .05, .035, .05), (-.04, .03, -.15, .03, .03, .03)], fatia); pecinhas('ftc', 'white_wool', [(0, .11, .045, .175, .03, .185), (0, .222, .045, .18, .035, .19)], fatia); pecinhas('ftd', 'red_concrete', [(0, .265, .095, .055, .055, .055)], fatia)
colado('bilh', escola.escrito(SA, 'bilh', ('lição lá', 'em casa?', 'tem BOLO'), 7.0, 8.2, '#ffd3e2', cora=True, pauta='#f3a9c4'), lambda t: ((lambda q: ([q[0][0] + .02, q[0][1] + .16, q[0][2] + .10], 14))(na_mao(shed, t)) if T['bil'] <= t < T['cora'] else (s_(5.12, .795, 1.68), 180, [-88, 0, 0, 0, 0, 0]) if T['letra'] <= t < T['cara'] else None))
colado('pagina', escola.escrito(SA, 'pagina', ('lição da', 'Mel: não', 'copia!'), 7.0, 8.2, cora=True), lambda t: (s_(4.60, .80, 1.68), 180, [-88, 0, 0, 0, 0, 0]) if T['letra'] <= t < T['cara'] else None)
pecinhas('capa_c', 'light_blue_concrete', [(0, 0, 0, .50, .02, .58)], lambda t: (s_(4.60, .775, 1.68), 0, None) if T['letra'] <= t < T['cara'] else None)
pecinhas('dedos', 'pink_concrete', [(.0, -.02, .05, .13, .06, .05), (.05, .03, .06, .05, .05, .04), (-.05, -.06, .03, .05, .05, .05), (.02, -.09, -.03, .07, .04, .07)], lambda t: (lambda q: (q[0], q[1] + 180, None))(na_mao(mel, t, 'direito', .64)) if T['perg'] <= t < T['noite'] else None)
# armário da Mel: porta, fundo escuro e a mochila
def abre(t): return 0 if t < 67.6 else 100 * suave(t, 67.6, 69.0) if t < T['dentro'] else 0 if t < 78.6 else 104 * suave(t, 78.6, 79.3) - 6 * math.exp(-max(0, t - 79.3) * 3) * S(max(0, t - 79.3) * 14)
def porta(t, meio=.47, fora=0.):
    if not corredor(t) or T['dentro'] <= t < T['manha']: return None
    q = math.radians(abre(t)); return k_(-2.45 + meio * math.sin(q) + fora * math.cos(q), 1.0, 3.03 + meio * math.cos(q) - fora * math.sin(q)), 270 - abre(t)
pecinhas('porta_a', 'cyan_concrete', [(0, .0, 0, .92, 1.92, .045)], lambda t: (lambda q: q and (*q, None))(porta(t))); pecinhas('porta_b', 'gray_concrete', [(0, .62, .0, .5, .04, .06), (0, .72, .0, .5, .04, .06), (0, .82, .0, .5, .04, .06)], lambda t: (lambda q: q and (*q, None))(porta(t))); pecinhas('porta_c', 'black_concrete', [(0, 0, 0, .86, 1.84, .02)], lambda t: (k_(-2.482, 1.0, 3.5), 270, None) if corredor(t) else None)
def nome_mel():
    from PIL import ImageDraw
    im = Image.new('RGBA', (600, 260), '#fff3f8'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 599, 259], outline='#e03bd0', width=16); d.text((300, 132), 'MEL', font=escola.fonte_(190), anchor='mm', fill='#b0208f'); return escola.papel(SA, 'placa', im, 7.2, 3.1)
colado('placa', nome_mel(), lambda t: (lambda q: q and ([q[0][0], q[0][1] + .42, q[0][2]], q[1]))(porta(t, .47, .045)))
def mochila(t):
    if T['noite'] <= t < T['dentro']: g = suave(t, 66.5, 67); return (k_(-1.95, .62, 3.92), 90, None)
    if T['dentro'] <= t < T['manha']: u = suave(t, 71.8, 73.5); return (k_(-1.45 - .48 * u, .72 + .16 * u - .08 * suave(t, 73.5, 73.9), 3.5), 90, None)
    if t >= T['manha']:
        if t < 78.9: return (k_(-2.40, .95, 3.5), 270, None) if t >= 78.6 else None
        u = min(1, (t - 78.9) / .52); q = max(0, t - 79.42); return (k_(-2.40 + .68 * u, .95 - .74 * u * u + .10 * math.exp(-q * 6) * abs(S(q * 12)), 3.5 - .06 * u), 270 + 24 * u, [-82 * u, 0, 0, 0, 0, 0])
pecinhas('moc_a', 'lime_concrete', [(0, 0, 0, .40, .50, .22), (0, .27, -.01, .36, .08, .20)], mochila); pecinhas('moc_b', 'green_concrete', [(0, -.09, .13, .32, .24, .07), (0, .15, .115, .41, .13, .03), (-.12, .02, -.13, .06, .44, .03), (.12, .02, -.13, .06, .44, .03)], mochila); pecinhas('moc_c', 'yellow_concrete', [(0, .10, .135, .06, .06, .02)], mochila)
def nome_juca():
    from PIL import ImageDraw
    im = Image.new('RGBA', (560, 260), '#fffef6'); d = ImageDraw.Draw(im); d.text((280, 132), 'JUCA', font=escola.fonte_(180), anchor='mm', fill='#1c6b35'); return escola.papel(SA, 'etiq', im, 4.4, 2.0)
colado('etiq', nome_juca(), lambda t: (k_(-1.76, .395, 3.46), 294, [-82, 0, 0, 0, 0, 0]) if t >= 79.6 else None)
pecinhas('armario', 'cyan_concrete', [(0, .0, -.44, .60, 2.2, .06), (0, .0, .44, .60, 2.2, .06), (0, -.62, 0, .60, .05, .88)], lambda t: (k_(-2.05, 1.18, 3.5), 0, None) if T['dentro'] <= t < T['manha'] else None)
def tampa(t):
    if T['dentro'] <= t < T['manha']: a = 112 * (1 - suave(t, 75.0, 75.75)); q = math.radians(a); return k_(-1.74 + .47 * math.sin(q), 1.18, 3.03 + .47 * math.cos(q)), 270 - a, None
pecinhas('tampa', 'cyan_concrete', [(0, 0, 0, .96, 2.3, .05)], tampa)
for q in (('eu', 'gota', 10.2, 11.6, .30, 2.0, .20), ('mel', 'raiva', 20.7, 22.0, .30, 2.02, .24), ('mel', 'cora', 37.6, 39.6, .32, 2.0, .26)): icone(ep, 'shed' if q[0] == 'eu' else q[0], *q[1:])
# ---------------------------------------------------------------- cenário
m = Mundo(13, 2300); mo = escola.Movel(m); escola.corredor_janelas(m, mo, *K0); escola.sala_de_aula(m, mo, *S0, 4)
mo.cubo(S0[0] + 3.62, 0, S0[1] + 2.72, .42, .52, .42, 'gray_concrete'); mo.cubo(S0[0] + 3.62, .521, S0[1] + 2.72, .36, .01, .36, 'black_concrete')
longe = lambda x, z: (50 < x < 84 and -74 < z < -12) or (-76 < x < -40 and 26 < z < 56)
m.P += m.luzes; m.floresta(longe, 110, 18, 90, 0, -20, ('cherry', 'oak', 'birch', 'cherry')); ep.cenario = m.fim(); print('móveis', mo.n)
for i in range(180): ep.ev(i * .58, *[f'particula cherry_leaves {K0[0] + R.uniform(4, 12):.2f} {-60 + R.uniform(3, 7):.2f} {K0[1] + R.uniform(-2, 24):.2f} 0 0 0' for _ in range(3)])
ep.camadas = dict(cor=f"eq=gamma=1.04:saturation=1.08:contrast=1.03", brilho=.30, pretos=[[16.75, 17.0, .2, .2], [51.3, 51.5, .2, .25], [66.2, 66.5, .25, .4], [75.72, 76.4, .04, .35], [103.0, 103.08, .03, .05], [T['fecha'], 999, .05, .1]])
# ---------------------------------------------------------------- som
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'band', [200, 900]) * .003
som.sino(.15, (1046, 1318), .05, 5, .5); som.sino(.40, (784, 1046), .05, 5, .5); som.corda(.2, 9.2, [nota(q - 24) for q in (0, 3, 7)], .08, 1.4, 560); [som.pizz(9.8 + i * .62, f, .028) for i, f in enumerate((392, 370, 330, 311, 294, 311, 330, 311, 294, 277, 262))]
alegre(som, 17.0, 20.3, .036, .30, 262, .06); som.batida(20.35, .5, 60, .7); j('random/bowhit1' if False else 'item/armor/equip_iron1', 20.42, .14); [som.pizz(22.0 + i * .5, f, .032) for i, f in enumerate((330, 311, 294, 277, 262, 247, 262, 277, 294, 311, 330, 311, 294, 277, 262))]; j('random/wood_click', 27.2, .14)
alegre(som, 30.2, 36.6, .038, .30, 294, .07); som.sino(37.6, (1318, 1760), .04, 4, .8); alegre(som, 39.6, 42.8, .030, .30, 262, .05)
som.corda(43.0, 8.3, [nota(q - 24) for q in (0, 1, 7)], .10, 2.0, 560); [som.sino(44.0 + i * 1.1, (nota(q + 24),), .024, 3, 1.4) for i, q in enumerate((0, 3, 2, -1, 0, 3))]; som.batida(48.0, .5, 44, 1.2)
som.corda(51.6, 14.6, [nota(q - 24) for q in (0, 3, 6)], .08, 2.4, 520); [som.pizz(a, 1900, .006) for a in np.arange(52, 66, 1.0)]; som.batida(64.6, .7, 42, 1.4)
som.corda(66.6, 9.0, [nota(q - 24) for q in (0, 1, 6, 7)], .15, 3.5, 700); [som.tambor(67.4 + i * .95, .14 + i * .016, 44) for i in range(9)]; [som.pizz(a, 1900, .008) for a in np.arange(66.6, 75.6, 1.0)]; j('random/wood_click', 67.7, .10); j('step/cloth1', 72.9, .16); j('random/wood_click', 75.72, .30); som.batida(75.74, .8, 44, 1.2)
[j('step/stone' + str(1 + i % 4), 76.6 + i * .42, .05) for i in range(5)]; j('random/wood_click', 78.6, .16); j('step/cloth2', 79.42, .30); som.batida(79.42, .8, 46, 1.2); som.corda(79.6, 14.8, [nota(q - 24) for q in (0, 1, 7)], .11, 2.0, 560); som.batida(90.4, .6, 42, 1.4)
som.corda(94.8, 9.8, [nota(q - 12) for q in (0, 3, 7)], .07, 2.4, 620); [som.sino(95.0 + i * 1.2, (nota(q + 12),), .03, 3, 1.6) for i, q in enumerate((7, 3, 2, 0, -1, 0, 3, 2))]; [j('step/stone' + str(1 + i % 4), 101.9 + i * .45, .05) for i in range(7)]
som.batida(T['fecha'], 1.0, 38, 1.8)
for i in range(6): som.por(np.sin(2 * np.pi * np.cumsum(np.full(int(48000 * .42), (720, 540)[i % 2]) / 48000)) * .035, 105.1 + i * .42, 1, .5) if hasattr(som, 'por') else None
tons(ep, [[0, T['perg'], .60, 1.20, 1.08, [1.09, 1.02, .95]], [T['perg'], T['noite'], .74, 1.22, 1.04, [1.08, 1.0, .94]], [T['noite'], T['manha'], 1.7, 1.30, .80, [.72, .86, 1.20]], [T['manha'], T['dire'], .66, 1.20, 1.05, [1.06, 1.02, .97]], [T['dire'], 999, .82, 1.22, .98, [1.02, 1.0, 1.02]]])
legendas(ep)
def ltr(a, b, t, k, y, c): return f'Dialogue: 2,{legenda.tempo(a)},{legenda.tempo(b)},luna,{{\\pos(540,{y})\\fs{k}\\1c{legenda.cor(c)}\\fad(180,200)}}{t}'
arq = SA / 'legenda.ass'; arq.write_text(arq.read_text() + '\n'.join((ltr(.05, 3.2, '2 dias depois...', 104, 1640, '#ffffff'), ltr(66.9, 69.0, 'naquela noite...', 92, 1500, '#ffffff'), ltr(105.1, 107.9, 'PARTE 4', 190, 860, '#ffffff'), ltr(105.5, 107.9, 'a polícia chegou', 100, 1060, '#ff5c86'))) + '\n')
ep.grava(SHADER + 'RAIN_PUDDLES=0\nREFLECTION_RES=1.0\nBLOCK_REFLECT_QUALITY=3\nCOLORED_LIGHTING=128\nSSAO_I=120\nLIGHTSHAFT_QUALI_DEFINE=3\nTM_EXPOSURE=1.0\nXLIGHT_R=0.90\nXLIGHT_G=1.00\nXLIGHT_B=1.30\n', eco=.22)
