"""Grava uma cena nossa (cena.json) no Blender com a cara do Minecraft: luz do mundo já calculada (mundo.py), sol com sombra e os mesmos bonecos.
Uso: python gravar.py <pasta da cena> <a-b ou lista> [largura] [altura] [amostras] [pasta de saída]"""
import bpy, json, math, sys, time
import numpy as np
from pathlib import Path
from mathutils import Matrix
sys.path.insert(0, str(Path(__file__).parent)); import mundo
P = Path(sys.argv[1]); QS = sys.argv[2]; L, A, AM = (int(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((3, 1080), (4, 1920), (5, 6))); SAI = P / (sys.argv[6] if len(sys.argv) > 6 else 'quadros'); SAI.mkdir(exist_ok=True); T0 = time.time()
c = json.loads((P / 'cena.json').read_text()); Q = c['quadros']
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles'); sc = bpy.context.scene; COL = sc.collection
lin = lambda v: np.where(v <= .04045, v / 12.92, ((np.maximum(v, 0) + .055) / 1.055) ** 2.4)
B = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)               # eixos do jogo -> eixos do Blender

# ---------- hora do dia
h = ((Q[0].get('hora') or 1000) % 24000); dia = 1 if h < 11500 or h > 23500 else 0 if 13500 < h < 22500 else .45
CEU_AMB = np.array((.58, .54, .55)) * dia + np.array((.10, .13, .24)) * (1 - dia); BLOCO = np.array((1.30, .74, .38)); FUNDO = np.array((.50, .69, 1.0)) * dia + np.array((.02, .03, .09)) * (1 - dia); SOL = 2.6 * dia + .35 * (1 - dia)
AN = max(-1.1, min(1.1, (6000 - h) / 12000 * math.pi if h < 13000 else 0)); DIR = (math.sin(AN), math.cos(AN) * math.cos(math.radians(24)), math.sin(math.radians(24)))      # para onde fica o sol, nos eixos do jogo
def luz_amb(bl, ceu, sol=0): b, s = (bl / (4 - 3 * bl))[..., None], ((ceu / (4 - 3 * ceu)) ** 1.6)[..., None]; return .035 + s * CEU_AMB + b * BLOCO * (1.25 - .6 * s * dia) + ((sol / (4 - 3 * sol))[..., None] * np.array((1.0, .80, .52)) * .42 * dia if np.ndim(sol) else 0)

