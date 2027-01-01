"""A MEL VIROU BRUXA (aventura): o feitiço transformou o Juca em galinha. Sai igual no Blender e no Minecraft (JOGO=1).
As falas são de verdade quando existe cenas/bruxa/vozes/reais; sem ele, a cena usa silêncio do tamanho certo."""
import sys, os; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola, trilha, jogo
from escola import boneca
from PIL import ImageDraw
JOGO = bool(os.environ.get('JOGO')); Brilho.quieto = 1; CORES.update(mel=('#b23be0', .665), eu=('#e0314a', .69), juca=('#2aa35c', .665))
DUR = 56.0; ep = Episodio('bruxa', sys.argv[1], DUR, 51); som = ep.som; SA = ep.saida; R = ep.r; sk = RAIZ / 'cenas'; VZ = ep.V
TEXTO = [('mel', 1.3, 'Bobão... não surta.'), ('eu', 3.7, 'Cadê o Juca?'), ('mel', 6.3, 'Era pra ele parar de comer o meu PÃO!'), ('eu', 9.4, 'Ele continua comendo.'), ('eu', 13.0, 'Mel... tá de cabeça pra baixo.'), ('mel', 15.9, 'Eu achei que era língua de bruxa, bobão!'), ('eu', 21.85, 'Poção do a...'),
         ('mel', 23.3, 'É poção do AMENDOIM! Larga isso, bobão!'), ('mel', 28.6, 'Pronto! Agora vai dar CERTO!'), ('eu', 34.7, 'MEL!'), ('mel', 36.0, 'Shed... não olha pra baixo.'), ('juca', 42.5, 'Gente... eu botei um OVO.'), ('mel', 50.0, 'E aí, bobão... quer testar a PRÓXIMA?')]
def falas_de_mentira():
    """silêncio com o tempo de cada palavra estimado; some sozinho quando existir o arquivo de voz de verdade"""
    import subprocess; F = []
    for q in ('mel', 'eu', 'juca'):
        pal, t = [], .1
        for quem, ini, tx in TEXTO:
            if quem != q: continue
            a = t
            for w in tx.split(' '): d = .10 + .058 * len(w.strip('.,!?')); pal.append([w, round(t, 3), round(t + d, 3)]); t += d + .05 + (.42 if '...' in w else .16 if w[-1] in ',!' else 0)
            F.append((q, ini, q, a - .05, t + .12)); t += .8
        if (VZ / 'reais').exists(): continue
        if 1: (VZ / f'{q}.json').write_text(json.dumps(pal, ensure_ascii=False)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(t + .5), '-b:a', '32k', str(VZ / f'{q}.mp3')], check=True)
    if (VZ / 'reais').exists():
        R_ = dict(mel=[(0, 2.11), (3.43, 5.74), (6.86, 9.29), (10.34, 13.08), (14.00, 16.18), (16.91, 19.27), (20.16, 23.02)], eu=[(.08, 1.15), (2.61, 4.07), (5.04, 7.30), (8.13, 9.45), (9.94, 10.80)], juca=[(0, 2.70)])
        F = [(q, next_[0], q, *x) for q in R_ for next_, x in zip([(i,) for w, i, _ in TEXTO if w == q], R_[q])]
    return sorted(F, key=lambda f: f[1])
VZ.mkdir(parents=True, exist_ok=True); FALAS = falas_de_mentira()
for f in FALAS: ep.fala(*f, .13, .10)
V = lambda x, y, z: (x, y - 60, z); TS = [round(i * .1, 3) for i in range(int(DUR * 10) + 2)]
BUM, PEGA, FOLHA, AGARRA, JOGA, ESPIRRA, VIRA, OLHA, BUM2, RACHA, CHAPEU, FOGE = .15, 11.7, 19.5, 23.25, 27.9, 32.0, 32.7, 38.5, 41.0, 46.3, 48.3, 53.3
NX_, NZ_, CX_, CZ_ = -.66, 2.45, .12, 3.95          # ninho e caldeirão
# ---------------------------------------------------------------- câmera: seus olhos
def giro_cam(t): return ch(t, (0, 2), (5.0, 2), (5.35, -12), (6.0, -12), (6.4, 3), (9.3, 3), (9.7, -14), (11.0, -14), (11.5, 3), (FOLHA, 3), (22, 0), (23.2, 0), (23.6, 4), (27.3, 4), (28.2, 3), (31, 3), (33.0, 0), (35.2, 2), (38.2, 2), (38.6, 0), (40.3, 0), (40.8, -12), (45.6, -13), (48, -14), (49.5, -12), (50.1, 1), (FOGE - .1, 1), (FOGE + .55, 176), (999, 180))
def inc_cam(t): return ch(t, (0, -2), (5.0, -2), (5.4, -8), (6.1, -8), (6.5, -2), (9.4, -2), (9.8, -9), (11.0, -9), (11.5, -3), (FOLHA + .1, -3), (FOLHA + .9, -30), (21.3, -30), (21.9, -5), (23.3, -3), (32.9, -3), (33.4, -17), (34.4, -17), (34.8, -3), (OLHA - .25, -3), (OLHA + .15, -66), (40.1, -66), (40.7, -7), (45.4, -8), (46.3, -19), (49.3, -15), (50.1, -3), (999, -3))
def olhos(t):
    c = [0, 1.58, 0]
    if t > FOGE + .4: u = t - FOGE - .4; c = [.0, 1.58 + .07 * abs(S(u * 7)) * min(1, u * 2), -ch(u, (0, 0), (.8, 1.6), (3.3, 12.0), (99, 12.0))]
    g, i = math.radians(giro_cam(t)), math.radians(inc_cam(t)); return V(*c), V(c[0] + 5 * math.sin(g) * math.cos(i), c[1] + 5 * math.sin(i), c[2] + 5 * math.cos(g) * math.cos(i)), ch(t, (0, 76), (5.1, 76), (5.5, 62), (6.0, 62), (6.5, 74), (9.4, 74), (9.8, 60), (11, 60), (11.6, 74), (OLHA, 74), (OLHA + .4, 82), (40.2, 82), (41, 72), (45.6, 70), (47, 52), (49.4, 54), (50.1, 74), (FOGE, 76), (FOGE + 1, 88), (999, 90))
