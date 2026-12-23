"""Trilha + efeitos sintetizados do filme "O Herói de Sete Segundos", mixados com a voz.

Uso: python3 scripts/heroi_trilha.py  ->  public/heroi/filme_audio.wav
Reaproveita os sintetizadores de scripts/bussola_trilha.py; os tempos saem de src/heroi/tempo.json.
Regra do tempo parado: o som ambiente (mar, chuva, trânsito, vento) some quando o mundo congela,
fica um "brilho" agudo e um tique-taque; quando volta, um whoosh de cor e o ambiente retorna.
Mix: voz em destaque, efeitos moderados, -14 LUFS (igual aos filmes 1 e 2).
"""
import json
import subprocess
import sys
import unicodedata
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bussola_trilha as B  # noqa: E402
from bussola_trilha import (  # noqa: E402
    SR, add, lp, bp, hp, env, adsr, t_, hz, saw, pad, coral, celesta, pizz, baixo, bumbo, caixa, chimbal, tambor_grande,
    boom, drone, brilho, subida, whoosh, sino, multidao, viva, respingo, passos, clank,
)

RAIZ = Path(__file__).resolve().parent.parent
TEMPO = json.load(open(RAIZ / "src/heroi/tempo.json"))
TOTAL = TEMPO["total"]
N = int(TOTAL * SR)
rng = np.random.default_rng(23)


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


# ---------- tempos (os mesmos dos planos) ----------
FIM = min(TOTAL - 0.25, W("n13", "comenta") + 1.0)
CONGELA = [
    (W("n01", "para") - 0.08, W("n01", "segundos") + 0.12),
    (W("n02", "ar") - 0.1 + 0.12, W("n02", "Soltei") + 0.05),
    (W("n03", "Prendia") + 0.1, W("n03", "soltava") + 0.1),
    (27.05, 31.6),
    (W("n05", "ar") + 0.22, W("n05", "Faltou") + 0.02),
    (W("n06", "ar") - 0.08 + 0.22, W("n06", "Ai") - 0.05),
    (W("n07", "mundo") + 0.05, W("n09", "soltou") + 0.05),
    (C("b2")["ini"] + 0.37, FIM),
]


# ---------- efeitos novos ----------
def congela(buf, t, gain=0.5):
    """o mundo para: 'vwoomp' descendo + estalo de vidro + cauda gelada"""
    n = int(1.3 * SR)
    tt = t_(n)
    f = 900 * np.exp(-tt * 5) + 70
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.45)
    x += lp(rng.standard_normal(n), 3000 * np.exp(-tt * 6) + 200) * env(n, 0.001, 0.25) * 0.5
    add(buf, x, t, gain)
    m = int(1.6 * SR)
    tm = t_(m)
    y = np.zeros(m)
    for k, mult in enumerate([1, 1.5, 2.01, 2.99]):
        y += np.sin(2 * np.pi * 1760 * mult * tm + k) * np.exp(-tm / (0.9 - k * 0.15))
    add(buf, y * np.minimum(1, tm / 0.004), t + 0.02, gain * 0.09)


def descongela(buf, t, gain=0.45):
    """a cor volta: varrida para cima + 'bloom' brilhante"""
    whoosh(buf, t + 0.15, 0.6, gain * 0.8, up=True)
    n = int(1.1 * SR)
    tt = t_(n)
    f = 120 + 900 * (1 - np.exp(-tt * 6))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.01, 0.4)
    add(buf, x, t, gain * 0.35)
    for k, m in enumerate([72, 76, 79, 84]):
        celesta(buf, t + 0.04 * k, m, gain * 0.12, 0.7)


def gelo(buf, start, stop, gain=0.035):
    """durante o tempo parado: véu agudo cristalino + tique-taque lento"""
    if stop - start < 0.2:
        return
    n = int((stop - start) * SR)
    t = t_(n)
    x = np.zeros(n)
    for m in (88, 95, 100):
        x += np.sin(2 * np.pi * hz(m) * t + np.sin(2 * np.pi * 0.2 * t) * 3)
    x *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.7 * t)
    add(buf, x * adsr(n, 0.4, 0.3) / 3, start, gain)
    k = 0
    tk = start + 0.35
    while tk < stop - 0.1:
        m = int(0.03 * SR)
        f = 2400 if k % 2 else 1900
        add(buf, np.sin(2 * np.pi * f * t_(m)) * env(m, 0.001, 0.01), tk, gain * 0.9)
        tk += 0.5
        k += 1


