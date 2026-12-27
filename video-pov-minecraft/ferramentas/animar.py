#!/usr/bin/env python3
"""Monta a cena do aluguel: fala -> tempos -> pose de cada quadro (cena.json) e faixa de som (som.wav).

Uso: python3 ferramentas/animar.py <pasta de saída>
"""
import json, math, random, subprocess, sys
from pathlib import Path
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
VOZES = RAIZ / 'cenas/aluguel/vozes'
SAIDA = Path(sys.argv[1]); SAIDA.mkdir(parents=True, exist_ok=True)
QPS, SR = 30, 48000
DUR = 62.9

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
HA, FIM_FEIXE = 42.75, 44.75     # grito e fim do feixe
def voz(arq, de, ate, ritmo=RITMO):
    return pontas(ler(VOZES / f'{arq}.mp3', de, ate, ritmo))
falas = [  # quem, começo, som
    ('zumbi', 0.80, voz('z1', 0.0, 0.88)),       # Ô de casa!
    ('zumbi', 1.70, voz('z1', 1.05, 2.34)),      # Eu sei que cê tá aí!
    ('zumbi', 3.15, voz('z1', 3.96, 6.02)),      # Três meses sem pagar o aluguel!
    ('zumbi', 5.20, voz('z1', 6.34, 8.22)),      # E olha o estado dessa casa!
    ('jogador', 7.35, voz('j1', 0.80, 2.76, None)),   # É que tem uma goteira, né?
    ('zumbi', 9.20, voz('z1', 9.60, 13.36)),     # Goteira, não. Isso aí é piscina! É mais caro!
    ('zumbi', 13.35, voz('z2', 0.04, 4.20)),     # E isso aqui? Isso é cama? Almoço de vaca!
    ('zumbi', 17.65, voz('z2', 5.66, 8.46)),     # Deixa eu ver se tem alguma coisa de valor...
    ('zumbi', 21.00, voz('z2', 9.49, 10.72)),    # Carne podre?
    ('zumbi', 22.30, voz('z2', 11.03, 13.82)),   # Olha só... até que cê vive bem, hein!
    ('jogador', 26.05, voz('j2', 0.0, 2.42, None)),   # Pode levar. Tá aí faz três meses.
    ('zumbi', 28.45, voz('z2', 14.66, 17.2)),    # Igual o meu aluguel! Cadê o meu dinheiro?
    ('jogador', 31.15, voz('j2', 3.26, 5.00, None)),  # Dinheiro eu não tenho...
    ('jogador', 33.00, voz('j2', 5.28, 6.70, None)),  # Mas eu tenho isso aqui.
    ('jogador', 34.90, voz('k1', 0.05, 2.24, None)),  # Kaaa... meee...
    ('zumbi', 37.10, voz('z3', 0.0, 1.78)),      # Ué... que luz é essa?
    ('jogador', 38.80, voz('k1', 3.22, 4.95, None)),  # haaa... meee...
    ('zumbi', 40.55, voz('z3', 2.10, 3.92)),     # Cê também não pagou a conta de luz?
    ('jogador', HA, voz('k1', 5.32, 6.95, None)),     # HAAA!
    ('zumbi', 47.00, voz('z3', 6.00, 7.32)),     # Minha... casa...
    ('zumbi', 49.05, voz('z3', 8.82, 11.40)),    # Agora tem varanda! É mais caro!
    ('jogador', 51.75, voz('k1', 0.05, 2.24, None)),  # Kaaa... meee...
    ('zumbi', 52.70, voz('z3', 12.77, 15.22)),   # Tá pago! Tá pago! Tá tudo pago!
    ('zumbi', 56.85, voz('z3', 16.66, 22.36)),   # E você aí, hein? ... Segue e comenta!
]
PORTA = 2.98
mix = np.zeros(int(DUR * SR) + SR)
def por(x, t, v=1.0):
    i = int(t * SR); n = min(len(x), len(mix) - i); mix[i:i + n] += x[:n] * v

def nivelar(x, alvo=0.12):  # mesma força em todas as falas
    return x * alvo / np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2))

