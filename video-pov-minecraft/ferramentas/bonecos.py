"""Pinta as texturas (128x256: corpo de jogador em cima à esquerda, cores chapadas no resto) e lista as peças de cada personagem."""
import random
from PIL import Image, ImageDraw

def hexa(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
def tom(c, f): return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)

class Tela:
    CAIXAS = dict(cabeca=(0, 0, 8, 8, 8), corpo=(16, 16, 8, 12, 4), direito=(40, 16, 4, 12, 4), esquerdo=(32, 48, 4, 12, 4), pdireita=(0, 16, 4, 12, 4), pesquerda=(16, 48, 4, 12, 4))
    def __init__(s, semente=1):
        s.im = Image.new('RGBA', (128, 256)); s.luz = Image.new('RGBA', (128, 256), (0, 0, 0, 255)); s.r = random.Random(semente); s.cores = {}; s.pecas = []
    def face(s, parte, lado):
        """canto da face na textura; frente/tras olhando de fora"""
        u, v, w, h, d = s.CAIXAS[parte]
        return {'cima': (u + d, v, w, d), 'baixo': (u + d + w, v, w, d), 'dir': (u, v + d, d, h), 'frente': (u + d, v + d, w, h), 'esq': (u + d + w, v + d, d, h), 'tras': (u + 2 * d + w, v + d, w, h)}[lado]
    def ponto(s, x, y, c, var=.05):
        s.im.putpixel((x, y), tom(c, 1 + s.r.uniform(-var, var)))
    def pinta(s, parte, c, y0=0, y1=99, lados=('dir', 'frente', 'esq', 'tras'), var=.05):
        c = hexa(c)
        for l in lados:
            x, y, w, h = s.face(parte, l)
            for j in range(max(0, y0), min(h, y1)):
                for i in range(w): s.ponto(x + i, y + j, c, var)
    def tudo(s, parte, c, var=.05): s.pinta(parte, c, lados=('cima', 'baixo', 'dir', 'frente', 'esq', 'tras'), var=var)
    def px(s, parte, lado, pontos, c, brilha=False):
        x, y, w, h = s.face(parte, lado); c = hexa(c)
        for i, j in pontos:
            s.im.putpixel((x + i, y + j), c)
            if brilha: s.luz.putpixel((x + i, y + j), c)
    def cor(s, c, brilha=False, var=.06, so_luz=False):
        """retângulo 64x16 de uma cor só, para as peças extras"""
        ch = (c, brilha, so_luz)
        if ch not in s.cores:
            n = len(s.cores); x, y = (64, n * 16) if n < 8 else (0, 64 + (n - 8) * 16) if n < 12 else (n % 2 * 64, 128 + (n - 12) // 2 * 16); assert n < 28, 'cores demais'
            for i in range(64):
                for j in range(16):
                    if not so_luz: s.im.putpixel((x + i, y + j), tom(hexa(c), 1 + s.r.uniform(-var, var)))
                    if brilha: s.luz.putpixel((x + i, y + j), hexa(c))
            s.cores[ch] = [x, y]
        return s.cores[ch]
    def peca(s, nome, pai, c, de, tam, eixo=(0, 0, 0), giro=None, infla=0, brilha=False, so_luz=False):
        w, h, d = tam; assert 2 * (w + d) <= 64 and h + d <= 16, (nome, tam)
        s.pecas.append(dict(nome=nome, pai=pai, uv=s.cor(c, brilha or so_luz, so_luz=so_luz), eixo=list(eixo), de=list(de), tam=list(tam), infla=infla, giro=list(giro or (0, 0, 0))))
    def salvar(s, pasta, nome, tamanho=1):
        s.im.save(pasta / f'{nome}.png'); s.luz.save(pasta / f'{nome}_luz.png')
        return dict(textura=f'{nome}.png', brilho=f'{nome}_luz.png', tamanho=tamanho, pecas=s.pecas)

def rosto(t, pele, olho, sobrancelha, labio='#6b2f2a'):
    """olhos pintados + pálpebras, sobrancelhas e boca que mexem"""
    t.px('cabeca', 'frente', [(1, 4), (6, 4)], '#f4f4f4'); t.px('cabeca', 'frente', [(2, 4), (5, 4)], olho)
    for n, x in (('palpD', -3), ('palpE', 1)): t.peca(n, 'cabeca', pele, (0, 0, -.12), (2, 1, 1), (x, -4, -4), infla=.02)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', sobrancelha, (0, -.5, -.25), (2, 1, 1), (x, -4.7, -4), infla=-.12)
    t.peca('boca', 'cabeca', '#3a1212', (-1.5, 0, -.15), (3, 1, 1), (0, -2, -4), infla=-.02)
    t.peca('dentes', 'boca', '#f2efe6', (-1, 0, -.22), (2, 1, 1), infla=-.25)

def amigo(p):
    t = Tela(1); PELE = '#b9835a'
    for q in ('cabeca', 'direito', 'esquerdo'): t.tudo(q, PELE, .03)
    CAB = '#5a3420'
    t.pinta('cabeca', CAB, lados=('cima',)); t.pinta('cabeca', CAB, 0, 2); t.pinta('cabeca', CAB, 0, 7, ('tras',)); t.pinta('cabeca', CAB, 0, 4, ('dir', 'esq'))
    rosto(t, PELE, '#3f7a3a', CAB)
    # uniforme: camisa verde, avental creme
    t.tudo('corpo', '#2f7d4f'); t.pinta('corpo', '#efe3c4', 3, 12, ('frente',)); t.px('corpo', 'frente', [(0, j) for j in range(3, 12)] + [(7, j) for j in range(3, 12)], '#2f7d4f')
    t.px('corpo', 'frente', [(2, 0), (5, 0), (2, 1), (5, 1), (2, 2), (5, 2)], '#efe3c4')
    t.px('corpo', 'frente', [(3, 5), (4, 5), (5, 5), (3, 6), (4, 6), (4, 7)], '#e8a33a'); t.px('corpo', 'frente', [(4, 5), (3, 6)], '#c23b2a')
    for q in ('direito', 'esquerdo'): t.pinta(q, '#2f7d4f', 0, 5); t.pinta(q, '#efe3c4', 4, 5); t.pinta(q, '#2f7d4f', lados=('cima',))
    for q in ('pdireita', 'pesquerda'): t.tudo(q, '#39404f'); t.pinta(q, '#d8d2c4', 10, 12); t.pinta(q, '#d8d2c4', lados=('baixo',))
    # o negócio roxo no braço direito
    for l, pts in dict(frente=[(1, 6), (2, 6), (1, 7), (2, 7), (3, 7), (2, 8), (2, 9)], dir=[(0, 6), (1, 6), (2, 6), (3, 6), (1, 7), (2, 7), (3, 7), (0, 7), (1, 8), (2, 8), (2, 9), (2, 10)], esq=[(0, 7), (0, 6), (1, 7), (0, 8)], tras=[(2, 6), (3, 6), (3, 7), (2, 7), (3, 8)]).items():
        t.px('direito', l, pts, '#a43cff', True)
    t.peca('goma', 'direito', '#8a2be2', (-.5, 0, -1), (1, 3, 2), (-3, 4, 0), brilha=True, infla=-.1)
    # boné de pizzaria
    t.peca('bone', 'cabeca', '#c8412e', (-4, -2, -4), (8, 2, 8), (0, -7, 0), infla=.35); t.peca('aba', 'cabeca', '#a93324', (-3.5, 0, -3), (7, 1, 3), (0, -7.2, -4), giro=(8, 0, 0))
    t.peca('fatia', 'cabeca', '#f0b23c', (-1, -1, 0), (2, 2, 1), (0, -8, -4.9))
    return t.salvar(p, 'nando')

def vilao(p):
    """Fornalha: homem-forno de ferro, brasa nos olhos e na barriga, bigode de massa, chapéu de cozinheiro queimado."""
    t = Tela(2); F = '#34343a'
    for q in t.CAIXAS: t.tudo(q, F, .10)
    for q in ('direito', 'esquerdo'): t.pinta(q, '#5b4030', 8, 12); t.pinta(q, '#b06a34', 7, 8); t.pinta(q, '#5b4030', lados=('baixo',))
    for q in ('pdireita', 'pesquerda'): t.pinta(q, '#1f1f24', 9, 12)
    t.px('cabeca', 'frente', [(1, 3), (2, 3), (5, 3), (6, 3), (1, 4), (2, 4), (5, 4), (6, 4)], '#ff8a1e', True); t.px('cabeca', 'frente', [(2, 4), (5, 4)], '#fff0a8', True)
    t.px('corpo', 'frente', [(i, j) for i in range(8) for j in (0, 11)], '#b06a34')
    # porta do forno na barriga
    t.peca('moldura', 'corpo', '#b06a34', (-3.5, 0, -1), (7, 7, 1), (0, 3, -2)); t.peca('brasa', 'corpo', '#ff6a12', (-2.5, 0, -1), (5, 5, 1), (0, 4, -2.3), brilha=True, infla=-.02)
    for i in range(3): t.peca(f'grade{i}', 'corpo', '#1d1d21', (-.35, 0, -1), (1, 5, 1), (-2 + i * 1.9, 4, -2.7), infla=-.15)
    # avental rasgado
    t.peca('avental', 'corpo', '#6e2f22', (-4, 0, -1), (8, 4, 1), (0, 10.5, -1.6))
    # mandíbula de grelha
    t.peca('goela', 'cabeca', '#ff5a10', (-2.5, 0, -.1), (5, 2, 1), (0, -2.6, -4), brilha=True); t.peca('queixo', 'cabeca', '#4a4a52', (-3.5, 0, -4.6), (7, 2, 5), (0, -1.6, 0))
    for i in range(4): t.peca(f'dente{i}', 'queixo', '#c9b48a', (-.5, -1, 0), (1, 1, 1), (-2.4 + i * 1.6, .2, -4.7), infla=-.1)
    for i in range(4): t.peca(f'dentec{i}', 'cabeca', '#c9b48a', (-.5, 0, 0), (1, 1, 1), (-2.4 + i * 1.6, -2.7, -4.7), infla=-.1)
    # bigode de massa
    t.peca('bigD', 'cabeca', '#e2a95a', (-4, -.5, -1), (4, 1, 1), (0, -3, -4.4), giro=(0, 0, -16), infla=.12); t.peca('bigE', 'cabeca', '#e2a95a', (0, -.5, -1), (4, 1, 1), (0, -3, -4.4), giro=(0, 0, 16), infla=.12)
    for n, x, g in (('sobD', -2.5, 20), ('sobE', 2.5, -20)): t.peca(n, 'cabeca', '#1d1d21', (-1.6, -.5, -.6), (3, 1, 1), (x, -5.4, -4), giro=(0, 0, g))
    # chapéu de cozinheiro chamuscado e chaminés
    t.peca('faixa', 'cabeca', '#cfc6b4', (-4, -3, -4), (8, 3, 8), (0, -8, 0), infla=.2); t.peca('copa', 'faixa', '#a89f8e', (-4.5, -4, -4.5), (9, 4, 9), (0, -3, 0), infla=.4)
    for n, x in (('chaD', -3), ('chaE', 3)): t.peca(n, 'corpo', '#4a4a52', (-1, -9, 0), (2, 11, 2), (x, 2, 2)); t.peca(n + 'b', n, '#b06a34', (-1, -1, 0), (2, 1, 2), (0, -9, 0), infla=.3)
    return t.salvar(p, 'fornalha', 1.22)

def eu(p, skin):
    """animatrônico com a skin de quem filma: juntas de metal, queixo solto, olhos acesos"""
    t = Tela(3); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0))
    im = t.im
    # olhos da própria skin: um amarelo, um azul
    for y in (11, 12):
        for x in (10, 13): t.luz.putpixel((x, y), im.getpixel((x, y))[:3] + (255,))
    MET = '#7d8490'
    for q, (x, y) in dict(direito=(-3, 3), esquerdo=(-1, 3)).items(): t.peca('junta' + q, q, MET, (x, 0, -2), (4, 1, 4), (0, y, 0), infla=.32)
    for q in ('pdireita', 'pesquerda'): t.peca('junta' + q, q, MET, (-2, 0, -2), (4, 1, 4), (0, 5, 0), infla=.32)
    t.peca('pescoco', 'corpo', MET, (-2, -1, -1.5), (4, 1, 3), infla=.1)
    t.peca('goela', 'cabeca', '#0c0c10', (-2, 0, -.1), (4, 2, 1), (0, -2, -4)); t.peca('queixo', 'cabeca', '#dedce4', (-2.5, 0, -4.5), (5, 2, 4), (0, -1.9, 0), infla=.05)
    for i in range(4): t.peca(f'dente{i}', 'queixo', '#f5f3ea', (-.5, -1, 0), (1, 1, 1), (-1.65 + i * 1.1, .1, -4.5), infla=-.12)
    t.peca('chave', 'corpo', '#b06a34', (-.5, -.5, 0), (1, 1, 3), (0, 5, 2)); t.peca('chaveb', 'chave', '#b06a34', (-2, -1, 2), (4, 2, 1))
    for i, (x, y) in enumerate(((-3.2, 1.4), (3.2, 1.4), (-3.2, 9), (3.2, 9))): t.peca(f'parafuso{i}', 'corpo', '#d6b45c', (-.5, -.5, -.6), (1, 1, 1), (x, y, -2), infla=-.05)
    # olhos arregalados na frente da textura
    t.peca('olhoD', 'cabeca', '#f5c21f', (-.5, -1, -.3), (1, 2, 1), (-1.5, -4, -4), brilha=True); t.peca('olhoE', 'cabeca', '#3f74dd', (-.5, -1, -.3), (1, 2, 1), (1.5, -4, -4), brilha=True)
    return t.salvar(p, 'eu')

