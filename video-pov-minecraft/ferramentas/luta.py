"""Coreografia de luta: poses com preparo, golpe e recuo; congelada no impacto; rastro de espada; estilhaços e cratera.

O lutador é uma lista de quadros-chave (tempo, x, altura, z, giro, pose, jeito). "jeito" diz como se chega nele: s = suave, r = seco (golpe), l = constante, c = queda.
"""
from episodio import *
# pose: braço direito, braço esquerdo, pernas (direita, esquerda), inclinação do corpo (+ para a frente), torção
POSES = dict(
    normal=((-8, 0, 6), (-8, 0, -6), (0, 0), 0, 0), guarda=((-72, -22, 0), (-46, 34, 0), (24, -24), 7, 0), firme=((-60, -10, 10), (-24, 0, -30), (34, -30), 12, 0),
    arma_h=((-86, 74, 0), (-60, 50, 0), (30, -34), 4, 34), golpe_h=((-88, -62, 0), (18, 0, -30), (-36, 36), 13, -38), arma_v=((-178, 0, 8), (-168, 0, -8), (22, -26), -13, 0), golpe_v=((-34, -10, 0), (-32, 12, 0), (-40, 40), 25, 0),
    bloqueia=((-104, -58, 0), (-92, 44, 0), (34, -26), -7, 0), trava=((-96, -30, 0), (-84, 30, 0), (44, -40), 17, 0), estoca=((-90, -4, 0), (34, 0, -24), (-46, 44), 18, 0), recolhe=((-38, 40, 14), (-66, 20, 0), (28, -30), -5, 24),
    abaixa=((-30, 0, 34), (-30, 0, -34), (-64, 50), 34, 0), apanha=((-44, 0, 60), (-44, 0, -60), (-34, -8), -32, 0), derrapa=((-20, 0, 58), (-64, 0, -20), (-46, 34), 22, 0), salto=((-172, 0, 10), (-160, 0, -10), (34, 58), -20, 0), desce=((-120, 0, 0), (-116, 0, 0), (-16, 56), 26, 0),
    crava=((-40, 0, 0), (-38, 0, 0), (-70, 52), 40, 0), mortal=((-40, 0, 30), (-40, 0, -30), (-70, -70), 0, 0), pouso=((24, 0, 40), (-58, 0, -12), (-62, 46), 26, 0), saque=((-30, -52, 0), (-34, 26, 0), (36, -40), 20, 20), voa=((66, 0, 14), (66, 0, -14), (18, 40), 48, 0), passou=((-94, 64, 0), (26, 0, -26), (-50, 46), 20, 26))
JEITO = dict(s=lambda u: u * u * (3 - 2 * u), r=lambda u: 1 - (1 - u) ** 3, l=lambda u: u, c=lambda u: u * u)
class Lutador:
    def __init__(s, chaves, corre=(), giros=(), corpo=.0): s.c = chaves; s.corre = corre; s.giros = giros; s.a, s.b = chaves[0][0], chaves[-1][0]
    def em(s, t):
        """(posição, giro, pose misturada) no instante t"""
        i = max(0, min(len(s.c) - 2, sum(k[0] <= t for k in s.c) - 1)); A, B = s.c[i], s.c[i + 1]; u = max(0, min(1, (t - A[0]) / max(1e-6, B[0] - A[0]))); w = JEITO[B[6] if len(B) > 6 else 's'](u); m = lambda a, b: a + (b - a) * w
        p, q = POSES[A[5]], POSES[B[5]]; return [m(A[j], B[j]) for j in (1, 2, 3)], m(A[4], B[4]), [[m(x, y) for x, y in zip(p[j], q[j])] for j in range(3)], m(p[3], q[3]), m(p[4], q[4])
    def lugar(s, t): p = s.em(t)[0]; return (p[0], -60 + p[1], p[2])
    def veste(s, t, r):
        p, g, (d, e, l), inc, tor = s.em(t); r['p'] = [p[0], -60 + p[1], p[2]]; r['giro'] = g + tor; r['direito'], r['esquerdo'], r['pernas'] = list(d), list(e), list(l); r['cabeca'] = [-inc * .7, -tor * .8, 0]; a = -inc; piv = 0.
        for x, y in s.corre:
            if x <= t < y: v = 50 * S(t * 17); r['pernas'] = [v, -v]; r['p'][1] += .07 * abs(S(t * 17))
        for x, y, voltas in s.giros:
            if x <= t < y: a += 360 * voltas * JEITO['s']((t - x) / (y - x)); piv = .9
        q = math.radians(a); r['tomba'] = [a, 0, 0, 0, piv * (1 - math.cos(q)), -piv * math.sin(q)]
def relogio(paradas):
    """congela no impacto e corre atrás logo depois: [(instante, duração)]"""
    def f(t):
        for h, d in paradas:
            if h <= t < h + d: return h
            if h + d <= t < h + d + .22: return h + (d + .22) * suave(t, h + d - .1, h + d + .22)
        return t
    return f
