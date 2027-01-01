"""Título com a letra do Minecraft e pálpebras de quem filma, direto nos quadros. Uso: acabamento.py <cena> <pasta dos quadros crus> "linha 1" "linha 2" (TITULO_Y=1490 desce o título quando há algo importante em cima)"""
import sys, json, zipfile, math
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageFilter
P, CRU, L1, L2 = Path(sys.argv[1]), Path(sys.argv[1]) / sys.argv[2], sys.argv[3], sys.argv[4]; (P / 'quadros').mkdir(exist_ok=True); PAL = json.loads((P / 'palpebra.json').read_text()) if (P / 'palpebra.json').exists() else []
with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as z, z.open('assets/minecraft/textures/font/ascii.png') as f: FT = np.array(Image.open(f).convert('RGBA'))[..., 3] > 100
with zipfile.ZipFile(Path.home() / '.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar') as z:       # letras com acento moram em outra folha, 9 x 12
    with z.open('assets/minecraft/textures/font/accented.png') as f: FA = np.array(Image.open(f).convert('RGBA'))[..., 3] > 100
    AC = next(p['chars'] for p in json.loads(z.read('assets/minecraft/font/include/default.json'))['providers'] if 'accented' in p.get('file', '')); AC = {c: (i, j) for i, l in enumerate(AC) for j, c in enumerate(l)}
def texto(t, cor, k):
    """desenha com a fonte do jogo, sombra e contorno"""
    ls = []
    for c in t:
        if c == ' ': ls.append(np.zeros((12, 4), bool)); continue
        if c in AC: i, j = AC[c]; g = FA[i * 12:i * 12 + 12, j * 9:j * 9 + 9]
        else: n = ord(c); g = np.pad(FT[n // 16 * 8:n // 16 * 8 + 8, n % 16 * 8:n % 16 * 8 + 8], ((3, 1), (0, 0)))
        w = np.nonzero(g.any(0))[0].max() + 1; ls.append(np.pad(g[:, :w], ((0, 0), (0, 1))))
    m = np.concatenate(ls, 1); m = np.pad(m, 2); a = Image.fromarray((m * 255).astype('uint8')).resize((m.shape[1] * k, m.shape[0] * k), 0); o = Image.new('RGBA', a.size); s = Image.new('L', a.size); s.paste(a, (k // 2 + 1, k // 2 + 1)); bo = a.filter(ImageFilter.MaxFilter(2 * (k // 3) + 1)); o.paste((20, 14, 30, 255), (0, 0), bo); o.paste((20, 14, 30, 255), (0, 0), s); o.paste((*cor, 255), (0, 0), a); return o
k2 = next(k for k in range(15, 5, -1) if texto(L2.replace('*', ''), (0, 0, 0), k).width <= 980)       # nunca passa da borda; "*PALAVRA" sai em rosa
PS = [texto(w.strip('*') + ('' if i == len(L2.split(' ')) - 1 else ' '), (224, 60, 208) if w.startswith('*') else (255, 240, 40) if '*' in L2 else (255, 214, 40), k2) for i, w in enumerate(L2.split(' '))]; B = Image.new('RGBA', (sum(p.width for p in PS) - 4 * k2 * (len(PS) - 1), PS[0].height)); x_ = 0
for p in PS: B.alpha_composite(p, (x_, 0)); x_ += p.width - 4 * k2
A = texto(L1, (255, 255, 255), next(k for k in range(8, 3, -1) if texto(L1, (0, 0, 0), k).width <= 980));       # a linha de cima também nunca passa da borda
TT = Image.new('RGBA', (1080, A.height + B.height - 40)); TT.paste(A, ((1080 - A.width) // 2, 0), A); TT.paste(B, ((1080 - B.width) // 2, A.height - 50), B)
YY, XX = np.mgrid[0:1920, 0:1080]; CURV = ((XX - 540) / 540.) ** 2 * 170
def fecha(t):
    for (a, x), (b, y) in zip(PAL, PAL[1:]):
        if a <= t < b: u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u
    return 0
TON = json.loads((P / 'tons.json').read_text()) if (P / 'tons.json').exists() else []
def tom(im, t):
    q = next((x for x in TON if x[0] <= t < x[1]), None)
    if not q: return im
    a = np.asarray(im, 'f') / 255; a = a * np.array(q[5], 'f'); a = np.clip(a, 0, 1) ** q[2]; l = (a @ np.array([.3, .59, .11], 'f'))[..., None]; a = l + (a - l) * q[3]; a = (a - .5) * q[4] + .5; return Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8'))
def faz(k):
    t = k / 30; im = tom(Image.open(CRU / f'{k:05d}.png').convert('RGB'), t)
    if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
    f = fecha(t)
    if f > .002: a = np.array(im, 'f'); cima = f * 1100 - CURV * (1 - f) - YY; baixo = YY - (1920 - f * 1000 + CURV * (1 - f)); s = np.clip(np.maximum(cima, baixo) / 60 + .5, 0, 1)[..., None]; im = Image.fromarray((a * (1 - s) + np.array((14, 7, 10)) * s).astype('uint8'))
    if t < 3.0: e = min(1 + .35 * math.exp(-t * 9) * math.cos(t * 22), 1050 / max(A.width, B.width)); al = min(1, (3.0 - t) / .25); w = TT.resize((int(1080 * e), int(TT.height * e)), 0); w.putalpha(w.getchannel('A').point(lambda v: int(v * al))); im.paste(w, (540 - w.width // 2, int(__import__('os').environ.get('TITULO_Y', 360)) - w.height // 2), w)
    im.save(P / 'quadros' / f'{k:05d}.png', compress_level=1)
    if __import__('os').environ.get('APAGA'): (CRU / f'{k:05d}.png').unlink()          # vídeo comprido: não cabe guardar os dois
if __name__ == '__main__':
    n = len(list(CRU.glob('*.png')))
    with ProcessPoolExecutor(4) as ex: list(ex.map(faz, range(n), chunksize=16))
    print('acabamento em', n, 'quadros')