def bicho(t, pele, barriga, olho):
    for q in t.CAIXAS: t.tudo(q, pele)
    t.pinta('corpo', barriga, 1, 11, ('frente',)); t.px('cabeca', 'frente', [(1, 2), (6, 2), (1, 3), (6, 3)], '#141414'); t.px('cabeca', 'frente', [(1, 3), (6, 3)], olho, True)
    for q in ('direito', 'esquerdo', 'pdireita', 'pesquerda'): t.pinta(q, '#6f7680', 5, 6)

def capivara(p):
    t = Tela(4); bicho(t, '#8a5a34', '#b98a5c', '#ffb52e')
    t.peca('focinho', 'cabeca', '#9c6a40', (-3, -2, -4), (6, 3, 4), (0, -2.6, -4)); t.peca('queixo', 'cabeca', '#7a4d2c', (-2.5, 0, -3.5), (5, 1, 4), (0, -1.2, -4)); t.peca('nariz', 'focinho', '#2a1a12', (-2, -2.2, -4.4), (4, 2, 1))
    for n, x in (('orD', -3.4), ('orE', 3.4)): t.peca(n, 'cabeca', '#6d4526', (-1, -2, 0), (2, 2, 1), (x, -7.6, 1))
    t.peca('laco', 'corpo', '#d8b13a', (-2, 0, -1), (4, 2, 1), (0, 0, -2)); t.peca('viola', 'corpo', '#c0702c', (-2, -2, -2), (6, 5, 2), (-1, 8, -2.4), giro=(0, 0, -20)); t.peca('braco', 'viola', '#4a2c16', (4, -1, -1.5), (9, 1, 1))
    t.peca('boca_viola', 'viola', '#23140a', (0, -.5, -2.3), (2, 2, 1))
    return t.salvar(p, 'capivara', 1.32)

def tucano(p):
    t = Tela(5); bicho(t, '#1c1d24', '#f3efe2', '#49c7ff')
    t.pinta('cabeca', '#f3efe2', 3, 8, ('frente',)); t.px('cabeca', 'frente', [(1, 3), (6, 3)], '#49c7ff', True)
    t.peca('bico', 'cabeca', '#f08a1c', (-1.5, -2, -8), (3, 3, 8), (0, -2.4, -4), giro=(8, 0, 0)); t.peca('ponta', 'bico', '#1a1a1a', (-1.5, -2, -2), (3, 3, 2), (0, .2, -8), infla=-.05); t.peca('queixo', 'cabeca', '#d8661a', (-1, 0, -7), (2, 1, 7), (0, -1.3, -4), giro=(6, 0, 0))
    t.peca('topete', 'cabeca', '#1c1d24', (-1, -3, 0), (2, 3, 1), (0, -8, 0), giro=(-20, 0, 0)); t.peca('cauda', 'corpo', '#1c1d24', (-2, 0, 0), (4, 7, 1), (0, 9, 2), giro=(35, 0, 0))
    t.peca('mic', 'direito', '#9aa0aa', (-.5, 0, -5), (1, 1, 5), (-1, 9, -1)); t.peca('micb', 'mic', '#33363d', (-1, -.5, -7), (2, 2, 2))
    return t.salvar(p, 'tucano', 1.25)

def tatu(p):
    t = Tela(6); bicho(t, '#a08c78', '#d8c6ac', '#7dff5a')
    t.peca('focinho', 'cabeca', '#b09c86', (-1.5, -1, -5), (3, 2, 5), (0, -2.2, -4)); t.peca('queixo', 'cabeca', '#8c7966', (-1, 0, -4.5), (2, 1, 5), (0, -1.2, -4))
    for n, x in (('orD', -2), ('orE', 2)): t.peca(n, 'cabeca', '#8c7966', (-1, -4, 0), (2, 4, 1), (x, -7.6, 1), giro=(-12, 0, x * 5))
    for i in range(4): t.peca(f'casco{i}', 'corpo', '#7a6654' if i % 2 else '#8f7a64', (-4.5, 0, 0), (9, 3, 3), (0, i * 3 - .2, 1.6), infla=.15 + .1 * (i in (1, 2)))
    for q, x in (('direito', -1), ('esquerdo', 1)): t.peca('baq' + q, q, '#d9b77a', (-.5, 0, -8), (1, 1, 9), (x, 9, 0), infla=-.15)
    return t.salvar(p, 'tatu', 1.25)

# ------------------------------------------------ gigantes do céu (só a cabeça do corpo base é pintada; o resto fica transparente)
def lua(p):
    """Dona Lua: cara quadrada cheia de crateras, touca de dormir, rojão espetado na testa."""
    t = Tela(7); B = '#d9dce8'; t.tudo('cabeca', B, .05); C = '#aab0c6'; C2 = '#969db6'
    for l, pts in dict(frente=[(0, 0), (1, 0), (0, 1), (7, 5), (7, 6), (6, 7), (0, 6), (3, 0)], dir=[(2, 2), (3, 2), (2, 3), (5, 5), (6, 5), (6, 6), (1, 6)], esq=[(1, 1), (5, 2), (5, 3), (4, 3), (2, 6), (3, 6)], cima=[(2, 2), (5, 5), (5, 4)], baixo=[(2, 3), (5, 5), (4, 5)], tras=[(2, 2), (3, 2), (5, 5), (2, 6)]).items(): t.px('cabeca', l, pts, C)
    for l in ('frente', 'dir', 'esq', 'cima', 'baixo', 'tras'):      # brilho próprio
        x, y, w, h = t.face('cabeca', l)
        for i in range(w):
            for j in range(h): t.luz.putpixel((x + i, y + j), tom(t.im.getpixel((x + i, y + j)), .42))
    for n, x in (('olhoD', -2), ('olhoE', 2)):
        t.peca(n, 'cabeca', '#ffffff', (-1, -1, -.3), (2, 2, 1), (x, -4.4, -4), brilha=True, infla=.02); t.peca('pup' + n[-1], n, '#2b2f55', (-.5, -.5, -.6), (1, 1, 1), (0, 0, 0))
        t.peca('palp' + n[-1], 'cabeca', C2, (-1, 0, -.75), (2, 2, 1), (x, -5.4, -4), infla=.1); t.peca('sob' + n[-1], 'cabeca', '#767e9c', (-1.2, -.5, -.9), (2, 1, 1), (x, -5.9, -4), infla=-.1)
    t.peca('bocha', 'cabeca', '#e9a9b8', (-.5, -.5, -.2), (1, 1, 1), (-3.2, -2.4, -4), infla=-.05); t.peca('bochb', 'cabeca', '#e9a9b8', (-.5, -.5, -.2), (1, 1, 1), (3.2, -2.4, -4), infla=-.05)
    t.peca('boca', 'cabeca', '#3a2338', (-1.5, 0, -.25), (3, 1, 1), (0, -2.1, -4)); t.peca('dentes', 'boca', '#f4f1e6', (-1, 0, -.35), (2, 1, 1), infla=-.28)
    t.peca('touca', 'cabeca', '#4b3a8c', (-4, -1, -4), (8, 2, 8), (0, -8, 0), infla=.25); t.peca('touca2', 'touca', '#5a47a5', (-3, -3, -3), (6, 3, 6), (.4, -1, 0), giro=(0, 0, 10)); t.peca('touca3', 'touca2', '#4b3a8c', (0, -2, -2), (5, 3, 4), (1, -2, 0), giro=(0, 0, 38))
    t.peca('pompom', 'touca3', '#f3d873', (0, -1, -1), (2, 2, 2), (4.6, .2, 0), brilha=True)
    t.peca('queimado', 'cabeca', '#2b2424', (-1, -1, -.12), (2, 2, 1), (2.4, -6.9, -4), infla=.05); t.peca('rojao', 'queimado', '#d8432f', (-.5, -.5, -2.6), (1, 1, 3), (0, 0, 0), giro=(28, -30, 0), infla=-.12); t.peca('vareta', 'rojao', '#c9a36a', (-.5, -.5, -5), (1, 1, 3), (0, .1, 0), infla=-.36)
    v = t.salvar(p, 'lua', 20); v['luz'] = 9; return v

def mao(p):
    """luva gigante da Lua: palma para cima, dedos que fecham"""
    t = Tela(8); L = '#e6e8f2'; D = '#d3d7e6'
    t.peca('palma', 'cabeca', L, (-4, -1, -4), (8, 2, 8)); t.peca('punho', 'cabeca', '#4b3a8c', (-3, -1.3, 4), (6, 3, 3), infla=.3); t.peca('barra', 'cabeca', '#f3d873', (-3, -1.3, 7), (6, 3, 1), infla=.5)
    for i in range(4): t.peca(f'dedo{i}', 'cabeca', D, (-1, -1, -3), (2, 2, 3), (-3 + i * 2, 0, -4), infla=-.08); t.peca(f'ponta{i}', f'dedo{i}', L, (-1, -1, -3), (2, 2, 3), (0, 0, -3), infla=-.12)
    t.peca('polegar', 'cabeca', D, (-3, -1, -1), (3, 2, 2), (-4, 0, 0), infla=-.05); t.peca('polegarb', 'polegar', L, (-3, -1, -1), (3, 2, 2), (-3, 0, 0), infla=-.1)
    v = t.salvar(p, 'mao', 9); v['luz'] = 9; return v

def sol(p):
    """Seu Sol: cubo de fogo de óculos escuros, raios que giram."""
    t = Tela(9); O = '#ffb01f'; t.tudo('cabeca', O, .06)
    for l in ('frente', 'dir', 'esq', 'cima', 'baixo', 'tras'):
        x, y, w, h = t.face('cabeca', l)
        for i in range(w):
            for j in range(h):
                if min(i, j, w - 1 - i, h - 1 - j) == 0: t.im.putpixel((x + i, y + j), tom(hexa('#ff8a12'), 1 + t.r.uniform(-.06, .06)))
                t.luz.putpixel((x + i, y + j), tom(t.im.getpixel((x + i, y + j)), .75))
    for n, x in (('lenteD', -2.05), ('lenteE', 2.05)): t.peca(n, 'cabeca', '#15151c', (-1.5, -1, -.5), (3, 2, 1), (x, -4.6, -4), infla=.05); t.peca('reflexo' + n[-1], n, '#ff6a3a', (-1.2, -.8, -.75), (1, 1, 1), infla=-.2, brilha=True)
    t.peca('ponte', 'cabeca', '#15151c', (-1, -.5, -.4), (2, 1, 1), (0, -5, -4), infla=-.1)
    for n, x, g in (('sobD', -2, 16), ('sobE', 2, -16)): t.peca(n, 'cabeca', '#b84a08', (-1.4, -.5, -.8), (3, 1, 1), (x, -6.4, -4), giro=(0, 0, g))
    t.peca('boca', 'cabeca', '#5a1606', (-2, 0, -.3), (4, 1, 1), (0, -2.4, -4)); t.peca('dentes', 'boca', '#fff3d6', (-1.5, 0, -.4), (3, 1, 1), infla=-.28)
    t.peca('coroa', 'cabeca', '#ff8a12', (-1, -1, 0), (2, 2, 1), (0, -4, 1.5), brilha=True)
    for i in range(12): t.peca(f'raio{i}', 'coroa', '#ff9d1c' if i % 2 else '#ffd34a', (-1, -9 - (i % 2), 0), (2, 3 + (i % 2), 1), (0, 0, 0), giro=(0, 0, i * 30), brilha=True)
    v = t.salvar(p, 'sol', 26); v['luz'] = 15; return v

