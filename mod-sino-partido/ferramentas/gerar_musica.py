"""Três trilhas originais, tocadas por instrumentos sintetizados. Uso: python3 ferramentas/gerar_musica.py"""
import os, subprocess, zlib
from multiprocessing import Pool
import numpy as np
SR = 32000; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'sinopartido', 'sounds')
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

def corda(m, d, brilho=.5, rng=np.random.default_rng(1)):
    """Viola dedilhada (Karplus-Strong em blocos de um período)."""
    p = max(2, int(SR / hz(m))); n = int(SR * d); b = rng.uniform(-1, 1, p); b = brilho * b + (1 - brilho) * np.roll(b, 1); o = np.zeros(n + p)
    for i in range(0, n, p): o[i:i + p] = b; b = .996 * (.5 * b + .5 * np.roll(b, 1))
    return o[:n] * np.exp(-np.arange(n) / SR * 1.2)
def sopro(m, d):
    t = np.arange(int(SR * d)) / SR; f = hz(m) * (1 + .004 * np.sin(2 * np.pi * 5 * t) * np.minimum(1, t * 2)); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) + .35 * np.sin(2 * ph) + .12 * np.sin(3 * ph)) * np.minimum(1, t * 9) * np.minimum(1, (d - t) * 7) * .5
def metal(m, d):
    t = np.arange(int(SR * d)) / SR; ph = 2 * np.pi * hz(m) * t; return sum(np.sin(k * ph + k) / k for k in range(1, 9)) * np.minimum(1, t * 25) * np.minimum(1, (d - t) * 10) * (.55 + .45 * np.exp(-t * 4)) * .4
def cama(ms, d):
    t = np.arange(int(SR * d)) / SR; return sum(np.sin(2 * np.pi * hz(m) * t * q + k) for k, m in enumerate(ms) for q in (.998, 1.002)) * np.minimum(1, t * 1.4) * np.minimum(1, (d - t) * 1.4) * .13
def sino(m, d=3.2):
    t = np.arange(int(SR * d)) / SR; return sum(a * np.sin(2 * np.pi * hz(m) * k * t) * np.exp(-t * q) for k, a, q in ((.5, .5, .8), (1, 1, 1.1), (1.19, .5, 1.6), (2, .5, 2.3), (2.76, .3, 3.6), (4.1, .15, 6)))
def tambor(f=70, d=.5, rng=np.random.default_rng(3)):
    t = np.arange(int(SR * d)) / SR; return np.sin(2 * np.pi * np.cumsum(f * (1 + 1.6 * np.exp(-t * 28))) / SR) * np.exp(-t * 7) + rng.normal(size=len(t)) * np.exp(-t * 90) * .3
def chocalho(d=.09, rng=np.random.default_rng(4)):
    t = np.arange(int(SR * d)) / SR; x = rng.normal(size=len(t)); return np.diff(x, prepend=0) * np.exp(-t * 45) * .35

class Fita:
    def __init__(s, seg): s.n = int(SR * seg); s.x = np.zeros((2, s.n))
    def poe(s, t, a, v=1., pan=0.):
        """Escreve com volta no fim, para a trilha repetir sem emenda."""
        i = int(t * SR) % s.n; k = np.arange(i, i + len(a)) % s.n; np.add.at(s.x[0], k, a * v * (1 - pan) ** .5); np.add.at(s.x[1], k, a * v * (1 + pan) ** .5)
    def salva(s, n, v=.8):
        y = s.x.copy()
        for d, g in ((.11, .22), (.19, .16), (.31, .11)): y += np.roll(s.x[::-1], int(d * SR), 1) * g
        y = np.tanh(y / np.abs(y).max() * 1.6); y = y / np.abs(y).max() * v
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libvorbis', '-q:a', '2', f'{D}/{n}.ogg'], input=y.T.astype(np.float32).tobytes(), check=True)

