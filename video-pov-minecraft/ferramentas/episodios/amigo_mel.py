"""COMO É SER AMIGO DA MEL · tomada única no quarto do Shed, feito para o Blender (ferramentas/blender/gravar.py)"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
from PIL import Image, ImageDraw, ImageFont
ep = Episodio('amigo_mel', sys.argv[1], 79.4, 23); som = ep.som; SA = ep.saida; SKIN = RAIZ / 'cenas/voce/skin.png'
FALAS = [('mel', .5, 'm', 0, 2.55), ('eu', 4.5, 'e', 0, 2.85), ('mel', 11.2, 'm', 4.04, 6.2), ('eu', 13.7, 'e', 4.04, 5.5), ('mel', 17.0, 'm', 7.1, 9.45), ('eu', 19.6, 'e', 6.3, 7.45), ('eu', 24.6, 'e', 8.4, 10.25), ('mel', 26.7, 'm', 10.3, 12.75), ('mel', 30.2, 'm', 13.58, 15.5), ('eu', 34.3, 'e', 11.4, 13.3), ('mel', 36.2, 'm', 15.9, 17.65),
         ('mel', 38.5, 'm', 18.3, 20.2), ('mel', 42.1, 'm', 20.7, 23.05), ('mel', 47.7, 'm', 23.5, 26.4), ('mel', 52.7, 'm', 27.1, 30.05), ('juca', 63.0, 'j', 0, 4.25), ('mel', 68.5, 'm', 30.78, 32.85), ('juca', 71.1, 'j', 5.25, 7.84), ('mel', 75.9, 'm', 33.5, 36.65)]
for f in FALAS: ep.fala(*f, .13, .14)
PA, PORTA, JAN, ROB, ARM, LE, TRACA, NOITE, DORME, ACORDA, TOC, PEGA, BUM = 8.0, 15.7, 21.0, 23.4, 30.0, 32.7, 40.6, 50.7, 57.4, 58.7, 62.0, 70.3, 72.9
ep.hora = [(0, 6500), (99, 6500)]
# ---------------- olhos do Shed: uma tomada só
OX, OY, OZ = 1.2, -58.45, 2.05
def look(*ks): return ks
ALVO = [(0, (1.15, -58.55, 3.2)), (2.9, (1.15, -58.55, 3.2)), (3.8, (.44, -59.02, 1.52)), (6.9, (.44, -58.98, 1.50)), (7.5, (1.1, -58.35, 3.6)), (PA - .05, (1.0, -58.3, 3.6)), (PA + .25, (.7, -58.7, 3.4)), (PA + .85, (2.4, -58.45, 9.6)), (9.9, (2.4, -58.6, 9.6)), (10.3, (1.35, -59.3, 3.4)), (11.0, (1.2, -58.75, 4.2)), (11.5, (1.1, -58.6, 4.5)), (14.6, (1.05, -58.6, 4.5)),
        (15.6, (-1.7, -58.75, 8.6)), (16.9, (-1.8, -58.85, 9.0)), (19.9, (-1.6, -58.85, 9.0)), (20.9, (2.3, -58.8, 9.0)), (22.6, (2.5, -58.75, 9.2)), (23.3, (1.2, -58.8, 6)), (24.0, (-2.2, -58.75, 4.0)), (24.8, (-2.4, -58.15, 3.9)), (26.3, (-2.3, -58.3, 3.9)), (26.9, (-1.7, -58.5, 4.0)), (28.9, (-1.6, -58.5, 4.0)), (29.6, (1.0, -58.7, 4.4)),
        (30.7, (1.05, -58.95, 3.6)), (31.6, (1.05, -58.7, 4.2)), (32.2, (1.05, -58.75, 4.2)), (LE, (1.2, -59.15, 3.1)), (35.4, (1.2, -59.1, 3.1)), (36.0, (1.05, -58.6, 4.2)), (40.5, (1.05, -58.65, 4.2)), (TRACA + .6, (2.2, -59.5, 5.0)), (41.9, (.9, -59.35, 4.4)), (42.3, (.2, -58.5, 4.2)), (42.9, (-2.0, -57.7, 3.9)), (44.6, (-2.0, -57.8, 3.9)), (45.2, (1.5, -59.3, 3.2)), (46.0, (1.7, -59.1, 3.2)), (46.7, (2.3, -58.5, 7)), (47.2, (2.2, -58.6, 8)), (47.9, (.9, -58.55, 3.3)), (50.4, (.9, -58.55, 3.3)),
        (51.4, (0, -58.6, 7)), (52.6, (-1.2, -58.9, 6.6)), (56.0, (-1.2, -58.95, 6.6)), (DORME, (-.6, -59.0, 6)), (ACORDA, (1.1, -59.35, 3.3)), (59.7, (1.1, -59.3, 3.3)), (60.5, (-1.35, -58.85, 3.75)), (TOC + .2, (-1.3, -58.85, 3.75)), (TOC + .9, (2.42, -58.42, 9.9)), (67.3, (2.45, -58.40, 9.9)), (68.0, (-1.3, -58.85, 3.75)), (70.4, (-1.35, -58.8, 3.75)), (71.1, (-1.2, -58.4, 4.6)), (BUM - .5, (1.9, -58.3, 8.6)), (75.0, (2.4, -58.4, 9.8)), (75.8, (1.05, -58.65, 3.9)), (99, (1.05, -58.65, 3.9))]
CAM = [(0, (OX, OY - .32, OZ - .12)), (2.8, (OX, OY - .30, OZ - .1)), (3.8, (OX + .10, OY + .06, OZ + .42)), (6.9, (OX + .06, OY + .04, OZ + .40)), (PA, (OX + .02, OY - .1, OZ - .05)), (PA + .9, (OX, OY, OZ)), (DORME - 1, (OX, OY, OZ)), (DORME + .1, (OX, OY - .25, OZ - .2)), (ACORDA, (OX, OY - .25, OZ - .2)), (60.2, (OX, OY, OZ)), (99, (OX, OY, OZ))]
FOV = [(0, 70), (2.9, 66), (3.8, 64), (6.5, 52), (7.6, 74), (PA + .3, 80), (9.6, 66), (11, 74), (14.6, 72), (15.6, 80), (17.5, 66), (20, 70), (21, 76), (23.2, 76), (24.8, 80), (26.6, 74), (28.6, 70), (30, 74), (32.2, 70), (LE + .3, 66), (35.2, 58), (36.2, 70), (37.8, 60), (38.6, 72), (41.4, 62), (42.3, 80), (44.4, 72), (46.8, 76), (48, 68), (50, 60), (51.4, 76), (52.6, 60), (56, 40), (59, 72), (61.6, 58), (62.9, 46), (64, 29), (67.2, 27), (68, 62), (69.8, 48), (71, 76), (BUM + .2, 84), (75, 74), (76, 70), (78.6, 58), (99, 58)]
ep.plano(0, 99, CAM, ALVO, FOV, .8)
for q in ((PA, 2.4, 5), (PORTA, .7, 8), (PORTA + .35, .8, 8), (PORTA + .7, 1.0, 7), (JAN, .5, 9), (JAN + .3, .5, 9), (JAN + .6, .5, 9), (24.2, .7, 3), (42.1, 1.0, 6), (70.75, 1.1, 6), (71.35, 1.3, 6), (71.95, 1.5, 6), (72.5, 1.7, 6), (BUM, 4.6, 3.2)): ep.tremor(*q)
# ---------------- ajuda para criar peças
def pinta_peca(v, arq, pecas):
    """acrescenta caixinhas coloridas a um boneco pronto: usa um canto livre da textura"""
    im = Image.open(SA / arq).convert('RGBA'); n = getattr(pinta_peca, arq, 0); r = random.Random(7)
    for nome, pai, cor, de, tam, eixo, giro, infla in pecas:
        w, h, d = tam; W, Hh = math.ceil(2 * (w + d)), math.ceil(h + d); y = 250 - 0
        x0, y0 = pinta_peca.livre.setdefault(arq, [0, 160]); assert x0 + W <= 128 or True
        if x0 + W > 128: x0, y0 = 0, y0 + 20
        c = bonecos.hexa(cor); [im.putpixel((x0 + i, y0 + j), bonecos.tom(c, 1 + r.uniform(-.05, .05))) for i in range(min(W, 128 - x0)) for j in range(min(Hh, 255 - y0))]; pinta_peca.livre[arq] = [x0 + W, y0]
        v['pecas'].append(dict(nome=nome, pai=pai, uv=[x0, y0], eixo=list(eixo), de=list(de), tam=list(tam), infla=infla, giro=list(giro)))
    im.save(SA / arq)
pinta_peca.livre = {}
# ---------------- a Mel
MV = bonecos.moca(SA, RAIZ / 'cenas/moca/skin.png')
pinta_peca(MV, 'moca.png', [('cabo', 'direito', '#7a5630', (-.5, -.5, -13), (1, 1, 15), (-.5, 9.2, 0), (0, 0, 0), -.1), ('lamina', 'cabo', '#b9bfc4', (-1.5, -.5, -17), (3, 1, 5), (0, 0, 0), (0, 0, 0), .05), ('lenco', 'corpo', '#ff8a2a', (-4.5, -.4, -2.6), (9, 2, 5), (0, 0, 0), (0, 0, 0), .15), ('ponta', 'lenco', '#f07418', (1, 1.4, -3.2), (2, 5, 1), (0, 0, 0), (0, 0, 4), 0)])
mel = ep.ator('mel', MV); C = (1.05, 0, 4.35); SOFA = (-1.42, 0, 3.75)
mel.onde = [(0, (1.15, 0, 3.72)), (7.0, (1.15, 0, 3.72)), (7.5, (1.1, 0, 3.8)), (9.4, (1.1, 0, 3.8)), (10.6, C), (14.7, C), (15.55, (-1.0, 0, 7.6)), (19.8, (-1.0, 0, 7.6)), (20.85, (1.75, 0, 8.6)), (22.9, (1.75, 0, 8.6)), (23.9, (-1.2, 0, 4.6)), (28.7, (-1.2, 0, 4.6)), (29.6, C), (42.2, C), (42.55, (-.7, .9, 4.2)), (42.85, (-2.0, 1.25, 3.95)), (46.8, (-2.0, 1.25, 3.95)), (47.15, (-.6, .4, 3.9)), (47.6, (.95, 0, 3.5)), (50.5, (.95, 0, 3.5)), (52.0, (-1.4, -.62, 7.0)), (DORME + .3, (-1.4, -.62, 7.0)), (DORME + .31, SOFA[:1] + (-.62,) + SOFA[2:]), (71.0, SOFA[:1] + (-.62,) + SOFA[2:]), (74.6, SOFA[:1] + (-.62,) + SOFA[2:]), (75.5, (1.0, 0, 3.75)), (99, (1.0, 0, 3.75))]
mel.giro = [(0, 180), (9.6, 180), (9.9, 330), (10.4, 200), (10.8, 180), (14.6, 180), (14.9, 40), (15.5, 60), (16.6, 60), (17.0, 160), (19.8, 160), (20.1, 285), (20.8, 330), (22.6, 340), (23.0, 140), (23.8, 150), (24.0, 165), (28.7, 165), (29.0, 260), (29.6, 185), (42.0, 180), (42.4, 95), (42.8, 200), (47.0, 210), (47.3, 280), (47.7, 180), (50.4, 180), (50.8, 60), (51.6, 40), (52.1, 165), (DORME + .3, 165), (DORME + .31, 200), (74.6, 200), (75.0, 250), (75.5, 180), (99, 180)]
mel.olha = [(0, (4, 0)), (2.8, (4, 0)), (3.4, (10, -30)), (6.8, (10, -30)), (7.4, (6, 0)), (9.6, (0, 0)), (10.8, (6, 0)), (14.6, (4, 0)), (17, (2, 0)), (20.9, (6, 0)), (24.0, (4, 0)), (26.4, (-14, 30)), (27.2, (2, -12)), (28.7, (4, 0)), (30, (4, 0)), (30.6, (0, 48)), (32.4, (0, 44)), (33.4, (6, 10)), (34.4, (4, 40)), (35.8, (8, 34)), (37.0, (14, 10)), (38.2, (0, 0)), (41.2, (-6, 0)), (41.7, (30, 24)), (42.2, (36, 20)), (42.8, (30, 0)), (47, (10, 0)), (47.8, (4, 0)), (49, (0, 0)), (52.4, (0, 0)), (54.6, (4, 0)), (55.6, (16, 0)), (DORME + .31, (20, 0)), (68.0, (20, 0)), (68.5, (14, 0)), (70.6, (6, 0)), (71.4, (0, -60)), (74.4, (0, -40)), (75.4, (8, 0)), (76.4, (4, 0)), (99, (4, 0))]
mel.inclina = [(0, 7), (2, -4), (4, 9), (7.4, 0), (11, 0), (12.6, -7), (14.4, 5), (17, 9), (19.6, -6), (24, 8), (26.4, -8), (28.6, 6), (30.4, -8), (36.0, 10), (37.8, -10), (38.5, 0), (40, 6), (42.2, 0), (47.8, -8), (50.2, 6), (52.6, 4), (55.4, 12), (DORME + .31, -24), (68.2, -24), (68.9, -10), (71, 0), (75.6, 8), (78, -9), (99, -9)]
GESTOS.update(pa_alta=lambda t: ([-165 + 4 * S(t * 9), 10, -8], [-165 + 4 * S(t * 9 + 1), -10, 8]), pa_golpe=lambda t: ([-175 + 118 * suave(t, 0, .13) + 10 * S(t * 30) * math.exp(-t * 7), 14 - 40 * suave(t, 0, .13), 0], [-175 + 118 * suave(t, 0, .13), -14, 0]), pa_ombro=lambda t: ([-100, -10, 0], [-8, 0, -8]), pa_colo=lambda t: ([-48, -36, 0], [-48, 36, 0]), pa_chao=lambda t: ([-34, 0, 12], [-10, 0, -8]), constroi=lambda t: ([-96 - 40 * S(t * 13), 0, 0], [-96 - 40 * S(t * 13 + 2.4), 0, 0]),
              mostra=lambda t: ([-60, -20, 0], [-92 + 4 * S(t * 6), 40, 0]), joga_arm=lambda t: ([-40 - 95 * suave(t, .1, .4) + 60 * suave(t, .5, .9), 0, 6], [-40 - 95 * suave(t, .1, .4) + 60 * suave(t, .5, .9), 0, -6]), agarra=lambda t: ([-150 + 8 * S(t * 21), -20, 0], [-150 + 8 * S(t * 23), 20, 0]), ameaca=lambda t: ([-88 + 10 * S(t * 9), -14, 0], [-14, 0, -14]), abraca_g=lambda t: ([-20, 0, 6], [-120, 60, 20]), espreg=lambda t: ([-150, 0, 14], [-150, 0, -14]), tapa=lambda t: ([-122 + 3 * S(t * 10), -28, 0], [-122 + 3 * S(t * 10 + 1), 28, 0]))
mel.gestos = [(-.5, 6.9, 'pa_chao'), (7.2, PA - .02, 'pa_alta'), (PA, 9.4, 'pa_golpe'), (10.8, 13.4, 'cintura'), (13.6, 14.7, 'cruza'), (15.5, 16.8, 'constroi'), (17.0, 19.7, 'cintura'), (20.8, 22.8, 'constroi'), (24.0, 26.4, 'cintura'), (26.5, 28.8, 'abraca_g'), (ARM - .2, 31.0, 'joga_arm'), (31.0, 35.6, 'costas'), (35.8, 38.1, 'tapa'), (38.3, 41.6, 'cintura'), (42.0, 42.7, 'grita'), (42.8, 46.9, 'agarra'), (47.7, 50.4, 'ameaca'), (52.0, DORME + .3, 'pa_colo'), (DORME + .3, 70.8, 'pa_colo'), (75.4, 76.6, 'dedinhos'), (76.8, 78.0, 'aponta'), (78.0, 99, 'dedinhos')]
mel.bravo = [(0, .5), (7.2, .6), (PA, 1), (9.4, .3), (11, .9), (14.6, .7), (17, .1), (30.4, .3), (33.5, 0), (38.3, .4), (41.6, 0), (47.7, 1), (50.4, .5), (52, .2), (68.3, 0), (68.6, 1), (71, .6), (75, 0)]; mel.espanto = [(0, .6), (3, .3), (10.6, .1), (33.6, .1), (34.6, .9), (36, .5), (38.2, 0), (41.4, .1), (41.7, 1), (45.5, .7), (47.6, 0), (71.0, .2), (BUM, 1), (74.6, .4), (75.6, .5), (77, .1)]; mel.triste = [(0, 0), (35.8, 0), (36.2, .6), (38, .1), (47, .5), (47.7, 0), (52.4, .4), (56, .5), (75.2, .5), (77, .2)]
mel.cor = [(0, 0), (30, .05), (31.4, .45), (33.6, .5), (34.8, .95), (38, 1), (39.4, .35), (47.4, .5), (50.2, .75), (53, .5), (60, .4), (74.6, .3), (75.6, .95), (99, 1)]; mel.folego = [(0, .7), (7, 1.6), (12, 1.5), (17, 2.4), (22, 2.2), (30, 1), (42, 3), (48, 1.8), (52, .8), (60, .55), (70, 1.2)]
mel.feliz = [(12.4, 12.6), (18.4, 19.6), (28.0, 28.9), (37.1, 37.9), (39.7, 40.5), (42.9, 44.6), (55.2, 55.9), (56.2, 68.3), (77.6, 99)]; mel.sem_piscar = [(0, 2.9), (68.5, 70.5)]; mel.pulos = [(17.05, 17.4, .09, 1), (11.25, 11.55, .06, 1), (38.5, 38.8, .06, 1), (42.0, 42.2, .22, 1)]
PA_ON = [(0, 10.7), (51.6, 74.7)]
def mel_extra(t, k, r):
    tem = any(a <= t < b for a, b in PA_ON); r['pecas']['cabo'] = E(1, rx=18 if t < 7.2 else 0) if tem else NADA; r['pecas']['lamina'] = E(1) if tem else NADA; r['pecas']['lenco'] = r['pecas']['ponta'] = E(1) if not DORME + .3 <= t < 75.2 else NADA
    if t < 9.6: r['tomba'] = [ch(t, (0, 20), (6.9, 20), (7.4, 4), (PA - .02, -4), (PA + .13, 26), (9.0, 10), (9.6, 0)), 0, 0, 0, 0, 0]
    if 52.0 <= t < 74.7: u = suave(t, 52.0, 52.4) * (1 - suave(t, 74.4, 74.7)); r['pernas'] = [-86 * u, -86 * u]
    if 42.7 <= t < 47: r['pernas'] = [-60, -70]
    if 47.6 < t < 50.5: r['tomba'] = [14 * suave(t, 47.6, 48) * (1 - suave(t, 50, 50.5)), 0, 0, 0, 0, 0]
    if 68.45 <= t < 70.6: r['pecas']['fechD'], r['pecas']['fechE'] = E(1), NADA; c = r['pecas']; c['corF'] = E(1, sx=.005)
mel.extra = mel_extra; mel.andar = True
for q in (('excl', .15, 1.7), ('veia', 11.3, 14.4), ('gota', 21.5, 22.7), ('excl', 41.6, 43.2), ('gota', 43.3, 46), ('veia', 47.8, 50.2), ('veia', 68.7, 70.4), ('cora', 77.4, 79.3, .30, 1.86), ('cora', 27.2, 28.6)): ep.simbolo('mel', *q)
# ---------------- o Juca
ju = ep.ator('juca', bonecos.juca_novo(SA, RAIZ / 'cenas/poderes/juca-skin.png'), fase=.5); ju.vivo = [(TOC - .2, 78)]
ju.onde = [(0, (2.5, -1, 11.0)), (TOC + .3, (2.5, -1, 10.62)), (TOC + .8, (2.5, .10, 10.62)), (70.9, (2.5, .10, 10.62)), (71.15, (2.5, .02, 11.2)), (72.4, (4.2, 0, 17)), (76, (2.0, 0, 33)), (99, (2.0, 0, 33))]; ju.giro = [(0, 180), (70.9, 180), (71.2, 0), (99, 0)]; ju.inclina = [(0, 8), (64, -9), (65.4, 9), (67, 0), (99, 0)]; ju.espanto = [(0, .7), (68, .5), (70, 1), (99, 1)]; ju.feliz = [(66.8, 68.0)]; ju.gestos = [(71.0, 78, 'grita')]; ju.pulos = [(63.0, 67.2, .07, 9)]; ju.olha = [(0, (0, 0)), (69, (0, 24)), (70.4, (0, 26)), (71, (0, 0))]
ep.simbolo('juca', 'excl', 70.35, 71.0)
# ---------------- o Roberto (golem de ferro)
def golem():
    t = bonecos.Tela(61); im = bonecos.do_jogo('iron_golem/iron_golem'); t.im.paste(im, (0, 128)); Y = 128; c = bonecos.caixa
    c(t, 'cab', 'corpo', (0, Y), (-4, -12, -5.5), (8, 10, 8), (0, -7, -2)); c(t, 'nariz', 'cab', (24, Y), (-1, -5, -7.5), (2, 4, 2)); c(t, 'tronco', 'corpo', (0, Y + 40), (-9, -2, -6), (18, 12, 11), (0, -7, 0)); c(t, 'quadril', 'corpo', (0, Y + 70), (-4.5, 10, -3), (9, 5, 6), (0, -7, 0)); t.pecas[-1]['infla'] = .5
    c(t, 'bd', 'corpo', (60, Y + 21), (-13, -2.5, -3), (4, 30, 6), (0, -7, 0)); c(t, 'be', 'corpo', (60, Y + 58), (9, -2.5, -3), (4, 30, 6), (0, -7, 0)); c(t, 'pd', 'corpo', (37, Y), (-3.5, -3, -3), (6, 16, 5), (-4, 11, 0)); c(t, 'pe', 'corpo', (60, Y), (-3.5, -3, -3), (6, 16, 5), (5, 11, 0))
    for n, x in (('sbD', -3.4), ('sbE', .4)): t.peca(n, 'cab', '#6b5a48', (0, -.5, -.4), (3, 1, 1), (x, -7.6, -5.5), infla=-.1)
    t.peca('caule', 'bd', '#4f9a3a', (-.5, -7, -.5), (1, 8, 1), (-11, 27, -3.6), infla=-.15); [t.peca(f'pt{i}', 'caule', '#e23b2e', (x, y, -.7), (2, 2, 1.4)) for i, (x, y) in enumerate(((-2.4, -9), (.4, -9), (-1, -10.6), (-1, -7.6)))]; t.peca('miolo', 'caule', '#ffd23a', (-.7, -8.8, -1.2), (1.4, 1.4, 1), infla=0)
    t.peca('laco', 'cab', '#ff5b8f', (-2.6, -.8, -.6), (2, 2, 1), (0, -12.2, -4)); t.peca('laco2', 'laco', '#ff5b8f', (.6, -.8, -.6), (2, 2, 1)); t.peca('laco3', 'laco', '#d93a70', (-.6, -.4, -.8), (1.2, 1.2, 1.2))
    return t.salvar(SA, 'roberto')
RB = [(0, (-2.45, 0, 3.75)), (70.7, (-2.45, 0, 3.75)), (71.3, (-1.6, 0, 5.3)), (71.9, (-.3, 0, 6.9)), (72.5, (1.2, 0, 8.4)), (BUM, (2.4, 0, 9.7)), (74.0, (3.0, 0, 14)), (78, (2.0, 0, 27)), (99, (2.0, 0, 27))]
def rob(t, k):
    if t < 22.6: return None
    v = 1 if 70.7 < t else 0; f = (t - 70.7) * 5.2; per = 34 * S(f) * v * min(1, (t - 70.7) * 3); surge = suave(t, 22.6, 22.7); ac = ch(t, (0, 0), (24.4, 0), (24.7, 1), (26.0, 1), (26.4, 0), (69.8, 0), (70.3, 1), (99, 1)); cx = ch(t, (0, 0), (24.4, 0), (24.8, 12), (26.6, 12), (27, 4), (42.8, 4), (43.2, -10), (46.5, 0), (DORME, 6), (70.0, 6), (70.4, 0)); cy = ch(t, (0, 30), (24.4, 30), (24.8, 0), (26.8, 0), (27.2, -26), (28.6, -26), (29.2, 0), (42.6, 0), (43.0, 24), (46.6, 0), (70.2, 0), (70.6, 30))
    gi = ch(t, (0, 205), (70.6, 205), (70.95, 320), (72.3, 318), (73.4, 350), (99, 0)); y = .06 * abs(S(f)) * v
    return dict(parado((vetor(t, RB)[0], -60 + y, vetor(t, RB)[2]), gi, dict(cab=E(1, rx=cx + 1.5 * S(t * 1.3), ry=cy), bd=E(1, rx=(-38 - 6 * S(t * 1.5) if t < 70.4 else -70 + 50 * S(f)) if not 42.8 < t < 46.8 else -70), be=E(1, rx=4 * S(t * 1.2) if t < 70.4 else -70 - 50 * S(f)), pd=E(1, rx=per), pe=E(1, rx=-per), sbD=E(1, rz=20 * ac, dy=.6 * ac), sbE=E(1, rz=-20 * ac, dy=.6 * ac), **{n: E(1) for n in ('caule', 'pt0', 'pt1', 'pt2', 'pt3', 'miolo')}), 0))
ep.objeto('roberto', golem(), rob)
# ---------------- o creeper de touca
CR = bonecos.creeper(SA); pinta_peca(CR, 'creeper.png', [('cilD', 'palpD', '#0c240b', (0, 1.1, -.35), (2, .7, 1), (0, 0, 0), (0, 0, 0), 0), ('cilE', 'palpE', '#0c240b', (0, 1.1, -.35), (2, .7, 1), (0, 0, 0), (0, 0, 0), 0), ('gorro', 'cara', '#4d7fe0', (-4.5, -2.4, -4.5), (9, 3, 9), (0, -7.6, 0), (0, 0, 0), .1), ('gorro2', 'gorro', '#3f6fd0', (-3, -3, -3), (6, 3, 6), (0, -2.2, .4), (-14, 0, 8), 0), ('gorro3', 'gorro2', '#4d7fe0', (-1.5, -3.4, -1.5), (3, 4, 3), (0, -2.6, .3), (-26, 0, 22), 0), ('pompom', 'gorro3', '#ffffff', (-1.5, -2.2, -1.5), (3, 3, 3), (0, -3.6, 0), (0, 0, 0), 0), ('barra', 'gorro', '#f4f6ff', (-5, -.6, -5), (10, 2, 10), (0, .6, 0), (0, 0, 0), 0)])
GOR = ('gorro', 'gorro2', 'gorro3', 'pompom', 'barra'); OCU = [a + b for a in ('aroD', 'aroE') for b in ('', 'b', 'c', 'd')] + ['ponte']
def crp(t, k):
    if t > PA + 1.3: return None
    ab = suave(t, 6.9, 7.0) if t < 6.4 else 0; r = .5 + .5 * S(t * 2.1); pe = {**{n: NADA for n in OCU}, **{n: E(1) for n in GOR}, 'palpD': E(1), 'palpE': E(1), 'boca': E(.45 + .25 * r), 'tronco': E(1 + .02 * r), 'cara': E(1, rz=4 * S(t * 1.05))}
    if t < PA + .1: q = parado((.42, -59.30, 2.98), 180, pe); q['tomba'] = [-90, 180, 0, 0, 0, 0]; return q
    u = (t - PA - .1) / .62; pe['palpD'] = pe['palpE'] = NADA; pe['boca'] = E(1.6)
    p = [(.42 + (2.5 - .42) * u), -59.1 + 2.2 * math.sin(min(1.2, u) * 1.9) * .55 + .35 * u, 2.6 + (9.9 - 2.6) * u]; q = parado(p, 180 + 520 * u, {**pe, **({n: NADA for n in GOR} if u > .12 else {})}); q['tomba'] = [-90 - 300 * u, 0, 80 * u, 0, 0, 0]; return q
ep.objeto('creeper', CR, crp)
TO = json.loads(json.dumps(CR)); TO['pecas'] = [dict(p, pai='corpo', eixo=[0, 20, 0]) if p['nome'] == 'gorro' else p for p in CR['pecas'] if p['nome'] in GOR]
im = Image.open(SA / 'creeper.png').convert('RGBA'); im.paste((0, 0, 0, 0), (0, 0, 64, 64)); im.save(SA / 'touca.png'); TO['textura'] = 'touca.png'
def touca(t, k):
    if t < PA + .17 or t > 46.0: return None
    p = vetor(t, [(PA + .17, (.6, -58.7, 3.0)), (PA + .8, (1.0, -57.2, 3.3)), (PA + 1.45, (1.2, -59.02, 3.05)), (10.9, (1.2, -59.02, 3.05)), (11.3, (1.9, -59.1, 2.75)), (99, (1.9, -59.1, 2.75))]); u = min(1, (t - PA) / 1.45); return parado((p[0], p[1] - .1, p[2]), 200 + 700 * u, {**{n: E(1) for n in GOR}, 'gorro': E(.5, sx=.5, sz=.5)})
ep.objeto('touca', TO, touca)
# ---------------- a traça
def traca():
    t = bonecos.Tela(62); t.im.paste(bonecos.do_jogo('silverfish'), (0, 208)); Y = 208; z = -3.5
    for i, ((w, h, d), (u, v)) in enumerate(zip(((3, 2, 2), (4, 3, 2), (6, 4, 3), (3, 3, 3), (2, 2, 3), (2, 1, 2), (1, 1, 2)), ((0, 0), (0, 4), (0, 9), (0, 16), (0, 22), (11, 0), (13, 4)))): bonecos.caixa(t, f's{i}', 'corpo', (u, Y + v), (-w / 2, 0, -d / 2), (w, h, d), (0, 24 - h, z)); z += (d + ((4, 3, 2), (6, 4, 3), (3, 3, 3), (2, 2, 3), (2, 1, 2), (1, 1, 2), (0, 0, 0))[i][2]) / 2
    return t.salvar(SA, 'traca')
TP = [(TRACA, (4.2, 0, 6.2)), (TRACA + .7, (2.7, 0, 5.3)), (TRACA + .9, (2.7, 0, 5.3)), (41.9, (1.3, 0, 5.0)), (43.6, (1.7, 0, 4.2)), (45.0, (1.65, .02, 3.55)), (45.4, (1.62, .5, 3.25)), (46.5, (1.62, .98, 3.0)), (46.62, (1.65, 1.1, 3.1)), (47.2, (2.5, 1.55, 9.9)), (99, (2.5, 1, 14))]
def trc(t, k):
    if not TRACA < t < 47.3: return None
    p = vetor(t, TP); a = vetor(t + .06, TP); g = math.degrees(math.atan2(-(a[0] - p[0]), a[2] - p[2])) if math.hypot(a[0] - p[0], a[2] - p[2]) > .01 else 150; trc.g = g if t < 45 else getattr(trc, 'g', g)
    return parado((p[0], -60 + p[1], p[2]), trc.g if t < 46.5 else trc.g + (t - 46.5) * 900, {f's{i}': E(1, ry=14 * S(t * 22 - i * .9), dx=.6 * S(t * 22 - i * .9)) for i in range(7)})
ep.objeto('traca', traca(), trc)
# ---------------- a armadura com o nome
def armadura():
    t = bonecos.Tela(63); import zipfile
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as j, j.open('assets/minecraft/textures/models/armor/diamond_layer_1.png') as a: im = Image.open(a).convert('RGBA')
    Y = 208; t.im.paste(im.crop((0, 0, 64, 32)), (0, Y)); bonecos.caixa(t, 'peito', 'corpo', (16, Y + 16), (-4, -6, -2), (8, 12, 4), (0, 16, 0)); t.pecas[-1]['infla'] = .6
    for n, x, d in (('ombD', -4.6, -4), ('ombE', 4.6, 0)): bonecos.caixa(t, n, 'peito', (40, Y + 16), (d, 0, -2), (4, 12, 4), (x, -6, 0)); t.pecas[-1]['infla'] = .5
    v = t.salvar(SA, 'armadura'); f = lambda n: ImageFont.truetype(str(RAIZ / 'ferramentas/fontes/Poppins-ExtraBold.ttf'), n); g = Image.new('RGBA', (640, 560)); d = ImageDraw.Draw(g); d.text((320, 130), 'SHED', font=f(210), fill='#0f3f55', anchor='mm', stroke_width=10, stroke_fill='#d8fbff')
    co = [(1, 0), (2, 0), (5, 0), (6, 0)] + [(x, 1) for x in range(8)] + [(x, 2) for x in range(8)] + [(x, 3) for x in range(1, 7)] + [(x, 4) for x in range(2, 6)] + [(3, 5), (4, 5)]
    for x, y in co: d.rectangle((192 + x * 32, 290 + y * 32, 223 + x * 32, 321 + y * 32), fill='#ff4f86' if (x + y) % 3 else '#ff6d9b')
    r = random.Random(3)
    for i in range(7): y = 300 + i * 27; d.line((176 + r.randint(-10, 14), y + r.randint(-6, 26), 460 + r.randint(-14, 10), y + r.randint(-20, 14)), fill='#1c2b33', width=9)
    g.save(SA / 'nome.png'); bonecos.colar(v, 'nome', 'nome.png', -3.9, -5.6, 7.8, 6.9, -2.75, 'peito'); return v
def arm(t, k):
    if t < ARM + .1 or t > 47.0: return None
    p = vetor(t, [(ARM + .1, (1.05, -58.9, 3.9)), (ARM + .4, (1.1, -57.9, 3.5)), (ARM + .75, (1.2, -59.05, 2.98)), (LE + .1, (1.2, -59.05, 2.98)), (LE + .7, (1.2, -58.92, 3.0)), (35.4, (1.2, -58.92, 3.0)), (36.1, (1.2, -59.1, 2.98)), (44.6, (1.2, -59.1, 2.98)), (45.1, (1.75, -59.35, 2.8)), (99, (1.75, -59.35, 2.8))]); vira = ch(t, (0, 180), (33.0, 180), (33.8, 0)); ab = ch(t, (0, 0), (LE + .1, 0), (LE + .7, 1), (35.4, 1), (36.1, 0))
    v = t - ARM - .1; q = parado((p[0], p[1] - .55, p[2]), 180, dict(peito=E(1, rx=(-62 + 6 * ab if v > .65 else -62 - 360 * (1 - v / .65)) * 1, ry=vira), ombD=E(.55), ombE=E(.55), nome=[0, 0, 0, 0, 0, 0, 1 if vira < 90 else .005, 1, 1])); return q
ep.objeto('armadura', armadura(), arm)
# ---------------- o lenço por cima do Shed e os móveis
def tecido(nome, item, cx):
    ep.objeto(nome, bonecos.item_solto(SA, nome, 'minecraft:' + item), lambda t, k: (lambda l: parado((0, -60, 0), 0, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c_, *r) for i, (x, y, z, a, b, c_, *r) in enumerate(l)}) if l else None)(cx(t)))
tecido('lencol', 'orange_wool', lambda t: (lambda s_: [(1.2, .885 + .05 * s_, 2.72 + .5 * s_, .66, .045, .34, -5), (1.2, .875 + .09 * s_, 3.02 + .5 * s_, .62, .045, .32, 7), (.86, .80 + .05 * s_, 2.86 + .5 * s_, .045, .2, .62, 0, 6, -24), (1.54, .80 + .05 * s_, 2.86 + .5 * s_, .045, .2, .62, 0, -6, 24), (1.2, .865 + .05 * s_, 2.46 + .5 * s_, .68, .045, .30, -9), (1.2, .70 + .1 * s_, 2.315 + .5 * s_, .70, .42, .045, 12), (1.2, .72 + .1 * s_, 3.33 + .5 * s_, .66, .32, .045, -8), (.98, .50 + .1 * s_, 3.37 + .5 * s_, .12, .10, .04, -8), (1.24, .50 + .1 * s_, 3.37 + .5 * s_, .12, .12, .04, -8), (1.46, .50 + .1 * s_, 3.37 + .5 * s_, .10, .09, .04, -8)])(suave(t, 74.9, 75.3)) if DORME + .4 < t < 75.3 else [])
resp = lambda t: .012 * S(t * 2.1)
tecido('colchao', 'white_wool', lambda t: [(1.0, .38, 2.12, 2.0, .28, 2.2), (.45, .60, 1.33, .82, .16, .5), (1.5, .60, 1.33, .82, .16, .5)])
tecido('coberta', 'red_wool', lambda t: [(1.0, .54, 2.62, 2.06, .09, 1.3), (1.0, .36, 3.24, 2.06, .40, .06)] + ([(.42, .70 + resp(t), 2.50, .90, .36 + 2 * resp(t), 1.36), (.42, .78, 2.98, .72, .66, .56)] if t < PA + .1 else [(.42, .60, 2.5, .8, .10, 1.2, 0, 14)]))
tecido('estrado', 'dark_oak_planks', lambda t: [(1.0, .14, 2.1, 2.1, .24, 2.3), (1.0, .55, 1.04, 2.1, 1.1, .1)])
# ---------------- o corpo de quem filma
def parte(nome, cortes):
    t = bonecos.Tela(47); im = Image.open(SKIN).convert('RGBA'); [t.im.paste(im.crop(c), c[:2]) for c in cortes]; return t.salvar(SA, nome)
CORPO = parte('eu_corpo', ((16, 16, 40, 32), (16, 32, 40, 48), (40, 16, 56, 32), (40, 32, 56, 48), (32, 48, 48, 64), (48, 48, 64, 64))); PERNAS = parte('eu_pernas', ((0, 16, 16, 32), (0, 32, 16, 48), (16, 48, 32, 64), (0, 48, 16, 64)))
BR = dict(solto=lambda t: ([-30, 0, 4], [-30, 0, -4]), susto=lambda t: ([-98 + 4 * S(t * 23), -10, 0], [-98 + 4 * S(t * 25), 10, 0]), touca=lambda t: ([-52 + 2 * S(t * 3), -20, 0], [-52 + 2 * S(t * 3 + 1), 20, 0]), aponta=lambda t: ([-86 + 3 * S(t * 5), -6 + 2 * S(t * 3), 0], [-30, 0, -4]), aponta3=lambda t: ([-84 + 7 * abs(S((t) * 8)), 14, 0], [-30, 0, -4]), rende=lambda t: ([-108 + 3 * S(t * 7), 2, 8], [-108 + 3 * S(t * 7 + 1), -2, -8]), pega_arm=lambda t: ([-58 + 2 * S(t * 2), -22, 0], [-58 + 2 * S(t * 2 + 1), 22, 0]), apanha=lambda t: ([-30, 0, 4], [-30 - 32 * suave(t, 0, .5), 0, -4]), solta=lambda t: ([-30, 0, 4], [-62 - 60 * suave(t, .1, .3), 4, 0]), lenco=lambda t: ([-50 + 3 * S(t * 4), -14, 0], [-30, 0, -4]))
BG = [(.3, 2.8, 'susto'), (PA + .02, PA + .9, 'susto'), (PA + 1.3, 11.3, 'touca'), (13.8, 15.0, 'aponta'), (19.5, 20.6, 'aponta3'), (24.5, 26.4, 'rende'), (ARM + .4, 31.6, 'rende'), (LE, 35.7, 'pega_arm'), (42.2, 43.4, 'rende'), (44.9, 46.4, 'apanha'), (46.4, 47.1, 'solta'), (47.8, 50.2, 'rende'), (59.0, 60.2, 'lenco'), (71.2, 72.8, 'rende'), (BUM, 74.4, 'susto')]
def bracos_eu(t):
    d, e = BR['solto'](t); d, e = list(d), list(e)
    for a, b, n in BG:
        w = suave(t, a - .16, a + .22) * (1 - suave(t, b - .1, b + .28))
        if w > .001: p, q = BR[n](t - a); d = [x + (y - x) * w for x, y in zip(d, p)]; e = [x + (y - x) * w for x, y in zip(e, q)]
    return d, e
desvio = lambda g: (g + 180) % 360 - 180
def corpo(t, k):
    c = ep.camera(t, k)[0]; g = .55 * desvio(c[3]); d, e = bracos_eu(t); a = math.radians(g); r = -.17; y = c[1] + 1.62 - 1.80; f = -.35 * c[4] * 0
    return dict(p=[c[0] - math.sin(a) * r, y, c[2] + math.cos(a) * r], giro=g, cabeca=Z9, direito=d, esquerdo=e, pernas=[0, 0], brilho=0, pecas={}, respira=ar(t / 3.4))
ep.objeto('eu_corpo', CORPO, corpo)
ep.objeto('eu_pernas', PERNAS, lambda t, k: dict(parado((1.2, -60.02, 2.52), 0), pernas=[-88 + 2.5 * S(t * 1.1) - 4 * suave(t, .3, .5) * (1 - suave(t, 2.5, 3)), -88 - 2.5 * S(t * 1.1 + 1)]))
# ---------------- o quarto
m = Mundo(61, 6500); F, B_ = m.F, m.B; m.volta(0, 20); F(-16, -60, -12, 18, -40, 40, 'air'); F(-16, -61, -12, 18, -61, 40, 'grass_block')
F(-4, -61, 0, 5, -61, 10, 'oak_planks'); F(-4, -60, 0, 5, -56, 10, 'oak_planks hollow'); F(-3, -60, 1, 4, -57, 9, 'air'); F(-4, -56, 0, 5, -56, 10, 'oak_planks')
for x, z in ((-4, 0), (5, 0), (-4, 10), (5, 10)): F(x, -60, z, x, -56, z, 'stripped_oak_log')
[F(x, -60, 10, x, -57, 10, 'stripped_oak_log') for x in (0, 4)]; [F(5, -60, z, 5, -57, z, 'stripped_oak_log') for z in (3, 7)]; [F(-3, -57, z, 4, -57, z, 'stripped_oak_log[axis=x]') for z in (4, 8)]; F(-4, -61, 0, 5, -61, 10, 'spruce_planks'); F(-3, -61, 1, 4, -61, 9, 'birch_planks')
F(1, -59, 10, 3, -57, 10, 'glass_pane[east=true,west=true]'); F(5, -59, 4, 5, -57, 6, 'glass_pane[north=true,south=true]'); B_(-2, -60, 10, 'oak_door[facing=south,half=lower]'); B_(-2, -59, 10, 'oak_door[facing=south,half=upper]')
F(-1, -60, 4, 3, -60, 7, 'orange_carpet'); F(0, -60, 5, 2, -60, 6, 'white_carpet'); F(-3, -60, 6, -3, -59, 8, 'bookshelf'); B_(-3, -58, 7, 'potted_blue_orchid'); B_(-3, -58, 6, 'lantern'); B_(4, -60, 9, 'barrel[facing=up]'); B_(4, -59, 9, 'potted_red_tulip'); B_(4, -60, 3, 'crafting_table'); B_(4, -59, 3, 'potted_oxeye_daisy'); B_(4, -60, 2, 'chest[facing=west]') if False else B_(4, -60, 2, 'barrel[facing=up]'); B_(4, -59, 2, 'lantern'); B_(-3, -60, 1, 'bookshelf'); B_(-3, -59, 1, 'potted_fern'); B_(4, -60, 7, 'jukebox'); B_(4, -59, 7, 'potted_cornflower')
B_(1, -57, 6, 'lantern[hanging=true]'); B_(2, -60, 9, 'flowering_azalea') if False else None; B_(0, -60, 9, 'potted_azalea_bush'); B_(1, -60, 9, 'cauldron') if False else None
m.flores(lambda x, z: z < 12, 1500, 24, 1, 24); m.floresta(lambda x, z: -14 < x < 17 and -10 < z < 30, 230, 14, 56, 1, 14)
for x, z, a in ((-6, 17, 'cherry'), (-10, 24, 'cherry'), (-1, 34, 'oak'), (-3, 31, 'birch'), (12, -2, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {z}')
F(-3, -60, 1, 4, -58, 3, 'air'); [B_(*q) for q in ((4, -60, 3, 'crafting_table'), (4, -59, 3, 'potted_oxeye_daisy'), (4, -60, 2, 'barrel[facing=up]'), (4, -59, 2, 'lantern'), (-3, -60, 1, 'bookshelf'), (-3, -59, 1, 'potted_fern'))]
ep.cenario = m.fim()
bl = lambda t, x, y, z, b: ep.ev(t, f'bloco {x} {y} {z} {b}')
# janela estoura, portas de ferro, pedra na janela, muralha
for x in (1, 2, 3):
    for y in (-59, -58, -57): bl(PA + .72, x, y, 10, 'air')
ep.ev(PA + .72, *[f'particula item_snowball {ep.r.uniform(2, 4):.2f} {ep.r.uniform(-59, -57):.2f} {ep.r.uniform(9.4, 9.9):.2f} {ep.r.uniform(-.12, .12):.2f} {ep.r.uniform(0, .16):.2f} {ep.r.uniform(-.2, .1):.2f}' for _ in range(34)])
for i, x in enumerate((-2, -1, -3)):
    t = PORTA + .35 * i; bl(t, x, -60, 10, 'iron_door[facing=south,half=lower]'); bl(t, x, -59, 10, 'iron_door[facing=south,half=upper]'); bl(t, x, -58, 10, 'iron_block'); ep.fumaca(t, x + .5, -59, 9.6, 14, 'poof', .5)
for i, (x, y, b) in enumerate(((3, -59, 'cobblestone'), (1, -59, 'stone_bricks'), (2, -59, 'air'), (3, -58, 'stone_bricks'), (1, -58, 'cobblestone'), (2, -58, 'cobblestone'), (3, -57, 'cobblestone'), (2, -57, 'stone_bricks'), (1, -57, 'cobblestone'))): bl(JAN + .16 * i, x, y, 10, b); ep.fumaca(JAN + .16 * i, x + .5, y + .5, 9.7, 5, 'poof', .4)
for y in (-59, -58, -57):
    for z in (4, 5, 6): bl(JAN + 1.45, 5, y, z, 'iron_bars[north=true,south=true]')
for q in ((-1, -57, 9), (1, -57, 9), (3, -57, 9)): bl(JAN + 1.4, *q, 'chain[axis=y]')
ep.fumaca(22.65, -2.4, -58.8, 3.75, 30, 'cloud', .9)
# o Roberto leva a parede: o buraco fica no formato dele
HO = [(x, y) for x in (1, 2, 3) for y in (-60, -59, -58, -57)]
for x, y in HO: bl(BUM, x, y, 10, 'air')
bl(BUM, 3, -57, 9, 'air')
ep.ev(BUM, *[f'particula {q} {ep.r.uniform(1, 4):.2f} {ep.r.uniform(-60, -56.6):.2f} {ep.r.uniform(8.6, 10.6):.2f} {ep.r.uniform(-.12, .12):.2f} {ep.r.uniform(0, .14):.2f} {ep.r.uniform(-.22, .1):.2f}' for q in ['poof'] * 46 + ['large_smoke'] * 8 + ['cloud'] * 30])
g_ = random.Random(9); PED = [(g_.uniform(1, 4), g_.uniform(.3, 3), g_.uniform(-2.6, 2.6), g_.uniform(1.5, 5), g_.uniform(-6.0, -1.0), g_.uniform(.25, .62), g_.uniform(-400, 400)) for _ in range(26)]
def pedras(a, z):
    def f(t, k):
        v = t - BUM
        if not 0 <= v < 5: return None
        pe = {}
        for i, (x, y, vx, vy, vz, s, w) in enumerate(PED[a:z]):
            h = y + vy * v - 9 * v * v; tq = (vy + math.sqrt(vy * vy + 36 * (y - s * .5))) / 18; q = min(v, tq); h = max(s * .5, h) + (.25 * abs(S((v - tq) * 9)) * math.exp(-(v - tq) * 5) if v > tq else 0); zz = 9.7 + vz * q * .8; xx = x + vx * q * .7
            pe[f'g{i}'] = peca_em(min(4.6, max(-3, xx)), h, max(4.4, zz), 2 * s, 2 * s, 2 * s, w * q, w * q * .7, 0)
        return parado((0, -60, 0), 0, pe)
    return f
ep.objeto('ped1', bonecos.item_solto(SA, 'ped1', 'minecraft:cobblestone'), pedras(0, 14)); ep.objeto('ped2', bonecos.item_solto(SA, 'ped2', 'minecraft:oak_planks'), pedras(14, 26))
for a, x, y, z in ((PA + .02, .7, -59.2, 2.9), (ARM + .75, 1.2, -59.0, 3.0), (70.95, 2.5, -59, 11)): ep.fumaca(a, x, y, z, 10, 'poof', .35)
for i in range(7): ep.ev(60.4 + i * .45, f'particula heart {-1.4 + (-1) ** i * .3:.2f} {-58.1 + .05 * i:.2f} 3.6 0 0 0')
for i in range(8): ep.ev(77.4 + i * .22, f'particula heart {1.0 + (-1) ** i * ep.r.uniform(.4, .6):.2f} {-58.6 + .1 * i:.2f} 3.7 0 0 0')
for i in range(26): ep.ev(i * 3 + .1, *[f'particula white_ash {ep.r.uniform(-1, 4):.2f} {ep.r.uniform(-59.4, -57.2):.2f} {ep.r.uniform(4, 9):.2f} 0 0 0' for _ in range(4)])
# ---------------- luz (lida pelo Blender)
SOLD = (.55, .45, .70); LAMP = [((-2.5, -57.6, 6.5), 1.5), ((4.5, -58.6, 2.5), 1.5), ((1.5, -56.75, 6.5), 1.7)]
dia = dict(sol=4.3, cor=(1.0, .91, .74), ceu=(2.3, 2.25, 2.2), topo=(.16, .42, .95), baixo=(.62, .82, 1.0), lamp=.55); noite = dict(sol=.16, cor=(.55, .70, 1), ceu=(.030, .045, .12), topo=(.004, .008, .045), baixo=(.02, .035, .12), lamp=.85, ganho=.60); manha = dict(sol=4.4, cor=(1.0, .85, .62), ceu=(2.4, 2.15, 1.95), topo=(.25, .45, .92), baixo=(1.0, .80, .62), lamp=.5)
cfg = dict(sala=[-3, -60, 1, 5, -56, 10], sol=SOLD, lampadas=LAMP, estados=[dict(dia, t=1), dict(dia, t=9.5), dict(dia, t=30), dict(noite, t=54), dict(manha, t=60), dict(manha, t=76)], pesos=[(0, [1, 0, 0, 0, 0, 0]), (PA + .7, [1, 0, 0, 0, 0, 0]), (PA + .75, [0, 1, 0, 0, 0, 0]), (JAN + .2, [0, 1, 0, 0, 0, 0]), (JAN + 1.1, [0, 0, 1, 0, 0, 0]), (NOITE, [0, 0, 1, 0, 0, 0]), (NOITE + 1.6, [0, 0, 0, 1, 0, 0]), (DORME + .5, [0, 0, 0, 1, 0, 0]), (DORME + .55, [0, 0, 0, 0, 1, 0]), (BUM, [0, 0, 0, 0, 1, 0]), (BUM + .03, [0, 0, 0, 0, 0, 1])],
           raios=[dict(a=[1, -59, 10], b=[4, -56, 10], comp=9, janelas=[(0, JAN + .4)]), dict(a=[5, -59, 4], b=[5, -56, 7], comp=8, janelas=[(0, NOITE + .4), (DORME, 99)]), dict(a=[1, -60, 10], b=[4, -57, 10], comp=10, janelas=[(BUM + .1, 99)])])
(SA / 'luz.json').write_text(json.dumps(cfg))
(SA / 'palpebra.json').write_text(json.dumps([(0, .5), (.32, .12), (.5, .3), (.75, 0), (55.6, 0), (56.1, .55), (56.5, .2), (DORME, 1), (ACORDA - .15, 1), (ACORDA + .25, .35), (ACORDA + .45, .7), (ACORDA + 1.0, 0)]))
ep.camadas = dict(cor='eq=gamma=1.04:saturation=1.06:contrast=1.03', brilho=.42, linhas=[[PA, PA + .45], [42.1, 42.8], [BUM, BUM + .5], [24.5, 24.9]])
# ---------------- som
ambiente(som); j = som.do_jogo
som.corda(0, 3.0, [nota(q - 12) for q in (0, 1, 6)], .07, .2, 1000); som.batida(.05, .8, 50, 1.0); [som.tambor(t, .22, 60) for t in (.5, 1.1, 1.7, 2.3)]
for t in (3.6, 5.4): j('random/breath', t, .02, .5) if False else None
som.sino(3.75, (1100,), .035, 9); [som.pizz(3.9 + i * .34, f, .04) for i, f in enumerate((196, 185, 175, 165, 196, 185, 175, 165))]; vupt(som, 7.2, .05); vupt(som, PA - .1, .09); j('entity/player/attack/strong1', PA, .24); som.batida(PA, 1.2, 55, .9); j('random/anvil_land', PA, .10, .7); j('mob/creeper/say1', PA + .1, .14); vupt(som, PA + .15, .06, 300, 1800, .5); j('random/glass1', PA + .72, .24); j('random/glass2', PA + .78, .18); j('dig/cloth1', PA + 1.45, .12)
[som.sino(t, (1500,), .02, 9) for t in (9.4, 9.7)]; alegre(som, 11.0, 23.0, .042, .25, 262, .16)
for i in range(3): j('random/anvil_land', PORTA + .35 * i, .13); j('random/door_close', PORTA + .35 * i, .14); som.tambor(PORTA + .35 * i, .3, 70)
for i in range(4): j('dig/stone' + str(1 + i), JAN + .3 * i, .22)
j('random/anvil_land', JAN + 1.3, .08); som.corda(23.2, 3.2, [nota(q - 24) for q in (0, 1, 7)], .10, .8, 700); som.batida(24.2, 1.0, 40, 1.4); j('mob/irongolem/repair', 24.4, .06) if False else None; som.sino(26.6, (880, 1320), .035, 7); alegre(som, 26.7, 29.9, .04)
vupt(som, ARM + .1, .05, 300, 1600, .5); j('item/armor/equip_diamond1', ARM + .75, .16); doce(som, 31.5, 38.2, .034); [som.sino(34.0 + i * .1, (nota(q + 24),), .04, 4) for i, q in enumerate((0, 4, 7, 12))]; alegre(som, 38.4, 40.5, .045)
for i in range(9): j('mob/silverfish/step' + str(1 + i % 4), TRACA + .1 + i * .16, .10)
j('mob/silverfish/say1', 41.4, .10); som.batida(42.05, .8, 50, .8); [som.pizz(42.1 + i * .11, 520 + 70 * (i % 4), .05) for i in range(20)]; j('dig/stone2', 42.86, .12); som.tambor(47.6, .3, 60); vupt(som, 46.5, .05); j('mob/silverfish/say2', 46.6, .08); som.corda(47.6, 2.7, [nota(q - 12) for q in (0, 3, 6)], .05, .5, 900)
for i in range(16): som.sino(51.2 + i * .42, (4200 + 60 * (i % 3), 4400), .006, 16)
doce(som, 51.6, 61.8, .036); [som.sino(58.8 + i * .16, (nota(q + 24),), .03, 5) for i, q in enumerate((7, 12, 16, 19))]
for t in (TOC, TOC + .25, TOC + .5): j('dig/wood1', t, .22); som.batida(t, .3, 95, .3)
alegre(som, 63.0, 67.2, .05, .2, 330); [som.tambor(t, .3, 60) for t in (68.6, 69.3)]; som.corda(68.2, 2.4, [nota(q - 24) for q in (0, 1, 6)], .11, .9, 700); som.batida(69.95, 1.0, 40, 1.0); j('mob/irongolem/throw', 70.4, .18)
for t in (70.75, 71.35, 71.95, 72.5): som.batida(t, 1.0, 38, .8); j('mob/irongolem/walk' + str(1 + int(t * 3) % 4), t, .2)
[som.pizz(71.0 + i * .1, 392 + 50 * (i % 5), .05) for i in range(18)]; j('random/explode1', BUM, .22); som.batida(BUM, 1.6, 34, 1.8); j('dig/stone3', BUM + .1, .2); j('dig/wood2', BUM + .3, .16); j('dig/stone1', BUM + .7, .08); alegre(som, 75.2, 79.2, .046); som.sino(77.5, (1046, 1568), .04, 4)
[som.pizz(9.9 + i * .22, f, .045) for i, f in enumerate((262, 294, 330, 294, 349))]; [som.pizz(43.9 + i * .28, f, .055) for i, f in enumerate((330, 294, 262, 294, 330, 392, 349, 330, 294))]; som.tambor(45.4, .16, 90)
# legenda: a Mel e o Juca, palavra por palavra; o Shed, a frase inteira
P_ = {a: json.loads((ep.V / f'{a}.json').read_text()) for a in 'mej'}; pal = []
for q, t, a, de, ate, *_ in FALAS:
    ws = [[w.replace('...Veio', 'Veio').replace('...Roberto.', 'ROBERTO...'), t + x - de, t + min(y, ate) - de] for w, x, y in P_[a] if de - .05 <= x < ate]
    if q == 'eu': pal += [(q, x, y, f) for x, y, f in legenda.pedacos(ws)]; continue
    j_ = []
    for w, x, y in ws:
        if j_ and (len(j_[-1][0]) == 1 or j_[-1][2] - j_[-1][1] < .12 and j_[-1][0][-1] not in '.!?,'): j_[-1] = [j_[-1][0] + ' ' + w, j_[-1][1], y]
        else: j_.append([w, x, y])
    for i, (w, x, y) in enumerate(j_): pal.append((q, max(0, x), j_[i + 1][1] if i + 1 < len(j_) and j_[i + 1][1] - y < .5 else min(y + .18, ep.dur), w))
legenda.escrever(SA, pal, {q: CORES.get(q) for q in ('mel', 'eu', 'juca')}); ep.grava('', eco=.18)
