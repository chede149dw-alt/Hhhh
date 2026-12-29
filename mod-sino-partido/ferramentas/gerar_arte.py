"""Itens, blocos, ícones, partículas e armadura. Uso: python3 ferramentas/gerar_arte.py"""
import math, os, sys, zlib
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pintura import rampa, Mat, face, hexa, ruido_suave
A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'sinopartido')
def pasta(p): os.makedirs(f'{A}/textures/{p}', exist_ok=True); return f'{A}/textures/{p}'

class Tela:
    """Desenho por máscaras com luz vinda do canto superior esquerdo e contorno escuro."""
    def __init__(s, n=32): s.n = n; s.a = np.zeros((n, n, 4), np.uint8)
    def mask(s, f):
        i = Image.new('L', (s.n * 4, s.n * 4)); f(ImageDraw.Draw(i)); return np.asarray(i.resize((s.n, s.n), Image.BOX)) > 110
    def pinta(s, m, cor, k=1., liso=False, borda=True):
        n = s.n; ys, xs = np.nonzero(m)
        if len(ys) == 0: return s
        y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); p = np.pad(m, 1)
        for y, x in zip(ys, xs):
            q = k if liso else k * (1.18 - .3 * (y - y0) / max(1, y1 - y0) - .16 * (x - x0) / max(1, x1 - x0))
            if not liso:
                if not p[y, x + 1] or not p[y + 1, x]: q += .2
                if not p[y + 2, x + 1] or not p[y + 1, x + 2]: q -= .24
            s.a[y, x, :3] = np.clip(rampa(cor, max(.15, round(q * 10) / 10)), 0, 255); s.a[y, x, 3] = 255
        return s
    def pol(s, pts, cor, **k): e = 4 * s.n / 32; return s.pinta(s.mask(lambda d: d.polygon([(x * e, y * e) for x, y in pts], fill=255)), cor, **k)
    def elip(s, x, y, rx, ry, cor, **k): e = 4 * s.n / 32; return s.pinta(s.mask(lambda d: d.ellipse([(x - rx) * e, (y - ry) * e, (x + rx) * e, (y + ry) * e], fill=255)), cor, **k)
    def lin(s, pts, w, cor, **k): e = 4 * s.n / 32; return s.pinta(s.mask(lambda d: d.line([(x * e, y * e) for x, y in pts], fill=255, width=int(w * e), joint='curve')), cor, **k)
    def arco(s, x, y, r, a, b, w, cor, **k): e = 4 * s.n / 32; return s.pinta(s.mask(lambda d: d.arc([(x - r) * e, (y - r) * e, (x + r) * e, (y + r) * e], a, b, fill=255, width=int(w * e))), cor, **k)
    def contorno(s, cor=(20, 14, 26)):
        m = s.a[..., 3] > 0; p = np.pad(m, 1); v = p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
        s.a[v & ~m] = [*cor, 255]; return s
    def salvar(s, p): Image.fromarray(s.a).save(p); return s

OURO, ACO, MAD, TURQ, COURO = '#d8a83e', '#a9b8c8', '#7a4a30', '#5ff0d0', '#5a3a2c'
rad = math.radians
def estrela(x, y, r1, r2, n, a0=-90): return [(x + math.cos(rad(a0 + i * 180 / n)) * (r1 if i % 2 == 0 else r2), y + math.sin(rad(a0 + i * 180 / n)) * (r1 if i % 2 == 0 else r2)) for i in range(n * 2)]
def gota(x, y, r): return [(x, y - r * 1.9)] + [(x + math.cos(rad(a)) * r, y + math.sin(rad(a)) * r) for a in range(-30, 211, 15)]
def chama(t, x, y, s=1., c1='#e8481f', c2='#ff9a2e', c3='#ffe27a'):
    F = [(0, -13), (3, -8), (6, -5), (8, 1), (7, 7), (3, 10), (-3, 10), (-7, 7), (-8, 1), (-6, -3), (-4, -1), (-3, -7)]
    for k, c, dy in ((1, c1, 0), (.68, c2, 3), (.38, c3, 5.4)): t.pol([(x + a * k * s, y + (b * k + dy) * s) for a, b in F], c)
def sino(t, x, y, s=1., cor=OURO, racha=True):
    t.pol([(x + a * s, y + b * s) for a, b in ((-4, -9), (4, -9), (6, -5), (7, 3), (10, 7), (-10, 7), (-7, 3), (-6, -5))], cor); t.elip(x, y - 10 * s, 2.4 * s, 2.2 * s, cor); t.elip(x, y + 8.4 * s, 2.6 * s, 2.4 * s, '#8a6228')
    if racha: t.lin([(x + 3 * s, y - 8 * s), (x + 1 * s, y - 3 * s), (x + 4 * s, y), (x + 2 * s, y + 6 * s)], 1.5 * s, TURQ, liso=True, k=1.2)
def espada(t, x0, y0, x1, y1, w=4, cor=ACO, cabo=OURO):
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); u, v = dx / L, dy / L; nx, ny = -v, u
    t.lin([(x0, y0), (x0 + u * 6, y0 + v * 6)], 2.4, MAD); t.elip(x0, y0, 1.8, 1.8, cabo); b = (x0 + u * 9, y0 + v * 9)
    t.pol([(b[0] + nx * w / 2, b[1] + ny * w / 2), (x1 - u * w + nx * w / 2, y1 - v * w + ny * w / 2), (x1, y1), (x1 - u * w - nx * w / 2, y1 - v * w - ny * w / 2), (b[0] - nx * w / 2, b[1] - ny * w / 2)], cor)
    t.lin([(b[0], b[1]), (x1 - u * w * 1.4, y1 - v * w * 1.4)], 1, '#e8f2fa', liso=True); g = (x0 + u * 7.4, y0 + v * 7.4); t.lin([(g[0] + nx * 5, g[1] + ny * 5), (g[0] - nx * 5, g[1] - ny * 5)], 2.6, cabo)
def lanca(t, x0, y0, x1, y1, cor=ACO, s=1.):
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); u, v = dx / L, dy / L; nx, ny = -v, u; q = (x1 - u * 9 * s, y1 - v * 9 * s)
    t.lin([(x0, y0), q], 2 * s, MAD); t.pol([(x1, y1), (q[0] + u * 2 * s + nx * 3.6 * s, q[1] + v * 2 * s + ny * 3.6 * s), (q[0] - u * s, q[1] - v * s), (q[0] + u * 2 * s - nx * 3.6 * s, q[1] + v * 2 * s - ny * 3.6 * s)], cor)
    t.lin([(q[0] + nx * 3 * s, q[1] + ny * 3 * s), (q[0] - nx * 3 * s, q[1] - ny * 3 * s)], 1.8 * s, OURO)
def escudo(t, x, y, s=1., cor='#3f6f8f', borda=OURO):
    F = [(-10, -11), (0, -13), (10, -11), (10, 1), (6, 9), (0, 14), (-6, 9), (-10, 1)]
    t.pol([(x + a * s, y + b * s) for a, b in F], borda); t.pol([(x + a * s * .78, y + b * s * .78) for a, b in F], cor)
def flecha(t, x0, y0, x1, y1, cor='#e8e0c8', pena='#58b368'):
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy); u, v = dx / L, dy / L; nx, ny = -v, u
    t.lin([(x0, y0), (x1, y1)], 1.7, cor); t.pol([(x1 + u * 2, y1 + v * 2), (x1 - u * 4 + nx * 3.4, y1 - v * 4 + ny * 3.4), (x1 - u * 4 - nx * 3.4, y1 - v * 4 - ny * 3.4)], ACO)
    t.lin([(x0 + nx * 2.6, y0 + ny * 2.6), (x0 + u * 4, y0 + v * 4), (x0 - nx * 2.6, y0 - ny * 2.6)], 2, pena)

