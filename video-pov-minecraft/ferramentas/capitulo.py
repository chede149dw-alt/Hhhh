"""O que todos os capítulos do longa usam: elenco, gestos, trilha, cor, legenda e fechamento."""
from filme import *
from cenario import Mundo
SK = RAIZ / 'cenas/elementos/skins'
GESTOS.update(cabecao=lambda t: ([-150, -10, 0], [-150, 10, 0]), corre2=lambda t: ([62 * S(t * 15), 0, 8], [-62 * S(t * 15), 0, -8]), defende=lambda t: ([-94, -10, 0], [-40, 0, -24]), espreguica=lambda t: ([-168 + 6 * S(t * 7), 0, -14], [-168 + 6 * S(t * 7 + 1), 0, 14]), olha_mao=lambda t: ([-80 + 2 * S(t * 5), 2, 0], [-10, 0, -8]), caido=lambda t: ([-8, 0, 6], [-8, 0, -6]), chuta=lambda t: ([-60, 0, 0], [-60, 0, 0]), conta=lambda t: ([-86 + 5 * S(t * 4), 6 * S(t * 2), 0], [-12, 0, -8]), joelho=lambda t: ([-46, -16, 0], [-46, 16, 0]), queda=lambda t: ([-140 + 12 * S(t * 5), 0, 40], [-140 + 12 * S(t * 5 + 2), 0, -40]), flutua=lambda t: ([-40 + 6 * S(t * 1.4), 0, 60], [-40 + 6 * S(t * 1.4 + 1), 0, -60]), render=lambda t: ([-150, 0, -10], [-150, 0, 10]), radio=lambda t: ([-128, -20, 0], [-6, 0, -6]), mira=lambda t: ([-84, 6, 0], [-78, 34, 0]), manda=lambda t: ([-92 + 4 * S(t * 9), 0, 0], [-10, 0, -10]), sombra=lambda t: ([-84 + 9 * S(t * 5), 0, 6], [-84 + 9 * S(t * 5 + 2), 0, -6]),
    toca_d=lambda t: ([-84, 0, 0], [-6, 0, -8]), toca_e=lambda t: ([-6, 0, 8], [-84, 0, 0]), empurra=lambda t: ([-72 + 3 * S(t * 15), 0, 0], [-72 - 3 * S(t * 15), 0, 0]), apresenta=lambda t: ([-70 + 4 * S(t * 3), 0, 62], [-70 + 4 * S(t * 3 + 1), 0, -62]), mostra_d=lambda t: ([-80, 0, 48], [-10, 0, -8]), mostra_e=lambda t: ([-10, 0, 8], [-80, 0, -48]), segura_b=lambda t: ([-52, -20, 0], [-52, 20, 0]), ergue=lambda t: ([-60 - 80 * suave(t, .2, 1.8) + 3 * S(t * 9), 0, 22], [-60 - 80 * suave(t, .2, 1.8) + 3 * S(t * 9 + 1), 0, -22]), agua=lambda t: ([-58 - 70 * suave(t, .3, 1.4) + 4 * S(t * 3), 0, 24], [-58 - 70 * suave(t, .3, 1.4) + 4 * S(t * 3 + 1), 0, -24]), boca_tapada=lambda t: ([-99 + 2 * S(t * 22), -36, 0], [-99 + 2 * S(t * 22 + 1), 36, 0]), mao_peito=lambda t: ([-52, -44, 0], [-10, 0, -8]), mapa=lambda t: ([-62, -16, 0], [-62, 16, 0]))
