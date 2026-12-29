"""O ZUMBI VOLTOU E TROUXE A FAMÍLIA · aluguel, parte 2: tomada única dentro da casinha, vendo o corpo do Shed. Filmado no jogo com shader."""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
from PIL import Image, ImageDraw, ImageFont
DUR = 82.8; ep = Episodio('aluguel2', sys.argv[1], DUR, 31); som = ep.som; SA = ep.saida; SKIN = RAIZ / 'cenas/voce/skin.png'; j = som.do_jogo
CORES.update(zumbi=('#2f7d32', .83), dragao=('#6a1fb0', .80))
# ---------------- falas e marcos
BUM, LISTA, FAM, VOVO, BEBE, CREE, INCHA, KAME, APAGA, BATE_B, PAPEL, FOGE, VOLTA, DA, TUM, TETO, ESPIA = .35, 7.35, 24.45, 26.3, 28.2, 31.2, 39.9, 41.3, 46.1, 51.0, 52.6, 62.85, 65.8, 67.3, 69.0, 70.9, 77.5
FALAS = [('zumbi', .75, 'z', 0, 1.75), ('eu', 2.7, 'e', 0, 1.72), ('zumbi', 4.6, 'z', 3.08, 5.5), ('zumbi', 8.95, 'z', 6.88, 11.0), ('eu', 13.3, 'e', 2.84, 4.62), ('zumbi', 15.1, 'z', 11.52, 13.08), ('eu', 16.75, 'e', 5.6, 7.3), ('zumbi', 19.0, 'z', 14.2, 16.45), ('zumbi', 21.6, 'z', 17.54, 20.44), ('zumbi', FAM, 'z', 20.45, 22.3),
         ('eu', 34.2, 'e', 8.27, 10.2), ('zumbi', 36.4, 'z', 22.7, 26.1), ('eu', KAME, 'e', 11.0, 15.5), ('zumbi', 47.3, 'z', 26.56, 29.45), ('eu', 54.5, 'e', 16.42, 19.85), ('eu', 59.8, 'e', 20.26, 22.5), ('zumbi', 62.0, 'z', 29.86, 30.65), ('zumbi', FOGE, 'z', 30.78, 32.1), ('dragao', 73.0, 'd', .3, 5.45), ('zumbi', 78.0, 'z', 32.47, 37.05)]
for f in FALAS: ep.fala(*f, *((.17, .3) if f[0] == 'dragao' else (.13, .16)))
ep.hora = [(0, 2300), (99, 2300)]; H = lambda x, y, z: (x, y - 60, z)
# ---------------- câmera: sentado no sofá de feno; levanta no Kamehameha
SENTA, PE = H(.5, 1.66, 2.0), H(.5, 1.70, 2.75)
CAM = [(0, H(.5, 1.6, 1.9)), (BUM, H(.5, 1.6, 1.95)), (BUM + .22, H(.5, 1.66, 1.72)), (1.2, SENTA), (KAME - .1, SENTA), (KAME + .6, PE), (APAGA, PE), (46.6, H(.5, 1.68, 2.8)), (99, PE)]
Z_ = 5.0
ALVO = [(0, H(.5, 1.25, 8)), (BUM, H(.5, 1.3, 8)), (BUM + .15, H(.55, 1.7, 8)), (.8, H(.5, 1.2, 6)), (4.4, H(.5, 1.3, 5.2)), (5.6, H(.5, 1.3, 5.6)), (6.3, H(.3, 1.35, 8)), (7.2, H(.4, 1.15, 6)), (7.9, H(.5, .35, 5.2)), (9.0, H(.5, .02, 3.6)), (10.9, H(.5, .02, 3.6)), (11.6, H(.5, 1.2, 5)), (18.6, H(.5, 1.3, 5)), (20.9, H(.5, 1.3, 5)), (22.4, H(.5, 1.3, 5)), (24.4, H(.6, 1.3, 7)), (26.2, H(.3, 1.05, 9.5)), (27.6, H(-.4, 1.0, 8.2)), (28.6, H(-1.5, .9, 6.6)), (29.3, H(-1.0, .85, 6.6)), (29.8, H(.1, .75, 6)), (30.6, H(.3, .7, 4)), (31.0, H(-.6, .75, 4.6)),
        (31.7, H(.2, 1.05, 8)), (32.6, H(.25, 1.2, 8.5)), (35.8, H(.2, 1.3, 6.6)), (36.5, H(.95, 1.3, 4.7)), (39.4, H(.85, 1.3, 4.8)), (INCHA + .2, H(.2, 1.2, 6.6)), (KAME, H(.2, 1.2, 6.6)), (KAME + .7, H(.4, 1.15, 6)), (44, H(.45, .95, 5.0)), (APAGA, H(.48, .85, 4.8)), (47.0, H(.5, 1.0, 4.8)), (47.7, H(.7, 1.35, 5)), (50.4, H(.7, 1.35, 5)), (BATE_B + .1, H(2.0, .8, 6.5)), (51.7, H(1.8, 1.0, 6.0)), (PAPEL, H(.6, .95, 3.6)), (53.4, H(.5, .80, 3.42)), (57.2, H(.5, .80, 3.42)), (58.0, H(.6, 1.3, 5)), (62.5, H(.6, 1.35, 5)),
        (63.6, H(.2, 1.1, 8)), (65.6, H(.6, 1.05, 9)), (66.6, H(.5, 1.0, 6.6)), (DA, H(.5, .95, 4.4)), (DA + .5, H(.5, .85, 4.0)), (68.3, H(.5, 1.0, 5.4)), (TUM + .15, H(.4, 1.3, 7)), (70.0, H(.6, 2.6, 7)), (TETO, H(.5, 3.4, 7)), (72.2, H(.5, 4.6, 8)), (73.0, H(.5, 4.35, 8)), (76.9, H(.5, 4.2, 8)), (77.8, H(.9, 1.35, 8.5)), (99, H(.9, 1.4, 8.5))]
FOV = [(0, 74), (BUM + .2, 88), (1.3, 76), (2.6, 72), (4.6, 74), (6.4, 66), (7.4, 78), (9.0, 70), (10.8, 60), (11.7, 72), (18.8, 70), (20.8, 60), (21.7, 76), (24.5, 82), (27.0, 74), (28.6, 66), (29.6, 80), (31, 80), (32.6, 70), (34.0, 58), (36.0, 56), (36.6, 72), (39.3, 64), (INCHA + .3, 62), (40.9, 78), (KAME + .6, 84), (45.4, 90), (APAGA + .1, 82), (47.6, 74), (50.2, 62), (51.0, 80), (PAPEL, 78), (53.6, 70), (57.0, 56), (58.0, 72), (59.5, 60), (59.9, 74), (62.4, 60), (FOGE, 84), (66, 72), (68.5, 74), (TETO, 84), (72.6, 88), (76.6, 80), (77.8, 60), (80.6, 54), (99, 54)]
ep.plano(0, 99, CAM, ALVO, FOV, .75)
for q in ((BUM, 4.6, 3.6), (.95, 1.0, 8), (INCHA + 1.0, 1.2, 6), (BATE_B + .12, 1.1, 7), (TUM, 2.4, 5), (TUM + .7, 3.0, 5), (TUM + 1.4, 3.6, 5), (TETO, 3.2, 2.2), (73.0, 1.6, 1.2), (75.3, 1.8, 1.3)): ep.tremor(*q)
# ---------------- a família zumbi
def base_zumbi(sem, roupa=None, calca=None):
    t = bonecos.Tela(sem); im = bonecos.do_jogo('zombie/zombie'); bonecos.espelha(im, (40, 16), (32, 48), 4, 12, 4); bonecos.espelha(im, (0, 16), (16, 48), 4, 12, 4); t.im.paste(im, (0, 0))
    if roupa: t.tudo('corpo', roupa); [t.pinta(p, roupa, 0, 8) for p in ('direito', 'esquerdo')]; [t.pinta(p, roupa, lados=('cima',)) for p in ('direito', 'esquerdo')]
    if calca: [t.pinta(p, calca, 0, 9) for p in ('pdireita', 'pesquerda')]
    for n, x in (('fechD', -3), ('fechE', 1)): t.peca(n, 'cabeca', '#5d8245', (0, 0, -.12), (2, 1, 1), (x, -4, -4), infla=.02)
    for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cabeca', '#2c4420', (0, -.5, -.4), (2, 1, 1), (x, -4.6, -4), infla=-.12)
    for n, x in (('luzD', -2.9), ('luzE', 1.1)): t.peca(n, 'cabeca', '#f4fff0', (0, 0, -.05), (.7, .7, .6), (x, -3.95, -4))
    t.peca('boca', 'cabeca', '#241010', (-1.5, 0, -.15), (3, 1, 1), (0, -2, -4), infla=-.02); t.peca('dentes', 'boca', '#d9d3a8', (-1, 0, -.22), (1, 1, 1), infla=-.25)
    return t
t = base_zumbi(71)
t.peca('gravata', 'corpo', '#b3202c', (-1, 0, -2.5), (2, 2, 1)); t.peca('gravata2', 'gravata', '#c22f2f', (-.9, 2, -2.45), (1.8, 6, .8)); t.peca('gola', 'corpo', '#e9e6dc', (-3, -.3, -2.35), (6, 1, 1), infla=-.05); t.peca('bolso', 'corpo', '#23a08f', (1.2, 3, -2.3), (2, 2, 1), infla=-.1); t.peca('caneta', 'bolso', '#ffd21f', (1.4, 2.0, -2.45), (.5, 2, .7))
t.peca('tabua', 'esquerdo', '#8a5a30', (-3.6, -.5, -5), (8, .8, 10.5), (1, 11, -1.5)); t.peca('folha', 'tabua', '#f6ecd2', (-3.1, -.75, -4.4), (7, .5, 9)); t.peca('presilha', 'tabua', '#b9bfc4', (-1.2, -1.2, 4.2), (3, 1, 1.4))
ZV = t.salvar(SA, 'zumbi'); ZV['luz'] = -1
t = base_zumbi(72, '#8d5aa8', '#6d4486')
t.peca('cab1', 'cabeca', '#e8e6ea', (-4.4, -8.7, -3.4), (8.8, 3, 8)); t.peca('cab2', 'cabeca', '#dcdae0', (-4.4, -6, .4), (8.8, 5, 4.1)); t.peca('coque', 'cabeca', '#f3f1f5', (-2, -2, -1), (4, 4, 3.4), (0, -8.2, 3.6), giro=(24, 0, 0)); t.peca('franja', 'cabeca', '#e8e6ea', (-4.3, -8.6, -4.5), (8.6, 1.6, 1.4)); t.peca('laco', 'coque', '#ff7fa8', (-2.3, 1.2, -1.2), (4.6, 1, 3.8))
for n, x in (('aroD', -3.6), ('aroE', .4)):
    t.peca(n, 'cabeca', '#f3d27a', (0, 0, -.9), (3, 1, 1), (x + .1, -4.9, -4), infla=-.33); t.peca(n + 'b', n, '#f3d27a', (0, 2.4, -.9), (3, 1, 1), infla=-.33); t.peca(n + 'c', n, '#f3d27a', (-.6, .5, -.9), (1, 2.4, 1), infla=-.33); t.peca(n + 'd', n, '#f3d27a', (2.6, .5, -.9), (1, 2.4, 1), infla=-.33)