# ---------- materiais
def liga(m): m.use_nodes = True; n = m.node_tree.nodes; n.clear(); return n, m.node_tree.links
def material(nome, img, recorte, boneco=False, img2=None, cor_obj=True):
    m = bpy.data.materials.new(nome); n, l = liga(m); s = n.new('ShaderNodeOutputMaterial'); t = n.new('ShaderNodeTexImage'); t.image = img; t.interpolation = 'Closest'
    em, di, ad = n.new('ShaderNodeEmission'), n.new('ShaderNodeBsdfDiffuse'), n.new('ShaderNodeAddShader')
    def vezes(a, b): x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; l.new(a, x.inputs[6]); l.new(b, x.inputs[7]); return x.outputs[2]
    if boneco:
        o = n.new('ShaderNodeObjectInfo'); g = n.new('ShaderNodeNewGeometry'); v = n.new('ShaderNodeVectorMath'); v.operation = 'DOT_PRODUCT'; v.inputs[1].default_value = (-.15, .30, .28); l.new(g.outputs['Normal'], v.inputs[0]); r = n.new('ShaderNodeMath'); r.operation = 'ADD'; r.inputs[1].default_value = .80; l.new(v.outputs['Value'], r.inputs[0])
        l.new(vezes(t.outputs[0], o.outputs['Color']), em.inputs[0]); l.new(r.outputs[0], em.inputs[1]); l.new(t.outputs[0], di.inputs[0])
        if img2: t2 = n.new('ShaderNodeTexImage'); t2.image = img2; t2.interpolation = 'Closest'; e2 = n.new('ShaderNodeEmission'); l.new(t2.outputs[0], e2.inputs[0]); l.new(o.outputs['Alpha'], e2.inputs[1]); a2 = n.new('ShaderNodeAddShader'); l.new(em.outputs[0], a2.inputs[0]); l.new(e2.outputs[0], a2.inputs[1]); em = a2
    else:
        for no, sh in (('amb', em), ('tinta', di)): v = n.new('ShaderNodeVertexColor'); v.layer_name = no; l.new(vezes(t.outputs[0], v.outputs[0]), sh.inputs[0])
    l.new(em.outputs[0], ad.inputs[0]); l.new(di.outputs[0], ad.inputs[1]); f = ad.outputs[0]
    if recorte:
        x, tr = n.new('ShaderNodeMixShader'), n.new('ShaderNodeBsdfTransparent'); al = t.outputs['Alpha']
        if recorte == 1: k = n.new('ShaderNodeMath'); k.operation = 'GREATER_THAN'; k.inputs[1].default_value = .1; l.new(al, k.inputs[0]); al = k.outputs[0]
        if recorte == 3: k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; l.new(al, k.inputs[0]); l.new(n.new('ShaderNodeObjectInfo').outputs['Alpha'], k.inputs[1]); al = k.outputs[0]
        l.new(al, x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(f, x.inputs[2]); f = x.outputs[0]
    l.new(f, s.inputs[0]); return m
def imagem(arq): return bpy.data.images.load(str(arq))

# ---------- cenário
M = mundo.Mundo(c['preparo']); mod = mundo.Modelos(); muda = {}                          # blocos que trocam durante a cena: (x, y, z) -> [(quadro, estado)]
for k, q in enumerate(Q):
    for e in q.get('eventos') or []:
        p = e.split()
        if p[0] == 'bloco': muda.setdefault(tuple(map(int, p[1:4])), []).append((k, p[4]))
partes = [(mundo.malha(M, mod, tira=muda, sol=DIR), None)]; luzes = partes[0][0][4]; trocas = []
for pos, l_ in muda.items():
    if not all(0 <= pos[i] - o < n for i, (o, n) in enumerate(((mundo.X0, mundo.NX), (mundo.Y0, mundo.NY), (mundo.Z0, mundo.NZ)))): continue
    g = (pos[0] - mundo.X0, pos[1] - mundo.Y0, pos[2] - mundo.Z0); orig = M.g[g]; est = [(0, orig)] + [(k, M.id(b)) for k, b in l_]
    for i in {e for _, e in est}:
        if M.nomes[i][0] in mundo.VAZIO: continue
        M.g[g] = i; quando = [(a, est[j + 1][0] if j + 1 < len(est) else 10 ** 9) for j, (a, e) in enumerate(est) if e == i]; partes.append((mundo.malha(M, mod, so=[pos], sol=DIR), quando))
    M.g[g] = orig
at = mod.atlas(); at.save(P / '_atlas.png'); IM = imagem(P / '_atlas.png'); MB = [material('bloco', IM, 0), material('recorte', IM, 1), material('vidro', IM, 2)]
tipo = np.array([0 if mod.opaca(i) else 2 if mod.translucida(i) else 1 for i in range(len(mod.fila))])
def faz_malha(nome, V, UV, C, T):
    n = len(V); me = bpy.data.meshes.new(nome); v = np.empty((n * 4, 3), 'f'); s = V.reshape(-1, 3); v[:, 0], v[:, 1], v[:, 2] = s[:, 0], -s[:, 2], s[:, 1]
    me.vertices.add(n * 4); me.vertices.foreach_set('co', v.ravel()); me.loops.add(n * 4); me.loops.foreach_set('vertex_index', np.arange(n * 4, dtype='i')); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * 4, 4, dtype='i'))
    me.polygons.foreach_set('material_index', tipo[T].astype('i')); me.uv_layers.new().data.foreach_set('uv', UV.astype('f').ravel()); k = C.reshape(-1, 7); tin = lin(k[:, :3])
    e1, e2 = V[:, 1] - V[:, 0], V[:, 3] - V[:, 0]; no = np.cross(e1, e2); no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-9; som = np.where(np.abs(no[:, 1]) > .7, np.where(no[:, 1] > 0, 1, .5), np.where(np.abs(no[:, 2]) > .7, .84, .68)); som = np.repeat(som, 4)
    amb = tin * luz_amb(k[:, 4], k[:, 5], k[:, 6]) * (k[:, 3] * som)[:, None]; um = np.ones((n * 4, 1), 'f')
    for nm, cor in (('amb', amb), ('tinta', tin * .8)): me.color_attributes.new(nm, 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', np.hstack([cor, um]).astype('f').ravel())
    for m in MB: me.materials.append(m)
    me.update(); me.validate(); o = bpy.data.objects.new(nome, me); COL.objects.link(o); return o
for (V, UV, C, T, _), quando in partes:
    if len(V):
        o = faz_malha('mundo', V, UV, C, T)
        if quando: trocas.append((o, quando))

# ---------- bonecos: as mesmas caixas do Minecraft
def caixa(u, v, de, tam, inf, tx, W=128, H=256):
    x0, y0, z0 = (a - inf for a in de); x1, y1, z1 = (a + t + inf for a, t in zip(de, tam)); w, h, d = tam; p = [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)]
    j, k, l, m, n, o, q, r = u, u + d, u + d + w, u + d + 2 * w, u + 2 * d + w, u + 2 * d + 2 * w, v + d, v + d + h; vs, uv = [], []
    for ix, (a, b, e, f) in (((5, 4, 0, 1), (k, v, l, q)), ((2, 3, 7, 6), (l, q, m, v)), ((0, 4, 7, 3), (j, q, k, r)), ((1, 0, 3, 2), (k, q, l, r)), ((5, 1, 2, 6), (l, q, n, r)), ((4, 5, 6, 7), (n, q, o, r))):
        a0, a1, b0, b1 = (int(round(z)) for z in (min(a, e), max(a, e), min(b, f), max(b, f)))
        if tx[b0:max(b1, b0 + 1), a0:max(a1, a0 + 1)].max(initial=0) < 26: continue       # face invisível não entra: senão briga com o boneco que está no mesmo lugar
        vs += [p[i] for i in ix]; uv += [(e / W, 1 - b / H), (a / W, 1 - b / H), (a / W, 1 - f / H), (e / W, 1 - f / H)]
    return vs, uv
