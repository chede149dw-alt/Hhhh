"""MODO COLORIDO: a cena.json gravada no Blender com a cara dos vídeos de referência: luz chapada do Minecraft clássico (cada lado do bloco com um tom), canto
escurecido, céu azul vivo em degradê, nuvens de bloco, névoa clara no horizonte e sombra redonda no pé. Nada de lâmpada: tudo é cor, então não tem chiado e é rápido.
Uso: python colorido.py <pasta da cena> <a-b ou lista> [largura] [altura] [amostras] [pasta de saída]. Ajustes em <pasta>/colorido.json"""
import atexit, bpy, json, math, shutil, sys, tempfile, time, zlib
import numpy as np
from pathlib import Path
from mathutils import Matrix
sys.path.insert(0, str(Path(__file__).parent)); import mundo
LUZ = None; CF = dict(ceu=(118, 191, 255), horizonte=(206, 231, 252), claro=1.0, nevoa=(55, 130), nuvem=34, sombra=.34, pele=(1.22, 1.13, 1.07), item={})
P = Path(sys.argv[1]); QS = sys.argv[2]; L, A, AM = (int(sys.argv[i]) if len(sys.argv) > i else d for i, d in ((3, 1080), (4, 1920), (5, 6))); SAI = P / (sys.argv[6] if len(sys.argv) > 6 else 'quadros'); SAI.mkdir(exist_ok=True); T0 = time.time()
c = json.loads((P / 'cena.json').read_text()); Q = c['quadros']
if (P / 'colorido.json').exists(): CF.update(json.loads((P / 'colorido.json').read_text()))
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles'); sc = bpy.context.scene; COL = sc.collection
lin = lambda v: np.where(v <= .04045, v / 12.92, ((np.maximum(v, 0) + .055) / 1.055) ** 2.4)
B = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float)               # eixos do jogo -> eixos do Blender

# ---------- hora do dia
h = ((Q[0].get('hora') or 1000) % 24000); dia = 1 if h < 11500 or h > 23500 else 0 if 13500 < h < 22500 else .45
CEU_AMB = np.array((.58, .54, .55)) * dia + np.array((.10, .13, .24)) * (1 - dia); BLOCO = np.array((1.30, .74, .38)); FUNDO = np.array((.50, .69, 1.0)) * dia + np.array((.02, .03, .09)) * (1 - dia); SOL = 2.6 * dia + .35 * (1 - dia)
AN = max(-1.1, min(1.1, (6000 - h) / 12000 * math.pi if h < 13000 else 0)); DIR = (math.sin(AN), math.cos(AN) * math.cos(math.radians(24)), math.sin(math.radians(24)))      # para onde fica o sol, nos eixos do jogo
def luz_amb(bl, ceu, sol=0): b, s = (bl / (4 - 3 * bl))[..., None], ((ceu / (4 - 3 * ceu)) ** 1.6)[..., None]; return .035 + s * CEU_AMB + b * BLOCO * (1.25 - .6 * s * dia) + ((sol / (4 - 3 * sol))[..., None] * np.array((1.0, .80, .52)) * .42 * dia if np.ndim(sol) else 0)

# ---------- shader: sol de verdade (sombra projetada, folha que deixa passar luz) e água que reflete. Liga com "shader": {...} no colorido.json
SH = CF.get('shader'); AGUAS = []
if SH: SH = {**dict(sol=(.45, .75, -.50), forca=1.12, cor_sol=(1.0, .89, .68), sombra=(.47, .54, .70), pele=(.66, .65, .70), onda=.30), **SH}
# ---------- materiais
def soma_sol(n, l, em, cor, fica=None, folha=False):
    """cor chapada vira luz ambiente azulada e recebe o sol por cima; fica = quanto sobra depois da névoa"""
    def mult(a, b): x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; l.new(a, x.inputs[6]); (l.new(b, x.inputs[7]) if hasattr(b, 'links') else setattr(x.inputs[7], 'default_value', (*b, 1))); return x.outputs[2]
    if fica is not None: cor = mult(cor, fica)
    d = n.new('ShaderNodeBsdfDiffuse'); l.new(cor, d.inputs[0]); ad = n.new('ShaderNodeAddShader'); l.new(em, ad.inputs[0]); l.new(d.outputs[0], ad.inputs[1])
    if folha: tl = n.new('ShaderNodeBsdfTranslucent'); l.new(mult(cor, (.65, .65, .65)), tl.inputs[0]); a2 = n.new('ShaderNodeAddShader'); l.new(ad.outputs[0], a2.inputs[0]); l.new(tl.outputs[0], a2.inputs[1]); ad = a2
    return ad.outputs[0]
def espelho(n, l, em, forca=1.):
    """reflexo na água: mais forte quanto mais deitado o olhar; ondas que andam com o tempo"""
    ge = n.new('ShaderNodeNewGeometry'); no = n.new('ShaderNodeTexNoise'); no.noise_dimensions = '4D'; no.inputs['Scale'].default_value = .55; no.inputs['Detail'].default_value = 1.5; l.new(ge.outputs['Position'], no.inputs['Vector']); AGUAS.append(no.inputs['W'])
    cd_ = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = 8, 220, SH['onda'], .03; l.new(cd_.outputs['View Distance'], mr.inputs[0])
    bu = n.new('ShaderNodeBump'); l.new(mr.outputs[0], bu.inputs['Strength']); l.new(no.outputs[0], bu.inputs['Height']); bu.inputs['Distance'].default_value = 1
    fr = n.new('ShaderNodeFresnel'); fr.inputs[0].default_value = 1.45; l.new(bu.outputs[0], fr.inputs['Normal']); f2 = n.new('ShaderNodeMath'); f2.operation = 'MULTIPLY_ADD'; f2.inputs[1].default_value = .85 * forca; f2.inputs[2].default_value = .10 * forca; f2.use_clamp = True; l.new(fr.outputs[0], f2.inputs[0])
    gl = n.new('ShaderNodeBsdfGlossy'); gl.inputs['Roughness'].default_value = 0; l.new(bu.outputs[0], gl.inputs['Normal']); l.new(f2.outputs[0], gl.inputs[0]); tr = n.new('ShaderNodeMixShader'); pr = n.new('ShaderNodeEmission'); pr.inputs[1].default_value = 0; l.new(f2.outputs[0], tr.inputs[0]); l.new(em, tr.inputs[1]); l.new(pr.outputs[0], tr.inputs[2])
    ad = n.new('ShaderNodeAddShader'); l.new(tr.outputs[0], ad.inputs[0]); l.new(gl.outputs[0], ad.inputs[1]); return ad.outputs[0]