def icones():
    D = pasta('gui'); I = {}
    def novo(n): I[n] = Tela(); return I[n]
    t = novo('juramento_guerreiro'); espada(t, 6, 27, 27, 5, 6, '#e8a070'); t.arco(17, 17, 13, 200, 280, 2, '#e0703a')
    t = novo('juramento_arqueiro'); t.arco(10, 16, 13, -70, 70, 3.4, '#3f8f4f'); t.lin([(14, 4), (14, 28)], 1, '#e8e0c8', liso=True); flecha(t, 5, 16, 28, 16)
    t = novo('juramento_lanceiro'); lanca(t, 5, 28, 28, 4, '#8fd4f4', 1.25); t.pol([(17, 13), (8, 9), (11, 14), (5, 16), (13, 19)], '#3fa7d6')
    t = novo('juramento_guardiao'); escudo(t, 16, 15.5, 1.05); sino(t, 16, 15, .55)
    t = novo('sino'); sino(t, 16, 17, 1.25)
    t = novo('microfone'); t.pol([(12, 5), (20, 5), (21, 8), (21, 16), (19, 19), (13, 19), (11, 16), (11, 8)], '#c8d4e0'); [t.lin([(12, y), (20, y)], 1, '#5a6878', liso=True) for y in (8, 11, 14)]; t.arco(16, 15, 9, 10, 170, 2.2, OURO); t.lin([(16, 24), (16, 28)], 2.2, OURO); t.lin([(11, 28), (21, 28)], 2.4, OURO)
    # habilidades
    t = novo('hab_guerreiro_0'); t.arco(8, 18, 19, -75, 25, 6, '#ff9a50'); t.arco(8, 18, 16, -70, 20, 2, '#fff0c0', liso=True); espada(t, 4, 29, 17, 15, 4)
    t = novo('hab_guerreiro_1'); espada(t, 9, 16, 30, 16, 6); [t.lin([(2, y), (10 - abs(y - 16) * .3, y)], 1.8, '#ff9a50', liso=True) for y in (8, 13, 19, 24)]
    t = novo('hab_guerreiro_2'); chama(t, 16, 17, 1.35); espada(t, 16, 29, 16, 8, 4)
    t = novo('hab_arqueiro_0'); [flecha(t, 6, 24 + d * .3, 26 + abs(d) * -.2, 8 + d) for d in (-3, 4, 12)]
    t = novo('hab_arqueiro_1'); t.pol([(20, 6), (26, 8), (22, 16), (27, 22), (22, 25), (16, 18), (12, 23), (8, 20), (14, 11)], '#4f9f5f'); t.elip(23, 5, 3, 3, '#e0ac86'); t.lin([(12, 28), (4, 28)], 2, '#b6ffb6'); t.pol([(6, 24), (1, 28), (6, 31)], '#b6ffb6')
    t = novo('hab_arqueiro_2'); [flecha(t, x + 3, y, x, y + 15) for x, y in ((6, 3), (15, 8), (24, 3))]; t.elip(16, 28, 13, 2.4, '#3e7a4a')
    t = novo('hab_lanceiro_0'); lanca(t, 2, 16, 30, 16, '#bfefff', 1.3); [t.arco(x, 16, 6, 110, 250, 1.6, '#3fa7d6') for x in (16, 11)]
    t = novo('hab_lanceiro_1'); lanca(t, 16, 2, 16, 26, '#bfefff', 1.2); t.pol([(14, 10), (3, 4), (6, 12), (2, 14), (13, 17)], '#3fa7d6'); t.pol([(18, 10), (29, 4), (26, 12), (30, 14), (19, 17)], '#3fa7d6'); t.elip(16, 29, 11, 2, '#8fd4f4')
    t = novo('hab_lanceiro_2'); [t.arco(16, 16, r, a, a + 220, 3, c) for r, a, c in ((14, 0, '#3fa7d6'), (9.5, 160, '#8fd4f4'), (5, 300, '#e0f8ff'))]
    t = novo('hab_guardiao_0'); escudo(t, 11, 16, .85); [t.lin([(22, 16 + d), (29, 16 + d * 1.9)], 2.2, '#ffe08a') for d in (-6, 0, 6)]
    t = novo('hab_guardiao_1'); [t.pol([(x, y), (x + w, y), (x + w, y + 6), (x, y + 6)], '#c8a45a') for y, l in ((8, ((2, 8), (11, 9), (21, 9))), (15, ((2, 13), (16, 14))), (22, ((2, 8), (11, 9), (21, 9)))) for x, w in l]; escudo(t, 16, 16, .62)
    t = novo('hab_guardiao_2'); sino(t, 13, 16, 1.); [t.arco(14, 16, r, -45, 45, 2.2, '#ffe08a') for r in (12, 16)]
    t = novo('sup_guerreiro'); espada(t, 16, 1, 16, 27, 7, '#8a96e8'); [t.lin([(x, 28), (x + d, 22)], 2, '#ffd98a', liso=True) for x, d in ((9, -4), (23, 4))]; t.elip(16, 29, 12, 2, '#ffd98a')
    t = novo('sup_arqueiro'); [(t.lin([(x + 6, y - 8), (x, y)], 2.4, '#8fb8ff'), t.pol(estrela(x, y, 5, 2, 4), '#ffe9b0')) for x, y in ((8, 13), (20, 10), (12, 26), (25, 24))]
    t = novo('sup_lanceiro'); t.lin([(5, 25), (12, 9), (19, 20), (27, 6)], 2, '#8fb8ff'); [t.pol(estrela(x, y, 5, 1.8, 4), '#ffe9b0') for x, y in ((5, 25), (12, 9), (19, 20), (27, 6))]
    t = novo('sup_guardiao'); t.arco(16, 24, 14, 180, 360, 3, '#8fb8ff'); t.pol(estrela(16, 18, 9, 3.4, 4), '#ffd98a'); t.lin([(2, 26), (30, 26)], 2.4, '#5a68c0')
    t = novo('exclama'); t.pol([(12, 2), (20, 2), (18, 20), (14, 20)], '#ffd24a'); t.elip(16, 26, 3.4, 3.4, '#ffd24a')
    t = novo('rei'); t.pol([(4, 26), (3, 9), (10, 16), (16, 5), (22, 16), (29, 9), (28, 26)], '#f0c040'); [t.elip(x, 22, 2, 2, c, liso=True) for x, c in ((9, '#e0503a'), (16, TURQ), (23, '#8fb8ff'))]
    # feitiços
    t = novo('feitico_chama_acesa'); chama(t, 16, 18, 1.2)
    t = novo('feitico_agua_calma'); t.pol(gota(16, 19, 9), '#5ac8f5'); t.pol([(14, 13), (18, 13), (18, 17), (22, 17), (22, 21), (18, 21), (18, 25), (14, 25), (14, 21), (10, 21), (10, 17), (14, 17)], '#ffffff')
    t = novo('feitico_vento_cortante'); [t.arco(6 + i * 5, 16, 13, -60, 60, 3.4 - i * .4, c) for i, c in enumerate(('#7fcfb4', '#a8e8d0', '#e8fff6'))]
    t = novo('feitico_raiz_funda'); [t.lin(p, 3, '#6b8e3a') for p in ([(16, 29), (15, 20), (8, 14), (7, 6)], [(16, 27), (18, 17), (25, 12), (25, 5)], [(16, 26), (16, 14), (13, 4)])]; [t.pol([(x, y), (x + 4, y - 4), (x + 5, y + 1)], '#9fd05a') for x, y in ((8, 11), (18, 16), (13, 9), (24, 9))]; t.elip(16, 29, 12, 2.4, '#7a5a3a')
    t = novo('feitico_onda_forte'); t.pol([(1, 27), (3, 16), (9, 8), (17, 5), (25, 8), (29, 14), (26, 17), (22, 13), (17, 14), (17, 20), (23, 24), (31, 27)], '#2f9be0'); t.lin([(4, 18), (10, 10), (18, 7), (26, 11)], 2, '#e0f6ff', liso=True)
    t = novo('feitico_estrela_viva'); t.pol(estrela(16, 16, 15, 6, 8), '#ffcf4a'); t.elip(16, 16, 6, 6, '#fff6d0')
    t = novo('feitico_chuva_de_fogo'); [(t.lin([(x + 7, y - 9), (x, y)], 3, '#ff9a2e'), t.elip(x, y, 4, 4, '#e8481f'), t.elip(x - .6, y + .4, 1.8, 1.8, '#ffe27a')) for x, y in ((7, 14), (19, 12), (13, 26), (25, 25))]
    t = novo('feitico_asas_do_vento'); [t.pol([(16 + s * a, b) for a, b in ((1, 22), (4, 10), (14, 3), (12, 9), (14, 12), (11, 14), (12, 18), (8, 19), (7, 24))], '#e0fff4') for s in (-1, 1)]; t.lin([(16, 9), (16, 28)], 2, '#7fcfb4')
    t = novo('feitico_terra_firme'); [t.pol(p, '#9a7b4f') for p in ([(3, 28), (4, 14), (9, 10), (12, 28)], [(11, 28), (12, 6), (17, 3), (21, 8), (21, 28)], [(20, 28), (22, 15), (28, 12), (29, 28)])]
    t = novo('feitico_toque_do_sino'); sino(t, 16, 16, .95); [t.arco(16, 16, 14.5, a, a + 60, 2, '#ffe27a') for a in (-30, 150)]
    t = novo('feitico_manto_da_noite'); t.elip(16, 16, 13, 13, '#6a4fb0'); t.elip(21, 12, 10.5, 10.5, '#1a1430', liso=True); [t.pol(estrela(x, y, r, r * .35, 4), '#f0e8ff', liso=True) for x, y, r in ((22, 9, 4), (26, 17, 2.6), (18, 16, 2.2))]
    t = novo('feitico_fome_da_sombra'); t.pol([(2, 7), (30, 7), (27, 16), (22, 25), (16, 29), (10, 25), (5, 16)], '#5a2480'); [t.pol([(x, 8), (x + 4.4, 8), (x + 2.2, 16)], '#f0e4ff') for x in (5, 11, 17, 23)]; [t.pol([(x, 26 - abs(x - 14) * .5), (x + 4, 26 - abs(x - 14) * .5), (x + 2, 19)], '#f0e4ff') for x in (10, 14, 18)]
    t = novo('feitico_pulso_do_mundo'); t.pol(gota(16, 19, 10), '#1f8f80'); t.lin([(16, 6), (14, 14), (19, 18), (13, 24), (17, 28)], 2.4, TURQ, liso=True); t.lin([(19, 18), (23, 17)], 2, TURQ, liso=True); t.lin([(14, 14), (10, 17)], 2, TURQ, liso=True)
    t = novo('feitico_dragao_antigo'); t.pol([(3, 18), (12, 11), (11, 4), (17, 9), (24, 3), (24, 11), (29, 16), (25, 28), (17, 29), (15, 23), (5, 24), (8, 20)], '#1f9f98'); t.pol([(14, 13), (20, 12), (18, 16)], '#ffe36b', liso=True, k=1.2); [t.pol([(x, 23), (x + 2.4, 23), (x + 1, 27)], '#f0ead0') for x in (6, 10)]
    t = novo('feitico_lua_cheia'); t.elip(16, 16, 12, 12, '#e8eeff'); [t.elip(x, y, r, r, '#b8c4e8', liso=True) for x, y, r in ((12, 12, 2.6), (20, 18, 3.2), (13, 21, 1.8))]
    t = novo('feitico_passo_leve'); t.pol([(10, 4), (18, 4), (18, 16), (28, 21), (28, 26), (8, 26), (8, 12)], '#7fcfb4'); [t.lin([(1, y), (7, y)], 2, '#e8fff6', liso=True) for y in (9, 15, 21)]; t.lin([(8, 28), (28, 28)], 2.4, '#e8fff6')
    t = novo('feitico_casca_dura'); escudo(t, 16, 15.5, 1.0, '#8a6a42', '#5a4028'); [t.lin([(16, 6), (16, 25)], 1.6, '#d8b878', liso=True), t.lin([(10, 12), (22, 12)], 1.6, '#d8b878', liso=True), t.lin([(10, 19), (22, 19)], 1.6, '#d8b878', liso=True)]
    t = novo('feitico_sangue_quente'); t.pol(gota(16, 19, 10), '#c82a2a'); chama(t, 16, 20, .6)
    t = novo('feitico_raio_azul'); t.pol([(19, 1), (7, 18), (15, 18), (11, 31), (26, 12), (17, 12)], '#6aa8ff'); t.lin([(17, 5), (12, 16)], 1.6, '#f0f8ff', liso=True)
    t = novo('feitico_folha_limpa'); t.pol([(5, 27), (5, 14), (13, 5), (27, 4), (27, 17), (18, 26)], '#7fc84a'); t.lin([(5, 28), (24, 8)], 2, '#e0ffc0', liso=True)
    t = novo('feitico_olho_fechado'); t.arco(16, 10, 12, 20, 160, 3.4, '#8a78c8'); [t.lin([(16 + a, 22 - abs(a) * .28), (16 + a * 1.3, 28 - abs(a) * .3)], 2, '#c8b8f0') for a in (-9, -4.5, 0, 4.5, 9)]
    t = novo('feitico_areia_movedica'); [t.arco(16, 16, r, a, a + 250, 3, c) for r, a, c in ((13, 20, '#d8b878'), (8.5, 200, '#b8925a'), (4, 60, '#8a6a3a'))]
    t = novo('feitico_lobo_da_mata'); t.pol([(6, 3), (12, 9), (20, 9), (26, 3), (27, 16), (20, 24), (18, 29), (14, 29), (12, 24), (5, 16)], '#d2702f'); [t.pol([(16 + s * 3, 15), (16 + s * 8, 12), (16 + s * 7, 16)], '#ffe36b', liso=True) for s in (-1, 1)]; t.elip(16, 26, 2, 1.6, '#1c1418', liso=True)
    t = novo('feitico_caminho_de_casa'); t.pol([(3, 15), (16, 3), (29, 15)], '#c9584a'); t.pol([(7, 15), (25, 15), (25, 28), (7, 28)], '#f2d8a0'); t.pol([(13, 19), (19, 19), (19, 28), (13, 28)], '#7a4a30')
    for i, f in enumerate((lambda t: espada(t, 6, 27, 27, 5, 6), lambda t: (t.pol([(16, 28), (4, 15), (6, 6), (13, 5), (16, 9), (19, 5), (26, 6), (28, 15)], '#7bc64a')), lambda t: t.pol(estrela(16, 16, 14, 5, 5), '#4fa8f0'), lambda t: (t.elip(11, 11, 5, 5, '#f0a0c0'), t.elip(22, 11, 5, 5, '#f0a0c0'), t.pol([(4, 28), (6, 18), (15, 18), (16, 22), (18, 18), (27, 18), (29, 28)], '#f0a0c0')))): t = novo(f'ramo_{i}'); f(t)
    # chefes
    t = novo('chefe_vorgrun'); t.pol([(7, 12), (10, 5), (22, 5), (25, 12), (24, 27), (16, 30), (8, 27)], '#5a6070'); [t.pol([(16 + s * a, b) for a, b in ((8, 11), (15, 9), (14, 1), (11, 6), (8, 7))], '#e0d4b4') for s in (-1, 1)]; t.pol([(9, 14), (23, 14), (23, 17), (18, 18), (18, 27), (14, 27), (14, 18), (9, 17)], '#14101a', liso=True); [t.lin([(x, 15.4), (x + 3, 15.4)], 2, '#ffb050', liso=True) for x in (10, 19)]; t.lin([(8, 11), (24, 11)], 2.4, OURO)
    t = novo('chefe_boiuna'); t.pol([(16, 2), (26, 7), (29, 16), (24, 24), (19, 30), (13, 30), (8, 24), (3, 16), (6, 7)], '#1f4a3e'); [t.pol([(16 + s * a, b) for a, b in ((4, 14), (10, 10), (10, 15))], '#46f098', liso=True) for s in (-1, 1)]; t.lin([(11, 25), (21, 25)], 1.4, '#0a1512', liso=True); [t.pol([(x, 25), (x + 2.6, 25), (x + 1.3, 30)], '#f0ead0') for x in (10.5, 19)]
    t = novo('chefe_zuarana'); t.pol([(8, 12), (16, 8), (24, 12), (25, 20), (20, 28), (12, 28), (7, 20)], '#d9971f'); [t.elip(16 + s * 6, 17, 4, 5.4, '#7a1f2b') for s in (-1, 1)]; [t.pol([(x, 11), (x + 3, 11), (x + 1.5, 11 - h)], '#ffd24a') for x, h in ((6, 6), (10, 9), (14.5, 10), (19, 9), (23, 6))]; [t.lin([(16 + s * 2, 27), (16 + s * 5, 31)], 2, '#33201a') for s in (-1, 1)]
    t = novo('chefe_ignaroc'); t.pol([(9, 12), (16, 9), (23, 12), (24, 19), (20, 24), (19, 30), (13, 30), (12, 24), (8, 19)], '#3f5876'); [t.pol([(16 + s * a, b) for a, b in ((5, 11), (13, 1), (11, 10), (8, 15))], '#ddd2b0') for s in (-1, 1)]; [t.pol([(16 + s * a, b) for a, b in ((2, 18), (7, 15), (6, 19))], '#ffe36b', liso=True, k=1.2) for s in (-1, 1)]; t.pol([(14, 11), (16, 3), (18, 11)], TURQ)
    t = novo('chefe_mapinguari'); t.pol([(6, 10), (10, 4), (22, 4), (26, 10), (27, 24), (22, 30), (10, 30), (5, 24)], '#5a3826'); t.elip(16, 11, 5, 4.4, '#ffd24a'); t.elip(16, 11, 1.8, 3.6, '#140a0c', liso=True); t.pol([(8, 19), (24, 19), (22, 27), (10, 27)], '#5a1218'); [t.pol([(x, 19), (x + 3, 19), (x + 1.5, 23)], '#e6d8b0') for x in (8.5, 12.5, 16.5, 20.5)]; [t.pol([(x, 27), (x + 3, 27), (x + 1.5, 23)], '#e6d8b0') for x in (10.5, 14.5, 18.5)]
    t = novo('eco'); sino(t, 16, 16, 1.1, '#7a2438', False); t.lin([(18, 4), (13, 12), (19, 17), (14, 26)], 3, '#ff5070', liso=True, k=1.2)
    t = novo('dupla'); t.elip(10, 16, 8, 8, '#ff8a3a'); t.elip(22, 16, 8, 8, '#5ac8f5'); t.pol(estrela(16, 16, 8, 3, 4), '#fff4d0')
    t = novo('chefe_badalador'); sino(t, 16, 15, 1.3, '#8a6a3a', False); t.elip(16, 14, 6, 4.4, '#ffe27a'); t.elip(16, 14, 1.6, 3.8, '#120e1c', liso=True)
    t = novo('historia'); t.pol([(4, 6), (15, 8), (15, 28), (4, 26)], '#ecdcb0'); t.pol([(28, 6), (17, 8), (17, 28), (28, 26)], '#ecdcb0'); t.lin([(16, 8), (16, 28)], 2, '#7a4a30'); [t.lin([(7, y), (12, y + 1)], 1, '#7a6a50', liso=True) for y in (12, 16, 20)]; sino(t, 22, 17, .4)
    for n, c in dict(humano='#d9b08c', guara='#c8642b', tatum='#9a7b5b', arari='#2f7fd1', jacarin='#4e8b4a', capivar='#9a6a3e', corujal='#d8c8a8', bandeirim='#6a6478').items():
        t = novo('dom_' + n); t.pol(estrela(16, 16, 15.5, 11, 12), '#ffe9a8'); t.elip(16, 16, 10.6, 10.6, '#2a2236', liso=True)
        if n == 'humano': t.pol([(9, 17), (11, 10), (14, 9), (14, 15), (15, 8), (18, 8), (18, 15), (19, 9), (22, 11), (22, 20), (19, 25), (12, 25)], c)
        if n == 'guara': t.pol([(8, 7), (12, 12), (20, 12), (24, 7), (24, 16), (18, 24), (14, 24), (8, 16)], c); t.pol([(13, 18), (19, 18), (16, 25)], '#f4e4c8')
        if n == 'tatum': [t.arco(16, 21, r, 180, 360, 3, k) for r, k in ((10, c), (7, '#c8a880'), (4, c))]
        if n == 'arari': t.pol([(8, 22), (10, 11), (22, 7), (19, 13), (23, 14), (18, 17), (20, 20), (13, 21)], c); t.lin([(9, 23), (18, 11)], 1.6, '#f0b428', liso=True)
        if n == 'jacarin': [t.lin([(7, y), (11, y - 3), (16, y), (21, y - 3), (25, y)], 2.6, k) for y, k in ((13, '#8fd0f0'), (18, '#4fa8d0'), (23, c))]
        if n == 'capivar': t.elip(16, 18, 7, 6, c); t.elip(11.4, 12.6, 2, 2, c); t.elip(20.6, 12.6, 2, 2, c); t.elip(16, 10.6, 3, 2.6, '#f09a2e'); t.elip(16, 20, 3.6, 2.4, '#6a4424')
        if n == 'corujal': t.elip(16, 17, 8, 7.4, c); [(t.elip(x, 16, 3.4, 3.4, '#ffb030'), t.elip(x, 16, 1.4, 1.4, '#140f1c', liso=True)) for x in (12.4, 19.6)]; t.pol([(15, 19), (17, 19), (16, 22)], '#c8963a')
        if n == 'bandeirim': [t.lin([(10 + k * 4, 8), (9 + k * 4.4, 16), (12 + k * 4, 24)], 2.8, k2) for k, k2 in ((0, '#e8dcc0'), (1, '#f4ecd8'), (2, '#e8dcc0'), (3, '#d8ccb0'))]
    # brasões
    for n, c, f in (('valmoria', '#3fb6a8', lambda t: (t.pol([(11, 21), (11, 12), (13, 12), (13, 14), (15, 14), (15, 11), (17, 11), (17, 14), (19, 14), (19, 12), (21, 12), (21, 21)], '#f4ecd8'))), ('kessendra', '#e59b3a', lambda t: (t.pol(estrela(16, 15, 9, 4, 8), '#fff0c0'))), ('ormhald', '#6f9fd0', lambda t: (t.pol([(7, 21), (13, 10), (16, 15), (19, 8), (25, 21)], '#f0f8ff'))), ('igarauna', '#4f9f4a', lambda t: (t.pol([(16, 23), (9, 17), (10, 10), (16, 7), (22, 10), (23, 17)], '#d8f0a0'), t.lin([(16, 9), (16, 25)], 1.4, '#3f7a3a', liso=True)))):
        t = novo('reino_' + n); escudo(t, 16, 15.5, 1.08, c); f(t)
    for n, t in I.items(): t.contorno().salvar(f'{D}/{n}.png')
    return len(I)

