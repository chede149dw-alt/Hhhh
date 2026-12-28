"""Efeitos pintados direto nos quadros, antes da montagem (bem mais rápido que filtro com hora marcada).

camadas.json: "linhas": [[a, b], ...] riscos de velocidade de anime · "impacto": [t, ...] dois quadros de contraste forte na pancada · "lembranca": [[a, b], ...] sépia com borda escura
"""
import json, math, os, random, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
QPS = 30
def riscos(i, W=1080, H=1920):
    r = random.Random(i); im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im)
    for _ in range(95):
        a = r.uniform(0, 6.283); w = r.uniform(.004, .016); m = r.uniform(.78, 1.05); q = lambda ang, k: (W / 2 + math.cos(ang) * W * .574 * k, H / 2 + math.sin(ang) * H * .52 * k); d.polygon([q(a, m), q(a - w, 2.2), q(a + w, 2.2)], fill=(255, 255, 255, 215) if r.random() < .75 else (12, 12, 20, 200))
    return im
def pinta(x):
    arq, saida, k, linhas, imp, lemb = x; im = Image.open(arq).convert('RGB')
    if lemb:
        a = np.asarray(im).astype(np.float32); c = a @ np.array([.38, .66, .16], np.float32); c = 255 * np.clip(c / 255, 0, 1) ** .74; H, W = c.shape; Y, X = np.mgrid[0:H, 0:W]; v = 1 - .62 * np.clip(np.hypot((X - W / 2) / (W * .7), (Y - H / 2) / (H * .65)), 0, 1) ** 2.4
        g = np.random.default_rng(k // 2).normal(0, 5, (H // 4, W // 4)).repeat(4, 0).repeat(4, 1); im = Image.fromarray(np.clip((c * v + g)[..., None] * np.array([1.06, .92, .70]), 0, 255).astype(np.uint8))
    if imp:
        a = np.asarray(im.convert('L')).astype(np.float32); a = np.clip((a - 118) * 2.6 + 128, 0, 255); a = 255 - a if imp == 1 else a; im = Image.fromarray(a.astype(np.uint8)).convert('RGB')
    if linhas: im = im.convert('RGBA'); im.alpha_composite(riscos(k * 14 // QPS % 3, *im.size)); im = im.convert('RGB')
    im.convert(Image.open(arq).mode).save(saida, compress_level=1)      # mesmo formato do original
def assar(pasta, cam):
    ent, fila = pasta / 'quadros', []
    if not any(q in cam for q in ('linhas', 'impacto', 'lembranca')): return ent
    sai = pasta / 'assados'; shutil.rmtree(sai, ignore_errors=True); sai.mkdir(); d = lambda t, l: any(a <= t < b for a, b in l); imp = {round(t * QPS) + j: j + 1 for t in cam.get('impacto', []) for j in (0, 1)}
    for f in sorted(ent.glob('*.png')):
        k = int(f.stem); t = k / QPS; x = (f, sai / f.name, k, d(t, cam.get('linhas', [])), imp.get(k, 0), d(t, cam.get('lembranca', [])))
        if any(x[3:]): fila.append(x)
        else: os.symlink(f.resolve(), sai / f.name)
    with ProcessPoolExecutor() as e: list(e.map(pinta, fila, chunksize=4))
    print(len(fila), 'quadros com efeito'); return sai