K = [(t, olhos(t)) for t in TS]; ep.plano(0, 999, *[[(t, q[i]) for t, q in K] for i in range(3)], .28)
ep.tremor(BUM, .9, 3.5); ep.tremor(ESPIRRA, .5, 4); ep.tremor(BUM2, .9, 3.5)
# ---------------------------------------------------------------- Mel de bruxa
ROXO, OURO = '#5a2d91', '#f0c440'
def bruxa_extras(t):
    """chapéu pontudo torto (a peça 'chapeu' se mexe inteira), capinha e laço"""
    t.peca('chapeu', 'cabeca', ROXO, (-6, -1, -6), (12, 1, 12), (0, -7.6, 0), (-4, 0, -5), infla=.1); t.peca('fita', 'chapeu', OURO, (-4, -2, -4), (8, 2, 8), (0, -1, 0), infla=.35); t.peca('fivela', 'chapeu', '#fff2b0', (-1, -2, -1), (2, 2, 1), (0, -1, -3.7), infla=.15)
    t.peca('copa1', 'chapeu', ROXO, (-4, -3, -4), (8, 3, 8), (0, -3, 0), infla=.1); t.peca('copa2', 'copa1', ROXO, (-3, -4, -3), (6, 4, 6), (0, -2.9, 0), (-5, 0, 7), infla=.1); t.peca('copa3', 'copa2', ROXO, (-2, -4, -2), (4, 4, 4), (0, -3.8, 0), (-10, 0, 16)); t.peca('ponta', 'copa3', '#6d3aad', (-1, -3, -1), (2, 3, 2), (0, -3.8, 0), (-8, 0, 30)); t.peca('estrela', 'ponta', OURO, (-1, -1, -1), (2, 2, 2), (0, -3.4, 0), (0, 0, 45), infla=.1)
    t.peca('capa', 'corpo', ROXO, (-5, 0, 0), (10, 13, 1), (0, .2, 2.5), (9, 0, 0), infla=.1); t.peca('gola', 'corpo', '#6d3aad', (-4, -1, -2), (8, 2, 5), (0, .2, -.3), infla=.55); t.peca('broche', 'corpo', OURO, (-1, -1, -1), (2, 2, 1), (0, 1.6, -2.7), (0, 0, 45), infla=-.1)
mel = vivo(ep, 'mel', boneca(SA, lisa(sk / 'moca/skin.png', SA / 's_mel.png'), 'mel', extras=bruxa_extras), luz=14)
def ato(n, *a): ATOS[n] = a; GESTOS['_v_' + n] = lambda t: (list(a[0]), list(a[1]))
ato('esconde', [24, 0, -10], [26, 0, 10], (-3, 3), (-3, 2), (-2, 0, 8)); ato('esconde2', [24, 0, -10], [26, 0, 10], (3, -3), (-4, -3), (3, 0, -9)); ato('ajeita', [-142, -22, 0], [26, 0, 10], (-3, 3), (0, 3), (0, 0, 6)); ato('agarra', [-96, 0, 4], [-88, -2, -4], (-10, 8), (11, 0), (-4, 0, 0)); ato('mexe', [-64, -12, 0], [-64, 12, 0], (-5, 5), (9, 0), (14, 0, 5)); ato('joga', [-128, 0, 10], [-20, 8, -8], (-6, 6), (-3, 2), (-4, 0, -6)); ato('tapa', [-112, -38, 0], [-112, 38, 0], (4, -4), (2, 0), (10, 0, 7))
def rota(*ks): return [(t, (lambda p: (p[0], p[1] + 60, p[2]))(V(ch(t, *[(a, x) for a, x, _ in ks], (999, ks[-1][1])), 0, ch(t, *[(a, z) for a, _, z in ks], (999, ks[-1][2]))))) for t in TS]
mel.onde = rota((0, .46, 2.2), (.9, .46, 2.2), (1.5, .42, 1.95), (23.0, .42, 1.95), (23.35, .20, 1.50), (24.6, .20, 1.55), (25.3, .42, 1.95), (27.0, .42, 1.95), (28.1, .98, 3.05), (33.2, .98, 3.05), (34.4, .46, 2.1), (999, .46, 2.1))
mel.giro = [(0, 120), (.7, 120), (1.15, 176), (5.0, 176), (5.5, 150), (6.0, 176), (9.4, 176), (9.9, 130), (11, 130), (11.5, 176), (19.6, 176), (20.1, 160), (22.6, 176), (27.0, 176), (27.35, 330), (28.1, 62), (28.5, 158), (30.9, 158), (31.3, 70), (32.0, 70), (32.5, 150), (34.2, 176), (38.4, 176), (39, 176), (40.6, 176), (41.1, 130), (45, 130), (45.6, 110), (49.5, 110), (49.95, 176), (999, 176)]
mel.olha = [(0, (0, 0)), (19.7, (0, 0)), (20.2, (24, 0)), (21.6, (24, 0)), (22.1, (0, 0)), (30.3, (0, 0)), (31.1, (14, 0)), (32.0, (14, 0)), (32.8, (0, 0)), (36, (0, 0)), (38.3, (26, 0)), (40.4, (20, 0)), (41, (6, 0)), (46, (18, 0)), (48.6, (8, 0)), (50, (0, 0)), (999, (0, 0))]; mel.inclina = [(0, 0), (999, 0)]
mel.cor = [(0, .15), (21.6, .15), (22.3, 1), (27, 1), (29, .2), (999, .2)]; mel.feliz = [(1.5, 2.1), (18.7, 19.3), (30.3, 30.9), (52.0, 52.9)]; mel.sem_piscar = [(0, 1.3), (21.9, 24), (33.4, 35.9), (41, 42.3)]
mel.atua = [(0, 1.2, 'susto', 9), (1.2, 2.6, 'esconde', 9), (2.6, 4.7, 'esconde2', 9), (4.7, 6.2, 'esconde', 9), (9.1, 11.3, 'triste', 9), (11.3, 11.75, 'esconde2', 9), (12.0, 15.8, 'encolhe', 9), (19.0, 20.0, 'junta', 9), (20.0, 22.1, 'ouve_e', 9), (22.1, 23.1, 'tapa', 9), (23.1, 24.2, 'agarra', 9), (24.2, 25.2, 'punhos', 9), (25.2, 27.2, 'esconde', 9), (27.2, 28.4, 'joga', 9), (31.0, 32.0, 'mexe', 9), (32.0, 33.6, 'susto', 9), (33.6, 35.9, 'tapa', 9), (38.2, 40.6, 'encolhe', 9), (40.6, 42.6, 'susto', 9), (42.6, 45.3, 'junta', 9), (45.3, 49.8, 've', 9), (53.0, 999, 'pede_d', 9)]
SLIP = [(2.75, 3.6), (18.9, 19.5), (30.9, 31.6)]          # o chapéu grande demais escorrega no olho e ela ajeita
def chapeu(t, k, r):
    u = max([suave(t, a, a + .16) * (1 - suave(t, b, b + .25)) for a, b in SLIP] or [0]); r['pecas']['chapeu'] = [6 * u + 1.2 * S(t * 1.3), 0, -5 * u + 1.5 * S(t * .9), 0, 3.3 * u, -.4 * u, 1, 1, 1]; r['pecas']['capa'] = [3 * S(t * 1.4) + 14 * suave(t, 27.1, 27.5) * (1 - suave(t, 28, 28.5)), 0, 0, 0, 0, 0, 1, 1, 1]
