"""Modelos originais das criaturas. Frente = -z, chão = y 24, y cresce para baixo."""
from pintura import *

def olhos(cor, y=.5, larg=2, alt=2, sep=.24, brilha=True, bravo=True):
    def f(img, em):
        H, W = img.shape[:2]; cy = int(H * y); a = int(W * sep)
        for lado, x in ((0, a - larg // 2), (1, W - a - larg + larg // 2)):
            px(img, em, x - 1, cy - 1, larg + 2, alt + 2, '#140f1c'); px(img, em, x, cy, larg, alt, cor, brilha); px(img, em, x if lado else x + larg - 1, cy, 1, 1, '#ffffff', brilha)
            if bravo: px(img, em, x - 1, cy - 2, larg + 2, 1, '#140f1c')
    return f

def dentes(cor='#e8dcc0', y=.8, passo=3, alt=2):
    def f(img, em):
        H, W = img.shape[:2]
        px(img, em, 1, int(H * y) - 1, W - 2, alt + 2, '#1a0d14')
        for x in range(2, W - 2, passo): px(img, em, x, int(H * y) - 1, max(1, passo - 1), alt, cor); px(img, em, x + 1, int(H * y) + alt - 1, max(1, passo - 2), 1, cor, k=.8)
    return f

def monstros():
    L = []
    # -------------------------------------------------- RASTEJO: centopeia de lanterna
    q, br, os = Mat('#3d3558', 'quitina', cor2='#2b2542', passo=4), Mat('#5ff0d0', 'brilho', emite=True), Mat('#cdbf9f', 'osso')
    m = Modelo('rastejo', 64)
    m.p('corpo', piv=(0, 18, -3)).c('corpo', -4, -3, -4, 8, 5, 7, q).c('corpo', -3, -4.5, -3, 6, 2, 5, Mat('#4d4470', 'quitina')).c('corpo', -1.5, -6, -2, 3, 2, 3, br)
    m.p('cabeca', 'corpo', (0, 0, -4)).c('cabeca', -3, -2.5, -5, 6, 4, 5, q, frente=olhos('#5ff0d0', .35, 3, 2, .22)).c('cabeca', -3.5, -3.5, -4, 7, 1, 4, os)
    for s in (-1, 1): m.p(f'mand{"e" if s > 0 else "d"}', 'cabeca', (2 * s, 1, -5), (0, 0, 0)).c(f'mand{"e" if s > 0 else "d"}', -.5, -.5, -3, 1, 1, 3, os).c(f'mand{"e" if s > 0 else "d"}', -.5 - s, -.5, -4, 1, 1, 2, os)
    m.p('meio', 'corpo', (0, 0, 3)).c('meio', -3.5, -2.5, 0, 7, 4, 6, q).c('meio', -2, -4, 1, 4, 2, 4, Mat('#4d4470', 'quitina')).c('meio', -1, -5, 2, 2, 1, 2, br)
    m.p('cauda', 'meio', (0, 0, 6)).c('cauda', -2.5, -2, 0, 5, 3, 5, q).c('cauda', -.5, -3, 1, 1, 1, 3, br)
    m.p('ferrao', 'cauda', (0, -1, 5), (35, 0, 0)).c('ferrao', -1, -1, 0, 2, 2, 5, q).c('ferrao', -.5, -.5, 5, 1, 1, 3, os)
    for i, (pai, z) in enumerate((('corpo', -2), ('corpo', 1), ('meio', 1), ('meio', 4))):
        for s, n in ((-1, 'd'), (1, 'e')):
            m.p(f'pata{i}{n}', pai, (3.5 * s, 1, z), (0, 0, 28 * s)).c(f'pata{i}{n}', 0 if s > 0 else -5, -.5, -.5, 5, 1, 1, q)
            m.p(f'pe{i}{n}', f'pata{i}{n}', (5 * s, 0, 0), (0, 0, 42 * s)).c(f'pe{i}{n}', 0 if s > 0 else -4, -.5, -.5, 4, 1, 1, os)
    L.append(m)

    # -------------------------------------------------- ESTILHAÇO: cão de vidro
    v, v2, nu = Mat('#4fa7bf', 'cristal'), Mat('#c8f8ff', 'cristal', emite=True), Mat('#24505f', 'cristal')
    m = Modelo('estilhaco', 64)
    m.p('corpo', piv=(0, 13, 0)).c('corpo', -3.5, -4, -7, 7, 8, 7, v).c('corpo', -3, -3, 0, 6, 6, 7, nu).c('corpo', -1.5, -1, -7.6, 3, 4, 1, v2)
    for i, (x, z, h, r) in enumerate(((0, -5, 8, -12), (-2, -2, 6, -24), (2, -1, 7, -18), (0, 2, 6, -30), (-1.5, 5, 4, -40), (1.5, 5, 4, -36))):
        m.p(f'caco{i}', 'corpo', (x, -3.5, z), (r, 0, x * 8)).c(f'caco{i}', -1, -h, -1, 2, h, 2, v2 if i % 3 == 0 else v).c(f'caco{i}', -.5, -h - 2, -.5, 1, 2, 1, v2)
    m.p('cabeca', 'corpo', (0, -3, -7)).c('cabeca', -3, -3, -5, 6, 6, 6, v, frente=olhos('#ffffff', .3, 3, 2, .22)).c('cabeca', -1.5, -.5, -9, 3, 2, 4, nu).p('queixo', 'cabeca', (0, 1.5, -5)).c('queixo', -1.5, 0, -4, 3, 1, 5, v).c('queixo', -1, -1, -3.5, 2, 1, 1, v2)
    for s, n in ((-1, 'd'), (1, 'e')): m.p('orelha' + n, 'cabeca', (2 * s, -3, -1), (-14, 0, 16 * s)).c('orelha' + n, -1, -5, -.5, 2, 5, 1, v).c('orelha' + n, -.5, -6.5, -.5, 1, 2, 1, v2)
    for n, x, z in (('perna_fd', -2.5, -5), ('perna_fe', 2.5, -5), ('perna_td', -2.5, 5), ('perna_te', 2.5, 5)): m.p(n, 'corpo', (x, 2, z)).c(n, -1.5, -1, -1.5, 3, 5, 3, v).c(n, -1, 4, -1, 2, 4, 2, nu).c(n, -1.5, 7, -2, 3, 2, 3, v2)
    m.p('cauda', 'corpo', (0, -2, 7), (28, 0, 0)).c('cauda', -1, -1, 0, 2, 2, 5, v).p('cauda2', 'cauda', (0, 0, 5), (18, 0, 0)).c('cauda2', -.5, -.5, 0, 1, 1, 5, v2)
    L.append(m)

    # -------------------------------------------------- LAMPARINO: lanterna assombrada
    fe, fo, pa, pa2 = Mat('#4b4038', 'metal'), Mat('#ffb648', 'brilho', emite=True), Mat('#4a3b56', 'pano'), Mat('#6b4f6d', 'pano')
    m = Modelo('lamparino', 64)
    m.p('cabeca', piv=(0, 2, 0)).c('cabeca', -5, -1, -5, 10, 1, 10, fe).c('cabeca', -5, -10, -5, 10, 1, 10, fe).c('cabeca', -3, -12, -3, 6, 2, 6, fe).c('cabeca', -1, -14, -1, 2, 2, 2, fe)
    for x in (-5, 4):
        for z in (-5, 4): m.c('cabeca', x, -9, z, 1, 8, 1, fe)
    m.p('chama', 'cabeca', (0, -1, 0)).c('chama', -2.5, -6, -2.5, 5, 6, 5, fo, frente=lambda i, e: (px(i, e, 2, 4, 2, 3, '#5a1f10'), px(i, e, 6, 4, 2, 3, '#5a1f10'), px(i, e, 3, 9, 4, 1, '#5a1f10'))).c('chama', -1.5, -8, -1.5, 3, 2, 3, Mat('#fff0a8', 'brilho', emite=True))
    m.p('corpo', piv=(0, 2, 0)).c('corpo', -4, 0, -3, 8, 6, 6, pa).c('corpo', -5, -.5, -3.5, 10, 3, 7, pa2)
    m.p('manto', 'corpo', (0, 6, 0)).c('manto', -4.5, 0, -3.5, 9, 6, 7, pa).p('manto2', 'manto', (0, 6, 0)).c('manto2', -3.5, 0, -2.5, 7, 5, 5, pa2).p('manto3', 'manto2', (0, 5, 0)).c('manto3', -2, 0, -1.5, 4, 4, 3, pa)
    for s, n in ((-1, 'd'), (1, 'e')): m.p('braco_' + n, 'corpo', (5 * s, 1, 0), (-35, 0, 0)).c('braco_' + n, -1.5, -1, -1.5, 3, 7, 3, pa2).c('braco_' + n, -1, 6, -1, 2, 4, 2, fe).c('braco_' + n, -1.5, 9, -1.5, 3, 2, 3, fe)
    m.p('corrente', 'braco_e', (0, 11, 0), (35, 0, 0)).c('corrente', -.5, 0, -.5, 1, 4, 1, fe).c('corrente', -1.5, 4, -1.5, 3, 4, 3, fo)
    L.append(m)

    # -------------------------------------------------- CORNETEIRO
    pe, tr, ch, cr = Mat('#8f8468', 'osso'), Mat('#6a4a34', 'pano', cor2='#c9a24a'), Mat('#c9a868', 'osso'), Mat('#3b2c28', 'pano')
    m = Modelo('corneteiro', 64)
    m.p('corpo', piv=(0, 12, 0), rot=(14, 0, 0)).c('corpo', -4, -12, -2.5, 8, 12, 5, tr).c('corpo', -4.5, -13, -1, 9, 6, 5, cr).c('corpo', -4.5, -3, -3, 9, 2, 6, Mat('#c9a24a', 'metal')).c('corpo', -3.5, -1, -3, 7, 7, 1, tr)
    m.p('cabeca', 'corpo', (0, -12, -1), (-14, 0, 0)).c('cabeca', -3.5, -7, -4, 7, 7, 7, pe, frente=lambda i, e: (olhos('#ffcf5a', .4, 3, 3, .24)(i, e), dentes(y=.86, passo=2, alt=2)(i, e))).c('cabeca', -4.5, -8.5, -3.5, 9, 9, 8, cr, .1).c('cabeca', -5, -9, -5, 10, 2, 3, cr)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('braco_' + n, 'corpo', (5 * s, -11, 0)).c('braco_' + n, -1.5, -1, -1.5, 3, 6, 3, tr).c('braco_' + n, -1, 5, -1, 2, 6, 2, pe).c('braco_' + n, -1.5, 10, -1.5, 3, 2, 3, pe).c('braco_' + n, -2, -2, -2, 4, 3, 4, Mat('#c9a24a', 'metal'))
        m.p('perna_' + n, piv=(2 * s, 12, 0)).c('perna_' + n, -1.5, 0, -1.5, 3, 6, 3, cr).c('perna_' + n, -1, 6, -1, 2, 5, 2, pe).c('perna_' + n, -1.5, 10, -3, 3, 2, 5, cr)
    m.p('corneta', 'braco_d', (0, 11, 0), (-90, 0, 0))
    for i, (w, z) in enumerate(((2, 0), (3, -4), (4, -8), (6, -11), (8, -13))): m.c('corneta', -w / 2, -w / 2 - i * i * .35, z - 3, w, w, 4 if i < 3 else 3, ch if i % 2 == 0 else Mat('#c9a24a', 'metal'))
    m.c('corneta', -2.5, -8, -16.4, 5, 5, 1, Mat('#5ff0d0', 'brilho', emite=True))
    L.append(m)

    # -------------------------------------------------- BADALO: cabeça de sino
    bz, bz2, pd, br = Mat('#a8803c', 'metal'), Mat('#7d5c2c', 'metal'), Mat('#6b6257', 'pedra'), Mat('#ffc860', 'brilho', emite=True)
    m = Modelo('badalo', 128)
    m.p('corpo', piv=(0, 8, 0)).c('corpo', -10, -18, -6, 20, 13, 12, pd).c('corpo', -7, -5, -5, 14, 8, 10, Mat('#57504a', 'pedra')).c('corpo', -7.5, 0, -5.5, 15, 3, 11, bz2).c('corpo', -8, -16, -7, 16, 6, 2, bz).c('corpo', -2, -11, -7.4, 4, 4, 1, br)
    for i, x in enumerate((-5, 0, 5)): m.c('corpo', x - 1, 3, -5.6, 3, 6 + i % 2 * 2, 1, Mat('#5b3d2e', 'pano'))
    m.p('cabeca', 'corpo', (0, -17, -2))
    for w, y, h in ((13, -4, 4), (11, -9, 5), (9, -13, 4), (5, -15, 2)): m.c('cabeca', -w / 2, y, -w / 2, w, h, w, bz if w != 11 else bz2, **({'frente': lambda i, e: (olhos('#ffd070', .45, 4, 2, .24)(i, e), [px(i, e, 12 + (k % 3) - k // 4, k, 1, 1, '#ffd070', True) for k in range(0, 10)])} if w == 11 else {}))
    m.c('cabeca', -1.5, -18, -1.5, 3, 3, 3, bz2).p('lingua', 'cabeca', (0, 0, 0)).c('lingua', -1, 0, -1, 2, 4, 2, bz2).c('lingua', -2, 4, -2, 4, 3, 4, br)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('braco_' + n, 'corpo', (12 * s, -14, 0)).c('braco_' + n, -3.5, -4, -4, 7, 9, 8, pd).c('braco_' + n, -4, -6, -4.5, 8, 4, 9, bz).c('braco_' + n, -2.5, 5, -3, 5, 8, 6, Mat('#57504a', 'pedra')).c('braco_' + n, -4.5, 13, -4.5, 9, 9, 9, bz2).c('braco_' + n, -5, 15, -5, 10, 2, 10, bz)
        m.p('perna_' + n, piv=(4.5 * s, 11, 0)).c('perna_' + n, -3, 0, -3, 6, 8, 6, pd).c('perna_' + n, -4, 8, -5, 8, 5, 9, bz2)
    L.append(m)
    # -------------------------------------------------- FIANDEIRA: aranha-tear de seda luminosa
    q, os, fi, br = Mat('#4a3f5c', 'quitina', cor2='#352c46', passo=4), Mat('#cdbf9f', 'osso'), Mat('#e8e0f4', 'pano'), Mat('#ff7ad0', 'brilho', emite=True)
    m = Modelo('fiandeira', 128)
    m.p('corpo', piv=(0, 14, 0)).c('corpo', -4, -3, -5, 8, 6, 8, q).c('corpo', -3, -4, -4, 6, 1, 6, os)
    m.p('abdome', 'corpo', (0, -1, 3), (18, 0, 0)).c('abdome', -6, -6, 0, 12, 10, 12, q).c('abdome', -4, -8, 2, 8, 2, 8, fi).c('abdome', -1.5, -6.6, 1, 3, 1, 10, br).c('abdome', -2, -2, 12, 4, 4, 2, fi)
    for x in (-5, 4): m.c('abdome', x, -11, 3, 1, 5, 1, os).c('abdome', x, -11, 8, 1, 5, 1, os)
    m.c('abdome', -5, -11.4, 3, 10, 1, 1, os).c('abdome', -5, -11.4, 8, 10, 1, 1, os).c('abdome', -4, -10.6, 3.3, 8, 3, .4, fi)
    m.p('cabeca', 'corpo', (0, -1, -5)).c('cabeca', -3.5, -3, -5, 7, 6, 5, q, frente=lambda i, e: [px(i, e, x, y, w, w, '#ff7ad0', True) for x, y, w in ((1, 4, 3), (10, 4, 3), (4, 2, 2), (8, 2, 2), (6, 6, 2))])
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('mand' + n, 'cabeca', (2 * s, 2, -5)).c('mand' + n, -1, 0, -1, 2, 4, 2, os)
        for k in range(4): m.p(f'pata{k}{n}', 'corpo', (4 * s, -1, -4 + k * 2.4), (0, (34 - 24 * k) * s, -34 * s)).c(f'pata{k}{n}', 0 if s > 0 else -9, -1, -1, 9, 2, 2, q).p(f'pe{k}{n}', f'pata{k}{n}', (9 * s, 0, 0), (0, 0, 92 * s)).c(f'pe{k}{n}', 0 if s > 0 else -15, -.5, -.5, 15, 1, 1, os)
    L.append(m)

    # -------------------------------------------------- ESCUDEIRO OCO: armadura vazia atrás de uma porta de ferro
    fe, fe2, ch, va = Mat('#69707c', 'metal'), Mat('#4a505c', 'metal'), Mat('#8a5a2c', 'metal'), Mat('#7ad8ff', 'brilho', emite=True)
    m = Modelo('escudeiro', 128)
    m.p('corpo', piv=(0, 12, 0)).c('corpo', -5, -12, -3, 10, 8, 6, fe).c('corpo', -4, -4, -2.5, 8, 4, 5, fe2).c('corpo', -2, -10, -3.3, 4, 4, 1, va).c('corpo', -5.4, -1, -3.2, 10.8, 5, 6.4, fe2)
    m.p('cabeca', 'corpo', (0, -12, 0)).c('cabeca', -4, -8, -4, 8, 8, 8, fe, frente=lambda i, e: (px(i, e, 2, 6, 12, 3, '#0c0f16'), px(i, e, 4, 7, 2, 1, '#7ad8ff', True), px(i, e, 10, 7, 2, 1, '#7ad8ff', True), [px(i, e, 5 + k * 2, 11, 1, 3, '#0c0f16') for k in range(4)])).c('cabeca', -4.4, -8.6, -4.4, 8.8, 2, 8.8, ch).c('cabeca', -.5, -12, -3, 1, 4, 7, Mat('#33587a', 'pelo'))
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('braco_' + n, 'corpo', (6.5 * s, -10, 0)).c('braco_' + n, -2, -2, -2, 4, 11, 4, fe2).c('braco_' + n, -2.8, -3.2, -2.8, 5.6, 4, 5.6, fe).c('braco_' + n, -2.4, 6, -2.4, 4.8, 4, 4.8, ch)
        m.p('perna_' + n, piv=(2.6 * s, 12, 0)).c('perna_' + n, -2, 0, -2, 4, 12, 4, fe2).c('perna_' + n, -2.4, 6, -2.8, 4.8, 6, 5.2, fe)
    m.p('porta', 'braco_e', (0, 7, -3)).c('porta', -7, -12, -1.5, 11, 22, 2, fe, frente=lambda i, e: (px(i, e, 10, 12, 2, 20, '#7ad8ff', True), px(i, e, 5, 20, 12, 2, '#7ad8ff', True))).c('porta', -7.6, -12.6, -1.9, 12.2, 2, 2.8, ch).c('porta', -7.6, 8.6, -1.9, 12.2, 2, 2.8, ch)
    m.p('maca', 'braco_d', (0, 9, 0), (-80, 0, 0)).c('maca', -.8, -11, -.8, 1.6, 15, 1.6, Mat('#5b4030', 'madeira')).c('maca', -2.5, -16, -2.5, 5, 6, 5, fe).c('maca', -3.4, -14, -1, 6.8, 2, 2, ch).c('maca', -1, -14, -3.4, 2, 2, 6.8, ch)
    L.append(m)

    # -------------------------------------------------- VITRALHO: mariposa de vitral
    co, ch, br = Mat('#3a3448', 'pelo'), Mat('#1c1a26', 'metal'), Mat('#fff0a0', 'brilho', emite=True)
    def vitral(i, e):
        H, W = i.shape[:2]; cs = ('#e0503a', '#f0b030', '#3fa7d6', '#58b368', '#9a5fd0')
        for y in range(H):
            for x in range(W):
                u, v = (x + y // 2) // 6, (y + x // 3) // 5
                if (x + y // 2) % 6 == 0 or (y + x // 3) % 5 == 0 or y in (0, H - 1) or x in (0, W - 1): px(i, e, x, y, 1, 1, '#1c1a26')
                else: px(i, e, x, y, 1, 1, cs[(u * 3 + v * 2) % 5], (u + v) % 2 == 0, 1.05)
    m = Modelo('vitralho', 128)
    m.p('corpo', piv=(0, 17, 0)).c('corpo', -2, -2, -3, 4, 4, 4, co).c('corpo', -1.5, -1.5, 1, 3, 3, 7, Mat('#4a4058', 'listra', cor2='#2c2838', passo=2)).c('corpo', -.5, -.5, 8, 1, 1, 3, br)
    m.p('cabeca', 'corpo', (0, 0, -3)).c('cabeca', -1.5, -1.5, -3, 3, 3, 3, co).c('cabeca', -2.2, -1.2, -2.6, 1.4, 2, 2, br).c('cabeca', .8, -1.2, -2.6, 1.4, 2, 2, br)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('antena_' + n, 'cabeca', (1 * s, -1.5, -2), (-40, 0, 24 * s)).c('antena_' + n, -.3, -5, -.3, .6, 5, .6, ch)
        m.p('asa1_' + n, 'corpo', (2 * s, -1, -2)).c('asa1_' + n, 0 if s > 0 else -13, -.2, -4, 13, .4, 9, ch, cima=vitral, baixo=vitral)
        m.p('asa2_' + n, 'corpo', (2 * s, -.6, 3), (0, -18 * s, 0)).c('asa2_' + n, 0 if s > 0 else -9, -.2, -1, 9, .4, 8, ch, cima=vitral, baixo=vitral)
    L.append(m)

    # -------------------------------------------------- CEIFADOR DE BRUMA
    ma, ma2, os, br, fo = Mat('#2c3448', 'pano', cor2='#5a6a8a'), Mat('#1e2434', 'pano'), Mat('#d8d0bc', 'osso'), Mat('#b48aff', 'brilho', emite=True), Mat('#a8b4c8', 'metal')
    m = Modelo('ceifador', 128)
    m.p('corpo', piv=(0, 2, 0)).c('corpo', -4.5, -4, -2.5, 9, 12, 5, ma).c('corpo', -5.5, -5, -3.2, 11, 5, 6.4, ma2)
    m.p('manto', 'corpo', (0, 8, 0)).c('manto', -5, 0, -3, 10, 6, 6, ma).p('manto2', 'manto', (0, 6, 0)).c('manto2', -4, 0, -2.4, 8, 5, 5, ma2)
    for k, x in enumerate((-3.5, -1, 1.5)): m.p(f'trapo{k}', 'manto2', (x + 1, 5, 0)).c(f'trapo{k}', -1, 0, -1.5, 2, 4 + k % 2 * 2, 3, ma)
    m.p('cabeca', 'corpo', (0, -5, 0)).c('cabeca', -3, -7, -3.4, 6, 7, 6, os, frente=lambda i, e: (olhos('#b48aff', .4, 3, 3, .26)(i, e), px(i, e, 5, 8, 2, 2, '#140f1c'), [px(i, e, 3 + k * 2, 11, 1, 2, '#140f1c') for k in range(4)])).c('cabeca', -4.4, -8.6, -3, 8.8, 9.4, 7.4, ma2).c('cabeca', -4.6, -9, -5, 9.2, 2.4, 3, ma).c('cabeca', -2, -7, 4, 4, 4, 3, ma)
    for s, n in ((-1, 'd'), (1, 'e')): m.p('braco_' + n, 'corpo', (5.5 * s, -3, 0), (-30, 0, 0)).c('braco_' + n, -2, -1.5, -2, 4, 8, 4, ma).c('braco_' + n, -1, 6, -1, 2, 5, 2, os).c('braco_' + n, -1.4, 10, -1.6, 2.8, 2, 3, os)
    m.p('foice', 'braco_d', (0, 11, 0), (-60, 0, 0)).c('foice', -.7, -18, -.7, 1.4, 28, 1.4, Mat('#4a3a34', 'madeira')).c('foice', -1.2, -19, -1.2, 2.4, 3, 2.4, br)
    for k, (y, z, w) in enumerate(((-18.6, -5, 5), (-18, -9.6, 5), (-16.4, -13.4, 4), (-14, -16, 3))): m.c('foice', -.4, y, z, .8, 2.6 - k * .3, w, fo).c('foice', -.5, y + 2.1 - k * .3, z, 1, .6, w, br)
    L.append(m)

    # -------------------------------------------------- TOUPEIRÃO: escavador de broca
    pe, pe2, ro, os, br = Mat('#6a5444', 'pelo'), Mat('#4a3a30', 'pelo'), Mat('#7c7468', 'pedra'), Mat('#e0d4b4', 'osso'), Mat('#ffb040', 'brilho', emite=True)
    m = Modelo('toupeira', 128)
    m.p('corpo', piv=(0, 15, 0)).c('corpo', -6, -6, -7, 12, 11, 15, pe).c('corpo', -5, -8, -4, 10, 3, 10, ro).c('corpo', -3, -10, -1, 6, 2, 5, ro).c('corpo', -1.5, -9, 1, 3, 1.4, 2, br).c('corpo', -5, 3, -6, 10, 3, 13, pe2)
    m.p('cabeca', 'corpo', (0, 0, -7)).c('cabeca', -4, -4, -5, 8, 8, 6, pe, frente=lambda i, e: (px(i, e, 2, 4, 2, 2, '#ffb040', True), px(i, e, 12, 4, 2, 2, '#ffb040', True))).p('broca', 'cabeca', (0, 1, -5)).c('broca', -2.5, -2.5, -3, 5, 5, 3, Mat('#e08a8a', 'pele')).c('broca', -1.8, -1.8, -6, 3.6, 3.6, 3, Mat('#a8906a', 'metal')).c('broca', -1, -1, -9, 2, 2, 3, os)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('braco_' + n, 'corpo', (6 * s, 1, -4), (0, 20 * s, 0)).c('braco_' + n, -1 if s > 0 else -5, -2, -3, 6, 5, 6, pe2)
        for k in range(3): m.c('braco_' + n, (3.4 if s > 0 else -5) + (0 if s > 0 else .2), -1.6 + k * 1.7, -7.4, 1.4, 1.3, 5, os)
        m.p('perna_' + n, 'corpo', (4 * s, 4, 5)).c('perna_' + n, -2, 0, -2, 4, 5, 5, pe2)
    m.p('cauda', 'corpo', (0, 1, 8)).c('cauda', -1, -1, 0, 2, 2, 6, Mat('#e08a8a', 'pele'))
    L.append(m)
    return L

def chefes():
    L = []
    # -------------------------------------------------- VORGRUN, o Sineiro de Ferro
    fe, fe2, ou, br, ca, co = Mat('#4d5160', 'metal'), Mat('#363a48', 'metal'), Mat('#c08a34', 'metal'), Mat('#ff9a3c', 'brilho', emite=True), Mat('#7a2b2b', 'pano', cor2='#c08a34'), Mat('#5a4032', 'pano')
    m = Modelo('vorgrun', 256)
    m.p('corpo', piv=(0, 0, 0)).c('corpo', -11, -20, -7, 22, 15, 14, fe).c('corpo', -8, -5, -6, 16, 9, 12, fe2).c('corpo', -9, 2, -7, 18, 4, 14, ou).c('corpo', -9, -18, -8.5, 18, 10, 2, fe2).c('corpo', -4, -16, -9.2, 8, 7, 1, ou).c('corpo', -2.5, -15, -9.8, 5, 5, 1, br)
    for i in range(4): m.c('corpo', -8 + i * 4.4, 6, -7.2, 3.6, 9 - (i in (0, 3)) * 3, 1, co if i % 2 else ca)
    m.p('capa', 'corpo', (0, -19, 7), (8, 0, 0)).c('capa', -10, 0, 0, 20, 18, 1, ca).p('capa2', 'capa', (0, 18, 0), (4, 0, 0)).c('capa2', -9, 0, 0, 18, 14, 1, ca)
    m.p('cabeca', 'corpo', (0, -20, -2)).c('cabeca', -5, -10, -5, 10, 10, 10, fe, frente=lambda i, e: (px(i, e, 2, 7, 16, 3, '#100a10'), px(i, e, 4, 7, 4, 2, '#ffb050', True), px(i, e, 12, 7, 4, 2, '#ffb050', True), px(i, e, 9, 9, 2, 10, '#100a10'), [px(i, e, 5, 12 + k * 2, 3, 1, '#100a10') or px(i, e, 12, 12 + k * 2, 3, 1, '#100a10') for k in range(3)])).c('cabeca', -5.5, -11, -5.5, 11, 3, 11, ou).c('cabeca', -1, -14, -5, 2, 4, 10, ca).c('cabeca', -5.6, -4, -5.6, 3, 4, 3, ou).c('cabeca', 2.6, -4, -5.6, 3, 4, 3, ou)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('chifre_' + n, 'cabeca', (5 * s, -8, 0), (0, 0, 24 * s)).c('chifre_' + n, 0 if s > 0 else -5, -1.5, -1.5, 5, 3, 3, Mat('#cdbf9f', 'osso')).p('chifre2_' + n, 'chifre_' + n, (5 * s, 0, 0), (0, 0, -62 * s)).c('chifre2_' + n, 0 if s > 0 else -6, -1, -1, 6, 2, 2, Mat('#e0d4b4', 'osso'))
        m.p('braco_' + n, 'corpo', (13 * s, -16, 0)).c('braco_' + n, -4, -3, -4, 8, 10, 8, fe2).c('braco_' + n, -5.5 + s, -6, -5.5, 11, 6, 11, fe).c('braco_' + n, -5 + s, -7.5, -4.5, 10, 2, 9, ou).c('braco_' + n, -1 + s * 2, -11, -1, 2, 4, 2, ou)
        m.p('ante_' + n, 'braco_' + n, (0, 7, 0)).c('ante_' + n, -4.5, 0, -4.5, 9, 10, 9, fe).c('ante_' + n, -5, 3, -5, 10, 2, 10, ou).c('ante_' + n, -3.5, 10, -3.5, 7, 6, 7, co)
        m.p('perna_' + n, piv=(5 * s, 5, 0)).c('perna_' + n, -4, -1, -4, 8, 10, 8, fe2).c('perna_' + n, -4.5, 7, -5, 9, 4, 9, ou).c('perna_' + n, -4.5, 11, -5, 9, 8, 10, fe).c('perna_' + n, -4.5, 16, -8, 9, 3, 4, ou)
    m.p('martelo', 'ante_d', (0, 13, 0), (-80, 0, 0)).c('martelo', -1.5, -30, -1.5, 3, 40, 3, Mat('#5b4030', 'madeira')).c('martelo', -2, 8, -2, 4, 3, 4, ou)
    for w, y, h in ((18, -34, 4), (15, -40, 6), (12, -45, 5), (7, -48, 3)): m.c('martelo', -w / 2, y, -w / 2, w, h, w, ou if w in (18, 12) else Mat('#8a6228', 'metal'), **({'frente': lambda i, e: [px(i, e, 14 + (k * 7 % 5) - k // 3, k, 2, 1, '#ff9a3c', True) for k in range(12)]} if w == 15 else {}))
    m.c('martelo', -3, -31, -3, 6, 4, 6, br)
    L.append(m)

    # -------------------------------------------------- BOIÚNA, a Cobra-Noite
    es, ve, br, os = Mat('#1d3b33', 'escama', passo=5), Mat('#6f8f56', 'listra', cor2='#58754a', passo=4), Mat('#46f098', 'brilho', emite=True), Mat('#e6dcb8', 'osso')
    es2 = Mat('#142a2b', 'veia', cor2='#39d98a')
    m = Modelo('boiuna', 256)
    m.p('corpo', piv=(0, 16, 0)).c('corpo', -7, -6, -6, 14, 13, 12, es).c('corpo', -5, 5, -7, 10, 3, 13, ve)
    ant = 'corpo'
    for i, (w, h, r) in enumerate(((13, 11, -16), (12, 11, -12), (11, 10, 14), (10, 9, 22))):
        n = f'pescoco{i}'; m.p(n, ant, (0, -5 if i == 0 else -[11, 11, 10][i - 1] + 1, 0 if i == 0 else 0), (r, 0, 0)).c(n, -w / 2, -h, -w / 2 + 1, w, h, w - 2, es if i % 2 == 0 else es2).c(n, -w / 2 + 2, -h, -w / 2, w - 4, h, 2, ve).c(n, -1, -h + 1, w / 2 - 1, 2, h - 2, 3, br if i % 2 else es); ant = n
    m.p('cabeca', ant, (0, -8, 0), (-6, 0, 0)).c('cabeca', -7, -7, -8, 14, 8, 13, es).c('cabeca', -5.5, -5, -16, 11, 5, 9, es, frente=lambda i, e: (px(i, e, 5, 3, 3, 2, '#0a1512'), px(i, e, 14, 3, 3, 2, '#0a1512'))).c('cabeca', -6, -8.5, -7, 4, 3, 7, es2).c('cabeca', 2, -8.5, -7, 4, 3, 7, es2)
    for s in (-1, 1): m.c('cabeca', 5.2 * s - 1.5, -6, -8.6, 3, 3, 2, br).c('cabeca', 6.6 * s - .5, -6, -8, 1, 3, 4, br).c('cabeca', 3.6 * s - .5, 0, -15, 1, 5, 1, os).c('cabeca', 4.4 * s - .5, 0, -11, 1, 3, 1, os)
    m.p('queixo', 'cabeca', (0, 0, -2), (12, 0, 0)).c('queixo', -5, 0, -13, 10, 3, 14, ve).c('queixo', -3.8, -2, -12, 1, 2, 1, os).c('queixo', 2.8, -2, -12, 1, 2, 1, os).p('lingua', 'queixo', (0, 0, -10)).c('lingua', -.5, -.3, -9, 1, 1, 9, Mat('#d8365a', 'liso')).c('lingua', -2, -.3, -12, 1, 1, 3, Mat('#d8365a', 'liso')).c('lingua', 1, -.3, -12, 1, 1, 3, Mat('#d8365a', 'liso'))
    for s, n in ((-1, 'd'), (1, 'e')):
        for k in range(3): m.p(f'crista{k}{n}', 'cabeca', (6 * s, -4 + k * 2, 3), (0, (30 + k * 12) * s, (-22 + k * 20) * s)).c(f'crista{k}{n}', -.5, -1.5, 0, 1, 3, 11 - k * 2, Mat('#2f8f63', 'membrana')).c(f'crista{k}{n}', -.6, -.5, 0, 1, 1, 12 - k * 2, br if k == 1 else os)
    ant = 'corpo'
    for i in range(9):
        w = [14, 14, 13, 12, 11, 9, 7, 5, 3][i]; n = f'cauda{i}'
        m.p(n, ant, (0, 0 if i else 1, 5 if i == 0 else 9)).c(n, -w / 2, 7 - w if i else -6, 0, w, w - 1, 10, es if i % 2 else es2).c(n, -w / 2 + 1.5, 6, 0, w - 3, 1, 10, ve).c(n, -1, 5 - w, 1 + i % 2, 2, 3, 6, br if i % 3 == 1 else es); ant = n
    L.append(m)

    # -------------------------------------------------- ZUARANA, Rainha do Enxame
    q, am, br, asa, pl = Mat('#33201a', 'quitina'), Mat('#e0a020', 'quitina', cor2='#2b1a14', passo=5), Mat('#ffd24a', 'brilho', emite=True), Mat('#f6e6b0', 'membrana', alfa=150), Mat('#c98a2a', 'pelo')
    m = Modelo('zuarana', 256)
    m.p('corpo', piv=(0, 0, 0)).c('corpo', -6, -8, -5, 12, 11, 10, q).c('corpo', -7, -10, -6, 14, 6, 12, pl).c('corpo', -2, -6, -5.7, 4, 5, 1, br).c('corpo', -4, 3, -3, 8, 3, 6, q)
    m.p('abdome', 'corpo', (0, 5, 1), (18, 0, 0)).c('abdome', -5, 0, -4, 10, 6, 9, am).p('abdome2', 'abdome', (0, 5, 0), (16, 0, 0)).c('abdome2', -6.5, 0, -5, 13, 10, 12, am).c('abdome2', -2, 2, -5.8, 4, 6, 1, br).p('abdome3', 'abdome2', (0, 9, 1), (18, 0, 0)).c('abdome3', -4.5, 0, -4, 9, 7, 8, am).p('ferrao', 'abdome3', (0, 7, 0), (10, 0, 0)).c('ferrao', -1.5, 0, -1.5, 3, 4, 3, q).c('ferrao', -.5, 4, -.5, 1, 7, 1, br)
    m.p('cabeca', 'corpo', (0, -9, -3)).c('cabeca', -5, -8, -5, 10, 8, 8, am.__class__('#d9971f', 'quitina')).c('cabeca', -5.8, -7, -5.6, 4, 6, 5, Mat('#7a1f2b', 'quitina', emite=False)).c('cabeca', 1.8, -7, -5.6, 4, 6, 5, Mat('#7a1f2b', 'quitina')).c('cabeca', -4.4, -6, -6, 2, 3, 1, br).c('cabeca', 2.4, -6, -6, 2, 3, 1, br)
    for i, (x, h) in enumerate(((-4, 4), (-2, 6), (0, 8), (2, 6), (4, 4))): m.c('cabeca', x - .5, -8 - h, -2, 1, h, 1, br if i == 2 else Mat('#e8b84a', 'metal'))
    m.c('cabeca', -5.4, -9, -3, 11, 2, 3, Mat('#e8b84a', 'metal'))
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('antena_' + n, 'cabeca', (2.5 * s, -8, -4), (-40, 0, 24 * s)).c('antena_' + n, -.5, -7, -.5, 1, 7, 1, q).p('antena2_' + n, 'antena_' + n, (0, -7, 0), (50, 0, 0)).c('antena2_' + n, -.5, -6, -.5, 1, 6, 1, q).c('antena2_' + n, -1, -8, -1, 2, 2, 2, br)
        m.p('mand_' + n, 'cabeca', (2.5 * s, -1, -5), (0, -10 * s, 0)).c('mand_' + n, -1, 0, -4, 2, 2, 4, q).c('mand_' + n, -1 - s, 0, -6, 2, 1, 2, Mat('#e6dcb8', 'osso'))
        m.p('asa1_' + n, 'corpo', (4 * s, -9, 4), (0, -22 * s, -18 * s)).c('asa1_' + n, 0 if s > 0 else -30, -.1, -2, 30, .2, 12, asa).c('asa1_' + n, 0 if s > 0 else -29, -.5, -2.4, 29, 1, 1, Mat('#5b3a20', 'quitina'))
        m.p('asa2_' + n, 'corpo', (4 * s, -6, 5), (0, -44 * s, 6 * s)).c('asa2_' + n, 0 if s > 0 else -20, -.1, -1, 20, .2, 9, asa).c('asa2_' + n, 0 if s > 0 else -19, -.5, -1.4, 19, 1, 1, Mat('#5b3a20', 'quitina'))
        for k in range(3): m.p(f'pata{k}{n}', 'corpo', (5 * s, -2 + k * 2, -3 + k * 2), (0, (30 - 30 * k) * s, 30 * s)).c(f'pata{k}{n}', 0 if s > 0 else -8, -1, -1, 8, 2, 2, q).p(f'pe{k}{n}', f'pata{k}{n}', (8 * s, 0, 0), (0, 0, 62 * s)).c(f'pe{k}{n}', 0 if s > 0 else -10, -.5, -.5, 10, 1, 1, Mat('#e0a020', 'quitina'))
    L.append(m)

    # -------------------------------------------------- IGNAROC, dragão do veio partido
    es, es2, ve, br, os, me = Mat('#33465e', 'escama', passo=6), Mat('#22303f', 'veia', cor2='#39e6d0'), Mat('#8d9a8c', 'listra', cor2='#72806f', passo=4), Mat('#5ff8e2', 'cristal', emite=True), Mat('#ddd2b0', 'osso'), Mat('#2a7f86', 'membrana')
    m = Modelo('ignaroc', 256)
    m.p('corpo', piv=(0, 0, 0)).c('corpo', -10, -10, -14, 20, 18, 16, es).c('corpo', -9, -8, 2, 18, 15, 15, es2).c('corpo', -7, 6, -14, 14, 4, 30, ve)
    for i, z in enumerate((-12, -7, -2, 4, 10)): m.p(f'cristal{i}', 'corpo', (0, -9, z), (-28, 0, (-1) ** i * 9)).c(f'cristal{i}', -1.5, -[7, 10, 9, 7, 5][i], -1.5, 3, [7, 10, 9, 7, 5][i], 3, br).c(f'cristal{i}', (-1) ** i * 2 - 1, -[4, 6, 5, 4, 3][i], 0, 2, [4, 6, 5, 4, 3][i], 2, br)
    ant = 'corpo'
    for i, (w, r) in enumerate(((13, -34), (11, -14), (10, 16), (9, 22))):
        n = f'pescoco{i}'; m.p(n, ant, (0, -5, -12) if i == 0 else (0, 0, -9), (r, 0, 0)).c(n, -w / 2, -w / 2, -10, w, w, 11, es if i % 2 == 0 else es2).c(n, -w / 2 + 2, w / 2 - 1, -10, w - 4, 2, 10, ve).c(n, -1, -w / 2 - 3, -8, 2, 4, 5, br if i % 2 else os); ant = n
    m.p('cabeca', ant, (0, 0, -9), (12, 0, 0)).c('cabeca', -6, -6, -10, 12, 9, 11, es).c('cabeca', -4.5, -3, -21, 9, 6, 12, es, frente=lambda i, e: (px(i, e, 3, 2, 3, 3, '#0c1218'), px(i, e, 12, 2, 3, 3, '#0c1218'))).c('cabeca', -4, -5, -19, 8, 2, 10, es2).c('cabeca', -6.6, -6.6, -9.6, 5, 2, 7, es2).c('cabeca', 1.6, -6.6, -9.6, 5, 2, 7, es2)
    for s in (-1, 1):
        m.c('cabeca', 5 * s - 1.5, -4.6, -10.6, 3, 2, 3, Mat('#ffe36b', 'brilho', emite=True)).c('cabeca', 6 * s - .5, 0, -6, 1, 2, 6, os)
        for k in range(4): m.c('cabeca', 3.8 * s - .5, 3, -20.5 + k * 3, 1, 2 + (k == 0), 1, os)
    m.p('queixo', 'cabeca', (0, 3, -6), (10, 0, 0)).c('queixo', -4, 0, -14, 8, 3, 15, ve).c('queixo', -3.4, -1.5, -13.5, 1, 2, 1, os).c('queixo', 2.4, -1.5, -13.5, 1, 2, 1, os).c('queixo', -2, .2, -11, 4, 1, 9, br)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('chifre_' + n, 'cabeca', (4 * s, -6, -1), (32, 14 * s, 0)).c('chifre_' + n, -1.5, -1.5, 0, 3, 3, 8, os).p('chifre2_' + n, 'chifre_' + n, (0, 0, 8), (-30, 0, 0)).c('chifre2_' + n, -1, -1, 0, 2, 2, 8, os).c('chifre2_' + n, -.5, -.5, 8, 1, 1, 3, br)
        m.p('barba_' + n, 'cabeca', (5.5 * s, 1, 0), (0, 30 * s, 0)).c('barba_' + n, -.5, -3, 0, 1, 6, 7, me)
        m.p('asa_' + n, 'corpo', (9 * s, -8, -8), (0, 0, -20 * s)).c('asa_' + n, 0 if s > 0 else -26, -2, -2, 26, 4, 4, es).c('asa_' + n, 0 if s > 0 else -26, -.2, 1, 26, .4, 26, me).c('asa_' + n, 25 * s - 1.5, -3, -3.5, 3, 3, 3, br)
        m.p('asab_' + n, 'asa_' + n, (26 * s, 0, 0), (0, 0, 26 * s)).c('asab_' + n, 0 if s > 0 else -32, -1.5, -1.5, 32, 3, 3, es2).c('asab_' + n, 0 if s > 0 else -32, -.2, 1, 32, .4, 24, me).c('asab_' + n, 11 * s - .5, -.6, 1, 1, 1, 22, os).c('asab_' + n, 22 * s - .5, -.6, 1, 1, 1, 18, os)
        for f, z, y in (('f', -9, 3), ('t', 11, 3)):
            m.p(f'perna_{f}{n}', 'corpo', (9 * s, y, z), (8 if f == 'f' else -10, 0, 0)).c(f'perna_{f}{n}', -3.5, -4, -4.5, 7, 13, 9, es).p(f'pe_{f}{n}', f'perna_{f}{n}', (0, 8, 0), (-8 if f == 'f' else 10, 0, 0)).c(f'pe_{f}{n}', -2.5, 0, -2.5, 5, 11, 5, es2).c(f'pe_{f}{n}', -4, 10, -7, 8, 3, 10, es)
            for k in range(3): m.c(f'pe_{f}{n}', -3.5 + k * 2.6, 10.5, -10, 1.6, 2, 3, os)
    ant = 'corpo'
    for i in range(7):
        w = [13, 11, 10, 8, 7, 5, 4][i]; n = f'cauda{i}'
        m.p(n, ant, (0, 0, 16) if i == 0 else (0, 0, 9), (-6 if i < 3 else 5, 0, 0)).c(n, -w / 2, -w / 2, 0, w, w, 10, es if i % 2 == 0 else es2).c(n, -1, -w / 2 - 3, 2, 2, 3, 5, br if i % 2 == 0 else os); ant = n
    m.p('ponta', ant, (0, 0, 9)).c('ponta', -5, -.5, 0, 10, 1, 4, br).c('ponta', -1.5, -1.5, 0, 3, 3, 9, br)
    L.append(m)
    # -------------------------------------------------- MAPINGUARI, titã da mata: um olho só e a boca na barriga
    pe, pe2, mu, os, br, go = Mat('#5a3826', 'pelo'), Mat('#3c2418', 'pelo'), Mat('#55703a', 'pelo'), Mat('#e6d8b0', 'osso'), Mat('#ff5a3a', 'brilho', emite=True), Mat('#8a2a2e', 'pele')
    m = Modelo('mapinguari', 256)
    def bocarra(i, e):
        H, W = i.shape[:2]; px(i, e, 4, 6, W - 8, H - 12, '#2a0a10'); px(i, e, 8, H // 2 - 1, W - 16, 4, '#ff5a3a', True)
        for x in range(5, W - 6, 4): px(i, e, x, 6, 3, 4 + x % 3, '#e6d8b0'); px(i, e, x + 1, H - 11 - x % 3, 3, 5 + x % 3, '#e6d8b0')
    m.p('corpo', piv=(0, 4, 0)).c('corpo', -13, -24, -8, 26, 16, 17, pe).c('corpo', -11, -9, -8, 22, 14, 16, pe2).c('corpo', -9, -8, -9.4, 18, 11, 2, go, frente=bocarra).c('corpo', -14, -26, -6, 28, 6, 15, mu).c('corpo', -10, -22, 8, 20, 18, 4, pe2)
    for i, (x, y, r) in enumerate(((-8, -26, -30), (0, -27, -20), (8, -26, -34), (-5, -18, -60), (5, -18, -60))): m.p(f'tufo{i}', 'corpo', (x, y, 6), (r, 0, x * 2)).c(f'tufo{i}', -2.5, -7, -1.5, 5, 8, 3, mu if i % 2 else pe)
    m.p('cabeca', 'corpo', (0, -23, -6)).c('cabeca', -6, -9, -8, 12, 11, 11, pe, frente=lambda i, e: (px(i, e, 6, 5, 12, 9, '#140a0c'), px(i, e, 7, 6, 10, 7, '#ffd24a', True), px(i, e, 10, 6, 4, 7, '#140a0c'), px(i, e, 11, 7, 2, 2, '#ffffff', True))).c('cabeca', -7, -10.6, -8.8, 14, 4, 4, pe2).c('cabeca', -4.5, -.6, -10, 9, 4, 5, Mat('#4a2e20', 'pele')).c('cabeca', -4, 3, -9.6, 1.4, 2.6, 1.4, os).c('cabeca', 2.6, 3, -9.6, 1.4, 2.6, 1.4, os)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('chifre_' + n, 'cabeca', (5 * s, -8, -2), (0, 0, 38 * s)).c('chifre_' + n, -1.5, -8, -1.5, 3, 8, 3, Mat('#6a5a40', 'madeira')).c('chifre_' + n, -1 + s * 1.4, -11, -1, 2, 5, 2, Mat('#7f9f4a', 'pelo'))
        m.p('braco_' + n, 'corpo', (14 * s, -20, 0)).c('braco_' + n, -4.5, -4, -5, 9, 16, 10, pe).c('braco_' + n, -5, -5.4, -5.4, 10, 5, 10.8, mu).p('ante_' + n, 'braco_' + n, (0, 11, 0), (-18, 0, 0)).c('ante_' + n, -5, 0, -5, 10, 17, 10, pe2).c('ante_' + n, -5.6, 14, -6, 11.2, 7, 11, pe)
        for k in range(4): m.c('ante_' + n, -5 + k * 2.8, 20, -8, 2, 3, 7, os)
        m.p('perna_' + n, piv=(6.5 * s, 9, 0)).c('perna_' + n, -4.5, -2, -5, 9, 11, 10, pe2).c('perna_' + n, -5.4, 8, -5, 10.8, 7, 14, pe).c('perna_' + n, -4.6, 12, 7, 9.2, 3, 4, os)
    L.append(m)
    # -------------------------------------------------- O BADALADOR: o que mora dentro do sino
    bz, bz2, ch, br, vz = Mat('#8a6a3a', 'metal'), Mat('#5c4628', 'metal'), Mat('#4a4654', 'metal'), Mat('#ffe27a', 'brilho', emite=True), Mat('#1c1830', 'veia', cor2='#ffd060')
    m = Modelo('badalador', 256)
    rach = lambda i, e: [px(i, e, i.shape[1] * .4 + math.sin(a * .7) * 4 + a * .25, a, 2, 1, '#ffe27a', True) for a in range(i.shape[0])]
    m.p('sino', piv=(0, -8, 0))
    for k, (w, y, h) in enumerate(((34, 0, 5), (30, -7, 7), (27, -16, 9), (24, -24, 8), (18, -30, 6), (10, -34, 4))): m.c('sino', -w / 2, y, -w / 2, w, h, w, bz if k % 2 else bz2, frente=rach, esq=rach)
    m.c('sino', -3, -40, -3, 6, 6, 6, ch).p('dentro', 'sino', (0, 4, 0)).c('dentro', -12, 0, -12, 24, 5, 24, vz)
    m.p('olho', 'sino', (0, -12, -14)).c('olho', -6, -5, -1.4, 12, 10, 2, Mat('#120e1c', 'liso'), frente=lambda i, e: (px(i, e, 3, 4, 18, 12, '#ffe27a', True), px(i, e, 10, 4, 4, 12, '#120e1c'), px(i, e, 5, 5, 3, 3, '#ffffff', True)))
    m.p('lingua', 'dentro', (0, 5, 0)).c('lingua', -1.5, 0, -1.5, 3, 14, 3, ch).c('lingua', -4.5, 13, -4.5, 9, 9, 9, br)
    for n, (x, z) in dict(fd=(-10, -8), fe=(10, -8), td=(-10, 8), te=(10, 8)).items():
        g2 = -1 if 'd' in n[1] else 1; m.p('corr_' + n, 'dentro', (x, 4, z), (0, 0, -16 * g2)); m.c('corr_' + n, -1, 0, -1, 2, 11, 2, ch).p('corr2_' + n, 'corr_' + n, (0, 11, 0), (0, 0, 10 * g2)).c('corr2_' + n, -1, 0, -1, 2, 10, 2, ch).c('corr2_' + n, -3.5, 9, -3.5, 7, 6, 7, vz).c('corr2_' + n, -1, 14, -1, 2, 5, 2, Mat('#e0d4b4', 'osso'))
        for q in range(3): m.c('corr2_' + n, -3 + q * 2.4, 14, -4.5, 1.2, 4, 1.2, Mat('#e0d4b4', 'osso'))
    for i, (x, y, z, w, ro) in enumerate(((22, -20, 4, 5, 30), (-23, -12, -6, 6, 60), (18, -34, -10, 4, 15), (-16, -36, 8, 5, 80))): m.p(f'caco{i}', 'sino', (x, y, z), (ro, ro * 1.6, ro * .4)).c(f'caco{i}', -w / 2, -w / 2, -1.5, w, w, 3, bz if i % 2 else bz2, frente=lambda i, e: px(i, e, 2, 0, 2, 12, '#ffe27a', True))
    L.append(m)
    return L

def bichos():
    L = []
    ca, ca2, pe, co = Mat('#8a6a4a', 'escama', passo=4), Mat('#6e5238', 'listra', cor2='#a88560', passo=3), Mat('#c49a78', 'pele'), Mat('#7a2f2a', 'pano', cor2='#d8a83e')
    m = Modelo('tatuacu', 128)
    m.p('corpo', piv=(0, 12, 0))
    for i, (z, w, h) in enumerate(((-11, 16, 13), (-6, 19, 16), (-1, 20, 17), (4, 19, 16), (9, 15, 13))): m.c('corpo', -w / 2, 6 - h, z, w, h - 2, 5.6, ca if i in (0, 4) else ca2, cima=None).c('corpo', -w / 2 - .5, 4 - h + 3, z + 4.4, w + 1, h - 4, 1.4, Mat('#5a422e', 'osso'))
    m.c('corpo', -7, 3, -10, 14, 4, 22, pe).p('sela', 'corpo').c('sela', -6, -12.6, -4, 12, 2, 10, co).c('sela', -5, -15, 4, 10, 3, 2, Mat('#d8a83e', 'metal')).c('sela', -10.8, -11, -2, 1, 12, 5, co).c('sela', 9.8, -11, -2, 1, 12, 5, co)
    m.p('cabeca', 'corpo', (0, 0, -11)).c('cabeca', -4.5, -5, -8, 9, 9, 9, pe).c('cabeca', -5, -6, -8.5, 10, 5, 8, ca).c('cabeca', -2.5, -1, -14, 5, 5, 7, pe, frente=lambda i, e: (px(i, e, 1, 3, 3, 3, '#3a2430'), px(i, e, 6, 3, 3, 3, '#3a2430')))
    for s, n in ((-1, 'd'), (1, 'e')):
        m.c('cabeca', 4.4 * s - .5, -1, -7, 1, 2, 2, Mat('#1a1420', 'liso')).p('orelha_' + n, 'cabeca', (3.5 * s, -5, -1), (-12, 0, 20 * s)).c('orelha_' + n, -1.5, -6, -.5, 3, 6, 1, pe)
        for f, z in (('f', -7), ('t', 8)): m.p(f'perna_{f}{n}', piv=(6 * s, 16, z)).c(f'perna_{f}{n}', -2.5, 0, -2.5, 5, 7, 5, ca).c(f'perna_{f}{n}', -2.5, 6, -4, 5, 2, 3, Mat('#e0d4b4', 'osso'))
    m.p('cauda', 'corpo', (0, 1, 13), (-20, 0, 0)).c('cauda', -2.5, -2.5, 0, 5, 5, 6, ca2).p('cauda2', 'cauda', (0, 0, 6), (16, 0, 0)).c('cauda2', -1.5, -1.5, 0, 3, 3, 8, ca2)
    m.p('bola', piv=(0, 13, 0))
    for w, h, d in ((20, 14, 14), (14, 20, 14), (14, 14, 20), (18, 18, 18)): m.c('bola', -w / 2, -h / 2, -d / 2, w, h, d, ca2 if w != 18 else ca)
    L.append(m)

    # -------------------------------------------------- ONÇA-BRASA: pintas acesas e crina de fogo
    pr, br, cl, os = Mat('#d8842e', 'pelo'), Mat('#ffb040', 'brilho', emite=True), Mat('#f4dcae', 'pelo'), Mat('#f4ecd0', 'osso')
    def pintas(i, e):
        H, W = i.shape[:2]; g = np.random.default_rng(W * 7 + H)
        for _ in range(W * H // 34): x, y = g.integers(1, max(2, W - 3)), g.integers(1, max(2, H - 3)); px(i, e, x, y, 3, 2, '#3a1c14'); px(i, e, x + 1, y, 1, 1, '#ff9a3a', True)
    P = dict(esq=pintas, dir=pintas, cima=pintas, costas=pintas)
    m = Modelo('onca_brasa', 128)
    m.p('corpo', piv=(0, 11, 0)).c('corpo', -4.5, -5, -10, 9, 10, 11, pr, **P).c('corpo', -4, -4, 1, 8, 9, 10, pr, **P).c('corpo', -3, 4.4, -9, 6, 1.4, 18, cl)
    for i, z in enumerate((-10, -7, -4, -1, 2)): m.p(f'crina{i}', 'corpo', (0, -4.6, z), (-34, 0, (-1) ** i * 8)).c(f'crina{i}', -1.5, -[7, 6, 5, 4, 3][i], -1, 3, [7, 6, 5, 4, 3][i], 2, br)
    m.p('cabeca', 'corpo', (0, -3, -10)).c('cabeca', -4, -4.4, -6, 8, 8, 7, pr, frente=lambda i, e: (olhos('#ffd24a', .36, 3, 2, .24)(i, e), px(i, e, 6, 0, 4, 3, '#ff9a3a', True)), cima=pintas).c('cabeca', -2.5, -.4, -9, 5, 4, 4, cl, frente=lambda i, e: (px(i, e, 3, 0, 4, 2, '#3a1c1c'), px(i, e, 1, 5, 8, 1, '#5a2a20'))).c('cabeca', -4.6, -1, -4, 1, 4, 3, cl).c('cabeca', 3.6, -1, -4, 1, 4, 3, cl)
    m.p('queixo', 'cabeca', (0, 3, -4)).c('queixo', -2, 0, -4.6, 4, 1.4, 5, cl).c('queixo', -1.6, -1, -4.4, .8, 1.4, .8, os).c('queixo', .8, -1, -4.4, .8, 1.4, .8, os)
    for s, n in ((-1, 'd'), (1, 'e')):
        m.p('orelha_' + n, 'cabeca', (3 * s, -4, -1), (0, 0, 18 * s)).c('orelha_' + n, -1.4, -2.6, -.5, 2.8, 3, 1.2, pr, frente=lambda i, e: px(i, e, 2, 2, 2, 3, '#3a1c14'))
        for f, z in (('f', -7), ('t', 8)): m.p(f'perna_{f}{n}', 'corpo', (3 * s, 3, z)).c(f'perna_{f}{n}', -1.8, -1, -2, 3.6, 8, 4, pr, **P).c(f'perna_{f}{n}', -2.2, 7, -3.4, 4.4, 3, 5.4, Mat('#3a2018', 'pelo')).c(f'perna_{f}{n}', -1.6, 8.6, -4, 3.2, 1, 1, br)
    m.p('cauda', 'corpo', (0, -3, 11), (-34, 0, 0)).c('cauda', -1.2, -1.2, 0, 2.4, 2.4, 8, pr, **P).p('cauda2', 'cauda', (0, 0, 8), (40, 0, 0)).c('cauda2', -1, -1, 0, 2, 2, 7, pr).c('cauda2', -1.8, -1.8, 6, 3.6, 3.6, 4, br)
    L.append(m)

    # sino que paira no céu
    bz, bz2, br = Mat('#6d7f8c', 'metal'), Mat('#4c5a68', 'pedra'), Mat('#5ff0d0', 'brilho', emite=True)
    m = Modelo('sino_ceu', 256); m.p('sino', piv=(0, 0, 0))
    perfil = ((30, 0, 5), (27, -6, 6), (24, -14, 8), (22, -23, 9), (18, -30, 7), (12, -35, 5))
    for k, (w, y, h) in enumerate(perfil):
        t = 4
        rach = lambda i, e: [px(i, e, i.shape[1] * .55 + math.sin(a * .9) * 3 + a * .3, a, 3, 1, '#5ff0d0', True) for a in range(i.shape[0])]
        m.c('sino', -w / 2, y, -w / 2, w * (.62 if k < 2 else 1), h, t, bz if k % 2 else bz2, frente=rach)   # frente quebrada
        m.c('sino', -w / 2, y, w / 2 - t, w, h, t, bz if k % 2 else bz2, costas=rach)
        m.c('sino', -w / 2, y, -w / 2 + t, t, h, w - 2 * t, bz if k % 2 else bz2)
        m.c('sino', w / 2 - t, y, -w / 2 + t + (8 if k < 1 else 0), t, h, w - 2 * t - (8 if k < 1 else 0), bz if k % 2 else bz2)
    m.c('sino', -6, -37, -6, 12, 3, 12, bz).c('sino', -2, -42, -2, 4, 6, 4, bz2).c('sino', -5, -44, -2, 10, 3, 4, bz)
    m.p('badalo', 'sino', (0, -30, 0)).c('badalo', -1.5, 0, -1.5, 3, 28, 3, bz2).c('badalo', -4, 27, -4, 8, 8, 8, br)
    for i, (x, y, z, w, r) in enumerate(((16, 4, -17, 6, 30), (22, -6, -14, 4, 50), (13, 11, -20, 5, 15), (25, 2, -8, 3, 70), (9, 16, -14, 3, 40))): m.p(f'caco{i}', piv=(x, y, z), rot=(r, r * 1.7, r * .5)).c(f'caco{i}', -w / 2, -w / 2, -1.5, w, w, 3, bz if i % 2 else bz2, frente=lambda i, e: px(i, e, 0, 0, 2, 9, '#5ff0d0', True))
    L.append(m)
    return L

# ==================================================================== povos
# elenco: espécie, variação, (pele, cabelo, olho), corte de roupa, (tronco, detalhe, calça, bota, acento)
ELENCO = dict(
    umbelino=('humano', 0, ('#c9b8a8', '#e8e4dc', '#7a7a8a'), 'mercador', ('#4a4a58', '#d8d4c8', '#33333f', '#22222c', '#9a9aa8')), irae=('humano', 1, ('#8a5a3c', '#2a2020', '#c98a3a'), 'guarda', ('#4f6f8a', '#e3b448', '#3a4454', '#2a303c', '#e3b448')),
    edite=('humano', 1, ('#e8c0a0', '#8a4a2a', '#3f7f6a'), 'rei', ('#2f6a62', '#f4ead0', '#24504a', '#1c3a38', '#f0c040')), tome=('guara', 1, ('#a8683a', '#241a1a', '#e0c040'), 'guilda', ('#6a4a2a', '#d8c088', '#3a3024', '#2a2018', '#c8a040')),
    baltazar=('tatum', 0, ('#a07a5c', '#cfc8c0', '#6a8aa8'), 'ferreiro', ('#8a3a24', '#3c3230', '#3a3430', '#241e1c', '#ff9a3c')), nhandu=('arari', 1, ('#e0c8a0', '#8a7a5a', '#3a2a1c'), 'viajante', ('#c98a4a', '#f4e0b0', '#7a5a3a', '#4a3424', '#3fa7d6')),
    cora=('jacarin', 1, ('#6fae6a', '#e08aa8', '#f0c040'), 'estalajadeiro', ('#4f7f4a', '#f4f0d8', '#5a4a32', '#3a2c20', '#e08aa8')), jaciara=('guara', 0, ('#c8d0dc', '#3a4458', '#5ff0d0'), 'viajante', ('#26323f', '#5ff0d0', '#1c2430', '#12181f', '#c8d8e8')),
    dandara=('humano', 0, ('#6a4028', '#1c1418', '#d8a83e'), 'arena', ('#b8442a', '#f0d8a0', '#5a2a20', '#301814', '#f0c040')), pipo=('tatum', 1, ('#c09a78', '#7a5a44', '#4a3a2a'), 'mago', ('#c8862a', '#fff0b0', '#6a4420', '#402a18', '#ffe27a')),
    saira=('arari', 0, ('#e85a7a', '#5fd0a8', '#1c1c28'), 'viajante', ('#2f8f7a', '#f0e8d0', '#24584e', '#183a34', '#f0a0c0')), cupim=('tatum', 0, ('#8f6a4a', '#4a3424', '#3a2a1c'), 'ferreiro', ('#6f8a4a', '#5a4028', '#4a3a28', '#2c2018', '#d8b468')),
    lua=('guara', 0, ('#34344a', '#12121c', '#f0d860'), 'carcereiro', ('#22223a', '#6a6aa8', '#1a1a2c', '#101018', '#c8c8f0')), otto=('jacarin', 0, ('#4a7a8a', '#c8d8d0', '#f0a040'), 'estalajadeiro', ('#e8e8e0', '#4fa8d0', '#4a5a64', '#2c363c', '#d04a4a')),
    zefa=('humano', 1, ('#b8784e', '#c83a5a', '#5a8a3a'), 'armeiro', ('#7a3a8a', '#ffe27a', '#4a2a54', '#2c1a34', '#ff9a4a')), iris=('arari', 1, ('#d8d4f0', '#8fe8e0', '#7a5fd0'), 'mago', ('#6a6ab0', '#e8f8ff', '#44447a', '#2c2c54', '#8fe8e0')))

PELES = dict(humano=('#e0ac86', '#9c6643'), guara=('#d2702f', '#b85a2a'), tatum=('#b08968', '#8f6f58'), arari=('#2f7fd1', '#d03c34'), jacarin=('#5a9a52', '#3f7d6a'), capivar=('#a8743f', '#7f5a3c'), corujal=('#d8c4a0', '#8a7a70'), bandeirim=('#6a6470', '#8a6a4a'))
CABELOS = dict(humano=('#5a3423', '#d9a441'), guara=('#2a1c1c', '#3a2320'), tatum=('#6a4a34', '#4a3a34'), arari=('#f0c030', '#f0c030'), jacarin=('#2f5f3a', '#c8b04a'), capivar=('#5a3a24', '#3f2c20'), corujal=('#8a5a34', '#4a4048'), bandeirim=('#1e1c24', '#2a2018'))
OLHO = dict(humano=('#4a7fc0', '#3f8f5a'), guara=('#f0b030', '#e08a28'), tatum=('#5a3a2a', '#3f6fa0'), arari=('#1c1c28', '#1c1c28'), jacarin=('#f0d040', '#f08030'), capivar=('#2a1a14', '#3a2a1c'), corujal=('#ffb030', '#ffd84a'), bandeirim=('#3a2a20', '#2a1c18'))

ROUPAS = {  # tronco, detalhe, calça, bota, acento
    'cidadao': ('#5f8f86', '#e6dcc0', '#5a4a3c', '#3c2c24', '#c99a4a'), 'ferreiro': ('#7a4a30', '#3c3230', '#4a4038', '#2c2422', '#d07a34'), 'mago': ('#4a3f86', '#7fe0d8', '#332b5c', '#2a2244', '#e0c060'),
    'mercador': ('#b05a3a', '#f0d8a0', '#5a3a4a', '#3c2430', '#e8b84a'), 'guilda': ('#2f6a5a', '#d8c088', '#3a3a34', '#2a2420', '#e0c060'), 'rei': ('#8a2f3f', '#f4ead0', '#4a2434', '#3a2028', '#f0c040'),
    'guarda': ('#6f7a8a', '#3fb6a8', '#4a5260', '#363c48', '#d0d8e0'), 'estalajadeiro': ('#a8783c', '#f4ead0', '#5a4632', '#3a2c20', '#7fae5a'), 'carcereiro': ('#3a3036', '#8a2a2a', '#2c262c', '#1c181c', '#9a9aa4'),
    'armeiro': ('#5a4a7a', '#d8c8a0', '#3a3448', '#241f30', '#d8a83e'), 'arena': ('#9a4a2a', '#e8d0a0', '#4a3028', '#2c1c18', '#e8b84a'),
    'sombra': ('#2a2436', '#7a3f8a', '#241f2e', '#16121c', '#b48aff'),
    'cativo': ('#a89878', '#8a7a5c', '#8a7a5c', None, '#7a7a84'), 'viajante': ('#4f6f9a', '#e8d8b0', '#4a4038', '#6a4630', '#e0b050')}

class Papel:  # marcador de material resolvido por roupa
    def __init__(s, nome): s.nome = nome

def povo(esp, var, so_adorno=False, cores=None):
    pele, cab, olho = cores or (PELES[esp][var], CABELOS[esp][var], OLHO[esp][var])
    tp = dict(humano='pele', guara='pelo', tatum='pele', arari='pena', jacarin='escama', capivar='pelo', corujal='pena', bandeirim='pelo')[esp]
    P = Mat(pele, tp, .045); C = Mat(cab, 'pelo', .05); claro = '#f4e4c8'
    m = Modelo(('adorno_' if so_adorno else 'povo_') + esp + ('' if so_adorno else f'_{var}'), 128 if not so_adorno else 64)
    m.p('head').p('hat').p('body').p('right_arm', piv=(-5, 2, 0)).p('left_arm', piv=(5, 2, 0)).p('right_leg', piv=(-1.9, 12, 0)).p('left_leg', piv=(1.9, 12, 0))

    def rosto(i, e):
        esc = '#2a1a20'
        if esp == 'humano':
            for x in (3, 10): px(i, e, x, 8, 3, 3, '#ffffff'); px(i, e, x + (1 if x == 3 else 0), 8, 2, 3, olho); px(i, e, x + (1 if x == 3 else 1), 9, 1, 2, esc); px(i, e, x + (1 if x == 3 else 0), 8, 1, 1, '#ffffff'); px(i, e, x, 7, 3, 1, cab, k=.55); px(i, e, x, 5, 3, 1, cab, k=.8)
            px(i, e, 7, 11, 2, 1, pele, k=.78); px(i, e, 6, 13, 4, 1, '#8a3f3a'); px(i, e, 2, 11, 2, 1, '#e88a78'); px(i, e, 12, 11, 2, 1, '#e88a78')
        else:
            for x in (2, 11): px(i, e, x, 6, 3, 3, esc); px(i, e, x + (0 if x > 5 else 1), 6, 2, 3, olho); px(i, e, x + 1, 7, 1, 2, esc); px(i, e, x + (0 if x > 5 else 1), 6, 1, 1, '#ffffff')
            if esp == 'guara': px(i, e, 0, 11, 4, 5, claro); px(i, e, 12, 11, 4, 5, claro)
            if esp == 'arari': [px(i, e, x, y, 4, 1, '#ffffff') for x in (1, 11) for y in (10, 12)]; px(i, e, 1, 11, 4, 1, '#3a3a4a'); px(i, e, 11, 11, 4, 1, '#3a3a4a')
    if not so_adorno:
        m.c('head', -4, -8, -4, 8, 8, 8, P, frente=rosto)
        T, D, K, B, A = [Papel(n) for n in 'TDKBA']
        def peito(i, e):
            pass
        m.c('body', -4, 0, -2, 8, 12, 4, T).c('body', -4.2, 9, -2.2, 8.4, 2, 4.4, Papel('cinto')).c('body', -1, 9, -2.8, 2, 2, 1, Papel('fivela')).c('body', -4.3, -.3, -2.3, 8.6, 3, 4.6, Papel('gola')).c('body', -1, 2.4, -2.4, 2, 7, 1, Papel('faixa'))
        for n, s in (('right', -1), ('left', 1)):
            x = -3 if s < 0 else -1
            m.c(n + '_arm', x, -2, -2, 4, 12, 4, Papel('braco')).c(n + '_arm', x - .3, -2.3, -2.3, 4.6, 5, 4.6, Papel('manga')).c(n + '_arm', x - .25, 6, -2.25, 4.5, 2, 4.5, Papel('punho')).c(n + '_arm', x - .6, -3, -2.6, 5.2, 3, 5.2, Papel('ombro'))
            m.c(n + '_leg', -2, 0, -2, 4, 12, 4, K).c(n + '_leg', -2.3, 7, -2.3, 4.6, 5, 4.6, B).c(n + '_leg', -2.2, 0, -2.2, 4.4, 9, 4.4, Papel('saia'))
        # peças de ofício (só aparecem quando a roupa pinta)
        m.p('chapeu', 'head').c('chapeu', -4.5, -9.6, -4.5, 9, 2, 9, Papel('coroa'))
        for x, z in ((-4.5, -4.5), (-.5, -4.5), (3.5, -4.5), (-4.5, 3.5), (3.5, 3.5), (-.5, 3.5)): m.c('chapeu', x, -12, z, 1, 3, 1, Papel('coroa'))
        m.c('chapeu', -5, -9, -5, 10, 5, 10, Papel('elmo'), .05).c('chapeu', -.5, -11.5, -5, 1, 4, 10, Papel('penacho')).c('chapeu', -7, -8.6, -7, 14, 1, 14, Papel('aba')).c('chapeu', -4, -14, -4, 8, 6, 8, Papel('cone')).c('chapeu', -2.5, -18, -1.5, 5, 5, 5, Papel('cone'))
        m.c('body', -4.4, 3, -2.7, 8.8, 13, 1, Papel('avental')).p('capa', 'body', (0, 0, 2.4), (6, 0, 0)).c('capa', -5, 0, 0, 10, 20, 1, Papel('capa'))
        for s in (-1, 1): m.c('right_arm' if s < 0 else 'left_arm', (-3.4 if s < 0 else -1.4), 7.4, -2.4, 4.8, 2, 4.8, Papel('grilhao'))
        m.c('left_arm', .5, 9.4, -.5, 1, 4, 1, Papel('grilhao')).c('right_arm', -1.5, 9.4, -.5, 1, 4, 1, Papel('grilhao'))
        if esp == 'humano':  # cabelo em camadas com pontas
            m.c('head', -4.4, -8.6, -4.4, 8.8, 3, 8.8, C).c('head', -4.4, -6, -.5, 8.8, 5, 5, C)
            for x, h in ((-4.4, 3), (-2.2, 2), (.2, 2.6), (2.4, 3.6)): m.c('head', x, -6, -4.9, 2, h, 1, C)
            if var == 0:
                for x, z, r in ((-3, -2, -20), (0, -3, 4), (2.5, 0, 24), (-1, 2, -8)): m.p(f'mecha{x}{z}', 'head', (x, -8.4, z), (r - 12, 0, r)).c(f'mecha{x}{z}', -1.2, -2.6, -1.2, 2.4, 3, 2.4, C)
            else:
                m.c('head', -4.6, -6, -3, 1, 8, 3, C).c('head', 3.6, -6, -3, 1, 8, 3, C).p('rabo', 'head', (0, -6, 4.4), (16, 0, 0)).c('rabo', -2, -1, 0, 4, 4, 3, C).c('rabo', -1.5, 2, .4, 3, 8, 2, C).c('rabo', -1, 9.6, .8, 2, 3, 1, C).c('rabo', -2.2, 1.6, -.2, 4.4, 1, 3.4, Mat('#d04a5a', 'pano'))
    if esp == 'guara':
        esc = Mat('#2a1c1c', 'pelo')
        m.c('head', -2, -3, -7.4, 4, 2.8, 4, Mat(claro, 'pelo')).c('head', -1.6, -3.6, -7, 3.2, .8, 3.5, P).c('head', -1, -3.9, -7.8, 2, 1.3, 1, Mat('#1c1418', 'liso'))
        for s, n in ((-1, 'd'), (1, 'e')): m.p('orelha_' + n, 'head', (2.8 * s, -7.4, 0), (-6, -12 * s, 14 * s)).c('orelha_' + n, -1.5, -6, -.5, 3, 6, 1.4, P, frente=lambda i, e: px(i, e, 2, 3, 2, 8, '#f0d0b8')).c('orelha_' + n, -1, -7.4, -.4, 2, 2, 1, esc)
        m.p('juba', 'head', (0, -8, 1), (-10, 0, 0)).c('juba', -1.5, -1.6, -3, 3, 3, 4, esc).c('juba', -2, -1, 1, 4, 5, 3, esc).c('juba', -1.6, 3.6, 1.6, 3.2, 6, 2, esc)
        m.p('cauda', 'body', (0, 10, 2), (38, 0, 0)).c('cauda', -1.5, 0, -1, 3, 5, 3, P).c('cauda', -2, 4, -1.5, 4, 6, 4, P).c('cauda', -1.5, 9.6, -1, 3, 4, 3, Mat(claro, 'pelo'))
    if esp == 'tatum':
        cc, c2 = Mat('#8a6a4a', 'escama', passo=4), Mat('#6e5238', 'listra', cor2='#a88560', passo=3)
        m.c('head', -4.5, -8.8, -4.6, 9, 3, 9.2, cc).c('head', -3, -9.8, -3, 6, 1.6, 7, c2).c('head', -1.5, -4, -6, 3, 3, 2.4, P).c('head', -1, -3.6, -6.6, 2, 1.4, 1, Mat('#5a3a3a', 'liso'))
        for s, n in ((-1, 'd'), (1, 'e')): m.p('orelha_' + n, 'head', (3.6 * s, -7, 1), (0, 0, 34 * s)).c('orelha_' + n, -1.2, -4, -.5, 2.4, 4.4, 1, P)
        m.p('casco', 'body', (0, 0, 2)).c('casco', -4.6, -.6, 0, 9.2, 4, 3.4, cc).c('casco', -5, 3, 0, 10, 4, 4.2, c2).c('casco', -4.8, 6.6, 0, 9.6, 3.6, 3.6, cc).c('casco', -3.8, 9.8, 0, 7.6, 2.6, 2.6, c2)
        m.p('cauda', 'body', (0, 11, 2.4), (44, 0, 0)).c('cauda', -1.2, 0, -1, 2.4, 6, 2.4, c2).c('cauda', -.7, 5.8, -.6, 1.4, 4, 1.4, cc)
    if esp == 'arari':
        am, bi = Mat('#f0b428', 'pena'), Mat('#2c2c38', 'quitina')
        m.c('head', -1.5, -5, -6.6, 3, 3, 3, bi).c('head', -1, -3, -7.2, 2, 3, 1.6, bi).c('head', -1.2, -1.8, -5.4, 2.4, 1.6, 2, Mat('#4a4450', 'quitina'))
        for i, (h, r) in enumerate(((5, -18), (6, -36), (6, -56), (5, -78))): m.p(f'crista{i}', 'head', (0, -7.6, -2 + i * 1.6), (r, 0, (-1) ** i * 6)).c(f'crista{i}', -1, -h, -.5, 2, h, 1, am if i % 2 == 0 else P)
        for n, s in (('right', -1), ('left', 1)): m.p('asa_' + n, n + '_arm', (1.4 * s, 0, 1.6), (12, 0, 0)).c('asa_' + n, -.6, 0, 0, 1.2, 9, 4, Mat(pele, 'pena', cor2='#f0b428')).c('asa_' + n, -.4, 3, 3.4, .8, 9, 3, Mat('#f0b428', 'pena', cor2=pele))
        m.p('cauda', 'body', (0, 10.5, 1.6), (22, 0, 0)).c('cauda', -2.4, 0, 0, 4.8, 7, 1, P).c('cauda', -1.6, 6, .2, 3.2, 7, .8, am)
    if esp == 'jacarin':
        ve = Mat('#d8d49a', 'listra', cor2='#c0bc80', passo=3)
        m.c('head', -2.6, -4, -9.6, 5.2, 2.4, 6, P).c('head', -2.4, -1.8, -9, 4.8, 1.4, 6, ve).c('head', -2, -4.8, -9.4, 1.4, 1.2, 1.4, P).c('head', .6, -4.8, -9.4, 1.4, 1.2, 1.4, P)
        for s in (-1, 1): m.c('head', 2.6 * s - 1.2, -9, -4.2, 2.4, 2, 2.6, P).c('head', 2 * s - .4, -1.9, -9, .8, 1.2, .8, Mat('#f4ecd0', 'osso'))
        for i, z in enumerate((-2, 0, 2)): m.c('head', -.6, -9.6 + i * .3, z, 1.2, 1.8, 1.4, Mat(cab, 'escama'))
        for y in (1, 4, 7): m.c('body', -.8, y, 2, 1.6, 2, 1.8, Mat(cab, 'escama'))
        m.p('cauda', 'body', (0, 10, 1.6), (34, 0, 0)).c('cauda', -2, 0, -1.4, 4, 6, 3.4, P).c('cauda', -.6, 0, 1.8, 1.2, 5, 1.4, Mat(cab, 'escama')).p('cauda2', 'cauda', (0, 5.6, .2), (18, 0, 0)).c('cauda2', -1.3, 0, -1, 2.6, 6, 2.4, P).c('cauda2', -.5, 0, 1.2, 1, 5, 1.2, Mat(cab, 'escama'))
    if esp == 'capivar':
        es = Mat(cab, 'pelo'); fo = Mat('#8a5c38', 'pelo')
        m.c('head', -3, -4.8, -8, 6, 4.8, 4.4, fo, frente=lambda i, e: (px(i, e, 2, 2, 3, 2, '#2a1814'), px(i, e, 7, 2, 3, 2, '#2a1814'), px(i, e, 5, 6, 2, 3, '#f4ecd0'))).c('head', -4.2, -8.8, -4.2, 8.4, 2.4, 8.4, es).c('head', -2, -9.6, -3, 4, 1.4, 6, es)
        for s, n in ((-1, 'd'), (1, 'e')): m.p('orelha_' + n, 'head', (3.2 * s, -8, 1.6), (-8, 0, 20 * s)).c('orelha_' + n, -1, -2.2, -.5, 2, 2.6, 1.2, es)
        m.p('folha', 'head', (0, -9.8, 0), (0, 20, 0)).c('folha', -1.6, -2.2, -1.6, 3.2, 2.4, 3.2, Mat('#f09a2e', 'pele')).c('folha', -.4, -3.2, -.4, .8, 1.2, .8, Mat('#5a8a3a', 'pano')).c('folha', 0, -3, 0, 2.4, .5, 1.4, Mat('#6fae4a', 'pano'))
        m.p('cauda', 'body', (0, 10.5, 2), (20, 0, 0)).c('cauda', -1.5, 0, -.6, 3, 2.4, 2, es)
    if esp == 'corujal':
        es, cla = Mat(cab, 'pena', cor2=pele), Mat('#f4ead4', 'pena')
        disco = lambda i, e: ([px(i, e, x, 2, 7, 8, '#f8f0dc') for x in (0, 9)], [px(i, e, x, 3, 5, 6, cab, k=.8) for x in (1, 10)], [px(i, e, x, 4, 3, 4, olho, True) for x in (2, 11)], [px(i, e, x, 5, 1, 2, '#140f1c') for x in (3, 12)])
        m.c('head', -4.4, -7, -4.9, 8.8, 6, 1.2, cla, frente=lambda i, e: disco(i, e)).c('head', -.8, -4.6, -6.2, 1.6, 2.4, 1.6, Mat('#c8963a', 'quitina')).c('head', -4.3, -8.7, -4.3, 8.6, 2.6, 8.6, es)
        for s, n in ((-1, 'd'), (1, 'e')): m.p('orelha_' + n, 'head', (3.2 * s, -8.2, -2.6), (-14, 0, 28 * s)).c('orelha_' + n, -1, -4.6, -.6, 2, 5, 1.4, es)
        for n, s in (('right', -1), ('left', 1)): m.p('asa_' + n, n + '_arm', (1.4 * s, 0, 1.6), (12, 0, 0)).c('asa_' + n, -.6, -.6, 0, 1.2, 10, 4.4, es).c('asa_' + n, -.4, 4, 3.8, .8, 8, 2.8, Mat(pele, 'pena', cor2=cab))
        m.p('cauda', 'body', (0, 10.5, 1.6), (18, 0, 0)).c('cauda', -2.8, 0, 0, 5.6, 5, 1, es).c('cauda', -2, 4.4, .2, 4, 2.6, .8, cla); m.c('body', -3.4, 2, -2.35, 6.8, 6, .6, cla)
    if esp == 'bandeirim':
        es, bra = Mat(cab, 'pelo'), Mat('#e8e0d0', 'pelo')
        m.c('head', -2, -4.4, -8.6, 4, 3.8, 5, P).c('head', -1.4, -3.6, -13.4, 2.8, 2.6, 5, P).c('head', -.9, -3.2, -14, 1.8, 1.4, .8, Mat('#1a1418', 'liso')).c('head', -4.3, -8.6, -4.3, 8.6, 2, 8.6, es)
        for s, n in ((-1, 'd'), (1, 'e')):
            m.p('orelha_' + n, 'head', (3.4 * s, -7.6, .6), (0, 0, 40 * s)).c('orelha_' + n, -.9, -2, -.5, 1.8, 2.4, 1.1, P)
            a = ('right' if s < 0 else 'left') + '_arm'; x0 = -1 if s < 0 else 1
            for q in (-1.4, 0, 1.4): m.c(a, x0 + q - .4, 9.6, -2.8, .8, 3.6, 1.2, Mat('#e8dcc0', 'osso'))
        m.p('juba', 'head', (0, -6, 4), (-14, 0, 0)).c('juba', -1.4, -2, -1, 2.8, 9, 2.4, es)
        m.c('body', -4.3, 1, -2.4, 2, 9, 4.8, es).c('body', -2.4, .6, -2.42, 1, 9, 4.84, bra)
        m.p('cauda', 'body', (0, 10, 2), (40, 0, 0)).c('cauda', -1.6, 0, -1.4, 3.2, 4, 3.4, es).c('cauda', -2.4, 3, -3, 4.8, 7, 7, es).c('cauda', -2, 9.6, -2.4, 4, 4, 6, P).c('cauda', -1.2, 13.4, -1.4, 2.4, 2.6, 4, es)
    return m, P

def vestir(nome, P, cores=None):
    t, d, k, b, a = cores or ROUPAS[nome]
    luxo = nome in ('rei', 'mago')
    tipo = 'metal' if nome == 'guarda' else 'pano'
    r = dict(T=Mat(t, tipo), K=Mat(k, 'pano'), B=Mat(b, 'pano') if b else P, braco=P if nome in ('ferreiro', 'cativo') else Mat(t, tipo), manga=Mat(d if nome in ('guilda', 'estalajadeiro', 'mercador') else t, tipo, cor2=a if luxo else None), punho=Mat(a, 'metal') if nome not in ('cativo', 'cidadao') else None,
             cinto=Mat(b or '#6a5a40', 'pano'), fivela=Mat(a, 'metal') if nome != 'cativo' else None, gola=Mat(d, 'pano') if nome not in ('cativo', 'ferreiro') else None, faixa=Mat(a if luxo else d, 'pano') if nome in ('rei', 'mago', 'guilda', 'viajante', 'mercador') else None,
             saia=Mat(t, 'pano', cor2=a) if luxo or nome == 'guilda' else None, ombro=Mat(a if nome != 'guarda' else '#8a96a8', 'metal') if nome in ('guarda', 'rei', 'carcereiro', 'viajante', 'armeiro', 'arena') else None,
             coroa=Mat('#f0c040', 'metal') if nome == 'rei' else None, elmo=Mat('#8a96a8', 'metal') if nome == 'guarda' else Mat('#3a3036', 'pano') if nome == 'carcereiro' else Mat('#2a2436', 'pano') if nome == 'sombra' else None, penacho=Mat('#3fb6a8', 'pelo') if nome == 'guarda' else None,
             aba=Mat(t, 'pano') if nome == 'mago' else Mat('#d8b468', 'madeira') if nome == 'mercador' else None, cone=Mat(t, 'pano', cor2='#e0c060') if nome == 'mago' else None, avental=Mat('#5a3a28' if nome == 'ferreiro' else '#3a3048', 'pano') if nome in ('ferreiro', 'armeiro') else Mat('#f0e8d0', 'pano') if nome == 'estalajadeiro' else None,
             capa=Mat('#7a2436', 'pano', cor2='#f0c040') if nome == 'rei' else Mat('#3a6a5a', 'pano') if nome == 'viajante' else Mat('#3a2a4a', 'pano', cor2='#b48aff') if nome == 'sombra' else Mat('#2f8f86', 'pano') if nome == 'guarda' else None, grilhao=Mat('#7a7a84', 'metal') if nome == 'cativo' else None)
    return lambda m: r.get(m.nome) if isinstance(m, Papel) else m
