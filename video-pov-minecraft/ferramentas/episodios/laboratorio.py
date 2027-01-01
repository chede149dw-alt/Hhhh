"""O LABORATÓRIO (homenagem de fã ao Pac e ao Mike, do TazerCraft): a turma acha um laboratório fechado há seis anos. Chume Labs 3 parou no episódio 4, sem final. Gravado no Minecraft."""
import sys, zipfile; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola, trilha
from escola import boneca, lugar
from PIL import ImageDraw
Brilho.calma = 1; Brilho.mola = (14., 1.0); Brilho.quieto = 1
CORES.update(mel=('#b23be0', .665), eu=('#e0314a', .69), juca=('#2aa35c', .665))
import os; TESTE = os.environ.get('TESTE')
DUR = 60.0; ep = Episodio('laboratorio', sys.argv[1], DUR, 33); som = ep.som; SA = ep.saida; R = ep.r; sk = RAIZ / 'cenas'
FALAS = [('mel', .25, 'mel', .18, 2.2), ('eu', 24.0, 'eu', 0, 2.1), ('juca', 28.3, 'juca', 0, 1.0), ('mel', 46.4, 'mel', 2.45, 3.7)]
if TESTE: FALAS = [('mel', .30, 'mel', .18, 2.2), ('eu', 3.15, 'eu', 0, 2.1), ('juca', 6.55, 'juca', 0, 1.0), ('mel', 8.75, 'mel', 2.45, 3.7)]
for f in FALAS: ep.fala(*f, .13, .14)
CAI, ABRE, ENTRA, CHEGA, CLIQUE, LUZ_, ESPIA, FLASH = 1.75, 2.55, 4.0, 18.3, 27.8, 29.2, 43.0, 52.4
if TESTE: CAI, ABRE, ENTRA, CHEGA, CLIQUE, LUZ_, ESPIA, FLASH = 51, 51.5, 52, 53, 6.35, 6.65, 6.75, 56
V = lambda x, y, z: (x, y - 60, z); TS = [round(i * .1, 3) for i in range(int(DUR * 10) + 2)]
# ---------------------------------------------------------------- câmera: seus olhos
def camz(t): return ch(t, (0, 2.9), (3.2, 3.0), (ENTRA, 3.2), (7.6, 12.6), (CHEGA, 36.0), (21.0, 37.8), (25.4, 37.9), (26.6, 38.5), (30, 38.0), (32.6, 36.8), (37.6, 35.6), (40.6, 29.4), (43.6, 29.0), (46.0, 33.2), (47.9, 33.4), (49.8, 37.0), (999, 37.2))
def camx(t): return ch(t, (0, .5), (CHEGA, .5), (21.0, 1.9), (25.4, 1.95), (26.6, .65), (32, .6), (38, .5), (999, .5))
def giro_cam(t): return ch(t, (0, 4), (3.0, 4), (ENTRA, 0), (8.0, 0), (9.0, 13), (10.2, 0), (10.9, -13), (12.0, 0), (CHEGA, 0), (20.6, 2), (24.4, 3), (25.6, 2), (26.6, -54), (29.3, -54), (30.7, -180), (31.6, -180), (32.8, -131), (34.9, -129), (36.0, -235), (38.0, -235), (39.0, -222), (40.0, -231), (41.0, -231), (41.9, -126), (43.5, -126), (44.5, 0), (999, 0))
def inc_cam(t): return ch(t, (0, 8), (3.0, 8), (3.6, 1), (CHEGA, 1), (20.6, -1), (26, -2), (30.7, 4), (32.8, 1), (43.5, 0), (44.5, 3), (999, 3))
def olhos(t):
    if t >= FLASH + .9: u, w = suave(t, 53.3, 56.4), suave(t, 56.0, 57.6); return V(2.75 - .17 * w, 1.55, 39.75 - .35 * u - 1.1 * w), V(2.92 - .33 * w, 1.58 - .12 * w, 42), 54 + 18 * w
    passo = .018 * suave(t, ENTRA, ENTRA + .6) * (1 - suave(t, CHEGA - 1, CHEGA)); c = V(camx(t), 1.62 + passo * S(t * 8.4), camz(t)); g, i = math.radians(giro_cam(t)), math.radians(inc_cam(t)); s = .12 * math.exp(-max(0, t - LUZ_) * 3) * (t > LUZ_) * S(t * 40) / 30
    return c, (c[0] + 5 * math.sin(g + s), c[1] + 5 * math.tan(i), c[2] + 5 * math.cos(g + s)), ch(t, (0, 76), (ENTRA, 76), (7.6, 82), (CHEGA, 78), (20.8, 72), (25.5, 69), (26.7, 70), (30.7, 86), (32.8, 84), (41.9, 80), (44.5, 76), (49.4, 66), (999, 62))
CORTE = FLASH + .9; K = [(t, olhos(t)) for t in TS]
for L, a, b in (([q for q in K if q[0] < CORTE], 0, CORTE), ([q for q in K if q[0] >= CORTE], CORTE, 999)): ep.plano(a, b, *[[(t, q[i]) for t, q in L] for i in range(3)], .30)
ep.tremor(CAI + .28, .7, 5); ep.tremor(ABRE + .2, .5, 3); ep.tremor(LUZ_, .3, 3); ep.tremor(ESPIA + 1.2, .3, 2)
# ---------------------------------------------------------------- Mel e Juca
mel = vivo(ep, 'mel', boneca(SA, lisa(sk / 'moca/skin.png', SA / 's_mel.png'), 'mel'), luz=12); juca = vivo(ep, 'juca', boneca(SA, lisa(sk / 'poderes/juca-skin.png', SA / 's_juca.png'), 'juca', '#d2b6ae', '#1c1a18', semente=48), luz=12)
for n, d, e in (('chama', [-10, 0, 112], [2, 0, -18]), ('susto', [-18, 0, 58], [-18, 0, -58]), ('peito', [-62, -36, 0], [-62, 36, 0]), ('baixo', [2, 0, 9], [2, 0, -9]), ('pao', [-78, -8, 0], [2, 0, -12]), ('encosta', [-78, -8, 0], [-16, 0, -74]), ('mostra_', [-24, 0, 78], [2, 0, -12]), ('tchau', [2, 0, 12], [-10, 0, -140])): pose(n, d, e)
# o caminho de cada um, andando de verdade do começo ao corte: nunca mudar de lugar "escondido" quando a câmera vira (o usuário percebe)
def rota(*ks): return lambda t: (ch(t, *[(a, x) for a, x, _ in ks], (999, ks[-1][1])), 0, ch(t, *[(a, z) for a, _, z in ks], (999, ks[-1][2])))
MEL_ = rota((0, .16, 4.85), (1.0, .16, 4.75), (3.3, .1, 5.0), (5.7, -.15, 12.3), (8.0, -.25, 17.2), (17.0, -.25, 37.2), (19.6, 1.52, 40.1), (29.2, 1.52, 40.1), (30.25, -.35, 38.2), (31.1, .0, 35.8), (33.1, -1.3, 34.5), (36.0, -1.3, 34.5), (39.0, 2.4, 27.2), (42.85, 2.4, 27.2), (45.6, 1.02, 35.7), (48.1, 1.02, 35.7), (50.0, 1.16, 40.3))
def MEL(t):
    """no corredor ela vai a uns 2,5 m da câmera, um pouco para cá, um pouco para lá, conversando"""
    x, y, z = MEL_(t)
    if not 5.7 <= t < 18.6: return x, y, z
    u = suave(t, 5.7, 7.6) * (1 - suave(t, 17.2, 18.6)); D_ = ch(t, (5.7, 4.0), (8.6, 2.2), (11.2, 2.3), (13.6, 2.05), (15.4, 2.2), (18.6, 3.0)); X_ = ch(t, (5.7, -.15), (9.0, .05), (12.0, .0), (13.6, .08), (15.2, .0), (18.6, .5)); return x + (X_ - x) * u, y, z + (camz(t) + D_ - z) * u
