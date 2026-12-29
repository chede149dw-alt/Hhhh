"""O mundo acabou, e a gente controla os elementos · capítulo 4: a fortaleza"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from capitulo import *
ep = Episodio('elementos', sys.argv[1], 92.0, 74); som = ep.som; s_ = Trilha(ep); pl = ep.plano; X = .5
F_ = [('juca', 3.9, 'j4', 0, 1.88), ('juca', 8.3, 'j4', 3.0, 4.85), ('mel', 10.9, 'm4', 0, .94), ('shed', 13.8, 's4', 0, 1.88), ('mel', 17.2, 'm4', 2.30, 3.14), ('mel', 26.4, 'm4', 4.60, 7.2), ('shed', 30.4, 's4', 3.07, 5.06), ('mel', 34.0, 'm4', 8.70, 10.69), ('juca', 37.4, 'j4', 5.95, 8.1), ('mel', 40.0, 'm4', 11.70, 13.2), ('mel', 48.6, 'm4', 14.4, 17.5), ('shed', 54.6, 's4', 5.70, 8.7), ('nina', 64.0, 'n4', .1, 2.46), ('nina', 67.6, 'n4', 4.03, 9.9), ('juca', 75.8, 'j4', 9.55, 12.6)]
for f in F_: ep.fala(*f[:5], .13, .2)
S2, S3, S4, S5, S6, S7, S8, S9, S10, S11, S11b, S12, S13, S13b, S14, S15, S15b, S16, S17, S17b, S18, FIM = 3.4, 6.6, 10.2, 13.0, 16.2, 19.5, 25.0, 30.0, 33.0, 37.0, 39.8, 42.0, 46.4, 53.4, 58.4, 62.0, 63.7, 67.2, 74.2, 78.6, 82.4, 86.6
CAI, trk = 19.9, lambda a, z, f, p=.1: [(a + i * p, f(a + i * p)) for i in range(int((z - a) / p) + 2)]
ep.hora = [(0, 24500), (S13 - .01, 24800), (S13, 25000), (S15 - .01, 25200), (S15, 14200), (99, 14500)]
# ================= câmera
pl(0, S2, [(0, (X + .4, -59.3, -7.2)), (1.8, (X + .6, -58.9, -9.4)), (S2, (X + .9, -58.6, -10.6))], [(0, (X + .2, -58.4, 0)), (1.8, (X, -53.5, 0)), (S2, (X, -53, 0))], [(0, 60), (S2, 66)], 1.3)
pl(S2, S3, [(S2, (5.6, -58.7, -6.4)), (S3, (5.0, -58.6, -5.9))], [(S2, (1.4, -58.7, -2.6)), (S3, (1.6, -58.6, -2.4))], [(S2, 52), (S3, 46)], .5)
pl(S3, S4, [(S3, (X + .5, -58.7, -.5)), (S4, (X + .7, -58.6, -.8))], (X + .5, -58.85, -3.5), [(S3, 66), (S4, 58)], .9)
pl(S4, S5, [(S4, (X + 1.4, -57.6, -8.0)), (S5, (X + 1.0, -57.0, -7.4))], (X, -43.9, .9), [(S4, 30), (S5, 20)], .5)
pl(S5, S6, [(S5, (.7, -57.2, -1.0)), (S6, (.3, -57.7, -1.4))], (-.5, -58.4, -3.5), [(S5, 52), (S6, 44)], .5)
pl(S6, S7, [(S6, (X + .8, -44.35, -1.7)), (S7, (X + .5, -44.2, -1.3))], (X, -43.42, .9), [(S6, 48), (S7, 36)], .5)
pl(S7, S8, [(S7, (5.4, -58.6, -12.4)), (22.4, (4.0, -58.8, -10.4)), (S8, (2.2, -58.8, -8.4))], [(S7, (X, -51, 1)), (21.6, (X, -56, 1)), (S8, (-.2, -58.7, -2.4))], [(S7, 66), (S8, 54)], 1.1)
pl(S8, S9, [(S8, (-4.3, -58.75, -2.8)), (S9, (-3.7, -58.65, -2.8))], (-.4, -58.72, -2.85), [(S8, 46), (S9, 40)], .4)
pl(S9, S10, [(S9, (.36, -58.35, -1.75)), (S10, (.30, -58.38, -1.85))], (-.55, -58.42, -3.5), [(S9, 48), (S10, 42)], .4)
pl(S10, S11, [(S10, (.42, -58.38, -3.95)), (S11, (.32, -58.4, -3.8))], (-.52, -58.42, -2.2), [(S10, 48), (S11, 40)], .4)
pl(S11, S11b, [(S11, (.1, -57.95, -5.7)), (S11b, (.4, -58.05, -5.4))], (2.5, -58.5, -3.5), [(S11, 52), (S11b, 44)], .6)
pl(S11b, S12, [(S11b, (1.75, -58.55, -2.1)), (S12, (1.6, -58.5, -2.2))], (-.5, -58.6, -2.85), [(S11b, 52), (S12, 46)], .4)
pl(S12, S13, [(S12, (1.5, -58.9, -7.4)), (S13, (1.4, -58.75, -6.6))], [(S12, (1.6, -58.8, -3.3)), (S13, (1.5, -58.7, -3.2))], [(S12, 52), (S13, 44)], .5)
pl(S13, S13b, [(S13, (X, -57.6, -1.0)), (49.0, (X - .6, -54.6, 3.5)), (S13b, (X - 1.6, -51.6, 7.0))], [(S13, (X, -58.0, 14)), (S13b, (X + .6, -58.6, 26))], [(S13, 64), (S13b, 70)], .4)
pl(S13b, S14, [(S13b, (X + .2, -58.6, 17.4)), (S14, (X + .1, -58.5, 16.8))], (X + .45, -58.55, 14.0), [(S13b, 60), (S14, 54)], .4)
pl(S14, S15, [(S14, (4.0, -58.9, 11.9)), (S15, (4.4, -58.85, 11.5))], (5.7, -58.85, 9.0), [(S14, 46), (S15, 38)], .4)
pl(S15, S15b, [(S15, (X - 1.4, -58.2, 21.0)), (S15b, (X - 1.0, -58.4, 21.6))], (X, -59.1, 28), [(S15, 60), (S15b, 56)], .4)
pl(S15b, S16, [(S15b, (2.2, -59.0, 26.3)), (S16, (2.0, -59.05, 26.6))], (1.45, -59.12, 28.6), [(S15b, 48), (S16, 38)], .4)
pl(S16, S17, [(S16, (-44.5, -59.1, -47.4)), (69.6, (-44.5, -58.4, -45.0)), (72.0, (-42.5, -58.5, -41.4)), (S17, (-42.4, -58.5, -41.2))], [(S16, (-44.5, -55.0, -34)), (69.6, (-44.5, -57.4, -36)), (72.0, (-44.3, -58.75, -38.6)), (S17, (-44.3, -58.75, -38.6))], [(S16, 70), (S17, 46)], .5)
pl(S17, S17b, [(S17, (2.4, -58.95, 25.8)), (S17b, (2.6, -58.98, 26.1))], (3.02, -59.08, 27.9), [(S17, 48), (S17b, 38)], .5)
pl(S17b, S18, [(S17b, (X + .1, -58.5, 22.4)), (S18, (X + .3, -58.6, 23.1))], (X + .3, -59.05, 28), [(S17b, 56), (S18, 48)], .4)
pl(S18, FIM + .3, [(S18, (8.6, -58.3, -30.4)), (FIM + .3, (8.2, -58.1, -29.6))], [(S18, (5.4, -58.0, -24)), (FIM + .3, (5.0, -57.4, -24))], [(S18, 48), (FIM + .3, 42)], .4)
pl(FIM + .3, 999, (0, 40, 20), (0, 60, 21), 60, .1)
for q in ((.15, 2.2, 1.6), (7.4, 1.6, 2.6), (CAI, 3.0, 1.3), (21.6, 1.8, 3), (42.4, .9, 5), (72.9, 2.4, 2.0)): ep.tremor(*q)
# ================= elenco
sh, ju, ml, ni, te, dc, ir = elenco(ep, 'shed', 'juca', 'mel', 'nina', 'teo', 'deco', 'iris')
fg = lambda x, z: math.degrees(math.atan2(-(X - x), 25.2 - z)) % 360; RODA = dict(shed=(-2.2, 27.8), mel=(-.7, 28.6), nina=(1.45, 28.6), juca=(3.02, 27.9), teo=(-3.7, 26.8), deco=(4.4, 26.7)); SY = -.62
senta = lambda t, r, f=0: r.update(pernas=[-85 + 2 * S(t * 1.2 + f), -83 + 2 * S(t * 1.1 + f + 1)])
sh.vivo = [(0, S6), (S7, S11), (S11b, S14), (S15, S16), (S17, S18)]; sh.onde = [(0, (-.5, 0, -4.0)), (.25, (-.5, 0, -3.1)), (.8, (-.5, 0, -3.9)), (S2 - .01, (-.5, 0, -3.9)), (S2, (-.5, 0, -3.5)), (S12 - .01, (-.5, 0, -3.5)), (S12, (.0, 0, -3.3)), (S13 - .01, (.0, 0, -3.3))] + trk(S13, S13b - .1, lambda t: (X - 1.3, 0, .5 + 1.25 * (t - S13))) + [(S13b, (X - .85, 0, 14.0)), (S14, (X - .85, 0, 14.0)), (S15, (RODA['shed'][0], SY, RODA['shed'][1])), (999, (RODA['shed'][0], SY, RODA['shed'][1]))]
sh.giro = [(0, 0), (S12 - .01, 0), (S12, 180), (S13 - .01, 180), (S13, 0), (S15 - .01, 0), (S15, fg(*RODA['shed'])), (999, fg(*RODA['shed']))]; sh.olha = [(0, (0, 0)), (.6, (-20, 0)), (3.2, (-34, 0)), (S2, (0, 0)), (4.0, (0, 30)), (S3, (0, 0)), (7.8, (16, 20)), (8.6, (0, 30)), (S5, (-30, 0)), (S6, (-30, 0)), (S7, (-34, 0)), (22, (-6, 0)), (S8, (0, 0)), (S9, (0, 0)), (32, (4, -8)), (S11, (0, 0)), (S11b, (0, -58)), (S12, (0, -10)), (44, (0, 34)), (S13, (0, 0)), (48, (-10, 40)), (50, (-10, -40)), (52, (0, 0)), (S13b, (0, 0)), (54.4, (-8, -30)), (56, (0, -44)), (S14, (0, -44)), (S15, (8, 0)), (64, (0, -44)), (S16, (0, -44)), (S17, (0, -44)), (S17b, (0, -50)), (999, (0, -50))]
sh.gestos = [(.3, 1.4, 'cai'), (1.5, 3.2, 'defende'), (S12, S13, 'cintura'), (S13b + .6, S14, 'ombros'), (S15, 999, 'maos_colo')]
GESTOS.update(maos_colo=lambda t: ([-46 + 2 * S(t * 2), -18, 0], [-46 + 2 * S(t * 2 + .5), 18, 0]), ombro_d=lambda t: ([12, 0, 82], [-10, 0, -8]), ombro_e=lambda t: ([-10, 0, 8], [12, 0, -82]), quebra=lambda t: ([-90 + 60 * suave(t, .5, .7), 0, 0], [-90 + 60 * suave(t, .5, .7), 0, 0]), estala=lambda t: ([-88, -10 + 14 * suave(t, .3, .42), 0], [-8, 0, -8]), puxa_al=lambda t: ([-96 + 40 * suave(t, 2.6, 2.9), 0, 0], [-10, 0, -8]))
sh.espanto = [(0, 1), (3, .7), (S2, .2), (7.4, 1), (S5, .2), (S7, .6), (S8, .3), (S9, .1), (S12, 0), (S13, .7), (S15, .1), (S17b, .3)]; sh.triste = [(0, 0), (S5, .5), (S7, .1), (S8, .5), (S9, .7), (32.4, .4), (S10, 0)]; sh.feliz = [(31.6, 32.8), (43.8, S13), (57.4, S14)]; sh.inclina = [(0, 0), (S9, 6), (S11, 0), (S15, 0)]; sh.folego = [(0, 3), (S2, 1), (S7, 2), (S8, 1.2)]
ju.vivo = [(0, S6), (S7, S9), (S11, S11b), (S12, S14), (S15, S15b), (S17, S18)]; ju.onde = [(0, (2.5, 0, -4.0)), (.25, (2.5, 0, -3.1)), (.8, (2.5, 0, -3.9)), (S2 - .01, (2.5, 0, -3.9)), (S2, (2.0, 0, -2.0)), (6.3, (2.0, 0, -2.0)), (S3 - .01, (2.0, 0, -2.0)), (S3, (2.5, 0, -3.5)), (43.0, (2.5, 0, -3.5)), (43.6, (2.42, 0, -3.3)), (S13 - .01, (2.42, 0, -3.3))] + trk(S13, S13b - .1, lambda t: (X + 1.7, 0, .2 + 1.25 * (t - S13))) + [(S13b, (X + 2.0, 0, 14.6)), (S14, (X + 2.0, 0, 14.6)), (S15, (RODA['juca'][0], SY, RODA['juca'][1])), (999, (RODA['juca'][0], SY, RODA['juca'][1]))]
ju.giro = [(0, 0), (S7, 0), (S8, 60), (S11, 90), (42.8, 90), (43.5, 180), (S13 - .01, 180), (S13, 0), (S15 - .01, 0), (S15, fg(*RODA['juca'])), (999, fg(*RODA['juca']))]; ju.olha = [(0, (0, 0)), (.6, (-20, 0)), (3.2, (-34, 0)), (S2, (0, 0)), (6.0, (-20, 0)), (S3, (0, 0)), (7.8, (16, -20)), (8.4, (0, 0)), (S5, (-20, 0)), (S7, (-20, 0)), (S8, (0, 20)), (S11, (0, 0)), (S12, (0, 0)), (44, (0, -30)), (S13, (0, 0)), (49, (-8, 40)), (51, (0, -30)), (S13b, (0, 0)), (S15, (6, 0)), (S17, (6, 20)), (75.6, (0, 30)), (76.8, (0, -26)), (78.2, (-10, 0)), (S17b, (-24, 14)), (999, (-24, 14))]
ju.gestos = [(.3, 1.4, 'cai'), (1.5, 3.2, 'cabecao'), (3.6, 6.2, 'bate'), (43.7, S13, 'solto'), (S15, S17 - .1, 'maos_colo'), (75.5, 78.4, 'ombros'), (78.5, 80.4, 'pensa'), (80.5, 999, 'maos_colo')]; ju.espanto = [(0, 1), (3, .5), (S2, .1), (7.4, 1), (10, .8), (S7, 1), (S8, .3), (S11, .5), (S12, .2), (S13, .8), (S15, .1), (65, .3), (S17, 1), (999, .8)]; ju.bravo = [(0, 0), (8.2, .7), (S7, 0), (S11, .8), (S11b, 0)]; ju.feliz = [(4.2, 6.2), (44.0, S13)]; ju.triste = [(0, 0), (S11, .3), (S12, 0)]; ju.folego = [(0, 3), (S2, 1), (S17, 2.6)]
ml.vivo = [(.3, S5), (S6, S9), (S10, S11), (S11b, S14), (S15, S15b), (S17b, S18)]; ml.onde = [(0, (X, 15, .9)), (CAI + .1, (X, 15, .9)), (21.5, (X, .55, .4)), (22.2, (X, .55, .4)), (22.5, (X - .1, 0, -.1)), (23.2, (X - .4, 0, -.6)), (24.2, (-.5, 0, -2.2)), (S12 - .01, (-.5, 0, -2.2)), (S12, (1.55, 0, -2.2)), (43.0, (1.55, 0, -2.6)), (43.6, (1.62, 0, -3.25)), (S13 - .01, (1.62, 0, -3.25))] + trk(S13, S13b - .1, lambda t: (X + .2, 0, 1.6 + 1.25 * (t - S13))) + [(S13b, (X + .62, 0, 13.6)), (S14, (X + .62, 0, 13.6)), (S15, (RODA['mel'][0], SY, RODA['mel'][1])), (999, (RODA['mel'][0], SY, RODA['mel'][1]))]
ml.giro = [(0, 180), (S11 - .01, 180), (S11b, 180), (S12 - .01, 180), (S12, 200), (43.0, 200), (43.5, 180), (S13 - .01, 180), (S13, 0), (S15 - .01, 0), (S15, fg(*RODA['mel'])), (999, fg(*RODA['mel']))]
ml.olha = [(0, (30, 0)), (S4, (38, 0)), (S6, (34, 0)), (17.0, (34, 0)), (17.3, (26, 0)), (S7, (30, 0)), (21.6, (0, 0)), (S8, (0, 0)), (29.2, (8, 0)), (S10, (4, 0)), (34.0, (10, 26)), (35.6, (12, 34)), (36.4, (4, 4)), (S11b, (0, 0)), (40.1, (0, 60)), (41.6, (0, 60)), (S12, (0, 0)), (44, (0, 30)), (S13, (0, 0)), (49, (0, 40)), (51, (0, -40)), (S13b, (0, 0)), (54.6, (0, 34)), (57, (6, 30)), (S14, (0, 0)), (S15, (4, -30)), (S17b, (0, -46)), (999, (0, -46))]
ml.gestos = [(.3, 2.2, 'ergue'), (S4, 12.8, 'manda'), (CAI - .5, CAI + .4, 'quebra'), (23.0, 24.2, 'corre2'), (26.2, 29.0, 'cintura'), (33.2, S11, 'dedinhos'), (42.1, 42.9, 'estala'), (43.7, S13, 'ombro_d'), (48.6, 52, 'apresenta'), (S13b, S14, 'costas'), (S15, 999, 'maos_colo')]
ml.bravo = [(0, 1), (17.1, .9), (17.4, 0), (S8, .3), (26.4, .6), (29.4, .1), (S10, 0)]; ml.espanto = [(0, 0), (17.1, 0), (17.4, 1), (S7, .7), (S8, .2), (S10, .1), (S13, 0), (S17b, .5)]; ml.triste = [(0, 0), (S7, .5), (S8, .7), (29.6, .6), (S10, .2), (S11, 0)]; ml.cor = [(0, 0), (S9, 0), (S10, .6), (34.6, 1), (S11b, .5), (S12, 0), (S13b, .3), (S14, 0)]; ml.feliz = [(43.8, S13), (50.6, 52.4), (57.0, S14)]; ml.folego = [(0, 2), (S8, 1.8), (S10, 1.3), (S12, 1)]; ml.inclina = [(0, 0), (S6, 0), (17.6, 7), (S7, 0), (S10, -6), (S11, 0)]
ep.simbolo('mel', 'excl', 40.2, 40.9)
for a, q, f in ((ni, 'nina', 0), (te, 'teo', 2), (dc, 'deco', 4)):
    a.vivo = [(S13, S14), (S15, S16 if q != 'deco' else S16), (S17b, S18)]; w = dict(nina=(-6.0, 15.0), teo=(4.6, 18.6), deco=(9.3, 21.6))[q]; a.onde = [(0, (w[0], 0, w[1])), (S15 - .01, (w[0], 0, w[1])), (S15, (RODA[q][0], SY, RODA[q][1])), (999, (RODA[q][0], SY, RODA[q][1]))]; a.giro = [(0, dict(nina=250, teo=150, deco=130)[q]), (S15 - .01, dict(nina=250, teo=150, deco=130)[q]), (S15, fg(*RODA[q])), (999, fg(*RODA[q]))]; a.gestos = [(S13, S14, dict(nina='acena', teo='cintura', deco='cobra')[q]), (S15, 999, 'maos_colo')]; dj = math.degrees(math.atan2(-(RODA['juca'][0] - RODA[q][0]), RODA['juca'][1] - RODA[q][1])) - fg(*RODA[q]); dj = (dj + 180) % 360 - 180; a.olha = [(0, (0, 0)), (S15, (8, 0)), (S17b, (0, max(-62, min(62, dj)))), (999, (0, max(-62, min(62, dj))))]; a.extra = lambda t, k, r, f=f: senta(t, r, f) if t >= S15 else None; a.espanto = [(0, .1), (S17b, .4)]
ni.triste = [(0, .3), (S15, .8)]; ni.olha = [(0, (0, 0)), (S15, (20, 0)), (64.0, (12, 0)), (65.0, (0, 8)), (S16, (4, 0))] + ni.olha[2:]; ni.gestos = [(S13, S14, 'acena'), (S15, 999, 'maos_colo')]; ni.inclina = [(0, 0), (64, 5)]
def sent(t, k, r): t >= S15 and senta(t, r, 1)
sh.extra = sent; ju.extra = sent; ml.extra = sent
ir.vivo = [(S18, FIM + .3)]; ir.onde = [(0, (5.6, 0, -25.2))]; ir.giro = [(0, 8)]; ir.gestos = [(S18, 84.4, 'mira'), (84.6, 999, 'manda')]; ir.bravo = [(0, 1)]; ep.ev(S18 - .1, 'item iris mainhand minecraft:spyglass')
SO = bonecos.gente(ep.saida, SK / 'soldado.png', 'soldado')
for i, (x, z) in enumerate(((3.2, -26.6), (8.0, -23.6), (1.4, -24.2), (10.6, -25.8))): q = ep.ator(f'sol{i}', dict(SO), fase=i * .5); q.visual['luz'] = 9; q.vivo = [(S18, FIM + .3)]; q.onde = [(0, (x, 0, z))]; q.giro = [(0, 4 - 3 * i)]; q.gestos = [(S18, 999, 'mira')]; q.sem_piscar = [(0, 999)]
# quem puxou? só a silhueta
from PIL import Image
pt = Image.open(SK / 'juca.png').convert('RGBA'); a_ = pt.getchannel('A'); pt = Image.new('RGBA', pt.size, (7, 7, 11, 255)); pt.putalpha(a_); pt.save(ep.saida / 'preto.png'); FGV = bonecos.gente(ep.saida, ep.saida / 'preto.png', 'figura'); fi = ep.ator('figura', FGV, fase=.3, luz=0); fi.visual['luz'] = 0
fi.vivo = [(S16, S17)]; fi.onde = [(0, (-44.5, 0, -39.5))]; fi.giro = [(0, 0)]; fi.gestos = [(70.2, 999, 'puxa_al')]; fi.sem_piscar = [(0, 999)]
# ================= objetos
KV = bonecos.carrinho(ep.saida); KV['luz'] = 12; KP = {n['nome']: E(1.28, sx=1.28, sz=1.34) for n in KV['pecas']}; CARRO = lambda t: (4.6, -4.4, 60) if t < S13 else (5.2, 9.2, 200)
ep.objeto('carro', KV, lambda t, k: parado((CARRO(t)[0], -60, CARRO(t)[1]), CARRO(t)[2], KP) if t < S15 else None)
CV = bonecos.cleber(ep.saida); CV['luz'] = 14
def cleb(t, k):
    if t < S15: return parado((CARRO(t)[0], -59.72, CARRO(t)[1]), 0 if t < S13 else 290 if t > S14 else 0, peixe_vivo(t))
    if S15 <= t < S15b or S17 <= t < S18: return parado((4.05, -60, 28.3), 140, peixe_vivo(t))
ep.objeto('cleber', CV, cleb)
GV = bonecos.galinha(ep.saida); GV['luz'] = 14
def galinha(t, k):
    if not S14 <= t < S15: return None
    b_ = suave(t, 60.1, 60.25) * (1 - suave(t, 60.9, 61.1)); a = abs(S(t * 26)) * 105 * b_; return parado((6.5, -59.0 + .10 * b_ * abs(S(t * 26)), 9.0), 90, dict(oculos=NADA, asaD=E(1, rz=a), asaE=E(1, rz=-a), pescoco=E(1, ry=ch(t, (S14, 0), (59.1, 0), (59.2, -34), (59.8, -34), (59.9, 0)), rx=6 * S(t * 5))))
ep.objeto('galinha', GV, galinha)
NP = bonecos.placa(ep.saida, 'naopuxe', dict(a=[('NÃO PUXE', '#ff5a4a', 300)]), larg=26, alt=9); NP['luz'] = 9; ep.objeto('naopuxe', NP, lambda t, k: parado((-44.5, -56.6, -36.1), 180, {f'a{i}': E(1) for i in range(5)}) if S16 <= t < S17 else None)
# pedras: a muralha sobe, prende, cai
PD = random.Random(9); MR = ['stone_bricks', 'stone_bricks', 'cracked_stone_bricks', 'cobblestone', 'andesite', 'mossy_stone_bricks']
for j in range(3, 15): ep.ev(.12 + (j - 3) * .11, *[f'bloco {x} {-60 + j} {z} {PD.choice(MR)}' for x in range(-24, 26) for z in (0, 1) if j < 14 or x % 2]); ep.fumaca(.12 + (j - 3) * .11, PD.uniform(-6, 7), -59.4 + (j - 3) * .5, -.6, 9, 'poof', 2.6)
CEL = lambda cx, cz: [(cx + a, cz + c) for a in (-1, 0, 1) for c in (-1, 0, 1) if a or c]
for cx in (-1, 2):
    ep.ev(7.4, *[f'bloco {a} -60 {c} {PD.choice(MR)}' for a, c in CEL(cx, -4)]); ep.ev(7.5, *[f'bloco {a} -59 {c} stone_brick_slab' for a, c in CEL(cx, -4)]); ep.fumaca(7.45, cx + .5, -59.4, -3.5, 26, 'poof', 1.3)
ep.ev(21.4, *[f'bloco {a} {y} {c} air' for a, c in CEL(-1, -4) for y in (-60, -59)]); ep.fumaca(21.45, -.5, -59.4, -3.5, 22, 'poof', 1.2); ep.ev(42.45, *[f'bloco {a} {y} {c} air' for a, c in CEL(2, -4) for y in (-60, -59)]); ep.fumaca(42.5, 2.5, -59.4, -3.5, 26, 'poof', 1.2)
for j in range(15):
    t = CAI + (14 - j) * .085; w_ = 7 + j // 2; ep.ev(t, *[f'bloco {x} {-60 + j} {z} air' for x in range(-w_ + PD.randint(-1, 1), w_ + 1 + PD.randint(-1, 1)) for z in (0, 1)]); ep.fumaca(t, PD.uniform(-6, 7), -60 + j, -.4, 12, 'poof', 3.2); ep.fumaca(t + .2, PD.uniform(-6, 7), -59 + j * .4, -1, 5, 'campfire_cosy_smoke', 3.0)
QP = [(PD.uniform(-7.5, 8.5), PD.uniform(.5, 14), PD.uniform(-1.4, 1.0), PD.uniform(.8, 2.3), PD.uniform(-1.6, .6), PD.uniform(-200, 200)) for _ in range(96)]
for q, it in enumerate(('stone_bricks', 'cobblestone', 'mossy_stone_bricks')):
    def cai(t, k, q=q):
        if not CAI <= t < S13: return None
        pe = {}
        for n_, (x, h, z, s, vz, g) in enumerate(QP[q * 32:q * 32 + 32]): t0 = CAI + (14 - h) * .085; u = max(0, t - t0); y = h - 9 * u * u; T = math.sqrt(max(0, h - s * .2) / 9); w = min(u, T); some = 1 - suave(t, 23.0, 24.4) * (1 if abs(x) < 3.5 and z + vz * T * 1.2 < .5 else 0); pe[f'g{n_}'] = peca_em(x, max(y, s * .22), z + vz * w * 2, s * some, s * some, s * some, g * w, g * .7 * w + n_ * 20, 0) if t > t0 else NADA
        return parado((X, -60, .5), 0, pe)
    ep.objeto(f'queda{q}', dict(bonecos.item_solto(ep.saida, f'queda{q}', f'minecraft:{it}'), luz=10), cai)
ep.objeto('voando', dict(bonecos.item_solto(ep.saida, 'voando', 'minecraft:cobblestone'), luz=12), lambda t, k: parado((X, -45, .9), 0, {f'g{i}': peca_em(math.cos(i * 2.4 + t * .7) * (1.5 + .4 * (i % 3)), .5 + .22 * i + .12 * S(t * 2 + i) - 9 * max(0, t - 17.5 - .04 * i) ** 2, math.sin(i * 2.4 + t * .7) * (1.5 + .4 * (i % 3)), .5 + .2 * (i % 3), .5 + .2 * (i % 3), .5 + .2 * (i % 3), i * 40 + t * 30, i * 77, 20 * i) for i in range(11)}) if S4 <= t < 18.6 else None)
ep.objeto('plataforma', dict(bonecos.item_solto(ep.saida, 'plataforma', 'minecraft:stone_bricks'), luz=10), lambda t, k: (lambda p: parado((p[0], -60 + min(p[1], 15) - .28 if t < 22.2 else -59.73, p[2] if t < 22.2 else .4), 20 * (t - CAI) if t < 21.5 else 32, dict(g0=peca_em(0, 0, 0, 2.6, 1.1, 2.6))))(vetor(t, ml.onde)) if CAI + .1 <= t < S13 else None)
ep.ev(S15 - .6, *[f'bloco {x} {y} {z} {PD.choice(MR)}' for x in range(-24, 26) for y in range(-60, -46) for z in (0, 1)])       # à noite a muralha está de pé de novo
fogo(ep, 'fogueira', lambda t: (.5, -59.62, 25.5), lambda t: (1.05, 1.25) if t >= S15 else None); fogo(ep, 'fogueira2', lambda t: (.5, -59.65, 25.5), lambda t: (.7, 1.7) if t >= S15 else None, 4)
# as cores fugindo do castelo
cores_no_ceu(ep, 'fuga', 72.9, S17, lambda t: (-44.5, -57.4 + 22 * suave(t, 72.9, 74.4), -37 + 4 * suave(t, 72.9, 74.4)), dirc=(.1, -.9, -.2), tam=.5); aura(ep, 'estouro', '#ffffff', '#b46bff', lambda t: (-44.5, -59.6, -37.4), lambda t: ch(t, (72.85, 0), (73.0, 2.0), (S17, 1.6)) if 72.85 < t < S17 else 0, ondas=[72.95, 73.3, 73.7], tam=1.4, raios=True)
ep.ev(72.9, *[f'bloco -45 -58 {z} light[level=15]' for z in (-40, -36)], 'bloco -45 -59 -38 lever[face=floor,facing=north,powered=false]')
cinza(ep, 0, S15, X, lambda t: -4 if t < S13 else 12, 8, 8, 4); brasas(ep, S15, S18, X, 26, 1.0, .8, 1, (-59.6, -58)); cinza(ep, S16, S17, -44.5, -41, 5, 5, 4, (-60, -53)); cinza(ep, S18, FIM, 6, -25, 6, 5, 4)
ep.camadas = dict(cor='', brilho=.5, crf=23, linhas=[[.1, .7], [7.4, 7.8], [CAI, CAI + .5]], clarao=[[72.88, .06, 1.2, .9], [CAI, .06, .4, .18]], pretos=[[S15 - .5, S15 + .1, .45, .7], [S16 - .25, S16, .22, .3], [S17 - .12, S17 + .05, .1, .35], [S18 - .3, S18, .28, .4], [FIM - .4, FIM + 4.9, .4, .3]],
    cores=[cor_(0, S13, 1.18, 1.06), cor_(S13, S15, 1.18, 1.10), cor_(S15, S16, 1.38, 1.10), cor_(S16, S17, 1.34, .70), cor_(S17, S18, 1.38, 1.10), cor_(S18, 999, 1.45, .95)])
# ================= cenário
m = Mundo(214, 24500); r = m.r; F, B_ = m.F, m.B
for z0 in (-70, -30, 10, 50): F(-75, -61, z0, 0, -61, z0 + 39, 'coarse_dirt'); F(1, -61, z0, 75, -61, z0 + 39, 'coarse_dirt')
for z0 in (-70, -40, -10, 20, 50): [F(x0, y, z0, x0 + 27, y + 15, z0 + 29, 'air') for x0 in (-58, -30, -2, 26) for y in (-60, -44)]
[m.morro(x, z, a, h, .5, 2.) for x, z, a, h in ((-50, 30, 15, 26), (-54, 62, 16, 34), (-22, 74, 17, 30), (54, 40, 15, 28), (56, 8, 14, 22), (18, 76, 16, 36), (44, 70, 15, 30), (-60, -8, 12, 20), (60, -26, 13, 24), (-14, -62, 12, 20), (24, -64, 14, 24))]
m.entulho(-26, -40, 28, -1, 1500, lambda x, z: abs(x - 1) < 6 and z > -12)
for x, z, h in ((-14, -9, 3), (13, -11, 4), (-11, -20, 2), (17, -18, 3), (-20, -14, 5), (22, -8, 3), (-8, -30, 3), (15, -32, 4)): F(x, -60, z, x + 1, -60 + h, z + 1, 'stone_bricks'); B_(x, -59 + h, z, 'cobblestone'); B_(x + 2, -60, z, 'cobblestone_wall'); B_(x - 1, -60, z + 1, 'dead_bush')
# muralha (as fileiras de cima nascem na cena)
for x in range(-24, 26):
    for y in range(-60, -57): F(x, y, 0, x, y, 1, r.choice(MR))
for x in (-24, -13, 13, 24): F(x - 1, -60, -1, x + 2, -44, 2, 'stone_bricks'); [B_(a, -43, c, 'stone_brick_wall') for a in (x - 1, x + 2) for c in (-1, 2)]; B_(x, -43, 0, 'soul_campfire[lit=true]' if False else 'campfire[lit=true]'); [B_(x + a, -60 + h, -1, r.choice(['mossy_cobblestone', 'cobblestone', 'andesite'])) for a in range(-1, 3) for h in r.sample(range(16), 5)]; F(x, -54, -2, x + 1, -49, -2, 'orange_wool'); F(x, -52, -2, x + 1, -51, -2, 'cyan_wool')
F(-24, -60, 3, -24, -52, 46, 'stone_bricks'); F(25, -60, 3, 25, -52, 46, 'stone_bricks'); F(-24, -60, 46, 25, -52, 46, 'stone_bricks')
# a vila lá dentro
F(-22, -61, 3, 24, -61, 44, 'grass_block'); F(-1, -61, -6, 2, -61, 36, 'dirt_path'); F(-3, -61, 23, 5, -61, 31, 'dirt_path'); [B_(r.randint(-20, 22), -61, r.randint(3, 43), r.choice(['dirt_path', 'moss_block', 'coarse_dirt'])) for _ in range(160)]
m.casa(-15, 6, 8, 6, 4, 'stone_bricks', 'dark_oak_planks', 'spruce_log', -1); m.casa(-17, 18, 8, 7, 4, 'cobblestone', 'spruce_planks', 'oak_log', -1); m.casa(12, 28, 9, 7, 4, 'stone_bricks', 'dark_oak_planks', 'spruce_log', -1); m.casa(-14, 32, 9, 7, 5, 'mossy_stone_bricks', 'spruce_planks', 'oak_log', -1); m.casa(10, 6, 8, 6, 4, 'cobblestone', 'dark_oak_planks', 'oak_log', -1)
for x0, z0, q in ((-9, 26, 'wheat[age=7]'), (6, 34, 'carrots[age=7]'), (-7, 38, 'potatoes[age=7]')): F(x0, -61, z0, x0 + 4, -61, z0 + 5, 'farmland[moisture=7]'); F(x0 + 2, -61, z0, x0 + 2, -61, z0 + 5, 'water'); [F(a, -60, z0, a, -60, z0 + 5, q) for a in (x0, x0 + 1, x0 + 3, x0 + 4)]
for x, z, c in ((-6, 10, 'red'), (6, 13, 'orange'), (-7, 21, 'light_blue')): [F(x - 1 + 0, -60 + i, z - 2 + i, x + 2, -60 + i, z - 2 + i, f'{c}_wool') or F(x - 1, -60 + i, z + 2 - i, x + 2, -60 + i, z + 2 - i, f'{c}_wool') for i in range(3)]
for x, z in ((-3, 6), (4, 6), (-3, 14), (4, 20), (-3, 22), (6, 24), (-5, 31), (6, 31), (-3, 38), (4, 38)): m.lampiao(x, z, 2)
for z in (9, 17, 27): [B_(x, -55, z, 'chain[axis=x]') for x in range(-5, 7)]; [B_(x, -56, z, 'lantern[hanging=true]') for x in (-3, 0, 3, 6)]; F(-6, -60, z, -6, -55, z, 'spruce_fence'); F(7, -60, z, 7, -55, z, 'spruce_fence')
F(8, -60, 20, 8, -60, 23, 'barrel[facing=west]'); [F(7, -56, z, 11, -56, z, 'red_wool' if z % 2 else 'white_wool') for z in range(19, 25)]; [F(x, -60, z, x, -57, z, 'spruce_fence') for x in (7, 11) for z in (19, 24)]; B_(8, -59, 21, 'melon'); B_(8, -59, 23, 'pumpkin')
F(-2, -60, 6, 3, -57, 24, 'air'); B_(6, -60, 9, 'barrel[facing=up]'); B_(5, -61, 9, 'dirt_path'); F(4, -60, 8, 5, -58, 12, 'air')
B_(0, -60, 25, 'campfire[lit=false]'); [B_(a, -61, c, 'cobblestone') for a in (-1, 0, 1) for c in (24, 25, 26)]; F(-5, -60, 26, 6, -58, 30, 'air')
for x, z, q in ((-1, 32, 'oak_log[axis=x]'), (0, 32, 'oak_log[axis=x]'), (1, 32, 'oak_log[axis=x]'), (7, 28, 'hay_block'), (7, 29, 'hay_block'), (-6, 28, 'barrel'), (-6, 27, 'pumpkin')): B_(x, -60, z, q)
F(8, -61, 13, 11, -61, 16, 'stone_bricks'); F(9, -61, 14, 10, -61, 15, 'water'); [B_(x, -60, z, 'cobblestone_wall') for x in (8, 11) for z in (13, 16)]
for _ in range(260): x, z = r.randint(-21, 23), r.randint(3, 44); m.se_ar(x, -60, z, 'air'); m.P.append(f'execute if block {x} -61 {z} grass_block if block {x} -60 {z} air run setblock {x} -60 {z} ' + r.choice(['short_grass'] * 4 + ['poppy', 'dandelion', 'cornflower', 'azure_bluet', 'oxeye_daisy']))
for x, y, z, l in ((0, -58, 24, 11), (2, -57, 27, 9), (-3, -57, 27, 8), (0, -57, 12, 8), (5, -57, 27, 8), (0, -56, 32, 9)): m.se_ar(x, y, z, f'light[level={l}]')
# o castelo da lembrança
c = -45; F(c - 11, -61, -52, c + 11, -45, -31, 'polished_blackstone_bricks hollow'); F(c - 11, -61, -52, c + 11, -61, -31, 'polished_blackstone'); [F(x, -60, z, x, -46, z, 'polished_basalt') for x in (c - 7, c + 7) for z in (-48, -43, -38, -33)]; F(c - 1, -61, -52, c + 1, -61, -36, 'red_nether_bricks')
F(c - 2, -60, -39 + 1, c + 2, -60, -36, 'polished_blackstone_slab') if False else None; B_(c, -60, -38, 'chiseled_polished_blackstone'); B_(c, -59, -38, 'lever[face=floor,facing=north,powered=true]')
for a, y in ((-3, -56), (0, -54), (3, -56)): F(c + a - 1, y, -31, c + a + 1, y + 5, -31, 'white_stained_glass'); F(c + a - 1, y, -30, c + a + 1, y + 5, -30, 'light[level=15]')
for x in (c - 6, c + 6): [B_(x, -60, z, 'soul_lantern') for z in (-47, -42, -37)]
B_(c, -57, -33, 'light[level=14]'); B_(c - 3, -57, -34, 'light[level=11]'); B_(c + 3, -57, -34, 'light[level=11]')
ep.cenario = m.fim()
# ================= som
s_.vento(.004); J, T_, CO_, B, sino = s_.J, s_.T, s_.C, s_.B, s_.sino
B(.12, 1.6, 38, 2.0); J('ambient/nether/basalt_deltas/long_debris1', .1, .34); [J(f'dig/stone{1 + j % 4}', .12 + j * .11, .24) for j in range(12)]; CO_(.1, 3.2, [nota(q - 12) for q in (0, 7, 12, 15, 19)], .22, .2, 2200); B(1.6, 1.0, 44, 1.6)
[J(f'mob/zombie/wood{1 + i % 3}', 3.65 + i * .39, .13) for i in range(5)]; alegre(som, 3.6, 6.6, .035, .22, 247); s_.suspense(6.7, 13, .06); J('ambient/nether/basalt_deltas/long_debris2', 7.0, .24); J('random/explode4', 7.42, .26); B(7.42, 1.3, 42, 1.6); [J(f'dig/stone{1 + i % 4}', 7.4 + i * .07, .24) for i in range(5)]; B(10.3, 1.2, 38, 1.8); CO_(10.3, 2.8, [nota(q - 12) for q in (0, 6, 7, 12)], .2, .2, 1600)
doce(som, 13.2, 17.0, .025); sino(17.3, (988, 1175), .06, 2.6); [J(f'dig/stone{1 + i % 4}', 17.9 + i * .11, .10) for i in range(6)]
J('random/explode1', CAI, .42); J('ambient/nether/basalt_deltas/long_debris1', CAI, .45); B(CAI, 1.7, 34, 2.4); [J(f'dig/stone{1 + i % 4}', CAI + i * .09, .28) for i in range(16)]; [B(CAI + .3 + i * .28, .7, 46, .9) for i in range(5)]; J('random/explode3', 21.5, .2); s_.passos(23.0, 24.2, .2094, .12, 'gravel'); CO_(21.6, 3.8, [nota(q) for q in (0, 7, 12, 16)], .13, 1.6, 1700)
s_.tema(25.2, .52, .042, (7, 11, 14, 19, 18, 14, 11, 7, 9, 12, 16, 21, 19, 16, 12, 9)); doce(som, 33.4, 36.8, .034); sino(35.9, (1319, 1568, 1976), .045, 3); arranha(som, 36.9); alegre(som, 38.0, 41.8, .03, .22, 262); sino(41.7, (392, 370), .05, 4)
J('random/click', 42.4, .2); J('dig/stone2', 42.45, .3); J('ambient/nether/basalt_deltas/long_debris2', 42.45, .16); alegre(som, 43.6, S13, .05, .2, 330, .25)
s_.tema(S13, .44, .062, (0, 4, 7, 12, 16, 12, 7, 4, 5, 9, 12, 17, 16, 14, 12, 7), 12, ((0, 7, 16), (-3, 4, 12), (-7, 0, 9), (-5, 2, 11))); CO_(S13, 7.6, [nota(q) for q in (0, 7, 12, 16, 19)], .13, 1.2, 1900); [J(f'mob/villager/idle{1 + i % 3}', 48.2 + i * 1.9, .035) for i in range(3)]; doce(som, S13b, S14, .03)
J('mob/chicken/say1', 59.0, .12); J('mob/chicken/say3', 59.9, .10); vupt(som, 60.1, .11, 200, 1800, .8); J('mob/chicken/hurt1', 60.15, .08); sino(61.1, (415, 392), .05, 4)
[J('fire/fire', S15 + i * 1.7, .05) for i in range(12) if not S16 - 1 < S15 + i * 1.7 < S17]; s_.suspense(S15 + .4, S16, .05); CO_(S16, 6.0, [nota(q - 24) for q in (0, 6, 7, 13)], .24, 1.4, 800); J('ambient/cave/cave13', S16 + .2, .14); [T_(S16 + .6 + i * .62, .35 + .04 * i, 42) for i in range(9)]; J('random/wood_click', 72.75, .3); J('random/click', 72.8, .3); B(72.9, 1.8, 32, 2.4); J('random/explode2', 72.92, .34); CO_(72.9, 1.4, [nota(q) for q in (0, 1, 6, 7, 13, 18)], .24, .02, 4500)
[J('mob/silverfish/say1' if False else 'random/orb', 74.6, .001)]; sino(74.8, (330, 311), .05, 2.4); [sino(75.2 + i * .13, (4200,), .010, 30, .08) for i in range(3)]; [sino(79.6 + i * .13, (4200,), .012, 30, .08) for i in range(3)]; [sino(80.9 + i * .13, (4200,), .012, 30, .08) for i in range(3)]; arranha(som, 79.0)
CO_(S18, 4.8, [nota(q - 24) for q in (0, 7, 12, 13)], .22, .8, 900); [T_(S18 + .3 + i * .5, .5, 46) for i in range(8)]; J('random/click', 84.6, .10); s_.soco(FIM + .9, 1.1, 40)
fecha_capitulo(ep, F_, [(FIM + .9, FIM + 4.6, 'CAPÍTULO 5', 74, 470, '#ffb03a'), (FIM + 1.2, FIM + 4.6, 'O TREINO', 150, 590, '#ffffff')], eco=.28, sala=.34, dur_sala=1.4)