mel.extra = chapeu
# ---------------------------------------------------------------- Juca: galinha com o cabelo dele, depois gente no ninho
juca = vivo(ep, 'juca', boneca(SA, lisa(sk / 'poderes/juca-skin.png', SA / 's_juca.png'), 'juca', '#d2b6ae', '#1c1a18', semente=48), luz=14); juca.andar = False
juca.onde = [(0, V(NX_, 60 - .22, NZ_ + .12)), (999, V(NX_, 60 - .22, NZ_ + .12))]; juca.giro = [(0, 168), (45.4, 168), (46, 180), (49.8, 180), (50.4, 200), (999, 200)]; juca.olha = [(0, (0, 0)), (41.9, (0, 0)), (42.6, (14, 0)), (43.6, (14, 0)), (44.6, (0, 0)), (45.4, (0, 0)), (46, (30, 0)), (48.4, (26, 0)), (49.0, (-4, 0)), (50, (0, 0)), (999, (0, 0))]; juca.inclina = [(0, 0), (999, 0)]
juca.atua = [(0, 42.4, 'susto', 9), (45.2, 48.3, 'junta', 9), (48.3, 50.4, 'susto', 9), (50.4, 999, 'encolhe', 9)]; juca.vivo = [(BUM2 + .12, 999)]; juca.cor = [(0, .8), (999, .8)]; juca.sem_piscar = [(41, 42.6), (48.2, 50)]
def sentado(t, k, r): r['pernas'] = [-84, -80]
juca.extra = sentado
GV = bonecos.galinha(SA); preto = next(p for p in GV['pecas'] if p['nome'] == 'oculos')['uv']; GV['pecas'] = [p for p in GV['pecas'] if p['nome'] not in ('oculos', 'hasteD', 'hasteE')]; GV['luz'] = 14
for n, de, tam in (('cab1', (-2.5, -7.4, -2.6), (5, 2, 5)), ('cab2', (-2.6, -6, 1.4), (5, 4, 1)), ('cab3', (-2.7, -6, -1.8), (1, 3, 3)), ('cab4', (1.7, -6, -1.8), (1, 3, 3)), ('cab5', (-2.5, -6, -2.6), (3, 1, 1))): GV['pecas'].append(dict(nome=n, pai='cara', uv=preto, eixo=[0, 0, 0], de=list(de), tam=list(tam), infla=.05, giro=[0, 0, 0]))
BICA = [(6.9, 7.3), (9.75, 10.05), (10.15, 10.45), (10.55, 10.85), (14.2, 14.5), (17.4, 17.7), (25.9, 26.2), (29.8, 30.1)]
def galinha(t, k):
    if t >= BUM2 + .1: return None
    b = max([S(math.pi * (t - a) / (c - a)) for a, c in BICA if a <= t < c] or [0]); fala = S(math.pi * (t - 5.0) / .5) if 5.0 <= t < 5.5 else 0; asa = 46 * abs(S(t * 15)) * suave(t, 39.9, 40.2) + 30 * fala + 40 * (t < 1.1) * abs(S(t * 16)); g = ch(t, (0, 200), (4.9, 200), (5.15, 166), (9, 170), (9.6, 190), (11, 200), (19, 160), (28, 120), (34, 170), (999, 170))
    return dict(parado(V(NX_, .46 + .06 * abs(S(t * 11)) * suave(t, 39.9, 40.2), NZ_ - .05), g, dict(tronco=[20 * b, 0, 0, 0, 0, 0, 1, 1, 1], pescoco=[58 * b - 16 * fala + 4 * S(t * 1.3), 8 * S(t * .7), 9 * S(t * .5), 0, 0, 0, 1, 1, 1], asaD=[0, 0, asa, 0, 0, 0, 1, 1, 1], asaE=[0, 0, -asa, 0, 0, 0, 1, 1, 1])), tomba=[0, 0, 0, 0, 0, 0])