SPR = dict(poof='generic_5', cloud='generic_6', smoke='generic_4', large_smoke='generic_6', campfire_cosy_smoke='big_smoke_3', white_ash='generic_0', ash='generic_0', heart='heart', angry_villager='angry', happy_villager='glint', crit='critical_hit', enchanted_hit='enchanted_hit', flame='flame', soul_fire_flame='soul_fire_flame', note='note', end_rod='glitter_4', glow='glow', cherry_leaves='cherry_3', splash='splash_1', bubble='bubble', totem_of_undying='glitter_5', firework='spark_4', explosion='explosion_5', lava='lava', snowflake='generic_1', item_snowball='generic_2', wax_on='glow', electric_spark='glow', dust_plume='generic_4')
def liga(m): m.use_nodes = True; n = m.node_tree.nodes; n.clear(); return n, m.node_tree.links
def material(nome, img, recorte, boneco=False, img2=None, cor_obj=True, agua=False):
    m = bpy.data.materials.new(nome); n, l = liga(m); s = n.new('ShaderNodeOutputMaterial'); t = n.new('ShaderNodeTexImage'); t.image = img; t.interpolation = 'Closest'
    em, di, ad = n.new('ShaderNodeEmission'), n.new('ShaderNodeBsdfDiffuse'), n.new('ShaderNodeAddShader')
    def vezes(a, b): x = n.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; l.new(a, x.inputs[6]); l.new(b, x.inputs[7]); return x.outputs[2]
    if boneco:
        o = n.new('ShaderNodeObjectInfo'); g = n.new('ShaderNodeNewGeometry'); ab = n.new('ShaderNodeVectorMath'); ab.operation = 'ABSOLUTE'; l.new(g.outputs['Normal'], ab.inputs[0]); d1 = n.new('ShaderNodeVectorMath'); d1.operation = 'DOT_PRODUCT'; d1.inputs[1].default_value = (-.17, .0, -.05); l.new(ab.outputs[0], d1.inputs[0]); d2 = n.new('ShaderNodeVectorMath'); d2.operation = 'DOT_PRODUCT'; d2.inputs[1].default_value = (.035, .0, .15); l.new(g.outputs['Normal'], d2.inputs[0])
        so1 = n.new('ShaderNodeMath'); l.new(d1.outputs['Value'], so1.inputs[0]); l.new(d2.outputs['Value'], so1.inputs[1]); r = n.new('ShaderNodeMath'); r.inputs[1].default_value = .97; l.new(so1.outputs[0], r.inputs[0])
        if LUZ:
            sp = n.new('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'], sp.inputs[0]); soma = None
            for i, (ax, sg) in enumerate((('X', 1), ('X', -1), ('Z', 1), ('Z', -1), ('Y', -1), ('Y', 1))):      # +x -x +y -y +z -z do jogo
                a_ = n.new('ShaderNodeAttribute'); a_.attribute_type = 'OBJECT'; a_.attribute_name = f'a{i}'; k_ = n.new('ShaderNodeMath'); k_.operation = 'MULTIPLY'; k_.inputs[1].default_value = sg; k_.use_clamp = True; l.new(sp.outputs[ax], k_.inputs[0]); k2 = n.new('ShaderNodeMath'); k2.operation = 'MULTIPLY'; l.new(k_.outputs[0], k2.inputs[0]); l.new(k_.outputs[0], k2.inputs[1])
                v_ = n.new('ShaderNodeVectorMath'); v_.operation = 'SCALE'; l.new(a_.outputs['Vector'], v_.inputs[0]); l.new(k2.outputs[0], v_.inputs['Scale'])
                if soma is None: soma = v_.outputs[0]
                else: ad_ = n.new('ShaderNodeVectorMath'); ad_.operation = 'ADD'; l.new(soma, ad_.inputs[0]); l.new(v_.outputs[0], ad_.inputs[1]); soma = ad_.outputs[0]
            l.new(vezes(t.outputs[0], soma), em.inputs[0]); em.inputs[1].default_value = 1
        else: l.new(vezes(t.outputs[0], o.outputs['Color']), em.inputs[0]); l.new(r.outputs[0], em.inputs[1])
        l.new(t.outputs[0], di.inputs[0])
        if img2: t2 = n.new('ShaderNodeTexImage'); t2.image = img2; t2.interpolation = 'Closest'; e2 = n.new('ShaderNodeEmission'); l.new(t2.outputs[0], e2.inputs[0]); l.new(o.outputs['Alpha'], e2.inputs[1]); a2 = n.new('ShaderNodeAddShader'); l.new(em.outputs[0], a2.inputs[0]); l.new(e2.outputs[0], a2.inputs[1]); em = a2
    else:
        v = n.new('ShaderNodeVertexColor'); v.layer_name = 'amb'; cd_ = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMapRange'); mr.inputs[1].default_value, mr.inputs[2].default_value = CF['nevoa']; mr.inputs[4].default_value = .86; mr.interpolation_type = 'SMOOTHSTEP'; l.new(cd_.outputs['View Distance'], mr.inputs[0])
        nv = n.new('ShaderNodeMix'); nv.data_type = 'RGBA'; l.new(mr.outputs[0], nv.inputs[0]); l.new(vezes(t.outputs[0], v.outputs[0]), nv.inputs[6]); nv.inputs[7].default_value = (*lin(np.array(CF['horizonte']) / 255), 1); l.new(nv.outputs[2], em.inputs[0])
    f = em.outputs[0]
    if boneco and img2: f = a2.outputs[0]
    if SH and not LUZ:
        if boneco:
            k_ = n.new('ShaderNodeMix'); k_.data_type = 'RGBA'; k_.blend_type = 'MULTIPLY'; k_.inputs[0].default_value = 1; c0 = vezes(t.outputs[0], o.outputs['Color']); l.new(c0, k_.inputs[6]); k_.inputs[7].default_value = (*SH['pele'], 1); l.new(k_.outputs[2], (n.new if 0 else lambda _: [x for x in n if x.type == 'EMISSION' and x.inputs[1].links and x.inputs[1].links[0].from_node == r][0])(0).inputs[0])
            e_ = n.new('ShaderNodeMix'); e_.data_type = 'RGBA'; e_.blend_type = 'MULTIPLY'; e_.inputs[0].default_value = 1; l.new(c0, e_.inputs[6]); e_.inputs[7].default_value = (.58, .60, .68, 1); f = soma_sol(n, l, f, e_.outputs[2], None, recorte in (1, 3) and nome != 'boneco')
        else:
            k_ = n.new('ShaderNodeMix'); k_.data_type = 'RGBA'; k_.blend_type = 'MULTIPLY'; k_.inputs[0].default_value = 1; l.new(vezes(t.outputs[0], v.outputs[0]), k_.inputs[6]); k_.inputs[7].default_value = (*SH['sombra'], 1); l.new(k_.outputs[2], nv.inputs[6])
            v2 = n.new('ShaderNodeVertexColor'); v2.layer_name = 'tinta'; fi = n.new('ShaderNodeMath'); fi.operation = 'SUBTRACT'; fi.inputs[0].default_value = 1; l.new(mr.outputs[0], fi.inputs[1]); f = soma_sol(n, l, f, vezes(t.outputs[0], v2.outputs[0]), fi.outputs[0], recorte == 1)
            if agua: f = espelho(n, l, f)
    if recorte:
        x, tr = n.new('ShaderNodeMixShader'), n.new('ShaderNodeBsdfTransparent'); al = t.outputs['Alpha']
        if recorte == 1: k = n.new('ShaderNodeMath'); k.operation = 'GREATER_THAN'; k.inputs[1].default_value = .1; l.new(al, k.inputs[0]); al = k.outputs[0]
        if recorte == 3: k = n.new('ShaderNodeMath'); k.operation = 'MULTIPLY'; l.new(al, k.inputs[0]); l.new(n.new('ShaderNodeObjectInfo').outputs['Alpha'], k.inputs[1]); al = k.outputs[0]
        l.new(al, x.inputs[0]); l.new(tr.outputs[0], x.inputs[1]); l.new(f, x.inputs[2]); f = x.outputs[0]
    if recorte == 3: m.surface_render_method = 'BLENDED'; t.interpolation = 'Closest' if nome[0] == 'p' and nome[1:] in SPR else 'Linear'      # corado e partículas: transparência lisa, sem pontinhos
    l.new(f, s.inputs[0]); return m
