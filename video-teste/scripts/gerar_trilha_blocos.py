"""Trilha e efeitos do Episódio 1 (animação em blocos).

Uso: python3 scripts/gerar_trilha_blocos.py  ->  public/blocos/trilha.wav
Os frames dos eventos batem com src/blocos/Episodio1.tsx (30 fps).
"""

import wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
SR = 44100
FPS = 30
DUR = 615 / FPS
N = int(DUR * SR)
rng = np.random.default_rng(3)


def s(frame):
    return frame / FPS


def t_(n):
    return np.arange(n) / SR


def add(buf, sinal, ini, ganho=1.0):
    i = int(ini * SR)
    fim = min(len(buf), i + len(sinal))
    if i < len(buf):
        buf[i:fim] += sinal[: fim - i] * ganho


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def lp(x, a):
    # passa-baixa de 1 polo (vetorizado por blocos via filtro recursivo simples)
    from itertools import accumulate

    y = np.fromiter(accumulate(x, lambda acc, v: acc + a * (v - acc)), dtype=float, count=len(x))
    return y


L = np.zeros(N)
R = np.zeros(N)

# ---------- Pad ambiente (Am - F - C - G, lento) ----------
acordes = [[57, 60, 64, 69], [53, 57, 60, 65], [48, 55, 60, 64], [55, 59, 62, 67]]
dur_ac = 4.0
for k in range(int(np.ceil(DUR / dur_ac))):
    ac = acordes[k % 4]
    n = int((dur_ac + 1.5) * SR)
    tt = t_(n)
    env = np.minimum(1, tt / 1.2) * np.minimum(1, np.maximum(0, (dur_ac + 1.5 - tt) / 1.5))
    for j, m in enumerate(ac):
        f0 = hz(m)
        for det, lado in ((-0.15, 0), (0.15, 1)):
            onda = np.sin(2 * np.pi * (f0 + det) * tt) + 0.3 * np.sin(2 * np.pi * 2 * (f0 + det) * tt)
            add(L if lado == 0 else R, onda * env * 0.035, k * dur_ac)
    # baixo
    add(L, np.sin(2 * np.pi * hz(ac[0] - 24) * tt) * env * 0.09, k * dur_ac)
    add(R, np.sin(2 * np.pi * hz(ac[0] - 24) * tt) * env * 0.09, k * dur_ac)

# Duck do pad durante o close final para dar espaço ao "glitch"
# ---------- Vento / ambiente da floresta ----------
vento = lp(rng.standard_normal(N), 0.004) * 1.6
vento *= 0.6 + 0.4 * np.sin(2 * np.pi * 0.13 * t_(N))
L += vento * 0.05
R += np.roll(vento, 3000) * 0.05

# ---------- Efeitos ----------
def riser(dur, f_ini, f_fim):
    n = int(dur * SR)
    tt = t_(n)
    fr = np.linspace(f_ini, f_fim, n)
    fase = 2 * np.pi * np.cumsum(fr) / SR
    ruido = lp(rng.standard_normal(n), 0.08)
    return (np.sin(fase) * 0.5 + ruido * 0.8) * (tt / dur) ** 2


def boom(dur=1.8, f0=55):
    n = int(dur * SR)
    tt = t_(n)
    fr = f0 + 60 * np.exp(-tt * 12)
    corpo = np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-tt * 2.2)
    estalo = rng.standard_normal(n) * np.exp(-tt * 30) * 0.5
    return corpo + lp(estalo, 0.3)


def brilho(dur=2.0, base=84):
    n = int(dur * SR)
    tt = t_(n)
    out = np.zeros(n)
    for k, m in enumerate([base, base + 4, base + 7, base + 12, base + 16]):
        i = int(k * 0.07 * SR)
        nn = n - i
        t2 = t_(nn)
        out[i:] += np.sin(2 * np.pi * hz(m) * t2) * np.exp(-t2 * 3) * 0.4
    return out


def whoosh(dur=0.7):
    n = int(dur * SR)
    tt = t_(n)
    env = np.sin(np.pi * tt / dur) ** 2
    return lp(rng.standard_normal(n), 0.15) * env


def glitch(dur):
    n = int(dur * SR)
    out = np.zeros(n)
    passo = int(0.05 * SR)
    for i in range(0, n, passo):
        if rng.random() > 0.45:
            f = rng.choice([220, 440, 880, 1320, 160])
            tt = t_(min(passo, n - i))
            out[i : i + len(tt)] = np.sign(np.sin(2 * np.pi * f * tt)) * 0.25 + rng.standard_normal(len(tt)) * 0.1
    return out


for buf in (L, R):
    add(buf, whoosh(0.5), s(73), 0.25)  # corte para o close
    add(buf, riser(1.1, 200, 900), s(162), 0.22)  # feixe descendo
    add(buf, boom(), s(195), 0.55)  # feixe toca o chão
    add(buf, brilho(2.2, 84), s(224), 0.35)  # Lúmen aparece
    add(buf, brilho(1.6, 88), s(290), 0.3)  # olhos brilhando
    add(buf, whoosh(0.6), s(320), 0.25)
    add(buf, riser(0.5, 300, 1200), s(388), 0.2)
    add(buf, boom(2.2, 45), s(402), 0.6)  # círculo mágico
    add(buf, brilho(1.4, 79), s(452), 0.45)  # painel aparece
    add(buf, glitch(1.9), s(527), 0.22)  # habilidade embaralhando
    add(buf, boom(2.5, 40), s(582), 0.65)  # PARTE 1

# fades
fade = np.ones(N)
fi = int(0.4 * SR)
fade[:fi] = np.linspace(0, 1, fi)
fo = int(0.6 * SR)
fade[-fo:] = np.linspace(1, 0, fo)
st = np.stack([L * fade, R * fade], axis=1)
st /= max(1e-9, np.abs(st).max()) / 0.9

saida = RAIZ / "public/blocos/trilha.wav"
with wave.open(str(saida), "wb") as w:
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((st * 32767).astype("<i2").tobytes())
print("ok", saida)
