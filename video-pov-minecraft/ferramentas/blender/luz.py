"""Luz de cinema para um cômodo: sol pela janela, céu, lanternas e a luz que bate nas coisas e volta colorida.
Calcula uma vez por estado do cenário (dia, noite, parede quebrada...) seguindo raios pela grade de blocos; o Blender só mostra."""
import numpy as np, math
import mundo
N6 = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); ORI = np.array((mundo.X0, mundo.Y0, mundo.Z0), float)
def anda(O, p, d, maxd=48.):
    """segue muitos raios pela grade: devolve (bateu, bloco, face por onde entrou, distância)"""
    n = len(p); q = p - ORI; c = np.floor(q).astype(np.int32); s = np.where(d >= 0, 1, -1).astype(np.int32); inv = 1 / np.where(np.abs(d) < 1e-9, 1e-9, np.abs(d)); tm = np.where(d >= 0, c + 1 - q, q - c) * inv
    bat = np.zeros(n, bool); cel = np.zeros((n, 3), np.int32); fac = np.zeros(n, np.int8); dis = np.full(n, maxd); i = np.arange(n); lim = np.array(O.shape)
    while len(i):
        ax = np.argmin(tm, 1); r = np.arange(len(i)); t = tm[r, ax]; c[r, ax] += s[r, ax]; tm[r, ax] += inv[r, ax]; fora = (t > maxd) | (c[r, ax] < 0) | (c[r, ax] >= lim[ax]); ok = ~fora; h = np.zeros(len(i), bool); h[ok] = O[c[ok, 0], c[ok, 1], c[ok, 2]]
        if h.any(): k = i[h]; bat[k] = True; cel[k] = c[h]; fac[k] = ax[h] * 2 + (s[h, ax[h]] > 0); dis[k] = t[h]
        v = ok & ~h; i, c, s, inv, tm = i[v], c[v], s[v], inv[v], tm[v]
    return bat, cel, fac, dis
def leque(n):
    """n direções bem espalhadas na meia esfera (mais no meio, como a luz difusa pede)"""
    k = np.arange(n) + .5; r = np.sqrt(k / n); a = k * 2.399963; return np.stack([r * np.cos(a), r * np.sin(a), np.sqrt(1 - r * r)], 1)
def base(nor):
    a = np.where(np.abs(nor[:, :1]) < .9, np.array([[1., 0, 0]]), np.array([[0, 1., 0]])); t = np.cross(nor, a); t /= np.linalg.norm(t, axis=1, keepdims=True); return t, np.cross(nor, t)
class Quarto:
    def __init__(s, O, alb, brilho, caixa, sol, cor_sol, ceu, lamp, k_lamp=1.):
        """O blocos cheios · alb cor média de cada célula · caixa (x0,y0,z0,x1,y1,z1) do cômodo · sol direção · lamp [(pos, força, cor)]"""
        s.O, s.alb, s.cx, s.sol, s.cs, s.ceu = O, alb, np.array(caixa, float), np.array(sol, float) / np.linalg.norm(sol), np.array(cor_sol, float), np.array(ceu, float); s.lamp = [(np.array(p, float), f * k_lamp, np.array(c, float)) for p, f, c in lamp]
        lo, hi = (np.floor(s.cx[:3]) - ORI - 1).astype(int), (np.ceil(s.cx[3:]) - ORI + 1).astype(int); sub = np.argwhere(O[lo[0]:hi[0], lo[1]:hi[1], lo[2]:hi[2]]) + lo; s.B = np.zeros((*O.shape, 6, 3), 'f') if False else {}; cs, fs = [], []
        for f, n in enumerate(N6.astype(int)): v = sub + n; m = ~O[v[:, 0], v[:, 1], v[:, 2]]; cs.append(sub[m]); fs.append(np.full(m.sum(), f))
        s.fc, s.ff = np.concatenate(cs), np.concatenate(fs); s.ix = np.full((*O.shape, 6), -1, np.int32); s.ix[s.fc[:, 0], s.fc[:, 1], s.fc[:, 2], s.ff] = np.arange(len(s.fc)); nor = N6[s.ff]; cen = s.fc + ORI + .5 + nor * .505; t, b = base(nor)
        dire = sum(s.direta(cen + t * i + b * j, nor, True) for i in (-.3, 0, .3) for j in (-.3, 0, .3)) / 9; a = alb[s.fc[:, 0], s.fc[:, 1], s.fc[:, 2]]; s.rad = a * dire
        for _ in range(3): s.rad = a * (dire + s.volta(cen, nor, 48))
    def direta(s, p, n, sol):
        e = np.zeros((len(p), 3))
        if sol and s.cs.max() > 0:
            c = n @ s.sol; m = c > 0
            if m.any(): b = anda(s.O, p[m], np.repeat(s.sol[None], m.sum(), 0), 60)[0]; e[np.nonzero(m)[0][~b]] += c[m][~b][:, None] * s.cs
        for q, f, c in s.lamp:
            v = q - p; d = np.linalg.norm(v, axis=1); v = v / d[:, None]; k = (n * v).sum(1); m = (k > 0) & (d < 11)
            if m.any(): bt, _, _, ds = anda(s.O, p[m], v[m], 12); vis = ~bt | (ds > d[m] - .3); e[m] += (vis * k[m] * f / (d[m] ** 2 + .7))[:, None] * c
        return e
    def volta(s, p, n, raios):
        L = leque(raios); t, b = base(n); E = np.zeros((len(p), 3)); bl = 150000 // raios
        for i in range(0, len(p), bl):
            P, T, Bt, N = p[i:i + bl], t[i:i + bl], b[i:i + bl], n[i:i + bl]; d = (L[None, :, :1] * T[:, None] + L[None, :, 1:2] * Bt[:, None] + L[None, :, 2:] * N[:, None]).reshape(-1, 3); o = np.repeat(P, raios, 0); h, c, f, _ = anda(s.O, o, d)
            r = np.empty((len(o), 3)); r[~h] = s.ceu * (.55 + .45 * np.clip(d[~h, 1:2] * 2, 0, 1)); k = s.ix[c[h, 0], c[h, 1], c[h, 2], f[h] ^ 1 if False else f[h]]; x = np.empty((h.sum(), 3)); den = k >= 0; x[den] = s.rad[k[den]]; ce = c[h][~den]; x[~den] = s.alb[ce[:, 0], ce[:, 1], ce[:, 2]] * (s.cs * .42 + s.ceu * .6); r[h] = x; E[i:i + bl] = r.reshape(-1, raios, 3).mean(1)
        return E
    def em(s, p, n, raios=144, sol=False): return s.direta(p, n, sol) + s.volta(p, n, raios)
