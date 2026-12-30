"""Peças de cenário: relevo, floresta, flores, casas e interiores. Tudo vira comando do jogo em Mundo.P."""
import math, random
class Mundo:
    def __init__(s, semente=1, hora=3500):
        s.r = random.Random(semente); s.P = ['carregar 7', f'time set {hora}', 'weather clear', 'kill @e[type=!player]']
    def F(s, a, b, c, d, e, f, bl): s.P.append(f'fill {a} {b} {c} {d} {e} {f} {bl}')
    def B(s, a, b, c, bl): s.P.append(f'setblock {a} {b} {c} {bl}')
    def se_ar(s, a, b, c, bl): s.P.append(f'execute if block {a} {b} {c} air run setblock {a} {b} {c} {bl}')
    def morro(s, cx, cz, r, h, pedra=.75, neve=2.):
        for y in range(h):
            q = r * (1 - y / h) ** (.62 if h < 24 else .85)
            for z in range(int(-q), int(q) + 1):
                w = math.sqrt(max(0, q * q - z * z)); a, b = int(w * (1 + .16 * math.sin(z * .7 + y * .5 + cx))), int(w * (1 + .16 * math.sin(z * .6 - y * .4 + cz))); f = y / h + s.r.uniform(-.06, .06)
                s.F(cx - a, -61 + y, cz + z, cx + b, -61 + y, cz + z, 'snow_block' if f > neve else 'stone' if f > pedra and s.r.random() < .8 else 'andesite' if f > pedra else 'moss_block' if s.r.random() < .55 else 'grass_block')
    def volta(s, cx=0, cz=0, menos=()):
        """morros em roda e serra com neve atrás; menos = ângulos (graus) que ficam abertos"""
        ok = lambda a: all(abs((a - m + 180) % 360 - 180) > 24 for m in menos)
        for k in range(9):
            a = k * 40 + s.r.uniform(-8, 8)
            if ok(a): s.morro(int(cx + math.cos(math.radians(a)) * 42), int(cz + math.sin(math.radians(a)) * 42), s.r.randint(14, 18), s.r.randint(9, 14))
        for k in range(6):
            a = k * 60 + 20 + s.r.uniform(-8, 8)
            if ok(a): s.morro(int(cx + math.cos(math.radians(a)) * 76), int(cz + math.sin(math.radians(a)) * 76), s.r.randint(22, 27), s.r.randint(36, 50), .38, .71)
    def floresta(s, livre, n=240, de=16, ate=60, cx=0, cz=0, tipos=('oak', 'birch', 'cherry', 'spruce', 'oak', 'fancy_oak')):
        for _ in range(n):
            a = s.r.uniform(0, 6.283); r = s.r.uniform(de, ate); x, z = int(cx + math.cos(a) * r), int(cz + math.sin(a) * r)
            if not livre(x, z): s.P.append(f'execute positioned {x} 0 {z} positioned over motion_blocking if block ~ ~-1 ~ grass_block run place feature minecraft:{s.r.choice(tipos)} ~ ~ ~')
    def flores(s, livre, n=700, raio=26, cx=0, cz=0):
        for _ in range(n):
            x, z = cx + s.r.randint(-raio, raio), cz + s.r.randint(-raio, raio)
            if not livre(x, z): s.P.append(f'execute positioned {x} 0 {z} positioned over motion_blocking_no_leaves if block ~ ~-1 ~ grass_block if block ~ ~ ~ air run setblock ~ ~ ~ ' + s.r.choice(['short_grass'] * 5 + ['fern', 'poppy', 'dandelion', 'azure_bluet', 'cornflower', 'oxeye_daisy', 'allium', 'pink_tulip', 'lily_of_the_valley']))
    def casa(s, x, z, l, p, h, parede, teto, canto='oak_log', frente=-1, porta='spruce'):
        """casa fechada com porta, janelas, floreiras, telhado e chaminé; frente = -1 olha para z menor"""
        s.F(x, -61, z, x + l, -61, z + p, 'spruce_planks'); s.F(x, -60, z, x + l, -60 + h, z + p, parede); s.F(x + 1, -60, z + 1, x + l - 1, -60 + h, z + p - 1, 'air')
        for a in (x, x + l):
            for b in (z, z + p): s.F(a, -60, b, a, -60 + h, b, canto)
        zf = z if frente < 0 else z + p; m = x + l // 2; olha = 'south' if frente < 0 else 'north'; fora = 'north' if frente < 0 else 'south'
        s.B(m, -60, zf, f'{porta}_door[facing={olha},half=lower]'); s.B(m, -59, zf, f'{porta}_door[facing={olha},half=upper]')
        for a in (m - 2, m + 2):
            if x < a < x + l: s.B(a, -59, zf, 'glass_pane[east=true,west=true]'); s.B(a, -60, zf + frente, f'{porta}_trapdoor[facing={fora},half=top,open=false]'); s.B(a, -59, zf + frente, s.r.choice(['potted_red_tulip', 'potted_allium', 'potted_dandelion', 'potted_cornflower']))
        s.B(m + 1, -58, zf + frente, f'wall_torch[facing={fora}]')
        for i in range((p + 3) // 2): s.F(x - 1, -59 + h + i, z - 1 + i, x + l + 1, -59 + h + i, z + p + 1 - i, teto)
        s.F(x + l - 1, -59 + h, z + p - 1, x + l - 1, -56 + h + p // 2, z + p - 1, 'bricks'); s.B(x + l - 1, -55 + h + p // 2, z + p - 1, 'campfire[lit=true]')
    def lampiao(s, x, z, alt=2, y=-60): s.F(x, y, z, x, y + alt - 1, z, 'oak_fence'); s.B(x, y + alt, z, 'lantern')
    def predio(s, x, z, l, p, h, par, lado=1, cipo=22):
        """prédio em ruínas: janelas vazias, andares, topo arrancado, pedra velha e cipó"""
        r, F, y0 = s.r, s.F, -60; F(x, y0, z, x + l, y0 + h, z + p, f'{par} hollow')
        for y in range(y0 + 1, y0 + h - 1, 4):
            for a in range(x + 1, x + l, 3): [F(a, y, c, a, y + 1, c, 'air' if r.random() < .78 else 'gray_stained_glass') for c in (z, z + p)]
            for a in range(z + 1, z + p, 3): [F(c, y, a, c, y + 1, a, 'air' if r.random() < .75 else 'gray_stained_glass') for c in (x, x + l)]
            F(x + 1, y + 2, z + 1, x + l - 1, y + 2, z + p - 1, 'stone_slab')
        for _ in range(h * 5): a, c = r.randint(x, x + l), r.randint(z, z + p); y = y0 + h - int(abs(r.gauss(0, h * .28))); F(a, y, c, a + r.randint(0, 2), y + r.randint(1, 5), c + r.randint(0, 2), 'air')
        for _ in range(l * p): a, c, y = r.randint(x, x + l), r.randint(z, z + p), y0 + r.randint(0, h); s.P.append(f'execute if block {a} {y} {c} {par} run setblock {a} {y} {c} ' + r.choice(['cobblestone', 'cracked_stone_bricks', 'andesite', 'mossy_cobblestone', 'tuff']))
        for _ in range(cipo): a, y, q = r.randint(x, x + l), y0 + r.randint(3, h), r.randint(1, 5); [s.se_ar(a, y - i, z - 1, 'vine[south=true]') for i in range(q)]; c = r.randint(z, z + p); [s.se_ar(x + l + 1, y - i, c, 'vine[west=true]') for i in range(q)]; [s.se_ar(x - 1, y - i, c, 'vine[east=true]') for i in range(q)]
    def entulho(s, x, z, x2, z2, n, livre=lambda x, z: False):
        """chão quebrado de cinza e pedra, com destroços soltos"""
        r = s.r
        for _ in range(n): a, c = r.randint(x, x2), r.randint(z, z2); s.B(a, -61, c, r.choice(['gravel', 'coarse_dirt', 'cobblestone', 'gray_concrete_powder', 'andesite', 'light_gray_concrete_powder', 'tuff']))
        for _ in range(n // 7):
            a, c = r.randint(x, x2), r.randint(z, z2)
            if not livre(a, c): s.se_ar(a, -60, c, r.choice(['cobblestone', 'stone_brick_stairs[facing=west]', 'cobblestone_slab', 'dead_bush', 'cobblestone_wall', 'gravel', 'iron_bars', 'mossy_cobblestone_slab', 'dead_bush']))
    def chao_firme(s, x0, z0, x1, z1, y=-64):
        """última camada do mundo em pedra: areia e cascalho sem apoio caem no vazio e deixam gente flutuando na água. Chame por último, sempre que usar areia"""
        for a in range(x0, x1 + 1, 128):
            for b in range(z0, z1 + 1, 128): s.F(a, y, b, min(x1, a + 127), y, min(z1, b + 127), 'sandstone')
    def fim(s): return s.P + ['gamemode spectator @a', 'kill @e[type=item]']