JUCA = rota((0, 2.55, 9.3), (6.6, 2.55, 9.3), (8.3, 1.3, 12.6), (9.8, 1.25, 15.6), (15.8, .95, 35.6), (17.6, .6, 38.6), (20.2, -1.65, 39.75), (29.6, -1.65, 39.75), (30.6, .8, 40.2), (31.5, 1.25, 37.4), (33.8, 1.85, 34.1), (37.2, 1.85, 34.1), (40.2, -1.3, 27.3), (42.95, -1.3, 27.3), (45.8, -.28, 36.0), (48.2, -.28, 36.0), (50.0, -.32, 40.4))
def vira(f, *ks, encara=()):
    """quem anda olha para onde vai; parado, olha para onde as chaves mandam"""
    o, ant = [], ks[0][1]
    for t in [q for q in TS if q < CORTE]:
        a, b = f(t - .1), f(t + .15); v = math.hypot(b[0] - a[0], b[2] - a[2]) / .25; g = math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])) if v > .7 and not any(a <= t < b for a, b in encara) else vetor(t, list(ks)); ant += ((g - ant + 180) % 360 - 180) * (1 if t == 0 else .34); o.append((t, ant))
    return o
def anda(f, fim): return [(t, (lambda p: (p[0], p[1] + 60, p[2]))(V(*(f(t) if t < CORTE else fim(t))))) for t in TS]
mel.onde = anda(MEL, lambda t: (ch(t, (CORTE, 1.0), (55.8, 1.0), (57.0, 1.62), (999, 1.62)), 0, 40.95)); juca.onde = anda(JUCA, lambda t: (ch(t, (CORTE, 3.72), (55.7, 3.72), (56.9, 3.52), (999, 3.52)), 0, ch(t, (CORTE, 38.2), (55.5, 38.2), (56.9, 40.98), (999, 40.98))))
mel.giro = vira(MEL, (0, 178), (CAI + .05, 178), (CAI + .5, 20), (3.3, 10), (8.2, 178), (9.4, 184), (11.5, 176), (15.6, 178), (16.6, 180), (19.9, 196), (20.6, 196), (22.0, 150), (23.4, 150), (23.9, 188), (26.2, 188), (26.9, 250), (29.1, 250), (33.1, 60), (34.1, 60), (34.7, 338), (36.0, 338), (39.1, 300), (40.0, 300), (40.5, 330), (41.5, 330), (41.9, 110), (42.7, 110), (45.5, 10), (46.1, 170), (47.9, 170), (48.3, 0), (999, 0), encara=((7.8, 16.9), (45.9, 48.2))) + [(CORTE, 290), (56.9, 300), (57.3, 306), (57.7, 198), (999, 202)]
juca.giro = vira(JUCA, (0, 164), (CAI + .1, 164), (CAI + .6, 60), (3.6, 40), (6.5, 30), (7.4, 0), (19.7, 0), (20.6, 232), (29.5, 232), (33.9, 262), (35.4, 262), (36.0, 36), (37.0, 40), (40.2, 62), (42.8, 62), (45.8, 10), (46.4, 20), (48.2, 0), (999, 0)) + [(CORTE, 10), (56.8, 12), (57.7, 20), (58.15, 168), (999, 164)]
mel.olha = [(0, (0, 0)), (1.7, (0, 0)), (2.1, (-18, 0)), (3.3, (-6, 0)), (4.5, (0, 0)), (8.6, (-4, 20)), (9.7, (-4, 20)), (10.3, (0, 0)), (11.2, (-4, -20)), (12.4, (-4, -20)), (13.0, (0, 0)), (20.3, (0, 0)), (21.9, (-4, 12)), (23.3, (-4, 12)), (23.9, (0, 0)), (26.3, (0, 0)), (29.3, (0, 0)), (29.8, (-14, 0)), (31, (0, 0)), (999, (0, 0))]
mel.inclina = [(0, 0), (999, 0)]; mel.cor = [(0, .2), (46, .4), (CORTE, 1), (999, 1)]; mel.feliz = [(58.3, 59.9)]; mel.sem_piscar = [(1.7, 3.0), (28.3, 29.6), (42, 43.5)]
mel.atua = [(0, .92, 'pede_d', 9), (.92, 1.75, 'mostra_e', 9), (1.75, 2.9, 'susto', 9), (2.9, 7.9, 'ouve_d', 9), (7.9, 8.6, 'junta', 9), (8.6, 9.9, 'aponta_e', 9), (9.9, 11.1, 've', 9), (11.1, 12.5, 'aponta_d', 9), (12.5, 14.0, 'queixo_d', 9), (14.0, 15.6, 'frente_e', 9), (15.6, 19.7, 'junta', 9), (19.7, 21.8, 'triste', 9), (21.8, 23.5, 'mostra_d', 9), (23.5, 26.4, 'triste', 9), (26.4, 27.9, 'ouve_e', 9), (27.9, 30.0, 'susto', 9), (30.0, 33.1, 'ouve_d', 9), (33.1, 34.4, 'mostra_d', 9), (34.4, 36.0, 'punhos', 9), (36.0, 39.1, 'ouve_e', 9), (39.1, 40.4, 'mostra_e', 9), (40.4, 41.9, 'nega', .17), (41.9, 45.6, 'encolhe', 9), (45.6, 46.25, 'junta', 9), (46.25, 46.75, 'pede_e', 9), (46.75, 48.2, 'punhos', 9), (48.2, 50.2, 'junta', 9), (50.2, CORTE, 'acena_d', .36), (CORTE, 57.3, 'junta', 9), (57.3, 58.2, 've', 9), (58.2, 999, 'punhos', 9)]; mel.vivo = [(0, 999)]
juca.olha = [(0, (4, -6)), (1.8, (4, -6)), (2.2, (-18, 0)), (3.6, (0, 0)), (24, (6, 0)), (CLIQUE, (6, 0)), (CLIQUE + .45, (-10, -14)), (29.4, (-14, 0)), (30.5, (0, 0)), (999, (0, 0))]; juca.inclina = [(0, 0), (999, 0)]
juca.atua = [(0, 1.8, 'come', 9), (1.8, 3.2, 'susto', 9), (3.2, CLIQUE - .5, 'come', 9), (CLIQUE - .5, CLIQUE + .35, 'come_apoia', 9), (CLIQUE + .35, 29.5, 'come_coca', 9), (29.5, 35.4, 'come', 9), (35.4, 37.2, 'abre', 9), (37.2, 41.9, 'come', 9), (41.9, 45.8, 'encolhe', 9), (45.8, 50.4, 'come', 9), (50.4, CORTE, 'acena_e', .4), (CORTE, 56.7, 'come', 9), (56.7, 57.75, 'pede_d', 9), (57.75, 999, 'coca', 9)]; juca.vivo = [(0, 999)]; juca.cor = [(0, .15), (999, .15)]; juca.sem_piscar = [(CLIQUE, 30)]
for q in (('mel', 'excl', CAI + .1, 3.0, .36, 2.02, .24), ('juca', 'excl', CLIQUE + .15, 29.6, .36, 2.02, .24), ('mel', 'gota', 41.9, 43.4, .34, 2.02, .22), ('mel', 'cora', 58.0, 59.8, .36, 2.02, .24)): icone(ep, *q)
# ---------------------------------------------------------------- peças soltas
def item(nome, bloco, f, brilha=False): v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = not brilha; ep.objeto(nome, v, f)
FIG = dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])
def colado(nome, v, f): ep.objeto(nome, v, lambda t, k: (lambda q: None if q is None else dict(parado(q[0], q[1], FIG), **(dict(tomba=q[2]) if len(q) > 2 else {})))(f(t)))
def pao(t, k):
    r = juca.quadro(ep, t, k)
    if r is SUMIDO or r['p'][1] < -90: return None
    if t >= 57.2: q = .05 * S((t - 57.2) * 30) * math.exp(-(t - 57.2) * 7); return parado(V(2.97, .98 + q, 41.84), 180, dict(g0=peca_em(0, 0, 0, .55, .55, .55, 0, 0, 25)))
    if 48.9 <= t < CORTE: u = t - 48.9; return parado(V(-.95, max(.06, 1.15 - 5 * u * u), 41.2), 180, dict(g0=peca_em(0, 0, 0, .5, .5, .5, 84, 0, 20)))
    m = mao_de(r, 'direito'); return parado([m[0], m[1] + .10, m[2]], r['giro'], dict(g0=peca_em(0, 0, -.08, .5, .5, .5, 0, 0, 20)))
