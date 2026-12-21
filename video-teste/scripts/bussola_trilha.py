"""Trilha + efeitos sintetizados do filme "A Bússola dos Mil Passos", mixados com a voz.

Uso: python3 scripts/bussola_trilha.py  ->  public/bussola/filme_audio.wav
Os tempos saem de src/bussola/filme/tempo.json (as mesmas palavras que cortam os planos).
"""

import json
import unicodedata
import wave
from pathlib import Path

import numpy as np
from scipy.signal import lfilter, butter, sosfilt

RAIZ = Path(__file__).resolve().parent.parent
SR = 48000
TEMPO = json.load(open(RAIZ / "src/bussola/filme/tempo.json"))
TOTAL = TEMPO["total"]
N = int(TOTAL * SR)
rng = np.random.default_rng(7)


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if c.isalnum() and ord(c) < 128)


def W(clip, palavra, n=1):
    k = 0
    for p in TEMPO["palavras"]:
        if p["c"] == clip and norm(p["w"]) == norm(palavra):
            k += 1
            if k == n:
                return p["t"]
    raise KeyError((clip, palavra, n))


def C(clip):
    return next(c for c in TEMPO["clipes"] if c["id"] == clip)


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
    if np.isscalar(cutoff):
        a = 1 - np.exp(-2 * np.pi * cutoff / SR)
        return lfilter([a], [1, -(1 - a)], x)
    c = np.asarray(cutoff, dtype=float)
    a = 1 - np.exp(-2 * np.pi * c / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += a[i] * (x[i] - acc)
        y[i] = acc
    return y


def bp(x, lo, hi, order=2):
    sos = butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return sosfilt(sos, x)


def hp(x, f):
    sos = butter(2, f, btype="high", fs=SR, output="sos")
    return sosfilt(sos, x)


def env(n, a=0.005, d=0.3, hold=0.0):
    t = t_(n)
    e = np.minimum(1, t / max(a, 1e-4))
    e *= np.where(t < a + hold, 1.0, np.exp(-(t - a - hold) / d))
    return e


def adsr(n, a, r):
    t = t_(n)
    dur = n / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.minimum(1, np.maximum(0, (dur - t) / max(r, 1e-4)))


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def saw(freq, n, detune=0.0):
    t = t_(n)
    out = np.zeros(n)
    for d in (-detune, 0, detune):
        ph = (t * freq * (1 + d)) % 1
        out += 2 * ph - 1
    return out / 3


# ================= instrumentos =================
def pad(buf, start, dur, notas, gain=0.12, corte=900, a=0.8, r=1.0, det=0.004):
    n = int((dur + r) * SR)
    x = sum(saw(hz(m), n, det) for m in notas) / len(notas)
    x = lp(lp(x, corte), corte * 1.5)
    add(buf, x * adsr(n, a, r), start, gain)


def coral(buf, start, dur, notas, gain=0.1, a=1.0, r=1.2):
    # "vozes" de senos com vibrato lento
    n = int((dur + r) * SR)
    t = t_(n)
    x = np.zeros(n)
    for m in notas:
        for d in (-0.003, 0.0, 0.004):
            f = hz(m) * (1 + d)
            vib = 1 + 0.004 * np.sin(2 * np.pi * 5.1 * t + m)
            x += np.sin(2 * np.pi * np.cumsum(f * vib) / SR) + 0.3 * np.sin(4 * np.pi * np.cumsum(f * vib) / SR)
    x /= len(notas) * 3
    add(buf, x * adsr(n, a, r), start, gain)


def celesta(buf, start, nota, gain=0.1, d=1.2):
    n = int((d * 2.5) * SR)
    t = t_(n)
    f = hz(nota)
    x = np.sin(2 * np.pi * f * t) * np.exp(-t / d) + 0.35 * np.sin(2 * np.pi * f * 3.98 * t) * np.exp(-t / (d * 0.25)) + 0.15 * np.sin(2 * np.pi * f * 2 * t) * np.exp(-t / (d * 0.5))
    x *= np.minimum(1, t / 0.002)
    add(buf, x, start, gain)


def pizz(buf, start, nota, gain=0.1):
    n = int(0.5 * SR)
    t = t_(n)
    f = hz(nota)
    x = (saw(f, n, 0.002) * 0.6 + np.sin(2 * np.pi * f * t)) * np.exp(-t / 0.09)
    x = lp(x, 2500)
    add(buf, x, start, gain)


def baixo(buf, start, nota, dur=0.4, gain=0.18):
    n = int(dur * SR)
    t = t_(n)
    f = hz(nota)
    x = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)
    add(buf, x * env(n, 0.005, dur * 0.5), start, gain)


