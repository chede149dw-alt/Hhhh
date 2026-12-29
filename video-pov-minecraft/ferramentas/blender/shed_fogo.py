"""Teste no Blender: o Shed descobre o fogo na mão. Boneco com rosto, cotovelo que dobra, cabelo em relevo.
Uso: python shed_fogo.py <pasta de saída> <quadros: a-b ou lista> [largura] [amostras]   (python com bpy instalado)"""
import bpy, math, random, sys, wave
import numpy as np
from mathutils import Matrix, Vector, Euler
from pathlib import Path
OUT = Path(sys.argv[1]); QS = sys.argv[2]; LARG = int(sys.argv[3]) if len(sys.argv) > 3 else 1920; AM = int(sys.argv[4]) if len(sys.argv) > 4 else 32
RAIZ = Path(__file__).resolve().parents[2]; TEX = OUT / 'tex'; FPS = 24; DUR = 6.6; FOGO = 1.45; FALA = 2.95
P = 1 / 16                                              # um pixel da skin
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.preferences.addon_enable(module='cycles')
sc = bpy.context.scene; COL = sc.collection; rnd = random.Random(5)
lin = lambda c: tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c)
hexa = lambda h: lin(tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))
suave = lambda t, a, b: (lambda x: x * x * (3 - 2 * x))(min(1, max(0, (t - a) / (b - a))))
def ch(t, *k):                                          # valor entre chaves, com arranque e freio
    if t <= k[0][0]: return k[0][1]
    for (a, x), (b, y) in zip(k, k[1:]):
        if t <= b: return x + (y - x) * suave(t, a, b)
    return k[-1][1]
def mola(t, t0, amp, f=3.2, d=5): return 0 if t < t0 else amp * math.exp(-d * (t - t0)) * math.sin(2 * math.pi * f * (t - t0))

