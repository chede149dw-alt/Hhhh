"""Criaturas do mundo (1.4): fauna, assombrações e as três montarias. Mesmas convenções de criaturas.py."""
from criaturas import *

LADOS = ((-1, 'd'), (1, 'e'))

def quadrupede(m, dx, zf, zt, y, w, alt, mat, casco, h=3):
    for s, n in LADOS:
        for f, z in (('f', zf), ('t', zt)): m.p(f'perna_{f}{n}', 'corpo', (dx * s, y, z)).c(f'perna_{f}{n}', -w / 2, -1, -w / 2, w, alt - h + 1, w, mat).c(f'perna_{f}{n}', -w / 2 - .2, alt - h, -w / 2 - .6, w + .4, h, w + .8, casco)

def fauna():
    L = []
    osso, preto = Mat('#e8dcc0', 'osso'), Mat('#1a1420', 'liso')
    # -------------------------------------------------- CAITETU: porco-do-mato com placas de ferro nascidas no lombo
    pe, pl, pl2, col = Mat('#4a3a34', 'pelo'), Mat('#8a94a2', 'metal'), Mat('#5c6472', 'metal'), Mat('#c8b894', 'pelo')
    m = Modelo('caitetu', 128)
    m.p('corpo', piv=(0, 13, 0)).c('corpo', -5, -5, -8, 10, 10, 9, pe).c('corpo', -4.5, -4, 1, 9, 9, 8, pe).c('corpo', -5.3, -4.4, -6.4, 10.6, 9, 2, col)
    for k, (z, w, h) in enumerate(((-7.4, 8, 3), (-3.6, 9.4, 3.6), (.4, 9, 3.2), (4.4, 7.4, 2.6))): m.p(f'placa{k}', 'corpo', (0, -4.6, z), (14, 0, 0)).c(f'placa{k}', -w / 2, -h + 1, 0, w, h, 4.4, pl if k % 2 == 0 else pl2).c(f'placa{k}', -.7, -h - 1.4, 1, 1.4, 3, 3, pl2)
    m.p('cabeca', 'corpo', (0, -1, -8)).c('cabeca', -4, -4, -5, 8, 8, 6, pe, frente=olhos('#ffb040', .3, 2, 2, .2)).c('cabeca', -2.4, -1, -9, 4.8, 4.6, 5, Mat('#6a4e44', 'pelo'), frente=lambda i, e: (px(i, e, 1, 2, 3, 3, '#1a1014'), px(i, e, 6, 2, 3, 3, '#1a1014'))).c('cabeca', -4.4, -5, -4, 8.8, 3, 5, pl)
    for s, n in LADOS: m.p('presa_' + n, 'cabeca', (2.4 * s, 2.4, -7.6), (-20, 0, 24 * s)).c('presa_' + n, -.7, -4, -.7, 1.4, 4.4, 1.4, osso).p('orelha_' + n, 'cabeca', (3.4 * s, -4, -.4), (0, 0, 32 * s)).c('orelha_' + n, -1.2, -3, -.5, 2.4, 3.4, 1.2, pe)
    quadrupede(m, 3, -5, 5.4, 4, 3, 7, pe, preto, 2); m.p('cauda', 'corpo', (0, -2, 9), (40, 0, 0)).c('cauda', -.6, -.6, 0, 1.2, 1.2, 4, pe)
    L.append(m)
    # -------------------------------------------------- SANGUESSU
    sg, sg2, br = Mat('#4a1e2e', 'quitina', cor2='#6e2a3e', passo=3), Mat('#2e1420', 'quitina'), Mat('#ff5a6a', 'brilho', emite=True)
    m = Modelo('sanguessu', 64)
    m.p('corpo', piv=(0, 21, 0)).c('corpo', -2.5, -2, -2, 5, 4.6, 4, sg).c('corpo', -.6, -2.6, -1, 1.2, 1, 2, br)
    m.p('cabeca', 'corpo', (0, 0, -2)).c('cabeca', -2, -1.6, -4, 4, 4, 4, sg).c('cabeca', -2.6, -2.2, -5.4, 5.2, 5.2, 1.6, sg2, frente=lambda i, e: (px(i, e, 2, 2, 7, 7, '#e8808a'), px(i, e, 3, 3, 5, 5, '#2a0a12'), [px(i, e, x, y, 1, 1, '#fff0e0') for x, y in ((3, 3), (7, 3), (3, 7), (7, 7), (5, 2), (5, 8), (2, 5), (8, 5))]))
    pai = 'corpo'
    for k, (w, z) in enumerate(((4.6, 2), (4, 3.4), (3, 3.4), (2, 3))): m.p(f'anel{k}', pai, (0, .2, z if k == 0 else 3.4)).c(f'anel{k}', -w / 2, -w / 2 + .4, 0, w, w, 3.8, sg if k % 2 else sg2); pai = f'anel{k}'
    m.c('anel3', -.5, -.4, 3.8, 1, 1, 1.4, br)
    L.append(m)
    # -------------------------------------------------- PÉ-VIRADO: moleque da mata, cabelo de fogo e pés para trás
    pe, ca, fo, fo2 = Mat('#7a5a3a', 'pele'), Mat('#e8501e', 'pelo', cor2='#ffb03a'), Mat('#5f8f3a', 'pano'), Mat('#3f6a2a', 'pano')
    m = Modelo('pe_virado', 128)
    m.p('corpo', piv=(0, 15, 0)).c('corpo', -2.6, -7, -1.6, 5.2, 7.4, 3.2, pe).c('corpo', -3, -1.6, -2, 6, 3, 4, fo)
    for k in range(6): m.p(f'saia{k}', 'corpo', (-2.5 + k, .8, -1.9 if k % 2 else 1.9), (-12 if k % 2 else 12, 0, (k - 2.5) * 5)).c(f'saia{k}', -.8, 0, -.2, 1.6, 3.6, .5, fo if k % 2 else fo2)
    m.p('cabeca', 'corpo', (0, -7, 0)).c('cabeca', -3.2, -6, -3, 6.4, 6, 6, pe, frente=lambda i, e: (olhos('#c8ff5a', .45, 3, 3, .26)(i, e), px(i, e, 3, 9, 7, 2, '#2a1010'), px(i, e, 4, 9, 1, 1, '#fff4e0'), px(i, e, 7, 9, 1, 1, '#fff4e0')))
    for k, (x, y, z, h, rx, rz) in enumerate(((0, -6, -1, 6, -8, 0), (-2, -5.8, 0, 5.4, -14, -26), (2, -5.8, 0, 5.4, -14, 26), (-1.2, -5.6, 2, 6.4, -40, -12), (1.4, -5.4, 2, 6, -46, 14), (0, -3.4, 2.8, 5, -80, 0))): m.p(f'mecha{k}', 'cabeca', (x, y, z), (rx, 0, rz)).c(f'mecha{k}', -1.6, -h, -1.4, 3.2, h, 2.8, ca).c(f'mecha{k}', -.7, -h - 2, -.6, 1.4, 2.4, 1.4, Mat('#ffc85a', 'brilho', emite=True))
    for s, n in LADOS:
        m.c('cabeca', 3 * s - (.4 if s > 0 else 2.6), -4.4, -.6, 3, 2, 1, pe)
        m.p('braco_' + n, 'corpo', (3.2 * s, -6.2, 0)).c('braco_' + n, -.9, -1, -.9, 1.8, 7, 1.8, pe).c('braco_' + n, -1.1, 3.4, -1.1, 2.2, 1.2, 2.2, fo2)
        m.p('perna_' + n, piv=(1.4 * s, 16, 0)).c('perna_' + n, -.9, 0, -.9, 1.8, 7, 1.8, pe).c('perna_' + n, -1.3, 6.4, -.9, 2.6, 1.6, 5, pe).c('perna_' + n, -1.3, 7.1, 3.8, 2.6, .9, 1.2, Mat('#4a3420', 'pele'))
    m.p('zarabatana', 'braco_d', (0, 5.6, 0), (-90, 0, 0)).c('zarabatana', -.5, -.5, -8, 1, 1, 12, Mat('#a8843a', 'listra', cor2='#6a4a24', passo=4))
    L.append(m)
    # -------------------------------------------------- OSSADO: soldado de um reino esquecido, costurado com raiz
    os, ra, fe, pa = Mat('#cdbf9f', 'osso'), Mat('#4a7a5a', 'madeira'), Mat('#6a6458', 'metal'), Mat('#4a3440', 'pano', cor2='#8a6a3a')
    m = Modelo('ossado', 128)
    m.p('corpo', piv=(0, 12, 0)).c('corpo', -1, -12, -.6, 2, 12, 2, os)
    for k in range(4): m.c('corpo', -3.6 + k * .3, -11 + k * 2.2, -2, 7.2 - k * .6, 1.2, 4, os)
    m.c('corpo', -4.2, -12.4, -2.4, 4.6, 6, 4.8, fe).c('corpo', -3, -1.4, -1.8, 6, 2.4, 3.6, os).c('corpo', -.8, -9.6, -1.2, 1.6, 2, 1.8, Mat('#5fe0a0', 'brilho', emite=True)).p('trapo', 'corpo', (0, .4, -1.9), (-4, 0, 0)).c('trapo', -2.6, 0, 0, 5.2, 7, .6, pa)
    m.p('cabeca', 'corpo', (0, -12, 0)).c('cabeca', -3.2, -6.6, -3.4, 6.4, 5.4, 6.4, os, frente=lambda i, e: (px(i, e, 1, 4, 4, 4, '#140f1c'), px(i, e, 8, 4, 4, 4, '#140f1c'), px(i, e, 2, 5, 2, 2, '#5fe0a0', True), px(i, e, 9, 5, 2, 2, '#5fe0a0', True), px(i, e, 6, 8, 1, 2, '#140f1c'))).c('cabeca', -3.6, -7.6, -3.8, 7.2, 3, 7.2, fe).c('cabeca', -.6, -9.6, -3.8, 1.2, 3, 7.4, Mat('#8a3a34', 'pelo'))
    m.p('queixo', 'cabeca', (0, -1.4, .6)).c('queixo', -2.4, 0, -3.6, 4.8, 1.6, 4, os, frente=lambda i, e: [px(i, e, 1 + 2 * k, 0, 1, 2, '#140f1c') for k in range(4)])
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (4.4 * s, -11, 0)).c('braco_' + n, -1, -1, -1, 2, 11.6, 2, os).c('braco_' + n, -1.3, 2.4, -1.3, 2.6, 2.4, 2.6, ra); m.c('braco_' + n, -1.8, -2, -1.8, 3.6, 3, 3.6, fe)
        m.p('perna_' + n, piv=(1.9 * s, 12, 0)).c('perna_' + n, -1, 0, -1, 2, 12, 2, os).c('perna_' + n, -1.4, 5, -1.5, 2.8, 2.2, 2.8, ra).c('perna_' + n, -1.5, 10.4, -3, 3, 1.6, 4.4, fe)
    m.p('espada', 'braco_d', (0, 10, 0), (-80, 0, 0)).c('espada', -.6, -1, -.6, 1.2, 4, 1.2, pa).c('espada', -2.2, -2, -.8, 4.4, 1.2, 1.6, fe).c('espada', -1.1, -15, -.4, 2.2, 13, .8, Mat('#7a7468', 'metal')).c('espada', -.5, -16.4, -.3, 1.4, 1.6, .6, Mat('#7a7468', 'metal'))
    L.append(m)
    # -------------------------------------------------- PIRANHEIRA
    pz, pz2, br = Mat('#7a2a2a', 'escama', passo=3), Mat('#e8c040', 'escama', passo=3), Mat('#ffe060', 'brilho', emite=True)
    m = Modelo('piranheira', 64)
    m.p('corpo', piv=(0, 19, 0)).c('corpo', -1.6, -3.4, -3, 3.2, 7, 6, pz).c('corpo', -1.7, 1.4, -2.6, 3.4, 2.4, 5.4, pz2)
    m.p('cabeca', 'corpo', (0, 0, -3)).c('cabeca', -1.5, -2.8, -3, 3, 4, 3, pz).c('cabeca', -1.9, -1.8, -2, .6, 1.6, 1.6, br).c('cabeca', 1.3, -1.8, -2, .6, 1.6, 1.6, br)
    for x in (-1.2, -.3, .6): m.c('cabeca', x, 1, -3, .6, 1, .6, osso)
    m.p('queixo', 'cabeca', (0, 1.4, 0), (10, 0, 0)).c('queixo', -1.7, 0, -3.8, 3.4, 1.8, 4, pz2)
    for x in (-1.4, -.3, .8): m.c('queixo', x, -1.1, -3.6, .6, 1.2, .6, osso)
    m.p('cauda', 'corpo', (0, 0, 3)).c('cauda', -1, -1.8, 0, 2, 3.6, 2.4, pz).c('cauda', -.3, -3.6, 2, .6, 7.2, 3, pz2); m.c('corpo', -.3, -5.4, -1, .6, 2.2, 4, pz2)
    for s, n in LADOS: m.p('nada_' + n, 'corpo', (1.6 * s, 1, -1), (0, 0, -30 * s)).c('nada_' + n, 0 if s > 0 else -2.6, -.2, 0, 2.6, .4, 2, pz2)
    L.append(m)
    # -------------------------------------------------- ARRAIA-DE-AREIA: plana sobre as dunas
    ar, ar2 = Mat('#d8b070', 'escama', passo=4), Mat('#f0dca8', 'pele')
    def ocelos(i, e):
        H, W = i.shape[:2]
        for k in range(5): x, y = int(W * (.16 + .17 * k)), int(H * (.35 + .3 * (k % 2))); px(i, e, x - 1, y - 1, 5, 4, '#5a3a2a'); px(i, e, x, y, 3, 2, '#f0a040', k % 2 == 0)
    m = Modelo('arraia_de_areia', 128)
    m.p('corpo', piv=(0, 20, 0)).c('corpo', -4, -1.6, -7, 8, 3, 13, ar, cima=ocelos).c('corpo', -2.6, -2.8, -5, 5.2, 1.6, 9, Mat('#a87a44', 'escama', passo=3)).c('corpo', -3.4, 1, -6, 6.8, .8, 11, ar2)
    for s, n in LADOS:
        m.c('corpo', 2.4 * s - 1, -3.4, -6, 2, 2, 2, Mat('#2a1c14', 'liso'), frente=lambda i, e: px(i, e, 1, 1, 2, 2, '#ffd060', True))
        m.p('asa1_' + n, 'corpo', (4 * s, 0, 0)).c('asa1_' + n, 0 if s > 0 else -7, -1, -6, 7, 1.8, 11, ar, cima=ocelos).p('asa2_' + n, 'asa1_' + n, (7 * s, 0, 0)).c('asa2_' + n, 0 if s > 0 else -5, -.7, -4, 5, 1.2, 7, ar).c('asa2_' + n, 5 if s > 0 else -7, -.5, -2, 2, .8, 4, Mat('#a87a44', 'escama', passo=3))
    m.p('cauda', 'corpo', (0, 0, 6)).c('cauda', -.8, -.8, 0, 1.6, 1.6, 8, ar).p('cauda2', 'cauda', (0, 0, 8)).c('cauda2', -.5, -.5, 0, 1, 1, 9, Mat('#a87a44', 'escama', passo=3)).p('ferrao', 'cauda2', (0, 0, 8), (24, 0, 0)).c('ferrao', -.6, -.6, 0, 1.2, 1.2, 4, osso).c('ferrao', -.3, -.3, 4, .6, .6, 2, Mat('#c8ff5a', 'brilho', emite=True))
    L.append(m)
    # -------------------------------------------------- GELADIÇO: gente de neve compacta com barba de gelo
    ne, ge, ge2, pa = Mat('#dcebf5', 'pelo'), Mat('#8fd0f0', 'cristal'), Mat('#c8f4ff', 'cristal', emite=True), Mat('#33506e', 'pano', cor2='#c8d8e8')
    m = Modelo('geladico', 128)
    m.p('corpo', piv=(0, 13, 0)).c('corpo', -5.4, -12, -3.6, 10.8, 13, 7.2, ne).c('corpo', -5.8, -3.4, -4, 11.6, 3, 8, pa).c('corpo', -6, -13, -4.2, 12, 5, 8.4, Mat('#b8d0e0', 'pelo'))
    m.p('cabeca', 'corpo', (0, -12, -1)).c('cabeca', -4, -7, -4, 8, 7.4, 7.4, ne, frente=lambda i, e: (olhos('#5ad8ff', .4, 3, 2, .24)(i, e), px(i, e, 5, 10, 6, 3, '#12243a')))
    for k, (x, h) in enumerate(((-3, 4), (-1.4, 6), (.4, 5), (2, 3.6))): m.p(f'barba{k}', 'cabeca', (x + .6, 0, -4), (8, 0, 0)).c(f'barba{k}', -.9, 0, -.9, 1.8, h, 1.8, ge if k % 2 else ge2)
    for k, (x, z, r, h) in enumerate(((-3, 0, -24, 6), (0, 1, 0, 8), (3, 0, 24, 6))): m.p(f'coroa{k}', 'cabeca', (x, -6.6, z), (-14, 0, r)).c(f'coroa{k}', -1, -h, -1, 2, h, 2, ge if k != 1 else ge2)
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (6.8 * s, -10.6, 0)).c('braco_' + n, -2.2, -2, -2.2, 4.4, 11, 4.4, ne).c('braco_' + n, -2.6, 7, -2.6, 5.2, 5, 5.2, ge)
        m.p('perna_' + n, piv=(2.8 * s, 14, 0)).c('perna_' + n, -2.4, 0, -2.4, 4.8, 10, 4.8, Mat('#b8d0e0', 'pelo')).c('perna_' + n, -2.6, 7.6, -3.6, 5.2, 2.4, 6.2, pa)
        m.p('ombro' + n, 'corpo', (5.6 * s, -13, 0), (0, 0, 30 * s)).c('ombro' + n, -1.2, -4, -1.2, 2.4, 5, 2.4, ge2)
    L.append(m)
    # -------------------------------------------------- COGUMELARGO
    ta, ch, ch2, es = Mat('#e8dcc0', 'pelo'), Mat('#c84a3a', 'pele'), Mat('#8a2c2c', 'pele'), Mat('#ffe8b0', 'brilho', emite=True)
    def bolas(i, e):
        H, W = i.shape[:2]; g = np.random.default_rng(W * 5 + H)
        for _ in range(max(2, W * H // 130)): x, y = g.integers(1, max(2, W - 5)), g.integers(1, max(2, H - 4)); px(i, e, x, y, 4, 3, '#f8ecd0'); px(i, e, x + 1, y + 1, 2, 1, '#ffffff')
    P = dict(cima=bolas, frente=bolas, costas=bolas, esq=bolas, dir=bolas)
    m = Modelo('cogumelargo', 128)
    m.p('corpo', piv=(0, 16, 0)).c('corpo', -5, -14, -4, 10, 15, 8, ta, frente=lambda i, e: (px(i, e, 4, 8, 3, 4, '#3a2420'), px(i, e, 13, 8, 3, 4, '#3a2420'), px(i, e, 5, 9, 1, 1, '#ffe27a', True), px(i, e, 14, 9, 1, 1, '#ffe27a', True), px(i, e, 5, 16, 10, 4, '#3a1c1c'), [px(i, e, 6 + 3 * k, 16, 1, 2, '#f8f0d8') for k in range(3)])).c('corpo', -5.6, -2, -4.6, 11.2, 3, 9.2, Mat('#c8b894', 'pelo'))
    m.p('chapeu', 'corpo', (0, -13, 0)).c('chapeu', -9, -3, -8, 18, 4, 16, ch, **P).c('chapeu', -7.4, -6, -6.4, 14.8, 3.4, 12.8, ch, **P).c('chapeu', -4.6, -8.4, -4, 9.2, 3, 8, ch2, **P).c('chapeu', -7.4, .8, -6.4, 14.8, .8, 12.8, Mat('#f0d8a8', 'listra', cor2='#c8a878', passo=2))
    for k, (x, z, s) in enumerate(((-6, 5, 1), (6.4, 4, 1.3), (5, -6, .8))): m.p(f'broto{k}', 'chapeu', (x, -3, z), (0, 0, x * 2)).c(f'broto{k}', -.7 * s, -3 * s, -.7 * s, 1.4 * s, 3 * s, 1.4 * s, ta).c(f'broto{k}', -1.8 * s, -4.6 * s, -1.8 * s, 3.6 * s, 2 * s, 3.6 * s, es)
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (6 * s, -8, 0)).c('braco_' + n, -1.8, -1.6, -1.8, 3.6, 9, 3.6, ta).c('braco_' + n, -3, 6.6, -3, 6, 5.4, 6, Mat('#c8b894', 'pelo'))
        m.p('perna_' + n, piv=(2.6 * s, 17, 0)).c('perna_' + n, -2.2, 0, -2.4, 4.4, 7, 4.8, Mat('#c8b894', 'pelo'))
    L.append(m)
    # -------------------------------------------------- MORCEGAL
    pe, me, br = Mat('#3a2c38', 'pelo'), Mat('#7a3040', 'membrana'), Mat('#ff6a5a', 'brilho', emite=True)
    m = Modelo('morcegal', 128)
    m.p('corpo', piv=(0, 16, 0), rot=(20, 0, 0)).c('corpo', -3, -4, -2.6, 6, 8, 5.2, pe).c('corpo', -2.4, -3.4, -3, 4.8, 5, 1, Mat('#a87a6a', 'pelo'))
    m.p('cabeca', 'corpo', (0, -4, -1), (-20, 0, 0)).c('cabeca', -3, -4.6, -3.4, 6, 5.4, 5.4, pe, frente=lambda i, e: (olhos('#ff6a5a', .42, 2, 2, .24)(i, e), px(i, e, 5, 6, 2, 2, '#8a5a5a'), px(i, e, 3, 9, 6, 1, '#1a0c10'), px(i, e, 4, 9, 1, 2, '#fff4e0'), px(i, e, 7, 9, 1, 2, '#fff4e0')))
    for s, n in LADOS:
        m.p('orelha_' + n, 'cabeca', (2 * s, -4, 0), (-8, 0, 18 * s)).c('orelha_' + n, -1.6, -6, -.5, 3.2, 6.4, 1, pe, frente=lambda i, e: px(i, e, 2, 3, 2, 9, '#d88a80'))
        m.p('asa1_' + n, 'corpo', (3 * s, -2.6, 0)).c('asa1_' + n, 0 if s > 0 else -9, -.6, -.6, 9, 1.2, 1.2, pe).c('asa1_' + n, 0 if s > 0 else -9, 0, -.1, 9, 9, .3, me)
        m.p('asa2_' + n, 'asa1_' + n, (9 * s, 0, 0)).c('asa2_' + n, 0 if s > 0 else -8, -.4, -.4, 8, .8, .8, pe).c('asa2_' + n, 0 if s > 0 else -8, 0, -.1, 8, 7.4, .3, me).c('asa2_' + n, 7 * s - .4, -1.8, -.4, .8, 2, .8, br)
        m.p('perna_' + n, 'corpo', (1.6 * s, 4, 0), (20, 0, 0)).c('perna_' + n, -.7, 0, -.7, 1.4, 3, 1.4, pe).c('perna_' + n, -1, 2.8, -1.4, 2, .8, 2.2, osso)
    L.append(m)
    # -------------------------------------------------- ESPELHADO: vidro polido em forma de gente, com o rosto trocado
    es, es2, mo = Mat('#a8c4dc', 'cristal'), Mat('#e8f6ff', 'cristal', emite=True), Mat('#3a4458', 'metal')
    m = Modelo('espelhado', 128); es3 = Mat('#d0e4f4', 'cristal')
    def reflexo(i, e):
        H, W = i.shape[:2]
        for a in range(H):
            x = int(W * .7 - a * .7) % W; px(i, e, x, a, 2, 1, '#ffffff', True)
    m.p('corpo', piv=(0, 12, 0)).c('corpo', -4, -12, -2, 8, 5.6, 4, es, frente=reflexo).c('corpo', -3, -6, -1.6, 6, 6.4, 3.2, es3).c('corpo', -4.4, -12.6, -2.4, 8.8, 1.4, 4.8, mo).c('corpo', -3.4, -.4, -2, 6.8, 1.6, 4, mo)
    m.p('cabeca', 'corpo', (0, -13, 0)).c('cabeca', -4, -9, -1.6, 8, 9, 2, es, frente=lambda i, e: (reflexo(i, e), px(i, e, 3, 7, 3, 1, '#2a3448'), px(i, e, 10, 7, 3, 1, '#2a3448'), px(i, e, 5, 12, 6, 1, '#2a3448'))).c('cabeca', -5, -10, -2, 1.4, 11, 2.8, mo).c('cabeca', 3.6, -10, -2, 1.4, 11, 2.8, mo).c('cabeca', -5, -11, -2, 10, 1.4, 2.8, mo).c('cabeca', -5, 0, -2, 10, 1.2, 2.8, mo).c('cabeca', -1, -13, -1.4, 2, 2.4, 1.8, es2)
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (5.2 * s, -11, 0)).c('braco_' + n, -1.4, -1, -1.4, 2.8, 6, 2.8, es).c('braco_' + n, -1.1, 5, -1.1, 2.2, 3, 2.2, mo).p('lamina_' + n, 'braco_' + n, (0, 8, 0)).c('lamina_' + n, -.5, 0, -1.6, 1, 6, 3.2, es3).c('lamina_' + n, -.5, 6, -.9, 1, 3, 1.8, es2)
        m.p('perna_' + n, piv=(2 * s, 12, 0)).c('perna_' + n, -1.6, 0, -1.6, 3.2, 6, 3.2, es).c('perna_' + n, -1, 6, -1, 2, 6, 2, es3).c('perna_' + n, -1.6, 5.4, -1.9, 3.2, 1.6, 3.8, mo)
    for k, (x, y, z) in enumerate(((-8, -14, 3), (8, -8, 4), (7, -18, 2), (-7, -4, 5))): m.p(f'caco{k}', 'corpo', (x, y, z), (20 * k, 30 * k, 45)).c(f'caco{k}', -1.2, -1.2, -.3, 2.4, 2.4, .6, es2)
    L.append(m)
    # -------------------------------------------------- SENTINELA: totem de pedra que guarda as ruínas
    pd, pd2, br, mu = Mat('#6a6e68', 'pedra'), Mat('#4c504e', 'pedra'), Mat('#5ff0d0', 'brilho', emite=True), Mat('#5a7a4a', 'pelo')
    glifo = lambda i, e: [px(i, e, x, y, w, h, '#5ff0d0', True) for x, y, w, h in ((4, 3, 2, 8), (6, 3, 4, 2), (12, 5, 2, 7), (8, 10, 6, 2))]
    m = Modelo('sentinela', 128)
    m.p('corpo', piv=(0, 14, 0)).c('corpo', -6, -10, -4.5, 12, 11, 9, pd, frente=glifo, costas=glifo).c('corpo', -7, -12, -5.4, 14, 3, 10.8, pd2).c('corpo', -5, 1, -4, 10, 3, 8, pd2).c('corpo', -7.1, -12.6, -2, 6, 1, 7, mu)
    m.p('cabeca', 'corpo', (0, -12, 0)).c('cabeca', -5, -9, -4.6, 10, 9, 9.2, pd, frente=lambda i, e: (px(i, e, 3, 5, 14, 7, '#14181a'), px(i, e, 7, 6, 6, 5, '#5ff0d0', True), px(i, e, 9, 7, 2, 3, '#ffffff', True), px(i, e, 4, 14, 12, 1, '#2a2e30'))).c('cabeca', -6, -11, -5.4, 12, 3, 10.8, pd2).c('cabeca', -2, -14, -2, 4, 3.4, 4, pd).c('cabeca', -1, -15.4, -1, 2, 1.8, 2, br).c('cabeca', 1, -11.6, -4, 4, 1, 6, mu)
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (8.4 * s, -9, 0)).c('braco_' + n, -2.4, -2, -2.8, 4.8, 8, 5.6, pd2).c('braco_' + n, -2, 7.4, -2.4, 4, 6, 4.8, pd).c('braco_' + n, -.8, 6, -.8, 1.6, 1.6, 1.6, br)
        m.p('perna_' + n, piv=(3.2 * s, 18, 0)).c('perna_' + n, -2.6, 0, -3, 5.2, 6, 6, pd)
    L.append(m)
    return L

