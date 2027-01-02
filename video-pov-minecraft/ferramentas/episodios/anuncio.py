"""ANÚNCIO do Estúdio Bloco: Shed, Mel e Juca apresentam, em terceira pessoa. O fim é a alavanca do preço, que abre o alçapão embaixo do próprio Juca.
Os trechos dos vídeos e a cartela entram depois, com ferramentas/trechos.py (lista em trechos.json). Falas de mentira enquanto não existir cenas/anuncio/vozes/reais."""
import sys, os; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola, trilha, jogo, zlib
from escola import boneca
JOGO = bool(os.environ.get('JOGO')); Brilho.quieto = 1; CORES.update(mel=('#b23be0', .74), eu=('#e0314a', .74), juca=('#2aa35c', .74))
DUR = 47.0; ep = Episodio('anuncio', sys.argv[1], DUR, 52); som = ep.som; SA = ep.saida; sk = RAIZ / 'cenas'; VZ = ep.V
TEXTO = [('mel', .35, 'Bobão... eles acham que a gente foi feito NA MÃO!'), ('eu', 3.8, 'Ué... e não foi?'), ('juca', 5.6, 'Foi feito CONVERSANDO!'), ('mel', 7.55, 'Você conta a ideia. Ele monta o cenário, anima e GRAVA!'), ('juca', 11.3, 'Com a SUA skin!'),
         ('eu', 12.78, 'Mas precisa saber editar?'), ('mel', 14.75, 'Você não sabe nada, bobão. E olha a gente aqui!'), ('juca', 18.1, 'Tem aventura! Tem drama! Tem EU virando GALINHA!'), ('mel', 22.4, 'Essa parte não precisava.'), ('eu', 24.3, 'E quanto custa?'), ('juca', 25.6, 'Sessenta reais. Uma vez SÓ!'),
         ('mel', 28.1, 'Só precisa ter o Minecraft Java e o Claude pago.'), ('juca', 31.5, 'Estúdio Bloco! Toca no LINK!'), ('mel', 33.9, 'Corre lá, bobão! Antes que o Juca aperte a alavanca e fique mais CARO!'), ('juca', 38.1, 'Essa aqui?'), ('juca', 39.75, 'AAAAAH!'), ('mel', 42.0, 'O preço continua o mesmo.')]
CAI, PUXA, CARTELA = 39.7, 39.25, 44.0
def falas_de_mentira():
    import subprocess; F = []
    for q in ('mel', 'eu', 'juca'):
        pal, t = [], .1
        for quem, ini, tx in TEXTO:
            if quem != q: continue
            a = t
            for w in tx.split(' '): d = .09 + .052 * len(w.strip('.,!?')); pal.append([w, round(t, 3), round(t + d, 3)]); t += d + .045 + (.32 if '...' in w else .16 if w[-1] in ',!.' else 0)
            F.append((q, ini, q, a - .05, t + .12)); t += .8
        if not (VZ / 'reais').exists(): (VZ / f'{q}.json').write_text(json.dumps(pal, ensure_ascii=False)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(t + .5), '-b:a', '32k', str(VZ / f'{q}.mp3')], check=True)
    if (VZ / 'reais').exists(): R_ = json.loads((VZ / 'reais').read_text()); F = [(q, i, q, *x) for q in R_ for i, x in zip([i for w, i, _ in TEXTO if w == q], R_[q])]
    return sorted(F, key=lambda f: f[1])
