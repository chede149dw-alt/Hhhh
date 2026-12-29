"""Efeitos sonoros sintetizados do zero. Uso: python3 ferramentas/gerar_sons.py"""
import os, subprocess
import numpy as np
SR = 44100; D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'sinopartido', 'sounds'); os.makedirs(D, exist_ok=True); r = np.random.default_rng(7)
T = lambda d: np.arange(int(SR * d)) / SR
def pb(x, f):  # passa-baixa por FFT
    X = np.fft.rfft(x); q = np.fft.rfftfreq(len(x), 1 / SR); return np.fft.irfft(X / (1 + (q / f) ** 4), len(x))
def pf(x, a, b): return pb(x, b) - pb(x, a)
def eco(x, ds=(.031, .047, .073, .11), g=.35, rab=.6):
    o = np.concatenate([x, np.zeros(int(SR * rab))]); 
    for k, d in enumerate(ds * 2): n = int(SR * d * (1 + k * .37)); o[n:] += o[:-n].copy() * g * .75 ** k
    return o
def sal(n, x, v=.9):
    x = x / np.abs(x).max() * v; f = int(SR * .02); x[-f:] *= np.linspace(1, 0, f)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '4', f'{D}/{n}.ogg'], input=x.astype(np.float32).tobytes(), check=True)
def parciais(t, f0, ps): return sum(a * np.sin(2 * np.pi * f0 * m * t + i) * np.exp(-t * d) for i, (m, a, d) in enumerate(ps))
t = T(5.5); s = parciais(t, 98, [(.5, .8, .5), (1, 1, .7), (1.007, .6, .7), (1.19, .7, 1.1), (1.5, .4, 1.4), (2, .7, 1.6), (2.52, .35, 2.4), (3.01, .3, 3), (4.1, .2, 4.5), (5.4, .14, 7)]); s += pf(r.normal(size=len(t)), 300, 3500) * np.exp(-t * 45) * 1.2; s *= 1 + .16 * np.sin(2 * np.pi * 1.7 * t); sal('badalada', eco(s, g=.25))
t = T(1.1); s = parciais(t, 1240, [(1, 1, 7), (1.51, .7, 9), (2.33, .6, 11), (3.17, .4, 16), (.5, .3, 12)]) + pf(r.normal(size=len(t)), 2500, 11000) * np.exp(-t * 60) * 2; sal('aparo', eco(s, g=.2, rab=.3))
t = T(1.2); f = 330 * 2 ** (t * 1.1); s = sum(np.sin(2 * np.pi * np.cumsum(f * m) / SR) * a for m, a in ((1, .6), (1.5, .4), (2, .3), (3.01, .15))) * np.minimum(1, t * 7) * np.exp(-np.maximum(0, t - .5) * 5); s += pf(r.normal(size=len(t)), 3000, 9000) * np.exp(-((t - .5) / .18) ** 2) * .6; sal('conjura', eco(s, g=.4))
t = T(1.8); s = pf(r.normal(size=len(t)), 60, 420) * (.6 + .4 * np.sin(2 * np.pi * 13 * t)) * np.minimum(1, t * 4) * np.exp(-np.maximum(0, t - .6) * 2.4) * 5; s += np.sin(2 * np.pi * np.cumsum(120 - 50 * t / 1.8 + 9 * np.sin(2 * np.pi * 6 * t)) / SR) * np.exp(-t * 1.5) * .8; k = (t > .22) & (t < .5); s += np.where(k, pf(r.normal(size=len(t)), 1500, 8000), 0) * 1.4; sal('fenda', eco(s))
t = T(2.2); env = np.minimum(1, t * 6) * np.exp(-np.maximum(0, t - .9) * 2.6); f = 78 + 34 * np.exp(-((t - .35) / .35) ** 2) + 5 * np.sin(2 * np.pi * 23 * t); ph = np.cumsum(f) / SR; s = sum(np.sign(np.sin(2 * np.pi * ph * m)) * a for m, a in ((1, .5), (.5, .5), (1.49, .25))); s = pf(s, 60, 900) * (1 + .5 * np.sin(2 * np.pi * 31 * t)) + pf(r.normal(size=len(t)), 200, 1800) * 1.1; sal('rugido', eco(np.tanh(s * env * 1.8), g=.35))
t = T(.42); s = pf(r.normal(size=len(t)), 500, 4200) * np.exp(-((t - .13) / .075) ** 2); sal('esquiva', s, .7)
t = T(1.7); s = np.zeros(len(t))
for i, n in enumerate((523.25, 659.25, 783.99, 1046.5)): q = np.maximum(0, t - i * .11); s += (t >= i * .11) * parciais(q, n, [(1, 1, 3), (2, .4, 5), (2.76, .25, 7), (.5, .3, 3)])
sal('nivel', eco(s, g=.3), .8)
t = T(.9); s = np.zeros(len(t))
for i in range(9): a = r.uniform(0, .6); q = np.maximum(0, t - a); s += (t >= a) * parciais(q, r.uniform(1500, 3400), [(1, 1, 28), (1.43, .7, 34), (2.21, .5, 45)]) * r.uniform(.4, 1)
sal('corrente', eco(s, g=.15, rab=.2), .8); print({f: os.path.getsize(f'{D}/{f}') // 1024 for f in os.listdir(D)})
