"""Mixagem do episódio: voz + efeitos sonoros sintetizados + trilha sombria.
Uso: python3 sons.py mixagem.json saida.wav
Tudo é gerado aqui com numpy (sem bancos de som de terceiros)."""
import json, sys, wave
import numpy as np

SR = 48000
rng = np.random.default_rng(7)


def t_(d):
    return np.arange(int(d * SR)) / SR


def env(n, a=0.005, d=0.3, curva=4.0):
    """envelope ataque linear + queda exponencial (d = tempo até ~-35 dB)"""
    t = np.arange(n) / SR
    e = np.exp(-curva * t / max(d, 1e-3))
    na = max(1, int(a * SR))
    e[:na] *= np.linspace(0, 1, na)
    return e


def fft_filtro(x, lo=0, hi=SR / 2, suave=1.3):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo > 0:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** (2 * suave))
    if hi < SR / 2:
        m *= 1 / (1 + (f / hi) ** (2 * suave))
    return np.fft.irfft(X * m, len(x))


def stft_mascara(x, mascara_fn, n=2048, hop=512):
    """filtro que muda no tempo: mascara_fn(tempo_s, freqs) -> ganho"""
    w = np.hanning(n)
    out = np.zeros(len(x) + n)
    norm = np.zeros(len(x) + n)
    f = np.fft.rfftfreq(n, 1 / SR)
    xp = np.concatenate([x, np.zeros(n)])
    for i in range(0, len(x), hop):
        seg = xp[i:i + n] * w
        S = np.fft.rfft(seg) * mascara_fn(i / SR, f)
        out[i:i + n] += np.fft.irfft(S, n) * w
        norm[i:i + n] += w ** 2
    return (out / np.maximum(norm, 1e-6))[:len(x)]


def banda(fc, larg):
    return lambda f: np.exp(-0.5 * ((np.log2(np.maximum(f, 1) / fc)) / larg) ** 2)


def eco(x, dur=1.6, mix=0.25, brilho=6000):
    """reverb simples: convolução com ruído decaindo"""
    ir = rng.standard_normal(int(dur * SR)) * np.exp(-6 * t_(dur) / dur)
    ir = fft_filtro(ir, 200, brilho)
    ir /= np.sqrt(np.sum(ir ** 2)) + 1e-9
    n = len(x) + len(ir)
    y = np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(ir, n), n)[:len(x) + len(ir)]
    seco = np.concatenate([x, np.zeros(len(ir))])
    return seco * (1 - mix) + y * mix


def norm(x, pico=0.9):
    return x * (pico / (np.max(np.abs(x)) + 1e-9))


def ruido(d):
    return rng.standard_normal(int(d * SR))


# ---------------- efeitos ----------------
def whoosh(d=0.55):
    x = ruido(d)
    fc = lambda tt: 300 * (12 ** (tt / d))
    y = stft_mascara(x, lambda tt, f: banda(fc(tt), 0.7)(f))
    e = np.sin(np.pi * np.clip(t_(d) / d, 0, 1)) ** 2
    return norm(y * e, 0.7)


def impacto():
    d = 1.4
    t = t_(d)
    sub = np.sin(2 * np.pi * (70 * t - 20 * t ** 2)) * env(len(t), 0.002, 0.5)
    crack = fft_filtro(ruido(d), 1500, 9000) * env(len(t), 0.001, 0.06)
    corpo = fft_filtro(ruido(d), 80, 900) * env(len(t), 0.002, 0.35)
    y = np.tanh(2.5 * (sub * 1.0 + corpo * 0.8 + crack * 0.6))
    return norm(eco(y, 1.4, 0.3), 0.95)


def estrondo():
    d = 2.6
    t = t_(d)
    ronco = fft_filtro(ruido(d), 25, 220) * env(len(t), 0.05, 2.0, 3)
    pedras = np.zeros(len(t))
    for _ in range(40):
        i = int(rng.uniform(0.05, 2.0) * SR)
        k = int(0.04 * SR)
        if i + k < len(t):
            pedras[i:i + k] += fft_filtro(rng.standard_normal(k), 600, 5000) * env(k, 0.001, 0.03) * rng.uniform(0.2, 0.7)
    boom = np.sin(2 * np.pi * 42 * t) * env(len(t), 0.01, 1.0)
    return norm(np.tanh(1.8 * (ronco * 1.4 + boom * 0.8 + pedras * 0.5)), 0.9)


