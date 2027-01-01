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
    # ---- peças bonitas (feitas para o modo colorido: aguentam ser vistas de perto e do alto)
    def casa_bonita(s, x, z, l, p, h, parede, madeira, teto, frente=-1, porta='cherry'):
        """casa com vigas aparentes, telhado de duas águas em escada, floreira, lampião, chaminé e jardim"""
        F, B, r = s.F, s.B, s.r; F(x, -61, z, x + l, -61, z + p, 'stone_bricks'); F(x, -60, z, x + l, -60, z + p, 'stone_bricks'); F(x, -59, z, x + l, -60 + h, z + p, parede); F(x + 1, -60, z + 1, x + l - 1, -60 + h, z + p - 1, 'air')
        for a in (x, x + l):
            for b in (z, z + p): F(a, -60, b, a, -60 + h, b, f'{madeira}_log')
        for b in (z, z + p): F(x + 1, -60 + h, b, x + l - 1, -60 + h, b, f'{madeira}_log[axis=x]')
        for a in (x, x + l): F(a, -60 + h, z + 1, a, -60 + h, z + p - 1, f'{madeira}_log[axis=z]')
        n = (p + 3) // 2
        for i in range(n):          # telhado
            y = -60 + h + i; za, zb = z - 1 + i, z + p + 1 - i
            if zb > za: F(x - 1, y, za, x + l + 1, y, za, f'{teto}_stairs[facing=south]'); F(x - 1, y, zb, x + l + 1, y, zb, f'{teto}_stairs[facing=north]')
            if zb - za > 1:
                for a in (x, x + l): F(a, y, za + 1, a, y, zb - 1, parede)
            if zb - za <= 2: F(x - 1, y + (zb - za <= 1), (za + zb) // 2, x + l + 1, y + (zb - za <= 1), (za + zb + 1) // 2, f'{teto}_slab')
        for a in (x, x + l): B(a, -60 + h + 1, z + p // 2, 'glass')
        zf = z if frente < 0 else z + p; m = x + l // 2; olha, fora = ('south', 'north') if frente < 0 else ('north', 'south'); q = zf + frente
        B(m, -60, zf, f'{porta}_door[facing={olha},half=lower]'); B(m, -59, zf, f'{porta}_door[facing={olha},half=upper]'); B(m, -58, q, f'{teto}_slab[type=bottom]')
        for a in (m - 2, m + 2):
            if x < a < x + l: F(a, -59, zf, a, -58, zf, 'glass_pane[east=true,west=true]'); B(a, -60, q, f'{porta}_trapdoor[facing={fora},half=top]'); B(a, -59, q, r.choice(['potted_red_tulip', 'potted_allium', 'potted_pink_tulip', 'potted_cornflower', 'potted_azalea_bush']))
        for c in range(z + 2, z + p - 1, 3): F(x, -59, c, x, -58, c, 'glass_pane[north=true,south=true]'); F(x + l, -59, c, x + l, -58, c, 'glass_pane[north=true,south=true]')
        for a in (m - 1, m + 1): B(a, -58, q, 'lantern[hanging=true]'); B(a, -57, q, f'{teto}_slab')
        F(x + l - 2, -60 + h, z + p - 2, x + l - 2, -59 + h + n, z + p - 2, 'bricks'); B(x + l - 2, -58 + h + n, z + p - 2, 'campfire[lit=true]')
        for a in range(x - 1, x + l + 2):       # arbustos em volta
            for c in (z - 1, z + p + 1):
                if abs(a - m) > 2 and r.random() < .55: s.se_ar(a, -60, c, r.choice(['flowering_azalea_leaves[persistent=true]', 'azalea_leaves[persistent=true]', 'flowering_azalea', 'pink_tulip', 'allium', 'peony', 'barrel[facing=up]']))
        for c in range(z, z + p + 1):
            for a in (x - 1, x + l + 1):
                if r.random() < .4: s.se_ar(a, -60, c, r.choice(['flowering_azalea_leaves[persistent=true]', 'hay_block', 'allium', 'pink_tulip', 'oxeye_daisy']))
    def portal(s, z, x0=-5, x1=4, h=8):
        """portal vermelho japonês por cima do caminho"""
        for a in (x0, x1): s.F(a, -61, z, a, -60, z, 'polished_blackstone'); s.F(a, -59, z, a, -60 + h, z, 'red_concrete'); s.B(a, -61 + h - 3, z - 1, 'lantern[hanging=true]'); s.B(a, -60 + h - 3, z - 1, 'dark_oak_slab')
        s.F(x0 - 1, -62 + h, z, x1 + 1, -62 + h, z, 'red_concrete'); s.F(x0 - 2, -60 + h, z, x1 + 2, -60 + h, z, 'red_concrete'); s.F(x0 - 2, -59 + h, z - 1, x1 + 2, -59 + h, z + 1, 'dark_oak_slab')
        for a, f in ((x0 - 3, 'west'), (x1 + 3, 'east')): s.F(a, -59 + h, z - 1, a, -59 + h, z + 1, f'dark_oak_stairs[facing={f}]')
        s.F((x0 + x1) // 2, -61 + h, z, (x0 + x1) // 2 + 1, -61 + h, z, 'gold_block')
    def balao(s, x, y, z, a, b, R=5):
        """balão de ar quente listrado"""
        for dy in range(-R - 2, R + 1):
            w = math.sqrt(max(0, 1 - (dy / (R + .4)) ** 2)) * R if dy >= 0 else R * (1 + dy / (R + 3.)) ** .75
            for dx in range(-R, R + 1):
                for dz in range(-R, R + 1):
                    d = math.hypot(dx, dz)
                    if w - 1.3 < d <= w + .25 or (dy >= R - 1 and d <= w + .25): s.B(x + dx, y + dy, z + dz, f'{a if int((math.atan2(dz, dx) + 3.1416) / 6.2832 * 12 + .5) % 2 else b}_wool')
        for dx in (-1, 1):
            for dz in (-1, 1): s.F(x + dx, y - R - 5, z + dz, x + dx, y - R - 3, z + dz, 'oak_fence')
        s.F(x - 1, y - R - 6, z - 1, x + 1, y - R - 6, z + 1, 'spruce_planks'); s.B(x, y - R - 5, z, 'campfire[lit=true]')
    def ilha_voadora(s, x, y, z, R, arv=2, casa=False):
        """pedaço de terra no céu com cerejeira e cachoeira"""
        r = s.r; f0 = r.uniform(0, 6)
        for k in range(int(R * 1.25)):
            w = R * (1 - k / (R * 1.25)) ** .7
            for dz in range(-R - 1, R + 2):
                for dx in range(-R - 1, R + 2):
                    if math.hypot(dx, dz) < w * (1 + .16 * math.sin(3 * math.atan2(dz, dx) + f0)): s.B(x + dx, y - k, z + dz, 'grass_block' if k == 0 else 'dirt' if k < 3 else r.choice(['stone', 'stone', 'andesite', 'mossy_cobblestone']))
        for i in range(arv): a = f0 + i * 6.28 / max(1, arv); s.P.append(f'place feature minecraft:cherry {x + int(math.cos(a) * R * .45)} {y + 1} {z + int(math.sin(a) * R * .45)}')
        for _ in range(R * 9): a, c = x + r.randint(-R, R), z + r.randint(-R, R); s.P.append(f'execute if block {a} {y} {c} grass_block if block {a} {y + 1} {c} air run setblock {a} {y + 1} {c} ' + r.choice(['short_grass', 'pink_petals[flower_amount=4]', 'allium', 'dandelion', 'oxeye_daisy']))
        for dx in () if getattr(s, 'jogo', 0) else (0, 1): s.F(x + dx, y, z - int(R * .8), x + dx, y, z - int(R * .2), 'water'); s.B(x + dx, y, z - int(R * .8) - 1, 'water'); s.F(x + dx, y - 17, z - int(R * .8) - 2, x + dx, y, z - int(R * .8) - 2, 'water')       # no jogo a água desceria até o mar e viraria uma coluna
    def cogumelo(s, x, z, h, R, cor='red', y=-60):
        """cogumelo gigante com pintas"""
        s.F(x, y, z, x, y + h, z, 'mushroom_stem'); t = y + h; b = 'red_mushroom_block' if cor == 'red' else 'brown_mushroom_block' if cor == 'brown' else f'{cor}_wool'
        for k, w in enumerate((R, R, R - 1, max(1, R - 2))):
            for dx in range(-w, w + 1):
                for dz in range(-w, w + 1):
                    d = math.hypot(dx, dz)
                    if d < w + .4 and (k > 1 or d > w - 1.2): s.B(x + dx, t - 1 + k, z + dz, 'white_wool' if s.r.random() < .16 else b)
    def farol(s, x, z, h=20, y=-60):
        for k in range(h):
            w = 3 if k < 4 else 2
            for dx in range(-w, w + 1):
                for dz in range(-w, w + 1):
                    if math.hypot(dx, dz) < w + .5: s.B(x + dx, y + k, z + dz, 'red_concrete' if k // 4 % 2 else 'white_concrete')
        s.F(x - 3, y + h, z - 3, x + 3, y + h, z + 3, 'dark_oak_slab'); s.F(x - 1, y + h + 1, z - 1, x + 1, y + h + 2, z + 1, 'glass'); s.B(x, y + h + 1, z, 'glowstone'); s.F(x - 2, y + h + 3, z - 2, x + 2, y + h + 3, z + 2, 'red_concrete'); s.F(x - 1, y + h + 4, z - 1, x + 1, y + h + 4, z + 1, 'red_concrete'); s.B(x, y + h + 5, z, 'lightning_rod')
    def barco(s, x, z, vela='white', y=-61):
        """veleiro pequeno apontando para x"""
        for i in range(-4, 5): w = 1 if abs(i) < 3 else 0; s.F(x + i, y, z - w, x + i, y, z + w, 'spruce_planks'); [s.B(x + i, y + 1, z + k, 'dark_oak_slab') for k in ({-w, w})]
        s.F(x, y + 1, z, x, y + 9, z, 'spruce_fence'); [s.F(x + 1, y + 2 + k, z, x + 1 + max(0, 4 - k * 5 // 8), y + 2 + k, z, f'{vela}_wool') for k in range(7)]; [s.F(x - 1 - max(0, 2 - k // 2), y + 3 + k, z, x - 1, y + 3 + k, z, 'white_wool') for k in range(5)]
    def moinho(s, x, z, h=12):
        for k in range(h): w = 3 if k < 5 else 2; s.F(x - w, -60 + k, z - w, x + w, -60 + k, z + w, 'cobblestone' if k < 2 else 'white_terracotta' if k < h - 1 else 'dark_oak_planks')
        for i in range(3): s.F(x - 3 + i, -60 + h + i, z - 3 + i, x + 3 - i, -60 + h + i, z + 3 - i, 'mangrove_planks')
        s.B(x, -60, z - 3, 'spruce_door[facing=south,half=lower]'); s.B(x, -59, z - 3, 'spruce_door[facing=south,half=upper]'); y = -60 + h - 2; s.F(x, y, z - 4, x, y, z - 3, 'dark_oak_log[axis=z]')
        for k in range(1, 9):
            for a, b, c, d in ((1, 1, -1, 1), (-1, 1, -1, -1), (-1, -1, 1, -1), (1, -1, 1, 1)): s.B(x + a * k, y + b * k, z - 4, 'dark_oak_planks'); k > 1 and s.F(x + a * k + (c if c == -a else 0), y + b * k, z - 4, x + a * k + (c if c == -a else 0), y + b * k, z - 4, 'white_wool')
    def barraca(s, x, z, cor):
        for a in (x, x + 4):
            for c in (z, z + 2): s.F(a, -60, c, a, -58, c, 'oak_fence')
        for i in range(5): s.F(x + i, -57, z - 1, x + i, -57, z + 3, f"{cor if i % 2 == 0 else 'white'}_wool")
        s.F(x + 1, -60, z, x + 3, -60, z, 'barrel[facing=up]'); [s.B(x + 1 + i, -59, z, b) for i, b in enumerate(('cake', 'potted_poppy', 'melon'))]; s.B(x + 2, -58, z + 1, 'lantern[hanging=true]')
    def horta(s, x, z, l, p):
        s.F(x - 1, -60, z - 1, x + l + 1, -60, z + p + 1, 'oak_fence'); s.F(x, -60, z, x + l, -60, z + p, 'air')
        for i in range(l + 1): s.F(x + i, -61, z, x + i, -61, z + p, 'water' if i % 5 == 4 else 'farmland[moisture=7]'); i % 5 != 4 and s.F(x + i, -60, z, x + i, -60, z + p, ('wheat[age=7]', 'carrots[age=7]', 'beetroots[age=3]', 'wheat[age=7]')[i // 5 % 4])
    def fim(s): return s.P + ['gamemode spectator @a', 'kill @e[type=item]']