def ze(p):
    """Seu Zé: vizinho fofoqueiro, chapéu de palha, bigodão branco, camisa xadrez."""
    t = Tela(10); PELE = '#d49a72'
    for q in ('cabeca', 'direito', 'esquerdo'): t.tudo(q, PELE, .03)
    t.pinta('cabeca', '#e4e1da', 2, 6, ('dir', 'esq')); t.pinta('cabeca', '#e4e1da', 1, 6, ('tras',)); rosto(t, PELE, '#5a3a1e', '#f0eee8')
    for q in ('corpo', 'direito', 'esquerdo'):
        for l in ('dir', 'frente', 'esq', 'tras', 'cima'):
            x, y, w, h = t.face(q, l)
            for i in range(w):
                for j in range(h if q == 'corpo' else min(h, 9)): t.ponto(x + i, y + j, hexa('#7a1f1f' if (i // 2 + j // 2) % 2 else '#b83a30'), .04)
    t.pinta('corpo', '#3c5a8c', 7, 12); t.px('corpo', 'frente', [(1, j) for j in range(7)] + [(6, j) for j in range(7)], '#3c5a8c'); t.px('corpo', 'frente', [(1, 6), (6, 6)], '#e8c94a')
    for q in ('pdireita', 'pesquerda'): t.tudo(q, '#3c5a8c'); t.pinta(q, '#4a3222', 9, 12); t.pinta(q, '#4a3222', lados=('baixo',))
    t.peca('bigD', 'cabeca', '#f0eee8', (-3, -.5, -.6), (3, 1, 1), (0, -2.5, -4), giro=(0, 0, -12), infla=.15); t.peca('bigE', 'cabeca', '#f0eee8', (0, -.5, -.6), (3, 1, 1), (0, -2.5, -4), giro=(0, 0, 12), infla=.15)
    t.peca('nariz', 'cabeca', '#c4845c', (-1, -1, -1.2), (2, 2, 1), (0, -3.2, -4), infla=-.1)
    t.peca('aba', 'cabeca', '#d9b75c', (-6, -1, -6), (12, 1, 12), (0, -6.8, 0)); t.peca('copa', 'cabeca', '#cfab4e', (-4, -3, -4), (8, 3, 8), (0, -7.6, 0), infla=.1); t.peca('fita', 'cabeca', '#7a1f1f', (-4, -1, -4), (8, 1, 8), (0, -7.5, 0), infla=.18)
    return t.salvar(p, 'ze')

# ------------------------------------------------ dois amigos e um diamante
def voce(p, skin):
    """a skin de quem pediu, com pálpebras, sobrancelhas e boca que mexem"""
    t = Tela(11); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0)); PELE = '#e3e1ea'
    for n, x in (('palpD', -2), ('palpE', 1)): t.peca(n, 'cabeca', PELE, (0, 0, -.12), (1, 2, 1), (x, -5, -4), infla=.03)
    for n, x in (('sobD', -2.6), ('sobE', .6)): t.peca(n, 'cabeca', '#1c1a22', (0, -.5, -.55), (2, 1, 1), (x, -5.8, -4), infla=-.14)
    t.peca('boca', 'cabeca', '#3a1218', (-1, 0, -.15), (2, 1, 1), (0, -2, -4), infla=-.02); t.peca('dentes', 'boca', '#f4f1ea', (-.5, -.1, -.22), (1, 1, 1), infla=-.24)
    for n, x in (('luzD', -2), ('luzE', 1)): t.peca(n, 'cabeca', '#7fe0ff', (0, 0, -.3), (1, 2, 1), (x, -5, -4), infla=.06, brilha=True)
    return t.salvar(p, 'voce')

def juca(p):
    """Juca: capacete de mineiro com lanterna, sardas, dentão, moletom azul e mochila estufada."""
    t = Tela(12); PELE = '#efbf95'; CAB = '#c4531c'
    for q in ('cabeca', 'direito', 'esquerdo'): t.tudo(q, PELE, .03)
    t.pinta('cabeca', CAB, 0, 3); t.pinta('cabeca', CAB, 0, 7, ('tras',)); t.pinta('cabeca', CAB, 0, 5, ('dir', 'esq')); rosto(t, PELE, '#3a6ea8', '#9c3f12')
    t.px('cabeca', 'frente', [(1, 5), (6, 5), (0, 5), (7, 5)], '#d98f62')
    A = '#2f62b0'
    for q in ('corpo', 'direito', 'esquerdo'): t.tudo(q, A)
    for q in ('direito', 'esquerdo'): t.pinta(q, PELE, 9, 12, var=.03); t.pinta(q, PELE, lados=('baixo',)); t.pinta(q, '#f0c63c', 8, 9)
    t.px('corpo', 'frente', [(1, j) for j in range(9)] + [(6, j) for j in range(9)], '#7a4a24'); t.px('corpo', 'frente', [(3, 6), (4, 6), (2, 7), (3, 7), (4, 7), (5, 7)], '#264f90')
    for q in ('pdireita', 'pesquerda'): t.tudo(q, '#6a5136'); t.pinta(q, '#33261a', 9, 12); t.pinta(q, '#33261a', lados=('baixo',))
    t.peca('dentao', 'cabeca', '#fbf8ee', (-1, 0, -.2), (2, 1, 1), (0, -2.1, -4), infla=-.2)
    t.peca('capacete', 'cabeca', '#f0b81e', (-4, -3, -4), (8, 3, 8), (0, -6.4, 0), infla=.5); t.peca('aba', 'capacete', '#d99f12', (-3, -1, -3), (6, 1, 3), (0, .3, -4)); t.peca('friso', 'capacete', '#d99f12', (-1, -4, -4), (2, 1, 8), infla=.35)
    t.peca('suporte', 'capacete', '#4a4a52', (-1.5, -2.5, -1.6), (3, 2, 1), (0, 0, -4)); t.peca('lanterna', 'suporte', '#fff2b0', (-1, -2.3, -2.2), (2, 2, 1), brilha=True, infla=-.15)
    t.peca('mochila', 'corpo', '#8a5a2c', (-4, 0, 0), (8, 9, 5), (0, .8, 2.2)); t.peca('bolsoD', 'mochila', '#6e4620', (-5.5, 4, 1), (2, 4, 3)); t.peca('bolsoE', 'mochila', '#6e4620', (3.5, 4, 1), (2, 4, 3))
    t.peca('tampa', 'mochila', '#a06c38', (-4.5, -1, 0), (9, 2, 6), (0, 0, 0), infla=.1); t.peca('fivela', 'tampa', '#e8c94a', (-1, .5, 5.8), (2, 3, 1), infla=-.1)
    t.peca('suorD', 'cabeca', '#7fd4ff', (-.5, 0, -.4), (1, 2, 1), (-3.4, -6, -4), infla=-.12); t.peca('suorE', 'cabeca', '#7fd4ff', (-.5, 0, -.4), (1, 2, 1), (3.4, -5, -4), infla=-.12)
    t.peca('lagrima', 'cabeca', '#7fd4ff', (-.5, 0, -.4), (1, 2, 1), (1.8, -3.2, -4), infla=-.1)
    return t.salvar(p, 'juca')

def juca_skin(p, skin):
    """Juca com a skin mandada (braço fino); pálpebras, sobrancelhas e boca mexem"""
    t = Tela(16); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0)); PELE = '#d2b6ae'
    for n, x in (('palpD', -3), ('palpE', 1)): t.peca(n, 'cabeca', PELE, (0, 0, -.12), (2, 2, 1), (x, -3, -4), infla=.03)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#1c1a18', (0, -.5, -.5), (2, 1, 1), (x, -4.3, -4), infla=-.14)
    t.peca('boca', 'cabeca', '#5a2226', (-1, 0, -.15), (2, 1, 1), (0, -1, -4), infla=-.02); t.peca('dentes', 'boca', '#f4f1ea', (-.5, -.1, -.22), (1, 1, 1), infla=-.24)
    for n, x in (('luzD', -3), ('luzE', 1)): t.peca(n, 'cabeca', '#d06bff', (0, 0, -.3), (2, 2, 1), (x, -3, -4), infla=.03, brilha=True)
    v = t.salvar(p, 'juca'); v['fino'] = True; return v

def item_solto(p, nome, item):
    """sem corpo: só cópias de um item do jogo"""
    v = Tela(13).salvar(p, nome); v['item'] = item; return v

def galinha(p):
    """a galinha do jogo: mesmas caixas do modelo original e a textura lida do cliente instalado (não vai para o repositório)"""
    import zipfile
    from pathlib import Path
    t = Tela(15); B = '#f3f0e6'; X, Y = 0, 208
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as j, j.open('assets/minecraft/textures/entity/chicken.png') as a: t.im.paste(Image.open(a).convert('RGBA'), (X, Y))
    def real(nome, pai, uv, de, tam, eixo=(0, 0, 0), giro=(0, 0, 0)): t.pecas.append(dict(nome=nome, pai=pai, uv=[X + uv[0], Y + uv[1]], eixo=list(eixo), de=list(de), tam=list(tam), infla=0, giro=list(giro)))
    # "tronco" e "pescoco" são só articulações, escondidas dentro do corpo e da cabeça
    t.peca('tronco', 'corpo', B, (-.5, -1.5, -.5), (1, 1, 1), (0, 17, 0), infla=-.3); real('penas', 'tronco', (0, 9), (-3, -4, -3), (6, 8, 6), (0, -1, 0), (90, 0, 0))
    real('asaD', 'tronco', (24, 13), (0, 0, -3), (1, 4, 6), (-4, -4, 0)); real('asaE', 'tronco', (24, 13), (-1, 0, -3), (1, 4, 6), (4, -4, 0))
    t.peca('pescoco', 'tronco', B, (-.5, -2, -1), (1, 1, 1), (0, -2, -4), infla=-.3); real('cara', 'pescoco', (0, 0), (-2, -6, -2), (4, 6, 3))
    real('bico', 'cara', (14, 0), (-2, -4, -4), (4, 2, 2)); real('barbela', 'cara', (14, 4), (-1, -2, -3), (2, 2, 2))
    for n, x in (('pD', -2), ('pE', 1)): real(n, 'corpo', (26, 0), (-1, 0, -3), (3, 5, 3), (x, 19, 1))
    t.peca('oculos', 'cara', '#15151c', (-2.5, -1, -.6), (5, 2, 1), (0, -4.4, -2)); t.peca('hasteD', 'oculos', '#15151c', (-2.6, -.6, 0), (1, 1, 3), infla=-.2); t.peca('hasteE', 'oculos', '#15151c', (1.6, -.6, 0), (1, 1, 3), infla=-.2)
    return t.salvar(p, 'galinha')


def energia(p, nome, forte, fraca):
    """tudo o que brilha de uma cor: aura, raio, bola, relâmpago, anel. "so_luz" soma cor na imagem, sem corpo"""
    t = Tela(21)
    for i in range(18): t.peca(f's{i}', 'corpo', forte if i % 2 else fraca, (-1.5, -6, -1.5), (3, 12, 3), so_luz=True)
    for n, c, l, so in (('n', '#ffffff', 2, False), ('m', forte, 4, True), ('f', fraca, 7, True)): t.peca(n, 'corpo', c, (-8, -l / 2, -l / 2), (16, l, l), brilha=True, so_luz=so)
    for n, c, l, so in (('o0', '#ffffff', 4, False), ('o1', forte, 6, True), ('o2', forte, 7, True), ('o3', fraca, 8, True)): t.peca(n, 'corpo', c, (-l / 2,) * 3, (l,) * 3, brilha=True, so_luz=so)
    for i in range(24): t.peca(f'l{i}', 'corpo', '#ffffff' if i % 2 else forte, (-.5, -7, -.5), (1, 14, 1), brilha=True)
    for i in range(20): t.peca(f'a{i}', 'corpo', fraca, (-4, -2, -.5), (8, 4, 1), so_luz=True)
    t.peca('p0', 'corpo', fraca, (-4, -4, -4), (8, 8, 8), so_luz=True); t.peca('p1', 'corpo', forte, (-2, -4, -2), (4, 8, 4), so_luz=True)
    return t.salvar(p, nome)

