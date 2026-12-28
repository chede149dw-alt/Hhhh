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


def pedras(s, quantas, de=0.0, ate=None, grave=1.0):
    """Muitos estalos curtos e graves: terra rachando e pedra caindo."""
    n = int(SR * s); x = np.zeros(n); ate = ate or s * .8
    for _ in range(quantas):
        i, d = int(SR * rng.uniform(de, ate)), int(SR * rng.uniform(.015, .11))
        f = rng.uniform(70, 420) * grave
        g = (rng.normal(size=d) * .7 + np.sin(2 * np.pi * f * np.arange(d) / SR)) * np.exp(-np.arange(d) / (d / 5)) * rng.uniform(.2, 1)
        g = np.convolve(g, np.ones(9) / 9, "same")
        x[i:i + d] += g[:max(0, n - i)]
    return x


def sons_novos():
    s = 1.6; t = tempo(s); sobe = np.clip(t / s, 0, 1)
    salvar("conjurar", sobe ** .6 * np.exp(-np.maximum(0, t - 1.0) / .2) * (.5 * varrer(140 + 260 * sobe ** 2) + .3 * varrer(212 + 390 * sobe ** 2) + .5 * ruido(s, 400, 3500))
           + .25 * ruido(s, 5000, 11000) * sobe ** 3 * np.exp(-np.maximum(0, t - 1.1) / .15), .7)

    s = 1.8; t = tempo(s)
    salvar("terra", 1.2 * varrer(34 + 60 * np.exp(-t * 4)) * env(t, .02, .5) + .9 * ruido(s, 40, 500, .4) * env(t, .05, .55) + .9 * pedras(s, 90, 0, 1.0)
           + .35 * ruido(s, 800, 3500) * env(t, .02, .25), .95, 2.4)

    s = 3.6; t = tempo(s)
    salvar("terremoto", (ruido(s, 22, 150, .4) * 1.3 + .5 * varrer(31 + 5 * np.sin(t * 9))) * env(t, .15, 1.5) * (.75 + .25 * np.sin(t * 38)) + .9 * pedras(s, 220, 0, 2.8, .8) * env(t, .05, 1.6), .97, 2.6)

    s = 1.5; t = tempo(s)
    salvar("pedra_quebra", 1.1 * varrer(45 + 130 * np.exp(-t * 9)) * env(t, .003, .3) + 1.2 * pedras(s, 120, 0, .7, 1.4) + .8 * ruido(s, 300, 4500) * env(t, .002, .1), .95, 2.4)

    s = 2.0; t = tempo(s)
    salvar("fogo", ruido(s, 90, 1400, .3) * np.minimum(1, t / .12) * np.exp(-np.maximum(0, t - .2) / .6) * (.8 + .2 * np.sin(t * 60)) + .5 * ruido(s, 1500, 7000) * env(t, .06, .3)
           + .9 * varrer(55 + 90 * np.exp(-t * 6)) * env(t, .02, .4), .95, 2.0)

    s = 2.2; t = tempo(s); bolhas = np.zeros(int(SR * s))
    for _ in range(140):
        i, d = int(SR * rng.uniform(0, 1.8)), int(SR * rng.uniform(.02, .07)); f0 = rng.uniform(300, 1100); q = np.arange(d) / SR
        g = np.sin(2 * np.pi * (f0 * q + f0 * 4 * q * q)) * np.sin(np.pi * np.arange(d) / d) * rng.uniform(.1, .6)
        bolhas[i:i + d] += g[:len(bolhas) - i]
    salvar("agua", ruido(s, 150, 2600, .15) * np.sin(np.pi * np.clip(t / s, 0, 1)) ** .7 * (.7 + .3 * np.sin(t * 17)) + .6 * bolhas + .5 * varrer(60 + 40 * np.exp(-t * 3)) * env(t, .05, .7), .9, 1.7)

    s = 1.9; t = tempo(s); sinos = np.zeros(int(SR * s))
    for _ in range(70):
        i, d = int(SR * abs(rng.normal(0, .35))), int(SR * rng.uniform(.05, .35)); f0 = rng.uniform(1800, 7500); q = np.arange(d) / SR
        if i >= len(sinos): continue
        g = np.sin(2 * np.pi * f0 * q) * np.exp(-q * 18) * rng.uniform(.1, .7); sinos[i:i + d] += g[:len(sinos) - i]
    salvar("gelo", .8 * sinos + .7 * ruido(s, 2500, 12000) * env(t, .01, .3) + .7 * varrer(70 + 120 * np.exp(-t * 7)) * env(t, .005, .35) + .4 * ruido(s, 300, 1500) * env(t, .08, .5), .9, 1.6)

    s = 3.0
    salvar("vento", ruido(s, 120, 700, .2) * (.7 + .3 * ciclico(1.0, s)) + .55 * ruido(s, 600, 1500) * (.5 + .5 * ciclico(2.33, s)) + .25 * ruido(s, 2500, 6000), .8, 1.6, repete=True)

    s = 3.0; t = tempo(s)
    salvar("trovao", 1.3 * ruido(s, 500, 9000) * env(t, .001, .07) + ruido(s, 25, 300, .5) * env(t, .03, 1.0) * (.7 + .3 * np.sin(t * 23 + 2 * np.sin(t * 5))) + .9 * varrer(28 + 70 * np.exp(-t * 5)) * env(t, .004, .7)
           + .6 * ruido(s, 700, 6000) * np.exp(-((t - .22) / .03) ** 2), .97, 2.8)

    s = 1.5; t = tempo(s)
    salvar("perfurar", .9 * varrer(900 * np.exp(-t * 2.5) + 180 + 60 * np.sin(2 * np.pi * 34 * t)) * env(t, .004, .45) + .7 * ruido(s, 1200, 8000) * env(t, .003, .25) * (.6 + .4 * np.sin(2 * np.pi * 34 * t))
           + 1.0 * varrer(50 + 160 * np.exp(-t * 9)) * env(t, .003, .3), .93, 2.0)

    s = .5; t = tempo(s)
    salvar("teleporte", .7 * varrer(700 + 3600 * (t / s) ** .5) * env(t, .003, .09) + .8 * ruido(s, 1500, 9000) * env(t, .004, .07) + .5 * varrer(1400 * np.exp(-t * 14) + 90) * env(t, .002, .12), .8)

    s = .9; t = tempo(s)
    salvar("corte", ruido(s, 1800, 12000) * np.exp(-((t - .05) / .045) ** 2) + .8 * ruido(s, 500, 3000) * env(t, .03, .16) + .5 * varrer(2600 * np.exp(-t * 9) + 250) * env(t, .01, .16)
           + .22 * (np.sin(2 * np.pi * 3170 * t) + np.sin(2 * np.pi * 4710 * t)) * env(t, .03, .22), .9, 1.8)

    s = .7; t = tempo(s)
    salvar("esticar", .8 * varrer(130 + 620 * (t / s) ** 1.4 + 26 * np.sin(2 * np.pi * 31 * t)) * env(t, .01, .3) + .5 * ruido(s, 700, 5000) * np.exp(-((t - .18) / .1) ** 2), .8, 2.2)

    s = 1.0; t = tempo(s)
    salvar("impacto", 1.4 * varrer(42 + 190 * np.exp(-t * 16)) * env(t, .002, .22) + 1.0 * ruido(s, 200, 5000) * env(t, .001, .045) + .4 * pedras(s, 30, 0, .4), .97, 2.8)

    s = 2.8; t = tempo(s)
    salvar("haki", 1.2 * varrer(30 + 40 * np.exp(-t * 3)) * env(t, .01, 1.0) + .7 * np.sign(varrer(58 + 8 * np.sin(t * 30))) * ruido(s, 60, 900) * env(t, .02, .8)
           + .6 * ruido(s, 2500, 9000) * env(t, .002, .1) + .4 * varrer(420 * np.exp(-t * 1.6) + 40) * env(t, .02, .7), .96, 2.6)

    s = 2.6; t = tempo(s)
    salvar("vazio", 1.3 * varrer(26 + 170 * np.exp(-t * 3.2)) * env(t, .01, .9) + .5 * varrer(83 + 4 * np.sin(t * 40)) * env(t, .1, .9) + .6 * ruido(s, 60, 700, .2) * env(t, .05, .9)
           + .4 * varrer(2400 * np.exp(-t * 4) + 60) * env(t, .003, .4), .96, 2.4)

    s = 2.6; t = tempo(s); tiques = sum(np.where(t > k, np.exp(-np.maximum(0, t - k) * 90) * np.sin(2 * np.pi * (2300 if i % 2 else 1700) * t), 0) for i, k in enumerate(np.arange(1.0, 2.6, .4)))
    salvar("tempo_para", (1.2 * varrer(900 * np.exp(-t * 3.4) + 28) + .5 * varrer(1350 * np.exp(-t * 3.4) + 42)) * env(t, .004, .6) + .7 * ruido(s, 200, 6000) * np.exp(-((t - .05) / .06) ** 2) + .45 * tiques, .95, 2.0)

    s = 1.4; t = tempo(s)
    salvar("tempo_volta", (.9 * varrer(60 + 900 * (t / s) ** 2.4) + .5 * varrer(90 + 1350 * (t / s) ** 2.4)) * (t / s) ** .7 * np.where(t < 1.12, 1, np.exp(-np.maximum(0, t - 1.12) / .05))
           + 1.1 * varrer(45 + 120 * np.exp(-np.maximum(0, t - 1.12) * 14)) * (t > 1.12) * np.exp(-np.maximum(0, t - 1.12) / .1), .9, 1.8)

    s = 4.2; t = tempo(s); sino = sum(a * np.sin(2 * np.pi * f0 * t) for f0, a in ((73.4, 1), (110.6, .55), (147.9, .5), (219, .3), (331, .2), (523, .1)))
    salvar("dominio", sino * env(t, .006, 1.5) + 1.1 * varrer(27 + 60 * np.exp(-t * 2.5)) * env(t, .02, 1.2) + .35 * ruido(s, 60, 500, .3) * env(t, .5, 1.3) + .5 * ruido(s, 1500, 8000) * env(t, .002, .09), .97, 2.2)


