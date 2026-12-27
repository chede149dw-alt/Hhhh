#!/usr/bin/env python3
"""Cena da Lua: o rojão acerta a testa dela, ela desce para saber quem foi, o vizinho entrega e o irmão Sol acorda.

Uso: python3 ferramentas/lua.py <pasta de saída>
"""
import json, math, random, subprocess, sys, wave
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, str(Path(__file__).parent))
import bonecos
RAIZ = Path(__file__).resolve().parent.parent
V = RAIZ / 'cenas/lua/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
QPS, SR, DUR = 30, 48000, 60.6
rnd = random.Random(5); N = int(DUR * QPS)

def ler(arq, de=0, ate=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(de)] + (['-to', str(ate)] if ate else []) + ['-i', str(arq), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, check=True, capture_output=True).stdout, np.float32).copy()
indice = next(Path.home().glob('.gradle/caches/fabric-loom/assets/indexes/1.21.1*.json')); nomes = json.loads(indice.read_text())['objects']
def jogo(n): h = nomes[f'minecraft/sounds/{n}.ogg']['hash']; return ler(indice.parent.parent / 'objects' / h[:2] / h)
def pontas(x, s=.012): n = int(s * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def nivelar(x, a=.12): return x * a / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
def passa(x, tipo, f, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
seco = np.zeros(int(DUR * SR) + SR); sala = np.zeros_like(seco)
def por(x, t, v=1., eco=0.): i = int(t * SR); n = min(len(x), len(seco) - i); seco[i:i + n] += x[:n] * v; sala[i:i + n] += x[:n] * v * eco

LANCA, BATE = 3.75, 5.7
falas = [('eu', .4, 'p', .03, 3.15), ('lua', BATE + .15, 'l', .03, .95), ('eu', 7.25, 'p', 4.12, 6.40), ('lua', 13.5, 'l', 2.58, 6.42), ('eu', 17.65, 'p', 7.30, 10.05), ('lua', 20.75, 'l', 7.56, 8.82),
         ('eu', 22.3, 'p', 10.80, 13.44), ('ze', 26.1, 'z', .03, 2.58), ('eu', 28.8, 'p', 13.95, 15.78), ('lua', 33.8, 'l', 9.62, 14.42), ('eu', 38.9, 'p', 16.33, 19.30), ('lua', 42.3, 'l', 15.05, 17.88),
         ('lua', 45.7, 'l', 18.66, 21.32), ('sol', 49.9, 's', .0, 1.16), ('ze', 51.5, 'z', 3.98, 5.56), ('sol', 54.0, 's', 2.68, 7.95)]
trilhas = {}
for quem, t, a, de, ate in falas:
    x = nivelar(pontas(ler(V / f'{a}.mp3', de, ate)), .125)
    if quem in ('lua', 'sol'):        # voz de gigante: um tom abaixo por baixo e muito eco
        r = .80 if quem == 'lua' else .74; y = np.interp(np.arange(len(x)) * 1., np.arange(len(x)) / 1., x); g = np.abs(passa(x, 'low', 900)); x = x + .5 * passa(x, 'low', 420) * 1.6 + .25 * passa(np.tanh(x * 5), 'low', 260)
        if t < 6: x = passa(x, 'low', 2600) * .8
    x = nivelar(x, .125 if quem != 'ze' or t < 40 else .07)
    trilhas.setdefault(quem, np.zeros_like(seco))[int(t * SR):int(t * SR) + len(x)] += x
    por(x, t, 1, {'lua': .9, 'sol': 1.1}.get(quem, .12))
def envelope(x):
    e = np.array([np.sqrt(np.mean(x[max(0, int((k / QPS - .03) * SR)):int((k / QPS + .03) * SR) + 1] ** 2)) for k in range(N + 1)]); return np.clip(e / .15, 0, 1.3)
def macio(e, n): j = np.hanning(n); return np.convolve(e, j / j.sum(), 'same')
env = {q: envelope(x) for q, x in trilhas.items()}; lento = {q: macio(e, 9) for q, e in env.items()}; ml = {q: macio(e, 25) for q, e in env.items()}

baloes = [('lua', 5.8, 7.0, 'AAAI!'), ('lua', 13.5, 14.5, 'QUEM FOI?'), ('lua', 14.6, 17.5, 'Quem foi que jogou um|rojão na MINHA TESTA?'), ('lua', 20.75, 22.2, 'E isso aí|na sua mão?'), ('ze', 26.1, 27.4, 'Foi ele,|dona Lua!'), ('ze', 27.5, 29.3, 'Eu vi TUDO!'),
          ('lua', 33.8, 35.2, 'Eu tava DORMINDO!'), ('lua', 35.3, 38.8, 'Fazia 4 BILHÕES de anos|que eu não tirava|um cochilo!'), ('lua', 43.2, 45.4, 'Tá bom...|eu te perdoo'), ('lua', 45.8, 47.0, 'Mas agora...'), ('lua', 47.0, 48.9, 'explica pro|meu irmão'),
          ('sol', 49.9, 51.5, 'QUEM ME ACORDOU?'), ('ze', 51.5, 53.6, 'Foi ele também,|seu Sol!'), ('sol', 54.0, 55.2, 'E você aí?'), ('sol', 55.25, 56.5, 'Contava a verdade...'), ('sol', 56.55, 58.2, 'ou botava a culpa|no Seu Zé?'), ('sol', 58.25, 60.4, 'Segue e comenta!')]

def suave(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * u * (u * (6 * u - 15) + 10)
def ch(t, *ks):
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * suave(t, a, b)
    return v
def ruido(t, s): return (math.sin(t * 1.7 + s) + math.sin(t * 2.9 + s * 2.3) * .6 + math.sin(t * .8 + s * 5.1)) / 2.6
Z9 = [0] * 3
SUMIDO = dict(p=[0, -120, 0], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas={})
E = lambda sy=1, rx=0, ry=0, rz=0, dx=0, dy=0, dz=0, sx=1: [rx, ry, rz, dx, dy, dz, sx, max(sy, .005), 1]

# ---------------------------------------------------------------- Lua
LON, PERTO = (-7., -27., 60.), (.5, -48.4, 25.)
def onde_lua(t):
    u = suave(t, 8.9, 13.2); x = LON[0] + (PERTO[0] - LON[0]) * u; y = LON[1] + (PERTO[1] - LON[1]) * u + 5 * math.sin(math.pi * u); z = LON[2] + (PERTO[2] - LON[2]) * u
    x += ch(t, (0, 0), (46.5, 0), (49.0, 7.5)); z += ch(t, (0, 0), (31.5, 0), (33.8, 6), (46.5, 6), (49, 10)); y += .35 * math.sin(t * 1.1) * u + ch(t, (0, 0), (33.6, 0), (34, 0), (49, 1.5))
    s = .8 * math.exp(-max(0, t - BATE) * 2.2) * math.sin((t - BATE) * 40) if t > BATE else 0
    return x + s, y, z
def lua(t, k, cam):
    e, m, l = env['lua'][k], lento['lua'][k], ml['lua'][k]; x, y, z = onde_lua(t)
    olha = math.degrees(math.atan2(-(cam[0] - x), cam[2] - z))          # rosto para quem filma
    acorda = suave(t, BATE, BATE + .12); bravo = ch(t, (0, 0), (BATE, 0), (6, .2), (13, 1), (17.5, .75), (20.4, .3), (22, .4), (25.2, .7), (28, 1), (39, .9), (42.2, .1), (45.2, 0), (46.5, .35), (60, .3))
    desc = ch(t, (0, 0), (20.4, 0), (20.8, 1), (25.0, 1), (25.8, 1), (26.3, 0), (42.0, 0), (42.6, .8), (45.2, .7), (45.8, .9), (48.5, .6), (49.4, 0))   # olho apertado
    inc = ch(t, (0, 14), (BATE, 14), (BATE + .2, -10), (6.6, 6), (9, 0), (13.4, 0), (14.0, -9), (15.6, 8), (17.4, 0), (20.6, 13), (25.4, 16), (26.3, -4), (28.4, 5), (33.6, 0), (34.4, -8), (36, 8), (38.4, -6), (39.4, 10), (42.4, 14), (45.2, -6), (47.6, 10), (49.4, 4), (52, -8), (54, 6), (60, 3))
    cab = [ch(t, (0, 16), (BATE, 16), (BATE + .15, -22), (6.4, 4), (9, 10), (13, 5), (33, 4), (60, 3)) + m * 7 - l * 4 + ruido(t, 1), ruido(t, 2) * 3 + math.sin(t * 5) * l * 4 + ch(t, (0, 0), (26.0, 0), (26.5, -30), (28.2, -30), (28.8, 0), (46.2, 0), (46.9, 38), (48.6, 42), (49.4, 30), (50.8, 34), (51.4, 0), (53.4, 0), (54, 14), (60, 10)), inc + math.sin(t * 6.3) * l * 4]
    if t < BATE: cab = [16 + math.sin(t * 1.6) * 3, 0, 14 + math.sin(t * .8) * 2]
    pisca = 1 if acorda and (t % 3.7) < .11 else 0; fecha = max(1 - acorda, pisca, .5 * desc, .22 * bravo)
    px = ch(t, (0, 0), (20.6, 0), (21, 0), (26, 0), (26.4, .3), (28.4, .3), (28.8, 0), (46.2, 0), (46.8, -.35), (49, -.35), (51.4, 0)); py = ch(t, (0, .2), (20.5, .2), (20.9, .42), (25, .42), (25.8, .2), (33, .05), (60, .1)) if t > 13 else .35
    nas = suave(t, BATE - .02, BATE)
    pe = dict(palpD=E(fecha), palpE=E(fecha), pupD=E(1, dx=px, dy=py), pupE=E(1, dx=px, dy=py), sobD=E(1, rz=20 * bravo - 10 * desc, dy=.5 * bravo - .5 * (1 - bravo) * acorda), sobE=E(1, rz=-20 * bravo - 10 * desc, dy=.5 * bravo - .5 * (1 - bravo) * acorda - .5 * desc),
              boca=E(max(.28, e * 2.4), sx=.55 if t < BATE else .8 + .45 * min(1, e)), dentes=E(.01 if e < .22 else 1), queimado=E(nas), touca=E(1, rz=ch(t, (0, 0), (BATE, 0), (BATE + .15, -9), (6.4, -5))))
    return dict(p=[x, y - 1.75 * 20, z], giro=olha, cabeca=cab, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=.9 - .25 * suave(t, 48, 53), pecas=pe)

# ---------------------------------------------------------------- mão que levanta quem filma
SOBE = 11.0
def altura(t): return SOBE * suave(t, 31.5, 33.8) + (.18 * math.sin(t * 1.3) * suave(t, 33, 34.5))
def mao(t):
    if t < 29.6: return SUMIDO
    y = -60 + altura(t); z = 6.5 + ch(t, (29.6, 26), (31.3, 0)); ym = ch(t, (29.6, -4), (31.0, -1.55), (31.4, -.62), (60, -.62))
    f = ch(t, (29.6, 0), (31.2, 0), (31.6, 1), (60, 1)); pe = {f'dedo{i}': E(1, rx=24 * f - 2 * math.sin(t * 1.6 + i) * f) for i in range(4)}; pe.update({f'ponta{i}': E(1, rx=26 * f) for i in range(4)}); pe['polegar'] = E(1, rz=12 * f); pe['polegarb'] = E(1, rz=16 * f)
    return dict(p=[.5, y + ym - 1.5 * 9, z - .5], giro=0, cabeca=[0, 0, 0], direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas=pe)

# ---------------------------------------------------------------- Sol
def sol(t, k, cam):
    if t < 46.2: return SUMIDO
    e, m, l = env['sol'][k], lento['sol'][k], ml['sol'][k]
    x, z = -8.5 + ch(t, (46, -4), (49.6, 0), (53, 0), (54.2, 3.4)), ch(t, (46, 52), (53.2, 48), (54.4, 40)); y = ch(t, (46.2, -80), (49.7, -46.5), (53.2, -46), (54.4, -47.5)) + .4 * math.sin(t * .9)
    olha = math.degrees(math.atan2(-(cam[0] - x), cam[2] - z)); u = suave(t, 53.5, 54.2)
    cab = [ch(t, (46, 14), (49.6, 4), (50, -8), (51.4, 5), (54, 4)) + m * 8 - l * 4, ruido(t, 3) * 3 + math.sin(t * 4.6) * l * 4 + ch(t, (46, 0), (51.3, 0), (51.9, 0)), ch(t, (49.6, 0), (50, 10), (51.2, -6), (53.6, 0), (54.4, 12), (55.4, -9), (56.8, 9), (58.2, -8), (59.4, 10), (60.4, 6)) + math.sin(t * 6) * l * 3]
    pe = dict(coroa=E(1 + .06 * math.sin(t * 5), rz=t * 22, sx=1 + .06 * math.sin(t * 5)), boca=E(max(.3, e * 2.6), sx=.8 + .35 * min(1, e)), dentes=E(.01 if e < .22 else 1), sobD=E(1, dy=.7 * (1 - u) - .5 * l), sobE=E(1, dy=.7 * (1 - u) - .5 * l - .5 * u),
              lenteD=E(1, dy=.35 * u), lenteE=E(1, dy=.35 * u))
    return dict(p=[x, y - 1.75 * 26, z], giro=olha, cabeca=cab, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=pe)

# ---------------------------------------------------------------- Seu Zé
ZX, ZZ = 4.1, 2.9
def ze(t, k):
    e, m, l = env['ze'][k], lento['ze'][k], ml['ze'][k]
    alto = t > 34; giro = math.degrees(math.atan2(-(.5 - ZX), 6.5 - ZZ)); 
    d = [ch(t, (0, -20), (25.8, -20), (26.1, -92), (27.2, -80), (27.5, -98), (28.4, -84), (30, -20), (51.2, -20), (51.6, -165), (53.6, -165), (54, -30)) - m * 12 + (14 * math.sin(t * 16) if 51.5 < t < 53.6 else 0), 0, 6]
    es = [ch(t, (0, -10), (25.8, -10), (26.3, -40), (28.6, -30), (30, -10), (51.2, -10), (51.6, -165), (53.6, -165), (54, -10)) - m * 8 + (14 * math.sin(t * 16 + 2) if 51.5 < t < 53.6 else 0), 0, -8 - (24 if 26 < t < 29 else 0) * suave(t, 26, 26.4)]
    pe = dict(boca=E(max(.3, e * 1.9)), dentes=E(.02 if e < .25 else 1), palpD=E(1 if (t % 2.9) < .1 else 0), palpE=E(1 if (t % 2.9) < .1 else 0), bigD=E(1, rz=-14 * m), bigE=E(1, rz=14 * m), sobD=E(1, dy=-.3 - .4 * l), sobE=E(1, dy=-.3 - .4 * l))
    pulo = abs(math.sin(t * 9)) * .16 * ((26 < t < 28.6) + (51.5 < t < 53.6))
    return dict(p=[ZX, -60 + pulo, ZZ], giro=giro, cabeca=[(-38 if alto else ch(t, (0, -20), (25.6, -20), (26, 0), (30, 0), (32, -30))) + m * 8, ruido(t, 4) * 4, ch(t, (0, 0), (26, 0), (26.4, 10), (27.4, -9), (28.6, 8)) + math.sin(t * 7) * l * 5], direito=d, esquerdo=es, pernas=[0, 0], brilho=0, pecas=pe)

# ---------------------------------------------------------------- câmera
def mira(cam, alvo): dx, dy, dz = alvo[0] - cam[0], alvo[1] - cam[1] - 1.62, alvo[2] - cam[2]; return math.degrees(math.atan2(-dx, dz)), -math.degrees(math.atan2(dy, math.hypot(dx, dz)))
def camera(t):
    p = [.5 + ch(t, (51.2, 0), (51.9, 2.55), (53.0, 2.55), (53.7, 0)) + ruido(t, 11) * .03, -60 + altura(t), 6.5]
    L = onde_lua(t); ly, lp = mira(p, L); zy, zp = mira(p, (ZX, -58.6, ZZ)); S = (-8.5 + ch(t, (53, 0), (54.2, 3.4)), ch(t, (46.2, -66), (49.7, -46.5), (60, -47)), 46); sy, sp = mira(p, S)
    if sy > 180: sy -= 360
    zy = zy if zy < 0 else zy - 360
    a = suave(t, .7, 2.2); ya, pi = ly * a, 4 + (lp + 5 - 4) * a                                   # do lago para a Lua
    g = suave(t, 8.9, 10.2); pi = pi + ch(t, (13, 0), (13.8, 2)) * g
    b = ch(t, (17.4, 0), (17.7, 0), (22.2, 0), (22.8, 1), (24.4, 1), (25.0, 0)); pi += 31 * b; ya += -9 * b            # olha o rojão na própria mão
    z = ch(t, (26.0, 0), (26.75, 1), (30.0, 1), (30.6, 0)); ya += (zy - ya) * z; pi += (zp - pi) * z
    m = ch(t, (30.6, 0), (31.3, 1), (32.4, .8), (33.6, 0)); pi += 38 * m                              # a mão chegando por baixo
    s = ch(t, (47.0, 0), (48.6, .72), (49.6, .72), (50.0, .8), (51.2, .8), (51.9, 0), (53.3, 0), (54.1, 1), (60, 1)); ya += (sy - ya) * s; pi += (sp + 1 - pi) * s
    z2 = ch(t, (51.3, 0), (51.95, 1), (53.1, 1), (53.8, 0)); ya += (zy - ya) * z2; pi += (zp - 4 - pi) * z2
    tr = (1.5 * math.exp(-(t - BATE) * 5) if t > BATE else 0) + .35 * ch(t, (9, 0), (10.5, 1), (13.0, 1), (13.6, 0)) + .5 * ch(t, (31.2, 0), (31.5, 1), (33.6, .6), (34, 0)) + .7 * (13.5 < t < 14.3) + .8 * (49.9 < t < 51)
    return [p[0], p[1], p[2], ya + ruido(t, 12) * .8 + tr * math.sin(t * 41), pi + ruido(t, 13) * .6 + tr * math.sin(t * 53 + 1)]

# ---------------------------------------------------------------- cenário: lago, píer, casa do Seu Zé, serra do outro lado
P = ['time set 114000', 'weather clear', 'kill @e[type=!player]']
F = lambda a, b, c, d, e, f, bl: P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}')
B = lambda a, b, c, bl: P.append(f'setblock {a} {b} {c} {bl}')
for x in range(-60, 61, 30): F(x, -63, 5, min(x + 29, 60), -61, 74, 'water')
F(-60, -64, 5, 60, -64, 74, 'sand')
for x in range(-60, 61):                      # margens tortas
    j = round(1.5 * math.sin(x * .35) + 1.2 * math.sin(x * .13 + 1))
    if j > 0 and not -2 <= x <= 3: F(x, -63, 5, x, -62, 4 + j, 'dirt'); F(x, -61, 5, x, -61, 4 + j, 'grass_block' if rnd.random() < .6 else 'sand')
    k = round(2 * math.sin(x * .21 + 2) + 2 * math.sin(x * .09)); F(x, -63, 72 + k, x, -61, 76, 'grass_block')
def morro(cx, cz, r, h, bl='grass_block'):
    for y in range(h):
        q = r * math.sqrt(1 - y / h)
        for z in range(int(-q), int(q) + 1):
            w = int(math.sqrt(max(0, q * q - z * z))); F(cx - w, -61 + y, cz + z, cx + w, -61 + y, cz + z, bl if y == h - 1 or rnd.random() < .9 else 'moss_block')
for a in ((-34, 88, 16, 11), (-8, 92, 14, 7), (18, 90, 18, 13), (44, 86, 15, 9)): morro(*a)
for q in range(34):
    x, z = rnd.randint(-55, 55), rnd.randint(77, 86); P.append(f'execute positioned {x} -40 {z} positioned over motion_blocking run place feature minecraft:{rnd.choice(["spruce", "oak", "pine", "spruce"])} ~ ~ ~')
for x, z in ((-7, 0), (-10, 3), (-14, -2), (15, 2), (19, -1), (-6, -7), (24, 3), (-20, 2), (-26, 0), (30, 1)): P.append(f'place feature minecraft:{rnd.choice(["oak", "birch", "cherry", "oak"])} {x} -60 {z}')
F(-1, -61, 3, 2, -61, 10, 'spruce_planks'); 
for x in (-1, 2):
    for z in (6, 10): F(x, -64, z, x, -60, z, 'spruce_log'); B(x, -59, z, 'lantern')
for x in (-1, 2): F(x, -60, 7, x, -60, 9, 'spruce_fence')
F(0, -61, -6, 1, -61, 2, 'dirt_path')
F(5, -60, -5, 12, -56, 1, 'spruce_planks hollow'); F(5, -61, -5, 12, -61, 1, 'spruce_planks'); 
for i in range(5): F(4, -56 + i, -6 + i, 13, -56 + i, 2 - i, 'dark_oak_planks' if i % 2 else 'spruce_planks') if i < 4 else F(4, -52, -2, 13, -52, -2, 'dark_oak_slab')
F(7, -59, 1, 8, -58, 1, 'glass_pane'); F(10, -59, 1, 11, -58, 1, 'glass_pane'); F(5, -59, -3, 5, -58, -2, 'glass_pane'); B(8, -57, -2, 'lantern[hanging=true]'); B(10, -57, -2, 'glowstone'); B(7, -59, 0, 'light[level=14]'); B(11, -59, 0, 'light[level=14]')
B(6, -60, 2, 'oak_fence'); B(6, -59, 2, 'lantern'); F(7, -60, 3, 12, -60, 3, 'oak_fence'); 
for q in range(46):
    x, z = rnd.randint(-24, 28), rnd.randint(-10, 3)
    if not (4 <= x <= 13 and z <= 2) and not -1 <= x <= 2 and not (3 <= x <= 5): P.append(f'execute if block {x} -60 {z} air run setblock {x} -60 {z} ' + rnd.choice(['short_grass', 'short_grass', 'fern', 'poppy', 'dandelion', 'oxeye_daisy', 'azure_bluet']))
for x, z in ((-9, 9), (-5, 13), (8, 12), (12, 9), (-13, 8), (6, 8)): B(x, -60, z, 'lily_pad')
B(1, -60, 4, 'barrel[facing=up]'); B(-1, -60, 4, 'potted_poppy')
P += ['gamemode survival @a', 'clear @a', 'give @a firework_rocket 2', 'kill @e[type=item]']

# ---------------------------------------------------------------- quadros
quadros, feitos = [], set()
def uma(n, q, t):
    if t >= q and n not in feitos: feitos.add(n); return True
    return False
r4 = lambda v: [round(float(a), 4) for a in v]
def limpa(d): return {k: ({n: r4(x) for n, x in v.items()} if k == 'pecas' else r4(v) if isinstance(v, (list, tuple)) else round(float(v), 4)) for k, v in d.items()}
for k in range(N):
    t = k / QPS; cam = camera(t); ev = []; at = dict(lua=lua(t, k, cam), mao=mao(t), sol=sol(t, k, cam), ze=ze(t, k))
    for i, (q, a, b, s) in enumerate(baloes):
        if uma(f'f{i}', a, t): ev.append(f'fala {q} {s}')
        if uma(f'c{i}', b, t) and not any(o[0] == q and abs(o[1] - b) < .11 for o in baloes): ev.append(f'cala {q}')
    if uma('mao', LANCA - .12, t): ev.append('balancar')
    L = onde_lua(t); testa = (L[0] - 2.9, L[1] + 3.6, L[2] - 5.6)
    if LANCA <= t < BATE:
        for h in range(5):
            u = ((t + h / 150 - LANCA) / (BATE - LANCA)) ** 1.25; a = (.3, -57.4, 10.); q = [a[i] + (testa[i] - a[i]) * u for i in range(3)]; q[1] += 7 * math.sin(math.pi * u)
            for w in range(1 + (h % 2 if u > .15 else 0)): ev.append(f'particula firework {q[0]:.2f} {q[1]:.2f} {q[2]:.2f} {rnd.gauss(0, .03):.3f} {rnd.gauss(-.05, .03):.3f} {rnd.gauss(-.05, .03):.3f}')
    if uma('bum', BATE, t):
        ev += [f'fogos {testa[0]:.2f} {testa[1]:.2f} {testa[2] - 1:.2f} LARGE_BALL FF4A3A,FFD34A', f'fogos {testa[0]:.2f} {testa[1]:.2f} {testa[2] - 1:.2f} BURST 5AD1FF,FFFFFF']
    if BATE < t < 48 and k % (3 if t < 13 else 5) == 0:       # fumaça do rojão espetado
        ev.append(f'particula {"campfire_cosy_smoke" if k % 2 else "large_smoke"} {testa[0] + rnd.uniform(-.4, .4):.2f} {testa[1] + .6:.2f} {testa[2] - 1.6:.2f} 0 .05 0')
    if 10.4 < t < 13.6 or 13.5 < t < 14.4:                      # vento na água
        for w in range(5): g = rnd.uniform(0, 6.28); q = rnd.uniform(2, 9); ev.append(f'particula splash {L[0] + math.cos(g) * q:.2f} -60 {max(11, L[2] + math.sin(g) * q):.2f} {math.cos(g) * .4:.2f} .3 {math.sin(g) * .4:.2f}')
    if 31.2 < t < 33:
        for w in range(4): ev.append(f'particula falling_water {rnd.uniform(-2.4, 3.4):.2f} {-61.2 + altura(t):.2f} {rnd.uniform(4.5, 9):.2f} 0 0 0')
    q = dict(cam=r4(cam), atores={n: limpa(a) for n, a in at.items()}, eventos=ev, hora=int(ch(t, (0, 114000), (45.5, 114000), (53, 119150), (60, 119350))))
    quadros.append(q)
vis = dict(lua=bonecos.lua(SAIDA), mao=bonecos.mao(SAIDA), sol=bonecos.sol(SAIDA), ze=bonecos.ze(SAIDA)); nomes_ = dict(lua='Dona Lua', sol='Seu Sol', ze='Seu Zé')
Image.open(RAIZ / 'cenas/pizzaria/skin.png').convert('RGBA').save(SAIDA / 'skin.png')
json.dump(dict(preparo=P, skin='skin.png', atores={n: dict(tipo='minecraft:zombie', visual=v, **({'nome': nomes_[n]} if n in nomes_ else {})) for n, v in vis.items()}, quadros=quadros), open(SAIDA / 'cena.json', 'w'))

# ---------------------------------------------------------------- som
n = np.arange(len(seco)) / SR; g = np.random.default_rng(4); curva = lambda *ks: np.interp(n, [a for a, _ in ks], [b for _, b in ks])
seco += passa(g.normal(0, 1, len(n)), 'band', [150, 600]) * .010 * curva((0, 1), (8.8, 1), (11, 5), (13.2, 3), (14, 1), (31.3, 1), (32.4, 4), (34, 1.6), (60, 1.6))
agua = passa(g.normal(0, 1, len(n)), 'band', [700, 2600]) * (.5 + .5 * np.sin(2 * np.pi * .23 * n)) ** 2; seco += agua * .009 * curva((0, 1), (32, 1), (34, .4), (60, .4))
grilo = passa(g.normal(0, 1, len(n)), 'band', [4300, 4800]) * (np.sin(2 * np.pi * 19 * n) > 0) * (np.sin(2 * np.pi * .8 * n) > -.1); seco += grilo * .010 * curva((0, 1), (BATE, 1), (BATE + .1, 0), (17.6, 0), (18, 1), (31, 1), (33, .2), (46, .2), (48, 0), (60, 0))
ronco = passa(g.normal(0, 1, len(n)), 'low', 90) * .55 * curva((0, 0), (8.9, 0), (11.8, 1), (13.1, 1), (13.6, 0), (31.2, 0), (31.6, .5), (33.5, .5), (34, 0), (46, 0), (48.8, .7), (49.8, .5), (51, .1), (60, .1)); seco += ronco
for a in (1.2, 2.9): por(nivelar(passa(g.normal(0, 1, int(1.1 * SR)), 'band', [180, 700]) * np.sin(np.pi * np.linspace(0, 1, int(1.1 * SR))) ** 2 * .2, .03), a, .7, .8)    # Lua roncando longe
por(nivelar(jogo('fireworks/launch1'), .13), LANCA, 1, .4)
d = np.arange(int(1.9 * SR)) / SR; por((np.sin(2 * np.pi * np.cumsum(900 + 700 * d + 30 * np.sin(2 * np.pi * 18 * d)) / SR) * .05 * np.exp(-d * .9)).astype(np.float32), LANCA + .1, 1, .5)
por(nivelar(jogo('fireworks/largeblast1'), .22), BATE, 1, .9); por(nivelar(jogo('fireworks/twinkle1'), .08), BATE + .5, .8, .6)
def boing(t, v): d = np.arange(int(.5 * SR)) / SR; por((np.sin(2 * np.pi * np.cumsum(190 + 160 * np.exp(-d * 7) * np.cos(2 * np.pi * 9 * d)) / SR) * np.exp(-d * 6) * .3).astype(np.float32), t, v, .4)
boing(BATE + .02, 1)
def batida(t, v, f=42, dur=1.8): d = np.arange(int(dur * SR)) / SR; por((np.sin(2 * np.pi * (f + 40 * np.exp(-d * 12)) * d) * np.exp(-d * 2.3)).astype(np.float32), t, v, .6)
batida(13.2, .6); batida(13.5, .45); batida(31.3, .4); batida(49.85, .7, 38)
for a in (10.9, 12.1, 31.25): por(nivelar(jogo('liquid/heavy_splash'), .10), a, .8, .5)
def cresce(t, dur, f0, f1, v):    # nascer do sol: acorde que abre
    d = np.arange(int(dur * SR)) / SR; x = sum(np.sin(2 * np.pi * f * d + i) / (1 + i * .4) for i, f in enumerate((130.8, 196, 261.6, 329.6, 392, 523.3))); por((x * np.sin(np.pi * np.clip(d / dur, 0, 1)) ** .8 * .028 * np.clip(d / 2.5, 0, 1)).astype(np.float32), t, v, .8)
cresce(46.2, 6.5, 0, 0, 1.2)
fogo = jogo('fire/fire')
for a in np.arange(48.5, 59.5, len(fogo) / SR): por(pontas(nivelar(fogo.copy(), .05), .1), a, .55)
imp = g.normal(0, 1, int(1.6 * SR)) * np.exp(-np.arange(int(1.6 * SR)) / (.36 * SR)); imp /= np.sqrt((imp ** 2).sum())
mix = (seco + passa(fftconvolve(sala, imp)[:len(seco)], 'low', 3800) * .42)[:int(N / QPS * SR)]; mix = np.tanh(pontas(mix, .03) * 1.5) * .85
with wave.open(str(SAIDA / 'som.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print(N, 'quadros', len(P), 'comandos', [(q, a, round(a + c - b, 2)) for q, a, _, b, c in falas])