def peca_malha(nome, caixas, mt, tx):
    vs, uv = [], []
    for k in caixas: a, b = caixa(*k, tx); vs += a; uv += b
    me = bpy.data.meshes.new(nome); me.from_pydata([(-v[0] / 16, -v[1] / 16, v[2] / 16) for v in vs], [], [tuple(range(i, i + 4)) for i in range(0, len(vs), 4)]); me.uv_layers.new().data.foreach_set('uv', np.array(uv, 'f').ravel()); me.materials.append(mt); o = bpy.data.objects.new(nome, me); COL.objects.link(o); return o
def gira(x, y, z):
    x, y, z = map(math.radians, (x, y, z)); cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return np.array([[cz * cy, cz * sy * sx - sz * cx, cz * sy * cx + sz * sx, 0], [sz * cy, sz * sy * sx + cz * cx, sz * sy * cx - cz * sx, 0], [-sy, cy * sx, cy * cx, 0], [0, 0, 0, 1]])
def mat(px=0, py=0, pz=0, rx=0, ry=0, rz=0, ex=1, ey=1, ez=1): m = gira(rx, ry, rz) if rx or ry or rz else np.eye(4); m = m * np.array([ex, ey, ez, 1]); m[:3, 3] = px / 16, py / 16, pz / 16; return m
BASE = dict(cabeca=(0, 0, 0), corpo=(0, 0, 0), direito=(-5, 2, 0), esquerdo=(5, 2, 0), pdireita=(-1.9, 12, 0), pesquerda=(1.9, 12, 0)); ELENCO = {}
for nome, a in c['atores'].items():
    v = a.get('visual')
    if not v or v.get('item'): continue
    br = P / v['brilho'] if v.get('brilho') else None; mt = material(nome, imagem(P / v['textura']), 1, True, imagem(br) if br and br.exists() else None); fino = v.get('fino'); tx = np.array(mundo.Image.open(P / v['textura']).convert('RGBA').crop((0, 0, 128, 256)))[..., 3]; bx = 3 if fino else 4
    CX = dict(cabeca=[(0, 0, (-4, -8, -4), (8, 8, 8), 0), (32, 0, (-4, -8, -4), (8, 8, 8), .5)], corpo=[(16, 16, (-4, 0, -2), (8, 12, 4), 0), (16, 32, (-4, 0, -2), (8, 12, 4), .25)], direito=[(40, 16, (-2 if fino else -3, -2, -2), (bx, 12, 4), 0), (40, 32, (-2 if fino else -3, -2, -2), (bx, 12, 4), .25)],
              esquerdo=[(32, 48, (-1, -2, -2), (bx, 12, 4), 0), (48, 48, (-1, -2, -2), (bx, 12, 4), .25)], pdireita=[(0, 16, (-2, 0, -2), (4, 12, 4), 0), (0, 32, (-2, 0, -2), (4, 12, 4), .25)], pesquerda=[(16, 48, (-2, 0, -2), (4, 12, 4), 0), (0, 48, (-2, 0, -2), (4, 12, 4), .25)])
    obs = [(k, peca_malha(f'{nome}.{k}', x, mt, tx)) for k, x in CX.items()] + [(p['nome'], peca_malha(f"{nome}.{p['nome']}", [(*p['uv'], p['de'], p['tam'], p['infla'])], mt, tx)) for p in v.get('pecas') or []]; ad = []
    for d in v.get('adesivos') or []:
        me = bpy.data.meshes.new(d['nome']); x, y, z = d['x'], d['y'], d['z']; w, h_ = d['larg'], d['alt']; me.from_pydata([(-q[0] / 16, -q[1] / 16, q[2] / 16) for q in ((x, y + h_, z), (x + w, y + h_, z), (x + w, y, z), (x, y, z))], [], [(0, 1, 2, 3)]); me.uv_layers.new().data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); me.materials.append(material(d['nome'], imagem(P / d['arquivo']), 3, True)); o = bpy.data.objects.new(d['nome'], me); COL.objects.link(o); ad.append((d, o))
    # o que é todo transparente na textura nem entra na conta
    ELENCO[nome] = (v, obs, ad)