TEMP = {1: ('#e0a850', '#8a5a20', '#5ff0d0'), 2: ('#4fb8b0', '#1f4a54', '#d8fff4'), 3: ('#5a68c0', '#262c5c', '#ffd98a')}
def relicas(g, D):
    """Formas temperadas: Sonante, do Veio e Cadente. Cada uma muda a silhueta, não só a cor."""
    for k, (c, e, b) in TEMP.items():
        def lam(t):
            u = .7071; n = lambda d, w: (4 + d * u - w * u, 28 - d * u - w * u)
            t.lin([(3, 29), (8, 24)], 2.4, e); t.elip(3, 29, 2, 2, b)
            if k == 1: P = [(8, 3), (30, 2.6), (35, 0), (30, -2.6), (8, -3)]; F = [(9, 0), (29, 0)]
            elif k == 2: P = [(8, 2), (13, 3.6), (18, 2), (24, 3.8), (30, 1.6), (36, 0), (30, -1.6), (24, -3.8), (18, -2), (13, -3.6), (8, -2)]; F = [(10, 0), (15, .8), (20, -.8), (32, 0)]
            else: P = [(8, 1.6), (20, 4), (28, 5.6), (37, -3), (27, -1), (18, -2.6), (8, -2)]; F = [(10, 0), (22, 1.4), (31, .6)]
            t.pol([n(*q) for q in P], c); t.lin([n(*q) for q in F], 1.5, b, liso=True, k=1.1)
            t.lin([n(7, 5.4), n(7, -5.4)], 2.8, e if k == 3 else OURO); t.elip(*n(7, 0), 2.2, 2.2, b)
            if k == 3: t.pol(estrela(*n(29, 1.4), 4.4, 1.3, 4), '#fff4d0', liso=True)
        g(f'lamina_juramentada_t{k}', lam, 32)
        def lan(t):
            t.lin([(2, 30), (21, 11)], 2.2, e)
            if k == 1: t.pol([(31, 1), (28, 12), (22, 14), (18, 10), (20, 4)], c); t.lin([(16, 9), (23, 16)], 2.4, OURO)
            elif k == 2: [t.pol(P, c) for P in ([(31, 1), (26, 11), (21, 11), (21, 6)], [(27, 14), (22, 17), (20, 12)], [(18, 5), (15, 10), (20, 12)])]; t.elip(20.6, 11.4, 2.2, 2.2, b)
            else: t.pol([(31.5, .5), (25, 13), (21, 11), (19, 7)], c); t.arco(19, 13, 7.6, 190, 440, 2.2, b); t.pol(estrela(19.6, 12.4, 4.6, 1.4, 4), '#fff4d0', liso=True)
            t.lin([(23, 9), (28, 4)], 1.3, b, liso=True); t.lin([(8, 24), (11, 21)], 3, b if k == 2 else OURO)
        g(f'lanca_juramentada_t{k}', lan, 32)
        for q in range(4):
            def arc(t):
                t.arco(12, 12, 15, -38 + q * 2, 128 - q * 2, 3.8, c); pa = [(12 + 15 * math.cos(rad(z)), 12 + 15 * math.sin(rad(z))) for z in (-36, 126)]; md = (sum(z[0] for z in pa) / 2 - q * 2.1, sum(z[1] for z in pa) / 2 - q * 2.1)
                if k > 1: [t.pol([(x, y), (x + dx, y + dy), (x + ex, y + ey)], b if k == 2 else c) for (x, y), (dx, dy), (ex, ey) in ((pa[0], (6, -3), (2, 5)), (pa[1], (-3, 6), (5, 2)))]
                if k == 3: [t.pol(estrela(12 + 15.5 * math.cos(rad(z)), 12 + 15.5 * math.sin(rad(z)), 3.4, 1.2, 4), '#fff4d0', liso=True) for z in (12, 78)]
                t.lin([pa[0], md, pa[1]], 1, b, liso=True); t.elip(22.6, 22.6, 3, 3, b); [t.elip(*z, 2, 2, OURO if k == 1 else e) for z in pa]
                if q: flecha(t, md[0], md[1], md[0] + 17, md[1] + 17, '#fff4d0' if k == 3 else '#c8ffc8', b)
            g(f'arco_juramentado_t{k}' + (f'_{q}' if q else ''), arc, 32)
        a = np.zeros((64, 64, 4), np.uint8); r = np.random.default_rng(5 + k)
        def reg(x, y, w, h, m): i, _ = face(m, w / 2, h / 2, 'frente', r); a[y:y + i.shape[0], x:x + i.shape[1]] = i
        reg(0, 0, 32, 40, Mat(c if k > 1 else '#7a5a34', 'metal')); reg(32, 0, 32, 40, Mat('#4a3a34', 'madeira')); reg(0, 40, 32, 8, Mat(e, 'metal')); reg(32, 40, 16, 16, Mat(OURO if k == 1 else e, 'metal')); reg(48, 40, 16, 16, Mat(b, 'brilho')); reg(0, 48, 32, 8, Mat(e, 'metal'))
        z = Tela(32)
        if k == 1: sino(z, 16, 16, 1.05, '#f0c060')
        elif k == 2: z.pol([(16, 2), (22, 14), (16, 30), (10, 14)], b); z.lin([(4, 8), (10, 14), (5, 24)], 2, '#5ff0d0', liso=True); z.lin([(28, 8), (22, 14), (27, 24)], 2, '#5ff0d0', liso=True)
        else: z.pol(estrela(16, 16, 15, 4, 8), '#ffd98a'); z.elip(16, 16, 5, 5, '#262c5c'); z.pol(estrela(16, 16, 4, 1.4, 4), '#fff4d0', liso=True)
        z = Image.fromarray(z.contorno().a); d = Image.fromarray(a[:40, :32]); d.paste(z, (0, 4), z); a[:40, :32] = np.asarray(d); Image.fromarray(a).save(f'{D}/baluarte_juramentado_t{k}.png')

