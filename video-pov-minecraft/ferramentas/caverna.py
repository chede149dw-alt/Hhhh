#!/usr/bin/env python3
"""Esse cara joga há 5 anos? Você e o Juca cercados numa caverna; o Juca não acha a espada e o Creeper para a luta para arrumar o inventário dele.

Uso: python3 ferramentas/caverna.py <pasta de saída>
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from estudio import *
import bonecos
RAIZ = Path(__file__).resolve().parent.parent; V = RAIZ / 'cenas/caverna/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
DUR = 82.9; N = int(DUR * QPS); rnd = random.Random(12); som = Som(DUR)
# marcos
PUXA, FLOR, FRANGO, ABRE, CAFE, VOLTA_INV, FECHA, CORRE, LUGAR, SACA, TIRO, PERG = 14.95, 17.45, 18.9, 31.5, 43.6, 52.6, 57.55, 59.2, 60.9, 67.75, 68.95, 77.2
for q, t, a, de, ate in (('voce', .35, 'v', .05, 2.62), ('juca', 3.05, 'j', .0, 2.82), ('voce', 6.45, 'v', 3.5, 5.9), ('voce', 9.55, 'v', 6.56, 10.2), ('juca', 13.4, 'j', 4.08, 4.95), ('juca', 15.75, 'j', 5.85, 7.65), ('juca', 17.75, 'j', 8.38, 9.02), ('juca', 19.05, 'j', 9.6, 10.28),
                          ('zumbi', 20.05, 'z', .03, 3.45), ('esqueleto', 23.6, 's', .03, 3.12), ('creeper', 26.85, 'c', .25, 2.26), ('creeper', 29.1, 'c', 3.5, 5.72), ('creeper', 32.7, 'c', 6.98, 10.45), ('juca', 36.45, 'j', 10.84, 12.22), ('creeper', 38.1, 'c', 11.65, 12.7), ('juca', 39.45, 'j', 12.96, 14.26),
                          ('zumbi', 44.4, 'z', 5.1, 6.2), ('voce', 46.0, 'v', 10.68, 12.6), ('esqueleto', 48.35, 's', 4.68, 7.56), ('creeper', 53.0, 'c', 13.8, 18.12), ('juca', 57.75, 'j', 14.6, 15.9), ('creeper', 59.3, 'c', 19.02, 20.26), ('creeper', 62.95, 'c', 21.3, 24.64), ('juca', 66.45, 'j', 16.5, 17.5),
                          ('zumbi', 72.0, 'z', 7.48, 8.56), ('esqueleto', 73.25, 's', 8.7, 9.95), ('juca', 74.95, 'j', 18.1, 20.08), ('voce', 77.45, 'v', 13.13, 17.92)): som.fala(q, t, V / f'{a}.mp3', de, ate)
env, lento, ml = som.bocas(N)
baloes = [('voce', .35, 1.45, 'Juca...'), ('voce', 1.5, 2.95, 'a gente tá|cercado!'), ('juca', 3.05, 4.0, 'Relaxa.'), ('juca', 4.0, 5.9, 'Eu jogo isso há|CINCO anos.'), ('voce', 6.45, 7.75, 'Então vem,|zumbi!'), ('voce', 7.75, 8.95, 'AAAAAH!'), ('voce', 9.55, 10.45, 'Vai, Juca!'), ('voce', 10.45, 12.0, 'Seleciona logo|a espada!'), ('voce', 12.0, 13.3, 'Tá no|PRIMEIRO slot!'), ('juca', 13.4, 14.5, 'Deixa comigo!'),
          ('juca', 15.9, 17.4, 'Não, peraí,|mano...'), ('juca', 17.7, 18.75, 'Peraí...'), ('juca', 19.0, 19.95, 'PERAÍ!'), ('zumbi', 20.05, 22.15, 'É... eu bato?'), ('zumbi', 22.2, 23.55, 'Ou eu espero?'), ('esqueleto', 23.6, 25.75, 'Esse maluco joga|há CINCO anos...'), ('esqueleto', 25.75, 26.8, 'ou começou HOJE?'), ('creeper', 26.85, 28.05, 'Para, para, PARA!'), ('creeper', 28.05, 29.0, 'Para a luta!'), ('creeper', 29.1, 30.25, 'Dá licença,|filho.'), ('creeper', 30.25, 31.5, 'Abre esse|inventário.'),
          ('creeper', 32.7, 34.1, 'Meu Deus...'), ('creeper', 34.15, 36.3, 'por que você tem|CATORZE pás?'), ('juca', 36.45, 37.9, 'Vai que|quebra, né?'), ('creeper', 38.1, 39.35, 'E esse|peixe aqui?'), ('juca', 39.45, 41.1, 'Esse é o Cléber.'), ('zumbi', 44.4, 45.8, 'Ele é sempre|assim?'), ('voce', 46.0, 48.1, 'Hoje ele tá|até bem.'), ('esqueleto', 48.35, 50.3, 'Eu nem posso|tomar café...'), ('esqueleto', 50.35, 51.7, 'vaza tudo.'),
          ('creeper', 53.0, 53.75, 'Pronto!'), ('creeper', 53.75, 54.9, 'Espada no|primeiro...'), ('creeper', 54.9, 56.05, 'comida no|segundo.'), ('creeper', 56.1, 57.5, 'Que orgulho,|filho!'), ('juca', 57.75, 59.1, 'Valeu,|professor!'), ('creeper', 59.3, 60.85, 'Todo mundo|pro seu lugar!'), ('creeper', 62.95, 64.15, 'Agora sim!'), ('creeper', 64.2, 65.35, 'Primeiro slot,|filho.'), ('creeper', 65.35, 66.4, 'Podemos começar!'), ('juca', 66.45, 67.6, 'Agora vai!'),
          ('zumbi', 72.0, 73.15, 'Cara...'), ('esqueleto', 73.25, 74.85, 'Cara#@%&!'), ('juca', 74.95, 75.65, 'Ué...'), ('juca', 75.65, 77.15, 'tava no|primeiro slot!'), ('voce', 77.45, 78.85, 'E o seu|inventário?'), ('voce', 78.85, 79.7, 'Arrumado...'), ('voce', 79.7, 81.2, 'ou igual ao|do Juca?'), ('voce', 81.2, 82.9, 'Segue e comenta!')]

# ---------------------------------------------------------------- quem está onde
CASA = dict(voce=(.75, 0), juca=(-.75, 0), zumbi=(3.2, .1), esqueleto=(-3.2, .9), creeper=(-2.6, -.9)); MESA = dict(voce=(.55, -2.5), zumbi=(2.45, -2.5), esqueleto=(1.5, -1.35))
ROLO = ((0, 2.95), (LUGAR, 62.9), (69.9, 71.95))          # planos abertos: o cerco fica mais fechado para caber na tela em pé
def onde(q, t):
    c = CASA[q]
    if entre(t, *ROLO) and q not in ('voce', 'juca'):
        x, z = dict(zumbi=(2.35, .1), esqueleto=(-2.4, .9), creeper=(-1.95, -1.5))[q]; u = 1 + .22 * (1 - suave(t, 0, 2.9)); return x * u, z * u
    if entre(t, *ROLO[2:]) and q == 'voce': return 1.1, 0
    if q == 'voce': x, z = (ch(t, (0, c[0]), (7.3, c[0]), (8.8, 2.15)), .05 * suave(t, 7.3, 8.8)) if t < CAFE else (None, None)
    elif q == 'zumbi': x, z = (ch(t, (0, 4.0), (6, 3.35), (8.8, 3.2)), .1) if t < CAFE else (None, None)
    elif q == 'esqueleto': x, z = (ch(t, (0, -3.9), (6, -3.2)), .9) if t < CAFE else (None, None)
    elif q == 'creeper':
        if t < CORRE: return ch(t, (0, -3.2), (6, -2.6), (28.95, -2.6), (30.3, -1.95)), ch(t, (0, -1.2), (6, -.9), (28.95, -.9), (30.3, -.32))
        return ch(t, (CORRE + .5, -1.95), (LUGAR + .2, -2.6)), ch(t, (CORRE + .5, -.32), (LUGAR + .2, -.9))
    else: return c
    if x is not None: return x, z
    m = MESA[q]; u = suave(t, CORRE + .1, LUGAR + .25); return m[0] + (c[0] - m[0]) * u, m[1] + (c[1] - m[1]) * u
def passo(q, t): a, b = onde(q, t - .05), onde(q, t + .05); v = math.hypot(b[0] - a[0], b[1] - a[1]) / .1; v = 0 if v > 7 or entre(t, *ROLO[1:]) else v; f = math.sin(t * 12.5) * 38 * min(1, v / 1.8); return [f, -f], v
def corpo(q, t, k, giro, cab, d, es, pecas):
    x, z = onde(q, t); per, v = passo(q, t); m, l = lento[q][k], ml[q][k]; s = 'voce juca zumbi esqueleto creeper'.split().index(q) * 3
    if v > .6 and t > CORRE: a, b = onde(q, t - .05), onde(q, t + .05); giro = math.degrees(math.atan2(-(b[0] - a[0]), b[1] - a[1])) % 360; d, es = [d[0] - per[0], 0, d[2]], [es[0] - per[1], 0, es[2]]
    cab = [cab[0] + m * 7 - l * 4 + ruido(t, s + 1) * 1.6, cab[1] + ruido(t, s + 2) * 2.4 + math.sin(t * 7.2 + s) * l * 4, cab[2] + math.sin(t * 6.2 + s) * l * 3]
    return dict(p=[x, -60 + abs(math.sin(t * 12.5)) * .05 * min(1, v), z], giro=giro, cabeca=cab, direito=[d[0] - m * 5, d[1], d[2]], esquerdo=[es[0] - m * 5, es[1], es[2]], pernas=per, brilho=0, pecas=pecas)
SOCO = lambda t: abs(math.sin(t * 5)) * 4
FIM_ = (69.6, 71.6)              # todos viram devagar para o Juca
def voce(t, k):
    giro = 270 if t < 8.8 else ch(t, (8.8, 270), (9.4, 238), (13.2, 232), (13.6, 262)) if t < CAFE else ch(t, (CAFE, 236), (47.2, 236)) if t < CORRE + .1 else 270 if t < PERG else 184
    giro = giro if not FIM_[0] < t < PERG else ch(t, (FIM_[0], 270), (FIM_[1], 130))
    br = ch(t, (0, 0), (6, 0), (6.4, 1), (9.4, .9), (13.4, .6), (19, 0), (61, 0), (61.8, 1), (68.9, 1), (69, 0)); es_ = ch(t, (0, .7), (2.8, .5), (3.4, 0), (15.2, 0), (15.6, .5), (20, .3), (28, 0), (68.95, 0), (69.05, 1), (76, .7), (77.3, 0), (77.8, .4)); tr = ch(t, (0, .5), (3, .3), (6, 0), (20, 0), (20.6, .7), (27, .6), (43, 0), (46, .3), (52, .5), (59, 0))
    cab = [ch(t, (0, 4), (6, 0), (6.4, 8), (8.8, 4), (13.3, 0), (20.2, 0), (21.2, 14), (23, 6), (43.6, 2), (49.5, 2), (51.4, 34), (52.6, 30), (59.2, 0), (69, 0), (77.2, 2)), ch(t, (0, 0), (.3, -55), (2.6, -50), (3.0, 60), (5.6, 60), (6.1, 0), (9.0, 0), (9.4, -62), (13.2, -62), (13.6, -40), (20, -30), (20.6, 30), (22, -40), (23.4, 20), (26.6, -40), (CAFE - .01, -40), (CAFE, 20), (45.4, 34), (46.2, -8), (47.8, 6), (48.3, 50), (52.6, 44), (59.2, 0), (60.9, -40), (62.4, 0), (68.9, 0)), ch(t, (0, 0), (20.6, 9), (23, -6), (46, 8), (47.8, -4), (52, 0), (77.4, 9), (78.8, -8), (80, 8), (81.4, -6))]
    d = [ch(t, (0, -12), (5.95, -12), (6.15, 24), (6.5, -168), (7.3, -160), (8.8, -150), (9.05, -62), (9.3, -96), (13.4, -92), (20, -92), (21, -60), (27, -50), (28.2, -8), (CAFE - .01, -8), (CAFE, -66), (CORRE, -66), (CORRE + .3, -12), (61, -12), (61.4, -100), (62.6, -92), (69.2, -92), (70.2, -10), (77.6, -12), (77.9, -76), (79, -40), (79.8, -88), (81.0, -30), (81.3, -150), (82.9, -150)) + (SOCO(t) if 9.3 < t < 14.5 else 0) + (-26 * suave(t, 46.9, 47.5) * (1 - suave(t, 47.9, 48.3))), 0, 6 + (16 * math.sin(t * 13) if t > 81.4 else 0)]
    e = [ch(t, (0, -20), (6, -10), (9.3, -10), (9.6, -70), (10.4, -30), (10.9, -84), (11.8, -40), (12.2, -88), (13.4, -14), (20, -8), (21.4, -50), (22.6, -8), (45.9, -8), (46.3, -44), (47.4, -36), (47.9, -6), (77.8, -6), (78.8, -60), (79.6, -20), (80.0, -70), (81.2, -8)), 0, -8]
    return corpo('voce', t, k, giro, cab, d, e, rosto(t, env, ml, 'voce', k, br, es_, tr))
def juca(t, k):
    giro = ch(t, (0, 90), (28.8, 90), (29.4, 100), (LUGAR - .3, 104), (LUGAR, 90), (74.8, 90), (75.1, 128)); br = ch(t, (0, 0), (13.2, 0), (13.4, .9), (14.9, .8), (15.2, 0), (61.2, 0), (61.8, .9), (67.7, 1), (69.4, .6), (69.9, 0)); es_ = ch(t, (0, 0), (15.0, 0), (15.2, .9), (17.4, .5), (17.6, .9), (18.8, .6), (18.95, 1), (20.4, .7), (27, .3), (31, .3), (34, 0), (57.6, 0), (70.6, 0), (71.4, .6), (76.8, .5)); tr = ch(t, (0, 0), (20.4, 0), (22, .7), (31.4, .6), (36.3, .3), (41, 0), (53, 0), (56.6, .8), (59, .8), (61, 0), (70, 0), (72, .6), (77, .6))
    cab = [ch(t, (0, 0), (3, -10), (5.8, -12), (8, 4), (13.3, 2), (13.5, -6), (14.7, 0), (15.1, 26), (16.4, 10), (17.4, 4), (17.6, 26), (18.6, 14), (18.95, 0), (20.5, 10), (28.8, 6), (30.4, 4), (33, 14), (41, 10), (44, 4), (57.6, 2), (59, 14), (61, 0), (66.4, -8), (67.8, 0), (74.9, 4)), ch(t, (0, 0), (2.9, 0), (3.1, 34), (5.8, 38), (6.4, 0), (9.6, 0), (10.2, 40), (12.9, 30), (13.3, 0), (15.3, 0), (15.8, 24), (16.4, -28), (17.2, 0), (20.4, 0), (28.9, -14), (31, -18), (57.6, -10), (LUGAR, 0), (69.4, 0), (71.2, -40), (72.0, 38), (73.4, -30), (74.8, 0)), ch(t, (0, 0), (3.2, -9), (4.4, 8), (5.8, 0), (15.2, 0), (16, 10), (17.2, -8), (18, 9), (19, 0), (30, 8), (57.8, -10), (59, 6), (75, 11), (76.6, 8), (77.2, 0))]
    d = [ch(t, (0, -10), (13.3, -10), (13.45, 30), (14.6, 34), (PUXA, -58), (17.2, -50), (17.38, 20), (FLOR + .1, -56), (18.7, -50), (18.82, 20), (FRANGO + .1, -66), (20.4, -60), (27.5, -56), (28.8, -8), (36.4, -8), (36.8, -50), (37.6, -8), (57.7, -8), (58.0, -40), (59, -20), (61, -10), (66.4, -10), (66.55, 30), (SACA - .12, 36), (SACA + .06, -94), (TIRO, -92), (TIRO + .05, -128), (TIRO + .5, -92), (74.8, -90), (75.2, -72), (77.2, -70)), 0, ch(t, (0, 5), (75, 5), (75.4, 16))]
    e = [ch(t, (0, -10), (3, -10), (3.4, -64), (4.4, -40), (5, -70), (5.8, -10), (13.3, -10), (13.5, -60), (14.8, -40), (15.4, -86), (16.4, -50), (17.2, -80), (18.9, -30), (19.1, -150), (20.2, -140), (20.8, -8), (57.6, -8), (58, -120), (59, -112), (59.6, -8), (74.9, -8), (75.3, -70), (76.8, -64)), 0, -6 - ch(t, (57.6, 0), (58, -24), (59, -24), (59.6, 0))]
    p = rosto(t, env, ml, 'juca', k, br, es_, tr, fase=1.4); p.update(luzD=NADA, luzE=NADA); return corpo('juca', t, k, giro, cab, d, e, p)
def zumbi(t, k):
    giro = 90 if t < CAFE else 128 if t < CORRE + .1 else 90 if t < FIM_[0] else ch(t, (FIM_[0], 90), (FIM_[1], 96)); es_ = ch(t, (0, 0), (68.95, 0), (69.05, 1), (74, .9)); br = ch(t, (0, .8), (15, .8), (15.4, 0), (61, 0), (61.8, .8), (68.9, .8), (69, 0)); tr = ch(t, (0, 0), (15.6, 0), (20, .6), (23.5, .6), (28, .2), (60, 0))
    bra = ch(t, (0, -78), (8.7, -78), (8.95, -150), (9.15, -96), (13.6, -92), (15.0, -152), (22.0, -152), (22.4, -146), (23.4, -120), (28.3, -110), (28.8, -10), (CAFE, -10), (CAFE + .001, -66), (CORRE, -66), (CORRE + .4, -40), (61.2, -20), (61.7, -78), (69.6, -78), (71, -20))
    cab = [ch(t, (0, 0), (15, 6), (20, 4), (21, 12), (23.4, 2), (44, 0), (51.4, 30), (52.6, 28), (59, 0)) , ch(t, (0, 0), (15.2, 0), (15.8, 26), (19.8, 22), (20.2, -10), (21.9, 0), (22.3, 30), (23.4, -8), (CAFE, 10), (44.3, 24), (45.8, 28), (48.2, -46), (52.6, -44), (CORRE, 0), (68.9, 0), (FIM_[0], 0), (FIM_[1], 14)), ch(t, (0, 0), (20, 0), (20.4, 12), (22, 10), (22.4, -12), (23.4, -6), (28, 0), (44.4, 10), (46, 0), (72, 0), (72.3, 9), (73.2, 4))]
    return corpo('zumbi', t, k, giro, cab, [bra + (SOCO(t) if 9.2 < t < 14.5 else math.sin(t * 2.1) * 3) - 24 * suave(t, 45.2, 45.7) * (1 - suave(t, 46.4, 46.9)), 0, 5], [ch(t, (0, -76), (15, -70), (15.6, -20), (20.1, -20), (20.5, -60), (22, -50), (22.4, -70), (23.4, -20), (61.2, -10), (61.7, -76), (69.6, -76), (71, -14)) + math.sin(t * 2.1 + 1) * 3 if not CAFE <= t < CORRE else -8, 0, -5], rosto(t, env, ml, 'zumbi', k, br, es_, tr, fase=.7))
def esqueleto(t, k):
    giro = 270 if t < CAFE else 172 if t < CORRE + .1 else 270 if t < FIM_[0] else ch(t, (FIM_[0], 270), (FIM_[1], 256)); br = ch(t, (0, .7), (15, .7), (16, .3), (23.4, 1), (26.7, 1), (28, 0), (61, 0), (61.8, .7), (68.9, .7), (69, 0)); es_ = ch(t, (0, 0), (15.1, 0), (15.6, .7), (23, 0), (68.95, 0), (69.05, 1)); tr = ch(t, (0, 0), (47.8, 0), (48.6, 1), (53, 1), (59, 0))
    arma = ch(t, (0, 0), (5.8, 1), (15.2, 1), (16.2, 0), (61.2, 0), (61.9, 1), (69.8, 1), (70.8, 0))
    cab = [ch(t, (0, 0), (23.5, 0), (24, -8), (25.6, 6), (26.2, -8), (28, 0), (48.2, 4), (49.8, 26), (52, 30), (53, 10), (59, 0)), ch(t, (0, 0), (16, 0), (23.4, 0), (23.7, 34), (24.8, -8), (25.7, 38), (26.8, 20), (28, 0), (CAFE, 8), (45, -16), (46, 18), (48.2, 0), (59, 0)), ch(t, (0, 0), (23.6, -10), (25, 10), (26.4, -10), (28, 0), (48.4, -10), (50.4, 10), (52, 4), (59, 0), (73.3, 10), (74.6, 5))]
    d = [-88 * arma + ch(t, (0, -4), (23.4, -4), (23.7, -80), (24.6, -40), (25.2, -88), (25.7, -30), (26.1, -96), (26.9, -8), (CAFE - .01, -8), (CAFE, -56), (47.9, -56), (48.2, -34), (48.9, -34), (49.4, -112), (50.1, -112), (50.6, -30), (CORRE, -34), (CORRE + .4, -4)), 0, 5]
    e = [-78 * arma + ch(t, (0, -4), (23.4, -4), (24.0, -70), (25, -30), (25.7, -84), (26.9, -6), (50.4, -6), (50.8, -36), (52.2, -34), (54, -4)), 26 * arma, -5]
    return corpo('esqueleto', t, k, giro, cab, d, e, rosto(t, env, ml, 'esqueleto', k, br, es_, tr, fase=2.1, boca=2.2))
def creeper(t, k):
    if t >= TIRO + .04: return SUMIDO
    giro = ch(t, (0, 292), (28.9, 292), (29.2, 312), (30.3, 262), (CORRE - .1, 264), (CORRE + .1, 200), (CORRE + .6, 200), (LUGAR + .2, 292), (62.8, 292), (63.1, 268), (66.2, 270), (67.6, 288)); m, l = lento['creeper'][k], ml['creeper'][k]; per, v = passo('creeper', t)
    br = ch(t, (0, .8), (15, .8), (15.6, .3), (26.7, 1), (28.9, .8), (29.3, 0), (59.2, 0), (59.3, .5), (60.8, 0), (62.9, .3), (67.9, .3), (68, 0)); es_ = ch(t, (0, 0), (15.2, 0), (15.7, .8), (22, 0), (32.6, 0), (32.8, 1), (35, .8), (38, .4), (40.4, .7), (43, 0), (SACA + .1, 0), (SACA + .25, 1)); tr = ch(t, (0, 0), (29, 0), (29.4, .6), (32, .5), (56, 0), (56.5, .5), (59, .4), (59.2, 0))
    r = rosto(t, env, ml, 'creeper', k, br, es_, tr, fase=2.8, boca=1.5, repouso=.7); r['dentes'] = NADA; r['sobD'][5] -= .2; oc = suave(t, 30.4, 30.7); y = -.0
    for n in 'DE': r['aro' + n] = E(oc, sx=oc, sz=oc)
    cab = [ch(t, (0, 0), (26.8, -8), (28.9, -4), (30.4, 0), (32.6, 6), (35, -4), (38, 8), (41.4, 6), (53, -4), (56, -8), (57.6, -6), (59.3, -12), (61, 0), (63, -8), (66.3, 0), (SACA + .2, 0)) + m * 9 - l * 5 + ruido(t, 13) * 1.6, ch(t, (0, 0), (15.5, 20), (26.6, 0), (27, 24), (27.5, -24), (28, 22), (28.8, 0), (57.6, 0), (62.9, 0)) + math.sin(t * 7) * l * 5, ch(t, (0, 0), (29.2, 9), (31.4, -6), (32.8, 12), (36.4, 0), (38, 10), (39.4, -9), (41, 0), (53.4, 8), (55, -8), (56.8, 10), (59, 0), (63.4, 9), (65, -8), (66.4, 0)) + math.sin(t * 6) * l * 3]
    r.update(cara=E(1, *cab), tronco=E(1 + .02 * math.sin(t * 3) + m * .03), pa=E(1, rx=per[0]), pd=E(1, rx=per[0]), pb=E(1, rx=per[1]), pc=E(1, rx=per[1]))
    x, z = onde('creeper', t); return dict(p=[x, -60 + abs(math.sin(t * 12.5)) * .05 * min(1, v), z], giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=r)
def plateia(q, t):
    """os dois lá do fundo, que só assistem"""
    x, z, g = ((.05, 3.7, 180) if q == 'zumbi2' else (-1.75, 4.3, 192)); a = -78 if q == 'zumbi2' else -20; para = suave(t, 15.2, 15.9) if t < 61.5 else 1 - suave(t, 61.5, 62) if t < 69.6 else suave(t, 69.6, 70.8)
    pe = dict(boca=E(.28 + .5 * (69 < t < 77)), dentes=NADA, palpD=E(1 if (t + x) % 3.7 < .1 else 0), palpE=E(1 if (t + x) % 3.7 < .1 else 0), sobD=E(1, rz=14 * (1 - para)), sobE=E(1, rz=-14 * (1 - para)))
    return dict(p=[x, -60, z], giro=g, cabeca=[ruido(t, x) * 3, ruido(t, z) * 9 + 14 * para * (1 if x < 0 else -1) * -1, 8 * para], direito=[a * (1 - para) + math.sin(t * 2 + x) * 3, 0, 5], esquerdo=[a * (1 - para) + math.sin(t * 2.2 + x) * 3, 0, -5], pernas=[0, 0], brilho=0, pecas=pe)

# ---------------------------------------------------------------- objetos
def parado(p, giro, pecas): return dict(p=p, giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=pecas)
def caneca(a, t, q):
    if not CAFE <= t < CORRE + .02 or q != 'esqueleto' and 48.25 <= t < VOLTA_INV: return SUMIDO
    m = mao(a); g = math.radians(a['giro']); bebe = max(0, (-a['direito'][0] - 74) / 40); return parado([m[0] - math.sin(g) * .10, m[1] - .06, m[2] + math.cos(g) * .10], a['giro'], dict(copo=E(1, rx=-38 * min(1, bebe))))
def gotas(a, t):
    if not 49.6 < t < CORRE + 1: return SUMIDO
    pe = {}; x, z = a['p'][0], a['p'][2]
    for i in range(14):
        u = ((t - 49.7) * 1.5 + i / 14) % 1; on = 49.75 + i * .03 < t < 52.4 + i * .02; dx = ((i * 7) % 5 - 2) * .07
        pe[f'g{i}'] = [i * 40, i * 30, 0, 16 * dx, 24 - 16 * (1.32 - 1.3 * u * u), -16 * -.16, 1.1, 1.8, 1.1] if on else NADA
    s = suave(t, 50.1, 52.4) * 1.1; pe['poca'] = E(.35, dy=23.6, dz=2.6, sx=s, sz=s); return parado([x, -60, z], 0, pe)
def frango(a, t):
    if not FRANGO <= t < 28.4: return SUMIDO
    m = mao(a); ba = math.sin(t * 34) * 50 * (t < 20.6); an = 0
    return parado([m[0] - .25, m[1] - .62 + .03 * math.sin(t * 9), m[2]], 120 + math.sin(t * 5) * 14, dict(tronco=E(1), pescoco=E(1), cara=E(1, ry=math.sin(t * 3.1) * 30, rz=math.sin(t * 2.3) * 14), pD=E(1, rx=math.sin(t * 22) * 40 * (t < 21)), pE=E(1, rx=-math.sin(t * 22) * 40 * (t < 21)), asaD=E(1, rz=abs(ba)), asaE=E(1, rz=-abs(ba)), oculos=NADA)) | dict(brilho=0)
def pistola(a, t):
    if not SACA <= t < PERG + 9: return SUMIDO
    m = mao(a); g = math.radians(a['giro']); f = max(0, 1 - (t - TIRO) / .13) if t >= TIRO else 0
    return parado([m[0] - math.sin(g) * .05, m[1] - .05, m[2] + math.cos(g) * .05], a['giro'], dict(base=E(1, rx=(a['direito'][0] + 92) * .9), fogo=E(f, sx=f, sz=f) if f else NADA, fogob=E(f, sx=f, sz=f, rz=45) if f else NADA))

# ---------------------------------------------------------------- inventário
PAS = ['wooden_shovel', 'stone_shovel', 'wooden_shovel', 'iron_shovel', 'wooden_shovel', 'golden_shovel', 'stone_shovel', 'wooden_shovel', 'stone_shovel', 'wooden_shovel', 'iron_shovel', 'wooden_shovel', 'stone_shovel', 'wooden_shovel']
def casa(i): return (8 + 18 * (i % 9), 84 + 18 * (i // 9)) if i < 27 else (8 + 18 * (i - 27), 142)
BAG = {0: PAS[0], 1: ('dirt', 64), 2: PAS[1], 3: PAS[2], 4: ('rotten_flesh', 7), 5: PAS[3], 6: ('stick', 3), 7: PAS[4], 8: ('dirt', 11), 9: ('string', 2), 10: PAS[5], 11: ('cod', 1), 12: PAS[6], 13: ('dead_bush', 1), 14: PAS[7], 15: ('cobblestone', 64), 16: PAS[8], 17: ('pufferfish', 1),
       18: PAS[9], 19: ('dirt', 38), 20: ('bone', 4), 21: PAS[10], 22: ('bread', 5), 23: ('lily_pad', 1), 24: PAS[11], 25: ('stone_sword', 1), 26: ('dirt', 1), 27: ('wooden_pickaxe', 1), 28: PAS[12], 29: ('dirt', 5), 30: ('poppy', 1), 31: PAS[13], 32: ('torch', 1), 33: ('chicken_spawn_egg', 1), 34: ('gravel', 9), 35: ('egg', 2)}
BAG = {i: (v, 1) if isinstance(v, str) else v for i, v in BAG.items()}
# para onde cada um vai (None = lixo). o pão e a espada ficam para o final
DEST = {1: 9, 15: 10, 34: 11, 9: 18, 6: 19, 20: 20, 22: 28, 25: 27, 11: 35, 27: 29, 32: 30, 30: 31, 33: 32, 3: 0}
ORDEM = [27, 0, 2, 5, 7, 4, 10, 12, 1, 14, 16, 18, 8, 21, 15, 24, 28, 19, 31, 13, 34, 17, 23, 26, 29, 35, 9, 6, 20, 3, 32, 30, 33, 11]
INI, FIMQ = 41.35, 43.55; QUANDO = {i: INI + (FIMQ - .25 - INI) * n / len(ORDEM) for n, i in enumerate(ORDEM)}; QUANDO[25] = 52.95; QUANDO[22] = 54.35
PEGA = {25: (52.95, 53.95), 22: (54.35, 55.05)}
def inventario(t):
    if not (ABRE <= t < CAFE or VOLTA_INV <= t < FECHA + .3): return None
    entra = 1 - suave(t, ABRE, ABRE + .28) if t < CAFE else suave(t, FECHA, FECHA + .28); co = []; preso = None; marca = None; dica = None
    cur = [linha(t, (ABRE, 150), (32.4, 60)), 60] if t < 32.6 else None
    for i, (it, n) in BAG.items():
        x, y = casa(i); q = QUANDO[i]; x1, y1 = casa(DEST[i]) if i in DEST else (None, None); u = (t - q) / .24
        if i in PEGA:
            a, b = PEGA[i]
            if t < a: pass
            elif t < b: w = suave(t, a, b); preso = dict(x=x + (x1 - x) * w - 3, y=y + (y1 - y) * w - 3, item=f'minecraft:{it}', n=n); continue
            else: x, y = x1, y1
        elif t >= q:
            if x1 is not None: w = min(1, u); w = w * w * (3 - 2 * w); x, y = x + (x1 - x) * w, y + (y1 - y) * w - 14 * math.sin(math.pi * w)
            else:
                v = t - q; s = 1 if i % 2 else -1; x, y = x + s * 420 * v, y - 170 * v + 620 * v * v
                if v > .8: continue
        co.append(dict(x=round(x, 2), y=round(y, 2), item=f'minecraft:{it}', n=n))
    alvo = lambda i: (casa(i)[0] + 8, casa(i)[1] + 8)
    ks = [(ABRE, (150, 40)), (32.3, alvo(0)), (33.6, alvo(0)), (33.85, alvo(2)), (34.1, alvo(3)), (34.35, alvo(5)), (34.6, alvo(7)), (34.85, alvo(16)), (35.1, alvo(14)), (35.35, alvo(12)), (35.6, alvo(10)), (35.85, alvo(18)), (36.1, alvo(21)), (36.35, alvo(24)), (37.4, alvo(24)), (37.95, alvo(11)), (41.0, alvo(11)), (41.35, alvo(27))]
    for n, i in enumerate(ORDEM[1:]): ks.append((QUANDO[i], alvo(i)))
    ks += [(VOLTA_INV, (120, 60)), (52.92, alvo(25)), (53.95, alvo(27)), (54.33, alvo(22)), (55.05, alvo(28)), (56.4, (150, 120))]
    cur = [ch(t, *[(a, p[j]) for a, p in ks]) for j in (0, 1)]
    if t < 41.3 or 53.95 < t < 56.6 or 52.6 < t < 52.95:
        for i in range(36):
            x, y = casa(i)
            if x <= cur[0] < x + 16 and y <= cur[1] < y + 16: marca = [x, y]
    if 32.4 < t < 33.7: dica = 'Pá'
    elif 33.7 <= t < 37.5: dica = f'Pá nº {min(14, 1 + int((t - 33.7) / .195))}'
    elif 38 < t < 41.1: dica = 'Bacalhau cru' if t < 39.45 else 'Cléber'
    elif 53.98 < t < 54.33: dica = 'Espada de Pedra'
    elif 55.08 < t < 56.3: dica = 'Pão'
    return dict(y=round(560 * entra, 1), fundo=round(.42 * (1 - entra), 3), coisas=co, **({'preso': preso} if preso else {}), cursor=r4(cur), **({'marca': marca} if marca else {}), **({'dica': dica} if dica else {}), quem='juca')
def barra(t):
    if not 14.4 <= t < 20.0: return None
    sel = 0 if t < 17.3 else int(ch(t, (17.3, 0), (17.42, 3.01))) if t < 18.75 else int(ch(t, (18.75, 3), (18.87, 6.01))); y = 160 * (1 - suave(t, 14.4, 14.6)) + 160 * suave(t, 19.75, 20)
    nome = 'Picareta de Madeira' if PUXA < t < 17.3 else 'Papoula' if FLOR < t < 18.7 else 'Galinha' if t > FRANGO else None
    return dict(y=round(y, 1), escolhido=sel, coisas=[dict(x=3 + 20 * i, y=3, item='minecraft:' + BAG[27 + i][0], n=BAG[27 + i][1]) for i in range(9)], **({'nome': nome} if nome else {}))

# ---------------------------------------------------------------- planos
R = lambda q, t: (onde(q, t)[0], -58.4 if q != 'creeper' else -58.75, onde(q, t)[1])
ABERTO = ((.45, -59.0, -8.4), (-.1, -59.05, -7.5), (0, -58.45, 0), (0, -58.5, 0), 62)
HEROI = ((-2.5, -59.35, -1.25), (-2.2, -59.3, -1.05), (-.75, -58.55, 0), (-.75, -58.5, 0), 54)
PLANOS = [(0, 2.95, *ABERTO), (2.95, 5.95, (-2.2, -58.5, -1.45), (-1.95, -58.45, -1.2), (-.75, -58.45, 0), (-.75, -58.42, 0), 50), (5.95, 7.3, (2.6, -59.2, -1.7), (2.3, -59.1, -1.5), (.85, -58.35, 0), (.85, -58.3, 0), 58), (7.3, 9.4, (1.9, -59.1, -5.4), (2.5, -58.9, -4.0), (1.2, -58.7, 0), (2.6, -58.7, .1), 54),
          (9.4, 13.3, (.75, -58.45, -1.75), (.95, -58.42, -1.5), (2.25, -58.5, .05), (2.2, -58.46, .05), 52), (13.3, 14.8, *HEROI), (14.8, 17.3, (-2.7, -58.4, -2.0), (-2.45, -58.35, -1.8), (-.95, -58.85, -.1), (-.9, -58.8, -.1), 56), (17.3, 20.0, (-2.6, -58.35, -2.3), (-2.35, -58.3, -2.05), (-.95, -58.85, -.1), (-.9, -58.8, -.1), 56),
          (20.0, 23.5, (2.3, -58.7, -4.0), (2.55, -58.6, -3.4), (2.7, -58.75, .1), (2.8, -58.65, .1), 50), (23.5, 26.8, (-1.1, -58.5, -2.2), (-1.4, -58.45, -1.6), (-3.1, -58.55, .45), (-3.15, -58.5, .7), 54), (26.8, 28.95, (-1.05, -58.85, -1.9), (-1.35, -58.8, -1.7), (-2.6, -58.85, -.9), (-2.6, -58.8, -.9), 50),
          (28.95, ABRE + .3, (-1.4, -58.7, -4.0), (-1.4, -58.7, -3.4), (-1.55, -58.95, -.2), (-1.4, -58.9, -.1), 52), (ABRE + .3, CAFE, (-1.38, -58.55, -2.5), (-1.38, -58.55, -2.4), (-1.36, -57.75, 0), (-1.36, -57.75, 0), 52), (CAFE, 46.0, (.1, -58.5, -7.7), (.3, -58.55, -7.2), (.95, -58.85, -2.4), (1.0, -58.85, -2.4), 67),
          (46.0, 48.25, (1.55, -58.45, -4.0), (1.4, -58.45, -3.8), (.55, -58.5, -2.5), (.55, -58.48, -2.5), 48), (48.25, VOLTA_INV, (1.2, -58.45, -3.75), (1.3, -58.45, -3.5), (1.5, -58.7, -1.35), (1.5, -58.9, -1.35), 54), (VOLTA_INV, FECHA + .02, (-1.38, -58.55, -2.5), (-1.38, -58.55, -2.4), (-1.36, -57.75, 0), (-1.36, -57.75, 0), 52),
          (FECHA + .02, CORRE, (-1.4, -58.6, -3.0), (-1.4, -58.6, -2.7), (-1.38, -58.85, 0), (-1.38, -58.8, 0), 50), (CORRE, LUGAR, (.4, -58.6, -9.6), (.3, -58.7, -9.0), (0, -58.4, -.5), (0, -58.4, -.3), 62), (LUGAR, 62.9, *ABERTO), (62.9, 66.35, (-1.1, -58.8, -2.1), (-1.35, -58.75, -1.95), (-2.6, -58.85, -.9), (-2.6, -58.8, -.9), 52), (66.35, SACA - .05, *HEROI),
          (SACA - .05, 69.9, (-1.5, -58.6, -5.0), (-1.55, -58.6, -4.6), (-1.8, -58.8, -.3), (-1.8, -58.8, -.3), 56), (69.9, 71.95, (.2, -59.0, -8.4), (-.1, -59.05, -7.4), (0, -58.5, 0), (-.1, -58.5, 0), 62), (71.95, 73.2, (1.7, -58.55, -1.3), (1.9, -58.5, -1.1), (3.2, -58.4, .1), (3.2, -58.4, .1), 46), (73.2, 74.9, (-2.2, -58.45, -.85), (-2.35, -58.42, -.65), (-3.2, -58.4, .9), (-3.2, -58.4, .9), 46),
          (74.9, PERG, (-2.35, -58.55, -1.75), (-2.1, -58.5, -1.5), (-.85, -58.55, 0), (-.8, -58.5, 0), 50), (PERG, 82.9, (.95, -58.55, -2.6), (.85, -58.5, -2.25), (.62, -58.62, 0), (.62, -58.58, 0), 52)]
camera = camera_de(PLANOS, lambda t: sum(f * math.exp(-(t - q) * d) for q, f, d in ((9.0, .5, 5), (PUXA, .25, 8), (32.05, .2, 8), (TIRO, 1.4, 4)) if t >= q))

# ---------------------------------------------------------------- caverna
P = ['time set 18000', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}')
B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
F(-16, -62, -16, 16, -56, 12, 'stone'); F(-16, -55, -16, 16, -48, 12, 'stone')
def larg(y, z): h = (y + 60) / 6.6; return max(0, 7.2 * math.sqrt(max(0, 1 - h * h * .9)) + 1.1 * math.sin(z * .8 + y) + .7 * math.sin(z * .37 + y * 2))
for z in range(-13, 9):
    for y in range(-60, -53):
        l = larg(y, z) - max(0, z - 5) * 1.3; r = larg(y + 3, z + 7) - max(0, z - 5) * 1.3
        if l > .5 or r > .5: F(-int(max(0, r)), y, z, int(max(0, l)), y, z, 'air')
for _ in range(620):
    x, y, z = rnd.randint(-10, 10), rnd.randint(-61, -52), rnd.randint(-13, 11); P.append(f'execute unless block {x} {y} {z} air run setblock {x} {y} {z} ' + rnd.choice(['andesite', 'cobblestone', 'mossy_cobblestone', 'tuff', 'stone', 'gravel'] if y == -61 else ['andesite', 'tuff', 'cobblestone', 'mossy_cobblestone', 'coal_ore', 'iron_ore', 'copper_ore', 'deepslate', 'dripstone_block']))
for x, z, a in ((-4, 7, 2), (4, 6, 3), (5, 2, 2), (-6, 3, 1), (6, -3, 1), (-6, -4, 2)): F(x, -60, z, x, -61 + a, z, 'cobblestone'); 
for x, y, z in ((4, -57, 6), (-4, -58, 7), (5, -58, 2)): B(x, y, z, 'lantern')
for x, z in ((-6, -5), (6, -4), (-5, 4), (0, 6)): P.append(f'execute if block {x} -60 {z} air run setblock {x} -60 {z} lantern')
for x, z in ((-3, 6), (3, 7), (6, 0), (-6, 0), (-5, -7), (5, -8)): P.append(f'execute if block {x} -60 {z} air run setblock {x} -60 {z} ' + rnd.choice(['amethyst_cluster[facing=up]', 'brown_mushroom', 'large_amethyst_bud[facing=up]', 'red_mushroom']))
for x in range(-7, 8, 2):
    for z in range(-10, 8, 3): 
        if rnd.random() < .55: P.append(f'execute if block {x} -54 {z} air unless block {x} -53 {z} air run setblock {x} -54 {z} pointed_dripstone[vertical_direction=down,thickness=tip]')
for x, y, z, n in ((0, -56, -4, 12), (3, -56, 1, 11), (-3, -56, 1, 11), (0, -56, 4, 11), (0, -57, -9, 10), (-4, -57, -4, 10), (4, -57, -4, 10)): P.append(f'execute if block {x} {y} {z} air run setblock {x} {y} {z} light[level={n}]')
for x, y, z in ((-2, -53, -3), (2, -53, 3)): P.append(f'execute unless block {x} {y} {z} air run setblock {x} {y} {z} sea_lantern')
P += ['gamemode spectator @a', 'kill @e[type=item]']

# ---------------------------------------------------------------- quadros
quadros, feitos = [], set(); ant = -1
def uma(n, q, t):
    if t >= q and n not in feitos: feitos.add(n); return True
    return False
for k in range(N):
    t = k / QPS; cam, fov, plano = camera(t); ev = []
    for i, (q, a, b, s) in enumerate(baloes):
        if uma(f'f{i}', a, t): ev.append(f'fala {q} {s}')
        if uma(f'c{i}', b, t) and not any(o[0] == q and abs(o[1] - b) < .06 for o in baloes): ev.append(f'cala {q}')
    for n, q, quem, it in (('esp', 6.05, 'voce', 'stone_sword'), ('pic', PUXA, 'juca', 'wooden_pickaxe'), ('p0', 17.32, 'juca', 'air'), ('flo', FLOR, 'juca', 'poppy'), ('semflor', 18.78, 'juca', 'air'), ('esv', CAFE, 'voce', 'air'), ('arco0', CAFE, 'esqueleto', 'air'), ('esp2', 61.2, 'voce', 'stone_sword'), ('arco', 61.2, 'esqueleto', 'bow'), ('esq', PERG, 'voce', 'air')):
        if uma(n, q, t): ev.append(f'item {quem} mainhand minecraft:{it}')
    if uma('mesa', CAFE - .02, t): ev += ['bloco 1 -60 -3 oak_fence', 'bloco 1 -59 -3 oak_pressure_plate']
    if uma('mesa0', LUGAR - .02, t): ev += ['bloco 1 -59 -3 air', 'bloco 1 -60 -3 air']
    if 8.95 < t < 9.1: ev += [f'particula crit {2.75 + rnd.uniform(-.1, .1):.2f} -58.3 {rnd.uniform(-.1, .2):.2f} {rnd.uniform(-.4, .4):.2f} {rnd.uniform(0, .4):.2f} {rnd.uniform(-.4, .1):.2f}' for _ in range(5)]
    a = dict(voce=voce(t, k), juca=juca(t, k), zumbi=zumbi(t, k), esqueleto=esqueleto(t, k), creeper=creeper(t, k), zumbi2=plateia('zumbi2', t), esqueleto2=plateia('esqueleto2', t))
    a.update(cv=caneca(a['voce'], t, 'voce'), cz=caneca(a['zumbi'], t, 'zumbi'), cs=caneca(a['esqueleto'], t, 'esqueleto'), gotas=gotas(a['esqueleto'], t), galinha=frango(a['juca'], t), pistola=pistola(a['juca'], t))
    if FRANGO <= t < 20.4 and k % 3 == 0: ev.append(f'particula cloud {a["galinha"]["p"][0] + rnd.uniform(-.3, .3):.2f} {a["galinha"]["p"][1] + .5:.2f} {a["galinha"]["p"][2] + rnd.uniform(-.3, .3):.2f} 0 .03 0')
    if CAFE < t < CORRE and k % 14 == 0: ev += [f'particula white_smoke {a[c]["p"][0]:.2f} {a[c]["p"][1] + .38:.2f} {a[c]["p"][2]:.2f} 0 .02 0' for c in ('cv', 'cz', 'cs') if a[c]['p'][1] > -100 and not 45.9 < t < VOLTA_INV]
    if uma('bum', TIRO + .03, t): ev += [f'particula {rnd.choice(["explosion", "poof", "poof", "large_smoke"])} {-2.6 + rnd.uniform(-.6, .6):.2f} {-59.2 + rnd.uniform(-.7, .9):.2f} {-.9 + rnd.uniform(-.6, .6):.2f} {rnd.uniform(-.12, .12):.2f} {rnd.uniform(0, .12):.2f} {rnd.uniform(-.12, .12):.2f}' for _ in range(34)]
    if TIRO + .3 < t < PERG and k % 4 == 0: m = a['pistola']['p']; g = math.radians(a['juca']['giro']); ev.append(f'particula smoke {m[0] - math.sin(g) * .55:.2f} {m[1] + .16:.2f} {m[2] + math.cos(g) * .55:.2f} 0 .03 0')
    corte = k > 0 and plano != ant; ant = plano; q = dict(cam=r4(cam), fov=fov, corte=bool(corte), atores={n: limpa(v) for n, v in a.items()}, eventos=ev, hora=18000); i, b = inventario(t), barra(t)
    if i: q['inv'] = i
    if b: q['barra'] = b
    quadros.append(q)
vis = dict(voce=bonecos.voce(SAIDA, RAIZ / 'cenas/pizzaria/skin.png'), juca=bonecos.juca_skin(SAIDA, RAIZ / 'cenas/poderes/juca-skin.png'), zumbi=bonecos.zumbi(SAIDA), esqueleto=bonecos.esqueleto(SAIDA), creeper=bonecos.creeper(SAIDA), galinha=bonecos.galinha(SAIDA), gotas=bonecos.gotas(SAIDA), pistola=bonecos.pistola(SAIDA))
vis['zumbi2'] = dict(vis['zumbi']); vis['esqueleto2'] = dict(vis['esqueleto']); vis['voce']['pecas'] = [p for p in vis['voce']['pecas'] if not p['nome'].startswith('luz')]
for c in ('cv', 'cz', 'cs'): vis[c] = dict(bonecos.caneca(SAIDA))
for q in ('voce', 'juca', 'zumbi', 'esqueleto', 'creeper'): vis[q]['luz'] = 11
at = {n: dict(tipo='minecraft:zombie', visual=v) for n, v in vis.items()}; at['esqueleto']['itens'] = dict(mainhand='minecraft:bow'); at['esqueleto2']['itens'] = dict(mainhand='minecraft:bow')
json.dump(dict(preparo=P, atores=at, quadros=quadros), open(SAIDA / 'cena.json', 'w'))
(SAIDA / 'shader_opcoes.txt').write_text('XLIGHT_R=0.80\nXLIGHT_G=1.10\nXLIGHT_B=1.60\nTM_EXPOSURE=1.25\nCAVE_LIGHTING=200\n'); (SAIDA / 'camadas.json').write_text(json.dumps(dict(cor='eq=gamma=1.22:saturation=1.10,colorbalance=rs=-.03:rm=-.05:bs=.03:bm=.05', brilho=.3, clarao=[[TIRO, .02, .22, .55]])))
exec(open(Path(__file__).parent / 'caverna_som.py').read()) if (Path(__file__).parent / 'caverna_som.py').exists() else None
print(N, 'quadros', len(P), 'comandos')
