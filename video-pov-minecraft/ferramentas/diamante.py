#!/usr/bin/env python3
"""Dois amigos, um diamante e uma galinha. Filmado de fora, com corte para quem fala (plano -> câmera).

Uso: python3 ferramentas/diamante.py <pasta de saída> [a|b]
a: a galinha leva sem ninguém perceber e os dois terminam se acusando. b: ela engole na cara dos dois e a mochila entrega o Juca.
"""
import json, math, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, str(Path(__file__).parent))
import bonecos
RAIZ = Path(__file__).resolve().parent.parent
V = RAIZ / 'cenas/diamante/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
QPS, SR, DUR = 30, 48000, 52.0 if (sys.argv + ['a'])[2] == 'a' else 60.0
VB = (sys.argv + ['a'])[2] == 'b'
rnd = random.Random(8); N = int(DUR * QPS)

def ler(arq, de=0, ate=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(de)] + (['-to', str(ate)] if ate else []) + ['-i', str(arq), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, check=True, capture_output=True).stdout, np.float32).copy()
indice = next(Path.home().glob('.gradle/caches/fabric-loom/assets/indexes/1.21.1*.json')); nomes = json.loads(indice.read_text())['objects']
def jogo(n): h = nomes[f'minecraft/sounds/{n}.ogg']['hash']; return ler(indice.parent.parent / 'objects' / h[:2] / h)
def pontas(x, s=.012): n = int(s * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def nivelar(x, a=.12): return x * a / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
def passa(x, tipo, f, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
seco = np.zeros(int(DUR * SR) + SR); sala = np.zeros_like(seco)
MAPA = False
def por(x, t, v=1., eco=0.):
    for q in (reais(t) if MAPA else [t]): por_(x, q, v, eco)
def por_(x, t, v, eco):
    i = int(t * SR); n = min(len(x), len(seco) - i); seco[i:i + n] += x[:n] * v; sala[i:i + n] += x[:n] * v * eco

COMUM = [('voce', .75, 'e', .30, 2.62), ('juca', 3.15, 'j', .05, 1.62), ('voce', 4.95, 'e', 3.74, 5.48), ('juca', 6.95, 'j', 2.52, 4.22), ('voce', 8.7, 'e', 6.64, 8.28), ('juca', 10.45, 'j', 5.22, 8.12),
         ('voce', 13.45, 'e', 9.38, 11.80), ('juca', 16.0, 'j', 8.88, 11.96), ('juca', 19.3, 'j', 12.74, 15.02), ('juca', 21.95, 'j', 15.02, 15.72), ('voce', 22.85, 'e', 12.92, 13.68), ('voce', 23.95, 'e', 14.48, 17.86)]
falas = COMUM + ([('juca', 33.9, 'n', .03, 1.80), ('voce', 35.85, 'm', .0, 1.84), ('voce', 39.6, 'e', 18.92, 21.56), ('juca', 42.7, 'n', 3.40, 4.96), ('voce', 47.55, 'e', 28.90, 31.0), ('juca', 49.85, 'j', 20.42, 23.10), ('juca', 54.75, 'j', 23.48, 27.9)] if VB else
        [('voce', 29.9, 'e', 18.92, 22.66), ('juca', 33.85, 'j', 16.28, 18.36), ('voce', 36.9, 'e', 23.58, 25.14), ('juca', 38.5, 'j', 18.60, 19.80), ('voce', 40.1, 'e', 6.64, 8.28), ('voce', 41.85, 'e', 9.38, 11.80), ('juca', 41.8, 'j', 5.22, 8.12), ('juca', 46.7, 'j', 23.48, 27.9)])
trilhas = {}
for quem, t, a, de, ate in falas:
    x = nivelar(pontas(ler(V / f'{a}.mp3', de, ate)), .125 if VB or not 41.7 < t < 42 else .095); trilhas.setdefault(quem, np.zeros_like(seco))[int(t * SR):int(t * SR) + len(x)] += x; por(x, t, 1, .30)
def envelope(x): return np.clip(np.array([np.sqrt(np.mean(x[max(0, int((k / QPS - .03) * SR)):int((k / QPS + .03) * SR) + 1] ** 2)) for k in range(N + 1)]) / .15, 0, 1.3)
def macio(e, n): j = np.hanning(n); return np.convolve(e, j / j.sum(), 'same')
env = {q: envelope(x) for q, x in trilhas.items()}; lento = {q: macio(e, 9) for q, e in env.items()}; ml = {q: macio(e, 25) for q, e in env.items()}
baloes = [('voce', .75, 1.8, 'Olha ali!'), ('voce', 1.9, 3.1, 'DIAMANTE!'), ('juca', 3.15, 4.6, 'A gente tá RICO!'), ('voce', 4.95, 6.8, 'Juca... é um só.'), ('juca', 6.95, 8.5, 'Então EU tô rico.'), ('voce', 8.7, 10.3, 'Ô! Quem achou|fui eu!'),
          ('juca', 10.45, 11.8, 'E quem segurou|a tocha?'), ('juca', 11.8, 13.35, 'Sem luz, não|tem diamante!'), ('voce', 13.45, 15.9, 'Você derrubou a|tocha TRÊS vezes!'), ('juca', 16.0, 17.7, 'E peguei|TRÊS vezes!'), ('juca', 17.75, 19.2, 'Isso é dedicação!'),
          ('juca', 19.3, 20.8, 'Pedra, papel|e tesoura...'), ('juca', 20.85, 21.8, 'JÁ!'), ('juca', 21.95, 22.8, 'Pedra.'), ('voce', 22.85, 23.8, 'Pedra.'), ('voce', 23.95, 25.9, 'A gente só TEM|pedra, Juca!'), ('voce', 25.95, 27.5, 'A gente não|tem DEDO!'),
          ] + ([('juca', 33.9, 35.7, 'Ela... engoliu?'), ('voce', 36.6, 37.6, 'Engoliu.'), ('voce', 39.6, 40.45, 'Quer saber?'), ('voce', 40.5, 42.3, 'Amizade vale mais|que diamante'), ('juca', 42.7, 44.4, 'Vale mesmo,|irmão...'), ('voce', 47.55, 49.75, 'Juca... o que|é ISSO?'),
               ('juca', 49.85, 50.65, 'Isso?'), ('juca', 50.7, 52.6, 'Isso é...|cenoura azul')] if VB else
              [('voce', 29.9, 30.75, 'Quer saber?'), ('voce', 30.8, 32.6, 'Amizade vale mais|que diamante'), ('voce', 32.65, 33.8, 'Pode ficar|com ele'), ('juca', 33.85, 36.0, 'Não, irmão...|fica você'), ('voce', 36.9, 38.45, 'Ué... cadê|o diamante?'),
               ('juca', 38.5, 39.95, 'VOCÊ pegou!'), ('voce', 40.1, 41.75, 'Ô! Quem achou|fui eu!'), ('voce', 41.85, 44.5, 'BLÁ BLÁ BLÁ!'), ('juca', 41.8, 44.5, 'BLÁ BLÁ BLÁ!')])
FIM = 54.75 if VB else 46.7
baloes += [('juca', FIM, FIM + .9, 'E você aí?'), ('juca', FIM + .95, FIM + 2.1, 'Dividia com|o amigo...'), ('juca', FIM + 2.15, FIM + 3.35, 'ou ficava|quietinho?'), ('juca', FIM + 3.4, FIM + 5.2, 'Segue e comenta!')]

# os gestos foram marcados num relógio só; cada versão é uma montagem dele: (de, até, começa em)
TRECHOS = [(0, 27.6, 0), (39.3, 42.3, 29.6), (42.3, 44.4, 33.4), (44.4, 60.1, 41.75)] if VB else [(0, 41.75, 0), (44.6, 46.6, 50), (46.6, 52.1, 52)]
def fonte(t):
    for a, b, c in TRECHOS:
        if a <= t < b: return c + t - a
    return None
def reais(s): return [a + s - c for a, b, c in TRECHOS if c <= s < c + b - a]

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
E = lambda sy=1, rx=0, ry=0, rz=0, dx=0, dy=0, dz=0, sx=1, sz=1: [rx, ry, rz, dx, dy, dz, sx, max(sy, .005), sz]
Z9 = [0] * 3; SUMIDO = dict(p=[0, -120, 0], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas={})
EX, JX, AZ = 1.15, -1.15, 4.2                # + é a esquerda da imagem
LARGA, PEGA = 14.0, 24.75                    # solta o diamante / a galinha pega
CHAO = (0., -59.86, 3.15)

# ---------------------------------------------------------------- os dois
def rosto(t, q, k, s, bravo, espanto, triste=0):
    e, l = env[q][k], ml[q][k]; p = 1 if ((t + s) % 3.3) < .1 else 0
    return dict(boca=E(max(.28, e * 2.0, .9 * espanto), sx=.85 + .3 * min(1, e)), dentes=E(.01 if e < .25 else 1), palpD=E(max(p, .28 * bravo, .45 * triste) * (1 - espanto)), palpE=E(max(p, .28 * bravo, .45 * triste) * (1 - espanto)),
                sobD=E(1, rz=22 * bravo - 20 * triste, dy=.35 * bravo - .4 * l - .9 * espanto - .2 * triste), sobE=E(1, rz=-22 * bravo + 20 * triste, dy=.35 * bravo - .4 * l - .9 * espanto - .2 * triste))
def voce(t, k):
    e, m, l = env['voce'][k], lento['voce'][k], ml['voce'][k]
    corpo = ch(t, (0, 8), (2.6, 8), (3.1, 112), (13.3, 112), (13.7, 100), (27.6, 104), (29.6, 122), (36.0, 116), (43.6, 112), (50, 118), (51.9, 132))
    bravo = ch(t, (0, 0), (8.5, 0), (8.8, 1), (27.5, 1), (28.4, .5), (29.6, 0), (38.4, 0), (38.8, .8), (42.4, .8), (42.7, 0), (47, 0), (49, .9), (51.8, .7)); esp = ch(t, (0, 0), (.6, 0), (.75, 1), (2.8, .8), (3.4, 0), (36.2, 0), (36.6, .7), (38.2, .5), (38.6, 0), (42.7, 0), (43.0, 1), (47.0, 1), (48.6, 0)); tri = ch(t, (0, 0), (4.6, 0), (4.9, .8), (6.6, .6), (7, 0), (29.4, 0), (30, .8), (35.8, .8), (36.2, 0))
    picareta = t < .62
    bate = abs(math.sin(t * 9.4)) if picareta else 0
    baixo = ch(t, (0, 6), (.7, -6), (3, 0), (4.7, 24), (5.4, 20), (6.6, 4), (22.8, 24), (23.6, 24), (24.0, 0), (25.8, 8), (27.4, 26), (29.2, 22), (29.8, 0), (36.0, 0), (36.4, 38), (37.6, 34), (38.2, -2), (42.4, 0), (42.8, 30), (44.6, 26), (45.0, 4), (50, 4))
    cab = [baixo + m * 9 - l * 4 + ruido(t, 1), ruido(t, 2) * 3 + math.sin(t * 8) * l * 6 + ch(t, (0, 0), (3, 0), (3.5, 0), (24, 0), (25.8, 0), (26.1, 34), (27.2, 30), (27.6, 0), (36.4, 0), (36.7, -30), (37.1, 26), (37.6, -10), (38.2, 0)), ch(t, (0, 0), (4.8, 0), (5, 9), (6.6, -4), (8.7, -8), (9.4, 9), (10.2, 0), (13.5, 8), (14.4, -9), (15.6, 6), (22.9, 12), (23.8, 0), (24.6, -8), (26, 9), (27.4, 0), (30, 11), (32, -8), (33.4, 9), (36.8, 14), (38, 0), (40.2, -8), (41.8, 6), (45, 13), (47, 4), (51.9, -6)) + math.sin(t * 6) * l * 4]
    seg = ch(t, (0, 0), (2.6, 0), (3.2, 1), (13.75, 1), (14.0, 0))                  # segurando o diamante na mão direita
    jkp = ch(t, (0, 0), (19.0, 0), (19.3, 1), (27.3, 1), (28.6, .85), (29.5, 0)); balanca = -abs(math.sin((t - 19.3) * math.pi * 1.9)) * 26 if 19.35 < t < 20.95 else 0
    d = [-62 - 48 * bate if picareta else ch(t, (.62, -70), (1, -30), (1.6, -95), (2.6, -88), (3.2, 0)) + seg * (-58 + math.sin(t * 2) * 3) + (ch(t, (13.4, 0), (13.7, -40), (13.95, 14), (14.4, -76), (15.0, -50), (15.4, -88), (15.9, -20), (18.8, -6)) if t > 13.4 else 0) + jkp * (-80 + balanca) + ch(t, (25.7, 0), (26.0, -38), (27.3, -34), (27.6, 0)) + ch(t, (29.7, 0), (30.2, -60), (31.8, -50), (32.6, -74), (33.6, -40), (34.4, 0), (36.5, 0), (36.9, -44), (38, -36), (38.4, 0), (40.1, 0), (40.4, -92), (41.8, -86), (42.4, -10), (44.9, -10), (45.4, -70), (47, -60), (48, 0)) - m * 9, 0, 5 + ch(t, (9, 0), (9.1, 0)) + (18 if 36.8 < t < 38.2 else 0)]
    es = [ch(t, (0, -20), (1.0, -20), (1.5, -70), (2.6, -50), (3.2, -4), (4.9, -4), (5.3, -46), (6.4, -30), (6.8, -4), (8.6, -4), (8.9, -96), (9.5, -70), (9.9, -98), (10.4, -10), (13.4, -6), (13.8, -84), (14.6, -52), (15.2, -92), (15.8, -16), (24.0, -8), (24.4, -80), (25.4, -58), (26.0, -96), (27.4, -80), (29.4, -4), (30.6, -4), (31.2, -52), (32.8, -40), (33.8, -4), (36.5, -4), (36.9, -44), (38, -36), (38.4, -4), (45, -4), (45.4, -66), (47, -50), (48, -4)) - m * 9, 0, -5 - (18 if 36.8 < t < 38.2 else 0) - ch(t, (8.7, 0), (9, 12), (10.2, 0))]
    return dict(p=[EX, -60 + abs(math.sin(t * 7)) * .10 * suave(t, 1.6, 1.8) * (1 - suave(t, 2.6, 2.8)), AZ], giro=corpo, cabeca=cab, direito=d, esquerdo=es, pernas=[0, 0], brilho=0, pecas=rosto(t, 'voce', k, 0, bravo, esp, tri))
def juca(t, k):
    e, m, l = env['juca'][k], lento['juca'][k], ml['juca'][k]
    corpo = ch(t, (0, 340), (1.0, 340), (1.4, 300), (3.1, 250), (13.3, 248), (27.6, 256), (29.6, 240), (36, 244), (41.8, 240), (42.2, 282), (44.3, 280), (45.4, 226), (51.9, 226), (52.2, 186))
    bravo = ch(t, (0, 0), (10.3, 0), (10.6, .8), (13.2, .9), (15.8, .5), (17.4, 0), (24, .4), (27.4, .3), (28, 0), (38.3, 0), (38.5, 1), (41.8, .6), (42.3, 0)); esp = ch(t, (0, 0), (1.9, 0), (2.1, 1), (4.4, .6), (4.8, 0), (36.2, 0), (36.6, .7), (38.2, 0), (40.3, 0), (40.8, .9), (42.4, .6), (43, .5), (47, .4), (50, 0)); tri = ch(t, (0, 0), (30.8, 0), (31.4, .9), (35.8, 1), (36.2, 0))
    ner = ch(t, (0, 0), (40.4, 0), (41, 1), (49.9, 1), (50.2, 0))
    baixo = ch(t, (0, 4), (3, -6), (4.6, 6), (7, -8), (8.4, 0), (17.6, -10), (19, 0), (21.9, 24), (23.6, 26), (24.2, 4), (27.4, 26), (29.2, 20), (29.8, 0), (31.6, 8), (34.0, 14), (35.6, -6), (36.0, 0), (36.4, 38), (37.8, 34), (38.3, -4), (42.4, 0), (42.8, 30), (44.4, 24), (45.4, 6), (52, 0))
    cab = [baixo + m * 9 - l * 4 + ruido(t, 4), ruido(t, 5) * 3 + math.sin(t * 8.6) * l * 6 + ner * math.sin(t * 5.2) * 9 + ch(t, (46.9, 0), (47.3, 24), (48.2, -26), (49.2, 16), (50, 0)), ch(t, (0, 0), (3.2, 9), (4.2, -9), (4.8, 0), (7, 12), (8.4, 8), (10.5, -8), (12, 9), (13.2, 0), (16, -9), (17.6, 10), (19, 0), (22, -12), (23.8, 0), (31.4, -9), (34, -14), (35.8, -6), (36.4, 0), (38.5, 9), (39.8, 0), (47.3, 10), (49, -11), (50.2, 0), (52.3, 12), (53.4, -8), (54.6, 9), (56, -8), (57, 7)) + math.sin(t * 6.4) * l * 4]
    toc = ch(t, (0, 1), (19.0, 1), (19.2, 0))
    jkp = ch(t, (0, 0), (19.0, 0), (19.3, 1), (23.9, 1), (24.4, .9), (28.4, .85), (29.3, 0)); balanca = -abs(math.sin((t - 19.3) * math.pi * 1.9)) * 26 if 19.35 < t < 20.95 else 0
    es = [toc * (-78 + math.sin(t * 2.2) * 3) + ch(t, (10.6, 0), (11, -46), (12.4, -30), (13.2, 0), (16.1, 0), (16.4, 34), (16.6, -14), (16.85, 30), (17.05, -14), (17.3, 26), (17.5, -10), (17.9, 0)) + ch(t, (3.2, 0), (3.4, -70), (4.4, -60), (4.7, 0), (19.2, -4), (33.9, -4), (34.4, -48), (35.6, -40), (36, -4), (36.5, -44), (38, -36), (38.4, -4), (47.2, -4), (47.6, -60), (48.6, -30), (49.4, -64), (50.2, -4), (52.2, -4), (53.2, -58), (54.4, -30), (55.4, -150), (57, -150)) - m * 8, 0, -5 - (18 if 36.6 < t < 38.2 else 0) + (18 * math.sin(t * 13) - 10 if t > 55.4 else 0)]
    d = [ch(t, (0, -6), (3.2, -6), (3.4, -150), (4.4, -140), (4.7, -8), (6.9, -8), (7.2, -120), (8.4, -112), (8.7, -8), (10.6, -8), (11.0, -84), (12.0, -50), (12.6, -90), (13.4, -8), (17.7, -8), (18.0, -112), (19.0, -104), (19.3, 0)) + jkp * (-80 + balanca) + ch(t, (29.6, -4), (33.9, -4), (34.4, -56), (35.6, -40), (36, -4), (36.5, -44), (38.0, -36), (38.4, -4), (38.55, -96), (39.8, -92), (40.3, -6), (47.2, -6), (47.6, -70), (48.6, -40), (49.4, -74), (50.2, -4), (52.2, -4), (52.6, -72), (53.4, -40), (54.4, -62), (55.4, -10)) - m * 8, 0, 5 + (18 if 36.6 < t < 38.2 else 0) - ch(t, (7, 0), (7.2, 24), (8.4, 24), (8.7, 0), (17.9, 0), (18, 24), (19, 24), (19.3, 0))]
    pe = rosto(t, 'juca', k, 1.4, bravo, esp, tri); ab = suave(t, 42.45, 42.65)
    pe.update(tampa=E(1, rx=-ab * 120 - (6 * math.sin(t * 38) if 41.9 < t < 42.5 else 0)), mochila=E(1 + (.05 * math.sin(t * 40) if 41.7 < t < 42.5 else 0), sx=1 - .18 * suave(t, 42.7, 44)), suorD=E(ner, dy=(t * 2.2 % 1) * 4), suorE=E(ner, dy=((t * 2.2 + .5) % 1) * 4), lagrima=E(1 if 33.6 < t < 36.1 else 0, dy=((t - 33.6) * .8 % 1) * 4))
    return dict(p=[JX, -60 + abs(math.sin(t * 9)) * .13 * suave(t, 3.1, 3.2) * (1 - suave(t, 4.3, 4.5)), AZ], giro=corpo, cabeca=cab, direito=d, esquerdo=es, pernas=[0, 0], brilho=1, pecas=pe)

# ---------------------------------------------------------------- galinha: entra pela direita, pega, sai pela esquerda; depois o ninho
NINHO = (4.6, 8.6); PEGA_B, GOLE = 31.5, 32.15
def galinha(t):
    if t < 17.3: return SUMIDO, None
    if t < 29.5:
        x = linha(t, (17.3, -3.5), (17.95, -2.55), (18.9, -2.55), (19.5, -2.3), (23.4, -.75), (24.1, -.42), (25.7, -.42), (26.0, -.42), (29.5, 1.75)); z = linha(t, (17.3, 2.6), (19.5, 2.55), (23.4, 2.95), (24.1, 3.1), (26.0, 3.1), (29.5, 2.75))
        giro = 270 + ch(t, (17.3, 0), (23.4, 0), (24.1, 0), (25.0, 0), (25.2, -72), (25.8, -72), (26.05, 0))          # 270 = para a esquerda da imagem; -72 vira para a câmera
        anda = (17.3 < t < 17.9) or (19.5 < t < 24.1) or t > 26.0
        bica = ch(t, (24.3, 0), (24.62, 1), (24.8, 1), (25.0, 0))
        olha = ch(t, (17.9, 0), (18.15, 42), (18.45, 42), (18.6, -30), (18.85, -30), (19.1, 0), (21.0, 0), (21.15, 0))
        para = 0
    elif t < 50.0: return SUMIDO, None
    elif t < 52.0:
        x, z, giro, anda, bica, olha = NINHO[0], NINHO[1], 192, False, 0, ch(t, (50, 0), (50.5, -16), (51.2, 10), (52, 0)); 
    else:                                     # passa de novo atrás dos dois, de óculos
        x, z, giro, anda, bica, olha = linha(t, (52.6, -3.0), (57.4, 2.2)), 2.5, 270, True, 0, ch(t, (55.2, 0), (55.5, -62), (56.6, -62), (56.9, 0))
    p = t * 7.4; passo = math.sin(p) * 34 if anda else 0; pesc = math.sin(p * 1.0) * 1.0 if anda else 0
    sentada = 50 <= t < 52
    of = suave(t, 50.75, 51.05) if t < 52 else 1
    pe = dict(tronco=E(1, rx=bica * 34 + (abs(math.sin(p)) * 3 if anda else 0), dy=3.2 if sentada else 0), pescoco=E(1, rx=bica * 62, dz=-pesc * .3), cara=E(1, rx=-bica * 20, ry=olha, rz=ch(t, (25.2, 0), (25.4, 13), (25.8, 13), (26, 0), (51.05, 0), (51.25, 12), (52, 12), (52.1, 0))), pD=E(1, rx=passo, dy=2 if sentada else 0), pE=E(1, rx=-passo, dy=2 if sentada else 0),
              asaD=E(1, rz=abs(math.sin(t * 22)) * 40 * (51.2 < t < 51.8)), asaE=E(1, rz=-abs(math.sin(t * 22)) * 40 * (51.2 < t < 51.8)), oculos=E(of, dy=-6 * (1 - of) if t < 52 else 0), bicob=E(1, rx=20 if 24.6 < t < 29.5 or 51.2 < t < 51.8 else 0))
    a = math.radians(giro); alc = .53 + .02 * bica; al = .72 - .52 * bica
    bico = (x - math.sin(a) * alc + 0, -60 + al, z + math.cos(a) * alc)
    if olha and 25 < t < 26: pass
    return dict(p=[x, -60 + (.0 if not sentada else .28), z], giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=pe), bico
def galinha_b(t):
    """entra na cara dos dois, engole, encara a câmera e vai embora com calma"""
    x = linha(t, (27.7, -3.3), (30.9, -.42), (37.2, -.42), (39.6, 1.3)); z = linha(t, (27.7, 2.5), (30.9, 3.1), (37.2, 3.1), (39.6, 2.8)); anda = t < 30.9 or t > 37.2
    giro = 270 + ch(t, (32.4, 0), (32.75, -78), (36.9, -78), (37.2, 0)); b = ch(t, (31.15, 0), (31.45, 1), (31.6, 1), (31.8, 0)); g = ch(t, (31.85, 0), (32.05, 1), (32.4, 1), (32.6, 0)); p = t * 7.4
    ch_ = lambda e: E(1, rx=e)
    pe = dict(tronco=E(1 + .22 * math.exp(-((t - 32.45) / .16) ** 2), rx=b * 34 - g * 8 + (abs(math.sin(p)) * 3 if anda else 0), sx=1 + .28 * math.exp(-((t - 32.45) / .16) ** 2)), pescoco=E(1, rx=b * 62 - g * 18, dz=-(math.sin(p) if anda else 0) * .3, sx=1 + .3 * math.exp(-((t - 32.25) / .09) ** 2)), cara=E(1, rx=-b * 20 - g * 38, rz=ch(t, (33.0, 0), (33.2, 14), (33.6, 14), (34, 0)), ry=ch(t, (28.6, 0), (28.8, 40), (29.3, 40), (29.5, -20), (29.9, 0))),
              pD=ch_(math.sin(p) * 34 if anda else 0), pE=ch_(-math.sin(p) * 34 if anda else 0), oculos=E(0), bicob=ch_(24 if 31.4 < t < 32.1 or 33.1 < t < 33.4 else 0))
    a = math.radians(giro); alc = .53 + .02 * b - .40 * g; al = .72 - .52 * b + .20 * g
    return dict(p=[x, -60, z], giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=pe), (x - math.sin(a) * alc, -60 + al, z + math.cos(a) * alc)
def segue(a, alvo, q, t, k, esp):
    """vira a cabeça para acompanhar a galinha"""
    dx, dz = alvo[0] - a['p'][0], alvo[2] - a['p'][2]; y = (math.degrees(math.atan2(-dx, dz)) - a['giro'] + 180) % 360 - 180; u = suave(t, 28.4, 28.9)
    a['cabeca'] = [ch(t, (28.4, 0), (28.9, 24), (33.8, 24), (34.0, 6), (37.2, 6), (37.6, 22)) + lento[q][k] * 8, max(-68, min(68, y)) * u * (0 if False else 1), ruido(t, 7) * 3 + (9 if q == 'juca' else -5) * suave(t, 32.2, 32.6)]
    a['pecas'].update(rosto(t, q, k, 0 if q == 'voce' else 1.4, 0, esp))
def diamante(t, av, bico):
    if t < 2.62: return SUMIDO
    g = math.radians(av['giro']); mao = (EX - math.sin(g) * .72 - math.cos(g) * .34, -60 + 1.10 + .02 * math.sin(t * 2), AZ + math.cos(g) * .72 - math.sin(g) * .34); mao = (mao[0], mao[1] + .16, mao[2])
    fim = PEGA_B if VB else PEGA
    if t < LARGA: p = mao
    elif t < fim:
        u = (t - LARGA) / .52
        if u < 1: p = [mao[i] + (CHAO[i] - mao[i]) * u for i in range(3)]; p[1] = mao[1] + (CHAO[1] - mao[1]) * u * u + .18 * math.sin(math.pi * u)
        else: w = t - LARGA - .52; p = list(CHAO); p[1] += abs(math.sin(w * 8.5)) * .34 * math.exp(-w * 3.6)
        p[1] += .06 * suave(t, LARGA + 1.4, LARGA + 2.2) * (1 + math.sin(t * 2.4))
    elif bico and t < (GOLE if VB else 29.5): p = (bico[0], bico[1] - .13 * suave(t, fim + .1, fim + .4), bico[2])
    else: return SUMIDO
    s = .46 - .18 * suave(t, fim, fim + .3)
    return dict(p=[p[0], p[1], p[2]], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=dict(g0=[0, 20 + 26 * math.sin(t * 1.6) if t < LARGA else (t * 80 if t < fim else 0), 0, 0, 24 - 16 * .06, 0, s, s, s]))
NG = 26; alvos = [(JX + .15 + rnd.gauss(0, .33), .08 + .13 * max(0, 1 - abs(i - 9) / 10) * (i % 3), 3.25 + rnd.gauss(0, .22)) for i in range(NG)]
ninho = [(rnd.gauss(0, .36), .10 + .10 * (i % 3), rnd.gauss(0, .3) - .45) for i in range(NG)]
def monte(t):
    """a mochila despeja; depois, o tesouro no ninho da galinha"""
    if t < 42.6 or not VB and not 50 <= t < 52: return SUMIDO
    pe = {}
    if 50 <= t < 52: base = (NINHO[0], -60, NINHO[1]); pos = [(a[0], a[1] + .18, a[2], 1) for a in ninho]
    else:
        base = (0, -60, 0); pos = []
        for i, a in enumerate(alvos):
            t0 = 42.7 + i * .055; u = (t - t0) / .55; o = (JX - .35, 1.35, 4.05)
            if u <= 0: pos.append((o[0], o[1], o[2], 0)); continue
            if u < 1: pos.append((o[0] + (a[0] - o[0]) * u, o[1] + (a[1] - o[1]) * u * u + .3 * math.sin(math.pi * u), o[2] + (a[2] - o[2]) * u, 1))
            else: w = t - t0 - .55; pos.append((a[0], a[1] + abs(math.sin(w * 10)) * .16 * math.exp(-w * 5), a[2], 1))
    for i, q in enumerate(pos): pe[f'g{i}'] = [(i * 47) % 70 + 20, i * 83, i * 31, 16 * q[0], 24 - 16 * q[1], -16 * q[2], .34 * q[3], .34 * q[3], .34 * q[3]]
    return dict(p=list(base), giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=pe)

# ---------------------------------------------------------------- planos: (início, fim, câmera no começo, câmera no fim, alvo no começo, alvo no fim, lente)
fE, fJ = (EX, -58.36, AZ), (JX, -58.36, AZ)
def close(q, d=1.0, lado=0, alto=0): f = fE if q == 'E' else fJ; s = -1 if q == 'E' else 1; return (f[0] + s * (1.42 + lado) * d, -58.42 + alto, AZ - 1.42 * d)
def al(q, dx=0, dy=0): f = fE if q == 'E' else fJ; s = -1 if q == 'E' else 1; return (f[0] + s * (.10 + dx), f[1] - .12 + dy, f[2])
DOIS = ((0, -58.75, -1.15), (0, -58.75, -.75), (0, -58.95, AZ), (0, -58.95, AZ), 58)
P0 = [(0, 1.5, (-2.5, -58.5, 1.2), (-2.2, -58.6, 1.5), (.4, -59.0, 5.2), (.5, -59.0, 5.2), 62), (1.5, 2.9, (-.35, -58.35, 4.55), (.0, -58.42, 4.85), (1.4, -58.5, 6.3), (1.45, -58.5, 6.3), 46),
          (2.9, 4.75, close('J', 1.12), close('J', 1.0), al('J'), al('J'), 50), (4.75, 6.8, close('E', 1.06, 0, -.05), close('E', .92), al('E', .06, -.06), al('E', .04, -.02), 50), (6.8, 8.55, close('J', 1.0), close('J', .84), al('J'), al('J', 0, .05), 50),
          (8.55, 10.35, close('E', 1.05), close('E', .9), al('E'), al('E'), 50), (10.35, 13.3, close('J', 1.1), close('J', .9), al('J'), al('J'), 50), (13.3, 14.0, *DOIS), (14.0, 15.75, (.7, -59.78, .95), (.35, -59.76, 1.3), (0, -59.62, 3.3), (0, -59.66, 3.3), 50),
          (15.75, 17.3, close('J', 1.05), close('J', .95), al('J'), al('J'), 50), (17.3, 19.2, (.55, -59.72, 1.0), (.35, -59.70, 1.15), (-1.95, -59.5, 2.7), (-2.0, -59.5, 2.6), 46), (19.2, 23.85, (0, -59.1, -1.75), (0, -59.15, -1.35), (0, -59.12, AZ), (0, -59.12, AZ), 60),
          (23.85, 25.75, (.75, -59.7, 1.35), (.55, -59.68, 1.6), (-.25, -59.42, 3.1), (-.35, -59.36, 3.1), 52), (25.75, 27.6, close('E', 1.0), close('E', .8), al('E'), al('E', 0, .03), 50), (27.6, 29.55, (.5, -59.45, -.9), (.8, -59.45, -.7), (.15, -59.35, 3.6), (.55, -59.35, 3.6), 56),
          (29.55, 33.7, close('E', 1.08), close('E', .78), al('E'), al('E', 0, .04), 50), (33.7, 36.05, close('J', 1.05), close('J', .82), al('J'), al('J', 0, .04), 50), (36.05, 38.4, *DOIS), (38.4, 40.0, close('J', .95), close('J', .86), al('J'), al('J'), 50), (40.0, 41.75, close('E', .95), close('E', .82), al('E'), al('E'), 50),
          (41.75, 44.7, (-.2, -58.9, -.3), (-.45, -59.1, .3), (-.8, -59.05, 4.0), (-1.0, -59.35, 3.7), 56), (44.7, 47.05, close('E', 1.0), close('E', .8), al('E'), al('E', 0, .04), 50), (47.05, 50.0, close('J', 1.05), close('J', .85), al('J'), al('J'), 50),
          (50.0, 52.0, (3.9, -58.05, 5.7), (4.2, -58.15, 6.2), (4.6, -58.55, 8.5), (4.6, -58.5, 8.5), 48), (52.0, 57.5, (-.75, -58.85, .55), (-.7, -58.8, 1.0), (-.62, -58.95, AZ), (-.6, -58.9, AZ), 56)]
NINHO_P = P0[-2][2:]; FINAL_P = P0[-1][2:]; J_, E_ = (lambda z0=1.05, z1=.85: (close('J', z0), close('J', z1), al('J'), al('J', 0, .03), 50)), (lambda z0=1.05, z1=.85: (close('E', z0), close('E', z1), al('E'), al('E', 0, .03), 50))
BAIXO = ((.85, -59.62, 1.15), (.65, -59.6, 1.45), (-.2, -59.42, 3.1), (-.25, -59.36, 3.1), 50)
if VB: PLANOS = [x for x in P0 if x[1] <= 15.75] + [(15.75, 19.2, *J_(1.05, .85)), (19.2, 23.85, *DOIS), (23.85, 27.6, *E_(1.05, .82)), (27.6, 31.1, (0, -59.1, -1.55), (0, -59.15, -1.2), (0, -59.12, AZ), (0, -59.12, AZ), 60), (31.1, 33.75, *BAIXO), (33.75, 35.75, *J_(1.0, .84)), (35.75, 37.4, *E_(1.0, .84)),
        (37.4, 39.3, (.35, -59.35, -.9), (.6, -59.35, -.7), (.15, -59.25, 3.6), (.45, -59.25, 3.6), 58), (39.3, 42.3, *E_(1.08, .8)), (42.3, 44.4, *J_(1.05, .84))] + [(x[0] + 2.65, x[1] + 2.65, *x[2:]) for x in P0 if x[0] >= 41.75]
else: PLANOS = [x for x in P0 if x[1] <= 40.0] + [(40.0, 41.75, *E_(.95, .82)), (41.75, 44.6, (0, -58.85, -1.2), (0, -58.8, -.2), (0, -58.8, AZ), (0, -58.7, AZ), 58), (44.6, 46.6, *NINHO_P), (46.6, 52.2, (0, -58.85, -.85), (-.25, -58.8, -.1), (0, -58.95, AZ), (-.25, -58.85, AZ), 58)]
def camera(t):
    for i, (a, b, c0, c1, m0, m1, fov) in enumerate(PLANOS):
        if t < b or i == len(PLANOS) - 1:
            u = min(1, (t - a) / (b - a)); u = u * u * (3 - 2 * u) * .6 + u * .4; c = [p + (q - p) * u for p, q in zip(c0, c1)]; m = [p + (q - p) * u for p, q in zip(m0, m1)]
            c = [c[0] + ruido(t, 11) * .012, c[1] + ruido(t, 14) * .012, c[2]]; dx, dy, dz = (m[j] - c[j] for j in range(3))
            return [c[0], c[1] - 1.62, c[2], math.degrees(math.atan2(-dx, dz)) + ruido(t, 12) * .22, -math.degrees(math.atan2(dy, math.hypot(dx, dz))) + ruido(t, 13) * .18], fov, i

# ---------------------------------------------------------------- caverna
P = ['time set 18000', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}')
B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
F(-14, -62, -10, 14, -49, 16, 'stone')
def larg(y, z): h = (y + 60) / 5.2; return max(0, 6.6 * math.sqrt(max(0, 1 - h * h * .9)) + 1.0 * math.sin(z * .9 + y) + .7 * math.sin(z * .37 + y * 2))
for z in range(-8, 13):
    for y in range(-60, -54):
        l = larg(y, z); r = larg(y + 3, z + 7); fim = 1 if z <= 5 else 0
        if z > 5:       # atrás dos dois há parede; só a esquerda segue até o ninho
            if y < -56: F(3, y, z, max(4, int(l)), y, z, 'air')
        elif l > .5 or r > .5: F(-int(r), y, z, int(l), y, z, 'air')
tipos = ['andesite', 'cobblestone', 'mossy_cobblestone', 'tuff', 'stone', 'gravel', 'coal_ore', 'iron_ore', 'copper_ore']
for q in range(420):
    x, y, z = rnd.randint(-9, 9), rnd.randint(-61, -53), rnd.randint(-7, 13); P.append(f'execute unless block {x} {y} {z} air run setblock {x} {y} {z} ' + rnd.choice(tipos[:6] if y == -61 else tipos))
F(-2, -61, 1, 2, -61, 5, 'stone'); 
for x, z, b in ((-1, 2, 'andesite'), (1, 3, 'tuff'), (2, 5, 'mossy_cobblestone'), (-2, 4, 'andesite'), (0, 1, 'cobblestone'), (-1, 5, 'tuff')): B(x, -61, z, b)
F(-2, -60, 6, 2, -56, 6, 'stone'); 
for x, y, b in ((-2, -58, 'coal_ore'), (-1, -60, 'mossy_cobblestone'), (0, -57, 'andesite'), (2, -59, 'iron_ore'), (-1, -57, 'tuff'), (0, -60, 'cobblestone'), (2, -57, 'andesite')): B(x, y, 6, b)
B(1, -59, 6, 'stone'); F(1, -59, 7, 1, -59, 8, 'stone')
F(4, -61, 1, 6, -61, 4, 'water'); F(4, -62, 1, 6, -62, 4, 'sand')
for x, y, z in ((0, -58, 5), (-3, -58, 5)): B(x, y, z, 'wall_torch[facing=north]')
B(3, -60, 5, 'lantern'); B(-4, -60, 5, 'lantern'); B(-3, -60, 0, 'lantern'); B(3, -60, -1, 'lantern'); B(-4, -60, 2, 'mossy_cobblestone'); B(-4, -59, 2, 'moss_carpet')
for x, z in ((-4, 4), (4, 0), (-5, 1), (5, 5)): B(x, -60, z, rnd.choice(['amethyst_cluster[facing=up]', 'brown_mushroom', 'large_amethyst_bud[facing=up]']))
for x, z in ((-1, 0), (2, 2), (-3, 3), (1, -2)): P.append(f'execute if block {x} -56 {z} air run setblock {x} -56 {z} pointed_dripstone[vertical_direction=down,thickness=tip]')
for x, y, z, n in ((2, -57, 3, 8), (-2, -57, 3, 8), (4, -58, 7, 9)): P.append(f'execute if block {x} {y} {z} air run setblock {x} {y} {z} light[level={n}]')
B(4, -60, 8, 'hay_block'); B(5, -60, 8, 'hay_block'); B(4, -60, 9, 'hay_block'); B(5, -60, 9, 'hay_block'); B(3, -60, 9, 'lantern'); B(6, -60, 8, 'lantern'); [P.append(f'execute if block {x} {y} {z} air run setblock {x} {y} {z} sea_lantern') for x, y, z in ((-3, -56, -3), (3, -56, -3), (0, -55, -4), (0, -58, -7), (4, -57, 5))]; F(3, -59, 6, 6, -57, 9, 'air'); B(4, -57, 7, 'light[level=12]')
P += ['gamemode spectator @a', 'kill @e[type=item]']
NINHO_Y = 1.0

# ---------------------------------------------------------------- quadros
quadros, feitos = [], set()
def uma(n, q, t):
    if t >= q and n not in feitos: feitos.add(n); return True
    return False
r4 = lambda v: [round(float(a), 4) for a in v]
def limpa(d): return {k: ({n: r4(x) for n, x in v.items()} if k == 'pecas' else r4(v) if isinstance(v, (list, tuple)) else round(float(v), 4)) for k, v in d.items()}
passos_g = []; ant = -1; fase = 0; pg = None
for k in range(N):
    t = k / QPS; cam, fov, plano = camera(t); ev = []; s = fonte(t); passeio = VB and 27.6 <= t < 39.3; briga = not VB and 41.75 <= t < 44.6
    if passeio: g, bico = galinha_b(t)
    elif briga or VB and s < 50: g, bico = SUMIDO, None
    else: g, bico = galinha(s)
    g = dict(g, p=list(g['p'])); ninho_ = s is not None and 50 <= s < 52; m = monte(s) if s is not None else SUMIDO; m = dict(m, p=list(m['p']))
    if ninho_: g['p'][1] += NINHO_Y; m['p'][1] += NINHO_Y
    av = voce(24.0 + (t - 41.75) if briga else 36.15 if passeio else s, k); aj = juca(10.4 + (t - 41.75) if briga else 36.15 if passeio else s, k)
    if passeio:
        esp = ch(t, (28.5, 0), (28.9, .35), (31.4, .35), (31.6, 1), (33.8, 1), (39, .7)); segue(av, g['p'], 'voce', t, k, esp); segue(aj, g['p'], 'juca', t, k, esp); aj['pecas']['lagrima'] = E(0)
        if 33.8 < t < 37.3: aj['cabeca'][1] = 0; av['cabeca'][1] = 0
    at = dict(voce=av, juca=aj, galinha=g, diamante=diamante(t if t < 40 else 45, av, bico), monte=m)
    if bico and pg and math.hypot(g['p'][0] - pg[0], g['p'][2] - pg[2]) > .004 and not ninho_:
        f = int(t * 7.4 / math.pi)
        if f != fase: fase = f; passos_g.append(t)
    pg = list(g['p']) if bico else None
    for i, (q, a, b, s) in enumerate(baloes):
        if uma(f'f{i}', a, t): ev.append(f'fala {q} {s}')
        if uma(f'c{i}', b, t) and not any(o[0] == q and abs(o[1] - b) < .06 for o in baloes): ev.append(f'cala {q}')
    if uma('ore', .62, t): ev += ['bloco 1 -59 6 diamond_ore', 'item voce mainhand minecraft:air'] + [f'particula {rnd.choice(["poof", "crit"])} {1.5 + rnd.uniform(-.4, .4):.2f} {-58.5 + rnd.uniform(-.4, .4):.2f} 5.8 {rnd.uniform(-.15, .15):.2f} {rnd.uniform(0, .15):.2f} -.12' for _ in range(16)]
    if uma('sai', 2.9, t): ev.append('bloco 1 -59 6 air')
    if .7 < t < 2.9 and k % 4 == 0: ev.append(f'particula electric_spark {1.5 + rnd.uniform(-.45, .45):.2f} {-58.5 + rnd.uniform(-.45, .45):.2f} 5.9 0 .02 -.05')
    if LARGA + .5 < t < (PEGA_B if VB else PEGA) and k % 9 == 0: ev.append(f'particula electric_spark {CHAO[0] + rnd.uniform(-.2, .2):.2f} {CHAO[1] + rnd.uniform(0, .3):.2f} {CHAO[2] + rnd.uniform(-.2, .2):.2f} 0 .03 0')
    if (37.2 < t < 39.3 if VB else 26 < t < 29.5) and k % 5 == 0 and bico: ev.append(f'particula electric_spark {bico[0]:.2f} {bico[1]:.2f} {bico[2]:.2f} 0 .02 0')
    if uma('solta_tocha', 19.1, t): ev.append('item juca offhand minecraft:air')
    corte = k > 0 and plano != ant; ant = plano
    quadros.append(dict(cam=r4(cam), fov=fov, corte=bool(corte), atores={n: limpa(a) for n, a in at.items()}, eventos=ev, hora=18000))
vis = dict(voce=bonecos.voce(SAIDA, RAIZ / 'cenas/pizzaria/skin.png'), juca=bonecos.juca(SAIDA), galinha=bonecos.galinha(SAIDA), diamante=bonecos.item_solto(SAIDA, 'diamante', 'minecraft:diamond'), monte=bonecos.item_solto(SAIDA, 'monte', 'minecraft:diamond'))
vis['galinha']['tamanho'] = 1.0
at0 = {n: dict(tipo='minecraft:zombie', visual=v) for n, v in vis.items()}; at0['voce']['itens'] = dict(mainhand='minecraft:iron_pickaxe'); at0['juca']['itens'] = dict(offhand='minecraft:torch')
json.dump(dict(preparo=P, atores=at0, quadros=quadros), open(SAIDA / 'cena.json', 'w'))

# ---------------------------------------------------------------- som (tempos no relógio dos gestos; reais() leva para a montagem)
MAPA = True
n = np.arange(len(seco)) / SR; g = np.random.default_rng(6)
seco += passa(g.normal(0, 1, len(n)), 'low', 160) * .02
for a in (3.9, 9.6, 15.4, 28.4, 35.0, 44.4, 49.6): por(nivelar(jogo(f'block/pointed_dripstone/drip_water{rnd.randint(1, 15)}'), .05), a, .7, 1.2)
for a in (.06, .4): por(nivelar(jogo('dig/stone1'), .12), a, 1, .5)
por(nivelar(jogo('dig/stone3'), .15), .62, 1, .6)
def sino(t, fs, v=.05, dec=5, dur=.9): d = np.arange(int(dur * SR)) / SR; por((sum(np.sin(2 * np.pi * f * d) / (i + 1) for i, f in enumerate(fs)) * np.exp(-d * dec) * v).astype(np.float32), t, 1, .8)
for i, f in enumerate((1047, 1319, 1568, 2093)): sino(1.55 + i * .07, (f, f * 2.01), .06, 4)                   # brilho do diamante
for a in (LARGA + .52, LARGA + .9, LARGA + 1.27): sino(a, (2350, 3900), .07 * math.exp(-(a - LARGA) * 1.2) * 1.5, 12, .35)
def pizz(t, f, v=.09):
    d = np.arange(int(.32 * SR)) / SR; por(((np.sin(2 * np.pi * f * d) + .5 * np.sin(2 * np.pi * 2 * f * d) * np.exp(-d * 12) + .25 * np.sin(2 * np.pi * 3 * f * d) * np.exp(-d * 20)) * np.exp(-d * 13) * v).astype(np.float32), t, 1, .45)
mel = [0, 3, 7, 3, 5, 2, 3, None, 0, 3, 7, 10, 8, 7, 5, None]       # musiquinha de fininho, nossa
def fininho(a, b, v): 
    t, i = a, 0
    while t < b:
        q = mel[i % 16]
        if q is not None: pizz(t, 196 * 2 ** (q / 12), v)
        if i % 4 == 0: pizz(t, 98 * 2 ** ([0, 0, 5, 7][i // 4 % 4] / 12), v * .9)
        t += .27; i += 1
fininho(52.7, 57.0, .045)
if not VB: fininho(17.35, 19.2, .10); fininho(19.6, 23.7, .055); fininho(23.9, 25.7, .075); fininho(27.65, 29.5, .11)
MAPA = False
for t in passos_g: por(nivelar(jogo(f'mob/chicken/step{rnd.randint(1, 2)}'), .05), t, .55, .4)
MAPA = True
def coco(t, v, n_=1): por(nivelar(jogo(f'mob/chicken/say{n_}'), .10), t, v, .5)
coco(51.25, 1.0, 3); coco(55.6, .7, 1)
if not VB: coco(18.2, .7, 2); coco(25.25, .8, 1); por(nivelar(jogo('random/pop'), .16), PEGA, 1, .4)
MAPA = False
if VB: fininho(27.7, 31.1, .11); fininho(37.4, 39.2, .11); por(nivelar(jogo('random/pop'), .16), PEGA_B, 1, .4); por(nivelar(jogo('random/drink'), .15), GOLE - .05, 1, .4); coco(33.1, 1., 2)
MAPA = True
sino(50.95, (1760, 2637, 3520), .05, 5)
def vup(t, f0, f1, v=.05): d = np.arange(int(.16 * SR)) / SR; por((passa(g.normal(0, 1, len(d)), 'band', [f0, f1]) * np.sin(np.pi * d / .16) * v * 3).astype(np.float32), t, 1, .2)
MAPA = False
for a, *_ in PLANOS[1:]: vup(a - .05, 700, 3000, .018)
MAPA = True
if VB: por(nivelar(jogo('item/armor/equip_leather1'), .14), 42.45, 1, .5)
for i in range(NG if VB else 0): f = rnd.choice([1568, 1760, 2093, 2349, 2637, 3136]); sino(42.7 + i * .055 + .55, (f, f * 1.5), .035, 13, .3)
def tum(t, v, f=52): d = np.arange(int(.9 * SR)) / SR; por((np.sin(2 * np.pi * (f + 60 * np.exp(-d * 16)) * d) * np.exp(-d * 4.5)).astype(np.float32), t, v * .5, .7)
tum(4.8, .7); tum(44.75, 1, 44); tum(36.5, .5); tum(21.1, .7)
for a in (19.45, 19.98, 20.5, 21.05): por(nivelar(jogo('dig/cloth1'), .07), a, .8, .3)
imp = g.normal(0, 1, int(1.1 * SR)) * np.exp(-np.arange(int(1.1 * SR)) / (.24 * SR)); imp /= np.sqrt((imp ** 2).sum())
mix = (seco + passa(fftconvolve(sala, imp)[:len(seco)], 'low', 4000) * .40)[:int(N / QPS * SR)]; mix = np.tanh(pontas(mix, .03) * 1.5) * .85
with wave.open(str(SAIDA / 'som.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print(N, 'quadros', len(P), 'comandos', [(q, a, round(a + c - b, 2)) for q, a, _, b, c in falas])