# cor da lâmina, cor escura, brilho, estilo da lâmina, estilo da lança, símbolo do escudo
FORMAS = {'casca': ('#8a6a42', '#4a3420', '#9fd05a', 0, 0), 'braseiro': ('#c84a24', '#5a1c14', '#ffc24a', 1, 1), 'geada': ('#a8e0f8', '#4a7a9a', '#ffffff', 2, 2), 'coral': ('#3fb8a8', '#1f5a5a', '#ff9a8a', 3, 3),
          'tear': ('#d8d0e4', '#5a4a6a', '#ff7ad0', 4, 0), 'ossada': ('#e4d8b8', '#7a6a50', '#a8f0c0', 5, 1), 'colmeia': ('#e8a828', '#5a3a14', '#fff0a0', 6, 2), 'trovao': ('#c87a4a', '#5a3a30', '#8ac8ff', 1, 3),
          'prisma': ('#b888f0', '#5a3a8a', '#ffe0ff', 2, 2), 'vazio': ('#2f5a58', '#142a2c', '#8affd0', 3, 1), 'abismo': ('#1a3a4a', '#0c1c28', '#2fd8f0', 4, 3), 'solar': ('#f8c83a', '#a8641a', '#fffbe0', 0, 2),
          'fera': ('#d8842e', '#4a2414', '#f4ecd0', 5, 1), 'tita': ('#b88a34', '#4a3818', '#5ff0d0', 6, 3), 'rachada': ('#6a1c30', '#2a0c18', '#ff4a6a', 5, 1), 'aureola': ('#fff4d0', '#c8a45a', '#8fd8ff', 0, 2)}
# perfis (distância, metade da largura) da guarda à ponta
LAMINAS = [[(8, 2.6), (22, 3), (30, 2.2), (36, 0)], [(8, 2), (12, 4), (16, 2.2), (21, 4.4), (26, 2), (30, 3), (37, 0)], [(8, 2.4), (14, 1.8), (20, 3.4), (25, 1.6), (30, 2.8), (37, 0)], [(8, 1.6), (16, 2.6), (24, 4.6), (31, 3.6), (36, 0)],
           [(8, 1.4), (20, 1.8), (30, 1.4), (38, 0)], [(8, 3.2), (11, 1.8), (15, 3.6), (18, 2), (22, 3.6), (25, 2), (29, 3.2), (36, 0)], [(8, 3.6), (20, 4.4), (30, 4.8), (34, 2.6), (36, 0)]]
def simbolo(t, n, b, c):
    x = y = 16
    if n == 'casca': t.pol([(16, 4), (24, 12), (22, 24), (16, 28), (10, 24), (8, 12)], b); t.lin([(16, 6), (16, 27)], 1.6, c, liso=True)
    elif n == 'braseiro': chama(t, 16, 17, 1.05)
    elif n == 'geada': [t.lin([(16 + math.cos(rad(a)) * 12, 16 + math.sin(rad(a)) * 12), (16 - math.cos(rad(a)) * 12, 16 - math.sin(rad(a)) * 12)], 2.4, b, liso=True) for a in (0, 60, 120)]
    elif n == 'coral': [t.lin(p, 3, b) for p in ([(16, 28), (16, 14), (11, 6)], [(16, 20), (23, 12), (23, 5)], [(16, 24), (8, 18), (7, 12)])]
    elif n == 'tear': [t.arco(16, 16, r, 0, 360, 1.4, b, liso=True) for r in (5, 9, 13)]; [t.lin([(16 + math.cos(rad(a)) * 13, 16 + math.sin(rad(a)) * 13), (16 - math.cos(rad(a)) * 13, 16 - math.sin(rad(a)) * 13)], 1.2, b, liso=True) for a in (0, 45, 90, 135)]
    elif n == 'ossada': t.elip(16, 13, 9, 8.4, b); t.pol([(11, 18), (21, 18), (20, 27), (12, 27)], b); [t.elip(u, 13, 2.4, 2.8, '#241a20', liso=True) for u in (12.4, 19.6)]
    elif n == 'colmeia': [t.pol([(u + math.cos(rad(a)) * 5, v + math.sin(rad(a)) * 5) for a in range(30, 390, 60)], b) for u, v in ((11, 11), (21, 11), (16, 20))]
    elif n == 'trovao': t.pol([(18, 2), (8, 18), (15, 18), (12, 30), (24, 12), (17, 12)], b)
    elif n == 'prisma': t.pol([(16, 2), (27, 24), (5, 24)], b); t.pol([(16, 9), (21, 20), (11, 20)], c)
    elif n == 'vazio': [t.arco(16, 16, r, a, a + 230, 2.6, b, liso=True) for r, a in ((12, 0), (7.5, 150))]; t.elip(16, 16, 2.4, 2.4, '#ffffff', liso=True)
    elif n == 'abismo': t.elip(16, 16, 13, 7, b); t.elip(16, 16, 4, 6, '#06121a', liso=True)
    elif n == 'solar': t.pol(estrela(16, 16, 14, 7, 10), b); t.elip(16, 16, 6, 6, '#ffe27a')
    elif n == 'fera': t.elip(16, 21, 7, 5.6, b); [t.elip(u, v, 2.8, 3.4, b) for u, v in ((7, 13), (13, 8), (19, 8), (25, 13))]
    elif n == 'tita': sino(t, 16, 16, 1.15, '#f0c060')
    elif n == 'rachada': t.pol([(16, 28), (5, 15), (7, 7), (13, 6), (16, 10), (19, 6), (25, 7), (27, 15)], b); t.lin([(16, 9), (13, 15), (18, 19), (15, 27)], 2, '#240810', liso=True)
    else: t.arco(16, 16, 12, 0, 360, 3, '#ffd98a'); t.pol(estrela(16, 16, 7, 2.6, 4), b)

def formas(g, D):
    u = .7071
    for f, (c, e, b, st, hl) in FORMAS.items():
        def lam(t):
            n = lambda d, w: (4 + d * u - w * u, 28 - d * u - w * u); P = LAMINAS[st]
            t.lin([(3, 29), (8, 24)], 2.6, e); t.elip(3, 29, 2.2, 2.2, b); t.pol([n(d, w) for d, w in P] + [n(d, -w) for d, w in P[::-1]], c)
            t.lin([n(10, 0), n(31, 0)], 1.4, b, liso=True, k=1.1); t.lin([n(7, 5.6), n(8.5, 0), n(7, -5.6)], 2.8, e); t.elip(*n(7.4, 0), 2.4, 2.4, b)
            if f in ('tita', 'rachada', 'aureola'): t.pol(estrela(*n(26, 0), 3.6, 1.2, 4), '#ffffff', liso=True)
        g(f'lamina_forma_{f}', lam, 32)
        def lan(t):
            t.lin([(2, 30), (21, 11)], 2.4, e)
            if hl == 0: t.pol([(31, 1), (27, 13), (21, 13), (19, 5)], c)
            elif hl == 1: [t.pol(p, c) for p in ([(31, 1), (26, 10), (22, 6)], [(27, 15), (22, 14), (22, 10)], [(17, 5), (18, 10), (22, 10)])]; t.elip(21, 11, 3, 3, c)
            elif hl == 2: t.pol([(31, 1), (29, 9), (24, 11), (26, 16), (20, 12), (16, 6), (21, 8), (23, 3)], c)
            else: t.pol([(30, 2), (24, 12), (20, 8)], c); t.arco(20, 12, 7, 200, 430, 3, c)
            t.lin([(23, 9), (28, 4)], 1.4, b, liso=True); t.elip(20, 12, 2.2, 2.2, b); t.lin([(9, 23), (12, 20)], 3, b)
        g(f'lanca_forma_{f}', lan, 32)
        for q in range(4):
            def arc(t):
                t.arco(12, 12, 15, -38 + q * 2, 128 - q * 2, 4, c); pa = [(12 + 15 * math.cos(rad(z)), 12 + 15 * math.sin(rad(z))) for z in (-36, 126)]; md = (sum(z[0] for z in pa) / 2 - q * 2.1, sum(z[1] for z in pa) / 2 - q * 2.1)
                for k, z in enumerate((-8, 22, 68, 98) if st in (1, 5, 2) else (22, 68) if st in (3, 6) else ()): x0, y0 = 12 + 16 * math.cos(rad(z)), 12 + 16 * math.sin(rad(z)); t.pol([(x0 - 2, y0 + 1), (x0 + 3.6 * math.cos(rad(z)), y0 + 3.6 * math.sin(rad(z))), (x0 + 1, y0 - 2)], b if st != 5 else c)
                t.lin([pa[0], md, pa[1]], 1, b, liso=True); t.elip(22.6, 22.6, 3.2, 3.2, b); [t.elip(*z, 2.4, 2.4, e) for z in pa]
                if q: flecha(t, md[0], md[1], md[0] + 17, md[1] + 17, c, b)
            g(f'arco_forma_{f}' + (f'_{q}' if q else ''), arc, 32)
        a = np.zeros((64, 64, 4), np.uint8); r = np.random.default_rng(len(f) * 31 + st)
        def reg(x, y, w, h, m): i, _ = face(m, w / 2, h / 2, 'frente', r); a[y:y + i.shape[0], x:x + i.shape[1]] = i
        tipo = {'casca': 'madeira', 'geada': 'cristal', 'prisma': 'cristal', 'ossada': 'osso', 'fera': 'pelo', 'colmeia': 'quitina', 'coral': 'escama', 'vazio': 'pedra', 'tear': 'pano'}.get(f, 'metal')
        reg(0, 0, 32, 40, Mat(e if f not in ('aureola', 'geada') else e, tipo)); reg(32, 0, 32, 40, Mat('#4a3a34', 'madeira')); reg(0, 40, 32, 8, Mat(c, tipo)); reg(32, 40, 16, 16, Mat(c, tipo)); reg(48, 40, 16, 16, Mat(b, 'brilho')); reg(0, 48, 32, 8, Mat(c, 'metal'))
        z = Tela(32); simbolo(z, f, b, c); z = Image.fromarray(z.contorno().a); d = Image.fromarray(a[:40, :32]); d.paste(z, (0, 4), z); a[:40, :32] = np.asarray(d); Image.fromarray(a).save(f'{D}/baluarte_forma_{f}.png')
        z = Tela(32); z.elip(16, 16, 15, 15, e); simbolo(z, f, b, c); z.contorno().salvar(f"{pasta('gui')}/forma_{f}.png")