def meteoro(p):
    t = Tela(22)
    for i, (l, c) in enumerate(((8, '#3a2c33'), (7, '#4a343a'), (7, '#2c2228'))): t.peca(f'r{i}', 'corpo', c, (-l / 2,) * 3, (l,) * 3, giro=(i * 31, i * 47, i * 22))
    for i in range(3): t.peca(f'v{i}', f'r{i}', '#ffb14a', (-3, -1, -4.3), (6, 2, 1), brilha=True)
    for i in range(14): t.peca(f'c{i}', 'corpo', ('#ff7a22', '#c23a10', '#ffc04a')[i % 3], (-3,) * 3, (6,) * 3, so_luz=True)
    return t.salvar(p, 'meteoro')

def sol_novo(p):
    """o sol quadrado do jogo e o redondo (12 faixas giradas), com halo"""
    t = Tela(23)
    t.peca('quad', 'corpo', '#fff3d2', (-11, -5.5, 0), (22, 11, 1), brilha=True); t.peca('quadh', 'corpo', '#7a4a10', (-13, -6.5, .5), (26, 13, 1), so_luz=True)
    t.peca('disco', 'corpo', '#fff3d2', (-1, -1, 0), (2, 2, 1), brilha=True); t.peca('halo', 'corpo', '#9a5a14', (-1, -1, 1.5), (2, 2, 1), so_luz=True)
    for i in range(12): t.peca(f'd{i}', 'disco', '#fff3d2', (-13, -1.72, -i * .14), (26, 3, 1), giro=(0, 0, i * 15), infla=.22, brilha=True)
    for i in range(12): t.peca(f'h{i}', 'halo', '#9a5a14', (-1.5, -17, 0), (3, 7, 1), giro=(0, 0, i * 30), so_luz=True)
    return t.salvar(p, 'sol', 8)

def galinha_bola(p):
    """a galinha depois do conserto"""
    v = galinha(p); t = Tela(24); t.im = Image.open(p / 'galinha.png').convert('RGBA'); B = '#f6f4ee'
    v = [q for q in v['pecas'] if q['nome'] in ('bico', 'barbela')]
    t.cores = {i: 0 for i in range(2)}      # as primeiras casas já têm cor da galinha
    t.peca('bola', 'corpo', B, (-3.6, -3.6, -3.6), (7, 7, 7), (0, 18.6, 0))
    for i, d in enumerate(((10.6, 4.6, 4.6), (4.6, 10.6, 4.6), (4.6, 4.6, 10.6), (8.6, 7.4, 4.8), (8.6, 4.8, 7.4), (7.4, 8.6, 4.8), (4.8, 8.6, 7.4), (7.4, 4.8, 8.6), (4.8, 7.4, 8.6), (7.6, 7.6, 7.6))): t.peca(f'b{i}', 'bola', B, tuple(-x / 2 for x in d), d)
    for q in v: t.pecas.append(dict(q, pai='bola', eixo=[0, 2.2, -3.2]))
    for n, x in (('oD', -2.2), ('oE', 1.2)): t.peca(n, 'bola', '#14121a', (0, 0, 0), (1, 1, 1), (x, -2, -5.0))
    for n, x in (('aD', -5.9), ('aE', 4.9)): t.peca(n, 'bola', '#dcd8cc', (0, -1, -2), (1, 3, 4), (x, 0, 0))
    for n, x in (('fD', -2.2), ('fE', .8)): t.peca(n, 'bola', '#e0a33a', (0, 4.6, -2), (1, 2, 2), (x, 0, 0))
    return t.salvar(p, 'bola')

# ---------------------------------------------------------------- monstros do jogo: caixas e texturas originais (lidas do cliente instalado), com boca e sobrancelha que mexem
def do_jogo(arq):
    import zipfile
    from pathlib import Path
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as j, j.open(f'assets/minecraft/textures/entity/{arq}.png') as a: return Image.open(a).convert('RGBA').copy()
def caixa(t, nome, pai, uv, de, tam, eixo=(0, 0, 0), giro=(0, 0, 0)): t.pecas.append(dict(nome=nome, pai=pai, uv=list(uv), eixo=list(eixo), de=list(de), tam=list(tam), infla=0, giro=list(giro)))
def espelha(im, a, b, l, h, d):
    """copia um membro (caixa l x h x d) de a para b, trocando a direita pela esquerda"""
    f = lambda x, y, w, k: im.crop((x, y, x + w, y + k)).transpose(Image.FLIP_LEFT_RIGHT); (u, v), (m, n) = a, b
    for de, para, w, y, k in ((d, d, l, 0, d), (d + l, d + l, l, 0, d), (0, d + l, d, d, h), (d + l, 0, d, d, h), (d, d, l, d, h), (2 * d + l, 2 * d + l, l, d, h)): im.paste(f(u + de, v + y, w, k), (m + para, n + y))

def zumbi(p):
    t = Tela(31); im = do_jogo('zombie/zombie'); espelha(im, (40, 16), (32, 48), 4, 12, 4); espelha(im, (0, 16), (16, 48), 4, 12, 4); t.im.paste(im, (0, 0))
    for n, x in (('palpD', -3), ('palpE', 1)): t.peca(n, 'cabeca', '#5d8245', (0, 0, -.12), (2, 1, 1), (x, -4, -4), infla=.02)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#2c4420', (0, -.5, -.4), (2, 1, 1), (x, -4.6, -4), infla=-.12)
    t.peca('boca', 'cabeca', '#241010', (-1.5, 0, -.15), (3, 1, 1), (0, -2, -4), infla=-.02); t.peca('dentes', 'boca', '#d9d3a8', (-1, 0, -.22), (1, 1, 1), infla=-.25)
    return t.salvar(p, 'zumbi')

def esqueleto(p):
    t = Tela(32); im = do_jogo('skeleton/skeleton'); t.im.paste(im, (0, 208)); t.im.paste(im.crop((0, 0, 64, 16)), (0, 0)); t.im.paste(im.crop((16, 16, 40, 32)), (16, 16))
    for n, x in (('direito', 0), ('esquerdo', 0)): caixa(t, 'o' + n, n, (40, 224), (-1, -2, -1), (2, 12, 2))
    for n in ('pdireita', 'pesquerda'): caixa(t, 'o' + n, n, (0, 224), (-1, 0, -1), (2, 12, 2))
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#6e6e6e', (0, -.5, -.4), (2, 1, 1), (x, -5.0, -4), infla=-.12)
    t.peca('boca', 'cabeca', '#1c1c1e', (-2, 0, -.15), (4, 1, 1), (0, -2, -4), infla=-.02); t.peca('dentes', 'boca', '#d8d8d2', (-1.5, 0, -.22), (3, 1, 1), infla=-.27)
    return t.salvar(p, 'esqueleto')

def creeper(p):
    t = Tela(33); im = do_jogo('creeper/creeper'); t.im.paste(im, (0, 208)); Y = 208
    caixa(t, 'tronco', 'corpo', (16, Y + 16), (-4, 0, -2), (8, 12, 4), (0, 6, 0)); caixa(t, 'cara', 'corpo', (0, Y), (-4, -8, -4), (8, 8, 8), (0, 6, 0))
    for n, x, z in (('pa', -2, 4), ('pb', 2, 4), ('pc', -2, -4), ('pd', 2, -4)): caixa(t, n, 'corpo', (0, Y + 16), (-2, 0, -2), (4, 6, 4), (x, 18, z))
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cara', '#1d4a16', (0, -.5, -.4), (2, 1, 1), (x, -6.6, -4), infla=-.12)
    for n, x in (('palpD', -3), ('palpE', 1)): t.peca(n, 'cara', '#58b34a', (0, 0, -.12), (2, 2, 1), (x, -6, -4), infla=.02)
    t.peca('boca', 'cara', '#050505', (-1, 0, -.2), (2, 2, 1), (0, -3.4, -4), infla=.03)
    for n, x in (('aroD', -3.6), ('aroE', .4)):          # os óculos de professor
        t.peca(n, 'cara', '#f3d27a', (0, 0, -.9), (3, 1, 1), (x + .1, -6.8, -4), infla=-.33); t.peca(n + 'b', n, '#f3d27a', (0, 3, -.9), (3, 1, 1), infla=-.33); t.peca(n + 'c', n, '#f3d27a', (-.6, .5, -.9), (1, 3, 1), infla=-.33); t.peca(n + 'd', n, '#f3d27a', (2.6, .5, -.9), (1, 3, 1), infla=-.33)
    t.peca('ponte', 'aroD', '#f3d27a', (3, 1.3, -.9), (1, 1, 1), infla=-.36)
    return t.salvar(p, 'creeper')

def caneca(p):
    t = Tela(34); t.peca('copo', 'corpo', '#f2efe8', (-2, -5, -2), (4, 5, 4), (0, 24, 0)); t.peca('cafe', 'copo', '#4a2a14', (-1.5, -5.2, -1.5), (3, 1, 3), infla=.1); t.peca('alca', 'copo', '#f2efe8', (-.5, -4, -3.4), (1, 3, 1)); t.peca('alcb', 'copo', '#f2efe8', (-.5, -4, -3), (1, 1, 1)); t.peca('alcc', 'copo', '#f2efe8', (-.5, -2, -3), (1, 1, 1)); t.peca('faixa', 'copo', '#c8412e', (-2, -3.4, -2), (4, 1, 4), infla=.06)
    return t.salvar(p, 'caneca')

def gotas(p):
    t = Tela(35)
    for i in range(14): t.peca(f'g{i}', 'corpo', '#5a3418', (-.5, -.5, -.5), (1, 1, 1))
    t.peca('poca', 'corpo', '#4a2a14', (-4, -1, -4), (8, 1, 8)); return t.salvar(p, 'gotas')

def pistola(p):
    """arma de brinquedo em blocos"""
    t = Tela(36); t.peca('base', 'corpo', '#3a3d44', (-1, -3, -8), (2, 3, 9), (0, 24, 0)); t.peca('trilho', 'base', '#565b66', (-1, -4, -8.5), (2, 1, 9), infla=.05); t.peca('cabo', 'base', '#6b4526', (-1, -.4, -.6), (2, 5, 2), giro=(14, 0, 0)); t.peca('gat', 'base', '#24262b', (-.5, 0, -2.6), (1, 1, 1)); t.peca('mira', 'base', '#24262b', (-.5, -5, -8), (1, 1, 1))
    t.peca('fogo', 'base', '#fff2a0', (-2, -4, -13), (4, 4, 4), brilha=True); t.peca('fogob', 'base', '#ff8a1e', (-3.5, -5.5, -15), (7, 7, 7), so_luz=True)
    return t.salvar(p, 'pistola')

# ---------------------------------------------------------------- estilo novo: conversa em primeira pessoa
def simbolos(p):
    """símbolos de anime em 3D: veia de raiva, exclamação, gota, coração"""
    t = Tela(42)
    for n, c in (('veia', '#e8263c'), ('excl', '#ffd21f'), ('gota', '#5bc0ff'), ('cora', '#ff5b8f')): t.peca(n, 'corpo', c, (-.5, -.5, -.5), (1, 1, 1), infla=-.45)
    for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): t.peca(f'v{i}a', 'veia', '#e8263c', (min(x, x * 3.2), y * 1 - .5, -.6), (2.2, 1, 1), brilha=True); t.peca(f'v{i}b', 'veia', '#e8263c', (x - .5, min(y, y * 3.2), -.6), (1, 2.2, 1), brilha=True)
    t.peca('e0', 'excl', '#ffd21f', (-1, -5, -1), (2, 6, 2), brilha=True); t.peca('e1', 'excl', '#ffd21f', (-1, 2, -1), (2, 2, 2), brilha=True)
    t.peca('g0', 'gota', '#5bc0ff', (-2, -1, -1), (4, 4, 2), brilha=True); t.peca('g1', 'gota', '#5bc0ff', (-1, -3, -1), (2, 2, 2), brilha=True); t.peca('g2', 'gota', '#5bc0ff', (-.5, -4.4, -.5), (1, 2, 1), brilha=True); t.peca('g3', 'gota', '#ffffff', (-1.3, 0, -1.3), (1, 1, 1), brilha=True)
    for i, (x, y, w, h) in enumerate(((-3, -2, 2, 2), (1, -2, 2, 2), (-3, -1, 6, 2), (-2, 1, 4, 1), (-1, 2, 2, 1))): t.peca(f'c{i}', 'cora', '#ff5b8f', (x, y, -1), (w, h, 2), brilha=True)
    return t.salvar(p, 'simbolos')