t.peca('ponte', 'aroD', '#f3d27a', (3, 1, -.9), (1, 1, 1), infla=-.36)
t.peca('xale', 'corpo', '#ff9fc0', (-4.6, -.5, -2.7), (9.2, 4, 5.4)); t.peca('xale2', 'xale', '#f47fa8', (-4.2, 3.3, -2.8), (8.4, 1, 5.6)); t.peca('broche', 'xale', '#ffd21f', (-.8, 1.4, -3.3), (1.6, 1.6, 1)); t.peca('saia', 'corpo', '#7c4c96', (-4.6, 9, -2.9), (9.2, 6, 5.8)); t.peca('barra', 'saia', '#f3e9f7', (-4.7, 14.4, -3), (9.4, .8, 6))
t.peca('bengala', 'direito', '#7a4a22', (-.5, 0, -.5), (1, 13, 1), (-1, 9, -1.2), giro=(-20, 0, 0)); t.peca('cabo_b', 'bengala', '#8d5a2c', (-.5, -.6, -3), (1, 1, 3.4))
VV = t.salvar(SA, 'vovo', .94); VV['luz'] = -1
t = base_zumbi(73, '#6fc3e8', '#4a9cc6')
t.peca('chupeta', 'cabeca', '#ff5b8f', (-1.3, -.8, -1), (2.6, 1.8, .8), (0, -1.6, -4)); t.peca('argola', 'chupeta', '#ffd21f', (-.6, -.5, -1.5), (1.2, 1.2, .8)); t.peca('mecha', 'cabeca', '#2c4420', (-.5, -3, -.5), (1, 3, 1), (0, -8, 0), giro=(0, 0, 14)); t.peca('babador', 'corpo', '#ffffff', (-3, 0, -2.5), (6, 5, 1)); t.peca('mancha', 'babador', '#7fd06a', (-1, 1.6, -2.7), (2.4, 1.6, 1))
BV = t.salvar(SA, 'bebe', .52); BV['luz'] = -1
GESTOS.update(prancheta=lambda t: ([-20 + 8 * S(t * 3), 0, 6], [-62 + 2 * S(t * 2), 16, 0]), braco_aberto=lambda t: ([-60 + 8 * S(t * 5), 0, 58], [-62, 16, 0]), mostra_tras=lambda t: ([-86 + 6 * S(t * 6), 72, 0], [-62, 16, 0]), solta_lista=lambda t: ([-70 - 60 * suave(t, 0, .3) + 90 * suave(t, .32, .6), 0, 0], [-62, 16, 0]), conta=lambda t: ([-52 + 30 * abs(S(t * 2.4)), -8, 0], [-62, 16, 0]), peito=lambda t: ([-62, -46, 0], [-20, 0, -12]), virado=lambda t: ([-16, 0, 8], [-22, 0, -10]), chama_=lambda t: ([-130 + 22 * S(t * 9), 0, 12], [-50, 16, 0]), segredo=lambda t: ([-128, -26, 0], [-30, 10, 0]), cobre=lambda t: ([-150 + 6 * S(t * 16), -26, 0], [-150 + 6 * S(t * 17), 26, 0]), esconde=lambda t: ([10 + 5 * S(t * 22), 0, 10], [34, 0, 14]), corre_b=lambda t: ([-160 + 16 * S(t * 24), 0, -8], [-160 + 16 * S(t * 24 + 2), 0, 8]),
              beng=lambda t: ([-26 + 7 * S(t * 7), 0, 6], [-10, 0, -8]), colo_v=lambda t: ([-44 + 2 * S(t * 2), -12, 0], [-40, 12, 0]), beng_alto=lambda t: ([-150 + 14 * S(t * 15), 0, 8], [-120 + 10 * S(t * 13), 0, -12]), redea=lambda t: ([-62 + 8 * S(t * 17), -8, 0], [-62 + 8 * S(t * 17 + 1), 8, 0]), pega_pao=lambda t: ([-120 + 20 * S(t * 12), 0, 0], [-62, 8, 0]), janela_=lambda t: ([-128, 0, 6], [-112, 0, -6]))
# o zumbi
z = ep.ator('zumbi', ZV, fase=.3); C = (.5, 0, Z_)
z.onde = [(0, (.5, 0, 11.6)), (.42, (.5, 0, 11.4)), (.95, (.5, 0, 6.2)), (1.7, (.5, 0, 5.3)), (2.4, C), (6.9, C), (7.3, (.5, 0, 5.5)), (11.3, (.5, 0, 5.5)), (12.0, C), (23.6, C), (24.4, (1.35, 0, 5.5)), (33.0, (1.35, 0, 5.5)), (33.6, (1.45, 0, 5.2)), (35.7, (1.45, 0, 5.2)), (36.4, (1.10, 0, 4.45)), (39.7, (1.10, 0, 4.45)), (INCHA + .5, (1.5, 0, 5.3)), (KAME + .8, (1.5, 0, 5.3)), (KAME + 1.5, (.2, 0, 7.0)), (KAME + 1.9, (-.75, 0, 7.5)), (46.5, (-.75, 0, 7.5)), (47.4, (.7, 0, Z_ + .2)), (62.7, (.7, 0, Z_ + .2)), (63.4, (.9, 0, 7.2)), (63.9, (.9, 0, 9.4)), (64.4, (.9, 0, 11.6)), (65.0, (2.8, 0, 14)), (65.6, (6.5, 0, 15)), (ESPIA - .3, (6.5, 0, 15)), (ESPIA - .29, (2.75, 0, 11.5)), (ESPIA + .35, (1.42, 0, 11.2)), (99, (1.42, 0, 11.2))]
z.giro = [(0, 180), (5.5, 180), (6.0, 160), (6.9, 180), (23.4, 180), (23.9, 325), (26.0, 330), (26.6, 150), (31.4, 140), (32.0, 60), (33.6, 100), (35.7, 120), (36.4, 172), (39.6, 172), (39.9, 80), (KAME + .7, 100), (KAME + 1.0, 60), (KAME + 1.8, 60), (KAME + 2.1, 195), (46.5, 195), (46.8, 240), (47.4, 180), (50.6, 180), (51.1, 250), (52.4, 230), (53.2, 190), (62.7, 180), (63.0, 90), (63.25, 0), (64.4, 0), (64.8, 300), (65.6, 280), (ESPIA - .3, 280), (ESPIA - .29, 90), (ESPIA + .3, 110), (ESPIA + .7, 172), (99, 172)]
z.olha = [(0, (0, 0)), (4.6, (0, 0)), (5.7, (-4, 50)), (6.8, (0, 40)), (7.2, (0, 0)), (8.9, (22, 0)), (11.0, (24, 0)), (11.6, (0, 0)), (18.4, (4, 0)), (19.4, (22, -26)), (21.2, (20, -24)), (21.6, (0, 0)), (33.2, (0, 20)), (36.4, (0, 0)), (37.2, (2, 40)), (38.0, (4, -8)), (39.6, (2, 0)), (47.4, (2, 0)), (53.6, (6, 6)), (57.6, (4, 20)), (58.6, (0, -34)), (59.6, (0, 30)), (60.6, (6, 0)), (62.0, (2, -44)), (62.7, (0, -44)), (ESPIA + .7, (0, 0)), (99, (0, 0))]
z.inclina = [(0, 0), (1.5, 8), (3, -6), (5, 7), (8, -5), (13, 6), (15, -8), (17, 4), (19.4, 12), (21.4, 10), (22, -7), (24.4, 6), (36.4, 12), (39.4, -4), (47.4, -9), (50.4, 8), (58, 0), (60, 9), (62, -6), (ESPIA + .4, -14), (80, 10), (99, -8)]
z.gestos = [(.4, 2.5, 'comemora'), (4.5, 5.6, 'prancheta'), (5.65, 7.1, 'mostra_tras'), (LISTA, 8.6, 'solta_lista'), (8.9, 13.0, 'conta'), (13.2, 15.0, 'prancheta'), (15.05, 21.2, 'peito'), (21.6, 24.3, 'braco_aberto'), (FAM, 27.2, 'chama_'), (27.5, 32.6, 'braco_aberto'), (36.2, 39.6, 'segredo'), (INCHA + .2, KAME, 'cobre'), (KAME + .7, 46.6, 'cobre'), (47.2, 50.6, 'prancheta'), (51.2, 53.0, 'grita'), (57.9, 62.6, 'esconde'), (62.9, 65.6, 'corre_b'), (ESPIA, 80.2, 'janela_'), (80.3, 99, 'aponta')]
z.bravo = [(0, .2), (2.5, .2), (4.6, .9), (13, .8), (15, 1), (18, .5), (19, 0), (21.6, .3), (31, .1), (47.2, .7), (50.6, .4), (51, 0), (99, .2)]; z.espanto = [(0, .5), (2.3, .1), (15, .8), (16.8, .4), (18.4, .3), (33, .7), (KAME, 1), (46.4, .5), (47.2, 0), (51, 1), (52.6, .5), (57.6, 1), (62.7, 1), (ESPIA, .2), (99, .1)]; z.triste = [(0, 0), (18.2, 0), (18.9, 1), (21.2, 1), (21.6, 0), (57.4, 0), (58.2, .9), (62.6, .9), (63, 0), (99, 0)]; z.folego = [(0, 2.2), (6, 1.1), (15, 2.6), (19, .8), (24, 1.4), (40, 3), (47, 1.1), (57, 3), (64, 3), (78, 2)]
z.feliz = [(1.2, 2.2), (19.8, 21.0), (23.2, 24.2), (48.9, 50.4), (80.2, 82.8)]; z.pulos = [(.42, .95, .75, 1), (15.1, 15.5, .12, 1), (59.85, 60.1, .10, 1)]
def pisca(pe, luz=True):
    f = pe.get('fechD', NADA); pe['luzD'] = pe['luzE'] = NADA if f is not NADA and f[7] > .5 else E(1)
