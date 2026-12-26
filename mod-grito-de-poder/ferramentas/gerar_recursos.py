"""Gera os sons (.ogg), a textura do cabelo e o ícone do mod. Tudo sintetizado aqui, sem material de terceiros.

Uso: python3 ferramentas/gerar_recursos.py   (precisa de numpy, pillow e ffmpeg)
"""
import pathlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SR = 44100
RAIZ = pathlib.Path(__file__).resolve().parent.parent / "src/main/resources/assets/gritodepoder"
rng = np.random.default_rng(7)


def tempo(s): return np.arange(int(SR * s)) / SR


def ruido(s, lo, hi, inclina=0.0):
    """Ruído filtrado entre lo e hi Hz. Por ser feito na frequência, emenda sem clique ao repetir."""
    n = int(SR * s)
    f = np.fft.rfftfreq(n, 1 / SR)
    esp = rng.normal(size=f.size) + 1j * rng.normal(size=f.size)
    m = 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4) * np.maximum(f, 20) ** -inclina
    x = np.fft.irfft(esp * m, n)
    return x / np.abs(x).max()


def varrer(f, s=None):
    return np.sin(2 * np.pi * np.cumsum(f) / SR)


def ciclico(f, s):
    """Seno com um número inteiro de voltas, para repetir sem clique."""
    return np.sin(2 * np.pi * round(f * s) / s * tempo(s))


def env(t, ataque, queda): return np.minimum(1, t / ataque) * np.exp(-np.maximum(0, t - ataque) / queda)


def salvar(nome, x, ganho=0.9, sat=1.4, repete=False):
    x = np.tanh(sat * x / np.abs(x).max())
    x = x / np.abs(x).max() * ganho
    if not repete:
        f = int(SR * 0.03)
        x[-f:] *= np.linspace(1, 0, f)
    saida = RAIZ / "sounds" / f"{nome}.ogg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "libvorbis", "-q:a", "5", str(saida)], input=(x * 32767).astype("<i2").tobytes(), check=True)