ep.objeto('galinha', GV, galinha)
for q in (('mel', 'gota', 2.9, 4.6, .36, 2.05, .22), ('mel', 'veia', 7.9, 9.2, .40, 2.05, .24), ('mel', 'gota', 14.9, 15.8, .36, 2.05, .22), ('mel', 'veia', 23.6, 25.0, .40, 2.05, .24), ('mel', 'excl', 33.6, 34.7, .40, 2.05, .24), ('juca', 'gota', 43.6, 45.2, .36, 2.02, .22), ('juca', 'excl', 48.4, 49.5, .36, 2.02, .24), ('mel', 'cora', 51.6, 53.2, .40, 2.05, .24)): icone(ep, *q)
# ---------------------------------------------------------------- objetos
def item(nome, bloco, f, brilha=False): v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = not brilha; ep.objeto(nome, v, f)
def pecas(nome, bloco, l, p, brilha=False, ate=999, de=0): pe = {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(ro or (0, 0, 0))) for i, (x, y, z, a, b, c, *ro) in enumerate(l)}; item(nome, bloco, lambda t, k: parado(V(*p), 0, pe) if de <= t < ate else None, brilha)
# caldeirão grande redondo, com fogo embaixo e poção que brilha
aro = [(math.cos(a) * .62, .62, math.sin(a) * .62, .17, .86, .12, 0, math.degrees(-a) + 90, 0) for a in [i * math.pi / 6 for i in range(12)]]; pecas('cald', 'black_concrete', [(0, .22, 0, 1.05, .16, 1.05)] + [(x, y, z, .36, .84, .13, 0, ry, 0) for x, y, z, _, _, _, _, ry, _ in aro] + [(math.cos(a) * .48, .08, math.sin(a) * .48, .14, .22, .14) for a in (.8, 2.4, 3.9, 5.5)], (CX_, 0, CZ_))
pecas('aro', 'gray_concrete', [(x * 1.07, 1.03, z * 1.07, .40, .12, .18, 0, ry, 0) for x, y, z, _, _, _, _, ry, _ in aro], (CX_, 0, CZ_))
pecas('pocao', 'magenta_concrete', [(0, .96, 0, 1.06, .04, 1.06), (0, .955, 0, .84, .05, 1.20), (0, .955, 0, 1.20, .05, .84)], (CX_, 0, CZ_), True)
def bolhas(t, k):
    pe = {}; fer = .35 + .65 * suave(t, 30.9, 31.3) * (1 - suave(t, 33, 35))
    for i in range(16):
        h = zlib.crc32(f'b{i}'.encode()); v = .5 + .5 * (h % 100) / 100; u = (t * v * (1 + fer) + (h // 100 % 100) / 100) % 1; a = h // 7 % 628 / 100; ra = .42 * ((h // 31 % 100) / 100) ** .5; g = .13 * (1 - .55 * u) * (.5 + .9 * fer) * min(1, 6 * u) * min(1, 5 * (1 - u)); pe[f'g{i}'] = peca_em(math.cos(a) * ra, .98 + u * (.25 + 1.0 * fer), math.sin(a) * ra, 2 * g, 2 * g, 2 * g, 30 * u, 60 * u, 0)
    return parado(V(CX_, 0, CZ_), 0, pe)
import zlib
item('bolhas', 'pink_concrete', bolhas, True)
pecas('ninho', 'hay_block', [(math.cos(a) * .40, .22, math.sin(a) * .40, .34, .44, .20, 0, math.degrees(-a) + 90, 0) for a in [i * math.pi / 4 for i in range(8)]] + [(0, .19, 0, .74, .38, .74)], (NX_, 0, NZ_))
PAO = lambda t: (NX_ + .03, .52, NZ_ - .36)
item('pao', 'bread', lambda t, k: parado(V(*(lambda b: (PAO(t)[0], PAO(t)[1] + .05 * b, PAO(t)[2]))(max([S(math.pi * (t - a) / (c - a)) for a, c in BICA if a <= t < c] or [0]))), 180, dict(g0=peca_em(0, 0, 0, .5, .5, .5, 74, 0, 15 + 4 * S(t * 2)))) if t < BUM2 else None)
# velas que flutuam
VEL = [(1.45, 2.15, 3.0), (-1.55, 2.3, 3.3), (.95, 2.75, 4.6), (-.55, 2.9, 5.0), (1.95, 1.75, 4.4), (-2.0, 1.6, 4.6), (.1, 3.2, 6.0)]
item('velas', 'white_concrete', lambda t, k: parado(V(0, 0, 0), 0, {f'g{i}': peca_em(x, y + .07 * S(t * 1.1 + i * 1.7), z, .17, .44, .17) for i, (x, y, z) in enumerate(VEL)})); item('chamas', 'orange_concrete', lambda t, k: parado(V(0, 0, 0), 0, {f'g{i}': peca_em(x, y + .17 + .07 * S(t * 1.1 + i * 1.7) + .01 * S(t * 9 + i), z, .11, .20 + .03 * S(t * 11 + i), .11, 0, 45, 0) for i, (x, y, z) in enumerate(VEL)}), True)
# nuvens de fumaça que abrem e somem
def fumaca(nome, bloco, t0, x, y, z, n, forca=1., vida=1.9, brilha=False, sem=0):
    L = []
    for i in range(n): h = zlib.crc32(f'{nome}{i}{sem}'.encode()); a = h % 628 / 100; L.append((a, (h // 628 % 100) / 100, (h // 7 % 100) / 100, (h // 77 % 100) / 100))
    def f(t, k):
        u = t - t0
        if not 0 <= u < vida: return None
        pe = {}
        for i, (a, r1, r2, r3) in enumerate(L):
            v = u / (vida * (.55 + .45 * r3))
            if v >= 1: continue
            d = forca * (1 - math.exp(-u * 4.5)) * (.35 + 1.1 * r1); g = .62 * forca ** .5 * (1 - math.exp(-u * 9)) * (1 - v) ** .8 * (.6 + .7 * r2); pe[f'g{i}'] = peca_em(math.cos(a) * d, .2 + 1.5 * r2 * forca * (1 - math.exp(-u * 3)) + .25 * u, math.sin(a) * d * .7, 2 * g, 2 * g, 2 * g, 40 * r1, 90 * r2 + 30 * u, 20 * r3)
        return parado(V(x, y, z), 0, pe) if pe else None
    item(nome, bloco, f, brilha)
for i, b in enumerate(('purple_wool', 'magenta_wool', 'white_wool')): fumaca(f'fa{i}', b, BUM - .14 if i < 2 else BUM, NX_ * .5, .3, 2.3, 15, 1.0, 1.7); fumaca(f'fb{i}', b, BUM2, NX_, .3, NZ_ - .2, 13, .75, 1.5); fumaca(f'fc{i}', b, VIRA + .1, 0, 1.0, .95, 9, .30, .9)
def penas(nome, t0, x, y, z, n):
    def f(t, k):
        u = t - t0
        if not 0 <= u < 4: return None
        pe = {}
        for i in range(n):
            h = zlib.crc32(f'{nome}{i}'.encode()); a = h % 628 / 100; r1, r2 = (h // 628 % 100) / 100, (h // 7 % 100) / 100; d = (1 - math.exp(-u * 3)) * (.3 + 1.0 * r1); yy = y + 1.4 * (1 - math.exp(-u * 4)) * (.4 + r2) - .42 * u * (.6 + .5 * r1)
            if yy > .04: pe[f'g{i}'] = peca_em(math.cos(a) * d + .09 * S(u * 3 + i), yy, math.sin(a) * d * .7, .24, .24, .2, 40 * S(u * 2 + i), 50 * u + 50 * i, 60 * S(u * 2.4 + i))
        return parado(V(x, 0, z), 0, pe) if pe else None
    item(nome, 'feather', f)
penas('pena1', BUM + .1, NX_, .6, NZ_ - .3, 9); penas('pena2', BUM2, NX_, .6, NZ_ - .3, 16); penas('pena3', VIRA + .2, 0, .9, 1.0, 9)
# ingredientes que ela joga e o espirro da poção
def joga(i, bloco):
    a = JOGA + .05 + .34 * i
    def f(t, k):
        u = (t - a) / .5
        if not 0 <= u < 1: return None
        return parado(V(.72 + (CX_ - .72) * u, 1.55 + 1.5 * u * (1 - u) - .55 * u, 2.95 + (CZ_ - 2.95) * u), 0, dict(g0=peca_em(0, 0, 0, .34, .34, .34, 400 * u, 200 * u, 0)))
    item(f'joga{i}', bloco, f)
[joga(i, b) for i, b in enumerate(('red_mushroom', 'golden_carrot', 'spider_eye'))]
def espirro(t, k):
    u = t - ESPIRRA
    if not 0 <= u < .8: return None
    pe = {}
    for i in range(22):
        h = zlib.crc32(f'e{i}'.encode()); a, b = ((h % 200) - 100) / 100, ((h // 200 % 200) - 100) / 100; w = min(1, u / (.42 + .2 * (h // 9 % 100) / 100)); g = .10 + .08 * (h // 13 % 100) / 100; pe[f'g{i}'] = peca_em(CX_ * (1 - w) + a * .55 * w, 1.05 + 1.1 * w * (1 - w) * 2 + (.45 + .5 * b) * w, CZ_ * (1 - w) + .42 * w, g, g, g, 200 * u, 100 * u, 0)
    return parado(V(0, 0, 0), 0, pe)
item('espirro', 'magenta_concrete', espirro, True)
# ---- livro e folha
FIG = dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])
def colado(nome, v, f): ep.objeto(nome, v, lambda t, k: (lambda q: None if q is None else dict(parado(q[0], q[1], FIG), **(dict(tomba=q[2]) if len(q) > 2 else {})))(f(t)))
fo = escola.fonte_; im = Image.new('RGBA', (900, 1100), '#4a2478'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 899, 1099], outline='#f0c440', width=46); d.rectangle([90, 90, 809, 1009], outline='#8a5cc0', width=12); d.text((450, 330), 'BRUXARIA', font=fo(132), anchor='mm', fill='#f0c440'); d.text((450, 470), 'PARA INICIANTES', font=fo(62), anchor='mm', fill='#f6e7b0'); d.polygon([(450, 590), (610, 860), (290, 860)], fill='#1d0d33'); d.rectangle([215, 850, 685, 900], fill='#1d0d33'); d.rectangle([340, 800, 560, 840], fill='#f0c440')
LC = escola.papel(SA, 'livro_c', im, 8.6, 10.5, '#4a2478'); LC['luz'] = 14
im = Image.new('RGBA', (1500, 980), '#f5e6bf'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 1499, 979], outline='#4a2478', width=34); d.line([750, 20, 750, 960], fill='#b99a62', width=12)
for x, l in ((390, ('FEITIÇO', 'VIRAR', 'GALINHA')),): [d.text((x, 190 + i * 150), w, font=fo(112 if i != 2 else 128), anchor='mm', fill='#7a1f6a' if i == 2 else '#3a1a52') for i, w in enumerate(l)]
[d.line([110, 660 + i * 62, 670 - 60 * (i % 2), 660 + i * 62], fill='#b08f6c', width=14) for i in range(4)]
d.ellipse([930, 430, 1290, 740], fill='#ffffff', outline='#3a1a52', width=14); d.ellipse([1180, 270, 1360, 450], fill='#ffffff', outline='#3a1a52', width=14); d.polygon([(1350, 340), (1440, 372), (1350, 404)], fill='#f2a03a'); d.rectangle([1230, 225, 1310, 285], fill='#d8344a'); d.ellipse([1275, 325, 1305, 355], fill='#1d0d33'); [d.line([x, 735, x, 850], fill='#f2a03a', width=20) for x in (1060, 1160)]
LA = escola.papel(SA, 'livro_a', im, 11.8, 7.7, '#f5e6bf'); LA['luz'] = 14
im = Image.new('RGBA', (800, 1000), '#ffd9e6'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 799, 999], outline='#e58fb0', width=20); x, y = 400, 300; d.ellipse([x - 190, y - 160, x + 10, y + 40], fill='#e0245c'); d.ellipse([x - 10, y - 160, x + 190, y + 40], fill='#e0245c'); d.polygon([(x - 178, y - 12), (x + 178, y - 12), (x, y + 200)], fill='#e0245c'); d.text((400, 640), 'POÇÃO', font=fo(170), anchor='mm', fill='#7a1238'); d.text((330, 830), 'DO A', font=fo(170), anchor='mm', fill='#7a1238'); [d.ellipse([x_ - q, y_ - q, x_ + q, y_ + q], fill='#8a3fc0') for x_, y_, q in ((610, 820, 110), (700, 870, 80), (560, 900, 60), (690, 760, 60), (740, 800, 50))]
FL = escola.papel(SA, 'folha', im, 7.4, 9.2, '#ffd9e6'); FL['luz'] = 14
def perto(t, x, y, z): """ponto na frente da câmera""" ; q = ep.camera(t, round(t * QPS))[0]; g, i = math.radians(q[3]), math.radians(q[4]); fr = (-math.sin(g) * math.cos(i), -math.sin(i), math.cos(g) * math.cos(i)); di = (-math.cos(g), 0, -math.sin(g)); ci = (-math.sin(g) * math.sin(i), math.cos(i), math.cos(g) * math.sin(i)); c = [q[0], q[1] + 1.62, q[2]]; return [c[n] + di[n] * x + ci[n] * y + fr[n] * z for n in range(3)]
def mistura(a, b, u): return [p + (q - p) * u for p, q in zip(a, b)]
def livro_c(t):
    if t >= PEGA + .55: return None
    m = [vetor(t, mel.onde)[0] - .30, -60 + 1.02 + .05 * S(t * 1.7), vetor(t, mel.onde)[2] + .30]; u = suave(t, PEGA, PEGA + .5); return mistura(m, perto(t, 0, -.30, .98), u), 180 + 24 * (1 - u), [0, 0, -14 * (1 - u) + 180 * u, 0, 0, 0]
def livro_a(t):
    if not PEGA + .55 <= t < FOLHA + .9: return None
    g = 180 * (1 - suave(t, 14.5, 15.1)); s_ = suave(t, 15.7, 16.1); q = perto(t, 0, -.25 - .30 * s_ - .7 * suave(t, FOLHA + .2, FOLHA + .8), .98 - .04 * s_); return q, 180, [0, 0, g + 2 * S(t * 1.5), 0, 0, 0]
colado('livro_c', LC, livro_c); colado('livro_a', LA, livro_a)
def folha(t):
    if t < FOLHA or t >= 27: return None
    if t < 21.35: u = min(1, (t - FOLHA) / 1.35); return V(.02 + .22 * S(u * 7) * (1 - u), 1.15 - 1.08 * u, 1.0 + .42 * u), 180, [-80 * u, 0, 26 * S(u * 7) * (1 - u), 0, 0, 0]
    chao = V(.02, .07, 1.42); w = suave(t, 21.35, 21.8); q = mistura(chao, perto(t, -.02, -.20, .92), w)
    if t < AGARRA + .10: return q, 180, [-80 * (1 - w), 0, 3 * S(t * 1.6) * w, 0, 0, 0]
    a = mao_de(mel.quadro(ep, t, round(t * QPS)), 'direito'); z = suave(t, AGARRA + .1, AGARRA + .35); return mistura(perto(t, -.02, -.20, .92), [a[0], a[1] + .12, a[2] - .05], z), 180, [0, 0, -18 * z, 0, 0, 0]
colado('folha', FL, folha)
# ---- ovo e chapeuzinho
OV = (NX_ + .02, .42, NZ_ - .78)
def ovo(t, metade):
    if t < BUM2 + .25: return None
    tr = .02 * S(t * 34) * suave(t, 45.9, 46.2) * (1 - suave(t, RACHA + 1.3, RACHA + 1.35)); ab = encaixa(t - RACHA - 1.3, 12, 9); l = [(0, -.13, 0, .30, .10, .30), (0, -.06, 0, .36, .10, .36)] if not metade else [(0, .03, 0, .36, .10, .36), (0, .11, 0, .30, .10, .30), (0, .18, 0, .20, .08, .20)]
    return dict(parado(V(OV[0] + tr + .30 * ab * metade, OV[1] + .14 - .26 * ab * metade, OV[2] + .05 * ab * metade), 0, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c) for i, (x, y, z, a, b, c) in enumerate(l)}), tomba=[0, 0, 300 * tr - 96 * ab * metade, 0, 0, 0])
item('ovo0', 'white_terracotta', lambda t, k: ovo(t, 0)); item('ovo1', 'white_terracotta', lambda t, k: ovo(t, 1))
item('racho', 'black_concrete', lambda t, k: parado(V(OV[0], OV[1] + .14, OV[2] - .19), 0, {f'g{i}': peca_em(x, y, 0, .07, .13, .03, 0, 0, r_) for i, (x, y, r_) in enumerate(((-.10, .0, 35), (-.05, .03, -35), (.0, -.01, 30), (.05, .03, -35), (.10, .0, 35))) if t > RACHA + .22 * i}) if RACHA <= t < RACHA + 1.3 else None)
sobe = lambda t: V(OV[0], OV[1] + .15 + .42 * suave(t, CHAPEU - .6, CHAPEU + .7) + .03 * S(t * 2.2), OV[2])
def chapeuzinho(l): return lambda t, k: parado(sobe(t), 40 * t, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(r or (0, 0, 0))) for i, (x, y, z, a, b, c, *r) in enumerate(l)}) if t > CHAPEU - .68 else None
item('ch1', 'purple_concrete', chapeuzinho([(0, 0, 0, .34, .035, .34), (0, .10, 0, .19, .12, .19), (.01, .19, 0, .13, .10, .13), (.03, .27, 0, .07, .09, .07)])); item('ch2', 'gold_block', chapeuzinho([(0, .045, 0, .21, .05, .21)]))
item('luzinha', 'magenta_concrete', lambda t, k: parado(sobe(t), 0, {f'g{i}': peca_em(math.cos(t * 2 + i * .785) * (.26 + .05 * S(t * 3 + i)), .12 + .16 * S(t * 1.7 + i * 2), math.sin(t * 2 + i * .785) * .26, .05, .05, .05, 45, 45, 0) for i in range(8)}) if t > CHAPEU - .68 else None, True)
# ---------------------------------------------------------------- os braços do Shed (depois viram asas) e as patas
def maos(t, d):
    lv = suave(t, PEGA - .35, PEGA + .05) * (1 - suave(t, FOLHA + .1, FOLHA + .6)); baixo = suave(t, 15.7, 16.1); pg = suave(t, 21.0, 21.3) * (1 - suave(t, AGARRA + .15, AGARRA + .5)) if d > 0 else 0; ve_ = suave(t, VIRA, VIRA + .3) * (1 - suave(t, 34.9, 35.4)); sus = suave(t, .2, .45) * (1 - suave(t, 1.3, 1.8)); bt = suave(t, FOGE - .1, FOGE + .3); pend = suave(t, 5.1, 5.4) * 0
    b = [(.43 + .01 * S(t * 2)) * d, -.60 + .012 * S(t * 2.1 + d), 1.03]
    def leva(al, u): b[:] = [p + (q - p) * u for p, q in zip(b, al)]
    leva((.38 * d, -.24 - .30 * baixo, 1.00), lv); leva((.13, -.42, .93), pg); leva((.21 * d, -.27 + .05 * S(t * 5 + d), .98), ve_); leva((.34 * d, -.30, .98), sus); leva((.33 * d, -.27 + .16 * S(t * 15), .98), bt); leva((.30 * d, -.26, .98), suave(t, OLHA, OLHA + .3) * (1 - suave(t, 40.1, 40.6))); leva((.35 * d, b[1], 1.03), suave(t, 34.9, 35.4) * (1 - suave(t, OLHA, OLHA + .3)) + suave(t, 40.1, 40.6) * (1 - suave(t, FOGE - .1, FOGE + .2))); return 1, tuple(b)
