"""Passo 2: treina o reconhecedor de golpes (rede convolucional causal, ~250 mil pesos).

Recebe som em tempo real e, a cada 20 ms, dá a chance de cada golpe ter acabado de ser dito.
A pasta preparada tem o clipes.pkl de preparar.py e os g_*.pkl de gerar.py.
Uso: python treinar.py <pasta_preparada> <pasta_fleurs> <saida.npz> <minutos> [rede_anterior.npz]
"""
import glob, json, os, pathlib, pickle, subprocess, sys, time, wave
from multiprocessing import Process, Queue
import numpy as np
from preparar import CLASSES, SR

SALTO, JANELA, NFFT, MELS, CANAIS = 320, 400, 512, 40, 96
DILAT = [1, 2, 4, 8, 16, 32, 8]
NUCLEO = 5
QUADROS = 400  # 8 s
C = len(CLASSES)


def filtros_mel():
    mel = lambda f: 2595 * np.log10(1 + f / 700)
    inv = lambda m: 700 * (10 ** (m / 2595) - 1)
    p = inv(np.linspace(mel(80), mel(7600), MELS + 2))
    f = np.arange(NFFT // 2 + 1) * SR / NFFT
    W = np.zeros((MELS, f.size), np.float32)
    for i in range(MELS):
        a, b, c = p[i:i + 3]
        W[i] = np.clip(np.minimum((f - a) / (b - a), (c - f) / (c - b)), 0, None)
    return W


# ------------------------------------------------------------------ mistura de áudio

def carregar_fundo(pasta):
    arqs = sorted(glob.glob(f"{pasta}/**/*.wav", recursive=True))
    return arqs[len(arqs) // 10:], arqs[:len(arqs) // 10]  # treino, reserva


def ler_fala(arq):
    try:
        w = wave.open(arq); return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
    except Exception:  # FLEURS guarda parte em float
        import scipy.io.wavfile as sw
        x = sw.read(arq)[1]
        return x.astype(np.float32) / (32768 if x.dtype.kind == "i" else 1)


def ruido(n, rng):
    f = np.fft.rfftfreq(n, 1 / SR)
    e = (rng.normal(size=f.size) + 1j * rng.normal(size=f.size)) * np.maximum(f, 30) ** -rng.uniform(0, 1.2)
    x = np.fft.irfft(e, n)
    return x / (np.std(x) + 1e-9)


def ambiente(x, rng):
    """Microfone e quarto: eco curto, timbre torto."""
    X = np.fft.rfft(x, 2 * len(x)); f = np.fft.rfftfreq(2 * len(x), 1 / SR)
    if rng.random() < .5:
        n = int(SR * rng.uniform(.05, .35))
        h = rng.normal(size=n) * np.exp(-np.arange(n) / (n / 6.0)) * rng.uniform(.02, .12); h[0] = 1
        X = X * np.fft.rfft(h, 2 * len(x))
    k = np.interp(np.log(f + 50), np.log([50, 200, 800, 3000, 8050]), rng.normal(0, 4, 5))
    if rng.random() < .2: k = k - 25 * (f > rng.uniform(3400, 6000))
    return np.fft.irfft(X * 10 ** (k / 20))[:len(x)]


def pessoas(prep):
    """Falas de gerar.py: centenas de vozes, várias pronúncias. Devolve {classe: [(som, eventos)]} e a conversa."""
    por, conversa = {}, []
    for arq in sorted(glob.glob(f"{prep}/g_*.pkl")):
        for c, _quem, texto, y in pickle.load(open(arq, "rb")):
            d = len(y) / SR
            if not c: conversa.append((y, [])); continue
            if c == "versos": ev = [(k, t) for k, t in json.loads(texto)]
            elif c == "kamehameha": ev = [("kame", d * .42), ("ha", d * .8)]
            elif c == "kame": ev = [("kame", d * .5 if "ram" in texto or "râm" in texto else d - .06)]
            elif c == "ha": ev = [("ha", min(.2, d * .7))]
            else: ev = [({"expansao": "expansao_de_dominio"}.get(c, c), d - .06)]
            por.setdefault(c, []).append((y, ev))
    return por, conversa


def outra_voz(c, ev, rng):
    """Muda altura e pressa juntas, como acelerar uma fita: barato e dá mais vozes."""
    r = rng.uniform(.84, 1.2)
    n = int(len(c) / r)
    return np.interp(np.arange(n) * r, np.arange(len(c)), c), [(k, t / r) for k, t in ev]


def exemplo(rng, pos, neg, falas, sons, papos, conversa=()):
    n = QUADROS * SALTO
    x = np.zeros(n)
    alvo = np.zeros((QUADROS, C), np.float32); peso = np.ones((QUADROS, C), np.float32)
    t = int(rng.uniform(0, .8) * SR)
    so_fala = rng.random() < .35
    while t < n:
        if conversa and rng.random() < (.5 if so_fala else .22):
            c, ev = conversa[rng.integers(len(conversa))]; c, ev = outra_voz(c / 32768., ev, rng)
            peso[t // SALTO:(t + len(c)) // SALTO + 5, CLASSES.index("vai")] = 0
        elif papos and rng.random() < (.55 if so_fala else .2):
            f = papos[rng.integers(len(papos))]
            d = int(rng.uniform(.4, 5) * SR); i = rng.integers(0, max(1, len(f) - d))
            c = f[i:i + d] / 32768.; ev = []
            # "vai" aparece de verdade na conversa (e só vale com a Genki Dama pronta): não conta nem a favor nem contra
            peso[t // SALTO:(t + len(c)) // SALTO + 5, CLASSES.index("vai")] = 0
        elif so_fala or rng.random() < .22:
            f = falas[rng.integers(len(falas))]
            d = int(rng.uniform(.6, 6) * SR); i = rng.integers(0, max(1, len(f) - d))
            c = f[i:i + d]; c = c / (np.abs(c).max() + 1e-6) * rng.uniform(.4, 1); ev = []
        elif rng.random() < .16:
            c, ev = neg[rng.integers(len(neg))]; c = c / 32768.
        else:
            c, ev = pos[rng.integers(len(pos))]; c = c / 32768.
        c = c * 10 ** (rng.uniform(-8, 0) / 20)
        m = min(len(c), n - t)
        x[t:t + m] += c[:m]
        for nome, s in ev:
            q = int((t + s * SR) / SALTO); k = CLASSES.index(nome)
            if q >= QUADROS: continue
            peso[max(0, q - 9):q, k] = 0
            alvo[q:q + 12, k] = 1
            peso[q + 12:q + 28, k] = 0
            # a janela certa vence a borda "tanto faz"
            peso[q:q + 12, k] = 4
        t += m + int(rng.uniform(.12, 1.6) * SR)
    x = ambiente(x, rng)
    if rng.random() < .85: x += ruido(n, rng) * 10 ** (rng.uniform(-65, -24) / 20)
    if rng.random() < .25:  # som do próprio jogo vazando da caixa de som
        s = sons[rng.integers(len(sons))]; i = rng.integers(0, n); m = min(len(s), n - i)
        x[i:i + m] += s[:m] * 10 ** (rng.uniform(-35, -10) / 20)
    if rng.random() < .15:
        f = falas[rng.integers(len(falas))]; m = min(len(f), n)
        x[:m] += f[:m] / (np.abs(f).max() + 1e-6) * 10 ** (rng.uniform(-32, -16) / 20)
    x = x * 10 ** (rng.uniform(-42, 8) / 20)
    return np.clip(x, -1, 1).astype(np.float32), alvo, peso


GENTE = None  # preenchido antes de criar os trabalhadores: todos usam a mesma memória


def trabalhador(fila, semente, prep, fundo):
    os.nice(5)
    rng = np.random.default_rng(semente)
    d = pickle.load(open(f"{prep}/clipes.pkl", "rb"))
    cl, nat = d["clipes"], d["naturais"]
    grupos = {}
    neg = [c for c in cl if not c[1]]
    # equilíbrio entre golpes; gravações naturais pesam mais que robôs
    for i, c in enumerate(cl):
        if c[1]: grupos.setdefault((c[1][0][0] if len(c[1]) == 1 else "kamehameha", i < nat), []).append(c)
    nomes = sorted({g for g, _ in grupos})
    p = np.array([5.0 if g == "kamehameha" else 1.0 for g in nomes]); p /= p.sum()

    gente, conversa = GENTE
    # REFORCO=nome,nome: golpes que a rede ainda entende pouco aparecem cinco vezes mais.
    fracos = os.environ.get("REFORCO", "").split(",")
    todos = [k for k in gente for _ in range(5 if k in fracos else 3 if k in ("kamehameha", "versos") else 1)]

    class Pos:
        def __len__(s): return 1
        def __getitem__(s, _):
            if gente and rng.random() < .65:
                g = gente[todos[rng.integers(len(todos))]]; c, ev = g[rng.integers(len(g))]
                return outra_voz(c, ev, rng)
            g = grupos[(nomes[rng.choice(len(nomes), p=p)], rng.random() < .78)]
            return g[rng.integers(len(g))]
    arqs = carregar_fundo(fundo)[0]
    falas = [ler_fala(arqs[i]) for i in rng.choice(len(arqs), min(220, len(arqs)), replace=False)]
    papos = d.get("papos", [])
    sons = []
    for f in glob.glob(str(pathlib.Path(__file__).resolve().parents[2] / "src/main/resources/assets/gritodepoder/sounds/*.ogg")):
        b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True).stdout
        sons.append(np.frombuffer(b, "<i2") / 32768.)
    while True:
        fila.put([np.stack(z) for z in zip(*(exemplo(rng, Pos(), neg, falas, sons, papos, conversa) for _ in range(32)))])


# ------------------------------------------------------------------ rede (JAX)
import jax, jax.numpy as jnp
MEL = jnp.asarray(filtros_mel()); HANN = jnp.asarray(np.hanning(JANELA + 1)[:-1].astype(np.float32))


def espectro(x):
    """x: (B, n). Quadro q usa só amostras até (q+1)*SALTO: nada do futuro."""
    q = x.shape[1] // SALTO
    x = jnp.pad(x, ((0, 0), (JANELA - SALTO, 0)))
    idx = jnp.arange(q)[:, None] * SALTO + jnp.arange(JANELA)[None]
    e = jnp.abs(jnp.fft.rfft(x[:, idx] * HANN, NFFT)) ** 2
    return jnp.log(e @ MEL.T + 1e-4) * .25


def iniciar(chave):
    ks = jax.random.split(chave, 3 * len(DILAT) + 2)
    p = {"ent_w": jax.random.normal(ks[0], (MELS, CANAIS)) * MELS ** -.5, "ent_b": jnp.zeros(CANAIS)}
    for i in range(len(DILAT)):
        p[f"g{i}"] = jnp.ones(CANAIS); p[f"n{i}"] = jnp.zeros(CANAIS)
        p[f"d{i}"] = jax.random.normal(ks[3 * i + 1], (NUCLEO, CANAIS)) * NUCLEO ** -.5
        p[f"a{i}"] = jax.random.normal(ks[3 * i + 2], (CANAIS, 2 * CANAIS)) * CANAIS ** -.5; p[f"ab{i}"] = jnp.zeros(2 * CANAIS)
        p[f"b{i}"] = jax.random.normal(ks[3 * i + 3], (2 * CANAIS, CANAIS)) * .3 * (2 * CANAIS) ** -.5
    p["sai_w"] = jnp.zeros((CANAIS, C)); p["sai_b"] = jnp.full(C, -4.0)
    return p


def rede(p, mel, chave=None):
    h = mel @ p["ent_w"] + p["ent_b"]
    for i, d in enumerate(DILAT):
        z = (h - h.mean(-1, keepdims=True)) / jnp.sqrt(h.var(-1, keepdims=True) + 1e-3) * p[f"g{i}"] + p[f"n{i}"]
        z = jnp.pad(z, ((0, 0), ((NUCLEO - 1) * d, 0), (0, 0)))
        n = z.shape[1]
        s = sum(z[:, k * d:n - (NUCLEO - 1 - k) * d] * p[f"d{i}"][k] for k in range(NUCLEO))
        s = jax.nn.relu(s @ p[f"a{i}"] + p[f"ab{i}"])
        if chave is not None:
            chave, c = jax.random.split(chave); s = s * jax.random.bernoulli(c, .9, (s.shape[0], 1, s.shape[2])) / .9
        h = h + s @ p[f"b{i}"]
    return jax.nn.relu(h) @ p["sai_w"] + p["sai_b"]


def perda(p, x, y, w, chave):
    c1, c2, c3 = jax.random.split(chave, 3)
    m = espectro(x)
    # esconde faixas de frequência para a rede não depender de uma só
    ini = jax.random.randint(c2, (x.shape[0], 1, 1), 0, MELS); lar = jax.random.randint(c3, (x.shape[0], 1, 1), 0, 9)
    b = jnp.arange(MELS)[None, None]
    m = jnp.where((b >= ini) & (b < ini + lar), m.mean((1, 2), keepdims=True), m)
    l = rede(p, m, c1)
    ce = jnp.maximum(l, 0) - l * y + jnp.log1p(jnp.exp(-jnp.abs(l)))
    return (ce * w).sum() / x.shape[0] / 40


if __name__ == "__main__":
    import optax
    prep, fundo, saida, minutos = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
    GENTE = pessoas(prep)
    fila = Queue(12)
    ts = [Process(target=trabalhador, args=(fila, 10 + i, prep, fundo), daemon=True) for i in range(3)]
    [t.start() for t in ts]
    p = iniciar(jax.random.PRNGKey(0))
    if len(sys.argv) > 5:
        # Aproveita o que a rede anterior já sabe; golpes acrescentados no fim começam do zero.
        for k, v in np.load(sys.argv[5]).items():
            p[k] = jnp.asarray(v) if v.shape == p[k].shape else p[k].at[..., :v.shape[-1]].set(v)
    print("pesos:", sum(v.size for v in p.values()), flush=True)
    fim = time.time() + minutos * 60
    taxa = lambda f: 3e-3 * min(1, f * 25) * (.5 + .5 * np.cos(np.pi * min(1, f))) + 2e-5
    opt = optax.chain(optax.clip_by_global_norm(1.0), optax.scale_by_adam(b2=.98), optax.add_decayed_weights(1e-3))
    est = opt.init(p); media = p

    @jax.jit
    def passo(p, est, media, x, y, w, ch, lr):
        l, g = jax.value_and_grad(perda)(p, x, y, w, ch)
        u, est = opt.update(g, est, p)
        p = jax.tree.map(lambda a, b: a - lr * b, p, u)
        return p, est, jax.tree.map(lambda m, a: .997 * m + .003 * a, media, p), l
    ini = time.time(); n = 0; soma = []; ch = jax.random.PRNGKey(1); aviso = ini
    while time.time() < fim:
        # Cada lote vale por dois: a rede esconde pedaços diferentes a cada vez, e misturar som é o que demora.
        if n % 2 == 0: x, y, w = fila.get()
        ch, c = jax.random.split(ch)
        p, est, media, l = passo(p, est, media, x, y, w, c, taxa((time.time() - ini) / (fim - ini)))
        soma.append(float(l)); n += 1
        if time.time() - aviso > 30:
            aviso = time.time(); print(f"{(aviso-ini)/60:5.1f} min  passo {n}  perda {np.mean(soma):.4f}  fila {fila.qsize()}", flush=True); soma = []
            np.savez(saida, **{k: np.asarray(v) for k, v in media.items()})
    np.savez(saida, **{k: np.asarray(v) for k, v in media.items()})
    print("fim", n, flush=True)
    [t.terminate() for t in ts]