item('pao', 'bread', pao)
# placa da entrada: cai de um lado e fica balançando
im = Image.new('RGBA', (1500, 330), '#d9dde2'); d = ImageDraw.Draw(im); rr = random.Random(3); [d.rectangle([x, y, x + w, y + h], fill=c) for x, y, w, h, c in [(rr.randint(0, 1480), rr.randint(0, 320), rr.randint(6, 60), rr.randint(6, 40), rr.choice(('#c3a487', '#b9bfc6', '#a8765a', '#cdd2d8', '#9aa98c'))) for _ in range(150)]]; d.rectangle([0, 0, 1499, 329], outline='#4b5560', width=18); d.text((750, 168), 'CHUME LABS', font=escola.fonte_(200), anchor='mm', fill='#1e7f9c', stroke_width=5, stroke_fill='#123f50')
PL = escola.papel(SA, 'placa', im, 104, 22.9, '#d9dde2'); PL['luz'] = 14
def placa(t):
    u = max(0, t - CAI); q = 0 if u == 0 else 19 * (1 - math.exp(-u * 3.2) * math.cos(u * 9.5)); a = math.radians(q); w = 3.1; return V(.5 + w - w * math.cos(a), 5.35 - w * math.sin(a), 11.45), 180, [0, 0, q, 0, 0, 0]
colado('placa', PL, lambda t: placa(t) if t < 9 else None)
# bilhetes na parede da porta 5
NOTAS = [(['VOLTA', 'LOGO!'], 2.50, 2.66, '#ffe08a', 4), (['EU CRESCI', 'VENDO', 'VOCÊS'], 3.42, 2.72, '#bfe6ff', -5), (['CADÊ O', 'EP 5?'], 2.52, .70, '#ffd7a8', -6), (['FALTOU', 'O FINAL'], 3.40, .62, '#fff3b8', 5), (['AINDA TÔ', 'ESPERANDO'], -1.45, 2.62, '#ffd0de', 5), (['QUE', 'SAUDADE'], -2.35, 2.45, '#d6f5c2', -7), (['MELHOR', 'SÉRIE'], -1.42, 1.70, '#e6d4ff', -4), (['6 ANOS', 'DEPOIS...'], -2.38, 1.55, '#ffcfc4', 6), (['SINTO', 'FALTA'], -1.55, .78, '#cdeff0', 3)]
for i, (l, x, y, c, g) in enumerate(NOTAS): colado(f'nota{i}', escola.escrito(SA, f'n{i}', l, 9.2, 7.4 + 1.2 * (len(l) > 2), fundo=c, letra='#3a2b4a', tam=128 if max(map(len, l)) < 9 else 104, pauta=c), lambda t, x=x, y=y, g=g: (V(x, y, 41.93), 180, [0, 0, g, 0, 0, 0]) if t > 15 else None)
im = Image.new('RGBA', (1400, 1060), '#fffdf5'); d = ImageDraw.Draw(im); [d.line([40, y, 1360, y], fill='#cfe0f2', width=5) for y in range(150, 1000, 150)]; d.rectangle([0, 0, 1399, 1059], outline='#e9c45c', width=22)
for i, (l, c, q) in enumerate((('OBRIGADO POR FAZEREM', '#3a2b4a', 104), ('PARTE DA NOSSA', '#3a2b4a', 126), ('INFÂNCIA', '#d9184f', 196), ('PAC E MIKE', '#1e7f9c', 176))): d.text((700, (130, 280, 470, 690)[i]), l, font=escola.fonte_(q), anchor='mm', fill=c)
for x, c in ((590, '#22a35a'), (810, '#2f7fe0')): y = 880; d.ellipse([x - 80, y - 66, x + 4, y + 18], fill=c); d.ellipse([x - 4, y - 66, x + 80, y + 18], fill=c); d.polygon([(x - 75, y - 4), (x + 75, y - 4), (x, y + 88)], fill=c)
FIM = escola.papel(SA, 'final', im, 19.5, 14.8); FIM['luz'] = 14; COLA = 54.3
def nota_final(t):
    if t < CORTE: return None
    u = suave(t, CORTE, COLA); return V(2.95 + .10 * (1 - u), 1.66 - .55 * (1 - u), 41.90 - .95 * (1 - u)), 180, [0, 0, 2 - 9 * (1 - u), 0, 0, 0]
