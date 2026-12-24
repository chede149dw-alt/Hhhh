"""Trilha de suspense + efeitos sintetizados do filme 5 "A Chamada", mixados com a voz.

Uso: python3 scripts/chamada_trilha.py  ->  public/chamada/filme_audio.wav
Caixinha de música em lá menor (tema da chamada), tique de relógio, giz, arrasto de cadeira, lousa rachando,
apagador de feltro e a explosão colorida. Tempos de src/chamada/tempo.json.
"""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bussola_trilha import (  # noqa: E402
    SR, add, lp, bp, hp, env, adsr, t_, pad, coral, celesta, pizz, tambor_grande, boom, drone, brilho, subida, whoosh, sino,
    multidao, viva, passos, clank,
)
from heroi_trilha import bonk, wah, batida_coracao, faisca_eletrica, pop, marcha, baixo_linha, pizz_motivo, risadas  # noqa: E402
from ovo_trilha import estalo, vidro, ronco, sugada, golpe, tema, norm  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
TEMPO = json.load(open(RAIZ / "src/chamada/tempo.json"))
TOTAL = TEMPO["total"]
N = int(TOTAL * SR)
rng = np.random.default_rng(52)


def W(clip, palavra, n=1):
    k = 0
    for p in TEMPO["palavras"]:
        if p["c"] == clip and norm(p["w"]) == norm(palavra):
            k += 1
            if k == n:
                return p["t"]
    raise KeyError((clip, palavra, n))


FIM = TOTAL - 0.12


def tique(buf, start, stop, passo=0.5, gain=0.06):
    """relógio de parede"""
    t, k = start, 0
    while t < stop:
        n = int(0.05 * SR)
        x = bp(rng.standard_normal(n), 1800 if k % 2 else 2500, 5200) * np.exp(-t_(n) / 0.006)
        add(buf, x, t, gain * 3)
        t += passo
        k += 1


def risca(buf, start, dur, gain=0.12, passo=0.11):
    """giz escrevendo na lousa: traços curtos com toque seco no começo"""
    t = start
    while t < start + dur:
        d = passo * (0.6 + rng.random() * 0.6)
        n = int(d * SR)
        f = 2300 + rng.random() * 1600
        x = bp(rng.standard_normal(n), f * 0.7, f * 1.5) * adsr(n, 0.008, 0.03)
        m = int(0.012 * SR)
        x[:m] += lp(rng.standard_normal(m), 1500) * np.exp(-np.arange(m) / 120) * 2.5
        add(buf, x, t, gain)
        t += d + 0.03


def arrasto(buf, start, dur, gain=0.3):
    """pé de carteira arrastando no taco: prende e solta"""
    n = int(dur * SR)
    tt = t_(n)
    f = 95 + 60 * np.sin(2 * np.pi * 1.3 * tt) + 25 * np.sin(2 * np.pi * 7 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(3 * np.sin(ph)) * 0.5 + bp(rng.standard_normal(n), 300, 1400) * (0.5 + 0.5 * np.sin(ph)) * 1.2
    x += 0.35 * np.sin(2 * np.pi * np.cumsum(620 + 130 * np.sin(2 * np.pi * 2.1 * tt)) / SR) * (0.5 + 0.5 * np.sin(ph))
    add(buf, x * adsr(n, 0.05, 0.12), start, gain)


def lampada(buf, t, gain=0.3):
    """lâmpada fluorescente morrendo: clique + queda do zumbido"""
    clank(buf, t, gain * 0.5, 140)
    n = int(0.4 * SR)
    tt = t_(n)
    add(buf, np.tanh(2 * np.sin(2 * np.pi * np.cumsum(120 * np.exp(-tt * 3)) / SR)) * np.exp(-tt / 0.15), t, gain * 0.5)
    tambor_grande(buf, t, gain * 0.7)


def esfrega(buf, start, dur, vezes, gain=0.3):
    """apagador de feltro passando"""
    for k in range(vezes):
        d = dur / vezes
        n = int(d * SR)
        u = np.linspace(0, 1, n)
        add(buf, bp(rng.standard_normal(n), 350, 2600) * np.sin(np.pi * u) ** 0.7, start + k * d, gain * 1.4)
    boom(buf, start, gain * 0.35, 0.8)


def desfaz(buf, t, dur=0.6, gain=0.2):
    """alguém virando pó: sopro que se apaga + poeira caindo"""
    n = int(dur * SR)
    tt = t_(n)
    add(buf, hp(rng.standard_normal(n), 2600) * np.exp(-tt / (dur * 0.35)) * np.minimum(1, tt / 0.03), t, gain)
    f = 700 * np.exp(-tt * 2.2) + 120
    add(buf, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt / (dur * 0.3)), t, gain * 0.7)