def z_extra(t, k, r):
    p = r['pecas']; pisca(p); p['dentes'] = E(1); some = 57.95 < t < ESPIA + 2.7 or t > 15.1 and t < 21.3 and False
    p['tabua'] = p['folha'] = p['presilha'] = E(1)
    if KAME + 1.5 < t < 46.6: u = suave(t, KAME + 1.5, KAME + 1.9) * (1 - suave(t, 46.3, 46.6)); r['p'][1] -= .42 * u; r['pernas'] = [-70 * u, 50 * u]; r['tomba'] = [-12 * u, 0, 0, 0, 0, 0]
    if 36.2 < t < 39.7: r['tomba'] = [-13 * suave(t, 36.2, 36.6) * (1 - suave(t, 39.3, 39.7)), 0, 0, 0, 0, 0]
    if 47.3 < t < 50.8: r['tomba'] = [-11 * suave(t, 47.3, 47.8) * (1 - suave(t, 50.3, 50.8)), 0, 0, 0, 0, 0]
    if t > ESPIA - .29: r['tomba'] = [0, 0, 15 * suave(t, ESPIA, ESPIA + .4), 0, 0, 0]
z.extra = z_extra
# a vovó
v = ep.ator('vovo', VV, fase=1.1); v.vivo = [(FAM + .6, 66.5)]; CAMA = (-2.05, 0, 6.3)
v.onde = [(0, (-.6, 0, 14)), (25.0, (-.6, 0, 13.4)), (26.8, (-.45, 0, 9.2)), (28.0, (-1.0, 0, 7.0)), (28.3, (-1.3, 0, 6.5)), (28.75, (-1.75, .42, 6.35)), (62.9, (-1.75, .42, 6.35)), (63.15, (-1.2, .1, 6.7)), (63.45, (-.5, 0, 8.0)), (63.8, (-.3, 0, 10.2)), (64.3, (-1.0, 0, 13.5)), (64.9, (-5.5, 0, 16)), (99, (-5.5, 0, 16))]
v.giro = [(0, 185), (26.8, 175), (27.6, 160), (28.2, 170), (28.7, 222), (62.9, 222), (63.15, 340), (63.6, 350), (64.0, 10), (64.6, 60), (99, 60)]; v.olha = [(0, (6, 0)), (29, (4, 10)), (31.6, (2, 0)), (32.4, (0, -56)), (36, (0, -50)), (37, (2, -10)), (KAME, (0, 0)), (46.6, (0, 6)), (51, (0, -40)), (53, (2, 0)), (58.4, (0, -26)), (99, (0, 0))]; v.inclina = [(0, 8), (28, -6), (30, 10), (35, -5), (47.6, 10), (51, 0), (58, 8), (99, 0)]
v.gestos = [(24, 28.4, 'beng'), (28.6, 62.8, 'colo_v'), (62.95, 67, 'beng_alto')]; v.feliz = [(29.0, 30.6), (48.2, 49.6)]; v.espanto = [(0, 0), (32.6, 0), (33, .8), (36, .5), (38, .1), (INCHA, 1), (KAME + 1, 1), (47, .2), (51, .8), (58, .8), (99, 1)]; v.folego = [(0, 1.1), (40, 2), (62, 2)]
def v_extra(t, k, r):
    pisca(r['pecas']); r['pecas']['boca'] = E(max(.3, min(1.1, r['pecas']['boca'][6]))); s_ = suave(t, 28.3, 28.75) * (1 - suave(t, 62.9, 63.1))
    if s_ > 0: r['pernas'] = [-82 * s_, -82 * s_]; r['pecas']['saia'] = E(1 - .72 * s_); r['pecas']['barra'] = E(1, dy=-4.6 * s_)
    if t < 28.3: r['tomba'] = [-10, 0, 0, 0, 0, 0]
v.extra = v_extra
# o bebê, montado na galinha
BB = [(BEBE - 1.2, (.9, 13.5)), (BEBE, (.55, 10.4)), (BEBE + .7, (.2, 7.4)), (BEBE + 1.3, (-.15, 5.2)), (BEBE + 1.8, (.15, 3.95)), (BEBE + 2.15, (.05, 3.55)), (BEBE + 2.5, (-.65, 3.9)), (BEBE + 2.9, (-.8, 5.0)), (BEBE + 3.5, (-.2, 7.6)), (BEBE + 4.0, (1.0, 8.7)), (BEBE + 4.5, (2.35, 8.3)), (BEBE + 4.9, (2.55, 7.9)), (50.45, (2.55, 7.9)), (50.8, (2.62, 7.35)), (BATE_B, (2.66, 7.12)), (51.5, (2.5, 7.75)), (63.4, (2.5, 7.75)), (63.9, (2.0, 8.7)), (64.35, (1.35, 9.8)), (64.8, (1.2, 11.5)), (65.4, (3.5, 14.5)), (65.9, (7, 16)), (99, (7, 16))]
def bb_pos(t):
    x, zz = vetor(t, BB); a = vetor(t - .05, BB); b = vetor(t + .05, BB); d = math.hypot(b[0] - a[0], b[1] - a[1]) / .1; return x, zz, b[0] - a[0], b[1] - a[1], d
BB_G = []
def bb_giro(t):
    if not BB_G:
        g = 180.
        for k in range(ep.N + 5):
            _, _, dx, dz, d = bb_pos(k / QPS); al = math.degrees(math.atan2(-dx, dz)) if d > .5 else 150. if k / QPS < 63 else g
            if 49.9 < k / QPS < 51.0: al = 180.
            g += max(-22, min(22, desvio(al - g))); BB_G.append(g)
    return BB_G[int(t * QPS)]
desvio = lambda g: (g + 180) % 360 - 180
b = ep.ator('bebe', BV, fase=2.); b.vivo = [(BEBE - 1.2, 66)]; b.andar = False; b.gestos = [(26, BEBE + 1.7, 'redea'), (BEBE + 1.75, BEBE + 3.4, 'pega_pao'), (BEBE + 3.6, 62.8, 'redea'), (62.9, 67, 'comemora')]; b.espanto = [(0, .3), (32.8, .3), (33.2, .9), (36, .4), (KAME, 1), (47, .3), (51, 1), (99, 1)]; b.feliz = [(BEBE + 2.4, BEBE + 4.6), (48.4, 49.8)]; b.inclina = [(0, 8), (31, -8), (34, 0), (44, 8), (99, -8)]; b.olha = [(0, (0, 0)), (32.6, (0, 0)), (33, (0, 40)), (36, (0, 40)), (KAME, (-6, 0)), (52, (-6, 10)), (99, (0, 0))]; b.folego = [(0, 1.6)]
def b_extra(t, k, r):
    x, zz, dx, dz, d = bb_pos(t); f = min(1, d / 2.5); r['p'] = [x, -60 + .47 + .10 * abs(S(t * 17)) * f + (.55 * math.sin(math.pi * min(1, max(0, (t - BEBE - 1.75) / .75)))), zz]; r['giro'] = bb_giro(t); r['pernas'] = [-66, -66]; pe = r['pecas']; pisca(pe); c = r['cabeca']; pe['cabeca'] = [c[0], c[1], c[2], 0, 0, 0, 1.5, 1.5, 1.5]; pe['boca'] = NADA; pe['chupeta'] = E(1 + .12 * S(t * 11))
b.extra = b_extra
def gal(t, k):
    if not BEBE - 1.2 < t < 66: return None
    x, zz, dx, dz, d = bb_pos(t); f = min(1, d / 2.5); alto = .10 * abs(S(t * 17)) * f + .55 * math.sin(math.pi * min(1, max(0, (t - BEBE - 1.75) / .75))); a = 46 * S(t * 34) * f; bate = 60 * abs(S(t * 26)) * max(f * .6, 1 if BEBE + 1.7 < t < BEBE + 2.6 or BATE_B - .1 < t < 51.8 else 0)
    return parado((x, -60 + alto, zz), bb_giro(t), dict(oculos=NADA, hasteD=NADA, hasteE=NADA, pD=E(1, rx=a), pE=E(1, rx=-a), asaD=E(1, rz=bate), asaE=E(1, rz=-bate), pescoco=E(1, rx=(10 * S(t * 17) * f + 3 * S(t * 1.6)), ry=18 * S(t * .9) * (1 - f)), bico=E(1)))