def bumbo(buf, start, gain=0.4, grave=1.0):
    n = int(0.5 * SR)
    t = t_(n)
    f = (75 * np.exp(-t * 10) + 42) * grave
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.18)
    add(buf, x, start, gain)


def caixa(buf, start, gain=0.15):
    n = int(0.3 * SR)
    x = bp(rng.standard_normal(n), 900, 6000) * env(n, 0.001, 0.07)
    x += np.sin(2 * np.pi * 190 * t_(n)) * env(n, 0.001, 0.05) * 0.5
    add(buf, x, start, gain)


def chimbal(buf, start, gain=0.05):
    n = int(0.08 * SR)
    add(buf, hp(rng.standard_normal(n), 7000) * env(n, 0.001, 0.02), start, gain)


def tambor_grande(buf, start, gain=0.5):
    n = int(1.6 * SR)
    t = t_(n)
    f = 60 * np.exp(-t * 4) + 38
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.5)
    x += lp(rng.standard_normal(n), 400) * env(n, 0.001, 0.08) * 0.6
    add(buf, x, start, gain)


def boom(buf, start, gain=0.7, dur=2.4):
    n = int(dur * SR)
    t = t_(n)
    f = 80 * np.exp(-t * 2.6) + 30
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.9)
    x += lp(rng.standard_normal(n), 300) * env(n, 0.002, 0.2) * 0.8
    add(buf, x, start, gain)


def drone(buf, start, stop, nota=38, gain=0.1, corte=380, a=0.6, r=0.8):
    n = int((stop - start) * SR)
    if n <= 0:
        return
    x = saw(hz(nota), n, 0.003) + 0.6 * saw(hz(nota + 7), n, 0.003)
    x = lp(lp(x, corte), corte)
    add(buf, x * adsr(n, a, r), start, gain)


def brilho(buf, start, stop, gain=0.03):
    # véu agudo tremulante (suspense)
    n = int((stop - start) * SR)
    t = t_(n)
    x = np.zeros(n)
    for m in (86, 89, 93):
        x += np.sin(2 * np.pi * hz(m) * t + np.sin(2 * np.pi * 0.3 * t) * 2)
    x *= 0.5 + 0.5 * np.sin(2 * np.pi * 6.5 * t)
    add(buf, x * adsr(n, 1.0, 1.0) / 3, start, gain)


def subida(buf, start, dur, gain=0.2):
    # ruído subindo (riser)
    n = int(dur * SR)
    tt = np.linspace(0, 1, n)
    x = lp(rng.standard_normal(n), 200 + 6000 * tt**2)
    x = hp(x, 150)
    add(buf, x * tt**2, start, gain)


# ================= efeitos =================
def whoosh(buf, center, dur=0.38, gain=0.3, up=True):
    n = int(dur * SR)
    tt = np.linspace(0, 1, n)
    cut = (300 + 4200 * tt) if up else (4500 - 4000 * tt)
    x = lp(rng.standard_normal(n), cut)
    x = hp(x, 180)
    add(buf, x * np.sin(np.pi * tt) ** 2, center - dur * 0.6, gain)


def sino(buf, start, gain=0.3, nota=81):
    n = int(2.6 * SR)
    tt = t_(n)
    f0 = hz(nota)
    x = np.zeros(n)
    for mult, a, d in [(1, 1, 1.4), (2.01, 0.5, 0.9), (2.76, 0.35, 0.6), (5.4, 0.2, 0.3), (8.1, 0.1, 0.2)]:
        x += a * np.sin(2 * np.pi * f0 * mult * tt) * np.exp(-tt / d)
    x *= np.minimum(1, tt / 0.003)
    add(buf, x, start, gain)
    for k in range(8):
        m = int(0.4 * SR)
        add(buf, np.sin(2 * np.pi * hz(nota + 3 + k * 2) * t_(m)) * env(m, 0.002, 0.12), start + 0.035 * k, 0.03)


