"""Passo 4: grava os pesos no formato do mod e um exemplo com o resultado esperado, para o teste do Java.

Uso: python exportar.py <rede.npz> <fala_de_teste.wav>
"""
import pathlib, struct, sys
import numpy as np, jax, jax.numpy as jnp
import treinar as T
from preparar import ler

RAIZ = pathlib.Path(__file__).resolve().parents[2]
p = dict(np.load(sys.argv[1]))
tudo = {**p, "mel": T.filtros_mel(), "dilat": np.array(T.DILAT, np.float32)}
with open(RAIZ / "src/main/resources/assets/gritodepoder/voz.bin", "wb") as f:
    f.write(struct.pack(">ii", 0x47524954, len(tudo)))
    for k, v in tudo.items():
        f.write(struct.pack(">H", len(k)) + k.encode() + struct.pack(">i", v.size) + np.asarray(v, ">f4").tobytes())
x = ler(sys.argv[2])[:int(8.6 * 16000)].astype(np.float32)
pr = np.asarray(jax.nn.sigmoid(T.rede({k: jnp.asarray(v) for k, v in p.items()}, T.espectro(jnp.asarray(x)[None]))))[0]
d = RAIZ / "src/test/resources"; d.mkdir(parents=True, exist_ok=True)
with open(d / "referencia.bin", "wb") as f:
    f.write(struct.pack(">iii", len(x), *pr.shape) + np.round(x * 32768).clip(-32768, 32767).astype(">i2").tobytes() + pr.astype(">f4").tobytes())
print("exportado", sum(v.size for v in tudo.values()), "números")