GV = bonecos.galinha(SA); GV['luz'] = -1; ep.objeto('galinha', GV, gal)
# o creeper cunhado, com o bolo na cabeça
t = bonecos.Tela(74); im = bonecos.do_jogo('creeper/creeper'); t.im.paste(im, (0, 208)); Y = 208; cx = bonecos.caixa
cx(t, 'tronco', 'corpo', (16, Y + 16), (-4, 0, -2), (8, 12, 4), (0, 6, 0)); cx(t, 'cara', 'corpo', (0, Y), (-4, -8, -4), (8, 8, 8), (0, 6, 0))
for n, x, zz in (('pa', -2, 4), ('pb', 2, 4), ('pc', -2, -4), ('pd', 2, -4)): cx(t, n, 'corpo', (0, Y + 16), (-2, 0, -2), (4, 6, 4), (x, 18, zz))
for n, x in (('sobD', -3), ('sobE', 1)): t.peca(n, 'cara', '#1d4a16', (0, -.5, -.4), (2, 1, 1), (x, -6.8, -4), infla=-.12)
for n, x in (('fechD', -3), ('fechE', 1)): t.peca(n, 'cara', '#58b34a', (0, 0, -.12), (2, 2, 1), (x, -6, -4), infla=.02); t.peca('luz' + n[-1], 'cara', '#ffffff', (0, 0, -.16), (.8, .8, .6), (x + .1, -5.9, -4))
t.peca('boca', 'cara', '#050505', (-1, 0, -.2), (2, 2, 1), (0, -3.4, -4), infla=.03); t.peca('gravB', 'tronco', '#d8263c', (-2.6, .3, -2.8), (2, 2, 1)); t.peca('gravC', 'tronco', '#d8263c', (.6, .3, -2.8), (2, 2, 1)); t.peca('gravM', 'tronco', '#8c1424', (-.7, .6, -3.0), (1.4, 1.4, 1))
t.peca('cone', 'cara', '#ffd21f', (-1.5, -3, -1.5), (3, 3, 3), (2.6, -8, 2.4), giro=(0, 0, 14)); t.peca('cone2', 'cone', '#ff5b8f', (-1, -5, -1), (2, 2, 2))
KV = t.salvar(SA, 'cunhado'); KV['luz'] = -1
KP = [(CREE, (.4, 0, 13.5)), (CREE + .9, (.4, 0, 11.6)), (34.0, (.15, 0, 6.9)), (KAME + .2, (.15, 0, 6.9)), (KAME + 1.0, (1.5, 0, 8.3)), (65.0, (1.5, 0, 8.3)), (65.5, (.8, 0, 9.4)), (VOLTA, (.75, 0, 9.7)), (66.05, (.75, 0, 9.7)), (67.05, (.5, 0, 4.25)), (68.0, (.5, 0, 4.25)), (68.5, (.6, 0, 7.0)), (68.95, (.6, 0, 11)), (69.6, (-3, 0, 16)), (99, (-3, 0, 16))]
KG = [(0, 180), (34, 180), (KAME + .2, 180), (KAME + .5, 300), (KAME + 1.2, 175), (64.9, 175), (65.1, 20), (VOLTA, 10), (66.1, 180), (68.0, 180), (68.25, 0), (69.0, 20), (69.6, 60), (99, 60)]
fase_c = [0.]
for k in range(ep.N + 5): a, b_ = vetor(k / QPS - .04, KP), vetor(k / QPS + .04, KP); fase_c.append(fase_c[-1] + math.hypot(b_[0] - a[0], b_[2] - a[2]) / .08 / QPS * 6.2)
def reverencia(t): return suave(t, 67.05, 67.3) * (1 - suave(t, 67.7, 68.0))
def cun(t, k):
    if not CREE < t < 70: return None
    p = vetor(t, KP); a, c = vetor(t - .04, KP), vetor(t + .04, KP); ve = math.hypot(c[0] - a[0], c[2] - a[2]) / .08; f = min(1, ve / 1.2); per = 30 * S(fase_c[k]) * f; inc = max(0, ch(t, (0, 0), (INCHA, 0), (INCHA + .75, 1), (INCHA + .95, 1), (INCHA + 1.1, -.15), (INCHA + 1.3, 0), (99, 0))); q = 1 + .22 * inc; tr = .6 * S(t * 60) * inc; pis = E(1) if (t * 1.0) % 2.9 < .12 or INCHA + 1.0 < t < INCHA + 1.35 or 48.6 < t < 50 else NADA; es = suave(t, 34.0, 34.4) * (1 - suave(t, 39, 39.4)) + (INCHA < t < INCHA + 1) + (t > 57)
    r = parado((p[0], -60 + .03 * abs(S(fase_c[k])) * f, p[2]), vetor(t, KG) + tr * 4, dict(tronco=E(1 + .018 * S(t * 2.2), sx=1 + .22 * inc, sz=1 + .22 * inc), cara=E(q, sx=q, sz=q, rx=-3 + 3 * S(t * 1.3) - 10 * inc, rz=4 * S(t * 1.1)), pa=E(1, rx=per), pb=E(1, rx=-per), pc=E(1, rx=-per), pd=E(1, rx=per), fechD=pis, fechE=pis, luzD=NADA if pis is not NADA else E(1), luzE=NADA if pis is not NADA else E(1), sobD=E(1, dy=-.6 * min(1, es), rz=-12 * min(1, es)), sobE=E(1, dy=-.6 * min(1, es), rz=12 * min(1, es)), boca=E(.7 + .5 * min(1, es), sx=1 + .35 * inc), gravB=E(1), gravC=E(1), gravM=E(1), cone=E(1), cone2=E(1)))
    u = reverencia(t)
    if u > .01: r['tomba'] = [-34 * u, 0, 0, 0, 0, 0]
    return r
ep.objeto('cunhado', KV, cun)
# o bolo: na cabeça do creeper, depois nas mãos do Shed
BO = bonecos.bolo(SA, SKIN); BO['luz'] = -1
im = Image.open(SA / 'bolo.png').convert('RGBA'); lu = Image.open(SA / 'bolo_luz.png').convert('RGBA'); livre = [(100, 128 + 20 * i) for i in range(3)]
for (x, y), c in zip(livre, ('#ff8fb8', '#ffffff', '#ffb52e')):
    [im.putpixel((x + i, y + q), bonecos.hexa(c)) for i in range(16) for q in range(12)]
    if c == '#ffb52e': [lu.putpixel((x + i, y + q), bonecos.hexa(c)) for i in range(16) for q in range(12)]
im.save(SA / 'bolo.png'); lu.save(SA / 'bolo_luz.png')
for n, uv, de, tam, eixo, pai in (('vela', livre[0], (-1, -6, -1), (2, 6, 2), (0, 16, 0), 'corpo'), ('risca', livre[1], (-1, -4, -1), (2, 1, 2), (0, 0, 0), 'vela'), ('pavio', livre[1], (-.3, -7, -.3), (.6, 1, .6), (0, 0, 0), 'vela'), ('fogo', livre[2], (-.8, -3, -.8), (1.6, 3, 1.6), (0, -6.8, 0), 'vela')): BO['pecas'].append(dict(nome=n, pai=pai, uv=list(uv), eixo=list(eixo), de=list(de), tam=list(tam), infla=.12 if n == 'risca' else 0, giro=[0, 0, 0]))
MAO_B = lambda t: (lambda c: (c[0] + .0, c[1] + 1.62 - .92, c[2] + .82))(ep.camera(t, 0)[0])
def bolo(t, k):
    if not CREE < t < DUR: return None
    p = vetor(t, KP); g = vetor(t, KG); inc = max(0, ch(t, (0, 0), (INCHA, 0), (INCHA + .75, 1), (INCHA + .95, 1), (INCHA + 1.1, -.15), (INCHA + 1.3, 0), (99, 0))); alto = 1.625 + .15 * inc + .03 * S(t * 2.2) * .3; acesa = t < TETO + .5; a = (p[0], -60 + alto + .03 * abs(S(fase_c[k])), p[2]); q = .62
    w = suave(t, DA, DA + .35)
    if w > 0: m_ = MAO_B(t); a0 = (.5, -60 + 1.38, 3.35); u = w; a = tuple(x + (y - x) * u for x, y in zip(a0, m_)); a = (a[0], a[1] + .28 * math.sin(math.pi * u), a[2]); g = 180
    elif reverencia(t) > .01: u = reverencia(t); a = (a[0], a[1] - (alto - 1.38) * u, a[2] - .90 * u)
    chm = (1 + .25 * S(t * 23) + .15 * S(t * 37)) * (1 + 1.2 * inc) * acesa; r = parado(a, g, dict(vela=E(1), risca=E(1), pavio=E(1), fogo=E(max(.01, chm), sx=max(.01, .8 + .2 * S(t * 31)) * acesa, rz=10 * S(t * 9)) if acesa else NADA, eixo=E(1), fundo=E(1), frente=E(1), canto=E(1)), 1 if acesa else 0); return r
BO['tamanho'] = .62; ep.objeto('bolo', BO, bolo)
# ---------------- tábuas do buraco: seguram, tremem e voam
def solto(nome, item, f, brilha=False): vis = bonecos.item_solto(SA, nome, 'minecraft:' + item); vis['apagado'] = not brilha; ep.objeto(nome, vis, f)
g_ = random.Random(12); TB = []
for i in range(9): TB.append((.5 + g_.uniform(-.35, .35), .22 + i * .34, 9.93 + g_.uniform(-.05, .05), 3.2 + g_.uniform(-.1, .5), g_.uniform(-9, 9), g_.uniform(-3.4, 3.4), g_.uniform(1.6, 4.4), g_.uniform(-13, -6.5), g_.uniform(-500, 500), g_.uniform(-420, 420)))
TB[4] = (.5, 1.65, 9.9, 3.2, 4, -.1, 1.2, -15.5, 260, 40)
def tabuas(a, b_):
    def f(t, k):
        pe = {}
        for i, (x, y, zz, l, rz, vx, vy, vz, wx, wy) in enumerate(TB[a:b_]):
            if t < BUM: u = max(0, t - .02) / .33; pe[f'g{i}'] = peca_em(x, y, zz - .18 * u ** 2 * abs(S(t * 60 + i)), 2 * l, .6, .16, 0, 0, rz + 2 * S(t * 70 + i) * u); continue
            v_ = t - BUM
            if v_ > 60: continue
            tq = (vy + math.sqrt(vy * vy + 4 * 7 * max(.05, y - .06))) / 14; q = min(v_, tq); zf = max(2.75 + .25 * (i % 3), zz + vz * q * .62); xf = max(-2.5, min(3.5, x + vx * q * 1.1)); la = l * (1 - .55 * min(1, v_ * 3)); hh = max(.05, y + vy * q - 7 * q * q)
            if v_ > tq: xf = xf if abs(xf - .5) > 1.35 else .5 + math.copysign(1.35 + .3 * (i % 3), xf - .5 or 1); xf = max(-2.4, min(3.4, x + vx * tq * 1.1)) + (xf - max(-2.4, min(3.4, x + vx * tq * 1.1))) * suave(v_, tq, tq + .4); pe[f'g{i}'] = peca_em(xf, .05 + .02 * i % .05, max(4.0 + .5 * (i % 5), zf), 2 * la, .6, .16, 90, 40 * i, 0)
            else: pe[f'g{i}'] = peca_em(xf, hh, zf, 2 * la, .6, .16, wx * q, wy * q, rz + 40 * q)
        return parado((0, -60, 0), 0, pe)
    return f