meus_bracos(ep, sk / 'voce/skin.png', maos, luz=14, asas=lambda t: t >= VIRA + .18)
patas = lambda l: (lambda t, k: parado(V(0, 0, 0), 0, {f'g{i}': peca_em(x, y + .03 * max(0, S(t * 9 + (x > 0) * 3.14)) * (39 < t < 40), z, 2 * a, 2 * b, 2 * c) for i, (x, y, z, a, b, c) in enumerate(l)}) if VIRA + .18 <= t < FOGE else None)
item('patas', 'orange_concrete', patas([(x, .24, .20, .07, .46, .07) for x in (-.15, .15)] + [(x + o, .035, .34, .06, .06, .30) for x in (-.15, .15) for o in (-.09, 0, .09)])); item('barriga', 'white_wool', patas([(0, .92, -.17, .62, .36, .30), (0, .74, -.13, .44, .16, .26)]))
# ---------------------------------------------------------------- a clareira
m = Mundo(77, 3000); r = m.r; F, B = m.F, m.B
for x in range(-7, 8):
    for z in range(-16, 10):
        d = math.hypot(x, z - 2.5)
        if d < 6.2 and r.random() < .92 - .10 * max(0, d - 2.5) or z < 1 and abs(x) < 2: B(x, -61, z, r.choice(['podzol'] * 5 + ['coarse_dirt'] * 3 + ['moss_block'] * 2))
