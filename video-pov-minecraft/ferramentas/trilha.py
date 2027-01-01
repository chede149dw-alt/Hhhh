"""Trilha de verdade: escreve a partitura por código e toca com instrumentos gravados (fluidsynth + FluidR3_GM, licença MIT: livre para vídeo monetizado).

    tr = Trilha(108.0, semente)
    p = tr.parte(inicio, fim, bpm, vol=.1, corta=False)      # um pedaço com andamento próprio; corta=True para seco no fim
    p.toca('piano', compasso_em_tempos, nota_midi, duracao_em_tempos, forca)
    tr.grava(pasta / 'musica.wav', falas)                    # estéreo; abaixa sozinha quando alguém fala
Instalar: apt-get install fluidsynth fluid-soundfont-gm"""
import random, struct, subprocess, tempfile, wave
from pathlib import Path
import numpy as np
SR = 48000; SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'
INST = dict(piano=0, celesta=8, sinos=9, caixinha=10, xilofone=13, violao=24, baixo=32, violino=40, viola=41, cello=42, contrabaixo=43, tremolo=44, pizz=45, harpa=46, timpano=47, cordas=48, cordas_l=49, coro=52, metal=61, trompa=60, fagote=70, clarinete=71, flauta=73, madeira=115)
N = {n: i for i, n in enumerate(('C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'))}
def nt(s): return s if isinstance(s, int) else N[s[:-1]] + 12 * (int(s[-1]) + 1)          # 'A4' -> 69
class Parte:
    def __init__(s, ini, fim, bpm, vol, corta, r): s.ini, s.fim, s.bpm, s.vol, s.corta, s.r, s.ev, s.can = ini, fim, bpm, vol, corta, r, [], {}
    def canal(s, inst, pan):
        if inst not in s.can:
            c = [q for q in range(16) if q != 9][len(s.can)]; s.can[inst] = c; s.ev += [(0, 0, bytes([0xC0 | c, INST[inst]])), (0, 0, bytes([0xB0 | c, 10, pan])), (0, 0, bytes([0xB0 | c, 91, 62]))]
        return s.can[inst]
    def toca(s, inst, tempo, notas, dur, forca=70, pan=None):
        c = s.canal(inst, pan if pan is not None else dict(piano=60, celesta=78, caixinha=70, cello=80, violino=44, viola=74, flauta=54, clarinete=50, fagote=76, pizz=58, harpa=40, xilofone=84, violao=46).get(inst, 64)); seg = 60 / s.bpm
        for i, n in enumerate(notas if isinstance(notas, (list, tuple)) else [notas]):
            if n is None: continue
            t = max(0, tempo * seg + s.r.gauss(0, .007) + i * (.012 if inst in ('piano', 'harpa', 'violao') else 0)); v = max(8, min(120, int(forca * s.r.uniform(.92, 1.07))))
            if s.ini + t >= s.fim: continue
            s.ev += [(t, 2, bytes([0x90 | c, nt(n), v])), (min(t + dur * seg, s.fim - s.ini), 1, bytes([0x80 | c, nt(n), 0]))]
    def linha(s, inst, tempo, seq, forca=70, liga=.95):
        """seq = [(nota ou None, duração), ...] uma atrás da outra"""
        for n, d in seq: s.toca(inst, tempo, n, d * liga, forca); tempo += d
        return tempo
    def volume(s, inst, *ks):
        """crescendo e diminuendo: (tempo em segundos do pedaço, 0 a 127)"""
        c = s.canal(inst, 64)
        for (a, x), (b, y) in zip(ks, ks[1:]):
            for i in range(int((b - a) * 12) + 1): u = i / max(1, int((b - a) * 12)); s.ev.append((a + (b - a) * u, 0, bytes([0xB0 | c, 11, max(0, min(127, int(x + (y - x) * u)))])))
    def som(s):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); s.ev.sort(key=lambda e: (e[0], e[1])); b = b'\x00\xff\x51\x03' + (500000).to_bytes(3, 'big'); ant = 0
            for t, _, m in s.ev:
                k = round(t * 960); x = k - ant; ant = k; v = [x & 127]; x >>= 7
                while x: v.append(x & 127 | 128); x >>= 7
                b += bytes(reversed(v)) + m
            b += b'\x00\xff\x2f\x00'; (d / 'a.mid').write_bytes(b'MThd' + struct.pack('>IHHH', 6, 0, 1, 480) + b'MTrk' + struct.pack('>I', len(b)) + b)
            subprocess.run(['fluidsynth', '-ni', '-g', '.5', '-r', str(SR), '-o', 'synth.reverb.room-size=0.62', '-o', 'synth.reverb.width=0.9', '-o', 'synth.reverb.level=0.55', '-o', 'synth.chorus.active=0', '-F', str(d / 'a.wav'), SF, str(d / 'a.mid')], check=True, capture_output=True)
            with wave.open(str(d / 'a.wav')) as w: x = np.frombuffer(w.readframes(w.getnframes()), '<i2').reshape(-1, 2) / 32768
        f = np.abs(x).max(1); f = f[f > .004]; return x * s.vol / (np.sqrt(np.mean(f ** 2)) + 1e-9) if len(f) else x
