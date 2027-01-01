"""O colégio da minissérie: uniformes, a Luna, a professora e os cenários (pátio, biblioteca, refeitório, corredor e sala de aula).
Móveis são blocos em miniatura do próprio jogo (block_display) e o giz é texto do jogo (text_display)."""
import math, json, random
from PIL import Image
import bonecos
from bonecos import hexa, Tela, colar, corado, gota_desenhada
from brilhante import praiana
# ---------------------------------------------------------------- roupas
def base64_(skin):
    im = Image.open(skin).convert('RGBA'); q = im.resize((64, 64 * im.height // im.width), 0) if im.width != 64 else im; b = Image.new('RGBA', (64, 64)); b.paste(q, (0, 0))
    if q.height == 32: b.paste(q.crop((0, 16, 16, 32)), (16, 48)); b.paste(q.crop((40, 16, 56, 32)), (32, 48))
    return b
def dobro(skin):
    """qualquer skin em 128x128, já com os dois braços e as duas pernas"""
    im = Image.open(skin).convert('RGBA')
    return im if im.size == (128, 128) else base64_(skin).resize((128, 128), 0)
CABELOS = dict(shed=lambda c: min(c[:3]) > 158 and c[2] >= c[0] - 2, branco=lambda c: min(c[:3]) > 168 and max(c[:3]) - min(c[:3]) < 16, palido=lambda c: c[0] > 236 and c[0] - c[2] > 5, escuro=lambda c: sum(c[:3]) < 330 and not (c[1] > c[0] + 14 and c[1] > c[2] + 4), azul=lambda c: c[2] > c[0] + 62 and c[2] > 120, bege=lambda c: 8 < c[0] - c[2] < 60 and 110 < c[0] < 246 and abs(c[0] - c[1]) < 30, preto_rosa=lambda c: sum(c[:3]) < 270 or c[0] > c[1] + 55, claro=lambda c: c[0] > 120 and 3 < c[0] - c[2] < 40 and abs(c[0] - c[1]) < 26)
def uniforme(skin, saida, menina, pele, casaco='#26345f', baixo=None, gravata='#c22f3c', cabelo='escuro', prof=False, so_cima=False, desce=(), completa=False):
    """uniforme do colégio em alta definição (128x128): casaco com lapela, brasão e botões dourados; menino de gravata listrada, cinto e calça vincada; menina de laço, saia xadrez de prega,
    meia comprida e sapato. Rosto e cabelo da skin ficam. cabelo = que cor é o cabelo que cai por cima do casaco (CABELOS); so_cima = na frente, só pega o da segunda camada;
    desce = ('bracos', 'pernas') quando o cabelo cai também por ali; completa = preenche nas costas o cabelo que a skin original escondia (asa, capuz)"""
    b = dobro(skin); B = b.copy(); r = random.Random(5); T = lambda c, f=1., v=.025: bonecos.tom(hexa(c) if isinstance(c, str) else c, f * (1 + r.uniform(-v, v))); baixo = baixo or ('#7d2536' if menina else '#474d63')
    fino = B.crop((108, 40, 112, 64)).getextrema()[3][1] == 0; mao = 6 if fino else 8; OURO, BR = '#e9c45c', '#f6f6fa'
    def face(u, v, w, h, f):
        for x in range(w):
            for y in range(h): b.putpixel((u + x, v + y), f(x, y))
    # ---- braços: ombreira, vinco, duas listras douradas, punho com botão e mão
    def manga(l, w):
        def f(x, y):
            borda = .84 if x in (0, w - 1) else 1.0
            if y < 18: return T(OURO, .95) if y in (14, 16) and not prof else T(casaco, borda * (1.16 if y < 2 else .80 if y == 2 else 1.08 if x == w // 2 and l == 'frente' else 1.0 - .008 * y))
            if y < 20: return T(OURO) if l == 'dir' and x == w // 2 and y == 18 else T(BR, .90 if y == 19 else 1, .01)
            return T(pele, .90 if y == 23 or (y > 21 and x % 3 == 2 and l == 'frente') else 1, .012)
        return f
    for u, v in ((80, 32), (64, 96)):
        X = u; [face(u + o, v + 8, w, 24, manga(l, w)) for l, o, w in (('dir', 0, 8), ('frente', 8, mao), ('esq', 8 + mao, 8), ('tras', 16 + mao, mao))]; face(u + 8, v, mao, 8, lambda x, y: T(casaco, 1.14)); face(u + 8 + mao, v, mao, 8, lambda x, y: T(pele, .92))
    # ---- pernas
    def perna(l, w):
        def f(x, y):
            borda = .82 if x in (0, w - 1) else 1
            if menina:
                if y < 14:
                    if prof: return T(baixo, .86 if x % 4 == 3 else 1)
                    if y == 13: return T(baixo, .62)
                    k = .74 if x % 4 == 3 else 1.14 if x % 4 == 0 else 1.0; return T('#e9d9c0' if y == 11 else '#d98a96' if (y in (3, 7) or x % 8 == 5) and not (y in (3, 7) and x % 8 == 5) else '#f0c9cf' if y in (3, 7) else baixo, k)
                if y < 21: return T('#f1f1f6' if y in (15, 17) and not prof else '#1f2238', borda * (1.12 if x == 3 else 1))
                return T('#f3efe6' if y == 23 else '#8a5236' if y == 21 and 2 < x < 6 and l == 'frente' else '#4a2a20', borda)
            if y < 20: return T(baixo, borda * (1.18 if x in (3, 4) and l in ('frente', 'tras') else .84 if y == 19 else .88 if x == 4 and l in ('dir', 'esq') else 1))
            return T('#f0f0f2' if y == 23 else '#3a3844' if y == 21 and 1 < x < 6 and l == 'frente' else '#17161c', borda)
        return f
    for u, v in ((0, 32), (32, 96)): [face(u + o, v + 8, 8, 24, perna(l, 8)) for l, o in (('dir', 0), ('frente', 8), ('esq', 16), ('tras', 24))]; face(u + 8, v, 8, 8, lambda x, y: T(baixo)); face(u + 16, v, 8, 8, lambda x, y: T('#2a1a16'))
    # ---- tronco
    def frente(x, y):
        d = abs(x - 7.5); V = 5.6 - y * .36; borda = .84 if x in (0, 15) else 1
        if not prof and menina and 1 <= y <= 9:                                   # laço
            if d < 1.6 and 2 <= y <= 5: return T(gravata, .78)
            if d < 6 and abs(y - 3.5) < .7 + d * .42 and y < 7: return T(gravata, 1.22 if y <= 2 else .92 if d > 5 else 1.05)
            if 6 <= y <= 9 and 1 <= d <= 1 + (y - 5) * .7: return T(gravata, .9)
        if not menina and y < 15 and d < (2 if y < 3 else .8 + min(1.3, (y - 2) * .16)): return T('#e8c86a' if y > 3 and (x + y) % 5 == 0 else gravata, .82 if y < 3 else 1.05 if x < 8 else .92)
        if y < 15 and d < V: return T(BR, .86 if y < 3 and abs(d - (1.5 + y)) < .6 else .95 if x % 4 == 0 else 1, .008)
        if y < 16 and d < V + 2.2: return T(casaco, 1.34 if d < V + 1.1 else 1.20 if y % 7 else .8)     # lapela
        if y >= 15 and x in (7, 8): return T(OURO) if x == 8 and y in (17, 20) else T(casaco, .72 if x == 7 else 1)
        if not prof and 11 <= x <= 13 and 9 <= y <= 12: return T('#c22f3c' if x == 12 and y in (10, 11) else OURO)            # brasão
        if y == 17 and (2 <= x <= 5 or 10 <= x <= 13): return T(casaco, .66)
        if y >= 22 and not menina: return T(OURO if x in (7, 8) else '#1c1a20')
        return T(casaco, borda * (.84 if y >= 22 else 1.04 - .006 * y))
    def tras(x, y): return T(BR if y == 0 else casaco, .74 if x == 8 and y > 3 else .86 if x in (0, 15) or y >= 22 else 1.25 if y in (1, 2) else 1)
    face(40, 40, 16, 24, frente); face(64, 40, 16, 24, tras); [face(o, 40, 8, 24, lambda x, y: T(casaco, .84 if y >= 22 or x in (0, 7) else 1)) for o in (32, 56)]; face(40, 32, 16, 8, lambda x, y: T(casaco, 1.14)); face(56, 32, 16, 8, lambda x, y: T(baixo))
    b.paste((0, 0, 0, 0), (32, 64, 80, 96))
    for u, v in ((80, 64), (96, 96), (0, 64), (0, 96)): b.paste((0, 0, 0, 0), (u, v, u + 32, v + 32))
    if cabelo:                                  # o cabelo comprido cai inteiro por cima do casaco, de menina ou de menino
        ok = CABELOS[cabelo]
        for x in range(48):
            for y in range(24):
                c, d = B.getpixel((32 + x, 72 + y)), B.getpixel((32 + x, 40 + y)); f = 8 <= x < 24; q = c if c[3] and ok(c) else d if not (so_cima and f) and d[3] and ok(d) and not (f and 12 <= x <= 19 and y < 12) else None
                if q: b.putpixel((32 + x, 72 + y), q)
        if completa:
            todo = [c for c in (B.getpixel((32 + x, v + y)) for x in range(34, 46) for v in (40, 72) for y in range(24)) if c[3] and ok(c)]
            for x in range(32, 48):
                L = [b.getpixel((32 + x, 72 + y)) for y in range(24)] + [B.getpixel((32 + x, 16 + y)) for y in range(8, 16)]; L = [c for c in L if c[3] and ok(c)] or todo[x::16][:9]; fim = 19 + (x * 5 % 4) - (3 if x in (32, 47) else 0)
                for y in range(fim):
                    if not b.getpixel((32 + x, 72 + y))[3]: b.putpixel((32 + x, 72 + y), bonecos.tom(L[(y // 3 + x) % len(L)], 1.03 - .008 * y))
        for q, P in dict(bracos=((80, 32, 80, 64), (64, 96, 96, 96)), pernas=((0, 32, 0, 64), (32, 96, 0, 96))).items():
            if q in desce:
                for u, v, u2, v2 in P:
                    for x in range(32):
                        for y in range(8, 32):
                            c, d = B.getpixel((u2 + x, v2 + y)), B.getpixel((u + x, v + y)); c = c if c[3] and ok(c) else d if d[3] and ok(d) else None; c and b.putpixel((u2 + x, v2 + y), c)
    for x in range(20, 28):                     # sem boca
        for y in (29, 30, 31):
            c, v = b.getpixel((x, y)), b.getpixel((19, 30)); c[0] > c[1] + 40 and v[3] and v[0] > 150 and sum(c[:3]) < sum(v[:3]) - 60 and b.putpixel((x, y), v)
    b.save(saida); return saida
def olho_aberto(arq):
    """redesenha o olho da vilã (na skin ele é quase fechado): cílio, branco dos lados e íris rosa alta com brilho, igual ao das outras personagens"""
    b = Image.open(arq); P = '#fdf3f5'; C = '#2c1222'; L = {}
    for y in range(9, 15):
        for x in range(1, 7): L[x, y] = P
    for x in (2, 3, 4, 5): L[x, 10] = C
    L[1, 10] = L[1, 11] = C; L.update({(2, 11): '#f0dfe6', (3, 11): '#ffffff', (4, 11): '#8f1048', (5, 11): '#f0dfe6', (2, 12): '#ffffff', (3, 12): '#c81e62', (4, 12): '#a8154f', (5, 12): '#ffffff', (2, 13): '#ffffff', (3, 13): '#ff7fb2', (4, 13): '#f2558f', (5, 13): '#ffffff', (3, 14): '#f9ccd9', (4, 14): '#f9ccd9'})
    for (x, y), c in L.items():
        for lado, X in ((0, x), (1, 15 - x)):
            c2 = {(3, 11): '#8f1048', (4, 11): '#ffffff', (3, 13): '#f2558f', (4, 13): '#ff7fb2', (3, 12): '#a8154f', (4, 12): '#c81e62'}.get((x, y), c) if lado else c       # o brilho fica do mesmo lado nos dois olhos
            b.putpixel((16 + X, 16 + y), hexa(c2)); o = b.getpixel((80 + X, 16 + y)); o[3] and (y >= 11 or sum(o[:3]) > 200) and b.putpixel((80 + X, 16 + y), (0, 0, 0, 0))
    for x in range(6, 10): b.putpixel((16 + x, 29), hexa(P)); b.getpixel((80 + x, 29))[3] and b.putpixel((80 + x, 29), (0, 0, 0, 0))
    for x in range(64, 128):                    # tiara e fitas: gruda no cabelo, senão parecem tracinhos flutuando em volta da cabeça
        for y in range(32):
            c = b.getpixel((x, y))
            if c[3] and min(c[:3]) > 185 and not (80 <= x < 96 and y >= 16): b.putpixel((x - 64, y), c); b.putpixel((x, y), (0, 0, 0, 0))
    b.save(arq); return arq
def em_hd(p, nome, skin):
    """põe a skin em alta definição na textura do boneco (a textura inteira dobra de tamanho)"""
    a = p / f'{nome}.png'; t = Image.open(a).convert('RGBA'); t = t.resize((256, 512), 0) if t.width == 128 else t; t.paste(dobro(skin), (0, 0)); t.save(a)
def recolore(skin, saida, claro, escuro, ponta=None, olho=None, pele=None):
    """mesmo desenho da skin da Mel com outro cabelo, outro olho e outra pele: vira outra pessoa"""
    b = base64_(skin); h = lambda c: hexa(c)[:3]; C, E = h(claro), h(escuro); P = h(pele) if pele else None
    for x in range(64):
        for y in range(64):
            c = b.getpixel((x, y))
            if not c[3]: continue
            m = sum(c[:3]) / 3; cab = m < 96
            if cab:
                u = min(1, max(0, (m - 26) / 52)); q = tuple(int(a + (z - a) * u) for a, z in zip(E, C))
                if ponta and (16 <= x < 40) and (y >= 40 or 16 <= y < 32 and y >= 25): q = tuple(int(a * .45 + z * .55) for a, z in zip(q, h(ponta)))
                b.putpixel((x, y), q + (255,))
            elif P and y < 16: b.putpixel((x, y), tuple(min(255, int(v * (.82 + .18 * m / 180))) for v in P) + (255,))
    if olho:
        for x, y, c in ((9, 13, '#ffffff'), (10, 13, olho[1]), (13, 13, olho[1]), (14, 13, '#ffffff'), (9, 14, '#ffffff'), (10, 14, olho[0]), (13, 14, olho[0]), (14, 14, '#ffffff')): b.putpixel((x, y), hexa(c)); b.putpixel((x + 32, y), (0, 0, 0, 0))
    b.save(saida); return saida
def boneca(p, skin, nome, pele='#b9a494', risco='#281812', extras=None, semente=43, olho=3, boca=None):
    """personagem do estilo brilhante, sem boca: piscada, corado e gota. extras(t) põe peças a mais (maria-chiquinha, óculos...)"""
    t = Tela(semente); t.im.paste(dobro(skin).resize((64, 64), 0), (0, 0))
    for n, x in (('fechD', -3), ('fechE', 1)): t.peca(n, 'cabeca', pele, (0, 0, -.02), (2, olho, 1), (x, -4, -4), infla=.012); t.peca('lin' + n[-1], n, risco, (0, (olho - 1) / 2, -.05), (2, 1, 1), infla=.014); t.peca('pon' + n[-1], n, risco, (-.35 if x < 0 else 1.35, (olho - 1) / 2 + .6, -.05), (1, 1, 1), infla=-.16)
    if boca: t.peca('boca', 'cabeca', boca, (-1, 0, -.05), (2, 1, 1), (0, -1, -4), infla=-.02)
    if extras: extras(t)
    b = dobro(skin); v = t.salvar(p, nome); em_hd(p, nome, skin); v['fino'] = b.crop((108, 40, 112, 64)).getextrema()[3][1] == 0; corado(p, 'corado.png'); corado(p, 'corado_a.png', 1.0, 1); gota_desenhada(p, 'gota.png')
    colar(v, 'corF', 'corado.png', -3.4, -2.3, 6.8, 2.3, -4.1); colar(v, 'corA', 'corado_a.png', -3.4, -1.5, 6.8, 1.5, -4.1); colar(v, 'gota', 'gota.png', 2.3, -7.2, 1.35, 1.95, -4.62); return v
def luna_extras(t):
    """quando ela 'desliga', a íris perde o brilho e fica vermelho-escura; o resto do olho continua igual"""
    for n, x in (('vazD', -2.5), ('vazE', 1.5)): t.peca(n, 'cabeca', '#6d0a20', (0, 0, -.03), (1, 1.5, 1), (x, -2.5, -4), infla=.01); t.peca(n + 'l', n, '#35030f', (.0, .0, -.02), (1, .6, 1), infla=.004)
def vulto(p, skin, nome='vulto'):
    """a personagem inteira em preto: serve de sombra na parede, com o corpo, o cabelo e o braço de verdade"""
    im = dobro(skin).convert('RGBA'); a = im.split()[3]; o = Image.new('RGBA', im.size, (5, 1, 5, 255)); o.putalpha(a.point(lambda q: 255 if q > 20 else 0)); q = p / f'{nome}_skin.png'; o.save(q)
    def extras(t):
        t.peca('saia', 'corpo', '#050105', (-5.6, 10.5, -3), (11.2, 4, 6), infla=0); t.peca('saia2', 'corpo', '#050105', (-4.7, 8, -2.6), (9.4, 3, 5.2), infla=0)
        for n, x in (('D', -5.2), ('E', 3.6)): t.peca('mecha' + n, 'cabeca', '#050105', (x, -6, -1), (1.6, 10, 2), infla=0)          # cabelo comprido dos dois lados do rosto
        for n, x in (('F', -4.7), ('G', 3.5)): t.peca('mecha' + n, 'cabeca', '#050105', (x, 3.5, -1), (1.2, 3, 2), infla=0)
    v = boneca(p, q, nome, '#050105', '#050105', extras, 77); v['luz'] = 0; v['apagado'] = True; return v
def cozinheiro_extras(t):
    """chapéu de cozinheiro e avental"""
    t.peca('aba', 'cabeca', '#f4f4f6', (-4, -2, -4), (8, 2, 8), (0, -7.6, 0), infla=.35); t.peca('copa', 'cabeca', '#ffffff', (-4, -5, -4), (8, 5, 8), (0, -9.6, 0), infla=.75); t.peca('avental', 'corpo', '#ffffff', (-3.5, 2, -2.6), (7, 10, 1), infla=-.1); t.peca('bolso', 'avental', '#d9574a', (-2, 6, -2.9), (4, 3, 1), infla=-.2)
def prof_extras(t):
    """coque e óculos"""
    t.peca('coque', 'cabeca', '#6b625c', (-2, -2, -1), (4, 4, 3), (0, -7.4, 4), infla=.1)
    for x in (-3.2, .4): [t.peca(f'oc{x}{i}', 'cabeca', '#1c1a20', d, w, (x, -3.4, -4.6), infla=-.36) for i, (d, w) in enumerate((((0, -.4, 0), (3, 1, 1)), ((0, 2.0, 0), (3, 1, 1)), ((-.35, -.4, 0), (1, 3, 1)), ((2.2, -.4, 0), (1, 3, 1))))]
# ---------------------------------------------------------------- móveis em miniatura
class Movel:
    def __init__(s, m): s.m = m; s.n = 0
    def cubo(s, x, y, z, sx, sy, sz, bloco, giro=0, luz=None):
        """caixa de bloco do jogo com o pé no ponto (x, y, z); y conta do chão"""
        a = math.radians(giro); c, d = math.cos(a), math.sin(a); tx, tz = -sx / 2, -sz / 2; X, Z = tx * c + tz * d, -tx * d + tz * c; q = f'[0f,{math.sin(a / 2):.4f}f,0f,{math.cos(a / 2):.4f}f]'; n, _, pr = bloco.partition('[')
        pr = ',Properties:{' + ','.join(f'{k}:"{v}"' for k, v in (w.split('=') for w in pr[:-1].split(','))) + '}' if pr else ''; br = f',brightness:{{sky:{luz},block:{luz}}}' if luz is not None else ''
        s.m.P.append(f'summon block_display {x:.3f} {-60 + y:.3f} {z:.3f} {{block_state:{{Name:"minecraft:{n}"{pr}}}{br},transformation:{{left_rotation:{q},right_rotation:[0f,0f,0f,1f],translation:[{X:.3f}f,0f,{Z:.3f}f],scale:[{sx:.3f}f,{sy:.3f}f,{sz:.3f}f]}}}}'); s.n += 1
    def texto(s, x, y, z, t, tam=1., cor='white', giro=180, negrito=False, luz=15):
        j = json.dumps(dict(text=t, color=cor, bold=negrito), ensure_ascii=False).replace("'", "\\'"); s.m.P.append(f"summon text_display {x:.3f} {-60 + y:.3f} {z:.3f} {{text:'{j}',background:0,billboard:\"fixed\",alignment:\"center\",line_width:400,brightness:{{sky:{luz},block:{luz}}},Rotation:[{giro}f,0f],transformation:{{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[{tam}f,{tam}f,{tam}f]}}}}"); s.n += 1
    def cadeira(s, x, z, cor='light_blue_concrete', giro=0):
        a = math.radians(giro); g = lambda u, v: (x + u * math.cos(a) + v * math.sin(a), z - u * math.sin(a) + v * math.cos(a)); s.cubo(x, .27, z, .50, .06, .50, cor, giro); X, Z = g(0, -.27); s.cubo(X, .48, Z, .50, .42, .05, cor, giro)
        for u in (-.20, .20):
            for v in (-.20, .20): X, Z = g(u, v); s.cubo(X, 0, Z, .045, .28, .045, 'iron_block', giro)
            X, Z = g(u, -.27); s.cubo(X, .28, Z, .045, .26, .045, 'iron_block', giro)
    def carteira(s, x, z, cor='light_blue_concrete', caderno='blue_concrete', r=random):
        """carteira de aluno virada para +z; quem senta fica em (x, z)"""
        s.cadeira(x, z, cor); w = z + .78; s.cubo(x, .66, w, 1.10, .06, .62, 'birch_planks'); s.cubo(x, .645, w, 1.13, .03, .65, 'gray_concrete'); s.cubo(x, .50, w + .05, .92, .02, .46, 'light_gray_concrete')
        for u in (-.50, .50):
            for v in (-.26, .26): s.cubo(x + u, 0, w + v, .05, .65, .05, 'iron_block')
            s.cubo(x + u, .14, w, .04, .04, .5, 'iron_block')
        if caderno:
            g = r.uniform(-14, 14); s.cubo(x - .06, .72, w - .06, .38, .018, .28, caderno, g); s.cubo(x - .06, .738, w - .06, .35, .012, .26, 'white_concrete', g); s.cubo(x + .30, .72, w + .02, .022, .022, .24, 'yellow_concrete', g + 30); s.cubo(x + .42, .72, w + .14, .10, .10, .10, r.choice(('red_concrete', 'lime_concrete', 'orange_concrete')), 20)
    def livros(s, x, y, z, n, r, giro=0):
        for i in range(n): a = math.radians(giro); h = r.uniform(.20, .30); s.cubo(x + math.cos(a) * i * .062, y, z - math.sin(a) * i * .062, .052, h, .20, r.choice(('red', 'blue', 'green', 'yellow', 'purple', 'brown', 'cyan')) + '_concrete', giro)
# ---------------------------------------------------------------- ambientes
def caixa(m, x0, x1, z0, z1, h, parede, rodape, piso, teto='smooth_quartz', claro=True):
    """sala fechada: piso, rodapé de madeira, parede, sanca e teto"""
    F = m.F; F(x0 - 1, -61, z0 - 1, x1 + 1, -61, z1 + 1, 'smooth_stone'); F(x0 - 1, -60, z0 - 1, x1 + 1, -60 + h, z1 + 1, parede); F(x0 - 1, -60, z0 - 1, x1 + 1, -60, z1 + 1, rodape); F(x0 - 1, -60 + h, z0 - 1, x1 + 1, -60 + h, z1 + 1, teto); F(x0, -60, z0, x1, -61 + h, z1, 'air')
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1): m.B(x, -61, z, piso[(x + z) % len(piso)])
    if claro: m.luzes = getattr(m, 'luzes', []) + [f'execute if block {x} -57 {z} air run setblock {x} -57 {z} light[level=15]' for x in range(x0 + 1, x1 + 1, 3) for z in range(z0 + 1, z1 + 1, 3)]          # claridade geral, invisível
def janelas(m, x, zs, y0=-59, h=3, larg=3, vidro='glass', moldura='smooth_quartz'):
    for z in zs: m.F(x, y0 - 1, z - 1, x, y0 + h, z + larg, moldura); m.F(x, y0, z, x, y0 + h - 1, z + larg - 1, vidro)
def sala_de_aula(m, mo, cx, cz, dia=1):
    r = random.Random(30 + dia); F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto; x0, x1, z0, z1 = cx - 7, cx + 7, cz - 7, cz + 7
    caixa(m, x0, x1, z0, z1, 5, 'white_concrete', 'stripped_dark_oak_wood', ('polished_diorite', 'smooth_quartz')); janelas(m, x1 + 1, (cz - 6, cz - 1, cz + 4))
    for z in (cz - 7, cz - 2, cz + 3, cz + 7): F(x1 + 1, -60, z, x1 + 1, -56, z, 'stripped_dark_oak_log')
    for z in (cz - 4, cz, cz + 4):               # luminárias compridas
        for x in (cx - 4, cx + 4): F(x - 1, -55, z, x + 1, -55, z, 'sea_lantern')
    for z in (cz - 6, cz - 1, cz + 4):           # cortinas presas dos lados
        for w in (-.15, 2.95): cu(x1 + .86, .95, z + w + .1, .10, 2.9, .5, 'light_blue_wool')
        cu(x1 + .84, 3.92, z + 1.5, .08, .08, 4.0, 'dark_oak_planks')
    # quadro-negro com moldura, giz e apagador
    zq = z1 + .94; cu(cx, 1.05, zq, 8.3, 2.5, .10, 'stripped_dark_oak_wood'); cu(cx, 1.15, zq - .06, 8.0, 2.3, .06, 'green_terracotta'); cu(cx, 1.02, zq - .16, 8.3, .06, .22, 'dark_oak_planks')
    for i, c in enumerate(('white', 'yellow', 'pink', 'light_blue')): cu(cx + 2.2 + i * .22, 1.08, zq - .18, .14, .04, .04, c + '_concrete', 12 * i)
    cu(cx - 2.6, 1.08, zq - .18, .30, .10, .14, 'black_wool'); g = zq - .10
    if dia == 1:
        tx(cx, 2.65, g, 'BEM-VINDO, NOVATO!', 2.0, '#fffbe8', negrito=True); tx(cx + 2.2, 1.95, g, 'Português', 1.15, '#ffe27a'); tx(cx + 2.2, 1.55, g, '"nós vai" = ERRADO', .85, '#f4f4f4'); tx(cx - 2.2, 1.95, g, '2 + 2 = 4', 1.15, '#a8e6ff'); tx(cx - 2.2, 1.55, g, '(confere)', .85, '#f4f4f4')
    elif dia == 4:
        tx(cx, 2.65, g, 'NINGUÉM ANDA SOZINHO', 1.7, '#fffbe8', negrito=True); tx(cx, 1.95, g, 'Juca: faltou 2 dias', 1.2, '#ff9db0')
    elif dia == 3:
        tx(cx, 2.65, g, 'PROVA SURPRESA', 1.9, '#fffbe8', negrito=True); tx(cx + 2.1, 1.95, g, 'tema: ecologia', 1.1, '#ffe27a'); tx(cx - 2.1, 1.95, g, 'faltou: Juca', 1.1, '#ff9db0')
    else:
        tx(cx, 2.65, g, 'ALUNOS QUE MUDARAM DE ESCOLA', 1.35, '#fffbe8', negrito=True); tx(cx, 2.05, g, 'Nina e Íris', 1.7, '#ff9db0'); tx(cx, 1.45, g, '(no mesmo dia, que coincidência)', .95, '#f4f4f4')
    tx(cx - 5.7, 3.0, zq - .06, 'SILÊNCIO', .9, '#2b3560', negrito=True); cu(cx - 5.7, 2.9, zq, 1.7, .5, .06, 'yellow_concrete')
    # relógio de parede e caixa de som
    cu(cx, 3.95, zq, .72, .72, .08, 'dark_oak_planks'); cu(cx, 4.01, zq - .05, .60, .60, .06, 'white_concrete', luz=13); cu(cx, 4.30, zq - .10, .05, .24, .03, 'black_concrete'); cu(cx - .09, 4.29, zq - .10, .20, .05, .03, 'black_concrete'); cu(cx + 3.4, 3.95, zq, .6, .5, .2, 'gray_concrete')
    # mesa da professora
    px, pz = cx + 3.6, cz + 4.9; cu(px, .78, pz, 2.2, .08, .9, 'stripped_dark_oak_wood'); cu(px, 0, pz - .36, 2.0, .78, .06, 'dark_oak_planks'); [cu(px + u, 0, pz + .1, .08, .78, .8, 'dark_oak_planks') for u in (-1.0, 1.0)]
    mo.livros(px + .55, .86, pz + .1, 7, r, 0); cu(px - .5, .86, pz, .5, .02, .36, 'white_concrete', 10); cu(px - .5, .88, pz, .03, .03, .3, 'red_concrete', 40); cu(px - .95, .86, pz + .15, .16, .16, .16, 'red_concrete', 20); cu(px - .95, 1.02, pz + .15, .03, .07, .03, 'dark_oak_planks'); cu(px + .1, .86, pz + .2, .26, .05, .26, 'dark_oak_planks'); cu(px + .1, .95, pz + .2, .26, .26, .26, 'blue_glazed_terracotta', 35)
    # lado da porta: estante baixa, plantas, mural e porta
    for z in range(cz - 6, cz + 1): B(x0, -60, z, 'chiseled_bookshelf[facing=east,slot_0_occupied=true,slot_1_occupied=true,slot_2_occupied=%s,slot_3_occupied=true,slot_4_occupied=%s,slot_5_occupied=true]' % (r.choice(('true', 'false')), r.choice(('true', 'false'))))
    for i, z in enumerate((cz - 6, cz - 3, cz)): B(x0, -59, z, ('potted_fern', 'potted_azalea_bush', 'potted_blue_orchid')[i])
    mo.livros(x0 + .35, 1.0, cz - 4.2, 6, r, 90); cu(x0 + .5, 1.0, cz - 1.4, .5, .06, .5, 'dark_oak_planks'); cu(x0 + .5, 1.06, cz - 1.4, .42, .42, .42, 'light_blue_glazed_terracotta', 30)
    cu(x0 + .06, 1.55, cz - 2.6, .08, 1.7, 3.6, 'stripped_spruce_wood'); cu(x0 + .11, 1.65, cz - 2.6, .04, 1.5, 3.4, 'orange_terracotta')
    for i in range(9): cu(x0 + .15, 1.75 + r.uniform(0, .75), cz - 4.0 + i * .36, .02, .42, .30, r.choice(('white', 'yellow', 'pink', 'light_blue', 'lime')) + '_concrete', 0)
    tx(x0 + .19, 3.0, cz - 2.6, 'MURAL', .9, '#fff3c4', 270, True)
    dz = cz + 4; F(x0 - 1, -60, dz, x0 - 1, -58, dz + 1, 'air'); [F(x0 - 1, -60, z, x0 - 1, -57, z, 'stripped_dark_oak_log') for z in (dz - 1, dz + 2)]; F(x0 - 1, -57, dz - 1, x0 - 1, -57, dz + 2, 'stripped_dark_oak_wood'); F(x0 - 5, -61, dz - 5, x0 - 2, -61, dz + 6, 'polished_diorite'); F(x0 - 6, -60, dz - 6, x0 - 2, -56, dz + 7, 'air'); F(x0 - 6, -60, dz - 6, x0 - 6, -56, dz + 7, 'light_blue_terracotta'); F(x0 - 6, -56, dz - 6, x0 - 2, -56, dz + 7, 'smooth_quartz'); [F(x0 - 6, -60, z, x0 - 2, -56, z, 'white_concrete') for z in (dz - 6, dz + 7)]; F(x0 - 4, -56, dz - 3, x0 - 4, -56, dz + 4, 'sea_lantern')
    # fundo da sala: armários e cabideiro com mochilas
    for i in range(14): cu(x0 + .5 + i, 0, z0 + .28, .94, 1.9, .5, ('light_blue_concrete', 'cyan_concrete')[i % 2]); cu(x0 + .5 + i, 1.35, z0 + .54, .5, .05, .02, 'gray_concrete'); cu(x0 + .5 + i, 1.48, z0 + .54, .5, .05, .02, 'gray_concrete'); cu(x0 + .82 + i, .9, z0 + .55, .07, .18, .04, 'iron_block')
    for i, c in enumerate(('red', 'purple', 'lime', 'orange')): cu(cx - 5 + i * 2.6, 1.9, z0 + .3, .55, .6, .4, c + '_wool'); cu(cx - 5 + i * 2.6, 1.98, z0 + .52, .38, .28, .12, c + '_concrete')
    C = (-4.8, -1.6, 1.6, 4.8); L = (-4.2, -1.6, 1.0)
    for i, x in enumerate(C):
        for k, z in enumerate(L): mo.carteira(cx + x, cz + z, ('light_blue_concrete', 'orange_concrete', 'lime_concrete')[(i + k) % 3], None if (i, k) == (1, 1) and dia == 2 else r.choice(('blue', 'red', 'green', 'purple')) + '_concrete', r)
    return dict(C=C, L=L, porta=(x0 - 1, dz + 1))
def patio(m, mo):
    """portão e fachada do colégio; o Shed chega andando para +z"""
    r = m.r; F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto
    for a in range(-40, 41):                    # caminho de pedra e poças
        for z in range(-16, 24):
            if abs(a - .5) < 4: B(a, -61, z, r.choice(('polished_andesite', 'polished_andesite', 'stone_bricks', 'andesite')))
            elif abs(a - .5) < 5: B(a, -61, z, 'polished_deepslate')
    # prédio
    zf = 24; F(-20, -60, zf, 21, -46, zf + 10, 'bricks'); F(-20, -60, zf, 21, -60, zf, 'polished_deepslate'); [F(-20, y, zf - 1, 21, y, zf - 1, 'smooth_quartz_slab[type=top]') for y in (-55, -50)]; F(-21, -45, zf - 1, 22, -45, zf + 11, 'smooth_quartz'); F(-19, -44, zf + 1, 20, -43, zf + 9, 'dark_prismarine')
    for x in (-20, -14, -8, 9, 15, 21): F(x, -60, zf - 1, x, -46, zf - 1, 'quartz_pillar')
    for y in (-59, -54, -49):
        for x in list(range(-18, -8, 3)) + list(range(11, 21, 3)):
            if x not in (-14, -8, 9, 15): F(x, y, zf, x + 1, y + 2, zf, 'light_blue_stained_glass'); F(x, y, zf + 1, x + 1, y + 2, zf + 1, 'pearlescent_froglight' if r.random() < .4 else 'white_wool'); F(x, y - 1, zf - 1, x + 1, y - 1, zf - 1, 'smooth_quartz_slab[type=top]'); B(x, y, zf - 1, r.choice(('potted_red_tulip', 'potted_allium', 'potted_fern'))) if y > -59 else None
    F(-7, -60, zf - 2, 8, -42, zf, 'smooth_quartz'); F(-5, -53, zf - 2, 6, -47, zf - 2, 'light_blue_stained_glass'); [F(x, -53, zf - 2, x, -47, zf - 2, 'quartz_pillar') for x in (-2, 3)]; F(-5, -50, zf - 2, 6, -50, zf - 2, 'smooth_quartz')      # torre da entrada
    F(-3, -60, zf - 2, 4, -56, zf - 2, 'air'); F(-3, -60, zf - 1, 4, -56, zf - 1, 'glass'); F(-3, -60, zf, 4, -56, zf, 'pearlescent_froglight'); [F(x, -60, zf - 1, x, -56, zf - 1, 'stripped_dark_oak_log') for x in (-3, 0, 1, 4)]; F(-5, -55, zf - 4, 6, -55, zf - 3, 'smooth_quartz_slab[type=top]'); [F(x, -60, zf - 4, x, -56, zf - 4, 'quartz_pillar') for x in (-5, 6)]
    cu(.5, 14.6, zf - 2.2, 3.4, 3.4, .3, 'dark_oak_planks'); cu(.5, 14.8, zf - 2.35, 3.0, 3.0, .2, 'white_concrete', luz=14); cu(.5, 16.2, zf - 2.5, .16, 1.25, .1, 'black_concrete'); cu(.05, 16.22, zf - 2.5, .9, .16, .1, 'black_concrete'); tx(.5, 5.2, zf - 4.1, 'COLÉGIO CLEBER', 5.0, '#2b3560', negrito=True)
    # portão: pilares, arco e grades abertas
    zp = 7
    for x in (-4, 5): F(x, -60, zp, x, -56, zp, 'stone_bricks'); B(x, -55, zp, 'chiseled_stone_bricks'); B(x, -54, zp, 'lantern')
    for a, b in ((-24, -5), (6, 25)): F(a, -60, zp, b, -60, zp, 'stone_bricks'); F(a, -59, zp, b, -58, zp, 'iron_bars'); [F(x, -60, zp, x, -57, zp, 'stone_brick_wall') for x in range(a, b + 1, 5)]
    for a, b in ((-24, -5), (6, 25)): F(a, -60, zp + 1, b, -59, zp + 1, 'flowering_azalea_leaves[persistent=true]')
    for x in (-10, -6, 7, 11): m.lampiao(x, 14, 3)
    for x in (-7, 8): F(x - 1, -60, 12, x + 1, -60, 12, 'spruce_stairs[facing=south]')
    for x, z in ((-9, 11), (10, 11), (-12, 18), (13, 18), (-8, 3), (9, 3), (-15, 8), (16, 10), (-18, 2), (19, 1), (-10, -8), (11, -8)): m.P.append(f'place feature minecraft:cherry {x} -60 {z}')
    for x in (-3, -2, 3, 4):
        for z in range(9, 20): r.random() < .16 and m.se_ar(x, -60, z, 'pink_petals[flower_amount=%d,facing=%s]' % (r.randint(1, 4), r.choice(('north', 'south', 'east', 'west'))))
    m.flores(lambda x, z: abs(x - .5) < 5.5 or z > 22, 420, 26); F(14, -60, 15, 14, -48, 15, 'iron_bars'); F(15, -51, 15, 18, -49, 15, 'lime_wool'); F(16, -50, 15, 17, -50, 15, 'yellow_wool')
def biblioteca(m, mo, cx, cz):
    r = random.Random(71); F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto; x0, x1, z0, z1 = cx - 8, cx + 8, cz - 4, cz + 14
    caixa(m, x0, x1, z0, z1, 6, 'stripped_spruce_wood', 'dark_oak_planks', ('polished_granite', 'smooth_red_sandstone'), 'dark_oak_planks'); janelas(m, x1 + 1, (cz - 3, cz + 2, cz + 7), h=4, moldura='stripped_dark_oak_wood')
    F(cx - 1, -60, cz - 3, cx + 1, -60, cz + 13, 'red_carpet')
    for x in (cx - 8, cx - 4, cx + 3, cx + 7):
        for z in ((cz + 3, cz + 5), (cz + 7, cz + 9), (cz + 11, cz + 13)):
            for w in range(z[0], z[1] + 1):
                for y in range(4): B(x + (1 if x > cx else 0), -60 + y, w, 'bookshelf' if r.random() < .8 else 'chiseled_bookshelf[facing=%s,slot_0_occupied=true,slot_2_occupied=true,slot_3_occupied=true,slot_5_occupied=true]' % ('west' if x > cx else 'east'))
            F(x + (1 if x > cx else 0), -56, z[0], x + (1 if x > cx else 0), -56, z[1], 'dark_oak_slab')
    F(x0, -60, z1, x1, -56, z1, 'bookshelf'); F(cx - 1, -60, z1, cx + 1, -57, z1, 'stripped_dark_oak_wood')
    for x in (cx - 5, cx, cx + 5):
        for z in (cz, cz + 5, cz + 10): B(x, -55, z, 'chain'); B(x, -56, z, 'lantern[hanging=true]')
    for s in (-1, 1):                            # mesas de leitura com abajur
        X = cx + s * 4.6; cu(X, .74, cz + .8, 2.6, .08, 1.2, 'stripped_dark_oak_wood'); [cu(X + u, 0, cz + .8 + v, .1, .74, .1, 'dark_oak_planks') for u in (-1.2, 1.2) for v in (-.5, .5)]; mo.livros(X - .9, .82, cz + .9, 8, r); cu(X + .3, .82, cz + .7, .5, .04, .36, 'white_concrete', 15); cu(X + 1.0, .82, cz + .9, .16, .06, .16, 'gold_block'); cu(X + 1.0, .88, cz + .9, .04, .3, .04, 'gold_block'); cu(X + 1.0, 1.16, cz + .9, .34, .18, .24, 'lime_stained_glass', luz=15); [mo.cadeira(X + u, cz - .2, 'dark_oak_planks') for u in (-.6, .6)]
    tx(cx + .5, 4.35, z1 - .06, 'BIBLIOTECA', 2.2, '#ffe9b0', negrito=True); tx(cx + .5, 3.55, z1 - .06, 'silêncio (ou apanha)', 1.0, '#ffe9b0')
def refeitorio(m, mo, cx, cz):
    r = random.Random(72); F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto; x0, x1, z0, z1 = cx - 8, cx + 8, cz - 4, cz + 12
    caixa(m, x0, x1, z0, z1, 5, 'smooth_quartz', 'light_blue_terracotta', ('polished_diorite', 'polished_diorite', 'light_blue_terracotta')); janelas(m, x1 + 1, (cz - 3, cz + 2, cz + 7))
    for z in range(cz - 2, cz + 12, 4): [F(x - 1, -55, z, x + 1, -55, z, 'sea_lantern') for x in (cx - 4, cx + 4)]
    F(cx - 4, -60, cz + 8, cx + 5, -60, cz + 8, 'smooth_quartz'); F(cx - 4, -60, cz + 8, cx + 5, -60, cz + 8, 'polished_deepslate'); cu(cx + 1, 1.0, cz + 8.5, 10.2, .06, 1.16, 'iron_block')
    for x in (cx - 3, cx + 4): cu(x + .5, 1.06, cz + 8.5, 1.1, .12, .7, 'gray_concrete'); cu(x + .5, 1.14, cz + 8.5, .95, .06, .55, r.choice(('orange_terracotta', 'yellow_wool')))
    F(cx - 7, -60, cz + 11, cx + 7, -60, cz + 11, 'furnace[facing=north,lit=true]'); [B(x, -60, cz + 11, 'smoker[facing=north,lit=true]') for x in (cx - 5, cx, cx + 5)]; cu(cx + .5, 2.7, cz + 12.4, 8.5, 1.6, .1, 'black_concrete'); tx(cx + .5, 3.55, cz + 12.3, 'CARDÁPIO', 1.7, '#ffe27a', negrito=True); tx(cx + .5, 3.12, cz + 12.3, 'segunda: ensopado', 1.05); tx(cx + .5, 2.78, cz + 12.3, 'terça: o ensopado de segunda', 1.05, '#ff9d9d')
    # a panela do ensopado
    for i in range(8): a = i * 45; cu(cx + .5 + math.cos(math.radians(a)) * .5, 1.06, cz + 8.5 + math.sin(math.radians(a)) * .5, .42, .75, .10, 'black_concrete', 90 - a)
    cu(cx + .5, 1.06, cz + 8.5, .95, .62, .95, 'lime_concrete', 45, 13); cu(cx + .5, 1.06, cz + 8.5, .95, .625, .95, 'slime_block', 0, 13); cu(cx + .72, 1.4, cz + 8.4, .05, .8, .05, 'iron_block', 0)
    for s in (-1, 1):                            # mesas compridas
        X = cx + .5 + s * 5.2; cu(X, .70, cz + 2.4, 1.3, .08, 6.2, 'birch_planks'); cu(X, .68, cz + 2.4, 1.34, .04, 6.24, 'gray_concrete'); [cu(X + u, 0, cz + 2.4 + v, .1, .7, .1, 'iron_block') for u in (-.5, .5) for v in (-2.8, 0, 2.8)]
        for u in (-1.05, 1.05): cu(X + u, .28, cz + 2.4, .5, .06, 6.0, 'orange_concrete'); [cu(X + u, 0, cz + 2.4 + v, .3, .28, .08, 'iron_block') for v in (-2.6, 0, 2.6)]
        for i in range(6): z = cz + i * .95; u = .32 * (-1) ** i; cu(X + u, .78, z, .42, .03, .55, r.choice(('red', 'light_blue', 'yellow')) + '_concrete'); cu(X + u, .81, z - .08, .26, .10, .26, 'white_concrete', 45); cu(X + u, .86, z - .08, .20, .06, .20, 'lime_concrete', 45); cu(X + u + .1, .81, z + .18, .10, .14, .10, 'orange_concrete')
def corredor(m, mo, cx, cz):
    r = random.Random(73); F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto; x0, x1, z0, z1 = cx - 3, cx + 3, cz - 4, cz + 18
    caixa(m, x0, x1, z0, z1, 5, 'white_concrete', 'light_blue_terracotta', ('polished_diorite', 'polished_blackstone')); [F(cx - 1, -55, z, cx + 1, -55, z, 'sea_lantern') for z in range(cz - 2, cz + 18, 4)]
    F(cx - 2, -59, z1 + 1, cx + 2, -57, z1 + 1, 'glass'); [F(cx + a, -59, z1 + 1, cx + a, -57, z1 + 1, 'smooth_quartz') for a in (-1, 1)]
    for i in range(20):                          # armários dos dois lados
        z = cz - 3 + i * .98
        for x, s in ((x1 + .74, -1), (x0 + .26, 1)):
            if s > 0 and 5.6 < z - cz < 9.6: continue
            cu(x, .04, z, .5, 1.9, .92, ('light_blue_concrete', 'cyan_concrete')[i % 2]); [cu(x + s * .26, 1.5 + q * .1, z, .02, .04, .5, 'gray_concrete') for q in range(3)]; cu(x + s * .27, .95, z + .3, .04, .2, .06, 'iron_block'); cu(x + s * .26, 1.22, z, .02, .12, .22, 'white_concrete')
    dz = cz + 7; F(x0 - 1, -60, dz, x0 - 1, -58, dz, 'dark_oak_planks'); B(x0 - 1, -60, dz, 'dark_oak_door[facing=west,half=lower]'); B(x0 - 1, -59, dz, 'dark_oak_door[facing=west,half=upper]'); [F(x0 - 1, -60, z, x0 - 1, -57, z, 'stripped_dark_oak_log') for z in (dz - 1, dz + 1)]
    cu(x0 + .06, 2.35, dz + .5, .08, .5, 1.5, 'yellow_concrete'); tx(x0 + .13, 2.48, dz + .5, 'SALA 1-B', 1.15, '#2b3560', 270, True)
    cu(x1 + .95, 2.15, cz + 4, .08, 1.3, 3.2, 'orange_terracotta'); [cu(x1 + .90, 2.3 + r.uniform(0, .5), cz + 2.8 + i * .5, .02, .5, .36, r.choice(('white', 'yellow', 'pink', 'lime')) + '_concrete') for i in range(6)]
    for z in (cz + 10, cz + 15): B(cx + 3, -60, z, 'barrel'); B(cx + 3, -59, z, 'potted_azalea_bush')
def corredor_janelas(m, mo, cx, cz, n=44):
    """corredor comprido e claro: janelão com cerejeiras de um lado, armários e sala do outro, faixa de luz no teto"""
    r = random.Random(81); F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto; x0, x1, z0, z1 = cx - 3, cx + 2, cz - 6, cz + n
    caixa(m, x0, x1, z0, z1, 5, 'white_concrete', 'light_gray_concrete', ('polished_diorite', 'smooth_quartz'))
    F(cx, -55, z0, cx, -55, z1, 'sea_lantern')
    for z in range(z0 + 1, z1 - 4, 6): F(x1 + 1, -59, z, x1 + 1, -57, z + 4, 'glass'); F(x1 + 1, -60, z - 1, x1 + 1, -56, z - 1, 'smooth_quartz'); cu(x1 + .88, .96, z + 2.5, .30, .07, 5.0, 'smooth_quartz'); B(x1, -60, z + 5, 'barrel') if (z // 6) % 3 == 1 else None; B(x1, -59, z + 5, 'potted_azalea_bush') if (z // 6) % 3 == 1 else None
    for z in range(z0, z1 + 1):
        dz = z - cz
        if 6 <= dz <= 7: continue
        if -3 <= dz <= 5 or 9 <= dz % 14 <= 13 and dz > 8: cu(x0 + .26, .04, z + .5, .5, 1.95, .94, ('light_blue_concrete', 'cyan_concrete')[z % 2]); [cu(x0 + .52, 1.55 + q * .1, z + .5, .02, .04, .5, 'gray_concrete') for q in range(3)]; cu(x0 + .53, 1.0, z + .8, .04, .2, .06, 'iron_block'); cu(x0 + .52, 1.26, z + .5, .02, .12, .22, 'white_concrete')
    for dz in (6, 21, 36):
        z = cz + dz; F(x0 - 1, -60, z, x0 - 1, -58, z + 1, 'dark_oak_planks'); [B(x0 - 1, -60, z + q, f'birch_door[facing=west,half=lower,hinge={"left" if q else "right"}]') or B(x0 - 1, -59, z + q, f'birch_door[facing=west,half=upper,hinge={"left" if q else "right"}]') for q in (0, 1)]
        cu(x0 + .5, 2.45, z - .35, 1.0, .5, .08, 'light_gray_concrete'); tx(x0 + .5, 2.56, z - .40, '1-' + 'BCD'[(6, 21, 36).index(dz)], 1.3, '#2b3044', 180, True)
    cu(x0 + .18, 1.1, cz + 8.6, .26, .5, .26, 'red_concrete'); cu(x0 + .18, 1.6, cz + 8.6, .10, .14, .10, 'black_concrete')
    F(cx - 1, -59, z1 + 1, cx, -57, z1 + 1, 'glass')
    for z in range(z0 - 2, z1 + 4, 7): m.P.append(f'place feature minecraft:cherry {cx + 9 + r.randint(-1, 2)} -60 {z}'); m.P.append(f'place feature minecraft:cherry {cx + 15 + r.randint(-1, 2)} -60 {z + 3}')
def casa_da_luna(m, mo, cx, cz):
    """a sala da Luna: rosa, fofa e arrumada demais. Mural de desenhos na parede do fundo (z menor), bancada com o bolo, mesa da lição e abajur"""
    r = random.Random(82); F, B, cu, tx = m.F, m.B, mo.cubo, mo.texto; x0, x1, z0, z1 = cx - 4, cx + 4, cz - 4, cz + 5
    caixa(m, x0, x1, z0, z1, 4, 'pink_concrete', 'stripped_cherry_log[axis=x]', ('stripped_dark_oak_wood', 'dark_oak_planks'), 'cherry_planks', claro=False)
    for x, y, z in ((cx - 3, 3, cz - 3), (cx + 3, 3, cz + 3), (cx, 3, cz - 1), (cx + 2, 3, cz - 3), (cx - 3, 3, cz + 3), (cx + 3, 2, cz), (cx - 3, 2, cz), (cx, 2, cz - 3), (cx, 2, cz + 4)): B(x, -60 + y, z, 'light[level=15]')
    F(cx - 2, -60, cz - 1, cx + 2, -60, cz + 2, 'pink_carpet'); F(x0 - 1, -59, cz + 1, x0 - 1, -58, cz + 2, 'glass'); [cu(x0 + .1, .9, cz + v, .10, 2.1, .5, 'pink_wool') for v in (.75, 3.25)]
    # bancada da cozinha encostada na parede do fundo, à esquerda de quem entra
    for i in range(3): F(cx + 1 + i, -60, z0, cx + 1 + i, -60, z0, 'smooth_quartz')
    cu(cx + 2.5, 1.0, z0 + .52, 3.1, .07, 1.08, 'dark_oak_planks'); [cu(cx + 1.5 + i, .12, z0 + 1.02, .84, .72, .05, 'pink_concrete') for i in range(3)]; [cu(cx + 1.8 + i, .46, z0 + 1.07, .05, .16, .04, 'gold_block') for i in range(3)]
    cu(cx + 1.75, 1.07, z0 + .62, .86, .05, .86, 'white_concrete', 0); cu(cx + 1.75, 1.12, z0 + .62, .78, .82, .78, 'cake'); cu(cx + 3.3, 1.07, z0 + .4, .34, .42, .34, 'pink_terracotta', 20); [cu(cx + 3.22 + q * .08, 1.45, z0 + .38 + (q % 2) * .07, .035, .30, .035, 'dark_oak_planks', 12 * q) for q in range(3)]
    # mesa da lição, no meio
    cu(cx - .2, .68, cz + 1.35, 1.9, .07, .95, 'stripped_cherry_wood'); [cu(cx - .2 + u, 0, cz + 1.35 + v, .09, .68, .09, 'dark_oak_planks') for u in (-.85, .85) for v in (-.38, .38)]; mo.cadeira(cx - .2, cz + .35, 'pink_concrete')
    cu(cx - .15, .75, cz + 1.25, .44, .02, .34, 'blue_concrete', 4); cu(cx - .15, .77, cz + 1.25, .40, .015, .31, 'white_concrete', 4); cu(cx + .62, .75, cz + 1.45, .16, .10, .16, 'gold_block'); cu(cx + .62, .85, cz + 1.45, .05, .30, .05, 'gold_block'); cu(cx + .62, 1.12, cz + 1.45, .36, .26, .36, 'shroomlight', 0, 15); mo.livros(cx - .95, .75, cz + 1.5, 4, r)
    # estante com bonequinhos, relógio, quadro, sofá e velas
    for y in (.0, .9, 1.8): cu(x0 + .32, y, cz - 2.2, .62, .06, 2.4, 'dark_oak_planks')
    [cu(x0 + .32, 0, cz - 2.2 + v, .62, 1.9, .06, 'dark_oak_planks') for v in (-1.2, 1.2)]; mo.livros(x0 + .35, .96, cz - 1.2, 14, r, 90)
    for i in range(4): v = cz - 3.05 + i * .55; cu(x0 + .38, .06, v, .26, .30, .22, r.choice(('black_wool', 'white_wool', 'blue_wool')), 90); cu(x0 + .38, .36, v, .26, .26, .26, 'white_wool' if i else 'black_wool', 90); cu(x0 + .52, .46, v + .06, .02, .05, .05, 'yellow_concrete' if i else 'red_concrete'); cu(x0 + .52, .46, v - .06, .02, .05, .05, 'light_blue_concrete' if i else 'red_concrete')
    for x, z in ((cx - 3.6, cz + 4.2), (cx + 3.6, cz + 4.3)): cu(x, 0, z, .5, .5, .5, 'dark_oak_planks'); B(math.floor(x), -60, math.floor(z), 'pink_candle[candles=4,lit=true]') if False else cu(x, .5, z, .14, .34, .14, 'pink_concrete'); cu(x, .84, z, .06, .10, .06, 'shroomlight', 0, 15)
    cu(x1 + .88, 1.2, cz - .4, .10, .9, 1.2, 'dark_oak_planks') if False else None
def vila_da_luna(m, mo, x, z):
    """a casinha por fora, de noite, com a janela acesa"""
    m.casa(x, z, 8, 7, 4, 'cherry_planks', 'dark_oak_planks', 'stripped_dark_oak_log', -1, 'cherry')
    m.F(x + 1, -58, z + 3, x + 7, -58, z + 3, 'glowstone'); m.F(x + 2, -59, z, x + 2, -58, z, 'glass'); m.F(x + 6, -59, z, x + 6, -58, z, 'glass')
    for q in range(1, 9): m.B(x + 4, -61, z - q, 'polished_deepslate'); m.B(x + 3, -61, z - q, 'polished_deepslate')
    m.lampiao(x + 1, z - 5, 2); [m.F(a, -60, z - 7, b, -60, z - 7, 'dark_oak_fence') for a, b in ((x - 5, x + 2), (x + 6, x + 13))]
    for a, b in ((x - 5, z + 1), (x + 13, z - 1), (x - 3, z + 11), (x + 11, z + 10), (x + 4, z + 13)): m.P.append(f'place feature minecraft:cherry {a} -60 {b}')
def desenhos(p, faces, larg=100, alt=36):
    """o mural: folhas com o Shed desenhado a giz de cera, corações, e as garotas que sumiram riscadas. faces = {nome: skin}"""
    from PIL import ImageDraw, ImageFont, ImageFilter
    from pathlib import Path
    W, H = 2000, int(2000 * alt / larg); im = Image.new('RGBA', (W, H)); r = random.Random(14); ft = lambda k: ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), k)
    def rosto(sk):
        b = dobro(sk); a = b.crop((16, 16, 32, 32)); a.alpha_composite(b.crop((80, 16, 96, 32))); return a
    def folha(x, y, w, sk, risco=False, txt='', cor='#fffdf5', cora=0):
        h = int(w * 1.22); f = Image.new('RGBA', (w + 20, h + 20)); d = ImageDraw.Draw(f); d.rectangle([14, 14, w + 14, h + 14], fill=(0, 0, 0, 90)); d.rectangle([6, 6, w + 6, h + 6], fill=cor); k = int(w * .62); a = rosto(sk).resize((k, k), 0); f.alpha_composite(a, ((w - k) // 2 + 6, int(h * .14)))
        for _ in range(26): u, v = r.randint((w - k) // 2, (w + k) // 2), r.randint(int(h * .14), int(h * .14) + k); d.line([u, v, u + r.randint(6, 16), v - r.randint(6, 16)], fill='#fffaf0', width=2)
        if txt: d.text((w / 2 + 6, h * .84), txt, font=ft(int(w * .15)), anchor='mm', fill='#c2185b')
        for _ in range(cora): u, v, q = r.randint(16, w - 20), r.choice((r.randint(12, int(h * .12)), r.randint(int(h * .7), int(h * .76)))), r.randint(8, 13); d.ellipse([u - q, v - q, u, v], fill='#ff5c86'); d.ellipse([u, v - q, u + q, v], fill='#ff5c86'); d.polygon([(u - q, v - q * .3), (u + q, v - q * .3), (u, v + q)], fill='#ff5c86')
        if risco: d.line([24, 24, w - 10, h - 10], fill='#d50000', width=12); d.line([w - 10, 24, 24, h - 10], fill='#d50000', width=12)
        d.ellipse([w / 2 - 4, 0, w / 2 + 18, 22], fill='#e53935'); im.alpha_composite(f.rotate(r.uniform(-7, 7), Image.BICUBIC, True), (x, y))
    s = faces['shed']; T_ = ['MEU', 'S + L', 'lindo', 'piscando', 'comendo', 'de costas', 'terça', 'quarta', 'quinta', 'sexta', 'pra sempre']; n = 0
    for i in range(8):
        for k in range(2):
            if k == 1 and i > 4: continue
            if (i, k) in ((3, 0), (4, 0)): continue
            folha(20 + i * 246 + r.randint(-14, 14), 14 + k * 345 + r.randint(-6, 10), r.randint(205, 232), s, txt=T_[n % len(T_)], cor=r.choice(('#fffdf5', '#fff3c4', '#ffe4ee', '#e8f5ff')), cora=r.randint(1, 4)); n += 1
    folha(3 * 246 + 60, 10, 270, s, txt='NÓS 2', cor='#ffe4ee', cora=6)
    for i, q in enumerate(('nina', 'azul', 'juca')): folha(1262 + i * 240, 372, 205, faces[q], q != 'juca', dict(nina='Nina', azul='Íris', juca='Juca?')[q], '#f0f0f0')
    im.save(p / 'mural.png'); t = Tela(95); t.peca('tab', 'corpo', '#8a5a4a', (-4, -4, -.4), (8, 8, .8), (0, 24, 0), infla=-.39); v = t.salvar(p, 'muralb'); colar(v, 'mur', 'mural.png', -larg / 2, -alt / 2, larg, alt, -.75, 'tab'); return v
def bilhete(p, nome, linhas, larg=7.4, alt=8.6):
    """papel rosa escrito à mão, com um coração no lugar da assinatura; mostra o lado escrito para onde o objeto está virado"""
    from PIL import ImageDraw, ImageFont
    from pathlib import Path
    im = Image.new('RGBA', (740, 860)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 739, 859], fill='#ffd3e2'); [d.line([40, 150 + i * 140, 700, 150 + i * 140], fill='#f3a9c4', width=4) for i in range(5)]; d.line([0, 430, 740, 430], fill='#f0b6cb', width=6)
    f = ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), 128)
    for i, l in enumerate(linhas): d.text((370, 130 + i * 175), l, font=f, anchor='mm', fill='#7a1238')
    x, y = 370, 720; d.ellipse([x - 70, y - 60, x + 4, y + 14], fill='#d9184f'); d.ellipse([x - 4, y - 60, x + 70, y + 14], fill='#d9184f'); d.polygon([(x - 66, y - 6), (x + 66, y - 6), (x, y + 72)], fill='#d9184f'); im.save(p / f'{nome}.png')
    t = Tela(97); t.peca('tab', 'corpo', '#ffd3e2', (-.5, -.5, -.5), (1, 1, 1), (0, 24, 0), infla=-.49); v = t.salvar(p, nome + 'v'); v['luz'] = 14; colar(v, 'fig', f'{nome}.png', -larg / 2, -alt / 2, larg, alt, -.3, 'tab'); return v
def papel(p, nome, im, larg, alt, cor='#fffdf5'):
    """qualquer desenho num papel colado; larg e alt em pixels do jogo (16 = um bloco)"""
    im.save(p / f'{nome}.png'); t = Tela(98); t.peca('tab', 'corpo', cor, (-.5, -.5, -.5), (1, 1, 1), (0, 24, 0), infla=-.49); v = t.salvar(p, nome + 'v'); v['luz'] = 13; colar(v, 'fig', f'{nome}.png', -larg / 2, -alt / 2, larg, alt, -.3, 'tab'); return v
def fonte_(k):
    from PIL import ImageFont
    from pathlib import Path
    return ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), k)
def cartaz(p, nome, skin, quem, velho=False):
    """cartaz de DESAPARECIDO com a foto do aluno"""
    from PIL import ImageDraw
    im = Image.new('RGBA', (800, 1060), '#e9dcb4' if velho else '#fffef8'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 799, 190], fill='#a8574a' if velho else '#d8202c'); d.text((400, 98), 'DESAPARECIDO' if quem[-1] != 'a' or quem == 'Juca' else 'DESAPARECIDA', font=fonte_(90), anchor='mm', fill='#ffffff')
    b = dobro(skin); a = b.crop((16, 16, 32, 32)); a.alpha_composite(b.crop((80, 16, 96, 32))); d.rectangle([150, 230, 650, 730], fill='#bcd6e6'); im.alpha_composite(a.resize((440, 440), 0), (180, 270)); d.rectangle([150, 230, 650, 730], outline='#2b2b33', width=8)
    d.text((400, 815), quem.upper(), font=fonte_(130), anchor='mm', fill='#1f1f28'); d.text((400, 930), 'visto pela última vez' if quem == 'Juca' else 'vista pela última vez', font=fonte_(44), anchor='mm', fill='#55555f'); d.text((400, 985), 'indo comer bolo' if quem == 'Juca' else 'emprestando um lápis', font=fonte_(44), anchor='mm', fill='#55555f'); return papel(p, nome, im, 9.4, 12.4)
def escrito(p, nome, linhas, larg, alt, fundo='#fffdf5', letra='#7a1238', cora=False, tam=112, pauta='#bcd0ea', deitado=False):
    from PIL import ImageDraw
    im = Image.new('RGBA', (740, int(740 * alt / larg)), fundo); d = ImageDraw.Draw(im); n = len(linhas); H = im.height; [d.line([30, y, 710, y], fill=pauta, width=4) for y in range(90, H - 20, 110)]
    for i, l in enumerate(linhas): d.text((370, H * (i + .75) / (n + (.9 if cora else .5))), l, font=fonte_(tam), anchor='mm', fill=letra)
    if cora: x, y = 370, H - 105; d.ellipse([x - 70, y - 60, x + 4, y + 14], fill='#d9184f'); d.ellipse([x - 4, y - 60, x + 70, y + 14], fill='#d9184f'); d.polygon([(x - 66, y - 6), (x + 66, y - 6), (x, y + 72)], fill='#d9184f')
    return papel(p, nome, im.transpose(Image.FLIP_TOP_BOTTOM) if deitado else im, larg, alt)          # deitado na mesa, o papel sai de cabeça para baixo: vira o desenho
def sombra(p):
    """a sombra dela na parede: corpo e cabelo, e o braço com a faca que levanta (peça 'braco')"""
    from PIL import ImageDraw, ImageFilter
    C = (20, 4, 14, 225); a = Image.new('RGBA', (700, 1100)); d = ImageDraw.Draw(a); R_ = lambda *q: d.rectangle(q, fill=C)
    R_(205, 50, 495, 350); d.polygon([(175, 120), (525, 120), (560, 640), (520, 600), (500, 690), (460, 610), (240, 610), (200, 690), (180, 600), (140, 640)], fill=C)          # cabeça e cabelo comprido com pontas
    R_(215, 340, 485, 720); R_(105, 372, 205, 740); d.polygon([(215, 690), (485, 690), (530, 890), (170, 890)], fill=C); R_(228, 880, 335, 1100); R_(365, 880, 472, 1100)
    a.filter(ImageFilter.GaussianBlur(4)).save(p / 'somb_c.png'); b = Image.new('RGBA', (400, 1100)); d = ImageDraw.Draw(b); d.rectangle([150, 560, 252, 1040], fill=C); d.rectangle([160, 470, 242, 570], fill=C); d.rectangle([176, 400, 226, 480], fill=C); d.polygon([(168, 400), (240, 400), (240, 130), (168, 30)], fill=C); b.filter(ImageFilter.GaussianBlur(4)).save(p / 'somb_b.png')
    t = Tela(96); t.peca('tab', 'corpo', '#000000', (-1, -1, -.1), (1, 1, 1), (0, 24, 0), infla=-.49); t.peca('braco', 'tab', '#000000', (0, 0, 0), (1, 1, 1), (.3, 2.8, 0), infla=-.49); v = t.salvar(p, 'sombrab')
    colar(v, 'sc', 'somb_c.png', -14, -33, 21, 33, -.2, 'tab'); colar(v, 'sb', 'somb_b.png', -4.7, -24.3, 9.4, 25.7, -.25, 'braco'); return v
# ---------------------------------------------------------------- atalhos dos episódios da série
def lugar(*l):
    """[(instante, (x, y, z))]: pula de um para o outro sem deslizar; o segundo item pode ser uma lista de chaves (t, p). Já devolve na altura do chão"""
    o = []
    for i, (t, p) in enumerate(l): ks = p if isinstance(p, list) else [(t, p)]; o += ks; o.append(((l[i + 1][0] if i + 1 < len(l) else 9999) - .001, ks[-1][1]))
    return [(t, (p[0], p[1] + 60, p[2])) for t, p in o]
def senta(*js):
    def f(t, k, r):
        if any(a <= t < b for a, b in js): r['pernas'] = [-84, -84]; r['p'][1] -= .30
    return f