# ---------- materiais
def mat(nome, cor=None, vcor=False, rug=.75, emis=0, img=None, sss=0, objcor=False):
    m = bpy.data.materials.new(nome); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; b = next(x for x in n if x.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = rug; b.inputs['Specular IOR Level'].default_value = .35
    if cor: b.inputs['Base Color'].default_value = (*hexa(cor), 1)
    fonte = None
    if vcor: a = n.new('ShaderNodeVertexColor'); a.layer_name = 'cor'; fonte = a.outputs['Color']
    if img: i = n.new('ShaderNodeTexImage'); i.image = bpy.data.images.load(str(img)); i.interpolation = 'Closest'; fonte = i.outputs['Color']
    if objcor: o = n.new('ShaderNodeObjectInfo'); fonte = o.outputs['Color']
    if fonte: l.new(fonte, b.inputs['Base Color'])
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.06, .03, .02); b.inputs['Subsurface Scale'].default_value = .5
    if emis:
        b.inputs['Emission Strength'].default_value = emis
        if fonte: l.new(fonte, b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value = (*hexa(cor), 1)
    return m
M_PELE = mat('skin', vcor=True, rug=.7, sss=.12)

# ---------- malhas feitas pixel a pixel
SK = bpy.data.images.load(str(RAIZ / 'cenas/elementos/skins/shed.png')); W, H = SK.size; PX = np.array(SK.pixels[:]).reshape(H, W, 4)[::-1].copy()
PALIDA = tuple(int('d6cdd8'[i:i + 2], 16) / 255 for i in (0, 2, 4))
for y in (11, 12): PX[y, 9:15, :3] = PALIDA              # tira olho, sobrancelha e boca pintados: agora são peças de verdade
PX[14, 11:13, :3] = PALIDA; PX[11, 8:16, :3] = PALIDA; PX[12, 8:16, :3] = PALIDA
def objeto(nome, vs, fs, cores=None, m=None, pai=None, suaviza=False):
    me = bpy.data.meshes.new(nome); me.from_pydata(vs, [], fs); o = bpy.data.objects.new(nome, me); COL.objects.link(o)
    if cores is not None:
        a = me.color_attributes.new('cor', 'FLOAT_COLOR', 'CORNER'); c = np.ones((len(me.loops), 4), 'f')
        for p, k in zip(me.polygons, cores): c[p.loop_start:p.loop_start + p.loop_total, :3] = k
        a.data.foreach_set('color', c.ravel())
    if m: me.materials.append(m)
    if pai: o.parent = pai
    if suaviza: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.update(); return o
def faces_caixa(u, v, w, h, d):
    """para cada face: (origem 3D, passo por coluna, passo por linha, colunas, linhas, u0, v0, normal). O boneco olha para -Y; origem no canto de baixo/esquerda/frente"""
    return [((0, 0, h), (1, 0, 0), (0, 0, -1), w, h, u + d, v + d, (0, -1, 0)), ((w, d, h), (-1, 0, 0), (0, 0, -1), w, h, u + 2 * d + w, v + d, (0, 1, 0)),
            ((0, d, h), (0, -1, 0), (0, 0, -1), d, h, u, v + d, (-1, 0, 0)), ((w, 0, h), (0, 1, 0), (0, 0, -1), d, h, u + d + w, v + d, (1, 0, 0)),
            ((0, d, h), (1, 0, 0), (0, -1, 0), w, d, u + d, v, (0, 0, 1)), ((0, 0, 0), (1, 0, 0), (0, 1, 0), w, d, u + d + w, v, (0, 0, -1))]
def caixa(nome, uv, tam, org, pai=None, bev=.35):
    w, h, d = tam; vs, fs, cs, ix = [], [], [], {}
    def vt(p):
        k = tuple(round(x, 3) for x in p)
        if k not in ix: ix[k] = len(vs); vs.append(tuple((a + b) * P for a, b in zip(p, org)))
        return ix[k]
    for o, du, dv, nc, nl, u0, v0, n in faces_caixa(*uv, w, h, d):
        for i in range(nc):
            for j in range(nl):
                q = [tuple(o[k] + du[k] * (i + a) + dv[k] * (j + b) for k in range(3)) for a, b in ((0, 0), (0, 1), (1, 1), (1, 0))]
                e1, e2 = Vector(q[1]) - Vector(q[0]), Vector(q[3]) - Vector(q[0])
                if e1.cross(e2).dot(Vector(n)) < 0: q.reverse()
                fs.append([vt(p) for p in q]); cs.append(lin(PX[v0 + j, u0 + i, :3]))
    ob = objeto(nome, vs, fs, cs, M_PELE, pai); b = ob.modifiers.new('b', 'BEVEL'); b.width = bev * P; b.segments = 3; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(60); return ob
def relevo(nome, uv, tam, org, esp, pai=None, pula=(), var=0):
    """a segunda camada da skin (cabelo, cachecol, alça) vira relevo de verdade: um bloquinho por pixel"""
    w, h, d = tam; vs, fs, cs = [], [], []; g = random.Random(3)
    for f, (o, du, dv, nc, nl, u0, v0, n) in enumerate(faces_caixa(*uv, w, h, d)):
        if f in pula: continue
        for i in range(nc):
            for j in range(nl):
                c = PX[v0 + j, u0 + i]
                if c[3] < .5: continue
                e = esp + var * g.random(); t = -.02; bi, bj = (.0, 1.0), (.0, 1.0)
                if i == 0: bi = (-esp, 1)
                if i == nc - 1: bi = (bi[0], 1 + esp)
                q0 = [tuple(o[k] + du[k] * (i + a) + dv[k] * (j + b) for k in range(3)) for a, b in ((bi[0], 0), (bi[0], 1), (bi[1], 1), (bi[1], 0))]
                s = len(vs); vs += [tuple((x[k] + n[k] * -t * -1 + org[k]) * P for k in range(3)) for x in q0] + [tuple((x[k] + n[k] * e + org[k]) * P for k in range(3)) for x in q0]
                F = [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]; fs += [tuple(s + a for a in z) for z in F]; cs += [lin(c[:3])] * 6
    ob = objeto(nome, vs, fs, cs, M_PELE, pai); bpy.context.view_layer.objects.active = ob; import bmesh; b = bmesh.new(); b.from_mesh(ob.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(ob.data); b.free()
    m = ob.modifiers.new('b', 'BEVEL'); m.width = .05 * P; m.segments = 2; return ob
def vazio(nome, loc=(0, 0, 0), pai=None): o = bpy.data.objects.new(nome, None); COL.objects.link(o); o.location = loc; o.parent = pai; return o

# ---------- boneco
raiz = vazio('raiz'); tronco = vazio('tronco', (0, 0, 12 * P), raiz); cab = vazio('cab', (0, 0, 12 * P), tronco)
caixa('corpo', (16, 16), (8, 12, 4), (-4, -2, 0), tronco); relevo('roupa', (16, 32), (8, 12, 4), (-4, -2, 0), .55, tronco)
caixa('crania', (0, 0), (8, 8, 8), (-4, -4, 0), cab, .45); relevo('cabelo', (32, 0), (8, 8, 8), (-4, -4, 0), .6, cab, pula=(5,), var=.35)
for n, uv, uv2, x in (('pD', (0, 16), (0, 32), -4), ('pE', (16, 48), (0, 48), 0)): caixa(n, uv, (4, 12, 4), (x, -2, 0), raiz); relevo(n + 'r', uv2, (4, 12, 4), (x, -2, 0), .3, raiz)
def braco(lado, uv, uv2, x):
    ad = bpy.data.armatures.new('arm' + lado); a = bpy.data.objects.new('arm' + lado, ad); COL.objects.link(a); a.parent = tronco; a.location = ((x + 2) * P, 0, 10.5 * P)
    bpy.context.view_layer.objects.active = a; bpy.ops.object.mode_set(mode='EDIT'); z = 5.6 * P
    b1 = ad.edit_bones.new('cima'); b1.head = (0, 0, 0); b1.tail = (0, 0, -z); b2 = ad.edit_bones.new('baixo'); b2.head = (0, 0, -z); b2.tail = (0, 0, -10.5 * P); b2.parent = b1; bpy.ops.object.mode_set(mode='OBJECT')
    for o in (caixa('br' + lado, uv, (4, 12, 4), (-2, -2, -10.5), a, .35), relevo('brr' + lado, uv2, (4, 12, 4), (-2, -2, -10.5), .3, a)):
        g1, g2 = o.vertex_groups.new(name='cima'), o.vertex_groups.new(name='baixo')
        for v in o.data.vertices: k = suave(-v.co.z / P, 4.0, 7.2); g1.add([v.index], 1 - k, 'REPLACE'); g2.add([v.index], k, 'REPLACE')
        m = o.modifiers.new('a', 'ARMATURE'); m.object = a; m.use_deform_preserve_volume = True
        o.modifiers.move(1, 0)
        s = o.modifiers.new('s', 'WEIGHTED_NORMAL')
    for p in a.pose.bones: p.rotation_mode = 'QUATERNION'
    return a
BD, BE = braco('D', (40, 16), (40, 32), -8), braco('E', (32, 48), (48, 48), 4)
def dobra(a, osso, rx, ry, rz):
    b = a.pose.bones[osso]; r = b.bone.matrix_local.to_3x3(); d = Euler([math.radians(v) for v in (rx, ry, rz)], 'XYZ').to_matrix(); b.rotation_quaternion = (r.inverted() @ d @ r).to_quaternion()

# ---------- rosto
def redondo(nome, w, h, esp, r, m, pai, loc, seg=6):
    """plaquinha de cantos redondos, em pixels, virada para a frente (-Y); origem no meio"""
    pts = [(sx * (w / 2 - r) + r * math.cos(a), sz * (h / 2 - r) + r * math.sin(a)) for q, (sx, sz) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))) for a in [math.pi / 2 * (q + i / seg) for i in range(seg + 1)]]
    n = len(pts); vs = [(x * P, -esp * P, z * P) for x, z in pts] + [(x * P, 0, z * P) for x, z in pts]
    o = objeto(nome, vs, [tuple(range(n))[::-1]] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)], None, m, pai); o.location = [v * P for v in loc]
    import bmesh; b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free()
    k = o.modifiers.new('b', 'BEVEL'); k.width = min(.08, esp * .45) * P; k.segments = 2; k.limit_method = 'ANGLE'; return o