colado('final', FIM, nota_final)
# sua mão colando o bilhete
def parte(nome, cortes):
    t = bonecos.Tela(47); q = Image.open(sk / 'voce/skin.png').convert('RGBA'); [t.im.paste(q.crop(c), c[:2]) for c in cortes]; return t.salvar(SA, nome)
def estica(ombro, alvo, lado):
    d = [b - a for a, b in zip(ombro, alvo)]; n = math.sqrt(sum(q * q for q in d)); d = [q / n for q in d]; sx = -math.sqrt(max(1e-6, 1 - d[1] ** 2)); x = math.degrees(math.atan2(sx, -d[1])); y = math.degrees(math.atan2(d[0] / sx, -d[2] / sx)); o = [b - q * .60 for b, q in zip(alvo, d)]
    return dict(p=[o[0] - .31 * lado, o[1] - 1.376, o[2]], giro=0, cabeca=Z9, direito=[x, y, 0] if lado < 0 else Z9, esquerdo=[x, y, 0] if lado > 0 else Z9, pernas=[0, 0], brilho=0, pecas={})
BD = parte('eu_d', ((40, 16, 56, 32), (40, 32, 56, 48))); BD['luz'] = 13
def braco(t, k):
    c = ep.camera(t, k)[0]; c = [c[0], c[1] + 1.62, c[2]]
    if not CORTE <= t < 56.2: return None
    o = [c[0] - .5, c[1] - .75, c[2] + .05]; q = nota_final(min(t, COLA))[0]; s = suave(t, COLA + .5, 56.1); alvo = [q[0] - .42, q[1] - .42 - .9 * s, q[2] - .10 - .8 * s]; return estica(o, alvo, -1)
ep.objeto('eu_d', BD, braco)
# os braços de quem filma na cena inteira: mão em (direita, cima, frente) da câmera
BE = parte('eu_e', ((32, 48, 48, 64), (48, 48, 64, 64))); BE['luz'] = 13; BD2 = dict(parte('eu_d2', ((40, 16, 56, 32), (40, 32, 56, 48))), luz=13)
PASSO = ((7.6, 20.9), (43.9, 49.3)); balan = lambda t, f: (.030 * S(t * 4.2 + f), .030 * S(t * 4.2 + f))
def maos(t, d):
    """(quanto aparece, alvo) do braço direito (d = 1) ou esquerdo (d = -1)"""
    L = dict([(1, [(5.0, 7.3, lambda: (.36, -.34 + .05 * S(t * 3), 1.10)), (21.2, 23.0, lambda: (-.02 + .04 * S(t * 1.3), -.42 + .06 * S(t * 1.7), 1.14)), (23.9, 25.6, lambda: (.30, -.50 + .04 * S(t * 2), 1.08)), (33.0, 34.9, lambda: (.28, -.36, 1.16)), (41.95, 43.7, lambda: (.33, -.38 + .012 * S(t * 2), 1.02)), (49.5, 52.9, lambda: ((.31 + .06 * S(t * 7)), -.33, 1.10))]), (-1, [(1.95, 3.5, lambda: (-.33, -.20, 1.12)), (29.25, 30.5, lambda: (-.16, .10, .92)), (36.5, 38.2, lambda: (-.28, -.36, 1.16)), (42.0, 43.7, lambda: (-.33, -.38 + .012 * S(t * 2), 1.02))])])[d]
    for a, b, f in L:
        if a - .01 <= t < b + .35: return suave(t, a, a + .35) * (1 - suave(t, b, b + .35)), f()
    for a, b in PASSO:
        if a <= t < b + .4: q = balan(t, 0 if d > 0 else math.pi); return suave(t, a, a + .5) * (1 - suave(t, b, b + .4)), (.36 * d, -.66 + q[0], .98 + q[1])
    return 0, (0, 0, 0)
def meu_braco(d):
    def f(t, k):
        if t >= CORTE - .05: return None
        u, m_ = maos(t, d)
        if u < .02: return None
        q = ep.camera(t, k)[0]; c = [q[0], q[1] + 1.62, q[2]]; g, i = math.radians(q[3]), math.radians(q[4]); fr = (-math.sin(g) * math.cos(i), -math.sin(i), math.cos(g) * math.cos(i)); di = (-math.cos(g), 0, -math.sin(g)); ci = (-math.sin(g) * math.sin(i), math.cos(i), math.cos(g) * math.sin(i))
        mundo_ = lambda v: [c[n] + di[n] * v[0] + ci[n] * v[1] + fr[n] * v[2] for n in range(3)]; fora = (.50 * d, -1.25, .60); return estica(mundo_((.50 * d, -.72, .42)), mundo_([a + (b - a) * u for a, b in zip(fora, m_)]), -1 if d > 0 else 1)
    return f
ep.objeto('eu_d2', BD2, meu_braco(1)); ep.objeto('eu_e', BE, meu_braco(-1))
# ---------------------------------------------------------------- as duas silhuetas (sem rosto e sem fala: são pessoas de verdade)
for i, (n, arq, x, c) in enumerate((('vul1', 'voce/skin.png', .78, 1), ('vul2', 'poderes/juca-skin.png', -.78, -1))):
    q = escola.dobro(sk / arq); a = q.split()[3]; o = Image.new('RGBA', q.size, (6, 8, 14, 255)); o.putalpha(a.point(lambda w: 255 if w > 20 else 0)); o.save(SA / f'{n}_s.png'); v = boneca(SA, SA / f'{n}_s.png', n, '#06080e', '#06080e', semente=70 + i); v['luz'] = 0; v['apagado'] = True
    def f(t, k, x=x, c=c):
        if not ESPIA + .5 < t < FLASH + .6: return None
        w = suave(t, 48.9 + .25 * (c < 0), 49.6 + .25 * (c < 0)); m = [-8, 0, (104 + 17 * S(t * 7)) * w + 10 * (1 - w)]; n_ = [0, 0, -9]; d_, e_ = (m, n_) if c < 0 else ([0, 0, 9], [m[0], 0, -m[2]])
        return dict(p=list(V(x + .5, 0, 45.9)), giro=0 + 34 * c * w * .5, cabeca=[0, 30 * c * w, 0], direito=d_, esquerdo=e_, pernas=[0, 0], brilho=0, pecas={n: NADA for n in ('fechD', 'fechE', 'corF', 'corA', 'gota')}, respira=ar(t / 3.4 + i))
    ep.objeto(n, v, f)
