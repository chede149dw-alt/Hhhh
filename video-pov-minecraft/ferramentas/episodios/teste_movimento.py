# roda dentro do pipa.py (TESTE=1): os 10 primeiros segundos com o movimento novo. A Mel entrega a linha da pipa na mão do Shed e fica com os braços livres para conversar
FIMT = 10.0
mel = Vivo('mel', MV, luz=13); ep.atores['mel'] = mel; mel.vivo = [(0, 999)]; PEGA = 1.50
MEL_ = lambda t: (ch(t, (0, .10), (2.2, .06), (5.3, .10), (6.0, .02), (999, .02)), 0, ch(t, (0, 2.05), (.5, 1.78), (2.3, 1.78), (2.9, 1.98), (5.0, 1.98), (5.7, 1.72), (7.3, 1.72), (7.75, 1.50), (8.5, 1.56), (9.0, 1.72), (999, 1.72)))
mel.onde = [(t, (lambda p: (p[0], p[1] + 60, p[2]))(V(*MEL_(t)))) for t in TS]; mel.giro = [(0, 182), (2.6, 182), (3.1, 168), (4.4, 168), (4.9, 180), (999, 180)]
mel.olha = [(0, (0, 0)), (2.85, (0, 0)), (3.25, (-20, -20)), (4.3, (-20, -20)), (4.75, (0, 0)), (8.75, (0, 0)), (9.05, (-22, -12)), (999, (-22, -12))]; mel.inclina = [(0, 0), (999, 0)]
mel.cor = [(0, .15), (7.6, .15), (8.3, .5), (999, .5)]; mel.feliz = [(1.75, 2.35), (8.1, 8.7)]; mel.sem_piscar = [(8.9, 10)]
mel.atua = [(0, .92, 'pede_d', 9), (.92, 1.72, 'pede_e', 9), (1.72, 2.75, 've', 9), (2.75, 3.65, 'queixo_d', 9), (3.65, 4.45, 'ouve_e', 9), (4.45, 5.38, 'junta', 9), (5.38, 5.80, 'frente_d', 9), (5.80, 6.12, 'frente_e', 9), (6.12, 6.80, 'abre', 9), (6.80, 7.26, 'nega', .155), (7.26, 7.56, 'queixo_e', 9), (7.56, 8.25, 'punhos', 9), (8.25, 8.75, 've', 9), (8.75, 10.2, 'susto', 9)]
ep.planos.clear(); ep.treme.clear(); ep.tremor(8.95, .9, 2.0)
def olhos(t):
    m_ = MEL_(t); alto = suave(t, 2.9, 3.4) * (1 - suave(t, 4.3, 4.8)) + .9 * suave(t, 8.9, 9.3); return V(0, 1.46, 0), V(m_[0] * .8 + .10 * S(t * .6) - .30 * alto, 1.50 + .46 * alto + .03 * S(t * .9), 2.0), 74 + 4 * suave(t, 8.9, 9.3)
K = [(t, olhos(t)) for t in TS]; ep.plano(0, 999, *[[(t, q[i]) for t, q in K] for i in range(3)], .45)
def maos(t, d):
    if d > 0: u = suave(t, .95, 1.35); pux = .05 * S(t * 9) * suave(t, 8.8, 9.1); return u, (.43 - .24 * suave(t, .95, 1.4) * (1 - suave(t, 1.65, 2.1)) + .01 * S(t * 2), -.43 + .20 * suave(t, .95, 1.4) * (1 - suave(t, 1.7, 2.2)) + .30 * suave(t, 8.85, 9.1) + pux, 1.06)
    a = suave(t, 2.75, 3.05) * (1 - suave(t, 4.55, 4.95)); return max(suave(t, .1, .5), 0), (-.43 + .10 * a, -.60 + .34 * a + .015 * S(t * 2.3) + .03 * a * S(t * 7), 1.02 + .06 * a)
MEUS = meus_bracos(ep, sk / 'voce/skin.png', maos); ep.objetos.pop('eu_e', None); ep.objetos.pop('eu_d', None); MAO.clear()
def mao_mel(t):
    k = round(t * QPS)
    if k not in MAO:
        u = suave(t, PEGA, PEGA + .14); a = mao_de(Vivo.quadro(mel, ep, t, min(k, ep.N - 1)), 'esquerdo') if u < 1 else [0, 0, 0]; b = MEUS(t, 1); MAO[k] = ([p + (q - p) * u for p, q in zip(a, b)],) * 2
    return MAO[k]
def pipa(t):
    g = suave(t, 8.8, 9.3); return (-.92 + .12 * S(t * 1.3) + .08 * S(t * 2.9) * (.5 + g), -60 + 3.35 + .35 * g + .07 * S(t * 2.1), 3.5), 180 + 7 * S(t * 1.1), [-22 - 10 * g + 4 * S(t * 1.8), 0, 7 * S(t * 1.5) + 6 * S(t * 6) * g]
for n in list(ep.objetos):
    if n.startswith('ic'): ep.objetos.pop(n)
icone(ep, 'mel', 'excl', 8.95, 9.95, .36, 2.02, .24); icone(ep, 'mel', 'cora', 1.8, 2.7, .36, 2.02, .24)
mel.prepara_ok = 1
import atexit
def corta_teste():
    import json as J, subprocess as sp
    c = J.loads((SA / 'cena.json').read_text()); c['quadros'] = c['quadros'][:int(FIMT * QPS)]; (SA / 'cena.json').write_text(J.dumps(c))
    for n in ('som.wav', 'musica.wav'): sp.run(['ffmpeg', '-v', 'error', '-y', '-i', str(SA / n), '-t', str(FIMT), '-af', f'afade=t=out:st={FIMT - .5}:d=0.5', str(SA / ('_' + n))], check=True); (SA / ('_' + n)).replace(SA / n)
atexit.register(corta_teste)