def itens():
    D = pasta('item')
    def g(n, f, t=16): x = Tela(t); f(x); x.contorno().salvar(f'{D}/{n}.png')
    # relíquias em 32x32
    def lamina(t):
        espada(t, 3, 29, 30, 2, 5.4, '#c8d0dc'); t.lin([(15, 18), (25, 8)], 1.6, '#ff9a50', liso=True, k=1.1); t.elip(10.4, 21.6, 2.2, 2.2, '#e0503a')
    g('lamina_juramentada', lamina, 32); 
    def lan(t): lanca(t, 2, 30, 30, 2, '#bfe6f6', 1.15); t.lin([(25, 7), (28, 4)], 1.2, '#4fc3f7', liso=True); t.pol([(20, 13), (13, 11), (16, 16), (12, 19), (19, 17)], '#3fa7d6')
    g('lanca_juramentada', lan, 32)
    def arco(k):
        def f(t):
            t.arco(12 , 12, 15, -38 + k * 2, 128 - k * 2, 3.4, '#6a8f4a'); a = (12 + 15 * math.cos(rad(-36)), 12 + 15 * math.sin(rad(-36))); b = (12 + 15 * math.cos(rad(126)), 12 + 15 * math.sin(rad(126))); m = ((a[0] + b[0]) / 2 - k * 2.1, (a[1] + b[1]) / 2 - k * 2.1)
            t.lin([a, m, b], 1, '#f0ead8', liso=True); t.elip(22.6, 22.6, 2.6, 2.6, OURO); t.elip(*a, 2, 2, OURO); t.elip(*b, 2, 2, OURO)
            if k: flecha(t, m[0], m[1], m[0] + 17, m[1] + 17, '#c8ffc8', '#8be08b')
        return f
    g('arco_juramentado', arco(0), 32); [g(f'arco_juramentado_{k}', arco(k), 32) for k in (1, 2, 3)]
    relicas(g, D); formas(g, D)
    g('apito_de_osso', lambda t: (t.lin([(5, 26), (22, 9)], 6.4, '#e8dcc0'), t.elip(24, 7, 4, 4, '#f4ead4'), t.elip(27, 11, 3.4, 3.4, '#e8dcc0'), [t.elip(x, y, 1.5, 1.5, '#4a3424', liso=True) for x, y in ((11, 20), (15, 16), (19, 12))], t.lin([(8, 23), (4, 30)], 1.6, '#c8442a'), t.pol([(2, 27), (7, 28), (4, 32)], '#5ff0d0')))
    carne = lambda c1, c2: lambda t: (t.pol([(5, 18), (9, 7), (20, 4), (28, 11), (26, 21), (15, 28), (7, 26)], c1), t.pol([(10, 18), (13, 11), (20, 9), (24, 13), (22, 19), (15, 23)], c2), t.elip(18, 15, 3, 2.4, '#f4e8d8'))
    g('carne_de_caca', carne('#8a2f34', '#c8585a')); g('file_de_piranha', lambda t: (t.pol([(2, 16), (12, 8), (26, 10), (30, 17), (24, 23), (10, 24)], '#f0b8a0'), [t.lin([(8 + k * 5, 11), (11 + k * 5, 17), (8 + k * 5, 22)], 1.4, '#d8806a', liso=True) for k in range(4)]))
    g('raiz_brava', lambda t: (t.pol([(12, 6), (21, 7), (20, 18), (15, 30), (11, 18)], '#c8965a'), t.lin([(12, 15), (5, 22)], 2, '#a87a44'), t.lin([(19, 16), (26, 24)], 2, '#a87a44'), [t.lin([(16, 7), (x, 1)], 2, '#5f9a3a') for x in (10, 16, 22)]))
    g('chapeu_de_esporo', lambda t: (t.pol([(3, 18), (8, 7), (16, 3), (24, 7), (29, 18)], '#c84a3a'), t.pol([(12, 18), (20, 18), (21, 29), (11, 29)], '#ecdfc0'), [t.elip(x, y, 2, 1.6, '#f8ecd0') for x, y in ((10, 13), (17, 8), (22, 14))]))
    g('asa_de_morcegal', lambda t: (t.pol([(3, 5), (29, 8), (27, 18), (21, 15), (17, 25), (13, 17), (7, 22)], '#7a3040'), t.lin([(3, 5), (29, 8)], 2.6, '#3a2c38'), t.lin([(4, 6), (17, 24)], 1.4, '#3a2c38')))
    g('gelo_doce', lambda t: (t.pol([(16, 2), (27, 10), (25, 24), (14, 30), (5, 22), (6, 9)], '#a8e0f8'), t.pol([(16, 7), (22, 12), (15, 18), (10, 13)], '#e8fbff'), t.lin([(9, 23), (20, 25)], 1.6, '#ffffff', liso=True)))
    tigela = lambda f, c='#a8643a': lambda t: (t.elip(16, 17, 14, 6, '#c88850'), f(t), t.pol([(2, 18), (30, 18), (25, 28), (7, 28)], c), t.lin([(3, 19), (29, 19)], 1.6, '#e0a870', liso=True))
    prato = lambda f: lambda t: (t.elip(16, 23, 15, 6, '#e8ecf0'), t.elip(16, 22, 11, 4, '#b8c0cc'), f(t))
    g('moqueca', tigela(lambda t: (t.elip(16, 17, 12, 4.8, '#e8782e'), t.elip(11, 16, 3.4, 2, '#f4c8b0'), t.elip(20, 17, 3.4, 2, '#f4c8b0'), t.elip(16, 14.6, 1.8, 1.2, '#58a83a')), '#5a3828')); g('churrasco', lambda t: (t.lin([(3, 29), (29, 3)], 1.6, '#d8c8a0'), [t.elip(x, y, 4, 4, c) for x, y, c in ((9, 23, '#8a3a28'), (15, 17, '#5a9a3a'), (20, 12, '#a84a30'), (25, 7, '#d83a3a'))]))
    g('caldo_de_raiz', tigela(lambda t: (t.elip(16, 17, 12, 4.8, '#b8883a'), t.elip(11, 17, 2.4, 1.6, '#f0d8a0'), t.elip(21, 16, 2.4, 1.6, '#8a5a34')))); g('cuscuz', prato(lambda t: (t.pol([(8, 22), (9, 10), (23, 10), (24, 22)], '#f2c83a'), t.elip(16, 10, 7, 3, '#ffe27a'), t.elip(16, 9.6, 2.6, 1.4, '#fffbe8'))))
    g('sorvete', lambda t: (t.pol([(10, 16), (22, 16), (16, 31)], '#d8a060'), t.elip(12.6, 12, 5, 5, '#a8e0f8'), t.elip(19.6, 12, 5, 5, '#f4b8d0'), t.elip(16, 7, 5, 5, '#f8f4e8'), t.elip(16, 2.6, 1.6, 1.6, '#e03a4a'))); g('farofa', tigela(lambda t: (t.elip(16, 16, 12, 5, '#e8c070'), [t.elip(x, y, 1.6, 1.1, '#8a3a28') for x, y in ((9, 15), (15, 18), (21, 15))], t.elip(17, 13.6, 2, 1.2, '#5a9a3a'))))
    g('pao_de_esporo', lambda t: (t.elip(16, 18, 14, 9, '#c8864a'), t.elip(16, 15, 12, 6, '#e0a868'), [t.elip(x, y, 2, 1.4, '#c84a3a') for x, y in ((9, 15), (16, 12.6), (23, 15))])); g('ensopado_de_asa', tigela(lambda t: (t.elip(16, 17, 12, 4.8, '#8a3a4a'), t.pol([(10, 16), (18, 8), (21, 16)], '#4a2434'), t.elip(21, 17, 2, 1.4, '#f08a3a')), '#6a5a8a'))
    g('torta_da_lua', prato(lambda t: (t.pol([(4, 22), (6, 14), (26, 14), (28, 22)], '#d8a058'), t.elip(16, 13.6, 10.4, 4.2, '#ffe8a8'), t.elip(19, 12.8, 5, 2.4, '#d8a058'), [t.elip(x, 13, 1.2, 1, '#ffb03a') for x in (8, 12)])))
    g('banquete', prato(lambda t: (t.elip(16, 16, 9, 6.4, '#b8642e'), t.lin([(23, 13), (29, 8)], 2.6, '#f4ecd8'), t.elip(7, 20, 3, 2.4, '#d83a3a'), t.elip(25, 21, 3, 2.4, '#5a9a3a'), t.elip(13, 13, 3, 1.6, '#e8a868', liso=True), t.pol(estrela(16, 5, 5, 2, 5), '#ffe27a'))))
    g('gororoba', tigela(lambda t: (t.elip(16, 16, 12, 5, '#6a7a3a'), t.elip(11, 14, 2.6, 2.6, '#9aaa4a'), t.elip(20, 15, 2, 2, '#4a5a2a')), '#5a4a3a'))
    g('chave_partida', lambda t: (t.elip(10, 10, 7.4, 7.4, '#c89a4a'), t.elip(10, 10, 3.2, 3.2, '#2a2236', liso=True), t.lin([(15, 15), (27, 27)], 3.6, '#c89a4a'), t.lin([(22, 22), (26, 18)], 3, '#c89a4a'), t.lin([(26, 26), (30, 22)], 3, '#c89a4a'), t.lin([(17, 13), (20, 18), (17, 21)], 1.6, '#b07aff', liso=True)))
    def talisma(c, f): return lambda t: (t.arco(16, 9, 8, 150, 390, 1.8, '#c89a4a'), t.elip(16, 19, 11, 11, '#8a6228'), t.elip(16, 19, 8.4, 8.4, c), f(t))
    g('talisma_costela', talisma('#33463e', lambda t: [t.arco(16, 15 + k * 4, 5.4, 10, 170, 2, '#ecdfc0') for k in range(3)] + [t.lin([(16, 13), (16, 26)], 2, '#ecdfc0')]))
    g('talisma_olho', talisma('#8fb8dc', lambda t: (t.elip(16, 19, 6.6, 4.2, '#f4fcff'), t.elip(16, 19, 2.8, 3.4, '#3a5a9a'), t.elip(16, 19, 1.2, 2, '#0a1020', liso=True))))
    g('talisma_brasa', talisma('#3a2420', lambda t: chama(t, 16, 19, .62)))
    g('talisma_ambar', talisma('#e8a83a', lambda t: (t.elip(16, 21, 2.6, 4, '#5a3010'), t.elip(16, 16, 2, 2, '#5a3010'), [t.lin([(16, y), (16 + s * 5, y + d)], 1.2, '#5a3010', liso=True) for s in (-1, 1) for y, d in ((18, -2), (20, 1), (22, 4))])))
    g('talisma_concha', talisma('#2f6a9a', lambda t: (t.pol([(9, 22), (11, 14), (16, 11), (21, 14), (23, 22), (16, 25)], '#f4d8c0'), [t.lin([(16, 24), (x, 14)], 1.2, '#c88a7a', liso=True) for x in (11, 14, 18, 21)])))
    g('talisma_reflexo', talisma('#2a1f4a', lambda t: (t.pol([(16, 12), (21, 19), (16, 19)], '#e8c8ff'), t.pol([(16, 26), (11, 19), (16, 19)], '#8a5ac8'))))
    g('ferro_cadente', lambda t: (t.pol([(5, 22), (4, 12), (11, 4), (22, 5), (28, 14), (25, 25), (14, 28)], '#3a3f66'), t.pol(estrela(16, 16, 8, 3, 4), '#ffd98a'), t.elip(9, 11, 1.8, 1.8, '#8fb8ff', liso=True), t.elip(23, 21, 1.8, 1.8, '#8fb8ff', liso=True)))
    g('lingote_cadente', lambda t: (t.pol([(3, 20), (12, 9), (29, 9), (29, 14), (20, 26), (3, 26)], '#343a68'), t.pol([(3, 20), (12, 9), (29, 9), (20, 20)], '#5a64a8'), t.pol(estrela(16, 14.6, 5, 1.8, 4), '#ffe9b0', liso=True)))
    g('coroa', lambda t: (t.elip(16, 16, 14, 14, '#e8e0f0'), t.elip(16, 16, 10.4, 10.4, '#8a6fc0'), t.pol([(9, 21), (8, 11), (12, 15), (16, 9), (20, 15), (24, 11), (23, 21)], '#ffe08a')))
    g('corneta_da_fenda', lambda t: (t.pol([(2, 24), (6, 28), (18, 22), (30, 12), (24, 2), (12, 12)], '#c9a868'), t.pol([(22, 3), (30, 13), (27, 15), (19, 5)], '#5ff0d0'), t.lin([(9, 18), (14, 24)], 2, OURO)))
    for n, c in (('furia', '#e0703a'), ('pedra', '#9a8f80')): g('elixir_' + n, lambda t, c=c: (t.elip(16, 20, 10, 9.6, '#c8dce8'), t.elip(16, 21.4, 8, 7, c), t.pol([(12, 5), (20, 5), (20, 13), (12, 13)], '#c8dce8'), t.pol([(12, 1), (20, 1), (20, 6), (12, 6)], '#9a6a42'), t.elip(12, 18, 2, 2, '#ffffff', liso=True)))
    g('unguento', lambda t: (t.pol([(5, 14), (27, 14), (25, 28), (7, 28)], '#8fae7a'), t.pol([(4, 9), (28, 9), (28, 15), (4, 15)], '#c8a878'), t.lin([(16, 18), (16, 26)], 2.6, '#f4ffe8', liso=True), t.lin([(12, 22), (20, 22)], 2.6, '#f4ffe8', liso=True)))
    g('chave_do_avesso', lambda t: (t.arco(10, 10, 8, 0, 360, 3.4, '#5f4f8a'), t.lin([(15, 15), (28, 28)], 3.4, '#5f4f8a'), t.lin([(24, 24), (28, 20)], 3, '#5f4f8a'), t.lin([(20, 20), (23, 17)], 2.6, '#5f4f8a'), t.elip(10, 10, 3, 3, TURQ, liso=True)))
    g('ovo_de_onca_brasa', lambda t: (t.pol([(16, 2), (24, 10), (27, 20), (22, 29), (10, 29), (5, 20), (8, 10)], '#d8842e'), [t.elip(x, y, 2.2, 1.8, '#3a1c14', liso=True) for x, y in ((12, 11), (20, 14), (10, 20), (18, 23), (23, 20))], t.lin([(14, 4), (17, 9), (14, 13)], 1.6, '#ffe27a', liso=True)))
    for n, c in (('casa', '#c99a4a'), ('ferreiro', '#d07a34'), ('torre_mago', '#7a5fd0'), ('feira', '#d05a4a'), ('horta', '#6f9f3a'), ('estalagem', '#3f8f86')): g('planta_' + n, lambda t, c=c: (t.pol([(4, 4), (28, 4), (28, 28), (4, 28)], '#2f5f8f'), t.pol([(8, 16), (16, 8), (24, 16)], c), t.pol([(10, 16), (22, 16), (22, 25), (10, 25)], '#e8f0f8'), t.pol([(14, 19), (18, 19), (18, 25), (14, 25)], c)))
    for nome, a1, a2, a3 in (('veio', '#3a5a6a', '#5ff0d0', '#22343e'), ('cadente', '#3a4278', '#ffd98a', '#20254a')):
        g('elmo_' + nome, lambda t: (t.pol([(4, 27), (4, 13), (9, 5), (23, 5), (28, 13), (28, 27), (21, 27), (21, 18), (11, 18), (11, 27)], a1), t.pol([(16, 0), (20, 9), (16, 16), (12, 9)], a2), t.lin([(5, 14), (27, 14)], 2, a3)))
        g('peitoral_' + nome, lambda t: (t.pol([(1, 3), (10, 3), (13, 8), (19, 8), (22, 3), (31, 3), (31, 13), (25, 14), (25, 29), (7, 29), (7, 14), (1, 13)], a1), t.pol(estrela(16, 17, 7, 2.6, 4), a2), t.lin([(8, 27), (24, 27)], 2, a3)))
        g('calca_' + nome, lambda t: (t.pol([(6, 3), (26, 3), (28, 29), (19, 29), (16, 13), (13, 29), (4, 29)], a1), t.lin([(6, 5), (26, 5)], 3.4, a3), t.pol(estrela(16, 5, 4, 1.6, 4), a2, liso=True), t.lin([(7, 20), (12, 20)], 2, a2, liso=True), t.lin([(20, 20), (25, 20)], 2, a2, liso=True)))
        g('botas_' + nome, lambda t: (t.pol([(3, 6), (12, 6), (12, 20), (13, 27), (1, 27), (3, 18)], a1), t.pol([(20, 6), (29, 6), (29, 18), (31, 27), (19, 27), (20, 20)], a1), t.lin([(3, 11), (12, 11)], 2, a2, liso=True), t.lin([(20, 11), (29, 11)], 2, a2, liso=True)))
    g('dobrao', lambda t: (t.elip(16, 16, 13, 13, '#d8a83e'), t.elip(16, 16, 9, 9, '#b8862a'), sino(t, 16, 16, .75, '#ffe08a', False)))
    g('sonante_bruto', lambda t: (t.pol([(4, 20), (8, 9), (16, 5), (25, 8), (29, 18), (23, 27), (10, 28)], '#8a7a6a'), t.pol([(10, 14), (16, 9), (21, 13), (16, 18)], '#e8b04a'), t.pol([(18, 20), (24, 17), (24, 23), (19, 25)], '#5ff0d0')))
    g('lingote_sonante', lambda t: (t.pol([(3, 20), (12, 9), (29, 9), (29, 14), (20, 26), (3, 26)], '#d8a04a'), t.pol([(3, 20), (12, 9), (29, 9), (20, 20)], '#f0c878'), t.lin([(11, 15), (22, 15)], 2, TURQ, liso=True)))
    g('estilhaco_veio', lambda t: (t.pol([(14, 29), (8, 18), (15, 2), (21, 14)], '#3fd8c0'), t.pol([(18, 29), (18, 18), (25, 10), (27, 20)], '#8ff8e4'), t.lin([(14, 24), (15, 6)], 1.6, '#e8fffa', liso=True)))
    g('essencia_da_fenda', lambda t: (t.elip(16, 17, 11, 11, '#2a2440'), t.arco(16, 17, 8, 20, 250, 3.4, TURQ, liso=True), t.elip(16, 17, 3, 3, '#d8fff4', liso=True), t.elip(7, 6, 2, 2, TURQ, liso=True), t.elip(26, 7, 1.8, 1.8, TURQ, liso=True)))
    g('fragmento_do_sino', lambda t: (t.pol([(6, 27), (4, 14), (11, 4), (20, 3), (17, 11), (24, 13), (20, 20), (28, 28)], '#d8a83e'), t.lin([(20, 4), (17, 11), (23, 13), (20, 20), (27, 27)], 2.4, TURQ, liso=True, k=1.1), t.lin([(8, 22), (18, 24)], 1.8, '#8a6228', liso=True)))
    g('pergaminho', lambda t: (t.pol([(8, 6), (26, 6), (24, 26), (6, 26)], '#ecdcb0'), t.lin([(5, 6), (28, 6)], 4.6, '#d8c08a'), t.lin([(4, 27), (26, 27)], 4.6, '#d8c08a'), t.arco(16, 16, 5, 0, 360, 2, '#3f8f86', liso=True), t.lin([(16, 11), (16, 21)], 1.6, '#3f8f86', liso=True)))
    for n, c, f in (('brasa', '#ff7a2e', lambda t, c: chama(t, 16, 17, .8)), ('mare', '#4fc3f7', lambda t, c: t.pol(gota(16, 19, 5.4), c)), ('penumbra', '#a45fe0', lambda t, c: (t.elip(15, 16, 7, 7, c), t.elip(19, 14, 6, 6, '#4a4658', liso=True))), ('veio', TURQ, lambda t, c: t.pol([(16, 6), (21, 16), (16, 26), (11, 16)], c))):
        g('runa_' + n, lambda t, c=c, f=f: (t.pol([(7, 7), (16, 2), (25, 6), (28, 18), (22, 28), (9, 28), (4, 17)], '#6a6678'), f(t, c)))
    for n, c in (('vida', '#e0404a'), ('mana', '#4f8ff0')): g('elixir_' + n, lambda t, c=c: (t.elip(16, 20, 10, 9.6, '#c8dce8'), t.elip(16, 21.4, 8, 7, c), t.pol([(12, 5), (20, 5), (20, 13), (12, 13)], '#c8dce8'), t.pol([(12, 1), (20, 1), (20, 6), (12, 6)], '#9a6a42'), t.elip(12, 18, 2, 2, '#ffffff', liso=True)))
    g('bussola_dos_reinos', lambda t: (t.elip(16, 16, 14, 14, OURO), t.elip(16, 16, 10.4, 10.4, '#1f3a44'), t.pol([(16, 6), (19, 16), (13, 16)], TURQ), t.pol([(16, 26), (19, 16), (13, 16)], '#e8e0c8'), t.elip(16, 16, 1.8, 1.8, OURO)))
    g('apito_tatuacu', lambda t: (t.pol([(3, 10), (15, 10), (20, 7), (28, 11), (29, 20), (24, 26), (15, 25), (12, 17), (3, 17)], '#a8784a'), t.elip(20.5, 16.5, 4, 4, '#3a2418', liso=True), t.lin([(15, 10), (17, 25)], 2, OURO)))
    g('elmo_sonante', lambda t: (t.pol([(4, 27), (4, 13), (9, 5), (23, 5), (28, 13), (28, 27), (21, 27), (21, 18), (11, 18), (11, 27)], '#d8a04a'), t.lin([(16, 3), (16, 17)], 3, TURQ), t.lin([(5, 14), (27, 14)], 2, '#8a6228')))
    g('peitoral_sonante', lambda t: (t.pol([(2, 5), (10, 3), (13, 8), (19, 8), (22, 3), (30, 5), (30, 14), (25, 14), (25, 29), (7, 29), (7, 14), (2, 14)], '#d8a04a'), t.pol([(16, 12), (20, 17), (16, 23), (12, 17)], TURQ), t.lin([(8, 26), (24, 26)], 2, '#8a6228')))
    g('calca_sonante', lambda t: (t.pol([(6, 3), (26, 3), (28, 29), (19, 29), (16, 13), (13, 29), (4, 29)], '#d8a04a'), t.lin([(6, 5), (26, 5)], 3.4, '#8a6228'), t.elip(16, 5, 2, 2, TURQ, liso=True)))
    g('botas_sonante', lambda t: (t.pol([(3, 6), (12, 6), (12, 20), (13, 27), (1, 27), (3, 18)], '#d8a04a'), t.pol([(20, 6), (29, 6), (29, 18), (31, 27), (19, 27), (20, 20)], '#d8a04a'), t.lin([(3, 11), (12, 11)], 2, TURQ, liso=True), t.lin([(20, 11), (29, 11)], 2, TURQ, liso=True)))
    # textura do baluarte (modelo 3D)
    a = np.zeros((64, 64, 4), np.uint8); r = np.random.default_rng(5)
    def reg(x, y, w, h, m, l='frente'): i, _ = face(m, w / 2, h / 2, l, r); a[y:y + i.shape[0], x:x + i.shape[1]] = i
    reg(0, 0, 32, 40, Mat('#3f6f8f', 'metal')); reg(32, 0, 32, 40, Mat('#6a4a34', 'madeira')); reg(0, 40, 32, 8, Mat(OURO, 'metal')); reg(32, 40, 16, 16, Mat(OURO, 'metal')); reg(48, 40, 16, 16, Mat(TURQ, 'brilho')); reg(0, 48, 32, 8, Mat('#8a6228', 'metal'))
    d = Image.fromarray(a[:40, :32]); q = Tela(32); sino(q, 16, 16, .95); z = Image.fromarray(q.contorno().a); d.paste(z, (0, 4), z); a[:40, :32] = np.asarray(d); Image.fromarray(a).save(f'{D}/baluarte_juramentado.png')