def bipes(buf, start, stop, gain=0.025):
    t = start
    while t < stop:
        m = int(0.03 * SR)
        f = rng.choice([1320, 1580, 1760, 2090])
        add(buf, np.sign(np.sin(2 * np.pi * f * t_(m))) * env(m, 0.001, 0.02), t, gain)
        t += 1 / 30


def visor(buf, trava, gain=0.28, nota=81):
    bipes(buf, trava - 0.3, trava)
    sino(buf, trava, gain, nota)


def multidao(buf, start, stop, gain=0.1, alegre=False):
    n = int((stop - start) * SR)
    x = bp(rng.standard_normal(n), 250, 2600)
    m = np.zeros(n)
    for _ in range(14):
        f = rng.uniform(1.5, 5.0)
        m += np.maximum(0, np.sin(2 * np.pi * f * t_(n) + rng.uniform(0, 6.28)))
    m /= m.max()
    add(buf, x * (0.5 + 0.5 * m) * adsr(n, 0.4, 0.6), start, gain)
    if alegre:
        for _ in range(int((stop - start) * 3)):
            viva(buf, rng.uniform(start, stop - 0.5), gain * 0.8)


def viva(buf, start, gain=0.2):
    n = int(1.0 * SR)
    x = bp(rng.standard_normal(n), 500, 3500)
    t = t_(n)
    f = rng.uniform(300, 600)
    x = x * 0.6 + 0.4 * np.sin(2 * np.pi * np.cumsum(f * (1 + 0.3 * t)) / SR) * bp(rng.standard_normal(n), 200, 3000)
    add(buf, x * env(n, 0.1, 0.35, 0.15), start, gain)


def respingo(buf, start):
    n = int(1.1 * SR)
    tt = t_(n)
    x = lp(rng.standard_normal(n), 2600 * np.exp(-tt * 3) + 300) * env(n, 0.004, 0.25)
    add(buf, x, start, 0.9)
    add(buf, lp(rng.standard_normal(n), 220) * env(n, 0.002, 0.35), start, 0.9)
    for _ in range(26):
        m = int(0.05 * SR)
        f = rng.uniform(900, 2600)
        tm = t_(m)
        add(buf, np.sin(2 * np.pi * (f + 2500 * tm) * tm) * env(m, 0.001, 0.015), start + 0.15 + rng.uniform(0, 0.8), 0.05)


def passos(buf, start, stop, periodo, gain=0.08, grave=False):
    t = start
    while t < stop:
        m = int(0.12 * SR)
        x = lp(rng.standard_normal(m), 600 if grave else 1500) * env(m, 0.002, 0.03)
        if grave:
            x += np.sin(2 * np.pi * 60 * t_(m)) * env(m, 0.002, 0.05)
        add(buf, x, t + rng.uniform(-0.01, 0.01), gain * rng.uniform(0.7, 1.0))
        t += periodo


def rangido(buf, start, dur=0.8, gain=0.08):
    # madeira rangendo (alavanca, carrinho)
    n = int(dur * SR)
    t = t_(n)
    f = 180 + 60 * np.sin(2 * np.pi * 1.3 * t)
    pulse = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.95).astype(float)
    x = bp(pulse + 0.2 * rng.standard_normal(n), 300, 2500)
    add(buf, x * adsr(n, 0.05, 0.2), start, gain)


def clank(buf, start, gain=0.12, f0=None):
    n = int(0.9 * SR)
    t = t_(n)
    f0 = f0 or rng.uniform(380, 700)
    x = np.zeros(n)
    for mult, d in [(1, 0.3), (2.7, 0.15), (5.1, 0.08), (7.3, 0.05)]:
        x += np.sin(2 * np.pi * f0 * mult * t) * np.exp(-t / d)
    x += hp(rng.standard_normal(n), 3000) * env(n, 0.001, 0.01)
    add(buf, x * 0.4, start, gain)


def fole(buf, start, stop, ritmo=1.6, gain=0.18, reverso=False):
    n = int((stop - start) * SR)
    t = t_(n)
    b = 0.5 + 0.5 * np.cos((start + t) * ritmo)  # sopro quando fecha
    x = lp(rng.standard_normal(n), 500 + 900 * b)
    x = hp(x, 60)
    e = b**2 if not reverso else np.minimum(1, t / 1.5)
    add(buf, x * e * adsr(n, 0.3, 0.5), start, gain)


