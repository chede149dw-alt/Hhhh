"""O que toda cena usa: ler e misturar som, contas de movimento, poses."""
import json, math, random, subprocess, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
QPS, SR = 30, 48000
indice = next(Path.home().glob('.gradle/caches/fabric-loom/assets/indexes/1.21.1*.json')); nomes = json.loads(indice.read_text())['objects']
def ler(arq, de=0, ate=None):
    c = ['ffmpeg', '-v', 'error', '-ss', str(de)] + (['-to', str(ate)] if ate else []) + ['-i', str(arq), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(c, check=True, capture_output=True).stdout, np.float32).copy()
def jogo(n): h = nomes[f'minecraft/sounds/{n}.ogg']['hash']; return ler(indice.parent.parent / 'objects' / h[:2] / h)
def pontas(x, s=.012): n = int(s * SR); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def nivelar(x, a=.12): f = x[np.abs(x) > .01]; f = f if len(f) > 200 else x; return x * min(40, a / (np.sqrt(np.mean(f ** 2)) + 1e-9))      # som muito baixinho não vira erro
def passa(x, tipo, f, o=2): return sosfilt(butter(o, f, tipo, fs=SR, output='sos'), x)
def macio(e, n): j = np.hanning(n); return np.convolve(e, j / j.sum(), 'same')
nota = lambda q: 110 * 2 ** (q / 12)
D = lambda s: np.arange(int(s * SR)) / SR

class Som:
    def __init__(s, dur, semente=9):
        s.dur = dur; s.seco = np.zeros(int(dur * SR) + SR); s.sala = np.zeros_like(s.seco); s.trilhas = {}; s.g = np.random.default_rng(semente); s.n = np.arange(len(s.seco)) / SR
    def por(s, x, t, v=1., eco=0.): i = int(t * SR); n = min(len(x), len(s.seco) - i); s.seco[i:i + n] += x[:n] * v; s.sala[i:i + n] += x[:n] * v * eco
    def fala(s, quem, t, arq, de, ate, vol=.125, eco=.25):
        x = nivelar(pontas(ler(arq, de, ate)), vol); s.trilhas.setdefault(quem, np.zeros_like(s.seco))[int(t * SR):int(t * SR) + len(x)] += x; s.por(x, t, 1, eco)
    def bocas(s, N):
        def e(x): return np.clip(np.array([np.sqrt(np.mean(x[max(0, int((k / QPS - .03) * SR)):int((k / QPS + .03) * SR) + 1] ** 2)) for k in range(N + 1)]) / .15, 0, 1.3)
        env = {q: e(x) for q, x in s.trilhas.items()}; return env, {q: macio(e, 9) for q, e in env.items()}, {q: macio(e, 25) for q, e in env.items()}
    def curva(s, *ks): return np.interp(s.n, [a for a, _ in ks], [b for _, b in ks])
    def do_jogo(s, nome, t, a=.1, v=1, eco=.4): s.por(nivelar(jogo(nome), a), t, v, eco)
    def batida(s, t, v, f=42, dur=1.7, eco=.7): d = D(dur); s.por((np.sin(2 * np.pi * (f * d + 6 * (1 - np.exp(-d * 11)))) * np.exp(-d * 2.6) + passa(s.g.normal(0, 1, len(d)), 'low', 500) * np.exp(-d * 16) * 1.2), t, v * .6, eco)
    def tambor(s, t, v, f=62): d = D(.55); s.por((np.sin(2 * np.pi * (f * d + 2.4 * (1 - np.exp(-d * 28)))) * np.exp(-d * 8) + passa(s.g.normal(0, 1, len(d)), 'band', [150, 1400]) * np.exp(-d * 34) * .7), t, v * .34, .5)
    def corda(s, t, dur, fs, v, abre=.5, corte=1400):
        d = D(dur); x = np.zeros(len(d))
        for f in fs:
            for q in (.996, 1.0, 1.0045): x += ((f * q * d + s.g.uniform()) % 1 - .5)
        s.por(pontas(passa(x, 'low', corte) * np.clip(d / abre, 0, 1) * np.clip((dur - d) / min(.5, dur / 3), 0, 1) * v / len(fs), .02), t, 1, .6)
    def sino(s, t, fs, v=.05, dec=5, dur=1.2): d = D(dur); s.por(sum(np.sin(2 * np.pi * f * d) / (i + 1) for i, f in enumerate(fs)) * np.exp(-d * dec) * v, t, 1, .9)
    def pizz(s, t, f, v=.08): d = D(.32); s.por((np.sin(2 * np.pi * f * d) + .5 * np.sin(4 * np.pi * f * d) * np.exp(-d * 12)) * np.exp(-d * 13) * v, t, 1, .45)
    def fecha(s, saida, eco=.36, sala=.24, dur_sala=1.1, abaixa=.5):
        imp = s.g.normal(0, 1, int(dur_sala * SR)) * np.exp(-np.arange(int(dur_sala * SR)) / (sala * SR)); imp /= np.sqrt((imp ** 2).sum())
        mix = s.seco + passa(fftconvolve(s.sala, imp)[:len(s.seco)], 'low', 4200) * eco; voz = sum(s.trilhas.values(), np.zeros_like(s.seco)); dentro = np.sqrt(np.convolve(voz ** 2, np.ones(4800) / 4800, 'same'))
        mix = ((mix - voz) * (1 - abaixa * np.clip(dentro / .06, 0, 1)) + voz * 1.2)[:int(s.dur * SR)]; mix = np.tanh(pontas(mix, .03) * 1.45) * .85; assert np.isfinite(mix).all(), 'som com defeito'
        with wave.open(str(saida), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes())

