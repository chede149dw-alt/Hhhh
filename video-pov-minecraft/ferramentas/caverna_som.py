# trilha e efeitos da caverna (roda dentro de caverna.py)
n, g = som.n, som.g
som.seco += passa(g.normal(0, 1, len(n)), 'low', 150) * .022
for a in (4.4, 12.6, 24.9, 45.2, 58.9, 71.0, 76.2): som.do_jogo(f'block/pointed_dripstone/drip_water{rnd.randint(1, 15)}', a, .05, .7, 1.2)
def epico(t0, t1, v=1):
    """tambores e cordas em ré menor, 0,34 s por batida"""
    b = .34; i = 0; t = t0; ac = ([5, 8, 12, 17], [1, 5, 8, 13], [-4, 1, 5, 8], [0, 4, 7, 12])
    while t < t1 - .05:
        if i % 8 == 0: som.corda(t, min(8 * b, t1 - t), [nota(q) for q in ac[i // 8 % 4]] + [nota(ac[i // 8 % 4][0] - 12)], .12 * v, .08, 2200)
        som.tambor(t, (.85 if i % 4 == 0 else .55 if i % 4 == 3 else .28) * v, 56 if i % 4 == 0 else 78)
        if i % 2: som.pizz(t, nota(ac[i // 8 % 4][i % 4] + 12), .05 * v)
        t += b; i += 1
def arranha(t):      # o disco para
    d = D(.5); f = 900 * np.exp(-d * 5) + 90; som.por(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.sin(2 * np.pi * 14 * d))) / SR) * np.exp(-d * 4) * .12 + passa(g.normal(0, 1, len(d)), 'band', [600, 3500]) * np.exp(-d * 7) * .14, t, 1, .3)
# tensão, luta, tudo para na picareta
som.corda(0, 6.1, [nota(-7), nota(-6)], .05, 1.5, 700)
for a in np.arange(.3, 6, .9): som.batida(a, .22, 46, .5, .4)
epico(6.1, PUXA); arranha(PUXA)
som.do_jogo('mob/zombie/say1', .15, .09, .8); som.do_jogo('mob/skeleton/say2', 1.6, .07, .8); som.do_jogo('mob/zombie/say3', 5.2, .08, .7)
def espada(t, v=1): d = D(.9); som.por((np.sin(2 * np.pi * 3100 * d) + .7 * np.sin(2 * np.pi * 4730 * d) + .4 * np.sin(2 * np.pi * 6900 * d)) * np.exp(-d * 6) * .035 + passa(g.normal(0, 1, len(d)), 'high', 3500) * np.exp(-d * 22) * .06, t, v, .6)
espada(6.12); som.do_jogo('entity/player/attack/strong1', 9.0, .18); espada(9.02, 1.2); som.batida(9.02, .7, 50, .9)
for a in (9.9, 10.8, 11.9, 12.8): som.do_jogo('mob/zombie/wood1', a, .05, .6)
for a in (PUXA, 17.38, 18.84): som.do_jogo('random/click', a - .03, .09); som.do_jogo('random/pop', a + .02, .12)
for a in (16.0, 16.9): som.do_jogo(f'mob/chicken/step1', a, .02)
[som.do_jogo(f'mob/chicken/hurt{i}', a, .15, 1, .5) for i, a in ((1, FRANGO + .05), (2, FRANGO + .55), (1, FRANGO + 1.0))]; som.do_jogo('mob/chicken/say1', 22.9, .06); som.do_jogo('mob/chicken/say2', 27.4, .05, .7)
# grilo do silêncio constrangedor
gr = passa(g.normal(0, 1, len(n)), 'band', [4300, 4800]) * (np.sin(2 * np.pi * 19 * n) > 0) * (np.sin(2 * np.pi * 1.1 * n) > -.1); som.seco += gr * .02 * som.curva((0, 0), (15.3, 0), (15.6, 1), (17.2, 1), (17.3, 0), (19.9, 0), (20.1, 1), (23.2, 1), (23.5, 0), (69.6, 0), (69.9, 1.2), (74.7, 1.2), (74.9, 0), (90, 0))
def pizza_(a, b, v, mel=(0, 4, 7, 4, 9, 7, 4, None, 0, 5, 9, 5, 12, 9, 5, None), bt=.26, r=262):
    for i, t in enumerate(np.arange(a, b, bt)):
        q = mel[i % 16]
        if q is not None: som.pizz(t, r * 2 ** (q / 12), v)
        if i % 4 == 0: som.pizz(t, r / 2 * 2 ** ([0, 0, 5, 7][i // 4 % 4] / 12), v * 1.3)
pizza_(29.4, 41.2, .035); pizza_(41.35, CAFE - .1, .06, bt=.13); pizza_(VOLTA_INV + .2, 58.9, .04)
# inventário
for a in (ABRE, VOLTA_INV): som.do_jogo('item/armor/equip_leather1', a, .10)
som.batida(32.05, .5, 60, .7)
for i in range(14): som.sino(33.7 + i * .195, (700 + i * 60, 1400 + i * 120), .025, 16, .2)
for i, t in QUANDO.items():
    if i not in PEGA: som.do_jogo('random/click', t, .05, .8, .1)
    if i not in DEST: som.do_jogo('entity/player/attack/weak1', t + .02, .05, .7, .2)
for a, b in PEGA.values(): som.do_jogo('random/click', a, .06, 1, .1); som.do_jogo('random/click', b, .08, 1, .1); [som.sino(b + .02 + i * .06, (f, f * 2.01), .045, 5) for i, f in enumerate((1047, 1319, 1568))]
# bossa nova do cafezinho
ac = ([0, 4, 7, 11, 14], [9, 12, 16, 19, 23], [2, 5, 9, 12, 16], [7, 11, 14, 17, 21]); t = CAFE; i = 0
while t < VOLTA_INV - .1:
    c = ac[i // 16 % 4]; p = i % 16
    if p in (0, 3, 6, 10, 13):
        d = D(.42); som.por(sum(np.sin(2 * np.pi * nota(q + 12) * d) * np.exp(-d * (5 + j)) for j, q in enumerate(c[1:])) * .018, t, 1, .4)
    if p % 4 == 0: d = D(.5); som.por(np.sin(2 * np.pi * nota(c[0] - 12 + (7 if p % 8 == 4 else 0)) * d) * np.exp(-d * 5) * .11, t, 1, .2)
    if p % 2 == 0: d = D(.07); som.por(passa(g.normal(0, 1, len(d)), 'high', 6000) * np.exp(-d * 60) * .035, t, 1, .1)
    if p in (3, 6, 12): d = D(.05); som.por(np.sin(2 * np.pi * 1650 * d) * np.exp(-d * 90) * .06, t, 1, .3)
    t += .155; i += 1
som.do_jogo('random/drink', 47.0, .08); som.do_jogo('random/drink', 49.55, .08)
for i in range(14): som.do_jogo(f'block/pointed_dripstone/drip_water{rnd.randint(1, 15)}', 50.2 + i * .17, .055, .8, .5)
som.do_jogo('random/levelup', 56.1, .09)
for q in ('zumbi', 'esqueleto', 'creeper'): [som.do_jogo(f'step/stone{rnd.randint(1, 6)}', a + rnd.uniform(0, .06), .05, .7) for a in np.arange(CORRE + .3, LUGAR, .25)]
# de novo, igualzinho
epico(61.2, 62.9, .9); epico(62.9, SACA + .02, .55); espada(61.5); arranha(SACA + .1); som.do_jogo('random/click', SACA, .12)
d = D(1.4); som.por(np.tanh((g.normal(0, 1, len(d)) * np.exp(-d * 26) * 2.2 + passa(g.normal(0, 1, len(d)), 'low', 900) * np.exp(-d * 6) * 1.6 + np.sin(2 * np.pi * (60 * d + 5 * (1 - np.exp(-d * 30)))) * np.exp(-d * 7) * 1.4)) * .55, TIRO, 1, 1.2); som.do_jogo('random/explode1', TIRO + .04, .18, 1, .8); som.do_jogo('random/fizz', TIRO + .5, .05, .8)
t = np.arange(int(.62 * SR)) / SR; pi_ = np.sin(2 * np.pi * 1000 * t) * .16; som.trilhas['piii'] = np.zeros_like(som.seco); por0 = int(73.62 * SR)
som.seco[por0:por0 + len(t)] -= som.trilhas['esqueleto'][por0:por0 + len(t)]; som.sala[por0:por0 + len(t)] -= som.trilhas['esqueleto'][por0:por0 + len(t)] * .25; som.trilhas['esqueleto'][por0:por0 + len(t)] = 0
som.trilhas['piii'][por0:por0 + len(t)] = pi_; som.seco[por0:por0 + len(t)] += pi_                      # o palavrão some, fica o piii
pizza_(77.3, 82.8, .045); som.batida(76.9, .3, 60, .6); som.do_jogo('mob/chicken/say3', 82.2, .05, .6)
som.fecha(SAIDA / 'som.wav')
