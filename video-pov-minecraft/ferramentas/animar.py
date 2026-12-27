#!/usr/bin/env python3
"""Monta a cena do teste: fala -> tempos -> pose de cada quadro (cena.json) e faixa de som (som.wav).

Uso: python3 ferramentas/animar.py <pasta de saída>
"""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
VOZES = RAIZ / 'cenas/teste-aluguel/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
QPS, SR = 30, 48000
DUR = 12.9

# ---------------------------------------------------------------- som
def ler(arq, de=0, ate=None, filtro=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(de)] + (['-to', str(ate)] if ate else []) + ['-i', str(arq)]
    if filtro: c += ['-af', filtro]
    return np.frombuffer(subprocess.run(c + ['-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], check=True, capture_output=True).stdout, np.float32).copy()

indice = next(Path.home().glob('.gradle/caches/fabric-loom/assets/indexes/1.21.1*.json'))
nomes = json.loads(indice.read_text())['objects']
def jogo(nome, filtro=None):
    h = nomes[f'minecraft/sounds/{nome}.ogg']['hash']
    return ler(indice.parent.parent / 'objects' / h[:2] / h, filtro=filtro)

def pontas(x, s=0.012):
    n = int(s * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x

ABAFADO = 'lowpass=f=1500,volume=1.5'          # atrás da porta fechada
RITMO = 'atempo=1.06'
z, j = VOZES / 'zumbi.mp3', VOZES / 'jogador.mp3'
falas = [  # quem, começo, som
    ('zumbi', 0.80, pontas(ler(z, 0.0, 0.88, RITMO))),
    ('zumbi', 1.70, pontas(ler(z, 1.05, 2.34, RITMO))),
    ('zumbi', 3.15, pontas(ler(z, 3.96, 6.02, RITMO))),
    ('zumbi', 5.20, pontas(ler(z, 6.34, 8.22, RITMO))),
    ('jogador', 7.35, pontas(ler(j, 0.80, 2.76))),
    ('zumbi', 9.20, pontas(ler(z, 9.60, 13.36, RITMO))),
]
PORTA = 2.98
mix = np.zeros(int(DUR * SR) + SR)
def por(x, t, v=1.0):
    i = int(t * SR); n = min(len(x), len(mix) - i); mix[i:i + n] += x[:n] * v

def nivelar(x, alvo=0.12):
    return x * alvo / np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2))

fala_z = np.zeros_like(mix)
from scipy.signal import butter, sosfilt
for quem, t, x in falas:
    x = nivelar(x)
    if quem == 'zumbi':
        i = int(t * SR); fala_z[i:i + len(x)] += x
        if t < PORTA:  # voz do lado de fora
            x = sosfilt(butter(3, 1900, fs=SR, output='sos'), x) * 1.35
    por(x, t)

# ---------------------------------------------------------------- tempo das coisas
BATIDAS = [0.13, 0.36, 0.59]
GOTAS = [7.05, 9.86, 12.6]
ANDA = (3.05, 4.55)
Z0, Z1 = 7.12, 3.75      # de onde até onde o zumbi anda

def suave(t, a, b):
    u = min(1, max(0, (t - a) / (b - a))); return u * u * u * (u * (6 * u - 15) + 10)
def chaves(t, ks):
    """ks: [(tempo, valor)], parado antes e depois, passagem suave entre cada par."""
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * suave(t, a, b)
    return v
def ruido(t, s):
    return (math.sin(t * 1.7 + s) + math.sin(t * 2.9 + s * 2.3) * .6 + math.sin(t * 0.8 + s * 5.1)) / 2.6

env = np.array([np.sqrt(np.mean(fala_z[max(0, int((k / QPS - .03) * SR)):int((k / QPS + .03) * SR) + 1] ** 2)) for k in range(int(DUR * QPS) + 1)])
env = np.clip(env / 0.16, 0, 1.3)
lento = np.convolve(env, np.hanning(9) / np.hanning(9).sum(), 'same')   # a cabeça responde à fala sem tremer
muito_lento = np.convolve(env, np.hanning(25) / np.hanning(25).sum(), 'same')

# ---------------------------------------------------------------- cenário
rnd = random.Random(7)
P = ['time set 9200', 'weather clear', 'kill @e[type=!player]',
     'fill -4 -61 -2 4 -61 7 coarse_dirt', 'fill -3 -60 -1 3 -57 6 dirt hollow', 'fill -3 -61 -1 3 -61 6 coarse_dirt',
     'fill -2 -60 0 2 -58 5 air']
for x in range(-3, 4):
    for y in range(-60, -57):
        for w in range(-1, 7):
            if (x in (-3, 3) or w in (-1, 6)) and rnd.random() < .42:
                P.append(f'setblock {x} {y} {w} ' + rnd.choice(['coarse_dirt', 'coarse_dirt', 'rooted_dirt', 'packed_mud']))
for x in range(-3, 4):
    for w in range(-1, 7):
        P.append(f'setblock {x} -57 {w} ' + rnd.choice(['oak_planks'] * 6 + ['stripped_oak_wood', 'spruce_planks']))
        if -2 <= x <= 2 and 0 <= w <= 5: P.append(f'setblock {x} -61 {w} ' + rnd.choice(['coarse_dirt', 'coarse_dirt', 'dirt', 'spruce_planks', 'gravel']))
P += ['setblock 0 -58 6 oak_planks', 'setblock 1 -60 6 cobblestone', 'setblock -1 -60 6 mossy_cobblestone', 'setblock -1 -59 6 packed_mud',
      'setblock -1 -58 0 light[level=13]', 'setblock 1 -58 3 light[level=13]', 'setblock -1 -58 4 light[level=12]',
      'setblock 0 -57 3 dark_oak_planks',
      'setblock 0 -60 6 oak_door[facing=south,half=lower,hinge=left]', 'setblock 0 -59 6 oak_door[facing=south,half=upper,hinge=left]',
      'setblock 1 -59 5 wall_torch[facing=north]', 'setblock -2 -59 1 wall_torch[facing=east]',
      # lado esquerdo de quem filma: cama de feno, teia, buraco remendado
      'setblock 2 -60 4 hay_block[axis=z]', 'setblock 2 -60 3 hay_block[axis=z]', 'setblock 2 -59 4 white_carpet',
      'setblock 2 -58 5 cobweb', 'setblock 2 -58 2 cobweb', 'setblock 3 -58 4 oak_trapdoor[facing=west,open=true,half=bottom]',
      # lado direito: baú, bancada, vaso com planta morta, toca-discos
      'setblock -2 -60 5 crafting_table', 'setblock -2 -59 5 potted_dead_bush', 'setblock -2 -60 4 chest[facing=east]',
      'setblock -2 -60 3 jukebox', 'setblock -2 -58 5 cobweb',
      # quintal
      'fill 0 -61 7 0 -61 16 dirt_path', 'setblock 1 -60 8 poppy', 'setblock -1 -60 9 poppy', 'setblock 2 -60 9 dandelion',
      'setblock -2 -60 11 poppy', 'setblock 2 -60 11 poppy', 'setblock 1 -60 10 short_grass', 'setblock -1 -60 7 short_grass',
      'setblock -2 -60 8 short_grass', 'fill -5 -60 13 -1 -60 13 oak_fence', 'fill 1 -60 13 5 -60 13 oak_fence',
      'place feature minecraft:oak 4 -60 17', 'place feature minecraft:oak -4 -60 19', 'place feature minecraft:oak 0 -60 24',
      'place feature minecraft:birch 8 -60 21', 'place feature minecraft:oak -9 -60 24',
      'gamemode survival @a', 'clear @a', 'give @a stick', 'kill @e[type=item]']

# ---------------------------------------------------------------- quadros
quadros, eventos_feitos, fase, za = [], set(), 0.0, Z0
passos = []
def uma_vez(nome, quando, t):
    if t >= quando and nome not in eventos_feitos: eventos_feitos.add(nome); return True
    return False

for k in range(int(DUR * QPS)):
    t = k / QPS; e, m, ml = env[k], lento[k], muito_lento[k]
    zz = Z0 + (Z1 - Z0) * suave(t, *ANDA) ** .9
    antes = fase; fase += (za - zz) * 2 * math.pi / 1.45; za = zz
    if int(antes / math.pi + .5) != int(fase / math.pi + .5): passos.append(t)
    vel = (Z0 - Z1) * (suave(t + .02, *ANDA) - suave(t - .02, *ANDA)) / .04
    amp = min(1, vel / 2.2)

    # cabeça: + giro = para a esquerda de quem filma; + inclinação = para baixo
    giro = chaves(t, [(0, 0), (.75, 0), (1.05, 9), (1.65, 9), (1.95, -8), (2.7, -8), (3.0, 0),
                      (4.9, 0), (5.25, 34), (5.75, 38), (6.15, -30), (6.7, -34), (7.05, -6),
                      (8.9, 0), (9.2, 4), (10.2, 4), (10.45, -7), (12.9, -3)])
    baixo = chaves(t, [(0, 4), (3.0, 2), (4.9, 3), (5.3, -8), (6.2, 8), (6.8, 6), (7.1, 9), (7.3, 9), (7.6, -42),
                       (8.35, -42), (8.75, 5), (10.35, 2), (10.65, -14), (11.0, -14), (11.4, 6), (12.6, 7), (12.75, 12), (12.9, 6)])
    tomba = chaves(t, [(0, 0), (.75, 0), (1.0, 12), (1.6, 12), (1.95, -13), (2.7, -11), (3.1, 0), (3.6, 7), (4.6, -7),
                       (5.2, 0), (5.6, 9), (6.3, -9), (6.9, 0), (8.4, 0), (8.8, 14), (9.15, 11), (9.6, -8), (10.3, -8), (10.6, 8), (11.5, 7), (11.8, -12), (12.9, -9)])
    cabeca = [baixo + m * 9 - ml * 5 + ruido(t, 1) * 1.2, giro + ruido(t, 2) * 2.0 + math.sin(t * 9.5) * ml * 3.2, tomba + math.sin(t * 6.3 + 1) * ml * 4]

    # braço direito segura o papel da conta
    bate = sum(math.exp(-((t - b - .02) / .055) ** 2) for b in BATIDAS)
    dx = chaves(t, [(0, -95), (.7, -95), (1.0, -10), (3.0, -8), (3.35, -58), (3.6, -44), (3.85, -60), (4.8, -48), (5.15, -30), (5.4, -52), (6.7, -48), (7.0, -6),
                    (9.0, -6), (9.3, -44), (10.3, -34), (10.55, -54), (11.3, -50), (11.6, -30), (11.85, -58), (12.05, -46), (12.25, -58), (12.5, -50), (12.9, -44)])
    dz = chaves(t, [(0, 0), (3.0, 0), (3.35, 20), (4.8, 20), (5.15, 14), (5.45, 48), (6.7, 44), (7.0, 4), (9.0, 4), (9.3, 28), (10.3, 24), (10.55, 42), (11.3, 38), (11.85, 26), (12.9, 20)])
    ex = chaves(t, [(0, -4), (5.15, -6), (5.45, -60), (6.7, -56), (7.0, -4), (7.55, -4), (10.35, -6), (10.6, -66), (11.3, -60), (11.6, -8), (12.9, -6)])
    ez = chaves(t, [(0, -3), (5.15, -4), (5.45, -50), (6.7, -46), (7.0, -4), (10.35, -4), (10.6, -42), (11.3, -38), (11.6, -4), (12.9, -4)])
    falando = min(1, ml * 1.4)
    direito = [dx - bate * 22 - m * 16 * falando + math.sin(fase) * 14 * amp, ruido(t, 7) * 4, dz + ruido(t, 3) * 2 + 3]
    esquerdo = [ex - m * 12 * falando * (1 if ex < -30 else .4) - math.sin(fase) * 30 * amp, ruido(t, 8) * 4, ez - ruido(t, 4) * 2 - 3]
    pernas = [-math.sin(fase) * 34 * amp, math.sin(fase) * 34 * amp]
    y = -60 + abs(math.sin(fase)) * .035 * amp + m * .018
    corpo = 180 + chaves(t, [(0, 0), (4.9, 0), (5.4, 10), (6.0, 10), (6.4, -9), (6.9, -6), (7.4, 0), (12.9, 0)]) + math.sin(fase) * 3 * amp + ruido(t, 5) * 1.5
    x = .5 + chaves(t, [(0, 0), (3.2, 0), (4.5, -.06)]) + ruido(t, 6) * .015 + math.sin(fase * .5) * .02 * amp

    # quem filma: respira, segue quem fala, olha o que o zumbi aponta
    cg = chaves(t, [(0, 3), (.5, 0), (2.4, 0), (2.7, 1.5), (4.6, 1.5), (5.2, 1), (5.75, -13), (6.05, -13), (6.55, 9), (6.85, 8), (7.2, 2), (12.9, 1)])
    cp = chaves(t, [(0, 5), (.6, 1.5), (3.0, 1.5), (4.5, 2), (5.3, 2), (5.8, 7), (6.1, 7), (6.55, 9), (7.1, 0), (7.4, -1), (7.7, -15), (8.2, -15), (8.7, 1), (12.4, 1), (12.9, 2)])
    recuo = chaves(t, [(0, 2.45), (.8, 2.3), (2.8, 2.3), (4.3, .95), (9.0, .95), (12.9, 1.25)])
    cam = [.5 + ruido(t * .9, 11) * .02, -60, recuo, cg + ruido(t, 12) * .7, cp + ruido(t, 13) * .5 + bate * .25]

    ev = []
    if uma_vez('mao', PORTA - .12, t): ev.append('balancar')
    if uma_vez('porta', PORTA, t):
        ev += [f'bloco 0 -60 6 oak_door[facing=south,half=lower,hinge=left,open=true]', f'bloco 0 -59 6 oak_door[facing=south,half=upper,hinge=left,open=true]']
    for i, g in enumerate(GOTAS):
        gx, gz = .46, Z1 - .02
        if uma_vez(f'pinga{i}', g - 2.42, t): ev.append(f'particula dripping_water {gx} -57.02 {gz} 0 0 0')
        if uma_vez(f'cai{i}', g, t):
            for a in range(9): ev.append(f'particula splash {gx + rnd.uniform(-.14, .14):.3f} {-58.0:.3f} {gz + rnd.uniform(-.2, .05):.3f} {rnd.uniform(-.1, .1):.3f} 0.08 {rnd.uniform(-.12, .02):.3f}')
    r = lambda v: [round(float(a), 4) for a in v]
    quadros.append(dict(cam=r(cam), atores=dict(zumbi=dict(p=r([x, y, zz]), giro=round(corpo, 3), cabeca=r(cabeca), direito=r(direito), esquerdo=r(esquerdo), pernas=r(pernas))), eventos=ev))

json.dump(dict(preparo=P, atores=dict(zumbi=dict(tipo='minecraft:zombie', itens=dict(
    mainhand='minecraft:paper', chest='minecraft:leather_chestplate[dyed_color={rgb:2763320}]'))), quadros=quadros), open(SAIDA / 'cena.json', 'w'))

# ---------------------------------------------------------------- sons do jogo
for i, b in enumerate(BATIDAS): por(nivelar(jogo(f'mob/zombie/wood{i + 1}'), .2), b, .8)
por(jogo('block/wooden_door/open1'), PORTA - .02, .75)
for i, p in enumerate(passos): por(jogo(f'step/{"grass" if p < 3.5 else "gravel"}{i % 4 + 1}'), p, .30)
for i, g in enumerate(GOTAS):
    por(jogo(f'block/pointed_dripstone/drip_water{i * 3 + 2}'), g, 1.1)
por(jogo('mob/zombie/say1'), 8.05, .16)       # resmungo enquanto olha a goteira
passaros = np.random.default_rng(3).normal(0, 1, len(mix))
vento = sosfilt(butter(2, [120, 520], 'band', fs=SR, output='sos'), passaros)
aberto = np.interp(np.arange(len(mix)) / SR, [0, PORTA, PORTA + .15, DUR], [.35, .35, 1, 1])
mix += vento * .006 * aberto
# um pouco de sala em tudo
sala = np.random.default_rng(1).normal(0, 1, int(.22 * SR)) * np.exp(-np.arange(int(.22 * SR)) / (.05 * SR)); sala /= np.sqrt((sala ** 2).sum())
from scipy.signal import fftconvolve
mix += sosfilt(butter(1, 3500, fs=SR, output='sos'), fftconvolve(mix, sala)[:len(mix)]) * .13
mix = mix[:int(len(quadros) / QPS * SR)]; pontas(mix, .03)
mix = np.tanh(mix * 1.5) * .85
import wave
with wave.open(str(SAIDA / 'som.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())
print(len(quadros), 'quadros,', [round(a, 2) for a in passos], [(q, t, round(t + len(x) / SR, 2)) for q, t, x in falas])