def blocos():
    D = pasta('block'); r = np.random.default_rng(3)
    def base(cor, forca=.1, g=3, n=16):
        k = 1 + (r.random((n, n)) - .5) * forca + (ruido_suave(r, n, n, g) - .5) * forca * 3; k = np.round(k * 12) / 12
        return np.dstack([np.array([[np.clip(rampa(cor, k[y, x]), 0, 255) for x in range(n)] for y in range(n)]).astype(np.uint8), np.full((n, n), 255, np.uint8)])
    def salva(n, a): Image.fromarray(a.astype(np.uint8)).save(f'{D}/{n}.png')
    for n, c in (('minerio_sonante', '#7d7d7d'), ('minerio_sonante_ardosia', '#4c4c52')):
        a = base(c, .16, 4)
        for x, y, w in ((3, 3, 3), (10, 2, 3), (6, 8, 4), (12, 10, 3), (2, 12, 3)):
            for i in range(w):
                for j in range(w - (i in (0, w - 1))): px, py = (x + i) % 16, (y + j) % 16; a[py, px, :3] = np.clip(rampa('#e0a040' if (i + j) % 3 else '#5ff0d0', 1.15 - .18 * (i + j) / 2), 0, 255); a[(py + 1) % 16, px, :3] = np.minimum(a[(py + 1) % 16, px, :3], a[(py + 1) % 16, px, :3] * .8 + 5) if j == w - 1 else a[(py + 1) % 16, px, :3]
        salva(n, a)
    a = base('#d09a44', .06)
    for i in range(16): a[0, i, :3] = a[i, 0, :3] = rampa('#d09a44', 1.25); a[15, i, :3] = a[i, 15, :3] = rampa('#d09a44', .62); a[7, i, :3] = rampa('#d09a44', .72); a[8, i, :3] = rampa('#d09a44', 1.18)
    for x, y in ((3, 3), (12, 3), (3, 12), (12, 12)): a[y, x, :3] = hexa(TURQ)
    salva('bloco_sonante', a)
    a = base('#33424e', .2, 4); n = np.abs(ruido_suave(np.random.default_rng(12), 16, 16, 4) - .5)
    for y in range(16):
        for x in range(16):
            if n[y, x] < .055: a[y, x, :3] = np.clip(rampa(TURQ, 1.1 if n[y, x] < .025 else .7), 0, 255)
    salva('rocha_veio', a)
    t = Tela(32); [t.pol(p, c) for p, c in (([(12, 31), (6, 20), (10, 3), (16, 14), (17, 31)], '#3fd8c0'), ([(16, 31), (17, 13), (22, 7), (25, 18), (21, 31)], '#7ff4e0'), ([(6, 31), (2, 23), (5, 15), (9, 24), (10, 31)], '#2fb8a8'), ([(22, 31), (24, 22), (28, 17), (30, 25), (26, 31)], '#3fd8c0'))]; [t.lin(l, 1.4, '#e8fffa', liso=True) for l in ([(10, 7), (10, 22)], [(21, 11), (20, 24)], [(5, 19), (6, 26)])]; t.contorno((16, 80, 78)).salvar(f'{D}/cristal_veio.png')
    a = base('#2c3a48', .14)
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5); 
            if d < 6.4: a[y, x, :3] = np.clip(rampa(TURQ, 1.35 - d * .13) if d > 1.6 else np.array([10, 40, 44]), 0, 255)
            elif d < 7.4: a[y, x, :3] = np.clip(rampa(OURO, 1 - .2 * (x + y - 15) / 15), 0, 255)
    salva('olho_veio_topo', a)
    a = base('#2c3a48', .14)
    for x in range(16): a[1, x, :3] = rampa(OURO, 1.1); a[2, x, :3] = rampa(OURO, .7); a[14, x, :3] = rampa(OURO, .8)
    for i, x in enumerate((3, 7, 8, 12)):
        for y in range(4, 13): 
            if (y * 3 + i * 5) % 4: a[y, x, :3] = rampa(TURQ, 1.1 - .05 * y)
    salva('olho_veio_lado', a)
    a = base('#3a3444', .12)
    for x in range(16): a[0, x, :3] = rampa(OURO, 1.15); a[1, x, :3] = rampa(OURO, .75)
    t = Tela(16); sino(t, 16, 18, .85); m = t.contorno().a; a[m[..., 3] > 0] = m[m[..., 3] > 0]; salva('altar_sino_lado', a)
    a = base('#3a3444', .12)
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - 7.5, y - 7.5)
            if 5.2 < d < 6.6: a[y, x, :3] = rampa(OURO, 1.1 - .02 * (x + y))
            if d < 3 or 3.8 < d < 4.6 and (x + y) % 3 == 0: a[y, x, :3] = rampa(TURQ, 1.2 - .16 * d)
    salva('altar_sino_topo', a)
    a = base('#2a2e48', .22, 4); q = np.random.default_rng(21); n2 = np.abs(ruido_suave(q, 16, 16, 4) - .5)
    for y in range(16):
        for x in range(16):
            if n2[y, x] < .035: a[y, x, :3] = np.clip(rampa('#ff9a4a', 1.1), 0, 255)
    salva('rocha_cadente', a)
    m = Tela(32); m.pol(estrela(16, 16, 13, 5, 4), '#ffd98a'); m.pol(estrela(16, 16, 7, 3, 4), '#fff4d0', liso=True); [m.elip(x, y, 1.6, 1.6, '#8fb8ff', liso=True) for x, y in ((6, 6), (26, 7), (7, 26), (25, 25))]; m = np.asarray(Image.fromarray(m.a).resize((16, 16), 0)); a = base('#2a2e48', .2, 4); a[m[..., 3] > 0] = m[m[..., 3] > 0]; salva('nucleo_cadente', a)
    a = base('#b8a88a', .08)
    for i in range(16): a[0, i, :3] = a[i, 0, :3] = rampa('#b8a88a', 1.14); a[15, i, :3] = a[i, 15, :3] = rampa('#b8a88a', .66)
    t = Tela(16); t.arco(16, 16, 10, 0, 360, 2.6, '#8a7a5c'); t.pol(estrela(16, 16, 8, 3, 4), '#8a7a5c'); m = t.a; a[m[..., 3] > 0] = m[m[..., 3] > 0]; salva('tijolo_entalhado', a)

