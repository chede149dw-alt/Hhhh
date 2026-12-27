#!/usr/bin/env python3
"""Salvar ou consertar? Dois amigos ganham poderes de um meteoro e um deles quer "consertar" o mundo.

Uso: python3 ferramentas/poderes.py <pasta de saída>
"""
import json, math, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, str(Path(__file__).parent))
import bonecos
RAIZ = Path(__file__).resolve().parent.parent
V = RAIZ / 'cenas/poderes/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
QPS, SR, DUR = 30, 48000, 51.4
rnd = random.Random(5); N = int(DUR * QPS)

# ---------------------------------------------------------------- som: ferramentas e falas
def ler(arq, de=0, ate=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(de)] + (['-to', str(ate)] if ate else []) + ['-i', str(arq), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, check=True, capture_output=True).stdout, np.float32).copy()
indice = next(Path.home().glob('.gradle/caches/fabric-loom/assets/indexes/1.21.1*.json')); nomes = json.loads(indice.read_text())['objects']
def jogo(n): h = nomes[f'minecraft/sounds/{n}.ogg']['hash']; return ler(indice.parent.parent / 'objects' / h[:2] / h)
def pontas(x, s=.012): n = int(s * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def nivelar(x, a=.12): return x * a / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
def passa(x, tipo, f, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
seco = np.zeros(int(DUR * SR) + SR); sala = np.zeros_like(seco)
def por(x, t, v=1., eco=0.):
    i = int(t * SR); n = min(len(x), len(seco) - i); seco[i:i + n] += x[:n] * v; sala[i:i + n] += x[:n] * v * eco
CAI, ACENDE, RAIO, CLARAO, POP, POPG = 1.55, 2.15, 27.0, 32.6, 42.55, 43.75      # meteoro bate / poder acende / raios / tela branca / sol redondo / galinha redonda
falas = [('voce', 3.75, 'v', .0, 3.16), ('juca', 6.75, 'j', .0, 2.92), ('voce', 11.0, 'v', 4.1, 6.98), ('juca', 14.9, 'j', 4.12, 6.42), ('juca', 17.75, 'j', 7.57, 10.30), ('voce', 21.1, 'v', 7.85, 9.52), ('juca', 23.0, 'j', 11.42, 12.34),
         ('voce', 24.35, 'v', 10.54, 12.6), ('voce', RAIO, 'v', 13.45, 15.2), ('juca', RAIO + .15, 'j', 13.6, 15.38), ('voce', RAIO + 2.6, 'v', 13.6, 15.2), ('juca', RAIO + 2.75, 'j', 13.75, 15.38), ('voce', 35.2, 'v', 15.98, 18.73), ('juca', 38.2, 'j', 16.1, 18.7),
         ('voce', 44.85, 'v', 19.6, 21.36), ('juca', 46.75, 'j', 19.5, 24.0)]
trilhas = {}
for quem, t, a, de, ate in falas:
    x = nivelar(pontas(ler(V / f'{a}.mp3', de, ate)), .10 if RAIO <= t < 32 else .125)
    if quem == 'juca' and 14 < t < 24:       # o Juca com poder: a mesma voz com um grave por baixo
        g_ = np.interp(np.arange(int(len(x) / .75)) * .75, np.arange(len(x)), x)[:len(x)]; x = nivelar(x + .32 * passa(g_, 'low', 1200), .125)
    trilhas.setdefault(quem, np.zeros_like(seco))[int(t * SR):int(t * SR) + len(x)] += x; por(x, t, 1, .55 if 14 < t < 33 else .22)
def envelope(x): return np.clip(np.array([np.sqrt(np.mean(x[max(0, int((k / QPS - .03) * SR)):int((k / QPS + .03) * SR) + 1] ** 2)) for k in range(N + 1)]) / .15, 0, 1.3)
def macio(e, n): j = np.hanning(n); return np.convolve(e, j / j.sum(), 'same')
env = {q: envelope(x) for q, x in trilhas.items()}; lento = {q: macio(e, 9) for q, e in env.items()}; ml = {q: macio(e, 25) for q, e in env.items()}
baloes = [('voce', 3.75, 4.75, 'Juca...'), ('voce', 5.0, 6.6, 'eu tô sentindo|TUDO!'), ('juca', 6.75, 7.85, 'Eu também!'), ('juca', 7.9, 9.6, 'Até meu joelho|parou de doer!'), ('voce', 11.0, 11.9, 'Nossa!'), ('voce', 11.95, 13.9, 'Agora a gente pode|salvar o MUNDO!'),
          ('juca', 14.9, 17.2, 'O mundo não|precisa ser salvo.'), ('juca', 17.75, 19.3, 'Ele precisa ser...'), ('juca', 19.35, 20.6, 'CONSERTADO.'), ('voce', 21.1, 22.75, 'Juca...|não faz isso.'), ('juca', 23.0, 24.1, 'Eu preciso.'), ('voce', 24.35, 26.4, 'Então vai ter que|passar por mim.'),
          ('voce', 35.2, 35.95, 'Tá...'), ('voce', 36.0, 38.0, 'o que você queria|TANTO consertar?'), ('juca', 38.2, 39.45, 'O sol, mano...'), ('juca', 39.5, 41.0, 'ele é QUADRADO!'), ('voce', 44.85, 46.6, 'É... ficou|bom, hein?'),
          ('juca', 46.75, 47.75, 'E você aí?'), ('juca', 47.8, 49.0, 'Salvava o mundo...'), ('juca', 49.05, 50.2, 'ou consertava?'), ('juca', 50.25, 51.4, 'Segue e comenta!')]

# ---------------------------------------------------------------- contas de movimento
def suave(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * u * (u * (6 * u - 15) + 10)
def ch(t, *ks):
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * suave(t, a, b)
    return v
def linha(t, *ks):
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * min(1, (t - a) / (b - a))
    return v
def ruido(t, s): return (math.sin(t * 1.7 + s) + math.sin(t * 2.9 + s * 2.3) * .6 + math.sin(t * .8 + s * 5.1)) / 2.6
def mola(t, a, v=9, d=5): return 0 if t < a else 1 - math.exp(-(t - a) * d) * math.cos((t - a) * v * 2)
E = lambda sy=1, rx=0, ry=0, rz=0, dx=0, dy=0, dz=0, sx=1, sz=1: [rx, ry, rz, dx, dy, dz, sx, max(sy, .005), sz]
NADA = E(.005)
Z9 = [0] * 3; SUMIDO = dict(p=[0, -120, 0], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas={})
def solto(pecas, brilho=1): return dict(p=[0, -60, 0], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=brilho, pecas=pecas)
def M(x, y, z): return 16 * x, 24 - 16 * (y + 60), -16 * z               # mundo -> peça do boneco parado em (0, -60, 0)
def PC(q, sx=1, sy=1, sz=1, rx=0, ry=0, rz=0): a = M(*q); return [rx, ry, rz, a[0], a[1], a[2], sx, max(sy, .005), sz]
def risco(a, b, gros):
    """caixa de 14 pixels esticada de a até b"""
    d = [b[0] - a[0], -(b[1] - a[1]), -(b[2] - a[2])]; c = math.sqrt(sum(v * v for v in d)) or 1e-6; d = [v / c for v in d]
    return PC([(p + q) / 2 for p, q in zip(a, b)], gros, c * 16 / 14 + .05, gros, math.degrees(math.asin(max(-1, min(1, d[2])))), 0, math.degrees(math.atan2(-d[0], d[1])))

# ---------------------------------------------------------------- os dois. briga: separados em x (você do lado esquerdo da imagem)
PERTO, LONGE = 1.7, 3.7
def lugar(q, t):
    s = 1 if q == 'voce' else -1
    if t < 9.75: return [s * PERTO, -60 + ch(t, (ACENDE - .1, 0), (3.2, 1.0), (9.7, 1.0)) + .10 * math.sin(t * 2.2 + s) * suave(t, 2.6, 3.4), 0]
    if t < 14.2: return [s * PERTO, -60, 0]
    if t < CLARAO + .35: return [s * LONGE, -60 + ch(t, (18.9, 0), (19.8, .55 if s < 0 else 0), (24.9, .55 if s < 0 else 0), (25.6, .55), (60, .55)) + .05 * math.sin(t * 2.4 + s) * suave(t, 19.2, 20), 0]
    if t < 41.2: return [s * .62, -61.86, .9]
    return [0, -60, -.95 * s]          # olhando o sol, lado a lado
def rosto(t, q, k, bravo, espanto, triste=0, aceso=0, fecha=0):
    e, l = env[q][k], ml[q][k]; p = 1 if ((t + (0 if q == 'voce' else 1.4)) % 3.3) < .1 else 0; o = max(p, .25 * bravo, .45 * triste, fecha) * (1 - espanto)
    r = dict(boca=E(max(.28, e * 1.9, .8 * espanto), sx=.85 + .3 * min(1, e)), dentes=E(.01 if e < .25 and bravo < .9 else 1), palpD=E(o), palpE=E(o),
             sobD=E(1, rz=22 * bravo - 20 * triste, dy=.35 * bravo - .4 * l - .7 * espanto), sobE=E(1, rz=-22 * bravo + 20 * triste, dy=.35 * bravo - .4 * l - .7 * espanto))
    r.update(luzD=E(aceso if aceso > .02 else .005, sx=1 if aceso > .02 else .005), luzE=E(aceso if aceso > .02 else .005, sx=1 if aceso > .02 else .005)); return r
def treme(t): return ch(t, (RAIO - 1.2, 0), (RAIO, 1), (CLARAO, 1), (CLARAO + .1, 0))
def voce(t, k):
    m, l = lento['voce'][k], ml['voce'][k]; T = treme(t) * math.sin(t * 57) * 2
    giro = ch(t, (0, 0), (CAI, 0), (CAI + .3, 25), (2.9, 90), (3.5, 118), (6.5, 100), (9.6, 118)) if t < 9.75 else ch(t, (9.75, 168), (13.9, 158)) if t < 14.2 else 90 if t < CLARAO + .35 else 0 if t < 41.2 else (270 if t < 44.7 else 254)
    bravo = ch(t, (0, 0), (20.4, 0), (21, .35), (24, .5), (24.4, 1), (CLARAO, 1), (CLARAO + .1, 0)); esp = ch(t, (0, .3), (CAI - .5, 1), (3, .9), (4.6, .3), (6.4, .9), (6.8, .2), (10.6, 0), (10.9, 1), (13.8, .8), (14.2, 0), (18.9, 0), (19.2, .8), (20.6, .4), (21.4, 0), (42.4, 0), (42.6, 1), (44.4, .8), (44.8, 0)); tri = ch(t, (0, 0), (20.8, 0), (21.2, .9), (23.8, .6), (24.3, 0), (33, 0), (34.4, .7), (37.8, .6), (41, 0))
    ac = ch(t, (0, 0), (24.6, 0), (25.4, 1), (CLARAO, 1), (CLARAO + .2, 0)) + ch(t, (0, 0), (ACENDE, 0), (ACENDE + .15, 1), (3.55, 1), (3.75, 0))
    cab = [ch(t, (0, -22), (CAI, -16), (CAI + .2, 14), (2.6, -28), (3.6, 20), (4.8, 26), (5.4, 6), (6.2, -12), (9.6, 0), (9.8, -34), (10.9, -30), (11.2, 4), (13.9, -2), (14.2, 0), (24, 2), (24.5, 10), (RAIO, 8), (CLARAO, 8), (33, 0), (41.2, -12), (44.6, -10), (44.8, -4), (46, 4)) + m * 7 - l * 4 + ruido(t, 1) * 1.6 + T,
           ruido(t, 2) * 2.4 + math.sin(t * 7) * l * 4 + ch(t, (33, 0), (35.6, 0), (36.1, -34), (37.8, -30), (38.4, -34), (39.4, 0)), ch(t, (0, 0), (4, 6), (5.6, -6), (7, 9), (9.5, 0), (11.2, 8), (12.4, -8), (13.6, 6), (14.2, 0), (21, 0), (21.5, 9), (22.6, 7), (24.2, 0), (44.6, 0), (45, 10), (46.4, -4)) + math.sin(t * 6) * l * 3]
    d = [ch(t, (0, -6), (CAI - .3, -30), (CAI + .1, -120), (ACENDE, -40), (3.2, -58), (3.8, -74), (5.0, -78), (5.8, -56), (6.6, -20), (9.6, -10), (9.8, -168), (13.0, -172), (14.0, -160), (14.2, -5), (21.0, -5), (21.4, -62), (22.6, -56), (23.8, -8), (25.2, -8), (25.7, 38), (RAIO - .25, 46), (RAIO, -92), (CLARAO, -92), (33, -8), (41.2, -4), (45, -4), (45.4, -40), (46.4, -8)) - m * 5 + T, 0, ch(t, (0, 5), (ACENDE, 5), (ACENDE + .3, 40), (3.6, 12), (9.7, 8), (25.2, 8), (25.7, 24), (RAIO, 0), (CLARAO, 0), (33.2, 46), (41, 46), (41.2, 6)) + (3 if 9.8 < t < 14 else 0)]
    es = [ch(t, (0, -4), (CAI - .3, -30), (CAI + .1, -120), (ACENDE, -40), (3.2, -50), (3.8, -60), (5.0, -84), (5.8, -60), (6.6, -20), (9.6, -10), (11.0, -10), (11.4, -96), (12.4, -60), (13.2, -100), (14.0, -20), (14.2, -5), (25.2, -5), (25.7, -30), (RAIO, 28), (CLARAO, 28), (33, -8), (41.2, -4)) - m * 5 + T, 0, -ch(t, (0, 5), (ACENDE, 5), (ACENDE + .3, 40), (3.6, 12), (9.7, 8), (25.2, 8), (25.7, 26), (CLARAO, 26), (33.2, 40), (41, 40), (41.2, 6))]
    per = [ch(t, (0, 0), (ACENDE, 0), (3, 12), (9.6, 10), (9.7, 0), (25, 0), (25.7, 26), (CLARAO, 26), (CLARAO + .3, 0)), -ch(t, (0, 0), (ACENDE, 0), (3, 8), (9.6, 6), (9.7, 0), (25, 0), (25.7, 22), (CLARAO, 22), (CLARAO + .3, 0))]
    if 14.2 <= t < CLARAO + .35: d, es = [es[0], 0, -es[2]], [d[0], 0, -d[2]]          # de perfil, quem age é o braço de trás
    a = dict(p=lugar('voce', t), giro=giro, cabeca=cab, direito=d, esquerdo=es, pernas=per, brilho=1, pecas=rosto(t, 'voce', k, bravo, esp, tri, min(1, ac), 0 if t < 33 or t > 34.6 else 1))
    if CLARAO + .35 <= t < 41.2: a['tomba'] = [90, 0, 0, 0, .13, 0]
    return a
def juca(t, k):
    m, l = lento['juca'][k], ml['juca'][k]; T = treme(t) * math.sin(t * 61 + 1) * 2
    giro = ch(t, (0, 0), (CAI, 0), (CAI + .3, -25), (2.9, -90), (3.5, -100), (6.5, -118), (9.6, -118)) if t < 14.2 else (ch(t, (14.2, 90), (17.5, 90), (18.5, 270), (60, 270)) if t < CLARAO + .35 else 0 if t < 41.2 else (270 if t < 44.7 else 284))
    bravo = ch(t, (0, 0), (14.2, .3), (18.9, .6), (19.4, 1), (21, .7), (23, .2), (24.6, .4), (25.4, 1), (CLARAO, 1), (CLARAO + .1, 0), (39.2, 0), (39.5, .8), (40.9, .7), (41.2, 0)); esp = ch(t, (0, .3), (CAI - .5, 1), (3, .9), (6.6, .3), (7.9, .9), (9.4, .7), (10, 0), (46.6, 0), (46.9, .5), (48, 0)); tri = ch(t, (0, 0), (22.7, 0), (23, .8), (24.2, .6), (24.8, 0), (33, 0), (34.4, .5), (39.1, .4), (39.4, 0))
    ac = ch(t, (0, 0), (17.9, 0), (18.5, 1), (22.7, 1), (22.95, .0), (24.0, 0), (24.3, 1), (CLARAO, 1), (CLARAO + .2, 0)) + ch(t, (0, 0), (ACENDE, 0), (ACENDE + .15, 1), (3.55, 1), (3.75, 0))
    cab = [ch(t, (0, -22), (CAI, -16), (CAI + .2, 14), (2.6, -28), (3.6, -4), (6.7, 0), (7.6, -10), (8.2, 30), (9.2, 26), (9.6, 0), (14.2, 16), (16.4, 10), (17.6, 18), (18.5, 10), (19.3, 6), (19.5, -10), (20.8, -4), (22.8, -4), (23.4, 2), (24.2, -2), (RAIO, 0), (CLARAO, 8), (33, 0), (41.2, -12), (44.6, -10), (46.6, -2), (51, -4)) + m * 7 - l * 4 + ruido(t, 4) * 1.6 + T,
           ruido(t, 5) * 2.4 + math.sin(t * 7.6) * l * 4 + ch(t, (33, 0), (36.2, 0), (36.6, 30), (38.1, 26), (38.6, 0)), ch(t, (0, 0), (6.8, 8), (7.8, -8), (8.4, 6), (9.5, 0), (14.2, 0), (17.6, 0), (18.6, 7), (20.4, -6), (22.8, 0), (23.2, -8), (24.2, 0), (46.6, 0), (46.9, 11), (47.8, -9), (48.9, 9), (50.1, -8), (51, 6)) + math.sin(t * 6.4) * l * 3]
    d = [ch(t, (0, -4), (CAI - .3, -30), (CAI + .1, -120), (ACENDE, -40), (3.2, -50), (6.6, -30), (7.0, -90), (7.8, -70), (8.3, -34), (9.4, -30), (9.6, -8), (14.2, -3), (18.9, -3), (19.3, -20), (22.8, -14), (25.2, -8), (25.7, 38), (RAIO - .25, 46), (RAIO, -92), (CLARAO, -92), (33, -8), (39.0, -8), (39.4, -92), (40.9, -92), (41.2, -4), (41.7, -4), (42.2, -118), (43.2, -112), (43.6, -4), (46.6, -4), (47.0, -88), (48.0, -80), (48.4, -30), (49.0, -70), (50.1, -40), (50.4, -150), (51.4, -150)) - m * 5 + T, 0, ch(t, (0, 5), (ACENDE, 5), (ACENDE + .3, 40), (3.6, 12), (9.7, 8), (14.2, 4), (18.9, 4), (19.3, 38), (22.8, 26), (25.2, 8), (25.7, 24), (RAIO, 0), (CLARAO, 0), (33.2, 40), (38.9, 40), (39.3, 6), (50.3, 6)) + (16 * math.sin(t * 13) if t > 50.5 else 0)]
    es = [ch(t, (0, -4), (CAI - .3, -30), (CAI + .1, -120), (ACENDE, -40), (3.2, -50), (6.6, -20), (8.0, -10), (8.3, -40), (9.4, -36), (9.6, -8), (14.2, -3), (18.9, -3), (19.3, -20), (22.8, -14), (25.2, -8), (25.7, -30), (RAIO, 28), (CLARAO, 28), (33, -8), (41.2, -4), (47.8, -4), (48.2, -66), (49.0, -30), (49.4, -72), (50.2, -4)) - m * 5 + T, 0, -ch(t, (0, 5), (ACENDE, 5), (ACENDE + .3, 40), (3.6, 12), (9.7, 8), (14.2, 4), (18.9, 4), (19.3, 38), (22.8, 26), (25.2, 8), (25.7, 26), (CLARAO, 26), (33.2, 46), (41, 46), (41.2, 6))]
    per = [ch(t, (0, 0), (ACENDE, 0), (3, 8), (6.8, 8), (7.9, -34), (9.4, -30), (9.6, 0), (18.9, 0), (19.8, 10), (25, 8), (25.7, 26), (CLARAO, 26), (CLARAO + .3, 0)) + (14 * math.sin(t * 9) if 8.1 < t < 9.3 else 0), -ch(t, (0, 0), (ACENDE, 0), (3, 10), (9.6, 8), (9.7, 0), (25, 0), (25.7, 22), (CLARAO, 22), (CLARAO + .3, 0))]
    a = dict(p=lugar('juca', t), giro=giro, cabeca=cab, direito=d, esquerdo=es, pernas=per, brilho=1, pecas=rosto(t, 'juca', k, bravo, esp, tri, min(1, ac), 0 if t < 33 or t > 34.9 else 1))
    if CLARAO + .35 <= t < 41.2: a['tomba'] = [90, 0, 0, 0, .13, 0]
    return a

# ---------------------------------------------------------------- energia
def forca(q, t):       # tamanho da aura
    if q == 'voce': return ch(t, (0, 0), (ACENDE, 0), (ACENDE + .25, 1.5), (3.6, .55), (9.6, .5), (9.8, .8), (14, .7), (14.2, 0), (24.5, 0), (25.1, 1.0), (RAIO, 1.6), (CLARAO, 2.0), (CLARAO + .2, 0))
    return ch(t, (0, 0), (ACENDE, 0), (ACENDE + .25, 1.5), (3.6, .55), (9.6, .5), (9.7, 0), (14.2, 0), (17.9, 0), (18.8, .7), (19.35, .8), (19.5, 1.5), (22.7, .8), (24.3, .8), (25.2, 1.1), (RAIO, 1.6), (CLARAO, 2.0), (CLARAO + .2, 0))
MEIO = lambda t: 1.9 * math.sin((t - RAIO) * 2.1) * suave(t, 28, 29) * (1 - suave(t, 31, 31.8))
def encontro(t): return (MEIO(t), -58.35, 0.)
def zig(a, b, n, s, forca_):
    r = random.Random(s); pts = [a]
    for i in range(1, n): u = i / n; pts.append(tuple(a[j] + (b[j] - a[j]) * u + r.uniform(-1, 1) * forca_ * math.sin(math.pi * u) ** .5 for j in range(3)))
    return pts + [b]
def energia(q, t, k, cam):
    f = forca(q, t); pe = {}; s = 1 if q == 'voce' else -1; p = lugar(q, t); p = [p[0], p[1], p[2]]
    vx, vz = cam[0] - p[0], cam[2] - p[2]; dist = math.hypot(vx, vz); vx, vz = vx / dist, vz / dist; perto = dist < 4.5
    def tapa(x, z): return perto and (x - p[0]) * vx + (z - p[2]) * vz > .12      # entre a câmera e o corpo
    for i in range(18):
        if f < .03: pe[f's{i}'] = NADA; continue
        u = (t * (1.5 + .12 * (i % 5)) + i * .377) % 1; a = i * 2.4 + t * 1.1; r = (.62 + .12 * (i % 3)) * (1 - .35 * u) * (.8 + .2 * f)
        if tapa(math.cos(a) * r + p[0], math.sin(a) * r + p[2]): pe[f's{i}'] = NADA; continue
        h = math.sin(math.pi * u) ** .7 * f; pe[f's{i}'] = PC((p[0] + math.cos(a) * r, p[1] + .15 + u * 2.3 * f ** .5, p[2] + math.sin(a) * r), .55 * (1 - .5 * u), max(.02, h * .95), .55 * (1 - .5 * u), 0, i * 40 + t * 90)
    # pilar de luz quando o poder acende
    pi = ch(t, (ACENDE - .02, 0), (ACENDE + .12, 1), (ACENDE + .5, .8), (ACENDE + 1.1, 0)) + (.7 * ch(t, (25.15, 0), (25.3, 1), (25.9, 0)) if q == 'voce' else .7 * ch(t, (19.32, 0), (19.45, 1), (20.1, 0)))
    c0 = (p[0] - vx * 2.4 * perto, p[1] + 15, p[2] - vz * 2.4 * perto)
    pe['p0'] = PC(c0, 2.2 * pi, 62, 2.2 * pi, 0, t * 60) if pi > .02 else NADA; pe['p1'] = PC(c0, 2.2 * pi, 62, 2.2 * pi, 0, -t * 90) if pi > .02 else NADA
    # bola na mão e raio
    c = ch(t, (25.6, 0), (RAIO - .1, 1), (CLARAO, 1), (CLARAO + .1, 0)); mao = (p[0] - s * (ch(t, (25.6, -.75), (RAIO - .25, -.8), (RAIO, .95))), p[1] + ch(t, (25.6, .85), (RAIO - .25, .8), (RAIO, 1.42)), -.34 * s if False else 0)
    pul = 1 + .14 * math.sin(t * 34)
    if perto: c *= .5
    if q == 'voce' and 9.8 < t < 14: c = .8; mao = (p[0] - .2, p[1] + 2.35, -.05)
    for i in range(4): pe[f'o{i}'] = PC(mao, *[c * (1.05 + .3 * i) * pul] * 3, t * 170 + i * 40, t * 230 + i * 70, i * 30) if c > .02 else NADA
    r = ch(t, (RAIO, 0), (RAIO + .02, .02), (RAIO + .22, 1), (CLARAO + .3, 1)) if RAIO <= t < CLARAO + .35 else 0
    if r > .01:
        b = encontro(t); L = (b[0] - mao[0]) * r; g = (1 + .10 * math.sin(t * 47 + s)) * ch(t, (RAIO, .8), (RAIO + .4, 1.1), (30.6, 1.3), (CLARAO, 2.6)) * (.5 if perto else 1)
        for n, x in (('n', 1), ('m', 1), ('f', 1)): pe[n] = PC((mao[0] + L / 2, mao[1] + (b[1] - mao[1]) * .5, mao[2]), abs(L), g * x * 2.0, g * x * 2.0, t * 400 * s)
    else: pe.update(n=NADA, m=NADA, f=NADA)
    # relâmpagos
    segs = []; j = k // 2
    if q == 'juca' and 19.35 <= t < 22.7:
        for w, (x, z) in enumerate(((-9, -5), (-11, 4))):
            if (j * 7 + w * 3) % 5 < 3 or t < 19.7: segs += [zig((x + 3, -40, z), (x, -60, z), 6, j * 31 + w, 1.3)]
    if RAIO + .1 < t < CLARAO + .1:
        r_ = random.Random(j * 13 + s); b = encontro(t)
        for w in range(4): a = r_.uniform(0, 6.28); e = r_.uniform(1.6, 3.4 + 2 * suave(t, 30, 32)); segs.append(zig(b, (b[0] + math.cos(a) * e, b[1] + abs(math.sin(a)) * e * 1.3 - .7, b[2] + r_.uniform(-1.5, 1)), 3, j * 5 + w + s, .35))
    elif f > .3 and segs == []:
        r_ = random.Random(j * 17 + s)
        for w in range(3):
            a = r_.uniform(0, 6.28); y = p[1] + r_.uniform(.2, 1.7)
            if tapa(p[0] + math.cos(a + .45) * .7, p[2] + math.sin(a + .45) * .7): continue
            segs.append(zig((p[0] + math.cos(a) * .55, y, p[2] + math.sin(a) * .55), (p[0] + math.cos(a + .9) * .8, y + r_.uniform(-.5, .7), p[2] + math.sin(a + .9) * .8), 3, j + w, .14))
    i = 0
    for l in segs:
        gr = .30 if len(l) < 5 and t < RAIO else .7 if len(l) < 5 else 2.2
        for a, b in zip(l, l[1:]):
            if i < 24: pe[f'l{i}'] = risco(a, b, gr); i += 1
    for i in range(i, 24): pe[f'l{i}'] = NADA
    # onda no chão
    on = None
    for t0, onde, qual in ((CAI, (0, -59.8, 1), None), (ACENDE, (s * PERTO, -59.7, 0), None), (19.4, (-LONGE, -59.7, 0), 'juca'), (25.2, (LONGE, -59.7, 0), 'voce'), (RAIO + .24, (0, -58.4, 0), None)):
        if t0 <= t < t0 + .7 and qual in (None, q): on = (t - t0) / .7, onde
    for i in range(20):
        if not on: pe[f'a{i}'] = NADA; continue
        u, o = on; R = .6 + 9 * (1 - (1 - u) ** 2); a = i / 20 * 6.2832; pe[f'a{i}'] = PC((o[0] + math.cos(a) * R, o[1], o[2] + math.sin(a) * R), R * .68, 1.6 * (1 - u), 1.5 * (1 - u), 0, math.degrees(a) + 90)
    return solto(pe)
def meteoro(t):
    if t >= CAI: return SUMIDO
    u = (t / CAI) ** 1.25; a, b = (7., -34., 40.), (0., -60.2, 1.); d = [b[i] - a[i] for i in range(3)]; q = [a[i] + d[i] * u for i in range(3)]; pe = {}
    for i in range(3): pe[f'r{i}'] = PC(q, 7, 7, 7, t * 200, t * 140, i * 30)
    for i in range(14): w = i / 13; f = .8 + .3 * math.sin(t * 60 + i * 2); v = w * .42; pe[f'c{i}'] = PC([q[j] - d[j] * v * (.4 + .6 * u) + .25 * math.sin(t * 50 + i * 3 + j) for j in range(3)], *[(11 * (1 - w) + 1.6) * f] * 3, i * 40 + t * 300, i * 70, 0)
    return solto(pe)
# pedaços de chão e pedra: a montanha que você levanta e o que voa na briga
r0 = random.Random(3); ILHA = {'grama': [], 'pedra': []}
for y, R in ((3, 1.2), (2, 2.3), (1, 3.4), (0, 4.6), (-1, 3.9), (-2, 2.9), (-3, 1.8), (-4, .9)):
    for x in range(-5, 6):
        for z in range(-5, 6):
            h = math.hypot(x + .3 * math.sin(z * 2), z)
            if h <= R and (h > R - 1.5 or y in (3, -4)): ILHA['grama' if y >= 0 else 'pedra'].append((x, y, z))
VOA = [(r0.uniform(-9, 9), r0.uniform(-6, 6), r0.uniform(0, 1), r0.uniform(.35, 1.0), r0.uniform(0, 360)) for _ in range(44)]
def blocos(qual, t):
    pe = {}; n = 0
    if 9.75 <= t < 14.2:
        o = (PERTO + .2, -60 + ch(t, (9.75, 3.2), (11.2, 7.6), (14.2, 8.0)) + .12 * math.sin(t * 2), .6); g = math.radians(18 + t * 7)
        for x, y, z in ILHA[qual]: pe[f'g{n}'] = PC((o[0] + x * math.cos(g) - z * math.sin(g), o[1] + y, o[2] + x * math.sin(g) + z * math.cos(g)), 2, 2, 2, 0, math.degrees(g)); n += 1
    elif 19.4 <= t < CLARAO + .35:
        for i, (x, z, at, tam, gi) in enumerate(VOA):
            if (i % 2 == 0) != (qual == 'grama') or abs(x) < 6.2 and -9 < z + 1.5 < 2.6: continue
            v = max(0, t - 19.5 - at * 3.2); y = -60.6 + min(4.5 + 3 * at, 1.9 * v ** .8) * suave(v, 0, .5) + .15 * math.sin(t * 2 + i); vai = suave(t, RAIO, CLARAO)
            pe[f'g{n}'] = PC((x * (1 + .5 * vai), y + 2 * vai, z * (1 + .5 * vai) + 1.5), tam * 1.5, tam * 1.5, tam * 1.5, gi + t * 30, gi * 2 + t * 40, 0); n += 1
    elif CAI <= t < CAI + 1.6:
        for i, (x, z, at, tam, gi) in enumerate(VOA[:30]):
            if (i % 2 == 0) != (qual == 'grama'): continue
            v = t - CAI; a = gi; vel = 3 + 6 * at; pe[f'g{n}'] = PC((math.cos(a) * vel * v, -60 + (5 + 5 * at) * v - 9 * v * v, 1 + math.sin(a) * vel * v), tam, tam, tam, gi + t * 300, gi + t * 200, 0); n += 1
    return solto(pe, 0) if pe else SUMIDO
def bola_choque(t):
    if not RAIO + .2 < t < CLARAO + .35: return SUMIDO
    b = encontro(t); g = ch(t, (RAIO + .2, .4), (RAIO + .5, 1.3), (30.6, 1.8), (32.0, 3.2), (CLARAO + .1, 9)) * (1 + .10 * math.sin(t * 41))
    pe = {f'o{i}': PC(b, *[g * (1.4 + .42 * i)] * 3, t * 210 + i * 45, t * 160 + i * 65, i * 45 + t * 90) for i in range(4)}
    return solto(pe)
SOLP = (43., -52.5, 0.)
def sol(t):
    if t < 41.0: return SUMIDO
    m = mola(t, POP, 7, 6); r = m if t >= POP else 0; q = 1 - suave(t, POP - .05, POP + .02); y = 24; g = 1.02 + .02 * math.sin(t * 2); dsol = 1.35
    pe = dict(quad=E(2 * q * dsol, dy=y, sx=q * dsol + .001), quadh=E(2 * q * dsol, dy=y, sx=q * dsol + .001), disco=E(max(r, .005) * dsol, dy=y, sx=max(r, .005) * dsol), halo=E(max(r, .005) * g * dsol, dy=y, sx=max(r, .005) * g * dsol, rz=t * 14))
    for v in pe.values(): v[5] = 82          # o boneco fica perto da câmera (longe, o jogo pode não desenhar) e só as peças vão para o horizonte
    return dict(p=[SOLP[0] - 41, SOLP[1] + ch(t, (41, -1.6), (POP, 0), (51, 1.6)), 0], giro=90, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=pe)
def galinha(t):
    if not 42.7 < t < POPG: return SUMIDO
    z = linha(t, (42.7, -2.7), (43.55, -.1), (43.8, 0)); anda = t < 43.55; p = t * 9; pe = dict(tronco=E(1), pescoco=E(1, dz=-.3 * math.sin(p) * anda), cara=E(1, ry=0), pD=E(1, rx=34 * math.sin(p) * anda), pE=E(1, rx=-34 * math.sin(p) * anda), oculos=E(.005, sx=.005))
    return dict(p=[4.0, -60, z], giro=ch(t, (42.7, 0), (43.45, 0), (43.6, 90)), cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=pe)
def bola(t):
    if t < POPG or 44.7 <= t < 47.3: return SUMIDO
    s = max(.05, mola(t, POPG, 8, 6)); v = max(0, t - POPG - .35)
    if t < 44.7: p = [4.0, -60 + abs(math.sin(v * 9)) * .25 * math.exp(-v), 2.6 * v ** 1.3]; giro = ch(t, (POPG, 90), (POPG + .3, 90), (POPG + .5, 0)); rx = v * 330
    else: v = t - 47.3; p = [-2.0, -60 + abs(math.sin(v * 5)) * .10, 3.4 - 1.5 * v]; giro = 180; rx = v * 230
    return dict(p=p, giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=dict(bola=E(s, rx=rx, sx=s, sz=s)))

# ---------------------------------------------------------------- planos: (início, fim, câmera no começo e no fim, alvo no começo e no fim, lente)
def rost(q, t): p = lugar(q, t); return (p[0], p[1] + 1.62, p[2])
def closeup(q, t, d0, d1, lado=.35, alto=0., mira=0.):
    """de frente, um pouco do lado da câmera (z negativo)"""
    f = rost(q, t); s = -1 if q == 'voce' else 1
    return ((f[0] + s * d0 * .88, f[1] + alto, f[2] - d0 * lado * 1.25), (f[0] + s * d1 * .88, f[1] + alto, f[2] - d1 * lado * 1.25), (f[0], f[1] - .12 + mira, f[2]), (f[0], f[1] - .06 + mira, f[2]))
VO, JU = (LONGE, -58.4, 0), (-LONGE, -58.4, 0)
PLANOS = [(0, CAI + .05, (.2, -58.9, -7.4), (0, -59.0, -6.4), (1.2, -55.4, 6), (0, -57.0, 4), 66), (CAI + .05, 3.6, (0, -59.2, -8.6), (0, -59.1, -7.2), (0, -57.6, 0), (0, -57.4, 0), 60),
          (3.6, 6.65, *closeup('voce', 4.6, 2.1, 1.65, .42), 50), (6.65, 8.05, *closeup('juca', 7.2, 1.95, 1.7, .42), 50), (8.05, 9.75, *closeup('juca', 8.6, 3.0, 2.75, .42, -.35, -.6), 50),
          (9.75, 11.35, (.4, -59.4, -7.8), (.1, -59.3, -9.4), (PERTO, -56.0, 0), (PERTO, -53.8, 0), 66), (11.35, 14.2, (PERTO - .7, -58.9, -2.5), (PERTO - .5, -58.8, -2.05), (PERTO, -57.95, 0), (PERTO, -57.95, 0), 58),
          (14.2, 17.5, (1.6, -58.75, -1.0), (-1.2, -58.65, -.75), (-LONGE, -58.5, 0), (-LONGE, -58.45, 0), 48), (17.5, 20.75, (-LONGE + 2.6, -58.55, -.9), (-LONGE + 1.75, -58.35, -.75), (-LONGE, -58.4, 0), (-LONGE, -57.98, 0), 48),
          (20.75, 21.45, (.8, -59.3, -14.8), (.3, -59.2, -14.2), (0, -56.6, 0), (0, -56.6, 0), 58), (21.45, 22.9, *closeup('voce', 22, 1.95, 1.7, .42), 50), (22.9, 24.25, *closeup('juca', 23.5, 1.85, 1.55, .36, -.22), 46),
          (24.25, 26.0, *closeup('voce', 24.6, 2.0, 2.5, .42, -.5, .05), 54), (26.0, RAIO + .75, (-.8, -59.4, -15.4), (0, -59.3, -14.2), (0, -56.4, 0), (0, -56.8, 0), 58),
          (RAIO + .75, 28.75, (LONGE + 2.6, -57.7, -1.35), (LONGE + 2.2, -57.8, -1.2), (-3, -58.4, 0), (-3, -58.4, 0), 60), (28.75, 29.65, *closeup('voce', 29, 1.9, 1.55, .55, -.1), 50), (29.65, 30.55, *closeup('juca', 29, 1.9, 1.55, .55, -.1), 50),
          (30.55, CLARAO + .35, (3.6, -59.3, -13.6), (-3.2, -58.8, -11.6), (0, -57.0, 0), (0, -57.2, 0), 62),
          (CLARAO + .35, 38.1, (.0, -56.3, .45), (.0, -57.7, .30), (0, -62, .05), (0, -62, -.15), 58), (38.1, 41.2, (-1.35, -59.95, .55), (-1.2, -60.15, .40), (-.60, -61.62, -.52), (-.60, -61.58, -.54), 50),
          (41.2, 44.7, (-5.0, -58.4, -.0), (-4.4, -58.5, 0), (10, -57.4, 0), (10, -57.2, 0), 52), (44.7, 46.65, (2.4, -58.45, -1.65), (2.05, -58.42, -1.5), (0, -58.46, -.95), (0, -58.44, -.95), 48),
          (46.65, 60, (2.9, -58.75, 1.7), (2.5, -58.6, 1.6), (0, -58.78, .7), (0, -58.68, .75), 50)]
TREM = ((CAI, 1.6, 3.2), (ACENDE, .7, 3), (19.38, .9, 3), (25.2, .7, 3), (RAIO + .22, 1.0, 1.6), (POP, .25, 6))
def camera(t):
    for i, (a, b, c0, c1, m0, m1, fov) in enumerate(PLANOS):
        if t < b or i == len(PLANOS) - 1:
            u = min(1, (t - a) / (min(b, DUR) - a)); u = u * u * (3 - 2 * u) * .5 + u * .5; c = [p + (q - p) * u for p, q in zip(c0, c1)]; m = [p + (q - p) * u for p, q in zip(m0, m1)]
            tr = sum(f * math.exp(-(t - q) * d) for q, f, d in TREM if t >= q) + ch(t, (9.75, 0), (9.9, .25), (11, .15), (11.4, 0)) + ch(t, (RAIO, 0), (RAIO + .3, .35), (30.6, .45), (CLARAO, 1.1), (CLARAO + .3, 0))
            c = [c[0] + ruido(t, 11) * .014 + tr * .05 * math.sin(t * 71), c[1] + ruido(t, 14) * .014 + tr * .05 * math.sin(t * 83 + 1), c[2]]; dx, dy, dz = (m[j] - c[j] for j in range(3))
            return [c[0], c[1] - 1.62, c[2], math.degrees(math.atan2(-dx, dz)) + ruido(t, 12) * .25 + tr * .7 * math.sin(t * 47), -math.degrees(math.atan2(dy, math.hypot(dx, dz))) + ruido(t, 13) * .2 + tr * .7 * math.sin(t * 59 + 2)], fov, i

# ---------------------------------------------------------------- lugar: clareira cercada de montes; a leste fica aberto para o sol
P = ['time set 18000', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}')
B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
def morro(cx, cz, r, h):
    for y in range(h):
        q = r * math.sqrt(1 - y / h)
        for z in range(int(-q), int(q) + 1): w = int(math.sqrt(max(0, q * q - z * z))); F(cx - w, -61 + y, cz + z, cx + w, -61 + y, cz + z, 'stone' if y > h * .62 and rnd.random() < .7 else 'grass_block' if rnd.random() < .9 else 'moss_block')
for a in ((-6, 40, 15, 16), (15, 44, 14, 11), (-28, 34, 15, 20), (30, 34, 13, 9), (-40, 8, 14, 17), (-42, -16, 14, 13), (-26, -34, 14, 12), (46, 24, 12, 8), (46, -22, 13, 9), (24, -38, 14, 11), (0, -46, 13, 9), (62, 6, 13, 5), (60, -8, 11, 4)): morro(*a)
for q in range(46):
    a = rnd.uniform(0, 6.28); r = rnd.uniform(15, 34); x, z = int(math.cos(a) * r), int(math.sin(a) * r)
    if x > 6 and abs(z) < 11 or z < 0 and abs(x) < 9 and z > -20: continue
    P.append(f'execute positioned {x} -40 {z} positioned over motion_blocking run place feature minecraft:{rnd.choice(["oak", "spruce", "birch", "oak", "pine"])} ~ ~ ~')
for q in range(150):
    x, z = rnd.randint(-15, 16), rnd.randint(-13, 15)
    if math.hypot(x, z) > 3.2 and (z > 2 or abs(x) > 9): P.append(f'execute if block {x} -60 {z} air run setblock {x} -60 {z} ' + rnd.choice(['short_grass', 'short_grass', 'short_grass', 'fern', 'poppy', 'dandelion', 'oxeye_daisy', 'azure_bluet']))
P += ['gamemode spectator @a', 'kill @e[type=item]']
def cratera(R, fundo, brilhos=False):
    ev = []
    for x in range(-9, 10):
        for z in range(-8, 10):
            h = math.hypot(x, z - (1 if brilhos else 0)) + .4 * math.sin(x * 2.1 + z * 1.7)
            if h > R + 1.4: continue
            ev.append(f'bloco {x} -60 {z} air')
            if h > R: ev.append(f'bloco {x} -61 {z} {rnd.choice(["coarse_dirt", "gravel", "cobbled_deepslate", "coarse_dirt"])}'); continue
            for y in range(1, 1 + (fundo if h < R * .72 else 1)): ev.append(f'bloco {x} {-60 - y} {z} air')
            y = -61 - (fundo if h < R * .72 else 1); ev.append(f'bloco {x} {y} {z} {rnd.choice(["coarse_dirt", "blackstone", "gravel", "cobbled_deepslate"])}')
    return ev

# ---------------------------------------------------------------- quadros
quadros, feitos = [], set(); ant = -1
def uma(n, q, t):
    if t >= q and n not in feitos: feitos.add(n); return True
    return False
r4 = lambda v: [round(float(a), 4) for a in v]
def limpa(d): return {k: ({n: r4(x) for n, x in v.items()} if k == 'pecas' else r4(v) if isinstance(v, (list, tuple)) else round(float(v), 4)) for k, v in d.items()}
for k in range(N):
    t = k / QPS; cam, fov, plano = camera(t); ev = []
    for i, (q, a, b, s) in enumerate(baloes):
        if uma(f'f{i}', a, t): ev.append(f'fala {q} {s}')
        if uma(f'c{i}', b, t) and not any(o[0] == q and abs(o[1] - b) < .06 for o in baloes): ev.append(f'cala {q}')
    if uma('cai', CAI, t):
        ev += cratera(1.7, 1, True) + ['bloco 0 -61 1 crying_obsidian', 'bloco 1 -62 1 sea_lantern', 'bloco -1 -62 1 amethyst_block', 'bloco 0 -60 1 air', 'bloco -1 -61 1 amethyst_cluster', 'bloco 1 -61 1 light[level=13]']
        ev += [f'particula {rnd.choice(["explosion", "large_smoke", "campfire_cosy_smoke", "lava"])} {rnd.uniform(-2, 2):.2f} {rnd.uniform(-59.8, -58):.2f} {rnd.uniform(0, 2.5):.2f} {rnd.uniform(-.2, .2):.2f} {rnd.uniform(.02, .2):.2f} {rnd.uniform(-.1, .2):.2f}' for _ in range(46)]
    if uma('mundo', CLARAO + .22, t): ev += cratera(6.2, 2) + ['bloco 0 -59 0 light[level=14]']
    if uma('chao', 41.15, t): ev += ['bloco 0 -59 0 air'] + [f'bloco {x} {y} {z} {"grass_block" if y == -61 else "dirt"}' for x in range(-9, 10) for z in range(-8, 10) for y in (-62, -61)] + [f'bloco {x} -63 {z} dirt' for x in range(-9, 10) for z in range(-8, 10)]
    if 25.2 < t < CLARAO or 9.8 < t < 11.3:
        for q in (('voce',) if t < 12 else ('voce', 'juca')): p = lugar(q, t); a = rnd.uniform(0, 6.28); ev.append(f'particula {rnd.choice(["poof", "crit", "electric_spark"])} {p[0] + math.cos(a) * 1.1:.2f} -59.8 {math.sin(a) * 1.1:.2f} {math.cos(a) * .15:.2f} .14 {math.sin(a) * .15:.2f}')
    if RAIO + .25 < t < CLARAO and not 28.3 < t < 30.5:
        b = encontro(t)
        for _ in range(3): a = rnd.uniform(0, 6.28); ev.append(f'particula {rnd.choice(["end_rod", "electric_spark", "firework"])} {b[0]:.2f} {b[1]:.2f} {b[2]:.2f} {math.cos(a) * .22:.2f} {rnd.uniform(-.05, .3):.2f} {math.sin(a) * .22:.2f}')
    if CLARAO + .5 < t < 40.8 and k % 6 == 0: a = rnd.uniform(0, 6.28); r = rnd.uniform(1.9, 4.2); ev.append(f'particula campfire_cosy_smoke {math.cos(a) * r:.2f} -61.6 {math.sin(a) * r:.2f} 0 {rnd.uniform(.02, .05):.3f} 0')
    if uma('popg', POPG, t): ev += [f'particula poof {4 + rnd.uniform(-.4, .4):.2f} {-59.6 + rnd.uniform(-.3, .4):.2f} {rnd.uniform(-.4, .4):.2f} {rnd.uniform(-.08, .08):.2f} .05 {rnd.uniform(-.08, .08):.2f}' for _ in range(14)]
    if uma('pop', POP, t): ev += [f'particula electric_spark {.75 + rnd.uniform(-.2, .2):.2f} -57.9 {1.2 + rnd.uniform(-.2, .2):.2f} {rnd.uniform(-.1, .1):.2f} {rnd.uniform(-.1, .1):.2f} {rnd.uniform(-.1, .1):.2f}' for _ in range(12)]
    at = dict(voce=voce(t, k), juca=juca(t, k), azul=energia('voce', t, k, cam), roxo=energia('juca', t, k, cam), choque=bola_choque(t), meteoro=meteoro(t), grama=blocos('grama', t), pedra=blocos('pedra', t), sol=sol(t), galinha=galinha(t), bola=bola(t))
    corte = k > 0 and plano != ant; ant = plano; tomba = {n: a.pop('tomba') for n, a in at.items() if 'tomba' in a}
    ats = {n: limpa(a) for n, a in at.items()}
    for n, v in tomba.items(): ats[n]['tomba'] = v
    quadros.append(dict(cam=r4(cam), fov=fov, corte=bool(corte), atores=ats, eventos=ev, hora=18000 if t < CLARAO + .35 else int(ch(t, (33, 23250), (51, 23500)))))
vis = dict(voce=bonecos.voce(SAIDA, RAIZ / 'cenas/pizzaria/skin.png'), juca=bonecos.juca_skin(SAIDA, RAIZ / 'cenas/poderes/juca-skin.png'), azul=bonecos.energia(SAIDA, 'azul', '#1f7dff', '#0a2f8c'), roxo=bonecos.energia(SAIDA, 'roxo', '#a02bff', '#4a0a8c'), choque=bonecos.energia(SAIDA, 'choque', '#c9a0ff', '#4a3aa0'),
           meteoro=bonecos.meteoro(SAIDA), grama=bonecos.item_solto(SAIDA, 'grama', 'minecraft:grass_block'), pedra=bonecos.item_solto(SAIDA, 'pedra', 'minecraft:stone'), sol=bonecos.sol_novo(SAIDA), galinha=bonecos.galinha(SAIDA), bola=bonecos.galinha_bola(SAIDA))
for q in ('grama', 'pedra'): vis[q]['apagado'] = True
for q in ('voce', 'juca'): vis[q]['luz'] = 11
json.dump(dict(preparo=P, atores={n: dict(tipo='minecraft:zombie', visual=v) for n, v in vis.items()}, quadros=quadros), open(SAIDA / 'cena.json', 'w'))
(SAIDA / 'shader_opcoes.txt').write_text('XLIGHT_R=0.95\nXLIGHT_G=1.05\nXLIGHT_B=1.25\nLIGHT_COLOR_MULTS=true\nATM_COLOR_MULTS=true\nLIGHT_NIGHT_I=2.00\nATM_NIGHT_I=1.90\nNIGHT_NEBULAE=1\nNIGHT_NEBULA_I=120\nNIGHT_STAR_AMOUNT=3\n')
(SAIDA / 'camadas.json').write_text(json.dumps(dict(brilho=.4, clarao=[[CAI, .03, .45, .9], [ACENDE, .04, .3, .5], [19.35, .03, .25, .35], [RAIO + .2, .04, .35, .6], [CLARAO - .1, .45, 1.1, 1], [POP, .03, .3, .35]])))

# ---------------------------------------------------------------- som: trilha e efeitos, tudo sintetizado aqui ou do próprio jogo
n = np.arange(len(seco)) / SR; g = np.random.default_rng(9); curva = lambda *ks: np.interp(n, [a for a, _ in ks], [b for _, b in ks]); D = lambda s: np.arange(int(s * SR)) / SR
def batida(t, v, f=42, dur=1.7, eco=.7): d = D(dur); por(((np.sin(2 * np.pi * (f * d + 6 * (1 - np.exp(-d * 11)))) * np.exp(-d * 2.6) + passa(g.normal(0, 1, len(d)), 'low', 500) * np.exp(-d * 16) * 1.2)).astype(np.float32), t, v * .6, eco)
def tambor(t, v, f=62): d = D(.55); por(((np.sin(2 * np.pi * (f * d + 2.4 * (1 - np.exp(-d * 28)))) * np.exp(-d * 8) + passa(g.normal(0, 1, len(d)), 'band', [150, 1400]) * np.exp(-d * 34) * .7)).astype(np.float32), t, v * .34, .5)
def sobe(a, b, v, f0=200, f1=5000):
    d = D(b - a); u = d / (b - a); x = g.normal(0, 1, len(d)); y = sum(passa(x, 'band', [f0 * (f1 / f0) ** (i / 5), f0 * (f1 / f0) ** ((i + 1) / 5)]) * np.exp(-((u * 5 - i - .5) / .9) ** 2) for i in range(5)); por(pontas((y * u ** 2 * v).astype(np.float32), .02), a, 1, .4)
def corda(t, dur, fs, v, abre=.5, corte=1400):
    d = D(dur); x = np.zeros(len(d))
    for f in fs:
        for q in (.996, 1.0, 1.0045): x += ((f * q * d + g.uniform()) % 1 - .5)
    por(pontas((passa(x, 'low', corte) * np.clip(d / abre, 0, 1) * np.clip((dur - d) / .5, 0, 1) * v / len(fs)).astype(np.float32), .03), t, 1, .6)
def sino(t, fs, v=.05, dec=5, dur=1.2): d = D(dur); por((sum(np.sin(2 * np.pi * f * d) / (i + 1) for i, f in enumerate(fs)) * np.exp(-d * dec) * v).astype(np.float32), t, 1, .9)
def eletrico(t, dur, v): d = D(dur); por(pontas((passa(g.normal(0, 1, len(d)) * (g.random(len(d) // 480 + 1).repeat(480)[:len(d)] > .55), 'band', [1200, 6500]) * v).astype(np.float32), .01), t, 1, .5)
nota = lambda q: 110 * 2 ** (q / 12)
seco += passa(g.normal(0, 1, len(n)), 'band', [160, 700]) * .006                                                   # vento
grilo = passa(g.normal(0, 1, len(n)), 'band', [4300, 4800]) * (np.sin(2 * np.pi * 19 * n) > 0) * (np.sin(2 * np.pi * .8 * n) > -.1); seco += grilo * .007 * curva((0, 0), (14.2, 0), (14.6, 1), (17.6, 1), (17.9, 0), (60, 0))
seco += passa(g.normal(0, 1, len(n)), 'low', 110) * .55 * curva((0, .3), (CAI, 1.1), (CAI + .1, .2), (3, 0), (9.7, 0), (9.9, .7), (11.3, .3), (12, 0), (19.3, 0), (19.5, .7), (21, .25), (25, .3), (RAIO, .5), (RAIO + .3, .9), (CLARAO, 1.4), (CLARAO + .6, .1), (34, 0), (60, 0))
d = D(CAI); por((np.sin(2 * np.pi * np.cumsum(1500 - 950 * (d / CAI) ** 1.4) / SR) * .035 * (d / CAI) ** 1.3 + passa(g.normal(0, 1, len(d)), 'band', [300, 1800]) * .10 * (d / CAI) ** 2).astype(np.float32), 0, 1, .4)
batida(CAI, 1.4, 36, 2.4); por(nivelar(jogo('random/explode1'), .24), CAI, 1, .8); batida(ACENDE, .8, 50); corda(ACENDE, 1.5, [nota(0), nota(7), nota(12), nota(16)], .16, .05, 2600); eletrico(ACENDE, .8, .05)
for a, b, v in ((ACENDE, 9.6, .008), (9.8, 14.1, .008), (18, 22.7, .013), (24.4, 26, .012)):                               # zumbido da aura
    d = D(b - a); por(pontas((passa(((55 * d) % 1 - .5) + ((82.6 * d) % 1 - .5), 'low', 700) * (1 + .4 * np.sin(2 * np.pi * 9 * d)) * v * 3).astype(np.float32), .2), a, 1, .2); eletrico(a + .4, b - a - .4, v * .7)
corda(3.7, 5.8, [nota(0), nota(7), nota(16)], .045, 1.5, 900)
batida(9.78, .9, 34, 2.2); por(nivelar(jogo('random/explode3'), .12), 9.78, .8, .6)
for i, c in enumerate(([0, 7, 12, 16], [5, 12, 17, 21], [7, 14, 19, 23])): corda(9.8 + i * 1.45, 1.7, [nota(q) for q in c], .10, .15, 2200)     # heroico
for a in (9.8, 10.55, 11.25, 11.6, 12.7, 13.05): tambor(a, .8)
batida(14.2, .55, 30, 2.6)
seco += np.sin(2 * np.pi * 36.7 * n) * .07 * curva((0, 0), (14.4, 0), (16.5, 1), (19.2, 1.2), (19.4, 0), (21.2, .7), (24.9, 1), (25.2, 0), (60, 0))
corda(17.0, 2.35, [nota(-7), nota(-6)], .06, 2.0, 700); sobe(18.2, 19.35, .12)
batida(19.36, 1.5, 32, 2.6); por(nivelar(jogo('ambient/weather/thunder1'), .16), 19.36, 1, .5); por(nivelar(jogo('item/trident/thunder1'), .10), 19.4, 1, .5); corda(19.36, 1.5, [nota(-12), nota(-9), nota(-5), nota(0)], .15, .03, 1800)
for i, a in enumerate(np.arange(21.4, 25.0, .78)): batida(a, .34, 46, .5, .3); batida(a + .2, .22, 44, .4, .3)              # coração
corda(22.9, 2.2, [nota(-12), nota(0), nota(3)], .05, .8, 900)
batida(25.2, .9, 44); corda(25.2, 1.9, [nota(-4), nota(0), nota(3), nota(8)], .09, .2, 1800); sobe(25.4, RAIO, .20, 250, 7000)
batida(RAIO, 1.1, 40); batida(RAIO + .22, 1.5, 30, 2.6); por(nivelar(jogo('random/explode2'), .20), RAIO + .22, 1, .7)
d = D(CLARAO + .35 - RAIO); por(pontas((passa(np.sign(np.sin(2 * np.pi * (92 + 26 * d / d[-1]) * d)) * .5 + g.normal(0, 1, len(d)) * .55, 'band', [90, 2400]) * (.05 + .05 * d / d[-1])).astype(np.float32), .05), RAIO, 1, .3); eletrico(RAIO + .2, CLARAO - RAIO, .05)
for i, c in enumerate(([0, 3, 7, 12], [-4, 0, 3, 8], [-2, 2, 5, 10], [-5, -1, 2, 7])): corda(RAIO + .2 + i * 1.36, 1.5, [nota(q) for q in c] + [nota(c[0] - 12)], .12, .05, 2600)
for i in range(32): tambor(RAIO + .2 + i * .17, (.75 if i % 4 == 0 else .3) * (1 + i / 60), 58 if i % 4 == 0 else 84)
sobe(30.6, CLARAO, .30, 300, 9000); batida(CLARAO, 1.8, 28, 3.4, 1); por(nivelar(jogo('random/explode4'), .26), CLARAO, 1, 1)
d = D(3.4); por((np.sin(2 * np.pi * 5200 * d) * .010 * np.exp(-d * .9)).astype(np.float32), CLARAO + .5, 1, 0)               # ouvido apitando
for a in (34.4, 36.9, 39.6): por(nivelar(jogo(f'dig/gravel{rnd.randint(1, 4)}'), .05), a, .7, .6)
tum = lambda t: batida(t, .5, 48, .8, .5); tum(40.4)
for i, c in enumerate(([0, 4, 7], [5, 9, 12])): corda(41.2 + i * 1.4, 1.7, [nota(q + 12) for q in c], .035, .6, 1100)
por(nivelar(jogo('random/click'), .08), POP - .06, 1, .3); por(nivelar(jogo('random/pop'), .22), POP, 1, .5); [sino(POP + .05 + i * .07, (f, f * 2.01), .06, 4) for i, f in enumerate((1047, 1319, 1568, 2093))]
por(nivelar(jogo('mob/chicken/say1'), .10), 42.95, 1, .4); por(nivelar(jogo('random/pop'), .20), POPG, 1, .4); por(nivelar(jogo('mob/chicken/hurt1'), .10), POPG + .08, 1, .4)
def pizz(t, f, v=.08): d = D(.32); por(((np.sin(2 * np.pi * f * d) + .5 * np.sin(4 * np.pi * f * d) * np.exp(-d * 12)) * np.exp(-d * 13) * v).astype(np.float32), t, 1, .45)
for i, a in enumerate(np.arange(44.1, 51.0, .27)):
    q = [0, 4, 7, 4, 9, 7, 4, None, 0, 5, 9, 5, 12, 9, 5, None][i % 16]
    if q is not None: pizz(a, 262 * 2 ** (q / 12), .035)
    if i % 4 == 0: pizz(a, 131 * 2 ** ([0, 0, 5, 7][i // 4 % 4] / 12), .05)
por(nivelar(jogo('mob/chicken/say3'), .06), 48.35, 1, .4)
imp = g.normal(0, 1, int(1.7 * SR)) * np.exp(-np.arange(int(1.7 * SR)) / (.38 * SR)); imp /= np.sqrt((imp ** 2).sum())
mix = (seco + passa(fftconvolve(sala, imp)[:len(seco)], 'low', 4200) * .34)
voz = sum(trilhas.values()); dentro = np.sqrt(np.convolve(voz ** 2, np.ones(4800) / 4800, 'same')); baixa = 1 - .55 * np.clip(dentro / .06, 0, 1) * (1 - .55 * ((n > RAIO) & (n < 33)))   # a música abaixa quando alguém fala
mix = ((mix - voz) * baixa + voz * 1.25)[:int(N / QPS * SR)]; mix = np.tanh(pontas(mix, .03) * 1.45) * .85
with wave.open(str(SAIDA / 'som.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print(N, 'quadros', len(P), 'comandos', 'pico', round(float(np.abs(mix).max()), 2))