CORES_F = dict(shed='#c22f2f', juca='#1f7a4a', mel='#7a3fb0', iris='#3b57c9', agente='#2a2a30', deco='#b0641a', teo='#4d6a2a', nina='#5a6472', rei='#55555f', todos='#b0641a')
cor_ = lambda a, b, ga, sa, ex='': [a, b, f'eq=gamma={ga}:contrast=1.06:saturation={sa}{ex}']
def elenco(ep, *quem):
    """cria os atores já com a roupa do filme"""
    f = dict(shed=lambda: bonecos.voce_novo(ep.saida, SK / 'shed.png'), juca=lambda: bonecos.juca_novo(ep.saida, SK / 'juca.png'), mel=lambda: bonecos.moca(ep.saida, SK / 'mel.png'), iris=lambda: bonecos.gente(ep.saida, SK / 'comandante.png', 'comandante', [(2, 4, 1, 2, '#c9b9dc'), (5, 4, 1, 2, '#c9b9dc')], (7, '#7a3a4e')),
             agente=lambda: bonecos.gente(ep.saida, SK / 'agente.png', 'agente', [(1, 5, 2, 1, '#f3d9c4'), (5, 5, 2, 1, '#f3d9c4')], (7, '#6a4038')), deco=lambda: bonecos.gente(ep.saida, SK / 'deco.png', 'deco', [(1, 4, 1, 2, '#a5714b'), (6, 4, 1, 2, '#a5714b')], (6, '#4a2416')), teo=lambda: bonecos.gente(ep.saida, SK / 'explorador.png', 'teo', [(1, 4, 2, 2, '#ffbe8a'), (5, 4, 2, 2, '#ffbe8a')], (6, '#8a4a34')),
             nina=lambda: bonecos.gente(ep.saida, SK / 'nina.png', 'nina', [(2, 6, 1, 1, '#d6ccc0'), (5, 6, 1, 1, '#d6ccc0')], (7, '#7a5048')), soldado=lambda: bonecos.gente(ep.saida, SK / 'soldado.png', 'soldado')); r = []
    for i, q in enumerate(quem): a = ep.ator(q, f[q](), fase=.4 + i * .53); a.visual['luz'] = 13; r.append(a)
    return r
CLB = dict(peixe=1)
def peixe_vivo(t, bravo=1., sua=0): pis = .12 if int(t * 10) % 34 == 0 else 1; tr = sua * 2.4 * S(t * 47); return dict(peixe=E(1 + .05 * sua * S(t * 31), ry=5 * S(t * 1.6) * (1 - sua) + tr, rz=4 * S(t * 2) * (1 - sua) + tr), sD=E(1, rz=22 * bravo + 8 * sua), sE=E(1, rz=-22 * bravo - 8 * sua), oD=E(pis * (1 - .35 * sua), sx=1), oE=E(pis * (1 - .35 * sua), sx=1), nD=E(1, rz=30 * S(t * (6 + 20 * sua))), nE=E(1, rz=-30 * S(t * (6 + 20 * sua))))
def gotas_no_ar(ep, nome, centro, janela, n=70, raio=6, alt=7, semente=6):
    gr = random.Random(semente); GT = [(gr.uniform(.8, raio), gr.uniform(0, 6.28), gr.uniform(.2, alt), gr.uniform(.05, .20)) for _ in range(n)]; a, b = janela
    def f(t, k):
        if not a <= t < b: return None
        l = min(suave(t, a, a + 1.1), 1 - suave(t, b - .5, b)); return parado(centro, 0, {f'g{i}': peca_em(q * math.cos(w), h * l + .12 * S(t * 1.7 + i), q * math.sin(w), z * l, z * l, z * l, i * 30, t * 40 + i * 50, 0) for i, (q, w, h, z) in enumerate(GT)}, .7)
    ep.objeto(nome, dict(bonecos.item_solto(ep.saida, nome, 'minecraft:light_blue_stained_glass'), luz=15), f)
def caixas(ep, nome, item, L, bate, ate, centro, forca=1.):
    """pilha de caixas que voa em "bate". L = [(x, y, z, tamanho)] em volta do centro"""
    r = random.Random(len(L)); V = [(r.uniform(-3.2, 3.2) * forca, r.uniform(2.5, 6.2) * forca, r.uniform(-5.5, -.5) * forca, r.uniform(-500, 500), r.uniform(-300, 300)) for _ in L]
    def f(t, k):
        if t >= ate: return None
        pe = {}; u = max(0, t - bate)
        for i, ((x, y, z, s), (vx, vy, vz, g, h)) in enumerate(zip(L, V)):
            cai = y + vy * u - 7.5 * u * u; T = (vy + math.sqrt(vy * vy + 30 * (y - s * .22))) / 15; q = min(u, T); d = 1 - math.exp(-max(0, u - T) * 5); pe[f'g{i}'] = peca_em(x + vx * q + vx * .10 * d, max(s * .22, cai) if u < T else s * .22, z + vz * q + vz * .10 * d, s, s, s, g * q, h * q, 0)
        return parado(centro, 0, pe)
    ep.objeto(nome, dict(bonecos.item_solto(ep.saida, nome, item), luz=12), f)