def refaz(buf, t, gain=0.12):
    """o contrário: pó voltando a ser gente"""
    n = int(0.5 * SR)
    u = np.linspace(0, 1, n)
    add(buf, hp(rng.standard_normal(n), 2400) * u ** 3, t, gain)
    for k, m in enumerate([72, 76, 79, 84]):
        celesta(buf, t + 0.4 + k * 0.05, m, gain * 0.6, 0.6)


def pagina(buf, t, gain=0.25):
    n = int(0.45 * SR)
    u = np.linspace(0, 1, n)
    add(buf, hp(rng.standard_normal(n), 1800) * np.sin(np.pi * u) ** 2 * (1 + 0.6 * np.sin(u * 60)), t, gain)
    pop(buf, t + 0.42, gain * 0.5)


def urro(buf, t, dur, gain=0.35):
    """rugido do Apagador: grave rasgado + giz arranhando a lousa por cima"""
    n = int(dur * SR)
    tt = t_(n)
    f = 62 + 22 * np.sin(np.pi * tt / dur) + 9 * np.sin(2 * np.pi * 23 * tt)
    x = np.tanh(5 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.8 + lp(rng.standard_normal(n), 500) * 1.4
    g = 2100 + 500 * np.sin(2 * np.pi * 3.1 * tt) + 160 * np.sin(2 * np.pi * 31 * tt)
    x += 0.10 * np.sin(2 * np.pi * np.cumsum(g) / SR)
    add(buf, x * adsr(n, 0.06, dur * 0.4), t, gain)


def explosao(buf, t, gain=0.9):
    golpe(buf, t, gain)
    n = int(3.0 * SR)
    tt = t_(n)
    add(buf, lp(rng.standard_normal(n), 1400) * np.exp(-tt / 0.6), t, gain * 0.6)
    add(buf, hp(rng.standard_normal(n), 3500) * np.exp(-tt / 1.1) * np.minimum(1, tt / 0.1), t + 0.1, gain * 0.14)


# tema da chamada (caixinha de música, lá menor): lá dó mi ré | dó si lá . | lá dó mi fá | mi . .
TEMA = [(69, 1), (72, 1), (76, 1), (74, 1), (72, 1), (71, 1), (69, 2), (69, 1), (72, 1), (76, 1), (77, 1), (76, 3)]
# o mesmo tema em lá maior, para a vitória
TEMA_V = [(69, 1), (73, 1), (76, 1), (78, 1), (76, 1), (74, 1), (73, 2), (69, 1), (73, 1), (76, 1), (81, 3)]


def cortes():
    s = open(RAIZ / "src/chamada/planos5.tsx").read()
    return sorted(104.45 if a == "T.fim" else float(a) for a in re.findall(r"^  plano\(([\d.]+|T\.fim),", s, re.M))


def main():
    M = np.zeros(N)
    S = np.zeros(N)
    # ======= gancho (0 – 6.2): caixinha de música e relógio =======
    golpe(S, 0.02, 0.35)
    tema(M, 0.1, TEMA, 0.3, 0.06)
    drone(M, 0.0, 6.3, 33, 0.07, 260)
    tique(S, 0.4, 6.2, 0.5, 0.05)
    whoosh(S, 3.3, 0.35, 0.22)
    golpe(S, 3.98, 0.3)
    sino(M, 5.25, 0.05, 57)
    # ======= a regra (6.2 – 16.3) =======
    golpe(S, 6.2, 0.35)
    tique(S, 6.7, 16.3, 0.5, 0.04)
    pad(M, 6.2, 10.2, [57, 60, 64], 0.045, 700, a=0.6, r=0.6)
    pizz_motivo(M, 7.0, 16.2, [57, 60, 64, 60, 56, 59, 64, 59], 0.25, 0.05)
    baixo_linha(M, 7.0, 13.0, [33, 33, 32, 32], 120, 0.07)
    pop(S, 8.6, 0.2)
    for k in range(8):
        pop(S, W("n02", "ninguém") + k * 0.035, 0.1)
    golpe(S, 11.9, 0.25)
    coral(M, 11.8, 1.6, [57, 60, 63], 0.045, a=0.4, r=0.6)
    for k, m in enumerate([72, 71, 69, 64]):
        celesta(M, 14.7 + k * 0.3, m, 0.05, 0.9)  # canção de ninar do sono
    bonk(S, 15.98, 0.4)
    # ======= PRESENTE (16.4 – 19.6) =======
    tique(S, 16.4, 18.2, 0.5, 0.05)
    n = int(0.75 * SR)
    add(S, np.sin(2 * np.pi * np.cumsum(420 - 160 * t_(n)) / SR) * env(n, 0.1, 0.4), 17.5, 0.04)
    subida(S, 17.45, 0.85, 0.1)
    golpe(S, W("t1", "Presente"), 0.6)
    whoosh(S, 19.0, 0.4, 0.2, up=False)
    # ======= o giz, a carteira (19.6 – 28.2): quase sem música =======
    for k in range(4):
        clank(S, 19.95 + [0, 0.13, 0.2, 0.25][k], 0.13 / (k + 1), 900)
    estalo(S, 19.95, 0.4)
    drone(M, 20.5, 28.3, 32, 0.1, 230)
    batida_coracao(S, 20.6, 24.7, 66, 0.24, acel=0.3)
    arrasto(S, W("n03", "arrastou") - 0.15, 0.85, 0.34)
    coral(M, 24.9, 1.6, [56, 57, 62], 0.05, a=0.5, r=0.6)
    batida_coracao(S, 26.2, 28.2, 88, 0.22, acel=0.6)
    subida(M, 26.4, 1.85, 0.08)
    # ======= a luz apaga (28.2 – 39.8) =======
    for i in range(4):
        lampada(S, 28.28 + i * 0.2, 0.55)
    faisca_eletrica(S, 29.44, 0.5, 0.09)
    golpe(S, W("n04", "menino"), 0.4)
    coral(M, 29.5, 5.9, [57, 60, 63, 68], 0.045, a=1.2, r=0.8)
    drone(M, 29.4, 39.9, 33, 0.09, 260)
    tema(M, 31.9, TEMA[:7], 0.42, 0.045)
    brilho(S, 33.1, 34.0, 0.03)
    n = int(0.9 * SR)
    add(S, hp(rng.standard_normal(n), 4000) * adsr(n, 0.2, 0.3), 34.1, 0.05)
    pad(M, 35.5, 4.4, [57, 60, 64, 69], 0.045, 650, a=0.8, r=0.5)
    tema(M, 35.8, TEMA, 0.36, 0.04)
    risca(S, 36.75, 1.1, 0.06, 0.2)
    # ======= o quadro vira boca (39.8 – 50.4) =======
    ronco(S, 40.1, 47.5, 0.3)
    drone(M, 39.9, 60.3, 29, 0.12, 280)
    clank(S, 41.0, 0.08, 700)
    for k in range(9):
        estalo(S, W("n05", "Rachou") + k * 0.1, 0.34)
    vidro(S, W("n05", "virou"), 0.3)
    golpe(S, W("n05", "virou"), 0.55)
    sugada(S, 42.8, 1.2, 0.16)
    multidao(S, 43.6, 45.0, 0.12)
    tambor_grande(S, W("n05", "dentro") - 0.15, 0.6)
    tambor_grande(S, W("n05", "dentro") + 0.08, 0.6)
    subida(M, 43.7, 1.5, 0.14)
    golpe(S, W("n05", "Apagador"), 0.9)
    urro(S, W("n05", "Apagador"), 1.7, 0.34)
    coral(M, 45.2, 5.2, [45, 52, 57, 60, 63], 0.075, a=0.2, r=0.7)
    marcha(M, 46.1, 50.4, 104, 0.09, 0.9)
    baixo_linha(M, 46.1, 50.4, [33, 33, 32, 34], 104, 0.1)
    for k in range(9):
        clank(S, W("n05", "dente") + k * 0.05, 0.05, 1100)
    golpe(S, W("n05", "mão"), 0.35)
    whoosh(S, 49.7, 0.35, 0.3)
    # ======= a fileira some (50.4 – 56) =======
    batida_coracao(S, 50.4, 51.6, 96, 0.25, acel=0.5)
    whoosh(S, 50.6, 0.9, 0.3)
    esfrega(S, 51.45, 1.2, 3, 0.34)
    for t0 in [51.95, 52.2, 52.42]:
        desfaz(S, t0, 0.7, 0.22)
    for t0 in [53.12, 53.74, 54.42]:
        golpe(S, t0, 0.35)
        desfaz(S, t0 + 0.02, 0.6, 0.26)
    tema(M, 54.9, TEMA[:4], 0.36, 0.04)
    # ======= FALTA UM ALUNO (56 – 60.3) =======
    batida_coracao(S, 56.0, 60.2, 60, 0.26, acel=0.4)
    for w in ["Falta...", "um...", "aluno."]:
        golpe(S, W("m1", w) - 0.03, 0.4)
    coral(M, 56.2, 4.0, [44, 51, 56, 59], 0.05, a=0.8, r=0.5)
    # ======= fuga e a ideia (60.3 – 66.7) =======
    urro(S, 60.4, 1.0, 0.2)
    marcha(M, 60.4, 62.9, 138, 0.09, 1.0)
    baixo_linha(M, 60.4, 62.9, [33, 36, 38, 32], 138, 0.1)
    multidao(S, 61.95, 63.3, 0.18)
    passos(S, 62.0, 63.6, 0.09, 0.09)
    passos(S, 62.05, 63.5, 0.11, 0.08)
    batida_coracao(S, 63.0, 64.1, 72, 0.3)
    pad(M, 63.0, 2.2, [57, 60, 64], 0.05, 900, a=0.2, r=0.3)
    sino(S, 64.12, 0.1, 81)
    subida(M, 64.1, 1.3, 0.13)
    passos(S, 65.05, 66.1, 0.1, 0.1)
    # ======= escreve / apaga (66.1 – 71.8) =======
    clank(S, 66.4, 0.08, 1000)
    marcha(M, 65.2, 71.7, 138, 0.09, 1.0)
    baixo_linha(M, 65.2, 71.7, [33, 40, 38, 36], 138, 0.1)
    risca(S, 66.75, 1.75, 0.2, 0.12)
    ronco(S, 68.2, 69.6, 0.25)
    ap1 = W("n06", "apagou") - 0.12
    ap2 = W("n06", "apagou", 2) - 0.1
    esfrega(S, ap1, 0.6, 2, 0.45)
    golpe(S, ap1, 0.45)
    risca(S, W("n06", "Escrevi"), 0.75, 0.22, 0.07)
    esfrega(S, ap2, 0.36, 1, 0.5)
    golpe(S, ap2, 0.55)
    wah(S, 71.25, 0.1)
    # ======= todo mundo escreve (71.8 – 81) : cresce em lá maior =======
    pad(M, 71.8, 9.2, [57, 61, 64, 69], 0.05, 1200, a=0.8, r=0.3)
    marcha(M, 71.8, 81.0, 138, 0.11, 1.0)
    baixo_linha(M, 71.8, 81.0, [33, 40, 38, 42], 138, 0.11)
    tema(M, 71.9, TEMA_V, 0.22, 0.06)
    tema(M, 75.3, TEMA_V, 0.217, 0.07, inst="metais")
    tema(M, 78.3, TEMA_V[:8], 0.217, 0.08, inst="metais")
    risca(S, 72.7, 1.3, 0.16, 0.1)
    boom(S, 74.25, 0.4, 0.8)
    bonk(S, 74.27, 0.3)
    viva(S, 74.4, 0.18)
    multidao(S, 74.3, 76.2, 0.14, alegre=True)
    passos(S, 74.4, 76.0, 0.08, 0.1)
    for w, k in [("quadro,", 0), ("parede,", 1), ("chão,", 2), ("teto!", 3)]:
        t0 = W("n07", w) - 0.35
        risca(S, t0, 0.45, 0.2, 0.07)
        for j in range(3):
            celesta(S, t0 + 0.3 + j * 0.05, [69, 73, 76, 81][k] + [0, 4, 7][j], 0.07, 0.6)
    esfrega(S, W("n07", "apagava"), 0.35, 1, 0.3)
    for k in range(22):
        pop(S, 79.92 + k * 0.05, 0.14)
        celesta(S, 79.92 + k * 0.05, 69 + [0, 4, 7, 12, 16][k % 5], 0.045, 0.5)
    # ======= engasga, incha, EXPLODE =======
    drone(M, 81.0, 83.3, 31, 0.12, 300)
    for k in range(5):
        bonk(S, W("n07", "engasgou") - 0.05 + k * 0.16, 0.25)
    urro(S, 81.5, 0.8, 0.18)
    subida(S, 81.9, 1.37, 0.24)
    ronco(S, 82.2, 83.28, 0.45)
    arrasto(S, 82.3, 0.95, 0.12)
    explosao(S, W("n07", "explodiu"), 0.95)
    brilho(S, 83.4, 88.0, 0.05)
    # ======= vitória (84.3 – 89.7) =======
    coral(M, 83.5, 6.1, [57, 61, 64, 69, 73], 0.075, a=0.5, r=0.4)
    tema(M, 84.0, TEMA_V, 0.33, 0.07)
    for k in range(4):
        refaz(S, W("n08", "alunos") + 0.1 + k * 0.17, 0.13)
    refaz(S, W("n08", "voltou") - 0.2, 0.16)
    subida(S, 86.4, 1.2, 0.07)
    viva(S, 88.45, 0.3)
    multidao(S, 88.4, 89.7, 0.16, alegre=True)
    marcha(M, 87.8, 89.6, 138, 0.09, 1.0)
    tema(M, 88.0, [(69, 0.5), (73, 0.5), (76, 0.5), (81, 2)], 0.3, 0.09, inst="metais")
    # ======= sexta seguinte (89.7 – 96.4): inocente =======
    sino(S, 89.75, 0.1, 76)
    sino(S, 89.95, 0.08, 72)
    pad(M, 89.8, 6.6, [57, 61, 64], 0.04, 900, a=0.4, r=0.4)
    pizz_motivo(M, 89.9, 96.3, [57, 61, 64, 61, 59, 62, 66, 62], 0.25, 0.05)
    tique(S, 90.5, 96.4, 0.5, 0.035)
    pop(S, 92.3, 0.2)
    # ======= a virada (96.4 – 104.4) =======
    drone(M, 96.4, 104.6, 33, 0.1, 230)
    tique(S, 96.5, 104.4, 0.5, 0.06)
    pagina(S, 98.0, 0.4)
    golpe(S, 98.95, 0.5)
    subida(M, 98.95, 1.0, 0.1)
    batida_coracao(S, 99.0, 104.3, 70, 0.24, acel=0.7)
    tema(M, 100.0, TEMA[:7], 0.36, 0.05)
    for t0 in [100.0, 101.0, 101.8, 102.6]:
        whoosh(S, t0 - 0.05, 0.3, 0.2)
        risca(S, t0 + 0.1, 0.5, 0.08, 0.09)
    golpe(S, 103.3, 0.4)
    desfaz(S, 103.7, 0.9, 0.2)
    # ======= o mesmo começo (104.45 – fim): a caixinha volta igual à do primeiro segundo =======
    golpe(S, 104.47, 0.35)
    tema(M, 104.55, TEMA, 0.3, 0.06)
    drone(M, 104.4, TOTAL, 33, 0.08, 260)
    tique(S, 104.8, TOTAL - 0.1, 0.5, 0.05)
    coral(M, 107.4, 4.6, [57, 60, 64], 0.045, a=1.0, r=0.8)
    tema(M, 108.6, TEMA[:7], 0.4, 0.04)
    golpe(S, W("n10", "Segue") - 0.05, 0.25)
    golpe(S, W("n10", "presente!"), 0.4)
    desfaz(S, 111.95, 0.8, 0.26)
    for k, tc in enumerate(cortes()):
        if 0.5 < tc < FIM - 0.3:
            whoosh(S, tc, 0.28, 0.07 + 0.025 * (k % 3), up=bool(k % 2))
    t = t_(N)
    # ---------- mix ----------
    vz = wave.open(str(RAIZ / "public/chamada/voz.wav"))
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
    out = RAIZ / "public/chamada/filme_audio.wav"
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
    print("gravado", out, f"{TOTAL:.2f}s", "cortes:", len(cortes()))


if __name__ == "__main__":
    main()
