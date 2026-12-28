"""8. ANIME: a cena do terraço"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('terraco', sys.argv[1], 76.4, 23); som = ep.som; H = 8; Y = -60 + H; OL = Y + 1.62      # o terraço fica 8 blocos acima da rua
for f in (('mel', 3.3, 'm', 0, 3.55), ('eu', 7.4, 'e', .05, 1.86), ('eu', 9.6, 'e', 2.95, 5.32), ('mel', 12.5, 'm', 4.55, 7.62), ('eu', 15.8, 'e', 6.5, 7.35), ('mel', 21.0, 'm', 8.66, 12.36), ('juca', 24.7, 'j', .08, 1.34), ('eu', 26.6, 'e', 8.25, 9.02), ('mel', 27.8, 'm', 13.2, 15.1), ('juca', 29.7, 'j', 1.38, 2.7),
          ('eu', 31.3, 'e', 9.93, 11.2), ('mel', 32.9, 'm', 15.7, 16.66), ('juca', 33.9, 'j', .08, 2.7), ('eu', 37.0, 'e', 12.3, 14.66), ('juca', 42.4, 'j', 4.18, 7.42), ('mel', 46.6, 'm', 17.48, 18.82), ('juca', 48.4, 'j', 8.2, 9.86), ('mel', 50.6, 'm', 19.4, 20.34),
          ('eu', 57.5, 'e', 15.85, 17.52), ('mel', 59.7, 'm', 20.8, 25.05), ('eu', 64.7, 'e', 18.48, 20.75), ('mel', 71.4, 'm', 25.68, 29.1)): ep.fala(*f)
Z = .5; CX, MX = 1.7, -.95                       # eu e ela, no eixo do pôr do sol (ela para o lado do sol)
E1_, E2_, E3_, E4_, V, G, RAIVA, FUGA, VOLTA = 16.9, 17.9, 18.9, 19.8, 20.8, 39.3, 46.1, 48.2, 56.6
ep.hora = [(0, 12050), (76, 12420)]
# ---- câmera
ep.plano(0, E1_, [(0, (CX + .5, OL + .1, Z)), (3, (CX + .2, OL, Z)), (E1_, (CX - .1, OL, Z))], [(0, (MX, OL + .5, Z)), (3.0, (MX, OL - .1, Z)), (7.0, (MX, OL - .1, Z)), (7.6, (MX + .4, OL + 1.3, Z + .2)), (9.0, (MX + .4, OL + 1.4, Z - .3)), (9.7, (CX - 1.2, OL + .1, Z + 1.7)), (10.5, (CX - 1.2, OL + .1, Z + 1.7)), (11.0, (CX - 1.2, OL + .1, Z - 1.7)), (11.7, (CX - 1.2, OL + .1, Z - 1.7)), (12.3, (MX, OL - .12, Z)), (E1_, (MX, OL - .1, Z))], [(0, 66), (3.2, 54), (7, 46), (7.6, 58), (11.8, 56), (12.5, 48), (E1_, 38)])
ep.plano(E1_, E2_, [(E1_, (MX + 1.35, OL - .1, Z + .1)), (E2_, (MX + 1.3, OL - .1, Z - .06))], (MX, OL - .02, Z), [(E1_, 27), (E2_, 24)])
ep.plano(E2_, E3_, [(E2_, (MX + 1.35, OL - .5, Z - .12)), (E3_, (MX + 1.35, OL - .5, Z + .06))], (MX + .2, OL - .66, Z), [(E2_, 38), (E3_, 34)])
ep.plano(E3_, E4_, [(E3_, (CX, OL, Z))], (CX - 2, OL + .8, Z), 46)
ep.plano(E4_, V, [(E4_, (3.7, OL - .30, 1.55)), (V, (3.85, OL - .30, 1.55))], (4.75, OL - .28, 1.55), [(E4_, 44), (V, 36)])
ep.plano(V, G + .62, [(V, (CX - .1, OL, Z)), (36.8, (CX - .15, OL, Z)), (G + .62, (CX - .1, OL, Z))], [(V, (MX, OL - .1, Z)), (G, (MX, OL - .1, Z)), (G + .18, (CX - 1.2, OL - .05, Z - 2.2)), (G + .36, (CX + 1.6, OL - .05, Z - 2.0)), (G + .62, (4.6, OL - .15, Z + .3))], [(V, 48), (24.6, 36), (24.8, 56), (27.7, 48), (29.5, 38), (29.8, 58), (32.8, 46), (33.8, 36), (34.0, 62), (37, 50), (G, 56), (G + .62, 60)])
ep.plano(G + .62, RAIVA, [(G + .62, (CX - .1, OL, Z)), (RAIVA, (CX + .25, OL, Z))], [(G + .62, (4.6, OL - .15, Z + .3)), (41.6, (4.6, OL - .15, Z + .3)), (42.3, (4.6, OL - .12, Z + .12)), (RAIVA, (4.6, OL - .14, Z + .2))], [(G + .62, 62), (41.8, 60), (42.3, 54), (RAIVA, 50)])
ep.plano(RAIVA, FUGA, [(RAIVA, (CX - .4, OL - .5, Z)), (FUGA, (CX - .9, OL - .5, Z))], [(RAIVA, (MX, OL - .05, Z)), (FUGA, (MX, OL, Z))], [(RAIVA, 58), (FUGA, 44)])
ep.plano(FUGA, VOLTA, [(FUGA, (7.2, Y + 5.6, 6.9)), (VOLTA, (6.6, Y + 4.8, 6.6))], [(FUGA, (0, Y + .4, .2)), (VOLTA, (.6, Y + .5, .2))], [(FUGA, 74), (VOLTA, 66)])
ep.plano(VOLTA, 99, [(VOLTA, (CX - .1, OL, Z)), (76.4, (CX - .2, OL, Z))], [(VOLTA, (MX, OL - .1, Z)), (66.9, (MX, OL - .1, Z)), (67.3, (MX, OL - .12, Z)), (76.4, (MX, OL - .06, Z))], [(VOLTA, 56), (59.6, 50), (63.9, 36), (64.6, 54), (69.9, 54), (71.2, 50), (76, 42)])
ep.mao(26.5, 27.5, 'ouvido'); ep.mao(31.2, 32.6, 'ouvido'); ep.mao(37.4, 39.2, 'duas'); ep.mao(64.9, 66.8, 'duas'); ep.mao(69.6, 71.0, 'segura'); ep.MAOS = dict(ep.MAOS, ouvido=lambda t: ([-128, 26, 0], [40, 0, 0])); ep.ev(69.95, 'item bracos mainhand minecraft:bread')
for q in ((24.75, 1.5, 1.1), (29.75, 1.8, 1.1), (33.95, 2.4, .7), (39.95, 1.2, 5), (46.7, 1.6, 4), (55.55, 2.0, 4)): ep.tremor(*q)
# ---- a Mel
mel = ep.ator('mel', bonecos.moca(ep.saida, RAIZ / 'cenas/moca/skin.png'), calmo=2.8); mel.visual['luz'] = 15; mel.vivo = [(0, E3_), (V, 99)]
PT = [(-3.6, -3.6), (3.4, -3.6), (3.4, 3.4), (-3.6, 3.4)]; PER = sum(math.dist(PT[i], PT[(i + 1) % 4]) for i in range(4))
def pista(d):
    d %= PER
    for i in range(4):
        a, b = PT[i], PT[(i + 1) % 4]; c = math.dist(a, b)
        if d <= c: u = d / c; g = math.degrees(math.atan2(-(b[0] - a[0]), b[1] - a[1])); return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u, g
        d -= c
    return *PT[0], 0
FT = 55.5; cj = lambda t: 8.6 + 5.4 * (min(t, FT) - FUGA); cm = lambda t: 4.0 + 5.55 * (t - FUGA - .25) if t > FUGA + .25 else 4.0
def meio(t):          # a câmera de cima acompanha os dois
    a, b = pista(cj(t)), pista(cm(t)); return .62 * (a[0] + b[0]) / 2, Y + .4, .62 * (a[1] + b[1]) / 2
def lisa(t): q = [meio(max(FUGA, min(VOLTA, t + j * .06))) for j in range(-8, 9)]; return tuple(sum(v[i] for v in q) / len(q) for i in range(3))
i_ = next(i for i, p in enumerate(ep.planos) if p[0] == FUGA); p_ = ep.planos[i_]; ep.planos[i_] = (*p_[:3], [(FUGA + j / QPS, lisa(FUGA + j / QPS)) for j in range(int((VOLTA - FUGA) * QPS) + 2)], *p_[4:])
mel.onde = [(0, (MX, H, Z)), (FUGA - .01, (MX, H, Z)), (VOLTA, (MX, H, Z)), (99, (MX, H, Z))]; mel.giro = [(0, 90), (2.0, 90), (2.9, 270), (99, 270)]
mel.olha = [(0, (-6, 0)), (3.2, (6, 0)), (4.6, (-4, 0)), (7.0, (0, 0)), (9.8, (0, 0)), (12.4, (8, 14)), (13.6, (2, 0)), (15.6, (6, -8)), (20.9, (10, 12)), (22.6, (4, 0)), (24.5, (0, 0)), (27.6, (0, 0)), (32.8, (-4, 0)), (37.6, (0, 0)), (G, (0, 0)), (RAIVA, (22, 0)), (47.8, (10, 0)), (VOLTA, (0, 0)), (59.5, (0, 0)), (61.0, (4, 26)), (63.0, (0, -14)), (64.4, (2, 0)), (67.3, (0, 0)), (67.9, (20, 0)), (70.0, (6, 0)), (71.3, (0, 0))]
mel.inclina = [(0, 4), (3.2, 0), (6.8, 7), (12.4, -7), (15, 8), (21, -8), (24.4, 0), (27.7, 6), (32.8, 0), (37.4, 9), (RAIVA, 0), (47.6, 9), (FUGA, 0), (VOLTA, 0), (57.6, 7), (60, -8), (63, 8), (64.8, 0), (68, 0), (71.4, 9), (74, -8), (76, 8)]
mel.gestos = [(3.0, 6.9, 'punhos'), (12.4, 15.6, 'dedinhos'), (15.7, E3_, 'dedinhos'), (V, 24.6, 'dedinhos'), (24.7, 26.4, 'abraca'), (27.7, 29.6, 'frente'), (29.7, 31.1, 'abraca'), (32.8, 36.6, 'grita'), (RAIVA, FUGA, 'punhos'), (VOLTA, 57.3, 'cintura'), (57.6, 59.6, 'costas'), (59.7, 61.4, 'dedinhos'), (61.5, 64.3, 'ombros'), (67.6, 69.3, 'testa'), (69.4, 70.6, 'oferece'), (71.4, 73.8, 'aponta'), (74.6, 76.3, 'acena')]
GESTOS.update(punhos=lambda t: ([-30 + 3 * S(t * 41), 0, 14], [-30 + 3 * S(t * 43), 0, -14]), testa=lambda t: ([-138 + 2 * S(t * 5), -24, 0], [-10, 0, -8]), abana=lambda t: ([-96 + 5 * S(t * 9), -26, 0], [-96 + 5 * S(t * 9), 26, 0]))
mel.cor = [(0, .3), (3.2, .5), (12.4, .7), (V, .85), (32.8, 1), (G, 1), (RAIVA, .8), (VOLTA, .4), (59.6, .7), (61.6, 1), (71, .8), (76, .7)]; mel.espanto = [(0, 0), (24.6, 0), (24.75, 1), (26.2, .2), (29.6, .2), (29.75, 1), (31.1, .3), (33.8, .2), (33.95, 1), (36.6, .5), (RAIVA, 0), (57.4, 0), (59.3, .9), (64.6, .5), (66.9, .3), (67.3, 0), (71, .2)]
mel.bravo = [(0, .2), (7, 0), (31.8, 0), (32.8, .7), (36.8, .2), (RAIVA - .1, 0), (RAIVA, 1), (VOLTA, .5), (57.3, 0), (67.2, 0), (67.8, .5), (69.4, 0)]; mel.triste = [(0, 0), (12.4, .3), (24.6, .5), (31, .7), (32.8, .2), (G, .3), (RAIVA, 0), (59.6, .4), (64, 0)]; mel.folego = [(0, 1), (12, 1.6), (V, 2), (RAIVA, 2.8), (VOLTA, 3), (60, 1.6), (71, 1.1)]
mel.feliz = [(1.2, 1.9), (66.95, 67.4), (75.0, 76.2)]; mel.pulos = [(24.72, 24.95, .10, 1), (29.72, 29.95, .10, 1), (59.35, 59.6, .10, 1)]
def corre(c, dist):
    def g(t, k, r):
        if FUGA <= t < VOLTA:
            x, z, a = pista(c(t)); x2, z2, a2 = pista(c(t) + .5); d = (a2 - a + 180) % 360 - 180; an = 48 * S(t * 16 + dist); r['p'] = [x, Y + .07 * abs(S(t * 16 + dist)), z]; r['giro'] = a + d * .5; r['pernas'] = [an, -an]
    return g
def da_mel(t, k, r):
    corre(cm, 0)(t, k, r)
    if FUGA <= t < VOLTA: r['direito'], r['esquerdo'] = [-150 + 20 * S(t * 16), 0, -8], [-100 - 30 * S(t * 16), 0, 8]; r['cabeca'] = [0, 0, 0]
    if t >= FUGA and t < FUGA + .25: r['p'] = [MX, Y, Z]
    if FT + .1 <= t < VOLTA: x, z, a = pista(cj(FT) - 1.1); r['p'] = [x, Y, z]; r['pernas'] = [0, 0]; r['direito'] = r['esquerdo'] = [-10, 0, 0]; r['direito'][2], r['esquerdo'] = 44, [-10, 0, -44]
    if 3.2 <= t < 6.95: r['pecas']['boca'] = E(.35, sx=.8)          # é pensamento: a boca não mexe
mel.extra = da_mel; aura(ep, 'raiva', '#ff3f7a', '#7a0a34', lambda t: (MX, Y, Z), lambda t: ch(t, (RAIVA - .3, 0), (46.5, .6), (47.6, 1.6), (FUGA, 1.6), (FUGA + .05, 0)) if RAIVA - .3 < t < FUGA + .05 else 0)
for q in (('cora', 14.0, 16.4), ('excl', 24.75, 26.3), ('excl', 29.75, 31), ('veia', 35.4, 36.9), ('veia', 47.2, FUGA - .05), ('excl', 59.3, 60.6), ('veia', 67.7, 69.3)): ep.simbolo('mel', *q)
# ---- o Juca, o leque, o saco de pétala, a buzina e o Cléber
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, RAIZ / 'cenas/poderes/juca-skin.png'), fase=.6); ju.visual['luz'] = 13; ju.vivo = [(E4_, V), (G, RAIVA), (FUGA, 99)]
ju.onde = [(0, (4.7, H, Z - .1)), (FUGA - .01, (4.7, H, Z - .1)), (99, (4.7, H, Z - .1))]; ju.giro = [(0, 90), (99, 90)]
ju.olha = [(0, (0, 0)), (41.6, (0, 0)), (41.9, (0, 0)), (43.4, (0, 30)), (44.4, (4, -20)), (45.2, (0, 0)), (99, (0, 0))]; ju.inclina = [(0, 0), (G, 8), (41.3, 8), (41.6, 0), (43, -8), (45, 7)]
ju.gestos = [(0, 41.55, 'abana'), (41.6, 43.0, 'frente'), (43.1, 45.8, 'ombros')]; ju.feliz = [(39.9, 41.4)]; ju.espanto = [(0, 0), (41.5, 0), (41.65, 1), (43, .4), (45.8, .3), (FUGA, 1), (99, 1)]; ju.triste = [(0, 0), (43, .3), (99, .3)]; ju.folego = [(0, 1.6)]
def do_juca(t, k, r):
    corre(cj, 1.3)(t, k, r)
    if FUGA <= t < FT: r['direito'], r['esquerdo'] = [-52, 0, 0], [-52, 0, 0]
    if t >= FT: u = suave(t, FT, FT + .25); x, z, a = pista(cj(FT)); r['p'] = [x, Y + .15 * (1 - u), z]; r['giro'] = a; r['pernas'] = [0, 0]; r['tomba'] = [-84 * u, 0, 0, 0, .16 * u, 0]; r['direito'], r['esquerdo'] = [-160, 0, 20], [-160, 0, -20]
ju.extra = do_juca; ep.simbolo('juca', 'excl', 41.6, 43.2); ep.simbolo('juca', 'excl', FUGA + .1, 49.8)
LQ = bonecos.leque(ep.saida); LQ['luz'] = 14
def leq(t, k):
    if not (E4_ <= t < V or G <= t < RAIVA): return None
    w = 1 if t < 41.5 else 0; return parado((4.05, Y + .66 - .56 * suave(t, 41.5, 41.85) + .05 * S(t * 9) * w, Z - .1), 90, dict(cabo=E(1, rx=(26 * S(t * 9) if w else 34 * math.exp(-(t - 41.5) * 5) * S(t * 30)) - 6)))
ep.objeto('leque', LQ, leq)
SC = bonecos.bolsa(ep.saida); SC['luz'] = 13; ep.objeto('saco', SC, lambda t, k: parado((4.3, Y, -.75), 110, dict(tampa=E(1, rx=138))) if E4_ <= t < V or G <= t < FUGA else None)
ep.objeto('monte', bonecos.item_solto(ep.saida, 'monte', 'minecraft:pink_petals'), lambda t, k: parado((4.3, Y, -.75), 0, {f'g{i}': [70 + 40 * S(i * 2.1), i * 77, 0, 3.4 * S(i * 1.9), 24 - 16 * (.42 + .05 * (i % 4)), 3 * S(i * 2.7), .32, .32, .32] for i in range(16)}) if E4_ <= t < V or G <= t < FUGA else None)
CL = bonecos.cleber(ep.saida); CL['luz'] = 14; BZ = bonecos.buzina(ep.saida); BZ['luz'] = 14
def cleb(t):
    if t < FUGA: return (4.75, Y + .5, 1.55), 90
    if t < FT: x, z, a = pista(cj(t)); g = math.radians(a); return (x - math.sin(g) * .55, Y + .62, z + math.cos(g) * .55), a
    x, z, a = pista(cj(FT) + 1.7); return (x, Y, z), a + 180
def peixe(t, k):
    if not (E4_ <= t < V or G <= t): return None
    if RAIVA <= t < FUGA: return None
    p, g = cleb(t); tr = 1 if t < 41.5 else 0; return parado(p, g, dict(peixe=E(1, rx=5 * S(t * 11) * tr, ry=0 if t < 41.6 else ch(t, (43.6, 0), (43.9, -60), (45.4, -60), (45.8, 0)) if t < RAIVA else 0), sD=E(1, rz=18), sE=E(1, rz=-18), oD=E(1), oE=E(1), nD=E(1, rz=40 * S(t * 14) if t > FUGA else 0), nE=E(1, rz=-40 * S(t * 14) if t > FUGA else 0), boca=E(1.4 if (G < t < 41.4 or E4_ <= t < V) else 1)))
ep.objeto('cleber', CL, peixe); ep.objeto('buzina', BZ, lambda t, k: parado((4.42, Y + 1.12, 1.55), 90, dict(tubo=E(1 + .12 * abs(S(t * 22)) * (t < 41.4), rx=8))) if E4_ <= t < V or G <= t < RAIVA else None)
# a pétala em câmera lenta
ep.objeto('petala', bonecos.item_solto(ep.saida, 'petala', 'minecraft:pink_petals'), lambda t, k: parado((CX - 1.3, OL + .62 - .28 * (t - E3_), Z + .22 * S((t - E3_) * 2.4)), 0, dict(g0=[60 + t * 50, 30 + t * 40, 20, 0, 24, 0, .42, .42, .42])) if E3_ <= t < E4_ else None)
ep.objeto('pao', bonecos.item_solto(ep.saida, 'pao', 'minecraft:bread'), lambda t, k: parado(vetor(t, [(69.35, (MX + .5, OL - .75, Z)), (69.6, (MX + .55, OL - .55, Z)), (69.95, (CX - .8, OL - .55, Z - .12))]), 90, dict(g0=[0, 0, 10, 0, 24, 0, .62, .62, .62])) if 69.35 <= t < 69.95 else None)
# ---- vento e pétalas: todas vêm de trás de quem filma, que é onde está o leque
forte = lambda t: 1 if t < 24.6 else 3 if (24.7 < t < 26.2 or 29.7 < t < 31.1) else 5 if 33.9 < t < 36.7 else 1.4 if t < 41.4 else .15
for k in range(0, int(76.4 * QPS), 2):
    t = k / QPS; f = forte(t)
    for _ in range(int(f) + (ep.r.random() < f % 1)): ep.ev(t, f'particula cherry_leaves {ep.r.choice([ep.r.uniform(-.6, .9), ep.r.uniform(2.6, 5.5)]):.2f} {OL + ep.r.uniform(-.2, 2.2):.2f} {ep.r.uniform(-2.2, 3.2):.2f} {-.12 - .10 * f:.2f} 0 {ep.r.uniform(-.05, .05):.2f}')
for i in range(20): ep.ev(FUGA + .2 + i * .36, f'particula poof {pista(cj(FUGA + .2 + i * .36))[0]:.2f} {Y + .1} {pista(cj(FUGA + .2 + i * .36))[1]:.2f} 0 .02 0')
x_, z_, _ = pista(cj(FT) + .6); ep.fumaca(FT + .05, x_, Y + .5, z_, 16, 'cloud', .6)
for i in range(6): ep.ev(14.0 + i * .35, f'particula heart {MX + .1} {OL + .55} {Z + ep.r.uniform(-.6, .6):.2f} 0 0 0')
ep.camadas = dict(cor='eq=gamma=1.17:saturation=1.16', brilho=.5, linhas=[[24.75, 26.0], [29.75, 31.0], [33.95, 36.5], [G + .05, G + .6], [47.3, FUGA], [FUGA, FUGA + .5], [59.3, 59.9]], clarao=[[E1_ - .03, .03, .25, .35], [E2_ - .03, .03, .25, .35], [E3_ - .03, .03, .25, .35]])
# ---- cenário: prédio com terraço, a rua e a cidade embaixo
m = Mundo(77, 12100); F, B_ = m.F, m.B; m.volta(0, 0); F(-28, -60, -28, 28, -40, 28, 'air'); F(-28, -61, -28, 28, -61, 28, 'grass_block')
F(-6, -60, -6, 6, Y - 1, 6, 'white_terracotta'); F(-6, Y - 1, -6, 6, Y - 1, 6, 'smooth_sandstone'); [F(a, -60, b, a, Y - 1, b, 'stripped_spruce_log') for a in (-6, 6) for b in (-6, 6)]; [F(-6, y, z, -6, y + 1, z, 'glass') for y in (-59, -56) for z in (-3, 0, 3)]; [F(6, y, z, 6, y + 1, z, 'glass') for y in (-59, -56) for z in (-3, 0, 3)]
F(-5, Y - 1, -5, 5, Y - 1, 5, 'birch_planks'); F(-3, Y, -1, 3, Y, 2, 'pink_carpet'); F(-3, Y, 0, 3, Y, 1, 'white_carpet')
F(-6, Y, -6, 6, Y, 6, 'air'); F(-6, Y, -6, 6, Y, -6, 'spruce_fence[east=true,west=true]'); F(-6, Y, 6, 6, Y, 6, 'spruce_fence[east=true,west=true]'); F(-6, Y, -6, -6, Y, 6, 'spruce_fence[north=true,south=true]'); F(6, Y, -6, 6, Y, 6, 'spruce_fence[north=true,south=true]'); F(-1, Y, -1, 1, Y, 2, 'pink_carpet'); F(-2, Y, 0, 2, Y, 1, 'white_carpet')
for a, b in ((-6, -6), (-6, 6), (6, -6), (6, 6), (-6, 0), (0, -6), (0, 6)): B_(a, Y, b, 'stripped_spruce_log'); B_(a, Y + 1, b, 'lantern')
F(5, Y, -5, 5, Y + 2, -3, 'white_terracotta'); F(4, Y, -5, 4, Y + 2, -5, 'white_terracotta'); F(4, Y + 3, -5, 5, Y + 3, -3, 'spruce_slab'); B_(4, Y, -4, 'spruce_door[facing=east,half=lower]'); B_(4, Y + 1, -4, 'spruce_door[facing=east,half=upper]'); B_(4, Y + 2, -4, 'white_terracotta'); B_(4, Y + 2, -3, 'white_terracotta'); B_(4, Y, -3, 'white_terracotta'); B_(4, Y + 1, -3, 'white_terracotta')
for a, b in ((-5, 4), (-5, -4)):                       # cerejeiras em vaso
    B_(a, Y, b, 'barrel[facing=up]'); F(a, Y + 1, b, a, Y + 3, b, 'cherry_log'); [F(a - q, Y + 3 + y, b - q, a + q, Y + 3 + y, b + q, 'cherry_leaves[persistent=true] keep') for y, q in ((0, 1), (1, 1), (2, 0))]
B_(4, Y, 1, 'spruce_slab[type=bottom]'); [B_(a, Y, b, c) for a, b, c in ((-5, 0, 'potted_pink_tulip'), (-5, 1, 'potted_allium'), (-5, -1, 'potted_cornflower'), (2, -5, 'potted_red_tulip'), (1, -5, 'flowering_azalea'), (-1, 5, 'potted_oxeye_daisy'), (2, 5, 'flowering_azalea'), (-2, -5, 'potted_azure_bluet'))]
for a, b, l, p, h, par, tet, fr in ((-19, -10, 8, 6, 4, 'pink_terracotta', 'spruce_planks', -1), (-20, 3, 8, 7, 3, 'light_blue_terracotta', 'dark_oak_planks', -1), (-8, 13, 8, 6, 4, 'white_terracotta', 'oak_planks', -1), (3, 13, 8, 6, 3, 'yellow_terracotta', 'spruce_planks', -1), (11, -9, 7, 7, 4, 'white_terracotta', 'dark_oak_planks', 1), (12, 4, 7, 6, 3, 'pink_terracotta', 'oak_planks', -1), (-8, -20, 8, 6, 3, 'light_blue_terracotta', 'spruce_planks', 1), (3, -20, 8, 6, 4, 'yellow_terracotta', 'dark_oak_planks', 1)): m.casa(a, b, l, p, h, par, tet, frente=fr)
F(-26, -61, -1, -7, -61, 1, 'stone_bricks'); F(7, -61, 0, 26, -61, 1, 'stone_bricks'); F(0, -61, 7, 1, -61, 26, 'stone_bricks'); [m.lampiao(a, b) for a, b in ((-10, -2), (-14, 2), (-20, -2), (-24, 2), (9, 2), (2, 9), (-2, 22))]
livre = lambda x, z: abs(x) < 9 and abs(z) < 9 or (-21 < x < -10 and -12 < z < 12) or (-10 < x < 13 and 12 < abs(z) < 22) or (10 < x < 21 and -11 < z < 12) or abs(z) < 3
m.floresta(livre, 300, 10, 62, 0, 0, ('cherry', 'cherry', 'oak', 'birch', 'cherry', 'spruce')); m.flores(lambda x, z: abs(x) < 7 and abs(z) < 7 or abs(z) < 3, 420, 26, 0, 0)
B_(0, Y + 1, 0, 'light[level=15]'); B_(1, Y + 2, 0, 'light[level=15]'); ep.cenario = m.fim()
# ---- som
ambiente(som); doce(som, .2, 24.5, .046); vupt(som, 0, .02, 200, 900, 6)
for t in (E1_, E2_, E3_): som.sino(t, (1568, 2349), .05, 2.4, 1.4)
arranha(som, E4_ - .02); som.sino(E4_ + .1, (392, 370), .06, 3); doce(som, V, 24.4, .036)
def trem(t, d_, v):
    d = D(d_); env = np.clip(d / .08, 0, 1) * np.clip((d_ - d) / .35, 0, 1); som.por(sum(np.sign(np.sin(2 * np.pi * f * (d - .02 * d ** 2))) for f in (233, 277, 311)) * env * v * .12 + passa(som.g.normal(0, 1, len(d)), 'band', [120, 900]) * env * v * .5, t, 1, .5)
    for i in range(int(d_ / .2)): som.tambor(t + i * .2, .4 * v * 6, 70)
trem(24.72, 1.5, .16); trem(29.72, 1.4, .18); trem(33.92, 2.8, .22)
for a, b in ((24.72, 1.5), (29.72, 1.4), (33.92, 2.8)): vupt(som, a, .10, 300, 5000, b)
alegre(som, 26.4, 29.4, .03, .25, 247); alegre(som, 31.2, 33.7, .035, .25, 262); vupt(som, G, .09, 300, 3500, .55); alegre(som, 39.95, 41.45, .06, .13, 392); [som.do_jogo('mob/enderdragon/wings1', 39.9 + i * .35, .05) for i in range(5)]
arranha(som, 41.52); [som.sino(41.95 + i * .11, (2637,), .014, 20) for i in range(4)]; [som.sino(45.5 + i * .11, (2637,), .014, 20) for i in range(4)]
som.corda(RAIVA, 2.1, [nota(q - 12) for q in (0, 3, 6)], .12, .9, 1500); [som.tambor(RAIVA + .1 + i * .3, .4, 52) for i in range(7)]; som.batida(47.4, 1.0, 42, 1.3)
alegre(som, FUGA, FT, .065, .125, 330, .1); [som.do_jogo(f'step/wood{1 + i % 6}', FUGA + .1 + i * .13, .09) for i in range(56)]; som.do_jogo('random/explode3', FT + .05, .14); som.batida(FT + .05, 1.0, 50, 1); som.do_jogo('liquid/splash', FT + .2, .1) if False else som.do_jogo('random/splash', FT + .2, .12)
doce(som, 57.2, 63.9, .032); som.sino(59.35, (1760,), .04, 6); alegre(som, 64.6, 67.0, .035); [som.sino(67.4 + i * .11, (2637,), .014, 20) for i in range(4)]; som.batida(67.75, .5, 70, .5); som.do_jogo('random/pop', 69.4, .14); som.do_jogo('random/pop', 69.95, .1); alegre(som, 70.9, 76.2, .046)
ep.legendas(); ep.grava('XLIGHT_R=1.38\nXLIGHT_G=1.28\nXLIGHT_B=1.25\nTM_EXPOSURE=1.12\n', eco=.22)
