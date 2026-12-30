"""ELA MUDOU DE ESCOLA · parte 1: ELA SÓ ME DEU OI. Movimento brilhante, ora pelos olhos do Shed, ora em terceira pessoa."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola
from escola import uniforme, recolore, boneca
CORES.update(mel=('#e03bd0', .80), eu=('#df3528', .70), juca=('#1fa35a', .80), luna=('#8a0f3c', .80), nina=('#1f9a78', .80), prof=('#a9702c', .80))
DUR = 72.8; ep = Episodio('escola1', sys.argv[1], DUR, 77); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('mel', .30, 'mel', 0, 3.1), ('eu', 3.55, 'eu', 0, 2.52), ('juca', 6.25, 'juca', 0, 3.45), ('mel', 9.75, 'mel', 4.4, 7.98), ('mel', 14.35, 'mel', 8.8, 10.0), ('mel', 16.25, 'mel', 10.9, 13.32), ('mel', 20.05, 'mel', 14.2, 16.95), ('mel', 24.75, 'mel', 17.7, 19.78),
         ('prof', 27.35, 'prof', 0, 3.1), ('nina', 31.4, 'nina', 0, 3.3), ('eu', 34.95, 'eu', 3.2, 4.06), ('luna', 38.95, 'luna', .2, 1.66), ('eu', 40.75, 'eu', 5.3, 7.2), ('luna', 43.0, 'luna', 2.85, 3.85), ('eu', 44.3, 'eu', 7.68, 8.98), ('luna', 46.0, 'luna', 4.85, 6.46), ('luna', 49.0, 'luna', 7.05, 8.26),
         ('eu', 52.75, 'eu', 9.42, 11.45), ('luna', 55.0, 'luna', 8.72, 10.02), ('juca', 56.95, 'juca', 4.72, 7.9), ('luna', 60.55, 'luna', 10.6, 14.35), ('mel', 64.75, 'mel', 20.5, 23.0)]
for f in FALAS: ep.fala(*f, .13, .14)
ep.hora = [(0, 2600), (99, 2600)]
H = lambda x, y, z: (x, y - 60, z)
BI, RE, CO, S1, S2 = (60, 0), (60, 40), (-60, -10), (-60, 40), (-60, 72)
G = lambda o: (lambda x, y, z: (o[0] + x, y - 60, o[1] + z)); b_, r_, c_, s1, s2 = map(G, (BI, RE, CO, S1, S2))
T = dict(tres=3.45, juca=6.15, dois=9.65, cora=13.35, bib=16.0, ref=19.85, cor=24.2, porta=25.75, sala=27.05, turma=29.0, nina=31.1, vale=34.8, quebra=36.05, vira=37.25, perfil=40.62, luna=42.75, dia2=52.0, vazia=53.0, pula=54.78, juca2=56.65, lapis=60.3, mel=64.45, fim=67.45, preto=70.3)
GAP, REC = 50.5, 27.5                           # aqui entra o recreio, com 27,5 s
zt = lambda t: t + REC if t >= GAP - 1e-6 else t
# ---------------------------------------------------------------- câmeras (POV = olhos do Shed)
P = ep.plano; ASS = 1.34
P(0, T['tres'], H(.5, 1.62, 0), H(.5, 1.36, 2.15), [(0, 74), (3.2, 66)], .7)
P(T['tres'], T['juca'], [(3.45, H(-2.2, 1.62, -1.9)), (6.2, H(-1.9, 1.60, -2.0))], H(.35, 1.22, 1.1), [(3.45, 62), (6.2, 58)], .5)
P(T['juca'], T['dois'], [(6.15, H(3.3, 1.55, -1.9)), (9.7, H(3.0, 1.55, -1.8))], [(6.15, H(-.5, 1.1, 2.3)), (7.0, H(.1, 1.2, 1.3)), (9.7, H(.1, 1.22, 1.2))], [(6.15, 70), (9.7, 62)], .6)
P(T['dois'], T['cora'], H(.5, 1.62, 0), [(9.65, H(-.18, 1.32, 2.0)), (11.6, H(-.18, 1.32, 2.0)), (12.2, H(.35, 1.36, 2.1)), (13.35, H(.35, 1.36, 2.1))], [(9.65, 84), (11.6, 82), (13.3, 68)], .7)
P(T['cora'], T['bib'], [(13.35, H(.36, 1.60, .10)), (16, H(.38, 1.58, .35))], H(.52, 1.46, 2.15), [(13.35, 56), (14.3, 48), (14.45, 60), (16, 58)], .6)
P(T['bib'], T['ref'], [(16, b_(.5, 1.62, -2.6)), (18.3, b_(.5, 1.62, .4)), (19.9, b_(.4, 1.62, .7))], [(16, b_(.6, 1.36, 2)), (18.2, b_(.6, 1.36, 4)), (18.7, b_(-3.2, 1.40, 6.6)), (19.9, b_(-3.2, 1.42, 6.6))], [(16, 76), (18.2, 74), (18.7, 50), (19.8, 34)], .9)
P(T['ref'], T['cor'], [(19.85, r_(.5, 1.62, -1.6)), (21.5, r_(.5, 1.62, -.2)), (24.2, r_(.5, 1.62, -.1))], [(19.85, r_(.8, 1.36, 2.6)), (22.6, r_(.8, 1.36, 3)), (23.05, r_(-5.2, 1.2, 4.6)), (24.2, r_(-5.2, 1.22, 4.6))], [(19.85, 78), (22.6, 74), (23.1, 48), (24.2, 34)], .8)
P(T['cor'], T['porta'], [(24.2, c_(.9, .55, 7.6)), (25.8, c_(.8, .60, 8.2))], [(24.2, c_(-.1, 1.12, 1.5)), (25.8, c_(-.1, 1.15, 3.0))], [(24.2, 62), (25.8, 60)], .3)
P(T['porta'], T['sala'], [(25.75, c_(.4, 1.62, 3.6)), (27.05, c_(.3, 1.62, 3.8))], [(25.75, c_(-.75, 1.38, 6.2)), (27.05, c_(-1.0, 1.40, 6.4))], 72, .7)
P(T['sala'], T['turma'], [(27.05, s1(-3.1, 2.55, -6.0)), (29, s1(-2.6, 2.35, -5.2))], s1(.4, 1.35, 4.5), [(27.05, 66), (29, 60)], .3)
P(T['turma'], T['nina'], [(29, s1(2.5, 2.05, 5.9)), (31.1, s1(2.9, 1.80, 3.0))], [(29, s1(.6, .95, -1.6)), (31.1, s1(1.58, 1.15, -4.1))], [(29, 74), (30.2, 58), (31.1, 40)], .3)
P(T['nina'], T['vale'], s1(1.6, ASS, -1.62), [(31.1, s1(.6, 1.35, .15)), (31.5, s1(1.45, 1.34, .15)), (33.4, s1(1.45, 1.34, .15)), (34.8, s1(1.5, 1.22, .15))], [(31.1, 80), (34.8, 72)], .7)
P(T['vale'], T['quebra'], [(34.8, s1(-.7, 1.62, -.2)), (36.1, s1(-.6, 1.60, -.25))], s1(1.75, 1.10, -2.2), 64, .3)
P(T['quebra'], T['vira'], [(36.05, s1(2.15, 1.45, -2.35)), (37.3, s1(2.05, 1.40, -2.5))], s1(1.58, 1.02, -3.7), [(36.05, 58), (37.3, 50)], .3)
P(T['vira'], T['perfil'], s1(1.6, ASS, -1.62), [(37.25, s1(1.6, 1.3, 1.5)), (37.6, s1(1.2, 1.3, 1.4)), (38.15, s1(-1.5, 1.32, -1.9)), (38.72, s1(1.5, 1.34, -4.1)), (40.6, s1(1.58, 1.33, -4.1))], [(37.25, 72), (38.7, 62), (40.6, 52)], .8)
P(T['perfil'], T['luna'], [(40.62, s1(.30, 1.72, .15)), (42.8, s1(.45, 1.68, .0))], s1(1.72, 1.12, -2.9), 60, .3)
P(T['luna'], GAP - .001, s1(1.6, ASS, -1.62), [(42.75, s1(1.58, 1.33, -4.1)), (52, s1(1.58, 1.35, -4.0))], [(42.75, 52), (44.2, 48), (45.9, 50), (47.6, 36), (49, 40), (50.3, 30), (52, 28)], .7)
P(GAP, T['dia2'], s2(-.35, .42, -.35), s2(-1.45, .28, -1.75), 58, .3)
P(T['dia2'], T['vazia'], [(52, s2(-.35, .42, -.35)), (53.05, s2(-.25, .55, -.25))], s2(-1.45, .28, -1.75), 58, .3)
P(T['vazia'], T['juca2'], s2(1.6, ASS, -1.62), [(53, s2(-1.6, .85, -1.3)), (54.5, s2(-1.6, .75, -1.4)), (T['pula'], s2(-1.6, .75, -1.4)), (T['pula'] + .24, s2(3.4, 1.44, -.6)), (56.65, s2(3.3, 1.45, -.6))], [(53, 66), (54.7, 60), (55.0, 74), (56.6, 60)], .8)
P(T['juca2'], T['lapis'], [(56.65, s2(1.45, 1.62, 2.3)), (60.3, s2(1.5, 1.58, 1.9))], s2(1.5, 1.15, -1.8), [(56.65, 66), (60.3, 60)], .3)
P(T['lapis'], T['mel'], s2(1.6, ASS, -1.62), [(60.3, s2(1.6, 1.28, .15)), (62.6, s2(1.6, 1.10, .1)), (63.2, s2(1.6, 1.38, .15)), (64.45, s2(1.6, 1.40, .15))], [(60.3, 78), (64.4, 60)], .7)
P(T['mel'], T['fim'], s2(1.6, ASS + .06, -1.62), [(64.45, s2(-2.6, 1.3, 2.6)), (64.65, s2(-6.2, 1.38, 4.5)), (67.5, s2(-6.2, 1.38, 4.5))], [(64.45, 74), (64.75, 46), (67.4, 36)], .8)
P(T['fim'], 99, [(67.45, s2(.95, 1.50, -1.55)), (70.3, s2(1.15, 1.50, -1.25))], s2(1.56, 1.52, .15), [(67.45, 56), (70.3, 42)], .4)
POVS = ((0, T['tres']), (T['dois'], T['cor']), (T['porta'], T['sala']), (T['nina'], T['vale']), (T['vira'], T['perfil']), (T['luna'], T['dia2']), (T['vazia'], T['juca2']), (T['lapis'], T['fim'])); pov = lambda t: any(a <= t < b for a, b in POVS)
for q in ((36.35, .5, 7), (T['pula'] + .1, .8, 7), (69.0, .5, 2)): ep.tremor(*q)
# ---------------------------------------------------------------- elenco
sk = RAIZ / 'cenas'; EL = sk / 'elementos/skins'; NS = sk / 'escola1/skins'; U = lambda s, n, g, pe, **k: uniforme(s, SA / f'u_{n}.png', g, pe, **k)
def lugar(*l):
    """[(instante, lugar)]: pula de um para o outro sem deslizar; lugar pode ser lista de chaves (t, p)"""
    o = []
    for i, (t, p) in enumerate(l):
        ks = p if isinstance(p, list) else [(t, p)]; o += ks; f = l[i + 1][0] if i + 1 < len(l) else 999; o.append((f - .001, ks[-1][1]))
    return o
def senta(de=0, ate=999):
    def f(t, k, r):
        if de <= t < ate: r['pernas'] = [-84, -84]; r['p'][1] -= .30
    return f
def junta(*fs): return lambda t, k, r: [f(t, k, r) for f in fs] and None
MV = boneca(SA, U(sk / 'moca/skin.png', 'mel', True, '#b9a494'), 'mel'); mel = brilho(ep, 'mel', MV, luz=14)
mel.onde = lugar((0, H(.5, 0, 2.15)), (T['bib'], [(16, b_(.6, 0, .2)), (18.2, b_(.6, 0, 3.4))]), (T['ref'], r_(1.25, 0, 2.5)), (T['cor'], [(24.2, c_(-.55, 0, 1.0)), (25.7, c_(-.55, 0, 3.6))]), (T['porta'], c_(-.75, 0, 6.2)), (T['sala'], s1(-6.6, 0, 4.5)), (T['dia2'], s2(-6.3, 0, 4.5)))
mel.onde = [(t, (p[0], p[1] + 60, p[2])) for t, p in mel.onde]
mel.giro = [(0, 180), (13.5, 180), (13.9, 192), (14.3, 180), (16, 180), (18.3, 180), (24.19, 180), (24.2, 0), (25.74, 0), (25.75, 180), (27, 180), (27.05, 270), (52, 270), (52.01, 246), (99, 246)]
mel.olha = [(0, (0, 0)), (3.4, (0, 0)), (3.8, (2, 10)), (6.3, (2, 10)), (6.9, (0, -28)), (9.6, (0, -22)), (10.6, (4, -24)), (11.4, (2, 14)), (12.4, (2, 0)), (13.4, (0, 0)), (13.75, (8, 22)), (14.25, (8, 20)), (14.4, (-3, 0)), (99, (0, 0))]
mel.inclina = [(0, 5), (3, -5), (6, 3), (10, -5), (12.6, 7), (14, 9), (14.5, -6), (17, 5), (21, -5), (26, 5), (99, 4)]
mel.gestos = [(-1, 1.7, 'emburra'), (1.75, 3.4, 'deboche'), (3.45, 6.4, 'emburra'), (6.5, 9.7, 'larga'), (9.8, 11.3, 'emburra'), (11.35, 13.3, 'deboche_e'), (13.4, 14.35, 'vergonha'), (14.4, 15.9, 'larga'), (16.05, 17.25, 'larga'), (17.3, 19.8, 'deboche'), (19.9, 21.3, 'deboche_e'), (21.35, 22.3, 'dedo'), (22.3, 24.1, 'emburra'), (24.2, 25.7, 'caidos'), (25.8, 27.0, 'deboche_e'), (T['mel'], 99, 'oi_')]
GESTOS.update(oi_=lambda t: ([-10, 0, 150 + 20 * S(t * 11)], [-8, 0, -30]), empresta=lambda t: ([-74, -8, 0], [-4, 0, -30]), mesa_=lambda t: ([-50, -14, 0], [-46, 14, 0]), queixo=lambda t: ([-86, -26, 0], [-86, 26, 0]), segura_=lambda t: ([-66, -12, 0], [-66, 12, 0]), corre_=lambda t: ([50 * S(t * 15), 0, 10], [-50 * S(t * 15), 0, -10]), queixo_=lambda t: ([-126, -20, 0], [-48, 16, 0]), tenis_=lambda t: ([-20, 0, 14], [-84, 10, 0]))
mel.vivo = [(0, T['sala']), (T['mel'] - .3, 99)]; mel.cor = [(0, .1), (12.6, .1), (13.7, 1), (15.9, 1), (16.0, .3), (99, .3)]; mel.feliz = [(24.4, 25.6), (66.4, 67.4)]; mel.pulos = [(.32, .55, .08, 1), (14.38, 14.7, .12, 1), (65.5, 67.3, .16, 5)]
JV = boneca(SA, U(sk / 'poderes/juca-skin.png', 'juca', False, '#d2b6ae', cabelo=None), 'juca', '#d2b6ae', '#1c1a18', semente=48); juca = brilho(ep, 'juca', JV, luz=14)
juca.onde = [(t, (p[0], p[1] + 60, p[2])) for t, p in lugar((0, [(6.1, H(-2.4, 0, 9)), (7.0, H(-.95, 0, 1.75))]), (T['sala'], s1(4.8, 0, 1.0)), (T['dia2'], s2(.62, 0, -1.60)))]
juca.giro = [(0, 172), (7.0, 172), (7.3, 215), (9.6, 215), (9.7, 200), (16, 200), (27, 0), (51.9, 0), (52, 300), (99, 300)]; juca.vivo = [(6.1, T['bib']), (T['sala'], T['dia2']), (T['juca2'], T['mel'])]
juca.gestos = [(6.1, 6.95, 'corre_'), (7.0, 7.7, 'festa'), (7.75, 9.6, 'larga'), (9.7, 11.3, 'festa'), (11.35, 16, 'caidos'), (27, 52, 'mesa_'), (56, 64.4, 'tenis_')]; juca.pulos = [(7.05, 7.7, .16, 2), (9.9, 11.2, .12, 3)]; juca.feliz = [(7.0, 7.7), (9.8, 11.2)]
juca.olha = [(0, (0, 0)), (9.6, (0, 0)), (11.4, (0, 0)), (11.8, (16, 0)), (16, (16, 0)), (27, (8, 0)), (52, (8, 0)), (56.6, (10, 10)), (58.4, (14, 0)), (99, (6, 0))]; juca.inclina = [(0, 4), (12, -9), (56, 6), (99, 6)]
VS = boneca(SA, U(sk / 'voce/skin.png', 'shed', False, '#f8d2b8', cabelo='shed'), 'shed3', '#f4cbb0', '#4a4258', semente=44); shed = brilho(ep, 'shed', VS, luz=14); shed.voz = 'eu'
shed.onde = [(t, (p[0], p[1] + 60, p[2])) for t, p in lugar((0, H(.5, 0, 0)), (T['cor'], [(24.2, c_(.55, 0, .3)), (25.7, c_(.55, 0, 2.9))]), (T['sala'], s1(.9, 0, 4.5)), (T['nina'], s1(1.6, 0, -1.6)), (T['dia2'], s2(1.6, 0, -1.6)))]
shed.giro = [(0, 0), (6.6, 0), (7.1, 335), (16, 335), (24.19, 335), (24.2, 360), (27.04, 360), (27.05, 540), (31.1, 540), (31.11, 360), (40.6, 360), (40.61, 520), (42.7, 520), (52, 520), (52.01, 390), (60, 390), (99, 390)]
shed.vivo = [(T['tres'], T['dois']), (T['cor'], T['porta']), (T['sala'], T['nina']), (T['vale'], T['quebra']), (T['perfil'], T['luna']), (T['dia2'], T['vazia']), (T['juca2'], T['lapis'])]
shed.gestos = [(3, 4.6, 'cabeca1'), (4.65, 6.4, 'deboche'), (6.5, 9.6, 'caidos'), (24.2, 25.7, 'caidos'), (27, 28.6, 'caidos'), (28.65, 31, 'cabeca1'), (34.7, 36.1, 'empresta'), (40.6, 42.7, 'larga_'), (52, 53, 'mesa_'), (56.6, 60.3, 'mesa_')]
GESTOS.update(cabeca1=lambda t: ([-158, 0, -14 - 7 * S(t * 7)], [-4, 0, -26]), larga_=lambda t: ([-34, 0, 40], [-34, 0, -40])); shed.cor = [(0, .4), (28, .8), (31, .4), (99, .4)]; shed.olha = [(0, (0, 0)), (34.8, (-8, 0)), (36.1, (-8, 0)), (40.6, (0, 14)), (42.7, (0, 14)), (56.6, (6, 0)), (58, (4, 24)), (60, (4, 24)), (99, (0, 0))]
shed.extra = senta(T['nina'], 999)
NV = boneca(SA, U(NS / 'nina.png', 'nina', True, '#fdeeee', cabelo='bege', desce=('bracos',)), 'nina', '#fdf0f0', '#5a4a48', semente=49); nina = brilho(ep, 'nina', NV, luz=14)
nina.onde = [(t, (p[0], p[1] + 60, p[2])) for t, p in lugar((0, s1(-1.6, 0, -1.6)), (T['nina'], [(31.1, s1(-.2, 0, .15)), (31.5, s1(1.4, 0, .15))]))]
nina.giro = [(0, 0), (31.09, 0), (31.1, 270), (31.4, 270), (31.65, 180), (99, 180)]; nina.vivo = [(T['sala'], T['quebra'])]; nina.gestos = [(26, 31.1, 'mesa_'), (31.5, 32.45, 'festa'), (32.5, 34.0, 'empresta'), (34.05, 37, 'vergonha')]; nina.feliz = [(31.6, 32.4), (33.9, 34.6)]; nina.inclina = [(0, 0), (31.4, -7), (33, 8), (36, -5)]; nina.cor = [(0, .4), (99, .5)]; nina.pulos = [(31.55, 32.2, .12, 2)]; nina.extra = senta(0, T['nina'])
LV = boneca(SA, escola.olho_aberto(U(NS / 'luna.png', 'luna', True, '#fbeaec', cabelo='preto_rosa', so_cima=True)), 'luna', '#fdf4f5', '#2a1820', escola.luna_extras, 51); luna = brilho(ep, 'luna', LV, luz=14)
luna.onde = [(t, (p[0], p[1] + 60, p[2])) for t, p in lugar((0, H(-9.4, 0, 12.6)), (T['bib'], b_(-3.35, 0, 6.6)), (T['ref'], r_(-5.75, 0, 4.6)), (T['cor'], c_(-1.7, 0, -2.6)), (T['porta'], c_(1.6, 0, 13.0)), (T['sala'], s1(1.6, 0, -4.2)), (T['dia2'], s2(3.35, 0, -.55)), (T['juca2'], s2(2.62, 0, -2.6)), (T['lapis'], s2(1.6, 0, .15)))]
luna.giro = [(0, 145), (15.99, 145), (16, 154), (19.84, 154), (19.85, 270), (24.19, 270), (24.2, 360), (25.74, 360), (25.75, 540), (27.04, 540), (27.05, 360), (51.99, 360), (52, 118), (56.64, 118), (56.65, 40), (60.29, 40), (60.3, 180), (68.0, 180), (69.9, 158), (99, 158)]
luna.olha = [(0, (4, 0)), (16, (4, 0)), (19.84, (4, 0)), (19.85, (2, 56)), (24.19, (2, 56)), (24.2, (4, 0)), (43, (2, 0)), (46, (6, 0)), (52, (2, 0)), (60.3, (4, 0)), (67.9, (4, 0)), (69.9, (2, -40)), (99, (2, -40))]
luna.inclina = [(0, 0), (18.6, 0), (19.6, 14), (19.85, 0), (23.1, 0), (24.1, -14), (24.2, 0), (29.5, 0), (31, 13), (36, 8), (38.8, 10), (40.6, 12), (43, 6), (44, 20), (46, 4), (47.6, 22), (49, -10), (50.3, -16), (52, 9), (56.6, 12), (60.3, -6), (63.4, 14), (67.4, 6), (99, 0)]
luna.gestos = [(-1, 16, 'costas'), (16, 19.8, 'costas'), (19.85, 24.1, 'mesa_'), (24.2, 27, 'costas'), (27, 35.9, 'mesa_'), (36, 37.2, 'quebra_'), (37.25, 42.9, 'mesa_'), (42.95, 45.9, 'mesa_'), (46, 48.9, 'mesa_'), (49, 52, 'mesa_'), (52, 60.2, 'costas'), (60.3, 67.4, 'segura_'), (67.45, 99, 'costas')]; GESTOS.update(quebra_=lambda t: ([-62, -22 + 26 * suave(t, .28, .36), 0], [-62, 22 - 26 * suave(t, .28, .36), 0]))
luna.cor = [(0, .0), (38.8, 0), (39.2, .8), (42.7, .8), (43, 0), (48.9, 0), (49, .7), (51, .7), (54.9, .5), (60, .5), (62.8, .5), (63.4, 1), (67.4, .6), (68.4, 0), (99, 0)]; luna.feliz = [(39.0, 40.3), (49.0, 50.35), (55.0, 56.3), (57.2, 58.6), (61, 62.3)]; luna.sem_piscar = [(16, 38.9), (43, 48.9), (67, 99)]
VAZIO = ((18.7, 19.85), (23.1, 24.2), (30.0, 38.9), (43.0, 48.95), (58.7, 60.3), (68.3, 99))
def luna_x(t, k, r):
    v = any(a <= t < b for a, b in VAZIO); r['pecas']['vazD'] = r['pecas']['vazE'] = E(1) if v else NADA
luna.extra = junta(senta(T['ref'], T['cor']), senta(T['sala'], T['dia2']), luna_x)
PV = boneca(SA, U(recolore(sk / 'moca/skin.png', SA / 'p0.png', '#8b817a', '#4c4540', None, None, '#e3bfa6'), 'prof', True, '#e3bfa6', casaco='#a98a63', baixo='#5a4636', gravata='#f4f4f8', prof=True), 'prof', '#e3bfa6', '#3a332f', escola.prof_extras, 53); PV['tamanho'] = 1.06; prof = brilho(ep, 'prof', PV, luz=14)
prof.onde = [(t, (p[0], p[1] + 60, p[2])) for t, p in lugar((0, s1(-.75, 0, 4.7)), (T['nina'], s1(3.4, 0, 6.1)), (T['dia2'], s2(3.4, 0, 6.1)))]; prof.giro = [(0, 180), (31.09, 180), (31.1, 10), (51.9, 10), (52, 180), (99, 180)]; prof.gestos = [(27.1, 28.6, 'dedo'), (28.65, 31.05, 'deboche_e'), (31.1, 52, 'deboche_e'), (52, 99, 'mesa_')]; prof.vivo = [(T['sala'], T['preto'])]
# ---------------------------------------------------------------- colegas (é só pôr mais linhas aqui quando chegarem skins novas)
TURMA = [('azul', True, '#f6ead8', 'azul'), ('kai', False, '#fdf1ea', None), ('noah', False, '#8f7268', None), ('leo', False, '#fde3da', None), ('tigre', False, '#f3e6e8', None), ('flora', True, '#fbe3d8', 'claro'),
         ('morgana', True, '#f3ecf2', 'escuro'), ('diaba', True, '#f4f2f2', 'branco'), ('gata', True, '#fbf7f8', 'branco'), ('coelha', True, '#fdf3ee', 'palido')]
VT = {}
for n, g, pe, cb in TURMA: u_ = U(NS / f'{n}.png', n, g, pe, cabelo=cb, desce=('bracos', 'pernas') if n == 'azul' else (), completa=n in ('flora', 'coelha', 'diaba')); VT[n] = bonecos.gente(SA, u_, n); escola.em_hd(SA, n, u_)
LUG = dict(azul=(-4.8, 1.0), kai=(-1.6, 1.0), leo=(1.6, 1.0), noah=(4.8, -1.6), tigre=(-4.8, -1.6), flora=(-1.6, -4.2), morgana=(4.8, -4.2), diaba=(-4.8, -4.2))
ANDA = dict(azul=((-2.3, 12), (3.2, 12), 9), kai=((1.8, 10), (1.8, 19), 8), noah=((3.1, 19), (3.1, 10.5), 9), leo=((-6.5, 11), (-9.5, 13), 12), flora=((-1.6, 19), (-1.6, 10), 8.5), tigre=((-2.6, 10), (-2.6, 19), 8.5), morgana=((9, 9.5), (6.5, 13), 10), diaba=((2.4, 14), (2.4, 21), 9), gata=((-.6, 21), (-.6, 14), 9), coelha=((7.5, 11), (10.5, 12.5), 11))
COME = dict(azul=(4.65, .5, 270), noah=(4.65, 2.4, 270), leo=(6.75, 1.4, 90), tigre=(6.75, 3.3, 90), gata=(4.65, 4.3, 270), coelha=(6.75, 5.0, 90), kai=(6.75, -.3, 90))
for i, (n, *_r) in enumerate(TURMA):
    VT[n]['luz'] = 14; fz = i * 1.9
    def f(t, k, n=n, fz=fz):
        cab = [6 + 3 * S(t * 1.3 + fz), 12 * S(t * .6 + fz), 3 * S(t * 1.1 + fz)]; base = dict(brilho=0, pecas={}, respira=ar(t / 3.2 + fz)); br = [-50 + 7 * S(t * 2.3 + fz), -14, 0]; be = [-46 - 7 * S(t * 2 + fz), 14, 0]
        if t < T['bib']:
            (x0, z0), (x1, z1), d = ANDA[n]; u = ((t + fz * 2) / d) % 2; vai = u < 1; w = u if vai else 2 - u; g = (math.degrees(math.atan2(-(x1 - x0), z1 - z0)) + (0 if vai else 180)) % 360; p = 32 * S(t * 7 + fz); return dict(base, p=[x0 + (x1 - x0) * w, -60 + .04 * abs(S(t * 7 + fz)), z0 + (z1 - z0) * w], giro=g, cabeca=[0, cab[1], 0], direito=[-p * .8, 0, 6], esquerdo=[p * .8, 0, -6], pernas=[p, -p])
        if T['ref'] <= t < T['cor'] and n in COME: x, z, g = COME[n]; q = r_(x, -.30, z); return dict(base, p=list(q), giro=g, cabeca=cab, direito=[-70 + 22 * S(t * 4 + fz), -14, 0], esquerdo=be, pernas=[-84, -84])
        if T['sala'] <= t < T['preto'] and n in LUG and not (n in ('azul', 'kai', 'leo') and t >= T['dia2']):
            o = s1 if t < T['dia2'] else s2; x, z = LUG[n]; sus = T['pula'] < t < T['juca2'] + 3.6; vz = 24 if T['turma'] <= t < T['nina'] else 0; return dict(base, p=list(o(x, -.30, z)), giro=0, cabeca=[cab[0] + (14 if sus else 0), cab[1], cab[2]], direito=br, esquerdo=be, pernas=[-84, -84])
        return None
    ep.objeto(n, VT[n], f)
# cozinheiro do refeitório: gente, com chapéu (nada de mob do jogo na escola)
ZV = boneca(SA, U(NS / 'noah2.png', 'coz', False, '#8f7268', casaco='#e8e8ec', baixo='#3b3f52', cabelo=None), 'coz', '#8f7268', '#1c1512', escola.cozinheiro_extras, 58); ZV['luz'] = 14; ep.objeto('cozinheiro', ZV, lambda t, k: dict(p=list(r_(-1.5, 0, 9.75)), giro=180 + 8 * S(t * .9), cabeca=[8, 14 * S(t * 1.1), 5 * S(t * 1.7)], direito=[-88 + 7 * S(t * 3), -26 + 14 * S(t * 3), 0], esquerdo=[-70, 10, 0], pernas=[0, 0], brilho=0, pecas={n: NADA for n in ('fechD', 'fechE', 'corF', 'corA', 'gota')}, respira=ar(t / 3)) if T['ref'] <= t < T['cor'] else None)
def pecinhas(nome, bloco, pecas, f):
    v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = True
    def g(t, k):
        q = f(t)
        if q is None: return None
        p, gi, tb = q; return dict(parado(p, gi, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(ro or (0, 0, 0))) for i, (x, y, z, a, b, c, *ro) in enumerate(pecas)}), **(dict(tomba=tb) if tb else {}))
    ep.objeto(nome, v, g)
def lapis_(t):                                  # o lápis que a Nina empresta
    if not T['nina'] + 1.2 < t < T['quebra']: return None
    a, b = s1(1.32, 1.02, -.52), s1(1.55, .98, -.95); u = suave(t, 33.6, 34.1); return [x + (y - x) * u for x, y in zip(a, b)], 0, [70 - 50 * u, 0, 14, 0, 0, 0]
pecinhas('lap_a', 'yellow_concrete', [(0, .13, 0, .035, .24, .035)], lapis_); pecinhas('lap_b', 'pink_concrete', [(0, .27, 0, .037, .05, .037)], lapis_); pecinhas('lap_c', 'birch_planks', [(0, -.02, 0, .026, .06, .026)], lapis_)
for l, sx in (('q1', 1), ('q2', -1)):           # o lápis que a Luna quebra
    def q_(t, sx=sx):
        if not T['quebra'] <= t < T['vira']: return None
        u = encaixa(t - T['quebra'] - .30, 12, 10); return s1(1.6 + sx * (.075 + .07 * u), .98 + .03 * u, -3.50), 0, [0, 0, 90 + sx * 24 * u, 0, 0, 0]
    pecinhas('lap' + l, 'red_concrete', [(0, 0, 0, .034, .15, .034)], q_)
def tenis(t):                                   # o tênis da Nina: no chão e depois na mão do Juca
    if T['dia2'] <= t < T['juca2']: return s2(-1.05, 0, -1.55), 235, None
    if T['juca2'] <= t < T['mel']: return s2(1.10, 1.02, -1.25), 300, [0, 0, 8 + 4 * S(t * 9), 0, 0, 0]
pecinhas('ten_a', 'white_concrete', [(0, 0, 0, .15, .04, .34), (0, .17, -.10, .14, .09, .12)], tenis); pecinhas('ten_b', 'pink_concrete', [(0, .05, 0, .145, .12, .32), (0, .13, -.09, .145, .14, .14)], tenis); pecinhas('ten_c', 'black_concrete', [(0, .10, .08, .10, .10, .10)], tenis)
def caixa_(t):                                  # 40 lápis
    if not T['lapis'] <= t < T['fim']: return None
    return s2(1.6, 1.02 + .02 * S(t * 2.2), -.50), 0, None
r7 = random.Random(9); LP = [(-.17 + .05 * (i % 8) + r7.uniform(-.01, .01), .16 + r7.uniform(0, .07), -.09 + .045 * (i // 8), .030, .26, .030, r7.uniform(-9, 9), 0, r7.uniform(-9, 9)) for i in range(40)]
pecinhas('cx', 'red_concrete', [(0, 0, 0, .48, .20, .30)], caixa_); pecinhas('cxl', 'white_concrete', [(0, .03, 0, .49, .05, .31)], caixa_)
for n, c in (('y', 'yellow'), ('p', 'pink'), ('b', 'light_blue'), ('l', 'lime')): i0 = 'ypbl'.index(n); pecinhas('cxp' + n, c + '_concrete', [q for i, q in enumerate(LP) if i % 4 == i0], caixa_)
# ---------------------------------------------------------------- cenário
m = Mundo(12, 2600); mo = escola.Movel(m); escola.patio(m, mo); escola.biblioteca(m, mo, *BI); escola.refeitorio(m, mo, *RE); escola.corredor(m, mo, *CO); escola.sala_de_aula(m, mo, *S1, 1); escola.sala_de_aula(m, mo, *S2, 2)
LI = (-20, -52)
X, Z = LI; mo.cubo(X, .6, Z + .1, 2.3, 3.1, .10, 'pink_concrete', luz=14); mo.cubo(X, .7, Z + .03, 2.05, 2.9, .06, 'white_concrete', luz=15); m.F(X - 6, -60, Z + 2, X + 6, -52, Z + 2, 'pink_wool'); [mo.cubo(X, 1.0 + i * .42, Z - .005, 1.9, .012, .01, 'light_blue_concrete', luz=15) for i in range(6)]
for i, (a, b) in enumerate((('GAROTAS QUE DERAM OI', '#c2185b'), ('1. Nina', '#2b2b33'), ('2. Íris', '#2b2b33'), ('3. a PROFESSORA (?)', '#2b2b33'), ('4. ...', '#8a8a92'))): mo.texto(X, 3.10 - i * .42, Z - .03, a, .60 if i == 0 else .62 if i == 3 else .80, b, negrito=True)
mo.cubo(X, 2.76, Z - .035, .92, .035, .01, 'red_concrete', luz=15)
longe = lambda x, z: (-28 < x < -12 and -60 < z < -46) or (abs(x) < 24 and -14 < z < 38) or (48 < x < 72 and -8 < z < 56) or (-72 < x < -44 and -18 < z < 84) or (-44 < x < -36)
m.P += m.luzes; m.floresta(longe, 150, 20, 96, 0, 26, ('cherry', 'oak', 'birch', 'cherry')); ep.cenario = m.fim(); print('móveis', mo.n)
# ---------------------------------------------------------------- efeitos
for i in range(20): a = 20.0 + i * .21; p = r_(.5 + R.uniform(-.3, .3), 1.75, 8.5 + R.uniform(-.3, .3)); ep.ev(a, f'particula happy_villager {p[0]:.2f} {p[1]:.2f} {p[2]:.2f} 0 .05 0', f'particula poof {p[0]:.2f} {p[1] + .1:.2f} {p[2]:.2f} 0 .04 0')
for i in range(70): a = i * .23; ep.ev(a, *[f'particula cherry_leaves {R.uniform(-8, 9):.2f} {-60 + R.uniform(3, 7):.2f} {R.uniform(1, 14):.2f} 0 0 0' for _ in range(3)])
# ---------------------------------------------------------------- som
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'band', [200, 900]) * .0035
[j('ambient/cave/cave13', 99, .0) for _ in ()]; alegre(som, .0, 13.2, .05, .22, 294, .16); [som.sino(13.8 + i * .1, (nota(q + 24),), .04, 4) for i, q in enumerate((0, 4, 7, 12))]; alegre(som, 14.4, 18.3, .045, .22, 330, .12)
for a in (18.55, 23.0): som.corda(a, 1.25, [nota(q - 12) for q in (0, 1, 6)], .13, .3, 900); som.sino(a + .05, (1480, 1568), .035, 5)
alegre(som, 19.9, 22.8, .045, .22, 330, .12); alegre(som, 24.25, 29.8, .045, .22, 294, .12); [som.sino(26.95 + i * .16, (1318, 1760), .05, 5, .5) for i in range(6)]
som.corda(29.8, 1.3, [nota(q - 12) for q in (0, 6)], .10, .5, 800); doce(som, 31.2, 35.9, .036); j('entity/player/attack/crit1' if False else 'item/shield/block4', T['quebra'] + .29, .12); j('random/break', T['quebra'] + .30, .24); som.batida(T['quebra'] + .32, .55, 48, 1.2)
som.corda(37.2, 13.4, [nota(q - 24) for q in (0, 1, 7)], .10, 3.0, 520); [som.pizz(39.0 + i * .8, f, .032) for i, f in enumerate((784, 740, 784, 622, 784, 740, 659, 622, 587, 554, 523))]; [som.tambor(43 + i * .72, .20, 44) for i in range(10)]
for a in (47.95, 48.3, 48.62): j('random/click', a, .10); vupt(som, a, .03, 2000, 7000, .12)
j('random/door_close', 50.62, .22); som.batida(50.6, .9, 40, 1.4); [j('step/stone' + str(1 + i % 4), 50.95 + i * .26, .10 - i * .015) for i in range(4)]; [som.sino(52.05 + i * .16, (1318, 1760), .045, 5, .5) for i in range(4)]
[som.pizz(52.9 + i * .42, f, .045) for i, f in enumerate((330, 311, 294, 277))]; som.batida(T['pula'] + .12, .7, 52, .9); som.sino(T['pula'] + .12, (1500, 1580), .05, 6); som.corda(56.6, 7.8, [nota(q - 24) for q in (0, 1, 6)], .10, 2.0, 560); [som.pizz(60.6 + i * .5, f, .035) for i, f in enumerate((784, 740, 784, 622, 587, 554, 523))]
alegre(som, 64.6, 67.4, .055, .2, 330, .16); som.corda(67.5, 2.9, [nota(q - 24) for q in (0, 1, 6, 7)], .17, 1.6, 900); [som.tambor(67.6 + i * .5, .28, 42) for i in range(6)]; som.batida(T['preto'], 1.0, 38, 1.8); som.sino(T['preto'] + .3, (740, 784), .05, 2.5, 2)
for t in (T['tres'], T['juca'], T['bib'], 18.4, T['ref'], 22.8, T['cor'], T['porta'], T['sala'], T['pula'], T['mel']): vupt(som, t, .028, 500, 2600, .22)
[j('step/stone' + str(1 + i % 4), 16.05 + i * .30, .08) for i in range(8)]; [j('step/stone' + str(1 + i % 4), 24.25 + i * .28, .08) for i in range(6)]; [j('step/stone' + str(1 + i % 4), 6.2 + i * .16, .09) for i in range(5)]; [j('random/fizz', a, .03) for a in (20.4, 21.9)]
# ---------------------------------------------------------------- RECREIO: cada garota que dá oi, a Luna pergunta quem é
ep.abre(GAP, REC); luna.sem_piscar = [(zt(a), zt(b)) for a, b in luna.sem_piscar]; g_ = lambda x, y, z: (.5 + x, y - 60, 9.2 + z); W = lambda t: GAP + t; LI = (-20, -52)
for f in (('juca', W(.3), 'juca2', 0, 1.85), ('eu', W(2.35), 'eu2', 0, 2.2), ('iris', W(5.45), 'iris', 0, 1.5), ('luna', W(7.35), 'luna2', 0, .85), ('eu', W(8.55), 'eu2', 3.02, 5.0), ('prof', W(10.95), 'prof2', 0, 3.2), ('luna', W(13.65), 'luna2', 2.3, 3.72), ('eu', W(15.1), 'eu2', 6.0, 7.5), ('luna', W(16.95), 'luna2', 4.3, 7.1), ('juca', W(21.75), 'juca2', 2.75, 5.3)): ep.fala(*f, .13, .12)
CORES.update(iris=('#2f7fe0', .80))
Q = lambda a, b, *r, **k: ep.plano(W(a), W(b), *[[(W(t), v) for t, v in x] if isinstance(x, list) else x for x in r], **k)
Q(0, 4.75, [(0, g_(.15, 1.55, -2.7)), (4.75, g_(-.1, 1.55, -2.3))], [(0, g_(0, 1.2, 1.2)), (4.75, g_(0, 1.22, 1.2))], [(0, 60), (4.75, 57)], .5)
Q(4.75, 8.4, g_(0, 1.62, 0), [(4.75, g_(0, 1.34, 2.2)), (6.95, g_(0, 1.36, 2.2)), (7.2, g_(1.55, 1.44, .75)), (8.4, g_(1.5, 1.46, .72))], [(4.75, 74), (6.9, 68), (7.25, 78), (8.4, 56)], .8)
Q(8.4, 10.65, [(8.4, g_(1.0, 1.58, -2.8)), (10.65, g_(.95, 1.55, -2.5))], g_(.82, 1.2, .5), [(8.4, 66), (10.65, 58)], .3)
Q(10.65, 15.0, g_(0, 1.62, 0), [(10.65, g_(-.5, 1.4, 2.8)), (13.1, g_(.3, 1.4, 2.7)), (13.4, g_(-1.2, 1.45, .75)), (15, g_(-1.15, 1.47, .72))], [(10.65, 74), (13.2, 66), (13.5, 74), (15, 46)], .8)
Q(15.0, 16.75, [(15, g_(-.5, 1.4, -2.5)), (16.75, g_(-.5, 1.4, -2.2))], g_(-.45, 1.25, .5), 62, .4)
Q(16.75, 19.75, [(16.75, g_(-.15, 1.74, -.65)), (19.75, g_(-.28, 1.70, -.50))], g_(-.98, 1.30, .75), [(16.75, 60), (19.75, 52)], .4)
Q(19.75, 21.6, [(19.75, (LI[0], -57.6, LI[1] - 4.6)), (21.6, (LI[0] - .1, -57.9, LI[1] - 3.9))], [(19.75, (LI[0], -57.9, LI[1])), (21.6, (LI[0], -58.25, LI[1]))], 56, .4)
Q(21.6, 24.75, [(21.6, g_(.05, 1.55, -2.3)), (24.75, g_(0, 1.6, -2.1))], [(21.6, g_(0, 1.25, 1.2)), (24.75, g_(0, 1.34, 1.4))], [(21.6, 56), (23.6, 52), (24.75, 58)], .5)
Q(24.75, REC, [(24.75, g_(-.7, 1.45, -1.1)), (REC, g_(-.3, 1.5, -.35))], [(24.75, g_(.2, 1.35, 1.4)), (REC, g_(.05, 1.46, 1.4))], [(24.75, 62), (REC, 44)], .4)
ep.planos.sort(key=lambda p: p[0]); ep.hora = [(0, 2600), (W(24.74), 2600), (W(24.75), 12250), (W(REC) - .01, 12350), (W(REC), 2600), (999, 2600)]; [ep.tremor(W(a), .7, 7) for a in (7.25, 13.45)]
cz_ = lambda *l: [(W(t), (p[0], p[1] + 60, p[2])) for t, p in lugar(*l)]; vz = lambda a, *w: a.__setattr__('vivo', [(W(x), W(y)) for x, y in w]); gs = lambda a, *w: a.__setattr__('gestos', [(W(x), W(y), n) for x, y, n in w]); ch = lambda *l: [(W(t), v) for t, v in l]
sh = brilho(ep, 'shed_r', VS, luz=14); sh.voz = 'eu'; sh.onde = cz_((0, g_(.55, 0, 1.2)), (4.75, g_(0, 0, 0)), (15.0, g_(0, 0, .3)), (21.6, g_(.55, 0, 1.2))); vz(sh, (0, 4.75), (8.4, 10.65), (15, 16.75), (21.6, 24.75))
sh.giro = ch((0, 192), (4.7, 192), (8.39, 300), (8.4, 300), (10.6, 300), (14.9, 62), (15, 62), (16.75, 62), (21.5, 180), (21.6, 180)); sh.olha = ch((0, (0, 0)), (8.4, (0, 0)), (22, (0, 0)), (23.8, (0, 0)), (24.2, (0, 26))); sh.inclina = ch((0, -4), (3, 7), (9, 8), (15, -6), (22, 4)); sh.cor = ch((0, .4), (24, .3))
gs(sh, (0, 2.2, 'caidos'), (2.25, 3.4, 'festa'), (3.4, 4.8, 'deboche'), (8.4, 9.2, 'caidos'), (9.2, 10.7, 'larga_'), (15, 16.8, 'larga'), (21.5, 23.6, 'caidos'), (23.65, 25, 'vergonha')); sh.feliz = [(W(2.4), W(4.2))]; sh.pulos = [(W(2.4), W(3.2), .10, 2), (W(24.0), W(24.5), .14, 1)]
jr = brilho(ep, 'juca_r', JV, luz=14); jr.voz = 'juca'; jr.onde = cz_((0, g_(-.6, 0, 1.2)), (21.6, g_(-.5, 0, 1.2))); vz(jr, (0, 4.75), (21.6, 24.75)); jr.giro = ch((0, 162), (4.7, 162), (21.5, 214), (23.6, 214), (24.0, 180)); jr.olha = ch((0, (0, 0)), (21.6, (4, 10)), (23.6, (4, 10)), (24.2, (0, -28))); jr.inclina = ch((0, 6), (2, -5), (21.6, 9), (24, 0))
gs(jr, (0, 1.9, 'festa'), (1.95, 4.8, 'deboche_e'), (21.6, 22.7, 'vergonha'), (22.75, 23.8, 'dedo'), (23.85, 25, 'vergonha')); jr.feliz = [(W(.4), W(1.6))]; jr.pulos = [(W(.3), W(1.1), .12, 2), (W(24.0), W(24.5), .14, 1)]
AZ = boneca(SA, SA / 'u_azul.png', 'iris', '#f6ead8', '#1c2a5a', semente=57); ir = brilho(ep, 'iris', AZ, luz=14); ir.onde = cz_((0, [(4.7, g_(-2.6, 0, 6.5)), (5.4, g_(0, 0, 2.2)), (6.9, g_(0, 0, 2.2)), (8.6, g_(1.4, 0, 5.4))]), (24.75, [(24.75, g_(1.5, 0, 6)), (27.5, g_(1.5, 0, 9.5))])); ir.giro = ch((0, 200), (5.4, 200), (5.6, 180), (7.1, 180), (7.4, 340), (24.7, 340), (24.75, 0)); vz(ir, (4.7, 10.65), (24.75, REC))
gs(ir, (4.7, 5.4, 'corre_'), (5.45, 7.0, 'oi_'), (7.05, 10.7, 'caidos'), (24.75, 27.5, 'caidos')); ir.feliz = [(W(5.6), W(6.6))]; ir.pulos = [(W(5.5), W(6.6), .13, 3)]; ir.inclina = ch((0, 0), (5.6, -9), (6.6, 6)); ir.cor = ch((0, .4), (9, .4))
pr = brilho(ep, 'prof_r', PV, luz=14); pr.voz = 'prof'; pr.onde = cz_((0, [(10.6, g_(-2.9, 0, 3.0)), (11.5, g_(-.7, 0, 2.7)), (12.6, g_(0, 0, 2.7)), (14.2, g_(3.4, 0, 3.2))])); vz(pr, (10.6, 16.7)); pr.giro = ch((0, 270), (11.2, 265), (11.6, 196), (12.7, 190), (13.0, 272)); gs(pr, (11.0, 12.0, 'oi_'), (12.05, 13.0, 'dedo'), (13, 17, 'caidos')); pr.inclina = ch((0, 0), (11.5, 5), (13, 0))
lu = brilho(ep, 'luna_r', LV, luz=14); lu.voz = 'luna'
lu.onde = cz_((0, g_(2.05, 0, 5.4)), (4.75, g_(1.62, 0, .78)), (10.65, g_(-1.25, 0, .8)), (15, g_(-1.0, 0, .8)), (21.6, [(23.7, g_(.02, -1.9, 2.0)), (23.95, g_(.02, .24, 2.0))]), (24.75, g_(0, 0, 1.4))); vz(lu, (0, 4.75), (7.0, 10.65), (13.25, 19.75), (23.7, REC))
lu.giro = ch((0, 170), (4.7, 170), (4.75, 118), (10.6, 118), (10.65, 238), (16.7, 238), (16.75, 215), (21.5, 215), (21.6, 180)); lu.olha = ch((0, (4, 0)), (16.7, (0, 0)), (17.0, (30, 0)), (18.9, (30, 0)), (19.4, (-6, 14)), (21, (0, 0)), (24.8, (0, -30)), (26.2, (0, -30)), (26.8, (4, 0)))
lu.inclina = ch((0, 0), (3.5, 16), (7, 0), (8.2, 17), (10.6, 12), (13.4, 0), (14.6, -20), (16.8, 5), (19.4, 14), (23.7, -10), (24.7, 14), (25, 0), (27.3, 18)); lu.cor = ch((0, 0), (18.8, 0), (19.2, .8), (21, .8), (22, 0)); lu.feliz = [(W(18.9), W(19.75)), (W(23.9), W(24.75))]; lu.sem_piscar = [(W(0), W(18.8)), (W(24.75), W(REC))]
gs(lu, (0, 4.7, 'costas'), (4.75, 10.6, 'costas'), (10.65, 16.7, 'costas'), (16.75, 19.75, 'anota_'), (23.6, 24.75, 'deboche'), (24.75, 27.5, 'costas')); GESTOS.update(anota_=lambda t: ([-70 + 4 * S(t * 19), -26 + 7 * S(t * 13), 0], [-64, 22, 0]))
def lu_x(t, k, r): v = any(W(a) <= t < W(b) for a, b in ((2.6, 4.75), (7.9, 10.65), (13.9, 18.8), (24.75, REC))); r['pecas']['vazD'] = r['pecas']['vazE'] = E(1) if v else NADA
lu.extra = lu_x
caderno_ = lambda t: (g_(-.78, 1.16, .42), 215, [62, 0, 0, 0, 0, 0]) if W(16.75) <= t < W(19.75) else None
pecinhas('cad_a', 'pink_concrete', [(0, 0, 0, .19, .25, .022)], caderno_); pecinhas('cad_b', 'white_concrete', [(0, .01, .018, .165, .225, .012)], caderno_); pecinhas('cad_c', 'red_concrete', [(-.12 + .0, .05, .10, .014, .014, .12)], caderno_)
ANDR = dict(kai=((3.2, 13), (3.2, 20), 9), noah=((-4.2, 12), (-4.2, 20), 9), leo=((-6.5, 11), (-9.5, 13), 12), flora=((5.2, 19), (5.2, 11), 9), tigre=((-2.4, 17), (-2.4, 21.5), 7), morgana=((9, 9.5), (6.8, 13), 10), diaba=((4.2, 16), (-3.2, 17.6), 11), gata=((-6, 14.6), (-8.4, 16), 11), coelha=((7.5, 11), (10.5, 12.5), 11))
for i, n in enumerate(ANDR):
    def fr(t, k, n=n, fz=i * 1.9):
        if not W(0) <= t < W(REC) or t >= W(24.75) and n not in ('morgana',): return None
        (x0, z0), (x1, z1), d = ANDR[n]; u = ((t + fz * 2) / d) % 2; vai = u < 1; w = u if vai else 2 - u; g = (math.degrees(math.atan2(-(x1 - x0), z1 - z0)) + (0 if vai else 180)) % 360; p = 32 * S(t * 7 + fz); return dict(brilho=0, pecas={}, respira=ar(t / 3 + fz), p=[x0 + (x1 - x0) * w, -60 + .04 * abs(S(t * 7 + fz)), z0 + (z1 - z0) * w], giro=g, cabeca=[0, 12 * S(t * .6 + fz), 0], direito=[-p * .8, 0, 6], esquerdo=[p * .8, 0, -6], pernas=[p, -p])
    ep.objeto(n + '_r', VT[n], fr)
for i in range(70): ep.ev(W(i * .38), *[f'particula cherry_leaves {R.uniform(-7, 8):.2f} {-60 + R.uniform(3, 7):.2f} {R.uniform(9.5, 19):.2f} 0 0 0' for _ in range(3)])
ep.evs.sort(key=lambda e: e[0])
for q in (('shed_r', 'gota', 8.7, 10.6, .40, 1.98, .34), ('iris', 'cora', 5.9, 6.9, .40, 2.0, .28), ('luna_r', 'veia', 7.6, 8.4, .36, 1.98, .24), ('shed_r', 'excl', 15.2, 16.6, .42, 1.98, .34), ('luna_r', 'cora', 19.0, 19.7, .30, 1.98, .22), ('juca_r', 'gota', 21.9, 23.7, .42, 1.96, .30)): icone(ep, q[0], q[1], W(q[2]), W(q[3]), *q[4:])
[som.sino(W(.02) + i * .16, (1318, 1760), .045, 5, .5) for i in range(4)]; alegre(som, W(.3), W(7.0), .05, .22, 330, .14); alegre(som, W(10.7), W(13.2), .05, .22, 330, .14)
for a in (7.2, 13.4): vupt(som, W(a), .05, 500, 3000, .22); som.batida(W(a) + .1, .75, 50, 1.0); som.sino(W(a) + .1, (1480, 1568), .045, 5); som.corda(W(a) + .1, 3.0, [nota(q - 24) for q in (0, 1, 6)], .11, .8, 620)
som.corda(W(16.7), 8.0, [nota(q - 24) for q in (0, 1, 7)], .10, 1.6, 560); [som.pizz(W(17 + i * .45), f, .035) for i, f in enumerate((784, 740, 784, 622, 784, 740, 659, 622, 587, 554, 523))]; [j('item/book/open_flip' + str(1 + i % 3), W(17.1 + i * .5), .06) for i in range(5)]; som.batida(W(19.75), .7, 46, 1.3)
j('entity/player/levelup' if False else 'random/pop', W(23.75), .16); som.batida(W(23.8), .6, 54, .8); som.corda(W(24.75), 2.8, [nota(q - 24) for q in (0, 1, 6, 7)], .16, 1.2, 800); [som.tambor(W(24.9 + i * .55), .26, 42) for i in range(5)]
for a in (0, 4.75, 8.4, 10.65, 15, 19.75, 21.6, 24.75): vupt(som, W(a), .028, 500, 2600, .22)
for q in (('mel', 'veia', .6, 3.0, .43, 1.74, .22), ('mel', 'cora', 13.7, 14.3, .24, 2.06, .20), ('mel', 'veia', 14.45, 15.8, .24, 2.10, .19), ('shed', 'gota', 28.4, 30.9, .42, 1.95, .34), ('nina', 'cora', 32.5, 34.4, .32, 1.98, .24), ('shed', 'excl', 40.8, 42.4, .40, 1.72, .34), ('juca', 'gota', 57.1, 60.1, .38, 1.96, .28)): icone(ep, q[0], q[1], zt(q[2]), zt(q[3]), *q[4:])
# ---------------------------------------------------------------- quem filma
BR = dict(pega=lambda t: ([-66 + 2 * S(t * 3), -22, 0], [-20, 0, -6]), dois=lambda t: ([-70 + 4 * S(t * 7), 4, 10], [-70 + 4 * S(t * 7 + 1), -4, -10]), mesa=lambda t: ([-44, -16, 0], [-44, 16, 0]))
dvv = lambda g: abs((g + 180) % 360 - 180)
inv = lambda t: t if t < GAP else t - REC if t >= GAP + REC else None
def some(t):
    if inv(t) is None: return not (W(4.75) <= t < W(7.0) or W(10.65) <= t < W(13.2))
    t = inv(t); return not pov(t) or t >= T['fim'] or T['vira'] <= t < T['dia2'] or T['pula'] < t < T['juca2'] or T['mel'] < t
def pernas_(t):
    if inv(t) is None: return 3 * S(t * 1.2), -3 * S(t * 1.2), 0
    t = inv(t)
    if t < T['cor'] and T['bib'] <= t: v = 24 * S(t * 7) * (1 - suave(t, 18, 18.5) if t < T['ref'] else 1 - suave(t, 21.2, 21.7)); return v, -v, 0
    return (-78, -78, .2) if t >= T['nina'] else (3 * S(t * 1.2), -3 * S(t * 1.2), 0)
quem_filma(ep, SA / 'u_shed.png', BR, [(33.4, 34.75, 'pega'), (61.0 + REC, 62.6 + REC, 'dois')], pernas_, some)
ep.camadas = dict(cor=f"eq=gamma=1.03:saturation=1.08:contrast=1.03,colorbalance=rs=.05:rm=.05:bm=-.03:enable='between(t,24.2,{GAP})',eq=gamma=1.30:saturation=1.06:enable='between(t,{GAP + REC},{T['fim'] + REC})',colorbalance=rs=.04:rm=.07:bm=-.05:enable='between(t,{GAP + REC},{T['fim'] + REC})'", brilho=.30, linhas=[[36.35, 36.85], [W(7.3), W(7.8)], [W(13.5), W(14.0)], [T['pula'] + REC + .12, T['pula'] + REC + .7]],
                  pretos=[[47.95, 48.05, .03, .05], [48.3, 48.42, .03, .04], [48.62, 48.68, .02, .05], [GAP + REC - .02, T['dia2'] + REC, .10, .25], [T['preto'] + REC, 999, .04, .1]])
tons(ep, [[0, 16, .92, 1.20, 1.05, [1.03, 1.02, 1.04]], [16, GAP, .80, 1.18, 1.06, [1.03, 1.02, 1.02]], [GAP, W(24.75), .92, 1.20, 1.05, [1.03, 1.02, 1.04]], [W(24.75), GAP + REC, 1.0, 1.25, 1.10, [1.12, .97, .92]], [GAP + REC, T['fim'] + REC, .80, 1.14, 1.07, [1.0, 1.01, 1.04]], [T['fim'] + REC, 999, 1.04, 1.02, 1.12, [1.10, .93, .97]]])
legendas(ep)
def ltr(a, b, t, k, y, c): return f'Dialogue: 2,{legenda.tempo(a)},{legenda.tempo(b)},luna,{{\\pos(540,{y})\\fs{k}\\1c{legenda.cor(c)}\\fad(180,200)}}{t}'
arq = SA / 'legenda.ass'; arq.write_text(arq.read_text() + '\n'.join((ltr(50.8 + REC, 51.95 + REC, 'no dia seguinte...', 92, 960, '#ffffff'), ltr(70.6 + REC, 72.75 + REC, 'PARTE 2', 190, 860, '#ffffff'), ltr(70.9 + REC, 72.75 + REC, 'a Mel deu oi', 110, 1060, '#ff5c86'))) + '\n')
ep.grava(SHADER + 'RAIN_PUDDLES=3\nREFLECTION_RES=1.0\nBLOCK_REFLECT_QUALITY=3\nCOLORED_LIGHTING=128\nSSAO_I=120\nLIGHTSHAFT_QUALI_DEFINE=3\nTM_EXPOSURE=1.0\nXLIGHT_R=0.90\nXLIGHT_G=1.00\nXLIGHT_B=1.30\n', eco=.22)
