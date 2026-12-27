#!/usr/bin/env python3
"""alisar_zoom.py <pasta da cena> <cena.json com zoom exato>: conserta quadros já gravados com o zoom em número inteiro (reamplia um tiquinho cada um)"""
import json, math, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image
P = Path(sys.argv[1]); A = [q['fov'] for q in json.load(open(P / 'cena.json'))['quadros']]; B = [q['fov'] for q in json.load(open(sys.argv[2]))['quadros']]; T = lambda f: math.tan(math.radians(f) / 2)
K = max(T(b) / T(a) for a, b in zip(A, B) if a >= 30)
def um(k):
    if A[k] < 30: return
    f = P / f'quadros/{k:05d}.png'; e = K * T(A[k]) / T(B[k]); im = Image.open(f).convert('RGB'); w, h = im.size; x, y = w / 2 * (1 - 1 / e), h / 2 * (1 - 1 / e); im.resize((w, h), Image.LANCZOS, (x, y, w - x, h - y)).save(f, compress_level=1)
if __name__ == '__main__':
    print('margem', round(K, 4), 'fora do limite do jogo:', [k for k, a in enumerate(A) if a < 30])
    with ProcessPoolExecutor() as e: list(e.map(um, range(len(A)), chunksize=16))
