"""Trilha épica + efeitos sintetizados do filme "O Ovo Que Não Chocou", mixados com a voz.

Uso: python3 scripts/ovo_trilha.py  ->  public/ovo/filme_audio.wav
Estilo da referência 4: música contínua (sem silêncio), whoosh em quase todo corte, golpes graves nos
momentos épicos. Reaproveita os sintetizadores dos filmes anteriores; tempos de src/ovo/tempo.json.
Mix: voz em destaque, música e efeitos com ducking, -14 LUFS.
"""
import json
import re
import subprocess
import sys
import unicodedata
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from bussola_trilha import (  # noqa: E402
    SR, add, lp, bp, hp, env, adsr, t_, hz, saw, pad, coral, celesta, pizz, baixo, bumbo, caixa, chimbal, tambor_grande,
    boom, drone, brilho, subida, whoosh, sino, multidao, viva, passos, clank,
)
from heroi_trilha import (  # noqa: E402
    congela, descongela, vento, raio, trovao, bonk, wah, batida_coracao, risadas, faisca_eletrica, pop, metais, marcha, baixo_linha, pizz_motivo,
)

RAIZ = Path(__file__).resolve().parent.parent
TEMPO = json.load(open(RAIZ / "src/ovo/tempo.json"))
TOTAL = TEMPO["total"]
N = int(TOTAL * SR)
rng = np.random.default_rng(41)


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


FIM = min(TOTAL - 0.15, W("n10", "comenta") + 1.0)


# ---------- efeitos novos ----------
def estalo(buf, t, gain=0.3):
    """gelo rachando: estalo seco + zunido metálico curto"""
    n = int(0.35 * SR)
    tt = t_(n)
    x = hp(rng.standard_normal(n), 1500) * np.exp(-tt / 0.02)
    x += np.sin(2 * np.pi * (2400 - 1800 * tt) * tt) * np.exp(-tt / 0.08) * 0.4
    add(buf, x, t, gain)


def vidro(buf, t, gain=0.3):
    """gelo/vidro estilhaçando"""
    for k in range(14):
        estalo(buf, t + rng.random() * 0.35, gain * (0.3 + rng.random() * 0.5))
    n = int(0.8 * SR)
    tt = t_(n)
    add(buf, hp(rng.standard_normal(n), 3000) * np.exp(-tt / 0.18), t, gain * 0.4)


def crepita(buf, start, stop, gain=0.05):
    """fogueira"""
    n = int((stop - start) * SR)
    x = lp(rng.standard_normal(n), 900) * 0.4
    for _ in range(int((stop - start) * 18)):
        i = int(rng.random() * (n - 400))
        x[i : i + 400] += hp(rng.standard_normal(400), 2000) * np.exp(-np.arange(400) / 60) * 2
    add(buf, x * adsr(n, 0.1, 0.2), start, gain)


def grito_fenix(buf, t, gain=0.12):
    """grito agudo e brilhante subindo e descendo"""
    n = int(1.4 * SR)
    tt = t_(n)
    f = 900 + 700 * np.sin(np.pi * np.minimum(1, tt / 1.2)) + 30 * np.sin(2 * np.pi * 7 * tt)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.2 * np.sin(3 * ph)
    add(buf, x * adsr(n, 0.05, 0.5), t, gain)


def piu(buf, t, gain=0.08):
    """piadinha do passarinho"""
    for k in range(2):
        n = int(0.09 * SR)
        tt = t_(n)
        f = 2600 + 1400 * tt / 0.09
        add(buf, np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.005, 0.05), t + k * 0.12, gain)


def ronco(buf, start, stop, gain=0.2):
    """terra tremendo"""
    n = int((stop - start) * SR)
    x = lp(rng.standard_normal(n), 90) * 6 * (1 + 0.5 * np.sin(2 * np.pi * 9 * t_(n)))
    add(buf, x * adsr(n, 0.2, 0.6), start, gain)


def sugada(buf, start, dur, gain=0.3):
    """vento sendo aspirado: ruído filtrado subindo até um 'glup'"""
    n = int(dur * SR)
    tt = t_(n)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = int(0.05 * SR)
    for i in range(0, n, seg):
        f0 = 200 + 3000 * (i / n) ** 2
        out[i : i + seg] = bp(x[i : i + seg + 200], f0, f0 * 1.8)[:seg] if i + seg + 200 < n else 0
    add(buf, out * np.minimum(1, tt / dur) ** 1.5, start, gain)
    bonk(buf, start + dur, gain * 0.6)