# ---------------------------------------------------------------- Herobrine: só aparece na piscada da luz
with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as z, z.open('assets/minecraft/textures/entity/player/wide/steve.png') as f: st = Image.open(f).convert('RGBA')
for x in (9, 10, 13, 14): st.putpixel((x, 12), (255, 255, 255, 255))
st.save(SA / 'hero_s.png'); HV = bonecos.gente(SA, SA / 'hero_s.png', 'hero'); HV['luz'] = 9; HA, HB = 42.1, 43.35
hero = lambda t, k: dict(p=list(V(-6.55, 0, 25.6)), giro=300, cabeca=[4, 0, 0], direito=[0, 0, 4], esquerdo=[0, 0, -4], pernas=[0, 0], brilho=0, pecas={}) if HA <= t < HB else None
ep.objeto('hero', HV, hero); g_ = math.radians(300)
item('olhos', 'white_concrete', lambda t, k: parado(V(-6.55 - math.sin(g_) * .262, 1.64, 25.6 + math.cos(g_) * .262), 300, {f'g{i}': peca_em(x, 0, 0, .25, .125, .02) for i, x in enumerate((-.125, .125))}) if HA <= t < HB else None, True)
# ---------------------------------------------------------------- engrenagens (Minecraft: A Revolução) e tiros de TNT (TNT Wars)
def engrenagem(nome, bloco, x, y, z, raio, vel, dentes=8, fase=0):
    pe = {'g0': peca_em(0, 0, 0, 2 * raio * 1.1, 2 * raio * 1.1, .34), 'g1': peca_em(0, 0, 0, 2 * raio * 1.1, 2 * raio * 1.1, .34, 0, 0, 45)}
    for i in range(dentes): a = i * 2 * math.pi / dentes; pe[f'g{i + 2}'] = peca_em(math.cos(a) * raio, math.sin(a) * raio, 0, 2 * raio * .42, 2 * raio * .34, .30, 0, 0, -math.degrees(a))
    item(nome, bloco, lambda t, k: dict(parado(V(x, y, z), 90, pe), tomba=[0, 0, fase + vel * max(0, t - LUZ_ - .4) * min(1, max(0, t - LUZ_ - .4) / 1.5), 0, 0, 0]) if LUZ_ < t < 46 else None)
engrenagem('eng1', 'copper_block', -9.3, 2.5, 31.9, 1.05, 46); engrenagem('eng2', 'gold_block', -9.2, 1.55, 33.75, .78, -62, 8, 22); engrenagem('eng3', 'iron_block', -9.4, 3.35, 34.1, .62, 78, 6, 10)
item('esteira', 'raw_gold_block', lambda t, k: parado(V(-6.5, 1.28, 33), 0, {f'g{i}': peca_em(0, .05 * abs(S(t * 9 + i)), ((t * .9 + i * 1.15) % 5.75) - 2.9, .55, .55, .55, 0, 40 * i, 0) for i in range(5)}) if LUZ_ < t < 46 else None)
def tnts(t, k):
    if not LUZ_ < t < 46: return None
    pe = {}
    for i in range(6): u = (t * .55 + i / 6) % 1; s_ = 1 if i % 2 else -1; pe[f'g{i}'] = peca_em((i - 2.5) * .55, 1.3 + 2.1 * math.sin(math.pi * u), s_ * (-2.3 + 4.6 * u), .62, .62, .62, 260 * u + 40 * i, 120 * u, 0)
    return parado(V(7.9, 0, 33), 0, pe)
item('tnts', 'tnt', tnts)
# ---------------------------------------------------------------- o mundo
m = Mundo(8, 3000); r = m.r; F, B = m.F, m.B; mo = escola.Movel(m)
ep.hora = [(0, 3000), (999, 3000)]
def parede(x0, y0, z0, x1, y1, z1, t=(('light_gray_concrete', 3), ('white_concrete', 24), ('mossy_cobblestone', 1))):
    L = [b for b, n in t for _ in range(n)]
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1): B(x, y - 60, z, r.choice(L))
F(-13, -60, 12, 13, -51, 54, 'gray_concrete'); F(-13, -61, 12, 13, -61, 54, 'gray_concrete'); F(-11, -60, 13, 11, -52, 53, 'gray_concrete')
parede(-9, 0, 12, 9, 8, 12); F(-9, -53, 11, 9, -53, 11, 'stone_brick_slab'); F(-9, -56, 12, 9, -56, 12, 'cyan_concrete')
for x in (-9, -5, 5, 9): F(x, -60, 11, x, -54, 11, 'polished_andesite')
for x in (-7, 7): F(x - 1, -58, 12, x + 1, -57, 12, 'black_stained_glass')
F(-1, -60, 12, 1, -58, 12, 'air'); F(-2, -60, 11, -2, -57, 11, 'polished_deepslate'); F(2, -60, 11, 2, -57, 11, 'polished_deepslate'); F(-2, -57, 11, 2, -57, 11, 'polished_deepslate')
for _ in range(60): x = r.randint(-9, 9); y = r.randint(3, 8); [m.se_ar(x, y - 60 - i, 11, 'vine[south=true]') for i in range(r.randint(1, 4)) if abs(x) > 4 or y - i > 7]
for _ in range(26): x, h = r.choice((-1, 1)) * r.randint(3, 9), r.randint(1, 3); F(x, -60, 10 + r.randint(-1, 1), x, -61 + h, 10, r.choice(('flowering_azalea_leaves[persistent=true]', 'azalea_leaves[persistent=true]', 'oak_leaves[persistent=true]')))
# corredor
F(-3, -60, 13, 3, -57, 41, 'air'); F(-3, -56, 13, 3, -56, 41, 'light_gray_concrete')
for x in range(-3, 4):
    for z in range(13, 42): B(x, -61, z, 'mossy_cobblestone' if r.random() < .06 else 'smooth_quartz' if (x + z) % 2 else 'light_gray_concrete')
parede(-4, 0, 13, -4, 3, 41); parede(4, 0, 13, 4, 3, 41)
for x in (-4, 4): F(x, -59, 13, x, -59, 41, 'cyan_concrete'); F(x, -60, 13, x, -60, 41, 'gray_concrete')
for x in (-3, 3): F(x, -57, 13, x, -57, 41, 'cut_copper_slab[type=top]') if x < 0 else F(x, -57, 13, x, -57, 41, 'oxidized_cut_copper_slab[type=top]')
for _ in range(9): m.se_ar(r.choice((-3, 3)), -58, r.choice((14, 15, 18, 22, 29, 37, 39)), 'cobweb')
for _ in range(20): m.se_ar(r.choice((-3, 3)), -60, r.randint(13, 40), r.choice(('moss_carpet', 'moss_carpet', 'gravel', 'fern', 'dead_bush', 'cobblestone_slab')))
def acende(t, x, y, z, on='sea_lantern', off='gray_concrete'): B(x, y - 60, z, off); ep.ev(t, f'bloco {x} {y - 60} {z} {on}')
T_L = lambda z: LUZ_ + .25 + (41 - z) * .052
for z in range(14, 42, 3): [acende(T_L(z), x, 4, z) for x in (-1, 0, 1)]; B(0, -58, z, f'light[level={11 if TESTE and z > 34 else 5}]'); ep.ev(T_L(z), f'bloco 0 -58 {z} light[level=14]')
# EP 1 a 4: portas abertas com um quartinho escuro
for i, (x, z) in enumerate(((4, 17), (-4, 17), (4, 20), (-4, 20))):
    s = 1 if x > 0 else -1; F(x, -60, z, x, -58, z, 'air'); F(min(x + s, x + 4 * s), -60, z - 1, max(x + s, x + 4 * s), -58, z + 1, 'air'); F(min(x + s, x + 4 * s), -61, z - 1, max(x + s, x + 4 * s), -61, z + 1, 'polished_andesite'); F(x + 5 * s, -60, z - 1, x + 5 * s, -58, z + 1, 'cyan_concrete')
    B(x + 3 * s, -60, z, 'brewing_stand'); B(x + 4 * s, -60, z, ('lime', 'light_blue', 'magenta', 'yellow')[i] + '_stained_glass'); B(x + 4 * s, -59, z, ('lime', 'light_blue', 'magenta', 'yellow')[i] + '_stained_glass'); B(x + 2 * s, -58, z, 'light[level=8]')
    mo.cubo(3.94 if s > 0 else -2.94, 2.98, z + .5, .08, .50, 1.5, 'black_concrete'); mo.texto(3.88 if s > 0 else -2.88, 3.02, z + .5, f'EP {i + 1}', 1.9, '#7dffb0', 90 if s > 0 else 270, True)
