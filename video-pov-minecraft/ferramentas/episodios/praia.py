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
         [(CORTE, 96), (16.8, 74), (17.7, 72), (18.3, 82), (19.6, 82), (20, 72), (22, 70), (22.8, 88), (24.9, 86), (25.4, 92), (FUGA, 88), (27.1, 74), (30.4, 66), (99, 66)], .8)
for q in ((3.72, 1.0, 7), (4.1, 1.1, 5), (PULA + .35, 2.2, 5), (CORTE, 2.0, 5), (22.0, .7, 2), (25.75, 1.6, 6)): ep.tremor(*q)
# ---------------- a Mel
GESTOS.update(cruza_=lambda t: ([-66, -31, 0], [-54, 33, 0]), abre_=lambda t: ([-14, 0, 78], [-14, 0, -78]), pavor=lambda t: ([-152 + 16 * S(t * 23), 0, -26], [-152 + 16 * S(t * 23 + 2), 0, 26]), junto=lambda t: ([-48, -30, 0], [-48, 30, 0]), da_mao=lambda t: ([-80 + 2 * S(t * 3), -10, 0], [-14, 0, -10]), boia=lambda t: ([-20 + 8 * S(t * 2.4), 0, 58 + 9 * S(t * 2.4)], [-20 + 8 * S(t * 2.4 + .6), 0, -58 - 9 * S(t * 2.4 + .6)]), uau=lambda t: ([-122, -20, 0], [-122, 20, 0]), viva_=lambda t: ([-158, 0, -26 + 5 * S(t * 8)], [-158, 0, 26 - 5 * S(t * 8)]), aponta_se=lambda t: ([-70, -52, 0], [-6, 0, 44]), rosto_=lambda t: ([-126, -30, 0], [-126, 30, 0]), mergulha=lambda t: ([-176, 0, -4], [-176, 0, 4]))
MV = bonecos.moca(SA, praiana(RAIZ / 'cenas/moca/skin.png', SA / 'mel_praia.png', True, '#8a55d6', '#7040b8', '#ffd84a', '#d9b7a2')); MV['luz'] = 15; mel = brilho(ep, 'mel', MV)
mel.onde = [(0, (X, 0, 4.4)), (RECUA, (X, 0, 4.4)), (RECUA + .28, (X, 0, 5.0)), (RECUA + .56, (X, -.5, 5.75)), (PULA - .1, (X, -.5, 5.75)), (PULA + .22, (X, .5, 6.8)), (PULA + .48, (X, -1.4, 8.0)), (CORTE - .01, (X, -1.4, 8.0)), (CORTE, (FX, 2.45, FZ + 2.3)), (16.8, (FX, 2.20, FZ + 2.05)), (18.0, (FX, 2.20, FZ + 2.05)), (19.8, (FX, 2.22, FZ + 2.15)), (22, (FX, 2.22, FZ + 2.2)), (VIRA + .9, (FX, 2.22, FZ + 2.2)), (FUGA, (FX, 2.30, FZ + 2.0)), (FUGA + .5, (FX + .12, 2.22, FZ + 1.62)), (99, (FX + .10, 2.24, FZ + 1.62))]
mel.giro = [(0, 180), (PULA - .12, 180), (PULA + .1, 60), (PULA + .25, 0), (CORTE - .01, 0), (CORTE, 180), (18.0, 180), (18.3, 235), (19.0, 235), (19.3, 130), (19.6, 130), (19.9, 180), (GIRA, 180), (GIRA + .7, 540), (VIRA, 540), (VIRA + .26, 365), (25.65, 365), (25.9, 535), (26.4, 540), (99, 540)]
mel.olha = [(0, (0, 0)), (3.1, (0, 0)), (3.7, (24, 0)), (4.0, (26, 8)), (4.3, (-6, 0)), (7.0, (0, 0)), (7.6, (30, 0)), (9.2, (22, 0)), (9.55, (4, -26)), (11.8, (4, -22)), (12.2, (4, 0)), (15.1, (8, 0)), (CORTE, (0, 0)), (16.9, (0, 0)), (17.7, (-14, 0)), (19.6, (-10, 0)), (20, (0, 0)), (22.6, (0, 0)), (23.6, (2, 14)), (24.8, (0, 26)), (25.3, (-16, 0)), (26, (0, 0)), (27.4, (12, -10)), (28.8, (4, 0)), (99, (4, 0))]
mel.inclina = [(0, -5), (2, -7), (3.2, 0), (9.6, 9), (12, 7), (15, -6), (17, 6), (20, -6), (21.8, 8), (23, 0), (27.2, 10), (28.8, -8), (99, -8)]
mel.gestos = [(-1, 1.66, 'larga'), (1.66, 2.36, 'deboche'), (2.36, 3.25, 'emburra'), (3.35, 4.0, 'larga'), (4.05, 5.2, 'cabeca'), (5.2, 6.12, 'socorro'), (6.12, 7.15, 'cabeca'), (7.2, 9.35, 'caidos'), (9.4, 12.0, 'vergonha'), (12.1, 13.9, 'dedo'), (13.95, PULA - .1, 'pede'), (PULA - .1, CORTE - .02, 'mergulha'), (CORTE, 17.0, 'rosto_'), (17.05, 18.35, 'festa'), (18.35, 19.85, 'larga'), (19.9, 20.55, 'deboche_e'), (20.55, 21.05, 'aponta_se'), (GIRA + .1, 22.35, 'festa'), (22.4, 25.6, 'nina'), (25.7, 26.6, 'cabeca'), (26.7, 28.5, 'vergonha'), (28.55, 99, 'pede')]
mel.cor = [(0, .55), (3, .3), (4, 0), (7.4, .1), (9.5, .95), (12, 1), (15.2, 1), (CORTE, .35), (19.8, .3), (22, .5), (25, 0), (26.6, .4), (27.4, 1), (99, 1)]; mel.feliz = [(1.18, 1.5), (4.2, 5.0), (9.75, 10.5), (12.9, 13.5), (CORTE, 16.75), (GIRA + .2, 22.2), (25.95, 26.5), (29.6, 99)]; mel.sem_piscar = [(17.0, 18.4), (25.0, 25.9)]
mel.pulos = [(.36, .62, .10, 1), (2.42, 2.68, .10, 1), (4.05, 6.9, .16, 8)]; mel.folego = [(0, 1.2), (4, 3), (9, 1), (17, .8), (25.6, 3), (28, 1.2)]
def mel_extra(t, k, r):
    if t >= CORTE: r['p'][1] += .055 * S(t * 1.8); r['tomba'] = [7 * S(t * 1.25) - 4, 0, 4 * S(t * .95), 0, 0, 0]; r['pernas'] = [18 * S(t * 3.6), -18 * S(t * 3.6)]
    elif PULA < t: r['tomba'] = [-60 * suave(t, PULA + .15, PULA + .45), 0, 0, 0, 0, 0]; r['pernas'] = [24, -24]
    elif 4.05 < t < 7.1: r['pernas'] = [26 * S(t * 19), -26 * S(t * 19)]