def imagem(arq): return bpy.data.images.load(str(arq))

# ---------- cenário
mundo.X0, mundo.Z0 = [-CF.get('raio', 72)] * 2; mundo.NX, mundo.NZ = [CF.get('raio', 72) * 2 + 1] * 2; mundo.TINTA.update(grama=(.76, 1.0, .40), folha=(.56, .86, .28)); mundo.PINTA = dict(cherry_leaves=(1.02, .80, .97), packed_mud=(1.40, 1.30, 1.06), dirt_path=(1.28, 1.12, 1.15), cherry_log=(1.5, 1.35, 1.5), **CF.get('pinta', {})); mundo.VARIA = CF.get('varia', .13); M = mundo.Mundo(c['preparo']); mod = mundo.Modelos(); muda = {}                          # blocos que trocam durante a cena: (x, y, z) -> [(quadro, estado)]
for k, q in enumerate(Q):
    for e in q.get('eventos') or []:
        p = e.split()
        if p[0] == 'bloco': muda.setdefault(tuple(map(int, p[1:4])), []).append((k, p[4]))
ITENS = {n: v['visual']['item'].replace('minecraft:', '') for n, v in c['atores'].items() if (v.get('visual') or {}).get('item')}
for it in ITENS.values(): mod.faces(it, ()) if f'assets/minecraft/blockstates/{it}.json' in mundo.Z.namelist() else mod.textura('item/' + it)
g0 = M.g.copy(); partes = [(mundo.malha(M, mod, tira=muda, sol=DIR), None)]; luzes = partes[0][0][4]; trocas = []
for pos, l_ in muda.items():
    if not all(0 <= pos[i] - o < n for i, (o, n) in enumerate(((mundo.X0, mundo.NX), (mundo.Y0, mundo.NY), (mundo.Z0, mundo.NZ)))): continue
    g = (pos[0] - mundo.X0, pos[1] - mundo.Y0, pos[2] - mundo.Z0); orig = M.g[g]; est = [(0, orig)] + [(k, M.id(b)) for k, b in l_]
    for i in {e for _, e in est}:
        if M.nomes[i][0] in mundo.VAZIO: continue
        M.g[g] = i; quando = [(a, est[j + 1][0] if j + 1 < len(est) else 10 ** 9) for j, (a, e) in enumerate(est) if e == i]; partes.append((mundo.malha(M, mod, so=[pos], sol=DIR), quando))
    M.g[g] = orig