solto('tab1', 'spruce_planks', tabuas(0, 5)); solto('tab2', 'oak_planks', tabuas(5, 9))
# ---------------- a conta que desenrola
NT = 8; FL = lambda n: ImageFont.truetype(str(RAIZ / 'ferramentas/fontes/Poppins-ExtraBold.ttf'), n)
CONTA = [('CONTA DO SHED', '', '#b3202c'), ('PAREDE', '64', '#2a2018'), ('PORTA', '12', '#2a2018'), ('GOTEIRA', '30', '#2a2018'), ('RESPIRAR', '5', '#2a2018'), ('OLHAR FEIO', '8', '#2a2018'), ('SUSTO', '999', '#b3202c'), ('TOTAL', 'MUITO', '#b3202c')]
t = bonecos.Tela(75)
for i in range(NT): t.peca(f't{i}', 'corpo', '#f6ecd2', (-6, -4, -.15), (12, 8.05, .3), (0, 23.7, -i * 8.), giro=(-90, 0, 0))
t.peca('rolo', 'corpo', '#e4d4a8', (-6.2, -1.2, -1.2), (12.4, 2.4, 2.4), (0, 22.8, 0)); LV = t.salvar(SA, 'conta'); LV['luz'] = -1; esm = bonecos.item_do_jogo('emerald').resize((112, 112), 0)
for i, (a, b_, c) in enumerate(CONTA):
    im = Image.new('RGBA', (900, 600)); d = ImageDraw.Draw(im)
    if not b_: d.text((450, 300), a, font=FL(104), anchor='mm', fill=c); d.line((60, 420, 840, 420), fill='#b3202c', width=12)
    else:
        d.text((50, 300), a, font=FL(100), anchor='lm', fill=c); w = d.textlength(b_, font=FL(110)); d.text((740 if b_ != 'MUITO' else 850, 300), b_, font=FL(110), anchor='rm', fill=c)
        if b_ != 'MUITO': im.alpha_composite(esm, (760, 240))
        for x in range(50, 850, 40): d.line((x, 420, x + 20, 420), fill='#c9b78c', width=8)
    im.save(SA / f'conta{i}.png'); bonecos.colar(LV, f'd{i}', f'conta{i}.png', -6, -4, 12, 8, -.30, f't{i}')
def conta(t, k):
    if not LISTA + .32 < t < 63.6: return None
    u = suave(t, LISTA + .32, LISTA + 1.75) * NT; pe = {}
    for i in range(NT): s_ = min(1, max(0, u - i)); pe[f't{i}'] = E(1) if s_ > .02 else NADA; pe[f'd{i}'] = [0, 0, 0, 0, 0, 0, 1 if s_ > .5 else .005, 1, 1]
    q = 1 - .7 * u / NT; pe['rolo'] = [u * 200, 0, 0, 0, .9 - q, -u * 8 + 4, 1, q, q]; return parado((.5, -59.985, 5.15 - .35), 180, pe)
LV['tamanho'] = 1.0; ep.objeto('conta', LV, conta)
# ---------------- baú que tomba e o papel da casa
def bau(t, k):
    u = 0 if t < BATE_B else min(1, (t - BATE_B) / .32) ** 2; v_ = t - BATE_B - .32; ba = 6 * math.exp(-v_ * 7) * abs(S(v_ * 14)) if v_ > 0 else 0; r = parado((3.4 - .55 * u, -60 + .44 * math.sin(math.pi * min(1, u)) * .5, 6.35), 90, dict(tampa=E(1, rx=-(8 + 70 * suave(t, BATE_B + .1, BATE_B + .5))) if t > BATE_B else E(1), fundo=E(1), trava=E(1))); r['tomba'] = [-(80 * u - ba), 0, 0, 0, .0, .0]; return r
KB = bonecos.bau(SA); KB['luz'] = -1; ep.objeto('bau', KB, bau)
t = bonecos.Tela(76); t.peca('fol', 'corpo', '#f6ecd2', (-6, -4.5, -.15), (12, 9, .3), (0, 24, 0)); PV = t.salvar(SA, 'papel'); PV['luz'] = 14
im = Image.new('RGBA', (1200, 900)); d = ImageDraw.Draw(im); d.rectangle((36, 36, 1163, 863), outline='#7a5630', width=16); d.text((600, 150), 'CASA DO SHED', font=FL(132), anchor='mm', fill='#2a2018'); d.text((600, 690), 'FEITA POR:', font=FL(74), anchor='mm', fill='#7a5630'); d.text((600, 795), 'SHED', font=FL(130), anchor='mm', fill='#b3202c')
d.polygon([(390, 400), (600, 245), (810, 400)], fill='#8a4a2a'); d.rectangle((430, 400, 770, 610), fill='#a87c4a'); d.rectangle((560, 480, 640, 610), fill='#5a3418'); d.rectangle((460, 450, 530, 520), fill='#8fd3ff'); d.rectangle((670, 450, 740, 520), fill='#8fd3ff'); d.ellipse((880, 250, 970, 340), fill='#ffd21f')
for x in (900, 960, 1010): d.rectangle((x, 520, x + 24, 610), fill='#3f8f3a')
im.save(SA / 'papel_d.png'); bonecos.colar(PV, 'des', 'papel_d.png', -6, -4.5, 12, 9, -.32, 'fol')
def papel(t, k):
    if not BATE_B + .3 < t < 66.6: return None
    c = ep.camera(t, k)[0]; m_ = (c[0], c[1] + 1.62 - .66, c[2] + .68); u = suave(t, BATE_B + .3, PAPEL)
    w = suave(t, 57.4, 58.1); s_ = suave(t, 66.0, 66.5)
    p = (3.0 + (m_[0] - 3.0) * u, -59.3 + (m_[1] + 59.3) * u + 1.0 * math.sin(math.pi * u), 6.3 + (m_[2] - 6.3) * u); p = (p[0], p[1] - .22 * w - .9 * s_, p[2]); g = 180 + (1 - u) * 620
    r = parado((p[0], p[1], p[2]), g, dict(fol=E(1), des=[0, 0, 0, 0, 0, 0, 1, 1, 1])); r['tomba'] = [(-34 - 20 * w) * u + 60 * S(t * 9) * (1 - u), 0, 30 * S(t * 7) * (1 - u), 0, 0, 0]; return r
PV['tamanho'] = .62; ep.objeto('papel', PV, papel)
# ---------------- o pão
def pao(t, k):
    q = BEBE + 2.05
    if t > BEBE + 5.2: return None
    c = ep.camera(t, k)[0]
    if t < q: return parado((c[0] + .16, c[1] + 1.62 - .60, c[2] + .74), 0, dict(g0=[0, 0, 0, 0, 24, 0, .5, .5, .5]) if False else dict(g0=peca_em(0, 0, 0, .55, .55, .55, -10, 180, 10 + 3 * S(t * 2))))
    x, zz, *_ = bb_pos(t); g = math.radians(bb_giro(t)); h = .47 + .75 + .10 * abs(S(t * 17)); u = suave(t, q, q + .15); a = (c[0] + .16, c[1] + 1.62 - .60, c[2] + .74); b_ = (x - math.sin(g) * .2, -60 + h, zz + math.cos(g) * .2); return parado(tuple(m + (n - m) * u for m, n in zip(a, b_)), 0, dict(g0=peca_em(0, 0, 0, .55, .55, .55, 0, bb_giro(t) + 90, 10)))
solto('pao', 'bread', pao)
# ---------------- Kamehameha que falha
OR = bonecos.energia(SA, 'orbe', '#49c8ff', '#1c5cff')
def forca(t): return 0 if not KAME + 1.35 < t < APAGA + .32 else suave(t, KAME + 1.35, 45.2) * (1 if t < 45.4 else max(.04, (.75 + .45 * S(t * 47) * S(t * 31)) * (1 - suave(t, APAGA, APAGA + .3))))
def orbe(t, k):
    f = forca(t)
    if f < .02: return None
    c = ep.camera(t, k)[0]; p = (c[0], c[1] + 1.62 - .52, c[2] + .95); q = .25 + 1.0 * f; pu = 1 + .07 * S(t * 31); pe = {n: NADA for n in ('n', 'm', 'f', 'p0', 'p1')}; pe.update({f'o{i}': peca_em(0, 0, 0, q * s_ * pu, q * s_ * pu, q * s_ * pu, t * w, t * w * 1.3 + i * 30, 0) for i, (s_, w) in enumerate(((.62, 90), (.60, -120), (.68, 70), (.80, -50)))}); pe.update({f's{i}': NADA for i in range(18)}); pe.update({f'a{i}': NADA for i in range(20)}); r_ = random.Random(k // 2)
    for i in range(24):
        a, e = r_.uniform(0, 6.28), r_.uniform(-1, 1); R0, R1 = .16 * q, (.3 + .5 * r_.random()) * q; h = math.sqrt(1 - e * e); pe[f'l{i}'] = risco((math.cos(a) * h * R0, e * R0, math.sin(a) * h * R0), (math.cos(a) * h * R1, e * R1, math.sin(a) * h * R1), .10) if i < 16 else NADA
    return parado(p, 0, pe, 1)
ep.objeto('orbe', OR, orbe)
pedrinhas(ep, 'pedras', 'minecraft:gravel', lambda t: (.5, -60, 5), [(KAME + 1.8, APAGA + .1)], 18, (.9, 2.6), .26)
# ---------------- teto que sai e o dragão
TT = [(x + .5, zz + .5) for x in range(-3, 4) for zz in range(3, 11)]
def teto(t, k):
    v_ = t - TETO
    if not 0 <= v_ < 4: return None
    a = 78 * suave(v_, 0, 1.25); y0, z0 = 4.0, 11.2; sobe = 5.5 * suave(v_, .75, 2.0); ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)); pe = {}
    for i, (x, zz) in enumerate(TT): dz = zz - z0; pe[f'g{i}'] = peca_em(x, y0 + .5 - dz * sa + sobe, z0 + dz * ca + 3.5 * suave(v_, .75, 2.2), 2, .7, 2, a, 0, 0)
    return parado((0, -60, 0), 0, pe)
