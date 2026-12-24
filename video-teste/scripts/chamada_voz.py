"""Monta a faixa de voz do filme "A Chamada" e a linha do tempo de palavras.

Entrada: public/chamada/voz/*.mp3 + palavras.json (tempos por palavra vindos da ElevenLabs).
Saída:   public/chamada/voz.wav  (48 kHz mono)
         src/chamada/tempo.json  (início/fim de cada clipe e de cada palavra, em segundos)

A voz da narradora é mais lenta que a do filme 1: as pausas longas dentro de cada clipe são
encurtadas (sem cortar fala) e a fala é acelerada com atempo (sem mudar o tom).
"""
import json
import subprocess
import wave
from pathlib import Path

import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
VOZ = RAIZ / "public/chamada/voz"
SR = 48000

NARR = 1.1  # aceleração da narradora
FALA = 1.0  # aceleração dos diálogos
PAUSA_MAX = 0.26  # pausa máxima dentro de um clipe (s), já acelerado

# (clipe, folga antes em s, aceleração, efeito)
ORDEM = [
    ("n01", 0.12, NARR, None),
    ("p1", 0.3, FALA, None),
    ("n02", 0.55, NARR, None),
    ("p2", 0.2, FALA, None),
    ("t1", 0.3, FALA, None),
    ("n03", 0.5, NARR, None),
    ("p3", 0.25, FALA, None),
    ("n04", 0.3, NARR, None),
    ("k1", 0.3, FALA, None),
    ("n05", 0.35, NARR, None),
    ("m1", 0.3, FALA, None),
    ("n06", 0.3, NARR, None),
    ("n07", 0.15, NARR, None),
    ("n08", 0.5, NARR, None),
    ("p4", 0.35, FALA, None),
    ("k2", 0.12, FALA, None),
    ("p5", 0.25, FALA, None),
    ("n09", 0.2, NARR, None),
    ("n10", 0.4, NARR, None),
]
# falas sobrepostas: (clipe, clipe de referência, palavra, deslocamento em s)
SOBRE = [("p6", "n10", "nome", 0.12)]
CAUDA = 0.35


def carrega(nome: str, tempo: float) -> np.ndarray:
    filtro = f"atempo={tempo}" if abs(tempo - 1) > 1e-3 else "anull"
    raw = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(VOZ / f"{nome}.mp3"), "-af", filtro, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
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


def encurta_pausas(x: np.ndarray, maximo: float):
    """Encurta silêncios internos maiores que `maximo`. Devolve o áudio e uma função t -> t'."""
    win = int(0.01 * SR)
    n = len(x) // win
    e = np.sqrt((x[: n * win].reshape(n, win) ** 2).mean(1))
    sil = e < max(e.max() * 0.03, 1e-4)
    cortes = []  # (início do corte, fim do corte) em amostras
    i = 0
    while i < n:
        if sil[i]:
            j = i
            while j < n and sil[j]:
                j += 1
            dur = (j - i) * 0.01
            if i > 0 and j < n and dur > maximo:
                meio = (i + j) / 2 * win
                tira = (dur - maximo) * SR
                cortes.append((int(meio - tira / 2), int(meio + tira / 2)))
            i = j
        else:
            i += 1
    if not cortes:
        return x, lambda t: t
    partes, ult = [], 0
    fade = int(0.004 * SR)
    for a, b in cortes:
        seg = x[ult:a].copy()
        if len(seg) > fade:
            seg[-fade:] *= np.linspace(1, 0, fade)
        partes.append(seg)
        ult = b
    resto = x[ult:].copy()
    if len(resto) > fade:
        resto[:fade] *= np.linspace(0, 1, fade)
    partes.append(resto)
    y = np.concatenate(partes)

    def mapa(t):
        s = t * SR
        tirado = 0
        for a, b in cortes:
            if s >= b:
                tirado += b - a
            elif s > a:
                tirado += s - a
        return (s - tirado) / SR

    return y, mapa


def main():
    pal = json.load(open(VOZ / "palavras.json"))
    faixas = []
    t = 0.0
    tempo = {"clipes": [], "palavras": []}
    for nome, folga, acel, efeito in ORDEM:
        t += folga
        x = carrega(nome, acel)
        x, off = apara(x)
        x, mapa = encurta_pausas(x, PAUSA_MAX)
        faixas.append((t, x))
        dur = len(x) / SR
        tempo["clipes"].append({"id": nome, "ini": round(t, 3), "fim": round(t + dur, 3)})
        for i, w in enumerate(pal[nome]["words"]):
            txt = w["text"]
            if txt.startswith("[") or w.get("type", "word") != "word":
                continue
            ini = t + mapa(max(0.0, w["start"] / acel - off))
            tempo["palavras"].append({"c": nome, "i": i, "w": txt, "t": round(max(t, ini), 3)})
        t += dur
    for nome, ref, pal_ref, desl in SOBRE:
        t_ref = next(p["t"] for p in tempo["palavras"] if p["c"] == ref and p["w"].lower().startswith(pal_ref))
        x = carrega(nome, 1.0)
        x, _ = apara(x)
        faixas.append((t_ref + desl, x * 0.5))
        tempo["clipes"].append({"id": nome, "ini": round(t_ref + desl, 3), "fim": round(t_ref + desl + len(x) / SR, 3)})
    total = t + CAUDA
    buf = np.zeros(int(total * SR) + SR)
    for ini, x in faixas:
        k = int(ini * SR)
        buf[k : k + len(x)] += x
    buf = buf[: int(total * SR)]
    buf = buf / np.max(np.abs(buf)) * 0.95
    with wave.open(str(RAIZ / "public/chamada/voz.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((buf * 32767).astype(np.int16).tobytes())
    tempo["total"] = round(total, 3)
    dst = RAIZ / "src/chamada/tempo.json"
    dst.parent.mkdir(parents=True, exist_ok=True)
    json.dump(tempo, open(dst, "w"), ensure_ascii=False, indent=0)
    print(f"voz.wav {total:.2f}s, {len(tempo['palavras'])} palavras")
    for c in tempo["clipes"]:
        print(f"  {c['id']}: {c['ini']:.2f}–{c['fim']:.2f}")


if __name__ == "__main__":
    main()
