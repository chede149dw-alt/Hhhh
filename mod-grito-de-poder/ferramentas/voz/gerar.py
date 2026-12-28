"""Gera falas de treino com vozes sintéticas livres (Piper): muita gente, várias pronúncias e conversa comum.

As vozes vêm de https://github.com/k2-fsa/sherpa-onnx/releases/tag/tts-models (vits-piper-*), cada uma na sua pasta.
Uso: python gerar.py <pasta_das_vozes> <voz> <semente> <segundos> <primeira_pessoa> <ultima_pessoa> <saida.pkl> [novos]
Precisa de: piper-tts, onnxruntime, scipy. Guarde uma voz inteira fora do treino para a prova.
"""
import functools, glob, json, pickle, sys, time
import numpy as np, onnxruntime as ort, scipy.signal as ss
from piper.phonemize_espeak import EspeakPhonemizer
from pronuncias import ANTIGOS, FALADO, FRASES

F = EspeakPhonemizer()


@functools.lru_cache(None)
def fonemas(t):
    return tuple("".join("".join(s) for s in F.phonemize("pt-br", t)))


class Voz:
    def __init__(s, pasta):
        a = glob.glob(pasta + "/*.onnx")[0]
        s.c = json.load(open(a + ".json"))
        o = ort.SessionOptions(); o.intra_op_num_threads = o.inter_op_num_threads = 1
        s.s = ort.InferenceSession(a, o, providers=["CPUExecutionProvider"])
        s.m = s.c["phoneme_id_map"]; s.sr = s.c["audio"]["sample_rate"]

    def falar(s, texto, duracao=1., variacao=.667, ritmo=.8, quem=0, pontua="!"):
        ids = [1, 0]
        for ch in fonemas(texto + pontua):
            if ch in s.m: ids += [s.m[ch][0], 0]
        ids.append(2)
        e = {"input": np.array([ids], np.int64), "input_lengths": np.array([len(ids)], np.int64),
             "scales": np.array([variacao, duracao, ritmo], np.float32)}
        if s.c["num_speakers"] > 1: e["sid"] = np.array([quem], np.int64)
        y = s.s.run(None, e)[0].squeeze()
        if s.sr != 16000: y = ss.resample_poly(y, 16000, s.sr)
        q = np.flatnonzero(np.abs(y) > np.abs(y).max() * .03); y = y[q[0]:q[-1] + 1]
        return (y / np.abs(y).max() * .9).astype(np.float32)


if __name__ == "__main__":
    pasta, voz, semente, segundos, ini, fim, saida = sys.argv[1:8]
    z = Voz(f"{pasta}/vits-piper-{voz}"); r = np.random.default_rng(int(semente)); ini, fim = int(ini), int(fim)
    o = []; t0 = time.time(); i = 0
    # Oitavo argumento: "novos" ou uma lista de nomes separados por vírgula, para completar o que já foi gerado.
    quais = sys.argv[8] if len(sys.argv) > 8 else ""
    classes = [c for c in FALADO if not quais or (c not in ANTIGOS if quais == "novos" else c in quais.split(","))]
    while time.time() - t0 < float(segundos):
        if i % 4 == 3: c, t = "", FRASES[r.integers(len(FRASES))]
        else: c = classes[r.integers(len(classes))]; t = FALADO[c][r.integers(len(FALADO[c]))]
        if c.startswith(("trovao_", "abismo_")) and r.random() < .5:
            # Dois a quatro versos emendados pela mesma pessoa; o texto guarda onde cada um termina.
            quem = int(r.integers(ini, fim)) if fim > ini else 0; ritmo = float(np.exp(r.uniform(np.log(.65), np.log(1.3))))
            nome = c[:-2]; a = int(r.integers(1, 5)); n = 0; pedacos = []; fins = []
            for v in range(a, min(6, a + int(r.integers(2, 5)))):
                w = FALADO[f"{nome}_{v}"]
                y = z.falar(w[r.integers(len(w))], ritmo, .8, .9, quem, "," if v < 5 else "!")
                if n + len(y) > 16000 * 7: break
                pedacos.append(y); n += len(y); fins.append((f"{nome}_{v}", n / 16000 - .06))
                vao = np.zeros(int(r.uniform(0, .35) * 16000), np.float32); pedacos.append(vao); n += len(vao)
            if not pedacos: continue
            o.append(("versos", quem, json.dumps(fins), (np.concatenate(pedacos) * 32000).astype(np.int16)))
            continue
        # Nome pela metade conta como conversa: não pode soltar o golpe.
        if c and r.random() < .06: c, t = "", t.split()[0] if len(t.split()) > 2 else t[:max(3, len(t) // 2)]
        i += 1
        dur = float(np.exp(r.uniform(np.log(.6), np.log(1.7)))) if c else float(r.uniform(.7, 1.3))
        quem = int(r.integers(ini, fim)) if fim > ini else 0
        y = z.falar(t, dur, float(r.uniform(.4, 1.)), float(r.uniform(.5, 1.1)), quem, "!" if r.random() < .6 else ".")
        if len(y) < 16000 * 4: o.append((c, quem, t, (y * 32000).astype(np.int16)))
    pickle.dump(o, open(saida, "wb"))
    print(voz, len(o), "falas,", round(sum(len(x[3]) for x in o) / 16000), "s de som")
