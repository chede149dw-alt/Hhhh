"""Motor dos episódios em primeira pessoa: falas com legenda, atores com gestos e emoções por nome, câmera e trilha.

Um episódio só declara o que acontece e quando; piscada, respiração, boca, balanço da cabeça e gesto de fala saem sozinhos.
"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from estudio import *
import bisect, bonecos, legenda
RAIZ = Path(__file__).resolve().parent.parent
CORES = dict(shed=('#c22f2f', .8), iris=('#3b57c9', .8), agente=('#2a2a30', .8), nada=('#444444', .8), mel=('#7a3fb0', .83), eu=('#c22f2f', .72), juca=('#1f7a4a', .83))
on = lambda c: E(1) if c else NADA
def vetor(t, ks):
    """ks = [(tempo, valor ou tupla)], com passagem suave"""
    n = isinstance(ks[0][1], (tuple, list)); v = (lambda i: ks[i][1]) if n else (lambda i: (ks[i][1],)); i = bisect.bisect_right(ks, t, key=lambda q: q[0]) - 1
    if i < 0 or i >= len(ks) - 1: r = list(v(max(0, min(i, len(ks) - 1))))
    else:       # pontos em sequência (trilha de corrida, câmera andando) passam direto, sem frear em cada um
        T = lambda j: ks[j + 1][0] - ks[j][0] if 0 <= j < len(ks) - 1 else -1; h = T(i); a, b = v(i), v(i + 1); par = lambda j: 0 < T(j) <= .45 and abs(T(j) - h) < .002
        if h <= .45 and (par(i - 1) or par(i + 1)):
            u = (t - ks[i][0]) / h; m0 = [(y - x) / 2 for x, y in zip(v(i - 1), b)] if par(i - 1) else [y - x for x, y in zip(a, b)]; m1 = [(y - x) / 2 for x, y in zip(a, v(i + 2))] if par(i + 1) else [y - x for x, y in zip(a, b)]
            r = [(1 + 2 * u) * (1 - u) ** 2 * x + u * (1 - u) ** 2 * p + u * u * (3 - 2 * u) * y + u * u * (u - 1) * q for x, y, p, q in zip(a, b, m0, m1)]
        else: u = suave(t, ks[i][0], ks[i + 1][0]); r = [x + (y - x) * u for x, y in zip(a, b)]
    return r if n else r[0]
def ar(u, cheia=.40, solta=.92): u %= 1; return suave(u, 0, cheia) * (1 - suave(u, cheia + .06, solta))

# gestos: tempo desde o início -> (braço direito, braço esquerdo) em graus [frente, giro, lado]
S = math.sin
GESTOS = dict(
    solto=lambda t: ([-8, 0, 6], [-8, 0, -6]), frente=lambda t: ([-34, 0, 5], [-34, 0, -5]), aponta=lambda t: ([-90 + 3 * S(t * 5), 0, 0], [-10, 0, -8]), aponta_e=lambda t: ([-10, 0, 8], [-90 + 3 * S(t * 5), 0, 0]),
    cobra=lambda t: ([-62 + 7 * abs(S(t * 6)), -6, 0], [-14, 0, -14]), oferece=lambda t: ([-62 + 2 * S(t * 3), -14, 0], [-62 + 2 * S(t * 3), 14, 0]), cruza=lambda t: ([-58, -40, 0], [-58, 40, 0]), cintura=lambda t: ([-6, 0, 42], [-6, 0, -42]),
    acena=lambda t: ([-152, 0, -10 + 15 * S(t * 13)], [-8, 0, -6]), comemora=lambda t: ([-158 + 10 * S(t * 11), 0, -16], [-158 + 10 * S(t * 11 + 1), 0, 16]), rosto=lambda t: ([-124 + 2 * S(t * 9), -24, 0], [-124 + 2 * S(t * 9 + 1), 24, 0]),
    pensa=lambda t: ([-118, -20, 0], [-46, 34, 0]), costas=lambda t: ([26, 0, -12], [26, 0, 12]), dedinhos=lambda t: ([-62 + 4 * S(t * 8), -38, 0], [-62 + 4 * S(t * 8 + 3.1), 38, 0]), grita=lambda t: ([-96 + 14 * S(t * 12), 10, 10], [-96 + 14 * S(t * 12 + 2), -10, -10]),
    ombros=lambda t: ([-52, 34, 14], [-52, -34, -14]), abraca=lambda t: ([-70, -34, 4], [-70, 34, -4]), segura=lambda t: ([-60 + 2 * S(t * 2), 0, 2], [-10, 0, -6]), zumbi=lambda t: ([-86 + 3 * S(t * 3), 0, 0], [-86 + 3 * S(t * 3 + 1), 0, 0]), corre=lambda t: ([48 * S(t * 15), 0, 6], [-48 * S(t * 15), 0, -6]),
    treme=lambda t: ([-60 + 5 * S(t * 40), -40, 0], [-60 + 5 * S(t * 43), 40, 0]), carga=lambda t: ([-28 + 4 * S(t * 31), 0, 34], [-28 + 4 * S(t * 29), 0, -34]), voa=lambda t: ([62 + 6 * S(t * 17), 0, 16], [62 + 6 * S(t * 17 + 1), 0, -16]), golpe=lambda t: ([-96, -34, 0], [30, 0, -20]), bate=lambda t: ([-60 - 60 * abs(S(t * 8)), 0, 0], [-20, 0, -8]), cai=lambda t: ([-150, 0, -24], [-150, 0, 24]), carrega=lambda t: ([-46, 6, 0], [-46, -6, 0]), lista=lambda t: ([-72, -20, 0], [-72, 20, 0]))

class Ator:
    """onde/giro/olha/cor/... são listas de (tempo, valor). Fora de "vivo" ele some."""
    def __init__(s, nome, visual, fase=0., luz=12, calmo=3.3):
        s.nome, s.visual, s.fase, s.calmo, s.voz = nome, visual, fase, calmo, None; visual['luz'] = luz
        s.onde, s.giro, s.olha, s.inclina, s.cor = [(0, (0, 0, 0))], [(0, 180)], [(0, (0, 0))], [(0, 0)], [(0, 0)]; s.bravo, s.espanto, s.triste, s.folego = [(0, 0)], [(0, 0)], [(0, 0)], [(0, 1.)]
        s.gestos, s.feliz, s.vivo, s.pulos, s.tomba, s.andar, s.sem_piscar, s.extra = [], [], [(0, 1e9)], [], [], True, [], None
        s.ar = [0.]
    def prepara(s, ep):
        r = random.Random(len(s.nome) + int(s.fase * 10)); t = .8 + s.fase; s.pisca = []
        while t < ep.dur: s.pisca.append(round(t * QPS)); t += r.uniform(1.7, 3.9); r.random() < .22 and s.pisca.append(round((t + .24) * QPS))
        s.passo, s.vel = [s.fase * 2.3], []      # fase da passada: só anda pra frente, sem pular quando a velocidade muda
        for k in range(ep.N + 2): v = s.rapidez(ep, k / QPS); s.vel.append(v); s.passo.append(s.passo[-1] + (8 + 7 * suave(v, 1.5, 5.5)) / QPS)
        for k in range(ep.N + 1): s.ar.append(s.ar[-1] + vetor(k / QPS, s.folego) / QPS / s.calmo)
    def rapidez(s, ep, t):
        if any(abs(t - c) < .06 for c in ep.cortes): return 0
        x0, _, z0 = vetor(t - .04, s.onde); x1, _, z1 = vetor(t + .04, s.onde); v = math.hypot(x1 - x0, z1 - z0) / .08; return 0 if v > 12 else v
    def braco(s, t, fala):
        g = GESTOS['solto'](t + s.fase); d, e = list(g[0]), list(g[1])
        if fala > .02:      # quem fala mexe as mãos, sem repetir igual
            w = min(1, fala * 2.2); a = [-46 + 18 * S(t * 4.1 + s.fase), 8 * S(t * 2.3), 5]; b = [-40 + 18 * S(t * 3.7 + 2 + s.fase), -8 * S(t * 2.1), -6]; d = [p + (q - p) * w for p, q in zip(d, a)]; e = [p + (q - p) * w * .8 for p, q in zip(e, b)]
        for a, b, n in s.gestos:
            w = suave(t, a - .12, a + .16) * (1 - suave(t, b - .06, b + .24))
            if w > .001: p, q = GESTOS[n](t - a); d = [x + (y - x) * w for x, y in zip(d, p)]; e = [x + (y - x) * w for x, y in zip(e, q)]
        return d, e
    def quadro(s, ep, t, k):
        if not any(a <= t < b for a, b in s.vivo): return SUMIDO
        q = s.voz or s.nome; tem = q in ep.env; b = ep.env[q][k] if tem else 0; m = ep.lento[q][k] if tem else 0; l = ep.ml[q][k] if tem else 0; f = s.fase * 3
        x, y, z = vetor(t, s.onde); v = s.vel[k]; p = s.passo[k]; cor = suave(v, 1.5, 5.5); per = suave(v, 0, 1.6) * (30 + 18 * cor) * S(p) if s.andar else 0
        y += (.05 + .06 * cor) * (1 - abs(S(p))) * suave(v, 0, 1.6)
        for a, b_, alt, n in s.pulos:
            if a <= t < b_: y += abs(S((t - a) * math.pi * n / (b_ - a))) * alt
        fech = any(j <= k < j + 3 for j in s.pisca) or any(a <= t < b_ for a, b_ in s.feliz); fech = fech and not any(a <= t < b_ for a, b_ in s.sem_piscar); ver, br, es, tr = (vetor(t, c) for c in (s.cor, s.bravo, s.espanto, s.triste))
        pe = dict(fechD=on(fech), fechE=on(fech), corF=E(1, sx=ver * fech), corA=E(1, sx=ver * (not fech)), gota=E(1, sx=.005), boca=E(min(1.3, max(.3, 1.6 * b, .9 * es * (b < .15))), dy=-.5 * min(1, b), sx=.8 + .35 * min(1, b)),
                  sobD=E(1, rz=24 * br - 16 * tr, dy=.35 * br - .7 * es - .3 * l), sobE=E(1, rz=-24 * br + 16 * tr, dy=.35 * br - .7 * es - .3 * l))
        rx, ry = vetor(t, s.olha); cab = [rx + l * 3 + ruido(t, f + 1) * 1.6 - 3, ry + ruido(t, f + 2) * 3, vetor(t, s.inclina) + S(t * 6.4 + f) * l * 5 + 3 * S(t * .9 + f)]; d, e = s.braco(t, l)
        if any(a <= t < b_ and n == 'corre2' for a, b_, n in s.gestos): w = suave(v, .5, 3); d, e = [-62 * S(p) * w, 0, 8], [62 * S(p) * w, 0, -8]
        if v > .8 and s.andar and not any(a - .1 < t < b_ + .1 for a, b_, _ in s.gestos): d[0] -= per * .8; e[0] += per * .8
        r = dict(p=[x, -60 + y, z], giro=vetor(t, s.giro), cabeca=cab, direito=d, esquerdo=e, pernas=[per, -per], brilho=0, pecas=pe, respira=ar(s.ar[k]))
        for a, b_, tb in s.tomba:
            if a <= t < b_: r['tomba'] = list(tb)
        if s.extra: s.extra(t, k, r)
        return r

class Episodio:
    def __init__(s, nome, saida, dur, semente=4):
        s.nome, s.saida, s.dur = nome, Path(saida), dur; s.saida.mkdir(parents=True, exist_ok=True); s.N = int(dur * QPS); s.som = Som(dur, semente); s.V = RAIZ / f'cenas/{nome}/vozes'; s.falas, s.atores, s.objetos, s.planos, s.evs, s.maos, s.simb, s.treme = [], {}, {}, [], [], [], [], []; s.r = random.Random(semente); s.hora = [(0, 3500)]; s.cenario = []; s.camadas = {}; s.ml = {}
    # ---- falas
    def fala(s, quem, t, arq, de, ate, vol=.125, eco=.12): s.falas.append((quem, t, arq, de, ate)); s.som.fala(quem, t, s.V / f'{arq}.mp3', de, ate, vol, eco)
    def legendas(s, trocas={}):
        P, pal = {a: json.loads((s.V / f'{a}.json').read_text()) for a in {f[2] for f in s.falas}}, []
        for q, t, a, de, ate in s.falas:
            j = []
            for w, x, y in [[w, t + x - de, t + min(y, ate) - de] for w, x, y in P[a] if de - .05 <= x < ate]:
                w = trocas.get(w, w)
                if j and (j[-1][2] - j[-1][1] < .13 and j[-1][0][-1] not in '.!?,' or len(j[-1][0]) == 1): j[-1] = [j[-1][0] + ' ' + w, j[-1][1], y]
                else: j.append([w, x, y])
            for i, (w, x, y) in enumerate(j): pal.append((q, max(0, x), j[i + 1][1] if i + 1 < len(j) and j[i + 1][1] - y < .5 else min(y + .18, s.dur), w))
        legenda.escrever(s.saida, pal, {q: CORES.get(q, ('#444444', .83)) for q in {f[0] for f in s.falas}})
    # ---- cena
    def ator(s, nome, visual, **k): s.atores[nome] = Ator(nome, visual, **k); return s.atores[nome]
    def objeto(s, nome, visual, f): s.objetos[nome] = (visual, f)
    def plano(s, de, ate, cam, alvo, fov=56, mao=1.): s.planos.append((de, ate, cam if isinstance(cam, list) else [(de, cam)], alvo if isinstance(alvo, list) else [(de, alvo)], fov if isinstance(fov, list) else [(de, fov)], mao))
    def ev(s, t, *e): s.evs += [(t, x) for x in e]
    def fumaca(s, t, x, y, z, n=12, q='poof', esp=.6): s.ev(t, *[f'particula {q} {x + s.r.uniform(-esp, esp):.2f} {y + s.r.uniform(-esp, esp):.2f} {z + s.r.uniform(-esp, esp):.2f} {s.r.uniform(-.05, .05):.2f} {s.r.uniform(.01, .06):.2f} {s.r.uniform(-.05, .05):.2f}' for _ in range(n)])
    def simbolo(s, quem, qual, de, ate, lado=.42, alt=1.98): s.simb.append((quem, qual, de, ate, lado, alt)); s.som.do_jogo('random/pop', de, .13)
    def mao(s, de, ate, tipo='aponta'): s.maos.append((de, ate, tipo))
    def tremor(s, t, forca=.8, cai=6): s.treme.append((t, forca, cai))
    def camera(s, t, k):
        i = next((i for i, p in enumerate(s.planos) if t < p[1]), len(s.planos) - 1); de, ate, cam, alvo, fov, mao = s.planos[i]; c, m = vetor(t, cam), vetor(t, alvo); l = s.ml['eu'][k] if 'eu' in s.ml else 0; tr = sum(f * math.exp(-(t - a) * d) for a, f, d in s.treme if t >= a)
        c = [c[0] + ruido(t, 11) * .028 * mao, c[1] + ruido(t, 14) * .018 * mao + ar(t / 3.4) * .022 * mao, c[2]]; dx, dy, dz = (m[j] - c[j] for j in range(3))
        return [c[0], c[1] - 1.62, c[2], math.degrees(math.atan2(-dx, dz)) % 360 + ruido(t, 12) * .8 * mao + tr * .8 * math.sin(t * 36), -math.degrees(math.atan2(dy, math.hypot(dx, dz))) + ruido(t, 13) * .6 * mao + math.sin(t * 7) * l * .5 * mao + tr * .8 * math.sin(t * 43)], round(vetor(t, fov), 3), i
    MAOS = dict(aponta=lambda t: ([-82, -20, -4], [40, 0, 0]), duas=lambda t: ([-62 + 3 * S(t * 7), -20, -4], [-62 + 3 * S(t * 7 + 1), 20, 4]), segura=lambda t: ([-72 + 2 * S(t * 2), -14, 0], [40, 0, 0]), minera=lambda t: ([-70 - 34 * abs(S(t * 9)), -16, 0], [40, 0, 0]), oferece=lambda t: ([-76 + 2 * S(t * 3), -20, -4], [-76 + 2 * S(t * 3), 20, 4]), pesca=lambda t: ([-66 + 3 * S(t * 1.6), -18, 0], [40, 0, 0]), esquerda=lambda t: ([40, 0, 0], [-80, 20, 4]))
    def bracos(s, t, cam):
        w, d, e = 0, [40, 0, 0], [40, 0, 0]
        for a, b, n in s.maos:
            u = suave(t, a - .15, a + .2) * (1 - suave(t, b - .1, b + .25))
            if u > w: p, q = s.MAOS[n](t - a); w = u; d = [40 + (p[0] - 40) * u, p[1], p[2]]; e = [40 + (q[0] - 40) * u, q[1], q[2]]
        if w < .03: return SUMIDO
        g = math.radians(cam[3]); r = -.12; return dict(p=[cam[0] + math.sin(g) * r, cam[1], cam[2] - math.cos(g) * r], giro=cam[3], cabeca=Z9, direito=[d[0] + cam[4] * .8, d[1], d[2]], esquerdo=[e[0] + cam[4] * .8, e[1], e[2]], pernas=[0, 0], brilho=0, pecas={})
    def simbolos(s, t, quem, r):
        pe = {n: NADA for n in ('excl', 'veia', 'gota', 'cora')}
        for q, n, a, b, lado, alt in s.simb:
            if q == quem and a <= t < b: u = max(.005, (1 - math.exp(-(t - a) * 11) * math.cos((t - a) * 16)) * (1 - suave(t, b - .12, b)) * .8); pe[n] = [0, 14 * S(t * 3), 10 * S(t * 5), 16 * lado, 24 - 16 * (alt + .03 * S(t * 4)), 2.5, u, u, u]
        return dict(p=r['p'], giro=r['giro'], cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=1, pecas=pe)
    def abre(s, q, d):
        """abre um espaço de d segundos no instante q: tudo o que vem depois anda para a frente, som junto"""
        z = lambda t: t + d if t >= q - 1e-6 else t; ks = lambda l: [(z(a), v) for a, v in l]; s.dur += d; s.N = int(s.dur * QPS)
        s.falas = [(f[0], z(f[1]), *f[2:]) for f in s.falas]; s.planos = [(z(a), z(b), ks(c), ks(m), ks(f), g) for a, b, c, m, f, g in s.planos]; s.evs = [(z(t), e) for t, e in s.evs]; s.maos = [(z(a), z(b), n) for a, b, n in s.maos]; s.treme = [(z(t), f, c) for t, f, c in s.treme]; s.simb = [(a, b, z(c), z(e), *r) for a, b, c, e, *r in s.simb]; s.hora = ks(s.hora)
        for a in s.atores.values():
            for n in ('onde', 'giro', 'olha', 'inclina', 'cor', 'bravo', 'espanto', 'triste', 'folego'): setattr(a, n, ks(getattr(a, n)))
            a.gestos = [(z(x), z(y), n) for x, y, n in a.gestos]; a.feliz = [(z(x), z(y)) for x, y in a.feliz]; a.vivo = [(z(x), z(y)) for x, y in a.vivo]; a.pulos = [(z(x), z(y), *r) for x, y, *r in a.pulos]; a.tomba = [(z(x), z(y), r) for x, y, r in a.tomba]
            if a.extra: f = a.extra; a.extra = lambda t, k, r, f=f: f(t - d if t >= q + d else min(t, q - .01), k, r)
        s.objetos = {n: (v, (lambda t, k, f=f: f(t - d if t >= q + d else min(t, q - .01), k))) for n, (v, f) in s.objetos.items()}
        o = s.som; i, m = int(q * SR), np.zeros(int(d * SR)); o.dur += d
        o.seco = np.concatenate([o.seco[:i], m, o.seco[i:]]); o.sala = np.concatenate([o.sala[:i], m, o.sala[i:]]); o.trilhas = {n: np.concatenate([x[:i], m, x[i:]]) for n, x in o.trilhas.items()}; o.n = np.arange(len(o.seco)) / SR
    # ---- fecha tudo
    def grava(s, shader='', eco=.25, **som):
        s.env, s.lento, s.ml = s.som.bocas(s.N); s.cortes = [p[0] for p in s.planos[1:]]; [a.prepara(s) for a in s.atores.values()]; s.evs.sort(key=lambda e: e[0]); qs, j, ant = [], 0, -1
        for k in range(s.N):
            t = k / QPS; cam, fov, pl = s.camera(t, k); ev = []; at = {}; to = {}
            while j < len(s.evs) and s.evs[j][0] <= t: ev.append(s.evs[j][1]); j += 1
            for n, a in s.atores.items():
                r = a.quadro(s, t, k); tb = r.pop('tomba', None) if r is not SUMIDO else None; at[n] = limpa(r)
                if tb: at[n]['tomba'] = tb
                if any(x[0] == n for x in s.simb): at['s_' + n] = limpa(s.simbolos(t, n, r))
            if s.maos: at['bracos'] = limpa(s.bracos(t, cam))
            for n, (_, f) in s.objetos.items():
                r = f(t, k) or SUMIDO; r = dict(r); tb = r.pop('tomba', None); at[n] = limpa(r)
                if tb: at[n]['tomba'] = tb
            qs.append(dict(cam=r4(cam), fov=fov, corte=k > 0 and pl != ant, atores=at, eventos=ev, hora=int(vetor(t, s.hora)))); ant = pl
        [a.depois(qs, n) for n, a in s.atores.items() if hasattr(a, 'depois')]
        vis = {n: a.visual for n, a in s.atores.items()}; vis.update({n: v for n, (v, _) in s.objetos.items()})
        for q in {x[0] for x in s.simb}: vis['s_' + q] = dict(bonecos.simbolos(s.saida))
        if s.maos: vis['bracos'] = bonecos.so_bracos(s.saida, RAIZ / 'cenas/voce/skin.png'); vis['bracos']['luz'] = 12
        json.dump(dict(preparo=s.cenario, atores={n: dict(tipo='minecraft:zombie', visual=v) for n, v in vis.items()}, quadros=qs), open(s.saida / 'cena.json', 'w')); (s.saida / 'shader_opcoes.txt').write_text(shader)
        (s.saida / 'camadas.json').write_text(json.dumps(dict(dict(cor='eq=gamma=1.08:saturation=1.10'), **s.camadas))); s.som.fecha(s.saida / 'som.wav', eco=eco, **som); print(s.nome, s.N, 'quadros', len(s.cenario), 'comandos')
def parado(p, giro=0, pecas=None, brilho=0): return dict(p=list(p), giro=giro, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=brilho, pecas=pecas or {})

# ---- energia de anime
def peca_em(x, y, z, sx=1, sy=1, sz=1, rx=0, ry=0, rz=0): return [rx, ry, rz, 16 * x, 24 - 16 * y, -16 * z, max(sx, .005), max(sy, .005), max(sz, .005)]
def risco(a, b, g):
    d = [b[i] - a[i] for i in range(3)]; c = math.sqrt(sum(v * v for v in d)) + 1e-6
    return peca_em(*[(a[i] + b[i]) / 2 for i in range(3)], g, c * 16 / 14, g, math.degrees(math.acos(max(-1, min(1, d[1] / c)))), math.degrees(math.atan2(d[0], -d[2])), 0)
def aura(ep, nome, forte, fraca, onde, forca, ondas=(), tam=1., raios=True):
    """chamas em volta de alguém. onde(t) -> posição no mundo; forca(t) -> 0 a 2; ondas = instantes em que sai um anel pelo chão. Chama que tapa quem está de perto some"""
    v = bonecos.energia(ep.saida, nome, forte, fraca)
    def f(t, k):
        fo = forca(t); on = next((a for a in ondas if a <= t < a + .7), None)
        if fo < .03 and on is None: return None
        p = onde(t); cam = ep.camera(t, k)[0]; vx, vz = cam[0] - p[0], cam[2] - p[2]; di = math.hypot(vx, vz) or 1; vx, vz = vx / di, vz / di; tapa = lambda x, z: x * vx + z * vz > .05 * tam and di < 7
        pe = {n: NADA for n in ('n', 'm', 'f', 'o0', 'o1', 'o2', 'o3', 'p0', 'p1')}
        for i in range(18):
            u = (t * (1.5 + .12 * (i % 5)) + i * .377) % 1; a = i * 2.4 + t * 1.1; r = (.62 + .12 * (i % 3)) * (1 - .35 * u) * (.8 + .2 * fo) * tam; x, z = math.cos(a) * r, math.sin(a) * r; h = math.sin(math.pi * u) ** .7 * fo * tam
            pe[f's{i}'] = NADA if fo < .03 or tapa(x, z) else peca_em(x, .15 + u * 2.3 * tam * fo ** .5, z, .55 * (1 - .5 * u) * tam, h * .95, .55 * (1 - .5 * u) * tam, 0, i * 40 + t * 90)
        r_ = random.Random(k // 2 * 17 + len(nome)); i = 0
        if raios and fo > .3:
            for w in range(4):
                a = r_.uniform(0, 6.28); q = [(math.cos(a + e) * d * tam, r_.uniform(.2, 1.8) * tam, math.sin(a + e) * d * tam) for e, d in ((0, .55), (.35, .75), (.8, .85))]
                if any(tapa(x, z) for x, _, z in q): continue
                for b, c in zip(q, q[1:]): pe[f'l{i}'] = risco(b, c, .3 * tam); i += 1
        for i in range(i, 24): pe[f'l{i}'] = NADA
        for i in range(20):
            if on is None: pe[f'a{i}'] = NADA; continue
            u = (t - on) / .7; R = .6 + 9 * (1 - (1 - u) ** 2); a = i / 20 * 6.2832; pe[f'a{i}'] = peca_em(math.cos(a) * R, .25, math.sin(a) * R, R * .68, 1.6 * (1 - u), 1.5 * (1 - u), 0, math.degrees(a) + 90)
        return parado(p, 0, pe, 1)
    ep.objeto(nome, v, f)
def pedrinhas(ep, nome, item, onde, janelas, n=16, raio=(1.0, 3.2), tam=.5, semente=3):
    """pedaços do chão que sobem devagar enquanto a energia dura"""
    r = random.Random(semente); L = [(r.uniform(0, 6.28), r.uniform(*raio), r.uniform(0, .5), r.uniform(.4, 1), r.uniform(0, 360)) for _ in range(n)]
    def f(t, k):
        j = next(((a, b) for a, b in janelas if a <= t < b), None)
        if not j: return None
        pe = {}; p = onde(t)
        for i, (a, d, at, s, g) in enumerate(L): v = max(0, t - j[0] - at); pe[f'g{i}'] = peca_em(math.cos(a) * d, -.3 + min(2.6 * s + .5, 1.5 * v ** .8), math.sin(a) * d, s * tam, s * tam, s * tam, g + t * 60, g * 2 + t * 40)
        return parado(p, 0, pe)
    ep.objeto(nome, bonecos.item_solto(ep.saida, nome, item), f)

# ---- trilhas prontas
def alegre(som, a, b, v=.05, bt=.25, r=262, bat=0, mel=(0, 4, 7, 4, 9, 7, 4, None, 5, 9, 12, 9, 7, 5, 4, 2), baixo=(0, 0, 5, 7)):
    for i, t in enumerate(np.arange(a, b, bt)):
        q = mel[i % len(mel)]
        if q is not None: som.pizz(t, r * 2 ** (q / 12), v)
        if i % 4 == 0: som.pizz(t, r / 2 * 2 ** (baixo[i // 4 % len(baixo)] / 12), v * 1.3)
        if bat:
            if i % 4 == 0: som.tambor(t, bat, 60)
            if i % 4 == 2: d = D(.09); som.por(passa(som.g.normal(0, 1, len(d)), 'high', 2500) * np.exp(-d * 45) * bat * .2, t, 1, .2)
def doce(som, a, b, v=.03):
    for i, t in enumerate(np.arange(a, b, 1.7)): c = ([0, 4, 7, 11], [9, 12, 16, 19], [5, 9, 12, 16], [7, 11, 14, 17])[i % 4]; som.corda(t, min(2.0, b - t), [nota(q + 12) for q in c], v, .5, 1100); [som.sino(t + .42 * j, (nota(q + 24),), .022, 4, 1.0) for j, q in enumerate(c) if t + .42 * j < b]
def arranha(som, t):
    d = D(.5); f = 900 * np.exp(-d * 5) + 90; som.por(np.sin(2 * np.pi * np.cumsum(f * (1 + .5 * np.sin(2 * np.pi * 14 * d))) / SR) * np.exp(-d * 4) * .12 + passa(som.g.normal(0, 1, len(d)), 'band', [600, 3500]) * np.exp(-d * 7) * .14, t, 1, .3)
def vupt(som, t, v=.05, a=500, b=3000, dur=.22): d = D(dur); som.por(passa(som.g.normal(0, 1, len(d)), 'band', [a, b]) * np.sin(np.pi * d / dur) * v * 3, t, 1, .2)
def ambiente(som, forca=.004): som.seco += passa(som.g.normal(0, 1, len(som.n)), 'band', [160, 700]) * forca