def cidade():
    b = 60 / 92; f = Fita(b * 64); ac = [(50, 57, 62, 66), (48, 55, 60, 64), (55, 59, 62, 67), (50, 57, 62, 66), (47, 54, 59, 62), (52, 55, 59, 64), (48, 55, 60, 64), (57, 61, 64, 69)] * 2
    for c, a in enumerate(ac):
        for k, i in enumerate((0, 2, 1, 3, 2, 1, 3, 2)): f.poe((c * 4 + k * .5) * b, corda(a[i] + (12 if k == 6 and c % 2 else 0), 1.6), .5 if k else .75, -.25)
        f.poe(c * 4 * b, corda(a[0] - 12, 2.6, .3), .8); f.poe((c * 4 + 2.5) * b, corda(a[1] - 12, 1.6, .3), .5); f.poe(c * 4 * b, cama(a[1:], b * 4.2), .5)
        for k in range(8): f.poe((c * 4 + k * .5) * b, chocalho(), .25 if k % 2 else .12, .5)
        f.poe(c * 4 * b, tambor(62, .35), .3); f.poe((c * 4 + 2.5) * b, tambor(82, .25), .2)
    mel = [(4, 74, 1), (5, 78, .5), (5.5, 76, .5), (6, 74, 2), (12, 71, 1), (13, 74, 1), (14, 78, 1.5), (16, 78, 1), (17, 76, .5), (17.5, 74, .5), (18, 71, 2), (24, 72, 1), (25, 76, 1), (26, 79, 1.5), (28, 78, .5), (28.5, 76, .5), (29, 73, 2.6)]
    for q, m, d in mel: f.poe((q + 32) * b, sopro(m, d * b * .97), .42, .2)
    for q, m, d in mel[:9]: f.poe(q * b, corda(m, 1.4, .7), .45, .35)
    f.salva('musica_cidade', .7)

def badalada():
    b = 60 / 112; f = Fita(b * 64); bx = [38, 38, 34, 36, 38, 38, 41, 33] * 2
    for c, m in enumerate(bx):
        for k in range(8): f.poe((c * 4 + k * .5) * b, metal(m + (12 if k % 4 == 3 else 0), b * .42), .55 if k % 2 == 0 else .35, -.1)
        for k in (0, .75, 1.5, 2, 2.75, 3.5): f.poe((c * 4 + k) * b, tambor(58 if k in (0, 2) else 90, .4), .9 if k in (0, 2) else .45, .1)
        f.poe(c * 4 * b, cama((m + 12, m + 19, m + 24), b * 4.2), .8)
        if c % 2 == 0: f.poe(c * 4 * b, sino(62 if c % 4 == 0 else 58), .5)
        for k in range(16): f.poe((c * 4 + k * .25) * b, chocalho(.05), .16 if k % 4 else .3, .5)
    for r in (16, 48):
        for q, m, d in ((0, 74, 1.5), (1.5, 73, .5), (2, 74, 1), (3, 77, 1), (4, 76, 1.5), (5.5, 74, .5), (6, 73, 2), (8, 70, 1.5), (9.5, 69, .5), (10, 70, 1), (11, 74, 1), (12, 73, 3.5)): f.poe((r + q) * b, sopro(m, d * b), .5, .25); f.poe((r + q) * b, metal(m - 12, d * b), .28, -.3)
    f.salva('musica_badalada', .8)

def chefe():
    b = 60 / 146; f = Fita(b * 96); ac = [(40, 47, 52, 55), (40, 47, 52, 55), (36, 48, 52, 55), (38, 50, 54, 57), (40, 47, 52, 55), (43, 50, 55, 59), (45, 48, 52, 57), (47, 51, 54, 59)] * 3
    for c, a in enumerate(ac):
        forte = 8 <= c < 20
        for k in range(8): f.poe((c * 4 + k * .5) * b, metal(a[0] + (12 if k in (3, 6) else 0), b * .4), .6, -.12)
        for k in range(16): f.poe((c * 4 + k * .25) * b, corda(a[1 + (k * 3) % 3] + 12, .5, .8), .26, .35 if k % 2 else -.35)
        for k in (0, 1, 1.5, 2, 3, 3.5) if forte or c < 4 else (0, 1.5, 2, 3): f.poe((c * 4 + k) * b, tambor(54 if k in (0, 2) else 96, .35), .95 if k in (0, 2) else .5)
        for q in a[1:]: f.poe(c * 4 * b, metal(q + 12, b * (1.4 if forte else 3.6)), .16, .3)
        if c % 4 == 0: f.poe(c * 4 * b, sino(64, 3.6), .55, .2)
    for r in (32, 64):
        for q, m, d in ((0, 76, 2), (2, 79, 1), (3, 78, 1), (4, 76, 1.5), (5.5, 74, .5), (6, 71, 2), (8, 72, 2), (10, 76, 1), (11, 79, 1), (12, 81, 1.5), (13.5, 78, .5), (14, 74, 2)): f.poe((r + q) * b, metal(m, d * b * .96), .42, .15); f.poe((r + q) * b, sopro(m + 12, d * b * .96), .28, -.25)
    f.salva('musica_chefe', .8)

if __name__ == '__main__':
    with Pool(3) as p: [x.get() for x in [p.apply_async(f) for f in (cidade, badalada, chefe)]]
    print({f: os.path.getsize(f'{D}/{f}') // 1024 for f in os.listdir(D) if f.startswith('musica')}, 'KB')
