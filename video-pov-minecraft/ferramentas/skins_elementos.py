"""Cria as skins do longa: Shed, Juca e Mel com roupa de fim do mundo e o Rei Cinza. Saída em cenas/elementos/skins."""
import random
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parent.parent; O = R / 'cenas/elementos/skins'; O.mkdir(parents=True, exist_ok=True)
H = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
def tom(c, f): return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)
class Skin:
    def __init__(s, base=None, fino=True, semente=1):
        s.im = Image.open(base).convert('RGBA') if base else Image.new('RGBA', (64, 64)); s.r = random.Random(semente); a = 3 if fino else 4
        s.C = dict(cabeca=(0, 0, 8, 8, 8), cabelo=(32, 0, 8, 8, 8), corpo=(16, 16, 8, 12, 4), casaco=(16, 32, 8, 12, 4), bd=(40, 16, a, 12, 4), bd2=(40, 32, a, 12, 4), be=(32, 48, a, 12, 4), be2=(48, 48, a, 12, 4), pd=(0, 16, 4, 12, 4), pd2=(0, 32, 4, 12, 4), pe=(16, 48, 4, 12, 4), pe2=(0, 48, 4, 12, 4))
    def x0(s, p, l): u, v, w, h, d = s.C[p]; return dict(dir=(u, d), frente=(u + d, w), esq=(u + d + w, d), tras=(u + 2 * d + w, w))[l]
    def px(s, p, l, pts, c, var=.05):
        """pontos (coluna, linha) na face; c=None apaga"""
        x, _ = s.x0(p, l); y = s.C[p][1] + s.C[p][4]
        for i, j in pts: s.im.putpixel((x + i, y + j), (0, 0, 0, 0) if c is None else tom(H(c), 1 + s.r.uniform(-var, var)))
    def faixa(s, p, y0, y1, c, lados=('dir', 'frente', 'esq', 'tras'), var=.07):
        for l in lados: s.px(p, l, [(i, j) for i in range(s.x0(p, l)[1]) for j in range(y0, y1)], c, var)
    def tampa(s, p, c, q='cima', var=.05):
        u, v, w, h, d = s.C[p]; x = u + d + (w if q == 'baixo' else 0)
        for i in range(w):
            for j in range(d): s.im.putpixel((x + i, v + j), tom(H(c), 1 + s.r.uniform(-var, var)))
    def sujeira(s, partes, n, c='#4a4038', f=.45, y0=0):
        """manchas de cinza e terra misturadas na roupa"""
        for p in partes:
            for l in ('dir', 'frente', 'esq', 'tras'):
                x, w = s.x0(p, l); y = s.C[p][1] + s.C[p][4]
                for _ in range(n):
                    a, b = x + s.r.randrange(w), y + s.r.randrange(y0, 12)
                    q = s.im.getpixel((a, b))
                    if q[3]: k = f * s.r.uniform(.6, 1.2); s.im.putpixel((a, b), tuple(int(m * (1 - k) + z * k) for m, z in zip(q[:3], H(c)[:3])) + (255,))
    def tinge(s, partes, c, y0=0, y1=12, claro=120):
        """troca a cor de todo tecido claro, guardando as dobras"""
        for p in partes:
            for l in ('dir', 'frente', 'esq', 'tras'):
                x, w = s.x0(p, l); y = s.C[p][1] + s.C[p][4]
                for i in range(w):
                    for j in range(y0, y1):
                        q = s.im.getpixel((x + i, y + j)); m = sum(q[:3]) / 3
                        if q[3] and m > claro: s.im.putpixel((x + i, y + j), tom(H(c), (m / 210) ** 1.4))
    def salva(s, n): s.im.save(O / f'{n}.png'); return O / f'{n}.png'