fala_z, fala_j = np.zeros_like(mix), np.zeros_like(mix)
from scipy.signal import butter, sosfilt
for quem, t, x in falas:
    x = nivelar(x, .21 if t == HA else .12)
    if quem == 'zumbi':
        i = int(t * SR); fala_z[i:i + len(x)] += x
        if t < PORTA:  # voz do lado de fora
            x = sosfilt(butter(3, 1900, fs=SR, output='sos'), x) * 1.35
    else: fala_j[int(t * SR):int(t * SR) + len(x)] += x
    por(x, t)

# ---------------------------------------------------------------- tempo das coisas
BATIDAS = [0.13, 0.36, 0.59]
GOTAS = [7.05, 9.86, 12.6]
CAMINHO = [  # (tempo, x, z) do zumbi; anda entre um ponto e outro
    (0, .5, 7.12), (3.05, .5, 7.12), (4.55, .44, 3.75), (12.95, .44, 3.75), (13.95, .95, 4.0), (17.35, .95, 4.0), (18.95, -.4, 4.55),
    (28.35, -.4, 4.55), (29.25, .4, 3.35), (42.40, .4, 3.35), (42.80, 1.5, 3.9), (47.9, 1.5, 3.9), (49.0, .85, 4.3),
    (52.55, .85, 4.3), (53.1, .4, 5.6), (54.5, .2, 13.0), (55.7, 2.3, 8.3), (56.3, 1.15, 7.5), (57.4, 1.0, 7.45), (57.8, .6, 6.8), (58.5, .5, 5.0), (62.9, .5, 5.0)]
Z1 = 3.75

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
nivel_j = np.array([np.sqrt(np.mean(fala_j[int(k / QPS * SR):int((k + 1) / QPS * SR)] ** 2)) for k in range(int(DUR * QPS) + 1)]) / .16
lento = np.convolve(env, np.hanning(9) / np.hanning(9).sum(), 'same')   # a cabeça responde à fala sem tremer
muito_lento = np.convolve(env, np.hanning(25) / np.hanning(25).sum(), 'same')