BRANCO = mat('branco', '#f7f5fb', rug=.18, emis=.05); PRETO = mat('preto', '#0d0a12', rug=.8); LUZ = mat('luz', '#ffffff', emis=1.6); LID = mat('palp', '#cdc2d0', rug=.7); SOB = mat('sob', '#17131c', rug=.8)
IR = dict(D=mat('iD', '#f5b91c', rug=.15, emis=.5), E=mat('iE', '#2f7df0', rug=.15, emis=.5)); IR2 = dict(D=mat('iD2', '#ffe27a', emis=.35), E=mat('iE2', '#8cc4ff', emis=.35)); BLUSH = mat('blush', '#e08a94', rug=.9)
olho = {}
for l, x in (('D', -1.95), ('E', 1.95)):
    g = vazio('olho' + l, (x * P, -4.0 * P, 3.55 * P), cab); d = dict(g=g)
    d['b'] = redondo('b' + l, 2.25, 2.3, .10, .45, BRANCO, g, (0, 0, 0)); i = d['i'] = vazio('iris' + l, (0, 0, 0), g)
    redondo('i1' + l, 1.35, 1.75, .05, .42, IR[l], i, (0, -.10, 0)); redondo('i2' + l, .95, .55, .03, .25, IR2[l], i, (0, -.15, -.48)); redondo('pu' + l, .62, .95, .04, .28, PRETO, i, (0, -.155, .08)); redondo('br1' + l, .42, .42, .03, .18, LUZ, i, (-.3, -.2, .5)); redondo('br2' + l, .2, .2, .03, .09, LUZ, i, (.33, -.2, -.38))
    d['p'] = redondo('p' + l, 2.4, 2.4, .32, .4, LID, g, (0, 0, 0)); d['c'] = redondo('c' + l, 2.55, .34, .42, .14, SOB, g, (0, 0, 1.2)); d['pb'] = redondo('pb' + l, 2.4, 2.4, .30, .4, LID, g, (0, 0, 0))
    d['s'] = redondo('s' + l, 2.5, .62, .35, .2, SOB, cab, (x, -4.65, 5.5)); olho[l] = d