def corado(p, nome, meio=.9, topo=0):
    """rosa em degradê nas duas bochechas com risquinhos por cima; meio = altura do rosa mais forte (0 a 1)"""
    from PIL import ImageFilter
    W, H = 1536, 768; import math as _m
    im = Image.new('RGBA', (W, H)); px = im.load()
    for x in range(0, W, 3):
        for y in range(0, H, 3):
            u, v = x / W, y / H; a = 0
            for cx in (.22, .78): d = _m.hypot((u - cx) / .27, (v - meio) / .62); a = max(a, (1 - min(1, d)) ** .8)
            geral = .20 * min(1, v * 2); a = min(1, geral + .92 * a); c = (255, int(168 - 66 * a), int(172 - 44 * a), int(222 * a))
            for i in range(3):
                for j in range(3): px[x + i, y + j] = c
    im = im.filter(ImageFilter.GaussianBlur(9)); r = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(r); rn = random.Random(3)
    for cx in (.22, .78):
        for fila, y in enumerate((.36, .60, .84)):
            for k in range(6 - (fila == 0)):
                x = (cx - .17 + k * .066 + fila * .018) * W; yy = (y + rn.uniform(-.03, .03)) * H; t = 62 + rn.uniform(-9, 9)
                if topo and fila == 0: continue
                d.line((x - t * .55, yy + t, x + t * .55, yy - t), fill=(206, 38, 78, 215), width=9)
    r = r.filter(ImageFilter.GaussianBlur(2.2)); im.alpha_composite(r); im.resize((768, 384), Image.LANCZOS).save(p / nome)

def gota_desenhada(p, nome):
    """gota de vergonha em pixels, meio transparente, colada no cabelo"""
    D = ['....#....', '....#....', '...###...', '...#o#...', '..##o##..', '..#ooo#..', '.##ooo##.', '.#ooooo#.', '#oowoooo#', '#owwoooo#', '#owooooo#', '.#ooooo#.', '..#####..']
    im = Image.new('RGBA', (9, 13)); C = {'#': (126, 178, 222, 235), 'o': (178, 222, 244, 220), 'w': (240, 251, 255, 245)}
    for y, l in enumerate(D):
        for x, c in enumerate(l):
            if c in C: im.putpixel((x, y), C[c])
    im.resize((144, 208), 0).save(p / nome)
def colar(v, nome, arq, x, y, larg, alt, z, pai='cabeca'): v.setdefault('adesivos', []).append(dict(nome=nome, arquivo=arq, pai=pai, x=x, y=y, larg=larg, alt=alt, z=z))

def moca(p, skin):
    """a skin mandada para a personagem do estilo novo: o rosto troca inteiro (aberto, fechado), sem dobrar nada; o corado é desenho em alta resolução"""
    t = Tela(43); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0)); PELE = '#b9a494'
    for n, x in (('fechD', -3), ('fechE', 1)): t.peca(n, 'cabeca', PELE, (0, 0, -.02), (2, 3, 1), (x, -4, -4), infla=.012); t.peca('lin' + n[-1], n, '#281812', (0, 1, -.05), (2, 1, 1), infla=.014); t.peca('pon' + n[-1], n, '#281812', (-.35 if x < 0 else 1.35, 1.6, -.05), (1, 1, 1), infla=-.16)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#281812', (0, -.5, -.55), (2, 1, 1), (x, -4.7, -4), infla=-.2)
    t.peca('boca', 'cabeca', '#6e2a30', (-.75, 0, -.06), (1.5, 1, 1), (0, -1, -4), infla=-.02)
    v = t.salvar(p, 'moca'); v['fino'] = True; corado(p, 'corado.png'); corado(p, 'corado_a.png', 1.0, 1); gota_desenhada(p, 'gota.png')
    colar(v, 'corF', 'corado.png', -3.4, -2.3, 6.8, 2.3, -4.1); colar(v, 'corA', 'corado_a.png', -3.4, -1.5, 6.8, 1.5, -4.1); colar(v, 'gota', 'gota.png', 2.3, -7.2, 1.35, 1.95, -4.62); return v

def voce_novo(p, skin):
    """a skin nova de quem filma, com o rosto do estilo novo (cenas/voce/skin.png)"""
    t = Tela(44); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0)); hum = t.im.getpixel((14, 13))[:3] == (255, 255, 255); PELE, SOB, BOCA, OY = ('#f4cbb0', '#6d6680', '#7a2f38', -4) if hum else ('#d9d2dc', '#241f2b', '#3a1a24', -5)      # skin humana: olho uma linha mais baixo e boca na última linha; a boca pintada sai, porque a do boneco mexe
    if hum: [t.im.putpixel((x, 15), t.im.getpixel((10, 15))) for x in (11, 12)]
    for n, x in (('fechD', -3), ('fechE', 1)): t.peca(n, 'cabeca', PELE, (0, 0, -.02), (2, 2, 1), (x, OY, -4), infla=.012); t.peca('lin' + n[-1], n, '#241f2b' if not hum else '#4a4258', (0, 1, -.05), (2, 1, 1), infla=.014)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', SOB, (0, -.5, -.55), (2, 1, 1), (x, OY - .6, -4), infla=-.2)
    t.peca('boca', 'cabeca', BOCA, (-1, 0, -.06), (2, 1, 1), (0, -1.45 if hum else -2, -4), infla=-.02)
    v = t.salvar(p, 'voce'); corado(p, 'corado_v.png'); gota_desenhada(p, 'gota.png')
    for n in ('corF', 'corA'): colar(v, n, 'corado_v.png', -2.6, -3, 5.2, 2.2, -4.1)
    colar(v, 'gota', 'gota.png', 2.3, -7.2, 1.35, 1.95, -4.62); return v

def aldeao(p, nome, profissao):
    """o aldeão do jogo (corpo, roupa da planície e profissão), com os braços cruzados de sempre"""
    t = Tela(45); im = do_jogo('villager/villager'); im.alpha_composite(do_jogo('villager/type/plains')); im.alpha_composite(do_jogo(f'villager/profession/{profissao}')); t.im.paste(im, (0, 192)); Y = 192
    caixa(t, 'cara', 'corpo', (0, Y), (-4, -10, -4), (8, 10, 8)); caixa(t, 'nariz', 'cara', (24, Y), (-1, -1, -6), (2, 4, 2), (0, -2, 0)); t.pecas.append(dict(nome='chapeu', pai='cara', uv=[32, Y], eixo=[0, 0, 0], de=[-4, -10, -4], tam=[8, 10, 8], infla=.51, giro=[0, 0, 0]))
    caixa(t, 'tronco', 'corpo', (16, Y + 20), (-4, 0, -3), (8, 12, 6)); t.pecas.append(dict(nome='roupa', pai='tronco', uv=[0, Y + 38], eixo=[0, 0, 0], de=[-4, 0, -3], tam=[8, 20, 6], infla=.5, giro=[0, 0, 0]))
    caixa(t, 'bracos', 'corpo', (44, Y + 22), (-8, -2, -2), (4, 8, 4), (0, 3, -1), (-43, 0, 0)); caixa(t, 'bracoe', 'bracos', (44, Y + 22), (4, -2, -2), (4, 8, 4)); caixa(t, 'maos', 'bracos', (40, Y + 38), (-4, 2, -2), (8, 4, 4))
    for n, x in (('pD', -2), ('pE', 2)): caixa(t, n, 'corpo', (0, Y + 22), (-2, 0, -2), (4, 12, 4), (x, 12, 0))
    return t.salvar(p, nome)

def placa(p, nome, faces, larg=24, alt=18):
    """placa grande de madeira com letra em relevo. faces: {nome do texto: [(linha, cor, tamanho), ...]}; no roteiro, a escala x de "<texto><i>" mostra ou esconde"""
    from PIL import ImageFont
    from pathlib import Path
    t = Tela(46); n = 4; h = alt / n
    t.peca('tab', 'corpo', '#7a5630', (-larg / 2, -alt / 2, -.4), (larg, alt if alt + 1 <= 16 else 14, .8), (0, 24, 0), infla=-.3)
    for i in range(n): t.peca(f'r{i}', 'tab', ('#a87c4a', '#9c7142', '#b08350', '#a37745')[i], (-larg / 2, -alt / 2 + i * h, -.6), (larg, h - .25, 1.2))
    v = t.salvar(p, nome); f = lambda k: ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), k); W, H = 1024, int(1024 * alt / larg)
    for q, linhas in faces.items():
        for suf in 'sl':
            im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); y = H / (len(linhas) + 1) * (.92 if len(linhas) > 1 else 1)
            for i, (s, c, k) in enumerate(linhas):
                while d.textlength(s, font=f(k)) > W * .88: k -= 4
                d.text((W / 2, y * (i + 1) + (H * .04 * i)), s, font=f(k), anchor='mm', fill='#3a2412' if suf == 's' else c, stroke_width=16 if suf == 's' else 0, stroke_fill='#3a2412')
            im.save(p / f'{nome}_{q}_{suf}.png')
        for i in range(5): colar(v, f'{q}{i}', f'{nome}_{q}_{"l" if i == 4 else "s"}.png', -larg / 2, -alt / 2, larg, alt, -.75 - i * .22, 'tab')
    return v

def so_bracos(p, skin):
    """os braços de quem filma, para a visão em primeira pessoa"""
    t = Tela(47); im = Image.open(skin).convert('RGBA')
    for c in ((40, 16, 56, 32), (40, 32, 56, 48), (32, 48, 48, 64), (48, 48, 64, 64)): t.im.paste(im.crop(c), c[:2])
    return t.salvar(p, 'bracos')

def juca_novo(p, skin, detetive=False):
    """Juca com o rosto do estilo novo: olho que troca, sobrancelha, boca e corado"""
    t = Tela(48); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0)); PELE = '#d2b6ae'
    for n, x in (('fechD', -3), ('fechE', 1)): t.peca(n, 'cabeca', PELE, (0, 0, -.02), (2, 3, 1), (x, -4, -4), infla=.012); t.peca('lin' + n[-1], n, '#1c1a18', (0, 1.4, -.05), (2, 1, 1), infla=.0)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#1c1a18', (0, -.5, -.55), (2, 1, 1), (x, -4.5, -4), infla=-.16)
    t.peca('boca', 'cabeca', '#5a2226', (-.9, 0, -.06), (1.8, 1, 1), (0, -1, -4), infla=-.02)
    if detetive: chapeu_em(t, 'cabeca', -8); [t.peca(n, 'corpo', c, de, tam, infla=i) for n, c, de, tam, i in (('casaco', '#a8834e', (-4, 0, -2), (8, 12, 4), .32), ('golaD', '#8a6a3c', (-3.4, -.4, -2.6), (3, 5, 1), 0), ('golaE', '#8a6a3c', (.4, -.4, -2.6), (3, 5, 1), 0), ('cinto', '#4a3420', (-4, 8, -2), (8, 1, 4), .4), ('fivel', '#e8c94a', (-1, 7.6, -2.7), (2, 2, 1), -.1))]
    v = t.salvar(p, 'juca'); v['fino'] = True; corado(p, 'corado_j.png', 1.0, 1); gota_desenhada(p, 'gota.png')
    for n in ('corF', 'corA'): colar(v, n, 'corado_j.png', -3.4, -1.7, 6.8, 1.7, -4.1)
    colar(v, 'gota', 'gota.png', 2.3, -7.2, 1.35, 1.95, -4.62); return v