m.casa_bonita(-5, 14, 9, 7, 4, 'spruce_planks', 'dark_oak', 'crimson', frente=-1, porta='dark_oak')
m.cogumelo(7, 10, 7, 3, 'red'); m.cogumelo(-7, 9, 6, 3, 'purple'); m.cogumelo(4, 7, 3, 1, 'purple'); m.cogumelo(-5, 6, 2, 1, 'red'); m.cogumelo(7, 2, 4, 2, 'purple')
for x, z, f in ((2, 5, 'north'), (-3, 5, 'north'), (-2, 7, 'north'), (3, 3, 'west'), (-4, 2, 'east'), (2, 8, 'north'), (-2, -5, 'east'), (2, -8, 'west')): B(x, -60, z, r.choice(('jack_o_lantern', 'jack_o_lantern', 'carved_pumpkin')) + f'[facing={f}]')
B(3, -60, 5, 'barrel[facing=up]'); B(3, -59, 5, 'candle[candles=3,lit=true]'); B(-3, -60, 4, 'spruce_log'); B(-3, -59, 4, 'candle[candles=4,lit=true]'); B(1, -60, 7, 'bookshelf'); B(1, -59, 7, 'bookshelf'); B(1, -58, 7, 'candle[candles=2,lit=true]'); B(-4, -60, 6, 'brewing_stand'); B(4, -60, 4, 'hay_block')
for x, z in ((5, 4), (-5, 3), (-3, -3), (3, -6), (-3, -10), (3, -13)): m.lampiao(x, z, 2)
livre = lambda x, z: math.hypot(x, z - 3) < 9 or abs(x) < 3 and z < 3 or -9 < x < 9 and 6 < z < 25
m.floresta(livre, 420, 9, 52, 0, 2, ('dark_oak', 'spruce', 'oak', 'cherry', 'spruce', 'birch')); m.flores(lambda x, z: abs(x) < 2 and z < 7, 1500, 26, 0, 0)
ep.cenario = m.fim(); HORA = int(os.environ.get('HORA', 1400)); ep.hora = [(0, HORA)]
if JOGO: ep.cenario = jogo.igual(ep.cenario, 60, HORA, 6)
(SA / 'colorido.json').write_text(json.dumps(dict(shader=dict(sol=(.50, .55, -.62), forca=1.02, cor_sol=(1.0, .74, .48), sombra=(.52, .48, .70)), claro=1.16, raio=60, nuvem=-60 + 46, nevoa=[26, 70], ceu=[116, 96, 190], horizonte=[250, 176, 150], item=dict(pocao=1.9, bolhas=1.7, chamas=1.9, espirro=1.9, luzinha=1.9, fa=1.25, fb=1.25, fc=1.25, velas=1.2, ch=1.5, barriga=1.2, pena=1.3))))
# ---------------------------------------------------------------- som
def j(n, t, v=.1):
    try: som.do_jogo(n, t, v)
    except KeyError: print('som que não existe:', n)
