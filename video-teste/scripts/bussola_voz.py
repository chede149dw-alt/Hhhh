"""Monta a faixa de voz do filme "A Bússola dos Mil Passos" e a linha do tempo de palavras.

Entrada: public/bussola/voz/*.mp3 + palavras.json (tempos por palavra vindos da ElevenLabs).
Saída:   public/bussola/voz.wav  (48 kHz mono)
         src/bussola/filme/tempo.json  (início/fim de cada clipe e de cada palavra, em segundos)

Narração acelerada (atempo) sem mudar o tom; a voz da Lia sai abafada (de dentro do capacete).
"""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
VOZ = RAIZ / "public/bussola/voz"
SR = 48000

NARR = 1.12  # aceleração do narrador
FALA = 1.05  # aceleração dos diálogos

# (clipe, folga antes em s, aceleração, efeito)
ORDEM = [
    ("n01", 0.35, NARR, None),
    ("n02", 0.25, NARR, None),
    ("g1", 0.2, FALA, None),
    ("n03", 0.35, NARR, None),
    ("g2a", 0.2, FALA, None),
    ("n04", 0.05, NARR, None),
    ("g2b", 0.08, FALA, None),
    ("n05", 0.35, NARR, None),
    ("g3", 0.15, FALA, None),
    ("n06", 0.3, NARR, None),
    ("t1", 0.15, FALA, None),
    ("n07", 0.3, NARR, None),
    ("g4", 0.15, FALA, None),
    ("n08", 0.3, NARR, None),
    ("l1", 0.25, 1.0, "capacete"),
    ("n09", 0.25, NARR, None),
    ("l2", 0.25, 1.0, "capacete"),  # "Um." da Lia (se ainda não existir, fica só o espaço)
    ("n10", 0.3, NARR, None),
]
CAUDA = 1.0
VAGA_L2 = 0.9  # duração reservada se l2.mp3 não existir


def carrega(nome: str, tempo: float) -> np.ndarray:
    arq = VOZ / f"{nome}.mp3"
    filtro = f"atempo={tempo}" if abs(tempo - 1) > 1e-3 else "anull"
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(arq), "-af", filtro, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
        check=True,
        capture_output=True,
    ).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64)


def apara(x: np.ndarray, limiar=0.01):
    """Remove silêncio do começo/fim; devolve o trecho e o deslocamento inicial em s."""
    env = np.convolve(np.abs(x), np.ones(480) / 480, mode="same")
    idx = np.where(env > limiar)[0]
    if len(idx) == 0:
        return x, 0.0
    a = max(0, idx[0] - 960)
    b = min(len(x), idx[-1] + 2400)
    return x[a:b], a / SR


def capacete(x: np.ndarray) -> np.ndarray:
    """Abafado (passa-baixa) + eco metálico curto."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / 1300) ** 4)
    X *= 1 + 0.6 * np.exp(-(((f - 900) / 250) ** 2))  # ressonância de lata
    y = np.fft.irfft(X, len(x))
    out = np.zeros(len(y) + int(SR * 0.5))
    out[: len(y)] += y
    for d, g in [(0.045, 0.45), (0.09, 0.28), (0.16, 0.16), (0.27, 0.08)]:
        k = int(d * SR)
        out[k : k + len(y)] += y * g
    return out * 1.3


def main():
    pal = json.load(open(VOZ / "palavras.json"))
    faixas = []
    t = 0.0
    tempo = {"clipes": [], "palavras": []}
    for nome, folga, acel, efeito in ORDEM:
        t += folga
        if not (VOZ / f"{nome}.mp3").exists():
            tempo["clipes"].append({"id": nome, "ini": t, "fim": t + VAGA_L2, "falta": True})
            t += VAGA_L2
            continue
        x = carrega(nome, acel)
        x, off = apara(x)
        if efeito == "capacete":
            x = capacete(x)
        faixas.append((t, x))
        dur = len(x) / SR
        tempo["clipes"].append({"id": nome, "ini": round(t, 3), "fim": round(t + dur, 3)})
        for i, w in enumerate(pal[nome]["words"]):
            txt = w["text"]
            if txt.startswith("["):
                continue
            ini = t + w["start"] / acel - off
            tempo["palavras"].append({"c": nome, "i": i, "w": txt, "t": round(max(t, ini), 3)})
        t += dur
    total = t + CAUDA
    buf = np.zeros(int(total * SR) + SR)
    for ini, x in faixas:
        k = int(ini * SR)
        buf[k : k + len(x)] += x
    buf = buf[: int(total * SR)]
    pico = np.max(np.abs(buf))
    buf = buf / pico * 0.95
    with wave.open(str(RAIZ / "public/bussola/voz.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())
    tempo["total"] = round(total, 3)
    dst = RAIZ / "src/bussola/filme/tempo.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    json.dump(tempo, open(dst, "w"), ensure_ascii=False, indent=0)
    print(f"voz.wav {total:.2f}s, {len(tempo['palavras'])} palavras")


if __name__ == "__main__":
    main()