def bolsa(p):
    """bolsa de couro com tampa que fecha"""
    t = Tela(49); t.peca('saco', 'corpo', '#8a5a2c', (-5, -7, -3.5), (10, 7, 7), (0, 24, 0)); t.peca('boca', 'saco', '#3a2412', (-4.4, -7.3, -2.9), (9, 1, 6)); t.peca('tampa', 'saco', '#a06c38', (-5.2, -.6, -7.6), (10, 1, 8), (0, -7, 3.8), infla=.1); t.peca('fivela', 'tampa', '#e8c94a', (-1, -.8, -8), (2, 2, 1)); t.peca('alca', 'saco', '#6e4620', (-5.6, -10, -.5), (1, 6, 1)); t.peca('alcb', 'saco', '#6e4620', (4.6, -10, -.5), (1, 6, 1)); t.peca('alcc', 'saco', '#6e4620', (-5.6, -11, -.5), (11, 1, 1))
    return t.salvar(p, 'bolsa')

def bloco_do_jogo(n):
    import zipfile
    from pathlib import Path
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as j, j.open(f'assets/minecraft/textures/block/{n}.png') as a: return Image.open(a).convert('RGBA').copy()
def bolo(p, skin, nome='bolo', so=None, escrito='SHED'):
    """bolo do jogo com cobertura escrita: liso na frente, a cara de quem filma num lado e o nome dele (escrito) atrás. Sem a peça "canto" aparece o miolo de pedra. so='canto' faz a fatia solta"""
    from PIL import ImageFont
    from pathlib import Path
    t = Tela(50); lado, topo, pedra = bloco_do_jogo('cake_side').crop((1, 8, 15, 16)), bloco_do_jogo('cake_top').crop((1, 1, 15, 15)), bloco_do_jogo('cobblestone')
    def caixote(n, uv, de, tam, corte={}, eixo=(0, 24, 0), pai='corpo'):
        u, v = uv; w, h, d = tam
        for q, (x, y, a, b) in dict(cima=(d, 0, w, d), baixo=(d + w, 0, w, d), dir=(0, d, d, h), frente=(d, d, w, h), esq=(d + w, d, d, h), tras=(2 * d + w, d, w, h)).items(): t.im.paste((topo if q in ('cima', 'baixo') else lado).resize((14, 14 if q in ('cima', 'baixo') else 8)).crop((0, 0, a, b)), (u + x, v + y))
        for q, (x, a) in corte.items(): t.im.paste(pedra.crop((0, 0, a, h)), (u + x, v + d))
        caixa(t, n, pai, uv, de, tam, eixo)
    if so: caixote('canto', (0, 210), (-3.5, -8, -3.5), (7, 8, 7), dict(tras=(21, 7), dir=(0, 7))); return t.salvar(p, nome)
    t.peca('eixo', 'corpo', '#f4efe6', (-.5, -4, -.5), (1, 1, 1), (0, 24, 0), infla=-.3)
    caixote('fundo', (0, 194), (-7, -8, 0), (14, 8, 7), dict(frente=(14, 7)), (0, 0, 0), 'eixo'); caixote('frente', (0, 210), (-7, -8, -7), (7, 8, 7), dict(esq=(14, 7)), (0, 0, 0), 'eixo'); caixote('canto', (30, 210), (0, -8, -7), (7, 8, 7), dict(tras=(21, 7), dir=(0, 7)), (0, 0, 0), 'eixo')
    for n, g in (('l0', 0), ('l1', 90), ('l2', 180)): t.peca(n, 'corpo', '#f4efe6', (-.5, -4, -.5), (1, 1, 1), (0, 24, 0), giro=(0, g, 0), infla=-.3)
    v = t.salvar(p, nome); f = ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), 230)
    im = Image.new('RGBA', (1024, 512)); d = ImageDraw.Draw(im); f = next(g for g in (ImageFont.truetype(f.path, k) for k in range(260, 90, -4)) if d.textlength(escrito, font=g) < 900); d.text((512, 262), escrito, font=f, anchor='mm', fill='#ff4f86', stroke_width=26, stroke_fill='#ffffff'); im.save(p / 'bolo_nome.png')
    im = Image.new('RGBA', (400, 400)); d = ImageDraw.Draw(im); d.rounded_rectangle((4, 4, 396, 396), 46, fill='#ff7aa5'); sk = Image.open(skin).convert('RGBA'); c = sk.crop((8, 8, 16, 16)); c.alpha_composite(sk.crop((40, 8, 48, 16))); im.paste(c.resize((336, 336), 0), (32, 32)); im.save(p / 'bolo_cara.png')
    im = Image.new('RGBA', (400, 400)); d = ImageDraw.Draw(im); C = ['.##.##.', '#######', '#######', '.#####.', '..###..', '...#...']
    for cor_, g in (('#ffffff', 12), ('#ff4f86', 0)):
        for y, l in enumerate(C):
            for x, q in enumerate(l):
                if q == '#': d.rectangle((25 + x * 50 - g, 50 + y * 50 - g, 74 + x * 50 + g, 99 + y * 50 + g), fill=cor_)
    im.save(p / 'bolo_cora.png')
    colar(v, 'cora', 'bolo_cora.png', -5.6, -6.6, 5, 5, -7.12, 'l0'); colar(v, 'cara', 'bolo_cara.png', -3.7, -7.7, 7.4, 7.4, -7.12, 'l1'); colar(v, 'nome', 'bolo_nome.png', -6.9, -7.6, 13.8, 6.9, -7.12, 'l2'); return v

def item_do_jogo(n):
    import zipfile
    from pathlib import Path
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as j, j.open(f'assets/minecraft/textures/item/{n}.png') as a: return Image.open(a).convert('RGBA').copy()
def de_frente(skin, fino=True):
    """a skin desenhada de frente, 16 x 32"""
    s = Image.open(skin).convert('RGBA'); a = 3 if fino else 4; im = Image.new('RGBA', (16, 32)); c = lambda x, y, w, h: s.crop((x, y, x + w, y + h))
    for x, y, w, h, px, py in ((4, 20, 4, 12, 4, 20), (20, 52, 4, 12, 8, 20), (20, 20, 8, 12, 4, 8), (44, 20, a, 12, 4 - a, 8), (36, 52, a, 12, 12, 8), (8, 8, 8, 8, 4, 0), (40, 8, 8, 8, 4, 0), (20, 36, 8, 12, 4, 8), (44, 36, a, 12, 4 - a, 8), (52, 52, a, 12, 12, 8)): q = c(x, y, w, h); im.alpha_composite(q, (px, py))
    return im
def retrato(p, nome, a, b, meio):
    """quadro de parede: os dois pequenos puxando a mesma coisa (item do jogo)"""
    t = Tela(51); t.peca('tab', 'corpo', '#6b4423', (-11, -8.5, -.4), (22, 14, .8), (0, 24, 0)); t.peca('tac', 'tab', '#6b4423', (-11, 4.5, -.4), (22, 4, .8)); v = t.salvar(p, nome)
    im = Image.new('RGBA', (80, 60), '#9fd3f2'); d = ImageDraw.Draw(im); r = random.Random(4)
    for x in range(80):
        for y in range(44, 60): im.putpixel((x, y), tom(hexa('#6fae4a'), r.uniform(.9, 1.1)))
    d.rectangle((6, 8, 24, 12), fill='#ffffff'); d.rectangle((11, 5, 20, 9), fill='#ffffff'); d.rectangle((58, 14, 72, 17), fill='#ffffff')
    for q, x in ((a, 8), (b, 50)): im.alpha_composite(de_frente(q).resize((22, 44), 0), (x, 11))
    im.alpha_composite(item_do_jogo(meio).resize((26, 26), 0), (27, 22)); g = Image.new('RGBA', (88, 68), '#e8c25a'); g.paste(im, (4, 4)); g.resize((880, 680), 0).save(p / f'{nome}_foto.png'); colar(v, 'foto', f'{nome}_foto.png', -11, -8.5, 22, 17, -.6, 'tab'); return v
def caderno(p, escrito):
    from PIL import ImageFont
    from pathlib import Path
    t = Tela(52); t.peca('tab', 'corpo', '#e2487f', (-5, -7, -.8), (10, 14, .6), (0, 24, 0)); t.peca('pag', 'tab', '#fbf6ea', (-4.6, -6.7, -.3), (9, 13, 1)); t.peca('tras', 'tab', '#c23566', (-5, -7, .7), (10, 14, .5)); v = t.salvar(p, 'caderno')
    im = Image.new('RGBA', (500, 700)); d = ImageDraw.Draw(im); f = ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), 128); d.rounded_rectangle((40, 70, 460, 250), 24, fill='#fff7e6'); d.text((250, 158), escrito, font=f, anchor='mm', fill='#c23566')
    for g, c in ((14, '#ffffff'), (0, '#ff2f6d')):
        for y, l in enumerate(('.##.##.', '#######', '#######', '.#####.', '..###..', '...#...')):
            for x, q in enumerate(l):
                if q == '#': d.rectangle((75 + x * 50 - g, 330 + y * 50 - g, 124 + x * 50 + g, 379 + y * 50 + g), fill=c)
    im.save(p / 'caderno_capa.png'); colar(v, 'capa', 'caderno_capa.png', -5, -7, 10, 14, -.95, 'tab'); return v

def vaca(p):
    """a vaca do jogo; "cab" mexe a cabeça"""
    t = Tela(53); t.im.paste(do_jogo('cow/cow'), (0, 208)); Y = 208
    caixa(t, 'cab', 'corpo', (0, Y), (-4, -4, -6), (8, 8, 6), (0, 4, -8)); caixa(t, 'ch1', 'cab', (22, Y), (-5, -5, -4), (1, 3, 1)); caixa(t, 'ch2', 'cab', (22, Y), (4, -5, -4), (1, 3, 1))
    caixa(t, 'tronco', 'corpo', (18, Y + 4), (-6, -10, -7), (12, 18, 10), (0, 5, 2), (90, 0, 0)); caixa(t, 'ubere', 'tronco', (52, Y), (-2, 2, -8), (4, 6, 1))
    for n, x, z in (('p1', -4, 7), ('p2', 4, 7), ('p3', -4, -6), ('p4', 4, -6)): caixa(t, n, 'corpo', (0, Y + 16), (-2, 0, -2), (4, 12, 4), (x, 12, z))
    return t.salvar(p, 'vaca')
def cleber(p):
    """o peixe do Juca, no balde, com cara de poucos amigos. "peixe" mexe ele; "sD"/"sE" são as sobrancelhas"""
    t = Tela(54); F, F2 = '#d9b48a', '#a97a4e'
    t.peca('balde', 'corpo', '#b9bec6', (-4, -7, -4), (8, 7, 8), (0, 24, 0)); t.peca('aro', 'balde', '#8d939c', (-4.4, -8, -4.4), (9, 1, 9), infla=-.05); t.peca('agua', 'balde', '#3f86e0', (-3.6, -7.6, -3.6), (7, 1, 7), infla=.05); t.peca('alcD', 'balde', '#7b818a', (-5, -7.6, -.5), (1, 4, 1), infla=-.1); t.peca('alcE', 'balde', '#7b818a', (4, -7.6, -.5), (1, 4, 1), infla=-.1)
    t.peca('peixe', 'balde', F, (-2.5, -9, -2), (5, 9, 4), (0, -6.5, 0)); t.peca('barr', 'peixe', '#f2e2c4', (-1.5, -5, -2.2), (3, 5, 1), infla=-.05); t.peca('dorso', 'peixe', F2, (-2.6, -9.6, -1), (5, 1, 3), infla=.06); t.peca('crista', 'peixe', F2, (-.5, -11.2, -.5), (1, 3, 2))
    for n, x in (('D', -2.7), ('E', .7)): t.peca('o' + n, 'peixe', '#ffffff', (x, -7.6, -2.5), (2, 2, 1), infla=.05); t.peca('pu' + n, 'o' + n, '#15151c', (x + (.7 if n == 'D' else .3), -6.9, -2.75), (1, 1, 1), infla=-.02); t.peca('s' + n, 'peixe', '#5e3d20', (-1.2, -.5, -.5), (2.4, 1, 1), (x + 1, -8.1, -2.6), infla=-.12)
    t.peca('boca', 'peixe', '#6e3a2a', (-1, -4.7, -2.4), (2, 1, 1), infla=-.18)
    for n, x in (('nD', -4.2), ('nE', 2.2)): t.peca(n, 'peixe', F2, (0 if x > 0 else 0, -.5, -.5), (2, 3, 1), (x, -4, 0), infla=-.05)
    return t.salvar(p, 'cleber')
