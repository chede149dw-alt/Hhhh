"""Efeitos de cinema do longa: feixes de luz, sombras que viram cinza, fogo, água em fita, brasas."""
from episodio import *
from estudio import mao as onde_mao
def feixes(ep, nome, lista, base=(0, -60, 8)):
    """lista = [(de, até, origem, destino(t) ou ponto, grossura)]"""
    V = dict(bonecos.raios_luz(ep.saida, len(lista)), luz=15); rel = lambda q: [q[j] - base[j] for j in range(3)]
    def f(t, k):
        if not any(a <= t < b for a, b, *_ in lista): return None
        pe = {}
        for i, (a, b, o, d, g) in enumerate(lista):
            if not a <= t < b: pe[f'g{i}'] = pe[f'n{i}'] = NADA; continue
            u = min(1, (t - a) / .10); s = 1 - suave(t, b - .18, b); p = d(t) if callable(d) else d; m = [o[j] + (p[j] - o[j]) * u for j in range(3)]; w = max(.01, g * s * (1 + .15 * S(t * 60))); pe[f'g{i}'] = vara(rel(o), rel(m), w); pe[f'n{i}'] = vara(rel(o), rel(m), w * 1.25, w * .4)
        return parado(base, 0, pe, 1)
    ep.objeto(nome, V, f)
