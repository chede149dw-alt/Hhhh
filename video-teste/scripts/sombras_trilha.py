"""Trilha + efeitos sintetizados do filme "A Menina das Duas Sombras", mixados com a voz.

Uso: python3 scripts/sombras_trilha.py  ->  public/sombras/filme_audio.wav
Reaproveita os sintetizadores de scripts/bussola_trilha.py; os tempos saem de src/sombras/tempo.json.
Mix: voz em destaque, efeitos moderados, volume final -14 LUFS (como o filme 1 depois do ajuste).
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
    SR, add, lp, bp, hp, env, adsr, t_, pad, coral, celesta, pizz, baixo, bumbo, caixa, chimbal, tambor_grande,
    boom, drone, brilho, subida, whoosh, sino, multidao, viva, passos, rangido, clank, zumbido_giro,
)

RAIZ = Path(__file__).resolve().parent.parent
TEMPO = json.load(open(RAIZ / "src/sombras/tempo.json"))
TOTAL = TEMPO["total"]
N = int(TOTAL * SR)
FIM = 174.95  # corte para o preto
rng = np.random.default_rng(11)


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


# ---------- efeitos novos ----------
def passarinhos(buf, start, stop, gain=0.03):
    t = start
    while t < stop:
        n = int(0.09 * SR)
        f0 = rng.uniform(2600, 4200)
        tt = t_(n)
        x = np.sin(2 * np.pi * (f0 + 1600 * np.sin(tt * 60)) * tt) * env(n, 0.003, 0.05)
        add(buf, x, t, gain)
        t += rng.uniform(0.08, 0.5)


def grilos(buf, start, stop, gain=0.012):
    t = start
    while t < stop:
        for k in range(3):
            n = int(0.018 * SR)
            add(buf, np.sin(2 * np.pi * 4300 * t_(n)) * env(n, 0.001, 0.008), t + k * 0.03, gain)
        t += rng.uniform(0.3, 0.9)


def coruja(buf, start, gain=0.08):
    for k, d in enumerate([0.0, 0.45, 0.7]):
        n = int(0.35 * SR)
        tt = t_(n)
        f = 380 - 40 * tt / 0.35
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * adsr(n, 0.05, 0.2)
        add(buf, lp(x, 1200), start + d, gain * (1 if k else 0.8))


def vidro(buf, start, gain=0.08, f=None):
    f = f or rng.uniform(2600, 3600)
    n = int(0.4 * SR)
    tt = t_(n)
    x = (np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2.76 * tt)) * np.exp(-tt * 14)
    add(buf, x, start, gain)


def batida_vidro(buf, start, stop, gain=0.05):
    t = start
    while t < stop:
        vidro(buf, t, gain, rng.uniform(1800, 2400))
        add(buf, hp(rng.standard_normal(int(0.01 * SR)), 2000) * env(int(0.01 * SR), 0.0005, 0.005), t, gain * 0.6)
        t += rng.uniform(0.12, 0.3)


def veneziana(buf, start, gain=0.25):
    clank(buf, start, gain * 0.6, 180)
    n = int(0.12 * SR)
    add(buf, lp(rng.standard_normal(n), 1500) * env(n, 0.001, 0.05), start, gain)


def giz(buf, start, dur, gain=0.05):
    n = int(dur * SR)
    x = bp(rng.standard_normal(n), 1800, 5000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t_(n)))) * adsr(n, 0.02, 0.05)
    add(buf, x, start, gain)


def pop_guarda_chuva(buf, start, gain=0.35):
    n = int(0.25 * SR)
    add(buf, lp(rng.standard_normal(n), 900) * env(n, 0.002, 0.07), start, gain)
    n2 = int(0.5 * SR)
    tt = t_(n2)
    f = 300 + 200 * np.exp(-tt * 10) * np.sin(2 * np.pi * 14 * tt)
    add(buf, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 6), start + 0.02, gain * 0.25)


def estalos(buf, start, stop, gain=0.05, dens=25):
    t = start
    while t < stop:
        n = int(0.004 * SR)
        add(buf, hp(rng.standard_normal(n), 3000), t, gain * rng.uniform(0.4, 1))
        t += rng.exponential(1 / dens)


def estilhaco(buf, start, gain=0.4):
    n = int(1.4 * SR)
    add(buf, hp(rng.standard_normal(n), 2500) * np.exp(-t_(n) * 4), start, gain)
    for k in range(30):
        vidro(buf, start + rng.uniform(0, 0.9), gain * 0.25)


def sussurros(buf, start, stop, gain=0.04):
    n = int((stop - start) * SR)
    tt = t_(n)
    x = bp(rng.standard_normal(n), 900, 3200) * (0.4 + 0.6 * np.abs(np.sin(2 * np.pi * 3.3 * tt) * np.sin(2 * np.pi * 1.7 * tt + 1)))
    add(buf, x * adsr(n, 0.4, 0.5), start, gain)


def coracao(buf, start, stop, bpm=80, gain=0.25):
    t = start
    p = 60 / bpm
    while t < stop:
        bumbo(buf, t, gain, 0.7)
        bumbo(buf, t + 0.22, gain * 0.6, 0.7)
        t += p


def rodas(buf, start, stop, gain=0.08):
    n = int((stop - start) * SR)
    tt = t_(n)
    x = lp(rng.standard_normal(n), 220) * (0.6 + 0.4 * np.sin(2 * np.pi * 7 * tt))
    add(buf, x * adsr(n, 0.3, 0.2) * np.linspace(0.4, 1.4, n), start, gain)
    t = start
    while t < stop:
        clank(buf, t, gain * 0.5, rng.uniform(150, 260))
        t += rng.uniform(0.12, 0.3)


def zumbido(buf, start, stop, gain=0.03, f=100):
    n = int((stop - start) * SR)
    tt = t_(n)
    x = np.sin(2 * np.pi * f * tt) + 0.5 * np.sin(2 * np.pi * f * 2 * tt) + 0.25 * np.sin(2 * np.pi * f * 3 * tt)
    add(buf, x * adsr(n, 0.3, 0.3), start, gain)


def sugada(buf, start, gain=0.12):
    # whoosh ao contrário (sobe e corta)
    n = int(0.7 * SR)
    tt = t_(n) / 0.7
    x = lp(rng.standard_normal(n), 300 + 3000 * tt**2) * tt**2
    add(buf, x, start, gain)


# ---------- tema do passarinho (caixinha de música, Sol maior) ----------
TEMA2 = [(71, 0.5), (74, 0.5), (76, 1.0), (74, 0.5), (71, 0.5), (69, 1.0), (67, 0.5), (71, 1.5)]


def tema(buf, start, gain=0.08, passo=0.4, transp=0):
    t = start
    for nota, d in TEMA2:
        celesta(buf, t, nota + transp, gain, 1.6)
        t += d * passo
    return t


def main():
    M = np.zeros(N)
    S = np.zeros(N)

    # ===== GANCHO: quarto de manhã (0 – 7.95) =====
    pad(M, 0.0, 3.2, [60, 64, 67, 71], 0.09, 900, a=0.8)
    passarinhos(S, 0.2, 2.6, 0.025)
    t = 0.6
    for nota in [72, 76, 79, 83]:
        celesta(M, t, nota, 0.04, 1.2)
        t += 0.4
    # "duas sombras": o calor some
    boom(M, W("n01", "duas") - 0.05, 0.4, 2.2)
    pad(M, W("n01", "duas"), 5.0, [57, 60, 63, 66], 0.09, 600, a=0.3)
    for k, nota in enumerate([84, 83, 79, 78]):
        celesta(M, W("n01", "uma") + k * 0.5, nota, 0.035, 1.4)
    celesta(M, W("n01", "pequena") + 0.15, 66, 0.06, 2.5)
    celesta(M, W("n01", "pequena") + 0.15, 72, 0.04, 2.5)
    # segurou a mão: acorde suspenso + brilho
    brilho(M, W("n01", "segurava"), W("n01", "mao") + 0.6, 0.025)
    sino(S, W("n01", "mao") - 0.02, 0.1, 86)

    # ===== Praça dourada: o Acendedor (7.95 – 13.2) =====
    whoosh(S, 7.95, 0.5, 0.18)
    drone(M, 7.95, 13.3, 38, 0.1, 350)
    pad(M, 8.0, 5.2, [50, 53, 56, 61], 0.07, 500, a=0.6)
    tambor_grande(M, W("n01", "apagou"), 0.3)
    coral(M, 10.3, 2.9, [62, 65, 68], 0.04)
    multidao(S, 8.0, 13.2, 0.03)

    # ===== mãe fecha as janelas (13.2 – 15.55) =====
    pad(M, 13.25, 2.4, [53, 57, 60, 64], 0.07, 800)
    celesta(M, 13.5, 76, 0.04, 1.6)
    celesta(M, 14.1, 74, 0.04, 1.6)
    for k in range(4):
        veneziana(S, 13.75 + k * 0.42, 0.22)

    # ===== montagem: guarda-chuva (15.55 – 19.05) =====
    p = 60 / 128 / 2
    t = 15.55
    mel = [67, 71, 74, 71, 72, 71, 69, 67, 66, 69, 74, 69, 67, 71, 74, 79]
    i = 0
    while t < 19.0:
        pizz(M, t, mel[i % len(mel)], 0.065)
        if i % 2 == 0:
            baixo(M, t, [43, 43, 48, 50][(i // 4) % 4], 0.25, 0.14)
            bumbo(M, t, 0.1)
        else:
            chimbal(M, t, 0.035)
        t += p
        i += 1
    pop_guarda_chuva(S, 15.6, 0.18)
    multidao(S, 15.55, 19.05, 0.05)
    passos(S, 15.6, 18.9, 0.22, 0.04)
    whoosh(S, 18.2, 0.3, 0.15)
    celesta(M, 18.45, 84, 0.05, 0.3)  # chifrinho!
    celesta(M, 18.6, 88, 0.05, 0.3)

    # ===== regras da vila (19.05 – 31.4) =====
    whoosh(S, 19.05, 0.9, 0.2)
    pad(M, 19.1, 5.0, [55, 59, 62, 66], 0.1, 1000, a=0.6)
    coral(M, 19.4, 4.4, [67, 71, 74], 0.05)
    brilho(M, 20.1, 23.9, 0.02)
    # a Noite: ostinato menor
    drone(M, 24.0, 31.3, 36, 0.1, 300)
    t = 24.05
    k = 0
    while t < 29.0:
        pizz(M, t, [57, 60, 64, 60][k % 4] - 12, 0.05)
        t += 0.33
        k += 1
    add(S, bp(rng.standard_normal(int(5 * SR)), 300, 1200) * 0.5, 24.2, 0.04)  # vento
    coral(M, W("n02", "apagado"), 3.0, [56, 59, 62], 0.05)
    boom(M, W("n02", "farol"), 0.55, 2.6)
    tambor_grande(M, W("n02", "sempre"), 0.35)

    # ===== lembrança: passarinho de sombra (31.4 – 36.5) =====
    pad(M, 31.4, 5.2, [55, 59, 62, 67], 0.05, 800, a=1.0, r=1.5)
    tema(M, 31.6, 0.075)
    for k in range(6):
        n = int(0.08 * SR)
        add(S, lp(rng.standard_normal(n), 700) * env(n, 0.005, 0.05), 31.9 + k * 0.45, 0.06)  # asinhas
    celesta(M, W("n02", "quem") + 0.1, 70, 0.05, 2.0)

    # ===== noite (36.5 – 46.1) =====
    drone(M, 36.5, 46.2, 34, 0.11, 280)
    grilos(S, 36.5, 46.0)
    for c in (37.3, 40.4, 43.6):
        whoosh(S, c, 1.4, 0.08)  # facho passando
    coral(M, 39.2, 2.8, [49, 52, 55], 0.05)
    tambor_grande(M, W("a2", "fica") - 0.05, 0.3)
    # sombra de muitas cabeças
    sussurros(S, 42.1, 46.0, 0.05)
    pad(M, 42.1, 4.0, [37, 40, 43, 46], 0.1, 400, a=0.3)
    boom(M, W("n04", "cabeca") - 0.05, 0.5, 2.4)
    celesta(M, W("n04", "demais", 2), 61, 0.05, 2.0)

    # ===== a carroça (46.1 – 52.85) =====
    rodas(S, 46.1, 50.5, 0.08)
    t = 46.2
    while t < 49.5:
        pizz(M, t, 62 + int((t - 46.2) * 6) % 12, 0.05)
        t += 0.14
    subida(M, 47.0, 2.4, 0.07)
    for k in range(3):
        bumbo(S, 47.6 + k * 0.5, 0.25)  # abóboras quicando
    whoosh(S, W("n04", "puxou") - 0.1, 0.45, 0.4)
    boom(M, W("n04", "puxou"), 0.5, 1.6)
    add(S, lp(rng.standard_normal(int(0.5 * SR)), 600) * env(int(0.5 * SR), 0.002, 0.15), 51.75, 0.45)  # caco cai
    celesta(M, 51.9, 79, 0.05, 0.2)
    celesta(M, 52.0, 74, 0.05, 0.3)

    # ===== o desenho no muro (52.85 – 63.35) =====
    pad(M, 52.9, 6.0, [50, 54, 57, 62], 0.07, 700, a=1.0)
    for k in range(8):
        giz(S, 53.1 + k * 0.36, 0.3, 0.045)
    for k, pal in enumerate(["pai", "mae", "eu"]):
        celesta(M, W("n04", pal), [74, 76, 79][k], 0.05, 1.4)
    celesta(M, W("n04", "menino"), 83, 0.065, 2.5)
    celesta(M, W("n04", "menino") + 0.05, 71, 0.05, 2.5)
    # "a gente sempre foi três"
    boom(M, W("n04", "tres") - 0.05, 0.55, 2.6)
    pad(M, W("n04", "tres"), 2.0, [47, 50, 53, 56], 0.1, 500, a=0.2)
    subida(M, W("n04", "apontou") - 0.4, 1.4, 0.07)
    coral(M, W("n04", "farol") - 0.1, 2.4, [62, 66, 69], 0.06)

    # ===== fuga (63.35 – 76.25) =====
    drone(M, 63.35, 76.3, 36, 0.09, 300)
    grilos(S, 63.4, 76.0)
    t = 63.5
    while t < 66.4:
        pizz(M, t, [55, 58, 62, 58][int((t - 63.5) / 0.3) % 4], 0.05)
        t += 0.3
    passos(S, 63.6, 66.4, 0.3, 0.03)
    pop_guarda_chuva(S, 66.5, 0.4)
    celesta(M, 66.55, 88, 0.05, 0.3)
    # o Acendedor aparece
    boom(M, 67.55, 0.6, 2.4)
    tambor_grande(M, 67.6, 0.35)
    pad(M, 67.5, 5.0, [38, 41, 44, 49], 0.1, 400, a=0.2)
    sussurros(S, 69.3, 72.5, 0.03)
    # sombrinha batendo no vidro
    batida_vidro(S, 72.7, 75.4, 0.06)
    celesta(M, W("n06", "presa"), 61, 0.05, 2.0)
    whoosh(S, 75.6, 0.4, 0.35)
    whoosh(S, 75.9, 0.4, 0.3)

    # ===== floresta (76.25 – 94.95) =====
    drone(M, 76.25, 95.0, 33, 0.11, 260)
    grilos(S, 76.3, 94.9, 0.008)
    coruja(S, 77.2, 0.07)
    passos(S, 76.4, 84.0, 0.45, 0.035, True)
    coracao(M, 78.2, 84.8, 70, 0.14)
    for k, pal in enumerate(["uma", "dez", "cem"]):
        t0 = W("n06", pal)
        for j in range(1 + k * 3):
            celesta(M, t0 + j * 0.03, [79, 83, 86, 91, 95, 98, 88, 84, 81, 76][j % 10], 0.03 + 0.01 * k, 2.0)
    pad(M, 84.8, 5.0, [45, 48, 52, 55], 0.09, 600, a=0.8)
    # fila: passos arrastados e vidros tilintando
    t = 84.9
    while t < 92.0:
        bumbo(S, t, 0.06, 0.6)
        if rng.random() < 0.6:
            vidro(S, t + 0.1, 0.025)
        t += 0.55
    sussurros(S, 88.4, 89.5, 0.03)
    # "é a minha avó!"
    pad(M, 90.9, 3.0, [52, 55, 59, 62], 0.1, 700, a=0.4)
    celesta(M, 91.5, 76, 0.06, 2.0)
    celesta(M, W("n07", "selo"), 61, 0.05, 2.0)
    boom(M, W("n07", "acendedor"), 0.45, 2.2)

    # ===== o Farol (94.95 – 110.7) =====
    zumbido(S, 94.95, 110.8, 0.03, 60)
    estalos(S, 94.95, 99.0, 0.03, 12)
    for k in range(6):
        sugada(S, 95.3 + k * 0.65, 0.12)
    pad(M, 95.0, 4.0, [40, 47, 52, 55], 0.12, 500, a=0.5)
    coral(M, 95.6, 3.4, [64, 67, 71], 0.05)
    # fios: zumbido elétrico subindo
    zumbido(S, 98.95, 102.2, 0.04, 120)
    subida(M, 99.0, 3.0, 0.05)
    # "a Noite nunca existiu"
    boom(M, W("n07", "noite") - 0.05, 0.6, 3.0)
    pad(M, W("n07", "existiu"), 3.2, [36, 43, 48, 51], 0.12, 400, a=0.2)
    whoosh(S, 102.6, 1.2, 0.1)
    # manivela rangendo
    t = 105.8
    while t < 110.6:
        rangido(S, t, 0.5, 0.06)
        t += 0.65
    celesta(M, W("n07", "menino"), 67, 0.05, 2.0)
    celesta(M, W("n07", "pequena") + 0.1, 71, 0.06, 2.5)

    # ===== clímax (110.7 – 128.8) =====
    coracao(M, 110.7, 118.2, 96, 0.16)
    subida(M, 110.8, 2.4, 0.06)
    whoosh(S, 111.3, 0.5, 0.15)
    tambor_grande(M, W("n07", "mao", 2) - 0.1, 0.4)
    boom(M, W("n07", "pegou"), 0.5, 2.0)
    pad(M, 113.3, 4.9, [37, 40, 43, 46], 0.11, 400, a=0.2)
    sussurros(S, 115.0, 118.2, 0.05)
    # guarda-chuva na cara
    pop_guarda_chuva(S, W("n08", "abriu") + 0.05, 0.45)
    whoosh(S, W("n08", "cara") + 0.1, 0.6, 0.3)  # cartola voando
    celesta(M, W("n08", "dele") + 0.1, 86, 0.05, 0.3)
    # o passarinho: tema claro
    pad(M, 121.0, 7.8, [55, 59, 62, 67], 0.07, 1000, a=1.2)
    tema(M, W("n08", "passarinho") - 0.1, 0.09)
    coral(M, 124.9, 3.0, [67, 71, 74], 0.05)
    subida(M, 126.3, 1.4, 0.08)
    boom(M, W("n09", "juca") - 0.03, 0.55, 2.4)
    brilho(M, W("n09", "juca"), 129.5, 0.035)

    # ===== cor volta, lente, lâmpada estoura (128.8 – 141) =====
    pad(M, 128.8, 3.8, [55, 59, 62, 66, 71], 0.1, 1400, a=0.6)
    for k in range(10):
        celesta(M, W("n10", "irmao") + k * 0.12, [67, 71, 74, 79, 83, 86, 91, 86, 83, 79][k], 0.035, 1.0)
    rangido(S, 132.6, 1.6, 0.12)
    estalos(S, W("n10", "engasgou") - 0.2, W("n10", "estourou"), 0.06, 40)
    subida(M, 134.3, 1.6, 0.1)
    TE = W("n10", "estourou")
    boom(M, TE, 1.0, 3.0)
    estilhaco(S, TE, 0.4)
    for k in range(14):
        whoosh(S, 136.7 + k * 0.16, 0.5, 0.07)
    coral(M, 136.7, 4.0, [62, 66, 69, 74], 0.07)
    for k in range(8):
        whoosh(S, 139.0 + k * 0.22, 0.4, 0.06)

    # ===== a cura (141 – 160.35) =====
    pad(M, 141.0, 6.5, [55, 59, 62, 67], 0.1, 1500, a=1.0)
    coral(M, 141.2, 6.0, [67, 71, 74, 79], 0.06)
    tema(M, 141.6, 0.085, 0.5)
    for k in range(16):
        whoosh(S, 141.5 + k * 0.28, 0.6, 0.05)
    viva(S, 146.0, 0.3)
    multidao(S, 145.8, 149.3, 0.08)
    viva(S, 147.6, 0.22)
    # Acendedor cinza: solidão
    pad(M, 149.4, 4.3, [45, 48, 52], 0.06, 500, a=0.8)
    for k, nota in enumerate([64, 62, 60, 57]):
        celesta(M, 149.6 + k * 0.9, nota, 0.04, 1.8)
    # mãe na porta, abraço
    pad(M, 153.7, 6.6, [55, 59, 62, 66], 0.09, 1100, a=1.0)
    clank(S, 153.85, 0.08, 160)  # porta
    tema(M, 155.0, 0.08, 0.48)
    coral(M, 156.9, 3.4, [67, 71, 74], 0.06)

    # ===== gancho final: cozinha (160.35 – 169.6) =====
    pad(M, 160.4, 5.9, [52, 55, 59, 64], 0.06, 700, a=1.0)
    estalos(S, 160.4, 169.5, 0.012, 6)  # vela
    for k, pal in enumerate(["pai", "mae", "eu", "juca"]):
        celesta(M, W("n12", pal), [76, 74, 72, 71][k], 0.045, 1.2)
    # "e mais uma"
    q = W("n12", "mais")
    boom(M, q - 0.05, 0.6, 2.8)
    pad(M, q, 3.3, [40, 41, 46, 47], 0.1, 400, a=0.15)
    sussurros(S, q, q + 3.0, 0.04)
    tambor_grande(M, W("n12", "atras"), 0.3)

    # ===== pergunta pro público (169.6 – fim) =====
    pad(M, 169.6, 5.3, [52, 55, 59, 62], 0.06, 700, a=0.6, r=0.3)
    tema(M, 169.9, 0.06, 0.55, -1)

    # ---------- mix (mesmo do filme 1 depois do ajuste de volume) ----------
    vz = wave.open(str(RAIZ / "public/sombras/voz.wav"))
    voz = np.frombuffer(vz.readframes(vz.getnframes()), dtype=np.int16).astype(np.float64) / 32767
    voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
    e = lp(np.abs(voz), 8)
    e = e / (e.max() + 1e-9)
    duck = lp(1 - 0.55 * np.clip(e * 6, 0, 1), 4)
    t = t_(N)
    mix = M * duck * 0.85 + S * 0.48 * (1 - 0.35 * np.clip(e * 6, 0, 1))
    fim = int(FIM * SR)
    mix[fim:] *= np.exp(-(t[fim:] - FIM) / 0.05)
    mix = np.tanh(mix * 1.2) / np.tanh(1.2)
    mix = mix / (np.max(np.abs(mix)) + 1e-9) * 0.5
    ev = lp(np.abs(voz), 12)
    alvo = np.percentile(ev[ev > 0.01], 70)
    g = lp(np.clip(alvo / (ev + 1e-4), 1.0, 2.2), 6)
    voz = voz * g
    voz = voz / (np.max(np.abs(voz)) + 1e-9)
    final = mix * 0.42 + voz * 0.82
    final[fim:] *= np.exp(-(t[fim:] - FIM) / 0.05)
    final = np.tanh(final * 1.15) / np.tanh(1.15)
    final = final / np.max(np.abs(final)) * 0.93
    d = int(0.004 * SR)
    R = final.copy()
    R[d:] = 0.85 * final[d:] + 0.15 * final[:-d]
    st = np.stack([final, R], axis=1)
    out = RAIZ / "public/sombras/filme_audio.wav"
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
    print("gravado", out, f"{TOTAL:.2f}s")


if __name__ == "__main__":
    _ = B
    main()
