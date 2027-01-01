"""Lê o cenário do cena.json (os mesmos comandos do jogo) e devolve faces prontas: vértices, uv no atlas e luz já calculada como o Minecraft faz.
Só numpy e PIL: não depende do Blender."""
import json, math, random, re, zipfile
from pathlib import Path
import numpy as np
from PIL import Image
JAR = Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar'
Z = zipfile.ZipFile(JAR); X0, Y0, Z0, NX, NY, NZ = -72, -64, -72, 145, 90, 145
VAZIO = {'air', 'light', 'cave_air', 'barrier', 'structure_void'}
le = lambda p: json.loads(Z.read(f'assets/minecraft/{p}.json'))
PADRAO = dict(facing='north', half='bottom', open='false', hinge='left', powered='false', axis='y', type='bottom', shape='straight', lit='false', waterlogged='false', part='foot', occupied='false', hanging='false', snowy='false', level='0', age='0', layers='1', face='wall', attached='false', persistent='false', distance='7', candles='1', bites='0', rotation='0', berries='false', tilt='none', flower_amount='4', has_book='false', extended='false', north='false', south='false', east='false', west='false', up='true', down='false')
CONECTA = re.compile(r'(_fence|_wall|glass_pane|iron_bars)$')
def estado(txt):
    m = re.match(r'(?:minecraft:)?([a-z_0-9]+)(?:\[(.*?)\])?', txt); p = dict(k.split('=') for k in (m[2] or '').split(',') if '=' in k)
    if m[1].endswith('_door') and 'half' not in p: p['half'] = 'lower'
    return m[1], tuple(sorted(p.items()))

