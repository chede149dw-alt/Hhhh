"""Copia um cenário pronto, bloco por bloco, para gravar no Minecraft exatamente o mundo que o Blender monta."""
import sys
from pathlib import Path
def igual(comandos, raio, hora, carrega):
    sys.path.insert(0, str(Path(__file__).parent / 'blender')); import mundo as M
    n = raio * 2 + 1; M.X0 = M.Z0 = -raio; M.NX = M.NZ = n; W = M.Mundo(comandos); C = [f'{a}[' + ','.join('='.join(q) for q in p) + ']' if p else a for a, p in W.nomes]; P = [f'carregar {carrega}', f'time set {hora}', 'weather clear', 'kill @e[type=!player]']
    for y in range(3, W.g.shape[1]):
        for z in range(n):
            l = W.g[:, y, z]; c = [0] + [i for i in range(1, n) if l[i] != l[i - 1]] + [n]
            for a, b in zip(c, c[1:]):
                if l[a] and not (y == 3 and C[l[a]] == 'grass_block'): P.append(f'fill {a - raio} {y - 64} {z - raio} {b - raio - 1} {y - 64} {z - raio} {C[l[a]]}' if b - a > 1 else f'setblock {a - raio} {y - 64} {z - raio} {C[l[a]]}')
    return P + ['gamemode spectator @a', 'kill @e[type=item]']