mel.extra = mel_extra
for q in (('veia', .5, 2.9, .38, 1.84, .26), ('excl', 3.75, 4.6), ('gota', 7.6, 9.2), ('gota', 9.6, 11.6), ('cora', 14.0, 15.2, .31, 1.98, .28), ('excl', 25.35, 26.4), ('cora', 28.9, 30.6, .30, 2.02, .20)): icone(ep, 'mel', *q)
# aquário na cabeça: capacete de mergulho
vi = bonecos.item_solto(SA, 'aquario', 'minecraft:glass'); vi['apagado'] = True
def aquario(t, k):
    if t < CORTE: return None
    a = mel.quadro(ep, t, k); g = math.radians(a['giro']); tx, tz = math.radians(a['tomba'][0]), math.radians(a['tomba'][2]); h = 1.74; fr = -h * math.sin(tx); la = h * math.sin(tz)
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
# até onde vai a areia (z) em cada x; ninguém pisa além dela
ZS = {-1: 6, -2: 11, -3: 18, -4: 20, -5: 22, -6: 23, -7: 24, 2: 10, 3: 12, 4: 19, 5: 21, 6: 23, 7: 24}
def beira(x): return 5 if -1 < x < 2 else ZS[x] if x in ZS else min(62, round(24 + (abs(x) - 7) * 1.35 + 2 * math.sin(x * .7)))
def turma(nome, sk, onde, g, bra=(-8, 5), per=(0, 0), cab=(0, 0, 0), mexe=lambda t: 0, anda=0):
    """gente de fundo com as skins do filme; onde e g podem mudar com o tempo"""
    v = bonecos.gente(SA, praiana(SKN / sk, SA / f'pr_{nome}.png', *ROUPA[nome]), nome); v['luz'] = 14; o = onde if callable(onde) else lambda t: onde; gi = g if callable(g) else lambda t: g; fz = len(nome) * 1.7
    def f(t, k):
        if t >= CORTE: return None
        x, y, z = o(t); ps = 30 * S(t * 6.5 + fz) * anda; return dict(p=[x, -60 + y + .03 * abs(S(t * 6.5 + fz)) * anda, z], giro=gi(t), cabeca=[cab[0] + 3 * S(t * 1.3 + fz), cab[1] + 9 * S(t * .8 + fz), cab[2] + 3 * S(t * 1.1 + fz)], direito=[bra[0] + mexe(t) - ps * .8, 0, bra[1]], esquerdo=[bra[0] - mexe(t) + ps * .8, 0, -bra[1]], pernas=[per[0] + ps, per[1] - ps], brilho=0, pecas={}, respira=ar(t / 3 + fz))
    for q in range(int(CORTE * 10)):
        x, y, z = o(q / 10); assert y < -1 or z <= beira(math.floor(x)) + .6, f'{nome} está em cima da água em {q / 10}s: x {x:.1f} z {z:.1f}'
    ep.objeto(nome, v, f)