def mar(buf, start, stop, gain=0.06):
    n = int((stop - start) * SR)
    t = t_(n)
    x = lp(rng.standard_normal(n), 900)
    ondas = 0.45 + 0.55 * np.maximum(0, np.sin(2 * np.pi * t / 5.5)) ** 2
    add(buf, x * ondas * adsr(n, 0.5, 0.5), start, gain)


def gaivotas(buf, start, stop, gain=0.03):
    t = start + rng.uniform(0, 1)
    while t < stop - 0.5:
        n = int(0.32 * SR)
        tt = t_(n)
        f = 1500 + 900 * np.exp(-tt * 9) - 300 * tt
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * tt))
        add(buf, bp(x, 700, 4000) * env(n, 0.01, 0.12), t, gain)
        t += rng.uniform(1.2, 3.0)


def chuva(buf, start, stop, gain=0.08):
    n = int((stop - start) * SR)
    x = bp(rng.standard_normal(n), 600, 7000)
    add(buf, x * adsr(n, 0.3, 0.3), start, gain)
    t = start
    while t < stop:
        m = int(0.02 * SR)
        add(buf, hp(rng.standard_normal(m), 2000) * env(m, 0.0005, 0.006), t, gain * 0.8)
        t += rng.uniform(0.005, 0.04)


def transito(buf, start, stop, gain=0.035):
    n = int((stop - start) * SR)
    t = t_(n)
    x = lp(rng.standard_normal(n), 300) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.13 * t))
    add(buf, x * adsr(n, 0.4, 0.4), start, gain)
    tc = start + 0.8
    while tc < stop - 1.5:
        m = int(2.2 * SR)
        tm = np.linspace(0, 1, m)
        y = lp(rng.standard_normal(m), 500 + 700 * np.sin(np.pi * tm)) * np.sin(np.pi * tm) ** 2
        add(buf, y, tc, gain * 1.6)
        tc += rng.uniform(1.8, 4.0)


def vento(buf, start, stop, gain=0.1, forte=1.0):
    n = int((stop - start) * SR)
    t = t_(n)
    grave = lp(rng.standard_normal(n), 500)
    uivo = bp(rng.standard_normal(n), 600, 1600 + 600 * forte)
    mod = 0.5 + 0.5 * np.sin(2 * np.pi * 0.37 * t)
    x = grave * (0.7 + 0.3 * mod) + uivo * mod * 0.6 * forte
    add(buf, x * adsr(n, 0.5, 0.6), start, gain)


def tornado(buf, start, stop, gain=0.18):
    n = int((stop - start) * SR)
    t = t_(n)
    x = lp(rng.standard_normal(n), 220) * 1.2 + bp(rng.standard_normal(n), 300, 1400) * (0.5 + 0.5 * np.sin(2 * np.pi * 1.7 * t))
    add(buf, x * adsr(n, 1.2, 0.4), start, gain)


def turbina(buf, start, stop, gain=0.05):
    n = int((stop - start) * SR)
    t = t_(n)
    x = 0.6 * np.sin(2 * np.pi * 820 * t) + 0.4 * np.sin(2 * np.pi * 1230 * t) + 0.4 * bp(rng.standard_normal(n), 2000, 5000)
    add(buf, x * (0.85 + 0.15 * np.sin(2 * np.pi * 9 * t)) * adsr(n, 0.3, 0.3), start, gain)


def raio(buf, t, gain=0.8):
    n = int(0.25 * SR)
    add(buf, hp(rng.standard_normal(n), 1500) * env(n, 0.0005, 0.06), t, gain * 0.9)
    boom(buf, t + 0.05, gain, 3.0)
    m = int(1.2 * SR)
    tm = t_(m)
    z = np.sign(np.sin(2 * np.pi * (60 + 40 * np.sin(2 * np.pi * 7 * tm)) * tm)) * bp(rng.standard_normal(m), 800, 6000)
    add(buf, z * env(m, 0.002, 0.3), t, gain * 0.12)


def trovao(buf, t, gain=0.4):
    n = int(3.5 * SR)
    tt = t_(n)
    x = lp(rng.standard_normal(n), 180) * (np.exp(-tt * 1.2) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * tt)))
    add(buf, x * np.minimum(1, tt / 0.15), t, gain)