def blocos_masmorra():
    D = pasta('block'); r = np.random.default_rng(8)
    def base(cor, forca=.12, g=4):
        k = np.round((1 + (r.random((16, 16)) - .5) * forca + (ruido_suave(r, 16, 16, g) - .5) * forca * 3) * 12) / 12
        return np.dstack([np.array([[np.clip(rampa(cor, k[y, x]), 0, 255) for x in range(16)] for y in range(16)]).astype(np.uint8), np.full((16, 16), 255, np.uint8)])
    def salva(n, a): Image.fromarray(a.astype(np.uint8)).save(f'{D}/{n}.png')
    for e, c in enumerate(('#9a6ae0', '#ff5a4a', '#f2c850')):
        a = base('#2e2a3a')
        for y in range(16):
            for x in range(16):
                d = math.hypot(x - 7.5, y - 7.5); t = math.degrees(math.atan2(y - 7.5, x - 7.5)) % 45
                if 6 < d < 7.3 or d < 1.7 or 2.8 < d < 5.4 and t < 11: a[y, x, :3] = np.clip(rampa(c, 1.25 - d * .05), 0, 255)
        salva(f'selo_{e}', a)
    for n, c in enumerate(('#ff7a5a', '#ffd24a', '#5ff0a0', '#6ab4ff')):
        a = base('#b8863a', .1)
        for x in range(16): a[0, x, :3] = rampa('#b8863a', 1.35); a[12, x, :3] = np.clip(rampa(c, 1.1), 0, 255); a[13, x, :3] = np.clip(rampa(c, .8), 0, 255); a[15, x, :3] = rampa('#b8863a', .55)
        t = Tela(16); t.elip(16, 13, 5.4, 5.4, c); m = t.a; a[m[..., 3] > 0] = m[m[..., 3] > 0]; salva(f'sineta_{n}', a)
    a = base('#33303e', .16)
    for y in range(16):
        for x in range(16):
            if x in (0, 15) or y in (0, 15): a[y, x, :3] = rampa('#8a6a34', 1.1 if x == 0 or y == 0 else .7)
            if x in (4, 11) or y == 8 and (x * 3) % 4: a[y, x, :3] = rampa('#55505f', 1.1 if (x + y) % 3 else .7)
    t = Tela(16); t.elip(16, 13, 4.6, 4.6, '#d8a83e'); t.pol([(14, 14), (18, 14), (20, 23), (12, 23)], '#d8a83e'); t.elip(16, 13, 1.8, 1.8, '#140f1c', liso=True); m = t.a; a[m[..., 3] > 0] = m[m[..., 3] > 0]; salva('porta_trancada', a)
    a = np.zeros((16, 16, 4), np.uint8)
    for y in range(16):
        for x in range(16): k = .8 + .3 * math.sin(x * .8 + y * .5) + (.4 if (x + y) % 8 == 0 else 0); a[y, x] = [*np.clip(rampa('#b07aff', k), 0, 255), 190 if (x + y) % 8 == 0 or x % 5 == 0 else 105]
    salva('barreira_de_eco', a)
    a = base('#8a6228', .1)
    for x in range(16): a[0, x, :3] = rampa('#d8a83e', 1.2); a[1, x, :3] = rampa('#d8a83e', .8)
    salva('ampulheta_base', a)
    a = np.zeros((16, 16, 4), np.uint8)
    for y in range(16):
        for x in range(16): cheio = y > 10 - abs(x - 7.5) * .5 if y > 8 else 3 < y < 7 and abs(x - 7.5) < 7 - (y - 3); a[y, x] = [*np.clip(rampa('#5ff0d0' if cheio else '#cfe8f4', 1.1 if (x * 3 + y) % 5 else .85), 0, 255), 235 if cheio else 90 if x not in (2, 3) else 170]
    salva('ampulheta_vidro', a)
    a = base('#3a3840', .12)
    for x in range(16): a[0, x, :3] = rampa('#6a6874', 1.2); a[15, x, :3] = rampa('#2a2830', .8)
    salva('fogareiro_ferro', a); a = base('#e8702a', .4, 3); salva('fogareiro_brasa', a); a = base('#8a5a2e', .1)
    for x, y in ((4, 5), (10, 4), (7, 10), (12, 11), (3, 12)): a[y:y + 2, x:x + 2, :3] = rampa('#e0b060', 1.1)
    salva('fogareiro_caldo', a)