def golpe(buf, t, gain=0.6):
    """impacto épico: bumbo grave + boom + prato de ruído"""
    tambor_grande(buf, t, gain * 0.8)
    boom(buf, t, gain * 0.6, 2.0)
    n = int(1.2 * SR)
    add(buf, hp(rng.standard_normal(n), 4000) * np.exp(-t_(n) / 0.35), t, gain * 0.12)


def tema(buf, start, notas, passo, gain, inst="celesta"):
    t = start
    for nota, d in notas:
        if nota:
            if inst == "celesta":
                celesta(buf, t, nota, gain, 0.9)
            elif inst == "pizz":
                pizz(buf, t, nota, gain)
            else:
                metais(buf, t, nota, d * passo * 0.95, gain)
        t += d * passo
    return t


# tema do Kai (ré menor → fá maior): "o ovo" — ré fá lá sol fá mi ré
TEMA = [(62, 1), (65, 1), (69, 1.5), (67, 0.5), (65, 1), (64, 1), (62, 2)]
TEMA_HEROI = [(62, 0.5), (69, 1), (67, 0.5), (65, 0.5), (67, 0.5), (69, 1.5)]


def cortes():
    ts = []
    for f in ["src/ovo/planosA4.tsx", "src/ovo/planosB4.tsx"]:
        s = open(RAIZ / f).read()
        ts += [float(m.group(1)) for m in re.finditer(r'= plano\(\s*([\d.]+),', s)]
    return sorted(ts)