def feras():
    L = []
    couro, ouro = Mat('#7a3a2a', 'pano', cor2='#d8a83e'), Mat('#d8a83e', 'metal')
    # -------------------------------------------------- HARPIA-TROVÃO
    ci, br, pr, am, ra = Mat('#4a5464', 'pena', cor2='#363e4c'), Mat('#f0f0e8', 'pena'), Mat('#1e2430', 'pena'), Mat('#e8b030', 'escama', passo=3), Mat('#8fd0ff', 'brilho', emite=True)
    m = Modelo('harpia_trovao', 256)
    m.p('corpo', piv=(0, 11, 0)).c('corpo', -5, -5, -7, 10, 10, 13, ci).c('corpo', -4, -3, -8, 8, 8.4, 6, br).c('corpo', -5.3, -5.6, -5.8, 10.6, 5, 3, pr).p('sela', 'corpo').c('sela', -4.4, -6.4, -1, 8.8, 1.8, 6.4, couro).c('sela', -3.4, -8, 4, 6.8, 2, 1.4, ouro)
    m.p('pescoco', 'corpo', (0, -3, -6), (-14, 0, 0)).c('pescoco', -3, -6, -3, 6, 8, 6, br).p('cabeca', 'pescoco', (0, -5.6, -.6), (14, 0, 0)).c('cabeca', -3.4, -6, -4, 6.8, 6.4, 7, Mat('#c8ccd0', 'pena'), frente=olhos('#ffd24a', .42, 3, 3, .2)).c('cabeca', -1.4, -3.4, -7, 2.8, 2.6, 3.4, pr).c('cabeca', -.9, -1.4, -7.4, 1.8, 2.2, 1.6, pr).c('cabeca', -1.6, -3.2, -5, 3.2, 3, 1.4, am)
    for k, (x, r, h) in enumerate(((-2.4, -26, 6), (-.8, -8, 7.4), (.8, 8, 7.4), (2.4, 26, 6))): m.p(f'crista{k}', 'cabeca', (x, -5.4, 1), (-32, 0, r)).c(f'crista{k}', -1, -h, -.5, 2, h, 1, pr).c(f'crista{k}', -.5, -h - 1.4, -.4, 1, 1.6, .8, ra)
    for s, n in LADOS:
        x = lambda w: 0 if s > 0 else -w
        m.p('asa1_' + n, 'corpo', (5 * s, -4, -4)).c('asa1_' + n, x(11), -1, -1.6, 11, 2.4, 3.2, ci).c('asa1_' + n, x(11), -.4, 1, 11, 1, 11, ci).c('asa1_' + n, x(10), -.2, 11, 10, .8, 3, pr)
        m.p('asa2_' + n, 'asa1_' + n, (11 * s, 0, 0)).c('asa2_' + n, x(12), -.8, -1.4, 12, 1.8, 2.8, ci).c('asa2_' + n, x(12), -.3, 1, 12, .8, 9, pr)
        for k in range(4): m.p(f'pena{k}{n}', 'asa2_' + n, ((3.4 + k * 2.8) * s, 0, 9), (0, 8 * k * s, 0)).c(f'pena{k}{n}', -1.3, -.2, 0, 2.6, .5, 6 - k * .6, pr if k % 2 else ci).c(f'pena{k}{n}', -.5, -.3, 5 - k * .6, 1, .6, 1.8, ra)
        m.p('perna_' + n, 'corpo', (2.8 * s, 4, 2)).c('perna_' + n, -2, -1, -2, 4, 5, 4, br).c('perna_' + n, -1, 4, -1, 2, 4.6, 2, am)
        for q in (-1.4, 0, 1.4): m.c('perna_' + n, q - .5, 8, -3.6, 1, 1, 3.4, am).c('perna_' + n, q - .4, 8.1, -4.8, .8, .9, 1.4, pr)
        m.c('perna_' + n, -.5, 8, .6, 1, 1, 2, am)
    m.p('cauda', 'corpo', (0, -1, 6), (-14, 0, 0))
    for k in (-2, -1, 0, 1, 2): m.p(f'leque{k + 2}', 'cauda', (k * 1.4, 0, 0), (0, k * 9, 0)).c(f'leque{k + 2}', -1.4, -.3, 0, 2.8, .7, 11, Mat('#8a94a0', 'listra', cor2='#2a3240', passo=5))
    L.append(m)
    # -------------------------------------------------- BOTO-LUME
    ro, cl, lu = Mat('#e88aa8', 'pele'), Mat('#f8d0d8', 'pele'), Mat('#5ff0d0', 'brilho', emite=True)
    def linhas(i, e):
        H, W = i.shape[:2]
        for x in range(W): px(i, e, x, int(H * .42 + math.sin(x * .45) * 2), 1, 1, '#5ff0d0', True)
        for k in range(3): px(i, e, int(W * (.2 + .28 * k)), int(H * .68), 2, 2, '#a8fff0', True)
    m = Modelo('boto_lume', 128)
    m.p('corpo', piv=(0, 18, 0)).c('corpo', -5, -5, -8, 10, 9.6, 14, ro, esq=linhas, dir=linhas).c('corpo', -4, 3.4, -7, 8, 1.6, 12, cl).c('corpo', -4.2, -5.8, -6, 8.4, 1.4, 10, ro).p('sela', 'corpo').c('sela', -4.6, -6.8, -4, 9.2, 1.4, 6, couro).c('sela', -5.6, -6, -2.6, .9, 8, 2.6, couro).c('sela', 4.7, -6, -2.6, .9, 8, 2.6, couro)
    m.p('cabeca', 'corpo', (0, -.6, -8)).c('cabeca', -4, -4, -5, 8, 8, 6, ro).c('cabeca', -3, -5, -4.4, 6, 2, 4.6, ro).c('cabeca', -1.6, -.4, -12, 3.2, 1.6, 7.4, ro).p('queixo', 'cabeca', (0, 1.4, -4.6)).c('queixo', -1.4, 0, -7, 2.8, 1.2, 7.4, cl)
    for s, n in LADOS:
        m.c('cabeca', 4 * s - .4, -1.4, -3.4, .8, 1.6, 1.6, preto_olho()).p('nada_' + n, 'corpo', (4.6 * s, 2.4, -4), (0, -24 * s, 26 * s)).c('nada_' + n, 0 if s > 0 else -7, -.5, -1.6, 7, 1.2, 4, ro).c('nada_' + n, 6 if s > 0 else -7.4, -.6, -1, 1.4, 1.4, 3, lu)
    m.p('dorso', 'corpo', (0, -5, 3), (-24, 0, 0)).c('dorso', -.8, -4, 0, 1.6, 4.4, 4.4, ro).c('dorso', -.5, -4.6, 1.6, 1, 1.2, 3, lu)
    m.p('cauda', 'corpo', (0, 0, 6)).c('cauda', -3.4, -3.4, 0, 6.8, 6.6, 6, ro, esq=linhas, dir=linhas).p('cauda2', 'cauda', (0, 0, 6)).c('cauda2', -2, -2, 0, 4, 4, 5, ro).p('leme', 'cauda2', (0, 0, 4.4)).c('leme', -7, -.6, 0, 14, 1.2, 4, ro).c('leme', -7, -.7, 3.4, 5, 1.4, 1.4, lu).c('leme', 2, -.7, 3.4, 5, 1.4, 1.4, lu)
    L.append(m)
    # -------------------------------------------------- CERVO DO VEIO
    pe, cl, es, cr, cr2 = Mat('#c89a5a', 'pelo'), Mat('#f4e4c0', 'pelo'), Mat('#4a3424', 'pelo'), Mat('#3fc8b0', 'cristal', emite=True), Mat('#b8fff0', 'brilho', emite=True)
    def manchas(i, e):
        H, W = i.shape[:2]; g = np.random.default_rng(W * 3 + H)
        for _ in range(W * H // 60): px(i, e, g.integers(1, max(2, W - 2)), g.integers(1, max(2, H // 2 + 1)), 2, 1, '#fff4d8')
    P = dict(cima=manchas, esq=manchas, dir=manchas)
    m = Modelo('cervo_do_veio', 256)
    m.p('corpo', piv=(0, 7, 0)).c('corpo', -4.4, -4.6, -9, 8.8, 9.6, 10, pe, **P).c('corpo', -4, -4, 1, 8, 8.6, 9, pe, **P).c('corpo', -3, 4.2, -7, 6, 1.4, 14, cl).p('sela', 'corpo').c('sela', -4, -5.8, -4, 8, 1.6, 7, couro).c('sela', -5, -4.8, -2, .8, 8, 3, couro).c('sela', 4.2, -4.8, -2, .8, 8, 3, couro).c('sela', -3, -7.2, 2, 6, 1.6, 1.4, ouro)
    m.p('pescoco', 'corpo', (0, -2, -7.4), (28, 0, 0)).c('pescoco', -2.6, -11, -2.6, 5.2, 13, 5.6, pe).c('pescoco', -2, -10, -3.4, 4, 11, 1.2, cl).p('cabeca', 'pescoco', (0, -10.4, 0), (-28, 0, 0)).c('cabeca', -2.8, -5, -4, 5.6, 5.6, 6.4, pe, frente=lambda i, e: px(i, e, 5, 0, 2, 6, '#5ff0d0', True)).c('cabeca', -1.8, -2.4, -8, 3.6, 3, 4.4, Mat('#a87844', 'pelo')).c('cabeca', -1.2, -2.6, -8.4, 2.4, 1.4, 1, Mat('#241a1a', 'liso')).c('cabeca', -1.7, .2, -7.4, 3.4, .8, 3.6, cl)
    for s, n in LADOS:
        m.c('cabeca', 2.8 * s - .4, -3.6, -2.6, .8, 1.8, 1.8, preto_olho()).p('orelha_' + n, 'cabeca', (2.4 * s, -4, 1), (0, 0, 62 * s)).c('orelha_' + n, -1.3, -5, -.6, 2.6, 5.4, 1.2, pe, frente=lambda i, e: px(i, e, 2, 2, 2, 7, '#f4d8c0'))
        m.p('galho_' + n, 'cabeca', (1.6 * s, -4.8, .6), (-12, 0, 24 * s)).c('galho_' + n, -.8, -8, -.8, 1.6, 8.4, 1.6, cr).p('galho2_' + n, 'galho_' + n, (0, -7.6, 0), (22, 0, 30 * s)).c('galho2_' + n, -.7, -7, -.7, 1.4, 7.4, 1.4, cr).c('galho2_' + n, -.4, -8.6, -.4, .8, 1.8, .8, cr2)
        for k, (pai, y, rz, h) in enumerate((('galho_', -3.4, -44, 4), ('galho_', -6.4, 50, 4.4), ('galho2_', -2.6, -52, 4), ('galho2_', -5, 40, 3))): m.p(f'ponta{k}{n}', pai + n, (0, y, 0), (-20, 0, rz * s)).c(f'ponta{k}{n}', -.5, -h, -.5, 1, h, 1, cr).c(f'ponta{k}{n}', -.3, -h - 1, -.3, .6, 1.2, .6, cr2)
        for f, z in (('f', -6.4), ('t', 7)): m.p(f'perna_{f}{n}', 'corpo', (2.7 * s, 4, z)).c(f'perna_{f}{n}', -1.6, -2, -1.8, 3.2, 7, 3.8, pe).c(f'perna_{f}{n}', -1, 4.6, -1, 2, 6.4, 2.2, es).c(f'perna_{f}{n}', -1.3, 10.6, -1.8, 2.6, 2.4, 3.2, cr)
    m.p('cauda', 'corpo', (0, -3, 10), (50, 0, 0)).c('cauda', -1.2, 0, -.8, 2.4, 5, 1.8, cl)
    L.append(m)
    return L

def preto_olho(): return Mat('#1a1420', 'liso')

def guardioes():
    """Chefes das masmorras e do Avesso (1.5)."""
    L = []
    # -------------------------------------------------- DOM OSSAMENTA: rei de ossos com a coroa pregada
    os, os2, ou, pa, al = Mat('#d8ccb0', 'osso'), Mat('#a89878', 'osso'), Mat('#c89a34', 'metal'), Mat('#4a2440', 'pano', cor2='#c89a34'), Mat('#5fe0a0', 'brilho', emite=True)
    m = Modelo('ossamenta', 256)
    m.p('corpo', piv=(0, 0, 0)).c('corpo', -1.6, -16, -1, 3.2, 18, 3.4, os2)
    for k in range(5): w = (17, 18, 16, 14, 11)[k]; m.c('corpo', -w / 2, -15 + k * 3, -5, w, 1.8, 10, os).c('corpo', -w / 2 + 1.6, -15 + k * 3 - .1, -3.6, w - 3.2, 2, 7.2, os2)
    m.c('corpo', -2.6, -11, -3, 5.2, 6, 5, al).c('corpo', -7, 1, -4, 14, 4, 8, os).c('corpo', -7.6, 3, -4.6, 15.2, 2.4, 9.2, ou)
    for k in range(5): m.p(f'saia{k}', 'corpo', (-6 + k * 3, 5, -4), (-6, 0, (k - 2) * 3)).c(f'saia{k}', -1.6, 0, -.3, 3.2, 9 - abs(k - 2) * 1.5, .8, pa)
    m.p('capa', 'corpo', (0, -15, 5), (10, 0, 0)).c('capa', -9, 0, 0, 18, 20, 1, pa).p('capa2', 'capa', (0, 20, 0), (4, 0, 0)).c('capa2', -8, 0, 0, 16, 10, 1, pa)
    m.p('cabeca', 'corpo', (0, -16, -1)).c('cabeca', -5.4, -11, -5.4, 10.8, 9, 10.8, os, frente=lambda i, e: (px(i, e, 3, 7, 5, 6, '#140f1c'), px(i, e, 14, 7, 5, 6, '#140f1c'), px(i, e, 4, 9, 3, 3, '#5fe0a0', True), px(i, e, 15, 9, 3, 3, '#5fe0a0', True), px(i, e, 10, 12, 2, 4, '#140f1c'))).c('cabeca', -6, -13.4, -6, 12, 3.4, 12, ou)
    for k in range(8): a = k * math.pi / 4; m.c('cabeca', math.cos(a) * 5.4 - .8, -17 - (k % 2) * 1.6, math.sin(a) * 5.4 - .8, 1.6, 4.4 + (k % 2) * 1.6, 1.6, ou if k % 2 else al)
    m.p('queixo', 'cabeca', (0, -2.4, .6)).c('queixo', -4, 0, -5.6, 8, 2.6, 6, os, frente=lambda i, e: [px(i, e, 1 + 3 * k, 0, 1, 3, '#140f1c') for k in range(5)])
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (10 * s, -13, 0)).c('braco_' + n, -1.6, -1, -1.6, 3.2, 12, 3.2, os).c('braco_' + n, -4, -4, -4, 8, 5, 8, ou).c('braco_' + n, -1 + s * 2, -8, -1, 2, 5, 2, os).c('braco_' + n, -1 + s * 2, -7, 2, 2, 4, 2, os2)
        m.p('ante_' + n, 'braco_' + n, (0, 11, 0), (-12, 0, 0)).c('ante_' + n, -1.4, 0, -2, 1.4, 10, 1.6, os).c('ante_' + n, .4, 0, 0, 1.4, 10, 1.6, os2).c('ante_' + n, -2.4, 9.6, -2.6, 4.8, 3.6, 5, os).c('ante_' + n, -2.6, 5, -2.6, 5.2, 2, 5.2, ou)
        m.p('perna_' + n, piv=(4 * s, 4, 0)).c('perna_' + n, -1.6, 0, -1.6, 3.2, 10, 3.2, os).c('perna_' + n, -2.4, 8, -2.6, 4.8, 3, 5, ou).c('perna_' + n, -1.4, 10, -1.2, 2.8, 8, 2.8, os2).c('perna_' + n, -2.4, 18, -5, 4.8, 2, 7, os)
    m.p('espadao', 'ante_d', (0, 12, 0), (-78, 0, 0)).c('espadao', -1.2, -2, -1.2, 2.4, 9, 2.4, pa).c('espadao', -6, -4, -1.6, 12, 2.4, 3.2, ou).c('espadao', -2.6, -32, -.8, 5.2, 28, 1.6, Mat('#8a8478', 'metal'), frente=lambda i, e: [px(i, e, 4, a, 2, 3, '#5fe0a0', True) for a in range(4, i.shape[0] - 4, 9)]).c('espadao', -1.4, -35, -.7, 2.8, 3, 1.4, Mat('#8a8478', 'metal'))
    L.append(m)
    # -------------------------------------------------- ORÁCULO DE VIDRO: máscara dentro de anéis que giram
    vi, vi2, ou = Mat('#8fb8dc', 'cristal'), Mat('#e4f8ff', 'cristal', emite=True), Mat('#d8b45a', 'metal')
    m = Modelo('oraculo', 256)
    def olhar(i, e): px(i, e, 5, 10, 8, 3, '#1c2440'); px(i, e, 23, 10, 8, 3, '#1c2440'); px(i, e, 7, 10, 3, 3, '#ffffff', True); px(i, e, 26, 10, 3, 3, '#ffffff', True); px(i, e, 17, 4, 3, 22, '#c8ecff', True); px(i, e, 12, 27, 12, 2, '#1c2440'); [px(i, e, 5 + k * 5, 14, 2, 8 - k % 2 * 3, '#d8f4ff', True) for k in range(6)]
    m.p('corpo', piv=(0, 4, 0)).c('corpo', -9, -12, -3, 18, 18, 4, vi, frente=olhar).c('corpo', -7, 6, -2.6, 14, 4, 3.4, vi).c('corpo', -4, 10, -2, 8, 4, 2.6, vi).c('corpo', -10, -13.4, -3.4, 20, 2.4, 5, ou).c('corpo', -2, -11, 1, 4, 14, 3, vi2)
    for k, (x, h, r) in enumerate(((-7, 8, -18), (-3.6, 11, -8), (0, 14, 0), (3.6, 11, 8), (7, 8, 18))): m.p(f'raio{k}', 'corpo', (x, -13, -1), (0, 0, r)).c(f'raio{k}', -1.4, -h, -1, 2.8, h, 2, vi if k % 2 else vi2).c(f'raio{k}', -.7, -h - 2.4, -.6, 1.4, 2.6, 1.2, vi2)
    for q, (raio, w) in enumerate(((17, 5), (21, 4))):
        m.p(f'anel{q}', 'corpo', (0, -2, 0), (18 if q else -12, 0, 20 if q else -10))
        for k in range(12): a = k * math.pi / 6; m.p(f'elo{q}_{k}', f'anel{q}', (math.sin(a) * raio, 0, math.cos(a) * raio), (0, math.degrees(a), 0)).c(f'elo{q}_{k}', -w / 2, -.9, -.7, w, 1.8, 1.4, ou if k % 3 else vi2)
    for k in range(6): a = k * math.pi / 3; m.p(f'caco{k}', 'corpo', (math.cos(a) * 13, 12 + k % 2 * 5, math.sin(a) * 8), (20 * k, 50 * k, 30)).c(f'caco{k}', -1.6, -3, -.6, 3.2, 6, 1.2, vi if k % 2 else vi2)
    for s, n in LADOS: m.p('mao_' + n, 'corpo', (17 * s, 6, -4), (0, 0, 14 * s)).c('mao_' + n, -2.6, -3, -1.4, 5.2, 6, 2.8, vi).c('mao_' + n, -2.6, -8, -1, 1.4, 5.4, 1.8, vi2).c('mao_' + n, -.7, -9, -1, 1.4, 6.4, 1.8, vi).c('mao_' + n, 1.2, -8, -1, 1.4, 5.4, 1.8, vi2)
    L.append(m)
    # -------------------------------------------------- FORNALHA VIVA
    fe, fe2, ti, fo, br = Mat('#4a4244', 'metal'), Mat('#2e2a2e', 'metal'), Mat('#7a4438', 'pedra'), Mat('#ff8a2e', 'brilho', emite=True), Mat('#2a2024', 'veia', cor2='#ff9a3a')
    def boca(i, e):
        H, W = i.shape[:2]; px(i, e, 4, 6, W - 8, H - 12, '#1a0c0c'); px(i, e, 6, H // 2, W - 12, H // 2 - 8, '#ff9a2e', True); px(i, e, 10, H // 2 + 3, W - 20, H // 2 - 12, '#ffe27a', True)
        for x in range(7, W - 6, 5): px(i, e, x, 5, 2, H - 10, '#3a3234')
    m = Modelo('fornalha', 256)
    m.p('corpo', piv=(0, 4, 0)).c('corpo', -12, -20, -9, 24, 20, 18, ti, frente=boca).c('corpo', -13, -22, -10, 26, 3, 20, fe).c('corpo', -13, -2, -10, 26, 4, 20, fe).c('corpo', -9, 2, -7, 18, 4, 14, br)
    for x in (-12.6, 10.6): m.c('corpo', x, -19, -9.6, 2, 17, 2, fe2).c('corpo', x, -19, 7.6, 2, 17, 2, fe2)
    for k, (x, z, h) in enumerate(((-7, 4, 12), (0, 6, 16), (7, 4, 10))): m.p(f'chamine{k}', 'corpo', (x, -21, z), (-6, 0, (k - 1) * 8)).c(f'chamine{k}', -2.4, -h, -2.4, 4.8, h, 4.8, fe2).c(f'chamine{k}', -3, -h - 2, -3, 6, 2.6, 6, fe).c(f'chamine{k}', -1.6, -h - 2.4, -1.6, 3.2, 1, 3.2, fo)
    m.p('cabeca', 'corpo', (0, -22, -5)).c('cabeca', -5, -6, -5, 10, 7, 8, fe, frente=lambda i, e: (px(i, e, 3, 5, 5, 3, '#ffb04a', True), px(i, e, 12, 5, 5, 3, '#ffb04a', True), px(i, e, 2, 3, 7, 2, '#1c181c'), px(i, e, 11, 3, 7, 2, '#1c181c'))).c('cabeca', -5.6, -7.6, -5.6, 11.2, 2.4, 9.2, fe2)
    for s, n in LADOS:
        m.p('braco_' + n, 'corpo', (15.4 * s, -16, 0)).c('braco_' + n, -3.6, -4, -4, 7.2, 12, 8, fe).c('braco_' + n, -4.4, -5.4, -4.8, 8.8, 4, 9.6, fe2)
        m.p('ante_' + n, 'braco_' + n, (0, 8, 0)).c('ante_' + n, -3, 0, -3.4, 6, 9, 6.8, br).c('ante_' + n, -5, 8, -5.4, 10, 9, 10.8, ti).c('ante_' + n, -5.4, 11, -5.8, 10.8, 2.4, 11.6, fe)
        m.p('perna_' + n, piv=(6 * s, 9, 0)).c('perna_' + n, -4, 0, -4.4, 8, 9, 8.8, fe2).c('perna_' + n, -5, 9, -6.4, 10, 6, 11.4, ti)
    L.append(m)
    # -------------------------------------------------- CUPINZEIRA, a Mãe-Cupim
    ca, ab, am, os, br = Mat('#8a5a2a', 'quitina', cor2='#5a3818', passo=5), Mat('#e8d4a0', 'listra', cor2='#c8a868', passo=5), Mat('#c88a3a', 'quitina'), Mat('#3a2414', 'quitina'), Mat('#ffe27a', 'brilho', emite=True)
    m = Modelo('cupinzeira', 256)
    m.p('corpo', piv=(0, 12, -2)).c('corpo', -6, -7, -7, 12, 11, 13, ca).c('corpo', -7, -8.6, -5, 14, 4, 9, am).c('corpo', -1.4, -9.4, -4, 2.8, 1.6, 7, br)
    ant = 'corpo'
    for k, (w, h) in enumerate(((15, 13), (19, 17), (20, 18), (16, 14), (10, 9))): n = f'ventre{k}'; m.p(n, ant, (0, -2 if k == 0 else 0, 5 if k == 0 else 7)).c(n, -w / 2, -h * .62, 0, w, h, 8, ab).c(n, -w / 2 + 2, -h * .62 - 1.4, 1, w - 4, 2, 5, ca).c(n, -1.6, -h * .62 - 2.2, 2, 3.2, 1.4, 3, br if k % 2 == 0 else am); ant = n
    m.p('cabeca', 'corpo', (0, -4, -7)).c('cabeca', -5.4, -5, -8, 10.8, 9.4, 8.6, ca, frente=lambda i, e: [px(i, e, x, y, w, w, '#ffe27a', True) for x, y, w in ((2, 4, 4), (16, 4, 4), (6, 9, 2), (14, 9, 2), (8, 3, 2), (12, 3, 2))]).c('cabeca', -3, -7.4, -6, 6, 3, 5, am)
    for k, (x, h) in enumerate(((-4, 5), (-1.6, 7.4), (1.6, 7.4), (4, 5))): m.c('cabeca', x - .7, -7 - h, -4, 1.4, h, 1.4, br if k in (1, 2) else am)
    for s, n in LADOS:
        m.p('mand_' + n, 'cabeca', (3.4 * s, 2.6, -8), (0, -14 * s, 0)).c('mand_' + n, -1.6, -1.4, -8, 3.2, 3, 8.4, os).c('mand_' + n, -1.6 - 2 * s, -1, -11, 3, 2.2, 3.4, os)
        m.p('antena_' + n, 'cabeca', (2.6 * s, -5, -6), (-50, 0, 28 * s)).c('antena_' + n, -.5, -11, -.5, 1, 11, 1, os).c('antena_' + n, -.8, -12.4, -.8, 1.6, 1.8, 1.6, br)
        for k in range(3): m.p(f'pata{k}{n}', 'corpo', (6 * s, 1, -5 + k * 4.4), (0, (26 - 26 * k) * s, -28 * s)).c(f'pata{k}{n}', 0 if s > 0 else -11, -1.4, -1.4, 11, 2.8, 2.8, am).p(f'pe{k}{n}', f'pata{k}{n}', (11 * s, 0, 0), (0, 0, 84 * s)).c(f'pe{k}{n}', 0 if s > 0 else -14, -1, -1, 14, 2, 2, os)
    L.append(m)
    # -------------------------------------------------- REVERSO: a sombra que aprendeu a andar sem dono
    so, so2, lu, os = Mat('#2a1f4a', 'pano', cor2='#6a4ab0'), Mat('#171030', 'veia', cor2='#b07aff'), Mat('#d8a8ff', 'brilho', emite=True), Mat('#8a78b8', 'osso')
    m = Modelo('reverso', 256)
    m.p('corpo', piv=(0, -4, 0)).c('corpo', -7, -14, -4, 14, 12, 8, so2).c('corpo', -5, -2, -3.4, 10, 8, 6.8, so).c('corpo', -8, -15.4, -5, 16, 4, 10, so).c('corpo', -1.6, -12, -4.8, 3.2, 8, 1, lu)
    ant = 'corpo'
    for k, w in enumerate((12, 9.4, 6.4, 3.4)): n = f'cauda{k}'; m.p(n, ant, (0, 6 if k == 0 else 7, 0), (4, 0, 0)).c(n, -w / 2, 0, -w / 3, w, 7.6, w / 1.5, so if k % 2 == 0 else so2); ant = n
    m.p('cabeca', 'corpo', (0, -15, 0), (0, 0, 180)).c('cabeca', -4.6, -1, -4.4, 9.2, 10, 8.8, os, frente=lambda i, e: (px(i, e, 3, 7, 4, 5, '#120a24'), px(i, e, 11, 7, 4, 5, '#120a24'), px(i, e, 4, 9, 2, 2, '#e8c8ff', True), px(i, e, 12, 9, 2, 2, '#e8c8ff', True), px(i, e, 4, 15, 10, 2, '#120a24'), [px(i, e, 5 + 2 * k, 15, 1, 1, '#e8c8ff', True) for k in range(4)])).c('cabeca', -5.4, 6, -5, 10.8, 5, 10, so)
    for k in range(6): a = k * math.pi / 3; m.p(f'caco{k}', 'corpo', (math.cos(a) * 12, -24, math.sin(a) * 12), (180, math.degrees(-a), 0)).c(f'caco{k}', -1.2, -5, -.8, 2.4, 6 + k % 2 * 3, 1.6, lu if k % 2 else so2)
    for s, n in LADOS:
        for q, y in ((0, -12), (1, -6)):
            m.p(f'braco{q}_{n}', 'corpo', (8 * s, y, 0), (0, 0, (-24 - q * 14) * s)).c(f'braco{q}_{n}', -1.8, -1, -1.8, 3.6, 12, 3.6, so if q == 0 else so2).p(f'ante{q}_{n}', f'braco{q}_{n}', (0, 11, 0), (-30, 0, 18 * s)).c(f'ante{q}_{n}', -1.4, 0, -1.4, 2.8, 11, 2.8, so2)
            for d in (-1.6, 0, 1.6): m.c(f'ante{q}_{n}', d - .5, 10.6, -1, 1, 5 - abs(d) * .6, 1, lu)
    L.append(m)
    # -------------------------------------------------- NÁUFRAGA: caranguejo-eremita que mora num casco de navio
    ca, ca2, cl, md, md2, br, ve = Mat('#a8442e', 'quitina', cor2='#7a2e22', passo=5), Mat('#d87850', 'quitina'), Mat('#f0d8b8', 'osso'), Mat('#6a4a30', 'madeira'), Mat('#4a3424', 'madeira'), Mat('#5ac8f5', 'brilho', emite=True), Mat('#c8bca0', 'pano')
    vigia = lambda i, e: [px(i, e, x, 5, 4, 4, '#2a1a10') or px(i, e, x + 1, 6, 2, 2, '#5ac8f5', True) for x in range(6, i.shape[1] - 6, 11)]
    m = Modelo('naufraga', 256)
    m.p('corpo', piv=(0, 16.4, 0)).c('corpo', -9, -5, -9, 18, 8, 15, ca).c('corpo', -7.6, -6.4, -8, 15.2, 2, 11, ca2).c('corpo', -7, 2, -7.4, 14, 2.4, 12, cl).c('corpo', -3, -1, -10.4, 6, 3, 2, Mat('#3a1c18', 'quitina'))
    m.p('casco', 'corpo', (0, -6, 3), (-14, 0, 5)).c('casco', -8, -4, -9, 16, 6, 22, md2, esq=vigia, dir=vigia).c('casco', -9.4, -10, -10, 18.8, 6.4, 24, md, esq=vigia, dir=vigia).c('casco', -10, -11.6, -10.6, 20, 2, 25, md2).c('casco', -5, -7, -14, 10, 5, 5, md).c('casco', -1, -9, -19, 2, 2, 9, md2)
    m.c('casco', -7, -17, 6, 14, 6, 7, md, costas=vigia).c('casco', -8, -18.4, 5, 16, 2, 9, md2)
    m.p('mastro', 'casco', (0, -11, -1), (8, 0, 14)).c('mastro', -1.2, -20, -1.2, 2.4, 20, 2.4, md2).c('mastro', -9, -15, -.8, 18, 1.6, 1.6, md).c('mastro', -7.6, -13.6, .2, 8, 9, .5, ve).c('mastro', 2, -13.6, .2, 5, 5, .5, ve).p('bandeira', 'mastro', (0, -20, 0)).c('bandeira', 0, 0, -.2, 7, 4.4, .5, Mat('#2f5f8a', 'pano'))
    for k, (x, y, z) in enumerate(((-9.6, -6, 2), (9.2, -3, -4), (-4, -12.6, -6), (6, -12.6, 2))): m.p(f'craca{k}', 'casco', (x, y, z)).c(f'craca{k}', -1.6, -1.6, -1.6, 3.2, 3.2, 3.2, cl).c(f'craca{k}', -.7, -2, -.7, 1.4, .8, 1.4, br)
    for s, n in LADOS:
        m.p('olho_' + n, 'corpo', (3 * s, -5.4, -8), (-14, 0, 12 * s)).c('olho_' + n, -.7, -6, -.7, 1.4, 6, 1.4, ca2).c('olho_' + n, -1.6, -8.6, -1.6, 3.2, 3.2, 3.2, br).c('olho_' + n, -.6, -8, -2, 1.2, 2, .8, Mat('#0a1420', 'liso'))
        m.p('braco_' + n, 'corpo', (9 * s, -2, -6), (0, -22 * s, 0)).c('braco_' + n, -2.6, -2.4, -9, 5.2, 5, 10, ca).p('garra_' + n, 'braco_' + n, (0, 0, -9), (0, 30 * s, 0)).c('garra_' + n, -4.4, -4, -9, 8.8, 8, 10, ca2).c('garra_' + n, -4 * s - 1.8 if s > 0 else 4 - 1.8, -3, -17, 3.6, 6, 9, ca).c('garra_' + n, -3.4 * s - .9, -1, -18.6, 1.8, 3, 2, cl)
        m.p('pinca_' + n, 'garra_' + n, (3 * s, 0, -8)).c('pinca_' + n, -1.4, -2.4, -8, 2.8, 4.8, 8.4, ca).c('pinca_' + n, -.8, -1, -9.4, 1.6, 2.4, 1.8, cl)
        for k in range(3): m.p(f'pata{k}{n}', 'corpo', (8.6 * s, 0, -2 + k * 4), (0, (12 - 20 * k) * s, -24 * s)).c(f'pata{k}{n}', 0 if s > 0 else -11, -1.6, -1.6, 11, 3.2, 3.2, ca).p(f'pe{k}{n}', f'pata{k}{n}', (11 * s, 0, 0), (0, 0, 82 * s)).c(f'pe{k}{n}', 0 if s > 0 else -13, -1.1, -1.1, 13, 2.2, 2.2, ca2)
    L.append(m)
    return L