def batidas(buf, start, stop, periodo, gain=0.15):
    t = start
    while t < stop:
        n = int(0.25 * SR)
        x = lp(rng.standard_normal(n), 500) * env(n, 0.001, 0.05) + np.sin(2 * np.pi * 110 * t_(n)) * env(n, 0.001, 0.04)
        add(buf, x, t, gain)
        t += periodo * rng.uniform(0.85, 1.15)


def zumbido_giro(buf, start, dur, gain=0.08):
    n = int(dur * SR)
    t = t_(n)
    f = 300 + 900 * t / dur
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.5 + 0.5 * np.sin(2 * np.pi * (4 + 20 * t / dur) * t))
    add(buf, x * adsr(n, 0.1, 0.3), start, gain)


# ================= tema da Lia (caixinha de música) =================
TEMA = [(69, 0.5), (66, 0.5), (74, 1.0), (73, 0.5), (69, 0.5), (71, 1.0), (67, 0.5), (69, 1.5)]


def tema(buf, start, gain=0.09, passo=0.42, transp=0):
    t = start
    for nota, d in TEMA:
        celesta(buf, t, nota + transp, gain)
        t += d * passo
    return t


def main():
    M = np.zeros(N)  # música
    S = np.zeros(N)  # efeitos

    # ---------- GANCHO (0 – 12.5) ----------
    for k, ac in enumerate([[50, 57, 62, 65], [46, 53, 58, 62], [43, 55, 58, 62], [45, 52, 57, 61]]):
        pad(M, k * 3.1, 3.2, ac, 0.13, 700 + 300 * k)
    t = 0.0
    arp = [62, 65, 69, 74, 69, 65]
    i = 0
    while t < 3.7:
        celesta(M, t, arp[i % 6], 0.05, 0.4)
        t += 0.2
        i += 1
    for b in np.arange(0.0, 3.7, 0.4):
        bumbo(M, b, 0.3)
    for b in np.arange(2.3, 3.7, 0.2):
        caixa(M, b, 0.07)
    multidao(S, 0.0, 3.7, 0.1)
    viva(S, 2.6, 0.25)
    whoosh(S, 0.35, 0.9, 0.3)
    whoosh(S, 2.95, 0.5, 0.25)
    MERG = 3.45 + 8 / 30
    respingo(S, MERG)
    add(S, lp(rng.standard_normal(int(0.7 * SR)), 500) * env(int(0.7 * SR), 0.05, 0.25, 0.1), 4.25, 0.45)
    t = 4.7
    while t < 7.7:
        m = int(0.06 * SR)
        f = rng.uniform(1400, 2600)
        add(S, np.sin(2 * np.pi * (f + 1800 * t_(m)) * t_(m)) * env(m, 0.001, 0.02), t, 0.035)
        t += rng.uniform(0.12, 0.35)
    for k in range(5):
        celesta(M, 5.2 + k * 0.55, [69, 72, 74, 77, 81][k], 0.04, 0.8)
    visor(S, W("n02", "mil") - 0.03, 0.32)
    whoosh(S, 8.6, 0.5, 0.42)
    boom(M, 8.6, 0.75)
    drone(M, 8.6, 12.6, 38, 0.11)
    brilho(M, 10.3, 12.6, 0.02)

    # ---------- MONTAGEM CÔMICA (12.5 – 18.75) ----------
    pad(M, 12.55, 2.6, [53, 57, 60, 64], 0.08, 900)  # mãe chora: Fá maior com sétima, doce
    celesta(M, 12.7, 77, 0.05, 1.5)
    celesta(M, 13.3, 76, 0.05, 1.5)
    celesta(M, 13.95, 72, 0.06, 0.25)  # congelou
    # fanfarrinha boba em Fá maior, 130 bpm
    bpm = 130
    p = 60 / bpm / 2
    t = W("n03", "por") - 0.05
    melod = [65, 69, 72, 69, 70, 69, 67, 65, 64, 67, 72, 67, 65, 69, 72, 77]
    i = 0
    while t < 18.7:
        pizz(M, t, melod[i % len(melod)], 0.07)
        if i % 2 == 0:
            baixo(M, t, [41, 41, 46, 48][(i // 4) % 4], 0.25, 0.15)
            bumbo(M, t, 0.12)
        else:
            chimbal(M, t, 0.04)
        t += p
        i += 1
    rangido(S, 15.3, 1.5, 0.05)
    rangido(S, 16.9, 0.8, 0.06)
    for c in (16.92, 17.52):
        whoosh(S, c, 0.35, 0.22)
    passos(S, 15.2, 18.7, 0.2, 0.05)

    # ---------- PAREDE DE NÉVOA + LEMBRANÇAS (18.75 – 29.4) ----------
    whoosh(S, 18.75, 0.8, 0.2)
    pad(M, 18.75, 3.8, [38, 45, 50, 53], 0.14, 500, a=0.4)
    coral(M, 19.2, 3.4, [62, 65, 69], 0.06)
    boom(M, 21.09, 0.35, 2.0)
    drone(M, 21.09, 22.9, 38, 0.08)
    # lembrança: caixinha de música
    pad(M, 22.65, 6.8, [50, 57, 62, 66], 0.06, 800, a=1.0, r=1.5)
    tema(M, 22.8, 0.08)
    tema(M, 25.9, 0.075, 0.44)

    # ---------- NOITE (29.4 – 39.75) ----------
    drone(M, 29.4, 39.9, 36, 0.1, 300)
    brilho(M, 29.4, 35.3, 0.03)
    for k in range(7):
        celesta(M, 29.6 + k * 0.7, [86, 84, 89, 86, 81, 84, 79][k], 0.025, 1.5)
    bumbo(M, 31.72, 0.3, 0.8)
    for b in np.arange(35.3, 39.7, 0.85):
        bumbo(M, b, 0.22, 0.8)
        bumbo(M, b + 0.22, 0.12, 0.8)
    coral(M, 35.3, 4.4, [50, 53, 56], 0.05)
    whoosh(S, 37.3, 0.6, 0.15)
    add(S, bp(rng.standard_normal(int(10 * SR)), 300, 1200) * 0.4, 29.4, 0.05)  # vento noturno

    # ---------- VIRADA (39.75 – 53.2) ----------
    t = 39.76
    while t < 40.5:
        pizz(M, t, 65 + int((t - 39.76) * 12), 0.06)
        t += 0.115
    BATE = 39.76 + 22 / 30
    clank(S, BATE, 0.25, 220)
    add(S, lp(rng.standard_normal(int(0.4 * SR)), 900) * env(int(0.4 * SR), 0.002, 0.12), BATE, 0.5)
    whoosh(S, BATE + 0.3, 0.6, 0.3)
    bumbo(S, 41.6, 0.4)  # cai de pé
    subida(M, 42.0, 1.4, 0.06)
    drone(M, 43.45, 47.4, 38, 0.06, 300)
    visor(S, W("n05", "mil") , 0.3)
    passos(S, W("n05", "dei", 2) + 0.5, W("n05", "dei", 2) + 0.6, 1, 0.12)
    visor(S, W("n05", "mil", 2), 0.3, 79)
    # entendimento: cordas subindo
    for k, ac in enumerate([[50, 57, 62, 65], [46, 58, 62, 65], [48, 55, 60, 64], [45, 57, 61, 64]]):
        pad(M, 47.4 + k * 0.95, 1.1, ac, 0.1, 1200 + 400 * k, a=0.3, r=0.6)
    coral(M, 47.6, 3.5, [69, 74, 77], 0.07)
    tambor_grande(M, 51.25, 0.45)
    brilho(M, 51.25, 53.2, 0.035)

    # ---------- FUGA (53.2 – 67.85) ----------
    t = 53.2
    i = 0
    sneaky = [50, 53, 50, 52, 50, 49, 50, 45]
    while t < 56.6:
        pizz(M, t, sneaky[i % 8] + 12, 0.08)
        if i % 2 == 0:
            baixo(M, t, sneaky[i % 8] - 12, 0.2, 0.12)
        t += 0.24
        i += 1
    passos(S, 53.2, 56.6, 0.48, 0.035)
    # chapéu no varal
    add(S, bp(rng.standard_normal(int(0.25 * SR)), 1500, 5000) * env(int(0.25 * SR), 0.005, 0.08), 55.55, 0.15)
    boom(M, 56.64, 0.55)
    drone(M, 56.64, 65.5, 37, 0.1, 350)
    brilho(M, 58.0, 65.4, 0.03)
    tambor_grande(M, 58.02, 0.3)
    for k in range(6):
        add(S, np.sin(2 * np.pi * hz(96 + (k % 3) * 2) * t_(int(0.3 * SR))) * env(int(0.3 * SR), 0.002, 0.08), 61.1 + k * 0.5, 0.02)
    # câmera lenta + chicote
    add(S, lp(rng.standard_normal(int(2.3 * SR)), 300) * adsr(int(2.3 * SR), 0.3, 0.3), 65.5, 0.25)
    subida(M, 65.5, 2.3, 0.1)
    whoosh(S, 67.84, 0.7, 0.45)

    # ---------- DENTRO DA NÉVOA (67.85 – 95) ----------
    drone(M, 67.85, 95.2, 33, 0.09, 250, a=1.5)
    coral(M, 68.0, 7.0, [57, 60, 64], 0.04, a=2.0)
    add(S, bp(rng.standard_normal(int(27 * SR)), 200, 900) * 0.6, 67.85, 0.05)  # névoa respirando
    visor(S, W("n06", "oitocentos") - 0.02, 0.26, 79)
    visor(S, W("n06", "seiscentos") - 0.02, 0.24, 77)
    celesta(M, 74.8, 86, 0.04, 2)
    for k, tt in enumerate([76.8, 77.3, 77.65, 77.9, 78.1]):
        celesta(M, tt, [84, 88, 91, 93, 96][k], 0.03, 1.5)
    # a marcha dos Ocos
    passos(S, 76.3, 95.0, 0.36, 0.07, grave=True)
    for b in np.arange(78.32, 95.0, 1.44):
        tambor_grande(M, b, 0.22)
    coral(M, 78.32, 7.5, [45, 48, 52], 0.07, a=1.5)
    pad(M, 82.0, 3.8, [38, 45, 48, 52], 0.09, 400)
    # o Téo prende a respiração: tudo fica quase mudo
    visor(S, W("n06", "quinhentos") - 0.02, 0.24, 76)
    pad(M, 86.9, 3.8, [40, 47, 50, 55], 0.08, 500)
    visor(S, W("n07", "trezentos") - 0.02, 0.24, 74)
    coral(M, 92.1, 3.0, [50, 53, 57], 0.06)
    boom(M, 94.12, 0.35, 1.5)  # a chave no peito

    # ---------- A MINA (95 – 113) ----------
    visor(S, W("n07", "cem") - 0.02, 0.26, 72)
    subida(M, 94.7, 1.1, 0.1)
    boom(M, 95.8, 0.7)
    for k, ac in enumerate([[38, 45, 50, 53], [41, 48, 53, 57], [36, 43, 48, 52]]):
        pad(M, 95.8 + k * 1.6, 1.8, ac, 0.14, 700 + 300 * k, a=0.2)
    coral(M, 95.9, 4.5, [62, 65, 69, 74], 0.08, a=0.5)
    fole(S, 95.8, 100.5, gain=0.2)
    # cano até a torre (vila de noite)
    drone(M, 100.55, 103.2, 36, 0.1)
    add(S, bp(rng.standard_normal(int(2.6 * SR)), 150, 800), 100.55, 0.12)
    # ritmo industrial das alavancas
    for b in np.arange(103.18, 112.2, 0.98):
        bumbo(M, b, 0.3, 0.9)
        clank(S, b + 0.49, 0.05)
        chimbal(M, b + 0.245, 0.04)
        chimbal(M, b + 0.735, 0.04)
    for k in range(9):
        baixo(M, 103.18 + k * 0.98, [38, 38, 41, 36][k % 4], 0.8, 0.16)
    fole(S, 103.18, 113.1, gain=0.16)
    for k in range(4):
        rangido(S, 103.4 + k * 2.4, 0.9, 0.05)
    add(S, np.sin(2 * np.pi * 660 * t_(int(1.5 * SR))) * env(int(1.5 * SR), 0.002, 0.4) * 0.3, 105.6, 0.08)  # brilho do cofre
    visor(S, W("n07", "trinta") - 0.02, 0.26, 71)
    # era a Lia: cai tudo, fica um acorde triste
    pad(M, 109.27, 3.9, [50, 53, 57, 62], 0.1, 700, a=0.8)
    tema(M, 110.2, 0.06, 0.32, -5)
    pad(M, 112.28, 1.4, [46, 53, 58, 62], 0.1, 900, a=0.2)

    # ---------- CLÍMAX (113 – 131) ----------
    visor(S, W("n07", "tres") - 0.02, 0.28, 69)
    MAO = 113.9 + 0.25 * (115.47 - 113.9)
    boom(M, MAO, 0.6)
    add(S, lp(rng.standard_normal(int(0.25 * SR)), 1200) * env(int(0.25 * SR), 0.002, 0.08), MAO, 0.35)
    drone(M, MAO, 121.6, 37, 0.12, 400)
    brilho(M, 115.5, 119.7, 0.035)
    for b in np.arange(115.5, 119.7, 0.5):
        tambor_grande(M, b, 0.18 + (b - 115.5) * 0.04)
    subida(M, 118.4, 1.4, 0.12)
    whoosh(S, 120.2, 0.6, 0.35)
    tambor_grande(M, 120.7, 0.6)
    viva(S, 120.3, 0.15)
    # silêncio tenso, só o coração
    for b in np.arange(121.6, 129.5, 0.9):
        bumbo(M, b, 0.25, 0.7)
        bumbo(M, b + 0.24, 0.15, 0.7)
    coral(M, 121.7, 3.5, [57, 60, 63], 0.05)
    visor(S, C("l1")["fim"] - 0.15, 0.26, 67)
    tema(M, 125.5, 0.08, 0.5)
    pad(M, 125.4, 4.2, [50, 57, 62, 66], 0.07, 900, a=1.2)
    passos(S, C("l2")["ini"] + 0.15, C("l2")["ini"] + 0.2, 1, 0.12)
    visor(S, C("l2")["fim"] - 0.4, 0.3, 74)
    ZERO = W("n10", "zero") - 0.02
    visor(S, ZERO, 0.4, 62)
    boom(M, ZERO, 0.85, 3.0)
    tambor_grande(M, ZERO, 0.6)

    # ---------- VIRADA DO FOLE (131 – 141) ----------
    clank(S, 131.6, 0.15, 300)
    pad(M, 131.3, 2.6, [50, 57, 62, 65], 0.09, 1000, a=0.3)
    rangido(S, 134.0, 1.4, 0.12)
    for k, ac in enumerate([[38, 50, 57, 62], [41, 53, 60, 65], [43, 55, 62, 67], [45, 57, 64, 69]]):
        pad(M, 133.97 + k * 1.3, 1.4, ac, 0.13, 900 + 500 * k, a=0.15)
    for b in np.arange(133.97, 140.9, 0.46):
        bumbo(M, b, 0.25)
        caixa(M, b + 0.23, 0.06)
    fole(S, 135.3, 139.2, gain=0.3, reverso=True)
    subida(M, 137.36, 1.9, 0.25)
    whoosh(S, 139.0, 1.6, 0.4)
    boom(M, 139.16 + 0.4 * (140.89 - 139.16), 0.9)
    add(S, lp(rng.standard_normal(int(1.2 * SR)), 1500) * env(int(1.2 * SR), 0.002, 0.3), 139.16 + 0.4 * (140.89 - 139.16), 0.5)

    # ---------- A CURA (141 – 159.6) ----------
    sol = [[50, 57, 62, 66, 69], [47, 54, 59, 62, 66], [43, 55, 59, 62, 67], [45, 57, 61, 64, 69]]
    for k, ac in enumerate(sol * 5):
        st = 140.89 + k * 0.93
        if st > 159.5:
            break
        pad(M, st, 1.05, ac, 0.1, 2200, a=0.08, r=0.5)
    coral(M, 140.9, 18.6, [62, 66, 69, 74], 0.07, a=2.0, r=1.5)
    for b in np.arange(140.89, 159.5, 0.465):
        bumbo(M, b, 0.2)
        chimbal(M, b + 0.23, 0.03)
    for b in np.arange(140.89 + 0.93, 159.5, 1.86):
        caixa(M, b, 0.06)
    melod = [74, 78, 81, 78, 76, 74, 73, 74, 81, 79, 78, 76, 74, 76, 78, 74]
    for i, nota in enumerate(melod * 2):
        st = 144.6 + i * 0.465
        if st > 157.5:
            break
        celesta(M, st, nota, 0.05, 0.6)
    tc = W("n10", "capacetes") - 0.35
    for i in range(46):
        clank(S, tc + ((i * 0.137) % 1) * 0.9 + 0.85, 0.04, rng.uniform(500, 900))
    multidao(S, 145.5, 150.6, 0.12, alegre=True)
    viva(S, 149.6, 0.25)
    batidas(S, 150.6, 154.2, 0.35, 0.12)  # Guardião batendo no vidro, abafado
    visor(S, W("n10", "mil") - 0.02, 0.28, 81)
    tema(M, 157.9, 0.07, 0.36, 12)

    # ---------- GANCHO FINAL (159.6 – fim) ----------
    corte = TEMPO_FIM = None
    corte = W("n10", "ceu") + 0.95
    pad(M, 159.6, 5.5, [50, 57, 62, 65], 0.06, 600, a=1.0, r=0.3)
    zumbido_giro(S, 159.65, 2.0, 0.06)
    for k in range(6):
        celesta(M, 159.8 + k * 0.6, [81, 77, 74, 81, 76, 73][k], 0.04, 1.4)
    visor(S, W("n10", "milhao") - 0.03, 0.35, 86)
    boom(M, W("n10", "milhao") - 0.03, 0.5)
    subida(M, 163.8, max(0.3, corte - 163.8), 0.12)
    coral(M, 163.8, corte - 163.8, [74, 77, 81, 86], 0.06, a=0.4, r=0.05)

    # ---------- mix ----------
    vz = wave.open(str(RAIZ / "public/bussola/voz.wav"))
    voz = np.frombuffer(vz.readframes(vz.getnframes()), dtype=np.int16).astype(np.float64) / 32767
    voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
    # abaixa a música quando a voz fala (envelope suave)
    e = lp(np.abs(voz), 8)
    e = e / (e.max() + 1e-9)
    duck = 1 - 0.55 * np.clip(e * 6, 0, 1)
    duck = lp(duck, 4)
    t = t_(N)
    # efeitos mais baixos (pedido: -~4 dB) e abaixando mais sob a voz
    mix = M * duck * 0.85 + S * 0.48 * (1 - 0.35 * np.clip(e * 6, 0, 1))
    # corte seco para o preto: música e efeitos param no corte final
    fim = int(corte * SR)
    mix[fim:] *= np.exp(-(t[fim:] - corte) / 0.05)
    mix = np.tanh(mix * 1.2) / np.tanh(1.2)
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.5
    # voz mais alta: compressão suave (sobe as falas baixas) e ganho maior
    ev = lp(np.abs(voz), 12)
    alvo = np.percentile(ev[ev > 0.01], 70)
    g = np.clip(alvo / (ev + 1e-4), 1.0, 2.2)
    g = lp(g, 6)
    voz = voz * g
    voz = voz / (np.max(np.abs(voz)) + 1e-9)
    final = mix * 0.42 + voz * 0.82
    final = np.tanh(final * 1.15) / np.tanh(1.15)
    final = final / np.max(np.abs(final)) * 0.93
    # estéreo: efeitos levemente abertos (atraso curto num canal)
    d = int(0.004 * SR)
    L = final
    R = final.copy()
    R[d:] = 0.85 * final[d:] + 0.15 * final[:-d]
    st = np.stack([L, R], axis=1)
    out = RAIZ / "public/bussola/filme_audio.wav"
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    # volume final no padrão de redes sociais (-14 LUFS, pico -1.5 dBTP), em duas passadas
    import json, subprocess
    med = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
    tmp = out.with_suffix(".tmp.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(out), "-af",
                    f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true",
                    "-ar", str(SR), "-c:a", "pcm_s16le", str(tmp)], check=True)
    tmp.replace(out)
    print("gravado", out, f"{TOTAL:.2f}s", "corte", corte)


if __name__ == "__main__":
    main()
