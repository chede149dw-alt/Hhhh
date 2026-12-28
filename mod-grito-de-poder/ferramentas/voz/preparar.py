"""Passo 1 do treino: transforma as poucas falas gravadas em milhares de gritos diferentes.

Cada fala é decomposta (WORLD) em tom, timbre e chiado, e remontada com outra altura de voz, outro
tamanho de garganta e outra duração em cada sílaba. Vozes de TESTE nunca entram aqui.

Uso: python preparar.py <pasta_das_falas_wav> <pasta_fleurs> <pasta_saida>
"""
import glob, pathlib, pickle, subprocess, sys, warnings, wave
from concurrent.futures import ProcessPoolExecutor
import numpy as np
warnings.filterwarnings("ignore")
import pyworld as pw
from marcas import M, N, NOVOS

SR = 16000
FALAS, FLEURS, SAIDA = map(pathlib.Path, sys.argv[1:4]) if len(sys.argv) > 3 else (None,) * 3
TESTE = ("jonas", "laila")
# Golpes da versão 0.2 e os versos dos feitiços: só têm falas de gerar.py. Mesma ordem de pronuncias.py e do Decisor.
from pronuncias import FALADO, ANTIGOS
SO_SINTETICOS = [c for c in FALADO if c not in ANTIGOS]
CLASSES = ["kame", "ha", "genki_dama", "rasengan", "chidori", "shinra_tensei", "super_saiyajin", "vai"] + NOVOS + SO_SINTETICOS
# palavra -> posição em marcas.py
SIMPLES = {"rasengan": 6, "chidori": 7, "shinra_tensei": 8, "super_saiyajin": 9, "genki_dama": 10, "vai": 11}


def ler(f):
    w = wave.open(str(f))
    return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768


def analisar(x):
    f0, t = pw.harvest(x, SR, f0_floor=70, f0_ceil=900)
    return f0, pw.cheaptrick(x, f0, t, SR), pw.d4c(x, f0, t, SR)


def fatia(a, ini, fim):
    i, j = max(0, int(ini * 200)), max(int(ini * 200) + 4, int(fim * 200))
    return tuple(p[i:j] for p in a)


def juntar(partes, duracoes, tom, garganta, rng):
    """partes: trechos analisados. duracoes: segundos de cada um (None = silêncio com aquela duração em vez de som)."""
    F, S, A, marcas, t = [], [], [], [], 0.0
    nb = partes[0][1].shape[1]
    eixo = np.clip(np.arange(nb) / garganta, 0, nb - 1)
    b0 = eixo.astype(int); fr = eixo - b0; b1 = np.minimum(b0 + 1, nb - 1)
    for (f, s, a), d in zip(partes, duracoes):
        n = max(3, int(d * 200))
        idx = np.linspace(0, len(f) - 1, n)
        i0 = np.rint(idx).astype(int)
        curva = tom * np.exp(np.interp(np.arange(n), np.linspace(0, n, 4), rng.normal(0, .05, 4)))
        F.append(f[i0] * curva)
        for lista, m in ((S, s), (A, a)):
            m = m[i0]
            lista.append(m[:, b0] * (1 - fr) + m[:, b1] * fr)
        marcas.append((t, t + n / 200)); t += n / 200
    f0 = np.concatenate(F)
    sp = np.ascontiguousarray(np.maximum(np.concatenate(S), 1e-16)); ap = np.ascontiguousarray(np.clip(np.concatenate(A), 0, 1))
    f0[f0 > 1100] = 1100
    y = pw.synthesize(f0.astype(np.float64), sp, ap, SR)
    return y / (np.abs(y).max() + 1e-9), marcas


def silencio(modelo, dur):
    f, s, a = modelo
    n = 4
    return (np.zeros(n), np.full((n, s.shape[1]), 1e-14), np.ones((n, a.shape[1])))