def sons():
    s = 2.0
    t = tempo(s)
    trem = 0.7 + 0.3 * ciclico(13, s)
    salvar("carga", trem * (0.5 * ciclico(110, s) + 0.4 * ciclico(165.5, s) + 0.3 * ciclico(221, s) + 0.18 * ciclico(443, s))
           + 0.35 * ruido(s, 300, 2600) * (0.6 + 0.4 * ciclico(6, s)) + 0.12 * ruido(s, 3000, 9000), 0.7, repete=True)

    s = 2.4
    t = tempo(s)
    salvar("feixe", 0.9 * ruido(s, 40, 260, 0.3) + 0.6 * ruido(s, 300, 2200) * (0.75 + 0.25 * ciclico(21, s))
           + 0.35 * np.sign(ciclico(73, s)) * 0.5 + 0.3 * ciclico(146.5, s) + 0.18 * ruido(s, 3500, 9000), 0.85, 1.8, repete=True)

    s = 1.7
    t = tempo(s)
    salvar("feixe_inicio", 1.1 * varrer(38 + 210 * np.exp(-t * 7)) * env(t, .004, .5) + 0.8 * ruido(s, 200, 3500) * env(t, .01, .4)
           + 0.45 * varrer(500 + 1500 * np.exp(-t * 5)) * env(t, .005, .22) + 0.3 * ruido(s, 3000, 11000) * env(t, .003, .12), 0.95, 2.2)

    s = 3.2
    t = tempo(s)
    salvar("explosao", 1.3 * varrer(26 + 95 * np.exp(-t * 5)) * env(t, .004, .8) + 1.0 * ruido(s, 30, 420, 0.3) * env(t, .01, .9)
           + 0.6 * ruido(s, 500, 5000) * env(t, .002, .18) + 0.3 * ruido(s, 200, 1200) * env(t, .15, 1.0), 0.97, 2.6)

    s = 1.6
    t = tempo(s)
    salvar("rasengan", ruido(s, 500, 3200) * (0.5 + 0.5 * ciclico(17.5, s)) + 0.5 * ruido(s, 2500, 8000) * (0.5 + 0.5 * ciclico(35, s))
           + 0.25 * ciclico(330, s) * (0.6 + 0.4 * ciclico(17.5, s)), 0.6, repete=True)

    s = 2.0
    n = int(SR * s)
    estalos = np.zeros(n)
    for _ in range(150):
        i, d = rng.integers(0, n), rng.integers(60, 900)
        p = rng.normal(size=d) * np.exp(-np.arange(d) / (d / 4)) * rng.uniform(.25, 1)
        estalos[(i + np.arange(d)) % n] += p
    salvar("raio", estalos + 0.28 * np.sign(ciclico(120, s)) * (0.6 + 0.4 * ciclico(9, s)) * 0.6 + 0.2 * ruido(s, 3500, 11000), 0.65, 1.6, repete=True)

    s = 2.2
    t = tempo(s)
    salvar("onda", 1.3 * varrer(30 + 120 * np.exp(-t * 6)) * env(t, .006, .7) + 0.7 * ruido(s, 80, 1500, .1) * env(t, .03, .55)
           + 0.3 * varrer(900 * np.exp(-t * 2.2) + 60) * env(t, .01, .4), 0.95, 2.2)

    s = 3.0
    t = tempo(s)
    sobe = np.clip(t / 1.65, 0, 1)
    pico = np.maximum(0, t - 1.68)
    explode = (t > 1.68) * np.exp(-pico / .55)
    salvar("transformar", (t < 1.72) * sobe ** 1.6 * (0.6 * varrer(70 + 330 * sobe ** 2) + 0.35 * varrer(141 + 664 * sobe ** 2) + 0.6 * ruido(s, 300, 4000))
           + explode * (1.3 * varrer(34 + 130 * np.exp(-pico * 6)) + 0.9 * ruido(s, 100, 3000)), 0.95, 2.0)

    s = 2.4
    salvar("aura", ruido(s, 150, 900, .2) * (0.7 + 0.3 * ciclico(7.5, s)) + 0.35 * ruido(s, 1500, 5000) * (0.5 + 0.5 * ciclico(11.25, s))
           + 0.2 * ciclico(98, s), 0.6, repete=True)

    s = 1.8
    t = tempo(s)
    salvar("arremesso", ruido(s, 100, 1300, .1) * np.sin(np.pi * np.clip(t / s, 0, 1)) ** 1.5 + 0.8 * varrer(160 - 85 * t / s) * env(t, .08, .7), 0.9, 1.8)

    s = 0.35
    t = tempo(s)
    salvar("sem_ki", varrer(np.where(t < .13, 220, 155)) * np.exp(-(t % .13) * 9), 0.5)


def imagens():
    im = Image.new("RGB", (32, 32))
    for x in range(32):
        v = 236 + int(19 * np.sin(x * 1.9)) - (28 if x % 7 == 0 else 0)
        for y in range(32):
            c = max(0, min(255, v + int(rng.integers(-4, 5))))
            im.putpixel((x, y), (c, c, c))
    (RAIZ / "textures/entity").mkdir(parents=True, exist_ok=True)
    im.save(RAIZ / "textures/entity/cabelo.png")

    g = 256
    y, x = np.mgrid[0:g, 0:g].astype(float)
    r = np.hypot(x - 128, y - 128) / 128
    ang = np.arctan2(y - 128, x - 128)
    luz = np.clip(1 - r, 0, 1)
    raios = np.clip(np.cos(ang * 9 + r * 5), 0, 1) ** 6 * luz
    a = np.clip(1.25 * luz ** 1.5 + 0.9 * raios, 0, 1.6)
    nuc = np.clip((0.34 - r) * 9, 0, 1)
    img = np.stack([12 + 40 * a + 60 * raios, 14 + 150 * a, 38 + 235 * a], -1) * (1 - nuc[..., None]) + np.array([238, 250, 255]) * nuc[..., None]
    im = Image.fromarray(np.clip(img, 0, 255).astype("uint8"))
    im.resize((64, 64), Image.BOX).resize((256, 256), Image.NEAREST).save(RAIZ / "icon.png")


if __name__ == "__main__":
    (RAIZ / "sounds").mkdir(parents=True, exist_ok=True)
    sons()
    imagens()