# ---- Shed: cachecol queimado, faixa no braço, brasas na mão direita, joelho rasgado
def shed():
    s = Skin(R / 'cenas/voce/skin.png', True, 3); PELE, LA, LA2 = '#d9d2dc', '#c8452a', '#8f2c1c'
    s.sujeira(('corpo', 'bd', 'be', 'pd', 'pe'), 9); s.faixa('casaco', 0, 2, LA); s.px('casaco', 'frente', [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (2, 3), (3, 3), (2, 4), (3, 4), (2, 5), (3, 5), (2, 6), (3, 7)], LA); s.px('casaco', 'frente', [(0, 1), (3, 1), (6, 1), (3, 3), (3, 5), (2, 6)], LA2); s.px('casaco', 'frente', [(3, 7), (3, 6)], '#ff9a2e')
    s.px('casaco', 'tras', [(i, 1) for i in range(8)] + [(2, 0), (5, 0)], LA2)
    s.px('casaco', 'frente', [(7, 3), (6, 4), (5, 5), (4, 6), (4, 7), (3, 8), (2, 9), (1, 10), (0, 11)], '#6e4726'); s.px('casaco', 'tras', [(i, 3 + i) for i in range(8)], '#6e4726'); s.px('casaco', 'frente', [(5, 5)], '#e0b84a')          # correia
    s.faixa('be2', 6, 11, '#cfc4ae'); s.px('be2', 'frente', [(0, 7), (1, 8), (2, 9)], '#a4977d'); s.px('be2', 'dir', [(0, 9), (1, 8), (3, 7)], '#a4977d'); s.px('be2', 'esq', [(1, 7), (2, 10)], '#a4977d')
    for l in ('dir', 'frente', 'esq', 'tras'):                                             # manga direita queimada e brasas subindo da mão
        w = s.x0('bd', l)[1]; s.px('bd', l, [(i, j) for i in range(w) for j in range(5, 8)], PELE); s.px('bd', l, [(i, 4 + (i * 2 + len(l)) % 2) for i in range(w)], '#1a1518')
    s.px('bd', 'frente', [(0, 11), (1, 10), (1, 9), (2, 8), (2, 11)], '#ff8a1e', .02); s.px('bd', 'dir', [(1, 11), (1, 10), (2, 9), (3, 11), (2, 8)], '#ff8a1e', .02); s.px('bd', 'frente', [(1, 11)], '#ffd23a', 0); s.px('bd', 'dir', [(2, 11)], '#ffd23a', 0); s.px('bd', 'esq', [(0, 10), (2, 11)], '#ff8a1e', .02)
    s.px('pd', 'frente', [(1, 4), (2, 4), (1, 5), (2, 5), (2, 6)], PELE); s.px('pd', 'frente', [(0, 5), (3, 4), (1, 6)], '#15131a'); s.px('pe', 'frente', [(1, 8), (2, 8)], PELE); s.px('pe', 'esq', [(1, 3), (1, 4), (2, 4)], '#5d5566')
    s.px('cabeca', 'frente', [(6, 6), (1, 7)], '#8a7f86'); return s.salva('shed')
