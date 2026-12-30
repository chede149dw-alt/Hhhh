"""ELA NÃO SABE NADAR · mini-episódio de 30 s para provar o movimento brilhante: praia, mergulho e fundo do mar. Tudo dentro do Minecraft."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
DUR = 30.6; ep = Episodio('praia', sys.argv[1], DUR, 41); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('mel', .35, 'm', 0, 2.95), ('mel', 4.05, 'm', 4.22, 7.4), ('eu', 7.55, 'e', 0, 1.95), ('eu', 10.3, 'e', 3.1, 4.65), ('mel', 12.1, 'm', 8.2, 11.45), ('mel', 17.1, 'm', 12.4, 14.95), ('mel', 19.9, 'm', 15.88, 18.05), ('eu', 22.3, 'e', 5.75, 8.85), ('mel', 25.75, 'm', 18.45, 19.6), ('mel', 27.35, 'm', 20.25, 23.15)]
for f in FALAS: ep.fala(*f, .13, .10)
RECUA, SOBE_, MAO_, PULA, CORTE, GIRA, VIRA, FUGA = 3.15, 9.35, 10.35, 15.35, 15.85, 21.0, 24.95, 26.55
ep.hora = [(0, 5300), (99, 5300)]; X = .5; FX, FY, FZ = .5, -56.0, -80.0          # centro da cena do fundo do mar (altura do olho)
H = lambda x, y, z: (x, y - 60, z); U = lambda x, y, z: (FX + x, FY + y, FZ + z)
# ---------------- câmera: um corte só, escondido no mergulho
OLHO = H(X, 1.62, 2.35)
ep.plano(0, CORTE, [(0, OLHO), (3.1, OLHO), (4.2, H(X, 1.62, 3.4)), (MAO_, H(X, 1.62, 3.4)), (12, H(X, 1.60, 3.7)), (PULA, H(X, 1.60, 3.7)), (CORTE, H(X, .55, 5.6))],
         [(0, H(X, 1.38, 4.4)), (3.0, H(X, 1.38, 4.4)), (3.35, H(X, 1.0, 5.4)), (3.9, H(X, 1.2, 5.7)), (7.15, H(X, 1.2, 5.7)), (7.5, H(X + .05, -.02, 5.7)), (9.15, H(X - .05, -.06, 5.7)), (SOBE_ + .22, H(X, 1.52, 5.6)), (SOBE_ + .4, H(X, 1.32, 5.6)), (11.6, H(X, 1.25, 5.6)), (15.1, H(X, 1.22, 5.6)), (PULA + .2, H(X, .9, 7)), (CORTE, H(X, -.6, 7.4))],
         [(0, 72), (2.9, 66), (3.4, 84), (5, 76), (7.1, 72), (7.6, 62), (9.1, 56), (9.6, 74), (12, 70), (15, 58), (CORTE, 92)], .7)
B0 = U(0, 0, 0)
ep.plano(CORTE, 99, [(CORTE, U(0, .7, -.3)), (16.9, B0), (22, B0), (FUGA, B0), (99, U(0, 0, .12))],
         [(CORTE, U(0, -.6, 3)), (16.6, U(0, -.30, 2.1)), (17.7, U(0, -.28, 2.1)), (18.15, U(3.2, .35, 4.6)), (18.9, U(2.2, .8, 6)), (19.55, U(-2.6, .5, 6)), (19.95, U(0, -.28, 2.2)), (22.2, U(0, -.26, 2.3)), (22.75, U(0, .52, 3.2)), (24.9, U(0, .52, 3.2)), (FUGA, U(0, .45, 3.4)), (27.0, U(.10, -.24, 1.7)), (99, U(.05, -.20, 1.7))],
         [(CORTE, 96), (16.8, 74), (17.7, 72), (18.3, 82), (19.6, 82), (20, 72), (22, 70), (22.8, 88), (24.9, 86), (25.4, 92), (FUGA, 88), (27.1, 70), (30.4, 58), (99, 58)], .8)
for q in ((3.72, 1.0, 7), (4.1, 1.1, 5), (PULA + .35, 2.2, 5), (CORTE, 2.0, 5), (22.0, .7, 2), (25.75, 1.6, 6)): ep.tremor(*q)
# ---------------- a Mel
GESTOS.update(cruza_=lambda t: ([-66, -31, 0], [-54, 33, 0]), abre_=lambda t: ([-14, 0, 78], [-14, 0, -78]), pavor=lambda t: ([-152 + 16 * S(t * 23), 0, -26], [-152 + 16 * S(t * 23 + 2), 0, 26]), junto=lambda t: ([-48, -30, 0], [-48, 30, 0]), da_mao=lambda t: ([-80 + 2 * S(t * 3), -10, 0], [-14, 0, -10]), boia=lambda t: ([-20 + 8 * S(t * 2.4), 0, 58 + 9 * S(t * 2.4)], [-20 + 8 * S(t * 2.4 + .6), 0, -58 - 9 * S(t * 2.4 + .6)]), uau=lambda t: ([-122, -20, 0], [-122, 20, 0]), viva_=lambda t: ([-158, 0, -26 + 5 * S(t * 8)], [-158, 0, 26 - 5 * S(t * 8)]), aponta_se=lambda t: ([-70, -52, 0], [-6, 0, 44]), rosto_=lambda t: ([-126, -30, 0], [-126, 30, 0]), mergulha=lambda t: ([-176, 0, -4], [-176, 0, 4]))
MV = bonecos.moca(SA, praiana(RAIZ / 'cenas/moca/skin.png', SA / 'mel_praia.png', True, '#8a55d6', '#7040b8', '#ffd84a', '#d9b7a2')); MV['luz'] = 15; mel = brilho(ep, 'mel', MV)
mel.onde = [(0, (X, 0, 4.4)), (RECUA, (X, 0, 4.4)), (RECUA + .28, (X, 0, 5.0)), (RECUA + .56, (X, -.5, 5.75)), (PULA - .1, (X, -.5, 5.75)), (PULA + .22, (X, .5, 6.8)), (PULA + .48, (X, -1.4, 8.0)), (CORTE - .01, (X, -1.4, 8.0)), (CORTE, (FX, 2.45, FZ + 2.3)), (16.8, (FX, 2.20, FZ + 2.05)), (18.0, (FX, 2.20, FZ + 2.05)), (19.8, (FX, 2.22, FZ + 2.15)), (22, (FX, 2.22, FZ + 2.2)), (VIRA + .9, (FX, 2.22, FZ + 2.2)), (FUGA, (FX, 2.30, FZ + 2.0)), (FUGA + .5, (FX + .12, 2.22, FZ + 1.62)), (99, (FX + .10, 2.24, FZ + 1.62))]
mel.giro = [(0, 180), (PULA - .12, 180), (PULA + .1, 60), (PULA + .25, 0), (CORTE - .01, 0), (CORTE, 180), (18.0, 180), (18.3, 235), (19.0, 235), (19.3, 130), (19.6, 130), (19.9, 180), (GIRA, 180), (GIRA + .7, 540), (VIRA, 540), (VIRA + .26, 365), (25.65, 365), (25.9, 535), (26.4, 540), (99, 540)]
mel.olha = [(0, (0, 0)), (3.1, (0, 0)), (3.7, (24, 0)), (4.0, (26, 8)), (4.3, (-6, 0)), (7.0, (0, 0)), (7.6, (30, 0)), (9.2, (22, 0)), (9.55, (4, -26)), (11.8, (4, -22)), (12.2, (4, 0)), (15.1, (8, 0)), (CORTE, (0, 0)), (16.9, (0, 0)), (17.7, (-14, 0)), (19.6, (-10, 0)), (20, (0, 0)), (22.6, (0, 0)), (23.6, (2, 14)), (24.8, (0, 26)), (25.3, (-16, 0)), (26, (0, 0)), (27.4, (12, -10)), (28.8, (4, 0)), (99, (4, 0))]
mel.inclina = [(0, -5), (2, 6), (3.2, 0), (9.6, 9), (12, 7), (15, -6), (17, 6), (20, -6), (21.8, 8), (23, 0), (27.2, 10), (28.8, -8), (99, -8)]
mel.gestos = [(-1, 3.0, 'cruza_'), (3.4, 3.95, 'abre_'), (4.05, 7.1, 'pavor'), (9.4, 11.9, 'costas'), (12.0, 13.7, 'junto'), (13.75, 15.2, 'da_mao'), (PULA - .1, CORTE - .02, 'mergulha'), (CORTE, 17.0, 'rosto_'), (17.1, 19.6, 'uau'), (19.9, 20.95, 'aponta_se'), (GIRA + .1, 22.3, 'viva_'), (22.4, 24.9, 'boia'), (24.95, 25.6, 'boia'), (25.7, 26.5, 'pavor'), (26.7, 28.4, 'junto'), (28.5, 99, 'costas')]
mel.cor = [(0, .55), (3, .3), (4, 0), (7.4, .1), (9.5, .95), (12, 1), (15.2, 1), (CORTE, .35), (19.8, .3), (22, .5), (25, 0), (26.6, .4), (27.4, 1), (99, 1)]; mel.feliz = [(1.18, 1.5), (4.2, 5.0), (9.75, 10.5), (12.9, 13.5), (CORTE, 16.75), (GIRA + .2, 22.2), (25.95, 26.5), (29.6, 99)]; mel.sem_piscar = [(17.0, 18.4), (25.0, 25.9)]
mel.pulos = [(.36, .62, .10, 1), (2.42, 2.68, .10, 1), (4.05, 6.9, .16, 8)]; mel.folego = [(0, 1.2), (4, 3), (9, 1), (17, .8), (25.6, 3), (28, 1.2)]
def mel_extra(t, k, r):
    if t >= CORTE: r['p'][1] += .055 * S(t * 1.8); r['tomba'] = [7 * S(t * 1.25) - 4, 0, 4 * S(t * .95), 0, 0, 0]; r['pernas'] = [18 * S(t * 3.6), -18 * S(t * 3.6)]
    elif PULA < t: r['tomba'] = [-60 * suave(t, PULA + .15, PULA + .45), 0, 0, 0, 0, 0]; r['pernas'] = [24, -24]
    elif 4.05 < t < 7.1: r['pernas'] = [26 * S(t * 19), -26 * S(t * 19)]
mel.extra = mel_extra
for q in (('veia', .5, 2.9), ('excl', 3.75, 4.6), ('gota', 7.6, 9.2), ('gota', 9.6, 11.6), ('cora', 14.0, 15.2, .31, 1.98, .28), ('excl', 25.35, 26.4), ('cora', 28.9, 30.6, .30, 2.02, .20)): icone(ep, 'mel', *q)
# aquário na cabeça: capacete de mergulho
vi = bonecos.item_solto(SA, 'aquario', 'minecraft:glass'); vi['apagado'] = True
def aquario(t, k):
    if t < CORTE: return None
    a = mel.quadro(ep, t, k); g = math.radians(a['giro']); tx, tz = math.radians(a['tomba'][0]), math.radians(a['tomba'][2]); h = 1.74; fr = h * math.sin(-tx) * -1; la = h * math.sin(tz)
    return parado((a['p'][0] + math.sin(g) * fr * -1 + math.cos(g) * la, a['p'][1] + h * math.cos(tx), a['p'][2] + math.cos(g) * fr + math.sin(g) * la), 0, dict(g0=peca_em(0, 0, 0, 1.36, 1.36, 1.36, 0, a['giro'], 0)))
ep.objeto('aquario', vi, aquario)
# ---------------- o Cleber GIGANTE
CV = dict(bonecos.cleber(SA)); CV['pecas'] = [dict(x, tam=[.02] * 3) if x['nome'] in ('balde', 'aro', 'agua', 'alcD', 'alcE') else dict(x) for x in CV['pecas']]; CV['tamanho'] = 5.2; CV['luz'] = 13
def cle(t, k):
    if not 21.4 < t: return None
    u = encaixa((t - 21.9) * .42, 6, 5) if t > 21.9 else 0; foge = suave(t, 26.2, 27.2); return parado((FX + .25 * S(t * .8) * (1 - foge) - 1.5 * foge, FY - 9.0 + 6.1 * u + .10 * S(t * 1.5) - 1.2 * foge, FZ + 5.3 + 1.4 * foge), 180 + 8 * S(t * .8) - 12 * foge, dict(peixe=E(1, rz=4 * S(t * 1.2)), nD=E(1, rz=30 * S(t * 5)), nE=E(1, rz=-30 * S(t * 5)), sD=E(1, rz=24), sE=E(1, rz=-24), oD=E(1), oE=E(1)))
ep.objeto('cleber', CV, cle)
# ---------------- quem filma
BR = dict(aponta=lambda t: ([-74 + 5 * abs(S(t * 5)), -26, 0], [-20, 0, -6]), mao=lambda t: ([-76 + 2 * S(t * 3), -24, 0], [-20, 0, -6]), dois=lambda t: ([-88 + 6 * S(t * 7), 6, 10], [-88 + 6 * S(t * 7 + 1), -6, -10]), nada=lambda t: ([-64 + 20 * S(t * 2.6), 0, 22 + 16 * S(t * 2.6)], [-64 + 20 * S(t * 2.6), 0, -22 - 16 * S(t * 2.6)]), aponta_a=lambda t: ([-92 + 4 * S(t * 6), -20, 0], [-20, 0, -6]))
quem_filma(ep, praiana(RAIZ / 'cenas/voce/skin.png', SA / 'shed_praia.png', False, '#26232f', '#e2403a', '#ffffff', '#f6cfb4'), BR, [(3.7, 4.5, 'dois'), (7.6, 9.2, 'aponta'), (MAO_, 15.2, 'mao'), (CORTE, 17.2, 'nada'), (18.1, 19.7, 'nada'), (22.8, 24.9, 'aponta_a'), (25.7, 26.6, 'dois')], lambda t: ((4 * S(t * 1.2), -4 * S(t * 1.2), 0) if t < CORTE else (-30 + 16 * S(t * 2.8), -30 - 16 * S(t * 2.8), .1)))
# ---------------- gente na praia (sem boca, olhando a vida)
SKN = RAIZ / 'cenas/elementos/skins'
def figura(nome, sk, p, g, bra, per=(0, 0), cab=(0, 0, 0), mexe=lambda t: 0):
    v = bonecos.gente(SA, SKN / sk, nome); v['luz'] = 14; ep.objeto(nome, v, lambda t, k: None if t >= CORTE else dict(p=[p[0], -60 + p[1] + .03 * abs(S(t * 3 + p[0])), p[2]], giro=g, cabeca=[cab[0] + 4 * S(t * 1.3 + p[0]), cab[1] + 6 * S(t * .8 + p[2]), cab[2]], direito=[bra[0] + mexe(t), 0, bra[1]], esquerdo=[bra[0] - mexe(t), 0, -bra[1]], pernas=list(per), brilho=0, pecas={}, respira=ar(t / 3)))
ROUPA = dict(rei_praia=(False, '#7a3fb0', '#f0b429', '#ffffff'), agente=(False, '#2a2a30', '#2f8fd8', '#ffffff'), teo=(False, '#f28a2a', '#2f9e6a', '#fff2b8'), juca_p=(False, '#f4f4f4', '#1f9a5a', '#d8ffe4', '#eac3ae'), deco=(False, '#e8463c', '#2b6cd4', '#ffffff'), soldado=(False, '#5b7a3a', '#c79a4a', '#fff2cf'), comandante=(True, '#2f7fd8', '#2563b0', '#ffffff'), nina=(True, '#19a974', '#12865b', '#ffe066'))
def turma(nome, sk, onde, g, bra=(-8, 5), per=(0, 0), cab=(0, 0, 0), mexe=lambda t: 0, anda=0):
    """gente de fundo com as skins do filme; onde e g podem mudar com o tempo"""
    v = bonecos.gente(SA, praiana(SKN / sk, SA / f'pr_{nome}.png', *ROUPA[nome]), nome); v['luz'] = 14; o = onde if callable(onde) else lambda t: onde; gi = g if callable(g) else lambda t: g; fz = len(nome) * 1.7
    def f(t, k):
        if t >= CORTE: return None
        x, y, z = o(t); ps = 30 * S(t * 6.5 + fz) * anda; return dict(p=[x, -60 + y + .03 * abs(S(t * 6.5 + fz)) * anda, z], giro=gi(t), cabeca=[cab[0] + 3 * S(t * 1.3 + fz), cab[1] + 9 * S(t * .8 + fz), cab[2] + 3 * S(t * 1.1 + fz)], direito=[bra[0] + mexe(t) - ps * .8, 0, bra[1]], esquerdo=[bra[0] - mexe(t) + ps * .8, 0, -bra[1]], pernas=[per[0] + ps, per[1] - ps], brilho=0, pecas={}, respira=ar(t / 3 + fz))
    ep.objeto(nome, v, f)
vai = lambda t, a, b, d, f0=0: a + (b - a) * abs(((t + f0) / d) % 2 - 1)      # vai e volta em linha reta
volta_ = lambda t, d, f0=0: ((t + f0) / d) % 2 < 1
# na areia, à direita: o Rei pegando sol, o Agente no castelinho e o Téo cavando
turma('rei_praia', 'rei.png', (2.45, -.60, 8.55), 196, (-30, 16), (-86, -86), (-8, 0, 0)); turma('agente', 'agente.png', (4.9, 0, 18.1), 250, (-56, 0), (0, 0), (24, 0, 0), lambda t: 16 * S(t * 5)); turma('teo', 'explorador.png', (-1.95, 0, 9.0), 160, (-60, 4), (0, 0), (24, 0, 0), lambda t: 18 * S(t * 6))
# à esquerda: o Juca e o Deco jogando bola, o Comandante e o Soldado passeando juntos
turma('juca_p', 'juca.png', (-3.7, 0, 18.4), 78, (-70, 4), (0, 0), (-6, 0, 0), lambda t: 26 * S(t * 3.14)); turma('deco', 'deco.png', (-6.9, 0, 18.4), 282, (-70, 4), (0, 0), (-6, 0, 0), lambda t: -26 * S(t * 3.14))
turma('comandante', 'comandante.png', lambda t: (vai(t, -8.0, -3.6, 5), 0, 20.6), lambda t: 90 if volta_(t, 5) else 270, anda=1); turma('soldado', 'soldado.png', lambda t: (vai(t, -8.9, -4.5, 5), 0, 20.9), lambda t: 90 if volta_(t, 5) else 270, anda=1)
turma('nina', 'nina.png', (2.2, -1.35, 13.5), 170, (-150, -20), (0, 0), (-4, 0, 0), lambda t: 22 * S(t * 4))
def bola(t, k):
    if t >= CORTE: return None
    u = abs((t % 2) - 1); return parado((-6.4 + 2.2 * u, -58.6 + 1.5 * math.sin(math.pi * u), 18.4), 0, {'g0': peca_em(0, 0, 0, .7, .7, .7, t * 300, t * 200, 0)})
vb = bonecos.item_solto(SA, 'bola', 'minecraft:red_glazed_terracotta'); vb['apagado'] = True; ep.objeto('bola', vb, bola)
# guarda-sóis fincados na areia, com toalha no chão
fim_ = lambda t: t >= CORTE
guarda_sol(ep, 'gsa', 2.85, 0, 9.3, ('red_wool', 'white_wool'), 12, 200, 1.0, (-.35, -.75, 14, 'red_wool', 'white_wool'), fim_); guarda_sol(ep, 'gsb', -2.45, 0, 10.6, ('yellow_wool', 'white_wool'), 12, -20, 1.0, (.55, -.35, -16, 'light_blue_wool', 'white_wool'), fim_)
guarda_sol(ep, 'gsc', 5.9, 0, 18.3, ('magenta_wool', 'white_wool'), 9, 180, 1.15, (-.9, -.3, 8, 'magenta_wool', 'yellow_wool'), fim_); guarda_sol(ep, 'gsd', -5.4, 0, 17.4, ('light_blue_wool', 'white_wool'), 10, 0, 1.15, (.8, -.3, -8, 'orange_wool', 'white_wool'), fim_)
# moradores da vilinha
for i, (prof, x0_, x1_, z_, d) in enumerate((('farmer', -7, -2, 26.6, 7), ('librarian', 2.5, 7.5, 27.2, 6), ('fisherman', -3.5, -3.5, 25.2, 9), ('butcher', 5, 9, 26.2, 8))):
    v = bonecos.aldeao(SA, f'morador{i}', prof); v['luz'] = 14
    def f(t, k, x0_=x0_, x1_=x1_, z_=z_, d=d, i=i):
        if t >= CORTE: return None
        par = x0_ == x1_; a = 0 if par else 26 * S(t * 6 + i); return parado((vai(t, x0_, x1_, d, i), -60, z_), 180 if par else 90 if volta_(t, d, i) else 270, dict(pD=E(1, rx=a), pE=E(1, rx=-a), cara=E(1, ry=14 * S(t * .9 + i)), nariz=E(1), chapeu=E(1), tronco=E(1), roupa=E(1), bracos=E(1), bracoe=E(1), maos=E(1)))
    ep.objeto(f'morador{i}', v, f)
# ---------------- a praia
m = Mundo(23, 4300); F, B_ = m.F, m.B; r = m.r; F(-40, -60, -14, 40, -40, 64, 'air')
F(-40, -61, -14, 40, -61, 4, 'sand'); F(-40, -62, -14, 40, -64, 4, 'sandstone'); F(-40, -64, 5, 40, -64, 60, 'sand')
F(-40, -61, 5, 40, -61, 60, 'water'); F(-40, -62, 5, 40, -63, 60, 'water'); ZS = {-1: 6, -2: 10, -3: 12, -4: 14, -5: 17, 2: 6, 3: 10, 4: 12, 5: 14, 6: 17}; beira = lambda x: 5 if -1 < x < 2 else ZS.get(x, 20)
for x in range(-40, 41):          # enseada: a praia abraça a água dos dois lados
    b = beira(x); F(x, -64, 5, x, -62, b + 2, 'sand'); F(x, -61, 5, x, -61, b, 'sand') if b > 5 else None; F(x, -61, b, x, -61, b + 2, 'granite_slab[type=bottom,waterlogged=true]'); F(x, -64, b + 3, x, -63 + (r.random() < .5), b + 4, 'sand')
for x in range(-40, 41):          # beira irregular: a areia entra e sai da água
    w = round(1.6 * math.sin(x * .55) + 1.2 * math.sin(x * .23 + 1)) if abs(x) > 1 else 0
    if w > 0: F(x, -61, 5, x, -61, 4 + w, 'sand')
    elif w < 0: F(x, -61, 5 + w, x, -61, 4, 'granite_slab[type=bottom,waterlogged=true]')
    for z0, q in ((8, -62), (9, -62), (10, -63), (11, -63), (12, -63)): F(x, -64, z0, x, q - (r.random() < .2), z0, 'sand')
for a, b in ((-16, -3), (4, 17)): F(a, -64, 17, b, -61, 21, 'sand'); F(a, -61, 16, b, -61, 16, 'granite_slab[type=bottom,waterlogged=true]'); F(a, -64, 16, b, -62, 16, 'sand')
for _ in range(60): B_(r.randint(-2, 3), -63, r.randint(12, 24), 'seagrass')
def guarda_sol(x, z, cor):
    F(x, -60, z, x, -58, z, 'oak_fence')
    for a in range(-2, 3):
        for b in range(-2, 3):
            if abs(a) + abs(b) < 4: B_(x + a, -57, z + b, cor if (a + 2) % 2 == 0 else 'white_wool')
    [B_(x + a, -56, z + b, cor) for a in (-1, 0, 1) for b in (-1, 0, 1)]; [B_(x + a, -60, z - 1 + b, ('white_carpet' if (a + b) % 2 else cor.replace('wool', 'carpet'))) for a in (-1, 0, 1) for b in (0, 1)]
for a in ((-8, 14, 'orange_wool'), (12, 17, 'yellow_wool'), (-12, 17, 'magenta_wool'), (6, 3, 'light_blue_wool'), (-6, 4, 'lime_wool')): guarda_sol(*a)
def coqueiro(x, z, h, dx):
    px = x
    for i in range(h): px = x + round(dx * (i / h) ** 2 * 2.2); B_(px, -60 + i, z, 'stripped_jungle_wood')
    y = -60 + h; B_(px, y, z, 'jungle_leaves[persistent=true]')
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        for i in range(1, 5 if not a or not b else 4): B_(px + a * i, y + (0 if i < 3 else -1 if i < 4 else -2), z + b * i, 'jungle_leaves[persistent=true]')
    B_(px + 1, y - 1, z, 'cocoa[facing=west,age=2]'); B_(px, y + 1, z, 'jungle_leaves[persistent=true]')
for a in ((-10, 10, 8, 1), (10, 9, 8, -1), (-9, 18, 9, 1), (10, 19, 8, -1), (15, 14, 9, -1), (-15, 13, 8, 1), (17, 20, 8, 1), (-17, 19, 8, -1)): coqueiro(*a)
for x, y, z, b in ((-2, 0, 9, 'sandstone_wall'), (-3, 0, 9, 'chiseled_sandstone'), (-3, 1, 9, 'sandstone_wall'), (4, 0, 19, 'sandstone_wall'), (4, 0, 18, 'chiseled_sandstone'), (4, 1, 18, 'sandstone_wall'), (-2, 0, 3, 'dead_brain_coral_fan'), (2, 0, 2, 'dead_fire_coral_fan'), (-3, 0, 4, 'turtle_egg[eggs=3]'), (6, 0, 4, 'dead_horn_coral_fan'), (-7, 0, 4, 'dead_tube_coral_fan')): B_(x, -60 + y, z, b)
F(-40, -64, 24, 40, -62, 64, 'sand'); F(-40, -61, 24, 40, -61, 26, 'sand'); F(-40, -61, 27, 40, -61, 64, 'grass_block')
# a vilinha do outro lado da água, com deque e lampiões
for a in ((-10, 29, 6, 5, 3, 'white_terracotta', 'orange_terracotta', 'stripped_oak_log'), (-1, 31, 6, 5, 4, 'birch_planks', 'light_blue_wool', 'stripped_birch_log'), (8, 29, 6, 5, 3, 'pink_terracotta', 'red_terracotta', 'stripped_oak_log'), (-19, 30, 6, 5, 4, 'yellow_terracotta', 'spruce_planks', 'oak_log'), (17, 30, 6, 5, 4, 'light_blue_terracotta', 'dark_oak_planks', 'oak_log')): m.casa(*a)
F(-3, -61, 21, -2, -61, 25, 'oak_planks'); F(2, -61, 21, 3, -61, 25, 'oak_planks'); [m.lampiao(x, 27) for x in (-12, -4, 6, 14)]
F(-20, -61, 27, 20, -61, 27, 'dirt_path')
for cx_, cz, ra, al in ((-22, 58, 12, 9), (4, 60, 16, 13), (26, 57, 12, 10), (-36, 46, 9, 10), (37, 46, 9, 10)): m.morro(cx_, cz, ra, al)
for _ in range(120): x, z = r.randint(-40, 40), r.randint(38, 64); m.P.append(f'execute positioned {x} 0 {z} positioned over motion_blocking if block ~ ~-1 ~ grass_block run place feature minecraft:{r.choice(["oak", "oak", "fancy_oak", "jungle_tree_no_vine", "birch"])} ~ ~ ~')
for a in range(-40, 40, 28):
    for b in range(-14, 64, 28): m.P.append(f'fillbiome {a} -64 {b} {min(40, a + 27)} -40 {min(64, b + 27)} minecraft:warm_ocean')
# ---------------- o fundo do mar (caixa cheia de água, com as bordas longe da vista)
x0, x1, z0, z1, y0, y1 = -46, 47, -100, -18, -63, -45
for a in range(x0, x1, 20):
    for b in range(z0, z1, 20): F(a, y0 - 1, b, min(x1, a + 19), y0 - 1, min(z1, b + 19), 'sand'); F(a, y0, b, min(x1, a + 19), y1, min(z1, b + 19), 'water')
for a in ((x0 - 1, z0 - 1, x0 - 1, z1 + 1), (x1 + 1, z0 - 1, x1 + 1, z1 + 1), (x0 - 1, z0 - 1, x1 + 1, z0 - 1), (x0 - 1, z1 + 1, x1 + 1, z1 + 1)): F(a[0], y0 - 1, a[1], a[2], y1, a[3], 'light_blue_terracotta')
for a in range(x0, x1, 28):
    for b in range(z0, z1, 28): m.P.append(f'fillbiome {a} -64 {b} {min(x1, a + 27)} -40 {min(z1, b + 27)} minecraft:warm_ocean')
CO = ('tube', 'brain', 'bubble', 'fire', 'horn'); fz = int(FZ)
def recife(cx_, cz, ra, al):
    for x in range(-ra, ra + 1):
        for z in range(-ra, ra + 1):
            d_ = math.hypot(x, z) / ra
            if d_ > 1: continue
            h = max(0, round(al * (1 - d_ ** 1.6) + r.uniform(-1, .9)))
            for y in range(h): B_(cx_ + x, y0 + y, cz + z, r.choice(CO) + '_coral_block' if r.random() < .8 else 'prismarine')
            c_ = r.choice(CO); q = r.random(); B_(cx_ + x, y0 + h, cz + z, f'{c_}_coral[waterlogged=true]' if q < .34 else f'{c_}_coral_fan[waterlogged=true]' if q < .6 else 'sea_pickle[pickles=4,waterlogged=true]' if q < .72 else 'seagrass' if q < .82 else 'water')
for a in ((-7, fz + 9, 4, 5), (8, fz + 10, 5, 6), (0, fz + 15, 5, 4), (-13, fz + 14, 5, 8), (15, fz + 16, 6, 9), (-4, fz + 20, 5, 7), (6, fz + 23, 6, 8), (-9, fz + 1, 3, 3), (9, fz + 2, 3, 3), (-20, fz + 6, 5, 8), (22, fz + 7, 5, 8), (4, fz + 5, 1, 1), (-3, fz + 6, 1, 1)): recife(*a)
for _ in range(70):
    x, z = r.randint(-26, 26), r.randint(fz + 4, fz + 32)
    if abs(x) < 3 and z < fz + 9: continue
    h = r.randint(4, 14); m.P.append(f'execute if block {x} {y0} {z} water if block {x} {y0 - 1} {z} sand run fill {x} {y0} {z} {x} {y0 + h - 1} {z} kelp_plant'); m.P.append(f'execute if block {x} {y0 + h - 1} {z} kelp_plant run setblock {x} {y0 + h} {z} kelp')
for _ in range(260): x, z = r.randint(-26, 26), r.randint(fz - 4, fz + 30); m.P.append(f'execute if block {x} {y0} {z} water if block {x} {y0 - 1} {z} sand run setblock {x} {y0} {z} ' + r.choice(['seagrass', 'seagrass', 'seagrass', 'sea_pickle[pickles=2,waterlogged=true]', 'brain_coral_fan[waterlogged=true]', 'fire_coral[waterlogged=true]']))
for x in (-4, 5):         # arco em ruínas atrás dela
    F(x, y0, fz + 12, x, y0 + 8, fz + 12, 'prismarine_bricks'); B_(x, y0 + 5, fz + 12, 'sea_lantern')
F(-4, y0 + 9, fz + 12, 2, y0 + 9, fz + 12, 'dark_prismarine'); B_(0, y0 + 9, fz + 12, 'sea_lantern')
ep.cenario = m.fim()
# ---------------- água que espirra, bolhas e luz
def salpico(t, x, y, z, n=30, f=.22): ep.ev(t, *[f'particula splash {x + R.uniform(-.5, .5):.2f} {y:.2f} {z + R.uniform(-.5, .5):.2f} {R.uniform(-f, f):.2f} {R.uniform(.1, .4):.2f} {R.uniform(-f, f):.2f}' for _ in range(n)], *[f'particula cloud {x + R.uniform(-.4, .4):.2f} {y + .1:.2f} {z + R.uniform(-.4, .4):.2f} {R.uniform(-.06, .06):.2f} .04 {R.uniform(-.06, .06):.2f}' for _ in range(n // 14)])
salpico(3.70, X, -60.05, 5.7, 60); [salpico(4.2 + i * .18, X, -60.05, 5.7, 14, .16) for i in range(16)]; salpico(PULA + .38, X, -60.05, 7.4, 90, .3); salpico(PULA + .46, X, -60.0, 6.6, 90, .3)
def bolhas(t, x, y, z, n, esp=.4, v=.12): ep.ev(t, *[f'particula bubble {x + R.uniform(-esp, esp):.2f} {y + R.uniform(-esp, esp):.2f} {z + R.uniform(-esp, esp):.2f} {R.uniform(-.05, .05):.2f} {R.uniform(v * .5, v * 1.5):.2f} {R.uniform(-.05, .05):.2f}' for _ in range(n)])
for i in range(16): bolhas(CORTE + i * .05, FX, FY - .5 + i * .03, FZ + 1.3, 26, .9, .3)
for i in range(60): bolhas(16.6 + i * .23, FX + R.uniform(-4, 4), FY + R.uniform(-3, 0), FZ + R.uniform(2.5, 8), 2, .3, .16)
for i in range(18): bolhas(17.2 + i * .75, FX + .1, FY + .25, FZ + 2.0, 3, .12, .2)
for i in range(16): bolhas(21.9 + i * .07, FX, FY - 3.2 + i * .12, FZ + 4.8, 14, 1.4, .3)
for i in range(6): bolhas(25.75 + i * .08, FX, FY, FZ + 2.1, 24, .5, .35)
ep.camadas = dict(cor='eq=gamma=1.04:saturation=1.10:contrast=1.02', brilho=.34, clarao=[[CORTE - .10, .09, .30, .55]], linhas=[[4.05, 4.6], [25.75, 26.3]])
# ---------------- som
n_ = som.g.normal(0, 1, len(som.n)); mar = passa(n_, 'band', [180, 1500]) * (.010 + .008 * np.sin(2 * np.pi * som.n / 4.6)); seco = np.clip((CORTE - som.n) / .15, 0, 1); som.seco += mar * seco
alegre(som, .0, 3.1, .05, .22, 294, .16); j('step/sand1', 3.2, .10); j('step/sand3', 3.42, .10); j('liquid/splash', 3.70, .22)
[som.pizz(4.1 + i * .11, 520 + 70 * (i % 4), .05) for i in range(27)]; [j('liquid/swim' + str(1 + i % 6), 4.3 + i * .45, .12) for i in range(6)]; [som.pizz(7.6 + i * .3, f, .05) for i, f in enumerate((262, 247, 233, 220, 208))]; som.sino(9.4, (1318,), .03, 7); doce(som, 10.2, 15.2, .032)
vupt(som, PULA - .05, .08, 300, 2400, .5); j('liquid/heavy_splash', PULA + .38, .28); j('ambient/underwater/enter1', CORTE, .26); som.batida(CORTE, .8, 46, 1.4)
fundo = ler(str(__import__('estudio').indice.parent.parent / 'objects' / (h_ := __import__('estudio').nomes['minecraft/sounds/ambient/underwater/underwater_ambience.ogg']['hash'])[:2] / h_)); som.por(nivelar(fundo, .05)[:int((DUR - CORTE) * SR)], CORTE, 1, .2)
[j('ambient/underwater/additions/bubbles' + str(1 + i % 6), 16.2 + i * 2.1, .09) for i in range(7)]; [som.sino(17.0 + i * .22, (nota(q + 24), nota(q + 31)), .035, 3, 1.6) for i, q in enumerate((0, 4, 7, 11, 14, 16, 19))]; doce(som, 17.0, 21.8, .036); j('mob/dolphin/idle1', 18.2, .10); alegre(som, 19.9, 22.0, .045, .2, 330, .12); vupt(som, GIRA, .06, 400, 2200, .6)
som.corda(21.9, 3.9, [nota(q - 24) for q in (0, 1, 6)], .14, 1.4, 700); j('ambient/underwater/additions/bass_whale1', 21.9, .16); [som.tambor(22.6 + i * .8, .26, 46) for i in range(3)]; som.sino(25.35, (1500, 1580), .04, 6); som.batida(25.75, .9, 50, .9); [som.pizz(25.8 + i * .09, 560 + 60 * (i % 4), .05) for i in range(8)]; doce(som, 27.2, 30.4, .036); som.sino(28.95, (1046, 1568), .045, 4)
for t in (3.2, 7.2, 9.35, 18.0, 19.3, 22.6, 26.7): vupt(som, t, .025, 500, 2600, .22)
espuma(ep, 'esp', lambda x: 5, -2.2, 4.0, some=lambda t: t >= CORTE); tons(ep, [[0, CORTE, .92, 1.22, 1.05, [1.03, 1.03, 1.05]], [CORTE, 99, .60, 1.20, 1.08, [1.08, 1.06, 1.05]]])
legendas(ep); ep.grava(SHADER + 'XLIGHT_R=1.05\nXLIGHT_G=1.05\nXLIGHT_B=1.08\nTM_EXPOSURE=0.95\n', eco=.15)
# ---------------- peixes, golfinho e tartaruga de verdade
def nada(cx_, y, cz, ra, v, f0, some=0):
    def f(t):
        if t < CORTE: return None
        a = f0 + v * t; return (FX + cx_ + math.cos(a) * ra, FY + y + .25 * math.sin(t * 1.3 + f0), FZ + cz + math.sin(a) * ra * .6, math.degrees(a) + (0 if v > 0 else 180))
    return f
L = [(f'peixe{i}', 'minecraft:' + ('tropical_fish', 'cod', 'salmon', 'tropical_fish', 'pufferfish')[i % 5], nada(R.uniform(-4, 4), R.uniform(-3, 2.2), R.uniform(6, 11), R.uniform(1.6, 4.2), R.choice((-1, 1)) * R.uniform(.35, .7), R.uniform(0, 6))) for i in range(16)]
L += [('golfinho', 'minecraft:dolphin', lambda t: None if t < CORTE else (FX + 9 - 3.4 * (t - 16.6), FY + 1.6 + .6 * math.sin(t * 1.4), FZ + 7.4, 90)), ('tartaruga', 'minecraft:turtle', lambda t: None if t < CORTE else (FX - 6 + .55 * (t - 17), FY + .9 + .15 * math.sin(t), FZ + 8.6, 270))]
bichos(ep, L); print('com', len(L), 'bichos')