def lista(p, n=22):
    """folha das regras na mão ("fol") e a tira que corre pelo chão ("t0"...)"""
    from PIL import ImageFont
    from pathlib import Path
    t = Tela(55); t.peca('fol', 'corpo', '#f6ecd2', (-5, -7, -.3), (10, 14, .6), (0, 24, 0)); t.peca('rolo', 'fol', '#d8c49a', (-5.6, -8, -1), (11, 2, 2))
    for i in range(n): t.peca(f't{i}', 'corpo', '#f6ecd2', (-5, -7, -.2), (10, 14, .4), (0, 23.6, -i * 16.), giro=(-90, 0, 0))
    v = t.salvar(p, 'lista'); f = lambda k: ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), k); r = random.Random(6)
    for nome, alt, topo in (('fol', 700, 1), ('tira', 800, 0)):
        im = Image.new('RGBA', (500, alt)); d = ImageDraw.Draw(im); y = 60
        if topo: d.text((250, 110), 'REGRAS', font=f(100), anchor='mm', fill='#b3202c'); y = 200
        k = 1
        while y < alt - 40:
            d.text((62, y + 8), str(r.randint(3, 480) if not topo else k), font=f(34), anchor='mm', fill='#b3202c'); x = 110
            while x < 430: w = r.randint(24, 84); d.rounded_rectangle((x, y, min(x + w, 450), y + 15), 7, fill='#4a3a2c'); x += w + 16
            y += 58; k += 1
        im.save(p / f'lista_{nome}.png')
    colar(v, 'fold', 'lista_fol.png', -5, -7, 10, 14, -.45, 'fol')
    for i in range(n): colar(v, f'd{i}', 'lista_tira.png', -5, -7, 10, 14, -.35, f't{i}')
    return v
def trena(p):
    t = Tela(56); t.peca('caixa', 'corpo', '#e8442e', (-2.5, -5, -2), (5, 5, 4), (0, 24, 0)); t.peca('tampa', 'caixa', '#2c2f36', (-1.5, -4, -2.4), (3, 3, 1), infla=-.1); t.peca('fita', 'corpo', '#ffd21f', (-1, -.5, 0), (2, 1, 14), (0, 24, 0), infla=-.3)
    return t.salvar(p, 'trena')

def vulto(p):
    """sombra comprida de olhos brancos; "olD"/"olE" abrem os olhos"""
    t = Tela(57)
    for parte in t.CAIXAS: t.tudo(parte, '#0b0b10', .25)
    for n, x in (('olD', -3), ('olE', 1)): t.peca(n, 'cabeca', '#ffffff', (0, -1, -.3), (2, 2, 1), (x, -4, -4), infla=-.02, brilha=True)
    t.peca('riso', 'cabeca', '#ffffff', (-2.5, -.5, -.3), (5, 1, 1), (0, -1.4, -4), infla=-.2, brilha=True); v = t.salvar(p, 'vulto', 1.22); v['fino'] = True; return v
def bau(p):
    t = Tela(58); t.im.paste(do_jogo('chest/normal'), (0, 192)); Y = 192
    caixa(t, 'fundo', 'corpo', (0, Y + 19), (-7, -10, -7), (14, 10, 14), (0, 24, 0), (0, 0, 0)); caixa(t, 'tampa', 'corpo', (0, Y), (-7, -5, -14), (14, 5, 14), (0, 14, 7)); caixa(t, 'trava', 'tampa', (0, Y), (-1, -2, -15), (2, 4, 1)); return t.salvar(p, 'bau')
def retrato_medo(p):
    """foto velha de família: "fa" três pessoas, "fb" aparece mais uma atrás, "fc" ela está bem na frente"""
    t = Tela(59); t.peca('tab', 'corpo', '#3a2616', (-9, -7.5, -.4), (18, 14, .8), (0, 24, 0)); t.peca('tac', 'tab', '#3a2616', (-9, 4.6, -.4), (18, 5, .8)); v = t.salvar(p, 'retrato_medo'); r = random.Random(9)
    pes = []
    for n in ('wide/steve', 'slim/alex', 'wide/zuri'): do_jogo('player/' + n).save(p / 'tmp_skin.png'); pes.append(de_frente(p / 'tmp_skin.png', 'slim' in n))
    vu = Image.new('RGBA', (16, 32)); d = ImageDraw.Draw(vu); [d.rectangle(q, fill=(6, 6, 8, 255)) for q in ((4, 0, 11, 7), (4, 8, 11, 19), (1, 8, 3, 21), (12, 8, 14, 21), (4, 20, 7, 31), (8, 20, 11, 31))]; [d.rectangle(q, fill=(255, 255, 255, 255)) for q in ((5, 3, 6, 4), (9, 3, 10, 4))]
    for nome in 'abc':
        im = Image.new('RGBA', (72, 76), '#6a5a48'); d = ImageDraw.Draw(im); d.rectangle((0, 58, 72, 76), fill='#4a3c30'); d.rectangle((6, 6, 24, 34), fill='#8d7c66'); d.rectangle((14, 6, 15, 34), fill='#5c4c3c'); d.rectangle((6, 19, 24, 20), fill='#5c4c3c')
        if nome == 'b': im.alpha_composite(vu.resize((24, 48), 0), (45, 6))
        for q, x in zip(pes, (4, 25, 46)): im.alpha_composite(q.resize((20, 40), 0), (x, 27))
        if nome == 'c': im.alpha_composite(vu.resize((52, 104), 0), (10, 6))
        g = im.convert('L'); px = im.load()
        for y in range(76):
            for x in range(72): l = g.getpixel((x, y)) * r.uniform(.92, 1.06) * (1 - .4 * ((x - 36) ** 2 / 1296 + (y - 38) ** 2 / 1444) * .8); px[x, y] = (min(255, int(l * 1.05)), min(255, int(l * .9)), min(255, int(l * .66)), 255)
        q = Image.new('RGBA', (80, 84), '#7a5a22'); q.paste(im, (4, 4)); q.resize((800, 840), 0).save(p / f'medo_{nome}.png'); colar(v, 'f' + nome, f'medo_{nome}.png', -9, -7.5, 18, 17.5, -.6 - .02 * 'abc'.index(nome), 'tab')
    return v

def leque(p):
    """leque gigante de papel: cabo e nove varetas abertas"""
    t = Tela(60); t.peca('cabo', 'corpo', '#7a4a24', (-1, -1, -1), (2, 9, 2), (0, 24, 0))
    for i in range(9): g = -64 + i * 16; t.peca(f'v{i}', 'cabo', '#f7efe0' if i % 2 else '#ff7aa5', (-2.6, -14, -.3 - .04 * i), (5, 13, .6), giro=(0, 0, g)); t.peca(f'w{i}', 'cabo', '#8a5a2c', (-.5, -15, -.7), (1, 14, .4), giro=(0, 0, g))
    t.peca('sol', 'cabo', '#e8344e', (-3, -11, -1.0), (6, 6, .5)); return t.salvar(p, 'leque')
def buzina(p):
    t = Tela(61); t.peca('tubo', 'corpo', '#e8c03a', (-.7, -.7, -5), (1.4, 1, 7), (0, 24, 0)); t.peca('boca1', 'tubo', '#e8c03a', (-1.6, -1.6, -7), (3, 3, 2)); t.peca('boca2', 'tubo', '#f6d860', (-2.6, -2.6, -8.4), (5, 5, 1.4)); t.peca('pera', 'tubo', '#1d1d24', (-1.7, -1.7, 2), (3.4, 3, 4)); return t.salvar(p, 'buzina')

def chapeu_em(t, pai, y):
    t.peca('aba', pai, '#8a6a3c', (-6, -1, -6), (12, 1, 12), (0, y + .6, 0)); t.peca('copa', 'aba', '#a8834e', (-4.4, -5, -4.4), (9, 4, 9), infla=.05); t.peca('fitah', 'aba', '#3a2a1a', (-4.6, -2.2, -4.6), (9, 1, 9), infla=.12); t.peca('vinco', 'copa', '#8a6a3c', (-1, -5.5, -3), (2, 1, 6))
def chapeu(p):
    t = Tela(62); t.peca('eixo', 'corpo', '#8a6a3c', (-.5, -.5, -.5), (1, 1, 1), (0, 24, 0)); chapeu_em(t, 'eixo', 0); return t.salvar(p, 'chapeu')
def lupa(p):
    t = Tela(63); t.peca('cabo', 'corpo', '#6a3f1e', (-.8, 4, -.8), (1.6, 7, 1.6), (0, 24, 0))
    for i in range(12): a = i * 30; t.peca(f'r{i}', 'corpo', '#d8b23c', (-1.3, -4.6, -.6), (2.6, 1, 1.2), (0, 24, 0), giro=(0, 0, a))
    t.peca('vidro', 'corpo', '#20384a', (-3.6, -3.6, 0), (7, 7, .2), (0, 24, 0), so_luz=True); return t.salvar(p, 'lupa')
def desenho_cleber(k=1):
    im = Image.new('RGBA', (60, 60)); d = ImageDraw.Draw(im); d.rectangle((18, 8, 42, 54), fill='#d9b48a'); d.rectangle((24, 30, 36, 54), fill='#f2e2c4'); d.rectangle((28, 0, 32, 8), fill='#a97a4e'); d.rectangle((18, 6, 42, 10), fill='#a97a4e')
    for x in (15, 33): d.rectangle((x, 15, x + 12, 26), fill='#ffffff'); d.rectangle((x + 4, 18, x + 9, 24), fill='#15151c')
    d.line((14, 9, 27, 15), fill='#5e3d20', width=4); d.line((46, 9, 33, 15), fill='#5e3d20', width=4); d.rectangle((26, 33, 34, 36), fill='#6e3a2a'); d.rectangle((8, 34, 17, 46), fill='#a97a4e'); d.rectangle((43, 34, 52, 46), fill='#a97a4e'); return im
def cartaz(p):
    """PROCURA-SE com a cara do Cléber"""
    from PIL import ImageFont
    from pathlib import Path
    t = Tela(64); t.peca('tab', 'corpo', '#efe2bf', (-5, -7, -.15), (10, 14, .3), (0, 24, 0)); v = t.salvar(p, 'cartaz'); f = lambda k: ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), k)
    im = Image.new('RGBA', (500, 700), '#f2e6c6'); d = ImageDraw.Draw(im); d.rectangle((12, 12, 488, 688), outline='#7a5a30', width=8); d.text((250, 82), 'PROCURA-SE', font=f(70), anchor='mm', fill='#b3202c'); d.rectangle((90, 140, 410, 470), fill='#bfe0ee', outline='#7a5a30', width=6); im.alpha_composite(desenho_cleber().resize((300, 300), 0), (100, 156)); d.text((250, 528), 'CLÉBER', font=f(76), anchor='mm', fill='#2c2118'); d.text((250, 596), 'RECOMPENSA:', font=f(38), anchor='mm', fill='#2c2118'); d.text((250, 646), '1 BISCOITO', font=f(48), anchor='mm', fill='#b3202c')
    im.save(p / 'cartaz_f.png'); colar(v, 'f', 'cartaz_f.png', -5, -7, 10, 14, -.32, 'tab'); return v
