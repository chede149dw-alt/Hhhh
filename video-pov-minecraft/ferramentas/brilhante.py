"""MOVIMENTO BRILHANTE: o jeito de animar dos vídeos de referência, dentro do Minecraft.

Receita: rosto sem boca nem sobrancelha (só olhos, piscada e corado); a cabeça marca cada palavra e troca o lado da inclinação; a pose encaixa rápido, passa um
pouquinho do ponto e fica parada; símbolos desenhados (raiva, susto, gota, coração); câmera nos olhos de quem filma, com viradas rápidas e braços pequenos na
borda; cor viva, relevo nas texturas, água clara com espuma branca na beira e fundo do mar azul-claro."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
import episodio
from episodio import *
from PIL import Image, ImageDraw, ImageFilter
SHADER = 'GENERATED_NORMALS=true\nENTITY_GN_AND_CT=false\nCOATED_TEXTURES=true\nGENERATED_NORMAL_MULT=130\nWATER_STYLE_DEFINE=1\nWATER_CAUSTIC_STYLE_DEFINE=1\nWATER_FOAM_I=0\nWATER_ALPHA_MULT=60\nWATER_FOG_MULT=170\nUNDERWATERCOLOR_R=85\nUNDERWATERCOLOR_G=130\nUNDERWATERCOLOR_B=130\nT_SATURATION=1.20\nT_VIBRANCE=1.30\nTM_CONTRAST=1.05\n'
CORES.update(mel=('#e03bd0', .80), eu=('#df3528', .70), juca=('#1fa35a', .80))
def golpe(x, pico=.075): return 0 if x < 0 else x / pico * math.exp(1 - x / pico)           # sobe num instante, cai macio
def encaixa(x, v=17., f=15.): return 0 if x <= 0 else 1 - math.exp(-x * v) * math.cos(x * f)          # chega rápido e passa um pouco do ponto
# Poses do estilo. O braço abre PARA O LADO (terceiro número), quase nunca aponta para a câmera: apontado, ele vira um bloco que tampa o corpo. Cada braço faz uma coisa.
GESTOS.update(larga=lambda t: ([-10, 0, 82], [-10, 0, -82]), deboche=lambda t: ([-10, 0, 118 + 5 * S(t * 5)], [-10, 0, -40]), deboche_e=lambda t: ([-10, 0, 40], [-10, 0, -118 - 5 * S(t * 5)]),
    emburra=lambda t: ([-52, -46, -4], [-40, 48, 4]), vergonha=lambda t: ([-38, -42, -5], [-33, 42, 5]), caidos=lambda t: ([4, 0, 26 + 3 * S(t * 2.4)], [4, 0, -26 - 3 * S(t * 2.4)]),
    cabeca=lambda t: ([-154 + 15 * S(t * 12), 0, -20 - 8 * S(t * 12)], [-154 - 15 * S(t * 12), 0, 20 - 8 * S(t * 12)]), socorro=lambda t: ([-12, 0, 128 + 24 * S(t * 15)], [-12, 0, -128 + 24 * S(t * 15)]),
    dedo=lambda t: ([-10, 0, 38], [-14, 0, -140 + 13 * S(t * 10)]), pede=lambda t: ([-62 + 4 * S(t * 3), 10, 8], [-6, 0, -36]), festa=lambda t: ([-10, 0, 132 + 11 * S(t * 9)], [-10, 0, -132 + 11 * S(t * 9)]), nina=lambda t: ([-10, 0, 74 + 13 * S(t * 2.4)], [-10, 0, -74 + 13 * S(t * 2.4)]))
# Poses do vídeo de referência de 31/12, com o braço RETO. O usuário vetou cotovelo e joelho dobrando ("parece creepypasta"): nunca mais usar.
# Regra: UM braço faz o gesto, o outro fica solto e aberto; chega em menos de meio segundo e fica PARADO até a frase acabar. Só a cabeça marca as palavras.
def pose(nome, d, e): GESTOS[nome] = lambda t: (list(d), list(e))
S_D, S_E = [2, 0, 30], [2, 0, -30]
pose('ponta_d', [-12, 0, 122], S_E); pose('ponta_e', S_D, [-12, 0, -122]); pose('solto_2', [2, 0, 24], [2, 0, -24]); pose('oferta_d', [-50, 0, 26], S_E); pose('oferta_e', S_D, [-50, 0, -26])
pose('maozinhas', [-46, -42, -5], [-40, 43, 5]); pose('no_peito', [-38, -42, -5], [-33, 42, 5]); pose('abertos', [-12, 0, 62], [-12, 0, -62]); pose('festa_2', [-8, 0, 132], [-8, 0, -132]); pose('cintura_2', [-6, 0, 40], [-6, 0, -40]); pose('carrega', [-62, -8, 2], [-62, 8, -2]); pose('le_2', [-60, -14, 0], [-60, 14, 0]); pose('abraco_2', [-34, 0, 62], [-34, 0, -62]); pose('cabeca_2', [-150, 0, -18], [-150, 0, 18])
def mao_de(r, lado='direito', d=9.2, tam=1.):
    """onde está a mão, já com ombro e cotovelo: serve para prender o que ela segura"""
    def rot(v, x, y, z):          # mesma ordem do jogo: x, depois y, depois z
        a, b, c = v; q = math.radians(x); b, c = b * math.cos(q) - c * math.sin(q), b * math.sin(q) + c * math.cos(q); q = math.radians(y); a, c = a * math.cos(q) + c * math.sin(q), -a * math.sin(q) + c * math.cos(q); q = math.radians(z); return a * math.cos(q) - b * math.sin(q), a * math.sin(q) + b * math.cos(q), c
    k = 0 if lado == 'direito' else 2; f, l = (r.get('dobra') or [0] * 4)[k:k + 2]; v = (0, 4.5, 0); v = tuple(a + b for a, b in zip(v, rot((0, d - 4.5, 0), f, 0, l))); a, b, c = rot(v, *r[lado]); mx, my, mz = (a + (-5 if k == 0 else 5)) / 16 * tam, (24 - (b + 2)) / 16 * tam, -c / 16 * tam
    g = math.radians(r['giro']); return [r['p'][0] + mx * math.cos(g) - mz * math.sin(g), r['p'][1] + my, r['p'][2] + mx * math.sin(g) + mz * math.cos(g)]
class Brilho(Ator):
    """ator com o movimento brilhante; use brilho(ep, nome, visual)"""
    batidas = ()
    firme = 1          # 1 = ninguém balança de um lado para o outro ao falar (o usuário reclamou: "tomba pro lado, tomba pro outro"). Corpo parado; a cabeça só acena de leve
    boca = 0          # 1 = boca de volta, mexendo com a voz (boneca(..., boca=cor)); o padrão do canal é sem boca
    mola = None; quieto = 0          # mola = (velocidade, amortecimento) do braço; quieto = 1 deixa o braço parado depois que chega
    calma = 0          # 0 = agitado (praia, escola 1); 1 = devagar e suave: pouca marcação na cabeça, braço que chega sem balançar, corpo quase parado
    def prepara(s, ep):
        super().prepara(ep); s.batidas = []; q = s.voz or s.nome; P = {}
        for quem, t, a, de, ate in ep.falas:
            if quem != q: continue
            P[a] = P.get(a) or json.loads((ep.V / f'{a}.json').read_text())
            for w, x, y in P[a]:
                if de - .06 <= (x + y) / 2 < ate: s.batidas.append((t + x - de, 1.45 if w.strip('.,!?…').isupper() and len(w) > 2 else .85))
        s.batidas.sort(); s.frases = []
        for a, _ in s.batidas:
            if s.frases and a - s.frases[-1][1] < .7: s.frases[-1][1] = a
            else: s.frases.append([a, a])
        r = random.Random(len(q) * 7 + 3); s.lados = []; l = 1
        for i, (t, f) in enumerate(s.batidas): l = -l if r.random() < .72 else l; s.lados.append(l * r.uniform(3.5, 8.5) * (1.2 if f > 1 else 1))
        s.molas(ep)
    def aceno(s, t):
        """1 enquanto a pessoa fala, 0 calada; entra e sai macio"""
        x = 0
        for a, b in s.frases: x = max(x, suave(t, a - .10, a + .25) * (1 - suave(t, b + .10, b + .55)))
        return x
    def pulso(s, t): return (1 - .72 * s.calma) * sum(f * golpe(t - a, .075 + .13 * s.calma) for a, f in s.batidas if 0 <= t - a < .6 + .6 * s.calma)
    def lado(s, t):
        if s.firme: return 0
        i = bisect.bisect_right([a for a, _ in s.batidas], t) - 1
        if i < 0: return 0
        a = s.batidas[i][0]; ant = s.lados[i - 1] if i and a - s.batidas[i - 1][0] < 1.2 else 0; x = ant + (s.lados[i] - ant) * (suave(t, a, a + .55) if s.calma else encaixa(t - a, 13, 9)); return (1 - .60 * s.calma) * x * (1 - suave(t, a + .55, a + 1.1 + .6 * s.calma))
    def alvo(s, t, i):
        """onde o braço i (0 = direito, 1 = esquerdo) quer estar. A pose vale até a próxima começar: o braço vai direto de uma para a outra, sem cair no meio"""
        d = [-6, 0, 15] if i == 0 else [-6, 0, -15]
        for j, (a, b, n) in enumerate(s.gestos):
            if a <= t < (b if j + 1 == len(s.gestos) or s.gestos[j + 1][0] - b > .40 else s.gestos[j + 1][0]): d = list(GESTOS[n](t - a)[i])
        if s.firme: return [d[0] + .5 * S(t * 1.1 + s.fase + i), d[1], d[2] + .5 * S(t * .9 + s.fase + 2 * i)]
        p, l = s.pulso(t), s.lado(t); l *= .3 if abs(d[1]) > 25 else 1; mao = 1 if (l > 0) == (i == 0) else .3          # em cada palavra um braço marca mais que o outro
        if s.quieto: return [d[0] - 5 * p * mao + .5 * S(t * 1.9 + s.fase + i), d[1], d[2] + (3 if i == 0 else -3) * p * mao + .5 * S(t * 1.5 + s.fase + 2 * i)]
        return [d[0] - 7 * p * mao + 2 * S(t * 1.9 + s.fase + i), d[1], d[2] + (9 * p * mao if i == 0 else -9 * p * mao) + l * .9 + 2.2 * S(t * 1.5 + s.fase + 2 * i)]
    def molas(s, ep):
        """cada braço é uma mola com peso: arranca rápido, passa do ponto, volta; o segundo braço sai um tiquinho depois do primeiro"""
        s.mov = [[], []]; M = 8; h = 1 / (QPS * M); W, Z_ = s.mola or ((7.5, 1.0) if s.calma else (19., .52))
        for i in (0, 1):
            x, v = s.alvo(0, i), [0., 0., 0.]
            for k in range(ep.N + 2):
                t = k / QPS
                if any(abs(t - c) < .5 / QPS for c in ep.cortes): x, v = s.alvo(t, i), [0., 0., 0.]
                s.mov[i].append(list(x))
                for m in range(M):
                    al = s.alvo(max(0, t + m * h - (.055 if i else 0)), i); v = [q + h * (W * W * (o - y) - 2 * Z_ * W * q) for q, o, y in zip(v, al, x)]; x = [y + h * q for y, q in zip(x, v)]
    def braco(s, t, fala):
        k = min(len(s.mov[0]) - 1, max(0, round(t * QPS))); return list(s.mov[0][k]), list(s.mov[1][k])
    def quadro(s, ep, t, k):
        r = super().quadro(ep, t, k)
        if r is SUMIDO: return r
        r0 = r['p'][1]; p, l = s.pulso(t), s.lado(t); rx, ry = vetor(t, s.olha); f = s.fase * 3; pe = r['pecas']
        r['cabeca'] = [rx + 7.5 * p - 2 + ruido(t, f + 1) * 1.1, ry + ruido(t, f + 2) * 1.6 + l * .35, vetor(t, s.inclina) + l + 1.2 * S(t * .9 + f)]; r['p'][1] += .032 * p
        if s.firme:
            w = s.aceno(t); r['cabeca'] = [rx - 2 + 2.2 * w * S(t * 2 * math.pi * 2.7 + f), ry + .5 * S(t * .5 + f), vetor(t, s.inclina) * .5 + .8 * S(t * .45 + f)]          # medido na referência: falando, um "sim" de 2 graus, 2,7 vezes por segundo; para o lado quase nada; corpo parado; r['p'][1] = r0; r.setdefault('tomba', [0, 0, 0, 0, 0, 0])
        for n in ('boca', 'dentes', 'sobD', 'sobE', 'gota'): pe[n] = NADA
        if s.boca:
            b = ep.env[s.voz or s.nome][k] if (s.voz or s.nome) in ep.env else 0
            if b > .10: pe['boca'] = E(min(.98, .35 + .75 * b), sx=.75 + .35 * min(1, b))
        if 'tomba' not in r: r['tomba'] = [0 if s.firme else 1.6 * p, 0, l * .45, 0, 0, 0]          # o corpo inteiro deita junto com os braços
        return r
# ---------------------------------------------------------------- MOVIMENTO VIVO (2a versão: medida a 15 quadros por segundo contra as referências do usuário)
# O que faz parecer vivo: 1) braço vem PARA A FRENTE do corpo (x negativo), compacto; para o lado vira graveto. 2) gesto só junto com a FALA, um por pedaço de frase, no começo da palavra.
# 3) encaixa em 0,2 s e SEGURA; enquanto segura, só a cabeça anda. 4) calado, quase quieto, olhando. 5) perto, de frente e no meio da tela. 6) pega, entrega, encosta.
# pose: braço direito, braço esquerdo, pernas, corpo (para a frente, de lado), cabeça (baixo, lado, deitada)
ATOS = dict(
    frente_d=([-58, 12, 18], [-18, 6, -14], (-4, 4), (3, 3), (3, 3, -9)), frente_e=([-18, -6, 14], [-58, -12, -18], (4, -4), (3, -3), (3, -3, 9)),
    abre=([-44, 4, 44], [-44, -4, -44], (-3, 3), (4, 0), (-3, 0, 7)), ve=([-46, -35, 0], [-46, 35, 0], (3, -3), (4, 2), (7, 0, -11)),
    queixo_d=([-98, -42, 0], [-28, 10, -6], (3, -4), (2, 4), (4, 4, 12)), queixo_e=([-28, -10, 6], [-98, 42, 0], (-4, 3), (2, -4), (4, -4, -12)),
    punhos=([-78, -24, 0], [-76, 24, 0], (-5, 4), (6, 0), (5, 0, 8)), pede_d=([-80, -2, 6], [-24, 8, -10], (-8, 6), (6, 2), (1, 3, -8)), pede_e=([-24, -8, 10], [-80, 2, -6], (6, -8), (6, -2), (1, -3, 8)),
    nega_d=([-118, 8, 4], [-26, 10, -8], (3, -3), (2, 4), (2, 6, 9)), nega_d2=([-114, -16, 4], [-26, 10, -8], (3, -3), (2, 2), (2, -6, 5)),
    ouve_d=([-14, -8, 8], [-24, 14, -6], (3, -4), (1, 2), (2, 2, 8)), ouve_e=([-24, -14, 6], [-14, 8, -8], (-4, 3), (1, -2), (2, -2, -8)), junta=([-38, -32, 0], [-34, 32, 0], (2, -2), (2, 2), (4, 0, 10)),
    encolhe=([-64, -38, 0], [-56, 38, 0], (4, -5), (5, 2), (10, 0, -9)), susto=([-72, 6, 24], [-64, -6, -28], (10, -8), (-7, 2), (-8, 0, 6)), triste=([-22, -20, 4], [-18, 18, -4], (3, -3), (5, -2), (18, 5, 9)),
    mostra_e=([-20, -8, 8], [-10, 0, -92], (-3, 4), (1, -5), (-2, -10, 7)), mostra_d=([-10, 0, 92], [-20, 8, -8], (4, -3), (1, 5), (-2, 10, -7)), come_apoia=([-84, -16, 0], [-12, 0, -82], (-3, 3), (1, -5), (3, 0, -6)), come_coca=([-60, -12, 0], [-148, 14, 0], (3, -3), (1, -2), (8, -6, -9)),
    come=([-84, -16, 0], [-20, 10, -8], (-3, 3), (2, 2), (4, 0, 7)), coca=([-148, -14, 0], [-20, 10, -8], (-3, 4), (0, 4), (6, 8, 11)),
    aponta_d=([-60, 42, 30], [-20, 8, -10], (-5, 5), (3, 4), (-2, 14, -7)), aponta_e=([-20, -8, 10], [-60, -42, -30], (5, -5), (3, -4), (-2, -14, 7)),
    tchau_d=([-14, 0, 168], [-18, 8, -10], (-3, 3), (0, 3), (-3, 0, -9)), tchau_e=([-18, -8, 10], [-14, 0, -168], (3, -3), (0, -3), (-3, 0, 9)))
ATOS['tchau_d2'] = ([-14, 0, 148], *ATOS['tchau_d'][1:]); ATOS['tchau_e2'] = (ATOS['tchau_e'][0], [-14, 0, -148], *ATOS['tchau_e'][2:])
CLIMAS = dict(acena_d=('tchau_d', 'tchau_d2'), acena_e=('tchau_e', 'tchau_e2'), nega=('nega_d', 'nega_d2'), ouve=('ouve_d', 'ouve_e', 'junta'), medo=('encolhe', 'susto', 'encolhe'), curioso=('ouve_e', 'queixo_d', 'ouve_d'), pao=('come',))
FALADAS = ('frente_d', 'queixo_e', 've', 'frente_e', 'abre', 'queixo_d', 'pede_e', 'punhos', 'pede_d')
class Vivo(Brilho):
    """personagem que conversa. Sozinho: gesto novo em cada pedaço da fala e quase quieto quando ouve. v.atua = [(de, até, clima ou pose, segundos por pose)] manda em cima disso; 'fala' e 'ouve' são automáticos"""
    calma = .5; mola = (21., .92); quieto = 1; atua = ()
    def pulso(s, t): return 0          # sem o toque de cabeça em cada palavra: o usuário vê como uma descidinha rápida estranha
    def prepara(s, ep):
        super().prepara(ep); r = random.Random(len(s.nome) * 31 + 7); at = []; i = r.randrange(len(FALADAS)); ult = None
        for a, b in s.frases:                       # cada pedaço de frase ganha um gesto, na hora da palavra
            tr = -9
            for t, f in [q for q in s.batidas if a - .01 <= q[0] <= b + .01]:
                if t - tr >= (.42 if f > 1 else .58):
                    n = 'punhos' if f > 1 and ult != 'punhos' and r.random() < .5 else 'abre' if f > 1 and ult != 'abre' else FALADAS[i % len(FALADAS)]; i += 1
                    if n == ult: n = FALADAS[i % len(FALADAS)]; i += 1
                    at.append((max(0, t - .10), n)); tr = t; ult = n
            at.append((b + .55, 'ouve_d' if i % 2 else 'ouve_e'))
        fim = at[-1][0] if at else 0; q = [x for x, _ in at] + [ep.dur]; t = 0.; L = CLIMAS['ouve']; j = 0; extra = []
        for x, y in zip([0.] + [a for a, n in at if n.startswith('ouve')], [next((b - .2 for b, _ in s.frases if b > z), ep.dur) for z in [0.] + [a for a, n in at if n.startswith('ouve')]]):
            t = x
            while t < y - 1.0: extra.append((t, L[j % 3])); j += 1; t += r.uniform(1.7, 2.6)
        at = sorted(at + extra)
        for a, b, clima, ritmo in s.atua:           # o que o episódio mandou passa por cima
            if clima in ('fala', 'ouve_auto'): continue
            at = [q for q in at if not a - .05 <= q[0] < b]; L = CLIMAS.get(clima, (clima,)); t = a; n = 0
            while t < b - .05: at.append((t, L[n % len(L)])); n += 1; t += ritmo
            volta = [q for q in at if q[0] < a]; at.sort()
        s.atos = at or [(0., 'ouve_d')]; s.gestos = [(a, (s.atos[k + 1][0] if k + 1 < len(s.atos) else 1e9), '_v_' + n) for k, (a, n) in enumerate(s.atos)]; s.molas(ep)
    def molas(s, ep):
        super().molas(ep); M = 6; h = 1 / (QPS * M); x, v = [0.] * 7, [0.] * 7; s.corpo = []; W = [12., 12., 9., 9., 11., 9., 8.]
        if not getattr(s, 'atos', None): return
        T_ = [q[0] for q in s.atos]
        for k in range(ep.N + 2):
            t = k / QPS; i = bisect.bisect_right(T_, t) - 1; A = ATOS[s.atos[max(0, i)][1]]; al = [*A[2], *A[3], *A[4]]
            if any(abs(t - c) < .5 / QPS for c in ep.cortes) or k == 0: x, v = list(al), [0.] * 7
            s.corpo.append(list(x))
            for _ in range(M): v = [q + h * (w * w * (o - y) - 1.9 * w * q) for q, o, y, w in zip(v, al, x, W)]; x = [y + h * q for y, q in zip(x, v)]
    def quadro(s, ep, t, k):
        r = super().quadro(ep, t, k)
        if r is SUMIDO: return r
        C = s.corpo[min(k, len(s.corpo) - 1)]; v = s.vel[min(k, len(s.vel) - 1)]; w = suave(v, .25, 1.3); cor = suave(v, 2.6, 5); g = (vetor(t + .05, s.giro) - vetor(t - .05, s.giro) + 540) % 360 - 180; roda = min(1, abs(g) / 14) * (1 - w); ps = s.passo[k]
        per = (32 + 20 * cor) * S(ps) * w + 11 * roda * S(t * 9); r['pernas'] = [C[0] * (1 - w) + per, C[1] * (1 - w) - per]; fala = s.aceno(t); solto = w * (1 - .85 * fala) * (0 if any(a <= t < b and c in ('come', 'medo', 'pede_d', 'pede_e') for a, b, c, _ in s.atua) else 1)
        d, e = r['direito'], r['esquerdo']; r['direito'] = [d[0] * (1 - .6 * solto) - .9 * per * solto, d[1] * (1 - .8 * solto), d[2]]; r['esquerdo'] = [e[0] * (1 - .6 * solto) + .9 * per * solto, e[1] * (1 - .8 * solto), e[2]]
        c = r['cabeca']; r['cabeca'] = [c[0] + C[4], c[1] + C[5] + 2.2 * S(t * .9 + s.fase), c[2] + C[6] + 1.6 * S(t * 1.3 + s.fase)]; tb = list(r.get('tomba') or [0] * 6); r['tomba'] = [tb[0] + C[2] + (4 + 7 * cor) * w, tb[1], tb[2] * .5 + C[3] * .9 + 2.4 * S(ps) * w, *tb[3:6]]
        r['p'][1] = vetor(t, s.onde)[1] - 60 + (.018 + .03 * cor) * .5 * (1 - math.cos(2 * ps)) * w; return r          # o corpo NÃO pula: pulinho a cada palavra ou passo vira tremedeira
    macio = 7          # quadros: some com a cabeça ou o corpo que desce e volta rapidinho ("escadinha"); 0 desliga
    def depois(s, qs, n):
        if not s.macio: return
        i = 0; W = [math.exp(-.5 * (d / s.macio) ** 2) for d in range(3 * s.macio + 1)]
        vivo_ = lambda k: qs[k]['atores'][n] and qs[k]['atores'][n]['p'][1] > -90
        while i < len(qs):
            if not vivo_(i): i += 1; continue
            j = i + 1
            while j < len(qs) and vivo_(j) and not qs[j]['corte']: j += 1
            for campo in ('cabeca', 'tomba'):
                if any(campo not in qs[k]['atores'][n] for k in range(i, j)): continue
                x = [qs[k]['atores'][n][campo][0] for k in range(i, j)]; m = j - i
                for k in range(m):
                    ps = [(W[abs(d)], x[min(m - 1, max(0, k + d))]) for d in range(-3 * s.macio, 3 * s.macio + 1)]; l = list(qs[i + k]['atores'][n][campo]); l[0] = round(sum(a * b for a, b in ps) / sum(a for a, _ in ps), 4); qs[i + k]['atores'][n][campo] = l
            i = j
for n_, A_ in ATOS.items(): GESTOS['_v_' + n_] = lambda t, A_=A_: (list(A_[0]), list(A_[1]))
def vivo(ep, nome, visual, **k): ep.atores[nome] = Vivo(nome, visual, **k); return ep.atores[nome]
def meus_bracos(ep, skin, maos, some=lambda t: False, luz=13, asas=lambda t: False):
    """os dois braços de quem filma. maos(t, lado) -> (quanto aparece de 0 a 1, (direita, cima, frente) da mão em relação à câmera); lado 1 = direito, -1 = esquerdo. Devolve mao(t, lado) no mundo, para prender objeto"""
    def parte(nome, cortes): t = bonecos.Tela(47); q = Image.open(skin).convert('RGBA'); [t.im.paste(q.crop(c), c[:2]) for c in cortes]; v = t.salvar(ep.saida, nome); v['luz'] = luz; return v
    def eixos(t):
        q = ep.camera(t, round(t * QPS))[0]; c = [q[0], q[1] + 1.62, q[2]]; g, i = math.radians(q[3]), math.radians(q[4]); fr = (-math.sin(g) * math.cos(i), -math.sin(i), math.cos(g) * math.cos(i)); di = (-math.cos(g), 0, -math.sin(g)); ci = (-math.sin(g) * math.sin(i), math.cos(i), math.cos(g) * math.sin(i)); return lambda v: [c[n] + di[n] * v[0] + ci[n] * v[1] + fr[n] * v[2] for n in range(3)]
    def alvo(t, d): u, m = maos(t, d); return u, [a + (b - a) * u for a, b in zip((.50 * d, -1.25, .60), m)]
    def braco(d, asa=False):
        def f(t, k):
            u, m = alvo(t, d)
            if u < .02 or some(t) or bool(asas(t)) != asa: return None
            M = eixos(t); o, a = M((.50 * d, -.74, .40)), M(m); D_ = [q - p for p, q in zip(o, a)]; n = math.sqrt(sum(q * q for q in D_)) + 1e-6; D_ = [q / n for q in D_]; sx = -math.sqrt(max(1e-6, 1 - D_[1] ** 2)); x = math.degrees(math.atan2(sx, -D_[1])); y = math.degrees(math.atan2(D_[0] / sx, -D_[2] / sx)); p = [q - w * .60 for q, w in zip(a, D_)]; l = -d
            return dict(p=[p[0] - .31 * l, p[1] - 1.376, p[2]], giro=0, cabeca=Z9, direito=[x, y, 0] if d > 0 else Z9, esquerdo=[x, y, 0] if d < 0 else Z9, pernas=[0, 0], brilho=0, pecas={'asa': [0, 0, 0, 0, 0, 0, .52, .66, .5]} if asa else {})
        return f
    def asa_(nome, lado):
        """asa de ave desenhada pixel por pixel numa chapa fina: penas compridas em leque com a ponta arredondada, e duas fileiras de penas curtas por cima"""
        t = bonecos.Tela(61); s_ = -1 if lado == 'direito' else 1; W_, H_ = 20, 24; a = Image.new('RGBA', (W_, H_)); px = a.load()
        for n, (x, h) in enumerate(((0, 13), (3, 17), (6, 20), (9, 22), (12, 23), (15, 22), (18, 19))):          # penas compridas: a mais longa do lado de fora
            for y in range(5, h):
                f = (y - 5) / 18; c = round(x * (.62 + .38 * f) + 3.6 * (1 - f)); q = h - y
                for k in range(-1, 2):
                    if 0 <= c + k < W_ and not (q <= 1 and k): px[c + k, y] = ((196, 200, 216) if k == 1 else (246, 245, 250) if k == 0 else (226, 227, 238)) + (255,) if q > 3 else ((150, 152, 176) if k == 1 else (182, 184, 206)) + (255,)
        for y0, y1, w0 in ((6, 12, 3), (2, 8, 4), (0, 4, 5)):          # penas curtas, em escama
            for x in range(w0 - 1, W_ - w0 + 2):
                e = (x + y0) % 4
                for y in range(y0, y1 - (e == 0) * 2 - (e in (1, 3)) * (0 if e == 1 else 1)): px[x, y] = ((214, 216, 230) if e == 0 or y == y1 - 1 else (255, 255, 255)) + (255,)
        if s_ < 0: a = a.transpose(Image.FLIP_LEFT_RIGHT)
        u, v0 = 0, 208; t.im.paste(a, (u + 1, v0 + 1)); t.im.paste(a.transpose(Image.FLIP_LEFT_RIGHT), (u + 2 + W_, v0 + 1))
        t.pecas.append(dict(nome='asa', pai=lado, uv=[u, v0], eixo=[s_ * 1.0, -2, 0], de=[-W_ / 2, 0, -.5], tam=[W_, H_, 1], infla=0, giro=[0, 0, -s_ * 4]))
        v = t.salvar(ep.saida, nome); v['luz'] = luz; return v
    if asas(1e6) or asas(0): pass
    ep.objeto('asa_d', asa_('asa_d', 'direito'), braco(1, True)); ep.objeto('asa_e', asa_('asa_e', 'esquerdo'), braco(-1, True))
    ep.objeto('meu_d', parte('meu_d', ((40, 16, 56, 32), (40, 32, 56, 48))), braco(1)); ep.objeto('meu_e', parte('meu_e', ((32, 48, 48, 64), (48, 48, 64, 64))), braco(-1)); return lambda t, d: eixos(t)(alvo(t, d)[1])
def brilho(ep, nome, visual, **k): ep.atores[nome] = Brilho(nome, visual, **k); return ep.atores[nome]
def lisa(skin, saida):
    """roupa lisa: a segunda camada da skin (faixas de pano por cima da manga e do peito) é pintada na camada de baixo; o cabelo, escuro, continua por cima"""
    im = Image.open(skin).convert('RGBA'); o = im.copy()
    for (u, v), (a, b), w in (((16, 32), (16, 16), 24), ((40, 32), (40, 16), 16), ((48, 48), (32, 48), 16), ((0, 32), (0, 16), 16), ((0, 48), (16, 48), 16)):
        for x in range(w):
            for y in range(16):
                c = im.getpixel((u + x, v + y))
                if c[3] and (sum(c[:3]) > 330 or u >= 40): o.putpixel((a + x, b + y), c); o.putpixel((u + x, v + y), (0, 0, 0, 0))
    o.save(saida); return saida
def praiana(skin, saida, menina, cor, cor2, flor='#ffffff', pele=None):
    """roupa de praia numa skin pronta: menino = camiseta e bermuda florida; menina = maiô de surfista (manguinha e shortinho). Rosto e cabelo ficam iguais"""
    im = Image.open(skin).convert('RGBA'); q = im.resize((64, 64 * im.height // im.width), 0) if im.width != 64 else im; b = Image.new('RGBA', (64, 64)); b.paste(q, (0, 0)); r = random.Random(4)
    if q.height == 32: b.paste(q.crop((0, 16, 16, 32)), (16, 48)); b.paste(q.crop((40, 16, 56, 32)), (32, 48))
    h = bonecos.hexa; to = lambda c, a=.05: bonecos.tom(c, 1 + r.uniform(-a, a)); pl = h(pele) if pele else max((b.getpixel((x, y)) for x in range(9, 15) for y in range(13, 16)), key=lambda c: c[0] * 2 - c[2] - abs(c[0] - 215)); c1, c2, fl = h(cor), h(cor2), h(flor); cab = lambda c: c[3] and sum(c[:3]) < 330
    B = b.copy(); fino = b.crop((54, 20, 56, 32)).getextrema()[3][1] == 0
    for u, v in ((40, 16), (32, 48)):          # braços: manga curta, o resto é pele
        w = 14 if fino else 16; mao = (3 if fino else 4)
        for x in range(w):
            for y in range(4, 16): b.putpixel((u + x, v + y), to(c1) if y < 8 else fl if y == 8 else to(pl, .03))
        for x in range(4, 4 + 2 * mao):
            for y in range(4): b.putpixel((u + x, v + y), to(c1) if x < 4 + mao else to(pl, .03))
    for u, v in ((0, 16), (16, 48)):           # pernas: bermuda até o joelho (menino) ou shortinho (menina), chinelo no pé
        n = 7 if menina else 10
        for x in range(16):
            for y in range(4, 16):
                f = (x * 3 + y * 5) % 11 in (0, 5) and not menina; b.putpixel((u + x, v + y), (fl if f else to(c2)) if y < 4 + n - (y == 4 + n) else to(pl, .03) if y < 15 else to(c1))
        for x in range(4, 12):
            for y in range(4): b.putpixel((u + x, v + y), to(c2) if x < 8 else to(c1))
    for x in range(24):                        # tronco: o cabelo que cai por cima continua
        for y in range(4, 16):
            c = B.getpixel((16 + x, 16 + y))
            if menina and cab(c) and y < 13: continue
            faixa = menina and y in (9, 10); b.putpixel((16 + x, 16 + y), to(c2) if (y > 13 and not menina) else fl if faixa or (y == 13 and not menina) else to(c1))
    for u, v, w in ((40, 32, 16), (48, 48, 16), (0, 32, 16), (0, 48, 16)): b.paste((0, 0, 0, 0), (u, v, u + w, v + 16))
    for x in range(24):
        for y in range(16):
            if not (menina and cab(b.getpixel((16 + x, 32 + y))) and 3 < y < 12): b.putpixel((16 + x, 32 + y), (0, 0, 0, 0))
    b.save(saida); return saida
def guarda_sol(ep, nome, x, y, z, cores, tomba=11, vira=0, raio=1.05, toalha=None, some=lambda t: False):
    """guarda-sol fincado na areia, meio torto, listrado, com toalha no chão. cores = (lã 1, lã 2); toalha = (x, z, giro, cor 1, cor 2)"""
    P = {c: {} for c in cores}; cabo = {}; a = math.radians(tomba); v = math.radians(vira); gx = lambda h: math.sin(a) * h * math.cos(v); gz = lambda h: math.sin(a) * h * math.sin(v); eixo = lambda h: (gx(h), math.cos(a) * h, gz(h))
    cabo['g0'] = peca_em(*eixo(1.0), .13, 4.2, .13, math.degrees(a * math.sin(v)), 0, -math.degrees(a * math.cos(v)))
    for cam_, (r_, h, e) in enumerate(((raio, 1.86, .10), (raio * .78, 1.96, .12), (raio * .50, 2.07, .12), (raio * .22, 2.17, .12))):
        for i in range(8):
            u0 = i * math.pi / 4; q = eixo(h); w = r_ * .84; d = r_ * .55; P[cores[i % 2]][f'g{cam_}_{i}'] = peca_em(q[0] + math.cos(u0) * d, q[1] - .05 * (cam_ == 0), q[2] + math.sin(u0) * d, 2 * r_ * .92, 2 * e, 2 * w * .98, 0, -math.degrees(u0), 0)
    if toalha:
        tx, tz, g, c1, c2 = toalha
        for i in range(6): k = (i - 2.5) * .28; P.setdefault((c1, c2)[i % 2], {})[f'g9{i}'] = peca_em(tx + math.sin(math.radians(g)) * k, .02, tz + math.cos(math.radians(g)) * k, 2 * .92, .04, 2 * .28, 0, g, 0)
    for c, pe in list(P.items()) + [('stripped_birch_log', cabo)]:
        n = f'{nome}_{c}'; vi = bonecos.item_solto(ep.saida, n, 'minecraft:' + c); vi['apagado'] = True; ep.objeto(n, vi, lambda t, k, pe=pe: None if some(t) else parado((x, -60 + y, z), 0, pe))
# ---------------- símbolos desenhados
def desenha(p):
    N = 320; k = N / 64; L = lambda pts, d: [(x * k, y * k) for x, y in pts]
    def salva(im, n): im.resize((160, 160), Image.LANCZOS).save(p / f'ic_{n}.png')
    im = Image.new('RGBA', (N, N)); d = ImageDraw.Draw(im); x = [(t := i / 60 * 6.2832, (32 + 1.62 * 16 * math.sin(t) ** 3, 31 - 1.62 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))))[1] for i in range(60)]; P = L(x, d); d.polygon(P, fill='#8e1534'); d.line(P + P[:2], fill='#8e1534', width=int(5 * k), joint='curve'); d.polygon(P, fill='#ff5c86'); d.ellipse([15 * k, 14 * k, 25 * k, 22 * k], fill='#ffd3df'); salva(im, 'cora')
    im = Image.new('RGBA', (N, N)); d = ImageDraw.Draw(im); g = lambda e: L([(32 + (20 + e) * math.sin(t) * (.5 - .5 * math.cos(t)) ** .72, 34 - (26 + e) * math.cos(t)) for t in [i / 60 * 6.2832 for i in range(60)]], d); d.polygon(g(4), fill='#16507e'); d.polygon(g(0), fill='#59bdf5'); d.ellipse([20 * k, 36 * k, 28 * k, 50 * k], fill='#c9ecff'); salva(im, 'gota')
    im = Image.new('RGBA', (N, N)); d = ImageDraw.Draw(im)
    for c, e in (('#8a3d00', 4), ('#ffc21a', 0)): d.polygon(L([(24 - e, 5 - e), (42 + e, 5 - e), (37 + e, 42 + e), (27 - e, 42 + e)], d), fill=c); d.ellipse([(25 - e) * k, (47 - e) * k, (39 + e) * k, (61 + e) * k], fill=c)
    salva(im.rotate(-10, Image.BICUBIC), 'excl')
    im = Image.new('RGBA', (N, N)); d = ImageDraw.Draw(im)
    for c, w in (('#5e0610', 13), ('#ee2435', 7)):
        for sx, sy in ((1, 1), (1, -1), (-1, 1), (-1, -1)): q = L([(32 + sx * 6, 32 + sy * 25), (32 + sx * 8, 32 + sy * 14), (32 + sx * 14, 32 + sy * 8), (32 + sx * 25, 32 + sy * 6)], d); d.line(q, fill=c, width=int(w * k), joint='curve'); [d.ellipse([a - w * k / 2, b - w * k / 2, a + w * k / 2, b + w * k / 2], fill=c) for a, b in (q[0], q[-1])]
    salva(im, 'veia')
def icone(ep, quem, qual, de, ate, lado=.46, alt=2.08, tam=.36, som_=True):
    """símbolo ao lado da cabeça de quem fala, sempre virado para a câmera"""
    if not hasattr(ep, 'ics'): ep.ics = 0; desenha(ep.saida)
    ep.ics += 1; n = f'ic{ep.ics}'; t_ = bonecos.Tela(80); t_.peca('eixo', 'corpo', '#000000', (-.5, -.5, -.5), (1, 1, 1), (0, 24, 0), infla=-.499); v = t_.salvar(ep.saida, n); v['luz'] = 15; T = 16 * tam; bonecos.colar(v, 'fig', f'ic_{qual}.png', -T / 2, -T / 2, T, T, -.6, 'eixo'); som_ and ep.som.do_jogo('random/pop', de, .12)
    def f(t, k):
        if not de <= t < ate: return None
        a = ep.atores[quem]; x, y, z = vetor(t, a.onde); c = ep.camera(t, k)[0]; g = math.radians(c[3]); u = max(.02, encaixa(t - de, 15, 17) * (1 - suave(t, ate - .12, ate))); bate = 1 + .07 * S(t * 9)
        r = parado((x - math.cos(g) * lado + math.sin(g) * .46, -60 + y + alt + .025 * S(t * 4), z - math.sin(g) * lado - math.cos(g) * .46), c[3] + 180, dict(eixo=E(u * bate, sx=u * bate, rz=6 * S(t * 5)), fig=[0, 0, 0, 0, 0, 0, 1, 1, 1])); return r
    ep.objeto(n, v, f)
def tons(ep, lista): (ep.saida / 'tons.json').write_text(json.dumps(lista))       # [[de, até, gama, saturação, contraste, [r, g, b]]]: acerto de cor por trecho, no acabamento
# ---------------- o corpo de quem filma
def quem_filma(ep, skin, BR, BG, pernas=None, some=lambda t: False, desce=1.79):
    """braços e pernas do Shed na borda da tela. BR = poses, BG = [(de, até, pose)], pernas(t) -> (giro da direita, da esquerda, z a mais)"""
    def parte(nome, cortes):
        t = bonecos.Tela(47); im = Image.open(skin).convert('RGBA'); [t.im.paste(im.crop(c), c[:2]) for c in cortes]; v = t.salvar(ep.saida, nome); v['luz'] = -1; return v
    C_ = parte('eu_corpo', ((16, 16, 40, 32), (16, 32, 40, 48), (40, 16, 56, 32), (40, 32, 56, 48), (32, 48, 48, 64), (48, 48, 64, 64))); P_ = parte('eu_pernas', ((0, 16, 16, 32), (0, 32, 16, 48), (16, 48, 32, 64), (0, 48, 16, 64))); dv = lambda g: (g + 180) % 360 - 180
    def br(t):
        d, e = [-26, 0, 5], [-26, 0, -5]
        for a, b, n in BG:
            if a <= t < b + .3: w = encaixa(t - a, 14, 11) * (1 - suave(t, b - .02, b + .25)); p, q = BR[n](t - a); d = [x + (y - x) * w for x, y in zip(d, p)]; e = [x + (y - x) * w for x, y in zip(e, q)]
        return d, e
    def corpo(t, k):
        if some(t): return None
        c = ep.camera(t, k)[0]; g = .72 * dv(c[3]); d, e = br(t); a = math.radians(g); return dict(p=[c[0] + math.sin(a) * .16, c[1] + 1.62 - desce, c[2] - math.cos(a) * .16], giro=g, cabeca=Z9, direito=d, esquerdo=e, pernas=[0, 0], brilho=0, pecas={}, respira=ar(t / 3.4))
    ep.objeto('eu_corpo', C_, corpo)
    if pernas: ep.objeto('eu_pernas', P_, lambda t, k: None if some(t) else (lambda c, q: dict(parado((c[0], c[1] + 1.62 - desce, c[2] - .10 + q[2]), .6 * dv(c[3])), pernas=[q[0], q[1]]))(ep.camera(t, k)[0], pernas(t)))
# ---------------- bichos do próprio jogo (peixe, golfinho, tartaruga) e legendas
def espuma(ep, nome, beira, x0, x1, y=.905, some=lambda t: False, item='white_concrete', px=.125):
    """linha de espuma em pixels que vai e volta com a onda; beira(x) = z da areia. Solta umas pedrinhas brancas para trás"""
    n = int((x1 - x0) / px); L = [[] for _ in range(3)]; r = random.Random(5); solta = [(r.uniform(x0, x1), r.uniform(.15, .9), r.uniform(0, 6)) for _ in range(46)]
    def z(x, t): o = .5 + .5 * S(t * 1.25 + x * .10); return beira(x) + .12 + .95 * (1 - o) + .16 * S(x * 2.3 + t * .5) + .09 * S(x * 5.1 - t * .8)
    def f(t, k, m):
        if some(t): return None
        pe = {}; q = lambda v: round(v / px) * px; tq = int(t * 12) / 12
        for i in range(m, n, 3):
            x = x0 + (i + .5) * px; a = q(z(x, tq)); b_ = q(z(x + px, tq)); h = max(px, abs(b_ - a) + px); pe[f'g{i}'] = peca_em(x, y - 1 + .012, (a + b_) / 2, 2 * px * 1.02, .02, 2 * h, 0, 0, 0)
        for i, (x, d, fz) in enumerate(solta):
            if i % 3 == m: v = .5 + .5 * S(t * 1.25 + fz); pe[f'g{n + i}'] = peca_em(q(x), y - 1 + .010, q(z(x, tq) + d + .2 * v), 2 * px * (1 + (i % 2)), .02, 2 * px, 0, 0, 0) if v > .3 else NADA
        return parado((0, -60, 0), 0, pe)
    for m in range(3): v = bonecos.item_solto(ep.saida, f'{nome}{m}', 'minecraft:' + item); v['apagado'] = True; ep.objeto(f'{nome}{m}', v, lambda t, k, m=m: f(t, k, m))
def bichos(ep, lista):
    """depois do ep.grava: lista = [(nome, 'minecraft:cod', f(t) -> (x, y, z, giro) ou None)]"""
    a = ep.saida / 'cena.json'; c = json.loads(a.read_text())
    for n, tipo, f in lista:
        c['atores'][n] = dict(tipo=tipo)
        for k, q in enumerate(c['quadros']): v = f(k / QPS) or (0, -300, 0, 0); q['atores'][n] = limpa(dict(p=v[:3], giro=v[3], cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas={}))
    a.write_text(json.dumps(c))
def legendas(ep, inteira=('eu',)):
    P_, pal = {}, []
    for q, t, a, de, ate in ep.falas:
        P_[a] = P_.get(a) or json.loads((ep.V / f'{a}.json').read_text()); ws = [[w, t + x - de, t + min(y, ate) - de] for w, x, y in P_[a] if de - .06 <= (x + y) / 2 < ate]
        if q in inteira: pal += [(q, x, y, f.rstrip('.').lower()) for x, y, f in legenda.pedacos(ws, 22)]; continue
        for i, (w, x, y) in enumerate(ws): w = w.strip('.,!?…'); pal.append((q, max(0, x), ws[i + 1][1] if i + 1 < len(ws) and ws[i + 1][1] - y < .5 else y + .2, w if w.isupper() and len(w) > 1 else w.lower()))
    legenda.escrever(ep.saida, pal, {q: CORES[q] for q in {f[0] for f in ep.falas}}, 112)

def legenda_sem_encostar(ep):
    """quem começa a falar corta a legenda de quem estava falando: nunca duas ao mesmo tempo"""
    a = ep.saida / 'legenda.ass'; T = lambda x: sum(float(v) * m for v, m in zip(x.split(':'), (3600, 60, 1))); ls = a.read_text().split('\n'); D = sorted((T(l.split(',')[1]), i) for i, l in enumerate(ls) if l.startswith('Dialogue'))
    for (t, i), (u, _) in zip(D, D[1:]):
        c = ls[i].split(',')
        if T(c[2]) > u > t: c[2] = f'{int(u // 3600)}:{int(u % 3600 // 60):02d}:{u % 60:05.2f}'; ls[i] = ','.join(c)
    a.write_text('\n'.join(ls))
