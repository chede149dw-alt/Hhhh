"""Trilha + efeitos sintetizados da cena de teste "Bússola - abertura" (10 s, sem voz).

Uso: python3 scripts/bussola_som.py  ->  public/bussola/abertura_som.wav
Tempos em quadros (30 fps), iguais aos cortes de src/bussola/CenaAbertura.tsx.
"""

import wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
SR = 48000
FPS = 30
DUR = 300 / FPS
N = int(DUR * SR)
rng = np.random.default_rng(3)

CORTES = [75, 111, 135, 195, 232, 270]
PULO = 92
MERGULHO = 119
EMERGE = 137
VISOR_EMBARALHA = 236
VISOR_ACENDE = 246
GUARDIAO = 270


def s(frame):
    return frame / FPS


def t_(n):
    return np.arange(n) / SR


def add(buf, x, start, gain=1.0):
    i = int(start * SR)
    if i >= len(buf) or i + len(x) <= 0:
        return
    j0 = max(0, -i)
    i = max(0, i)
    f = min(len(buf), i + len(x) - j0)
    buf[i:f] += x[j0 : j0 + f - i] * gain


def lp(x, cutoff):
    """Passa-baixa de 1 polo; cutoff pode ser escalar ou um vetor por amostra."""
    c = np.broadcast_to(np.asarray(cutoff, dtype=float), x.shape)
    a = 1 - np.exp(-2 * np.pi * c / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a[i] * (x[i] - acc)
        y[i] = acc
    return y


def bp_fft(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def env(n, a=0.005, d=0.3, hold=0.0):
    t = t_(n)
    e = np.minimum(1, t / max(a, 1e-4))
    e *= np.where(t < a + hold, 1.0, np.exp(-(t - a - hold) / d))
    return e


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def saw(freq, n, detune=0.0):
    t = t_(n)
    out = np.zeros(n)
    for d in (-detune, 0, detune):
        ph = (t * freq * (1 + d)) % 1
        out += 2 * ph - 1
    return out / 3


# ---------------- música ----------------
def pad(buf):
    # Ré menor misterioso -> Si bemol -> Fá -> Dó (2,5 s cada), com filtro abrindo
    acordes = [[50, 57, 62, 65], [46, 53, 58, 62], [41, 53, 57, 60], [48, 55, 60, 64]]
    dur = 2.5
    for k, ac in enumerate(acordes):
        n = int((dur + 0.6) * SR)
        x = sum(saw(hz(m), n, 0.004) for m in ac) / len(ac)
        x = lp(x, 700 + 500 * k)
        e = env(n, a=0.6, d=0.9, hold=dur - 0.6)
        add(buf, x * e, k * dur, 0.16)


def arpejo(buf, start, stop, notas, passo=0.18, gain=0.08):
    t = start
    i = 0
    while t < stop:
        n = int(0.5 * SR)
        f = hz(notas[i % len(notas)])
        tt = t_(n)
        x = (np.sin(2 * np.pi * f * tt) + 0.35 * np.sin(4 * np.pi * f * tt)) * env(n, 0.003, 0.18)
        add(buf, x, t, gain)
        t += passo
        i += 1


def tambor(buf, start, stop, passo, gain):
    t = start
    k = 0
    while t < stop:
        n = int(0.4 * SR)
        tt = t_(n)
        f = 70 * np.exp(-tt * 9) + 45
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.16)
        add(buf, x, t, gain * (0.6 + 0.4 * (k / max(1, (stop - start) / passo))))
        t += passo
        k += 1


def boom(buf, start, gain=0.7):
    n = int(2.2 * SR)
    tt = t_(n)
    f = 85 * np.exp(-tt * 3) + 32
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.9)
    x += lp(rng.standard_normal(n), 300) * env(n, 0.002, 0.15) * 0.8
    add(buf, x, start, gain)


def drone(buf, start, stop, gain=0.12):
    n = int((stop - start) * SR)
    x = saw(hz(38), n, 0.003) + 0.6 * saw(hz(45), n, 0.003)
    x = lp(x, 380)
    e = np.minimum(1, t_(n) / 0.25)
    add(buf, x * e, start, gain)


# ---------------- efeitos ----------------
def whoosh(buf, center, dur=0.38, gain=0.35, up=True):
    n = int(dur * SR)
    tt = np.linspace(0, 1, n)
    cut = (300 + 4200 * tt) if up else (4500 - 4000 * tt)
    x = lp(rng.standard_normal(n), cut)
    x -= lp(x, 180)
    e = np.sin(np.pi * tt) ** 2
    add(buf, x * e, center - dur * 0.6, gain)


def multidao(buf, start, stop, gain=0.12):
    n = int((stop - start) * SR)
    x = bp_fft(rng.standard_normal(n), 250, 2600)
    # murmúrio: modulação lenta e irregular, como muitas vozes
    m = np.zeros(n)
    for _ in range(14):
        f = rng.uniform(1.5, 5.0)
        m += np.maximum(0, np.sin(2 * np.pi * f * t_(n) + rng.uniform(0, 6.28)))
    m /= m.max()
    e = np.minimum(1, t_(n) / 0.3) * np.minimum(1, (stop - start - t_(n)) / 0.4)
    add(buf, x * (0.5 + 0.5 * m) * e, start, gain)