def malha_boca(n=20):
    vs = [(0, 0, 0)] * (4 * (n + 1)); fs = [(k * (n + 1) + i, k * (n + 1) + i + 1, (k + 1) * (n + 1) + i + 1, (k + 1) * (n + 1) + i) for k in range(3) for i in range(n)]; cs = [hexa('#2a0d16')] * (2 * n) + [hexa('#d8606e')] * n
    return objeto('boca', vs, fs, cs, mat('boca', vcor=True, rug=.4), cab), n
BOCA, NB = malha_boca(); BOCA.location = (0, -4.03 * P, 1.55 * P); DENTE = redondo('dente', 1.5, .3, .05, .1, BRANCO, cab, (0, -4.05, 1.7))
def boca(w, ab, so):
    """w largura, ab abertura, so sorriso (cantos para cima)"""
    v = []
    for k in (0, 1, 2, 3):
        for i in range(NB + 1):
            x = -1 + 2 * i / NB; c = math.sqrt(max(0, 1 - abs(x) ** 2.6)); e = so * (abs(x) ** 2 - .45); cima = e + (.07 + .22 * ab) * c * (1 - .7 * max(0, min(1, so * 1.4))); baixo = e - (.09 + ab) * c; meio = baixo + (cima - baixo) * .33
            z = (cima, (cima + meio) / 2, meio, baixo)[k]; v += [x * w / 2 * P, 0, z * P]
    BOCA.data.vertices.foreach_set('co', v); BOCA.data.update()

# ---------- voz -> abertura da boca
with wave.open(str(OUT / 'voz.wav')) as a: som = np.frombuffer(a.readframes(a.getnframes()), '<i2').astype('f') / 32768; SR = a.getframerate()
env = np.array([np.sqrt(np.mean(som[max(0, int((k / 100 - .02) * SR)):int((k / 100 + .025) * SR)] ** 2)) for k in range(int(len(som) / SR * 100))]); env = np.convolve(env / env.max(), [.25, .5, .25], 'same')
def voz(t): k = (t - FALA) * 100; return float(np.interp(k, range(len(env)), env)) if 0 <= k < len(env) else 0.