# quatro salas de lembrança
def salinha(s, z0, fundo, piso, frente='glass'):
    a, b = (5, 11) if s > 0 else (-11, -5); F(a - 1, -60, z0 - 1, b + 1, -55, z0 + 6, fundo); F(a, -60, z0, b, -56, z0 + 5, 'air'); F(a, -61, z0, b, -61, z0 + 5, piso); F(4 * s, -60, z0, 4 * s, -57, z0 + 5, frente)
    for z in (z0 + 1, z0 + 4): acende(T_L(z0) + .1, 8 * s, 5, z, 'sea_lantern', fundo); B(7 * s, -57, z, 'light[level=3]'); ep.ev(T_L(z0) + .1, f'bloco {7 * s} -57 {z} light[level=13]')
def rotulo(s, z0, t, k=1.45): mo.cubo(3.94 if s > 0 else -2.94, 2.98, z0 + 3, .08, .5, 5.2, 'black_concrete'); mo.texto(3.88 if s > 0 else -2.88, 3.05, z0 + 3, t, k, '#ffe27a', 90 if s > 0 else 270, True)
salinha(-1, 23, 'deepslate_bricks', 'podzol'); salinha(1, 23, 'cracked_stone_bricks', 'stone_bricks', 'iron_bars[north=true,south=true]'); salinha(-1, 30, 'bricks', 'polished_andesite'); salinha(1, 30, 'light_blue_concrete', 'grass_block')
rotulo(-1, 23, 'HEROBRINE: A LENDA'); rotulo(1, 23, 'FUGA IMPOSSÍVEL'); rotulo(-1, 30, 'MINECRAFT: A REVOLUÇÃO', 1.28); rotulo(1, 30, 'TNT WARS', 1.7)
for x, z in ((-7, 24), (-9, 26), (-7, 28), (-10, 24), (-10, 28)): B(x, -60, z, 'mossy_stone_brick_wall'); B(x, -59, z, 'mossy_stone_brick_slab')
B(-9, -60, 26, 'chiseled_stone_bricks'); B(-9, -59, 26, 'chiseled_stone_bricks'); B(-9, -58, 26, 'stone_brick_slab'); mo.texto(-7.95, .95, 26.5, 'HEROBRINE', .62, '#e8e8e8', 270, True); B(-8, -60, 24, 'dead_bush'); B(-6, -60, 27, 'dead_bush'); B(-6, -60, 24, 'soul_lantern'); B(-8, -60, 28, 'soul_lantern'); B(-10, -57, 23, 'cobweb'); B(-11, -58, 27, 'cobweb'); B(-8, -61, 26, 'coarse_dirt'); B(-7, -61, 26, 'coarse_dirt')
B(9, -60, 23, 'orange_bed[facing=east,part=foot]'); B(10, -60, 23, 'orange_bed[facing=east,part=head]'); F(12, -60, 26, 13, -59, 26, 'air'); B(13, -60, 26, 'coarse_dirt'); B(11, -60, 26, 'dirt'); B(11, -60, 27, 'coarse_dirt'); B(10, -60, 27, 'cobblestone_slab'); B(10, -60, 28, 'cauldron'); B(8, -60, 28, 'barrel[facing=up]'); B(8, -59, 28, 'lantern'); [mo.texto(11.95, 2.55 - .28 * i, 24.4, 'IIII ' * 3, .9, '#f0f0f0', 90) for i in range(3)]
mo.cubo(10.4, .02, 25.6, .07, .07, .75, 'stick' if 0 else 'oak_planks', 35); mo.cubo(10.62, .03, 25.3, .5, .07, .09, 'iron_block', 35)
# sala das máquinas: fornalhas, canos de cobre, esteira e botões
for z in (30, 32, 34): B(-11, -60, z, 'blast_furnace[facing=east,lit=true]'); B(-11, -59, z, 'furnace[facing=east,lit=true]')
for z in (31, 33, 35): F(-11, -60, z, -11, -56, z, 'copper_block' if z == 33 else 'oxidized_copper'); B(-10, -60, z, 'cut_copper_slab')
F(-10, -56, 30, -10, -56, 35, 'lightning_rod[facing=south]'); F(-7, -60, 30, -7, -60, 35, 'smooth_stone'); F(-7, -59, 30, -7, -59, 35, 'black_concrete') if 0 else mo.cubo(-6.5, 1.0, 33, .9, .22, 6, 'black_concrete')
B(-5, -60, 30, 'piston[facing=up]'); B(-9, -60, 30, 'redstone_block'); B(-9, -60, 35, 'crafting_table'); B(-8, -60, 30, 'anvil[facing=east]'); B(-6, -57, 30, 'chain'); B(-6, -57, 35, 'chain')
# TNT Wars: base vermelha de um lado, azul do outro, parede no meio já esburacada
for z, c, d_ in ((30, 'red', 'south'), (35, 'blue', 'north')):
    F(6, -60, z, 11, -59, z, c + '_concrete'); [B(x, -58, z, c + '_wool') for x in (6, 8, 10)]; F(7, -59, z, 7, -59, z, f'dispenser[facing={d_}]'); F(9, -59, z, 9, -59, z, f'dispenser[facing={d_}]'); w = z + (1 if z == 30 else -1); B(6, -60, w, 'obsidian'); B(8, -60, w, 'obsidian'); B(10, -60, w, 'obsidian'); B(11, -58, z, c + '_wool'); F(11, -57, z, 11, -57, z, c + '_wool')
for x in range(6, 12):
    for y in range(0, 3):
        for z in (32, 33):
            if r.random() < (.85, .6, .25)[y]: B(x, y - 60, z, r.choice(('white_concrete', 'light_gray_concrete', 'cobblestone')))