def rastros(ep, nome, forte, fraca, quem, golpes, relo=lambda t: t):
    """golpes = [(início, duração, 'h' | 'v' | 'u')]: faixa de luz por onde a lâmina passou, que some em 0,25 s"""
    v = bonecos.energia(ep.saida, nome, forte, fraca)
    def f(t, k):
        g = next((g for g in golpes if g[0] <= t < g[0] + g[1] + .26), None)
        if not g: return None
        a, dur, tipo = g; t0 = relo(min(t, a + dur * .7)); p, y, *_ = quem.em(t0); y = math.radians(y); F, D_ = (-math.sin(y), math.cos(y)), (-math.cos(y), -math.sin(y)); ponta = min(1, (t - a) / dur); cauda = max(0, (t - a - .07) / (dur + .19)); pe = {}
        def ponto(u, R):
            if tipo == 'h': q = math.radians(100 - 195 * u); f_, r_, h = math.cos(q), math.sin(q), 1.25 + .35 * (u - .5)
            else: q = math.radians(125 - 165 * u if tipo == 'v' else -40 + 165 * u); f_, r_, h = math.cos(q), .25, 1.35 + math.sin(q) * R; 
            return (p[0] + (F[0] * f_ + D_[0] * r_) * R, p[1] + h, p[2] + (F[1] * f_ + D_[1] * r_) * R)
        n = 0; O = (p[0], p[1], p[2])
        for i in range(12):
            u0, u1 = cauda + (ponta - cauda) * i / 12, cauda + (ponta - cauda) * (i + 1) / 12
            for j, R in enumerate((1.62, 1.28)):
                gr = (.75, .5)[j] * (i + 1) / 12
                if ponta <= cauda: pe[f'l{n}'] = NADA; n += 1; continue
                A, B = ponto(u0, R), ponto(u1, R); pe[f'l{n}'] = risco([A[q] - O[q] for q in range(3)], [B[q] - O[q] for q in range(3)], gr); n += 1
        for q in v['pecas']: pe.setdefault(q['nome'], NADA)
        return parado((O[0], -60 + O[1], O[2]), 0, pe, 1)
    ep.objeto(nome, v, f)
def cauda(ep, nome, forte, fraca, onde, janelas):
    """risca o ar atrás de quem passa muito rápido"""
    v = bonecos.energia(ep.saida, nome, forte, fraca)
    def f(t, k):
        if not any(a <= t < b for a, b in janelas): return None
        O = onde(t); pe = {q['nome']: NADA for q in v['pecas']}
        for i in range(12):
            A, B = onde(t - i * .016), onde(t - (i + 1) * .016)
            if math.dist(A, B) < .05 or math.dist(A, B) > 4: continue
            for j in range(2): pe[f'l{i * 2 + j}'] = risco([A[q] - O[q] + (.75 + .5 * j) * (q == 1) for q in range(3)], [B[q] - O[q] + (.75 + .5 * j) * (q == 1) for q in range(3)], (1.5 - j * .6) * (1 - i / 12))
        return parado(O, 0, pe, 1)
    ep.objeto(nome, v, f)
def estilhacos(ep, nome, item, estouros, n=18, tam=.5, semente=5):
    """estouros = [(instante, (x, y, z), força)]: pedaços que voam e caem"""
    r = random.Random(semente); L = [(r.uniform(0, 6.28), r.uniform(.35, 1), r.uniform(.5, 1), r.uniform(.4, 1), r.uniform(0, 360)) for _ in range(n)]
    def f(t, k):
        e = next((e for e in reversed(estouros) if e[0] <= t < e[0] + 1.5), None)
        if not e: return None
        v = t - e[0]; pe = {}
        for i, (a, h, up, s, g) in enumerate(L): y = 6.5 * up * e[2] ** .6 * v - 9 * v * v; pe[f'g{i}'] = peca_em(math.cos(a) * h * 4.2 * e[2] * v, max(y, .1 - (e[1][1] + 60)), math.sin(a) * h * 4.2 * e[2] * v, *[s * tam * (1 - suave(v, 1.1, 1.5)) + .001] * 3, g + v * 400, g + v * 300)
        return parado(e[1], 0, pe)
    ep.objeto(nome, bonecos.item_solto(ep.saida, nome, item), f)
def faisca(ep, t, x, y, z, n=16, v=.55):
    ep.ev(t, f'particula flash {x} {y} {z} 0 0 0', *[f'particula {q} {x:.2f} {y:.2f} {z:.2f} {ep.r.uniform(-v, v):.2f} {ep.r.uniform(-v * .5, v):.2f} {ep.r.uniform(-v, v):.2f}' for q in ('crit', 'electric_spark') for _ in range(n)])
def cratera(ep, t, cx, cz, R, livre=lambda x, z: True):
    r = random.Random(int(t * 10))
    for x in range(int(cx - R - 2), int(cx + R + 3)):
        for z in range(int(cz - R - 2), int(cz + R + 3)):
            d = math.hypot(x + .5 - cx, z + .5 - cz) + r.uniform(-.3, .3)
            if d > R + 1.6 or not livre(x, z): continue
            if d < R * .62: ep.ev(t, f'bloco {x} -61 {z} air', f'bloco {x} -62 {z} ' + r.choice(['cobblestone', 'coarse_dirt', 'cobblestone', 'magma_block']))
            elif d < R: ep.ev(t, f'bloco {x} -61 {z} ' + r.choice(['cobblestone', 'coarse_dirt', 'andesite']))
            elif r.random() < .5: ep.ev(t, f'bloco {x} -60 {z} ' + r.choice(['cobblestone_slab', 'andesite_slab', 'cobblestone_slab']))
