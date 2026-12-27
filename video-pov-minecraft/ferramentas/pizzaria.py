#!/usr/bin/env python3
"""Cena da pizzaria: amigo chama -> negócio roxo no braço -> boneco com a skin de quem filma -> o amigo é o Fornalha.

Uso: python3 ferramentas/pizzaria.py <pasta de saída>
"""
import json, math, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, str(Path(__file__).parent))
import bonecos

RAIZ = Path(__file__).resolve().parent.parent
CENA = RAIZ / 'cenas/pizzaria'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
QPS, SR, DUR = 30, 48000, 71.4
rnd = random.Random(11)

# ---------------------------------------------------------------- som: ferramentas
def ler(arq, de=0, ate=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(de)] + (['-to', str(ate)] if ate else []) + ['-i', str(arq), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, check=True, capture_output=True).stdout, np.float32).copy()
indice = next(Path.home().glob('.gradle/caches/fabric-loom/assets/indexes/1.21.1*.json'))
nomes = json.loads(indice.read_text())['objects']
def jogo(nome):
    h = nomes[f'minecraft/sounds/{nome}.ogg']['hash']; return ler(indice.parent.parent / 'objects' / h[:2] / h)
def pontas(x, s=.012):
    n = int(s * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def nivelar(x, alvo=.12): return x * alvo / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
def passa(x, tipo, f, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
seco = np.zeros(int(DUR * SR) + SR); sala = np.zeros_like(seco)
def por(x, t, v=1., eco=0.):
    i = int(t * SR); n = min(len(x), len(seco) - i); seco[i:i + n] += x[:n] * v; sala[i:i + n] += x[:n] * v * eco

SUSTO, ESCURO, VOLTA = 61.55, 62.45, 63.45     # boneco na cara / apaga tudo / de dentro do boneco
V = CENA / 'vozes'
falas = [  # quem, começo, arquivo, de, até
    ('nando', .30, 'a', .06, 4.90), ('eu', 5.30, 'p', .10, 2.52), ('nando', 7.95, 'a', 6.16, 8.14), ('eu', 10.30, 'p', 3.85, 6.68),
    ('nando', 13.20, 'a', 9.02, 13.22), ('eu', 17.70, 'p', 7.65, 9.70), ('nando', 20.95, 'a', 14.17, 16.36), ('eu', 25.70, 'p', 10.65, 12.80),
    ('eu', 28.40, 'p', 13.20, 15.76), ('nando', 31.15, 'a', 17.22, 18.74), ('eu', 36.30, 'q', .04, 2.06), ('eu', 39.10, 'q', 2.72, 5.28),
    ('eu', 42.20, 'q', 5.72, 7.72), ('fornalha', 44.95, 'w', .08, 1.68), ('fornalha', 47.45, 'w', 3.13, 6.80), ('eu', 51.30, 'q', 9.08, 12.54),
    ('fornalha', 54.90, 'w', 7.70, 11.88), ('eu', 59.35, 'q', 13.12, 15.10), ('eu', SUSTO + .04, 'q', 16.05, 17.04), ('fornalha', 63.75, 'w', 12.68, 19.46)]
trilhas = {}
for quem, t, a, de, ate in falas:
    x = nivelar(pontas(ler(V / f'{a}.mp3', de, ate)), .20 if t > SUSTO and quem == 'eu' else .125)
    if quem == 'fornalha': x = x + .35 * passa(np.interp(np.arange(len(x)) * .94 % len(x), np.arange(len(x)), x), 'low', 700)   # peso de ferro
    trilhas.setdefault(quem, np.zeros_like(seco))[int(t * SR):int(t * SR) + len(x)] += x
    por(x, t, 1, 0 if t < 25 else .55 if t < 36 else .4)
N = int(DUR * QPS)
def envelope(x):
    e = np.array([np.sqrt(np.mean(x[max(0, int((k / QPS - .03) * SR)):int((k / QPS + .03) * SR) + 1] ** 2)) for k in range(N + 1)])
    return np.clip(e / .15, 0, 1.3)
env = {q: envelope(x) for q, x in trilhas.items()}
def macio(e, n): j = np.hanning(n); return np.convolve(e, j / j.sum(), 'same')
lento = {q: macio(e, 9) for q, e in env.items()}; mlento = {q: macio(e, 25) for q, e in env.items()}

# ---------------------------------------------------------------- balões (só dos personagens, como no modelo)
baloes = [('nando', .35, 1.05, 'Mano!'), ('nando', 1.25, 3.6, 'Preciso te mostrar|o lugar onde|eu trabalho'), ('nando', 3.75, 5.6, 'É MUITO legal!'),
          ('nando', 8.0, 10.2, 'Tem coisa melhor|que pizza'), ('nando', 13.25, 14.7, 'Ah... não, não'), ('nando', 14.9, 16.6, 'É que eu acabei|me machucando'), ('nando', 16.7, 18.0, 'Vamos, vamos!'),
          ('nando', 21.0, 22.0, 'Chegamos!'), ('nando', 22.0, 24.2, 'Entra aí.|Você primeiro'), ('fornalha', 46.2, 47.2, 'Ficou igualzinho,|né?'),
          ('fornalha', 47.5, 49.2, 'Não era|machucado'), ('fornalha', 49.4, 51.3, 'Era o disfarce|saindo'), ('fornalha', 55.4, 57.4, 'O boneco|tá pronto'), ('fornalha', 57.4, 59.1, 'Só falta VOCÊ|dentro'),
          ('fornalha', 64.4, 65.7, 'E você aí?'), ('fornalha', 65.8, 67.3, 'Entrava na|pizzaria...'), ('fornalha', 67.4, 69.6, 'ou corria quando|visse o braço roxo?'), ('fornalha', 69.7, 71.3, 'Segue e comenta!')]

# ---------------------------------------------------------------- movimento
def suave(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * u * (u * (6 * u - 15) + 10)
def ch(t, *ks):
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * suave(t, a, b)
    return v
def linha(t, *ks):
    """passagem com meio em velocidade constante: para caminhada longa"""
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a:
            u = min(1, (t - a) / (b - a)); r = min(.25, .5 / (b - a)); L = 1 - r
            f = u * u / (2 * r) if u < r else u - r / 2 if u < 1 - r else L - (1 - u) ** 2 / (2 * r)
            v = x + (y - x) * f / L
    return v
def ruido(t, s): return (math.sin(t * 1.7 + s) + math.sin(t * 2.9 + s * 2.3) * .6 + math.sin(t * .8 + s * 5.1)) / 2.6
def neutra(rx=0): return [rx, 0, 0, 0, 0, 0, 1, 1, 1]
SUMIDO = [0, -90, 0]

class Andar:
    """fase das pernas a partir da distância andada"""
    def __init__(s): s.p = None; s.f = 0; s.passos = []
    def __call__(s, t, x, z):
        d = 0 if s.p is None else math.hypot(x - s.p[0], z - s.p[1]); s.p = (x, z)
        if d > 1: d = 0
        a = s.f; s.f += d * 2 * math.pi / 1.5
        if int(a / math.pi + .5) != int(s.f / math.pi + .5): s.passos.append((t, z))
        return min(1.2, d * QPS / 2.4)
pn, pf, pc = Andar(), Andar(), Andar()

def nando(t, k):
    if t > 45.3: return dict(p=SUMIDO, giro=0, cabeca=[0] * 3, direito=[0] * 3, esquerdo=[0] * 3, pernas=[0, 0], brilho=0, pecas={})
    e, m, l = env['nando'][k], lento['nando'][k], mlento['nando'][k]
    x = ch(t, (0, .5), (5.2, .5), (7, 1.15), (17, 1.0), (19.4, 2.5), (24.4, 2.5), (27, 1.9), (33, 1.9))
    z = linha(t, (0, 2.7), (5.3, 2.7), (13.0, 12.2), (17.0, 12.2), (20.0, 25.3), (25.6, 25.3), (28.5, 31.5), (33, 31.5), (40, 38), (45, 42))
    amp = pn(t, x, z); f = pn.f
    corpo = 180 + ch(t, (0, 0), (5.0, 0), (5.6, -172), (12.7, -172), (13.2, 8), (16.9, 0), (17.3, -178), (19.7, -178), (20.4, 14), (25.6, 14), (26.2, -178))
    ol = ch(t, (0, 0), (5.7, 0), (6.1, -52), (7.4, -46), (8.1, -62), (9.9, -60), (10.4, -10), (11.4, -40), (12.7, -20), (13.1, 10), (14.4, -14), (15.4, 8), (17, 0), (21, 0), (22.2, 34), (22.9, 30), (23.4, 0))
    cab = [ch(t, (0, 0), (11.2, 0), (11.7, 22), (12.7, 18), (13.2, 4), (16.6, 0)) + m * 8 - l * 5 + ruido(t, 1), ol + ruido(t, 2) * 2 + math.sin(t * 9) * l * 4,
           ch(t, (0, 0), (.6, 8), (1.8, -7), (3.2, 9), (4.6, -8), (5.2, 0), (8, 9), (10, 0), (13.6, -12), (15, 9), (16.6, 0), (21.2, 8), (22.4, -7), (24, 0)) + math.sin(t * 6) * l * 4]
    # braço direito (o do roxo): acena, balança, some atrás das costas quando você repara
    d = [ch(t, (0, -30), (.35, -150), (1.3, -150), (1.7, -40), (2.6, -78), (3.4, -50), (4.2, -86), (5.0, -8), (12.6, -8), (13.1, 42), (16.3, 38), (16.7, -80), (17.1, -8), (21.8, -8), (22.3, -82), (23.6, -78), (24.2, -8)) - m * 10,
         ch(t, (0, 0), (12.7, 0), (13.1, -20), (16.2, -20), (16.7, 0), (21.8, 0), (22.3, 34), (23.6, 34), (24.2, 0)),
         (18 + 16 * math.sin(t * 13)) * (1 if .35 < t < 1.35 else 0) + ch(t, (0, 0), (2.5, 14), (5, 3), (12.9, 3), (13.2, -14), (16.2, -14), (16.7, 3)) + 3]
    es = [ch(t, (0, -4), (1.6, -4), (2.0, -60), (3.3, -45), (4.1, -88), (5, -4), (7.9, -4), (8.3, -52), (9.6, -46), (10.2, -4), (13.3, -20), (13.7, -86), (14.4, -80), (15.2, -40), (16.2, -30), (16.6, -100), (16.9, -70), (17.1, -100), (17.4, -4)) - m * 10,
          0, -4 - ch(t, (0, 0), (2, 22), (4.8, 0), (8, 20), (10, 0), (13.6, 14), (15, 0)) + 0]
    d[0] += math.sin(f) * 30 * amp; es[0] -= math.sin(f) * 30 * amp
    pisca = 1 if (t % 3.1) < .12 or 14.55 < t < 14.68 else 0
    susp = ch(t, (0, 0), (13.0, 0), (13.3, 1), (16.5, 1), (16.8, 0))
    pe = dict(boca=[0, 0, 0, 0, 0, 0, .8 + .25 * (1 - e * .5), max(.3, e * 1.9), 1], dentes=[0, 0, 0, 0, 0, 0, 1, .02 if e < .25 else 1, 1],
              palpD=[0, 0, 0, 0, 0, 0, 1, pisca, 1], palpE=[0, 0, 0, 0, 0, 0, 1, pisca, 1],
              sobD=[0, 0, -14 * susp, 0, -.35 - .35 * l - .3 * susp, 0, 1, 1, 1], sobE=[0, 0, 14 * susp, 0, -.35 - .35 * l - .3 * susp, 0, 1, 1, 1], goma=[0, 0, 0, 0, ch(t, (0, -.6), (12, .2), (24, 1)), 0, 1, 1 + .25 * math.sin(t * 2), 1])
    return dict(p=[x, -60 + abs(math.sin(f)) * .04 * amp, z], giro=corpo, cabeca=cab, direito=d, esquerdo=es, pernas=[-math.sin(f) * 34 * amp, math.sin(f) * 34 * amp], brilho=.55 + .35 * math.sin(t * 3.3), pecas=pe)

def fornalha(t, k):
    e, m, l = env['fornalha'][k], lento['fornalha'][k], mlento['fornalha'][k]
    if t < 45.35 or 61.3 < t < ESCURO: return dict(p=SUMIDO, giro=0, cabeca=[0] * 3, direito=[0] * 3, esquerdo=[0] * 3, pernas=[0, 0], brilho=0, pecas={})
    final = t >= ESCURO
    if final: x, z, base = 1.0 + ruido(t * .5, 4) * .03, 37.3, 0.
    else:
        x = ch(t, (45, 5.7), (51.5, 5.7), (54, 5.2)); z = ch(t, (45, 46.45), (47.2, 46.45), (48.6, 46.9), (51.6, 46.9), (54.0, 47.7), (58, 47.7), (59, 48.1))
        base = math.degrees(math.atan2(-(4.6 - x), 50.1 - z))
    amp = pf(t, x, z); f = pf.f
    T = t - 63.45 if final else t
    if final:
        cab = [ch(T, (0, 6), (.6, -4), (5.2, -2), (6.0, 4)) + m * 7 - l * 4, ruido(t, 2) * 5 + math.sin(t * 5) * l * 5, ch(T, (0, 0), (.5, 15), (1.9, 13), (2.6, -10), (4.0, 8), (5.2, -9), (6.3, 10), (7.6, 8))]
        d = [ch(T, (0, -6), (.4, -6), (.8, -84), (1.9, -78), (2.4, -40), (3.2, -70), (4.2, -44), (5.3, -30), (6.0, -150), (8, -150)) - m * 10, 0, 6 + ch(T, (0, 0), (2.3, 0), (2.7, 26), (4.5, 20), (6.0, 0)) + (24 * math.sin(t * 11) if T > 6.1 else 0)]
        es = [ch(T, (0, -10), (2.2, -10), (2.7, -58), (4.0, -46), (4.8, -88), (5.6, -20)) - m * 8, 0, -8 - ch(T, (0, 0), (2.7, 26), (4.5, 10), (6, 4))]
    else:
        cab = [ch(t, (45, 16), (46.5, 12), (47.3, 0), (50, 4), (52.5, -8), (54.6, 2), (57.3, 8), (59, 10)) + m * 8 - l * 4, ruido(t, 2) * 3 + math.sin(t * 5) * l * 4,
               ch(t, (45, 0), (45.8, 18), (47.2, 14), (48.2, -8), (49.6, 12), (51.2, 0), (52.6, 16), (54.4, 12), (55.6, -9), (57.2, 11), (59, 14))]
        d = [ch(t, (45, -8), (47.3, -8), (47.9, -88), (49.2, -84), (50.2, -50), (51.4, -8), (55.0, -8), (55.6, -46), (57.0, -34), (57.4, -92), (58.8, -90), (60, -70)) - m * 8,
             ch(t, (47.4, 0), (47.9, -38), (49.4, -34), (50.2, 0)), 6 + ch(t, (45, 0), (55.2, 0), (55.8, 26), (57, 16), (57.4, 0))]
        es = [ch(t, (45, -8), (47.5, -8), (48.1, -62), (49.4, -70), (50.3, -40), (51.4, -8), (55.2, -8), (55.8, -50), (57.0, -30), (58, -10)) - m * 8, ch(t, (47.5, 0), (48.1, 40), (49.6, 40), (50.3, 0)), -8 - ch(t, (45, 0), (55.8, 26), (57, 8))]
    d[0] += math.sin(f) * 20 * amp; es[0] -= math.sin(f) * 20 * amp
    q = [min(34, e * 34) + 2, 0, 0, 0, 0, 0, 1, 1, 1]
    return dict(p=[x, -60, z], giro=(180 if final else 0) * 0 + (0 if not final else 0) + base, cabeca=cab, direito=d, esquerdo=es, pernas=[-math.sin(f) * 24 * amp, math.sin(f) * 24 * amp],
                brilho=min(1, .55 + .25 * math.sin(t * 7) * math.sin(t * 3.1) + .5 * e), pecas=dict(queixo=q, bigD=[0, 0, -m * 10, 0, 0, 0, 1, 1, 1], bigE=[0, 0, m * 10, 0, 0, 0, 1, 1, 1], brasa=[0, 0, 0, 0, 0, 0, 1, 1, 1]))

def eu(t, k):
    pe = dict(queixo=neutra(6), chave=[0, 0, t * 40 if t > 44 else 0, 0, 0, 0, 1, 1, 1])
    if t < 58.2:    # caído de costas, a cabeça escorada
        ac = suave(t, 44.05, 44.25); tr = math.sin(t * 60) * 3 * (44.05 < t < 44.7)
        pe['queixo'] = neutra(8 + 26 * suave(t, 44.2, 44.5))
        return dict(p=[5.5, -60, 49.6], giro=180, tomba=[80, 0, 0, 0, .14, 0], cabeca=[24 + 4 * ac, -10 + 8 * ac + tr, 12 - 14 * ac], direito=[-8, 0, 38], esquerdo=[-14, 0, -52], pernas=[-6, 4], brilho=.0 if t < 44.05 else (1 if t > 44.6 or int(t * 24) % 3 else .2), pecas=pe)
    if t < 61.45 or t >= ESCURO: return dict(p=SUMIDO, giro=0, cabeca=[0] * 3, direito=[0] * 3, esquerdo=[0] * 3, pernas=[0, 0], brilho=0, pecas={})
    # em pé, colado na cara
    u = t - SUSTO; s = math.sin(t * 70) * 4; pe['queixo'] = neutra(48)
    cx, cz, cy = 4.35, 50.35, YAW_SUSTO
    d = 1.35 - .45 * suave(t, SUSTO - .1, SUSTO + .12) + .02 * s / 4
    return dict(p=[cx - math.sin(math.radians(cy)) * d, -60 + .02, cz + math.cos(math.radians(cy)) * d], giro=cy + 180, cabeca=[-6 + s * .6, s, 10 + s], direito=[-96 + s, -14, 0], esquerdo=[-100 - s, 14, 0], pernas=[0, 0], brilho=1, pecas=pe)
YAW_SUSTO = -150.

def palco(t, i, x, cam):
    """capivara, tucano e tatu: parados até você chegar; aí as cabeças seguem você"""
    if t >= ESCURO: x = [-2.6, -.9, 2.9][i]
    alvo = math.degrees(math.atan2(-(cam[0] - x), -(cam[1] - 41.3) if False else (41.3 - cam[1]))) if cam[1] < 41 else -70
    alvo = max(-75, min(75, alvo)); a = suave(t, 28.1 + i * .16, 28.24 + i * .16)
    toca = 1 - suave(t, 27.9, 28.0)     # antes, dançam duro no ritmo
    b = math.sin(t * math.pi * 2.2 + i) ; b = math.copysign(abs(b) ** .35, b)
    cab = [toca * b * 7, a * -alvo + toca * b * 16, a * [9, -8, 11][i]]
    if t >= ESCURO: cab = [0, [-28, -20, 30][i], 8]
    d = [[-52 + toca * b * 16, -58 + toca * b * 6, -50 + toca * b * 26][i], [-26, -14, 0][i], 0]; e = [[-58, -18 + toca * b * 14, -50 - toca * b * 26][i], [30, 0, 0][i], -6]
    luz = .25 * toca + a * (.45 + .55 * suave(t, 31.2, 31.5))
    if t >= ESCURO: luz = .7
    return dict(p=[x, -59, 41.3], giro=180 + toca * b * 5, cabeca=cab, direito=d, esquerdo=e, pernas=[0, 0], brilho=luz, pecas=dict(queixo=neutra(toca * max(0, b) * 14 + a * 10)))

def camera(t, k):
    if t >= VOLTA - .6:
        return [1.0 + ruido(t * .7, 3) * .02, -59 + math.sin(t * 2.1) * .012, 41.0, 180 + ruido(t, 5) * 2.2 + ch(t, (63.2, 16), (64.2, 0)), ch(t, (63, 26), (64.2, 9)) + ruido(t, 6) * 1.2]
    x = ch(t, (0, .5), (24, .5), (28.5, -.4), (32.8, -.4), (35.2, 5.5), (38.6, 5.5), (41.6, 4.7), (45.8, 4.7), (51.2, 4.7), (53.2, 4.35))
    z = linha(t, (0, 0), (5.6, 0), (13.1, 9.6), (17.3, 9.6), (20.4, 20.9), (23.5, 20.9), (27.0, 31.2), (28.1, 33.0), (30.6, 35.3), (32.6, 35.3), (36.4, 46.4), (38.0, 47.6), (39.0, 47.6), (41.8, 49.85), (51.2, 49.85), (53.2, 50.35))
    amp = pc(t, x, z)
    yaw = ch(t, (0, 4), (.6, 0), (5.4, 0), (6.6, -7), (10.2, -9), (10.7, -6), (12.8, -7), (13.4, -9), (17.2, -8), (18.6, -2), (20.1, -1), (21.0, -4), (21.6, -19), (23.2, -17), (23.8, -3), (25.4, 0), (26.4, -20), (27.4, 18), (28.4, 2), (30.9, 2), (31.6, 6), (32.7, 0), (33.6, -34), (35.0, -16), (36.0, 0), (38.8, -2), (41.4, -33), (44.9, -34),
             (45.35, -36), (46.15, -168), (51.0, -169), (53.4, -166), (58.75, -166), (59.35, -44), (60.2, -40), (60.9, -58), (61.15, -58), (61.5, YAW_SUSTO), (62.4, YAW_SUSTO))
    pit = ch(t, (0, 4), (.6, 1), (10.3, 1), (10.9, 17), (12.7, 15), (13.4, 2), (18.5, 0), (20.1, -4), (20.6, -24), (21.2, -22), (21.8, -1), (25, 0), (28.3, -5), (32.6, -5), (33.6, 2), (36.4, 6), (38.5, 14), (39.6, 20), (41.7, 40), (45.0, 41), (45.4, 34), (46.2, -11), (51, -12), (53.4, -14), (58.8, -13), (59.35, 40), (61.15, 34), (61.5, 1), (62.4, 0))
    y = -60 - ch(t, (0, 0), (40, 0), (41.8, .28), (45.2, .28), (45.9, 0)) + abs(math.sin(pc.f)) * .055 * amp
    tr = 1.6 * math.sin(t * 57) * (SUSTO < t < ESCURO)
    medo = suave(t, 46, 47) * .8
    return [x + ruido(t, 11) * .02 + math.cos(pc.f) * .03 * amp, y, z, yaw + ruido(t, 12) * .7 + tr + medo * math.sin(t * 19) * .25, pit + ruido(t, 13) * .5 + tr + medo * math.sin(t * 23) * .2]

# ---------------------------------------------------------------- cartazes
FONTE = str(RAIZ.parent / 'video-teste/public/fonts/inter-latin-800-normal.woff2')
FPIX = str(RAIZ.parent / 'video-teste/public/fonts/press-start-2p-latin-400-normal.woff2')
def letreiro():
    im = Image.new('RGBA', (512, 160), (26, 12, 14, 255)); d = ImageDraw.Draw(im); f = ImageFont.truetype(FPIX, 40)
    d.rectangle((4, 4, 507, 155), outline='#ff9b2e', width=8)
    for y, s, c in ((52, 'PIZZARIA DO', '#ffe08a'), (108, 'FORNALHA', '#ff5a2a')):
        while d.textlength(s, font=f) > 440: f = ImageFont.truetype(FPIX, f.size - 1)
        if s == 'FORNALHA': f = ImageFont.truetype(FPIX, 50)
        d.text((256, y), s, font=f, fill=c, anchor='mm')
    im.save(SAIDA / 'letreiro.png')
def cartaz(nome, fundo, linhas, figura=None):
    im = Image.new('RGBA', (192, 256), fundo); d = ImageDraw.Draw(im); d.rectangle((3, 3, 188, 252), outline='#2a1a14', width=5)
    if figura:
        g = figura.resize((figura.width * 9, figura.height * 9), 0); im.alpha_composite(g, (96 - g.width // 2, 70))
    for y, s, n, c in linhas:
        f = ImageFont.truetype(FONTE, n); d.text((96, y), s, font=f, fill=c, anchor='mm')
    im.save(SAIDA / f'{nome}.png')
sk = Image.open(CENA / 'skin.png').convert('RGBA')
cabe = sk.crop((8, 8, 16, 16)); cabe.alpha_composite(sk.crop((40, 8, 48, 16)))
sombra = Image.new('RGBA', (16, 18)); sombra.paste('#15131a', (4, 0, 12, 8)); sombra.paste('#15131a', (0, 8, 16, 18)); sombra.putpixel((6, 4), (245, 194, 31, 255)); sombra.putpixel((9, 4), (63, 116, 221, 255))
letreiro()
cartaz('cartaz1', '#e9c46a', [(34, 'NOVA ATRAÇÃO', 22, '#8a1c12'), (238, 'EM BREVE', 20, '#8a1c12')], sombra)
cartaz('cartaz2', '#8fc7a4', [(60, 'HOJE:', 34, '#20402c'), (120, 'RODÍZIO', 36, '#8a1c12'), (175, 'coma com', 24, '#20402c'), (205, 'os bonecos!', 24, '#20402c')])
cartaz('cartaz3', '#d8d2c0', [(60, 'PROIBIDO', 30, '#a3201a'), (110, 'mexer nos', 26, '#222222'), (145, 'bonecos', 26, '#222222'), (200, 'eles mordem', 24, '#a3201a')])
imagens = [dict(arquivo='letreiro.png', p=[1, -54.6, 26.93], giro=0, larg=6.4, alt=2.0, brilha=True), dict(arquivo='cartaz1.png', p=[7.7, -58.0, 43.94], giro=0, larg=1.2, alt=1.6, brilha=False),
           dict(arquivo='cartaz2.png', p=[-3.2, -58.0, 26.93], giro=0, larg=1.2, alt=1.6, brilha=False), dict(arquivo='cartaz3.png', p=[8.0, -58.1, 52.94], giro=0, larg=1.1, alt=1.45, brilha=False)]

# ---------------------------------------------------------------- cenário
P = ['time set 18000', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}')
B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
F(-2, -61, -8, 3, -61, 24, 'gray_concrete'); F(-4, -61, -8, -3, -61, 26, 'smooth_stone'); F(4, -61, -8, 5, -61, 26, 'smooth_stone'); F(-8, -61, 24, 9, -61, 26, 'smooth_stone')
for z in range(-6, 24, 4): F(0, -61, z, 1, -61, z + 1, 'white_concrete' if z % 8 else 'light_gray_concrete')
for i, z in enumerate(range(-3, 25, 7)):
    x = -3 if i % 2 else 4
    F(x, -60, z, x, -57, z, 'dark_oak_fence'); B(x, -56, z, 'lantern'); B(x, -57, z, 'dark_oak_fence')
casas = [(-13, 0, 'bricks', 'spruce_planks'), (-13, 10, 'white_terracotta', 'dark_oak_planks'), (-13, 20, 'cyan_terracotta', 'spruce_planks'), (7, -2, 'light_blue_terracotta', 'dark_oak_planks'), (7, 8, 'bricks', 'spruce_planks'), (7, 17, 'yellow_terracotta', 'dark_oak_planks')]
for x, z, par, teto in casas:
    F(x, -60, z, x + 7, -56, z + 6, par + ' hollow'); F(x - 1, -55, z - 1, x + 8, -55, z + 7, teto); F(x + 1, -54, z, x + 6, -54, z + 6, teto); F(x + 2, -53, z + 1, x + 5, -53, z + 5, teto)
    lado = x + 7 if x < 0 else x
    for w in (z + 1, z + 4): F(lado, -58, w, lado, -57, w + 1, 'yellow_stained_glass'); B(lado + (-1 if x < 0 else 1), -58, w, 'light[level=15]')
    F(lado, -60, z + 3, lado, -59, z + 3, 'dark_oak_planks')
# pizzaria: fachada, salão, sala dos fundos
F(-9, -61, 27, 10, -61, 54, 'black_concrete')
for x in range(-8, 10):
    for z in range(28, 44):
        if (x + z) % 2: B(x, -61, z, 'white_concrete')
F(-9, -60, 27, 10, -54, 44, 'red_terracotta hollow'); F(-8, -60, 28, 9, -55, 43, 'air'); F(-8, -56, 28, 9, -56, 43, 'spruce_planks'); F(-9, -53, 27, 10, -53, 27, 'black_concrete')
for a in (('-9', 27, '-9', 44), ('10', 27, '10', 44)): P.append(f'fill {a[0]} -58 {a[1]} {a[2]} -57 {a[3]} yellow_terracotta')
F(-9, -58, 44, 10, -57, 44, 'yellow_terracotta'); F(-9, -58, 27, 10, -57, 27, 'yellow_terracotta'); F(-9, -61, 28, 10, -61, 28, 'black_concrete')
F(0, -60, 27, 1, -58, 27, 'air'); F(-1, -60, 27, -1, -57, 27, 'polished_blackstone'); F(2, -60, 27, 2, -57, 27, 'polished_blackstone'); F(0, -57, 27, 1, -57, 27, 'polished_blackstone')
F(-7, -59, 27, -5, -58, 27, 'orange_stained_glass'); F(5, -59, 27, 8, -58, 27, 'orange_stained_glass')
F(-3, -61, 24, 5, -61, 26, 'polished_andesite'); B(-2, -60, 26, 'potted_red_tulip'); B(3, -60, 26, 'potted_red_tulip'); B(-1, -56, 26, 'light[level=14]'); B(3, -56, 26, 'light[level=14]'); B(1, -57, 25, 'light[level=12]')
# mesas
for x, z in ((-6, 30), (-6, 34), (6, 30), (6, 34), (-6, 38)):
    F(x, -60, z, x + 1, -60, z + 2, 'spruce_fence'); F(x, -59, z, x + 1, -59, z + 2, 'red_carpet' if z % 8 else 'white_carpet'); B(x, -59, z + 1, 'candle[candles=3,lit=true]'); B(x + 1, -59, z, 'cake')
    for w in (z, z + 2): B(x - 1, -60, w, 'oak_stairs[facing=west]'); B(x + 2, -60, w, 'oak_stairs[facing=east]')
# palco
F(-5, -60, 40, 4, -60, 43, 'spruce_planks'); F(-5, -60, 39, 4, -60, 39, 'spruce_slab'); F(-5, -59, 43, 4, -57, 43, 'purple_wool'); F(-5, -59, 40, -5, -57, 43, 'red_wool'); F(4, -59, 41, 4, -57, 43, 'red_wool')
for x in range(-5, 5): B(x, -56, 40, 'red_wool' if x % 2 else 'yellow_wool')
LUZES = [(-3, -57, 32, 13), (3, -57, 32, 13), (-3, -57, 37, 13), (4, -57, 38, 11), (-2, -57, 41, 12), (1, -57, 41, 12)]
for x, y, z, n in LUZES: B(x, y, z, f'light[level={n}]')
for x, z in ((-3, 31), (3, 31), (-3, 36), (4, 36)): B(x, -56, z, 'ochre_froglight')
# porta dos fundos e oficina
F(5, -60, 44, 6, -58, 44, 'air'); F(1, -61, 45, 10, -61, 54, 'polished_deepslate'); F(1, -60, 45, 10, -56, 54, 'deepslate_bricks hollow'); F(2, -60, 46, 9, -57, 53, 'air'); F(5, -60, 45, 6, -58, 45, 'air')
for q in range(34): 
    B(rnd.choice([1, 10]), rnd.randint(-60, -57), rnd.randint(46, 53), rnd.choice(['cracked_deepslate_bricks', 'deepslate_tiles', 'cobbled_deepslate'])); B(rnd.randint(2, 9), rnd.randint(-60, -57), 54, rnd.choice(['cracked_deepslate_bricks', 'cobbled_deepslate']))
F(5, -60, 52, 6, -60, 53, 'barrel[facing=up]'); B(5, -59, 53, 'iron_block'); B(7, -60, 53, 'blast_furnace[facing=north,lit=true]'); B(8, -60, 53, 'anvil'); B(9, -60, 53, 'smithing_table'); B(4, -60, 53, 'hopper'); B(3, -60, 53, 'crafting_table')
F(2, -59, 47, 2, -59, 52, 'spruce_slab[type=top]'); F(2, -58, 47, 2, -58, 52, 'air')
for z, b in ((47, 'skeleton_skull[rotation=12]'), (49, 'iron_trapdoor'), (50, 'chain'), (51, 'zombie_head[rotation=12]')): B(2, -58, z, b)
B(9, -60, 47, 'cauldron'); B(9, -60, 48, 'chest[facing=west]'); B(9, -57, 52, 'cobweb'); B(2, -57, 46, 'cobweb'); B(7, -57, 49, 'chain'); B(7, -58, 49, 'soul_lantern[hanging=true]'); B(4, -57, 51, 'chain')
OFIC = [(4, -57, 48, 11), (6, -57, 51, 11), (5, -58, 47, 9)]
for x, y, z, n in OFIC: B(x, y, z, f'light[level={n}]')
P += ['gamemode survival @a', 'clear @a', 'kill @e[type=item]']

# ---------------------------------------------------------------- quadros
quadros, feitos = [], set()
def uma(n, q, t):
    if t >= q and n not in feitos: feitos.add(n); return True
    return False
apagado = {}
def luzes(ev, quais, frac, chave):
    if apagado.get(chave) == frac: return
    apagado[chave] = frac
    for x, y, z, n in quais: ev.append(f'bloco {x} {y} {z} light[level={max(0, round(n * frac))}]')
r4 = lambda v: [round(float(a), 4) for a in v]
def limpa(d): return {k: ({n: r4(x) for n, x in v.items()} if k == 'pecas' else r4(v) if isinstance(v, (list, tuple)) else round(float(v), 4)) for k, v in d.items()}
for k in range(N):
    t = k / QPS; cam = camera(t, k); ev = []
    at = dict(nando=nando(t, k), fornalha=fornalha(t, k), eu=eu(t, k))
    for i, (n, x) in enumerate((('capivara', -2.7), ('tucano', -.4), ('tatu', 1.9))): at[n] = palco(t, i, x, (cam[0], cam[2]))
    for i, (q, a, b, s) in enumerate(baloes):
        if uma(f'f{i}', a, t): ev.append(f'fala {q} {s}')
        if uma(f'c{i}', b, t) and not any(o[0] == q and abs(o[1] - b) < .06 for o in baloes): ev.append(f'cala {q}')
    if t < 45.3 and k % (12 if t < 10 else 6) == 0 and t > 2:      # o roxo pingando do braço
        p = at['nando']['p']; g = math.radians(at['nando']['giro']); ev.append(f"particula dripping_obsidian_tear {p[0] - math.cos(g) * .36:.2f} {p[1] + .78:.2f} {p[2] - math.sin(g) * .36:.2f} 0 0 0")
    if t > 45.4 and t < ESCURO:
        p = at['fornalha']['p']
        if k % 3 == 0 and t < 52: ev.append(f'particula falling_obsidian_tear {p[0] + rnd.uniform(-.5, .5):.2f} {p[1] + rnd.uniform(1.2, 2.2):.2f} {p[2] + rnd.uniform(-.2, .3):.2f} 0 0 0')
    if t > 45.4:
        p = at['fornalha']['p']
        if k % 4 == 0: ev.append(f'particula smoke {p[0] + rnd.choice([-.45, .45]):.2f} {p[1] + 2.55:.2f} {p[2] - .2 if t < ESCURO else p[2]:.2f} 0 .03 0')
        if k % 9 == 0 and t < ESCURO: ev.append(f'particula small_flame {p[0] + rnd.uniform(-.2, .2):.2f} {p[1] + 1.35:.2f} {p[2] + .5:.2f} 0 .02 .01')
    if 44.05 < t < 44.6 and k % 2 == 0: ev.append(f'particula electric_spark {5.5 + rnd.uniform(-.3, .3):.2f} -59.6 {51 + rnd.uniform(-.3, .3):.2f} {rnd.uniform(-.5, .5):.2f} .4 {rnd.uniform(-.5, .5):.2f}')
    # luzes falhando
    pis = lambda a, b: a < t < b and math.sin(t * 47) + math.sin(t * 29) > .2
    luzes(ev, LUZES, .15 if pis(31.1, 31.9) else .45 if 31.9 <= t < ESCURO else 1 if t < 31.1 else .7, 'salao')
    luzes(ev, OFIC, .1 if pis(44.0, 45.2) or pis(58.7, 59.1) else 1.25 if t > 46 else 1, 'oficina')
    if uma('fecha', 45.5, t): F2 = [f'bloco {x} -58 45 deepslate_bricks' for x in (5, 6)] + [f'bloco {x} {y} 45 iron_door[facing=north,half={h},hinge={g}]' for x, g in ((5, 'left'), (6, 'right')) for y, h in ((-60, 'lower'), (-59, 'upper'))]; ev += F2
    quadros.append(dict(cam=r4(cam), atores={n: limpa(a) for n, a in at.items()}, eventos=ev))
vis = dict(nando=bonecos.amigo(SAIDA), fornalha=bonecos.vilao(SAIDA), eu=bonecos.eu(SAIDA, CENA / 'skin.png'), capivara=bonecos.capivara(SAIDA), tucano=bonecos.tucano(SAIDA), tatu=bonecos.tatu(SAIDA))
sk.save(SAIDA / 'skin.png')
json.dump(dict(preparo=P, skin='skin.png', imagens=imagens, mao=[-.15, -.24, -.4], atores={n: dict(tipo='minecraft:zombie', visual=v, **({'nome': 'Nando'} if n == 'nando' else {'nome': 'Fornalha'} if n == 'fornalha' else {})) for n, v in vis.items()}, quadros=quadros), open(SAIDA / 'cena.json', 'w'))

# ---------------------------------------------------------------- som: ambiente e efeitos
for i, (t, z) in enumerate(pc.passos): por(jogo(f'step/{"stone" if z < 27 or z > 44 else "wood"}{i % 6 + 1}'), t, .34, .5 if z > 27 else 0)
for i, (t, z) in enumerate(pn.passos): por(jogo(f'step/{"stone" if z < 27 else "wood"}{(i + 3) % 6 + 1}'), t, .22 if t < 25 else .12, .5 if z > 27 else 0)
for t, z in pf.passos: por(nivelar(jogo('random/anvil_land')[:int(.35 * SR)], .05), t, .7, .8)
n = np.arange(len(seco)) / SR; g = np.random.default_rng(3)
curva = lambda *ks: np.interp(n, [a for a, _ in ks], [b for _, b in ks])
seco += passa(g.normal(0, 1, len(n)), 'band', [140, 520]) * .012 * curva((0, 1), (25, 1), (27, .1), (71, .1))
grilo = passa(g.normal(0, 1, len(n)), 'band', [4200, 4700]) * (np.sin(2 * np.pi * 21 * n) > 0) * (np.sin(2 * np.pi * .7 * n) > -.1); seco += grilo * .012 * curva((0, 1), (24.5, 1), (26, 0))
zumb = (np.sin(2 * np.pi * 60 * n) + .5 * np.sin(2 * np.pi * 120 * n) + .3 * np.sin(2 * np.pi * 180 * n)); seco += zumb * .010 * curva((0, 0), (26, 0), (27, 1), (62.4, 1), (62.5, 0), (63.4, 0), (63.6, 1))
grave = np.sin(2 * np.pi * 41 * n + 2 * np.sin(2 * np.pi * .13 * n)) + .7 * np.sin(2 * np.pi * 43.6 * n); seco += grave * .05 * curva((0, 0), (10, 0), (11, .5), (17, .35), (31, .3), (32, .9), (44, 1), (46, 1.7), (58, 1.7), (61.4, 1), (61.5, 0), (63.4, 0), (64, .7))
# caixinha de música do salão: melodia nossa, desafinando quando a luz cai
notas = [0, 4, 7, 11, 9, 7, 4, 2, 0, 3, 7, 10, 8, 7, 3, 2]
t0 = 24.2; i = 0
while t0 < 33.5:
    des = 1 if t0 < 28 else 1 - .05 * min(1, (t0 - 28) / 4); f = 523.25 * 2 ** (notas[i % 16] / 12) * des; d = np.arange(int(1.1 * SR)) / SR
    por(((np.sin(2 * np.pi * f * d) + .4 * np.sin(2 * np.pi * f * 3.01 * d) * np.exp(-d * 9)) * np.exp(-d * 4.5) * .05).astype(np.float32), t0, min(1, (t0 - 23.6) / 2.5) * (1 if t0 < 31 else .5), .9)
    t0 += .24 if t0 < 28 else .24 + .05 * (t0 - 28); i += 1
def coracao(t, v):
    d = np.arange(int(.18 * SR)) / SR; x = np.sin(2 * np.pi * (62 - 90 * d) * d) * np.exp(-d * 22); por(x, t, v); por(x, t + .22, v * .7)
t0 = 39.0
while t0 < 61.4: coracao(t0, .22 + .16 * min(1, (t0 - 39) / 14)); t0 += 1.05 - .45 * min(1, (t0 - 39) / 20)
def range_metal(t, v, f0=300, f1=520, dur=.5):
    d = np.arange(int(dur * SR)) / SR; f = f0 + (f1 - f0) * d / dur + 25 * np.sin(2 * np.pi * 17 * d); por(passa(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)), 'band', [500, 2600]) * np.sin(np.pi * d / dur) * .12, t, v, .8)
for i in range(3): range_metal(28.1 + i * .16, .7, 240 + 60 * i, 380 + 60 * i, .28)
range_metal(44.05, 1, 260, 620, .55); range_metal(58.3, .8, 200, 420, .6); range_metal(60.9, .7, 300, 260, .5)
for a in (31.15, 31.5, 44.05, 44.5, 58.75): por(passa(g.normal(0, 1, int(.12 * SR)), 'high', 2500) * np.exp(-np.arange(int(.12 * SR)) / (.03 * SR)) * .10, a, 1, .5)
por(nivelar(jogo('block/iron_door/close1') if 'minecraft/sounds/block/iron_door/close1.ogg' in nomes else jogo('random/anvil_land'), .16), 45.5, 1, .9)
def batida(t, v, f=46, dur=1.6):
    d = np.arange(int(dur * SR)) / SR; por((np.sin(2 * np.pi * (f + 40 * np.exp(-d * 14)) * d) * np.exp(-d * 2.6)).astype(np.float32), t, v, .6)
batida(43.75, .45); batida(46.05, .75)
fogo = jogo('fire/fire'); 
for a in np.arange(45.4, 61, len(fogo) / SR): por(pontas(nivelar(fogo.copy(), .05), .1), a, .7)
for a in np.arange(63.4, 70, len(fogo) / SR): por(pontas(nivelar(fogo.copy(), .05), .1), a, .6)
# susto: metal rasgando, original
d = np.arange(int(.9 * SR)) / SR; s = sum(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 31 * d))) / SR)) for f in (311, 467, 743, 1181)) / 4 + g.normal(0, .5, len(d))
por(pontas(passa(np.tanh(s * 2), 'band', [250, 7000]) * .33, .01), SUSTO - .02, 1); batida(SUSTO - .02, .8, 40, .9)
for a, v in ((62.62, .8), (62.95, .7), (63.2, 1)): por(nivelar(jogo('random/anvil_land')[:int(.5 * SR)], .12), a, v, .9)
resp = passa(g.normal(0, 1, len(n)), 'band', [500, 1800]) * np.clip(np.sin(2 * np.pi * .55 * n), 0, 1) ** 1.5; seco += resp * .035 * curva((0, 0), (63.4, 0), (63.6, 1), (71, 1))
imp = g.normal(0, 1, int(.9 * SR)) * np.exp(-np.arange(int(.9 * SR)) / (.2 * SR)); imp /= np.sqrt((imp ** 2).sum())
mix = (seco + passa(fftconvolve(sala, imp)[:len(seco)], 'low', 4200) * .5)[:int(N / QPS * SR)]
dentro = int(VOLTA * SR); mix[dentro:] = .75 * mix[dentro:] + .5 * passa(mix[dentro:], 'low', 1500)
mix[int((SUSTO + .87) * SR):int(62.6 * SR)] *= .0
mix = np.tanh(pontas(mix, .03) * 1.5) * .85
with wave.open(str(SAIDA / 'som.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

# ---------------------------------------------------------------- por cima da imagem: apagão e o visor de dentro do boneco
m = Image.new('L', (1080, 1920), 255); d = ImageDraw.Draw(m)
d.rounded_rectangle((70, 470, 1010, 1420), 150, fill=0)
from PIL import ImageFilter
m = m.filter(ImageFilter.GaussianBlur(16)); visor = Image.new('RGBA', (1080, 1920), (9, 7, 10, 255)); visor.putalpha(m)
d = ImageDraw.Draw(visor)
for i in range(9): x = 150 + i * 98; d.polygon([(x - 34, 1452), (x + 34, 1452), (x, 1372)], fill=(196, 188, 170, 235))
for x, y in ((60, 420), (1020, 420), (60, 1480), (1020, 1480)): d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=(120, 100, 60, 255)); d.line((x - 14, y - 14, x + 14, y + 14), fill=(50, 40, 25, 255), width=7)
visor.save(SAIDA / 'visor.png')
json.dump(dict(preto=[ESCURO, VOLTA], visor=VOLTA), open(SAIDA / 'camadas.json', 'w'))
print(N, 'quadros; passos', len(pc.passos), len(pn.passos), [(q, a, round(a + (c - b), 2)) for q, a, _, b, c in falas])
