"""Passo 3: prova com vozes que ficaram FORA do treino, em condições fáceis e difíceis, e fala comum.

Uso: python avaliar.py <rede.npz> <pasta_falas> <pasta_fleurs> [pasta_preparada]
"""
import sys, collections, glob
import numpy as np, jax, jax.numpy as jnp
import treinar as T
from preparar import CLASSES, SR, TESTE, SIMPLES, ler
from marcas import M, N, NOVOS

LIMIAR = {"kame": .5, "ha": .7, "vai": .6}
PADRAO = .55
SEGUIDOS = {"kame": 3, "ha": 8, "vai": 3}  # quadros de 20 ms
SEGUIDOS_PADRAO, DESCANSO = 7, 40


def eventos(prob):
    """O mesmo que o jogo faz: chance alta por alguns quadros seguidos = golpe."""
    ev = []; seg = np.zeros(len(CLASSES), int); trava = np.zeros(len(CLASSES), int); kame = -10 ** 6
    for q, linha in enumerate(prob):
        for k, c in enumerate(CLASSES):
            seg[k] = seg[k] + 1 if linha[k] > LIMIAR.get(c, PADRAO) else 0
            if seg[k] == SEGUIDOS.get(c, SEGUIDOS_PADRAO) and q >= trava[k]:
                trava[k] = q + DESCANSO
                if c == "ha" and q - kame > 400: continue  # HA só vale com Kamehameha carregando
                if c == "vai": continue                     # idem para a Genki Dama; contado à parte
                if c == "kame": kame = q
                if c == "ha": kame = -10 ** 6
                ev.append(((q + 1) * .02, c))
    return ev


if __name__ == "__main__":
    p = {k: jnp.asarray(v) for k, v in np.load(sys.argv[1]).items()}
    prever = jax.jit(lambda x: jax.nn.sigmoid(T.rede(p, T.espectro(x))))

    def rodar(x):
        n = (len(x) // 160000 + 1) * 160000
        return np.asarray(prever(jnp.asarray(np.pad(x, (0, n - len(x)))[None], jnp.float32)))[0][:len(x) // 320]

    rng = np.random.default_rng(5)
    cond = {"limpo": lambda x: x, "baixinho": lambda x: x * .05, "estourado": lambda x: np.clip(x * 6, -1, 1),
            "ruído": lambda x: x * .5 + T.ruido(len(x), rng) * .02, "eco+ruído": lambda x: T.ambiente(x, rng) * .5 + T.ruido(len(x), rng) * .01}
    for grupo, nomes in (("TESTE (nunca ouvidas)", TESTE), ("treino", [n for n in M if n not in TESTE])):
        print("==", grupo)
        for nc, f in cond.items():
            ok, tot, falsos, det = collections.Counter(), collections.Counter(), 0, []
            for n in nomes:
                m = M[n]; x = f(ler(f"{sys.argv[2]}/{n}.wav"))
                ev = eventos(rodar(np.concatenate([x, np.zeros(SR)])))
                espera = [("kame", m[0][0], m[0][1]), ("ha", m[0][0] + .6 * (m[0][1] - m[0][0]), m[0][1] + .4), ("kame", m[1][0], m[3][0] + .3), ("ha", m[5][0], m[5][1] + .4),
                          ("kame", m[12][0], m[13][0] + .5), ("ha", m[14][0], m[14][1] + .4)]
                espera += [(c, m[i][0] + .3 * (m[i][1] - m[i][0]), m[i][1] + .5) for c, i in SIMPLES.items() if c != "vai"]
                usados = set()
                for j, (c, a, b) in enumerate(espera):
                    tot[c] += 1
                    h = [i for i, (t, k) in enumerate(ev) if k == c and a <= t <= b and i not in usados]
                    if h: ok[c] += 1; usados.add(h[0])
                    else: det.append(f"{n}:{c}@{a:.1f}")
                extra = [e for i, e in enumerate(ev) if i not in usados]
                falsos += len(extra); det += [f"{n}:+{c}@{t:.1f}" for t, c in extra]
                if n in N:
                    ev = eventos(rodar(np.concatenate([f(ler(f"{sys.argv[2]}/{n}_2.wav")), np.zeros(SR)]))); usados = set()
                    for c, (a, b) in zip(NOVOS, N[n]):
                        tot[c] += 1
                        h = [i for i, (t, k) in enumerate(ev) if k == c and a + .3 * (b - a) <= t <= b + .5]
                        if h: ok[c] += 1; usados.add(h[0])
                        else: det.append(f"{n}:{c}")
                    extra = [e for i, e in enumerate(ev) if i not in usados]
                    falsos += len(extra); det += [f"{n}:+{c}@{t:.1f}" for t, c in extra]
            print(f"  {nc:10} acertos {sum(ok.values())}/{sum(tot.values())}  sobrando {falsos}  ", " ".join(det)[:600])
    fala = T.carregar_fundo(sys.argv[3])[1]
    seg, cont = 0, collections.Counter()
    for a in fala:
        x = T.ler_fala(a); x = x / (np.abs(x).max() + 1e-6) * .7; seg += len(x) / SR
        cont.update(c for _, c in eventos(rodar(x)))
    print(f"== fala comum (reserva): {seg/60:.0f} min, golpes sem querer: {dict(cont)}")
    # Conversa empolgada: papo.wav e prova_papo_* ficam fora do treino; papo_* entram nele.
    for a in sorted(glob.glob(f"{sys.argv[2]}/*papo*.wav")):
        print("== papo", a.split("/")[-1], [(round(t, 1), c) for t, c in eventos(rodar(ler(a)))])
