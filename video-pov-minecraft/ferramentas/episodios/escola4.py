"""ELA MUDOU DE ESCOLA · parte 4: LEVARAM A MEL. Terceira pessoa, movimento Vivo. A Luna volta (falas dela reaproveitadas dos episódios 1 e 2)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola, trilha
from escola import uniforme, recolore, boneca, lugar, senta
Brilho.quieto = 1; CORES.update(mel=('#e03bd0', .74), eu=('#df3528', .74), luna=('#8a0f3c', .74), pm=('#2f62c9', .74))
DUR = 84.5; ep = Episodio('escola4', sys.argv[1], DUR, 91); som = ep.som; SA = ep.saida; R = ep.r; VZ = ep.V
def j(n, t, v=.1):
    try: som.do_jogo(n, t, v)
    except KeyError: print('som que não existe:', n)
TEXTO = [('mel', .25, 'mel', 'Novato, fala pra eles que NÃO fui eu!'), ('pm', 3.95, 'pm', 'De quem é esse armário?'), ('mel', 6.5, 'mel', 'É meu. Mas essa mochila NÃO é minha!'), ('pm', 10.2, 'pm', 'E a letra do bilhete... é igual à sua.'), ('pm', 13.9, 'pm', 'Garoto. Você viu alguma coisa?'),
    ('eu', 17.2, 'eu', 'Ela... tava com cobertura de bolo no dedo.'), ('mel', 21.3, 'mel', 'Eu joguei aquele bolo fora... pra VOCÊ não comer, novato.'), ('eu', 26.3, 'eu', 'Ué...'), ('pm', 27.9, 'pm', 'Ela vem com a gente.'), ('mel', 31.0, 'mel', 'Eu saí naquela noite... pra procurar o JUCA.')]
FIXAS = [('eu', 38.7, 'eu', 6.20, 7.72), ('luna', 42.0, 'lu1', .18, 1.62), ('eu', 45.0, 'eu', 8.62, 10.50), ('luna', 47.9, 'lu3', 13.20, 14.12), ('luna', 50.2, 'lu1', 10.50, 13.95), ('eu', 55.1, 'eu', 11.25, 11.68), ('eu', 64.6, 'eu', 14.12, 16.78), ('eu', 71.9, 'eu', 17.42, 18.25), ('luna', 73.5, 'lu2', 5.66, 6.90), ('eu', 77.5, 'eu', 18.82, 20.08), ('luna', 79.55, 'lu4', .02, 1.0)]
def falas():
    import subprocess; F = []
    for a in ('mel', 'pm', 'eu'):
        L = [x for x in TEXTO if x[2] == a]; arq = VZ / f'{a}.json'
        if not (VZ / f'{a}.ok').exists():          # ainda sem voz: silêncio com o tempo estimado
            pal, t = [], .1
            for *_, tx in L:
                for w in tx.split(' '): d = .09 + .052 * len(w.strip('.,!?')); pal.append([w, round(t, 3), round(t + d, 3)]); t += d + .045 + (.32 if '...' in w else .16 if w[-1] in ',!.' else 0)
                t += .8
            arq.write_text(json.dumps(pal, ensure_ascii=False)); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(t + .5), '-b:a', '32k', str(VZ / f'{a}.mp3')], check=True)
        pal = json.loads(arq.read_text()); i = 0
        for q, t, _, tx in L: n = len(tx.split(' ')); F.append((q, t, a, max(0, pal[i][1] - .06), pal[i + n - 1][2] + .06)); i += n
    return sorted(F + FIXAS, key=lambda f: f[1])
FALAS = falas()
for f in FALAS: ep.fala(*f, .13, .13)
for a, b in zip(FALAS, FALAS[1:]):
    if a[1] + a[4] - a[3] > b[1] + .05: print('FALA EM CIMA DE FALA', a, b)
H = lambda o: (lambda x, y, z: (o[0] + x, y - 60, o[1] + z)); K0, S0 = (60, -62), (-60, 40); k_, s_ = map(H, (K0, S0)); ep.hora = [(0, 2300), (999, 2300)]
T = dict(arm=3.7, minha=6.3, letra=10.0, garoto=13.7, conta=16.6, doi=21.0, ue=25.9, leva=27.6, olha=30.3, fim_a=35.0, sala=37.9, luna=41.6, mor=44.6, car=47.5, mim=49.9, lado=54.5, arma=57.4, bil=59.6, pag=61.9, porta=68.0, dois=71.3, baru=75.6, coin=79.2, preto=80.75)
def giro(a, b): return math.degrees(math.atan2(-(b[0] - a[0]), b[2] - a[2])) % 360
# ---------------------------------------------------------------- câmeras (terceira pessoa, um ângulo por fala)
def P(a, b, f, c0, c1, a0, a1, f0, f1=None, mao=.25): n = b - a; U_ = lambda p, q, u: f(*[x + (y - x) * u for x, y in zip(p, q)]); ep.plano(a, b, [(a + n * i / 10, U_(c0, c1, i / 10)) for i in range(11)], [(a + n * i / 10, U_(a0, a1, i / 10)) for i in range(11)], [(a, f0), (b, f1 or f0)], mao)
M0, H0, P0, AR = (-.30, 0, 3.55), (1.05, 0, 2.35), (-1.55, 0, 2.55), (-2.4, 0, 3.5)
P(0, T['arm'], k_, (1.15, 1.52, 1.75), (.85, 1.50, 2.25), (-.30, 1.36, 3.55), (-.30, 1.42, 3.55), 56, 50)          # Mel desesperada
P(T['arm'], T['minha'], k_, (1.25, .80, 2.15), (1.0, .90, 2.25), (-1.50, 1.48, 2.62), (-1.50, 1.50, 2.62), 54, 50)          # policial de baixo
P(T['minha'], T['letra'], k_, (-1.55, 1.72, 1.25), (-1.35, 1.66, 1.50), (-.30, 1.36, 3.55), (-.30, 1.40, 3.55), 50, 46)          # Mel, do lado do policial
P(T['letra'], T['garoto'], k_, (.15, 1.62, .25), (-.12, 1.60, .60), (-1.52, 1.46, 2.5), (-1.55, 1.46, 2.5), 54, 51)          # o bilhete
P(T['garoto'], T['conta'], k_, (-2.15, 2.35, 3.9), (-1.95, 2.30, 3.75), (.55, 1.05, 2.45), (.65, 1.05, 2.42), 52, 48)          # por cima do policial: Shed pequeno
P(T['conta'], T['doi'], k_, (.10, 1.44, .35), (.30, 1.44, .70), (1.0, 1.36, 2.35), (1.0, 1.40, 2.35), 50, 46)          # Shed conta
P(T['doi'], T['ue'], k_, (.95, 1.48, 1.95), (.60, 1.46, 2.40), (-.30, 1.40, 3.55), (-.30, 1.44, 3.55), 50, 43)          # Mel magoada
P(T['ue'], T['leva'], k_, (.20, 1.40, .75), (.30, 1.42, .95), (1.02, 1.42, 2.35), (1.02, 1.44, 2.35), 44, 40)
P(T['leva'], T['olha'], k_, (1.75, 1.62, -.2), (1.65, 1.58, .2), (-.2, 1.20, 4.2), (-.1, 1.20, 5.2), 56)          # os dois saindo, Shed de costas
P(T['olha'], T['fim_a'], k_, (.35, 1.46, 6.3), (.18, 1.46, 6.9), (-.25, 1.38, 8.8), (-.25, 1.42, 8.8), 50, 44)          # ela vira
P(T['fim_a'], T['sala'], k_, (.5, 1.9, -1.6), (.5, 1.8, -1.0), (.4, 1.15, 5), (.4, 1.15, 5), 58)          # Shed sozinho no corredor
P(T['sala'], T['luna'], s_, (-1.7, 2.05, 5.2), (-1.3, 1.90, 4.8), (1.9, .85, 1.0), (1.8, .90, 1.0), 56, 52)          # carteiras vazias
P(T['luna'], T['mor'], s_, (3.25, 1.52, -.45), (3.10, 1.48, -.25), (1.72, 1.22, 2.3), (1.70, 1.24, 2.3), 56, 52)          # por trás do Shed: ela já está ali
P(T['mor'], T['car'], s_, (.35, 1.28, 3.0), (.55, 1.28, 2.75), (1.62, 1.12, 1.0), (1.62, 1.14, 1.0), 52, 49)          # Shed
P(T['car'], T['mim'], s_, (-.15, 1.56, .35), (.05, 1.52, .55), (1.52, 1.12, 2.30), (1.50, 1.18, 2.30), 54, 50)          # o bolo e ela
P(T['mim'], T['lado'], s_, (1.60, 1.30, .35), (1.60, 1.38, 1.05), (1.60, 1.38, 2.55), (1.60, 1.44, 2.55), 46, 42, .12)          # olho no olho
P(T['lado'], T['arma'], s_, (-2.5, 1.20, 1.75), (-2.3, 1.20, 1.75), (1.6, 1.12, 1.75), (1.6, 1.12, 1.75), 52)          # de lado: os dois
P(T['arma'], T['bil'], k_, (.75, 1.48, 1.55), (.45, 1.48, 1.85), (-1.75, 1.25, 3.45), (-1.8, 1.28, 3.45), 52, 47)          # o armário dele
P(T['bil'], T['pag'], k_, (-1.15, 1.44, 3.50), (-1.28, 1.42, 3.50), (-2.4, 1.36, 3.5), (-2.4, 1.36, 3.5), 50, 46, .12)          # o bilhete da Mel
P(T['pag'], T['porta'], k_, (-.92, 1.60, 3.50), (-.95, 1.14, 3.50), (-2.4, 1.54, 3.5), (-2.4, 1.14, 3.5), 50, 48, .10)          # a página, descendo
P(T['porta'], T['dois'], k_, (.30, 1.52, 5.55), (.15, 1.50, 5.30), (-1.52, 1.25, 3.0), (-1.55, 1.28, 2.95), 50, 47)          # fecha a porta: ela
P(T['dois'], T['baru'], k_, (2.70, 1.40, 3.05), (2.40, 1.40, 3.08), (-1.55, 1.22, 3.10), (-1.55, 1.24, 3.10), 54, 52)          # de lado, cara a cara
P(T['baru'], T['coin'], k_, (-.15, 1.46, 2.15), (-.35, 1.46, 2.35), (-1.42, 1.40, 3.85), (-1.42, 1.42, 3.85), 50, 45)          # Shed escuta a parede
P(T['coin'], 999, k_, (-1.05, 1.46, 4.0), (-1.25, 1.46, 3.6), (-1.88, 1.40, 2.32), (-1.88, 1.44, 2.32), 46, 40, .12)          # ela
# ---------------------------------------------------------------- gente
def ato(n, *a): ATOS[n] = a; GESTOS['_v_' + n] = lambda t: (list(a[0]), list(a[1]))
ato('costas', [24, 0, -10], [24, 0, 10], (2, -2), (0, 0), (0, 0, 4)); ato('segura_m', [-62, -6, 2], [4, 0, -10], (3, -3), (0, 0), (3, 0, 3)); ato('mostra_b', [-14, 0, 8], [-80, -8, 0], (3, -3), (0, 0), (4, 0, -3)); ato('mesa', [-52, -14, 0], [-48, 14, 0], (0, 0), (2, 0), (2, 0, 4)); ato('apoia', [-58, -10, 0], [-58, 10, 0], (2, -2), (8, 0), (-4, 0, 14)); ato('abre_a', [-82, 8, 0], [4, 0, -10], (4, -3), (0, 0), (0, 0, 4)); ato('parado', [3, 0, 7], [3, 0, -7], (2, -2), (0, 0), (0, 0, 0)); ato('pendura', [-96, 10, 0], [-88, -10, 0], (-7, 6), (8, 0), (-4, 0, 6))
sk = RAIZ / 'cenas'; NS = sk / 'escola1/skins'; U = lambda s, n, g, pe, **k: uniforme(s, SA / f'u_{n}.png', g, pe, **k)
def sem_boca(im_, x0, y0):
    im = Image.open(im_).convert('RGBA'); w = im.width // 64
    for x in range(11 * w, 13 * w):
        for y in range(15 * w, 16 * w): im.putpixel((x, y), im.getpixel((10 * w, y)))
    im.save(im_); return im_
mel = vivo(ep, 'mel', boneca(SA, U(sk / 'moca/skin.png', 'mel', True, '#b9a494'), 'mel'), luz=14)
mel.onde = lugar((0, [(0, k_(*M0)), (28.3, k_(*M0)), (30.25, k_(-.25, 0, 6.3))]), (T['olha'], [(30.3, k_(-.25, 0, 8.8)), (34.6, k_(-.25, 0, 8.8))]), (T['fim_a'], [(35.0, k_(-.2, 0, 11)), (37.8, k_(-.2, 0, 17.5))]))
gMS, gMP = giro(M0, H0), giro(M0, P0); mel.giro = [(0, gMS), (3.69, gMS), (3.7, gMP), (6.29, gMP), (6.3, gMP), (9.9, gMP), (10, gMP), (16.5, gMP), (17.9, gMP), (18.7, gMS), (28.0, gMS), (28.35, 360), (30.29, 360), (30.3, 360), (30.5, 360), (31.1, 186), (34.1, 186), (34.8, 360), (999, 360)]
mel.olha = [(0, (0, 0)), (21.0, (4, 0)), (25.8, (10, 0)), (27.6, (14, 0)), (30.3, (0, 0)), (999, (4, 0))]; mel.inclina = [(0, 0), (999, 0)]; mel.cor = [(0, .2), (999, .2)]; mel.sem_piscar = [(0, 1.6)]; mel.vivo = [(0, T['sala'])]
mel.atua = [(0, 1.5, 'pendura', 9), (18.5, 20.9, 'susto', 9), (21.0, 23.4, 'encolhe', 9), (23.4, 25.9, 'junta', 9), (27.6, 30.2, 'triste', 9), (30.3, 31.1, 'parado', 9), (33.2, 35, 'triste', 9), (35, 999, 'parado', 9)]
VS = boneca(SA, sem_boca(U(sk / 'voce/skin.png', 'shed', False, '#f8d2b8', cabelo='shed'), 0, 0), 'shed3', '#f4cbb0', '#4a4258', semente=44); shed = vivo(ep, 'shed', VS, luz=14); shed.voz = 'eu'
SD, SP = (1.6, 0, 1.0), (-1.38, 0, 3.85); shed.onde = lugar((0, k_(*H0)), (T['fim_a'], k_(.45, 0, 2.6)), (T['sala'], s_(*SD)), (T['arma'], [(57.4, k_(-1.15, 0, 3.15)), (67.9, k_(-1.15, 0, 3.15))]), (T['porta'], k_(*SP)))
gSM, gSP = giro(H0, M0), giro(H0, P0); shed.giro = [(0, gSM), (13.69, gSM), (13.7, gSP), (16.59, gSP), (16.6, 140), (20.9, 140), (21, gSM), (25.89, gSM), (25.9, 150), (27.59, 150), (27.6, 20), (34.99, 20), (35, 0), (37.89, 0), (37.9, 0), (57.39, 0), (57.4, giro((-1.15, 0, 3.15), AR)), (67.99, 100), (68, 150), (69.2, 165), (75.55, 168), (75.6, 192), (76.4, 192), (77.0, 176), (78.8, 176), (999, 172)]
shed.olha = [(0, (0, 0)), (16.6, (6, 0)), (20.9, (6, 0)), (21, (0, 0)), (35.2, (12, 0)), (37.9, (16, 0)), (41.5, (16, 0)), (41.6, (-4, 0)), (44.6, (0, 0)), (999, (0, 0))]; shed.inclina = [(0, 0), (999, 0)]; shed.cor = [(0, .2), (999, .2)]; shed.sem_piscar = [(41.6, 43.4), (69.3, 72)]
shed.vivo = [(T['garoto'], T['doi']), (T['ue'], T['olha']), (T['fim_a'], T['mim']), (T['lado'], T['bil']), (T['porta'], T['coin'])]; shed.extra = senta((T['sala'], T['arma']))
shed.atua = [(13.7, 16.6, 'parado', 9), (19.6, 20.9, 'junta', 9), (25.9, 30.3, 'parado', 9), (35, 37.9, 'triste', 9), (37.9, 41.6, 'mesa', 9), (41.6, 44.6, 'mesa', 9), (47.3, 54.5, 'mesa', 9), (55.5, 57.4, 'mesa', 9), (57.4, 59.6, 'abre_a', 9), (68, 68.9, 'abre_a', 9), (69.1, 71.6, 'susto', 9), (71.6, 75.6, 'costas', 9), (75.6, 77.2, 'junta', 9), (78.4, 999, 'encolhe', 9)]
def pm_extras(t):
    """quepe de policial, distintivo dourado e cinto"""
    t.peca('quepe', 'cabeca', '#1b2850', (-4, -3, -4), (8, 3, 8), (0, -7.3, 0), infla=.65); t.peca('topo', 'quepe', '#22315f', (-5, -1, -5), (10, 1, 10), (0, -3.2, 0), (-4, 0, 0), infla=.1); t.peca('pala', 'quepe', '#0e1222', (-4, 0, -2), (8, 1, 3), (0, -.9, -4.6), (14, 0, 0), infla=-.1); t.peca('bras', 'quepe', '#e9c45c', (-1, -1, -1), (2, 2, 1), (0, -2, -4.4), (0, 0, 45), infla=-.15)
    t.peca('dist', 'corpo', '#e9c45c', (-1, -1, -1), (2, 2, 1), (2, 3.2, -2.1), (0, 0, 45), infla=-.2); t.peca('cinto', 'corpo', '#0e1222', (-4, 0, -2), (8, 1, 4), (0, 10.2, 0), infla=.35)
PV = boneca(SA, U(NS / 'noah2.png', 'pm', False, '#8f7268', casaco='#22315f', baixo='#1b2440', gravata='#0e1222', cabelo=None), 'pm', '#8f7268', '#1c1512', pm_extras, 63); PV['tamanho'] = 1.10; pm = vivo(ep, 'pm', PV, luz=14)
pm.onde = lugar((0, [(0, k_(*P0)), (28.6, k_(*P0)), (30.25, k_(-.95, 0, 5.6))]), (T['olha'], k_(.62, 0, 9.5)), (T['fim_a'], [(35.0, k_(.75, 0, 11.4)), (37.8, k_(.75, 0, 17.9))])); gPM, gPS = giro(P0, M0), giro(P0, H0)
pm.giro = [(0, gPM), (3.7, gPM), (10, 236), (13.4, 236), (13.7, gPS), (16.6, gPS), (21, gPM), (28.2, gPM), (28.6, 356), (30.29, 356), (30.3, 200), (33.9, 200), (34.9, 360), (999, 360)]; pm.olha = [(0, (4, 0)), (13.7, (10, 0)), (16.6, (10, 0)), (21, (4, 0)), (999, (4, 0))]; pm.inclina = [(0, 0), (999, 0)]; pm.cor = [(0, 0), (999, 0)]; pm.vivo = [(T['arm'], T['sala'])]
pm.atua = [(0, 9.9, 'segura_m', 9), (10, 13.6, 'mostra_b', 9), (13.7, 30.2, 'parado', 9), (30.3, 999, 'parado', 9)]
LV = boneca(SA, escola.olho_aberto(U(NS / 'luna.png', 'luna', True, '#fbeaec', cabelo='preto_rosa', so_cima=True)), 'luna', '#fdf4f5', '#2a1820', escola.luna_extras, 51); luna = vivo(ep, 'luna', LV, luz=14); LS, LK = (1.6, 0, 2.55), (-1.88, 0, 2.32)
luna.onde = lugar((0, k_(.3, 0, 14)), (T['luna'], s_(*LS)), (T['arma'], k_(*LK))); luna.giro = [(0, 180), (57.39, 180), (57.4, giro(LK, SP)), (999, giro(LK, SP))]; luna.olha = [(0, (4, 0)), (999, (4, 0))]; luna.inclina = [(0, 0), (41.6, 5), (43.4, 12), (47.5, 8), (50.0, 4), (53.6, 22), (54.5, 16), (68, 9), (73.4, 9), (75.2, 20), (79.2, 6), (80.6, 22), (999, 22)]
luna.cor = [(0, .4), (49.9, .4), (52, 1), (54.5, .8), (57.4, 0), (999, 0)]; luna.feliz = [(42.1, 43.3), (48.0, 49.2)]; luna.sem_piscar = [(49.9, 54.4), (68, 999)]; luna.vivo = [(T['luna'], T['mor']), (T['car'], T['arma']), (68.9, T['baru']), (T['coin'], 999)]
luna.atua = [(0, 47.4, 'costas', 9), (47.5, 54.4, 'apoia', 9), (54.5, 57.4, 'apoia', 9), (57.4, 999, 'costas', 9)]
def luna_x(t, k, r): v = 51.9 <= t < 54.5 or t >= 73.0; r['pecas']['vazD'] = r['pecas']['vazE'] = E(1) if v else NADA
luna.extra = luna_x
# ---- alguns alunos olhando de longe na hora da polícia
for i, (n, g, pe, cb, x, z, gi) in enumerate((('kai', False, '#fdf1ea', None, 1.3, 13, 172), ('flora', True, '#fbe3d8', 'claro', .5, 13.4, 184), ('gata', True, '#fbf7f8', 'branco', -1.5, 12.4, 190))):
    u_ = U(NS / f'{n}.png', n, g, pe, cabelo=cb, completa=n == 'flora'); v = bonecos.gente(SA, u_, n); escola.em_hd(SA, n, u_); v['luz'] = 14
    ep.objeto(n, v, lambda t, k, x=x, z=z, gi=gi, f=i * 1.9: dict(p=list(k_(x, 0, z)), giro=gi, cabeca=[3, 6 * S(t * .5 + f), 0], direito=[-4, 0, 7], esquerdo=[-4, 0, -7], pernas=[0, 0], brilho=0, pecas={}, respira=ar(t / 3.4 + f)) if t < T['olha'] else None)
# ---------------------------------------------------------------- objetos
def pecinhas(nome, bloco, pecas, f, luz=None):
    v = bonecos.item_solto(SA, nome, 'minecraft:' + bloco); v['apagado'] = True; luz and v.__setitem__('luz', luz)
    def g(t, k):
        q = f(t)
        if q is None: return None
        p, gi, tb = q; return dict(parado(p, gi, {f'g{i}': peca_em(x, y, z, 2 * a, 2 * b, 2 * c, *(ro or (0, 0, 0))) for i, (x, y, z, a, b, c, *ro) in enumerate(pecas)}), **(dict(tomba=tb) if tb else {}))
    ep.objeto(nome, v, g)
FIG = dict(fig=[0, 0, 0, 0, 0, 0, 1, 1, 1]); corredor = lambda t: t < T['sala'] or t >= T['arma']
def colado(nome, v, f): ep.objeto(nome, v, lambda t, k: (lambda q: None if q is None else dict(parado(q[0], q[1], FIG), **(dict(tomba=q[2]) if len(q) > 2 and q[2] else {})))(f(t)))
CJ = escola.cartaz(SA, 'cart_j', sk / 'poderes/juca-skin.png', 'Juca')
for i, (z, y, g) in enumerate(((1.5, 1.50, 270), (.5, 1.42, 268.5), (-.5, 1.48, 271))): colado(f'cj{i}', CJ, lambda t, z=z, y=y, g=g: (k_(-2.455, y, z), g) if corredor(t) else None)
def na_mao(a, t, lado='direito'): r = a.quadro(ep, t, round(t * QPS)); return mao_de(r, lado), r['giro']
# mochila do Juca na mão do policial
def moc(t):
    if not T['arm'] <= t < T['fim_a']: return None
    p, g = na_mao(pm, t); return [p[0], p[1] - .30, p[2]], g + 180, None
pecinhas('moc_a', 'lime_concrete', [(0, 0, 0, .40, .50, .22), (0, .27, -.01, .36, .08, .20)], moc); pecinhas('moc_b', 'green_concrete', [(0, -.09, .13, .32, .24, .07), (0, .15, .115, .41, .13, .03)], moc); pecinhas('moc_c', 'yellow_concrete', [(0, .10, .135, .06, .06, .02)], moc)
BI = escola.escrito(SA, 'bilh', ('lição lá', 'em casa?', 'tem BOLO'), 8.4, 9.8, '#ffd3e2', cora=True, pauta='#f3a9c4')
def bilh(t):
    if not T['letra'] <= t < T['garoto']: return None
    p, g = na_mao(pm, t, 'esquerdo'); return [p[0] + .10, p[1] + .33, p[2] - .20], 205, [0, 0, 4 + 1.5 * S(t * 2), 0, 0, 0]
colado('bilh', BI, bilh)
# fatia de bolo de morango que a Luna empurra pela mesa
def fatia(t):
    if not T['luna'] <= t < T['arma']: return None
    u = suave(t, 43.5, 44.4); return s_(1.72, .745, 2.02 - .30 * u), 200, None
pecinhas('fta', 'white_concrete', [(0, 0, 0, .40, .018, .40)], fatia); pecinhas('ftb', 'pink_concrete', [(0, .055, .045, .17, .085, .18), (0, .165, .045, .17, .085, .18)], fatia); pecinhas('ftc', 'white_wool', [(0, .11, .045, .175, .03, .185), (0, .222, .045, .18, .035, .19)], fatia); pecinhas('ftd', 'red_concrete', [(0, .265, .095, .055, .055, .055)], fatia)
# armário: aberto na cena do policial; na volta é o do Shed, e a porta aberta esconde quem está do outro lado
def abre(t): return 0 if not corredor(t) else 100 if t < T['sala'] else 102 * suave(t, 57.9, 58.9) if t < T['porta'] else 102 * (1 - suave(t, 68.75, 69.15))
def porta(t, meio=.47, fora=0.):
    if not corredor(t) or T['bil'] <= t < T['porta']: return None
    q = math.radians(abre(t)); return k_(-2.425 + meio * math.sin(q) + fora * math.cos(q), 1.0, 3.03 + meio * math.cos(q) - fora * math.sin(q)), 270 - abre(t)
pecinhas('porta_a', 'cyan_concrete', [(0, .0, 0, .92, 1.92, .045)], lambda t: (lambda q: q and (*q, None))(porta(t))); pecinhas('porta_b', 'gray_concrete', [(0, .62, .0, .5, .04, .06), (0, .72, .0, .5, .04, .06), (0, .82, .0, .5, .04, .06)], lambda t: (lambda q: q and (*q, None))(porta(t))); pecinhas('porta_c', 'black_concrete', [(0, 0, 0, .86, 1.84, .02)], lambda t: (k_(-2.455, 1.0, 3.5), 270, None) if corredor(t) else None)
def placa(tx, cor, arq):
    im = Image.new('RGBA', (600, 260), '#fff3f8'); d = ImageDraw.Draw(im); d.rectangle([0, 0, 599, 259], outline=cor, width=16); d.text((300, 132), tx, font=escola.fonte_(170), anchor='mm', fill=cor); return escola.papel(SA, arq, im, 7.2, 3.1)
colado('pl_mel', placa('MEL', '#b0208f', 'pl_mel'), lambda t: (lambda q: q and ([q[0][0], q[0][1] + .42, q[0][2]], q[1]))(porta(t, .47, .045)) if t < T['sala'] else None); colado('pl_shed', placa('SHED', '#c2271c', 'pl_shed'), lambda t: (lambda q: q and ([q[0][0], q[0][1] + .42, q[0][2]], q[1]))(porta(t, .47, .045)) if t >= T['arma'] else None)
def recado():
    im = Image.new('RGBA', (900, 1000), '#fff6b8'); d = ImageDraw.Draw(im); [d.line([40, y, 860, y], fill='#e6d98a', width=5) for y in range(150, 980, 130)]
    for y, tx, k, c in ((150, 'NOVATO,', 150, '#b0208f'), (350, 'olha o', 130, '#4a2340'), (500, 'CADERNO', 150, '#d8202c'), (660, 'sem nome', 130, '#4a2340'), (860, '- Mel', 120, '#b0208f')): d.text((450, y), tx, font=escola.fonte_(k), anchor='mm', fill=c)
    return escola.papel(SA, 'recado', im, 9.0, 10.0)
colado('recado', recado(), lambda t: (k_(-2.40, 1.36, 3.5), 270, [0, 0, -3, 0, 0, 0]) if T['arma'] <= t < T['pag'] else None)
def treino():
    """a mesma frase muitas vezes: a letra torta vai ficando igual à da Mel"""
    W_, H_ = 1000, 1700; im = Image.new('RGBA', (W_, H_), '#fffdf5'); d = ImageDraw.Draw(im); q = random.Random(4); n = 9
    for i in range(n):
        y = 130 + i * 180; d.line([30, y + 62, W_ - 30, y + 62], fill='#bcd0ea', width=5); e = (1 - i / (n - 1)) ** 1.1; x = 70
        for c in 'lição lá em casa?':
            f = escola.fonte_(int(96 * (1 + q.uniform(-.34, .30) * e))); w = d.textlength(c, font=f); t_ = Image.new('RGBA', (200, 220)); ImageDraw.Draw(t_).text((100, 110), c, font=f, anchor='mm', fill='#7a1238'); im.alpha_composite(t_.rotate(q.uniform(-38, 38) * e, resample=Image.BICUBIC), (max(0, int(x + w / 2 - 100)), max(0, int(y - 110 + q.uniform(-26, 26) * e)))); x += w * (1 + .10 * e) + 2
    return escola.papel(SA, 'treino', im, 10.6, 18.0)
colado('treino', treino(), lambda t: (k_(-2.38, 1.34, 3.5), 270) if T['pag'] <= t < T['porta'] else None)
for q in (('shed', 'excl', 69.35, 71.2, -.40, 1.86, .22), ('shed', 'gota', 55.0, 57.2, .34, 1.72, .20), ('mel', 'gota', 6.6, 8.4, .34, 2.02, .20)): icone(ep, *q)
# ---------------------------------------------------------------- cenário
m = Mundo(13, 2300); mo = escola.Movel(m); escola.corredor_janelas(m, mo, *K0); escola.sala_de_aula(m, mo, *S0, 4)
longe = lambda x, z: (50 < x < 84 and -74 < z < -12) or (-76 < x < -40 and 26 < z < 56)
m.P += m.luzes; m.floresta(longe, 110, 18, 90, 0, -20, ('cherry', 'oak', 'birch', 'cherry')); ep.cenario = m.fim()
for i in range(140): ep.ev(i * .58, *[f'particula cherry_leaves {K0[0] + R.uniform(4, 12):.2f} {-60 + R.uniform(3, 7):.2f} {K0[1] + R.uniform(-2, 24):.2f} 0 0 0' for _ in range(3)])
ep.camadas = dict(cor='eq=gamma=1.04:saturation=1.08:contrast=1.03', brilho=.28, pretos=[[37.4, 38.5, .30, .30], [57.15, 57.4, .2, .2], [T['preto'], 999, .05, .1]])
# ---------------------------------------------------------------- som
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'band', [200, 900]) * .003
def sirene(t0, dur, vol): f = 640 + 170 * np.sin(2 * np.pi * np.arange(int(SR * dur)) / SR / 1.3 - 1.2); som.por(pontas(passa(np.sin(2 * np.pi * np.cumsum(f) / SR), 'low', 1500), .5) * vol, t0, 1, .8)
sirene(0, 9.0, .020); sirene(33.5, 4.2, .026); som.batida(.05, .8, 46, 1.2); j('step/cloth1', 4.0, .14); j('item/book/page_turn1', 10.05, .14); som.batida(20.3, .5, 44, 1.2)
[j('step/stone' + str(1 + i % 4), 28.5 + i * .42, .06) for i in range(5)]; [j('step/stone' + str(1 + i % 4), 35.0 + i * .45, .05) for i in range(5)]; j('block/iron_door/close1', 37.3, .24)
som.batida(T['luna'], .9, 44, 1.6); som.sino(T['luna'] + .05, (1318, 1397), .035, 2.5, 2); j('random/wood_click', 44.2, .12); som.batida(51.9, .5, 40, 1.8); j('block/iron_trapdoor/open1', 57.95, .16); j('item/book/page_turn2', 59.65, .18); j('item/book/page_turn1', 61.95, .22)
j('block/iron_trapdoor/close1', 69.1, .30); som.batida(69.18, 1.0, 42, 1.8); som.sino(69.2, (1318, 1397), .05, 2.5, 2); [j('random/eat' + str(1 + i % 3), 75.75 + .33 * i, .11) for i in range(5)]; j('random/burp', 78.55, .035); som.batida(T['preto'], 1.0, 38, 1.8); [j('random/eat' + str(1 + i % 3), 82.2 + .34 * i, .07) for i in range(4)]
def musica():
    """tema da série (caixinha de música) cercando a cena; cordas tristes quando a Mel vai embora"""
    sys.path.insert(0, str(Path(__file__).parent)); from escola3_musica import TEMA
    tr = trilha.Trilha(DUR, 9); A = ('A2', ('A3', 'C4', 'E4')); F_ = ('F2', ('A3', 'C4', 'F4')); D = ('D2', ('A3', 'D4', 'F4')); E_ = ('E2', ('G#3', 'B3', 'E4'))
    p = tr.parte(0, 20.4, 104, .095)
    for i in range(9): b, c = (A, A, F_, E_)[i % 4]; [p.toca('contrabaixo', i * 4 + q, b, .8, 84 if q == 0 else 66) for q in range(4)]; [p.toca('pizz', i * 4 + q + .5, c[1:], .3, 56) for q in range(4)]; p.toca('cordas_l', i * 4, c, 4.1, 44)
    p.linha('piano', 2, [('E5', 1), ('D#5', 3), ('E5', 1), ('C5', 3), ('A4', 1), ('C5', 3), ('B4', 4), ('E5', 1), ('D#5', 3), ('F5', 1), ('E5', 3), ('C5', 1), ('B4', 5)], 58, 1.3)
    p = tr.parte(20.6, 37.6, 72, .125)
    for i, (b, c) in enumerate((A, F_, D, E_, A)): p.toca('piano', i * 4, b, 4, 60); [p.toca('piano', i * 4 + .5 + k * .5, c[(0, 1, 2, 1, 2, 1, 0)[k]], 1.2, 46) for k in range(7)]; p.toca('cordas_l', i * 4, c, 4.1, 48)
    p.linha('cello', 0, [(None, 1), ('E4', 1.5), ('D4', .5), ('C4', 1), ('A3', 3), ('C4', 1), ('D4', 1.5), ('E4', .5), ('F4', 2), ('E4', 1), ('D4', 1), ('B3', 3), ('C4', 1), ('A3', 3)], 76, 1.02)
    p = tr.parte(37.9, 41.5, 72, .06); p.linha('piano', 0, [('E5', 1), ('C5', 1), ('A4', 2.2)], 54, 1.5)
    p = tr.parte(41.7, 54.5, 100, .105); p.linha('caixinha', 1, TEMA[:16], 80, 1.5); [p.toca('coro', i * 3, c, 3.1, 50) for i, c in enumerate((('A3', 'C4'), ('A3', 'C4'), ('A3', 'D#4'), ('G#3', 'D4'), ('A3', 'C4'), ('A3', 'F4'), ('G#3', 'D4')))]
    p = tr.parte(57.4, 68.5, 92, .10); [p.toca('pizz', q, ('A2', 'E3', 'F2', 'C3')[q // 2 % 4], .4, 62) for q in range(17)]; p.linha('caixinha', 4, TEMA[:9], 66, 1.5); p.toca('tremolo', 9, ('G#4', 'B4'), 8, 56); p.volume('tremolo', (0, 20), (11, 120))
    p = tr.parte(69.3, 75.6, 88, .10); p.linha('caixinha', 1, TEMA[:7], 78, 1.5); p.toca('coro', 0, ('A3', 'C4', 'D#4'), 9, 54)
    p = tr.parte(T['preto'] + .2, DUR, 100, .12); p.linha('caixinha', 0, [('E5', 1), ('C5', 1), ('A4', 1), ('D#5', 3)], 90, 1.6)
    tr.grava(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS], .45)
musica()
# giroflex: a luz vai do vermelho para o azul devagar (sem piscar forte)
GF = []; B_ = (.66, 1.42, 1.20)          # base: o corredor sai azulado do shader; esquenta e dá contraste
for i in range(14): GF.append([i * .71, min(T['letra'], (i + 1) * .71), *B_, [1.36, 1.00, .84] if i % 2 == 0 else [1.12, 1.05, 1.02]]) if i * .71 < T['letra'] else None
tons(ep, GF + [[T['letra'], T['doi'], *B_, [1.26, 1.06, .87]], [T['doi'], T['sala'], .70, 1.30, 1.18, [1.20, 1.06, .92]], [T['sala'], T['mim'], *B_, [1.24, 1.06, .88]], [T['mim'], T['lado'], .72, 1.42, 1.24, [1.28, 1.02, .90]], [T['lado'], T['porta'], *B_, [1.24, 1.06, .88]], [T['porta'], 999, .74, 1.32, 1.24, [1.20, 1.05, .94]]])
legendas(ep, ()); arq = SA / 'legenda.ass'; arq.write_text(arq.read_text().replace('pos(540,1152)', 'pos(540,1380)')); legenda_sem_encostar(ep)
def ltr(a, b, t, k, y, c): return f'Dialogue: 2,{legenda.tempo(a)},{legenda.tempo(b)},mel,{{\\pos(540,{y})\\fs{k}\\1c{legenda.cor(c)}\\fad(180,200)}}{t}'
arq.write_text(arq.read_text() + '\n' + '\n'.join((ltr(81.2, 84.4, 'PARTE 5', 190, 860, '#ffffff'), ltr(81.8, 84.4, 'ele está mais perto...', 92, 1060, '#ffe27a'))) + '\n')
ep.grava(SHADER + 'RAIN_PUDDLES=0\nREFLECTION_RES=1.0\nBLOCK_REFLECT_QUALITY=3\nCOLORED_LIGHTING=128\nSSAO_I=120\nLIGHTSHAFT_QUALI_DEFINE=3\nTM_EXPOSURE=1.0\nXLIGHT_R=0.90\nXLIGHT_G=1.00\nXLIGHT_B=1.30\n', eco=.20)