def mahoraga():
    """Pele do general. Os cantos (u, v, largura, altura, fundo) são os mesmos de DesenhoMahoraga.criar()."""
    r = np.random.default_rng(7)
    t = np.zeros((64, 128, 4), np.uint8)

    def caixa(u, v, l, a, f, cor, sombra=.75, pinta=None):
        l, a, f = (int(np.ceil(q)) for q in (l, a, f))
        for nome, x0, y0, w, h, luz in (("cima", u + f, v, l, f, 1.05), ("baixo", u + f + l, v, l, f, .55), ("dir", u, v + f, f, a, .82),
                                       ("frente", u + f, v + f, l, a, 1), ("esq", u + f + l, v + f, f, a, .82), ("tras", u + 2 * f + l, v + f, l, a, .9)):
            for y in range(h):
                for x in range(w):
                    if y0 + y >= 64 or x0 + x >= 128: continue
                    c = np.array(cor, float) * luz * (1 - (1 - sombra) * (y / max(1, h - 1) if nome not in ("cima", "baixo") else 0)) + r.normal(0, 3)
                    if pinta is not None:
                        q = pinta(nome, x, y, w, h)
                        if q is not None: c = np.array(q, float) * luz
                    t[y0 + y, x0 + x] = [*np.clip(c, 0, 255), 255]

    pele, vinco, preto, osso, ouro, aco = (226, 220, 206), (168, 156, 142), (30, 27, 32), (244, 240, 228), (214, 176, 84), (205, 214, 224)
    caixa(0, 0, 6, 7, 6, pele, .85, lambda n, x, y, w, h: preto if n == "frente" and y == 2 and x in (1, 4) else vinco if n == "frente" and y == 0 else None)
    # Boca: uma fileira de dentes.
    caixa(26, 0, 4, 2, 5, pele, .9, lambda n, x, y, w, h: ((250, 248, 240) if x % 2 == 0 else (90, 30, 30)) if n in ("frente", "dir", "esq") and y == 0 else None)
    for v in (0, 5): caixa(48, v, 8, 3, 1, osso, .8, lambda n, x, y, w, h: vinco if n in ("frente", "tras") and (x + y) % 3 == 0 else None)
    caixa(72, 0, 3, 15, 3, (70, 62, 60), .6, lambda n, x, y, w, h: (40, 34, 36) if y % 3 == 2 else None)
    caixa(84, 0, 3, 2, 3, ouro); caixa(84, 6, 8, 1, 1, ouro, .9); caixa(84, 9, 2, 2, 2, (240, 210, 120)); caixa(96, 9, 2, 2, 6, ouro, .85)
    # Peito: risca do meio, embaixo dos peitorais e três marcas pretas.
    caixa(0, 16, 11, 7, 6, pele, .86, lambda n, x, y, w, h: vinco if n == "frente" and (x == 5 or y == 4 and x not in (0, 10)) or n == "tras" and x == 5 else None)
    caixa(0, 30, 8, 7, 5, pele, .8, lambda n, x, y, w, h: preto if y == h - 1 and n not in ("cima", "baixo") else vinco if n == "frente" and (x in (3, 4) and y < 5 and x == 3 or y in (1, 3)) else None)
    caixa(36, 16, 5, 8, 5, pele, .84, lambda n, x, y, w, h: preto if y == 5 and n not in ("cima", "baixo") else vinco if n == "frente" and y == 2 else None)
    caixa(36, 30, 4, 8, 4, pele, .8, lambda n, x, y, w, h: preto if y == 1 and n not in ("cima", "baixo") else (120, 108, 100) if y == h - 1 and x % 2 else None)
    caixa(84, 18, 1, 19, 3, aco, .95, lambda n, x, y, w, h: (250, 252, 255) if n in ("dir", "esq") and x == 0 else (120, 130, 145) if n in ("dir", "esq") and x == w - 1 else None)
    caixa(84, 42, 2, 2, 4, ouro)
    # Calça preta com barra, e os pés de fora.
    caixa(58, 16, 5, 9, 5, (44, 40, 48), .7, lambda n, x, y, w, h: ouro if y == 0 and n not in ("cima", "baixo") else (24, 21, 27) if x % 3 == 1 else None)
    caixa(58, 32, 4, 4, 4, pele, .8); caixa(58, 42, 4, 2, 3, pele, .8, lambda n, x, y, w, h: vinco if n == "cima" and y == 0 and x % 2 else None)
    return Image.fromarray(t, "RGBA")


