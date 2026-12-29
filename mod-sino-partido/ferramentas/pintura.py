"""Pintura procedural de pixel art e empacotamento de UV para os modelos do mod."""
import colorsys, json, math, zlib
import numpy as np
from PIL import Image

S = 2  # texels por unidade de modelo

def hexa(c): return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))

def rampa(c, k):
    """Escurece puxando para o roxo e clareia puxando para o amarelo, como pixel art feita à mão."""
    r, g, b = [x / 255 for x in (hexa(c) if isinstance(c, str) else c)]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    alvo = 0.72 if k < 1 else 0.13
    d = ((alvo - h + 0.5) % 1) - 0.5
    h = (h + d * min(0.16, abs(1 - k) * 0.22)) % 1
    s = min(1, max(0, s * (1 + (1 - k) * 0.35)))
    v = min(1, v * k)
    return np.array(colorsys.hsv_to_rgb(h, s, v)) * 255

class Mat:
    def __init__(s, cor, tipo='liso', ruido=.06, cor2=None, emite=False, alfa=255, passo=None):
        s.cor, s.tipo, s.ruido, s.cor2, s.emite, s.alfa, s.passo = cor, tipo, ruido, cor2, emite, alfa, passo

LUZ = dict(cima=1.16, frente=1.0, costas=.86, dir=.9, esq=.94, baixo=.62)

