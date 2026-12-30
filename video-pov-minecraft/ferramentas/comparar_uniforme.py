"""Mostra cada skin antes e depois do uniforme, frente e costas, para conferir se o cabelo ficou inteiro. Uso: comparar_uniforme.py <pasta com u_*.png> <saida.png> nome=skin ..."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from PIL import Image
import escola as e
P, sai, *L = sys.argv[1:]; W = Image.new('RGB', (560 * ((len(L) + 1) // 2), 560), '#778')
def vista(im, z):
    k = 2; c = lambda x, y, w, h: im.crop((x * k, y * k, (x + w) * k, (y + h) * k)); a = 3 if im.crop((108, 40, 112, 64)).getextrema()[3][1] == 0 else 4; o = Image.new('RGBA', (32, 64)); D = 4 + a
    esq = lambda u, v: (u + 4 + (D if z else 0), v)
    for (x, y), (w, h), q in [((24 if z else 8, 8), (8, 8), (4, 0)), ((56 if z else 40, 8), (8, 8), (4, 0)), ((32 if z else 20, 20), (8, 12), (4, 8)), (((28 if z else 4) if z else 4, 20) if not z else (28, 52), (4, 12), (4, 20)), ((20, 52) if not z else (12, 20), (4, 12), (8, 20)), (esq(40, 20) if not z else esq(32, 52), (a, 12), (4 - a, 8)), (esq(32, 52) if not z else esq(40, 20), (a, 12), (12, 8)), ((4, 36) if not z else (12, 52), (4, 12), (4, 20)), ((4, 52) if not z else (12, 36), (4, 12), (8, 20)), (esq(40, 36) if not z else esq(48, 52), (a, 12), (4 - a, 8)), (esq(48, 52) if not z else esq(40, 36), (a, 12), (12, 8)), ((32 if z else 20, 36), (8, 12), (4, 8))]: o.alpha_composite(c(x, y, w, h), (q[0] * 2, q[1] * 2))
    return o.resize((128, 256), 0)
for i, l in enumerate(L):
    n, s = l.split('='); A, B = e.dobro(s), e.dobro(f'{P}/u_{n}.png')
    for q, (im, z) in enumerate(((A, 0), (B, 0), (A, 1), (B, 1))): v = vista(im, z); W.paste(v, (i // 2 * 560 + q * 136 + 4, 10 + i % 2 * 275), v)
W.save(sai)