def main():
    M = np.zeros(N)
    S = np.zeros(N)
    # ======= abertura épica e o dia dos ovos (0 – 19.4) =======
    golpe(S, 0.02, 0.55)
    coral(M, 0.0, 2.2, [50, 57, 62, 65], 0.07, a=0.05, r=0.8)
    tema(M, 0.25, TEMA, 0.3, 0.05)
    subida(S, 1.0, 1.1, 0.06)
    whoosh(S, 2.2, 0.8, 0.25)
    pad(M, 2.15, 17.3, [50, 57, 62, 65], 0.045, 900, a=0.6, r=0.6)
    baixo_linha(M, 2.15, 19.4, [38, 38, 41, 43], 120, 0.09)
    marcha(M, 4.2, 19.3, 120, 0.07, 0.7)
    pizz_motivo(M, 4.2, 19.3, [62, 65, 69, 65, 64, 67, 69, 67], 0.25, 0.045)
    passos(S, 4.2, 5.4, 0.3, 0.04)
    for t0, cor in [(W("n01", "chocou"), 74), (W("n01", "saiu"), 77), (W("n01", "morsa"), 70)]:
        estalo(S, t0 - 0.35, 0.18)
        pop(S, t0, 0.22)
        for k in range(4):
            celesta(S, t0 + 0.05 * k, cor + [0, 4, 7, 12][k], 0.07, 0.6)
    tn = W("n01", "neve") - 0.1
    n = int(0.5 * SR)
    add(S, lp(rng.standard_normal(n), 2500) * env(n, 0.005, 0.15), tn, 0.25)  # atchim de neve
    wah(S, tn + 0.5, 0.08)
    raio(S, W("n01", "saiu") + 0.3, 0.45)
    trovao(S, W("n01", "raio"), 0.2)
    bonk(S, W("n01", "sentou") + 0.4, 0.35)
    boom(S, W("n01", "sentou") + 0.4, 0.25, 1.0)
    wah(S, W("n01", "levantou") + 0.3, 0.1)
    # ======= o ovo que não choca (19.6 – 35.6): cômico =======
    pad(M, 19.6, 16.2, [53, 57, 60, 65], 0.04, 800, a=0.5, r=0.6)
    pizz_motivo(M, 19.6, 23.1, [65, 69, 72, 69], 0.22, 0.05)
    passos(S, 19.6, 20.9, 0.32, 0.05)
    n = int(1.0 * SR)
    add(S, lp(rng.standard_normal(n), 300) * env(n, 0.2, 0.5), 22.1, 0.15)  # esforço
    for t0 in [W("n02", "Nada"), W("n02", "Nada", 2)]:
        wah(S, t0 + 0.05, 0.12)
    for t0 in [W("n02", "Esperei"), W("n02", "Esperei", 2)]:
        sino(M, t0, 0.05, 74)
    for k in range(10):
        clank(S, 25.65 + k * 0.07, 0.05)  # chacoalhar
    crepita(S, 26.4, 27.7, 0.06)
    for k, m in enumerate([72, 74, 71, 76, 70]):
        celesta(S, 27.7 + k * 0.2, m, 0.05, 0.4)  # cantoria desafinada
    risadas(S, 29.6, 30.4, 0.03)
    # chefe
    drone(M, 31.1, 35.7, 38, 0.06, 300)
    passos(S, 31.1, 32.2, 0.42, 0.07, grave=True)
    for k in range(2):
        clank(S, W("n03", "bateu") + k * 0.16, 0.12, 180)
    golpe(S, W("c1", "pedra"), 0.25)
    risadas(S, 34.6, 35.8, 0.05)
    # ======= Menino da Pedra (35.8 – 52.6) =======
    pad(M, 35.8, 16.9, [50, 53, 57, 60], 0.05, 750, a=0.8, r=0.8)
    tema(M, 36.0, TEMA, 0.45, 0.045)
    risadas(S, 37.0, 39.7, 0.05)
    whoosh(S, 40.0, 0.7, 0.3)
    passos(S, 40.9, 41.65, 0.09, 0.05)
    raio(S, 42.0, 0.5)
    trovao(S, 42.6, 0.3)
    faisca_eletrica(S, 41.8, 1.4, 0.05)
    baixo_linha(M, 39.7, 43.4, [38, 41, 43, 45], 124, 0.08)
    marcha(M, 39.7, 43.4, 124, 0.06, 0.8)
    tema(M, 45.6, TEMA_HEROI, 0.4, 0.05)
    for k, m in enumerate([62, 65, 69, 74, 77]):
        celesta(M, 51.4 + k * 0.18, m, 0.05, 0.9)
    brilho(S, 51.4, 52.6, 0.03)
    # ======= aurora vermelha e o Devorador (52.8 – 72.7) =======
    pad(M, 52.8, 1.5, [62, 65, 69, 72], 0.05, 1500, a=0.3, r=0.4)
    drone(M, 54.0, 72.8, 33, 0.11, 280)
    coral(M, 54.3, 4.0, [50, 53, 56, 59], 0.06, a=0.8, r=0.6)
    batida_coracao(S, 55.3, 58.9, 80, 0.2, acel=0.5)
    for k in range(9):
        estalo(S, 56.35 + k * 0.17, 0.25)
    golpe(S, W("n05", "saiu"), 0.8)
    vidro(S, W("n05", "saiu") + 0.05, 0.25)
    ronco(S, 59.3, 61.5, 0.35)
    for t0 in [W("n05", "Devorador"), W("n05", "gigante"), W("n05", "ossos"), W("n05", "fogo"), W("n05", "olhos")]:
        tambor_grande(M, t0, 0.35)
    whoosh(S, 63.1, 0.9, 0.4)
    coral(M, 60.9, 3.5, [45, 52, 57, 60], 0.06, a=0.4, r=0.6)
    vento(S, W("n05", "soprou") + 0.4, 67.6, 0.18, 1.6)
    for k, t0 in enumerate([66.6, 66.95, 67.7, 69.45, 70.45]):
        congela(S, t0, 0.35 if k < 2 else 0.28)
    marcha(M, 64.4, 72.3, 100, 0.07, 0.8)
    whoosh(S, W("n05", "fugiu") + 0.05, 0.6, 0.35, up=False)
    wah(S, W("n05", "fugiu") + 0.3, 0.12)
    # ======= só sobrou eu (72.9 – 83.6) =======
    pad(M, 72.9, 9.0, [50, 53, 57, 62], 0.05, 600, a=0.6, r=0.5)
    batida_coracao(S, 72.9, 81.8, 72, 0.22, acel=0.8)
    for k in range(5):
        tambor_grande(M, 75.1 + k * 0.28, 0.2)  # risada grave
    ronco(S, 75.1, 76.6, 0.2)
    subida(M, 79.7, 2.2, 0.12)
    tema(M, 79.75, TEMA_HEROI, 0.35, 0.05, inst="metais")
    whoosh(S, W("n06", "Joguei") + 0.45, 0.9, 0.5)
    whoosh(S, 83.0, 0.8, 0.3)
    # ======= o ovo choca (83.8 – 98.3) =======
    golpe(S, 83.9, 0.3)
    brilho(S, 84.0, 90.6, 0.04)
    coral(M, 84.0, 6.5, [62, 66, 69, 74], 0.05, a=1.0, r=0.4)
    for k in range(16):
        celesta(M, 85.2 + k * 0.32, [74, 78, 81, 86][k % 4], 0.035, 0.7)
    subida(S, 86.2, 4.3, 0.12)
    for t0 in [W("n07", "rachadura"), W("n07", "Duas")]:
        estalo(S, t0, 0.5)
    for k in range(10):
        estalo(S, W("n07", "Mil") + k * 0.05, 0.3)
    golpe(S, W("n07", "saiu..."), 0.7)
    vidro(S, W("n07", "saiu..."), 0.2)
    piu(S, W("n07", "passarinho") + 0.1, 0.1)
    wah(S, W("n07", "galinha") + 0.35, 0.1)
    n = int(0.6 * SR)
    add(S, np.sin(2 * np.pi * np.cumsum(500 - 200 * t_(n)) / SR) * env(n, 0.05, 0.4), 94.3, 0.05)  # bocejo
    ronco(S, W("n07", "gargalhou"), 98.3, 0.4)
    drone(M, 95.0, 98.4, 31, 0.1, 260)
    for k in range(8):
        tambor_grande(M, 95.1 + k * 0.4, 0.25)
    # ======= a fênix (98.5 – 118.2) =======
    pad(M, 98.4, 2.0, [62, 66, 69], 0.04, 1200, a=0.3, r=0.3)
    sugada(S, W("n08", "engoliu") - 0.1, 1.4, 0.35)
    bonk(S, 101.9, 0.15)  # arroto
    drone(M, 102.6, 108.7, 38, 0.08, 400)
    subida(M, 104.2, 4.4, 0.16)
    for k in range(10):
        tambor_grande(M, 104.2 + k * 0.44, 0.15 + k * 0.03)
    golpe(S, W("n08", "fênix") - 0.05, 0.75)
    grito_fenix(S, W("n08", "fênix") + 0.2, 0.1)
    coral(M, 108.6, 9.6, [50, 57, 62, 66, 69], 0.08, a=0.3, r=0.8)
    marcha(M, 108.6, 118.2, 128, 0.1, 1.0)
    baixo_linha(M, 108.6, 118.2, [38, 45, 43, 41], 128, 0.1)
    tema(M, 108.7, TEMA_HEROI, 0.45, 0.07, inst="metais")
    tema(M, 112.5, TEMA_HEROI, 0.45, 0.07, inst="metais")
    whoosh(S, W("n08", "bateu") - 0.1, 1.0, 0.6)
    golpe(S, W("n08", "bateu") + 0.4, 0.85)
    whoosh(S, W("n08", "neve") - 0.4, 1.2, 0.45)
    brilho(S, W("n08", "neve") - 0.3, 117.0, 0.05)
    vidro(S, W("n08", "descongelou") - 0.3, 0.45)
    descongela(S, W("n08", "descongelou") - 0.2, 0.4)
    viva(S, 117.0, 0.25)
    multidao(S, 117.0, 120.0, 0.1, alegre=True)
    raio(S, 117.3, 0.3)
    # ======= vitória (118.5 – 126.4) =======
    pad(M, 118.4, 8.0, [53, 57, 60, 65], 0.06, 1300, a=0.5, r=0.6)
    tema(M, 118.5, TEMA, 0.42, 0.06)
    tema(M, 123.4, TEMA_HEROI, 0.42, 0.07, inst="metais")
    golpe(S, W("n09", "Fênix"), 0.45)
    grito_fenix(S, W("n09", "Fênix") + 0.15, 0.07)
    # ======= mapa e ovo vermelho (126.4 – 136.2) =======
    pad(M, 126.4, 4.6, [50, 53, 57, 62], 0.045, 700, a=0.6, r=0.5)
    for k in range(8):
        celesta(M, 126.6 + k * 0.5, [62, 65, 69, 72, 70, 69, 65, 64][k], 0.04, 0.8)
    brilho(S, 129.6, 131.0, 0.04)
    golpe(S, W("n09", "mapa"), 0.3)
    sino(M, W("n09", "ovo"), 0.06, 62)
    whoosh(S, 133.2, 1.2, 0.5, up=False)
    drone(M, 133.1, 136.3, 30, 0.12, 250)
    batida_coracao(S, 133.6, 135.4, 90, 0.3, acel=1.0)
    estalo(S, 134.65, 0.45)
    estalo(S, 135.0, 0.4)
    golpe(S, W("n09", "rachando") + 0.1, 0.7)
    # ======= CTA (136.3 – fim) =======
    pad(M, 136.2, FIM - 136.2, [53, 57, 60, 65], 0.05, 1100, a=0.4, r=0.3)
    tema(M, 136.4, TEMA, 0.5, 0.05)
    golpe(S, W("n10", "Segue") - 0.05, 0.3)
    # whoosh nos cortes (estilo da referência)
    for k, tc in enumerate(cortes()):
        if 0.5 < tc < FIM - 0.3:
            whoosh(S, tc, 0.3, 0.09 + 0.03 * (k % 3), up=bool(k % 2))
    t = t_(N)
    # ---------- mix ----------
    vz = wave.open(str(RAIZ / "public/ovo/voz.wav"))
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
    out = RAIZ / "public/ovo/filme_audio.wav"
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