class Trilha:
    """atalhos de som em cima do estúdio"""
    def __init__(s, ep): s.som = ep.som; s.J, s.T, s.C, s.B, s.sino = s.som.do_jogo, s.som.tambor, s.som.corda, s.som.batida, s.som.sino
    def vento(s, v=.006): s.som.seco += passa(s.som.g.normal(0, 1, len(s.som.n)), 'band', [90, 520]) * (v + v * .6 * np.sin(s.som.n * .5) * np.sin(s.som.n * .23))
    def passos(s, a, b, passo=.4, v=.09, tipo='stone', n=4): [s.J(f'step/{tipo}{1 + i % n}', t, v) for i, t in enumerate(np.arange(a, b, passo))]
    def suspense(s, a, b, v=.07, f=0): [s.C(t, min(2.3, b - t + .3), [nota(q - 12 + f) for q in ((0, 3, 7), (-1, 3, 6), (-4, 0, 3), (-5, -1, 2))[i % 4]], v, .8, 800) for i, t in enumerate(np.arange(a, b, 2.0))]
    def perseguicao(s, a, b, v=.4):
        for i, t in enumerate(np.arange(a, b, .1667)): s.T(t, v * (1 if i % 8 in (0, 3, 6) else .35), 58 if i % 4 == 0 else 92); i % 2 == 0 and s.som.pizz(t, 110 * 2 ** ((0, 0, 3, 0, 5, 0, 6, 3)[i // 2 % 8] / 12), v * .22)
    def tema(s, a, passo, v, notas=(0, 7, 12, 14, 15, 14, 12, 7, 8, 7, 5, 3, 5, 7, 3, 0), oit=12, graves=((0, 7, 15), (-4, 3, 12), (-7, 0, 8), (-5, 2, 11))):
        for i, q in enumerate(notas): s.sino(a + i * passo, (nota(q + oit), nota(q + oit) * 2.0), v, 2.6, 1.8); i % 4 == 0 and s.C(a + i * passo, passo * 4.2, [nota(z) for z in graves[i // 4 % 4]], v * 1.6, .8, 1100)
    def soco(s, t, v=.4, f=40): s.B(t, 1.4, f, 2.0); s.C(t, 3.2, [nota(q - 12) for q in (0, 7, 12, 16, 19)], .2, .1, 2200)
def fecha_capitulo(ep, F_, letreiros, trocas={}, eco=.3, sala=.3, dur_sala=1.4, shader=''):
    P_ = {a: json.loads((ep.V / f'{a}.json').read_text()) for a in {f[2] for f in F_}}; FA = []
    for q, t, a, de, ate, *tx in F_:
        ws = [z for z in P_[a] if de - .05 <= z[1] < ate]; FA.append((q, t + ws[0][1] - de, t + ws[-1][2] - de + .35, tx[0] if tx else ' '.join(z[0] for z in ws)))
    FA = [f for f in FA if f[3]]; FA.sort(key=lambda f: f[1]); FA = [(q, a, min(b, FA[i + 1][1] - .02) if i + 1 < len(FA) else b, x) for i, (q, a, b, x) in enumerate(FA)]
    legenda.filme(ep.saida, FA, CORES_F, letreiros); ep.som.trilhas.setdefault('nada', np.zeros_like(ep.som.seco))
    ep.grava('XLIGHT_R=1.12\nXLIGHT_G=1.07\nXLIGHT_B=1.10\nTM_EXPOSURE=1.06\n' + shader, eco=eco, dur_sala=dur_sala, sala=sala)
def avenida(antes=None):
    """a mesma avenida do capítulo 1, bloco por bloco; devolve o Mundo pronto para continuar"""
    tx = (RAIZ / 'ferramentas/episodios/capitulo1.py').read_text(); g = dict(Mundo=Mundo, X=.5, C=-44.5, ZB=-44.5, math=math, random=random); exec(tx[tx.index('m = Mundo(211'):tx.index('# casa e os 97 bolos')], g); return g['m']
VULTOS = {}
def sombra(ep, nome, i=0):
    VU = VULTOS.setdefault(id(ep), bonecos.vulto(ep.saida)); VU['luz'] = 0; v = ep.ator(nome, dict(VU), fase=i * .37, luz=0); v.sem_piscar = [(0, 999)]; v.gestos = [(-1, 999, 'sombra')]; v.calmo = 2.2; return v
def rei_cinza(ep):
    a = ep.ator('rei', bonecos.rei(ep.saida, SK / 'rei.png'), fase=.8, calmo=4.6); a.visual['luz'] = 9; a.sem_piscar = [(0, 999)]
    def capa(t, k, r): r['pecas'].update({f'ca{i}': E(1, rx=16 + 7 * S(t * 2.3 + i * .8), rz=(i - 2) * -6) for i in range(5)}); r['pecas'].update({f'cb{i}': E(1, rx=6 + 8 * S(t * 2.3 + i * .8 - .7)) for i in range(5)})
    a.extra = capa; return a
def nucleo(ep, nome, onde, forca, tam=.3):
    """as cores roubadas girando no peito do Rei"""
    V = dict(bonecos.rastro_de_cores(ep.saida), luz=15)
    def f(t, k):
        q = forca(t)
        if q < .03: return None
        pe = {f'r{c}_{i}': NADA for c in range(9) for i in range(7)}
        for c in range(9):
            for i in range(2): a, b = c * .698 + t * (2.2 + .3 * i), t * 1.7 + c + i * 1.5; R = tam * q * (.55 + .25 * S(t * 3 + c)); d = (math.cos(a) * math.cos(b), math.sin(b), math.sin(a) * math.cos(b)); pe[f'r{c}_{i}'] = vara([d[j] * R * .35 for j in range(3)], [d[j] * R * 1.5 for j in range(3)], tam * q * .42)
        for i in range(3): pe[f'k{i}'] = peca_em(0, 0, 0, tam * q * 1.3, tam * q * 1.3, tam * q * 1.3, t * 70, t * 50 + i * 45, 30 * i)
        return parado(onde(t), 0, pe, 1)
    ep.objeto(nome, V, f)
def onda(ep, nome, a, b, z0, z1, x, larg=5.2, alt=6.5, y=-60):
    """parede de água que quebra: vai de z0 a z1 entre a e b"""
    r = random.Random(8); mats = (('minecraft:blue_stained_glass', 0, 5), ('minecraft:light_blue_stained_glass', 5, 9), ('minecraft:white_stained_glass', 9, 11)); sg = 1 if z1 > z0 else -1
    for m_, (it, j0, j1) in enumerate(mats):
        L = [(i, j, r.uniform(0, 6)) for j in range(j0, j1) for i in range(13)]
        def f(t, k, L=L):
            if not a <= t < b + .35: return None
            u = min(1, (t - a) / (b - a)); H = alt * suave(t, a, a + (b - a) * .55) * (1 - .85 * suave(t, b - .12, b + .35)); z = z0 + (z1 - z0) * u ** 1.5; pe = {}
            for n, (i, j, f_) in enumerate(L):
                v = j / 10; ang = v * 2.5; yy = H * math.sin(min(ang, 1.75)) * (1 - .28 * max(0, ang - 1.75)); zz = -1.9 + (3.1 * v ** 2.2 + 1.5 * max(0, ang - 1.5)) * (H / alt); s = (1.9 - .7 * v) * (.35 + .65 * H / alt) * max(1, larg / 5.2, alt / 7.6); pe[f'g{n}'] = peca_em((i - 6) / 6 * larg, max(.2, yy + .22 * S(t * 6 + f_)), sg * zz + .15 * S(t * 5 + f_ * 2), s, s, s, 15 * S(t * 3 + f_), i * 17 + t * 30, 12 * S(f_))
            return parado((x, y, z), 0, pe, .6)
        ep.objeto(f'{nome}{m_}', dict(bonecos.item_solto(ep.saida, f'{nome}{m_}', it), luz=15), f)