def pegada(p):
    t = Tela(65); t.peca('tab', 'corpo', '#5a3f28', (-6, -7, 0), (12, 14, .2), (0, 24, 0), infla=-.09); v = t.salvar(p, 'pegada'); im = Image.new('RGBA', (120, 140)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((34, 20, 86, 96), 12, fill='#2c1d10'); d.rounded_rectangle((38, 104, 82, 132), 10, fill='#2c1d10'); [d.rectangle((42, y, 78, y + 5), fill='#5a3f28') for y in range(30, 92, 13)]; im.resize((720, 840), 0).save(p / 'pegada_f.png'); colar(v, 'f', 'pegada_f.png', -6, -7, 12, 14, -.12, 'tab'); return v
def cordas(p):
    """as voltas de corda de quem está amarrado na cadeira, com o nó"""
    t = Tela(66); [t.peca(f'c{i}', 'corpo', '#c9a066' if i % 2 else '#b58b52', (-9, i * 2.3, -1), (18, 1.7, 2), (0, 24, 0), giro=(0, 0, (-3, 2, -1, 3)[i])) for i in range(4)]; t.peca('no', 'corpo', '#d8b27a', (-1.8, 1.6, -2.6), (3.6, 4, 2.4), (0, 24, 0)); t.peca('pt1', 'corpo', '#c9a066', (1, 4, -2.4), (1, 6, 1), (0, 24, 0), giro=(0, 0, -24)); t.peca('pt2', 'corpo', '#c9a066', (-2, 4, -2.4), (1, 6, 1), (0, 24, 0), giro=(0, 0, 22)); return t.salvar(p, 'cordas')
def cartola(p):
    """cartola e gravata-borboleta do padrinho, no tamanho do peixe do balde"""
    t = Tela(67); t.peca('aba', 'corpo', '#1b1b22', (-4, -1, -3.6), (8, 1, 7), (0, 24 - 16, 0)); t.peca('copa', 'aba', '#24242e', (-2.6, -6, -2.4), (5, 5, 5), infla=.1); t.peca('fitah', 'aba', '#d5304a', (-2.7, -2.4, -2.5), (5, 1, 5), infla=.22)
    for n, x, g in (('gD', -3.1, 12), ('gE', .4, -12)): t.peca(n, 'corpo', '#d5304a', (x, -1.2, -.5), (2.7, 2.4, 1), (0, 24 - 9.6, -2.9), giro=(0, 0, g))
    t.peca('gn', 'corpo', '#8f1a2e', (-.6, -.6, -.8), (1.2, 1.2, 1), (0, 24 - 9.6, -2.9)); return t.salvar(p, 'cartola')
def porta(p):
    """a porta de abeto do jogo, solta; o pé dela fica no chão"""
    t = Tela(68); d = 3; im = Image.new('RGBA', (16, 32)); im.paste(bloco_do_jogo('spruce_door_top').crop((0, 0, 16, 16)), (0, 0)); im.paste(bloco_do_jogo('spruce_door_bottom').crop((0, 0, 16, 16)), (0, 16)); t.im.paste(Image.new('RGBA', (38, 35), '#5a4024'), (0, 192)); t.im.paste(im, (d, 192 + d)); t.im.paste(im, (2 * d + 16, 192 + d))
    caixa(t, 'fol', 'corpo', (0, 192), (-8, -32, -1.5), (16, 32, d), (0, 24, 0)); return t.salvar(p, 'porta')
def janela(p):
    t = Tela(69); t.peca('eixo', 'corpo', '#6b4a28', (-7, -14, -.8), (14, 1.6, 1.6), (0, 24, 0)); t.peca('bx', 'eixo', '#6b4a28', (-7, -1.6, -.8), (14, 1.6, 1.6)); t.peca('ld', 'eixo', '#6b4a28', (-7, -13, -.8), (1.6, 12, 1.6)); t.peca('le', 'eixo', '#6b4a28', (5.4, -13, -.8), (1.6, 12, 1.6)); t.peca('mv', 'eixo', '#7d5830', (-.6, -13, -.6), (1.2, 12, 1.2)); t.peca('mh', 'eixo', '#7d5830', (-6, -7.6, -.6), (12, 1.2, 1.2)); t.peca('vid', 'eixo', '#bfe4f2', (-6, -13, -.2), (12, 12, .4)); return t.salvar(p, 'janela')
def carrinho(p):
    t = Tela(70); C = '#7a7d86'; t.peca('chao', 'corpo', '#55585f', (-8, -3, -5), (16, 1, 10), (0, 24, 0)); t.peca('la', 'corpo', C, (-8, -10, -6), (16, 8, 1), (0, 24, 0)); t.peca('lb', 'corpo', C, (-8, -10, 5), (16, 8, 1), (0, 24, 0)); [t.peca(n + str(j), 'corpo', '#8b8e97', (x, -10 + 4 * j, -6), (1, 4, 12), (0, 24, 0)) for n, x in (('lc', -9), ('ld', 8)) for j in range(2)]
    for i, (x, z) in enumerate(((-6, -6.6), (4, -6.6), (-6, 5.6), (4, 5.6))): t.peca(f'r{i}', 'corpo', '#33353b', (x, -3, z), (3, 3, 1), (0, 24, 0))
    return t.salvar(p, 'carrinho')
def fuligem(p, v, nome):
    """o mesmo boneco, preto de fumaça"""
    im = Image.open(p / v['textura']).convert('RGBA'); px = im.load(); r = random.Random(8)
    for y in range(im.height):
        for x in range(im.width):
            q = px[x, y]
            if q[3]: k = r.uniform(.13, .30); px[x, y] = (int(q[0] * k + 10), int(q[1] * k + 10), int(q[2] * k + 12), q[3])
    im.save(p / f'{nome}.png'); w = dict(v); w['textura'] = f'{nome}.png'; w['adesivos'] = [dict(a) for a in v.get('adesivos', [])]; return w

def rei(p, skin):
    """Rei Cinza: olhos acesos, coroa de carvão em pontas, ombreiras e capa em tiras ("capa", "ca0".."ca4")"""
    t = Tela(80); t.im.paste(Image.open(skin).convert('RGBA'), (0, 0))
    for n, x in (('olD', -3), ('olE', 1)): t.peca(n, 'cabeca', '#ffffff', (0, 0, -.1), (2, 1, 1), (x, -4, -4), infla=-.02, brilha=True)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#1a1a1e', (0, -.5, -.5), (2, 1, 1), (x, -4.6, -4), infla=-.1)
    t.peca('boca', 'cabeca', '#0b0b0d', (-1.5, 0, -.08), (3, 1, 1), (0, -2, -4), infla=-.05)
    t.peca('aro', 'cabeca', '#1c1c20', (-4.6, -9.2, -4.6), (9, 1.6, 9), infla=.05)
    for i, (x, z, h, g) in enumerate(((-4.2, -4.2, 4, -9), (-1.9, -4.5, 6, -4), (.9, -4.5, 7, 3), (3.4, -4.2, 4, 10), (-4.4, 0, 5, -12), (3.6, 0, 5, 12), (-3.4, 3.4, 4, -8), (0, 3.6, 5, 0), (2.8, 3.4, 4, 8))): t.peca(f'co{i}', 'aro', '#26262b' if i % 2 else '#17171a', (-.5, -h, -.5), (1.2, h, 1.2), (x, -8.6, z), giro=(0, 0, g)); t.peca(f'cp{i}', f'co{i}', '#f2f2f6', (-.4, -h - .6, -.4), (1, 1, 1), infla=-.12, brilha=True)
    for n, x, l in (('omD', -5.6, -1), ('omE', 5.6, 1)):
        t.peca(n, 'corpo', '#55555c', (-3, -1.4, -3), (6, 3, 6), (x, .4, 0), giro=(0, 0, 10 * l)); t.peca(n + 'p', n, '#1c1c20', (-.8, -4.6, -.8), (1.6, 4, 1.6), (1.4 * l, -1, 0), giro=(0, 0, 28 * l)); t.peca(n + 'q', n, '#26262b', (-.6, -3.4, -.6), (1.2, 3, 1.2), (-1 * l, -1, 0), giro=(0, 0, 12 * l))
    for i in range(5): t.peca(f'ca{i}', 'corpo', '#232327' if i % 2 else '#2f2f34', (-1.1, 0, 0), (2.3, 11, .5), (-4.4 + i * 2.2, .4, 2.6), giro=(9, 0, 0)); t.peca(f'cb{i}', f'ca{i}', '#6d6d74' if i % 2 else '#85858c', (-1.1, 0, 0), (2.3, 9 - (i * 3) % 4, .5), (0, 11, 0), giro=(5, 0, 0))
    v = t.salvar(p, 'rei', 1.16); return v
def gente(p, skin, nome, olhos=None, boca=None):
    """qualquer skin (64x32, 64x64 ou 128x128) vira personagem; olhos = [(coluna, linha, largura, altura, cor da pálpebra)], boca = (linha, cor)"""
    im = Image.open(skin).convert('RGBA'); q = im.resize((64, 64 * im.height // im.width), 0) if im.width != 64 else im; base = Image.new('RGBA', (64, 64)); base.paste(q, (0, 0))
    if q.height == 32: base.paste(q.crop((0, 16, 16, 32)), (16, 48)); base.paste(q.crop((40, 16, 56, 32)), (32, 48))
    t = Tela(90 + len(nome)); t.im.paste(base, (0, 0))
    for n, o in zip(('fechD', 'fechE'), olhos or ()): c, l, w, h, cor_ = o; t.peca(n, 'cabeca', cor_, (0, 0, -.55), (w, h, 1), (c - 4, l - 8, -4), infla=.02)
    if boca: t.peca('boca', 'cabeca', boca[1], (-1, 0, -.6), (2, 1, 1), (0, boca[0] - 8, -4), infla=-.02)
    v = t.salvar(p, nome); v['fino'] = q.height == 64 and base.crop((54, 20, 56, 32)).getextrema()[3][1] == 0; return v
def chama(p, nome='chama', quadros=8, tinge=None):
    """fogo do jogo em 3D: seis folhas em volta do eixo, com a animação original. No roteiro, a folha j do quadro f é "j_f"; o pé fica em y=0"""
    from pathlib import Path
    t = Tela(97)
    for j in range(6): t.peca(f'e{j}', 'corpo', '#ff8a2a', (-.5, -.5, -.5), (1, 1, 1), (0, 24, 0), giro=(0, j * 60, 0), infla=-.49)
    v = t.salvar(p, nome); im = bloco_do_jogo('fire_0'); n = im.height // 16
    for f in range(quadros):
        q = im.crop((0, 16 * (f * n // quadros), 16, 16 * (f * n // quadros) + 16))
        if tinge: g = q.convert('L'); q = Image.merge('RGBA', [g.point(lambda x, k=k: min(255, int(x * k))) for k in tinge] + [q.getchannel('A')])
        q.resize((256, 256), 0).save(p / f'{nome}_{f}.png')
        for j in range(6): colar(v, f'{j}_{f}', f'{nome}_{f}.png', -8, -16, 16, 16, -3.5, f'e{j}')
    return v
def raios_luz(p, n=6):
    """barras acesas para feixes ("g0"...) e o miolo mais claro ("n0"...)"""
    t = Tela(98); [(t.peca(f'g{i}', 'corpo', '#cfe6ff', (-1, -7, -1), (2, 14, 2), brilha=True), t.peca(f'n{i}', 'corpo', '#ffffff', (-1, -7, -1), (2, 14, 2), brilha=True)) for i in range(n)]; return t.salvar(p, 'raios_luz')
CORES_DO_MUNDO = ('#ffffff', '#fff0b0', '#ffc24a', '#ff7a4a', '#ff5b8f', '#b46bff', '#5b8cff', '#53d8ff', '#7dffb0')
def rastro_de_cores(p, partes=7):
    """as cores roubadas atravessando o céu: r<cor>_<pedaço> e a cabeça acesa"""
    t = Tela(99); [t.peca(f'r{c}_{i}', 'corpo', cor_, (-1, -7, -1), (2, 14, 2), brilha=True) for c, cor_ in enumerate(CORES_DO_MUNDO) for i in range(partes)]
    [t.peca(f'k{i}', 'corpo', '#ffffff', (-2, -2, -2), (4, 4, 4), brilha=True) for i in range(3)]; return t.salvar(p, 'rastro')
def coroa(p):
    """coroinha dourada; "aro" gira tudo"""
    t = Tela(71); t.peca('aro', 'corpo', '#f2b82e', (-2.6, -1.2, -2.6), (5.2, 1.4, 5.2), (0, 24, 0), brilha=False)
    for i, (x, z) in enumerate(((-2.4, -2.4), (0, -2.5), (2.4, -2.4), (-2.4, 2.4), (0, 2.5), (2.4, 2.4), (-2.5, 0), (2.5, 0))): t.peca(f'p{i}', 'aro', '#ffd457' if i % 2 else '#f2b82e', (-.5, -3.2, -.5), (1, 2.2, 1), (x, 0, z), infla=-.1)
    t.peca('rubi', 'aro', '#e0364a', (-.5, -1, -3), (1, 1, 1), infla=.05); return t.salvar(p, 'coroa')
def desbotado(p, v, nome, cor=.10, luz=1.):
    """o mesmo boneco quase sem cor nenhuma"""
    im = Image.open(p / v['textura']).convert('RGBA'); px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            q = px[x, y]
            if q[3]: g = .3 * q[0] + .59 * q[1] + .11 * q[2]; px[x, y] = tuple(min(255, int((g + (c - g) * cor) * luz)) for c in q[:3]) + (q[3],)
    im.save(p / f'{nome}.png'); w = dict(v); w['textura'] = f'{nome}.png'; w['adesivos'] = [dict(a) for a in v.get('adesivos', [])]; return w