# ---- Juca: óculos de mergulho na testa, remendos, camisa rasgada, cantil azul
def juca():
    s = Skin(R / 'cenas/poderes/juca-skin.png', False, 5); PELE = '#d2b6ae'
    fino = s.im.crop((54, 20, 56, 32)).getextrema()[3][1] == 0
    if fino: s = Skin(R / 'cenas/poderes/juca-skin.png', True, 5)
    s.tinge(('corpo', 'bd', 'be'), '#7f93ad', claro=130)
    s.sujeira(('corpo', 'bd', 'be'), 16, '#6b5a44', .5); s.sujeira(('pd', 'pe'), 8, '#77654d', .4)
    s.faixa('cabelo', 1, 3, '#3a2c20', var=.04); s.px('cabelo', 'frente', [(1, 1), (2, 1), (5, 1), (6, 1), (1, 2), (2, 2), (5, 2), (6, 2)], '#4fb7ea'); s.px('cabelo', 'frente', [(1, 1), (5, 1)], '#d6f3ff', 0); s.px('cabelo', 'frente', [(0, 1), (3, 1), (4, 1), (7, 1), (0, 2), (3, 2), (4, 2), (7, 2)], '#c79a3e')
    s.px('corpo', 'frente', [(1, 7), (2, 7), (2, 8), (5, 10), (6, 10), (6, 11)], '#3d4a5e'); s.px('corpo', 'frente', [(1, 6), (3, 8), (4, 10)], '#8d8172'); s.px('corpo', 'tras', [(2, 9), (3, 9), (3, 10)], '#3d4a5e')
    s.px('casaco', 'frente', [(4, 4), (5, 4), (4, 5), (5, 5)], '#3f7fb5'); s.px('casaco', 'frente', [(3, 4), (6, 5), (4, 6), (5, 3)], '#f0e6cf')               # remendo costurado
    s.px('casaco', 'frente', [(0, 1), (1, 2), (2, 3), (3, 7), (4, 7), (5, 8), (6, 9), (7, 9)], '#5b3d22'); s.px('casaco', 'tras', [(7 - i, 1 + i) for i in range(8)], '#5b3d22')
    for l in ('esq',): s.px('casaco', l, [(1, 8), (2, 8), (1, 9), (2, 9), (1, 10), (2, 10)], '#2f8fd8'); s.px('casaco', l, [(1, 7), (2, 7)], '#c9ced6'); s.px('casaco', l, [(1, 8)], '#a8e0ff', 0)
    for l in ('dir', 'frente', 'esq', 'tras'):
        w = s.x0('be', l)[1]; s.px('be', l, [(i, j) for i in range(w) for j in range(3, 6)], PELE); s.px('be', l, [(i, 2 + (i + len(l)) % 2) for i in range(w)], '#9c9082')
    s.faixa('bd2', 7, 9, '#3f7fb5'); s.px('bd2', 'dir', [(1, 9), (1, 10)], '#3f7fb5')
    s.px('pe', 'frente', [(1, 3), (2, 3), (1, 4), (2, 4)], '#7a5a34'); s.px('pe', 'frente', [(0, 3), (3, 4), (1, 5), (2, 2)], '#d9c9a4'); s.px('pd', 'frente', [(1, 5), (2, 5), (2, 6)], PELE); s.px('cabeca', 'frente', [(1, 6), (6, 7)], '#8a6f60'); return s.salva('juca')
# ---- Mel: manto cor de barro, ombreira de pedra, tiras de couro, cristal no cabelo, calça comprida remendada
def mel():
    s = Skin(R / 'cenas/moca/skin.png', True, 7); V1, V2, V3 = '#a5673a', '#7a4826', '#c98a55'
    s.tinge(('corpo', 'casaco'), '#3f6f73', claro=128); s.tinge(('bd', 'be', 'bd2', 'be2'), '#3f6f73', 0, 10, 128)
    s.sujeira(('corpo', 'bd', 'be'), 9, '#6b5a44', .4)
    for l in ('dir', 'frente', 'esq', 'tras'):
        w = s.x0('casaco', l)[1]
        for i in range(w):
            b = 3 + (i * 5 + len(l)) % 3 if l != 'tras' else 9 + (i * 3) % 3
            s.px('casaco', l, [(i, j) for j in range(b)], V1, .12); s.px('casaco', l, [(i, b - 1)], V2)
    s.px('casaco', 'frente', [(3, 0), (4, 0)], '#e8c25a'); s.px('casaco', 'frente', [(1, 1), (6, 2), (0, 3)], V3); s.px('casaco', 'tras', [(1, 2), (4, 4), (6, 6), (2, 7), (5, 1)], V3)
    for p in ('bd2', 'be2'):
        for l in ('dir', 'frente', 'esq', 'tras'):
            for i in range(s.x0(p, l)[1]): s.px(p, l, [(i, j) for j in range(2 + (i + len(l)) % 2)], V1, .12)
    for i, (l, c, y) in enumerate((('frente', 0, 5), ('frente', 1, 6), ('frente', 2, 6), ('esq', 0, 7), ('esq', 1, 7), ('esq', 2, 8), ('esq', 3, 8), ('tras', 0, 9), ('tras', 1, 9), ('tras', 2, 10), ('dir', 0, 10), ('dir', 2, 5), ('dir', 3, 5))): s.px('be2', l, [(c, y)], V3 if i % 3 else V2)
    s.faixa('bd2', 0, 4, '#7d7d80', var=.14); s.tampa('bd2', '#8b8b8e', var=.12); s.px('bd2', 'frente', [(1, 1), (2, 2)], '#4d4d50'); s.px('bd2', 'dir', [(1, 2), (2, 1), (3, 3)], '#4d4d50'); s.faixa('bd2', 8, 10, '#5b3d22')
    for p in ('pd2', 'pe2'):
        for l in ('dir', 'frente', 'esq', 'tras'): s.px(p, l, [(i, j) for i in range(4) for j in range(12)], None)
    for p in ('pd', 'pe'): s.faixa(p, 0, 12, '#4a3a2c'); s.faixa(p, 0, 2, '#2f2019'); s.faixa(p, 9, 12, '#2a1d15')
    s.px('pd', 'frente', [(1, 5), (2, 5), (1, 6), (2, 6)], '#8a5a34'); s.px('pd', 'frente', [(0, 5), (3, 6), (1, 7), (2, 4)], '#d9c9a4'); s.px('pe', 'frente', [(1, 7), (2, 7)], '#6a5540'); s.px('pe', 'frente', [(0, 3), (3, 3)], '#3a2c20')
    s.px('cabelo', 'frente', [(6, 0), (7, 1), (5, 1), (6, 2)], '#b783f0', .06); s.px('cabelo', 'frente', [(6, 1)], '#f0dcff', 0); s.px('cabelo', 'frente', [(7, 2)], '#8a55d0'); s.px('cabelo', 'esq', [(0, 1), (0, 0)], '#b783f0'); return s.salva('mel')