class Mundo:
    def __init__(s, cmds):
        s.nomes = [('air', ())]; s.num = {s.nomes[0]: 0}; s.g = np.zeros((NX, NY, NZ), np.int32); s.r = random.Random(1)
        X1, Z1 = X0 + NX - 1, Z0 + NZ - 1; s.poe(X0, -64, Z0, X1, -64, Z1, 'bedrock'); s.poe(X0, -63, Z0, X1, -62, Z1, 'dirt'); s.poe(X0, -61, Z0, X1, -61, Z1, 'grass_block')
        for c in cmds: s.comando(c)
    def id(s, txt):
        e = estado(txt) if isinstance(txt, str) else txt
        if e not in s.num: s.num[e] = len(s.nomes); s.nomes.append(e)
        return s.num[e]
    def poe(s, x0, y0, z0, x1, y1, z1, b, modo='', filtro=None):
        a = [max(0, min(p, q) - o) for p, q, o in ((x0, x1, X0), (y0, y1, Y0), (z0, z1, Z0))]; z = [min(n, max(p, q) - o + 1) for p, q, o, n in ((x0, x1, X0, NX), (y0, y1, Y0, NY), (z0, z1, Z0, NZ))]
        v = s.g[a[0]:z[0], a[1]:z[1], a[2]:z[2]]; i = s.id(b)
        if not v.size: return
        if modo == 'replace' and filtro: f = filtro.replace('minecraft:', ''); v[np.isin(v, [k for k, n in enumerate(s.nomes) if n[0] == f])] = i
        elif modo == 'keep': v[v == 0] = i
        elif modo in ('hollow', 'outline'):
            d = v[1:-1, 1:-1, 1:-1].copy(); v[...] = i; v[1:-1, 1:-1, 1:-1] = 0 if modo == 'hollow' else d
        else: v[...] = i
    def comando(s, c):
        p = c.split()
        if p[0] == 'fill': n = list(map(int, p[1:7])); s.poe(*n, p[7], p[8] if len(p) > 8 else '', p[9] if len(p) > 9 else None)
        elif p[0] == 'setblock': x, y, z = map(int, p[1:4]); s.poe(x, y, z, x, y, z, p[4])
        elif p[0] == 'place' and p[1] == 'feature': s.arvore(p[2], *map(int, p[3:6]))
        elif p[:3] == ['execute', 'if', 'block'] and 'setblock' in p:          # execute if block x y z A [if block ...] run setblock ...
            i = 1
            while p[i] == 'if':
                v = tuple(int(a) - o for a, o in zip(p[i + 2:i + 5], (X0, Y0, Z0)))
                if not (0 <= v[0] < NX and 0 <= v[1] < NY and 0 <= v[2] < NZ) or s.nomes[s.g[v]][0] != p[i + 5].split('[')[0]: return
                i += 6
            s.comando(' '.join(p[i + 1:]))
        elif p[0] == 'execute' and 'over motion_blocking' in c and 'feature' in p:
            x, z = int(p[2]), int(p[4]); col = s.g[x - X0, :, z - Z0]; k = np.nonzero(col)[0]
            if len(k) and s.nomes[col[k[-1]]][0] == 'grass_block': s.arvore(p[p.index('feature') + 1], x, k[-1] + Y0 + 1, z)
    def arvore(s, tipo, x, y, z):
        t = tipo.replace('minecraft:', ''); r = s.r; cer = 'cherry' in t; m = 'cherry' if cer else next((k for k in ('birch', 'spruce', 'dark_oak', 'acacia', 'jungle') if k in t), 'oak'); h = r.randint(6, 8) if cer else r.randint(5, 6) + (m == 'birch')
        fol = f'{m}_leaves[persistent=true]'; bola = lambda cx, cy, cz, rr, ry: [s.poe(a, b, c, a, b, c, fol, 'keep') for a in range(cx - rr, cx + rr + 1) for b in range(cy - ry, cy + ry + 1) for c in range(cz - rr, cz + rr + 1) if ((a - cx) / (rr + .3)) ** 2 + ((b - cy) / (ry + .4)) ** 2 + ((c - cz) / (rr + .3)) ** 2 + r.random() * .22 < 1.05]
        s.poe(x, y, z, x, y + h - 2, z, f'{m}_log')
        if cer:
            d = r.choice(((1, 0), (0, 1), (-1, 0), (0, -1)))
            for k in range(1, 4): s.poe(x + d[0] * k, y + h - 4, z + d[1] * k, x + d[0] * k, y + h - 4, z + d[1] * k, f"cherry_log[axis={'x' if d[0] else 'z'}]")
            bola(x + d[0] * 3, y + h - 2, z + d[1] * 3, 4, 2); bola(x - d[0], y + h - 1, z - d[1], 4, 2)
        elif m == 'spruce':
            for k in range(h + 2): bola(x, y + 2 + k, z, max(0, 2 - k // 3 - (k % 2)), 0)
        else: bola(x, y + h - 2, z, 2, 2)

# ---------- modelos dos blocos
class Modelos:
    def __init__(s): s.cache = {}; s.tex = {}; s.fila = []; s.lado = 64
    def textura(s, n):
        n = n.replace('minecraft:', '')
        if n not in s.tex:
            im = Image.open(Z.open(f'assets/minecraft/textures/{n}.png')).convert('RGBA'); w = im.width; s.fila.append(im.crop((0, 0, w, w)).resize((16, 16), 0) if w != 16 else im.crop((0, 0, 16, 16))); s.tex[n] = len(s.fila) - 1
        return s.tex[n]
    def opaca(s, i): return np.array(s.fila[i])[..., 3].min() > 250
    def translucida(s, i): a = np.array(s.fila[i])[..., 3]; return bool(((a > 20) & (a < 235)).mean() > .3)
    def atlas(s):
        n = s.lado; im = Image.new('RGBA', (n * 16, n * 16))
        for k, t in enumerate(s.fila): im.paste(t, (k % n * 16, k // n * 16))
        return im
    def modelo(s, n):
        n = n.replace('minecraft:', ''); m = le(f'models/{n}'); tx = {}; el = m.get('elements'); ao = m.get('ambientocclusion', True); tx.update(m.get('textures', {}))
        while 'parent' in m and not m['parent'].startswith('builtin'):
            m = le('models/' + m['parent'].replace('minecraft:', '')); el = el or m.get('elements'); tx = {**m.get('textures', {}), **tx}
        def acha(t):
            for _ in range(9):
                if not isinstance(t, str): t = t.get('sprite', '')
                if not t.startswith('#'): return t
                t = tx.get(t[1:], '#missing')
            return None
        return el or [], acha
    def variantes(s, nome, props):
        try: b = le(f'blockstates/{nome}')
        except KeyError: return []
        p = {**PADRAO, **(dict.fromkeys(('north', 'south', 'east', 'west', 'up', 'down'), 'true') if nome in ('red_mushroom_block', 'brown_mushroom_block', 'mushroom_stem') else {}), **dict(props)}; bate = lambda c: all(p.get(k, 'false') in str(v).split('|') for k, v in c.items()); r = []
        if 'variants' in b:
            for k, v in b['variants'].items():
                if bate(dict(q.split('=') for q in k.split(',') if '=' in q)): r.append(v[0] if isinstance(v, list) else v); break
            else: v = next(iter(b['variants'].values())); r.append(v[0] if isinstance(v, list) else v)
        else:
            for q in b['multipart']:
                w = q.get('when', {}); ok = any(bate(x) for x in w['OR']) if 'OR' in w else all(bate(x) for x in w['AND']) if 'AND' in w else bate(w)
                if ok: a = q['apply']; r.append(a[0] if isinstance(a, list) else a)
        return r
    def faces(s, nome, props):
        """[(4 cantos em blocos, 4 uv 0..1, índice da textura, normal, lado que esconde ou None, tinta?)]"""
        ch = (nome, props)
        if ch in s.cache: return s.cache[ch]
        out = []
        for v in s.variantes(nome, props):
            el, acha = s.modelo(v['model']); rx, ry = v.get('x', 0), v.get('y', 0)
            for e in el:
                a, b = np.array(e['from'], float), np.array(e['to'], float); C = lambda x, y, z: np.array((b[0] if x else a[0], b[1] if y else a[1], b[2] if z else a[2]))
                Q = dict(down=((0, 0, 1), (0, 0, 0), (1, 0, 0), (1, 0, 1)), up=((0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)), north=((1, 1, 0), (1, 0, 0), (0, 0, 0), (0, 1, 0)), south=((0, 1, 1), (0, 0, 1), (1, 0, 1), (1, 1, 1)), west=((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1)), east=((1, 1, 1), (1, 0, 1), (1, 0, 0), (1, 1, 0)))
                N = dict(down=(0, -1, 0), up=(0, 1, 0), north=(0, 0, -1), south=(0, 0, 1), west=(-1, 0, 0), east=(1, 0, 0))
                U = dict(down=(a[0], 16 - b[2], b[0], 16 - a[2]), up=(a[0], a[2], b[0], b[2]), north=(16 - b[0], 16 - b[1], 16 - a[0], 16 - a[1]), south=(a[0], 16 - b[1], b[0], 16 - a[1]), west=(a[2], 16 - b[1], b[2], 16 - a[1]), east=(16 - b[2], 16 - b[1], 16 - a[2], 16 - a[1]))
                for f, d in e.get('faces', {}).items():
                    t = acha(d['texture'])
                    if not t or t == '#missing': continue
                    u0, v0, u1, v1 = d.get('uv', U[f]); uv = [(u0, v0), (u0, v1), (u1, v1), (u1, v0)]; k = d.get('rotation', 0) // 90; uv = uv[k:] + uv[:k]
                    q = np.array([C(*c) for c in Q[f]]); n = np.array(N[f], float)
                    if 'rotation' in e:
                        g = e['rotation']; o = np.array(g['origin'], float); an = math.radians(g['angle']); c_, s_ = math.cos(an), math.sin(an); M = dict(x=[[1, 0, 0], [0, c_, -s_], [0, s_, c_]], y=[[c_, 0, s_], [0, 1, 0], [-s_, 0, c_]], z=[[c_, -s_, 0], [s_, c_, 0], [0, 0, 1]])[g['axis']]; M = np.array(M); q = q - o
                        if g.get('rescale'): e_ = np.full(3, 1 / math.cos(an)); e_['xyz'.index(g['axis'])] = 1; q = (q @ M.T) * e_ + o
                        else: q = q @ M.T + o
                        n = M @ n
                    cu = d.get('cullface'); cn = np.array(N[cu], float) if cu in N else None
                    for ang, M in ((rx, lambda c, s_: np.array([[1, 0, 0], [0, c, s_], [0, -s_, c]])), (ry, lambda c, s_: np.array([[c, 0, -s_], [0, 1, 0], [s_, 0, c]]))):
                        if ang: R = M(round(math.cos(math.radians(ang))), round(math.sin(math.radians(ang)))); q = (q - 8) @ R.T + 8; n = R @ n; cn = None if cn is None else R @ cn
                    out.append((q / 16, [(x / 16, y / 16) for x, y in uv], s.textura(t), n, None if cn is None else tuple(int(round(x)) for x in cn), 'tintindex' in d))
        s.cache[ch] = out; return out

LUZES = dict(lantern=15, torch=14, wall_torch=14, light=15, glowstone=15, campfire=15, sea_lantern=15, shroomlight=15, soul_lantern=10, soul_torch=10, jack_o_lantern=15, lava=15, ochre_froglight=15, pearlescent_froglight=15, verdant_froglight=15, end_rod=14, redstone_lamp=0, fire=15, candle=6, crying_obsidian=10, magma_block=3)
PINTA = {}; VARIA = 0
TINTA = dict(folha=(.47, .67, .28), grama=(.57, .74, .35), birch=(.50, .65, .33), spruce=(.38, .60, .38), agua=(.25, .46, .89))
def espalha(l, livre):
    for _ in range(15):
        n = l.copy()
        for ax in range(3):
            for d in (1, -1):
                m = np.roll(l, d, ax); i = [slice(None)] * 3; i[ax] = 0 if d == 1 else -1; m[tuple(i)] = 0; n = np.maximum(n, m - 1)
        n[~livre] = l[~livre]
        if (n == l).all(): break
        l = n
    return l

def rebate(O, sol):
    """a luz do sol que bate num bloco clareia o ar em volta: acha onde o sol chega (olhando na direção dele) e espalha"""
    P = np.pad(O, 1); enc = ~O & (P[1:-1, :-2, 1:-1] | P[2:, 1:-1, 1:-1] | P[:-2, 1:-1, 1:-1] | P[1:-1, 1:-1, 2:] | P[1:-1, 1:-1, :-2]); c = np.argwhere(enc); livre = np.ones(len(c), bool); q = c + .5
    for k in range(1, 130):
        p = np.floor(q + np.array(sol) * k * .5).astype(int); d = ((p >= 0) & (p < O.shape)).all(1); r = np.zeros(len(c), bool); r[d] = O[tuple(p[d].T)]; livre &= ~r
    l = np.zeros(O.shape, np.int8); l[tuple(c[livre].T)] = 12; return espalha(l, ~O)

def malha(M, mod, raio=70, so=None, tira=(), sol=None):
    """monta as faces visíveis. so = lista de (x, y, z) para fazer só esses blocos; tira = blocos que ficam de fora (os que mudam durante a cena)"""
    g = M.g; ids = np.unique(g); F = {i: mod.faces(*M.nomes[i]) if M.nomes[i][0] not in VAZIO else [] for i in ids}
    cheio = np.zeros(len(M.nomes), bool)
    for i in ids:
        f = F[i]; cheio[i] = len({c for *_, c, _ in f if c}) == 6 and all(mod.opaca(t) or 'grass_block' in M.nomes[i][0] for _, _, t, *_ in f if True) and 'leaves' not in M.nomes[i][0]
    O = cheio[g]; em = np.zeros(len(M.nomes), np.int8)
    for i in ids: em[i] = next((int(dict(M.nomes[i][1]).get('level', 15)) for _ in (0,) if M.nomes[i][0] == 'light'), LUZES.get(M.nomes[i][0], 0))
    bl = espalha(em[g].astype(np.int8), ~O); topo = np.where(O.any(1), NY - 1 - np.argmax(O[:, ::-1], 1), -1); ceu = np.zeros_like(bl); ceu[np.arange(NY)[None, :, None] > topo[:, None, :]] = 15; ceu = espalha(ceu, ~O); so_ = rebate(O, sol) if sol is not None else np.zeros_like(bl)
    perto = g != 0; P = np.pad(O, 1, constant_values=True)
    tapado = P[2:, 1:-1, 1:-1] & P[:-2, 1:-1, 1:-1] & P[1:-1, 2:, 1:-1] & P[1:-1, :-2, 1:-1] & P[1:-1, 1:-1, 2:] & P[1:-1, 1:-1, :-2]; cel = np.argwhere(perto & ~tapado) if so is None else np.array([(x - X0, y - Y0, z - Z0) for x, y, z in so])
    fora = {(x - X0, y - Y0, z - Z0) for x, y, z in tira}; Oc = O.copy()
    for v in fora:
        if all(0 <= a < b for a, b in zip(v, O.shape)): Oc[v] = False       # bloco que muda não esconde a face do vizinho
    V, UV, C, T = [], [], [], []; lim = np.array((NX, NY, NZ)); n_ = mod.lado
    den = lambda p: 0 <= p[0] < NX and 0 <= p[1] < NY and 0 <= p[2] < NZ
    for x, y, z in cel:
        if (x, y, z) in fora: continue
        i = g[x, y, z]; nome, pr = M.nomes[i]
        if (CONECTA.search(nome)):
            p = dict(pr)
            for d, (a, c) in dict(north=(0, -1), south=(0, 1), east=(1, 0), west=(-1, 0)).items():
                q = (x + a, y, z + c)
                if den(q) and (cheio[g[q]] or CONECTA.search(M.nomes[g[q]][0])): p[d] = 'low' if nome.endswith('_wall') else 'true'
            fs = mod.faces(nome, tuple(sorted(p.items())))
        else: fs = F[i]
        inteiro = cheio[i]; des = (0, 0)
        if fs and not any(f[4] for f in fs) and nome in ('short_grass', 'fern', 'tall_grass', 'poppy', 'dandelion', 'cornflower', 'allium', 'oxeye_daisy', 'azure_bluet', 'pink_tulip', 'red_tulip', 'white_tulip', 'orange_tulip', 'lily_of_the_valley', 'blue_orchid'): h = hash((int(x), int(z))) ; des = ((h % 97 / 97 - .5) * .45, (h // 97 % 89 / 89 - .5) * .45)
        for q, uv, t, n, cu, tinta in fs:
            if cu:
                v = (x + cu[0], y + cu[1], z + cu[2])
                if den(v) and (Oc[v] or (g[v] == i and not inteiro and ('glass' in nome or 'ice' in nome or 'water' in nome))): continue
                if v[1] < 0: continue
            col = (1, 1, 1)
            if tinta: col = TINTA['birch' if 'birch' in nome else 'spruce' if 'spruce' in nome else 'folha' if 'leaves' in nome or 'vine' in nome else 'agua' if 'water' in nome else 'grama']
            if nome == 'grass_block' and tinta: col = TINTA['grama']
            if nome in PINTA: col = PINTA[nome]          # cor própria de um bloco (usado pelo modo colorido)
            if VARIA and ('leaves' in nome or nome in ('grass_block', 'short_grass')):          # manchas suaves de cor: árvore e gramado não ficam de um tom só
                w = math.sin(x * .31 + 1.3 * math.sin(z * .17)) * math.sin(z * .27 + 1.1 * math.sin(x * .13 + 2)); g_ = 1 + VARIA * w * (.55 if 'leaves' in nome else .8); u = VARIA * math.sin(x * .11 + z * .09 + 1)
                col = (col[0] * g_, col[1] * g_ * (1 + (u if 'cherry' in nome else -.3 * u)), col[2] * g_ * (1 + .4 * u))
            ax = int(np.argmax(np.abs(n))); reto = abs(n[ax]) > .99; sg = 1 if n[ax] > 0 else -1; cs = []
            for c in q:
                if reto and inteiro or (cu and reto):
                    o1, o2 = [k for k in range(3) if k != ax]; b0 = [x, y, z]; b0[ax] += sg; d1 = 1 if c[o1] > .5 else -1; d2 = 1 if c[o2] > .5 else -1; s_ = []; op = []
                    for e1, e2 in ((0, 0), (d1, 0), (0, d2), (d1, d2)):
                        p = list(b0); p[o1] += e1; p[o2] += e2; p = tuple(p); k = den(p); op.append(bool(k and O[p])); s_.append((int(bl[p]), int(ceu[p]), int(so_[p])) if k else (0, 15, 0))
                    a = 3 if op[1] and op[2] else op[1] + op[2] + op[3]; w = [s for s, o_ in zip(s_, op) if not o_] or [(0, 0, 0)]; cs.append((*col, 1 - .19 * a, sum(k[0] for k in w) / len(w) / 15, sum(k[1] for k in w) / len(w) / 15, sum(k[2] for k in w) / len(w) / 15))
                else: cs.append((*col, 1, bl[x, y, z] / 15, ceu[x, y, z] / 15, so_[x, y, z] / 15) if not inteiro else (*col, 1, 0, 1, 0))
            V.append([(c[0] + x + X0 + des[0], c[1] + y + Y0, c[2] + z + Z0 + des[1]) for c in q]); T.append(t); UV.append([((t % n_ + min(.9999, max(.0001, a))) / n_, 1 - (t // n_ + min(.9999, max(.0001, b))) / n_) for a, b in uv]); C.append(cs)
    return np.array(V, 'f').reshape(-1, 4, 3), np.array(UV, 'f').reshape(-1, 4, 2), np.array(C, 'f').reshape(-1, 4, 7), np.array(T, int), (bl, ceu, so_), O