def vira_cinza(ep, t, x, y, z, n=60, forca=.3):
    r = ep.r
    for j in range(6): ep.ev(t + j * .04, *[f'particula {q} {x + r.uniform(-.3, .3):.2f} {y + r.uniform(.1, 2):.2f} {z + r.uniform(-.3, .3):.2f} {r.uniform(-forca, forca):.2f} {r.uniform(0, forca):.2f} {r.uniform(-forca, forca):.2f}' for q in (['squid_ink'] * (n // 20) + ['large_smoke'] * (n // 18) + ['white_ash'] * (n // 10) + ['smoke'] * (n // 12))])
def brasas(ep, a, b, x, z, rx, rz, por=2, y=(-60, -56)):
    for k in range(int(a * QPS), int(b * QPS), 2): ep.ev(k / QPS, *[f'particula {"flame" if ep.r.random() < .25 else "small_flame" if ep.r.random() < .4 else "lava" if ep.r.random() < .06 else "ash"} {x + ep.r.uniform(-rx, rx):.2f} {ep.r.uniform(*y):.2f} {z + ep.r.uniform(-rz, rz):.2f} {ep.r.uniform(-.02, .02):.3f} {ep.r.uniform(.01, .06):.3f} 0' for _ in range(por)])
def cinza(ep, a, b, x, z, rx, rz, por=5, y=(-60, -54)):
    f = lambda v, t: v(t) if callable(v) else v
    for k in range(int(a * QPS), int(b * QPS)): t = k / QPS; ep.ev(t, *[f'particula {"white_ash" if ep.r.random() < .65 else "ash"} {f(x, t) + ep.r.uniform(-rx, rx):.2f} {ep.r.uniform(*y):.2f} {f(z, t) + ep.r.uniform(-rz, rz):.2f} 0 0 0' for _ in range(por)])
def explosao_fogo(ep, nome, t0, p, dur=3.0, R=7.):
    """anéis de fogo, colunas que correm pelo chão e chuva de brasa"""
    x, y, z = p; aura(ep, nome + 'a', '#ffe27a', '#ff5a14', lambda t: p, lambda t: ch(t, (t0, 0), (t0 + .12, 2.4), (t0 + .7, 1.7), (t0 + dur, 0)) if t >= t0 else 0, ondas=[t0, t0 + .22, t0 + .5], tam=1.7, raios=False)
    for j in range(8):
        an = j * .785 + .3; aura(ep, f'{nome}{j}', '#ffc04a', '#ff3c0a', lambda t, an=an: (x + math.cos(an) * min(R, 13 * (t - t0)), y, z + math.sin(an) * min(R, 13 * (t - t0))), lambda t: ch(t, (t0, 0), (t0 + .1, 1.5), (t0 + .8, 1.1), (t0 + dur * .8, 0)) if t >= t0 else 0, tam=1.05, raios=False)
    r = ep.r
    for k in range(10): ep.ev(t0 + k * .03, *[f'particula {q} {x + r.uniform(-.5, .5):.2f} {y + r.uniform(.3, 1.8):.2f} {z + r.uniform(-.5, .5):.2f} {r.uniform(-.6, .6):.2f} {r.uniform(.02, .5):.2f} {r.uniform(-.6, .6):.2f}' for q in ['flame'] * 22 + ['large_smoke'] * 3 + ['lava'] * 2])
    a, c = math.floor(x), math.floor(z)
    ep.ev(t0, *[f'bloco {a + dx} {int(y) + 1} {c + dz} light[level=15]' for dx, dz in ((0, 0), (4, 0), (-4, 0), (0, 4), (0, -4))]); ep.ev(t0 + dur * .7, *[f'bloco {a + dx} {int(y) + 1} {c + dz} light[level=9]' for dx, dz in ((0, 0), (4, 0), (-4, 0), (0, 4), (0, -4))])
def fitas_de_agua(ep, nome, onde, liga, n=3, alt=7., r0=1.4, abre=1.6, tam=.55, volta=1.7):
    """fitas em espiral. onde(t) -> base; liga(t) -> 0 a 1"""
    A = dict(bonecos.item_solto(ep.saida, nome + '1', 'minecraft:light_blue_stained_glass'), luz=15); B = dict(bonecos.item_solto(ep.saida, nome + '2', 'minecraft:blue_stained_glass'), luz=15)
    for i in range(n):
        for suf, V, f0, m, q in (('c', A, 0, 54, 1.), ('e', B, .24, 42, .82)):
            def f(t, k, i=i, f0=f0, m=m, q=q):
                l = liga(t)
                if l < .02: return None
                pe = {}
                for j in range(m):
                    u = j / m; vis = min(1, max(0, (l * 1.15 - u) * 9)); a = i * 6.283 / n + f0 + u * 6.8 + t * volta; R = r0 + abre * u; w = tam * q * (.5 + .8 * math.sin(math.pi * min(1, u * 1.05 + .04))) * vis
                    pe[f'g{j}'] = peca_em(math.cos(a) * R, .1 + alt * u, math.sin(a) * R, w, w * .8, w, 12, math.degrees(-a), 14 * S(j))
                return parado(onde(t), 0, pe, .55)
            ep.objeto(f'{nome}{suf}{i}', dict(V), f)
CHAMAS = {}
def fogo(ep, nome, onde, tam, fase=0, tinge=None):
    """uma chama. onde(t) -> pé; tam(t) -> (largura, altura) em blocos, ou None"""
    tn = 'chama' + ('' if not tinge else '_t'); k_ = (id(ep), tn); CHAMAS.setdefault(k_, bonecos.chama(ep.saida, tn, 8, tinge))
    def f(t, k):
        s = tam(t)
        if not s or s[0] < .03: return None
        q = (k * 2 // 3 + fase) % 8; o = (q + 3) % 8; w, h = s; h *= 1 + .10 * S(t * 23 + fase); pe = {f'{j}_{i}': (E(1) if i == (q if j % 2 else o) else NADA) for j in range(6) for i in range(8)}
        pe.update({f'e{j}': [0, j * 60 + t * 25, 0, 0, 0, 0, w, h, w] for j in range(6)}); return parado(onde(t), 0, pe, 1)
    ep.objeto(nome, dict(CHAMAS[k_], luz=15), f)
def explosao_fogo(ep, nome, t0, p, dur=3.0, R=7.):
    """coluna de fogo no meio, dez colunas correndo pelo chão, anéis e chuva de brasa"""
    x, y, z = p; aura(ep, nome + 'a', '#ffe27a', '#ff5a14', lambda t: p, lambda t: ch(t, (t0, 0), (t0 + .12, 1.6), (t0 + .7, 1.0), (t0 + dur, 0)) if t >= t0 else 0, ondas=[t0, t0 + .22, t0 + .5], tam=1.7, raios=False)
    for q, (w, h, at, d) in enumerate(((3.6, 9.5, 0, 1.0), (5.2, 6.0, .06, .8), (2.2, 13., .10, .7))): fogo(ep, f'{nome}m{q}', lambda t: (x, y - .1, z), lambda t, w=w, h=h, at=at, d=d: (w * suave(t, t0 + at, t0 + at + .22) * (1 - suave(t, t0 + d * .5, t0 + d * 1.5)), h * suave(t, t0 + at, t0 + at + .25) * (1 - suave(t, t0 + d * .6, t0 + d * 1.6))) if t >= t0 else None, q * 2)
    for j in range(12):
        an = j * .5236 + .2; di = lambda t, j=j: (R * (.85 + .3 * (j % 3) / 2)) * (1 - math.exp(-(t - t0) * 2.4)); g = 1.5 + .5 * (j % 3)
        fogo(ep, f'{nome}c{j}', lambda t, an=an, di=di: (x + math.cos(an) * di(t), y - .05, z + math.sin(an) * di(t)), lambda t, g=g, j=j: (g * suave(t, t0, t0 + .15) * (1 - suave(t, t0 + dur * .45, t0 + dur * (.8 + .04 * j))), g * 1.9 * suave(t, t0, t0 + .2) * (1 - suave(t, t0 + dur * .4, t0 + dur * (.78 + .04 * j)))) if t >= t0 else None, j)
    r = ep.r
    for k in range(10): ep.ev(t0 + k * .03, *[f'particula {q} {x + r.uniform(-.5, .5):.2f} {y + r.uniform(.3, 1.8):.2f} {z + r.uniform(-.5, .5):.2f} {r.uniform(-.6, .6):.2f} {r.uniform(.02, .5):.2f} {r.uniform(-.6, .6):.2f}' for q in ['flame'] * 22 + ['large_smoke'] * 3 + ['lava'] * 2])
    a, c = math.floor(x), math.floor(z); L = ((0, 0), (4, 0), (-4, 0), (0, 4), (0, -4))
    ep.ev(t0, *[f'bloco {a + dx} {int(y) + 1} {c + dz} light[level=15]' for dx, dz in L]); ep.ev(t0 + dur * .7, *[f'bloco {a + dx} {int(y) + 1} {c + dz} light[level=9]' for dx, dz in L])
def vara(a, b, g, h=None):
    """barra de a até b (coordenadas em volta do ponto base), com a inclinação certa"""
    d = [b[i] - a[i] for i in range(3)]; c = math.sqrt(sum(v * v for v in d)) + 1e-6
    return peca_em(*[(a[i] + b[i]) / 2 for i in range(3)], g, c * 16 / 14, h or g, math.degrees(math.acos(max(-1, min(1, d[1] / c)))), math.degrees(math.atan2(-d[0], d[2])), 0)
def cores_no_ceu(ep, nome, de, ate, cabeca, dirc=(.80, .50, .16), tam=1.):
    """cabeca(t) -> onde está a ponta; o rastro sai na direção dirc, abrindo em nove fitas"""
    V = dict(bonecos.rastro_de_cores(ep.saida), luz=15); P = 7
    def f(t, k):
        if not de <= t < ate: return None
        pe = {}; L = 78 * tam
        for c in range(9):
            pts = []
            for i in range(P + 1):
                u = (i / P) ** 1.25; ab = (c - 4) * .95 * tam * u ** .8; on = 1.1 * tam * u * S(t * 1.3 + c * 1.1 + u * 5); pts.append((dirc[0] * L * u - ab * .55 + on * .3, dirc[1] * L * u + 9 * tam * u * u + ab * .8 + on, dirc[2] * L * u))
            for i in range(P): u = i / P; pe[f'r{c}_{i}'] = vara(pts[i], pts[i + 1], tam * (5.2 if c == 0 else 3.4) * (1 - u) ** 1.1 * (.45 + .55 * min(1, u * 4 + .3)) + .15)
        for i in range(3): g = tam * (3.2, 5.0, 7.2)[i] * (1 + .12 * S(t * 19 + i)); pe[f'k{i}'] = peca_em(0, 0, 0, g if i == 0 else .35 * tam, g if i != 1 else .35 * tam, g if i != 2 else .35 * tam, 0, 0, 45 * i + t * 30)
        return parado(cabeca(t), 0, pe, 1)
    ep.objeto(nome, V, f)