def bonk(buf, t, gain=0.3):
    n = int(0.35 * SR)
    tt = t_(n)
    f = 520 * np.exp(-tt * 9) + 180
    add(buf, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.001, 0.12), t, gain)
    for k in range(3):
        celesta(buf, t + 0.12 + k * 0.09, [88, 91, 88][k], gain * 0.18, 0.25)


def wah(buf, t, gain=0.12):
    for k, (m, d) in enumerate([(55, 0.32), (54, 0.32), (53, 0.32), (52, 0.9)]):
        n = int(d * SR)
        tt = t_(n)
        x = saw(hz(m) * (1 + 0.01 * np.sin(2 * np.pi * 6 * tt)), n, 0.004)
        x = lp(x, 400 + 1400 * np.sin(np.pi * tt / d))
        add(buf, x * adsr(n, 0.02, 0.1), t + sum(e[1] for e in [(55, 0.32), (54, 0.32), (53, 0.32)][:k]), gain)


def batida_coracao(buf, start, stop, bpm=100, gain=0.3, acel=0.0):
    t = start
    while t < stop:
        bumbo(buf, t, gain, 0.8)
        bumbo(buf, t + 0.14, gain * 0.6, 0.8)
        b = bpm * (1 + acel * (t - start) / max(0.1, stop - start))
        t += 60 / b


def aplauso(buf, start, stop, gain=0.12):
    t = start
    while t < stop:
        m = int(0.03 * SR)
        add(buf, bp(rng.standard_normal(m), 900, 5000) * env(m, 0.0005, 0.01), t, gain * rng.uniform(0.4, 1.0))
        t += rng.uniform(0.002, 0.012)


def risadas(buf, start, stop, gain=0.05):
    t = start
    while t < stop - 0.6:
        f0 = rng.uniform(220, 420)
        for k in range(rng.integers(3, 6)):
            m = int(0.11 * SR)
            tm = t_(m)
            x = np.sin(2 * np.pi * np.cumsum(f0 * (1.05 - 0.2 * tm / 0.11)) / SR) * bp(rng.standard_normal(m), 300, 3000)
            add(buf, x * env(m, 0.01, 0.05), t + k * 0.14, gain)
        t += rng.uniform(0.15, 0.6)


def papel(buf, t, gain=0.08):
    n = int(0.4 * SR)
    add(buf, bp(rng.standard_normal(n), 2000, 8000) * env(n, 0.005, 0.12) * (0.5 + 0.5 * np.sin(2 * np.pi * 40 * t_(n))), t, gain)


def batida_carro(buf, t, gain=0.5):
    boom(buf, t, gain * 0.7, 1.4)
    for k in range(6):
        clank(buf, t + rng.uniform(0, 0.25), gain * 0.25, rng.uniform(300, 900))
    n = int(0.6 * SR)
    add(buf, hp(rng.standard_normal(n), 2500) * env(n, 0.002, 0.15), t, gain * 0.4)


def plop_lixo(buf, t, gain=0.5):
    n = int(0.5 * SR)
    tt = t_(n)
    add(buf, lp(rng.standard_normal(n), 700) * env(n, 0.002, 0.12), t, gain)
    add(buf, np.sin(2 * np.pi * (140 * np.exp(-tt * 6) + 50) * tt) * env(n, 0.002, 0.2), t, gain * 0.8)
    for k in range(5):
        clank(buf, t + 0.05 + k * 0.07, gain * 0.12, rng.uniform(500, 1200))


def espirro(buf, t, gain=0.0):
    pass  # o "Atchim!" é a própria voz da Bia


def faisca_eletrica(buf, start, dur, gain=0.06):
    t = start
    while t < start + dur:
        m = int(0.02 * SR)
        add(buf, hp(rng.standard_normal(m), 3000) * env(m, 0.0005, 0.008), t, gain)
        t += rng.uniform(0.01, 0.06)


def pop(buf, t, gain=0.1):
    n = int(0.12 * SR)
    tt = t_(n)
    add(buf, np.sin(2 * np.pi * (700 + 1500 * tt / 0.12) * tt) * env(n, 0.001, 0.04), t, gain)


# ---------- música ----------
# tema do herói (Si bemol maior): motivo de "fanfarra" curto
HEROI = [(70, 0.5), (77, 0.75), (75, 0.25), (74, 0.5), (72, 0.5), (74, 1.5)]


