"""7. TERROR: tem alguém na casa"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
ep = Episodio('casa', sys.argv[1], 87.0, 19); som = ep.som
for f in (('eu', .7, 'e', 0, 3.4), ('juca', 4.8, 'j', 0, 1.62), ('eu', 6.8, 'e', 4.34, 6.15), ('juca', 11.0, 'j', 2.64, 4.4), ('eu', 13.0, 'e', 7.16, 9.22), ('juca', 25.0, 'j', 5.44, 7.95), ('eu', 28.0, 'e', 10.12, 11.82), ('eu', 33.0, 'e', 12.62, 14.45), ('juca', 35.6, 'j', 9.25, 11.15),
          ('juca', 44.2, 'j', 11.94, 15.1), ('eu', 49.6, 'e', 15.5, 19.1), ('eu', 54.0, 'e', 20.24, 23.65), ('eu', 65.75, 'e', 24.45, 25.85), ('juca', 67.7, 'j', 20.32, 21.15), ('eu', 68.8, 'e', 27.62, 28.9), ('juca', 70.5, 'j', 22.9, 24.8), ('juca', 77.0, 'j', 25.72, 29.5), ('eu', 81.4, 'e', 29.85, 32.5)): ep.fala(*f)
ep.fala('juca', 58.1, 'j', 15.62, 19.3, .05, .9); ep.fala('eu', 85.05, 'e', 24.45, 25.6)
X = 1.0; D1, H, RT, CO, BA, CA, FIM_, CR, JA, PE = 9.3, 15.7, 21.0, 31.8, 43.6, 48.3, 65.6, 66.8, 72.9, 76.5     # porta · corredor · retrato · corredor escuro · baú · carregando · apaga · corre · janela · fim
ep.hora = [(0, 18000), (90, 18000)]
# ---- câmera
ep.plano(0, D1, [(0, (X, -58.38, -15.5)), (3.9, (X, -58.38, -11.6)), (D1, (X, -58.38, -11.2))], [(0, (X, -58.0, 0)), (3.9, (X, -58.0, 0)), (4.5, (X - 1.6, -58.5, -9.6)), (6.6, (X - 1.6, -58.5, -9.6)), (7.2, (X - 1.1, -58.75, -10.2)), (8.6, (X - 1.6, -58.5, -9.6)), (D1, (X - 1.6, -58.5, -9.6))], [(0, 62), (4, 56), (4.6, 52), (D1, 46)])
ep.plano(D1, H, [(D1, (X, -58.38, -2.7)), (H, (X, -58.38, -1.7))], [(D1, (X, -58.6, 0)), (10.7, (X, -58.6, 0)), (11.1, (X - .9, -58.5, -.5)), (12.7, (X - .9, -58.5, -.5)), (13.2, (X, -58.6, .6)), (H, (X, -58.6, 1.5))], [(D1, 60), (11.1, 54), (H, 50)])
ep.plano(H, RT, [(H, (X, -58.38, 1.2)), (17.0, (X, -58.38, 2.2)), (17.8, (X, -58.38, 2.2)), (RT, (X, -58.38, 5.2))], [(H, (X, -58.7, 6)), (17.1, (X, -58.7, 7)), (17.3, (X - .3, -58.6, -2.0)) if False else (17.6, (X, -58.7, 7)), (RT, (X, -58.7, 11))], [(H, 62), (RT, 58)])
ep.plano(RT, CO, [(RT, (X + .62, -58.3, 6.5)), (23.1, (X + .55, -58.25, 6.5)), (30.0, (X + .6, -58.25, 6.5)), (CO, (X + .3, -58.2, 6.5))], [(RT, (-.0, -58.15, 6.5)), (24.8, (-.0, -58.15, 6.5)), (25.3, (.4, -58.45, 7.4)), (27.6, (.4, -58.45, 7.4)), (28.2, (.6, -58.6, 9.5)), (29.7, (.6, -58.6, 9.5)), (30.3, (-.0, -58.15, 6.5)), (CO, (-.0, -58.15, 6.5))], [(RT, 78), (23.2, 70), (24.6, 68), (25.3, 66), (29.7, 64), (30.4, 72), (CO, 58)])
ep.plano(CO, BA, [(CO, (X, -58.38, 7.2)), (34.8, (X, -58.38, 8.0)), (BA, (X, -58.38, 8.2))], [(CO, (X, -58.65, 13)), (38.2, (X, -58.6, 13)), (39.2, (X + .9, -58.5, 9.4)), (40.6, (X + .1, -58.55, 1)), (43.0, (X, -58.55, 1)), (BA, (X, -58.55, 1))], [(CO, 60), (35.4, 46), (37.6, 50), (40.4, 56), (42.0, 38), (BA, 32)])
ep.plano(BA, CA, [(BA, (X, -58.38, 13.4)), (CA, (X, -58.38, 14.6))], [(BA, (X, -58.75, 17.5)), (47.0, (X, -58.75, 17.5)), (CA, (X, -59.5, 16.8))], [(BA, 62), (CA, 56)])
ep.plano(CA, FIM_, [(CA, (X, -58.38, 11.6)), (53.5, (X, -58.38, 9.0)), (57.3, (X, -58.38, 7.7)), (FIM_, (X, -58.38, 7.55))], [(CA, (X, -59.15, 9.4)), (49.3, (X, -58.85, 9.1)), (53.5, (X, -58.8, 6.6)), (55.6, (X, -58.6, 5.4)), (57.4, (X, -58.45, 5.2)), (58.2, (X, -58.75, 5.2)), (61.7, (X, -59.3, 5.2)), (64.2, (X, -58.05, 5.2)), (FIM_, (X, -57.95, 5.2))], [(CA, 64), (57.4, 52), (61.6, 50), (64.4, 34), (64.8, 30), (FIM_, 30)])
ep.plano(FIM_, CR, (X, -58.38, 7.5), (X, -57.95, 5.2), 40)
cz = lambda t: linha(t, (CR, -5.0), (72.0, -19.5), (JA, -20.2))
ep.plano(CR, JA, [(CR + i * .305, (X, -58.75, cz(CR + i * .305) - 3.3)) for i in range(21)], [(CR + i * .305, (X, -58.75, cz(CR + i * .305))) for i in range(21)], [(CR, 62), (JA, 54)])
ep.plano(JA, PE, [(JA, (3.95, -58.35, -3.6)), (PE, (3.95, -58.4, -2.3))], (3.95, -58.35, .8), [(JA, 52), (PE, 42)])
ep.plano(PE, 99, [(PE, (X, -58.5, -22.6)), (87, (X, -58.45, -22.3))], [(PE, (X, -58.55, -20.2)), (79.4, (X, -58.5, -20.2)), (81.2, (X + .24, -58.45, -20.2)), (87, (X + .26, -58.4, -20.2))], [(PE, 56), (80.9, 50), (83.9, 46), (84.9, 58), (87, 58)])
ep.mao(-.3, D1, 'segura'); ep.mao(D1, H, 'segura'); ep.mao(H, BA, 'segura'); ep.mao(CA, 64.0, 'carrega'); ep.MAOS = dict(ep.MAOS, carrega=lambda t: ([-58 + 2 * S(t * 5), -8, 4], [-58 + 2 * S(t * 5 + 1), 8, -4]))
ep.ev(.1, 'item bracos mainhand minecraft:torch'); ep.ev(CA, 'item bracos mainhand minecraft:air')
for q in ((2.3, .5, 5), (17.15, 2.4, 4), (24.02, 1.0, 5), (30.6, 1.2, 4), (64.82, 3.0, 3), (84.9, 3.0, 4)): ep.tremor(*q)
# ---- luz da tocha andando com a câmera, que falha na hora errada
def brilho(t):
    if FIM_ - .02 <= t < CR or t >= 85.75: return 0
    if t >= CR: return 9
    b = 13 if t < CA else 8
    for a, z, n in ((23.2, 23.32, 5), (23.42, 24.0, 1), (30.2, 30.3, 6), (41.0, 41.1, 5), (41.55, 41.62, 4), (54.6, 54.7, 5), (57.9, 58.0, 4), (62.5, 62.6, 5), (65.3, 65.4, 3), (65.45, FIM_, 2)):
        if a <= t < z: return n
    return b
ant = None
for k in range(ep.N):
    t = k / QPS; c = ep.camera(t, k)[0]; q = (math.floor(c[0]), -59, math.floor(c[2]), brilho(t))
    if q != ant:
        if ant and ant[:3] != q[:3]: ep.ev(t, 'bloco %d %d %d air' % ant[:3])
        ep.ev(t, f'bloco {q[0]} -59 {q[2]} ' + (f'light[level={q[3]}]' if q[3] else 'air')); ant = q
# ---- o Juca
ju = ep.ator('juca', bonecos.juca_novo(ep.saida, RAIZ / 'cenas/poderes/juca-skin.png'), fase=.6); ju.visual['luz'] = 9; ju.vivo = [(0, D1), (D1, 41.0), (BA, CA), (CR, JA), (PE, 99)]
ju.onde = [(0, (X - .85, 0, -13.6)), (3.9, (X - 1.5, 0, -9.7)), (D1 - .01, (X - 1.5, 0, -9.7)), (D1, (X - 1.0, 0, -.9)), (H - .01, (X - 1.0, 0, -.9)), (H, (X, 0, 3.6)), (17.0, (X, 0, 4.8)), (17.8, (X, 0, 4.9)), (RT - .01, (X, 0, 8.6)), (RT, (.45, 0, 8.3)), (CO - .01, (.45, 0, 8.3)), (CO, (X, 0, 12.2)), (41, (X, 0, 12.4)), (BA - .01, (X, 0, 12.4)), (BA, (X, 0, 18.3)), (CA - .01, (X, 0, 18.3)), *[(CR + i * .305, (X - .6, 0, cz(CR + i * .305) + .12 * S(i * 1.3))) for i in range(20)], (PE, (X, 0, -20.2)), (99, (X, 0, -20.2))]
ju.giro = [(0, 0), (3.6, 0), (4.4, 152), (D1 - .01, 152), (D1, 20), (10.6, 20), (11.0, 150), (12.8, 150), (13.4, 60), (H - .01, 60), (H, 0), (17.1, 0), (17.35, 180), (18.2, 180), (18.7, 0), (RT - .01, 0), (RT, 200), (28.6, 200), (29.0, 360), (CO - .01, 360), (CO, 180), (41, 180), (BA, 180), (CR - .01, 180), (CR, 180), (72.1, 180), (72.5, 340), (JA - .01, 340), (PE, 180), (84.1, 180), (84.95, 20), (99, 20)]
ju.olha = [(0, (0, 0)), (4.8, (4, 0)), (7.2, (24, 20)), (8.4, (0, 0)), (D1, (0, 0)), (10.0, (-4, -20)), (11.0, (0, 0)), (H, (0, 0)), (RT, (-8, -46)), (24.9, (-8, -46)), (25.2, (0, -10)), (26.6, (-6, -48)), (28.2, (0, 0)), (CO, (0, 0)), (BA, (10, 0)), (47.2, (24, 0)), (CR, (0, 0)), (PE, (6, 0)), (77, (0, 0)), (81.6, (0, 0)), (84, (0, 0))]
ju.inclina = [(0, 0), (4.8, 5), (6.6, -4), (11.0, 8), (25, -6), (35.6, 9), (BA, 0), (77, -7), (79, 8), (81, 0)]
GESTOS.update(agarra=lambda t: ([-70 + 3 * S(t * 37), -30, 0], [-70 + 3 * S(t * 33), 34, 0]))
ju.gestos = [(0, 7.6, 'agarra'), (7.8, D1, 'costas'), (D1, 10.9, 'agarra'), (11.0, H, 'treme'), (H, 17.1, 'agarra'), (17.15, 19.0, 'treme'), (RT, 24.9, 'agarra'), (25.0, 27.6, 'aponta'), (28.2, CO, 'treme'), (CO, 35.4, 'solto'), (35.6, 37.6, 'acena'), (BA, 46.0, 'comemora'), (46.2, CA, 'aponta'), (CR, 71.9, 'corre'), (72.1, JA, 'cabecao'), (PE, 77.0, 'joelhos'), (77.2, 79.4, 'ombros'), (79.6, 80.9, 'acena'), (84.95, 99, 'cai')]
GESTOS.update(cabecao=lambda t: ([-150, -14, 0], [-150, 14, 0]), joelhos=lambda t: ([-34 + 3 * S(t * 9), 0, 4], [-34 + 3 * S(t * 9), 0, -4]))
ju.espanto = [(0, .3), (4.4, .7), (9.9, .7), (10.0, 1), (12.9, .6), (H, .5), (17.15, 1), (19, .5), (24.0, .5), (24.1, 1), (30, 1), (35.6, .2), (BA, .1), (CR, 1), (JA, .6), (77, .3), (81.3, .3), (82, .9), (99, 1)]; ju.triste = [(0, .7), (BA - .01, .7), (BA, 0), (CR, .2), (70.4, 1), (JA, 1), (PE, .4), (99, .4)]; ju.folego = [(0, 1.8), (17, 2.4), (BA, 1), (CR, 3), (99, 3)]; ju.pulos = [(44.1, 45.6, .10, 5), (84.9, 85.2, .15, 1)]; ju.feliz = [(45.7, 46.3)]
eu = ep.ator('eu', bonecos.voce_novo(ep.saida, RAIZ / 'cenas/voce/skin.png'), fase=.3); eu.visual['luz'] = 9; eu.vivo = [(CR, JA)]; eu.onde = [(CR + i * .305, (X + .6, 0, cz(CR + i * .305) + .12 * S(i * 1.7 + 1))) for i in range(21)]; eu.giro = [(CR, 180), (72.1, 180), (72.5, 20), (JA, 20)]; eu.gestos = [(CR, 71.9, 'corre')]; eu.espanto = [(0, 1)]; eu.folego = [(0, 3)]
for q in (('excl', 10.0, 10.9), ('excl', 24.1, 25.6), ('excl', 72.3, 72.9)): ep.simbolo('juca', *q)
# ---- o vulto
vu = ep.ator('vulto', bonecos.vulto(ep.saida), fase=.9); vu.visual['luz'] = 0; vu.vivo = [(41.05, 42.05), (CA, FIM_ + .1), (JA, PE), (79.3, 99)]; vu.sem_piscar = [(0, 99)]
passo = lambda t: linha(t, (CA, 8.9), (53.5, 6.3), (57.3, 5.05), (99, 5.05))
vu.onde = [(41, (X, 0, 1.6)), (CA - .01, (X, 0, 1.6))] + [(CA + i * .45, (X, 0, passo(CA + i * .45))) for i in range(22)] + [(FIM_ + .2, (X, 0, 5.05)), (JA, (3.95, 0, 1.0)), (PE - .01, (3.95, 0, 1.0)), (79.3, (X + .92, -2.2, -18.6)), (81.2, (X + .86, 0, -18.7)), (99, (X + .74, 0, -18.95))]
vu.giro = [(0, 0), (42.2, 0), (CA - .01, 180), (CA, 180), (64.25, 180), (JA - .01, 180), (JA, 180), (99, 180)]
vu.olha = [(0, (0, 0)), (55.5, (0, 0)), (57.6, (0, 0)), (60.0, (0, 14)), (61, (0, 14)), (64.0, (0, 14)), (64.75, (0, 180)), (FIM_, (0, 180)), (JA - .01, (0, 0)), (JA, (4, 0)), (99, (6, 0))]
vu.inclina = [(0, 0), (58.6, 0), (60.2, -22), (63.8, -22), (64.7, 0), (JA, 0), (74.8, 10), (PE, 10), (81, 0), (83, 14), (99, 14)]
GESTOS.update(leva=lambda t: ([40, 0, 6], [40, 0, -6]), come=lambda t: ([-112 - 14 * abs(S(t * 8)), -26, 0], [-10, 0, -6]), oi=lambda t: ([-112, -26, 0], [-150, 0, 16 * S(t * 11)]), devolve=lambda t: ([-78, -8, 0], [-10, 0, -6]))
vu.gestos = [(CA, FIM_, 'leva'), (JA, 74.7, 'come'), (74.8, PE, 'oi'), (81.0, 99, 'devolve')]; vu.andar = True
def olhos(t, k, r):
    a = 1 if 41 < t < 42.3 else (suave(t, 64.72, 64.86) if t < JA else 1); r['pecas'] = {n: E(max(.02, a) * (1.25 if 64.8 < t < 65.7 else 1)) if a > .03 else NADA for n in ('olD', 'olE')}; r['pecas']['riso'] = E(1, sx=suave(t, 82.4, 83.6)) if t > 82.4 else (E(1, sx=.8) if 74.8 < t < PE else NADA); r['respira'] = 0
vu.extra = olhos; ep.ev(JA - .1, 'item vulto mainhand minecraft:bread')
# ---- baú e retrato
BV = bonecos.bau(ep.saida); BV['luz'] = 6
def bau(t, k):
    if BA <= t < CA: return parado((X, -60, 17.0), 180, dict(fundo=E(1), tampa=E(1), trava=E(1)))
    if CA <= t < CR: z = ep.camera(t, k)[0][2]; v = vetor(t, vu.onde); return parado((X, -59.55 + .02 * S(t * 7), (z - .75 + v[2] + .1) / 2 - .05), 0, dict(fundo=E(1), tampa=E(1), trava=E(1)))
    return None
ep.objeto('bau', BV, bau)
RV = bonecos.retrato_medo(ep.saida); RV['luz'] = 8; ep.objeto('retrato', RV, lambda t, k: parado((.06, -58.15, 6.5), 270, dict(tab=E(1, rz=-3 if t < 24 else 4), tac=E(1), fa=E(1) if t < 23.7 else NADA, fb=E(1) if 23.7 <= t < 29.0 else NADA, fc=E(1) if t >= 29.0 else NADA)) if H <= t < BA else None)
# ---- efeitos
porta = lambda t, o: ep.ev(t, *[f'bloco {x} {y} 0 dark_oak_door[facing=south,half={h},hinge={g},open={"true" if o else "false"}]' for x, g in ((0, 'right'), (1, 'left')) for y, h in ((-60, 'lower'), (-59, 'upper'))]); porta(10.0, 1); porta(17.12, 0); porta(CR - .4, 1)
RAIOS = (2.3, 14.95, 40.75, 58.0, 71.9, 82.6)
ep.camadas = dict(cor='eq=gamma=1.5:saturation=.95:contrast=1.04', clarao=[[r, .04, .3, .34] for r in RAIOS], preto=[FIM_, CR], linhas=[[10.0, 10.5], [64.84, 65.4], [84.95, 85.7]])
for i in range(40): ep.ev(H + i * .7, f'particula ash {X + ep.r.uniform(-.8, .8):.2f} -57.4 {ep.r.uniform(2, 11):.2f} 0 0 0') if H + i * .7 < BA else None
for i in range(24): ep.ev(79.4 + i * .1, f'particula smoke {X + .5 + ep.r.uniform(-.4, .4):.2f} {ep.r.uniform(-59.9, -58):.2f} -18.6 0 .02 0')
# ---- cenário
m = Mundo(66, 18000); m.P[2] = 'weather thunder 1000000'; F, B_ = m.F, m.B; m.volta(1, -8); F(-20, -60, -30, 22, -42, 28, 'air'); F(-20, -61, -30, 22, -61, 28, 'grass_block')
F(-4, -61, 0, 6, -61, 21, 'dark_oak_planks'); F(-4, -60, 0, 6, -55, 21, 'dark_oak_planks hollow'); F(-3, -60, 1, 5, -56, 20, 'air'); F(-4, -60, 0, 6, -60, 0, 'mossy_cobblestone'); [F(x, -60, z, x, -55, z, 'stripped_dark_oak_log') for x in (-4, 6) for z in (0, 10, 21)]
F(-1, -60, 1, -1, -56, 12, 'spruce_planks'); F(2, -60, 1, 2, -56, 12, 'spruce_planks'); F(-3, -60, 12, -1, -56, 12, 'spruce_planks'); F(2, -60, 12, 5, -56, 12, 'spruce_planks'); F(-1, -57, 1, 2, -57, 12, 'dark_oak_planks'); F(0, -60, 1, 1, -58, 12, 'air')
for z in (3, 8, 11): F(0, -58, z, 1, -58, z, 'stripped_spruce_log[axis=x]') if False else B_(0, -58, z, 'cobweb'); 
B_(0, -58, 3, 'air'); B_(1, -58, 10, 'cobweb'); B_(0, -58, 11, 'air'); F(0, -60, 1, 1, -60, 12, 'gray_carpet'); [B_(1, -60, z, 'air') for z in (4, 9)]; B_(0, -60, 7, 'air')
F(0, -60, 0, 1, -59, 0, 'air'); [B_(x, -60, 0, f'dark_oak_door[facing=south,half=lower,hinge={g}]') for x, g in ((0, 'right'), (1, 'left'))]; [B_(x, -59, 0, f'dark_oak_door[facing=south,half=upper,hinge={g}]') for x, g in ((0, 'right'), (1, 'left'))]
F(3, -59, 0, 4, -58, 0, 'air'); B_(5, -59, 1, 'light[level=5]'); B_(4, -57, 2, 'light[level=6]'); F(3, -60, 3, 5, -57, 3, 'bookshelf'); B_(4, -58, 3, 'cobweb'); [B_(-2, y, 0, 'glass') for y in (-59, -58)]; [B_(x, -58, -1, 'soul_wall_torch[facing=north]') for x in (-1, 2)]
for i in range(6): F(-5, -55 + i, -1 + i, 7, -55 + i, 22 - i, 'dark_oak_planks') if i % 2 == 0 else F(-5, -55 + i, -1 + i, 7, -55 + i, 22 - i, 'spruce_planks')
# a sala do baú
F(-3, -60, 13, 5, -60, 20, 'red_carpet'); [B_(x, -60, 20, 'bookshelf') for x in range(-3, 6)]; [B_(x, -59, 20, 'bookshelf') for x in (-3, -2, 4, 5, 0)]; B_(-1, -59, 20, 'skeleton_skull[rotation=8]'); B_(3, -59, 20, 'candle[candles=3,lit=true]'); B_(-3, -60, 16, 'cauldron'); B_(5, -60, 15, 'dark_oak_stairs[facing=east]'); [B_(x, y, z, 'cobweb') for x, y, z in ((-3, -57, 13), (5, -57, 20), (4, -56, 14), (-2, -56, 19), (-3, -56, 20))]; B_(1, -57, 16, 'soul_lantern[hanging=true]'); B_(1, -56, 16, 'dark_oak_fence'); [B_(x, -58, 20, 'candle[candles=1,lit=true]') for x in (5,)]
# estrada, cerca, árvores mortas e lápides
F(0, -61, -29, 1, -61, -1, 'coarse_dirt'); r = m.r; [B_(r.randint(0, 1), -61, z, 'gravel') for z in range(-29, 0, 2)]; [B_(x, -60, z, 'dark_oak_fence') for z in range(-26, -2) for x in (-3, 4) if r.random() < .72]
for x, z in ((-6, -6), (-8, -12), (8, -8), (7, -15), (-7, -19), (9, -21)):
    h = r.randint(4, 7); F(x, -60, z, x, -60 + h, z, 'dark_oak_log'); [F(x + a * 1, -60 + h - 1 - j, z, x + a * 2, -60 + h - 1 - j, z, 'dark_oak_wood[axis=x]') for j, a in ((0, 1), (1, -1), (2, 1))]; B_(x, -60 + h - 2, z + 1, 'dark_oak_wood[axis=z]')
for x, z in ((-6, -3), (-8, -3), (7, -3), (9, -4), (-5, -10), (6, -11)): B_(x, -60, z, 'stone_brick_wall'); B_(x, -59, z, 'stone_brick_slab'); B_(x, -61, z - 1, 'coarse_dirt')
[B_(x, -60, z, b) for x, z, b in ((-2, -2, 'jack_o_lantern[facing=north]'), (3, -2, 'carved_pumpkin[facing=north]'), (-5, -15, 'jack_o_lantern[facing=south]'), (5, -24, 'jack_o_lantern[facing=west]'))]; B_(5, -60, -14, 'soul_lantern'); B_(-4, -60, -8, 'soul_lantern'); B_(3, -60, -19, 'light[level=5]'); B_(-1, -60, -22, 'light[level=5]')
livre = lambda x, z: -11 < x < 13 and -31 < z < 26
m.floresta(livre, 330, 13, 60, 1, -6, ('dark_oak', 'spruce', 'dark_oak', 'pine')); m.flores(lambda x, z: x in (0, 1) or z > -1, 260, 15, 1, -15)
[B_(1, -59, z, 'air') for z in range(1, 12)]
ep.cenario = m.fim()
# ---- som
def grave(a, b, v, f=38): d = D(b - a); som.por(pontas((np.sin(2 * np.pi * f * d) + .6 * np.sin(2 * np.pi * f * 1.5 * d + np.sin(d * .7) * 2)) * v * (.7 + .3 * np.sin(d * 1.3)), .5), a, 1, .6)
def coracao(a, b, passo_=.9, v=.5):
    for t in np.arange(a, b, passo_): som.tambor(t, v, 48); som.tambor(t + .19, v * .7, 44)
chuva = passa(som.g.normal(0, 1, len(som.n)), 'band', [900, 5200]); dentro = som.curva((0, 1), (H - .1, 1), (H + .3, .28), (FIM_, .28), (CR - .05, 1), (87, 1)); som.seco += chuva * .006 * dentro
for a, b in ((0, H), (H, RT), (RT, CO), (CO, BA), (BA, FIM_), (CR, 86)): grave(a, b, .022)
for r_ in RAIOS: som.do_jogo('ambient/weather/thunder' + str(1 + int(r_) % 3), r_ + .1, .12)
som.do_jogo('ambient/cave/cave4', .2, .05); som.do_jogo('block/wooden_door/open1', 10.0, .2, .6); som.do_jogo('random/door_open', 10.05, .1, .6); som.do_jogo('ambient/nether/soulsand_valley/whisper2', 13.2, .03)
[som.do_jogo(f'step/wood{1 + i % 6}', H + .2 + i * .62, .10) for i in range(8)]; som.do_jogo('random/door_close', 17.13, .34); som.batida(17.14, 1.2, 40, 1.8); som.do_jogo('mob/bat/idle2', 19.4, .03); som.do_jogo('ambient/cave/cave13', 18.2, .05)
som.do_jogo('random/fizz', 23.4, .05); som.corda(24.0, 1.6, [nota(q) for q in (12, 13, 18)], .14, .04, 3200); som.batida(24.02, 1.0, 46, 1.6); coracao(24.8, 31.6, .85, .4); som.corda(30.3, 1.6, [nota(q) for q in (13, 14, 19, 20)], .17, .04, 3800); som.batida(30.35, 1.2, 42, 1.8)
for i, t in enumerate((31.9, 32.5, 34.9, 37.7, 38.6, 39.6)): som.do_jogo('mob/warden/sniff_' + str(1 + i % 4), t, .06, 1, .2)
coracao(37.6, 43.4, .72, .5); som.corda(40.6, .6, [nota(q) for q in (-12, -11)], .10, .3, 800); som.sino(41.05, (2093, 2217), .06, 3, 1.6); som.do_jogo('ambient/nether/soulsand_valley/voices3', 41.0, .06); som.do_jogo('mob/endermen/portal', 42.05, .05)
alegre(som, BA + .1, 47.8, .03, .25, 247); som.do_jogo('dig/wood1', 48.2, .14)
[som.do_jogo(f'step/wood{1 + i % 6}', CA + .3 + i * .55, .09) for i in range(16)]; [som.do_jogo(f'mob/warden/step_{1 + i % 4}', CA + .5 + i * 1.1, .10) for i in range(8)]; som.do_jogo('ambient/cave/cave7', 53.2, .05); coracao(55.0, 57.8, .9, .45); coracao(61.6, 64.6, .5, .65); som.corda(61.7, 3.0, [nota(q - 12) for q in (0, 1, 6, 7)], .12, 2.6, 1600)
som.do_jogo('mob/endermen/scream2', 64.82, .22); som.corda(64.82, .8, [nota(q) for q in (13, 14, 19, 20, 25)], .28, .02, 5000); som.batida(64.84, 1.6, 38, 1.6); som.do_jogo('random/fizz', FIM_, .1); som.batida(66.45, .8, 50, .6)
alegre(som, CR, 72.0, .055, .13, 220); [som.do_jogo(f'step/gravel{1 + i % 4}', CR + i * .17, .10) for i in range(31)]; arranha(som, 72.1)
[som.do_jogo(f'random/eat{1 + i % 3}', JA + .15 + i * .33, .14) for i in range(6)]; som.do_jogo('random/burp', 75.5, .16); alegre(som, JA, PE - .1, .03, .25, 185)
alegre(som, PE + .1, 80.8, .035, .25, 220); som.corda(79.6, 5.2, [nota(q - 12) for q in (0, 1, 6)], .10, 3.0, 1400); coracao(81.2, 84.8, .62, .55); som.corda(84.95, .75, [nota(q) for q in (13, 14, 19, 20, 25)], .26, .02, 5000); som.batida(84.95, 1.5, 38, 1.2); som.do_jogo('random/burp', 86.2, .14)
ep.camadas['preto2'] = [85.75, 87.1]
ep.legendas({'Perai...': 'Peraí...'}); ep.grava('XLIGHT_R=0.95\nXLIGHT_G=1.05\nXLIGHT_B=1.35\nTM_EXPOSURE=1.30\nCAVE_LIGHTING=120\n', eco=.34)