def viva(buf, start, gain=0.25):
    n = int(1.2 * SR)
    tt = t_(n)
    x = bp_fft(rng.standard_normal(n), 400, 3800)
    e = env(n, 0.25, 0.5, 0.2)
    add(buf, x * e, start, gain)


def respingo(buf, start):
    n = int(1.1 * SR)
    tt = t_(n)
    x = lp(rng.standard_normal(n), 2600 * np.exp(-tt * 3) + 300) * env(n, 0.004, 0.25)
    add(buf, x, start, 0.9)
    add(buf, lp(rng.standard_normal(n), 220) * env(n, 0.002, 0.35), start, 0.9)
    for _ in range(26):  # gotinhas
        m = int(0.05 * SR)
        f = rng.uniform(900, 2600)
        tm = t_(m)
        g = np.sin(2 * np.pi * (f + 2500 * tm) * tm) * env(m, 0.001, 0.015)
        add(buf, g, start + 0.15 + rng.uniform(0, 0.8), 0.05)


def borbulha(buf, start, dur=0.7):
    n = int(dur * SR)
    add(buf, lp(rng.standard_normal(n), 500) * env(n, 0.05, 0.25, 0.1), start, 0.45)


def pingos(buf, start, stop):
    t = start
    while t < stop:
        m = int(0.06 * SR)
        f = rng.uniform(1400, 2600)
        tm = t_(m)
        add(buf, np.sin(2 * np.pi * (f + 1800 * tm) * tm) * env(m, 0.001, 0.02), t, 0.035)
        t += rng.uniform(0.12, 0.35)


def bipes(buf, start, stop):
    t = start
    while t < stop:
        m = int(0.035 * SR)
        f = rng.choice([1320, 1580, 1760, 2090])
        add(buf, np.sign(np.sin(2 * np.pi * f * t_(m))) * env(m, 0.001, 0.02), t, 0.03)
        t += 1 / 30


def sino(buf, start, gain=0.35):
    n = int(2.6 * SR)
    tt = t_(n)
    f0 = hz(81)
    x = np.zeros(n)
    for mult, a, d in [(1, 1, 1.4), (2.01, 0.5, 0.9), (2.76, 0.35, 0.6), (5.4, 0.2, 0.3), (8.1, 0.1, 0.2)]:
        x += a * np.sin(2 * np.pi * f0 * mult * tt) * np.exp(-tt / d)
    x *= np.minimum(1, tt / 0.003)
    add(buf, x, start, gain)
    # brilho subindo
    for k in range(10):
        m = int(0.4 * SR)
        f = hz(84 + k * 2)
        add(buf, np.sin(2 * np.pi * f * t_(m)) * env(m, 0.002, 0.12), start + 0.04 * k, 0.04)


def main():
    mus = np.zeros(N)
    sfx = np.zeros(N)
    pad(mus)
    arpejo(mus, 0.0, s(MERGULHO), [62, 65, 69, 74, 69, 65], 0.2, 0.06)
    tambor(mus, s(40), s(MERGULHO) - 0.05, 0.4, 0.35)
    tambor(mus, s(PULO), s(MERGULHO) - 0.05, 0.2, 0.25)
    arpejo(mus, s(160), s(VISOR_ACENDE), [62, 69, 72, 77], 0.3, 0.035)
    boom(mus, s(GUARDIAO), 0.75)
    drone(mus, s(GUARDIAO), DUR, 0.11)
    # música abaixa no mergulho (sob a água) e volta
    t = t_(N)
    duck = 1 - 0.75 * np.clip((t - s(MERGULHO)) / 0.08, 0, 1) * np.clip((s(EMERGE + 8) - t) / 0.4, 0, 1)
    mus *= duck

    multidao(sfx, 0.0, s(111), 0.10)
    viva(sfx, s(PULO) - 0.1, 0.22)
    for c in CORTES:
        if c != 270:
            whoosh(sfx, s(c), 0.36, 0.22)
    # mergulho aéreo em espiral logo no começo e chicote de câmera bússola -> Guardião
    whoosh(sfx, 0.35, 0.9, 0.3)
    whoosh(sfx, s(270), 0.5, 0.42)
    whoosh(sfx, s(PULO) + 0.1, 0.5, 0.25)
    respingo(sfx, s(MERGULHO))
    borbulha(sfx, s(EMERGE) - 0.1)
    pingos(sfx, s(EMERGE) + 0.4, s(232))
    bipes(sfx, s(VISOR_EMBARALHA), s(VISOR_ACENDE))
    sino(sfx, s(VISOR_ACENDE), 0.32)

    mix = mus * 1.0 + sfx * 0.8
    fade = np.minimum(1, (DUR - t) / 0.35)
    mix *= np.minimum(1, t / 0.05) * fade
    mix = np.tanh(mix * 1.3) / np.tanh(1.3)
    peak = np.max(np.abs(mix))
    mix = mix / peak * 0.89
    stereo = np.stack([mix, mix], axis=1)
    out = RAIZ / "public/bussola/abertura_som.wav"
    out.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((stereo * 32767).astype(np.int16).tobytes())
    print("gravado", out, f"{DUR:.2f}s")


if __name__ == "__main__":
    main()