def ruido_suave(rng, h, w, g):
    a = rng.random((max(2, h // g + 2), max(2, w // g + 2)))
    ys, xs = np.mgrid[0:h, 0:w] / g
    y0, x0 = ys.astype(int), xs.astype(int); fy, fx = ys - y0, xs - x0
    y1, x1 = np.minimum(y0 + 1, a.shape[0] - 1), np.minimum(x0 + 1, a.shape[1] - 1); y0 = np.minimum(y0, a.shape[0] - 1); x0 = np.minimum(x0, a.shape[1] - 1)
    return (a[y0, x0] * (1 - fx) + a[y0, x1] * fx) * (1 - fy) + (a[y1, x0] * (1 - fx) + a[y1, x1] * fx) * fy

def face(m, w, h, lado, rng):
    W, H = max(1, round(w * S)), max(1, round(h * S))
    y, x = np.mgrid[0:H, 0:W]
    k = np.full((H, W), LUZ[lado]) * (1.07 - .2 * (y / max(1, H - 1)) if lado not in ('cima', 'baixo') else 1)
    k = k + (rng.random((H, W)) - .5) * 2 * m.ruido + (ruido_suave(rng, H, W, 5) - .5) * m.ruido * 2.2
    c2 = np.zeros((H, W), bool)
    t = m.tipo
    if t == 'pelo':
        col = ruido_suave(rng, H, W, 2) * .5 + np.repeat(rng.random((1, W)), H, 0) * .5
        k += (col - .5) * .34; k -= ((y + (np.repeat(rng.integers(0, 5, (1, W)), H, 0))) % 6 == 0) * .12
    elif t == 'escama':
        p = m.passo or 4; lin = y // p; dx = (x + (lin % 2) * (p // 2)) % p; dy = y % p
        k += np.where(dy == p - 1, -.26, 0) + np.where((dx == 0) & (dy > 0), -.14, 0) + np.where((dy == 0) & (dx == p // 2), .22, 0) + np.where((dy == 1) & (dx == p // 2), .1, 0)
        k += (np.sin(lin * 1.7) * .05)
    elif t == 'metal':
        k += np.cos((x / max(1, W - 1) - .3) * 3.1) * .16 - .02
        for a, b in ((1, 1), (1, W - 2), (H - 2, 1), (H - 2, W - 2)):
            if H > 6 and W > 6: k[a, b] += .4
        if H > 9: k[H // 2] -= .16; k[H // 2 + 1 if H // 2 + 1 < H else H // 2] += .12
        k += (rng.random((H, W)) > .965) * -.22
    elif t == 'pano':
        k += np.sin(x * .9 + rng.random() * 6 + np.sin(y * .25)) * .1 * min(1, H / 8) + ((x + y) % 2) * .025
        if m.cor2 and H > 5: c2 = y >= H - 2
    elif t == 'osso':
        k += (ruido_suave(rng, H, W, 3) - .5) * .25; k -= (rng.random((H, W)) > .95) * .3
    elif t == 'cristal':
        f = ((x + y * .6) // 4 + (x * .5 - y) // 5); k += (np.modf(np.sin(f * 12.9) * 43.7)[0]) * .3; k += ((x + y) % 7 == 0) * .24
    elif t == 'pedra':
        k += (ruido_suave(rng, H, W, 4) - .5) * .5; k -= (np.abs(ruido_suave(rng, H, W, 6) - .5) < .025) * .35
    elif t == 'madeira':
        k += np.sin(x * 1.6 + ruido_suave(rng, H, W, 5) * 4) * .1
    elif t == 'pena':
        p = m.passo or 5; lin = y // p; dx = (x + (lin % 2) * 2) % 4; dy = y % p
        k += np.where(dy == p - 1, -.24, 0) + np.where(dx == 0, -.12, 0) + np.where((dx == 2) & (dy < 2), .16, 0)
        if m.cor2: c2 = y > H * .62
    elif t == 'quitina':
        k += np.exp(-((x / W - .3) ** 2 + (y / H - .25) ** 2) * 9) * .45 - .06
        if m.cor2: c2 = ((y + (np.abs(x - W / 2) * .3).astype(int)) // (m.passo or 5)) % 2 == 1
    elif t == 'listra':
        c2 = (y // (m.passo or 3)) % 2 == 1
    elif t == 'membrana':
        k += np.sin(x * .55 + y * .3) * .09 + (np.abs(((x * .8 + y * .5) % 11) - 5) < .6) * -.2
    elif t == 'brilho':
        d = np.sqrt(((x - (W - 1) / 2) / max(1, W / 2)) ** 2 + ((y - (H - 1) / 2) / max(1, H / 2)) ** 2); k = 1.35 - d * .35 + (rng.random((H, W)) - .5) * .12
    elif t == 'veia':  # superfície escura com rachaduras luminosas
        n = np.abs(ruido_suave(rng, H, W, 5) - .5); k += (ruido_suave(rng, H, W, 3) - .5) * .3; c2 = n < .045
    if t not in ('brilho', 'membrana') and H > 2 and W > 2:
        k[0] += .13; k[-1] -= .16; k[:, 0] += .03; k[:, -1] -= .1
    k = np.round(k * 11) / 11
    o = np.zeros((H, W, 4), np.uint8); e = np.zeros((H, W, 4), np.uint8); cache = {}
    for a in range(H):
        for b in range(W):
            c = m.cor2 if c2[a, b] and m.cor2 else m.cor
            q = (c, round(float(k[a, b]), 2))
            if q not in cache: cache[q] = np.clip(rampa(c, max(.12, q[1])), 0, 255).astype(np.uint8)
            o[a, b, :3] = cache[q]; o[a, b, 3] = m.alfa
            if m.emite or (t == 'veia' and c2[a, b]): e[a, b] = o[a, b]
    return o, e

class Modelo:
    def __init__(s, nome, tam=64):
        s.nome, s.tam, s.partes, s.cubos = nome, tam, {}, []

    def p(s, nome, pai=None, piv=(0, 0, 0), rot=(0, 0, 0)):
        s.partes[nome] = dict(pai=pai, piv=list(piv), rot=[math.radians(a) for a in rot], cubos=[]); return s

    def c(s, parte, x, y, z, w, h, d, mat, inf=0, **det):
        """Cubo. det: frente/costas/dir/esq/cima/baixo = função(img, emi) para detalhes."""
        s.cubos.append(dict(parte=parte, o=[x, y, z], t=[w, h, d], mat=mat, inf=inf, det=det)); return s

    def salvar(s, pasta_geo, pasta_tex, mapa=None, so_textura=None):
        cu = s.cubos
        T = s.tam
        ordem = sorted(range(len(cu)), key=lambda i: -(math.ceil(cu[i]['t'][2]) + math.ceil(cu[i]['t'][1])))
        while True:
            X = Y = linha = 0; ok = True
            for i in ordem:
                w, h, d = [max(1, math.ceil(q)) for q in cu[i]['t']]
                bw, bh = 2 * (w + d), d + h
                if X + bw > T: X, Y, linha = 0, Y + linha, 0
                if Y + bh > T or bw > T: ok = False; break
                cu[i]['uv'] = [X, Y]; X += bw; linha = max(linha, bh)
            if ok: break
            T *= 2
        tex = np.zeros((T * S, T * S, 4), np.uint8); emi = np.zeros_like(tex)
        for i, q in enumerate(cu):
            m = mapa(q['mat']) if mapa else q['mat']
            if m is None: continue
            w, h, d = q['t']; cw, ch, cd = [max(1, math.ceil(a)) for a in (w, h, d)]; u, v = q['uv']
            reg = dict(cima=(u + d, v, w, d), baixo=(u + d + w, v, w, d), dir=(u, v + d, d, h), frente=(u + d, v + d, w, h), esq=(u + d + w, v + d, d, h), costas=(u + 2 * d + w, v + d, w, h))
            for lado, (a, b, fw, fh) in reg.items():
                rng = np.random.default_rng(zlib.crc32(f'{s.nome}{i}{lado}'.encode()))
                img, em = face(m, fw, fh, lado, rng)
                f = q['det'].get(lado)
                if f: f(img, em)
                ax, ay = round(a * S), round(b * S); H, W = img.shape[:2]; H = min(H, tex.shape[0] - ay); W = min(W, tex.shape[1] - ax)
                tex[ay:ay + H, ax:ax + W] = img[:H, :W]; emi[ay:ay + H, ax:ax + W] = em[:H, :W]
        nome = so_textura or s.nome
        Image.fromarray(tex).save(f'{pasta_tex}/{nome}.png')
        tem = emi[..., 3].any()
        if tem: Image.fromarray(emi).save(f'{pasta_tex}/{nome}_brilho.png')
        if not so_textura or not mapa:
            g = dict(tam=T, partes=[dict(nome=n, pai=v['pai'], piv=v['piv'], rot=v['rot'], cubos=[dict(o=q['o'], t=q['t'], uv=q['uv'], inf=q['inf']) for q in cu if q['parte'] == n]) for n, v in s.partes.items()])
            json.dump(g, open(f'{pasta_geo}/{s.nome}.json', 'w'), separators=(',', ':'))
        return tem

# ---------------------------------------------------------------- pincéis para detalhes de rosto
def px(img, em, x, y, w, h, cor, brilha=False, k=1):
    c = np.clip(rampa(cor, k), 0, 255); H, W = img.shape[:2]; x, y = int(x), int(y)
    img[max(0, y):max(0, min(H, y + h)), max(0, x):max(0, min(W, x + w))] = [*c, 255]
    if brilha: em[max(0, y):max(0, min(H, y + h)), max(0, x):max(0, min(W, x + w))] = [*c, 255]