for x, z in ((6, 31), (9, 34), (7, 34)): B(x, -61, z, 'coarse_dirt')
for i, x in enumerate((-3, 3)):           # tubos de ensaio gigantes
    for z, c in ((36, 'lime'), (38, 'light_blue')) if x > 0 else ((36, 'magenta'),): F(x, -60, z, x, -60, z, 'polished_deepslate'); F(x, -59, z, x, -58, z, f'{c}_stained_glass'); B(x, -57, z, 'polished_deepslate')
item('clarao', 'white_concrete', lambda t, k: parado(V(.5, 2.5, 50.5), 0, dict(g0=peca_em(0, 0, 0, 27, 13, .1))) if ESPIA + 1 < t < FLASH + 2.4 else None, True)
# porta 5, sala da luz e alavanca
F(-4, -60, 42, 4, -56, 42, 'white_concrete'); F(1, -60, 42, 4, -57, 42, 'light_gray_concrete'); F(-2, -57, 42, 2, -57, 42, 'polished_deepslate'); F(-2, -60, 42, -2, -58, 42, 'polished_deepslate'); F(1, -60, 42, 1, -58, 42, 'polished_deepslate') if 0 else None
F(-7, -60, 43, 7, -54, 53, 'sea_lantern'); F(-6, -60, 43, 6, -55, 52, 'air'); F(-6, -61, 43, 6, -61, 52, 'smooth_quartz'); F(-4, -60, 43, -4, -55, 43, 'quartz_block'); [B(x, -58, z, 'light[level=15]') for x in (-3, 0, 3) for z in (45, 49)]
for x in (-1, 0, 1):
    for y in (0, 1, 2): b = 'yellow_concrete' if (x + y) % 2 == 0 else 'black_concrete'; B(x, y - 60, 42, b); ep.ev(ESPIA + 1.3 + .28 * y + .05 * abs(x), f'bloco {x} {y - 60} 42 air')
mo.cubo(.5, 3.02, 41.96, 2.2, .78, .08, 'black_concrete'); mo.texto(.5, 3.12, 41.90, 'EP 5', 2.6, '#ff6b6b', 180, True)
B(-3, -59, 40, 'lever[face=wall,facing=east,powered=false]'); ep.ev(CLIQUE, 'bloco -3 -59 40 lever[face=wall,facing=east,powered=true]')
for a, on in ((HA - .30, 0), (HA, 1), (HA + .5, 0), (HA + .62, 1), (HB - .12, 0), (HB + .16, 1)):          # a luz da sala dele pisca: ele aparece e some no escuro
    for z in (24, 27): ep.ev(a, f"bloco -8 -55 {z} {'sea_lantern' if on else 'deepslate_bricks'}", f"bloco -7 -57 {z} light[level={13 if on else 0}]")
# porta da frente, que abre sozinha
for x in (-1, 0, 1):
    for y in (0, 1, 2): B(x, y - 60, 12, 'iron_block'); ep.ev(ABRE + .08 * y + .10 * abs(x), f'bloco {x} {y - 60} 12 air')
# floresta
for z in range(-14, 12):
    for x in range(-3, 4):
        if r.random() < 1.0 - .22 * abs(x): B(x, -61, z, r.choice(('dirt_path', 'dirt_path', 'dirt_path', 'coarse_dirt')))
livre = lambda x, z: -18 < x < 34 and z < 14 or -20 < x < 20 and 4 < z < 62          # nenhuma copa na frente da placa
m.floresta(livre, 200, 7, 46, 0, 8, ('oak', 'birch', 'fancy_oak', 'cherry', 'oak', 'dark_oak')); m.flores(lambda x, z: abs(x) < 2 or -14 < x < 14 and z > 10, 1300, 24, 0, 2)
for x, z in ((-4, 7), (4, 5), (4, 9), (-4, 3)): B(x, -60, z, r.choice(('red_mushroom', 'flowering_azalea', 'large_fern', 'brown_mushroom')))
B(3, -60, 10, 'barrel[facing=up]'); B(4, -60, 10, 'barrel[facing=east]'); B(-4, -60, 10, 'cauldron'); m.lampiao(-3, 8, 2); m.lampiao(3, 8, 2)
ep.cenario = m.fim()
# ---------------------------------------------------------------- partículas
def pt(t, n, x, y, z, e, vx=0, vy=0, vz=0, q='white_ash'): l_ = [f'particula {q} {x + R.uniform(-e, e):.2f} {y - 60 + R.uniform(-e, e):.2f} {z + R.uniform(-e, e):.2f} {vx + R.uniform(-.02, .02):.3f} {vy + R.uniform(-.01, .02):.3f} {vz + R.uniform(-.02, .02):.3f}' for _ in range(n)]; (q == 'end_rod' and t < ESPIA) or ep.ev(t, *l_)          # brilho perto da câmera vira um borrão que tampa a tela
for i in range(9): pt(CAI + .05 + i * .05, 3, 3 - i * .7, 5 - .3 * i, 11, .3, 0, .05, -.05, 'electric_spark' if i % 2 else 'poof')
pt(ABRE + .1, 14, 0, 1, 11.4, .9, 0, .01, -.10, 'cloud')
for i in range(int((CHEGA - 5) * 5)): t = 5 + i / 5; pt(t, 1, R.uniform(-2, 2), R.uniform(.8, 2.6), camz(t) + R.uniform(1.5, 6), .3)
for i in range(70): t = LUZ_ + .3 + i * .2; pt(t, 1, R.uniform(-2.4, 2.4), R.uniform(1, 3), camz(t) + R.uniform(-6, 4), .4, 0, .01, 0, 'end_rod' if i % 3 == 0 else 'white_ash')
pt(LUZ_ + .1, 10, -2.6, 1.6, 40, .2, .05, .05, 0, 'electric_spark'); pt(ESPIA + 1.4, 18, 0, .4, 41.5, 1.0, 0, .02, -.08, 'cloud')
for i in range(16): pt(ESPIA + 2 + i * .45, 1, R.choice((-1, 1)) * R.uniform(1.6, 2.6) + .5, R.uniform(.3, 2.6), 39 + R.uniform(-3, 2), .2, 0, .015, -.02, 'end_rod')
for i in range(6): pt(HA - .3 + i * .1, 2, -6.5, .4, 25.6, .5, 0, .02, 0, 'smoke')
# ---------------------------------------------------------------- som
def j(n, t, v=.1):
    try: som.do_jogo(n, t, v)
    except KeyError: print('som que não existe:', n)