def luz_em(p):
    i = [min(n - 1, max(0, int(math.floor(a)) - o)) for a, o, n in zip(p, (mundo.X0, mundo.Y0, mundo.Z0), (mundo.NX, mundo.NY, mundo.NZ))]; return np.array(float(luzes[0][tuple(i)]) / 15), np.array(float(luzes[1][tuple(i)]) / 15)
VIRA = np.diag([-1., -1, 1, 1])                       # a virada do modelo já vai na malha: girar 180 graus exatos confunde o Blender e a peça some
def poe(o, m, some=False):
    if o.hide_render != some and len(o.data.polygons): o.hide_render = some
    if not len(o.data.polygons): o.hide_render = True
    if not some: o.matrix_world = Matrix((B @ m @ VIRA).tolist())
def bonecos(q):
    for nome, (v, obs, ad) in ELENCO.items():
        a = q['atores'].get(nome); fora = a is None or a['p'][1] < -90
        if fora:
            for _, o in obs + ad: poe(o, None, True)
            continue
        W = np.eye(4); W[:3, 3] = a['p']; W = W @ gira(0, 180 - a['giro'], 0); tb = a.get('tomba')
        if tb: t = np.eye(4); t[:3, 3] = tb[3:6]; W = W @ t @ gira(tb[0], 0, 0) @ gira(0, tb[1], 0) @ gira(0, 0, tb[2])
        k = v.get('tamanho') or 1; t = np.eye(4); t[1, 3] = -1.501; W = W @ np.diag([-1, -1, 1, 1.]) @ np.diag([k, k, k, 1.]) @ t; r = a.get('respira') or 0; pc = a.get('pecas') or {}; mz = {}
        lz = v.get('luz', -1); b, s = luz_em((a['p'][0], a['p'][1] + 1.6 * k, a['p'][2])); am = luz_amb(np.maximum(b, lz / 15 if lz > 0 else 0), s); am = am.ravel()[:3]; am = (.22 * am + .78 * am.mean() * np.array((1.08, .97, .87))) * min(1, .70 / am.max()); cor = (*am, a.get('brilho') or 0)      # no boneco a luz é quase branca: roupa clara não pode parecer pele
        R = dict(cabeca=a['cabeca'], corpo=(0, 0, 0), direito=a['direito'], esquerdo=a['esquerdo'], pdireita=(a['pernas'][0], 0, 0), pesquerda=(a['pernas'][1], 0, 0)); pai = {p['nome']: p for p in v.get('pecas') or []}; morto = set()
        for n, o in obs:
            if n in BASE:
                x, y, z = BASE[n]; e = (1, 1, 1)
                if n in ('cabeca', 'corpo'): y = -.55 * r
                if n == 'corpo': e = (1 + .035 * r, 1 + .55 * r / 12, 1 + .10 * r)
                if n == 'direito': x, y = -5 - .18 * r, 2 - .55 * r
                if n == 'esquerdo': x, y = 5 + .18 * r, 2 - .55 * r
                mz[n] = W @ mat(x, y, z, *R[n], *e); some = False
            else:
                p = pai[n]; g = p.get('giro') or (0, 0, 0); u = pc.get(n) or (0, 0, 0, 0, 0, 0, 1, 1, 1); mz[n] = mz[p['pai']] @ mat(*(i + j for i, j in zip(p['eixo'], u[3:6])), *(i + j for i, j in zip(g, u[:3])), *u[6:9]); some = u[7] <= .01 or u[6] <= .01 or p['pai'] in morto
                if some: morto.add(n)
            poe(o, mz[n], some); o.color = cor
        for d, o in ad:
            u = pc.get(d['nome']); some = u is None or u[6] < .01
            if not some: poe(o, mz[d['pai']] @ mat(*u[3:6]), False); o.color = (*cor[:3], u[6])
            else: poe(o, None, True)