def soldado():
    """Corpo de boneco 64x64: armadura de sombra com veios de luz e uma fenda no lugar dos olhos."""
    r = np.random.default_rng(12)
    t = np.zeros((64, 64, 4), np.uint8)
    t[:32, :64] = [16, 12, 30, 255]; t[16:48, 16:56] = [16, 12, 30, 255]; t[16:64, 0:64] = [16, 12, 30, 255]
    t[..., :3] = np.clip(t[..., :3] + r.normal(0, 4, (64, 64, 1)), 0, 255)
    for u in (4, 8, 20, 24, 28, 32, 36, 40, 44, 48): t[20:32:3, u] = [70, 44, 150, 255]
    t[20:26, 21:27] = [30, 22, 60, 255]; t[22:24, 23:25] = [150, 110, 255, 255]
    t[31, :56] = [90, 60, 190, 255]
    t[12, 9:15] = [190, 160, 255, 255]; t[12, 11:13] = [16, 12, 30, 255]; t[8, 8:16] = [60, 40, 120, 255]
    t[:16, 32:64] = 0
    return Image.fromarray(t, "RGBA")


def grao():
    """Grão dos gigantes, em cinza: três faixas de 64x64 que se repetem (pele, pano, pelo), cada uma com 16 linhas de sobra, e uma lisa."""
    r = np.random.default_rng(4)
    t = np.full((400, 64), 255.0)

    def borrar(m, vert, lado):
        for eixo, n in ((0, vert), (1, lado)):
            m = sum(np.roll(m, k, eixo) for k in range(-n, n + 1)) / (2 * n + 1)
        return (m - m.mean()) / m.std()

    pele = borrar(r.normal(size=(64, 64)), 1, 1) * 9 + borrar(r.normal(size=(64, 64)), 4, 4) * 7 + r.normal(0, 5, (64, 64))
    y, x = np.mgrid[0:64, 0:64]
    pano = np.where((x + y) % 2 == 0, 5, -5) + borrar(r.normal(size=(64, 64)), 6, 1) * 6 + r.normal(0, 3, (64, 64))
    pelo = borrar(r.normal(size=(64, 64)), 5, 0) * 14 + borrar(r.normal(size=(64, 64)), 3, 3) * 6
    for i, m in enumerate((pele, pano, pelo)):
        m = np.clip(232 + m, 150, 255)
        t[i * 80:i * 80 + 80] = np.vstack([m, m[:16]])
    # Gelo: nuvens presas lá dentro, trincas finas claras e um pontilhado de bolhas.
    gelo = 226 + borrar(r.normal(size=(64, 64)), 6, 6) * 9 + borrar(r.normal(size=(64, 64)), 2, 2) * 4
    for _ in range(26):
        a, b, g = r.integers(0, 64), r.integers(0, 64), r.uniform(0, np.pi)
        for k in range(int(r.integers(6, 26))):
            gelo[int(a + k * np.sin(g)) % 64, int(b + k * np.cos(g)) % 64] += r.uniform(16, 34)
    gelo[r.integers(0, 64, 40), r.integers(0, 64, 40)] += 26
    gelo = np.clip(gelo, 165, 255)
    t[320:400] = np.vstack([gelo, gelo[:16]])
    c = t.round().astype(np.uint8)
    return Image.fromarray(np.dstack([c, c, c, np.full_like(c, 255)]), "RGBA")


def imagens():
    im = Image.new("RGB", (32, 32))
    for x in range(32):
        v = 236 + int(19 * np.sin(x * 1.9)) - (28 if x % 7 == 0 else 0)
        for y in range(32):
            c = max(0, min(255, v + int(rng.integers(-4, 5))))
            im.putpixel((x, y), (c, c, c))
    (RAIZ / "textures/entity").mkdir(parents=True, exist_ok=True)
    im.save(RAIZ / "textures/entity/cabelo.png")

    mahoraga().save(RAIZ / "textures/entity/mahoraga.png")
    soldado().save(RAIZ / "textures/entity/soldado_sombra.png")
    grao().save(RAIZ / "textures/entity/grao.png")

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
    sons_novos()