solto('teto', 'dark_oak_planks', teto)
t = bonecos.Tela(77); dr = bonecos.do_jogo('enderdragon/dragon'); ol = bonecos.do_jogo('enderdragon/dragon_eyes')
for tela, fonte in ((t.im, dr), (t.luz, ol)):
    tela.paste(fonte.crop((112, 30, 176, 62)), (0, 224)); tela.paste(fonte.crop((176, 44, 232, 65)), (0, 200)); tela.paste(fonte.crop((176, 65, 232, 85)), (0, 180)); tela.paste(fonte.crop((192, 104, 232, 124)), (64, 200)); tela.paste(fonte.crop((112, 0, 124, 6)), (108, 180)); tela.paste(fonte.crop((0, 0, 16, 10)), (108, 188))
t.im.alpha_composite(ol.crop((112, 30, 176, 62)), (0, 224))
cx(t, 'cab', 'corpo', (0, 224), (-8, -8, -10), (16, 16, 16), (0, 8, 0)); cx(t, 'focinho', 'cab', (0, 200), (-6, -1, -24), (12, 5, 16)); cx(t, 'queixo', 'cab', (0, 180), (-6, 0, -16), (12, 4, 16), (0, 4, -8))
for n, x in (('esD', -5), ('esE', 3)): cx(t, n, 'cab', (108, 188), (x, -12, -4), (2, 4, 6)); cx(t, 'na' + n, 'cab', (108, 180), (x, -3, -22), (2, 2, 4))
for i in range(6): cx(t, f'pes{i}', 'cab', (64, 200), (-5, -5, 0), (10, 10, 10), (0, 1 + i * 1.5, 7 + i * 9.5))
t.peca('oc1', 'cab', '#f3d27a', (-6.6, -4.4, -10.9), (5.6, .8, 1)); t.peca('oc2', 'cab', '#f3d27a', (1, -4.4, -10.9), (5.6, .8, 1)); t.peca('oc3', 'cab', '#f3d27a', (-6.6, .4, -10.9), (5.6, .8, 1)); t.peca('oc4', 'cab', '#f3d27a', (1, .4, -10.9), (5.6, .8, 1)); t.peca('oc5', 'cab', '#f3d27a', (-1.2, -3, -10.9), (2.4, .8, 1))
for i, x in enumerate((-6.6, -1.6, 1, 6)): t.peca(f'oh{i}', 'cab', '#f3d27a', (x, -4.4, -10.9), (.7, 5.4, 1))
DV = t.salvar(SA, 'dragao', 3.6); DV['luz'] = 14
def dra(t, k):
    if t < TETO + .1: return None
    u = suave(t, TETO + .5, TETO + 1.9); b_ = ep.env['dragao'][k] if 'dragao' in ep.env else 0; l = ep.ml['dragao'][k] if 'dragao' in ep.ml else 0; y = -60 + 8.6 - 4.55 * u + .10 * S(t * 1.1); return parado((.55 + .25 * S(t * .7), y, 11.6 - .6 * u), 180 + 5 * S(t * .6), dict(cab=E(1, rx=26 * u + 4 * S(t * .9) - 4 * l, rz=7 * S(t * .8)), queixo=E(1, rx=4 + 26 * min(1, b_))), 1)
ep.objeto('dragao', DV, dra)
# garras na beirada e a prancheta do IPTU
t = bonecos.Tela(78)
for l, x in (('D', -30), ('E', 30)):
    t.peca('pul' + l, 'corpo', '#17151b', (-9, -4, -2), (18, 6, 8), (x, 6, 4))
    for i in range(3): t.peca(f'de{l}{i}', 'pul' + l, '#211e27', (-2.2, -1, -9), (4.4, 4.4, 9), (-6 + i * 6, -2, -1), giro=(16, 0, 0)); t.peca(f'un{l}{i}', f'de{l}{i}', '#d9d4e4', (-1.2, 0, -4), (2.4, 7, 2.6), (0, 1.6, -8), giro=(-18, 0, 0))
t.peca('pra', 'corpo', '#8a5a30', (-10, -13, -1), (20, 14, 1.6), (17, 14, -8), giro=(8, 0, 6)); t.peca('pra2', 'pra', '#8a5a30', (-10, 1, -1), (20, 13, 1.6)); t.peca('fo', 'pra', '#f6ecd2', (-8.8, -11, -1.5), (17.6, 12, 1)); t.peca('fo2', 'pra', '#f6ecd2', (-8.8, 1, -1.5), (17.6, 11.5, 1)); t.peca('cli', 'pra', '#b9bfc4', (-4, -14.4, -2.2), (8, 3, 2.6))
GA = t.salvar(SA, 'garras', 1.35); GA['luz'] = 14
im = Image.new('RGBA', (900, 1200)); d = ImageDraw.Draw(im); d.text((450, 260), 'IPTU', font=FL(330), anchor='mm', fill='#6a1fb0'); d.text((450, 520), '3 MESES', font=FL(170), anchor='mm', fill='#2a2018'); d.text((450, 700), 'ATRASADO', font=FL(150), anchor='mm', fill='#2a2018'); d.rounded_rectangle((90, 850, 810, 1080), 30, outline='#c22f2f', width=24); d.text((450, 965), 'PAGA!', font=FL(180), anchor='mm', fill='#c22f2f'); im.save(SA / 'iptu.png'); bonecos.colar(GA, 'ip', 'iptu.png', -8.8, -11, 17.6, 23.5, -1.75, 'pra')
def garra(t, k):
    if t < TETO - .25: return None
    u = suave(t, TETO - .25, TETO); w = suave(t, TETO + 1.7, TETO + 2.2); r = parado((.5, -60 + 3.05 + .0, 10.2), 180, {**{'pul' + l: E(1, dy=-14 * (1 - u)) for l in 'DE'}, 'pra': E(max(.01, w), rz=3 * S(t * 1.6)) if w > .02 else NADA, 'ip': [0, 0, 0, 0, 0, 0, 1 if w > .9 else .005, 1, 1]}); return r
ep.objeto('garras', GA, garra)
# ---------------- o corpo de quem filma
def parte(nome, cortes): t = bonecos.Tela(47); im = Image.open(SKIN).convert('RGBA'); [t.im.paste(im.crop(c), c[:2]) for c in cortes]; vv = t.salvar(SA, nome); vv['luz'] = -1; return vv
CORPO = parte('eu_corpo', ((16, 16, 40, 32), (16, 32, 40, 48), (40, 16, 56, 32), (40, 32, 56, 48), (32, 48, 48, 64), (48, 48, 64, 64))); PERNAS = parte('eu_pernas', ((0, 16, 16, 32), (0, 32, 16, 48), (16, 48, 32, 64), (0, 48, 16, 64)))
BR = dict(solto=lambda t: ([-34, 0, 4], [-34, 0, -4]), pao=lambda t: ([-66 + 2 * S(t * 2), -14, 0], [-66 + 2 * S(t * 2 + 1), 14, 0]), susto=lambda t: ([-108 + 4 * S(t * 23), -8, 0], [-108 + 4 * S(t * 25), 8, 0]), aponta=lambda t: ([-88 + 3 * S(t * 5), -4, 0], [-44, 6, 0]), aponta2=lambda t: ([-84 + 7 * abs(S(t * 7)), -2, 0], [-44, 6, 0]), rende=lambda t: ([-100 + 3 * S(t * 7), 4, 10], [-100 + 3 * S(t * 7 + 1), -4, -10]), carga=lambda t: ([-70 + 2 * S(t * 41), -20, 0], [-70 + 2 * S(t * 43), 20, 0]), abana=lambda t: ([-74 + 16 * S(t * 16), -14, 0], [-74 + 16 * S(t * 16 + 2), 14, 0]), papel=lambda t: ([-64 + 1.5 * S(t * 2), -15, 0], [-64 + 1.5 * S(t * 2 + 1), 15, 0]), papel_b=lambda t: ([-52, -15, 0], [-52, 15, 0]), bolo=lambda t: ([-56 + 1.5 * S(t * 2), -8, 0], [-56 + 1.5 * S(t * 2 + 1), 8, 0]))
BG = [(-1, BUM, 'pao'), (BUM + .02, 1.2, 'susto'), (1.5, 13.0, 'pao'), (2.7, 4.1, 'aponta'), (13.4, 15.0, 'rende'), (15.3, 16.6, 'pao'), (16.8, 18.4, 'aponta2'), (18.8, BEBE + 2.0, 'pao'), (BEBE + 2.15, BEBE + 3.6, 'rende'), (34.2, 36.0, 'aponta'), (INCHA + .2, KAME, 'susto'), (KAME + .7, APAGA + .1, 'carga'), (46.6, 48.4, 'abana'), (PAPEL - .5, 57.6, 'papel'), (57.8, 66.0, 'papel_b'), (59.8, 61.6, 'aponta2'), (DA - .3, 99, 'bolo')]
def bracos_eu(t):
    d, e = BR['solto'](t); d, e = list(d), list(e)
    for a, b_, n in BG:
        w = suave(t, a - .16, a + .22) * (1 - suave(t, b_ - .1, b_ + .28))
        if w > .001: p, q = BR[n](t - a); d = [x + (y - x) * w for x, y in zip(d, p)]; e = [x + (y - x) * w for x, y in zip(e, q)]
    return d, e
def corpo(t, k):
    c = ep.camera(t, k)[0]; g = .5 * desvio(c[3]); d, e = bracos_eu(t); a = math.radians(g); r = -.16; y = c[1] + 1.62 - 1.79; return dict(p=[c[0] - math.sin(a) * r, y, c[2] + math.cos(a) * r], giro=g, cabeca=Z9, direito=d, esquerdo=e, pernas=[0, 0], brilho=0, pecas={}, respira=ar(t / 3.4))
ep.objeto('eu_corpo', CORPO, corpo)
def pernas(t, k):
    u = suave(t, KAME - .05, KAME + .55); x, zz = .5, 2.45 + (2.60 - 2.45) * u; s_ = 4 * suave(t, BUM, BUM + .15) * (1 - suave(t, 1.6, 2.2)); return dict(parado((x, -60 - .10 * (1 - u), zz), 0), pernas=[(-88 + 2.5 * S(t * 1.1) - 3 * s_) * (1 - u) - 3 * u, (-88 - 2.5 * S(t * 1.1 + 1) - 2 * s_) * (1 - u) + 3 * u])