# ---------- céu, sol e câmera
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes; bg = next(x for x in n if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*lin(FUNDO), 1); w.cycles.sampling_method = 'NONE'
sl = bpy.data.lights.new('sol', 'SUN'); sl.energy = SOL; sl.angle = .02; sl.color = (1, .90, .74) if dia > .5 else (1, .62, .36) if dia > .1 else (.6, .7, 1); so = bpy.data.objects.new('sol', sl); COL.objects.link(so); so.rotation_euler = (math.radians(24), AN, 0)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); COL.objects.link(cam); sc.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.clip_start = .03; cd.clip_end = 300
def camera(q):
    x, y, z, g, i = q['cam'][:5]; m = np.eye(4); g, i = math.radians(g), math.radians(i); f = np.array((-math.sin(g) * math.cos(i), -math.sin(i), math.cos(g) * math.cos(i))); d = np.cross(f, (0, 1, 0)); d /= np.linalg.norm(d); u = np.cross(d, f); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = d, u, -f, (x, y + 1.62, z); cam.matrix_world = Matrix((B @ m).tolist()); cd.angle = math.radians(q.get('fov') or 70)

# ---------- partículas do jogo
SPR = dict(poof='generic_5', cloud='generic_6', smoke='generic_4', large_smoke='generic_6', campfire_cosy_smoke='big_smoke_3', white_ash='generic_0', ash='generic_0', heart='heart', angry_villager='angry', happy_villager='glint', crit='critical_hit', enchanted_hit='enchanted_hit', flame='flame', soul_fire_flame='soul_fire_flame', note='note', end_rod='glitter_4', glow='glow', cherry_leaves='cherry_3', splash='splash_1', bubble='bubble', totem_of_undying='glitter_5', firework='spark_4', explosion='explosion_5', lava='lava', snowflake='generic_1', item_snowball='generic_2', wax_on='glow', electric_spark='glow', dust_plume='generic_4')
VIDA = dict(heart=30, cherry_leaves=90, end_rod=60, glow=35, white_ash=60, ash=60, campfire_cosy_smoke=90, flame=28, note=20); TAM = dict(heart=.28, large_smoke=.35, campfire_cosy_smoke=.45, explosion=1.2, poof=.17, cloud=.2, angry_villager=.3, note=.25); BRILHA = {'flame', 'soul_fire_flame', 'end_rod', 'glow', 'lava', 'firework', 'totem_of_undying', 'electric_spark'}
PART, MP = [], {}
for i, q in enumerate(Q):
    for e in q.get('eventos') or []:
        p = e.split()
        if p[0] != 'particula' or (nm := p[1].replace('minecraft:', '')) not in SPR: continue
        if nm not in MP:
            try: im = mundo.Image.open(mundo.Z.open(f'assets/minecraft/textures/particle/{SPR[nm]}.png')).convert('RGBA')
            except KeyError: SPR.pop(nm); continue
            im = im.crop((0, 0, im.width, im.width)); im.save(P / f'_p_{nm}.png'); me = bpy.data.meshes.new(nm); me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)]); me.uv_layers.new().data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); mt = material('p' + nm, imagem(P / f'_p_{nm}.png'), 3, True)
            for d in [n for n in mt.node_tree.nodes if n.type == 'BSDF_DIFFUSE']: [mt.node_tree.links.remove(l) for l in list(d.inputs[0].links)]; d.inputs[0].default_value = (0, 0, 0, 1)
            me.materials.append(mt); MP[nm] = me
        o = bpy.data.objects.new(nm, MP[nm]); COL.objects.link(o); o.hide_render = True; g = hash(e + str(i)); PART.append((o, nm, i, VIDA.get(nm, 18) * (.7 + .6 * (g % 100) / 100), np.array(list(map(float, p[2:5]))), np.array(list(map(float, p[5:8]))), TAM.get(nm, .13) * (.8 + .4 * (g // 100 % 100) / 100)))
def particulas(i, q):
    g, a = math.radians(q['cam'][3]), math.radians(q['cam'][4]); f = np.array((-math.sin(g) * math.cos(a), -math.sin(a), math.cos(g) * math.cos(a))); d = np.cross(f, (0, 1, 0)); d /= np.linalg.norm(d); u = np.cross(d, f)
    for o, nm, i0, vida, p, v, tam in PART:
        k = i - i0
        if not 0 <= k < vida: o.hide_render or setattr(o, 'hide_render', True); continue
        t = k * 20 / 30; at = .86; pos = p + v * (1 - at ** t) / (1 - at); x = k / vida; e = tam * (1 - .75 * x ** 2)
        if nm in ('white_ash', 'ash', 'cherry_leaves'): pos[1] -= .02 * t; e = tam
        elif nm in ('poof', 'cloud', 'smoke', 'large_smoke', 'flame', 'campfire_cosy_smoke'): pos[1] += .012 * t
        m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = d * e, u * e, -f * e, pos; o.hide_render = False; o.matrix_world = Matrix((B @ m).tolist()); c_ = (1.3,) * 3 if nm in BRILHA else luz_amb(*luz_em(pos)).ravel()[:3]; o.color = (*c_, min(1, 3 * (1 - x)))

# ---------- gravação
import os
r = sc.render; EV = os.environ.get('MOTOR') == 'eevee'; r.engine = 'BLENDER_EEVEE' if EV else 'CYCLES'; k = sc.cycles; k.device = 'CPU'; k.samples = AM; k.use_adaptive_sampling = False; k.use_denoising = False; k.max_bounces = 0; k.diffuse_bounces = k.glossy_bounces = k.transmission_bounces = 0; k.transparent_max_bounces = 12; k.pixel_filter_type = 'BLACKMAN_HARRIS'; k.caustics_reflective = k.caustics_refractive = False
if EV: sc.eevee.taa_render_samples = AM; sc.eevee.use_raytracing = False
r.resolution_x, r.resolution_y, r.resolution_percentage = L, A, 100; r.use_persistent_data = True; sc.view_settings.view_transform = 'Standard'; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 10
print(f'cena montada em {time.time() - T0:.1f}s', flush=True)
for i in range(int(QS.split('-')[0]), int(QS.split('-')[1]) + 1) if '-' in QS else map(int, QS.split(',')):
    f = SAI / f'{i:05d}.png'
    if f.exists() and '-' in QS: continue
    t = time.time(); q = Q[i]; camera(q); bonecos(q); particulas(i, q)
    for o, qd in trocas:
        some = not any(a <= i < b for a, b in qd)
        if o.hide_render != some: o.hide_render = some
    r.filepath = str(f); bpy.ops.render.render(write_still=True); print(f'quadro {i}: {time.time() - t:.2f}s', flush=True)
