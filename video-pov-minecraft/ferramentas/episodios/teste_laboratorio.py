# roda dentro do laboratorio.py (TESTE=1): 10 segundos na porta do EP 5 com o movimento novo
FIMT = 10.0; P3 = lambda *k: [(t, (x, y + 60 - 60 + 0, z)) for t, x, y, z in k]
def fica(*ks): return [(t, (lambda p: (p[0], p[1] + 60, p[2]))(V(ch(t, *[(a, x) for a, x, _ in ks], (999, ks[-1][1])), 0, ch(t, *[(a, z) for a, _, z in ks], (999, ks[-1][2]))))) for t in TS]
mel.onde = fica((0, .72, 38.85), (2.3, .72, 38.85), (3.1, .80, 39.0), (6.6, .80, 39.0), (7.9, .80, 39.0), (8.6, 1.02, 38.95)); juca.onde = fica((0, -.92, 40.75), (999, -.92, 40.75))
mel.giro = [(0, 176), (.95, 176), (1.35, 148), (2.0, 148), (2.4, 172), (3.3, 172), (3.9, 128), (5.0, 128), (5.5, 166), (6.5, 166), (6.95, 138), (7.5, 138), (7.95, 40), (8.45, 40), (8.95, 166), (999, 166)]
mel.olha = [(0, (0, 0)), (1.0, (0, 0)), (1.4, (-2, 30)), (1.95, (-2, 30)), (2.35, (0, 0)), (3.4, (0, 0)), (3.9, (-6, 24)), (5.0, (-6, 24)), (5.5, (0, 0)), (999, (0, 0))]; mel.inclina = [(0, 0), (999, 0)]; mel.cor = [(0, .15), (999, .15)]; mel.feliz = [(2.55, 3.05)]; mel.sem_piscar = [(6.6, 7.6)]
mel.atua = [(0, .92, 'pede_d', 9), (.92, 2.15, 'mostra_e', 9), (2.15, 3.3, 've', 9), (3.3, 5.1, 'queixo_d', 9), (5.1, 6.6, 'triste', 9), (6.6, 7.65, 'susto', 9), (7.65, 8.62, 'junta', 9), (8.62, 8.98, 'pede_e', 9), (8.98, 11, 'punhos', 9)]; mel.vivo = [(0, 999)]
juca.giro = [(0, 196), (5.3, 196), (5.9, 186), (6.5, 186), (7.0, 170), (7.9, 170), (8.5, 330), (999, 330)]; juca.olha = [(0, (4, -6)), (3.2, (4, -6)), (3.7, (0, 14)), (5.2, (0, 14)), (5.7, (4, 0)), (6.4, (4, 0)), (6.75, (-12, -22)), (7.3, (-16, 0)), (7.9, (-6, 0)), (999, (-4, 0))]; juca.inclina = [(0, 0), (999, 0)]; juca.cor = [(0, .15), (999, .15)]; juca.feliz = [(1.2, 1.6), (4.3, 4.7)]; juca.sem_piscar = [(6.35, 7.4)]
juca.atua = [(0, 5.3, 'come', 9), (5.3, 6.62, 'come_apoia', 9), (6.62, 7.95, 'come_coca', 9), (7.95, 11, 'come', 9)]; juca.vivo = [(0, 999)]
ep.planos.clear(); ep.treme.clear(); ep.tremor(LUZ_, .25, 3)
def olhos(t):
    v_ = suave(t, 5.6, 6.1) * (1 - suave(t, 7.3, 7.9)); q_ = suave(t, 7.7, 8.3); return V(.34 - .30 * v_ + .04 * q_, 1.56, 37.0 + 1.15 * v_), V(.50 - 1.30 * v_ + .02 * q_, 1.34 + .02 * v_ + .04 * q_, 40), 76 - 4 * v_
K = [(t, olhos(t)) for t in TS]; ep.plano(0, 999, *[[(t, q[i]) for t, q in K] for i in range(3)], .30)
def maos(t, d):
    if d > 0: a = suave(t, 3.1, 3.5) * (1 - suave(t, 5.0, 5.5)); b = suave(t, 6.7, 7.0) * (1 - suave(t, 7.7, 8.2)); return 1, (.47 - .17 * a - .10 * b, -.66 + .30 * a + .24 * b + .012 * S(t * 2.1), 1.04 + .08 * a)
    b = suave(t, 6.7, 7.0) * (1 - suave(t, 7.7, 8.2)); return 1, (-.47 + .10 * b, -.66 + .24 * b + .012 * S(t * 2.1 + 1.4), 1.04)
for n in list(ep.objetos):
    if n.startswith('ic'): ep.objetos.pop(n)
icone(ep, 'juca', 'excl', 6.5, 7.7, .36, 2.02, .24); icone(ep, 'mel', 'excl', 6.9, 7.9, .36, 2.02, .24)
B(-2, -59, 41, 'lever[face=wall,facing=north,powered=false]'); ep.ev(CLIQUE, 'bloco -2 -59 41 lever[face=wall,facing=north,powered=true]'); B(-3, -59, 40, 'air'); ep.evs = [e for e in ep.evs if 'bloco -3 -59 40' not in e[1] and e[0] < 12]; ep.cenario = m.fim()
def musica():
    tr = trilha.Trilha(DUR, 12); nt = trilha.nt; A = dict(F=('A3', 'C4', 'F4'), C=('G3', 'C4', 'E4'), D=('A3', 'D4', 'F4'), B=('A#3', 'D4', 'F4')); bx = dict(F='F2', C='C3', D='D3', B='A#2'); p = tr.parte(0, LUZ_, 72, .075)
    for i, c in enumerate('FC'): p.toca('piano', 4 * i, bx[c], 3.9, 46); [p.toca('piano', 4 * i + 1 + q, A[c][q], 2.6, 36) for q in range(3)]
    p.linha('caixinha', 0, [('C5', 1), ('F5', 1), ('E5', .5), ('F5', .5), ('G5', 1), ('E5', 1.5), ('C5', .5), ('C5', 2)], 52); p = tr.parte(LUZ_ + .1, 14, 84, .12)
    for i, c in enumerate('DB'): p.toca('cordas', 4 * i, A[c], 4, 62); p.toca('contrabaixo', 4 * i, bx[c], 3.9, 62); [p.toca('harpa', 4 * i + q * .5, nt(A[c][(0, 1, 2, 1)[q % 4]]) + 12 * (q > 3), 1, 52) for q in range(8)]
    p.linha('violino', 0, [('D5', 1), ('F5', 1), ('A5', 2), ('G5', 2)], 80); tr.grava(SA / 'musica.wav', [(f[1], f[1] + f[4] - f[3]) for f in FALAS], .45)
import atexit
def corta_teste():
    import json as J, subprocess as sp
    c = J.loads((SA / 'cena.json').read_text()); c['quadros'] = c['quadros'][:int(FIMT * QPS)]; (SA / 'cena.json').write_text(J.dumps(c)); k = J.loads((SA / 'camadas.json').read_text()); [k.pop(n, 0) for n in ('clarao', 'pretos')]; (SA / 'camadas.json').write_text(J.dumps(k))
    for n in ('som.wav', 'musica.wav'): sp.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SA / n), '-t', str(FIMT), '-af', f'afade=t=out:st={FIMT - .5}:d=0.5', str(SA / ('_' + n))], check=True); (SA / ('_' + n)).replace(SA / n)
atexit.register(corta_teste)