# ---------------------------------------------------------------- cenário
rnd = random.Random(7)
P = ['time set 12500', 'weather clear', 'kill @e[type=!player]',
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

# ---------------------------------------------------------------- o que o feixe arranca
MIRA = (math.sin(math.radians(9)), math.cos(math.radians(9)))      # o feixe vai para -x
buraco = []
for w in range(5, 28):
    for x in range(-9, 6):
        for y in range(-61, -50):
            ao_lado = (x + .5 - (.5 - MIRA[0] / MIRA[1] * (w - .1)))
            raio = 1.75 if w <= 6 else 2.3 + (w - 6) * .05
            torto = rnd.uniform(-.35, .35)
            if math.hypot(ao_lado, (y + .5 + 58.6) * 1.05) < raio + torto and not (x >= 1 and w <= 6): buraco.append((HA + .1 + (w - 4) / 60, x, y, w))
buraco += [(HA + .12, 0, y, 6) for y in (-60, -59, -58)] + [(HA + .12, -1, y, 6) for y in (-60, -59, -58)]
fogo = [(-3, 9), (1, 12), (-4, 15), (0, 18), (-5, 20), (-1, 8)]
def estrago(t):
    ev = []
    for b in [b for b in buraco if b[0] <= t]:
        buraco.remove(b); _, x, y, w = b
        ev.append(f'bloco {x} {y} {w} ' + ('coarse_dirt' if y == -61 else 'air'))
        if y > -61 and rnd.random() < .3:
            ev.append(f'particula poof {x + .5} {y + .5} {w + .5} {rnd.uniform(-.1, .1):.3f} .05 {rnd.uniform(0, .2):.3f}')
    if uma_vez('boom', FIM_FEIXE - .1, t):
        ev.append('explosao -3.6 -58 26 8')
        ev += ['particula explosion_emitter -3.6 -58 26 1 0 0', 'particula explosion -.5 -58.6 6.4 1 0 0']
        ev += [f'bloco {x} -60 {w} fire' for x, w in fogo]
    if HA + .2 < t < 50 and rnd.random() < max(.12, .8 - (t - HA) * .12):   # fumaça nas bordas do buraco
        ev.append(f'particula {rnd.choice(["large_smoke", "campfire_cosy_smoke", "smoke"])} {rnd.uniform(-2.2, 1):.2f} {rnd.uniform(-60, -57.6):.2f} {rnd.uniform(5.7, 6.9):.2f} 0 .03 .01')
    if 45 < t < 52 and rnd.random() < .22:                                  # e na cabeça do zumbi
        ev.append(f'particula smoke {xa + rnd.uniform(-.2, .2):.2f} -57.95 {za + rnd.uniform(-.2, .2):.2f} 0 .03 0')
    return ev

# ---------------------------------------------------------------- quadros
quadros, eventos_feitos, fase = [], set(), 0.0
xa, za = CAMINHO[0][1:]
passos = []
def uma_vez(nome, quando, t):
    if t >= quando and nome not in eventos_feitos: eventos_feitos.add(nome); return True
    return False

for k in range(int(DUR * QPS)):
    t = k / QPS; e, m, ml = env[k], lento[k], muito_lento[k]
    xz, zz = chaves(t, [(a, x) for a, x, _ in CAMINHO]), chaves(t, [(a, z) for a, _, z in CAMINHO])
    d = math.hypot(xz - xa, zz - za); xa, za = xz, zz
    antes = fase; fase += d * 2 * math.pi / 1.45
    if int(antes / math.pi + .5) != int(fase / math.pi + .5): passos.append((t, zz))
    amp = min(1.25, d * QPS / 2.2)

    # cabeça: + giro = para a esquerda de quem filma; + inclinação = para baixo
    giro = chaves(t, [(0, 0), (.75, 0), (1.05, 9), (1.65, 9), (1.95, -8), (2.7, -8), (3.0, 0),
                      (4.9, 0), (5.25, 34), (5.75, 38), (6.15, -30), (6.7, -34), (7.05, -6),
                      (8.9, 0), (9.2, 4), (10.2, 4), (10.45, -7), (12.9, -3), (13.5, 24), (14.7, 26), (15.0, 2), (15.7, 0), (16.1, 24), (17.2, 22), (17.7, -8), (19.2, -24), (20.6, -26),
                      (21.0, -10), (21.9, -14), (22.3, -16), (22.9, -14), (23.3, 8), (24.9, 6), (25.4, 2), (26.2, 12), (28.3, 8), (28.6, 0), (34.8, 0), (37.0, -4), (38.5, 5), (40.4, 5), (40.7, -5), (42.3, 0),
                      (42.6, 10), (45.4, 10), (46.0, -48), (47.1, -46), (47.7, 12), (48.1, 10), (48.6, -10), (49.4, 0), (50.1, 0), (50.4, 0), (52.3, 0), (52.6, 0), (56.3, 6), (57.4, 10), (58.6, 2), (60.0, -6), (61.4, 5), (62.9, 0)])
    baixo = chaves(t, [(0, 4), (3.0, 2), (4.9, 3), (5.3, -8), (6.2, 8), (6.8, 6), (7.1, 9), (7.3, 9), (7.6, -42),
                       (8.35, -42), (8.75, 5), (10.35, 2), (10.65, -14), (11.0, -14), (11.4, 6), (12.6, 7), (12.75, 12), (13.1, 6), (13.5, 30), (14.7, 30), (15.0, 4), (15.7, 4), (16.2, 26), (17.2, 24), (17.9, 14), (19.2, 34), (20.6, 40), (20.9, 14),
                       (21.9, 12), (22.3, 22), (22.9, 20), (23.3, 2), (24.9, 2), (25.1, 20), (26.0, 20), (26.3, 3), (28.5, 2), (34.9, 3), (35.4, 14), (38.6, 15), (40.4, 14), (40.8, 0), (42.3, -4), (42.6, 34), (45.0, 34),
                       (45.8, 0), (47.9, 2), (49.0, 0), (52.4, 2), (52.7, -12), (54.0, -12), (56.4, 4), (62.9, 2)])
    tomba = chaves(t, [(0, 0), (.75, 0), (1.0, 12), (1.6, 12), (1.95, -13), (2.7, -11), (3.1, 0), (3.6, 7), (4.6, -7),
                       (5.2, 0), (5.6, 9), (6.3, -9), (6.9, 0), (8.4, 0), (8.8, 14), (9.15, 11), (9.6, -8), (10.3, -8), (10.6, 8), (11.5, 7), (11.8, -12), (12.9, -9), (13.6, 10), (14.7, 8), (15.1, -12), (15.8, -10), (16.3, 9), (17.3, 0), (18.6, -8), (20.6, 8), (21.2, -14), (22.0, -12), (22.5, 12), (23.5, 10), (24.2, -12), (25.0, -6),
                       (26.2, 0), (27.4, 9), (28.4, 5), (28.8, -8), (29.8, 9), (30.6, -10), (31.2, 0), (32.6, 13), (34.6, 13), (35.4, 0), (37.2, 17), (38.8, 17), (40.4, 10), (40.8, -11), (41.7, 10), (42.4, 0),
                       (45.8, 0), (46.8, 12), (48.0, 10), (49.2, -11), (50.2, 11), (51.2, -9), (52.4, 0), (56.2, 0), (56.6, 20), (57.4, 18), (58.4, -8), (59.6, 10), (60.8, -10), (61.8, 13), (62.9, 8)])
    cabeca = [baixo + m * 9 - ml * 5 + ruido(t, 1) * 1.2, giro + ruido(t, 2) * 2.0 + math.sin(t * 9.5) * ml * 3.2, tomba + math.sin(t * 6.3 + 1) * ml * 4]

    # braço direito segura o papel da conta
    bate = sum(math.exp(-((t - b - .02) / .055) ** 2) for b in BATIDAS)
    dx = chaves(t, [(0, -95), (.7, -95), (1.0, -10), (3.0, -8), (3.35, -58), (3.6, -44), (3.85, -60), (4.8, -48), (5.15, -30), (5.4, -52), (6.7, -48), (7.0, -6),
                    (9.0, -6), (9.3, -44), (10.3, -34), (10.55, -54), (11.3, -50), (11.6, -30), (11.85, -58), (12.05, -46), (12.25, -58), (12.5, -50), (12.9, -44), (13.4, -40), (13.7, -28), (14.2, -44), (14.8, -34), (15.1, -30), (16.0, -62), (16.5, -46), (17.2, -30), (17.9, -8), (28.4, -8), (28.7, -58), (29.1, -44), (29.5, -60), (30.0, -42), (30.4, -62), (30.9, -50),
                    (31.5, -10), (40.4, -8), (40.7, -60), (41.2, -44), (41.6, -62), (42.2, -50), (42.6, -140), (45.2, -140), (46.0, -12), (48.6, -10), (49.2, -40), (50.2, -36), (50.6, -44), (51.0, -60), (52.2, -40), (52.6, -165), (54.6, -165),
                    (55.8, -10), (57.6, -10), (58.4, -60), (59.2, -46), (60.0, -62), (60.8, -50), (61.3, -30), (62.9, -20)])
    dz = chaves(t, [(0, 0), (3.0, 0), (3.35, 20), (4.8, 20), (5.15, 14), (5.45, 48), (6.7, 44), (7.0, 4), (9.0, 4), (9.3, 28), (10.3, 24), (10.55, 42), (11.3, 38), (11.85, 26), (12.9, 20), (17.2, 20), (17.9, 4), (28.4, 4), (28.8, 22), (31.0, 20), (31.5, 4), (40.4, 4), (40.7, 24), (42.2, 20), (42.6, -18), (45.2, -18), (46.0, 4), (48.6, 4), (49.2, 62), (50.2, 58), (50.8, 22), (52.2, 16), (52.6, -20), (54.6, -20), (55.8, 4), (57.6, 4), (58.4, 24), (61.3, 14), (62.9, 8)])
    ex = chaves(t, [(0, -4), (5.15, -6), (5.45, -60), (6.7, -56), (7.0, -4), (7.55, -4), (10.35, -6), (10.6, -66), (11.3, -60), (11.6, -8), (12.9, -6), (13.4, -50), (14.6, -44), (15.0, -14), (15.8, -58), (16.8, -50), (17.4, -6), (19.2, -10), (19.7, -62), (20.0, -62), (20.4, -46), (20.7, -40), (21.0, -66), (22.2, -62), (24.6, -58), (25.0, -108), (25.2, -100), (25.4, -110), (25.6, -100), (25.8, -108),
                    (26.1, -60), (28.3, -50), (28.7, -8), (35.0, -6), (35.5, -70), (38.5, -78), (40.4, -60), (40.8, -20), (42.2, -20), (42.6, -140), (45.2, -140), (46.0, -10), (48.6, -10), (49.2, -40), (50.2, -36), (50.7, -14), (52.2, -10), (52.6, -165), (54.6, -165),
                    (55.8, -10), (59.0, -10), (59.5, -52), (60.4, -44), (60.9, -100), (61.3, -150), (62.9, -150)])
    ez = chaves(t, [(0, -3), (5.15, -4), (5.45, -50), (6.7, -46), (7.0, -4), (10.35, -4), (10.6, -42), (11.3, -38), (11.6, -4), (12.9, -4), (13.4, -14), (15.0, -6), (15.8, -24), (17.4, -4), (20.8, -4), (21.0, -34), (24.7, -30), (25.0, 0), (25.9, 0), (26.2, -10), (28.7, -4), (35.0, -4), (35.5, 8), (40.4, 8), (40.8, -14), (42.2, -10), (42.6, 18), (45.2, 18), (46.0, -4), (48.6, -4),
                    (49.2, -62), (50.2, -58), (50.8, -8), (52.2, -8), (52.6, 20), (54.6, 20), (55.8, -4), (59.0, -4), (59.5, -30), (60.4, -26), (60.9, -14)] + [(61.3 + i * .16, 42 if i % 2 else 12) for i in range(11)])
    falando = min(1, ml * 1.4)
    direito = [dx - bate * 22 - m * 16 * falando + math.sin(fase) * 14 * amp, ruido(t, 7) * 4, dz + ruido(t, 3) * 2 + 3]
    esquerdo = [ex - m * 12 * falando * (1 if ex < -30 else .4) - math.sin(fase) * 30 * amp, ruido(t, 8) * 4 + chaves(t, [(0, 0), (24.7, 0), (25.0, 36), (25.85, 36), (26.1, 0)]), ez - ruido(t, 4) * 2 - 3]
    pernas = [-math.sin(fase) * 34 * amp, math.sin(fase) * 34 * amp]
    y = -60 + abs(math.sin(fase)) * .035 * amp + m * .018
    corpo = 180 + chaves(t, [(0, 0), (4.9, 0), (5.4, 10), (6.0, 10), (6.4, -9), (6.9, -6), (7.4, 0), (12.95, 0), (13.35, 45), (14.1, 30), (14.7, 30), (15.0, 8), (15.7, 8), (16.2, 28), (17.3, 28), (17.8, -80), (18.6, -62), (19.2, -34), (20.6, -34), (21.0, -4), (22.2, 0), (24.9, 8), (28.3, 6), (28.75, 0), (42.35, 0), (42.6, 30), (42.85, 0), (45.6, -10), (46.0, -34), (47.0, -34), (47.5, -6), (48.1, -40), (48.8, -30), (49.3, -8), (52.4, 0), (52.75, -178), (54.3, -178), (54.7, -255), (55.6, -290), (56.2, -352), (57.2, -360), (62.9, -360)]) + math.sin(fase) * 3 * amp + ruido(t, 5) * 1.5
    x = xz + ruido(t, 6) * .015 + math.sin(fase * .5) * .02 * amp

    # quem filma: respira, segue quem fala, olha o que o zumbi aponta
    cg = chaves(t, [(0, 3), (.5, 0), (2.4, 0), (2.7, 1.5), (4.6, 1.5), (5.2, 1), (5.75, -13), (6.05, -13), (6.55, 9), (6.85, 8), (7.2, 2), (12.9, 1), (13.6, -9), (14.4, -19), (15.4, -17), (17.2, -16), (18.7, 12), (19.6, 24), (20.6, 25), (21.4, 19), (25.0, 18), (28.2, 17), (29.1, 2), (34.7, 1), (42.2, 1), (42.7, 9), (44.9, 9), (45.7, 4), (46.4, -15), (48.0, -13), (49.1, -4), (52.4, -2), (54.4, 3), (55.6, -6), (56.6, -9), (58.4, 1), (62.9, 0)])
    cp = chaves(t, [(0, 5), (.6, 1.5), (3.0, 1.5), (4.5, 2), (5.3, 2), (5.8, 7), (6.1, 7), (6.55, 9), (7.1, 0), (7.4, -1), (7.7, -15), (8.2, -15), (8.7, 1), (12.4, 1), (12.9, 2), (14.2, 9), (17.0, 8), (18.6, 6), (20.0, 14), (21.2, 5), (28.3, 3), (34.8, 2), (42.2, 1), (42.7, -1), (44.9, -1), (46.0, 1), (62.9, 2)])
    recuo = chaves(t, [(0, 2.45), (.8, 2.3), (2.8, 2.3), (4.3, .95), (9.0, .95), (12.9, 1.25), (14.2, .85), (17.3, .85), (18.9, 1.3), (28.3, 1.2), (29.3, .85), (42.6, .85), (42.9, .6), (44.9, .55), (46.2, .5), (49.2, 1.0), (54.0, 1.1), (56.4, 1.9), (58.4, 2.1), (62.9, 2.0)])
    lado = chaves(t, [(0, 0), (13.0, 0), (14.4, -.2), (17.2, -.2), (19.0, .25), (28.3, .2), (29.3, 0), (46.0, 0), (46.6, -.35), (48.2, -.3), (49.4, 0)])
    cam = [.5 + lado + ruido(t * .9, 11) * .02, -60, recuo, cg + ruido(t, 12) * .7, cp + ruido(t, 13) * .5 + bate * .25]

    ev = []
    if uma_vez('mao', PORTA - .12, t): ev.append('balancar')
    if uma_vez('porta', PORTA, t):
        ev += [f'bloco 0 -60 6 oak_door[facing=south,half=lower,hinge=left,open=true]', f'bloco 0 -59 6 oak_door[facing=south,half=upper,hinge=left,open=true]']
    for i, g in enumerate(GOTAS):
        gx, gz = .46, Z1 - .02
        if uma_vez(f'pinga{i}', g - 2.42, t): ev.append(f'particula dripping_water {gx} -57.02 {gz} 0 0 0')
        if uma_vez(f'cai{i}', g, t):
            for a in range(9): ev.append(f'particula splash {gx + rnd.uniform(-.14, .14):.3f} {-58.0:.3f} {gz + rnd.uniform(-.2, .05):.3f} {rnd.uniform(-.1, .1):.3f} 0.08 {rnd.uniform(-.12, .02):.3f}')
    # comendo a carne podre
    if uma_vez('abre', 19.72, t): ev.append('bau -2 -60 4 1')
    if uma_vez('pega', 20.62, t): ev.append('item zumbi offhand minecraft:rotten_flesh')
    if uma_vez('fecha', 21.0, t): ev.append('bau -2 -60 4 0')
    if uma_vez('acabou', 25.95, t): ev.append('item zumbi offhand minecraft:air')
    # o golpe do mod
    if 34.95 <= t < HA:
        carga = min(1, (t - 34.95) / 7.2)
        ev.append(f'golpe CARREGANDO {carga:.3f} 0 {min(1, .25 + .75 * nivel_j[k]):.3f}')
    elif HA <= t < FIM_FEIXE: ev.append(f'golpe SOLTANDO 1 {min(27, 3 + (t - HA) * 70):.2f} 1')
    elif 51.8 <= t < 55.6: ev.append(f'golpe CARREGANDO {min((t - 51.8) / 5, max(0, 55.6 - t) / 1.1):.3f} 0 {min(1, .25 + .75 * nivel_j[k]):.3f}')
    elif uma_vez('nada', FIM_FEIXE, t) or t >= 55.6 and uma_vez('nada2', 55.6, t): ev.append('golpe NADA 0 0 0')
    ev += estrago(t)
    r = lambda v: [round(float(a), 4) for a in v]
    quadros.append(dict(cam=r(cam), atores=dict(zumbi=dict(p=r([x, y, zz]), giro=round(corpo, 3), cabeca=r(cabeca), direito=r(direito), esquerdo=r(esquerdo), pernas=r(pernas))), eventos=ev))

json.dump(dict(preparo=P, atores=dict(zumbi=dict(tipo='minecraft:zombie', itens=dict(
    mainhand='minecraft:paper', chest='minecraft:leather_chestplate[dyed_color={rgb:2763320}]'))), quadros=quadros), open(SAIDA / 'cena.json', 'w'))

# ---------------------------------------------------------------- sons do jogo
for i, b in enumerate(BATIDAS): por(nivelar(jogo(f'mob/zombie/wood{i + 1}'), .2), b, .8)
por(jogo('block/wooden_door/open1'), PORTA - .02, .75)
for i, (p, zp) in enumerate(passos): por(jogo(f'step/{"grass" if zp > 6.4 else "gravel"}{i % 4 + 1}'), p, .30 / max(1, (zp - 4) / 3))
for i, g in enumerate(GOTAS):
    por(jogo(f'block/pointed_dripstone/drip_water{i * 3 + 2}'), g, 1.1)
por(jogo('mob/zombie/say1'), 8.05, .16)       # resmungo enquanto olha a goteira
por(jogo('block/chest/open'), 19.72, .6)
por(jogo('block/chest/close1'), 21.05, .45)
for i, c in enumerate([25.02, 25.22, 25.42, 25.62]): por(jogo(f'random/eat{i % 3 + 1}'), c, .55)
por(jogo('random/burp'), 25.85, .5)
def mod(nome): return ler(RAIZ.parent / f'mod-grito-de-poder/src/main/resources/assets/gritodepoder/sounds/{nome}.ogg')
def subindo(x, de, ate, v0, v1, tom0, tom1):
    """repete um som do mod enquanto o golpe carrega, subindo de volume e de tom"""
    n = int((ate - de) * SR); u = np.linspace(0, 1, n)
    pos = np.cumsum(tom0 + (tom1 - tom0) * u) % (len(x) - 1)
    return pontas(np.interp(pos, np.arange(len(x)), x).astype(np.float32) * (v0 + (v1 - v0) * u), .05)
por(subindo(nivelar(mod('carga'), .10), 34.95, HA, .2, .5, .7, 1.45), 34.95)
por(subindo(nivelar(mod('carga'), .10), 51.8, 55.6, .2, .4, .7, 1.2), 51.8)
por(nivelar(mod('feixe_inicio'), .14), HA)
por(subindo(nivelar(mod('feixe'), .15), HA + .05, FIM_FEIXE + .2, .55, 1, 1.0, .85), HA + .05)
por(nivelar(mod('explosao'), .22), FIM_FEIXE - .1)
por(nivelar(mod('pedra_quebra'), .12), HA + .15)
for i, c in enumerate([45.5, 45.95, 46.6]): por(jogo(f'dig/gravel{i + 1}'), c, .25)
passaros = np.random.default_rng(3).normal(0, 1, len(mix))
vento = sosfilt(butter(2, [120, 520], 'band', fs=SR, output='sos'), passaros)
aberto = np.interp(np.arange(len(mix)) / SR, [0, PORTA, PORTA + .15, HA, HA + .3, DUR], [.35, .35, 1, 1, 2.2, 2.2])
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
print(len(quadros), 'quadros,', len(passos), 'passos,', [(q, t, round(t + len(x) / SR, 2)) for q, t, x in falas])