def soltos():
    D = pasta('entity'); n = 32; y, x = np.mgrid[0:n, 0:n]; d = np.hypot(x - 15.5, y - 15.5) / 15.5; ang = np.arctan2(y - 15.5, x - 15.5)
    def sal(nome, rgb, a, p=D): Image.fromarray(np.dstack([np.clip(rgb, 0, 255), np.clip(a, 0, 255)]).astype(np.uint8)).save(f'{p}/{nome}.png')
    q = lambda v, k=6: np.round(np.clip(v, 0, 1) * k) / k
    b = np.ones((n, n, 3)) * 255
    sal('proj_chama', np.dstack([b[..., 0], 255 - 170 * q(d * 1.1), 210 - 230 * q(d * 1.5)]), 255 * (d + .06 * np.sin(ang * 9 + 1) + .07 * np.sin(ang * 4) + .03 * np.sin(ang * 13) < .78))
    sal('proj_orbe', np.dstack([b[..., 0], 245 - 60 * q(d), 220 - 90 * q(d)]), 255 * q(1.25 - d * 1.25))
    e = np.hypot(x - 15.5, y + 2) / 15.5; e2 = np.hypot(x - 15.5, y + 9) / 15.5
    # crescente: ponta do arco para a frente (v = 1)
    c = (np.hypot(x - 15.5, y - 11) < 15) & (np.hypot(x - 15.5, y - 4.5) > 14.6) & (y > 6); br = q((np.hypot(x - 15.5, y - 4.5) - 14.6) / 6)
    sal('proj_crescente', np.dstack([150 + 105 * br] * 3), 255 * c * (.55 + .45 * br))
    f = (np.abs(x - 15.5) < (1.4 + (31 - y) * .13) * (y > 3)) & (y < 30); sal('proj_ferrao', np.dstack([170 + 85 * (y / 31)] * 3), 255 * f)
    f = (np.abs(x - 15.5) < 1.2) | ((y > 24) & (np.abs(x - 15.5) < (31 - y) * .7)) | ((y < 8) & (np.abs(x - 15.5) < 4.5) & ((x + y) % 2 == 0)); sal('proj_flecha', np.dstack([200 + 55 * (y / 31)] * 3), 255 * f)
    r2 = np.random.default_rng(4); tr = (np.minimum(np.abs(x - 15.5), np.abs(y - 15.5)) < 1) | (np.abs(np.abs(x - 15.5) - np.abs(y - 15.5)) < 1.2) | (np.abs(d * 15.5 % 5 - 2.5) < .7); sal('proj_teia', np.dstack([b[..., 0]] * 3), 235 * (tr & (d < .95)))
    raio = np.maximum(np.clip(1 - np.abs(x - 15.5) / 3 - np.abs(y - 15.5) / 16, 0, 1), np.clip(1 - np.abs(y - 15.5) / 3 - np.abs(x - 15.5) / 16, 0, 1)); sal('proj_cometa', np.dstack([b[..., 0], 250 - 30 * d, 235 - 90 * d]), 255 * q(np.maximum(raio * 1.6, 1.1 - d * 2)))
    H, W = 64, 48; y, x = np.mgrid[0:H, 0:W]; u, v = (x - 23.5) / 23.5, (y - 31.5) / 31.5; r = np.random.default_rng(8); z = ruido_suave(r, H, W, 6) - .5
    larg = .72 * np.sqrt(np.clip(1 - v ** 2, 0, 1)) + z * .34; k = np.abs(u + np.sin(v * 5) * .12) / np.maximum(larg, .03); a = np.where(k < 1, 255, np.where(k < 1.25, 120, 0)) * (np.abs(v) < .97)
    esp = np.sin(np.hypot(u * 1.6, v) * 14 - np.arctan2(v, u * 1.6) * 2); t = np.clip((k - .45) / .55, 0, 1); t = np.round(t * 6) / 6
    rgb = np.dstack([18 + t * 90 + (esp > .55) * 20, 14 + t * 230 + (esp > .55) * 60, 40 + t * 180 + (esp > .55) * 66]); sal('fenda', rgb, a)
    P = pasta('particle'); n = 16; y, x = np.mgrid[0:n, 0:n]; d = np.hypot(x - 7.5, y - 7.5) / 8; cr = np.minimum(np.abs(x - 7.5), np.abs(y - 7.5)) / 8
    sal('brilho', np.ones((n, n, 3)) * 255, 255 * q(np.clip(1.15 - d * 1.6, 0, 1) + (cr < .08) * np.clip(1 - d, 0, 1) * .7, 5), P)
    for i in range(4):
        t = Tela(16); [t.lin(l, 3, '#ffffff', liso=True) for l in ([[(8, 4), (8, 28)], [(8, 6), (24, 14), (8, 20)]], [[(16, 3), (16, 29)], [(6, 10), (26, 22)]], [[(6, 28), (16, 4), (26, 28)], [(10, 20), (22, 20)]], [[(8, 4), (24, 28)], [(24, 4), (8, 28)], [(16, 8), (16, 24)]])[i]]; t.salvar(f'{P}/runa_{i}.png')
    # armadura vestida (64x32)
    M = pasta('models/armor')
    for conj, c1, c2, TQ in (('sonante', '#d8a04a', '#8a6228', TURQ), ('veio', '#3a5a6a', '#22343e', TURQ), ('cadente', '#3a4278', '#20254a', '#ffd98a')):
     ou, es = Mat(c1, 'metal'), Mat(c2, 'metal')
     for c in (1, 2):
         a = np.zeros((32, 64, 4), np.uint8); r = np.random.default_rng(c)
         def cx(u, v, w, h, d, m, corta=lambda l, i: None):
             for l, (X, Y, W, HH) in dict(cima=(u + d, v, w, d), baixo=(u + d + w, v, w, d), dir=(u, v + d, d, h), frente=(u + d, v + d, w, h), esq=(u + d + w, v + d, d, h), costas=(u + 2 * d + w, v + d, w, h)).items():
                 i, _ = face(m, W / 2, HH / 2, l, r); i = i[:HH, :W]; corta(l, i); a[Y:Y + i.shape[0], X:X + i.shape[1]] = i
         def elmo(l, i):
             if l == 'frente': i[3:, 1:7] = 0; i[:3, 3:5] = [*hexa(TQ), 255]; i[3:5, 3:5] = [*hexa(c2), 255]
             if l == 'baixo': i[:] = 0
             if l in ('dir', 'esq'): i[4, :] = [*hexa(c2), 255]
         def peito(l, i):
             if l == 'frente': i[3:6, 3:5] = [*hexa(TQ), 255]; i[2, 1:7] = [*hexa(c2), 255]; i[8, :] = [*hexa(c2), 255]; i[10:, 2:6] = 0
             if l in ('cima', 'baixo'): i[:] = i if l == 'cima' else 0
         def braco(l, i):
             if l not in ('cima', 'baixo'): i[5:] = 0; i[4] = [*hexa(c2), 255]
             if l == 'baixo': i[:] = 0
         def bota(l, i):
             if l not in ('cima', 'baixo'): i[:6] = 0; i[6] = [*hexa(TQ), 255]
             if l == 'cima': i[:] = 0
         def perna(l, i):
             if l not in ('cima', 'baixo'): i[8:] = 0; i[5, :] = [*hexa(c2), 255]
         if c == 1: cx(0, 0, 8, 8, 8, ou, elmo); cx(16, 16, 8, 12, 4, ou, peito); cx(40, 16, 4, 12, 4, ou, braco); cx(0, 16, 4, 12, 4, ou, bota)
         else: cx(0, 16, 4, 12, 4, ou, perna); cx(16, 16, 8, 12, 4, es, lambda l, i: i.__setitem__(slice(0, 7), 0) if l not in ('cima', 'baixo') else None)
         Image.fromarray(a).save(f'{M}/{conj}_layer_{c}.png')
    E = pasta('mob_effect')
    for n, f in (('atordoado', lambda t: (t.pol(estrela(16, 16, 14, 6, 5), '#f2d35b'))), ('enraizado', lambda t: (t.lin([(16, 30), (14, 18), (6, 8)], 4, '#6b8e3a'), t.lin([(15, 20), (25, 6)], 4, '#6b8e3a'))), ('furia', lambda t: chama(t, 16, 17, 1.2))): t = Tela(18); f(t); t.contorno().salvar(f'{E}/{n}.png')
    # ícone do mod
    t = Tela(128); i = np.zeros((128, 128, 4), np.uint8); yy, xx = np.mgrid[0:128, 0:128]; i[..., 0] = 14 + yy * .1; i[..., 1] = 24 + yy * .35; i[..., 2] = 44 + yy * .3; i[..., 3] = 255
    r = np.random.default_rng(1); 
    for _ in range(60): a, b = r.integers(0, 128, 2); i[a, b, :3] = 200
    t.a = i; t.elip(16, 16, 13, 13, '#1f5a5a', liso=True, k=.8); t.elip(16, 16, 11.4, 11.4, '#14323c', liso=True); sino(t, 16, 16.5, 1.15); t.salvar(f'{A}/icon.png')

if __name__ == '__main__': print(icones(), 'ícones'); itens(); blocos(); blocos_masmorra(); soltos()