class Trilha:
    def __init__(s, dur, semente=5): s.dur = dur; s.r = random.Random(semente); s.partes = []
    def parte(s, ini, fim, bpm, vol=.1, corta=False): p = Parte(ini, fim, bpm, vol, corta, s.r); s.partes.append(p); return p
    def grava(s, arq, falas=(), abaixa=.52):
        o = np.zeros((int((s.dur + 6) * SR), 2))
        for p in s.partes:
            x = p.som(); i = int(p.ini * SR); n = min(len(x), len(o) - i, int((p.fim - p.ini + (.09 if p.corta else 2.4)) * SR)); x = x[:n].copy(); k = int((.08 if p.corta else 2.0) * SR); x[-k:] *= np.linspace(1, 0, k)[:, None] ** 1.5; o[i:i + n] += x
        t = np.arange(len(o)) / SR; g = np.ones(len(o))
        for a, b in falas: g = np.minimum(g, 1 - abaixa * np.clip(np.minimum((t - a + .18) / .18, (b + .35 - t) / .35), 0, 1))
        o = np.tanh(o * g[:, None] * 1.1)[:int(s.dur * SR)]; o[-2400:] *= np.linspace(1, 0, 2400)[:, None]
        with wave.open(str(arq), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o * 32767).astype('<i2').tobytes())
# ---------------------------------------------------------------- músicas prontas
def _acordes(p, n, ac, inst, forca, comp=4):
    for i in range(n): p.toca(inst, i * comp, ac[i % len(ac)], comp * .98, forca)
def pronta(arq, dur, trechos, falas=()):
    """trechos = [(começo, fim, clima)]; climas: alegre, doce, suspense, correria. Música original, pode usar em vídeo monetizado"""
    tr = Trilha(dur); I, IV, V_, VI = ['C4', 'E4', 'G4'], ['C4', 'F4', 'A4'], ['B3', 'D4', 'G4'], ['C4', 'E4', 'A4']; BX = dict(zip(map(tuple, (I, IV, V_, VI)), ('C3', 'F2', 'G2', 'A2')))
    for a, b, clima in trechos:
        b = min(b, dur); bpm = dict(alegre=112, doce=76, suspense=84, correria=152)[clima]; p = tr.parte(a, b, bpm, .075, clima != 'doce'); n = int((b - a) * bpm / 240) + 1
        if clima in ('alegre', 'correria'):
            ac = [I, VI, IV, V_]; mel = [('G4', 1), ('E4', .5), ('G4', .5), ('A4', 1), ('G4', 1), ('E4', 1), ('C4', .5), ('D4', .5), ('E4', 2), ('F4', 1), ('A4', .5), ('G4', .5), ('F4', 1), ('E4', 1), ('D4', 1), ('G4', .5), ('F4', .5), ('D4', 2)]
            for i in range(n):
                c = ac[i % 4]
                for q in range(4): p.toca('contrabaixo' if clima == 'correria' else 'pizz', 4 * i + q, BX[tuple(c)] if q % 2 == 0 else c[0], .4, 78); p.toca('pizz' if clima == 'alegre' else 'madeira', 4 * i + q + .5, c, .3, 52)
            for r in range(n // 4 + 1): p.linha('xilofone' if clima == 'correria' else 'clarinete', 16 * r, mel, 74)
            if clima == 'correria': _acordes(p, n, [c[:] for c in ac], 'cordas', 46)
        elif clima == 'doce':
            ac = [I, VI, IV, V_]; _acordes(p, n, ac, 'cordas_l', 44)
            for i in range(n): c = ac[i % 4]; [p.toca('caixinha', 4 * i + q * .5, nt(c[(0, 1, 2, 1, 0, 2, 1, 2)[q]]) + 12, .9, 60) for q in range(8)]; p.toca('piano', 4 * i, BX[tuple(c)], 3.8, 50)
        else:
            _acordes(p, n, [['A3', 'C4', 'E4'], ['G#3', 'B3', 'E4'], ['A3', 'C4', 'F4'], ['G#3', 'B3', 'D4']], 'tremolo', 50)
            for i in range(n * 2): p.toca('pizz', 2 * i, 'A2', .4, 70); p.toca('pizz', 2 * i + 1.5, ('E3', 'F3')[i % 2], .3, 52)
    tr.grava(arq, falas)