som.seco += passa(som.g.normal(0, 1, len(som.n)), 'band', [300, 1500]) * som.curva((0, .005), (5, .004), (8, .0015), (DUR, .0012)); [j('mob/parrot/idle' + str(1 + i), .9 + 1.4 * i, .03) for i in range(2)]
vupt(som, CAI, .09, 300, 2500, .3); som.batida(CAI + .28, .9, 60, 1.0); j('block/iron_door/close1', CAI + .26, .22); j('block/iron_door/open2', ABRE, .20); j('ambient/cave/cave1', ABRE + .1, .07); som.batida(ABRE + .25, .4, 46, 1.2)
[j('step/stone' + str(1 + i % 6), 6.3 + i * .42, .05) for i in range(28)]; j('ambient/cave/cave13', 12.5, .035)
j('random/eat1', 22.3, .06); j('random/eat2', 23.0, .06); j('random/wood_click', CLIQUE, .25); j('block/beacon/activate', LUZ_, .16); som.batida(LUZ_, .8, 48, 1.6); [(j('random/wood_click', T_L(z), .10), som.tambor(T_L(z), .25, 70)) for z in range(14, 42, 3)]
j('random/fuse', 35.2, .05); j('fireworks/blast_far1', 37.0, .07); vupt(som, 33.3, .06, 300, 2600, .7); j('ambient/cave/cave11', HA - .5, .10); som.batida(HA, .9, 38, 1.5); [j('random/wood_click', HA + .18 * i, .08) for i in range(5)]
som.batida(ESPIA + 1.2, .8, 40, 2); j('tile/piston/out', ESPIA + 1.3, .16); j('tile/piston/out', ESPIA + 1.6, .14); j('block/beacon/power1', ESPIA + 1.9, .08); j('random/pop', 49.2, .06)
vupt(som, FLASH - .2, .07, 400, 3200, 1.1); som.sino(FLASH + .5, (1046, 1318, 1568), .05, 1.5, 3); j('random/pop', COLA, .16); j('random/pop', 57.2, .2); j('random/eat3', 57.35, .05)
def musica():
    """original: caixinha de música e piano lembram; quando a luz volta, as cordas abrem"""
    tr = trilha.Trilha(DUR, 12); nt = trilha.nt; A = dict(F=('A3', 'C4', 'F4'), C=('G3', 'C4', 'E4'), D=('A3', 'D4', 'F4'), B=('A#3', 'D4', 'F4'), A=('A3', 'C4', 'E4'), G=('A#3', 'D4', 'G4')); bx = dict(F='F2', C='C3', D='D3', B='A#2', A='A2', G='G2')
    TEMA = [('C5', 1), ('F5', 1), ('E5', .5), ('F5', .5), ('G5', 1), ('E5', 1.5), ('C5', .5), ('C5', 2), ('D5', 1), ('F5', 1), ('E5', .5), ('D5', .5), ('C5', 1), ('D5', 3), ('C5', 1), ('A4', 1), ('C5', 1), ('F5', 1), ('G5', 1), ('A5', 1.5), ('G5', .5), ('E5', 2), ('F5', 1), ('D5', 1), ('A#4', 1), ('D5', 1), ('C5', 4)]
    p = tr.parte(0, 7.5, 76, .055); p.toca('tremolo', 0, ('D4', 'F4'), 9, 44); p.linha('caixinha', 3.5, [('C5', .5), ('F5', .5), ('E5', .5), ('F5', .5), ('G5', 1), ('E5', 1.5)], 54)
    p = tr.parte(7.2, LUZ_ - .1, 70, .085)
    for i, c in enumerate('FCDBFC'): p.toca('piano', 4 * i, bx[c], 3.9, 46); [p.toca('piano', 4 * i + 1 + q, A[c][q], 2.6, 36) for q in range(3)]; p.toca('cordas_l', 4 * i, A[c][:2], 4, 26 + 3 * i)
    p.linha('caixinha', 0, TEMA, 52, 1.1)
    p = tr.parte(LUZ_ + .2, 41.7, 88, .125)
    for i, c in enumerate('FCDBFCBC'):
        p.toca('cordas', 4 * i, A[c], 4.05, 60); p.toca('contrabaixo', 4 * i, bx[c], 3.9, 66); [p.toca('harpa', 4 * i + q * .5, nt(A[c][(0, 1, 2, 1)[q % 4]]) + 12 * (q > 3), 1, 52) for q in range(8)]; p.toca('timpano', 4 * i, bx[c], 1, 50) if i % 2 == 0 else None
    p.linha('violino', 0, TEMA, 84, 1.03); p.linha('celesta', 0, [(nt(n) + 12, d) for n, d in TEMA], 40)
    p = tr.parte(41.5, 44.3, 100, .09, True); p.toca('tremolo', 0, ('D3', 'G#3', 'B3'), 5, 86)
    p = tr.parte(44.4, DUR, 72, .125); p.volume('cordas', (0, 40), (4.5, 110), (8.5, 120), (10.5, 60), (15, 50))
    for i, c in enumerate('BCDAF'): p.toca('cordas', 4 * i * 1., A[c], 4.05, 64); p.toca('coro', 4 * i, A[c][1:], 4, 46) if 0 < i < 4 else None; p.toca('contrabaixo', 4 * i, bx[c], 3.9, 62); [p.toca('piano', 4 * i + q * .5, nt(A[c][(0, 1, 2, 1)[q % 4]]) + 12 * (q > 3), 1, 46) for q in range(8)]
    p.linha('violino', 0, [('D5', 1), ('F5', 1), ('A#5', 2), ('G5', 1.5), ('F5', .5), ('E5', 2), ('F5', 1), ('A5', 1), ('D6', 2), ('C6', 2)], 84, 1.03); p.linha('caixinha', 11.2, [('C5', .5), ('F5', .5), ('E5', .5), ('F5', .5), ('G5', 1), ('E5', 1), ('F5', 3)], 62)
    tr.grava(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS], .45)
if TESTE: exec(open(__file__.replace('laboratorio.py', 'teste_laboratorio.py')).read())
musica(); ep.camadas = dict(cor='eq=gamma=1.04:saturation=1.06:contrast=1.02', clarao=[[FLASH - .6, 1.3, 1.1, 1.1]], brilho=.2, pretos=[[HA - .24, HA, .03, .05], [HA + .5, HA + .6, .03, .05], [HB - .1, HB + .14, .03, .08]]); legendas(ep)
TESTE or tons(ep, [[ENTRA + 1.2, LUZ_ + .1, .64, 1.05, 1.0, [1.02, 1.0, 1.04]], [LUZ_ + .1, FLASH, .92, 1.05, 1.0, [1.03, 1.0, .98]], [CORTE, 99, .86, 1.05, 1.0, [1.05, 1.02, .98]]])
L_ = SA / 'legenda.ass'; L_.write_text(L_.read_text().replace('pos(540,1152)', 'pos(540,1420)'))
ep.grava(SHADER + 'TM_EXPOSURE=1.40\nSUN_ANGLE=40\nATM_MORNING_I=1.20\nT_SATURATION=1.25\nT_VIBRANCE=1.35\nTM_DARK_DESATURATION=0.00\nCAVE_LIGHTING=160\nAMBIENT_MULT=120\nATM_FOG_DISTANCE=200\n', eco=.12)