def metais(buf, start, nota, dur, gain=0.08):
    n = int((dur + 0.25) * SR)
    t = t_(n)
    f = hz(nota)
    x = saw(f, n, 0.003) * 0.7 + saw(f * 2, n, 0.002) * 0.25
    brilho_ = lp(x, 3200) * np.exp(-t / 0.12)
    corpo = lp(lp(x, 1100), 1500)
    add(buf, (corpo + brilho_ * 0.6) * adsr(n, 0.03, 0.2), start, gain)


def fanfarra(buf, start, gain=0.07, passo=0.36, transp=0, acordes=True):
    t = start
    for nota, d in HEROI:
        metais(buf, t, nota + transp, d * passo * 0.95, gain)
        t += d * passo
    if acordes:
        pad(buf, start, (t - start), [58 + transp, 62 + transp, 65 + transp], gain * 0.6, 1400, a=0.1, r=0.6)
    return t


def marcha(buf, start, stop, bpm=112, gain=0.12, intenso=1.0):
    b = 60 / bpm
    t = start
    k = 0
    while t < stop:
        bumbo(buf, t, gain * (1 if k % 4 == 0 else 0.6))
        if k % 2 == 1:
            caixa(buf, t, gain * 0.55 * intenso)
        chimbal(buf, t + b / 2, gain * 0.25)
        t += b
        k += 1


def baixo_linha(buf, start, stop, notas, bpm=112, gain=0.12):
    b = 60 / bpm
    t = start
    k = 0
    while t < stop:
        baixo(buf, t, notas[k % len(notas)], b * 0.9, gain)
        t += b
        k += 1


def pizz_motivo(buf, start, stop, notas, passo=0.18, gain=0.07):
    t = start
    k = 0
    while t < stop:
        pizz(buf, t, notas[k % len(notas)], gain)
        t += passo
        k += 1


