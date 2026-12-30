"""Foto de perfil: Mel, Shed, Juca e o Cleber em poses diferentes. Uso: foto_perfil.py <pasta> [recorte]
"recorte" troca o cenário por uma parede verde e apaga os bonecos na segunda metade: a diferença entre as duas dá o contorno exato de cada um."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
REC = len(sys.argv) > 2; NP = 5; ep = Episodio('foto', sys.argv[1], NP * (2 if REC else 1), 3); ep.V = RAIZ / 'cenas/amigo/vozes'; SA = ep.saida; ep.hora = [(0, 4600)]
ep.som.trilhas['nada'] = np.zeros_like(ep.som.seco)
Y = -40; G = {}
def bra(n, d, e): GESTOS[n] = lambda t: (d, e)
bra('ergue', [-172, 0, 10], [-172, 0, -10]); bra('tchau_d', [-160, 0, -20], [-8, 0, -8]); bra('tchau_e', [-8, 0, 8], [-160, 0, 20]); bra('paz_d', [-146, 0, -26], [-10, 0, -8]); bra('joia_e', [-10, 0, 8], [-146, 0, 26]); bra('abraca_b', [-66, -34, 0], [-66, 34, 0]); bra('selfie', [-10, 0, 8], [-96, 6, -20]); bra('bochecha', [-122, -26, 0], [-122, 26, 0]); bra('viva', [-162, 0, -24], [-162, 0, 24]); bra('cint', [-6, 0, 40], [-6, 0, -40]); bra('ofer', [-84, -14, 0], [-84, 14, 0]); bra('mostra_c', [-150, 0, 6], [-8, 0, -20])
# pose: (câmera, alvo, lente, mel, shed, juca, cleber); boneco = (x, y, z, giro, cabeça [cima, lado, tomba], gesto, corado, olho fechado, boca)
P = [((0, 2.28, -3.4), (0, 2.30, 0), 46, (.46, 0, 0, 176, (-2, -6, 9), 'tchau_d', 1, 0, .5), (-.46, 0, 0, 184, (-2, 6, -9), 'tchau_e', 0, 0, .5), (0, .62, .62, 180, (2, 0, 0), 'ergue', 0, 1, .9), (0, 2.66, .60, 180, 1.0, 0)),
     ((0, 2.16, -3.3), (0, 2.12, 0), 42, (.44, 0, 0, 174, (-2, -8, 10), 'paz_d', 1, 1, .4), (-.44, 0, 0, 186, (-2, 8, -10), 'joia_e', 0, 0, .5), (0, .98, .66, 180, (4, 0, -7), 'abraca_b', 0, 0, .9), (0, 1.74, .16, 180, .72, 0)),
     ((.05, 2.2, -2.7), (0, 2.12, 0), 58, (.42, 0, .15, 172, (-8, -10, 14), 'paz_d', 1, 0, .4), (-.46, 0, -.1, 190, (-8, 10, -8), 'selfie', 0, 0, .8), (.02, .52, .85, 180, (-6, 0, 12), 'viva', 0, 1, 1.0), (.02, 2.56, .85, 180, .8, 12)),
     ((0, 1.95, -3.5), (0, 1.86, 0), 43, (.60, 0, .1, 172, (-2, -10, 12), 'tchau_d', 1, 1, .4), (-.60, 0, .1, 188, (-2, 10, -12), 'tchau_e', 0, 0, .6), (0, .62, .70, 180, (2, 0, 0), 'viva', 0, 0, .9), (0, .82, -.42, 180, .86, 0)),
     ((.55, 1.75, -3.1), (0, 2.16, 0), 47, (.44, 0, -.15, 172, (-6, -6, 10), 'tchau_d', 1, 1, .6), (-.46, 0, 0, 182, (-6, 0, -9), 'viva', 0, 0, .8), (0, .66, .60, 176, (-4, 0, 0), 'ergue', 0, 1, 1.0), (0, 2.70, .58, 176, 1.0, -8))]
pose = lambda t: P[min(NP - 1, int(t % NP))]; some = lambda t: REC and t >= NP
for i in range(NP * (2 if REC else 1)): c, m, f = P[i % NP][:3]; ep.plano(i, i + 1, (c[0], c[1] + Y, c[2]), (m[0], m[1] + Y, m[2]), f, 0)
SK = RAIZ / 'cenas/elementos/skins'
def poe(nome, vis, j):
    a = ep.ator(nome, vis); vis['luz'] = 15 if REC else 12; a.andar = False
    def ex(t, k, r):
        x, y, z, g, cab, ge, cor, fe, bo = pose(t)[j]; r['p'] = [x, Y + y, z] if not some(t) else [0, -300, 0]; r['giro'] = g; r['cabeca'] = list(cab); d, e = GESTOS[ge](t); r['direito'], r['esquerdo'] = list(d), list(e); r['respira'] = .3; r['pernas'] = [0, 0]; pe = r['pecas']
        if ge == 'ergue': pe['direito'] = E(1.24, rx=-177, rz=5); pe['esquerdo'] = E(1.24, rx=-177, rz=-5)
        pe.update(fechD=on(fe), fechE=on(fe), corF=E(1, sx=cor * fe), corA=E(1, sx=cor * (1 - fe)), gota=E(1, sx=.005), boca=E(bo, sx=1.0, dy=-.2), sobD=E(1, dy=-.45, rz=-6), sobE=E(1, dy=-.45, rz=6))
    a.extra = ex
poe('mel', bonecos.moca(SA, RAIZ / 'cenas/moca/skin.png'), 3); poe('shed', bonecos.voce_novo(SA, RAIZ / 'cenas/voce/skin.png'), 4); poe('juca', bonecos.juca_novo(SA, RAIZ / 'cenas/poderes/juca-skin.png'), 5)
def cle(t, k):
    if some(t): return None
    x, y, z, g, s, rz = pose(t)[6]; r = parado((x, Y + y, z), g, dict(balde=E(s, sx=s, sz=s, rz=rz), peixe=E(1, dy=1.2), sD=E(1, rz=22), sE=E(1, rz=-22), oD=E(1), oE=E(1), boca=E(1))); return r
CV = bonecos.cleber(SA); CV['luz'] = 14; ep.objeto('cleber', CV, cle)
m = Mundo(9, 3300); F, B_ = m.F, m.B; r = m.r
if REC: F(-30, Y - 12, 6, 30, Y + 22, 6, 'lime_concrete')
else:
    from festa import festa; festa(ep, m, Y)
ep.cenario = m.fim(); ep.grava('XLIGHT_R=1.15\nXLIGHT_G=1.08\nXLIGHT_B=1.10\nTM_EXPOSURE=1.20\n')
