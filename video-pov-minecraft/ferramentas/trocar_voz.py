"""Troca a voz de um personagem num vídeo pronto SEM esticar nada (esticar deixa som de robô): cada fala inteira entra natural,
no ponto em que as palavras ficam mais perto das antigas. Uso: trocar_voz.py <cena.py> <letra da voz> <antiga.mp3> <nova.mp3> <nova.json> <pasta das vozes>"""
import json, re, subprocess, sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from estudio import *
cena, letra, antiga, nova, nj, pasta = sys.argv[1:]; A = json.load(open(f'{pasta}/{letra}.json')); B = json.load(open(nj)); assert [a[0] for a in A] == [b[0] for b in B]
jan = [(float(a), float(b)) for a, b in re.findall(rf"'{letra}', ([\d.]+), ([\d.]+)\)", open(cena).read())]; novo = ler(nova); out = np.zeros(int((A[-1][2] + 1) * SR), np.float32)
for n, (de, ate) in enumerate(jan):
    k = [i for i, w in enumerate(A) if de - .05 <= w[1] < ate]; a, b = k[0], k[-1]
    na = (B[a - 1][2] + B[a][1]) / 2 if a else 0; nb = (B[b][2] + B[b + 1][1]) / 2 if b + 1 < len(B) else len(novo) / SR; x = novo[int(na * SR):int(nb * SR)].copy(); e = np.sqrt(np.convolve(x ** 2, np.ones(960) / 960, 'same')); q = np.where(e > .008)[0]; r, s = max(0, q[0] - 1200), min(len(x), q[-1] + 2400); ini = na + r / SR
    d = float(np.median([A[i][1] - B[i][1] for i in k])); t = min(max(ini + d, de), max(de, ate - (s - r) / SR)); y = pontas(x[r:s], .01); y = y[:int((ate - t) * SR)] if t + len(y) / SR > ate + .25 else y; i0 = int(t * SR); m = min(len(y), len(out) - i0); out[i0:i0 + m] += y[:m]
    err = [abs(B[i][1] - ini + t - A[i][1]) for i in k]; print(f'{A[a][0]:<12} dura {(s - r) / SR:.2f} cabe {ate - de:.2f}  erro médio {np.mean(err):.2f}s, maior {max(err):.2f}s')
out *= .9 / np.abs(out).max(); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '256k', f'{pasta}/{letra}.mp3'], input=out.tobytes(), check=True)