def suave(t, a, b): u = min(1, max(0, (t - a) / (b - a))); return u * u * u * (u * (6 * u - 15) + 10)
def ch(t, *ks):
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * suave(t, a, b)
    return v
def linha(t, *ks):
    v = ks[0][1]
    for (a, x), (b, y) in zip(ks, ks[1:]):
        if t >= a: v = x + (y - x) * min(1, (t - a) / (b - a))
    return v
def entre(t, *js): return any(a <= t < b for a, b in js)
def ruido(t, s): return (math.sin(t * 1.7 + s) + math.sin(t * 2.9 + s * 2.3) * .6 + math.sin(t * .8 + s * 5.1)) / 2.6
E = lambda sy=1, rx=0, ry=0, rz=0, dx=0, dy=0, dz=0, sx=1, sz=1: [rx, ry, rz, dx, dy, dz, max(sx, .005), max(sy, .005), sz]
NADA = E(.005, sx=.005, sz=.005)
Z9 = [0] * 3; SUMIDO = dict(p=[0, -120, 0], giro=0, cabeca=Z9, direito=Z9, esquerdo=Z9, pernas=[0, 0], brilho=0, pecas={})
r4 = lambda v: [round(float(a), 4) for a in v]
def limpa(d): return {k: ({n: r4(x) for n, x in v.items()} if k == 'pecas' else r4(v) if isinstance(v, (list, tuple)) else round(float(v), 4)) for k, v in d.items()}
def rosto(t, env, ml, q, k, bravo=0, espanto=0, triste=0, fecha=0, fase=0, boca=1.9, repouso=.28):
    e, l = env[q][k], ml[q][k]; p = 1 if ((t + fase) % 3.3) < .1 else 0; o = max(p, .25 * bravo, .45 * triste, fecha) * (1 - espanto)
    return dict(boca=E(max(repouso, e * boca, .8 * espanto), sx=.85 + .3 * min(1, e)), dentes=E(.01 if e < .25 and bravo < .9 else 1), palpD=E(o), palpE=E(o), sobD=E(1, rz=22 * bravo - 20 * triste, dy=.35 * bravo - .4 * l - .7 * espanto), sobE=E(1, rz=-22 * bravo + 20 * triste, dy=.35 * bravo - .4 * l - .7 * espanto))
def mao(a, lado=1):
    """onde está a mão (1 = direita, -1 = esquerda) de um ator com esta pose"""
    g = math.radians(a['giro']); f, r = (-math.sin(g), math.cos(g)), (-math.cos(g), -math.sin(g)); b = a['direito'] if lado > 0 else a['esquerdo']; rx, ry, rz = map(math.radians, b); z = 10.5 * math.sin(rx); y = 10.5 * math.cos(rx); x = -lado * math.cos(ry) + z * math.sin(ry); fr = -(z * math.cos(ry) + lado * math.sin(ry)) / 16; ld = -(-5 * lado + x * math.cos(rz) - y * math.sin(rz)) / 16
    return [a['p'][0] + f[0] * fr + r[0] * ld, a['p'][1] + 1.375 - (x * math.sin(rz) + y * math.cos(rz)) / 16, a['p'][2] + f[1] * fr + r[1] * ld]
def camera_de(planos, treme=lambda t: 0, passo=.012):
    def camera(t):
        for i, (a, b, c0, c1, m0, m1, fov) in enumerate(planos):
            if t < b or i == len(planos) - 1:
                u = min(1, (t - a) / (b - a)); u = u * u * (3 - 2 * u) * .5 + u * .5; c = [p + (q - p) * u for p, q in zip(c0, c1)]; m = [p + (q - p) * u for p, q in zip(m0, m1)]; tr = treme(t)
                c = [c[0] + ruido(t, 11) * passo + tr * .05 * math.sin(t * 71), c[1] + ruido(t, 14) * passo + tr * .05 * math.sin(t * 83 + 1), c[2]]; dx, dy, dz = (m[j] - c[j] for j in range(3))
                return [c[0], c[1] - 1.62, c[2], math.degrees(math.atan2(-dx, dz)) + ruido(t, 12) * .22 + tr * .7 * math.sin(t * 47), -math.degrees(math.atan2(dy, math.hypot(dx, dz))) + ruido(t, 13) * .18 + tr * .7 * math.sin(t * 59 + 2)], fov, i
    return camera
