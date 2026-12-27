#!/usr/bin/env python3
"""A guarda do portão. Quase tudo em primeira pessoa; a construção da vila é vista de fora.

Uso: python3 ferramentas/guarda.py <pasta de saída>
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from estudio import *
import bonecos, legenda
RAIZ = Path(__file__).resolve().parent.parent; V = RAIZ / 'cenas/guarda/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True); DUR = 67.9; N = int(DUR * QPS); rnd = random.Random(6); som = Som(DUR, 4)
OBRA, FRENTE, FUGA, VILA, VIRA = 22.2, 27.6, 30.4, 36.2, 52.45
# ---------------------------------------------------------------- falas; as palavras da legenda vêm do tempo de cada uma na gravação
FALAS = [('ela', .3, 'g', .0, 4.1), ('eu', 5.2, 'e', .05, 2.42), ('ela', 7.9, 'g', 5.2, 7.98), ('eu', 11.0, 'e', 3.62, 5.18), ('ela', 12.8, 'g', 9.0, 12.15), ('eu', 16.9, 'e', 6.42, 8.92), ('ela', 19.6, 'g', 13.12, 15.1), ('eu', 27.8, 'e', 9.9, 12.25), ('ela', 30.9, 'g', 16.0, 18.2), ('ela', 36.9, 'g', 20.2, 23.6),
         ('eu', 41.0, 'e', 13.25, 14.5), ('ela', 42.7, 'g', 24.95, 28.3), ('eu', 46.9, 'e', 15.4, 17.5), ('ela', 49.7, 'g', 29.25, 30.6), ('ela', 52.2, 'g', 31.7, 34.95), ('eu', 56.1, 'e', 18.1, 19.84), ('ela', 58.2, 'g', 35.75, 36.7), ('ela', 60.0, 'g', 37.7, 39.8), ('ela', 62.9, 'g', 40.65, 45.2)]
palavras = []; PAL = {a: json.loads((V / f'{a}.json').read_text()) for a in 'ge'}
for q, t, a, de, ate in FALAS:
    som.fala(q, t, V / f'{a}.mp3', de, ate, .125, .12); g = [[w, t + x - de, t + min(y, ate) - de] for w, x, y in PAL[a] if de - .05 <= x < ate]; j = []
    for w, x, y in g:                        # palavrinha curta demais vai junto com a próxima
        if j and (j[-1][2] - j[-1][1] < .13 and j[-1][0][-1] not in '.!?,' or len(j[-1][0]) == 1): j[-1] = [j[-1][0] + ' ' + w, j[-1][1], y]
        else: j.append([w, x, y])
    for i, (w, x, y) in enumerate(j): palavras.append((q, max(0, x), j[i + 1][1] if i + 1 < len(j) and j[i + 1][1] - y < .5 else y + .18, w))
legenda.escrever(SAIDA, palavras, dict(ela=('#7a3fb0', .83), eu=('#c22f2f', .72)))
env, lento, ml = som.bocas(N)
on = lambda c: E(1) if c else NADA
def ar(t, fase=0, ritmo=3.3):
    """respiração calma: enche mais rápido do que solta, com uma pausa no fim"""
    u = (t / ritmo + fase) % 1; return suave(u, 0, .40) * (1 - suave(u, .46, .92))
FA = [0.]
for _k in range(N + 1): FA.append(FA[-1] + 1 / QPS / ch(_k / QPS, (0, 3.4), (30.4, 3.4), (30.8, 1.3), (33.4, 1.5), (35.5, 3.2), (42.5, 3.0), (47.6, 1.9), (51.8, 1.8), (54, 1.6), (56.5, 2.6), (60, 3.2)))         # ela respira mais rápido quando corre ou fica sem graça

# ---------------------------------------------------------------- ela
PISCA = [1.3, 4.7, 5.9, 7.35, 9.2, 11.6, 11.85, 13.6, 17.4, 18.9, 28.9, 31.6, 34.0, 34.25, 35.3, 37.4, 39.4, 41.3, 41.55, 43.6, 47.2, 48.1, 49.1, 53.3, 54.8, 56.6, 57.5, 60.6, 63.6, 65.2]; FELIZ = [(3.15, 3.75), (15.35, 16.4), (45.0, 46.5), (50.5, 51.95), (58.9, 59.8), (61.5, 62.5), (67.1, 67.9)]
def ela(t, k):
    b = env['ela'][k]; l = ml['ela'][k]; kk = round(t * QPS); fech = any(round(p * QPS) <= kk < round(p * QPS) + 3 for p in PISCA) or any(a <= t < c for a, c in FELIZ)
    br = ch(t, (0, .8), (2.8, .5), (3.2, 0), (4.4, .3), (7.8, .3), (8, 1), (10.7, .9), (12.6, .5), (14.6, .2), (16.6, .3), (19.4, .3), (19.7, .9), (22, .9), (30.4, 0), (52.0, 0), (52.3, 1), (55.8, .9), (56.6, 0)); es = ch(t, (0, 0), (17.0, 0), (17.3, .7), (18.6, .3), (19.4, 0), (30.6, 0), (30.85, 1), (33, .8), (34.4, .2), (36.8, .4), (41, .2), (42.4, 0), (47.6, 0), (47.9, 1), (50.2, .6), (51, 0), (56.2, .3), (58, 0)); tr = ch(t, (0, 0), (32.6, 0), (33.6, .8), (36, .9), (38, .6), (42, .5), (46, .3), (49.6, .7), (52, .3), (52.2, 0))
    ver = ch(t, (0, 0), (37.0, 0), (38.5, .3), (42.4, .35), (43.6, .65), (46.4, .75), (47.6, .75), (48.6, .9), (49.8, 1), (52, 1), (54, .6), (57, .4), (59.8, .45), (61.4, .85), (62.8, .7), (64.6, .45), (67.9, .5))
    pe = dict(fechD=on(fech), fechE=on(fech), corF=E(1, sx=ver * fech), corA=E(1, sx=ver * (not fech)), boca=E(min(1.3, max(.3, 1.6 * b, .9 * es * (b < .15))), dy=-.5 * min(1, b), sx=.8 + .35 * min(1, b)), sobD=E(1, rz=24 * br - 16 * tr, dy=.35 * br - .7 * es - .3 * l), sobE=E(1, rz=-24 * br + 16 * tr, dy=.35 * br - .7 * es - .3 * l))
    # onde: no portão dela; depois de lado, na vila nova
    if t < OBRA: p = [0, -60, ch(t, (0, 1.0), (.3, .55), (7.8, .55), (8.1, .15), (10.8, .2), (11.4, .5), (12.8, .5), (15.2, .25), (16.6, .5), (19.6, .5), (20.4, .8))]; giro = 180 + ch(t, (12.7, 0), (13.1, 12), (15, -8), (16.5, 0), (20.6, 0), (21.1, -178))
    elif t < VILA: p = [0, -60, 1.2 - .25 * suave(t, 30.6, 31)]; giro = 180 + ch(t, (30.7, 60), (31.3, -40), (32.2, 30), (33.0, 0))
    else: p = [ch(t, (36.5, 2.3), (37.1, .62), (40.4, .5), (42.5, .1), (56, 0), (62.6, 0)), -60, ch(t, (36.2, -8.6), (42.4, -8.3), (47.5, -8.3), (49.6, -8.15), (52.0, -8.2), (52.4, -8.7), (55.6, -8.7), (56.2, -8.2), (60, -8.2), (60.6, -7.85), (62.6, -7.85), (63, -8.1))]; giro = ch(t, (36.5, 50), (37.2, 14), (42.4, 0), (45.4, -26), (46.8, -20), (47.4, 0), (47.6, 0), (47.95, 105), (48.7, 105), (49.2, 0), (52.05, 0), (52.35, 158), (53.3, 158), (53.6, 60), (54.2, 60), (54.5, -70), (55.4, -70), (55.9, 0))
    cab = [ch(t, (0, -8), (2.6, -2), (3.3, 6), (4.6, -4), (8, 6), (10.6, 0), (13, -4), (15.4, 8), (16.6, 0), (17.2, -8), (19.6, 4), (20.4, -14), (22.2, -16), (30.6, 0), (33.4, 0), (34.6, 16), (35.4, 16), (35.8, 0), (36.8, 2), (39, -6), (42, 6), (45.4, 18), (46.8, 6), (47.8, -4), (49.4, 4), (50.4, 16), (52, 12), (52.2, -4), (55.8, 0), (58.4, -6), (60.6, -2), (61.6, 6), (63, -4)) + l * 3 - 5 + ruido(t, 1) * 1.6,
           ch(t, (0, 0), (4.5, 0), (4.8, -24), (6.2, -30), (6.8, 0), (8.0, 0), (8.2, -36), (9.2, -30), (9.5, 0), (11.2, 0), (11.6, 14), (12.4, -10), (12.8, 0), (30.7, 0), (33.6, 0), (34.0, 40), (34.6, 36), (35.0, -40), (35.6, -36), (36.1, 0), (36.9, -30), (37.6, -10), (39, -14), (42.6, 8), (43.6, 26), (44.8, 20), (45.6, 26), (47, 0), (50, 16), (51.6, 10), (56.2, 0), (56.8, 22), (57.8, -18), (58.2, 0), (62.9, 0)) + ruido(t, 2) * 3, ch(t, (0, 0), (.4, 9), (1.6, -8), (2.8, 10), (3.6, 13), (4.6, 0), (8.1, -9), (9.6, 11), (10.8, 0), (12.9, 10), (14.4, -8), (15.6, 14), (16.6, 0), (17.4, -9), (19.4, 0), (33.4, 0), (34.2, 9), (35.2, -9), (36.4, 0), (37, 14), (39, 9), (41.4, 12), (43, -8), (45, 12), (46.8, 0), (48, -10), (50, 13), (51.8, 10), (52.2, 0), (56.6, 12), (58, 0), (58.6, 13), (59.8, 0), (60.4, 9), (62.4, 13), (63.4, -8), (65, 9), (66.4, -7), (67.6, 11)) + math.sin(t * 6.4) * l * 5]
    ap = 6 * math.sin(t * 9)
    d = [ch(t, (0, -30), (.25, -30), (.4, -98), (1.5, -90), (2.2, -40), (2.9, -40), (3.1, -112), (3.9, -104), (4.5, -40), (7.8, -40), (8.05, -84), (9.2, -80), (9.5, -40), (9.65, -94), (10.8, -84), (11.4, -44), (12.8, -44), (13.1, -76), (14.2, -40), (15.2, -104), (16.4, -96), (17, -44), (20.4, -44), (21.0, -58), (OBRA, -58), (30.6, -30), (30.9, -150), (31.4, -120), (31.8, -155), (32.6, -110), (33.2, -20), (34.2, -8), (36.2, -8), (38.6, -10), (39.2, -40), (42.4, -14), (43.0, -50), (44.8, -40), (45.3, -8), (47.7, -8), (48.1, -40), (49.4, -40), (49.9, -62), (51.9, -60), (52.35, -95), (53.0, -80), (53.5, -40), (53.8, -96), (54.1, -60), (54.6, -100), (55.4, -60), (56, -10), (58.2, -10), (58.7, -30), (60.2, -20), (60.7, -88), (62.6, -84), (63.2, -30), (64.2, -70), (65.2, -40), (66.2, -150), (67.9, -150)) + (ap if 53.6 < t < 55.6 or 30.9 < t < 32.6 else 0) - l * 5,
         -ch(t, (16.9, 0), (17.3, 30), (19.2, 30), (19.7, 34), (OBRA, 38), (OBRA + .01, 0), (49.6, 0), (50, 38), (51.9, 38), (52.2, 0)), ch(t, (0, 6), (8, -8), (9.3, 6), (30.8, 8), (60, 6)) + (14 * math.sin(t * 13) if t > 66.3 else 0)]
    e = [ch(t, (0, -8), (1.7, -8), (2.3, -50), (3.8, -40), (4.4, -40), (7.8, -40), (8.4, -14), (11, -44), (12.6, -44), (13.8, -70), (15, -30), (16.6, -44), (20.4, -44), (21.0, -58), (OBRA, -58), (30.6, -30), (31.0, -110), (31.5, -155), (32, -110), (32.7, -140), (33.3, -10), (36.2, -8), (42.4, -14), (43.4, -30), (44.0, -56), (45.2, -8), (49.4, -20), (49.9, -62), (51.9, -60), (52.3, -20), (53.4, -80), (54.2, -96), (55.2, -70), (56, -10), (63.4, -10), (64.4, -30), (65.0, -76), (66, -14)) + (-ap if 53.6 < t < 55.6 or 30.9 < t < 32.6 else 0) - l * 4,
         ch(t, (10.9, 0), (11.2, 28), (12.6, 28), (12.8, 0), (16.9, 0), (17.3, 30), (19.2, 30), (19.7, 34), (OBRA, 38), (OBRA + .01, 0), (49.6, 0), (50, 38), (51.9, 38), (52.2, 0)), -8]
    v = abs(math.sin(t * 11)); anda = 30 * math.sin(t * 13) * (36.5 < t < 37.2 or 52.1 < t < 52.45 or 55.6 < t < 56.1); p[1] += .08 * v * (30.8 < t < 32.8) + .05 * v * (47.7 < t < 48.6) + .06 * v * (52.4 < t < 55.4)
    return dict(p=p, giro=giro, cabeca=cab, direito=d, esquerdo=e, pernas=[anda, -anda], brilho=0, pecas=pe, respira=ar(FA[k], 0, 1))
def simbolo(t, a):
    olho = math.radians(a['giro']); lado = 1
    def s(a_, b_, x, alt=1.98): u = 1 - math.exp(-(t - a_) * 11) * math.cos((t - a_) * 16) if a_ <= t < b_ else 0; u = max(.005, u * (1 - suave(t, b_ - .12, b_)) * .8); return [0, 14 * math.sin(t * 3), 10 * math.sin(t * 5), 16 * x, 24 - 16 * (alt + .03 * math.sin(t * 4)), 2.5, u, u, u]
    return dict(p=a['p'], giro=180 if t < VILA else 0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=dict(excl=s(30.85, 32.9, .42) if t < 40 else s(47.75, 49.2, .42), veia=s(8.0, 10.6, .42) if t < 40 else s(52.3, 53.5, -.45), gota=NADA, cora=s(50.0, 51.9, .42) if t < 55 else s(61.4, 62.7, .42)))

# ---------------------------------------------------------------- você, por fora (construindo) e só os braços (primeira pessoa)
def voce(t, k):
    if not OBRA <= t < FUGA: return SUMIDO
    b = env['eu'][k]; l = ml['eu'][k]; kk = round(t * QPS)
    if t < 25.4: x, z = linha(t, (22.2, -3.4), (23.0, -2.6), (23.8, 1.2), (24.6, 3.2), (25.4, 2.6)), linha(t, (22.2, -10.2), (23.6, -9.4), (25.4, -10.0)); giro = 180 + 40 * math.sin(t * 2.4); bate = abs(math.sin(t * 13)); pul = abs(math.sin(t * 8)) * .35
    elif t < FRENTE: x, z, giro, bate, pul = .75, -9.0, 180, abs(math.sin(t * 9)) * (t < 26.9), 0
    else: x, z, giro, bate, pul = 0, -8.6, 0, 0, abs(math.sin((t - 27.8) * 6)) * .16 * (27.8 < t < 29.9)
    if t < FRENTE: d, e, cab = [-60 - 50 * bate, 0, 4], [-30, 0, -6], [-14 + 8 * math.sin(t * 5), 0, 6 * math.sin(t * 3)]
    else: d = [ch(t, (27.6, -20), (27.9, -160), (28.8, -150), (29.4, -168), (30.4, -150)), 0, -16 - 9 * math.sin(t * 10)]; e = [ch(t, (27.6, -20), (28.0, -150), (28.8, -160), (30.4, -150)), 0, 16 + 9 * math.sin(t * 10)]; cab = [-8 + l * 4, 0, 8 * math.sin(t * 5)]
    fech = 26.9 < t < 27.6 or 29.7 < t < 30.4 or any(round(p * QPS) <= kk < round(p * QPS) + 3 for p in (28.3, 29.0)); anda = 28 * math.sin(t * 13) * (t < 25.4)
    return dict(p=[x, -60 + pul, z], giro=giro, cabeca=cab, direito=d, esquerdo=e, pernas=[anda, -anda], brilho=0, pecas=dict(fechD=on(fech), fechE=on(fech), corF=E(1, sx=.005), corA=E(1, sx=.005), gota=E(1, sx=.005), boca=E(max(.35, 1.9 * b), sx=.9 + .2 * b), sobD=E(1, dy=-.6), sobE=E(1, dy=-.6)), respira=ar(t, .2, 1.5 if t < FRENTE else 2.0))
def bracos(t, cam):
    """aponta com a mão direita: para o aldeão, para a casa guardada, para o portão; as duas mãos na hora de reclamar"""
    d = ch(t, (0, 40), (5.2, 40), (5.5, -78), (7.3, -74), (7.6, 40), (11.0, 40), (11.3, -62), (12.4, -58), (12.7, 40), (17.8, 40), (18.1, -74), (19.3, -70), (19.6, 40), (41.0, 40), (41.4, -64), (42.4, -60), (42.7, 40), (47.4, 40), (47.8, -80), (49.2, -76), (49.6, 40), (56.2, 40), (56.5, -66), (57.7, -62), (58, 40)); e = ch(t, (0, 40), (11.0, 40), (11.3, -58), (12.4, -62), (12.7, 40), (41.0, 40), (41.4, -60), (42.4, -64), (42.7, 40), (56.2, 40), (56.5, -62), (57.7, -66), (58, 40))
    if OBRA <= t < FUGA or min(d, e) > 38: return SUMIDO
    g = math.radians(cam[3]); r = -.12; m = math.sin(t * 7) * 2.5 * ml['eu'][min(N, round(t * QPS))]
    return dict(p=[cam[0] + math.sin(g) * r, cam[1] + .0, cam[2] - math.cos(g) * r], giro=cam[3], cabeca=Z9, direito=[d + m + cam[4] * .8, -21, -4], esquerdo=[e - m + cam[4] * .8, 21, 4], pernas=[0, 0], brilho=0, pecas={})

# ---------------------------------------------------------------- aldeões
def aldeao(t, i):
    if i == 0 and t < OBRA: x, z = 1.25, linha(t, (3.6, -2.6), (8.6, 5.6), (9.4, 7.0)); q = 1.25 - 3.4 * suave(t, 8.4, 9.6)
    elif t < 30.5: x, z = ((-1.2, 7.2), (2.6, 9.5), (-3.2, 12.4), (.6, 13.6))[i]; x += .5 * math.sin(t * .5 + i * 2); q = x
    elif t < VILA: a = 30.6 + i * .42; q = (-.75, .85, -.95, .7)[i]; z = linha(t, (a, 5.0 + i * .5), (a + 1.9, -6.5), (a + 2.4, -9.5))
    else:           # moram na vila nova; quando ela fecha, correm cada um para um lado
        q, z = ((-1.7, -11.6), (1.75, -12.2), (-.55, -13.6), (.9, -14.6))[i]; f = suave(t, 53.6 + i * .16, 55.5 + i * .16); q += (-5.5, 6, -5, 6)[i] * f; z -= 1.2 * f
    return q, z
def boneco_aldeao(t, i):
    (x, z), (x0, z0), (x1, z1) = aldeao(t, i), aldeao(t - .04, i), aldeao(t + .04, i); v = math.hypot(x1 - x0, z1 - z0) / .08; v = 0 if v > 14 else v
    giro = math.degrees(math.atan2(-(x1 - x0), z1 - z0)) if v > .7 else (170 if t < 30.5 else 0) + 20 * math.sin(t * .8 + i); p = t * (9 if v < 3 else 15); a = 36 * min(1, v / 2) * math.sin(p + i); sim = math.sin(t * 8) * 9 * (t > 57 and (t + i) % 3 < .8)
    q = ar(t, i * .27, 3.1 + i * .3)
    return dict(p=[x, -60 + abs(math.sin(p + i)) * .05 * min(1, v), z], giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=dict(cara=E(1, dy=-.5 * q, rx=ruido(t, i * 3) * 6 + sim, ry=ruido(t, i * 3 + 1) * 22 * (v < .7), rz=6 * math.sin(p) * (v > 3)), nariz=E(1, rz=ruido(t, i) * 4), tronco=E(1 + .035 * q, sx=1 + .035 * q, sz=1 + .09 * q, dy=-.45 * q), bracos=E(1, dy=-.45 * q, dz=-.25 * q), pD=E(1, rx=a), pE=E(1, rx=-a)))
def placa(t, qual):
    b = lambda n, c: {f'{n}{i}': E(1, sx=1 if c else .005) for i in range(5)}
    if qual == 1: p, g, pe, vis = (-.95, -57.25, 2.45), 180, b('a', 1), True
    elif qual == 2:
        cai = 1 - math.exp(-(t - 26.2) * 7) * math.cos((t - 26.2) * 12) if t > 26.2 else 0; vir = 360 * suave(t, VIRA, VIRA + .55); lot = t > VIRA + .275; p, g, pe, vis = (.98, -57.2 + 2.2 * (1 - cai), -9.65), 0, {**b('a', not lot), **b('l', lot), 'tab': E(1, ry=vir, rz=(1 - suave(t, 26.2, 27.4)) * 14 * math.sin(t * 14) + 5 * math.sin(t * 17) * math.exp(-max(0, t - VIRA - .5) * 3) * (t > VIRA + .5))}, t > 26.2
    else: p, g, pe, vis = (-3.0, -58.15, -9.35), 0, b('a', 1), t > 25.0
    return dict(p=list(p), giro=g, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=pe) if vis else SUMIDO

# ---------------------------------------------------------------- câmera: seu olhar; na obra, de fora
def camera(t):
    if t < OBRA:
        v = ch(t, (4.4, 0), (4.8, 1), (6.0, 1), (6.4, 0)); plano = 0; fov = 56; c = [0, -58.38, -2.05 + ch(t, (0, -1.6), (1.1, 0), (7.8, 0), (8.2, -.18), (12.8, 0), (15, .12), (19.6, 0), (21.4, -.5))]; m = [.02 + 1.2 * v, -58.62 + .32 * (0 < t < 0) - .08 * v + ch(t, (0, .12), (1.2, 0)), .9 + 2.4 * v]
        if 9.9 < t < 12.6: m[0] -= .30 * ch(t, (9.9, 0), (10.3, 0), (10.9, 1), (11.5, 0)); m[1] += .75 * ch(t, (10.7, 0), (10.95, 1), (11.3, 1), (11.7, 0))         # olha a placa de novo
    elif t < 25.4: u = suave(t, OBRA, 25.4); plano, fov, c, m = 1, 62, [.6 - .8 * u, -56.0 - .5 * u, 1.2 - 2.2 * u], [0, -58.3 + .2 * u, -12]
    elif t < FRENTE: u = suave(t, 25.4, FRENTE); plano, fov, c, m = 2, 54, [-1.5 + .4 * u, -58.7, -5.9 - .3 * u], [.65, -58.0, -9.4]
    elif t < FUGA: u = suave(t, FRENTE, FUGA); plano, fov, c, m = 3, 56, [-.1, -58.85, -4.7 - .5 * u], [.12, -58.1, -8.8]
    elif t < VILA: plano = 4; fov = round(ch(t, (33.0, 58), (35.9, 30))); c = [0, -58.38, -5.4]; m = [0, -58.75 + .10 * suave(t, 33, 35.9), 1.0]
    else:
        plano = 5; fov = 56; casa = ch(t, (47.5, 0), (47.9, 1), (48.7, 1), (49.2, 0)); pl = ch(t, (52.3, 0), (52.55, 1), (53.2, 1), (53.6, 0)); c = [0, -58.38, -6.0 + ch(t, (36.2, .5), (37.2, 0), (49.8, 0), (51, -.22), (52.1, -.22), (52.6, .3), (56, .1), (60, 0))]
        a = ch(t, (36.2, 0), (36.6, 0), (37.0, 1), (42.2, 1), (42.7, .2), (45, 0)); m = [.42 * a - 2.35 * casa + .55 * pl, -58.62 - .15 * casa + .72 * pl + .3 * (1 - suave(t, 36.3, 37)), -8.4 - 1.2 * casa]
    dx, dy, dz = (m[i] - c[i] for i in range(3)); s = 1 if plano in (0, 4, 5) else .3; tr = .8 * math.exp(-(t - 26.35) * 6) * (t > 26.35) + .5 * math.exp(-max(0, t - VIRA - .5) * 7) * (t > VIRA + .5); b = ml['eu'][min(N, round(t * QPS))] * s
    res = ar(t, .5, 3.4) * .022 * s + (.075 * ar(t - 15.0, 0, 1.55) if 15.0 < t < 16.55 else 0)
    return [c[0] + ruido(t, 11) * .028 * s, c[1] - 1.62 + res + ruido(t, 14) * .018 * s, c[2], math.degrees(math.atan2(-dx, dz)) % 360 + ruido(t, 12) * .8 * s + tr * math.sin(t * 60), -math.degrees(math.atan2(dy, math.hypot(dx, dz))) + ruido(t, 13) * .6 * s + math.sin(t * 7) * b * .5 + tr * math.sin(t * 71)], fov, plano

# ---------------------------------------------------------------- lugar
P = ['carregar 7', 'time set 3500', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}'); B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
F(-16, -60, 3, 16, -56, 3, 'stone_bricks'); F(-2, -60, 3, 2, -57, 3, 'air')
for x in range(-16, 17, 2): B(x, -55, 3, 'stone_brick_wall')
for _ in range(60): B(rnd.choice([x for x in range(-16, 17) if abs(x) > 2]), rnd.randint(-60, -56), 3, rnd.choice(['mossy_stone_bricks', 'cracked_stone_bricks', 'andesite']))
for x in (-3, 3): F(x - (x < 0), -60, 2, x + (x > 0), -54, 4, 'stone_bricks'); F(x - (x < 0), -53, 2, x + (x > 0), -53, 4, 'dark_oak_slab')
F(-2, -56, 3, 2, -55, 3, 'dark_oak_planks')
for x in (-2, 2): F(x, -60, 3, x, -57, 3, 'oak_log')
for x in (-3, 3): B(x, -56, 1, 'purple_wall_banner[facing=north]')
F(-1, -61, -22, 1, -61, 24, 'dirt_path'); F(-13, -61, 12, 13, -61, 13, 'dirt_path')
def casa(x, z, w, h, teto, porta=None):
    F(x, -60, z, x + 5, -60 + h, z + 4, w); F(x + 1, -60, z + 1, x + 4, -61 + h, z + 3, 'air'); [F(a, -60, b, a, -60 + h, b, 'oak_log') for a in (x, x + 5) for b in (z, z + 4)]; F(x + 2, -59, z, x + 3, -58, z, 'glass'); [F(x - 1, -59 + h + i, z - 1 + i, x + 6, -59 + h + i, z + 5 - i, teto[i % 2]) for i in range(3)]
for x, z, w in ((-9, 7, 'white_terracotta'), (5, 8, 'white_terracotta'), (-10, 15, 'yellow_terracotta'), (5, 16, 'white_terracotta')): casa(x, z, w, 3, ('spruce_planks', 'dark_oak_planks'))
# detalhes da vila dela: porta, floreira, chaminé com fumaça, venezianas
for x, z in ((-9, 7), (5, 8), (-10, 15), (5, 16)):
    B(x + 1, -60, z, 'spruce_door[facing=south,half=lower]'); B(x + 1, -59, z, 'spruce_door[facing=south,half=upper]')
    for a in (x + 2, x + 3): B(a, -60, z - 1, 'spruce_trapdoor[facing=north,half=top,open=false]'); B(a, -59, z - 1, rnd.choice(['potted_red_tulip', 'potted_allium', 'potted_dandelion']))
    F(x + 4, -56, z + 3, x + 4, -52, z + 3, 'bricks'); B(x + 4, -51, z + 3, 'campfire[lit=true]'); B(x + 4, -58, z - 1, 'wall_torch[facing=north]')
# muralha viva: trepadeira, arbusto, barris, lampiões
for x in range(-16, 17):
    if abs(x) > 4 and rnd.random() < .45: B(x, rnd.randint(-59, -56), 2, 'vine[south=true]'); 
    if abs(x) > 5 and rnd.random() < .5: B(x, -60, 2, rnd.choice(['flowering_azalea_leaves[persistent=true]', 'oak_leaves[persistent=true]', 'azalea_leaves[persistent=true]']))
for x, z, b in ((-5, 1, 'barrel[facing=up]'), (-6, 1, 'hay_block'), (-5, 0, 'composter'), (5, 1, 'barrel[facing=up]'), (6, 1, 'barrel[facing=north]'), (4, 0, 'pumpkin')): B(x, -60, z, b)
B(-5, -59, 1, 'lantern'); B(5, -59, 1, 'potted_cornflower')
for x, z in ((-2, -1), (2, -1), (-2, 6), (2, 6), (-2, 14), (2, 14), (-3, -6), (3, -6), (-3, -17), (3, -17)): F(x, -60, z, x, -59, z, 'oak_fence'); B(x, -58, z, 'lantern')
# poço e feirinha
F(-3, -60, 17, -1, -60, 19, 'cobblestone'); B(-2, -60, 18, 'water'); [F(a, -59, b, a, -58, b, 'oak_fence') for a in (-3, -1) for b in (17, 19)]; F(-3, -57, 17, -1, -57, 19, 'spruce_slab')
F(3, -60, 13, 5, -60, 13, 'barrel[facing=north]'); [B(a, -59, 13, c) for a, c in ((3, 'cake'), (4, 'potted_poppy'), (5, 'melon'))]; [F(a, -57, 12, a, -57, 14, c) for a, c in ((2, 'red_wool'), (3, 'white_wool'), (4, 'red_wool'), (5, 'white_wool'), (6, 'red_wool'))]; [F(a, -60, 14, a, -58, 14, 'oak_fence') for a in (2, 6)]
# caminho gasto
for _ in range(55): P.append(f'execute if block {(q := rnd.randint(-2, 2))} -61 {(w := rnd.randint(-22, 24))} dirt_path run setblock {q} -61 {w} ' + rnd.choice(['coarse_dirt', 'packed_mud', 'coarse_dirt', 'gravel']))
# ---- relevo em toda a volta: morros, serra com neve, rio, castelo, moinho e floresta
def morro(cx, cz, r, h, pedra=.75, neve=2., jeito=0):
    for y in range(h):
        q = r * (1 - y / h) ** (.62 if h < 24 else .85)
        for z in range(int(-q), int(q) + 1):
            w = math.sqrt(max(0, q * q - z * z)); a, b = int(w * (1 + .16 * math.sin(z * .7 + y * .5 + cx))), int(w * (1 + .16 * math.sin(z * .6 - y * .4 + cz))); f = y / h + rnd.uniform(-.06, .06)
            F(cx - a, -61 + y, cz + z, cx + b, -61 + y, cz + z, 'snow_block' if f > neve else 'stone' if f > pedra and rnd.random() < .8 else 'andesite' if f > pedra else 'grass_block')
for a in ((-30, 44, 17, 14), (28, 46, 16, 12), (-2, 58, 20, 13), (-34, 16, 13, 10), (35, 18, 14, 11), (-34, -12, 14, 11), (34, -10, 14, 10), (-26, -42, 16, 13), (27, -40, 16, 14), (2, -54, 20, 12)): morro(*a)
for a in ((-46, 72, 24, 40, .38, .72), (12, 82, 26, 48, .36, .70), (50, 66, 22, 36, .38, .74), (-44, -68, 24, 42, .38, .70), (6, -80, 27, 50, .36, .68), (48, -62, 22, 38, .38, .72)): morro(*a)
# rio com ponte atrás da sua vila
for x in range(-26, 27): c = -26 + round(1.6 * math.sin(x * .22)); F(x, -61, c - 2, x, -61, c + 2, 'water'); F(x, -62, c - 2, x, -62, c + 2, 'sand'); rnd.random() < .3 and B(x, -60, c + 3, 'sugar_cane') if 0 else None
F(-1, -60, -30, 1, -60, -22, 'spruce_slab'); [F(x, -60, -30, x, -60, -22, 'spruce_fence') for x in (-2, 2)]
for _ in range(16): P.append(f'execute if block {(q := rnd.randint(-24, 24))} -61 {(w := rnd.randint(-28, -24))} water run setblock {q} -60 {w} lily_pad')
# castelo no morro do fundo, visto pelo portão
Y0 = -49
F(-9, Y0, 52, 5, Y0 + 7, 62, 'stone_bricks'); F(-8, Y0 + 1, 53, 4, Y0 + 8, 61, 'air'); [B(x, Y0 + 8, 52, 'stone_bricks') for x in range(-9, 6, 2)]
for x, z, h in ((-10, 51, 14), (5, 51, 14), (-3, 60, 20)): F(x - 2, Y0, z - 2, x + 2, Y0 + h, z + 2, 'stone_bricks'); [F(x - 3 + k, Y0 + h + 1 + k, z - 3 + k, x + 3 - k, Y0 + h + 1 + k, z + 3 - k, 'purple_terracotta') for k in range(4)]; F(x, Y0 + h + 5, z, x, Y0 + h + 7, z, 'dark_oak_fence'); F(x + 1, Y0 + h + 6, z, x + 2, Y0 + h + 7, z, 'magenta_wool'); [B(x, Y0 + k, z - 2, 'glowstone') for k in (5, 9)]
# moinho no morro da direita, atrás da sua vila
F(24, -47, -40, 28, -38, -36, 'white_terracotta'); [F(23 + k, -37 + k, -41 + k, 29 - k, -37 + k, -35 - k, 'dark_oak_planks') for k in range(3)]; F(26, -45, -34, 26, -33, -34, 'oak_fence'); F(20, -39, -34, 32, -39, -34, 'oak_fence'); [F(*c, 'white_wool') for c in ((27, -38, -34, 28, -33, -34), (24, -45, -34, 25, -40, -34), (20, -38, -34, 25, -38, -34), (27, -40, -34, 32, -40, -34))]
arv = ((-13, 5, 'oak'), (13, 6, 'birch'), (0, 27, 'cherry'), (-14, 22, 'oak'), (13, 23, 'cherry'), (-10, -5, 'cherry'), (10, -6, 'oak'), (-12, -13, 'birch'), (12, -14, 'cherry'), (-6, -22, 'cherry'), (7, -21, 'birch'), (11, -21, 'oak'), (-13, -20, 'cherry'))
for x, z, a in arv: P.append(f'place feature minecraft:{a} {x} -60 {z}')
for _ in range(330):
    a = rnd.uniform(0, 6.283); r = rnd.uniform(19, 62) ; x, z = int(math.cos(a) * r), int(math.sin(a) * r)
    if abs(x) < 5 and -34 < z < 50 or -31 < z < -21 or -14 < x < 9 and 47 < z < 66 or 18 < x < 34 and -44 < z < -31: continue
    P.append(f'execute positioned {x} 0 {z} positioned over motion_blocking if block ~ ~-1 ~ grass_block run place feature minecraft:{rnd.choice(["oak", "birch", "cherry", "spruce", "oak", "fancy_oak"])} ~ ~ ~')
for _ in range(1100):
    x, z = (rnd.randint(-17, 17), rnd.randint(-24, 25)) if _ < 520 else (rnd.randint(-45, 45), rnd.randint(-48, 52))
    if abs(x) > 1 and not (z > -2 and z < 4 and abs(x) < 4) and not (-17 <= z < -8 and abs(x) < 8) and not (-3 < z + 18 < 3 and abs(x) < 4): P.append(f'execute positioned {x} 0 {z} positioned over motion_blocking_no_leaves if block ~ ~-1 ~ grass_block if block ~ ~ ~ air run setblock ~ ~ ~ ' + rnd.choice(['short_grass', 'short_grass', 'short_grass', 'fern', 'poppy', 'dandelion', 'azure_bluet', 'cornflower', 'oxeye_daisy', 'allium', 'pink_tulip', 'lily_of_the_valley']))
P += ['gamemode spectator @a', 'kill @e[type=item]']
# a sua vila, bloco por bloco, na ordem em que aparece
OB = []
def caixa_(x, z, l, p, h, parede, teto, canto='birch_log', janela='glass_pane'):
    for y in range(h):
        for a in range(l):
            for b in range(p):
                if a in (0, l - 1) or b in (0, p - 1): c = a in (0, l - 1) and b in (0, p - 1); porta = b == p - 1 and a == l // 2 and y < 2; OB.append((x + a, -60 + y, z + b, 'air' if porta else canto if c else 'glass' if y == 1 and b == p - 1 and a in (l // 2 - 1, l // 2 + 1) and l > 4 else parede))
    for i in range((p + 2) // 2):
        for a in range(-1, l + 1):
            for b in range(-1 + i, p + 1 - i): OB.append((x + a, -60 + h + i, z + b, teto))
caixa_(-7, -14, 5, 4, 3, 'pink_terracotta', 'cherry_planks', 'stripped_cherry_log'); n1 = len(OB); caixa_(3, -15, 5, 4, 3, 'light_blue_terracotta', 'warped_planks', 'stripped_birch_log'); caixa_(-3, -20, 6, 4, 3, 'yellow_terracotta', 'oak_planks')
for x in (-2, 2): OB += [(x, y, -10, 'stripped_cherry_log') for y in range(-60, -56)]
OB += [(x, -56, -10, 'cherry_planks') for x in range(-3, 4)] + [(s * x, -60, -10, 'cherry_fence[east=true,west=true]') for x in range(3, 8) for s in (-1, 1)] + [(-2, -55, -10, 'lantern'), (2, -55, -10, 'lantern')] + [(x, -60, -9, f) for x, f in ((-4, 'pink_tulip'), (-6, 'allium'), (3, 'white_tulip'), (5, 'pink_tulip'), (6, 'cornflower'))] + [(-2, -60, -12, 'potted_poppy'), (2, -60, -12, 'potted_allium')]
# capricho: floreiras, lampiões, trepadeiras de flor, hortinha, banco
OB += [(x, -59, z, 'wall_torch[facing=south]') for x, z in ((-6, -10), (4, -11), (6, -11))] + [(x, -60, z, b) for x, z, b in ((-6, -9, 'pink_tulip'), (-4, -9, 'azure_bluet'), (3, -10, 'potted_allium'), (7, -10, 'barrel[facing=up]'), (-7, -9, 'composter'), (-3, -13, 'cherry_stairs[facing=west]'), (2, -14, 'birch_stairs[facing=east]'))] + [(x, -57, -9, 'cherry_leaves[persistent=true]') for x in (-3, 3)] + [(x, -55, -10, 'flowering_azalea_leaves[persistent=true]') for x in (-3, -1, 1, 3)] + [(0, -55, -10, 'pink_wool')] + [(x, -61, z, b) for x in (-1, 0, 1) for z, b in ((-11, 'polished_andesite'), (-13, 'stone_bricks'))]
QOB = [OBRA + .05 + 3.9 * i / len(OB) for i in range(len(OB))]

# ---------------------------------------------------------------- quadros
quadros = []; ant = -1; o = 0
for k in range(N):
    t = k / QPS; cam, fov, plano = camera(t); ev = []
    while o < len(OB) and QOB[o] <= t:
        x, y, z, b = OB[o]; ev.append(f'bloco {x} {y} {z} {b}')
        if o % 5 == 0: ev.append(f'particula poof {x + .5} {y + .5} {z + 1.1} 0 .03 .02')
        o += 1
    a = dict(ela=ela(t, k), voce=voce(t, k), bracos=bracos(t, cam), p1=placa(t, 1), p2=placa(t, 2), p3=placa(t, 3)); a['simb'] = simbolo(t, a['ela'])
    for i in range(4): a[f'al{i}'] = boneco_aldeao(t, i)
    for i in range(4):
        if (30.5 < t < 33.5 or 53.6 < t < 55.6) and k % 3 == 0: ev.append(f'particula poof {a[f"al{i}"]["p"][0]:.2f} -59.9 {a[f"al{i}"]["p"][2]:.2f} 0 .02 0')
    if k == round(26.35 * QPS): ev += [f'particula poof {.98 + rnd.uniform(-.7, .7):.2f} {-57.2 + rnd.uniform(-.5, .5):.2f} -9.4 {rnd.uniform(-.05, .05):.2f} .02 .04' for _ in range(12)]
    if 48.9 < t < 51.8 and k % 13 == 0: ev.append(f'particula heart {rnd.choice([-1, 1]) * rnd.uniform(.4, .75):.2f} {rnd.uniform(-58.7, -58.1):.2f} -9.0 0 0 0')
    a['bola'] = dict(p=[linha(t, (33.2, -2.6), (36.2, 2.6)), -60.02 + abs(math.sin(t * 4)) * .28, -1.2], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=dict(g0=[0, 0, -t * 220, 0, 19, 0, .8, .8, .8])) if 33.2 < t < VILA else SUMIDO
    corte = k > 0 and plano != ant; ant = plano; quadros.append(dict(cam=r4(cam), fov=fov, corte=bool(corte), atores={n: limpa(v) for n, v in a.items()}, eventos=ev, hora=3500))
pl = lambda n, f, **x: bonecos.placa(SAIDA, n, f, **x)
vis = dict(ela=bonecos.moca(SAIDA, RAIZ / 'cenas/moca/skin.png'), voce=bonecos.voce_novo(SAIDA, RAIZ / 'cenas/voce/skin.png'), bracos=bonecos.so_bracos(SAIDA, RAIZ / 'cenas/voce/skin.png'), simb=bonecos.simbolos(SAIDA), p1=pl('p1', dict(a=[('ENTRAR: 0', '#ffffff', 190), ('TU: 10', '#ff5a4a', 300)])), p2=pl('p2', dict(a=[('AMIGO:', '#ffffff', 230), ('grátis', '#8dff6a', 250)], l=[('LOTADO', '#ff4a3a', 260)])), p3=pl('p3', dict(a=[('RESERVADO', '#ff9ac0', 170)]), larg=18, alt=8), bola=bonecos.item_solto(SAIDA, 'bola', 'minecraft:dead_bush'))
for i, q in enumerate(('farmer', 'librarian', 'fletcher', 'shepherd')): vis[f'al{i}'] = bonecos.aldeao(SAIDA, f'al{i}', q)
vis['bola']['apagado'] = True
for q in ('ela', 'voce', 'bracos'): vis[q]['luz'] = 12
for q in ('p1', 'p2', 'p3'): vis[q]['luz'] = 13
json.dump(dict(preparo=P, atores={n: dict(tipo='minecraft:zombie', visual=v) for n, v in vis.items()}, quadros=quadros), open(SAIDA / 'cena.json', 'w')); (SAIDA / 'shader_opcoes.txt').write_text(''); (SAIDA / 'camadas.json').write_text(json.dumps(dict(cor='eq=gamma=1.08:saturation=1.10')))

# ---------------------------------------------------------------- som
g = som.g; som.seco += passa(g.normal(0, 1, len(som.n)), 'band', [160, 700]) * .004 * som.curva((0, 1), (33, 1), (33.4, 7), (36, 7), (36.3, 1), (68, 1))
def alegre(a, b, v=.05, bt=.25, r=262, bat=0, mel=(0, 4, 7, 4, 9, 7, 4, None, 5, 9, 12, 9, 7, 5, 4, 2)):
    for i, t in enumerate(np.arange(a, b, bt)):
        q = mel[i % 16]
        if q is not None: som.pizz(t, r * 2 ** (q / 12), v)
        if i % 4 == 0: som.pizz(t, r / 2 * 2 ** ([0, 0, 5, 7][i // 4 % 4] / 12), v * 1.3)
        if bat:
            if i % 4 == 0: som.tambor(t, bat, 60)
            if i % 4 == 2: d = D(.09); som.por(passa(g.normal(0, 1, len(d)), 'high', 2500) * np.exp(-d * 45) * bat * .2, t, 1, .2)
def doce(a, b, v=.03):
    for i, t in enumerate(np.arange(a, b, 1.7)): c = ([0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17])[i % 4]; som.corda(t, min(2.0, b - t), [nota(q + 12) for q in c], v, .5, 1100); [som.sino(t + .42 * j, (nota(q + 24),), .022, 4, 1.0) for j, q in enumerate(c) if t + .42 * j < b]
alegre(.1, 16.4); alegre(16.9, 21.9, .045); alegre(OBRA, 26.15, .075, .19, 294, .8); alegre(FRENTE + .1, 30.5, .07, .19, 294, .7); alegre(30.6, 33.0, .06, .15, 330, .5); alegre(36.5, 42.2, .04, .27); doce(42.6, 52.0); alegre(52.3, 55.9, .06, .17, 330, .5); alegre(56.1, 60.0, .045); doce(60.0, 62.8, .028); alegre(62.9, 67.7, .055)
for t in (1.0, 4.3, 7.6): som.do_jogo(f'mob/villager/idle{1 + int(t) % 3}', t + .2, .05, .7)
for t, n in ((4.5, 'yes1'), (30.9, 'yes2'), (31.6, 'yes3'), (32.3, 'yes1'), (54.0, 'hit1'), (54.5, 'hit2'), (54.9, 'no1')): som.do_jogo(f'mob/villager/{n}', t, .07, .8)
for i, t in enumerate(np.arange(OBRA + .1, 26.1, .13)): som.do_jogo(f'dig/{"wood" if i % 3 else "stone"}{1 + i % 4}', t, .06, .8, .2)
for t in (26.35, VIRA + .5): som.do_jogo('dig/wood1', t, .2); som.batida(t, .35, 70, .5)
for t in np.arange(25.5, 26.2, .23): som.do_jogo('dig/wood3', t, .10)
for t in (8.0, 30.85, 47.75, 50.0, 52.3, 61.4): som.do_jogo('random/pop', t, .13)
d = D(.62)
for t, v, a_, b_ in ((15.05, .05, 500, 2600), (15.75, .06, 300, 1500)): som.por(passa(g.normal(0, 1, len(d)), 'band', [a_, b_]) * np.sin(np.pi * d / d[-1]) ** 1.5 * v, t, 1, .05)         # você puxando o ar
for t in (3.2, 15.4): som.sino(t, (1568, 2093, 2637), .035, 6)
for i, f in enumerate((1047, 1319, 1568, 2093)): som.sino(47.7 + i * .08, (f, f * 2.01), .045, 4)
for i, t in enumerate(np.arange(30.8, 33.4, .13)): som.do_jogo(f'step/grass{1 + i % 6}', t, .05, .8, .1)
for i, t in enumerate(np.arange(53.8, 55.6, .13)): som.do_jogo(f'step/grass{1 + i % 6}', t, .05, .8, .1)
som.fecha(SAIDA / 'som.wav', eco=.25); print(N, 'quadros', len(P), 'comandos', len(OB), 'blocos', len(palavras), 'palavras')