vai = lambda t, a, b, d, f0=0: a + (b - a) * abs(((t + f0) / d) % 2 - 1)      # vai e volta em linha reta
volta_ = lambda t, d, f0=0: ((t + f0) / d) % 2 < 1
# na areia, à direita: o Rei pegando sol, o Agente no castelinho e o Téo cavando
turma('rei_praia', 'rei.png', (2.45, -.60, 8.55), 196, (-30, 16), (-86, -86), (-8, 0, 0)); turma('agente', 'agente.png', (4.9, 0, 16.4), 250, (-56, 0), (0, 0), (24, 0, 0), lambda t: 16 * S(t * 5)); turma('teo', 'explorador.png', (-1.95, 0, 9.0), 160, (-60, 4), (0, 0), (24, 0, 0), lambda t: 18 * S(t * 6))
# à esquerda: o Juca e o Deco jogando bola, o Comandante e o Soldado passeando juntos
turma('juca_p', 'juca.png', (-2.9, 0, 16.9), 80, (-70, 4), (0, 0), (-6, 0, 0), lambda t: 26 * S(t * 3.14)); turma('deco', 'deco.png', (-5.7, 0, 17.3), 278, (-70, 4), (0, 0), (-6, 0, 0), lambda t: -26 * S(t * 3.14))
turma('comandante', 'comandante.png', lambda t: (vai(t, -6.8, -3.4, 5), 0, 19.3), lambda t: 90 if volta_(t, 5) else 270, anda=1); turma('soldado', 'soldado.png', lambda t: (vai(t, -7.6, -4.2, 5), 0, 19.8), lambda t: 90 if volta_(t, 5) else 270, anda=1)
turma('nina', 'nina.png', (2.2, -1.35, 13.5), 170, (-150, -20), (0, 0), (-4, 0, 0), lambda t: 22 * S(t * 4))
def bola(t, k):
    if t >= CORTE: return None
    u = abs((t % 2) - 1); return parado((-5.2 + 1.8 * u, -58.6 + 1.5 * math.sin(math.pi * u), 17.2 - .3 * u), 0, {'g0': peca_em(0, 0, 0, .7, .7, .7, t * 300, t * 200, 0)})
vb = bonecos.item_solto(SA, 'bola', 'minecraft:red_glazed_terracotta'); vb['apagado'] = True; ep.objeto('bola', vb, bola)
# guarda-sóis fincados na areia, com toalha no chão
fim_ = lambda t: t >= CORTE
guarda_sol(ep, 'gsa', 2.85, 0, 9.3, ('red_wool', 'white_wool'), 12, 200, 1.0, (-.35, -.75, 14, 'red_wool', 'white_wool'), fim_); guarda_sol(ep, 'gsb', -2.45, 0, 10.6, ('yellow_wool', 'white_wool'), 12, -20, 1.0, (.55, -.35, -16, 'light_blue_wool', 'white_wool'), fim_)
guarda_sol(ep, 'gsc', 5.9, 0, 18.3, ('magenta_wool', 'white_wool'), 9, 180, 1.15, (-.9, -.3, 8, 'magenta_wool', 'yellow_wool'), fim_); guarda_sol(ep, 'gsd', -7.4, 0, 14.6, ('light_blue_wool', 'white_wool'), 10, 0, 1.15, (.8, -.3, -8, 'orange_wool', 'white_wool'), fim_)
# pranchas de surfe fincadas na areia e bola de praia parada
def prancha(nome, x, z, g, c1, c2):
    for n, (c, L) in enumerate(((c1, ((0, .95, .50, 1.5, 0), (0, 1.78, .36, .20, 0), (0, 1.92, .20, .12, 0))), (c2, ((0, .95, .10, 1.52, -.012), (0, .45, .50, .16, -.012))))):
        v = bonecos.item_solto(SA, f'{nome}{n}', 'minecraft:' + c); v['apagado'] = True; ep.objeto(f'{nome}{n}', v, lambda t, k, L=L, x=x, z=z, g=g: None if t >= CORTE else dict(parado((x, -60, z), g, {f'g{i}': peca_em(a, h, d, 2 * w, 2 * al, .14 if d == 0 else .17, 0, 0, 0) for i, (a, h, w, al, d) in enumerate(L)}), tomba=[-7, 0, 5, 0, 0, 0]))