# ---------- fogo de bloquinhos
CUBO = bpy.data.meshes.new('cubo'); CUBO.from_pydata([(x, y, z) for x in (-.5, .5) for y in (-.5, .5) for z in (-.5, .5)], [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
MF = mat('fogo', objcor=True, emis=1, rug=1); nt = MF.node_tree; oi = next(n for n in nt.nodes if n.type == 'OBJECT_INFO'); nt.links.new(oi.outputs['Alpha'], next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength']); pb_ = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'); nt.links.remove(pb_.inputs['Base Color'].links[0]); pb_.inputs['Base Color'].default_value = (.02, .01, .005, 1); CUBO.materials.append(MF)      # o fogo só brilha, não recebe luz (senão fica rosa)
NF = 190; FG = []
for i in range(NF):
    o = bpy.data.objects.new(f'f{i}', CUBO); COL.objects.link(o); vida = rnd.uniform(.38, .78); FG.append((o, rnd.random() * vida, vida, rnd.random() ** .6, rnd.random() * 6.28, rnd.uniform(.7, 1.25), rnd.uniform(-1, 1), i < 34))
CORES = [(0, hexa('#ffe25a'), 2.6), (.2, hexa('#ffb81c'), 2.0), (.45, hexa('#ff7a06'), 1.5), (.75, hexa('#ee4604'), 1.0), (1, hexa('#8a2206'), .5)]
def cor_fogo(x):
    for (a, c, e), (b, d, f) in zip(CORES, CORES[1:]):
        if x <= b: k = (x - a) / (b - a); return [c[i] + (d[i] - c[i]) * k for i in range(3)] + [e + (f - e) * k]
    return [*CORES[-1][1], 1]
def luz(nome, tipo, loc, cor, en, tam=1, alvo=None):
    d = bpy.data.lights.new(nome, tipo); d.energy = en; d.color = hexa(cor); o = bpy.data.objects.new(nome, d); COL.objects.link(o); o.location = loc
    if tipo == 'AREA': d.size = tam
    else: d.shadow_soft_size = tam
    if alvo: o.rotation_euler = (Vector(alvo) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return o
LF = luz('fogo', 'POINT', (0, 0, 0), '#ff8a32', 0, .13)
luz('lua', 'AREA', (3.4, 3.6, 4.6), '#7fa8ff', 520, 1.6, (0, 0, 1.4)); luz('ceu', 'AREA', (-3, -4.5, 5), '#9fb0ea', 210, 4, (0, 0, 1.3)); luz('recorte', 'AREA', (-3.2, 2.6, 2.6), '#46d6c4', 260, 1.0, (0, 0, 1.5))

# ---------- rua destruída
MB = {}
def bloco(tex, x, y, z, giro=0, esc=1, incl=(0, 0)):
    if tex not in MB:
        me = bpy.data.meshes.new(tex); f = [((-.5, -.5, -.5), (1, 0, 0), (0, 0, 1)), ((.5, .5, -.5), (-1, 0, 0), (0, 0, 1)), ((.5, -.5, -.5), (0, 1, 0), (0, 0, 1)), ((-.5, .5, -.5), (0, -1, 0), (0, 0, 1)), ((-.5, -.5, .5), (1, 0, 0), (0, 1, 0)), ((-.5, .5, -.5), (1, 0, 0), (0, -1, 0))]
        vs = []; fs = []; k = {}
        for o, a, b in f:
            q = []
            for s, t in ((0, 0), (1, 0), (1, 1), (0, 1)):
                p = tuple(round(o[i] + a[i] * s + b[i] * t, 3) for i in range(3))
                if p not in k: k[p] = len(vs); vs.append(p)
                q.append(k[p])
            fs.append(q)
        me.from_pydata(vs, [], fs); uv = me.uv_layers.new(); 
        for p in me.polygons:
            for l, c in zip(p.loop_indices, ((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[l].uv = c
        me.materials.append(mat(tex, img=TEX / f'{tex}.png', rug=.85)); o0 = bpy.data.objects.new('m' + tex, me); COL.objects.link(o0); m = o0.modifiers.new('b', 'BEVEL'); m.width = .025; m.segments = 2
        MB[tex] = bpy.data.meshes.new_from_object(o0.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o0)
    o = bpy.data.objects.new('bl', MB[tex]); COL.objects.link(o); o.location = (x, y, z); o.scale = (esc,) * 3; o.rotation_euler = (incl[0], incl[1], giro); return o
g = random.Random(8); PAR = ['stone_bricks'] * 5 + ['mossy_stone_bricks'] * 3 + ['cracked_stone_bricks'] * 3 + ['cobblestone', 'mossy_cobblestone']; CH = ['cobblestone'] * 3 + ['gravel', 'andesite', 'stone', 'mossy_cobblestone', 'moss_block', 'coarse_dirt']
for x in range(-7, 8):
    for y in range(-4, 17): bloco(g.choice(CH), x, y, -.5 + g.choice((0, 0, 0, .02, -.03)), g.choice((0, 1, 2, 3)) * math.pi / 2)
for lado in (-1, 1):
    for y in range(-1, 17):
        alt = 6 + int(2.5 * math.sin(y * 1.3 + lado)) + g.randint(-1, 1)
        for z in range(alt):
            jan = y % 4 in (1, 2) and z % 3 == 1
            if not jan and not (z > alt - 3 and g.random() < .35): bloco(g.choice(PAR), lado * (4 + (y > 6)), y, z + .5, g.choice((0, 2)) * math.pi / 2)
            elif jan: bloco('deepslate_bricks', lado * (5 + (y > 6)), y, z + .5)
for x in range(-5, 6):
    for z in range(max(2, 7 - abs(x) + g.randint(-1, 1))): bloco(g.choice(PAR), x, 16, z + .5)
for _ in range(46):
    x = g.choice((-1, 1)) * g.uniform(1.7, 3.4); e = g.uniform(.18, .55); bloco(g.choice(PAR), x, g.uniform(.8, 11), e * .42, g.uniform(0, 3), e, (g.uniform(-.4, .4), g.uniform(-.4, .4)))
BRASA = mat('lamp', '#ffb45a', emis=14); FERRO = mat('ferro', '#1b1d24', rug=.5)
def lampiao(x, y, z):
    for m, s, dz in ((BRASA, (.2, .2, .26), 0), (FERRO, (.27, .27, .05), .15), (FERRO, (.27, .27, .05), -.15), (FERRO, (.12, .12, .1), .22)):
        me = CUBO.copy(); me.materials.clear(); me.materials.append(m); o = bpy.data.objects.new('l', me); COL.objects.link(o); o.location = (x, y, z + dz); o.scale = s
    luz('lp', 'POINT', (x, y - .3, z), '#ff9d45', 38, .15)
for x, y in ((-2.9, 5.2), (2.8, 7.6), (-3.0, 11)):
    for z in range(2): bloco('oak_log', x, y, z + .5, 0, 1)
    lampiao(x, y, 2.2)
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (*hexa('#1d2b52'), 1); bg.inputs[1].default_value = .42
CINZA = [(bpy.data.objects.new(f'c{i}', CUBO), rnd.uniform(-2.4, 2.4), rnd.uniform(-1.2, 5), rnd.uniform(0, 3.4), rnd.uniform(.006, .018), rnd.uniform(0, 6)) for i in range(70)]
for c in CINZA: COL.objects.link(c[0])

# ---------- câmera
cd = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cd); COL.objects.link(cam); sc.camera = cam; cd.lens = 50; cd.dof.use_dof = True; cd.dof.aperture_fstop = 1.6
S = math.sin
def pose(t):
    fg = ch(t, (FOGO - .02, 0), (FOGO + .10, 1.9), (FOGO + .55, 1.0), (DUR, .92)) if t > FOGO - .02 else 0
    susto = ch(t, (FOGO, 0), (FOGO + .12, 1), (FOGO + .9, .75), (FALA + 1.4, .35), (DUR, .1)); v = voz(t); resp = S(t * 2.6)
    fim = suave(t, FALA + 1.55, FALA + 2.1)                                 # ISSO: olha para a câmera; depois sorri
    ri = suave(t, FALA + 2.35, FALA + 2.75); cur = 1 - suave(t, FOGO, FOGO + .1)
    # corpo: antecipa, leva o susto para trás e volta
    tronco.rotation_euler = [math.radians(x) for x in (ch(t, (0, 3), (FOGO - .1, 6), (FOGO + .16, -9), (FOGO + .8, -2), (FALA + 1.5, 1), (DUR, -1)) + mola(t, FOGO + .1, 2.4) + .7 * resp, 1.2 * S(t * 1.3), ch(t, (0, 6), (FOGO, 9), (FOGO + .2, -3), (DUR, 2)))]
    tronco.scale = (1, 1 + .012 * resp, 1 + .006 * resp); raiz.location = (0, 0, 0)
    cx = ch(t, (0, 14), (FOGO - .15, 19), (FOGO + .14, -12), (FOGO + .75, 3), (FALA + .2, 9), (FALA + 1.5, 10), (FALA + 1.95, -1), (DUR, -3)) + mola(t, FOGO + .1, 5) - 3.2 * v
    cz = ch(t, (0, -20), (FOGO, -25), (FOGO + .14, -10), (FOGO + .8, -21), (FALA + 1.45, -22), (FALA + 1.95, 5), (DUR, 7)); cy = ch(t, (0, -3), (FOGO, -8), (FOGO + .2, 4), (FOGO + 1, 6), (FALA + 1.5, 7), (FALA + 2.1, -5), (DUR, -8)) + 1.5 * S(t * 1.7)
    cab.rotation_euler = [math.radians(x) for x in (cx, cy, cz)]
    # braço do fogo (direito do Shed): sobe com a mão virada para cima
    so = ch(t, (0, .82), (.7, 1)); rec = ch(t, (FOGO, 0), (FOGO + .13, 1), (FOGO + .9, .15), (DUR, 0))
    dobra(BD, 'cima', -30 * so + 14 * rec + 1.2 * resp, 27 + 10 * rec, 0); dobra(BD, 'baixo', -100 * so - 6 * rec + mola(t, FOGO, 5) + 1.4 * S(t * 3.1), 9, 0)
    el = suave(t, FOGO + .02, FOGO + .22) * (1 - suave(t, FOGO + .9, FOGO + 1.5)); ab = suave(t, FALA + 1.5, FALA + 1.9)
    dobra(BE, 'cima', -8 - 34 * el - 16 * ab + 1.2 * resp, -5 - 26 * el - 12 * ab, 0); dobra(BE, 'baixo', -14 - 62 * el - 58 * ab, 0, 0)
    bpy.context.view_layer.update()
    # rosto
    pis = 0
    for tp in (.62, FALA - .32, FALA + 1.62, DUR - .55): pis = max(pis, 1 - abs(t - tp) / .085) if abs(t - tp) < .085 else pis
    ox = ch(t, (0, -.24), (FOGO, -.26), (FOGO + .1, -.12), (FOGO + .7, -.28), (FALA + 1.4, -.28), (FALA + 1.75, .02), (DUR, 0)); oz = ch(t, (0, -.2), (FOGO, -.22), (FOGO + .1, .05), (FOGO + .8, -.10), (FALA + 1.4, -.12), (FALA + 1.75, .04), (DUR, .02))
    for l, sg in (('D', -1), ('E', 1)):
        d = olho[l]; e = 1 + .16 * susto; d['g'].scale = (1 + .05 * susto, 1, e); d['i'].location = (ox * P, 0, oz * P); d['i'].scale = (1 - .16 * susto, 1, 1 - .16 * susto)
        L = max(pis, ch(t, (0, .26), (FOGO - .1, .34), (FOGO + .08, 0), (FALA, .06), (DUR, .16)) + .12 * ri); hh = 2.4 * L; d['p'].scale = (1, 1, max(.02, L)); d['p'].location = (0, 0, (1.2 - hh / 2) * P); d['c'].location = (0, 0, (1.17 - hh * .93) * P)
        B = max(.02, .26 * ri + .05 * cur); d['pb'].scale = (1, 1, B); d['pb'].location = (0, 0, (-1.2 + 1.2 * B) * P)
        sb = ch(t, (0, -.15), (FOGO - .1, -.3), (FOGO + .1, 1.0), (FOGO + .9, .62), (FALA + 1.5, .45), (DUR, .30)) + .25 * v + (.45 * fim * (1 if l == 'E' else -.35)); d['s'].location = (sg * 1.95 * P, -4.66 * P, (5.42 + sb) * P); d['s'].rotation_euler = (0, math.radians(-sg * (ch(t, (0, 9), (FOGO, 12), (FOGO + .1, -13), (FALA + 1.4, -9), (DUR, 3)))), 0)
    o_ = ch(t, (FOGO + .02, 0), (FOGO + .12, 1.0), (FOGO + .7, .5), (FALA - .15, .12), (FALA, 0)) if t > FOGO else 0; ab_ = max(o_ * .95, v * 1.05 + (.05 if FALA < t < FALA + 2.4 else 0), .62 * ri)
    boca(1.55 + .1 * v + 1.15 * ri - .35 * o_, ab_, -.10 * cur + .62 * ri + .04 - .5 * o_); DENTE.scale = (.62 + .75 * ri, 1, max(.01, min(1, ab_ * 1.3 - .1))); DENTE.location = (0, -4.05 * P, (1.62 + .05 - .22 * ri + .1 * ab_) * P); DENTE.hide_render = ab_ < .25
    # fogo na mão
    bpy.context.view_layer.update(); mao = BD.matrix_world @ BD.pose.bones['baixo'].matrix @ Vector((0, 4.9 * P + .055, 0))
    for o, f0, vida, r, a, tam, gir, base in FG:
        q = (t - FOGO + f0) % vida / vida; nasc = t - q * vida
        if fg <= 0 or nasc < FOGO - .03: o.location = (0, 0, -50); o.scale = (.001,) * 3; continue
        rr = (.10 + .03 * fg) * r * (1 - q) ** .7 * (1 + .9 * S(min(1, q * 1.8) * 3.14)); an = a + q * 1.6 * gir; hz = q ** .85 * (.44 + .22 * (1 - r)) * (.55 + .5 * fg) * tam
        o.location = (mao.x + rr * math.cos(an) + .03 * S(t * 7 + a + hz * 7) * q, mao.y + rr * math.sin(an), mao.z - .03 + hz); s = .060 * tam * (1 - q) ** .75 * (.7 + .4 * fg) * (1.25 if base else 1) * min(1, q * 9 + .3); o.scale = (s, s, s * 1.12); o.rotation_euler = (gir * q * 2, a, gir * t * 1.5); o.color = cor_fogo(min(1, q * .95 + .42 * r * (.3 + q)))
    LF.location = (mao.x + .03, mao.y - .10, mao.z + .27); LF.data.energy = 25 * fg * (1 + .13 * S(t * 23) + .09 * S(t * 37.7 + 1))
    for i, (o, x, y, z, s, a) in enumerate(CINZA):
        zz = (z + t * (.10 + .05 * S(a))) % 3.4; o.location = (x + .12 * S(t * .8 + a), y, zz); o.scale = (s,) * 3; o.rotation_euler = (t + a, a, t); quente = i % 3 == 0 and t > FOGO; o.color = (*hexa('#ff8a2a' if quente else '#8fa0c8'), 5 if quente else .35)
    # câmera: chega devagar, treme na explosão
    k = suave(t, 0, DUR); tr = .012 * math.exp(-5 * max(0, t - FOGO)) if t > FOGO else 0; ori = Vector((.42 - .34 * k + tr * S(t * 90), -3.25 + .52 * k, 1.66 - .02 * k + tr * S(t * 73))); alvo = Vector((-.15 + .05 * k, -.1, 1.60)); cam.location = ori; cam.rotation_euler = (alvo - ori).to_track_quat('-Z', 'Y').to_euler(); cam.rotation_euler.z += tr * S(t * 60) * .3; cd.dof.focus_distance = (Vector((0, -.25, 1.72)) - ori).length

# ---------- render
r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = AM; c.use_adaptive_sampling = True; c.adaptive_threshold = .03; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 5; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.sample_clamp_indirect = 4; c.caustics_reflective = c.caustics_refractive = False
r.resolution_x = LARG; r.resolution_y = LARG * 9 // 16; r.resolution_percentage = 100; r.fps = FPS; r.use_persistent_data = True; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = .55; r.image_settings.file_format = 'PNG'; r.threads_mode = 'AUTO'
lista = range(int(QS.split('-')[0]), int(QS.split('-')[1]) + 1) if '-' in QS else [int(x) for x in QS.split(',')]
import time
for q in lista:
    f = OUT / 'q' / f'{q:05d}.png'
    if f.exists() and '-' in QS: continue
    t0 = time.time(); sc.frame_set(q); pose(q / FPS); r.filepath = str(f); bpy.ops.render.render(write_still=True); print(f'quadro {q}: {time.time() - t0:.1f}s', flush=True)