def main():
    M = np.zeros(N)  # música
    S = np.zeros(N)  # efeitos
    A = np.zeros(N)  # ambiente (some no tempo parado)

    # ===== gancho na praia (0 – 6.3) =====
    mar(A, 0, 6.3, 0.07)
    gaivotas(A, 0.3, 6.0, 0.03)
    multidao(A, 0.0, 6.3, 0.035)
    pizz_motivo(M, 0.15, CONGELA[0][0], [70, 74, 77, 74, 72, 75, 79, 75], 0.2, 0.06)
    congela(S, CONGELA[0][0], 0.5)
    pad(M, CONGELA[0][0], CONGELA[0][1] - CONGELA[0][0], [70, 74, 77, 81], 0.035, 1800, a=0.3, r=0.4)
    descongela(S, CONGELA[0][1], 0.35)
    bonk(S, CONGELA[0][1] + 0.3, 0.32)

    # ===== tempestade (6.3 – 20) =====
    chuva(A, 6.3, 20.0, 0.09)
    transito(A, 6.3, 12.0, 0.03)
    drone(M, 6.3, 12.1, 34, 0.09, 300)
    trovao(S, 7.05, 0.45)
    trovao(S, 9.0, 0.25)
    passos(S, 8.35, 10.5, 0.33, 0.06)
    raio(S, W("n02", "capacete"), 0.85)
    faisca_eletrica(S, W("n02", "capacete"), 1.6, 0.06)
    tambor_grande(M, W("n02", "capacete"), 0.4)
    subida(M, 12.4, CONGELA[1][0] - 12.4, 0.08)
    congela(S, CONGELA[1][0], 0.55)
    coral(M, CONGELA[1][0] + 0.1, CONGELA[1][1] - CONGELA[1][0] - 0.1, [70, 77, 81, 86], 0.05, a=0.6, r=0.3)
    for k in range(9):
        celesta(M, CONGELA[1][0] + 0.4 + k * 0.27, [86, 89, 93, 91, 89, 86, 84, 86, 89][k], 0.035, 0.6)
    descongela(S, CONGELA[1][1], 0.3)
    respingo(S, W("n02", "caiu", 2) - 0.05)
    wah(M, W("n02", "cara") + 0.2, 0.08)

    # ===== testes e coisas pequenas (20 – 34) =====
    multidao(A, 25.0, 34.0, 0.02)
    mar(A, 25.0, 34.0, 0.04)
    marcha(M, 20.1, 34.0, 112, 0.08, 0.6)
    baixo_linha(M, 20.1, 34.0, [46, 46, 53, 53, 51, 51, 50, 53], 112, 0.08)
    pizz_motivo(M, 20.1, 25.0, [70, 74, 77, 82], 0.268, 0.05)
    fanfarra(M, 25.2, 0.06, 0.3)
    for t0, t1 in CONGELA[2:4]:
        congela(S, t0, 0.35)
        descongela(S, t1, 0.25)
    pop(S, W("n03", "lugar") + 0.6, 0.12)
    for t in (27.1, 28.65, 30.2):
        whoosh(S, t + 0.05, 0.3, 0.18)
    fanfarra(M, 31.7, 0.05, 0.28, 5, acordes=False)

    # ===== a Bia (34 – 39) =====
    for k, m in enumerate([82, 79, 77, 74, 77, 79, 81, 82, 86]):
        celesta(M, 34.2 + k * 0.5, m, 0.05, 1.0)
    pad(M, 34.1, 4.9, [58, 65, 70, 74], 0.04, 1000, a=0.6, r=0.6)

    # ===== a Ventania (39 – 47.7) =====
    transito(A, 39.0, 47.7, 0.03)
    vento(A, 39.0, 58.9, 0.09, 1.0)
    turbina(S, 39.2, 58.6, 0.035)
    drone(M, 39.0, 47.6, 33, 0.1, 380)
    for k in range(4):
        metais(M, 39.1 + k * 0.6, [45, 46, 45, 44][k], 0.55, 0.09)
    whoosh(S, 40.3, 0.7, 0.4, up=False)
    boom(S, 40.45, 0.35, 1.6)
    whoosh(S, W("n04", "soprava") + 0.3, 0.6, 0.35)
    batida_carro(S, W("n04", "soprava") + 1.9, 0.45)
    tornado(S, 43.6, 53.68, 0.07)
    marcha(M, 43.4, 47.7, 120, 0.09, 1.0)

    # ===== a corrida de sete segundos (47.7 – 55.85) =====
    congela(S, CONGELA[4][0], 0.5)
    batida_coracao(S, CONGELA[4][0] + 0.2, CONGELA[4][1], 96, 0.28, 0.6)
    for nm in ("Tres", "Quatro", "Cinco", "Seis"):
        t = W("n05", nm)
        sino(M, t, 0.05, {"Tres": 76, "Quatro": 78, "Cinco": 80, "Seis": 82}[nm])
    subida(M, 50.2, CONGELA[4][1] - 50.2, 0.12)
    descongela(S, CONGELA[4][1], 0.3)
    whoosh(S, CONGELA[4][1] + 0.4, 0.8, 0.5)
    plop_lixo(S, CONGELA[4][1] + 1.1, 0.5)
    wah(M, CONGELA[4][1] + 1.3, 0.07)
    for k in range(5):
        metais(M, 56.0 + k * 0.42, [57, 60, 63, 66, 69][k], 0.38, 0.06)
    whoosh(S, 58.2, 0.8, 0.35)

    # ===== o dia seguinte (58.9 – 76) =====
    risadas(S, 59.2, 63.0, 0.035)
    for k, m in enumerate([70, 69, 67, 65, 67, 65, 62, 62]):
        celesta(M, 59.0 + k * 0.85, m, 0.05, 1.2)
    pad(M, 59.0, 11.0, [58, 62, 65], 0.04, 800, a=1.0, r=0.6)
    pad(M, 65.0, 5.0, [55, 58, 62], 0.035, 800, a=1.0, r=0.6)
    papel(S, W("n06", "lixo") - 0.55, 0.08)
    clank(S, W("n06", "lixo") - 0.25, 0.06, 700)
    congela(S, CONGELA[5][0], 0.4)
    coral(M, CONGELA[5][0] + 0.2, CONGELA[5][1] - CONGELA[5][0], [70, 74, 77, 81], 0.05, a=0.8, r=0.4)
    pop(S, W("n06", "tempo") + 0.1, 0.08)
    descongela(S, CONGELA[5][1], 0.25)
    sino(M, 75.35, 0.08, 86)
    for k, m in enumerate([70, 74, 77, 82, 81, 77, 79, 82]):
        celesta(M, 76.1 + k * 0.48, m, 0.045, 0.9)
    pad(M, 76.0, 4.0, [58, 62, 65, 70], 0.045, 1200, a=0.5, r=0.5)

    # ===== o ataque na praia (80 – 89.3) =====
    mar(A, 80.0, CONGELA[6][0], 0.06)
    gaivotas(A, 80.0, 82.0, 0.03)
    multidao(A, 80.0, 82.8, 0.04)
    multidao(S, 82.8, CONGELA[6][0], 0.06)
    vento(A, 80.5, CONGELA[6][0], 0.14, 1.6)
    tornado(A, 81.0, CONGELA[6][0], 0.2)
    turbina(A, 80.0, CONGELA[6][0], 0.03)
    marcha(M, 80.0, 88.0, 128, 0.12, 1.2)
    baixo_linha(M, 80.0, 88.0, [43, 43, 46, 46, 41, 41, 45, 45], 128, 0.1)
    for k in range(6):
        metais(M, 80.05 + k * 0.94, [55, 58, 53, 57, 55, 58][k], 0.85, 0.08)
    subida(M, 86.5, CONGELA[6][0] - 86.5, 0.12)

    # ===== o mundo parado na praia (89.3 – 114.9) =====
    t0, t1 = CONGELA[6]
    congela(S, t0, 0.6)
    boom(S, t0, 0.3, 2.5)
    # revezando o fôlego: respiros curtinhos
    for t in (W("n08", "eu", 1) - 0.1, W("n08", "ela", 2) - 0.1):
        whoosh(S, t, 0.35, 0.12, up=False)
        whoosh(S, t + 0.18, 0.3, 0.1, up=True)
    # o tema do herói nasce devagar e cresce com a corrente de gente
    pad(M, t0 + 0.3, 5.0, [58, 62, 65], 0.04, 900, a=1.5, r=0.6)
    for k in range(4):
        celesta(M, 90.4 + k * 1.1, [70, 74, 77, 74][k], 0.04, 1.0)
    pad(M, 94.8, 2.8, [55, 58, 62, 67], 0.045, 700, a=0.5, r=0.4)
    tambor_grande(M, 94.9, 0.25)
    for t in (W("n08", "tocava"), W("n08", "acordava") + 0.15):
        sino(M, t, 0.05, 84)
        descongela(S, t - 0.05, 0.12)
    tc = 101.3
    coral(M, tc, 5.6, [58, 65, 70, 74, 77], 0.07, a=1.2, r=0.5)
    fanfarra(M, tc + 0.4, 0.05, 0.42)
    marcha(M, tc, t1 - 0.3, 100, 0.07, 0.5)
    baixo_linha(M, tc, t1 - 0.3, [46, 46, 41, 41, 43, 43, 45, 45], 100, 0.08)
    fanfarra(M, 107.0, 0.06, 0.4, 0)
    clank(S, 107.4, 0.08, 400)
    boom(S, 108.6, 0.18, 1.0)
    clank(S, W("n09", "virou"), 0.1, 520)
    clank(S, W("n09", "virou") + 0.5, 0.1, 610)
    clank(S, W("n09", "frente"), 0.12, 700)
    subida(M, 112.5, t1 - 112.5, 0.14)

    # ===== todo mundo solta o ar (114.9 – 123.8) =====
    descongela(S, t1, 0.6)
    boom(S, t1 + 0.05, 0.4, 3.0)
    whoosh(S, t1 + 0.3, 1.4, 0.4)
    coral(M, t1, 3.2, [58, 65, 70, 74, 77, 82], 0.09, a=0.05, r=1.0)
    fanfarra(M, t1 + 0.1, 0.09, 0.38, 0)
    tornado(A, t1, 118.8, 0.16)
    vento(A, 116.5, 121.0, 0.08, 0.6)
    mar(A, t1, 140.0, 0.05)
    gaivotas(A, 118.0, 138.0, 0.025)
    turbina(S, t1, 121.0, 0.06)
    whoosh(S, 119.2, 1.2, 0.4)
    whoosh(S, 120.4, 1.0, 0.3)
    respingo(S, 122.35)
    wah(M, 122.6, 0.06)
    risadas(S, 122.9, 124.2, 0.03)

    # ===== aplausos e pôr do sol (123.8 – 131.7) =====
    aplauso(S, 123.85, 128.2, 0.1)
    multidao(S, 123.85, 128.0, 0.05, alegre=True)
    fanfarra(M, 123.9, 0.07, 0.36, 0)
    fanfarra(M, 125.9, 0.06, 0.36, 5)
    coral(M, 127.9, 4.0, [58, 62, 65, 70], 0.06, a=0.6, r=0.8)
    for k, m in enumerate([77, 74, 70, 72, 74, 77, 82]):
        celesta(M, 128.0 + k * 0.55, m, 0.045, 1.2)

    # ===== o gibi (131.7 – 138.6) =====
    for k, m in enumerate([70, 74, 77, 82, 77, 79, 81, 82, 86, 84, 82]):
        celesta(M, 131.8 + k * 0.6, m, 0.05, 0.8)
    pizz_motivo(M, 131.8, 138.4, [58, 65, 62, 65], 0.6, 0.05)
    papel(S, 133.3, 0.06)
    sino(M, 134.35, 0.06, 82)

    # ===== a manhã e o espirro (138.6 – fim) =====
    passos(S, 138.7, 139.2, 0.25, 0.02)
    tk = CONGELA[7][0]
    for k, m in enumerate([82, 81, 79, 77]):
        celesta(M, 138.7 + k * 0.5, m, 0.04, 0.8)
    congela(S, tk, 0.55)
    gelo(S, tk + 0.4, FIM, 0.03)
    pad(M, tk + 0.2, FIM - tk - 0.2, [58, 62, 65, 70], 0.04, 900, a=0.8, r=0.1)
    for k, m in enumerate([70, 74, 77, 79, 77, 74, 82]):
        celesta(M, W("n13", "voce") + k * 0.62, m, 0.04, 1.0)
    sino(M, W("n13", "comenta"), 0.06, 86)
    pop(S, FIM - 0.05, 0.1)

    # véu gelado em todos os congelamentos
    for t0, t1 in CONGELA[:7]:
        gelo(S, t0 + 0.35, t1, 0.03)

    # ---------- o ambiente some no tempo parado ----------
    t = t_(N)
    g = np.ones(N)
    for t0, t1 in CONGELA:
        a, b = int(t0 * SR), int(min(TOTAL, t1) * SR)
        g[a:b] = 0
    g = lp(g, 12)
    S = S + A * g * 1.0
    # a música fica abafada durante o congelamento (como debaixo d'água)
    Mf = lp(M, 900)
    M = M * (0.55 + 0.45 * g) + Mf * (1 - g) * 0.45

    # ---------- mix (o mesmo dos filmes 1 e 2) ----------
    vz = wave.open(str(RAIZ / "public/heroi/voz.wav"))
    voz = np.frombuffer(vz.readframes(vz.getnframes()), dtype=np.int16).astype(np.float64) / 32767
    voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
    e = lp(np.abs(voz), 8)
    e = e / (e.max() + 1e-9)
    duck = lp(1 - 0.55 * np.clip(e * 6, 0, 1), 4)
    mix = M * duck * 0.85 + S * 0.48 * (1 - 0.35 * np.clip(e * 6, 0, 1))
    fim = int(FIM * SR)
    mix[fim:] *= np.exp(-(t[fim:] - FIM) / 0.05)
    mix = np.tanh(mix * 1.2) / np.tanh(1.2)
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.5
    ev = lp(np.abs(voz), 12)
    alvo = np.percentile(ev[ev > 0.01], 70)
    gv = lp(np.clip(alvo / (ev + 1e-4), 1.0, 2.2), 6)
    voz = voz * gv
    voz = voz / (np.max(np.abs(voz)) + 1e-9)
    final = mix * 0.42 + voz * 0.82
    final[fim:] *= np.exp(-(t[fim:] - FIM) / 0.05)
    final = np.tanh(final * 1.15) / np.tanh(1.15)
    final = final / np.max(np.abs(final)) * 0.93
    d = int(0.004 * SR)
    R = final.copy()
    R[d:] = 0.85 * final[d:] + 0.15 * final[:-d]
    st = np.stack([final, R], axis=1)
    out = RAIZ / "public/heroi/filme_audio.wav"
    with wave.open(str(out), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
    med = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(out), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(med[med.rindex("{") : med.rindex("}") + 1])
    tmp = out.with_suffix(".tmp.wav")
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-i", str(out), "-af",
         f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true",
         "-ar", str(SR), "-c:a", "pcm_s16le", str(tmp)],
        check=True,
    )
    tmp.replace(out)
    print("gravado", out, f"{TOTAL:.2f}s", "congelamentos:", [(round(a, 2), round(b, 2)) for a, b in CONGELA])


if __name__ == "__main__":
    _ = B
    main()