ep.objeto('eu_pernas', PERNAS, pernas)
# ---------------- a casinha
m = Mundo(77, 2300); F, B_ = m.F, m.B; r = m.r; m.volta(0, 20); F(-18, -60, -14, 20, -40, 44, 'air'); F(-18, -61, -14, 20, -61, 44, 'grass_block')
F(-4, -61, 0, 4, -61, 10, 'coarse_dirt'); F(-4, -60, 0, 4, -57, 10, 'packed_mud'); F(-3, -60, 1, 3, -57, 9, 'air')
def parede(x, y, zz):
    q = r.random(); return ('mossy_cobblestone' if q < .5 else 'cobblestone') if y == -60 or y == -59 and q < .28 else 'rooted_dirt' if q < .22 else 'dirt' if q < .5 else 'packed_mud' if q < .8 else 'mud_bricks'
for y in range(-60, -56):
    for x in range(-4, 5):
        for zz in range(0, 11):
            if x in (-4, 4) or zz in (0, 10): B_(x, y, zz, parede(x, y, zz))
for x in range(-3, 4):
    for zz in range(1, 10): B_(x, -61, zz, r.choice(['spruce_planks'] * 7 + ['stripped_spruce_wood', 'dark_oak_planks', 'coarse_dirt', 'packed_mud', 'spruce_planks']))
for x, zz in ((-4, 0), (4, 0), (-4, 10), (4, 10), (-4, 5), (4, 5)): F(x, -60, zz, x, -57, zz, 'stripped_spruce_log')
F(-4, -56, 0, 4, -56, 10, 'dark_oak_planks'); [F(-3, -57, zz, 3, -57, zz, 'stripped_spruce_log[axis=x]') for zz in (2, 6)]
# buraco irregular na frente, chamuscado
HO = [(x, y) for x in (-1, 0, 1) for y in (-60, -59, -58)] + [(0, -57), (1, -57)]; [B_(x, y, 10, 'air') for x, y in HO]
for x, y, b_ in ((-2, -58, 'blackstone'), (2, -59, 'blackstone'), (2, -58, 'coal_block'), (-1, -57, 'blackstone'), (2, -57, 'blackstone'), (-2, -60, 'mossy_cobblestone')): B_(x, y, 10, b_)
# janelas: a da direita joga sol no chão
for zz in (3, 7): F(4, -59, zz, 4, -58, zz + 1, 'glass_pane[north=true,south=true]')
F(-4, -59, 3, -4, -58, 4, 'glass_pane[north=true,south=true]')
# móveis e tralha (tudo encostado nas paredes; o meio fica livre)
for a in ((-3, -60, 5, 'hay_block'), (-3, -60, 6, 'hay_block'), (-3, -60, 7, 'hay_block'), (-2, -60, 5, 'hay_block') if False else (-3, -59, 7, 'white_carpet'), (-3, -59, 6, 'red_carpet'), (-3, -59, 5, 'red_carpet'), (-3, -60, 9, 'barrel[facing=up]'), (-3, -59, 9, 'potted_dead_bush'), (-3, -60, 8, 'bookshelf'), (-3, -59, 8, 'candle[candles=3,lit=true]'), (-3, -60, 4, 'crafting_table'), (-3, -59, 4, 'potted_red_mushroom'), (-3, -60, 3, 'furnace[facing=east,lit=true]'), (-3, -59, 3, 'potted_fern'), (3, -60, 9, 'composter'), (3, -59, 9, 'fern'), (3, -60, 8, 'hay_block') if False else (3, -60, 9, 'barrel[facing=up]'), (3, -60, 5, 'jukebox'), (3, -59, 5, 'potted_oxeye_daisy'), (3, -60, 4, 'barrel[facing=west]'), (3, -59, 4, 'lantern'), (3, -60, 3, 'smoker[facing=west,lit=true]'), (3, -59, 9, 'potted_brown_mushroom')): B_(*a)
for x, y, zz, b_ in ((-3, -57, 9, 'cobweb'), (3, -57, 9, 'cobweb'), (-3, -57, 3, 'cobweb'), (3, -57, 3, 'cobweb'), (-2, -57, 9, 'hanging_roots'), (2, -57, 7, 'hanging_roots'), (-1, -57, 7, 'hanging_roots'), (-2, -57, 5, 'hanging_roots'), (1, -57, 4, 'hanging_roots'), (-3, -58, 8, 'wall_torch[facing=east]'), (3, -58, 9, 'wall_torch[facing=west]'), (-1, -57, 5, 'redstone_lamp[lit=true]'), (2, -57, 5, 'redstone_lamp[lit=true]'), (0, -57, 8, 'redstone_lamp[lit=true]')): B_(x, y, zz, b_)
F(-1, -60, 4, 2, -60, 8, 'brown_carpet'); F(0, -60, 5, 1, -60, 7, 'orange_carpet')
# goteira: balde de verdade embaixo do furo
B_(2, -60, 8, 'water_cauldron[level=3]'); B_(2, -56, 8, 'air')
# lá fora: caminho queimado do Kamehameha, cerquinha, horta, árvores
for _ in range(90): B_(r.randint(-3, 4), -61, r.randint(11, 24), r.choice(['coarse_dirt', 'gravel', 'blackstone', 'coarse_dirt', 'dirt_path', 'packed_mud', 'podzol']))
F(-1, -61, 11, 1, -61, 26, 'dirt_path')
for x, zz in ((-3, 13), (4, 15), (-4, 19), (3, 21)): B_(x, -60, zz, 'campfire[lit=true]')
for zz in range(12, 24, 2):
    for x in (-6, 7): F(x, -60, zz, x, -60, zz + 1, 'spruce_fence[north=true,south=true]')
F(8, -61, 12, 11, -61, 18, 'farmland[moisture=7]'); F(8, -60, 12, 11, -60, 18, 'wheat[age=7]'); F(-10, -61, 13, -8, -61, 17, 'farmland[moisture=7]'); F(-10, -60, 13, -8, -60, 17, 'carrots[age=7]')
m.casa(9, 24, 6, 5, 3, 'mud_bricks', 'dark_oak_planks', 'spruce_log'); m.flores(lambda x, zz: zz < 12 or -2 <= x <= 2 or -4 < x < 5 and -1 < zz < 11, 1500, 24, 1, 24); m.floresta(lambda x, zz: -13 < x < 17 and -12 < zz < 34, 240, 14, 56, 1, 14)
for x, zz, a in ((-7, 20, 'oak'), (-10, 26, 'fancy_oak'), (-3, 36, 'oak'), (5, 37, 'birch'), (-8, 6, 'oak')): m.P.append(f'place feature minecraft:{a} {x} -60 {zz}')
ep.cenario = m.fim()
# sofá de feno (de tecido, para sentar no lugar certo)
def tecido(nome, item, cx_): solto(nome, item, lambda t, k: parado((0, -60, 0), 0, {f'g{i}': peca_em(x, y, zz, 2 * a, 2 * b_, 2 * c_, *q) for i, (x, y, zz, a, b_, c_, *q) in enumerate(cx_)}))
tecido('sofa1', 'hay_block', [(.5, .29, 1.95, 1.9, .56, 1.0), (.5, .75, 1.32, 1.9, .9, .28)]); tecido('sofa2', 'spruce_planks', [(-.52, .45, 1.9, .16, .9, 1.2), (1.52, .45, 1.9, .16, .9, 1.2)]); tecido('sofa3', 'red_wool', [(.5, .59, 1.98, 1.84, .06, .95), (.5, 1.2, 1.32, 1.9, .06, .3)])
# ---------------- eventos no mundo
bl = lambda t, x, y, zz, b_: ep.ev(t, f'bloco {x} {y} {zz} {b_}'); R = ep.r
ep.ev(BUM, *[f'particula {q} {R.uniform(-1, 2):.2f} {R.uniform(-60, -57):.2f} {R.uniform(8.8, 10):.2f} {R.uniform(-.10, .10):.2f} {R.uniform(0, .08):.2f} {R.uniform(-.30, .0):.2f}' for q in ['poof'] * 50 + ['cloud'] * 20 + ['large_smoke'] * 12]); ep.fumaca(.95, .5, -59.8, 6.2, 16, 'poof', .6)
for i in range(int(DUR * 2.2)): ep.ev(i / 2.2, f'particula dripping_water 2.5 -56.1 8.5 0 0 0') if i % 2 == 0 and i / 2.2 < TETO else None; ep.ev(i / 2.2 + .05, f'particula white_ash {R.uniform(-2.5, 3.5):.2f} {R.uniform(-59.4, -57.3):.2f} {R.uniform(4, 9):.2f} 0 0 0', f'particula white_ash {R.uniform(-2.5, 3.5):.2f} {R.uniform(-59.4, -57.3):.2f} {R.uniform(4, 9):.2f} 0 0 0')
for i in range(5): ep.ev(INCHA + .1 + i * .18, f'particula smoke {.15 + R.uniform(-.3, .3):.2f} -58.2 {6.7 + R.uniform(-.2, .2):.2f} 0 .05 0')
ep.fumaca(INCHA + 1.1, .15, -57.9, 6.6, 7, 'poof', .2)
# as luzes da casa piscam junto e apagam
LZ = ((-1, 5), (2, 5), (0, 8)); est = True
for k in range(int((KAME + 2.6) * QPS), int((APAGA + .3) * QPS), 3):
    t_ = k / QPS; novo = R.random() < (.55 if t_ < 45.4 else .3)
    if novo != est: est = novo; [bl(t_, x, -57, zz, f'redstone_lamp[lit={str(novo).lower()}]') for x, zz in LZ]
