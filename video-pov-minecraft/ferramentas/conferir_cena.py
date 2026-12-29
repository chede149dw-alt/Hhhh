#!/usr/bin/env python3
"""Procura erros na cena antes de gravar: gente atravessando gente ou parede, corrida engasgada, giro brusco, câmera dentro de bloco, tampada ou colada em alguém.
Uso: conferir_cena.py <pasta com cena.json>"""
import json, math, re, sys
import numpy as np
c = json.load(open(sys.argv[1] + '/cena.json')); Q = c['quadros']; FPS = 30
LIVRE = re.compile(r'(^|:)(air|light|fire|soul_fire|water|vine|.*carpet|torch|.*_torch|.*flower|dead_bush|short_grass|fern|.*tulip|.*cobweb|chain|lantern|soul_lantern|.*candle|candle|.*cluster|.*rail|.*sign|lever|.*button|.*pressure_plate|.*grass|poppy|dandelion|allium|cornflower|azure_bluet|oxeye_daisy|lily.*|snow|seagrass|kelp.*|bubble_column|cave_air)$')
VAZA = re.compile(r'glass|pane|bars|fence|wall$|slab|stairs|leaves|cake|barrier|bed$|potted|door|head|skull|scaffolding')
X0, Y0, Z0 = -140, -66, -140; G = np.zeros((280, 110, 280), 'u1')      # 0 livre, 1 meio bloco, 2 cheio
def tipo(b): b = b.split('[')[0].split('{')[0]; return 0 if LIVRE.search(b) else 1 if VAZA.search(b) else 2
def faixa(a, b, o, n): a, b = sorted((int(a), int(b))); return slice(max(0, a - o), max(0, min(n, b - o + 1)))
for l in c['preparo']:
    p = l.split()
    try:
        if p[0] == 'fill':
            s = [faixa(p[1], p[4], X0, 280), faixa(p[2], p[5], Y0, 110), faixa(p[3], p[6], Z0, 280)]; v = tipo(p[7])
            if 'hollow' in p[8:]:
                G[s[0], s[1], s[2]] = v; m = [slice(q.start + 1, q.stop - 1) for q in s]; G[m[0], m[1], m[2]] = 0
            elif len(p) < 9: G[s[0], s[1], s[2]] = v
        elif p[0] == 'setblock': G[int(p[1]) - X0, int(p[2]) - Y0, int(p[3]) - Z0] = tipo(p[4])
    except (ValueError, IndexError): pass
def em(x, y, z):
    i, j, k = math.floor(x) - X0, math.floor(y) - Y0, math.floor(z) - Z0; return G[i, j, k] if 0 <= i < 280 and 0 <= j < 110 and 0 <= k < 280 else 0
ERR = {}
def anota(tp, k): ERR.setdefault(tp, []).append(k)
gente = {n for q in Q[::15] for n, a in q['atores'].items() if 'boca' in (a.get('pecas') or {})}; H = {n: [] for n in gente}; cams = []; ini = 0
for k, q in enumerate(Q):
    for e in q['eventos']:
        p = e.split()
        if p[0] == 'bloco':
            try: G[int(p[1]) - X0, int(p[2]) - Y0, int(p[3]) - Z0] = tipo(p[4])
            except (ValueError, IndexError): pass
    if q['corte']: ini = k; H = {n: [] for n in gente}; cams = []
    x, y, z, g, inc = q['cam']; y += 1.62; cams.append((x, y, z))
    if em(x, y, z) == 2: anota('câmera dentro de bloco', k)
    dx, dy, dz = -math.sin(math.radians(g)) * math.cos(math.radians(inc)), -math.sin(math.radians(inc)), math.cos(math.radians(g)) * math.cos(math.radians(inc))
    d = next((i * .1 for i in range(1, 16) if em(x + dx * i * .1, y + dy * i * .1, z + dz * i * .1) == 2), None)
    if d and d < 1.4: anota('bloco tampando a câmera', k)
    V = [(n, a) for n, a in q['atores'].items() if n in gente and a['p'][1] > -100 and math.dist(a['p'], (x, y, z)) < 26]
    for i, (n, a) in enumerate(V):
        ax, ay, az = a['p']; deit = 'tomba' in a
        if not deit:
            if em(ax, ay + 1.2, az) == 2: anota(f'{n} dentro de parede', k)
            if math.hypot(ax - x, az - z) < .55 and ay - .2 < y < ay + 2.1: anota(f'câmera dentro de {n}', k)
        for m, b in V[i + 1:]:
            if math.hypot(ax - b['p'][0], az - b['p'][2]) < .52 and abs(ay - b['p'][1]) < 1.5: anota(f'{n} atravessa {m}', k)
        H[n].append((k, ax, az, a['giro']))
    for n in gente:
        h = H[n][-10:]
        if len(h) == 10 and h[0][0] == k - 9:
            v = [math.hypot(r[1] - s[1], r[2] - s[2]) * FPS for s, r in zip(h, h[1:])]; w = [b - a for a, b in zip(v, v[1:])]
            if sum(1 for a, b in zip(w, w[1:]) if a * b < 0 and min(abs(a), abs(b)) > .9) >= 3: anota(f'{n} engasga', k)
            u = abs((h[-1][3] - h[-2][3] + 180) % 360 - 180)
            if u > 32: anota(f'{n} gira de repente', k)
    if len(cams) >= 10:
        v = [math.dist(a, b) * FPS for a, b in zip(cams[-10:], cams[-9:])]; w = [b - a for a, b in zip(v, v[1:])]
        if sum(1 for a, b in zip(w, w[1:]) if a * b < 0 and min(abs(a), abs(b)) > .9) >= 3: anota('câmera engasga', k)
for tp, ks in sorted(ERR.items(), key=lambda e: e[1][0]):
    f = []
    for k in ks:
        if f and k - f[-1][1] <= 4: f[-1][1] = k
        else: f.append([k, k])
    print(f'{tp}:', ', '.join(f'{a / FPS:.1f}-{b / FPS:.1f}s' for a, b in f if b - a >= 1 or 'câmera' in tp))
print('CENA LIMPA' if not ERR else f'{len(ERR)} avisos')