VZ.mkdir(parents=True, exist_ok=True); FALAS = falas_de_mentira()
for f in FALAS: ep.fala(*f, .13, .08)
V = lambda x, y, z: (x, y - 60, z); S = math.sin
MX, MZ, HX, HZ, JX, JZ, AX, AZ = 0., 2.05, -1.15, 2.15, 1.5, 2.5, 2.42, 2.5          # Mel, Shed, Juca (em cima do alçapão) e a alavanca. +x fica na ESQUERDA da tela
# ---------------------------------------------------------------- câmeras: cada fala com o seu ângulo
def P(de, ate, c0, c1, a0, a1, f0, f1=None, mao=.25): n = ate - de; ep.plano(de, ate, [(de + n * i / 12, tuple((V(*[p + (q - p) * (i / 12) ** 1. for p, q in zip(c0, c1)])))) for i in range(13)], [(de + n * i / 12, V(*[p + (q - p) * i / 12 for p, q in zip(a0, a1)])) for i in range(13)], [(de, f0), (ate, f1 or f0)], mao)
P(0, 3.75, (-2.35, 1.80, -.10), (-2.15, 1.74, .22), (-.30, 1.36, 2.1), (-.24, 1.40, 2.1), 50, 46)          # por cima do ombro do Shed
P(3.75, 5.45, (.25, 1.58, .05), (.12, 1.58, .22), (-1.05, 1.42, 2.15), (-1.05, 1.44, 2.15), 48)          # cara do Shed, pelo lado da Mel
P(5.45, 7.48, (.75, .55, -2.0), (1.0, .65, -1.45), (.75, 1.75, 2.6), (1.15, 1.65, 2.6), 62, 58)          # de baixo: Juca chega correndo
P(7.48, 11.2, (.16, 1.50, -.45), (.10, 1.52, -.10), (.0, 1.36, 2.05), (.0, 1.40, 2.05), 50)          # Mel de frente
P(11.2, 12.7, (2.75, 1.42, .10), (2.45, 1.46, .10), (1.5, 1.38, 2.5), (1.5, 1.42, 2.5), 50)          # Juca, pela esquerda
P(12.7, 14.68, (-2.1, 1.25, -.05), (-1.95, 1.32, .05), (-1.05, 1.40, 2.15), (-1.05, 1.44, 2.15), 48)          # Shed, pela direita
P(14.68, 18.0, (-.62, 1.30, -2.35), (-.60, 1.40, -1.75), (-.60, 1.34, 2.1), (-.60, 1.36, 2.1), 50)          # Mel e Shed
P(18.0, 22.2, (1.5, 1.4, .6), (1.5, 1.4, .8), (1.5, 1.4, 2.5), (1.5, 1.4, 2.5), 52)          # coberto pelos trechos
P(22.2, 24.15, (.0, 1.54, .22), (.0, 1.54, .42), (.0, 1.46, 2.05), (.0, 1.49, 2.05), 48)          # Mel, séria
P(24.15, 25.45, (-.05, 1.46, .05), (-.15, 1.48, .18), (-1.08, 1.42, 2.15), (-1.08, 1.44, 2.15), 48)
P(25.45, 28.0, (1.25, .70, -3.0), (1.0, .85, -2.4), (.55, 2.15, 3.6), (.45, 2.35, 3.6), 62, 60)          # de baixo, com a placa e o preço
P(28.0, 31.4, (-1.15, 1.46, -.05), (-.90, 1.50, .05), (-.02, 1.38, 2.05), (.0, 1.42, 2.05), 48)          # Mel, três quartos
P(31.4, 33.8, (.18, .90, -4.6), (.18, 1.10, -3.7), (.18, 2.05, 3.2), (.18, 1.98, 3.2), 58)          # os três e a placa
P(33.8, 38.0, (-.35, 1.58, -2.3), (-.05, 1.56, -1.75), (.98, 1.34, 2.3), (1.06, 1.30, 2.3), 52, 50)          # Mel na frente, Juca indo para a alavanca
P(38.0, 39.45, (1.15, 1.42, -.70), (1.45, 1.38, -.25), (1.80, 1.22, 2.5), (1.80, 1.18, 2.5), 52)          # Juca e a alavanca
P(39.45, 41.3, (.75, 2.45, -.75), (.95, 2.65, -.35), (1.72, .80, 2.5), (1.72, .40, 2.5), 58)          # de cima: o chão abre
P(41.3, DUR, (-.42, 1.25, -2.55), (-.42, 1.38, -1.95), (-.42, 1.34, 2.1), (-.42, 1.38, 2.1), 50)          # Mel e Shed olham o buraco e depois a câmera
# ---------------------------------------------------------------- gente
def ato(n, *a): ATOS[n] = a; GESTOS['_v_' + n] = lambda t: (list(a[0]), list(a[1]))
ato('puxa', [-78, -4, 2], [6, 0, -12], (-4, 4), (4, 0), (4, 0, 3)); ato('vitoria', [-160, 0, 16], [-20, 8, -14], (-5, 5), (-2, 2), (-6, 0, 6)); ato('segredo', [-96, 38, 0], [-20, 10, -8], (3, -3), (7, 0), (2, 0, 7)); ato('chapa', [-30, -4, 30], [-30, 4, -30], (3, -3), (0, 0), (0, 0, 8)); ato('link', [-52, 2, 12], [-52, -2, -12], (-4, 4), (4, 0), (4, 0, 5)); ato('despenca', [-168, 0, 24], [-168, 0, -24], (12, -12), (-4, 0), (-22, 0, 0)); ato('peito', [-58, -46, 0], [-20, 8, -10], (-3, 3), (-2, 2), (-3, 0, 6))
mel = vivo(ep, 'mel', boneca(SA, lisa(sk / 'moca/skin.png', SA / 's_mel.png'), 'mel'), luz=14); mel.onde = [(0, V(MX, 60, MZ)), (41.25, V(MX, 60, MZ)), (41.3, V(MX + .12, 60, MZ)), (99, V(MX + .12, 60, MZ))]
mel.giro = [(0, 106), (3.75, 106), (5.35, 106), (5.75, 285), (7.4, 285), (7.48, 178), (11.2, 178), (11.4, 285), (12.8, 285), (12.95, 110), (16.0, 118), (16.6, 176), (18.0, 176), (22.2, 180), (24.1, 180), (24.2, 110), (25.4, 110), (25.6, 285), (28.0, 285), (28.02, 190), (31.4, 190), (33.8, 180), (33.85, 168), (38.0, 168), (39.4, 290), (41.3, 305), (41.75, 305), (42.1, 180), (99, 180)]
mel.olha = [(0, (0, 0)), (41.3, (24, 0)), (41.7, (24, 0)), (42.2, (0, 0)), (99, (0, 0))]; mel.inclina = [(0, 0), (99, 0)]; mel.cor = [(0, .2), (99, .2)]; mel.feliz = [(10.2, 11.1), (17.2, 17.9), (43.3, 43.9)]; mel.sem_piscar = [(22.2, 23.9)]
mel.atua = [(0, .9, 'segredo', 9), (16.2, 17.9, 'chapa', 9), (22.2, 24.1, 've', 9), (39.6, 41.9, 'susto', 9)]
def sem_boca(arq): im = Image.open(arq).convert('RGBA'); [im.putpixel((x, 15), im.getpixel((10, 15))) for x in (11, 12)]; im.save(arq); return arq
shed = vivo(ep, 'shed', boneca(SA, sem_boca(lisa(sk / 'voce/skin.png', SA / 's_shed.png')), 'shed3', '#f4cbb0', '#4a4258', semente=44), luz=14); shed.voz = 'eu'; shed.onde = [(0, V(HX, 60, HZ)), (99, V(HX, 60, HZ))]
shed.giro = [(0, 276), (3.72, 276), (3.76, 226), (5.4, 226), (5.45, 268), (11.2, 268), (12.8, 262), (12.85, 200), (14.5, 210), (14.6, 262), (16.3, 262), (16.8, 180), (18, 180), (24.1, 262), (24.15, 225), (25.4, 225), (25.5, 262), (31.3, 262), (31.4, 184), (33.7, 184), (33.8, 262), (41.3, 285), (42.2, 285), (42.9, 184), (99, 184)]
shed.olha = [(0, (0, 0)), (41.3, (22, 0)), (42.2, (22, 0)), (42.9, (0, 0)), (99, (0, 0))]; shed.inclina = [(0, 0), (99, 0)]; shed.cor = [(0, .2), (99, .2)]; shed.sem_piscar = [(39.6, 42)]
shed.atua = [(5.45, 7.4, 'susto', 9), (16.4, 17.9, 'encolhe', 9), (39.6, 42.3, 'susto', 9), (42.6, 99, 'encolhe', 9)]
juca = vivo(ep, 'juca', boneca(SA, lisa(sk / 'poderes/juca-skin.png', SA / 's_juca.png'), 'juca', '#d2b6ae', '#1c1a18', semente=48), luz=14)
def jy(t): u = max(0, t - CAI - .12); return -min(5.5, 9 * u * u)
juca.onde = [(0, V(5.6, 60, 3.4)), (5.0, V(5.6, 60, 3.4)), (5.95, V(JX, 60, JZ)), (CAI + .11, V(JX, 60, JZ))] + [(CAI + .12 + i / 30, V(JX, 60 + jy(CAI + .12 + i / 30), JZ)) for i in range(25)] + [(99, V(JX, 54.5, JZ))]; juca.vivo = [(4.9, CAI + .95)]
juca.giro = [(0, 108), (5.75, 108), (6.05, 172), (7, 172), (11.2, 196), (12.8, 196), (14, 120), (18, 176), (25.4, 176), (25.5, 172), (26.2, 150), (28, 172), (31.4, 180), (33.8, 180), (34.6, 180), (35.3, 262), (36.4, 262), (36.9, 200), (37.4, 262), (38.0, 262), (38.3, 196), (38.95, 196), (39.2, 262), (CAI + .05, 262), (CAI + .2, 190), (99, 190)]
juca.olha = [(0, (0, 0)), (99, (0, 0))]; juca.inclina = [(0, 0), (99, 0)]; juca.cor = [(0, .6), (99, .6)]; juca.feliz = [(6.2, 6.9), (36.8, 37.4), (33.0, 33.7)]; juca.sem_piscar = [(CAI - .1, 42)]
juca.atua = [(5.95, 7.45, 'vitoria', 9), (11.25, 12.8, 'peito', 9), (25.5, 26.4, 'vitoria', 9), (32.3, 33.8, 'link', 9), (35.2, 37.9, 'junta', 9), (PUXA - .25, CAI + .1, 'puxa', 9), (CAI + .1, 99, 'despenca', 9)]
for q in (('shed', 'gota', 4.0, 5.4, .36, 2.05, .22), ('juca', 'excl', 6.2, 7.4, .38, 2.05, .24), ('mel', 'gota', 22.5, 24.0, .36, 2.05, .22), ('shed', 'excl', 40.0, 41.2, .38, 2.05, .24)): icone(ep, *q)
# ---------------------------------------------------------------- placa, preço, alavanca e alçapão
def item(nome, bloco, f, brilha=False): v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = not brilha; ep.objeto(nome, v, f)
FIG = dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])
def texto(w, h, fundo, borda, linhas):
    im = Image.new('RGBA', (w, h), fundo); d = ImageDraw.Draw(im); d.rectangle([0, 0, w - 1, h - 1], outline=borda, width=h // 26)
    for y, tx, k, c in linhas: d.text((w // 2, int(h * y)), tx, font=escola.fonte_(k), anchor='mm', fill=c, stroke_width=k // 14, stroke_fill='#1a1030')
    return im
def cola(nome, im, larg, x, y, z, f=None, gz=lambda t: 0):
    v = escola.papel(SA, nome, im, larg, larg * im.height / im.width, '#20143a'); v['luz'] = 15
    ep.objeto(nome, v, lambda t, k: (lambda q: None if q is None else dict(parado(V(x, y + q, z), 180, FIG), tomba=[0, 0, gz(t), 0, 0, 0]))(f(t) if f else 0))
cola('letreiro', texto(1600, 620, '#3b1d6e', '#f0c440', [(.34, 'ESTÚDIO', 250, '#ffffff'), (.70, 'BLOCO', 280, '#ffd94a')]), 88, .2, 4.55, 4.80)
PR = 26.0
cola('preco', texto(900, 380, '#e0314a', '#ffffff', [(.5, 'R$ 60', 270, '#ffffff')]), 42, .2, 3.05, 4.55, lambda t: None if t < PR else 2.0 * (1 - encaixa(t - PR, 9, 9)), lambda t: -4 + 7 * math.exp(-max(0, t - PR - .2) * 3) * S(max(0, t - PR - .2) * 13))
cola('pl_alav', texto(700, 300, '#fff3c4', '#3a2b4a', [(.5, 'PREÇO', 170, '#e0314a')]), 11.5, AX, .60, AZ - .315)
def caixa(x, y, z, a, b, c, *r): return peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(r or (0, 0, 0)))
item('pedestal', 'polished_deepslate', lambda t, k: parado(V(AX, 0, AZ), 0, dict(g0=caixa(0, .45, 0, .60, .90, .60), g1=caixa(0, .93, 0, .70, .08, .70)))); item('fenda', 'black_concrete', lambda t, k: parado(V(AX, 0, AZ), 0, dict(g0=caixa(0, .98, 0, .44, .03, .12))))
def angulo(t): return 36 - 74 * encaixa(t - PUXA, 14, 9)
def alav(t, a, b, c, g):
    q = math.radians(angulo(t)); l = (a + b) / 2; return caixa(l * S(q), .95 + l * math.cos(q), 0, g, b - a, c, 0, 0, angulo(t))
item('alav', 'stripped_oak_wood', lambda t, k: parado(V(AX, 0, AZ), 0, dict(g0=alav(t, 0, .46, .08, .08)))); item('bola', 'red_concrete', lambda t, k: parado(V(AX, 0, AZ), 0, dict(g0=alav(t, .44, .60, .16, .16))), True)
def tampa(t, k):
    q = 86 * encaixa(t - CAI, 13, 7); r = math.radians(q); pe = {}
    for i, l in enumerate((-1, 1)): pe[f'g{i}'] = caixa(l * (.5 - .25 * math.cos(r)), .03 - .25 * S(r), 0, .5, .06, 1.0, 0, 0, l * q)
    return parado(V(JX, 0, JZ), 0, pe)
item('tampa', 'spruce_planks', tampa)
def poeira(t, k):
    u = t - CAI - .75
    if not 0 <= u < 1.3: return None
    pe = {}
    for i in range(12): h = zlib.crc32(f'p{i}'.encode()); a = h % 628 / 100; r1 = (h // 628 % 100) / 100; g = .30 * (1 - u / 1.3) * (.5 + r1); d = .15 + .7 * (1 - math.exp(-u * 4)) * (.4 + r1); pe[f'g{i}'] = caixa(math.cos(a) * d, .1 + .9 * (1 - math.exp(-u * 3)) * r1, S(a) * d, g, g, g, 40 * r1, 80 * r1, 0)
    return parado(V(JX, 0, JZ), 0, pe)
item('poeira', 'white_wool', poeira)
# ---------------------------------------------------------------- pracinha
m = Mundo(81, 3000); m.jogo = JOGO; r = m.r; F, B = m.F, m.B
for x in range(-9, 10):
    for z in range(-16, 10):
        d = math.hypot(x / 1.1, z - 2.2)
        if d < 5.4 or abs(x) <= 1 and z < 2: B(x, -61, z, r.choice(['polished_andesite'] * 3 + ['stone_bricks'] * 3 + ['andesite'] + ['mossy_stone_bricks']) if d < 4.6 or abs(x) <= 1 and z < 2 else 'moss_block')
# laguinho com vitória-régia, portal vermelho dentro d'água e veleiros
for x in range(-19, 20):
    for z in range(9, 42):
        d = (x / 17) ** 2 + ((z - 25) / 15) ** 2
        if d < 1: B(x, -61, z, 'water'); r.random() < .07 and d > .25 and B(x, -60, z, 'lily_pad')
        elif d < 1.18: B(x, -61, z, r.choice(('sand', 'sand', 'moss_block', 'clay')) if r.random() < .8 else 'moss_block')
m.portal(19, -4, 3, 9); m.barco(-9, 27, 'red'); m.barco(8, 31, 'yellow')
# a placa: dois troncos de cerejeira, copa em cima e flores no pé
for x in (-3, 3): F(x, -60, 5, x, -54, 5, 'cherry_log')
F(-3, -57, 5, 3, -55, 5, 'stripped_cherry_wood'); F(-4, -54, 5, 4, -54, 5, 'cherry_leaves[persistent=true]'); F(-3, -53, 5, 3, -53, 5, 'cherry_leaves[persistent=true]')
for x in (-4, -5, 4, 5): B(x, -60, 5, r.choice(('flowering_azalea', 'pink_tulip'))); B(x, -60, 6, 'flowering_azalea'); B(x, -60, 4, r.choice(('pink_tulip', 'allium', 'oxeye_daisy')))
for x in (-2, -1, 1, 2): B(x, -61, 6, 'grass_block'); B(x, -60, 6, r.choice(('pink_tulip', 'white_tulip', 'allium')))
for x, z in ((-8, 9), (8, 9), (-14, 3), (14, 2)): B(x, -61, z, 'grass_block'); m.P.append(f'place feature minecraft:cherry {x} -60 {z}')
m.casa_bonita(-27, 10, 8, 7, 4, 'white_terracotta', 'dark_oak', 'cherry', frente=-1); m.casa_bonita(20, 11, 8, 7, 4, 'birch_planks', 'spruce', 'warped', frente=-1, porta='warped'); m.barraca(-13, 5, 'red'); m.barraca(9, 6, 'light_blue')
for x, z in ((-5, -3), (5, -3), (-6, 8), (6, 8), (2, -8), (-2, -8), (2, -14), (-2, -14)): m.lampiao(x, z, 2)
m.ilha_voadora(-13, -36, 44, 7, 2); m.ilha_voadora(15, -30, 50, 8, 2); m.balao(-5, -30, 34, 'red', 'yellow', 4); m.balao(9, -36, 30, 'light_blue', 'white', 4); m.balao(-22, -28, 30, 'magenta', 'pink', 4)
m.morro(-34, 54, 18, 30, .55, .80); m.morro(-6, 74, 14, 13, .8, 2.); m.morro(16, 76, 13, 17, .7, 2.); m.morro(38, 54, 18, 26, .55, .82); m.morro(-44, 6, 12, 14, .8, 2.); m.morro(46, 12, 12, 13, .8, 2.)
livre = lambda x, z: math.hypot(x, z - 2) < 11 or abs(x) < 16 and -30 < z < 3 or (x / 21) ** 2 + ((z - 25) / 18) ** 2 < 1 or -30 < x < 31 and 1 < z < 20 or abs(x) < 4 and z < 2
m.floresta(livre, 300, 12, 56, 0, 6, ('cherry', 'cherry', 'cherry', 'oak', 'birch', 'fancy_oak'))
for _ in range(520):          # pétalas no chão
    x, z = r.randint(-16, 16), r.randint(-14, 10)
    if math.hypot(x / 1.1, z - 2.2) > 4.6 and abs(x) > 1: m.P.append(f'execute if block {x} -61 {z} #minecraft:dirt if block {x} -60 {z} air run setblock {x} -60 {z} pink_petals[flower_amount={r.randint(2, 4)}]')
m.flores(lambda x, z: math.hypot(x / 1.1, z - 2.2) < 6 or abs(x) < 3 and z < 2, 900, 30, 0, 0)
for t in np.arange(0, DUR, .5): x_ = r.uniform(-4, 4); ep.ev(float(t), f'particula cherry_leaves {x_:.2f} {-60 + r.uniform(2.6, 4.6):.2f} {r.uniform(.5, 5):.2f} 0 0 0')
BX, BZ = int(math.floor(JX)), int(math.floor(JZ)); B(BX, -61, BZ, 'air'); ep.cenario = m.fim(); HORA = int(os.environ.get('HORA', 8200)); ep.hora = [(0, HORA)]
if JOGO: q = jogo.igual(ep.cenario, 90, HORA, 8); ep.cenario = q[:-2] + [f'fill {BX} -63 {BZ} {BX} -61 {BZ} air', f'setblock {BX} -64 {BZ} black_concrete'] + [f'fill {a} -64 {b} {a} -61 {b} deepslate_bricks' for a, b in ()] + q[-2:]
(SA / 'colorido.json').write_text(json.dumps(dict(shader=dict(sol=(.45, .75, -.50), forca=1.0, cor_sol=(1.0, .93, .80), sombra=(.52, .60, .80)), claro=1.12, raio=80, nuvem=-60 + 46, nevoa=[55, 130])))
# ---------------------------------------------------------------- som
def j(n, t, v=.1):
    try: som.do_jogo(n, t, v)
    except KeyError: print('som que não existe:', n)
som.seco += passa(som.g.normal(0, 1, len(som.n)), 'band', [300, 1500]) * .0025
vupt(som, 0, .05, 400, 2600, .3); [j('step/stone' + str(1 + i % 6), 5.3 + .14 * i, .10) for i in range(6)]; som.sino(6.5, (784, 988, 1175), .04, 1.2, 2); vupt(som, PR, .07, 400, 2400, .25); som.batida(PR + .22, .6, 70, .5); som.sino(PR + .3, (1046, 1318, 1568), .05, 1.5, 3)
def quando(quem, palavra, n=0):
    l = [t + x - de for q, t, a, de, ate in FALAS if q == quem for w, x, y in json.loads((VZ / f'{a}.json').read_text()) if de - .05 <= x < ate and w.strip('.,!?…').lower() == palavra]; return l[n]
g_, h_, i_ = quando('mel', 'ele') - .05, quando('mel', 'anima') - .03, quando('mel', 'grava') - .03; a_, d_, e_ = quando('juca', 'tem') - .05, quando('juca', 'tem', 1) - .05, quando('juca', 'tem', 2) - .05
TRECHOS = [(g_, (g_ + h_) / 2, 'pipa', 21.9), ((g_ + h_) / 2, h_, 'pipa', 48.6), (h_, i_, 'bruxa', 41.1), (i_, 11.2, 'anonovo', 36.2), (a_, d_, 'pipa', 50.9), (d_, e_, 'escola', 47.7), (e_, e_ + .95, 'bruxa', 5.15), (e_ + .95, 22.2, 'bruxa', 40.8)]
(SA / 'trechos.json').write_text(json.dumps(dict(trechos=TRECHOS, cartela=CARTELA))); TR = [q[0] for q in TRECHOS]
[vupt(som, t - .05, .055, 500, 3200, .2) for t in TR + [11.15, 22.15]]; j('random/click', PUXA, .25); j('block/iron_trapdoor/open1', CAI, .3); vupt(som, CAI + .1, .07, 200, 2200, .8); som.batida(CAI + .9, 1.0, 50, 1.0); j('random/pop', 42.1, .05); som.sino(CARTELA, (784, 988, 1175, 1568), .06, 2.4, 3)
def musica():
    """original: alegre de propaganda, violão picadinho, baixo e assobio"""
    tr = trilha.Trilha(DUR, 41); nt = trilha.nt; A = dict(C=('C4', 'E4', 'G4'), G=('B3', 'D4', 'G4'), a=('C4', 'E4', 'A4'), F=('C4', 'F4', 'A4')); bx = dict(C='C3', G='G2', a='A2', F='F2')
    TEMA = [('E5', .5), ('G5', .5), ('A5', .5), ('G5', 1), ('E5', .5), ('D5', 1), ('D5', .5), ('E5', .5), ('G5', .5), ('E5', 1.5), (None, 1), ('E5', .5), ('G5', .5), ('A5', .5), ('C6', 1), ('A5', .5), ('G5', 1), ('E5', .5), ('D5', .5), ('E5', .5), ('C5', 1.5), (None, 1)]
    TEMA = [(a or 'C5', b) for a, b in TEMA]
    def bloco(a, b, bpm, vol, cs, inst, corta=True):
        p = tr.parte(a, b, bpm, vol, corta); n = int((b - a) * bpm / 240) + 1
        for i in range(n): c = cs[i % len(cs)]; [p.toca('pizz', 4 * i + q, bx[c], .6, 84 if q == 0 else 70) for q in (0, 1.5, 2, 3.5)]; [p.toca('pizz', 4 * i + q, A[c], .3, 58) for q in (.5, 1, 1.5, 2.5, 3, 3.5)]; [p.toca('xilofone', 4 * i + q, A[c][int(q * 2) % 3], .25, 34) for q in (0, .5, 1, 1.5, 2, 2.5, 3, 3.5)]
        for r_ in range(n // 4 + 1): p.linha(inst, 16 * r_, TEMA, 62)
        return p
    bloco(0, 5.0, 116, .055, 'CG', 'celesta'); bloco(5.0, 22.2, 126, .075, 'CGaF', 'clarinete'); bloco(22.3, 25.4, 96, .045, 'a', 'fagote'); bloco(25.45, PUXA - .4, 126, .07, 'CGaF', 'clarinete'); p = tr.parte(PUXA - .3, CAI, 120, .07, True); p.toca('tremolo', 0, ('C4', 'D#4', 'F#4'), 2, 70); bloco(CARTELA - .05, DUR, 126, .09, 'CF', 'xilofone')
    tr.grava(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS], .45)
musica(); ep.camadas = dict(cor='eq=gamma=1.08:saturation=1.06:contrast=1.02', brilho=.12, pretos=[[DUR - .2, DUR + 1, .2, .1]]); legendas(ep, ()); legenda_sem_encostar(ep)
L_ = SA / 'legenda.ass'; L_.write_text(L_.read_text().replace('pos(540,1152)', 'pos(540,1420)'))
ep.grava(SHADER + 'TM_EXPOSURE=1.45\nSUN_ANGLE=' + os.environ.get('SOL', '40') + '\nT_SATURATION=1.20\nT_VIBRANCE=1.30\nAMBIENT_MULT=115\nATM_FOG_DISTANCE=220\n', eco=.06)