[bl(APAGA + .3, x, -57, zz, 'redstone_lamp[lit=false]') for x, zz in LZ]; bl(APAGA + .3, 3, -59, 4, 'lantern[hanging=false]') if False else None
c_ = (.5, -58.85, 3.7); ep.fumaca(APAGA + .25, *c_, 10, 'smoke', .12); ep.fumaca(APAGA + .5, *c_, 8, 'smoke', .1); ep.fumaca(APAGA + .3, *c_, 5, 'poof', .1)
ep.fumaca(BATE_B + .35, 3.0, -59.6, 6.4, 14, 'poof', .4); ep.ev(BATE_B + .3, *[f'particula item_slime {R.uniform(2.6, 3.2):.2f} -59.4 {R.uniform(6, 6.8):.2f} {R.uniform(-.1, 0):.2f} .1 0' for _ in range(4)] if False else [])
for a, x, zz in ((63.1, -1.4, 6.5), (63.45, -.4, 8), (63.4, .9, 7.2), (63.9, .9, 9.4), (64.4, 1.3, 9.8), (65.4, .9, 9.2), (68.4, .6, 6.4), (68.8, .6, 9.6)): ep.fumaca(a, x, -59.8, zz, 9, 'poof', .3)
for q in (TUM, TUM + .7, TUM + 1.4): ep.ev(q, *[f'particula {p} {R.uniform(-3, 4):.2f} -56.2 {R.uniform(3, 9.5):.2f} 0 -.05 0' for p in ['white_ash'] * 14 + ['poof'] * 7])
for y in (-56, -57):
    for x in range(-3, 4):
        for zz in range(3 if y == -56 else 5, 11 if y == -56 else 10):
            if y == -56 or zz == 6 or (x, zz) in LZ or (x, zz) in ((2, 7), (-1, 7), (-2, 5), (1, 4), (-2, 9)): bl(TETO, x, y, zz, 'air')
ep.ev(TETO, *[f'particula {q} {R.uniform(-3, 4):.2f} {R.uniform(-57, -56):.2f} {R.uniform(3, 10):.2f} {R.uniform(-.08, .08):.2f} {R.uniform(-.1, .12):.2f} {R.uniform(-.08, .08):.2f}' for q in ['poof'] * 46 + ['cloud'] * 16])
for i in range(14): ep.ev(73.1 + i * .3, f'particula dragon_breath {.5 + R.uniform(-1.0, 1.0):.2f} {-56.6 + R.uniform(-.3, .3):.2f} {6.6 + R.uniform(-.5, .5):.2f} {R.uniform(-.03, .03):.2f} -.03 -.05')
ep.fumaca(TETO + .5, .5, -58.4, 3.6, 4, 'smoke', .06)
# ---------------- símbolos
for q in (('zumbi', 'excl', .8, 2.3), ('zumbi', 'veia', 4.7, 7.0), ('zumbi', 'excl', 15.1, 16.6), ('zumbi', 'gota', 19.2, 21.2), ('vovo', 'cora', 29.0, 30.4), ('zumbi', 'gota', 36.6, 39.4), ('zumbi', 'excl', INCHA + .3, KAME + .3), ('vovo', 'excl', INCHA + .3, KAME + .3), ('zumbi', 'excl', 51.1, 52.4), ('zumbi', 'gota', 58.0, 62.6)): ep.simbolo(*q)
ep.camadas = dict(cor='eq=gamma=1.05:saturation=1.08:contrast=1.03', brilho=.40, linhas=[[BUM, BUM + .45], [FOGE, FOGE + .7], [TETO, TETO + .5]], clarao=[[APAGA - .02, .03, .25, .18]])
# ---------------- som
ambiente(som); som.corda(0, .5, [nota(q - 12) for q in (0, 1, 6)], .10, .1, 1200); [j('dig/wood' + str(i + 1), .03 + i * .12, .2) for i in range(3)]; j('random/explode1', BUM, .24); som.batida(BUM, 1.6, 36, 1.8); j('dig/wood3', BUM + .1, .22); j('mob/zombie/woodbreak', BUM + .05, .20); [j('dig/wood' + str(1 + i % 4), 1.0 + i * .14, .10) for i in range(4)]; j('step/wood3', .95, .2)
alegre(som, 2.5, 7.2, .04, .25, 262, .15); vupt(som, LISTA + .1, .06); [som.pizz(LISTA + .4 + i * .09, 330 + 40 * i, .045) for i in range(15)]; j('item/book/open_flip1', LISTA + .35, .22); j('item/book/open_flip2', LISTA + .9, .2)
for q in (9.35, 10.3, 11.75): som.sino(q + .3, (1568, 2093), .035, 7); som.tambor(q + .3, .2, 90)
alegre(som, 13.2, 18.6, .045, .24, 277, .16); [som.corda(18.8 + i * .75, .8, [nota(q)], .045, .1, 1200) for i, q in enumerate((7, 5, 3))]
alegre(som, 21.6, 32.4, .05, .22, 294, .2, (0, 4, 7, 12, 7, 4, 9, 7, 5, 9, 12, 9, 7, 5, 4, 2)); [j('mob/zombie/step' + str(1 + i % 5), 25.2 + i * .28, .10) for i in range(11)]; j('mob/villager/haggle1', 29.0, .05) if False else None; j('dig/grass2', 28.75, .16)
for i in range(16): j('mob/chicken/step' + str(1 + i % 2), BEBE - .6 + i * .22, .09)
for q in (BEBE + .1, BEBE + 1.8, BEBE + 3.0, 51.0, 63.6, 64.6): j('mob/chicken/say' + str(1 + int(q * 7) % 3), q, .16)
j('random/pop', BEBE + 2.05, .22); j('random/eat1', BEBE + 3.7, .12); j('random/eat2', BEBE + 4.1, .12)
# creeper: tudo para
som.corda(32.8, 6.6, [nota(q - 24) for q in (0, 1, 6)], .07, 1.2, 800); [j('step/grass' + str(1 + i % 4), 31.9 + i * .42, .08) for i in range(6)]; [som.sino(33.2 + i * .5, (1800 + 40 * (i % 2),), .010, 14) for i in range(13)]
j('random/fuse', INCHA, .20); som.corda(INCHA, 1.0, [nota(q) for q in (0, 1, 6)], .07, .9, 1600); j('random/burp', INCHA + 1.05, .24)
# kamehameha
som.corda(KAME + 1.3, APAGA - KAME - 1.3, [nota(q - 24) for q in (0, 7, 12)], .15, 3.0, 1600); d = D(APAGA - KAME - 1.3); f_ = 90 + 420 * (d / d[-1]) ** 2; som.por(np.sin(2 * np.pi * np.cumsum(f_) / SR) * (.02 + .07 * d / d[-1]) + passa(som.g.normal(0, 1, len(d)), 'band', [400, 2600]) * .05 * (d / d[-1]) ** 2, KAME + 1.3, 1, .4)
[j('random/click', 44.0 + i * .22, .05 + .008 * i) for i in range(9)]; j('random/fizz', APAGA + .05, .24); d = D(1.0); som.por(np.sin(2 * np.pi * np.cumsum(620 * np.exp(-d * 3.2) + 60) / SR) * np.exp(-d * 2.4) * .16, APAGA, 1, .3); [som.pizz(46.7 + i * .2, f, .05) for i, f in enumerate((262, 247, 233))]
alegre(som, 47.4, 50.6, .035, .28, 247); j('random/wood_click', BATE_B, .1) if False else None; som.batida(BATE_B + .3, .8, 60, .6); j('dig/wood4', BATE_B + .3, .24); j('random/chestopen', BATE_B + .15, .2); vupt(som, BATE_B + .5, .05, 400, 1800, .8); j('item/book/open_flip3', PAPEL - .1, .16)
doce(som, 52.8, 57.6, .034); [som.sino(56.6 + i * .12, (nota(q + 24),), .04, 5) for i, q in enumerate((0, 4, 7, 12))]
[som.sino(58.6 + i * .5, (900,), .012, 16) for i in range(3)]; som.tambor(59.8, .34, 60); som.corda(59.8, 2.4, [nota(q - 24) for q in (0, 3, 6)], .09, .4, 900)
alegre(som, FOGE, 65.7, .06, .125, 330, .24); [j('mob/zombie/step' + str(1 + i % 5), FOGE + .1 + i * .13, .12) for i in range(12)]; [som.pizz(66.1 + i * .24, 392 + 30 * (i % 3), .045) for i in range(5)]; j('random/pop', DA + .3, .2); som.sino(DA + .4, (1046, 1318), .04, 5); [som.pizz(68.1 + i * .1, 520 - 26 * i, .05) for i in range(8)]
for i, q in enumerate((TUM, TUM + .7, TUM + 1.4)): som.batida(q, 1.2 + .25 * i, 36, 1.0); j('random/explode3', q, .08 + .02 * i); j('block/chain/step1', q + .1, .06) if False else None
j('dig/wood2', TETO, .26); j('mob/zombie/woodbreak', TETO, .20); som.batida(TETO, 1.6, 30, 2.4); j('mob/enderdragon/wings1', TETO + .6, .22); j('mob/enderdragon/growl2', TETO + .9, .24); som.corda(TETO, 6.8, [nota(q - 24) for q in (0, 1, 7, 13)], .13, .9, 1000); j('mob/enderdragon/wings3', 76.8, .1)
[som.pizz(77.3 + i * .14, 294 + 40 * i, .05) for i in range(4)]; alegre(som, 78.0, 82.6, .046, .24, 294, .16); som.sino(82.0, (1046, 1568), .04, 4)
# legenda: zumbi e dragão, palavra por palavra; o Shed, a frase inteira
P_ = {a: json.loads((ep.V / f'{a}.json').read_text()) for a in 'zed'}; pal = []
for q, t, a, de, ate, *_ in FALAS:
    ws = [[w.replace('...Que', 'Que').replace('...Vó.', 'VÓ...'), t + x - de, t + min(y, ate) - de] for w, x, y in P_[a] if de - .06 <= (x + y) / 2 < ate]
    if q == 'eu' and t != KAME:
        g = [ws] if len(ws) <= 6 else [ws[:1], ws[1:]]
        for h in g: pal.append((q, h[0][1], h[-1][2] + (.3 if h is g[-1] else 0), ' '.join(w[0] for w in h)))
        continue
    j_ = []
    for w, x, y in ws:
        if j_ and (len(j_[-1][0]) == 1 or j_[-1][2] - j_[-1][1] < .12 and j_[-1][0][-1] not in '.!?,'): j_[-1] = [j_[-1][0] + ' ' + w, j_[-1][1], y]
        else: j_.append([w, x, y])
    for i, (w, x, y) in enumerate(j_): pal.append((q, max(0, x), j_[i + 1][1] if i + 1 < len(j_) and j_[i + 1][1] - y < .5 else min(y + .18, ep.dur), w))
legenda.escrever(SA, pal, {q: CORES.get(q) for q in ('zumbi', 'eu', 'dragao')}); ep.grava('XLIGHT_R=1.18\nXLIGHT_G=1.12\nXLIGHT_B=1.10\nTM_EXPOSURE=1.08\n', eco=.18)