# ---- Rei Cinza: não tem cor nenhuma; a única cor está presa no buraco do peito
def rei():
    s = Skin(None, False, 11); C1, C2, C3, PR = '#8f8f93', '#6b6b70', '#4b4b50', '#141417'
    for p in ('cabeca',): s.faixa(p, 0, 8, C1, var=.08); s.tampa(p, C2); s.tampa(p, C3, 'baixo')
    s.px('cabeca', 'frente', [(1, 3), (2, 3), (5, 3), (6, 3), (0, 3), (7, 3), (1, 5), (6, 5)], '#2a2a2e'); s.px('cabeca', 'frente', [(1, 4), (2, 4), (5, 4), (6, 4)], '#ffffff', 0); s.px('cabeca', 'frente', [(0, 4), (3, 4), (4, 4), (7, 4)], '#38383d')
    s.px('cabeca', 'frente', [(2, 6), (3, 6), (4, 6), (5, 6)], '#1d1d20'); s.px('cabeca', 'frente', [(2, 5), (5, 5), (3, 7)], C3); s.px('cabeca', 'frente', [(5, 0), (5, 1), (6, 2), (6, 6), (6, 7), (1, 6), (0, 7), (2, 1), (1, 2)], PR)           # rachaduras
    for l in ('dir', 'esq', 'tras'): s.px('cabeca', l, [(1, 2), (2, 3), (2, 4), (3, 5), (5, 1), (5, 2), (6, 4), (4, 6)], PR)
    # cabelo comprido de cinza e a coroa de carvão
    s.tampa('cabelo', '#c9c9ce')
    for l in ('dir', 'esq', 'tras'):
        w = s.x0('cabelo', l)[1]
        for i in range(w): s.px('cabelo', l, [(i, j) for j in range(1, 8 if l == 'tras' or (l == 'dir' and i > 1) or True and (i + 1) % 4 else 6)], '#d4d4d9' if i % 2 else '#b3b3ba')
    s.px('cabelo', 'frente', [(0, j) for j in range(1, 8)] + [(7, j) for j in range(1, 8)], '#c4c4ca'); s.px('cabelo', 'frente', [(1, 1), (1, 2), (6, 1), (2, 1)], '#d9d9de')
    for l in ('dir', 'frente', 'esq', 'tras'): s.px('cabelo', l, [(i, 0) for i in range(8)], '#1a1a1e'); s.px('cabelo', l, [(1, 0), (4, 0), (6, 0)], '#e8e8ec', 0)
    # túnica preta que vira cinza embaixo, ombreiras, cinto
    for p in ('corpo', 'casaco'):
        for l in ('dir', 'frente', 'esq', 'tras'):
            for j in range(12): s.px(p, l, [(i, j) for i in range(s.x0(p, l)[1])], ('#1b1b1f', '#1b1b1f', '#1e1e22', '#1e1e22', '#222226', '#26262b', '#2b2b30', '#323237', '#3a3a40', '#45454b', '#54545a', '#66666c')[j], .10)
    s.px('casaco', 'frente', [(2, 0), (3, 0), (4, 0), (5, 0), (3, 1), (4, 1)], None); s.px('corpo', 'frente', [(2, 0), (3, 0), (4, 0), (5, 0), (3, 1), (4, 1)], C1)
    N = [(3, 3), (4, 3), (2, 4), (5, 4), (2, 5), (5, 5), (3, 6), (4, 6)]; s.px('casaco', 'frente', N, '#0a0a0c', 0); s.px('casaco', 'frente', [(1, 3), (6, 3), (1, 6), (6, 6), (2, 2), (5, 2), (0, 7), (7, 7)], '#7b7b82')
    s.px('casaco', 'frente', [(3, 4), (4, 4), (3, 5), (4, 5)], '#0a0a0c', 0)
    for q, c in (((4, 4), '#ffffff'), ((3, 3), '#ff4a3a'), ((5, 3), '#ffd23a'), ((2, 5), '#4fd860'), ((5, 5), '#b06aff'), ((3, 6), '#3aa8ff'), ((3, 4), '#ffb3a8'), ((4, 5), '#cfe8ff')): s.px('casaco', 'frente', [q], c, 0)
    s.px('casaco', 'frente', [(0, 0), (1, 0), (6, 0), (7, 0), (0, 1), (7, 1)], '#a5a5ab'); s.px('casaco', 'frente', [(i, 8) for i in range(8)], '#0f0f12'); s.px('casaco', 'frente', [(3, 8), (4, 8)], '#dcdce2')
    s.px('casaco', 'tras', [(i, j) for i in range(8) for j in range(6) if abs(i - 3.5) < 4 - j * .3], '#b3b3ba', .1); s.px('casaco', 'tras', [(1, 5), (6, 5), (3, 6), (4, 7), (2, 6)], '#8f8f96')
    for p, q in (('bd', 'bd2'), ('be', 'be2')):
        s.faixa(p, 0, 8, '#1c1c20', var=.1); s.faixa(p, 8, 12, C1); s.tampa(p, '#7b7b82'); s.tampa(p, C3, 'baixo'); s.tampa(q, '#7b7b82'); s.faixa(q, 0, 3, '#6f6f76', var=.12); s.px(q, 'frente', [(0, 2), (3, 2)], '#2a2a2e'); s.faixa(q, 7, 8, '#a5a5ab')
        for l in ('dir', 'frente', 'esq', 'tras'): s.px(p, l, [(1, 9), (2, 10), (1, 11), (0, 8)], PR); s.px(p, l, [(1, 4), (2, 5), (2, 6)], '#4b4b50')
    for p, q in (('pd', 'pd2'), ('pe', 'pe2')):
        for l in ('dir', 'frente', 'esq', 'tras'):
            for j in range(12): s.px(p, l, [(i, j) for i in range(4)], ('#26262b', '#2a2a2f', '#303035', '#37373c', '#404046', '#4a4a50', '#56565c', '#636369', '#717177', '#808086', '#909096', '#a1a1a7')[j], .12)
            for i in range(4): s.px(q, l, [(i, j) for j in range(4 + (i * 3 + len(l)) % 5)], '#17171a', .15)
        s.tampa(p, '#26262b'); s.tampa(p, '#a1a1a7', 'baixo')
    s.tampa('corpo', '#1b1b1f'); s.tampa('casaco', '#7b7b82'); s.tampa('corpo', '#26262b', 'baixo'); return s.salva('rei')
if __name__ == '__main__': print(*[f() for f in (shed, juca, mel, rei)])