at = mod.atlas(); TMP = Path(tempfile.mkdtemp()); atexit.register(shutil.rmtree, TMP, True); at.save(TMP / '_atlas.png'); IM = imagem(TMP / '_atlas.png'); MB = [material('bloco', IM, 0), material('recorte', IM, 1), material('vidro', IM, 2)] + ([material('agua', IM, 0, agua=True)] if SH else [])
tipo = np.array([0 if mod.opaca(i) else 2 if mod.translucida(i) else 1 for i in range(len(mod.fila))])
if SH and 'block/water_still' in mod.tex: tipo[mod.tex['block/water_still']] = 3
def faz_malha(nome, V, UV, C, T, claro=None):
    n = len(V); me = bpy.data.meshes.new(nome); v = np.empty((n * 4, 3), 'f'); s = V.reshape(-1, 3); v[:, 0], v[:, 1], v[:, 2] = s[:, 0], -s[:, 2], s[:, 1]
    me.vertices.add(n * 4); me.vertices.foreach_set('co', v.ravel()); me.loops.add(n * 4); me.loops.foreach_set('vertex_index', np.arange(n * 4, dtype='i')); me.polygons.add(n); me.polygons.foreach_set('loop_start', np.arange(0, n * 4, 4, dtype='i'))
    me.polygons.foreach_set('material_index', tipo[T].astype('i')); me.uv_layers.new().data.foreach_set('uv', UV.astype('f').ravel()); k = C.reshape(-1, 7); tin = lin(k[:, :3])
    e1, e2 = V[:, 1] - V[:, 0], V[:, 3] - V[:, 0]; no = np.cross(e1, e2); no /= np.linalg.norm(no, axis=1, keepdims=True) + 1e-9; som = np.where(np.abs(no[:, 1]) > .7, np.where(no[:, 1] > 0, 1, .5), np.where(np.abs(no[:, 2]) > .7, .84, .68)); som = np.repeat(som, 4)
    som = np.where(som == .84, .86, np.where(som == .68, .74, np.where(som == .5, .62, som))); cl = np.maximum(.52 + .48 * k[:, 5] ** 1.3, .30 + .70 * k[:, 4]); amb = tin * lin(np.clip(k[:, 3] ** .85 * som * cl, 0, 1))[:, None] * CF['claro']; um = np.ones((n * 4, 1), 'f')
    if claro is not None: amb = tin * claro.reshape(-1, 3)
    for nm, cor in (('amb', amb), ('tinta', tin * .8)): me.color_attributes.new(nm, 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', np.hstack([cor, um]).astype('f').ravel())
    for m in MB: me.materials.append(m)
    me.update(); me.validate(); o = bpy.data.objects.new(nome, me); COL.objects.link(o); return o
VIVOS = []                                              # malhas cuja luz muda com o estado do cômodo: (objeto, tinta por canto, luz por estado)
if LUZ:
    cx = np.array(LUZ['sala'], float); nomes = M.nomes; med = np.zeros((len(nomes), 3)); lisa = lambda i: lin(np.array(mod.fila[i], float)[..., :3][np.array(mod.fila[i])[..., 3] > 20].mean(0) / 255) if (np.array(mod.fila[i])[..., 3] > 20).any() else np.zeros(3); TM = [lisa(i) for i in range(len(mod.fila))]
    for i, nm in enumerate(nomes):
        f = mod.faces(*nm) if nm[0] not in mundo.VAZIO else []
        if f: med[i] = np.mean([TM[t] * (lin(np.array(mundo.TINTA['grama'])) if ti else 1) for *_, t, _, _, ti in [(q, u, t, n, c_, ti) for q, u, t, n, c_, ti in f]], 0)
    cheio = np.zeros(len(nomes), bool)
    for i, nm in enumerate(nomes):
        f = mod.faces(*nm) if nm[0] not in mundo.VAZIO else []; cheio[i] = (len({x[4] for x in f if x[4]}) == 6 and all(mod.opaca(x[2]) or 'grass_block' in nm[0] for x in f)) or 'leaves' in nm[0] or 'iron_door' in nm[0]
    QU = []; gs = []
    for e in LUZ['estados']:
        g = g0.copy(); kf = round(e['t'] * 30)
        for pos, l_ in muda.items():
            v = [b for k, b in l_ if k <= kf]
            if v: g[pos[0] - mundo.X0, pos[1] - mundo.Y0, pos[2] - mundo.Z0] = M.id(v[-1])
        QU.append(luz.Quarto(cheio[g], med[g], None, LUZ['sala'], LUZ['sol'], np.array(e['cor']) * e['sol'] / math.pi, e['ceu'], [(p, f, (1.0, .64, .34)) for p, f in LUZ['lampadas']], e['lamp'])); print('sol no chão da sala:', int((QU[-1].direta(np.stack(np.meshgrid(np.arange(cx[0], cx[3], .5), [cx[1] + .1], np.arange(cx[2], cx[5], .5), indexing='ij'), -1).reshape(-1, 3), np.array([[0, 1., 0]]).repeat(int((cx[3] - cx[0]) * (cx[5] - cx[2]) * 4), 0), True).max(1) > .8).sum()), 'pontos'); print(f'luz do estado {len(QU)}: {time.time() - T0:.1f}s', flush=True)
    def dentro(V): m = V.mean(1); return ((m > cx[:3] - .02) & (m < cx[3:] + np.array((.02, .02, 1.02)))).all(1)
    def fatia(V, UV, C, T, n=4):
        """divide cada face da sala em n x n, para a luz ter degradê"""
        k = np.linalg.norm(V[:, 1] - V[:, 0], axis=1) * np.linalg.norm(V[:, 3] - V[:, 0], axis=1) > .3; u = np.linspace(0, 1, n + 1); sa = [[], [], [], []]; bi = lambda A, a, b: (A[:, 0] * (1 - a) + A[:, 3] * a) * (1 - b) + (A[:, 1] * (1 - a) + A[:, 2] * a) * b
        for i in range(n):
            for j in range(n):
                ca = ((u[i], u[j]), (u[i], u[j + 1]), (u[i + 1], u[j + 1]), (u[i + 1], u[j]))
                for A, l_ in zip((V[k], UV[k], C[k]), sa): l_.append(np.stack([bi(A, a, b) for a, b in ca], 1))
                sa[3].append(T[k])
        return [np.concatenate([X[~k]] + l_) for X, l_ in zip((V, UV, C, T), sa)]
    def ilumina(V):
        nor = np.cross(V[:, 1] - V[:, 0], V[:, 3] - V[:, 0]); nor /= np.linalg.norm(nor, axis=1, keepdims=True) + 1e-9; N4 = np.repeat(nor, 4, 0); p = V.reshape(-1, 3); ce = np.floor(V.mean(1) - nor * .02) + .5; ce = np.repeat(ce, 4, 0); q = p + N4 * .03; ch_ = np.round(np.hstack([q, N4]), 3); un, inv = np.unique(ch_, axis=0, return_inverse=True); q, N_ = un[:, :3].copy(), un[:, 3:]
        fr = q - np.floor(q); lo, hi = fr < .04, fr > .96; livre = np.abs(N_) < .5; O0 = QU[0].O                     # canto encostado em parede: afasta um tiquinho para não nascer dentro dela
        for ax in range(3):
            for sg, m in ((-1, lo[:, ax]), (1, hi[:, ax])):
                m = m & livre[:, ax]; v = q.copy(); v[:, ax] += sg * .08; ix = np.floor(v - luz.ORI).astype(int); ok = m & ((ix >= 0) & (ix < O0.shape)).all(1); b = np.zeros(len(q), bool); b[ok] = np.any([Q_.O[tuple(ix[ok].T)] for Q_ in QU], 0); q[b, ax] = np.where(sg < 0, np.floor(q[b, ax]) + .06, np.ceil(q[b, ax]) - .06)
        return np.stack([Q_.em(q, N_)[inv.ravel()].reshape(-1, 4, 3) for Q_ in QU], 1)
for (V, UV, C, T, *_), quando in partes:
    if not len(V): continue
    if LUZ:
        d = dentro(V)
        if d.any():
            v, u, k, tt = fatia(V[d], UV[d], C[d], T[d]); L_ = ilumina(v); o = faz_malha('sala', v, u, k, tt, L_[:, 0]); VIVOS.append((o, lin(k.reshape(-1, 7)[:, :3]), L_))
            if quando: trocas.append((o, quando))
        V, UV, C, T = V[~d], UV[~d], C[~d], T[~d]
        if not len(V): continue
    o = faz_malha('mundo', V, UV, C, T); o.visible_shadow = not LUZ      # lá fora não faz sombra: é o que mais pesava
    if LUZ: k = C.reshape(-1, 7); VIVOS.append((o, lin(k[:, :3]), np.stack([.40 * (np.array(e['ceu']) * ((k[:, 5:6] / (4 - 3 * k[:, 5:6])) * k[:, 3:4] * .95 + .05) + np.array(e['cor']) * e['sol'] * .05 * k[:, 6:7]).reshape(-1, 4, 3) for e in LUZ['estados']], 1)))
    if quando: trocas.append((o, quando))
if LUZ:
    gx, gy, gz = (np.arange(a, b) + .5 for a, b in zip(cx[:3], cx[3:])); PG = np.stack(np.meshgrid(gx, gy, gz, indexing='ij'), -1); pg = PG.reshape(-1, 3); CUBO = []
    for Q_ in QU: CUBO.append(np.stack([Q_.em(pg, np.repeat(a[None], len(pg), 0), 96) for a in luz.N6], 1).reshape(*PG.shape[:3], 6, 3))
    CUBO = np.stack(CUBO); FORA = .52 * np.stack([np.stack([.5 * np.array(e['ceu']) * (.75 + .25 * a[1]) + (np.array(e['cor']) * e['sol'] * .06) for a in luz.N6]) for e in LUZ['estados']]); print(f'luz pronta em {time.time() - T0:.1f}s', flush=True)
    PESO = LUZ['pesos']
    def pesos(t):
        for (a, x), (b, y) in zip(PESO, PESO[1:]):
            if t < b: u = min(1, max(0, (t - a) / (b - a))); u = u * u * (3 - 2 * u); return np.array(x) * (1 - u) + np.array(y) * u
        return np.array(PESO[-1][1], float)
    ULT = [None]
    def sobe(E, g=1.42, e=.66):
        """abre as sombras como um shader faz: o escuro clareia bastante, o claro quase não muda"""
        l_ = np.maximum((E * np.array((.3, .55, .15))).sum(-1, keepdims=True), 1e-4); E = .68 * E + .32 * l_; G_ = sum(w * x.get('ganho', 1) for w, x in zip(WS, LUZ['estados'])); return E * (G_ * g * l_ ** (e + (1 - G_) * .5) / l_)
    def luz_da_sala(t):
        global WS; WS = pesos(t)
        if ULT[0] is not None and np.abs(WS - ULT[0]).max() < 1e-4: return
        ULT[0] = WS
        for o, tin, L_ in VIVOS: a = np.ones((len(tin), 4), 'f'); a[:, :3] = tin * sobe(np.tensordot(L_, WS, ((1,), (0,))).reshape(-1, 3)); o.data.attributes['amb'].data.foreach_set('color', a.ravel()); o.data.update(); o.data.update_tag(); o.update_tag()
        e = [sum(w * np.array(x[k], float) for w, x in zip(WS, LUZ['estados'])) for k in ('sol', 'cor', 'topo', 'baixo')]; sl.energy = float(e[0]); sl.color = tuple(e[1]); CEU_N[0].inputs[6].default_value = (*lin(e[3]), 1); CEU_N[0].inputs[7].default_value = (*lin(e[2]), 1); CEU_N[1].inputs[1].default_value = 1
    def cubo(p):
        i = (np.array(p) - cx[:3] - .5); mx = np.array(CUBO.shape[1:4]) - 1; f_ = max(0, float(np.max(np.concatenate([-.5 - i, i - mx - .5])))); i = np.clip(i, 0, mx); a = np.floor(i).astype(int); b = np.minimum(a + 1, mx); w = i - a; r = 0
        for x, wx in ((a[0], 1 - w[0]), (b[0], w[0])):
            for y, wy in ((a[1], 1 - w[1]), (b[1], w[1])):
                for z, wz in ((a[2], 1 - w[2]), (b[2], w[2])): r = r + CUBO[:, x, y, z] * (wx * wy * wz)
        r = r * (1 - min(1, f_)) + FORA * min(1, f_); r = sobe(np.tensordot(WS, r, (0, 0)), 1.62, .62); return .20 * r + .80 * r.mean(-1, keepdims=True) * np.array((1.03, 1.0, .97)) * 1.24      # no boneco a luz é mais branca: roupa clara não pode parecer pele
    def acende(obs, p, liso=False):
        a = cubo(p)
        if liso: a = np.repeat((a.mean(0) * 1.6)[None], 6, 0)
        for o in obs:
            for i in range(6): o[f'a{i}'] = tuple(float(x) for x in a[i])
            o.update_tag()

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
    if v and v.get('item'): continue
    if not v: continue
    br = P / v['brilho'] if v.get('brilho') else None; mt = material(nome, imagem(P / v['textura']), 1, True, imagem(br) if br and br.exists() else None); fino = v.get('fino'); tx = np.array(mundo.Image.open(P / v['textura']).convert('RGBA').resize((128, 256), 0))[..., 3]; bx = 3 if fino else 4
    CX = dict(cabeca=[(0, 0, (-4, -8, -4), (8, 8, 8), 0), (32, 0, (-4, -8, -4), (8, 8, 8), .5)], corpo=[(16, 16, (-4, 0, -2), (8, 12, 4), 0), (16, 32, (-4, 0, -2), (8, 12, 4), .25)], direito=[(40, 16, (-2 if fino else -3, -2, -2), (bx, 12, 4), 0), (40, 32, (-2 if fino else -3, -2, -2), (bx, 12, 4), .25)],
              esquerdo=[(32, 48, (-1, -2, -2), (bx, 12, 4), 0), (48, 48, (-1, -2, -2), (bx, 12, 4), .25)], pdireita=[(0, 16, (-2, 0, -2), (4, 12, 4), 0), (0, 32, (-2, 0, -2), (4, 12, 4), .25)], pesquerda=[(16, 48, (-2, 0, -2), (4, 12, 4), 0), (0, 48, (-2, 0, -2), (4, 12, 4), .25)])
    obs = [(k, peca_malha(f'{nome}.{k}', x, mt, tx)) for k, x in CX.items()] + [(p['nome'], peca_malha(f"{nome}.{p['nome']}", [(*p['uv'], p['de'], p['tam'], p['infla'])], mt, tx)) for p in v.get('pecas') or []]; ad = []
    for d in v.get('adesivos') or []:
        me = bpy.data.meshes.new(d['nome']); x, y, z = d['x'], d['y'], d['z']; w, h_ = d['larg'], d['alt']; me.from_pydata([(-q[0] / 16, -q[1] / 16, q[2] / 16) for q in ((x, y + h_, z), (x + w, y + h_, z), (x + w, y, z), (x, y, z))], [], [(0, 1, 2, 3)]); me.uv_layers.new().data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); me.materials.append(material(d['nome'], imagem(P / d['arquivo']), 3, True)); o = bpy.data.objects.new(d['nome'], me); COL.objects.link(o); ad.append((d, o))
    # o que é todo transparente na textura nem entra na conta
    ELENCO[nome] = (v, obs, ad)