def pop():
    d = 0.18
    t = t_(d)
    y = np.sin(2 * np.pi * (380 * t + 2200 * t ** 2)) * env(len(t), 0.002, 0.08)
    y += fft_filtro(ruido(d), 2000, 8000) * env(len(t), 0.001, 0.01) * 0.3
    return norm(y, 0.6)


def brilho():
    d = 1.2
    t = t_(d)
    y = np.zeros(len(t))
    for k, f in enumerate([2093, 2637, 3136, 4186, 5274]):
        y += np.sin(2 * np.pi * f * t + k) * env(len(t), 0.01 + k * 0.04, 0.9) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t + k))
    return norm(eco(y, 1.0, 0.35), 0.35)


def rachadura():
    d = 1.0
    y = np.zeros(int(d * SR))
    for k in range(70):
        tt = (k / 70) ** 0.6 * 0.9
        i = int(tt * SR)
        n = int(rng.uniform(0.004, 0.02) * SR)
        if i + n < len(y):
            y[i:i + n] += fft_filtro(rng.standard_normal(n), 800, 7000) * env(n, 0.0005, n / SR * 0.6) * rng.uniform(0.3, 1.0)
    y += fft_filtro(ruido(d), 60, 400) * np.linspace(0.05, 0.4, len(y))
    return norm(y, 0.7)


def rugido():
    d = 1.9
    t = t_(d)
    f = 52 + 6 * np.sin(2 * np.pi * 5.5 * t) + rng.standard_normal(len(t)).cumsum() * 0.0004
    fase = 2 * np.pi * np.cumsum(f) / SR
    serra = sum(np.sin(fase * k) / k for k in range(1, 18))
    y = stft_mascara(serra + 0.4 * ruido(d), lambda tt, fr: banda(380, 0.9)(fr) + 0.6 * banda(900, 0.6)(fr))
    e = np.clip(t / 0.35, 0, 1) * np.clip((d - t) / 0.6, 0, 1)
    return norm(eco(np.tanh(2 * y) * e, 1.8, 0.35), 0.85)


def magia():
    d = 1.4
    t = t_(d)
    y = np.zeros(len(t))
    for k in range(6):
        f0 = 300 * 2 ** (k * 0.5)
        y += np.sin(2 * np.pi * np.cumsum(f0 * (1 + 1.5 * t / d)) / SR + k) * 0.3
    y *= np.sin(np.pi * np.clip(t / d, 0, 1))
    y += whoosh(d)[:len(t)] * 0.6
    return norm(eco(y, 1.6, 0.4), 0.6)


def dano():
    d = 0.32
    t = t_(d)
    f = 900 * (1 - 0.7 * t / d)
    q = np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR))
    return norm(fft_filtro(q, 100, 5000) * env(len(t), 0.002, 0.25, 2.5), 0.4)


def ding():
    d = 1.6
    t = t_(d)
    y = sum(a * np.sin(2 * np.pi * f * t) * env(len(t), 0.002, d * (1.0 - 0.2 * i)) for i, (f, a) in enumerate([(1318, 1), (2637, 0.45), (3951, 0.2), (1975, 0.3)]))
    return norm(eco(y, 1.2, 0.3), 0.5)


def grave():
    d = 2.2
    t = t_(d)
    y = np.sin(2 * np.pi * (48 * t - 4 * t ** 2)) * env(len(t), 0.02, 1.6, 3)
    y += fft_filtro(ruido(d), 30, 160) * env(len(t), 0.05, 1.0) * 0.5
    return norm(eco(np.tanh(1.5 * y), 2.0, 0.3), 0.9)


def rasgo():
    d = 0.45
    n = int(d * SR)
    y = np.zeros(n)
    for k in range(120):
        i = int((k / 120) ** 0.8 * 0.38 * SR)
        m = int(rng.uniform(0.002, 0.008) * SR)
        if i + m < n:
            y[i:i + m] += fft_filtro(rng.standard_normal(m), 1500, 9000) * rng.uniform(0.2, 1.0)
    y += fft_filtro(ruido(d), 2500, 8000) * env(n, 0.01, 0.3) * 0.4
    return norm(y, 0.6)


SONS = dict(rasgo=rasgo, whoosh=whoosh, impacto=impacto, estrondo=estrondo, pop=pop, brilho=brilho, rachadura=rachadura,
            rugido=rugido, magia=magia, dano=dano, ding=ding, grave=grave)
GANHO = dict(rasgo=0.5, whoosh=0.5, impacto=0.9, estrondo=0.7, pop=0.5, brilho=0.45, rachadura=0.5, rugido=0.55, magia=0.45, dano=0.35, ding=0.45, grave=0.6)