prancha('pra1', 4.9, 13.4, 200, 'light_blue_concrete', 'white_concrete'); prancha('pra2', 5.6, 13.7, 188, 'orange_concrete', 'yellow_concrete'); prancha('pra3', -4.4, 13.6, 165, 'pink_concrete', 'white_concrete')
# ---------------- a praia
m = Mundo(23, 4300); F, B_ = m.F, m.B; r = m.r
for a in range(-104, 105, 52): F(a, -60, -14, min(104, a + 51), -45, 20, 'air'); F(a, -60, 21, min(104, a + 51), -45, 58, 'air')
for a in range(-104, 105, 42):          # mar aberto até onde a vista alcança
    for b in range(5, 111, 42): F(a, -61, b, min(104, a + 41), -63, min(110, b + 41), 'water'); F(a, -64, b, min(104, a + 41), -64, min(110, b + 41), 'sand')
F(-104, -61, -14, 104, -61, 4, 'sand'); F(-104, -64, -14, 104, -62, 4, 'sandstone')
for x in range(-60, 61):               # a praia abraça a água dos dois lados e abre para o mar
    b = beira(x); F(x, -64, 5, x, -62, b + 2, 'sand'); F(x, -61, 5, x, -61, b, 'sand') if b > 5 else None; F(x, -61, b, x, -61, b + 2, 'granite_slab[type=bottom,waterlogged=true]'); F(x, -64, b + 3, x, -63 + (r.random() < .5), b + 4, 'sand')
for x in range(-60, 61):               # dunas
    for z in range(6, 60):
        if abs(x) > 9 and z < beira(x) - 6:
            h = round(1.6 * max(0, math.sin(x * .21 + 2) * math.sin(z * .17 + x * .05)) * min(1, (abs(x) - 9) / 6) * 1.6)
            if h > 0: F(x, -60, z, x, -61 + h, z, 'sand')
for _ in range(60): B_(r.randint(-2, 3), -63, r.randint(12, 24), 'seagrass')
def ilha(cx_, cz, ra, al):
    m.morro(cx_, cz, ra, al, 9., 9.)
    for x in range(-ra - 3, ra + 4):
        for z in range(-ra - 3, ra + 4):
            if math.hypot(x, z) < ra + 2.5: m.P.append(f'execute if block {cx_ + x} -61 {cz + z} water run setblock {cx_ + x} -61 {cz + z} sand')