ITOB = {}
def item_malha(it):
    vs, uv, k = [], [], mod.lado
    if f'assets/minecraft/blockstates/{it}.json' in mundo.Z.namelist():
        for q, u, t, *_ in mod.faces(it, ()): vs += [tuple((x - .5) * .5 for x in p) for p in q]; uv += [((t % k + min(.9999, max(.0001, a))) / k, 1 - (t // k + min(.9999, max(.0001, b))) / k) for a, b in u]
    else:
        t = mod.textura('item/' + it); al = np.array(mod.fila[t])[..., 3] > 25; g = lambda x, y: 0 <= x < 16 and 0 <= y < 16 and al[y, x]; e = 1 / 32
        for y in range(16):
            for x in range(16):
                if not al[y, x]: continue
                x0, x1, y0, y1 = x / 16 - .5, (x + 1) / 16 - .5, .5 - (y + 1) / 16, .5 - y / 16; F = [((x0, y0, e), (x1, y0, e), (x1, y1, e), (x0, y1, e)), ((x1, y0, -e), (x0, y0, -e), (x0, y1, -e), (x1, y1, -e))]
                if not g(x - 1, y): F.append(((x0, y0, -e), (x0, y0, e), (x0, y1, e), (x0, y1, -e)))
                if not g(x + 1, y): F.append(((x1, y0, e), (x1, y0, -e), (x1, y1, -e), (x1, y1, e)))
                if not g(x, y - 1): F.append(((x0, y1, e), (x1, y1, e), (x1, y1, -e), (x0, y1, -e)))
                if not g(x, y + 1): F.append(((x0, y0, -e), (x1, y0, -e), (x1, y0, e), (x0, y0, e)))
                for f in F: vs += f; uv += [((t % k + (x + .5) / 16) / k, 1 - (t // k + (y + .5) / 16) / k)] * 4
    me = bpy.data.meshes.new(it); me.from_pydata(vs, [], [tuple(range(i, i + 4)) for i in range(0, len(vs), 4)]); me.uv_layers.new().data.foreach_set('uv', np.array(uv, 'f').ravel()); me.materials.append(MITEM); return me
MITEM = material('item', IM, 1, True); MIT = {}
def itens(q):
    for nome, it in ITENS.items():
        a = q['atores'].get(nome); pc = {} if a is None or a['p'][1] < -90 else a.get('pecas') or {}; tem = ITOB.setdefault(nome, {})
        for n, o in tem.items():
            if n not in pc and not o.hide_render: o.hide_render = True
        if not pc: continue
        W = np.eye(4); W[:3, 3] = a['p']; W = W @ gira(0, 180 - a['giro'], 0); tb = a.get('tomba')
        if tb: t = np.eye(4); t[:3, 3] = tb[3:6]; W = W @ t @ gira(tb[0], 0, 0) @ gira(0, tb[1], 0) @ gira(0, 0, tb[2])
        t = np.eye(4); t[1, 3] = -1.501; W = W @ np.diag([-1, -1, 1, 1.]) @ t; ob = []
        for n, u in pc.items():
            if u[6] < .01:
                if n in tem: tem[n].hide_render = True
                continue
            if n not in tem:
                if it not in MIT: MIT[it] = item_malha(it)
                tem[n] = bpy.data.objects.new(f'{nome}.{n}', MIT[it]); COL.objects.link(tem[n])
            o = tem[n]; o.hide_render = False; m = W @ mat(*u[3:6]) @ gira(0, 0, 180) @ gira(0, u[1], 0) @ gira(u[0], 0, 0) @ gira(0, 0, u[2]) @ np.diag([*u[6:9], 1.]); o.matrix_world = Matrix((B @ m).tolist())
            if LUZ: acende([o], m[:3, 3])
            else: o.color = (*[next((v for q_, v in CF['item'].items() if nome.startswith(q_)), 1.)] * 3, 0)
def luz_em(p):
    i = [min(n - 1, max(0, int(math.floor(a)) - o)) for a, o, n in zip(p, (mundo.X0, mundo.Y0, mundo.Z0), (mundo.NX, mundo.NY, mundo.NZ))]; return np.array(float(luzes[0][tuple(i)]) / 15), np.array(float(luzes[1][tuple(i)]) / 15)
VIRA = np.diag([-1., -1, 1, 1])                       # a virada do modelo já vai na malha: girar 180 graus exatos confunde o Blender e a peça some
def poe(o, m, some=False):
    if o.hide_render != some and len(o.data.polygons): o.hide_render = some
    if not len(o.data.polygons): o.hide_render = True
    if not some: o.matrix_world = Matrix((B @ m @ VIRA).tolist())
SOMB = []
def bonecos(q):
    SOMB.clear()
    for nome, (v, obs, ad) in ELENCO.items():
        a = q['atores'].get(nome); fora = a is None or a['p'][1] < -90
        if fora:
            for _, o in obs + ad: poe(o, None, True)
            continue
        W = np.eye(4); W[:3, 3] = a['p']; W = W @ gira(0, 180 - a['giro'], 0); tb = a.get('tomba')
        if tb: t = np.eye(4); t[:3, 3] = tb[3:6]; W = W @ t @ gira(tb[0], 0, 0) @ gira(0, tb[1], 0) @ gira(0, 0, tb[2])
        k = v.get('tamanho') or 1; t = np.eye(4); t[1, 3] = -1.501; W = W @ np.diag([-1, -1, 1, 1.]) @ np.diag([k, k, k, 1.]) @ t; r = a.get('respira') or 0; pc = a.get('pecas') or {}; mz = {}
        lz = v.get('luz', -1); b, s = luz_em((a['p'][0], a['p'][1] + 1.6 * k, a['p'][2])); cl = float(max(.72 + .28 * np.ravel(s)[0], .5)); cor = (cl * CF['pele'][0], cl * CF['pele'][1], cl * CF['pele'][2], a.get('brilho') or 0); SOMB.append((nome, a['p'], k))      # no boneco a luz é quase branca: roupa clara não pode parecer pele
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
        if LUZ: hc = (W @ mat(0, 8, 0))[:3, 3]; acende([o for _, o in obs if not o.hide_render], hc); acende([o for _, o in ad], hc, True)
        for d, o in ad:
            u = pc.get(d['nome']); some = u is None or u[6] < .01
            if not some: poe(o, mz[d['pai']] @ mat(*u[3:6]), False); o.color = (*cor[:3], u[6])
            else: poe(o, None, True)

# ---------- céu, sol e câmera
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; n = w.node_tree.nodes; bg = next(x for x in n if x.type == 'BACKGROUND'); bg.inputs[0].default_value = (*lin(FUNDO), 1); w.cycles.sampling_method = 'NONE'
if LUZ:                                                 # o céu é uma redoma pintada: se fosse o "mundo" do Blender, vazaria luz azul para dentro da casa
    bg.inputs[0].default_value = (0, 0, 0, 1); mc = bpy.data.materials.new('ceu'); n_, l_ = liga(mc); o_ = n_.new('ShaderNodeOutputMaterial'); bg2 = n_.new('ShaderNodeEmission'); ge = n_.new('ShaderNodeNewGeometry'); sx = n_.new('ShaderNodeSeparateXYZ'); mr = n_.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -20; mr.inputs[2].default_value = 330; mx = n_.new('ShaderNodeMix'); mx.data_type = 'RGBA'; l_.new(ge.outputs['Position'], sx.inputs[0]); l_.new(sx.outputs['Z'], mr.inputs[0]); l_.new(mr.outputs[0], mx.inputs[0]); l_.new(mx.outputs[2], bg2.inputs[0]); l_.new(bg2.outputs[0], o_.inputs[0]); CEU_N = (mx, bg2)
    v_, f_ = [], []; NR = 24
    for zz, rr in ((-120, 780), (0, 790), (60, 780), (180, 750), (330, 690), (560, 420), (640, 1)): v_ += [(rr * math.cos(k * 2 * math.pi / NR), rr * math.sin(k * 2 * math.pi / NR), zz) for k in range(NR)]
    for a_ in range(6): f_ += [(a_ * NR + k, (a_ + 1) * NR + k, (a_ + 1) * NR + (k + 1) % NR, a_ * NR + (k + 1) % NR) for k in range(NR)]
    me = bpy.data.meshes.new('ceu'); me.from_pydata(v_, [], f_); me.materials.append(mc); o = bpy.data.objects.new('ceu', me); COL.objects.link(o); o.visible_shadow = False
wn, wl = w.node_tree.nodes, w.node_tree.links; tc = wn.new('ShaderNodeTexCoord'); sx = wn.new('ShaderNodeSeparateXYZ'); wl.new(tc.outputs['Generated'], sx.inputs[0]); cr = wn.new('ShaderNodeValToRGB'); wl.new(sx.outputs['Z'], cr.inputs[0]); wl.new(cr.outputs[0], bg.inputs[0]); e_ = cr.color_ramp.elements; HO, CE = lin(np.array(CF['horizonte']) / 255), lin(np.array(CF['ceu']) / 255)
e_[0].position, e_[0].color = .0, (*HO, 1); e_[1].position, e_[1].color = .30, (*CE, 1); m_ = e_.new(.09); m_.color = (*(HO * .35 + CE * .65), 1)
def chapado(nome, cores_de_face=True):
    m = bpy.data.materials.new(nome); n, l = liga(m); o_ = n.new('ShaderNodeOutputMaterial'); v = n.new('ShaderNodeVertexColor'); v.layer_name = 'amb'; e = n.new('ShaderNodeEmission'); l.new(v.outputs[0], e.inputs[0]); l.new(e.outputs[0], o_.inputs[0]); return m
# nuvens: cada pontinho da imagem do jogo vira um bloco de 9 x 3,2 x 9
ni = np.array(mundo.Image.open(mundo.Z.open('assets/minecraft/textures/environment/clouds.png')).convert('RGBA'))[..., 3] > 10; NV, NF, NC = [], [], []; LA, AL, RA = 9., 3.2, 26; OX, OZ = CF.get('nuvem_de', (40, 90)); y0 = CF['nuvem']
for i in range(-RA, RA):
    for j in range(-RA, RA):
        if not ni[(j + OZ) % 256, (i + OX) % 256]: continue
        viz = lambda a, b: ni[(j + b + OZ) % 256, (i + a + OX) % 256]; x0, z0 = i * LA, j * LA
        F = [(((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1)), .90), (((0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)), 1.)]
        if not viz(-1, 0): F.append((((0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0)), .95))
        if not viz(1, 0): F.append((((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)), .95))
        if not viz(0, -1): F.append((((0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)), .97))
        if not viz(0, 1): F.append((((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1)), .97))
        for f, c_ in F: n0 = len(NV); NV += [(x0 + a * LA, -(z0 + b * LA), y0 + h_ * AL) for a, h_, b in f]; NF.append((n0, n0 + 1, n0 + 2, n0 + 3)); d_ = math.hypot(x0, z0); u_ = min(1, max(0, (d_ - 130) / 110)); NC += [tuple(lin(np.array((.985, .99, 1.)) * c_) * (1 - u_) + (HO * .5 + CE * .5) * u_) + (1,)] * 4
if NV:
    me = bpy.data.meshes.new('nuvens'); me.from_pydata(NV, [], NF); me.color_attributes.new('amb', 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', np.array(NC, 'f').ravel()); me.materials.append(chapado('nuvens')); NU = bpy.data.objects.new('nuvens', me); COL.objects.link(NU); NU.visible_shadow = False
if SH:
    sl_ = bpy.data.lights.new('sol', 'SUN'); sl_.energy = SH['forca'] * math.pi; sl_.color = SH['cor_sol']; sl_.angle = .006; so_ = bpy.data.objects.new('sol', sl_); COL.objects.link(so_); d_ = SH['sol']; so_.rotation_mode = 'QUATERNION'; from mathutils import Vector; so_.rotation_quaternion = Vector((d_[0], -d_[2], d_[1])).to_track_quat('Z', 'Y')
# sombra redonda
ms = bpy.data.materials.new('sombra'); n_, l_ = liga(ms); o_ = n_.new('ShaderNodeOutputMaterial'); mx = n_.new('ShaderNodeMixShader'); oi = n_.new('ShaderNodeObjectInfo'); l_.new(oi.outputs['Alpha'], mx.inputs[0]); l_.new(n_.new('ShaderNodeBsdfTransparent').outputs[0], mx.inputs[1]); e2 = n_.new('ShaderNodeEmission'); e2.inputs[0].default_value = (.012, .012, .02, 1); l_.new(e2.outputs[0], mx.inputs[2]); l_.new(mx.outputs[0], o_.inputs[0]); ms.surface_render_method = 'BLENDED'
md = bpy.data.meshes.new('disco'); md.from_pydata([(math.cos(a / 40 * 6.28319), math.sin(a / 40 * 6.28319), 0) for a in range(40)], [], [tuple(range(40))]); md.materials.append(ms); DIS = {}
ALT = {i: max((f[0][:, 1].max() for f in mod.faces(*nm)), default=0) for i, nm in enumerate(M.nomes) if nm[0] not in mundo.VAZIO}
def sombras():
    for o in DIS.values(): o.hide_render = True
    if SH: return                                       # com sol a sombra já é projetada
    for nome, p, k in SOMB:
        if nome.startswith('ic') or nome in CF.get('sem_sombra', ()): continue
        if nome not in DIS: DIS[nome] = bpy.data.objects.new('disco', md); COL.objects.link(DIS[nome])
        x, z = int(math.floor(p[0])) - mundo.X0, int(math.floor(p[2])) - mundo.Z0
        if not (0 <= x < mundo.NX and 0 <= z < mundo.NZ): continue
        y = int(math.floor(p[1] + .2)) - mundo.Y0
        while y >= 0 and (y >= mundo.NY or M.nomes[M.g[x, y, z]][0] in mundo.VAZIO or len(mod.faces(*M.nomes[M.g[x, y, z]])) < 5): y -= 1
        if y < 0: continue
        ch_ = y + mundo.Y0 + ALT.get(M.g[x, y, z], 1); d_ = p[1] - ch_
        if d_ > 9: continue
        o = DIS[nome]; o.hide_render = False; o.location = (p[0], -p[2], ch_ + .012); e = .56 * k * (1 + .05 * max(0, d_)); o.scale = (e, e, 1); o.color = (0, 0, 0, CF['sombra'] * max(0, 1 - max(0, d_) / 9))
RAIO = []
if CF.get('mar') is not None:          # mar em volta da ilha, até sumir na névoa
    R2 = 880; mv, mf_, mc_ = [], [], []; az = lin(np.array((62, 132, 236)) / 255)
    for a_ in range(64):
        for r0, r1 in zip((0, 60, 110, 160, 230, 320, 450), (60, 110, 160, 230, 320, 450, R2)):
            n0 = len(mv); q_ = [(r0, a_), (r1, a_), (r1, a_ + 1), (r0, a_ + 1)]; mv += [(r_ * math.cos(k_ * math.pi / 32), r_ * math.sin(k_ * math.pi / 32), CF['mar']) for r_, k_ in q_]; mf_.append((n0, n0 + 1, n0 + 2, n0 + 3)); mc_ += [tuple(az * (1 - u_) + HO * u_) + (1,) for u_ in (min(.97, max(0, (r_ - 90) / 320)) for r_, _ in q_)]
    me = bpy.data.meshes.new('mar'); me.from_pydata(mv, [], mf_); me.color_attributes.new('amb', 'FLOAT_COLOR', 'CORNER').data.foreach_set('color', np.array(mc_, 'f').ravel()); mm_ = chapado('mar'); SH and (lambda n, l, o_: l.new(espelho(n, l, o_.inputs[0].links[0].from_socket), o_.inputs[0]))(mm_.node_tree.nodes, mm_.node_tree.links, next(x for x in mm_.node_tree.nodes if x.type == 'OUTPUT_MATERIAL')); me.materials.append(mm_); COL.objects.link(bpy.data.objects.new('mar', me))
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); COL.objects.link(cam); sc.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.clip_start = .03; cd.clip_end = 900
def camera(q):
    x, y, z, g, i = q['cam'][:5]; m = np.eye(4); g, i = math.radians(g), math.radians(i); f = np.array((-math.sin(g) * math.cos(i), -math.sin(i), math.cos(g) * math.cos(i))); d = np.cross(f, (0, 1, 0)); d /= np.linalg.norm(d); u = np.cross(d, f); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = d, u, -f, (x, y + 1.62, z); cam.matrix_world = Matrix((B @ m).tolist()); cd.angle = math.radians(q.get('fov') or 70)

# ---------- partículas do jogo
VIDA = dict(heart=30, cherry_leaves=90, end_rod=60, glow=35, white_ash=60, ash=60, campfire_cosy_smoke=90, flame=28, note=20); TAM = dict(heart=.15, large_smoke=.35, campfire_cosy_smoke=.45, explosion=1.2, poof=.17, cloud=.2, angry_villager=.3, note=.25); BRILHA = {'flame', 'soul_fire_flame', 'end_rod', 'glow', 'lava', 'firework', 'totem_of_undying', 'electric_spark'}
PART, MP = [], {}
for i, q in enumerate(Q):
    for e in q.get('eventos') or []:
        p = e.split()
        if p[0] != 'particula' or (nm := p[1].replace('minecraft:', '')) not in SPR: continue
        if nm not in MP:
            try: im = mundo.Image.open(mundo.Z.open(f'assets/minecraft/textures/particle/{SPR[nm]}.png')).convert('RGBA')
            except KeyError: SPR.pop(nm); continue
            im = im.crop((0, 0, im.width, im.width)); im.save(TMP / f'_p_{nm}.png'); me = bpy.data.meshes.new(nm); me.from_pydata([(-.5, -.5, 0), (.5, -.5, 0), (.5, .5, 0), (-.5, .5, 0)], [], [(0, 1, 2, 3)]); me.uv_layers.new().data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1]); mt = material('p' + nm, imagem(TMP / f'_p_{nm}.png'), 3, True)
            me.materials.append(mt); MP[nm] = me
        o = bpy.data.objects.new(nm, MP[nm]); COL.objects.link(o); o.hide_render = True; g = zlib.crc32((e + str(i)).encode()); PART.append((o, nm, i, VIDA.get(nm, 18) * (.7 + .6 * (g % 100) / 100), np.array(list(map(float, p[2:5]))), np.array(list(map(float, p[5:8]))), TAM.get(nm, .13) * (.8 + .4 * (g // 100 % 100) / 100)))
def particulas(i, q):
    g, a = math.radians(q['cam'][3]), math.radians(q['cam'][4]); f = np.array((-math.sin(g) * math.cos(a), -math.sin(a), math.cos(g) * math.cos(a))); d = np.cross(f, (0, 1, 0)); d /= np.linalg.norm(d); u = np.cross(d, f)
    for o, nm, i0, vida, p, v, tam in PART:
        k = i - i0
        if not 0 <= k < vida: o.hide_render or setattr(o, 'hide_render', True); continue
        t = k * 20 / 30; at = .86; pos = p + v * (1 - at ** t) / (1 - at); x = k / vida; e = tam * (1 - .75 * x ** 2)
        if nm in ('white_ash', 'ash', 'cherry_leaves'): pos[1] -= .02 * t; e = tam
        elif nm in ('poof', 'cloud', 'smoke', 'large_smoke', 'flame', 'campfire_cosy_smoke'): pos[1] += .012 * t
        m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = d * e, u * e, -f * e, pos; o.hide_render = False; o.matrix_world = Matrix((B @ m).tolist()); c_ = (1.15,) * 3 if nm in BRILHA else (1., 1., 1.); o.color = (*c_, min(1, 3 * (1 - x)))
        if LUZ: acende([o], pos) if nm not in BRILHA | {'heart', 'angry_villager', 'note'} else [o.__setitem__(f'a{i_}', (1., 1., 1.)) for i_ in range(6)]

# ---------- gravação
import os
r = sc.render; EV = os.environ.get('MOTOR') == 'eevee'; r.engine = 'BLENDER_EEVEE' if EV else 'CYCLES'; k = sc.cycles; k.device = 'CPU'; k.samples = AM; k.use_adaptive_sampling = False; k.use_denoising = False; k.max_bounces = 0; k.diffuse_bounces = k.glossy_bounces = k.transmission_bounces = 0; k.transparent_max_bounces = 12; k.pixel_filter_type = 'BLACKMAN_HARRIS'; k.caustics_reflective = k.caustics_refractive = False
if EV: sc.eevee.taa_render_samples = AM; sc.eevee.use_raytracing = False; sc.eevee.shadow_ray_count = 1; sc.eevee.shadow_step_count = 2; sc.eevee.shadow_resolution_scale = .5
if SH: k.max_bounces = k.glossy_bounces = 1; k.transparent_max_bounces = 16; [setattr(m_.cycles, 'emission_sampling', 'NONE') for m_ in bpy.data.materials]      # só o sol é lâmpada: sem isto cada bloco vira uma e a imagem fica granulada e lenta
r.resolution_x, r.resolution_y, r.resolution_percentage = L, A, 100; r.use_persistent_data = True; sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = .55 if LUZ else 0; r.image_settings.file_format = 'PNG'; r.image_settings.compression = 10
print(f'cena montada em {time.time() - T0:.1f}s', flush=True)
for i in range(int(QS.split('-')[0]), int(QS.split('-')[1]) + 1) if '-' in QS else map(int, QS.split(',')):
    f = SAI / f'{i:05d}.png'
    if f.exists() and '-' in QS: continue
    t = time.time(); q = Q[i]; camera(q)
    if LUZ:
        luz_da_sala(i / 30); FEI.inputs[1].default_value = .0062 * sl.energy; NUVE.inputs[1].default_value = min(1, .12 + sl.energy / 4.2)
        for o, jn in RAIO: o.hide_render = not any(a <= i / 30 < b for a, b in jn)
    bonecos(q); itens(q); particulas(i, q); sombras()
    if SH:                                              # luz rebatida vem de sorteio e deixa granulado: fica só o sol e o espelho da água
        w.cycles_visibility.diffuse = w.cycles_visibility.transmission = False
        for o in COL.objects:
            if o.visible_diffuse and o.type != 'LIGHT': o.visible_diffuse = o.visible_transmission = False
    for a_ in AGUAS: a_.default_value = i / 30 * .55
    for o, qd in trocas:
        some = not any(a <= i < b for a, b in qd)
        if o.hide_render != some: o.hide_render = some
    r.filepath = str(f); bpy.ops.render.render(write_still=True); print(f'quadro {i}: {time.time() - t:.2f}s', flush=True)
