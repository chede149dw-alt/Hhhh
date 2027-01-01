"""A PIPA (1º vídeo do modo colorido, gravado no Blender): a Mel diz que é só uma pipa. O vento leva os dois pro céu, e o Juca está lá em cima, sentado numa nuvem."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from brilhante import *
from cenario import Mundo
import escola
from escola import boneca, lugar
import trilha
Brilho.calma = 1; Brilho.mola = (14., 1.0); Brilho.quieto = 1
CORES.update(mel=('#b23be0', .665), eu=('#e0314a', .60), juca=('#2aa35c', .665))
import os, zlib; JOGO = bool(os.environ.get('JOGO'))         # JOGO=1: a mesma cena, bloco por bloco, para gravar dentro do Minecraft com shader
DUR = 58.0; ep = Episodio('pipa', sys.argv[1], DUR, 12); som = ep.som; SA = ep.saida; j = som.do_jogo; R = ep.r
FALAS = [('mel', .4, 'mel', .18, 1.88), ('eu', 2.7, 'eu', 0, 2.15), ('mel', 5.5, 'mel', 2.5, 5.3), ('eu', 14.2, 'eu', 3.25, 3.9), ('eu', 15.4, 'eu', 3.92, 4.75), ('mel', 16.8, 'mel', 5.72, 7.5), ('mel', 24.0, 'mel', 8.1, 10.8), ('eu', 27.6, 'eu', 5.25, 8.02), ('mel', 31.2, 'mel', 11.0, 13.27), ('eu', 36.9, 'eu', 8.53, 9.15), ('juca', 38.5, 'juca', .05, 2.5), ('eu', 45.1, 'eu', 9.9, 11.8), ('mel', 54.0, 'mel', 13.7, 14.95)]
for f in FALAS: ep.fala(*f, .13, .08)
V = lambda x, y, z: (x, y - 60, z); VENTO, SOBE, OLHA, VOLTA, JUCA, LINHA, CAI, BATE = 8.7, 10.5, 18.7, 21.9, 35.2, 44.1, 48.3, 51.4; PX, PZ = 34, 2
TS = [round(i * .1, 3) for i in range(int(DUR * 10) + 2)]
def caminho(t):
    """onde estão os pés de quem filma (sem contar o balanço)"""
    h = ch(t, (SOBE, 0), (11.4, 1.1), (12.0, 1.5), (16.2, 15), (19.6, 32), (24.5, 46), (36, 50), (999, 50)); x = ch(t, (SOBE, 0), (16.2, .2), (24, 8), (44, 30), (999, 31)); k = suave(t, 11, 13)
    if t > CAI: h = 50 - 50 * min(1, (t - CAI) / (BATE - CAI)) ** 2
    return x + .22 * k * S(t * 1.1), h + .20 * k * S(t * 1.7), .15 * k * S(t * .8)
def balanco(t): return suave(t, 11, 12.5) * (1 - suave(t, CAI, CAI + .3))
def mel_p(t):
    if t >= BATE: u = suave(t, 53.1, 53.45); return V(PX + .1, -1.9 + 2.05 * u + .10 * math.sin(math.pi * min(1, max(0, (t - 53.1) / .5))), PZ + 2.25)
    x, h, z = caminho(t - .10 * balanco(t)); w = balanco(t); q = max(0, t - CAI); return V(x + .10 + .10 * w * S(t * 1.3 + 1), h + ch(t, (9.5, 0), (10.3, .55), (11, .10), (13, .22), (999, .22)) * (t < CAI) + .22 * (t >= CAI) + .45 * min(1, q * 1.5), z + 1.92 + .06 * w * S(t * .9))
# ---------------------------------------------------------------- câmera: seus olhos o tempo todo
def olhos(t):
    if t >= BATE: return V(PX, 1.25, PZ), V(PX + .08 + .10 * S(t * .7), 1.0 + ch(t, (BATE, -.05), (53, .0), (53.5, .58), (55.2, .58), (55.9, .30), (999, .30)), PZ + 2.2), 78
    x, h, z = caminho(t); w = balanco(t); m = mel_p(t); c = V(x, h + 1.62, z); a = [m[0] + .02, m[1] + 1.50, m[2]]
    a[1] += ch(t, (0, .26), (2.5, .22), (3.0, .80), (5.0, .80), (5.5, .14), (8.6, .14), (9.4, .85), (10.4, .40), (12, .34), (OLHA - .4, .34), (OLHA + .7, -2.9), (21.0, -3.1), (VOLTA, .34), (JUCA, .34), (999, .28)); a[0] += ch(t, (0, 0), (OLHA, 0), (OLHA + 1.2, .9), (21, -.3), (VOLTA, 0), (JUCA + .2, 0), (36.4, 1.0), (37.6, .55), (41.6, .35), (42.6, -.5), (43.6, 0), (LINHA, 0), (LINHA + .4, 0), (999, 0))
    if LINHA < t < CAI: a[1] += ch(t, (LINHA, 0), (44.5, 1.5), (45.3, 1.5), (45.9, .05), (47.0, .05), (47.5, -1.3), (48.2, -1.3), (999, 0))
    if t > CAI: a[1] += -1.9 + 1.35 * suave(t, CAI, CAI + .45)
    return c, tuple(a), ch(t, (0, 78), (SOBE, 78), (11.4, 90), (13, 82), (OLHA, 80), (20, 88), (VOLTA, 80), (36, 82), (CAI, 84), (CAI + .6, 98), (999, 98))
K = [(t, olhos(t)) for t in TS]; A_, B_ = [(t, q) for t, q in K if t < BATE], [(t, q) for t, q in K if t >= BATE]
for L, a, b in ((A_, 0, BATE), (B_, BATE, 999)): ep.plano(a, b, *[[(t, q[i]) for t, q in L] for i in range(3)], .35)
ep.tremor(9.5, .8, 2.5); ep.tremor(SOBE, 1.2, 2.2); ep.tremor(BATE, 2.2, 4)
# ---------------------------------------------------------------- Mel e Juca
sk = RAIZ / 'cenas'; MV = boneca(SA, lisa(sk / 'moca/skin.png', SA / 's_mel.png'), 'mel'); mel = brilho(ep, 'mel', MV, luz=13); mel.andar = False; ALT = lambda q: (q[0], q[1] + 60, q[2]); mel.onde = [(t, ALT(mel_p(t))) for t in TS]
for n, d in dict(livre=[2, 0, 24], ponta=[-12, 0, 120], mao=[-80, -6, 10], boca=[-128, -34, 0], aberto=[-10, 0, 84], peito=[-40, -44, -4]).items(): pose('p_' + n, d, [-170, 0, -7])
pose('cai', [-66, -6, 22], [-165, 0, -14])
mel.gestos = [(-1, .9, 'p_ponta'), (.95, 2.3, 'p_mao'), (2.35, 5.4, 'p_livre'), (5.45, 7.3, 'p_aberto'), (7.35, 8.6, 'p_ponta'), (8.65, 9.7, 'p_livre'), (9.75, CAI, 'p_mao'), (CAI + .02, BATE, 'cai'), (BATE, 53.6, 'solto_2'), (53.65, 999, 'festa_2')]
mel.giro = [(0, 184), (5.4, 176), (8.6, 178), (9.0, 160), (9.7, 182), (24, 176), (27, 196), (30.9, 200), (31.3, 184), (35.6, 184), (36.6, 226), (41.5, 222), (43, 190), (44.6, 182), (999, 180)]
mel.olha = [(0, (0, 0)), (2.9, (0, 0)), (3.3, (-13, -12)), (4.9, (-13, -12)), (5.4, (0, 0)), (8.8, (-10, 10)), (9.6, (-16, 0)), (10.4, (0, 0)), (14, (4, 0)), (18.6, (0, 0)), (19.4, (26, 0)), (21.6, (20, 0)), (22.6, (0, 0)), (23.2, (0, 26)), (26.4, (0, 22)), (27.0, (0, -8)), (30.6, (8, -14)), (31.2, (0, 0)), (35.6, (0, 0)), (36.4, (0, 26)), (42.5, (0, 8)), (LINHA, (0, 0)), (44.5, (-18, 0)), (45.4, (-18, 0)), (46.0, (0, 0)), (47.1, (0, 0)), (47.6, (38, 0)), (48.2, (38, 0)), (48.6, (-8, 0)), (999, (0, 0))]
mel.inclina = [(0, 6), (2.3, -5), (5.5, 7), (8.4, -4), (16.8, 0), (24, 10), (27, -9), (31.2, 6), (34, -4), (37, 8), (44, 0), (54, -9), (999, -9)]
mel.cor = [(0, .15), (23.4, .15), (24.3, .9), (30, .9), (31.1, 1), (34.5, 1), (36, .3), (999, .35)]; mel.feliz = [(1.5, 2.2), (7.6, 8.5), (16.9, 18.6), (25.9, 26.9), (48.5, BATE), (53.9, 55.2)]; mel.sem_piscar = [(9.4, 12)]
def solta_perna(t, k, r):
    w = suave(t, SOBE, SOBE + .6) * (t < BATE); f = (t - CAI) if CAI < t < BATE else 0; r['pernas'] = [w * (-16 + 16 * S(t * 1.9)) - 30 * min(1, f), w * (14 + 16 * S(t * 1.9 + 2)) + 26 * min(1, f)]; r['tomba'] = [0, 0, 5.5 * balanco(t) * S(t * 1.3 + .6), 0, 0, 0]
mel.extra = solta_perna
JV = boneca(SA, lisa(sk / 'poderes/juca-skin.png', SA / 's_juca.png'), 'juca', '#d2b6ae', '#1c1a18', semente=48); juca = brilho(ep, 'juca', JV, luz=13); juca.andar = False
def juca_p(t): x, h, z = caminho(t); return V(x + ch(t, (JUCA, 7.5), (37.0, 1.55), (41.4, 1.30), (43.8, -8), (999, -8)), h + 1.32 + .10 * S(t * 2.1), z + 3.3)
pose('acena_j', [-50, 0, 26], [-12, 0, -126]); pose('mostra', [-78, 4, 10], [2, 0, -28]); pose('come', [-112, -26, 0], [2, 0, -28])
juca.onde = [(t, ALT(juca_p(t))) for t in TS]; juca.vivo = [(JUCA, 43.9)]; juca.giro = [(0, 150), (37, 168), (41.5, 180), (43.5, 205), (999, 205)]; juca.gestos = [(JUCA, 37.6, 'oferta_d'), (37.7, 39.1, 'acena_j'), (39.15, 41.5, 'mostra'), (41.6, 42.5, 'come'), (42.55, 44, 'acena_j')]; juca.feliz = [(40.9, 42)]; juca.inclina = [(0, 4), (38.4, 9), (40, -6), (999, -6)]; juca.cor = [(0, .15), (999, .15)]
def senta_(t, k, r): r['pernas'] = [-82 + 6 * S(t * 2), -82 + 6 * S(t * 2 + 1.5)]; r['p'][1] -= .18
juca.extra = senta_
for q in (('mel', 'excl', 9.0, 10.2, .34, 2.02, .24), ('mel', 'veia', 31.25, 33.3, .34, 2.02, .22), ('mel', 'gota', 46.0, 47.4, .32, 2.02, .22), ('mel', 'cora', 54.3, 55.6, .36, 2.02, .24)): icone(ep, *q)
# ---------------------------------------------------------------- a pipa: losango de bloquinhos com carinha, varetas e rabiola
C_ = .125; W_, CI, BA = 8, 7, 12; cel = {}
for v in range(-BA, CI + 1):
    lar = W_ * (1 - (v / (CI + .6) if v >= 0 else -v / (BA + .6)))
    for u in range(-W_, W_ + 1):
        if abs(u) > lar + .3: continue
        borda = abs(u) + 1 > lar + .3 or v == CI or v == -BA; cel[u, v] = 'white_concrete' if borda else ('red_concrete', 'yellow_concrete', 'light_blue_concrete', 'pink_concrete')[(u > 0) + 2 * (v < 0)]
for u, v in ((-3, 1), (-3, 2), (-2, 1), (-2, 2), (2, 1), (2, 2), (3, 1), (3, 2), (-2, -2), (-1, -3), (0, -3), (1, -3), (2, -2)): cel[u, v] = 'black_concrete'
for u, v in ((-3, 2), (2, 2)): cel[u, v] = 'white_concrete'
def faixas():
    o = {}
    for v in range(-BA, CI + 1):
        u = -W_
        while u <= W_:
            c = cel.get((u, v)); a = u
            while u <= W_ and cel.get((u, v)) == c: u += 1
            if c: o.setdefault(c, []).append(((a + u - 1) / 2 * C_, v * C_, (u - a) * C_))
    return o
FX = faixas(); MAO = {}
def mao_mel(t):
    k = round(t * QPS)
    if k not in MAO:
        r = Brilho.quadro(mel, ep, t, min(k, ep.N - 1)); MAO[k] = mao_de(r, 'esquerdo'), mao_de(r)
    return MAO[k]
def pipa(t):
    """centro da pipa, giro e inclinação"""
    if t >= BATE:
        u = max(0, t - 55.2); return None if t < 55.2 else ((PX + .04 + .25 * S(t * 3) * (1 - min(1, u)), -60 + 6.3 - min(5.05, 11 * u * u) + .07 * abs(S((u - .68) * 9)) * math.exp(-(u - .68) * 4) * (u > .68), PZ + 1.32), 180, [-5, 0, 6 + 14 * S(u * 7) * math.exp(-u * 2)])
    if t > LINHA: u = t - LINHA; x, y, z = mao_mel(LINHA - .01)[0]; return None if u > 3 else ((x + .1 + 2.2 * u * u, y + 1.67 + 5 * u * u, z + 1.65 + 2 * u), 180 + 90 * u, [-34, 0, 20 * u])
    x, y, z = mao_mel(t)[0]; g = suave(t, VENTO, 9.6); w = suave(t, 11, 13); return (x - .25 + .20 * S(t * 1.4) + .10 * S(t * 3.1) * g, y + 1.45 + .22 * g + .07 * S(t * 2.3), z + 1.65), 180 + 7 * S(t * 1.2), [-34 - 8 * g + 4 * S(t * 1.9), 0, 8 * S(t * 1.5) + 4 * S(t * 4.3) * g * (1 - w)]
def peca_pipa(c, l):
    v = bonecos.item_solto(SA, 'pipa_' + c, 'minecraft:' + c)
    def f(t, k):
        q = pipa(t); return None if q is None else dict(parado(q[0], q[1], {f'g{i}': peca_em(x, y, 0, 2 * w, 2 * C_, .16) for i, (x, y, w) in enumerate(l)}), tomba=[*q[2], 0, 0, 0])
    ep.objeto('pipa_' + c, v, f)
for c, l in FX.items(): peca_pipa(c, l)
vv = bonecos.item_solto(SA, 'varetas', 'minecraft:dark_oak_planks')
def varetas(t, k):
    q = pipa(t); return None if q is None else dict(parado(q[0], q[1], {'g0': peca_em(0, -2.5 * C_, .06, .09, 2 * 19 * C_, .08), 'g1': peca_em(0, 0, .06, 2 * 16 * C_, .09, .08), 'g2': peca_em(0, -2.5 * C_, -.06, .09, 2 * 19 * C_, .08), 'g3': peca_em(0, 0, -.06, 2 * 16 * C_, .09, .08)}), tomba=[*q[2], 0, 0, 0])
ep.objeto('varetas', vv, varetas)
for s_, c in enumerate(('red_concrete', 'yellow_concrete', 'light_blue_concrete')):
    v = bonecos.item_solto(SA, f'rab{s_}', 'minecraft:' + c)
    def f(t, k, s_=s_):
        q = pipa(t)
        if q is None: return None
        pe = {}
        for i in range(s_, 15, 3): d = (BA + 1.2 + i * 1.05) * C_; pe[f'g{i}'] = peca_em(.10 * i ** .8 * .5 * S(t * 5 - i * .6), -d, .02 * i * S(t * 3.3 - i * .5), .24 if i % 2 else .16, .21, .11, 0, 0, 24 * S(t * 5 - i * .6))
        return dict(parado(q[0], q[1], pe), tomba=[*q[2], 0, 0, 0])
    ep.objeto(f'rab{s_}', v, f)
def fio(a, b, g):
    """linha reta de a até b, feita de um item esticado"""
    d = [q - p for p, q in zip(a, b)]; n = math.sqrt(sum(q * q for q in d)) + 1e-6; cx = max(-1, min(1, d[1] / n)); return peca_em(*[(p + q) / 2 for p, q in zip(a, b)][:2], (a[2] + b[2]) / 2, 2 * g, 2 * n, 2 * g, math.degrees(math.acos(cx)), math.degrees(math.atan2(-d[0], -d[2])), 0)
vl = bonecos.item_solto(SA, 'linha', 'minecraft:white_concrete')
def linha_(t, k):
    if t >= BATE: return None
    a, _ = mao_mel(t); q = pipa(t)
    if t < LINHA: b = [q[0][0] - a[0], q[0][1] - .1 - a[1], q[0][2] - a[2] - .05]; return parado(a, 0, {'g0': fio((0, -.05, 0), b, .02)})
    if q is None: return None                # arrebentou: a linha vai embora presa na pipa
    b = [q[0][n] - a[n] for n in range(3)]; u = min(1, (t - LINHA) * 3); return parado(a, 0, {'g0': fio([v * (.1 + .6 * u) for v in b], b, .02)})
ep.objeto('linha', vl, linha_)
# ---------------------------------------------------------------- seus braços: o esquerdo segura a mão dela
def parte(nome, cortes):
    t = bonecos.Tela(47); im = Image.open(sk / 'voce/skin.png').convert('RGBA'); [t.im.paste(im.crop(c), c[:2]) for c in cortes]; return t.salvar(SA, nome)
def estica(ombro, alvo, lado):
    """braço de quem filma com a mão no alvo, vindo do lado de fora da tela"""
    d = [b - a for a, b in zip(ombro, alvo)]; n = math.sqrt(sum(q * q for q in d)); d = [q / n for q in d]; sx = -math.sqrt(max(1e-6, 1 - d[1] ** 2)); x = math.degrees(math.atan2(sx, -d[1])); y = math.degrees(math.atan2(d[0] / sx, -d[2] / sx)); o = [b - q * .60 for b, q in zip(alvo, d)]
    return dict(p=[o[0] - .31 * lado, o[1] - 1.376, o[2]], giro=0, cabeca=Z9, direito=[x, y, 0] if lado < 0 else Z9, esquerdo=[x, y, 0] if lado > 0 else Z9, pernas=[0, 0], brilho=0, pecas={})
BE, BD = parte('eu_e', ((32, 48, 48, 64), (48, 48, 64, 64))), parte('eu_d', ((40, 16, 56, 32), (40, 32, 56, 48)))
def braco_e(t, k):
    c = ep.camera(t, k)[0]; c = [c[0], c[1] + 1.62, c[2]]; o = [c[0] + .42, c[1] - .55, c[2] + .05]
    if t < BATE: u = encaixa(t - 9.9, 11, 9); m = mao_mel(t)[1]; alvo = [m[0] + .02, m[1] - .03, m[2] + .02]; fora = [o[0] - .05, o[1] - .5, o[2] + .35]; return None if u < .02 else estica(o, [a + (b - a) * u for a, b in zip(fora, alvo)], 1)
    u = suave(t, 54.0, 54.5); return None if u < .02 else estica(o, [c[0] + .30, c[1] - .95 + .55 * u, c[2] + .62], 1)
def braco_d(t, k):
    c = ep.camera(t, k)[0]; c = [c[0], c[1] + 1.62, c[2]]; o = [c[0] - .45, c[1] - .5, c[2] + .05]; u = suave(t, 11.0, 11.5) * (1 - suave(t, 13.4, 13.9)) + suave(t, CAI, CAI + .25) * (t < BATE); return None if u < .02 else estica(o, [c[0] - .42 + .05 * S(t * 15), c[1] - 1.1 + .85 * u + .05 * S(t * 13), c[2] + .60], -1)
ep.objeto('eu_e', BE, braco_e); ep.objeto('eu_d', BD, braco_d)
# ---------------------------------------------------------------- nuvem do Juca, pão, riscos de vento, arco-íris, pétalas na cabeça
NV = [(0, -.18, 0, 1.9, .42, 1.25), (-.75, .0, .1, .8, .5, .9), (.8, -.05, .15, .75, .5, .85), (.1, -.42, .1, 1.3, .3, .9), (-1.15, -.18, .05, .6, .36, .7), (1.2, -.2, .05, .6, .34, .7), (.1, .12, .48, 1.2, .5, .5)]
vn = bonecos.item_solto(SA, 'nuvem', 'minecraft:white_concrete'); ep.objeto('nuvem', vn, lambda t, k: parado([a + b for a, b in zip(juca_p(t), (0, .22, .08))], 180, {f'g{i}': peca_em(x, y, -z, 2 * a, 2 * b, 2 * c) for i, (x, y, z, a, b, c) in enumerate(NV)}) if JUCA <= t < 43.9 else None)
vp = bonecos.item_solto(SA, 'pao', 'minecraft:bread')
def pao(t, k):
    if not JUCA <= t < 43.9: return None
    m = mao_de(juca.quadro(ep, t, k), 'direito'); return parado([m[0], m[1] + .10, m[2] - .10], 180, dict(g0=peca_em(0, 0, 0, .55, .55, .55, 0, 0, 20)))
ep.objeto('pao', vp, pao)
vr = bonecos.item_solto(SA, 'risco', 'minecraft:white_concrete'); RV = [(R.uniform(-5, 5), R.uniform(-3.5, 4), R.uniform(3, 9), R.uniform(0, 1), R.uniform(.9, 2.4)) for _ in range(16)]
def riscos_(t, k):
    sobe = 11 < t < 21; cai = CAI < t < BATE; lado = 21 <= t < CAI and t < LINHA + 3
    if not (sobe or cai or lado or 8.9 < t < 10.6): return None
    c = ep.camera(t, k)[0]; pe = {}
    for i, (x, y, z, f, l) in enumerate(RV):
        u = (t * (1.9 if cai else 1.25 if sobe else .55) + f) % 1; g = min(u, 1 - u) * 2 * .035 + .004
        if cai or sobe: d = (u - .5) * 16 * (1 if cai else -1); pe[f'g{i}'] = peca_em(x, y * .3 + d, z, 2 * g, 2 * l, 2 * g)
        elif i % 2: pe[f'g{i}'] = peca_em((.5 - u) * 18, y, z + 2, 2 * l, 2 * g, 2 * g)
    return parado([c[0], c[1] + 1.62, c[2]], 0, pe)
ep.objeto('riscos', vr, riscos_)
for i, c in enumerate(('red', 'orange', 'yellow', 'lime', 'light_blue', 'blue', 'purple')):
    v = bonecos.item_solto(SA, 'arco' + c, f'minecraft:{c}_concrete'); ra = 74 - i * 1.9; q_ = .6 if JOGO else 1.; pe = {f'g{k}': peca_em(math.cos(a) * ra * q_, math.sin(a) * ra * q_, 0, 2 * 1.9 * q_, 2 * ra * math.pi / 30 * 1.04 * q_, 1.0, 0, 0, -math.degrees(a)) for k, a in enumerate([(k + .5) * math.pi / 30 for k in range(30)])}
    ep.objeto('arco' + c, v, lambda t, k, pe=pe: parado((35.6, -43.6, 114) if JOGO else (46, -66, 190), 0, pe) if 20 < t < BATE else None)
vf = bonecos.item_solto(SA, 'flor', 'minecraft:pink_concrete')
def flor(t, k):
    if t < 53.1: return None
    p = mel_p(t); return parado([p[0], p[1] + 1.93, p[2]], 180, {f'g{i}': peca_em(x, y, z, .16, .05, .16, 0, a, 12) for i, (x, y, z, a) in enumerate(((-.14, 0, -.05, 20), (.1, .01, .06, 50), (.0, .03, -.12, 75), (.2, -.02, -.16, 10), (-.2, 0, .14, 30)))})
ep.objeto('flor', vf, flor)
# ---------------------------------------------------------------- a ilha
m = Mundo(31, 3000); m.jogo = JOGO; r = m.r; F, B = m.F, m.B
def raio_ilha(a): return 84 + 9 * math.sin(a * 3 + 1) + 6 * math.sin(a * 5 + 2) + 3 * math.sin(a * 11)
for z in range(-120, 121):          # fora da ilha é mar; beira de areia
    for x0, x1, d in ((-120, 0, 1), (120, 0, -1)):
        x = x0
        while x != x1 and math.hypot(x - 18, z - 14) > raio_ilha(math.atan2(z - 14, x - 18)): x += d
        if x == x1: F(min(x0, x1), -64, z, max(x0, x1), -61, z, 'air'); continue
        if x != x0: F(min(x0, x - d), -64, z, max(x0, x - d), -61, z, 'air'); F(min(x, x + 3 * d), -61, z, max(x, x + 3 * d), -61, z, 'sand')
for z in range(-60, 84):
    c = round(2.2 * math.sin(z / 9) * min(1, max(0, (abs(z - 4) - 14) / 10)))
    for x in range(-2, 2): B(x + c, -61, z, 'packed_mud' if r.random() < .25 else 'dirt_path')
for z in range(-8, 62, 6):
    for s in ((-1, 1) if z > 3 else (-1,)): m.P.append(f'place feature minecraft:cherry {s * (8 + r.randint(0, 2))} -60 {z + r.randint(-1, 1)}'); m.P.append(f'place feature minecraft:cherry {s * (15 + r.randint(0, 3))} -60 {z + r.randint(-2, 2)}')
# ---- o caminho: canteiros, lampiões, portal, piquenique, riacho com ponte
for z in range(-9, 64):
    c = round(2.2 * math.sin(z / 9) * min(1, max(0, (abs(z - 4) - 14) / 10)))
    for x in (-3, 2): B(x + c, -61, z, r.choice(['moss_block', 'mossy_cobblestone', 'grass_block', 'coarse_dirt']))
    if z % 7 == 3 and not 22 < z < 30:
        for x in (-4, 3): F(x + c, -60, z, x + c, -59, z, 'cherry_fence'); B(x + c, -58, z, 'lantern')
    for x in (-6, -5, 4, 5):
        if z > 2 and not 22 < z < 30: B(x + c, -60, z, r.choice(['pink_petals[flower_amount=4]', 'pink_petals[flower_amount=3]', 'pink_tulip', 'allium', 'peony', 'lily_of_the_valley', 'flowering_azalea', 'oxeye_daisy', 'short_grass', 'cornflower']))
m.portal(15)
for x in range(-24, 25):                                # riacho
    w = round(1.5 * math.sin(x / 5.)); F(x, -61, 25 + w, x, -61, 28 + w, 'water'); [r.random() < .5 and B(x, -61, q + w, r.choice(['moss_block', 'mossy_cobblestone', 'clay'])) for q in (24, 29)]; r.random() < .18 and B(x, -60, 26 + w, 'lily_pad')
F(-4, -60, 22, 3, -60, 31, 'air'); [F(-3, -60 + y, z, 2, -60 + y, z, b) for z, y, b in ((23, 0, 'cherry_stairs[facing=south]'), (24, 0, 'cherry_slab[type=top]'), (25, 1, 'cherry_slab'), (26, 1, 'cherry_slab'), (27, 1, 'cherry_slab'), (28, 1, 'cherry_slab'), (29, 0, 'cherry_slab[type=top]'), (30, 0, 'cherry_stairs[facing=north]'))]
for x in (-4, 3): F(x, -60, 24, x, -60, 29, 'cherry_planks'); F(x, -59, 24, x, -59, 29, 'cherry_fence'); [B(x, -58, z, 'lantern') for z in (24, 29)]
for x in range(-10, -6):                                # piquenique
    for z in range(7, 11): B(x, -60, z, ('white' if (x + z) % 2 else 'pink') + '_carpet')
B(-9, -60, 8, 'cake'); B(-8, -60, 9, 'barrel[facing=up]'); B(-8, -59, 9, 'potted_pink_tulip'); B(-10, -60, 10, 'melon'); B(7, -60, 9, 'cherry_stairs[facing=east]'); B(7, -60, 10, 'cherry_stairs[facing=east]'); B(7, -60, 8, 'barrel[facing=up]'); B(7, -59, 8, 'lantern'); F(8, -60, 12, 10, -60, 12, 'cherry_log[axis=x]'); B(9, -59, 12, 'red_mushroom')
# ---- a vila: ruas de pedra misturada, praça com fonte, feira, horta, moinho
def rua(x0, z0, x1, z1):
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1): B(x, -61, z, r.choice(['stone_bricks'] * 3 + ['mossy_stone_bricks', 'andesite', 'polished_andesite', 'cobblestone', 'gravel']))
rua(14, 30, 66, 32); rua(47, 33, 50, 64); rua(40, 29, 57, 29)
for x, z, l, p, h, pa, md, te, fr in ((17, 20, 8, 7, 4, 'white_terracotta', 'dark_oak', 'dark_prismarine', 1), (29, 19, 9, 8, 5, 'birch_planks', 'spruce', 'mangrove', 1), (53, 19, 8, 7, 4, 'white_terracotta', 'dark_oak', 'crimson', 1), (18, 35, 9, 7, 5, 'calcite', 'dark_oak', 'mangrove', -1), (33, 36, 8, 8, 4, 'white_terracotta', 'spruce', 'dark_prismarine', -1), (54, 37, 9, 7, 5, 'birch_planks', 'dark_oak', 'mangrove', -1), (36, 50, 8, 7, 4, 'calcite', 'spruce', 'crimson', -1), (54, 50, 8, 8, 5, 'white_terracotta', 'dark_oak', 'dark_prismarine', -1)): m.casa_bonita(x, z, l, p, h, pa, md, te, frente=fr)
for x, z in ((15, 29), (27, 33), (44, 29), (52, 33), (64, 29), (46, 40), (51, 47), (46, 56)): m.lampiao(x, z, 3)
F(42, -60, 20, 48, -60, 26, 'stone_brick_slab'); F(43, -61, 21, 47, -61, 25, 'stone_bricks'); F(43, -60, 21, 47, -60, 25, 'quartz_block'); F(44, -60, 22, 46, -60, 24, 'water'); F(45, -60, 23, 45, -58, 23, 'quartz_pillar'); B(45, -57, 23, 'water')   # fonte
m.barraca(42, 34, 'red'); m.barraca(42, 39, 'light_blue'); m.barraca(42, 44, 'yellow'); m.horta(66, 34, 14, 9); m.horta(66, 46, 14, 7); m.moinho(72, 24, 13)
for _ in range(14): B(r.randint(66, 80), -60, r.randint(28, 31), 'hay_block')
for z in range(44, 78):
    for x in range(8, 34):
        if ((x - 20) / 12) ** 2 + ((z - 61) / 14) ** 2 < 1: B(x, -61, z, 'water'); r.random() < .05 and B(x, -60, z, 'lily_pad')
F(20, -60, 46, 21, -60, 58, 'spruce_slab'); F(18, -60, 58, 23, -60, 62, 'spruce_slab'); [F(x, -60, z, x, -59, z, 'spruce_fence') or B(x, -58, z, 'lantern') for x in (18, 23) for z in (58, 62)]
# ---- no céu e no mar: ilhas voadoras, balões, farol, veleiros, ilhotas
m.ilha_voadora(-16, -16, 66, 9, 2); m.ilha_voadora(60, -4, 92, 10, 3); m.ilha_voadora(20, 4, 112, 7, 1); m.ilha_voadora(-44, 0, 96, 8, 2)
m.balao(-2, 0, 58, 'red', 'yellow'); m.balao(52, 4, 62, 'light_blue', 'white'); m.balao(16, -18, 84, 'magenta', 'pink', 4); m.balao(82, -8, 84, 'orange', 'white', 4); m.balao(-36, -22, 46, 'lime', 'white', 4)
m.farol(40, 100, 20)
for x, z, v in ((0, 113, 'red'), (72, 114, 'light_blue'), (98, 92, 'yellow'), (-52, 82, 'pink')): m.barco(x, z, v)
for cx, cz, q in ((-22, 112, 6), (92, 112, 7), (-70, 74, 7), (112, 62, 6)):
    for x in range(cx - q, cx + q + 1):
        for z in range(cz - q, cz + q + 1):
            d = math.hypot(x - cx, z - cz)
            if d < q and abs(z) < 120: F(x, -64, z, x, -61, z, 'sand' if d > q - 2 else 'grass_block')
    m.P.append(f'place feature minecraft:cherry {cx} -60 {cz}')
m.morro(74, 64, 17, 26, .55, .80); m.morro(-44, 52, 20, 24, .6, .85); m.morro(-46, -30, 16, 15, .8, 2.); m.morro(84, 10, 12, 14, .8, 2.)
livre = lambda x, z: abs(x) < 21 and -12 < z < 64 or 12 < x < 84 and 16 < z < 64 or math.hypot(x - 40, z - 100) < 6 or ((x - 20) / 14) ** 2 + ((z - 61) / 16) ** 2 < 1 or abs(x - PX) < 8 and -8 < z - PZ < 12 or math.hypot(x - 18, z - 14) > raio_ilha(math.atan2(z - 14, x - 18)) - 6
for _ in range(430):
    x, z = r.randint(-76, 110), r.randint(-80, 108)
    if not livre(x, z): m.P.append(f'execute positioned {x} 0 {z} positioned over motion_blocking if block ~ ~-1 ~ grass_block run place feature minecraft:' + r.choice(('cherry', 'cherry', 'oak', 'birch', 'oak', 'cherry', 'spruce')) + ' ~ ~ ~')
F(PX - 2, -60, PZ - 3, PX + 1, -58, PZ + 1, 'air')
# o monte de pétalas onde eles caem, embaixo de uma cerejeira
for x in range(PX - 5, PX + 6):
    for z in range(PZ - 3, PZ + 9):
        d = ((x - PX) / 4.6) ** 2 + ((z - PZ - 2.6) / 4.6) ** 2
        if d < .9: B(x, -60, z, 'cherry_leaves[persistent=true]') if d < .75 or r.random() < .5 else None
F(PX - 1, -60, PZ - 2, PX, -60, PZ + 1, 'air')
for x in range(PX - 6, PX + 7):       # embaixo do monte também é pétala
    for z in range(PZ - 4, PZ + 9): B(x, -61, z, 'cherry_leaves[persistent=true]')
for dx, dz in ((-7, 7), (7, 8), (0, 12), (-8, -2), (9, 0)): m.P.append(f'place feature minecraft:cherry {PX + dx} -60 {PZ + dz}')
for _ in range(2600):
    x, z = r.randint(-24, 46), r.randint(-10, 62)
    if not (-5 < x < 4 and z < 15 and -3 < x < 2) and not (abs(x - PX) < 2 and -2 < z - PZ < 2): m.P.append(f'execute if block {x} -61 {z} grass_block if block {x} -60 {z} air run setblock {x} -60 {z} ' + r.choice(['short_grass'] * 6 + [f'pink_petals[flower_amount=4,facing={q}]' for q in ('north', 'south', 'east', 'west')] * 2 + ['allium', 'oxeye_daisy', 'pink_tulip', 'lily_of_the_valley', 'poppy', 'dandelion', 'cornflower']))
ep.cenario = m.fim()
if JOGO:                                  # copia o mundo pronto, bloco por bloco: árvore, casa e flor caem no mesmo lugar
    sys.path.insert(0, str(RAIZ / 'ferramentas/blender')); import mundo as MB_
    MB_.X0 = MB_.Z0 = -120; MB_.NX = MB_.NZ = 241; W3 = MB_.Mundo(ep.cenario); C3 = [f'{n}[' + ','.join('='.join(q) for q in p) + ']' if p else n for n, p in W3.nomes]; P3 = ['carregar 15', f"time set {os.environ.get('HORA', 3000)}", 'weather clear', 'kill @e[type=!player]']
    for y in range(W3.g.shape[1]):
        for z in range(241):
            l = W3.g[:, y, z]; c_ = [0] + [i for i in range(1, 241) if l[i] != l[i - 1]] + [241]
            for a, b in zip(c_, c_[1:]):
                if l[a] and not (y < 3 and C3[l[a]] == 'bedrock'): P3.append(f'fill {a - 120} {y - 64} {z - 120} {b - 121} {y - 64} {z - 120} {C3[l[a]]}' if b - a > 1 else f'setblock {a - 120} {y - 64} {z - 120} {C3[l[a]]}')
    ep.cenario = P3 + ['gamemode spectator @a', 'kill @e[type=item]']; print(len(P3), 'comandos de bloco')
    ep.hora = [(0, int(os.environ.get('HORA', 3000)))]
(SA / 'colorido.json').write_text(json.dumps(dict(shader=dict(onda=.30, sombra=(.53, .59, .74)), claro=1.14, raio=120, mar=-61.35, nuvem=-60 + 39, nevoa=[90, 260], nuvem_de=[40, 90], sem_sombra=['eu_e', 'eu_d'], item=dict(pipa_red=1.7, pipa=1.42, rab0=1.5, rab=1.25, flor=1.3, nuvem=1.18, arco=1.2, linha=1.2))))
# ---------------------------------------------------------------- pétalas no vento e a explosão da queda
PET = []
def petala(t, x, y, z, vx, vy, vz): PET.append((t, x, y, z, vx, vy, vz, zlib.crc32(f'{t}{x}'.encode()))) if JOGO and t >= BATE else ep.ev(t, f'particula cherry_leaves {x:.2f} {y - 60:.2f} {z:.2f} {vx:.3f} {vy:.3f} {vz:.3f}')
for i in range(150): t = i * .07; petala(t, R.uniform(-4, 5), R.uniform(1.5, 5), R.uniform(1.5, 10), -.02 - .10 * (t > VENTO), -.02, 0)
for i in range(70): t = VENTO + i * .025; petala(t, R.uniform(2, 6), R.uniform(.2, 3), R.uniform(1, 6), -R.uniform(.25, .5), R.uniform(.0, .10), 0)
for i in range(60): t = 12.4 + i * .03; x, h, z = caminho(t); petala(t, x + R.uniform(-3, 3), h + R.uniform(1, 5), R.uniform(1, 5), R.uniform(-.1, .1), .02, 0)
for i in range(200): t = BATE + R.uniform(0, .35); a = R.uniform(0, 6.28); f_ = i < 50; petala(t, PX + (R.choice((-1, 1)) * R.uniform(.75, 1.5) if f_ else R.uniform(-1.6, 1.6)), R.uniform(.3, 1.6), PZ + (R.uniform(1.1, 2.4) if f_ else R.uniform(2.6, 5)), (1 if f_ else 1) * math.cos(a) * R.uniform(.02, .22), R.uniform(.05, .34), math.sin(a) * R.uniform(.02, .2))
for i in range(60): t = BATE + .6 + i * .1; petala(t, PX + R.uniform(-3, 3), R.uniform(2.5, 4.5), PZ + R.uniform(2.9, 6), 0, -.02, 0)
for i in range(70): a = R.uniform(0, 6.28); petala(53.1 + R.uniform(0, .12), PX + .1, 1.0, PZ + 2.7, math.cos(a) * R.uniform(.05, .2), R.uniform(.1, .3), abs(math.sin(a)) * .15)
if JOGO:                                  # a pétala do jogo ignora o impulso: na queda elas são objetos, com a mesma conta do Blender
    def petalas(t, k, m_):
        pe = {}
        for i, (t0, x, y, z, vx, vy, vz, h) in enumerate(PET2):
            if i % 6 != m_: continue
            vida = 3 * (.7 + .6 * (h % 100) / 100); u = t - t0
            if not 0 <= u < vida: continue
            n = u * 20; f = (1 - .86 ** n) / .14; g = .17 * (.8 + .5 * (h // 100 % 100) / 100) * min(1, 3 * (1 - u / vida)); yy = y + vy * f - .02 * n
            if yy < .05: continue
            pe[f'g{i}'] = peca_em(x + vx * f - PX + .05 * S(u * 5 + h % 7), yy, z + vz * f - PZ, g, g, .15, 50 * S(u * 3 + h % 9), 60 * S(u * 2.3 + h % 11), (h // 7 % 360) + 90 * u)
        return parado((PX, -60, PZ), 0, pe) if pe else None
    PET2 = PET + [(t_, x_ + R.uniform(-.5, .5), y_, z_ + R.uniform(0, .4), vx_ * R.uniform(.7, 1.5), vy_ * R.uniform(.7, 1.4), vz_, zlib.crc32(f'{i_}b'.encode())) for i_, (t_, x_, y_, z_, vx_, vy_, vz_, _) in enumerate(PET)]
    PETALA = dict(pink_dye=0, magenta_dye=1, red_dye=2, white_dye=3, purple_dye=6, orange_dye=10)          # o pacote da cena troca o desenho destes itens pela pétala da cerejeira do jogo
    for m_, it_ in enumerate(PETALA): ep.objeto(f'petalas{m_}', bonecos.item_solto(SA, f'petalas{m_}', 'minecraft:' + it_), lambda t, k, m_=m_: petalas(t, k, m_))
# ---------------------------------------------------------------- som
n_ = som.g.normal(0, 1, len(som.n)); som.seco += passa(n_, 'band', [260, 1100]) * som.curva((0, .003), (VENTO, .004), (9.6, .05), (12, .034), (20, .026), (30, .014), (CAI, .018), (CAI + .8, .07), (BATE, .085), (BATE + .1, .003), (DUR, .003)) * (.75 + .25 * np.sin(som.n * 2.1))
j('random/pop', .1, .1); [vupt(som, t, .05, 400, 2600, .5) for t in (VENTO, 9.5)]; vupt(som, SOBE, .09, 300, 3000, .6); vupt(som, OLHA, .05, 200, 1800, .5); som.batida(SOBE + .05, .35, 60, .8); [j('block/azalea_leaves/break' + str(1 + i % 5), 12.5 + i * .16, .10) for i in range(7)]
d = D(.5); som.por(np.sin(2 * np.pi * np.cumsum(190 + 60 * np.sin(2 * np.pi * 30 * d) * np.exp(-d * 9)) / SR) * np.exp(-d * 7) * .30, LINHA, 1, .5); d = D(BATE - CAI); som.por(np.sin(2 * np.pi * np.cumsum(1500 * np.exp(-d * .55) + 30 * np.sin(2 * np.pi * 6 * d)) / SR) * .045 * np.minimum(1, d * 4), CAI, 1, .4)
som.batida(BATE, .9, 46, 1.4); [j('block/azalea_leaves/break' + str(1 + i % 5), BATE + i * .07, .16) for i in range(8)]; j('random/pop', 53.1, .2); j('random/eat1', 41.7, .14); j('random/eat2', 42.1, .12); vupt(som, 55.2, .05, 300, 1500, .6); som.batida(55.95, .4, 70, .7); som.sino(OLHA + .9, (784, 1046, 1318), .045, 1.6, 2.6)
def musica():
    tr = trilha.Trilha(DUR, 9); nt = trilha.nt; A = dict(C=('C4', 'E4', 'G4'), F=('C4', 'F4', 'A4'), G=('B3', 'D4', 'G4'), a=('C4', 'E4', 'A4')); bx = dict(C='C3', F='F2', G='G2', a='A2')
    p = tr.parte(0, VENTO + .9, 118, .070)
    for i, c in enumerate('CaFGC'): [p.toca('pizz', 4 * i + q, bx[c] if q % 2 == 0 else A[c][0], .4, 76) for q in range(4)]; [p.toca('pizz', 4 * i + q + .5, A[c], .3, 50) for q in range(4)]
    p.linha('clarinete', 0, [('G4', 1), ('E4', .5), ('G4', .5), ('C5', 1.5), ('B4', .5), ('A4', 1), ('C5', .5), ('A4', .5), ('E4', 2), ('F4', 1), ('A4', .5), ('C5', .5), ('D5', 1), ('C5', 1), ('B4', 1), ('G4', 1), ('D4', 1), ('G4', 1)], 70)
    p = tr.parte(9.6, OLHA + .3, 150, .085, True); [p.toca('tremolo', i * 4, (('C4', 'G4'), ('D4', 'A4'), ('E4', 'B4'), ('F4', 'C5'), ('G4', 'D5'), ('A4', 'E5'))[min(5, i)], 4, 58 + 8 * i) for i in range(6)]; [p.toca('timpano', q * 2, 'C2' if q % 2 == 0 else 'G2', 1, 62 + 3 * q) for q in range(11)]; p.linha('xilofone', 0, [(nt('C5') + (q % 8) * 2 + q // 8 * 2, .5) for q in range(44)], 50, .8)
    p = tr.parte(OLHA + .6, LINHA, 84, .105); T_ = 'CGaFCGaFC'; M = [('G4', 2), ('C5', 1), ('D5', 1), ('D5', 2), ('B4', 2), ('C5', 1.5), ('E5', .5), ('G5', 2), ('F5', 1), ('E5', 1), ('C5', 2), ('G4', 2), ('E5', 1), ('D5', 1), ('D5', 2), ('G5', 2), ('E5', 1.5), ('D5', .5), ('C5', 2), ('A4', 2), ('C5', 2)]
    for i, c in enumerate(T_): p.toca('cordas_l', 4 * i, A[c], 4.05, 56); p.toca('contrabaixo', 4 * i, bx[c], 3.8, 66); [p.toca('harpa', 4 * i + q * .5, nt(A[c][(0, 1, 2, 1)[q % 4]]) + (12 if q > 3 else 0), 1, 54) for q in range(8)]
    p.linha('violino', 0, [(nt(n) + 0, d) for n, d in M], 78, 1.02); p.linha('celesta', 0, [(nt(n) + 12, d) for n, d in M], 40, 1.1)
    p = tr.parte(CAI, BATE, 176, .10, True); p.linha('xilofone', 0, [(nt('C6') - q, .25) for q in range(40)], 70, .8); p.toca('tremolo', 0, ('C4', 'F#4', 'A4'), 9, 84)
    p = tr.parte(53.1, DUR, 126, .09); [p.toca('pizz', q, n, .4, 84) for q, n in enumerate(('C3', 'E4', 'G3', 'E4', 'C3', 'G4', 'C3'))]; p.linha('clarinete', 0, [('G4', .5), ('C5', .5), ('E5', .5), ('G5', 1), ('E5', .5), ('G5', 1.5), ('C5', 2)], 78)
    tr.grava(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS], .5)
if os.environ.get('TESTE'): exec(open(__file__.replace('pipa.py', 'teste_movimento.py')).read())          # os 10 primeiros segundos com outro movimento
musica(); ep.camadas = dict(brilho=.30, cor='eq=gamma=1.0:saturation=1.06:contrast=1.02'); legendas(ep)
def arruma(l):
    """fala do Shed: abaixo do rosto dela; frase comprida vira duas linhas com letra grande"""
    if 'pos(540,1152)' not in l: return l
    c, t = l.rsplit('}', 1); cedo = '0:00:02' in l[:24] or '0:00:04' in l[:24]; w = t.split(' ')
    if len(t) > 14: m = min(range(1, len(w)), key=lambda q: abs(len(' '.join(w[:q])) - len(t) / 2)); t = ' '.join(w[:m]) + chr(92) + 'N' + ' '.join(w[m:]); v = iter((70, 70, 104, 104, 96, 96)); c = re.sub(r'(fsc[xy])[0-9]+', lambda q: q[1] + str(next(v)), c)
    return c.replace('pos(540,1152)', 'pos(540,%d)' % (1610 if cedo else 1420)) + '}' + t
import re
L_ = SA / 'legenda.ass'; L_.write_text('\n'.join(map(arruma, L_.read_text().splitlines())) + '\n')
ep.grava(SHADER + 'TM_EXPOSURE=1.45\nSUN_ANGLE=40\nATM_MORNING_I=1.20\nATM_NOON_I=1.20\nT_SATURATION=1.30\nT_VIBRANCE=1.40\nTM_DARK_DESATURATION=0.00\nATM_FOG_DISTANCE=180\nAMBIENT_MULT=120\nWATERCOLOR_G=110\nWATERCOLOR_B=120\nWATER_FOG_MULT=100\n' + os.environ.get('SH_EXTRA', '').replace(',', '\n') if JOGO else '', eco=.10)
if JOGO:
    cj = json.loads((SA / 'cena.json').read_text()); cj['mar'] = True
    for n, a in cj['atores'].items():
        if a['visual'].get('item') and not n.startswith(('pipa', 'nuvem', 'arco', 'petalas')): a['visual']['apagado'] = True          # sem brilho próprio: quem ilumina é o sol do shader
    (SA / 'cena.json').write_text(json.dumps(cj))
    (SA / 'tons.json').write_text(json.dumps([[BATE, DUR + 1, .80, 1.0, 1.0, [1.05, 1.03, 1.0]]]))          # a queda é na sombra da árvore: clareia
    import zipfile; pk_ = SA / 'pacote/assets/minecraft/textures/block'; pk_.mkdir(parents=True, exist_ok=True); (SA / 'pacote/pack.mcmeta').write_text('{"pack": {"pack_format": 34, "description": "cores da cena"}}')          # cerejeira mais rosa, igual à do Blender
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as z_:
        pi_ = SA / 'pacote/assets/minecraft/textures/item'; pi_.mkdir(parents=True, exist_ok=True)
        for it_, n_p in PETALA.items(): q_i = Image.new('RGBA', (16, 16)); q_i.paste(Image.open(z_.open(f'assets/minecraft/textures/particle/cherry_{n_p}.png')).convert('RGBA').resize((15, 15), 0), (0, 0)); q_i.save(pi_ / f'{it_}.png')
    with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as z_, z_.open('assets/minecraft/textures/block/cherry_leaves.png') as f_: a_ = np.array(Image.open(f_).convert('RGBA'), float)
    a_[..., :3] *= (.97, .66, .86); Image.fromarray(a_.clip(0, 255).astype('uint8')).save(pk_ / 'cherry_leaves.png')