ilha(-20, 78, 8, 6); ilha(17, 88, 12, 11); ilha(44, 74, 9, 7); ilha(-52, 92, 14, 13)
# barquinho a vela
bx, bz = 7, 52
for q in range(-4, 5): F(bx + q, -61, bz - (1 if abs(q) < 4 else 0), bx + q, -61 if abs(q) < 3 else -60, bz + (1 if abs(q) < 4 else 0), 'spruce_planks')
F(bx - 3, -60, bz - 1, bx + 3, -60, bz + 1, 'oak_slab'); F(bx, -60, bz, bx, -49, bz, 'stripped_spruce_log')
for h in range(9): F(bx + 1, -58 + h, bz, bx + 1 + max(0, 4 - h // 2), -58 + h, bz, 'white_wool' if h % 4 < 2 else 'red_wool')
for h in range(6): F(bx - 1 - max(0, 3 - h // 2), -57 + h, bz, bx - 1, -57 + h, bz, 'white_wool')
# quiosque de palha e cadeira do salva-vidas
F(9, -60, 24, 13, -60, 27, 'spruce_planks hollow'); F(9, -59, 24, 13, -59, 24, 'spruce_slab'); F(10, -60, 25, 12, -58, 26, 'air'); [F(x, -60, z, x, -58, z, 'stripped_jungle_log') for x in (9, 13) for z in (24, 27)]
F(8, -57, 23, 14, -57, 28, 'hay_block'); F(9, -56, 24, 13, -56, 27, 'hay_block'); F(10, -55, 25, 12, -55, 26, 'hay_block'); B_(11, -58, 24, 'lantern[hanging=true]'); B_(10, -59, 24, 'cake'); B_(12, -59, 24, 'potted_orange_tulip')
[F(x, -60, z, x, -59, z, 'white_concrete') for x in (-11, -9) for z in (24, 26)]; F(-11, -58, 24, -9, -58, 26, 'red_concrete'); F(-11, -57, 26, -9, -56, 26, 'white_concrete'); B_(-10, -57, 25, 'red_carpet'); F(-11, -55, 24, -9, -55, 26, 'red_wool')
def coqueiro(x, z, h, dx):
    px = x
    for i in range(h): px = x + round(dx * (i / h) ** 2 * 2.2); B_(px, -60 + i, z, 'stripped_jungle_wood')
    y = -60 + h; B_(px, y, z, 'jungle_leaves[persistent=true]')
    for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
        for i in range(1, 5 if not a or not b else 4): B_(px + a * i, y + (0 if i < 3 else -1 if i < 4 else -2), z + b * i, 'jungle_leaves[persistent=true]')
    B_(px + 1, y - 1, z, 'cocoa[facing=west,age=2]'); B_(px, y + 1, z, 'jungle_leaves[persistent=true]')
for a in ((9, 21, 8, -1), (-9, 20, 8, 1), (13, 30, 9, -1), (-13, 29, 9, 1), (18, 26, 8, -1), (-18, 24, 8, 1), (10, 14, 8, -1), (-10, 13, 8, 1), (24, 36, 9, -1), (-24, 38, 9, 1), (8, 80, 8, 1), (-13, 73, 7, -1), (24, 79, 8, -1), (36, 70, 8, 1), (-41, 84, 8, 1)): coqueiro(*a)
for x, y, z, b in ((-2, 0, 9, 'sandstone_wall'), (-3, 0, 9, 'chiseled_sandstone'), (-3, 1, 9, 'sandstone_wall'), (4, 0, 17, 'sandstone_wall'), (4, 0, 16, 'chiseled_sandstone'), (4, 1, 16, 'sandstone_wall'), (-2, 0, 3, 'dead_brain_coral_fan[waterlogged=false]'), (2, 0, 2, 'dead_fire_coral_fan[waterlogged=false]'), (-3, 0, 4, 'turtle_egg[eggs=3]'), (6, 0, 4, 'dead_horn_coral_fan[waterlogged=false]'), (-7, 0, 4, 'dead_tube_coral_fan[waterlogged=false]')): B_(x, -60 + y, z, b)
for a in range(-104, 104, 28):
    for b in range(-14, 110, 28): m.P.append(f'fillbiome {a} -64 {b} {min(104, a + 27)} -40 {min(110, b + 27)} minecraft:warm_ocean')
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
m.chao_firme(-104, -102, 104, 110); ep.cenario = m.fim()
# ---------------- água que espirra, bolhas e luz
def salpico(t, x, y, z, n=30, f=.22): ep.ev(t, *[f'particula splash {x + R.uniform(-.5, .5):.2f} {y:.2f} {z + R.uniform(-.5, .5):.2f} {R.uniform(-f, f):.2f} {R.uniform(.1, .4):.2f} {R.uniform(-f, f):.2f}' for _ in range(n)], *[f'particula cloud {x + R.uniform(-.4, .4):.2f} {y + .1:.2f} {z + R.uniform(-.4, .4):.2f} {R.uniform(-.06, .06):.2f} .04 {R.uniform(-.06, .06):.2f}' for _ in range(n // 22)])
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
espuma(ep, 'esp', lambda x: 5, -2.2, 4.0, some=lambda t: t >= CORTE); tons(ep, [[0, CORTE, .92, 1.22, 1.05, [1.03, 1.03, 1.05]], [CORTE, 99, .9, 1.35, 1.12, [1.5, .98, .92]]])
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