# ---------------- trilha ----------------
def trilha(d, bpm=84):
    """trilha sombria: pad em ré menor, baixo, batida de tambor grave e arpejo de caixinha"""
    t = t_(d)
    beat = 60 / bpm
    acordes = [[50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52]]  # Dm Bb Gm A (midi)
    mf = lambda m: 440 * 2 ** ((m - 69) / 12)
    compasso = beat * 4
    pad = np.zeros(len(t)); baixo = np.zeros(len(t)); arp = np.zeros(len(t)); bumbo = np.zeros(len(t))
    for c in range(int(d / compasso) + 1):
        ac = acordes[c % 4]
        i0 = int(c * compasso * SR); n = int(compasso * SR * 1.25)
        if i0 >= len(t):
            break
        n = min(n, len(t) - i0)
        tt = np.arange(n) / SR
        e = np.clip(tt / 0.4, 0, 1) * np.clip((compasso * 1.25 - tt) / 0.5, 0, 1)
        for m in ac:
            for dt in (-0.12, 0.12):
                fr = mf(m + 12) * 2 ** (dt / 12)
                pad[i0:i0 + n] += sum(np.sin(2 * np.pi * fr * k * tt) / k for k in range(1, 7)) * e * 0.12
        baixo[i0:i0 + n] += np.sin(2 * np.pi * mf(ac[0] - 12) * tt) * e * 0.5
        # arpejo
        for k in range(8):
            j = i0 + int(k * beat / 2 * SR); nn = int(0.6 * SR)
            if j + nn >= len(t):
                break
            m = ac[[0, 1, 2, 1][k % 4]] + 24
            ta = np.arange(nn) / SR
            arp[j:j + nn] += (np.sin(2 * np.pi * mf(m) * ta) + 0.3 * np.sin(4 * np.pi * mf(m) * ta)) * env(nn, 0.003, 0.35) * 0.18
        # bumbo no 1 e no 3
        for k in (0, 2):
            j = i0 + int(k * beat * SR); nn = int(0.5 * SR)
            if j + nn >= len(t):
                break
            ta = np.arange(nn) / SR
            bumbo[j:j + nn] += np.sin(2 * np.pi * (65 * ta - 40 * ta ** 2)) * env(nn, 0.002, 0.35) * 0.9
    pad = fft_filtro(pad, 80, 1800)
    mix = pad * 0.9 + baixo * 0.6 + eco(arp, 2.0, 0.45)[:len(t)] + bumbo * 0.8
    fade = np.clip(t / 1.0, 0, 1) * np.clip((d - t) / 1.5, 0, 1)
    return norm(mix * fade, 0.9)


def ler_wav(arq):
    with wave.open(arq) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float64) / 32768
        if w.getnchannels() == 2:
            x = x.reshape(-1, 2).mean(1)
    return x


def main():
    cfg = json.load(open(sys.argv[1]))
    total = cfg['total'] + 0.1
    n = int(total * SR)
    voz = np.zeros(n); sfx = np.zeros(n)
    cache = {}
    for p in cfg['planos']:
        i0 = int(p['inicio'] * SR)
        if p.get('voz'):
            v = ler_wav(p['voz'])
            v = fft_filtro(v, 90, 9000)
            v = v / (np.sqrt(np.mean(v ** 2)) + 1e-9) * 0.12  # nível ~ -18 dBFS RMS
            i = i0 + int(0.03 * SR)
            k = min(len(v), n - i)
            voz[i:i + k] += v[:k]
        for s in p.get('sons', []):
            nome = s['som']
            if nome not in cache:
                cache[nome] = SONS[nome]() * GANHO[nome]
            x = cache[nome]
            i = i0 + int(s['t'] * SR)
            k = min(len(x), n - i)
            if k > 0:
                sfx[i:i + k] += x[:k]
    voz = eco(voz, 0.9, 0.12, 5000)[:n]
    mus = trilha(total)
    # ducking: trilha abaixa quando há voz
    nivel = np.convolve(np.abs(voz), np.ones(4800) / 4800, mode='same')
    duck = 1 - 0.55 * np.clip(nivel / 0.06, 0, 1)
    duck = np.convolve(duck, np.ones(9600) / 9600, mode='same')
    mix = voz * 1.0 + sfx * 0.8 + mus * 0.22 * duck
    mix = np.tanh(mix * 1.1) * 0.92
    est = np.stack([mix, mix], 1)
    with wave.open(sys.argv[2], 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(est, -1, 1) * 32767).astype(np.int16).tobytes())
    print('áudio ok', round(total, 2), 's')


if __name__ == '__main__':
    main()