som.seco += passa(som.g.normal(0, 1, len(som.n)), 'band', [250, 1300]) * .0035
for t in np.arange(1.5, 53, 2.2): j('block/bubble_column/bubble' + str(1 + int(t) % 3), float(t), .030)
for t in np.arange(.8, 53, 3.1): j('block/campfire/crackle' + str(1 + int(t) % 6), float(t), .022)
for b in (BUM, BUM2): som.batida(b, 1.0, 46, 1.3); j('mob/evocation_illager/cast1', b, .12); j('mob/chicken/hurt1', b + .18, .16)
j('mob/chicken/say1', 5.02, .24); [j('mob/chicken/step1', (a + c) / 2, .07) for a, c in BICA]; [j('random/eat1', (a + c) / 2, .05) for a, c in BICA]; j('mob/chicken/say2', 10.95, .12)
[(vupt(som, a, .03, 500, 1800, .2), j('random/pop', b + .05, .10)) for a, b in SLIP]; vupt(som, PEGA, .05, 400, 2200, .3); j('block/chiseled_bookshelf/insert1', PEGA + .4, .16); vupt(som, 14.5, .05, 300, 1800, .5); som.pizz(15.1, 660, .09); vupt(som, FOLHA, .025, 800, 3000, 1.2); som.sino(21.8, (1046, 1318), .035, 3, 1.4); vupt(som, AGARRA, .09, 500, 3200, .22); j('random/pop', 23.6, .14)
[j('liquid/splash', JOGA + .5 + .34 * i, .07) for i in range(3)]; j('block/brewing_stand/brew1', 31.0, .18); [j('ambient/underwater/additions/bubbles' + str(1 + i), 31.0 + .25 * i, .10) for i in range(4)]; j('liquid/heavy_splash', ESPIRRA + .1, .18); j('mob/evocation_illager/cast2', VIRA, .10); som.sino(VIRA + .15, (880, 1109, 1318, 1760), .05, 2.2, 2); [j('mob/chicken/step2', 39.0 + .25 * i, .08) for i in range(4)]; j('mob/chicken/say3', 40.0, .14)
j('mob/chicken/plop', 43.9, .2); [j('mob/turtle/baby/egg_hatched' + str(1 + i % 3), RACHA + .22 * i, .12) for i in range(5)]; j('mob/turtle/baby/egg_hatched1', RACHA + 1.3, .22); som.sino(CHAPEU - .5, (784, 988, 1175, 1568), .055, 1.5, 3); vupt(som, FOGE, .08, 300, 2600, .5); [vupt(som, FOGE + .3 + .21 * i, .035, 300, 1500, .16) for i in range(15)]; [j('step/grass' + str(1 + i % 6), FOGE + .8 + .22 * i, .09) for i in range(12)]; j('mob/chicken/hurt2', FOGE + .5, .16)
def musica():
    """original: pizzicato, fagote e celesta, bruxinha atrapalhada"""
    tr = trilha.Trilha(DUR, 31); nt = trilha.nt; A = dict(a=('A3', 'C4', 'E4'), d=('A3', 'D4', 'F4'), E=('G#3', 'B3', 'E4'), F=('A3', 'C4', 'F4')); bx = dict(a='A2', d='D3', E='E2', F='F2')
    TEMA = [('E4', .5), ('A4', .5), ('C5', .5), ('B4', .5), ('A4', .5), ('G#4', .5), ('A4', 1), ('D5', .5), ('C5', .5), ('A4', .5), ('F4', .5), ('E4', 2), ('E4', .5), ('G#4', .5), ('B4', .5), ('D5', .5), ('C5', .5), ('B4', .5), ('A4', 1), ('B4', .5), ('G#4', .5), ('E4', .5), ('G#4', .5), ('A4', 2)]
    def bloco(a, b, bpm, vol, cs, inst, corta=True):
        p = tr.parte(a, b, bpm, vol, corta); n = int((b - a) * bpm / 240) + 1
        for i in range(n): c = cs[i % len(cs)]; [p.toca('pizz', 4 * i + q, bx[c] if q % 2 == 0 else A[c][1], .4, 76) for q in range(4)]; [p.toca('pizz', 4 * i + q + .5, A[c], .3, 46) for q in range(4)]
        for r_ in range(n // 4 + 1): p.linha(inst, 16 * r_, TEMA, 70); p.linha('celesta', 16 * r_ + 8, [(nt(x) + 12, y) for x, y in TEMA[12:]], 44)
        return p
    bloco(.9, FOLHA, 104, .066, 'adEa', 'fagote'); p = tr.parte(FOLHA, AGARRA, 76, .07); [p.toca('caixinha', i * .5, x, 1, 56) for i, x in enumerate(('A4', 'C5', 'E5', 'A5', 'G5', 'E5', 'C5', 'E5'))]; p.toca('cordas_l', 0, A['F'], 4, 48)
    bloco(AGARRA, 30.9, 116, .07, 'aEaE', 'clarinete'); p = tr.parte(30.9, VIRA + .2, 120, .08, True); p.toca('tremolo', 0, ('D4', 'F4', 'G#4'), 6, 78); p.linha('xilofone', 0, [(nt('E4') + q, .25) for q in range(16)], 62)
    bloco(34.6, 40.8, 92, .06, 'aE', 'fagote'); bloco(42.3, 45.9, 100, .062, 'da', 'clarinete'); p = tr.parte(45.9, 49.8, 80, .075); p.toca('tremolo', 0, ('A3', 'C4', 'E4'), 3, 52); [p.toca('harpa', 2.2 + i * .25, nt('A3') + x, 1.5, 60) for i, x in enumerate((0, 3, 7, 12, 15, 19, 24))]; bloco(49.9, FOGE, 108, .068, 'aE', 'fagote'); p = bloco(FOGE, DUR, 176, .09, 'adEa', 'xilofone')
    tr.grava(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS], .45)
musica(); ep.camadas = dict(cor='colorchannelmixer=rr=.93:gg=1.05:bb=1.22,eq=brightness=.02:gamma=1.10:saturation=.97' if JOGO else 'eq=gamma=1.02:saturation=1.07:contrast=1.02', brilho=.26, pretos=[[DUR - .25, DUR + 1, .2, .1]]); legendas(ep, ())
L_ = SA / 'legenda.ass'; L_.write_text(L_.read_text().replace('pos(540,1152)', 'pos(540,1420)'))
ep.grava(SHADER + 'TM_EXPOSURE=1.35\nSUN_ANGLE=40\nT_SATURATION=1.25\nT_VIBRANCE=1.35\nTM_DARK_DESATURATION=0.00\nAMBIENT_MULT=120\nATM_FOG_DISTANCE=200\n', eco=.10)