def gerar_voz(args):
    nome, arq, marcas, semente, vezes = args
    rng = np.random.default_rng(semente)
    x = ler(arq)
    a = analisar(x)
    saida = []

    def timbre():
        return float(np.exp(rng.uniform(np.log(.72), np.log(1.6)))), float(rng.uniform(.84, 1.24))

    def novo(partes, dur):
        tom, garg = timbre()
        y, m = juntar(partes, dur, tom, garg, rng)
        return (y * 32000).astype(np.int16), m

    silab = [fatia(a, *marcas[i]) for i in range(1, 6)]
    # sílabas soltas com o miolo cortado: serve para montar versões rápidas
    curta = [fatia(a, m[0], min(m[1], m[0] + .30)) for m in marcas[1:6]]
    for _ in range(vezes * 5):
        # Kamehameha montado sílaba por sílaba, de muito rápido a muito esticado
        base = np.exp(rng.uniform(np.log(.13), np.log(1.05)))
        dur = [base * rng.uniform(.65, 1.45) for _ in range(5)]
        dur[4] = max(.22, dur[4] * rng.uniform(1, 2.2))
        fonte = curta if base < .35 else silab
        partes, d, quem = [], [], []
        for k in range(5):
            partes.append(fonte[k]); d.append(dur[k]); quem.append(k)
            if k < 4 and rng.random() < (.12 if base < .35 else .4):
                partes.append(silencio(a, 0)); d.append(rng.uniform(.03, .3)); quem.append(-1)
            if k == 3 and rng.random() < .25:  # "Kamehame..." (segura) "...HAAA!"
                partes.append(silencio(a, 0)); d.append(rng.uniform(.4, 1.8)); quem.append(-1)
        y, m = novo(partes, d)
        pos = {k: m[i] for i, k in enumerate(quem) if k >= 0}
        saida.append((y, [("kame", pos[1][0] + min(.12, .7 * (pos[1][1] - pos[1][0]))), ("ha", pos[4][0] + .18)]))
    for _ in range(vezes):
        # a palavra falada de uma vez, como foi gravada
        ini, fim = marcas[0]
        e = rng.uniform(.6, 1.3); d = (fim - ini) * e
        y, m = novo([fatia(a, ini, fim)], [d])
        # sem marcação por sílaba aqui: posições médias medidas nas gravações
        saida.append((y, [("kame", d * .40), ("ha", d * .76)]))
    for _ in range(vezes * 2):
        # "HAAA!" solto, depois de um silêncio
        i = 5 if rng.random() < .5 else 14
        y, m = novo([fatia(a, *marcas[i])], [rng.uniform(.3, 1.6)])
        saida.append((y, [("ha", .2)]))
    for c, i in SIMPLES.items():
        ini, fim = marcas[i]
        for _ in range(vezes * 2):
            corte = ini + (fim - ini) * rng.uniform(.35, .65)
            d1, d2 = (corte - ini) * rng.uniform(.65, 1.5), (fim - corte) * rng.uniform(.65, 1.7)
            y, m = novo([fatia(a, ini, corte), fatia(a, corte, fim)], [d1, d2])
            saida.append((y, [(c, d1 + d2 - .06)]))
        # pedaços de golpe não são golpe
        if c != "vai":
            for _ in range(max(2, vezes // 2)):
                k = rng.uniform(.3, .55)
                p = (ini, ini + (fim - ini) * k) if rng.random() < .5 else (fim - (fim - ini) * k, fim)
                y, m = novo([fatia(a, *p)], [(p[1] - p[0]) * rng.uniform(.8, 1.4)])
                saida.append((y, []))
    for _ in range(vezes * 3):
        # sílabas embaralhadas que não formam "ka-me"
        while True:
            o = list(rng.integers(0, 5, rng.integers(2, 6)))
            if not any(p in (0, 2, 4) and q in (1, 3) for p, q in zip(o, o[1:])): break
        y, m = novo([curta[k] for k in o], [rng.uniform(.12, .6) for _ in o])
        saida.append((y, []))
    return saida


def golpes_novos(args):
    """As palavras da segunda leva: cada uma em várias vozes, ritmos e pedaços."""
    arq, marcas, semente, vezes = args
    rng = np.random.default_rng(semente)
    a = analisar(ler(arq))
    saida = []

    def novo(partes, dur):
        y, _m = juntar(partes, dur, float(np.exp(rng.uniform(np.log(.72), np.log(1.6)))), float(rng.uniform(.84, 1.24)), rng)
        return (y * 32000).astype(np.int16)

    for c, (ini, fim) in zip(NOVOS, marcas):
        d = fim - ini
        for _ in range(vezes * 2):
            corte = ini + d * rng.uniform(.3, .7)
            d1, d2 = (corte - ini) * rng.uniform(.62, 1.45), (fim - corte) * rng.uniform(.62, 1.6)
            saida.append((novo([fatia(a, ini, corte), fatia(a, corte, fim)], [d1, d2]), [(c, d1 + d2 - .06)]))
        for _ in range(max(2, vezes // 2)):
            k = rng.uniform(.25, .55)
            p = (ini, ini + d * k) if rng.random() < .5 else (fim - d * k, fim)
            saida.append((novo([fatia(a, *p)], [(p[1] - p[0]) * rng.uniform(.8, 1.4)]), []))
    # metade de um golpe com metade de outro não é golpe nenhum
    for _ in range(vezes * 3):
        i, j = rng.choice(len(marcas), 2, replace=False)
        (i0, i1), (j0, j1) = marcas[i], marcas[j]
        p, q = (i0, i0 + (i1 - i0) * rng.uniform(.35, .5)), (j1 - (j1 - j0) * rng.uniform(.35, .5), j1)
        saida.append((novo([fatia(a, *p), fatia(a, *q)], [p[1] - p[0], q[1] - q[0]]), []))
    return saida


def robo_novos(args):
    variante, semente, pasta = args
    rng = np.random.default_rng(semente)
    falas = ["murálha de térra", "estácas de pédra", "terremóto", "prisão de térra", "meteóro", "bóla de fôgo", "amaterássu", "dragão de água", "éra do gêlo",
             "tornádo", "quirím", "fáinal fléch", "macancossápo", "caiôquem", "teletranspórte", "guetsúga tenxô", "bancái", "gômu gômu no pistól", "ráqui do rêi",
             "vazío rôcho", "zá uarúdo", "expansão de domínio", "santuário"]
    xs, marcas, t = [], [], 0.0
    for i, f in enumerate(falas):
        arq = f"{pasta}/n_{variante}_{i}.wav"
        subprocess.run(["espeak-ng", "-v", f"pt-br+{variante}", "-s", str(rng.integers(110, 175)), "-p", str(rng.integers(30, 80)), "-w", arq, f + "!"], check=True)
        y = np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", arq, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True, check=True).stdout, "<i2")
        forte = np.flatnonzero(np.abs(y) > np.abs(y).max() * .06)
        y = y[forte[0]:forte[-1] + 1]
        xs += [y, np.zeros(SR // 10, "i2")]
        marcas.append((t, t + len(y) / SR)); t += len(y) / SR + .1
    arq = f"{pasta}/n_{variante}.wav"
    with wave.open(arq, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(xs).tobytes())
    return golpes_novos((arq, marcas, semente, 3))


def papo(args):
    """Conversa empolgada de jogo, com outras alturas de voz: ensina que animação não é golpe."""
    arq, semente = args
    rng = np.random.default_rng(semente)
    x = ler(arq); a = analisar(x)
    saida = [(x / np.abs(x).max() * 32000).astype(np.int16)]
    for _ in range(9):
        y, _m = juntar([a], [len(x) / SR * rng.uniform(.8, 1.25)], float(np.exp(rng.uniform(np.log(.72), np.log(1.6)))), float(rng.uniform(.84, 1.24)), rng)
        saida.append((y * 32000).astype(np.int16))
    return saida


def robo(args):
    """Vozes de robô (espeak): pouco naturais, mas trazem sotaques e timbres que as gravações não têm."""
    variante, semente, pasta = args
    rng = np.random.default_rng(semente)
    falas = ["cá", "mê", "rá", "mê", "ráá", "rassengã", "xidóri", "xínra tensêi", "súper saiadjím", "guênki dama", "vái"]
    xs, marcas, t = [], [], 0.0
    for i, f in enumerate(falas):
        arq = f"{pasta}/r_{variante}_{i}.wav"
        subprocess.run(["espeak-ng", "-v", f"pt-br+{variante}", "-s", str(rng.integers(110, 165)), "-p", str(rng.integers(30, 80)), "-w", arq, f + "!"], check=True)
        y = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", arq, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True, check=True).stdout
        y = np.frombuffer(y, "<i2")
        forte = np.flatnonzero(np.abs(y) > np.abs(y).max() * .06)
        y = y[forte[0]:forte[-1] + 1]
        xs += [y, np.zeros(SR // 10, "i2")]
        marcas.append((t, t + len(y) / SR)); t += len(y) / SR + .1
    x = np.concatenate(xs)
    arq = f"{pasta}/r_{variante}.wav"
    with wave.open(arq, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
    ka = marcas[:5]
    return gerar_voz((variante, arq, [(ka[0][0], ka[4][1])] + ka + marcas[5:] + [ka[0], ka[1], ka[4]], semente, 5))


if __name__ == "__main__":
    SAIDA.mkdir(parents=True, exist_ok=True)
    tmp = SAIDA / "robos"; tmp.mkdir(exist_ok=True)
    vozes = [(n, FALAS / f"{n}.wav", M[n], i, 16) for i, n in enumerate(M) if n not in TESTE]
    robos = [(v, 100 + i, str(tmp)) for i, v in enumerate("m1 m2 m3 m4 m5 m6 m7 f1 f2 f3 f4 f5 croak klatt klatt3".split())]
    clipes = []
    with ProcessPoolExecutor(4) as p:
        for r in p.map(gerar_voz, vozes): clipes += r
        for r in p.map(golpes_novos, [(str(FALAS / f"{v}_2.wav"), N[v], 300 + i, 13) for i, v in enumerate(N) if v not in TESTE]): clipes += r
        n = len(clipes)
        for r in p.map(robo, robos): clipes += r
        for r in p.map(robo_novos, [(v, 400 + i, str(tmp)) for i, (v, _, _) in enumerate(robos)]): clipes += r
        papos = [y for r in p.map(papo, [(str(f), 200 + i) for i, f in enumerate(sorted(FALAS.glob("papo_*.wav")))]) for y in r]
    pickle.dump({"clipes": clipes, "naturais": n, "papos": papos}, open(SAIDA / "clipes.pkl", "wb"))
    print("clipes:", len(clipes), "naturais:", n, "segundos:", round(sum(len(c[0]) for c in clipes) / SR))
