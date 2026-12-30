"""Fundo das fotos: gramado florido, cerejeiras, arco de lã em degradê e bandeirinhas"""
from episodio import *
def festa(ep, m, Y):
    F, B_, r, SA = m.F, m.B, m.r, ep.saida
    # ilha no céu: gramado florido, cerejeiras, arco de lã em degradê e bandeirinhas
    F(-24, Y - 1, -8, 24, Y - 1, 26, 'grass_block'); F(-24, Y - 4, -8, 24, Y - 2, 26, 'dirt')
    for i, c in enumerate(('purple_wool', 'magenta_wool', 'pink_wool', 'cherry_planks')):
        R = 6.9 - i
        for x in range(-9, 10):
            for y in range(0, 10):
                if (R - 1) ** 2 <= x * x + y * y < R * R: B_(x, Y + y, 9, c)
    for x in range(-9, 10):
        for y in range(0, 5):
            if x * x + y * y < 3.0 ** 2: B_(x, Y + y, 9, 'ochre_froglight')
    for x, z, a in ((-7, 12, 'cherry'), (7, 12, 'cherry'), (-12, 15, 'cherry'), (12, 15, 'cherry'), (0, 17, 'cherry'), (-5, 19, 'cherry'), (5, 19, 'cherry')): m.P.append(f'place feature minecraft:{a} {x} {Y} {z}')
    for _ in range(420): x, z = r.randint(-12, 12), r.randint(2, 14); m.se_ar(x, Y, z, r.choice(['pink_tulip', 'allium', 'oxeye_daisy', 'pink_petals[flower_amount=4]', 'pink_petals[flower_amount=4]', 'cornflower', 'short_grass', 'orange_tulip']))
    COR = ('red_wool', 'orange_wool', 'yellow_wool', 'lime_wool', 'light_blue_wool', 'magenta_wool')
    for q, c in enumerate(COR):
        def bandeira(t, k, q=q):
            pe = {}
            for i in range(q, 26, 6): u = i / 25; x = -5 + 10 * u; y = 3.95 - 1.1 * math.sin(math.pi * u); [pe.__setitem__(f'g{i}_{h}', peca_em(x, y - .10 - .13 * h, 5.0, 2 * (.30 - .10 * h), .27, .06, 0, 0, 0)) for h in range(3)]
            return parado((0, Y, 0), 0, pe)
        v = bonecos.item_solto(SA, f'band{q}', 'minecraft:' + c); v['apagado'] = True; ep.objeto(f'band{q}', v, bandeira)
