"""Põe pedaços de vídeos prontos e a cartela final por cima dos quadros crus. Uso: trechos.py <cena> <pasta dos crus> nome=video.mp4 ... ; lê <cena>/trechos.json {"trechos": [[de, ate, nome, começo]], "cartela": t}"""
import json, math, subprocess, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageFont
P, CRU = Path(sys.argv[1]), Path(sys.argv[1]) / sys.argv[2]; V = dict(a.split('=', 1) for a in sys.argv[3:]); C = json.loads((P / 'trechos.json').read_text()); N = len(json.loads((P / 'cena.json').read_text())['quadros'])
F = lambda k: ImageFont.truetype(str(Path(__file__).parent / 'fontes/Poppins-ExtraBold.ttf'), k)
def um(x):
    de, ate, nome, ini = x; a, b = round(de * 30), round(ate * 30); d = P / f'tr_{a}'; shutil.rmtree(d, ignore_errors=True); d.mkdir()
    subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ini), '-i', V[nome], '-frames:v', str(b - a), '-vf', 'fps=30,scale=1080:1920', str(d / '%05d.png')], check=True)
    for i, f in enumerate(sorted(d.glob('*.png'))):
        im = Image.open(f).convert('RGB'); z = 1 + .10 * math.exp(-i / 2.2)          # entra com um empurrãozinho
        if z > 1.004: w, h = int(1080 / z), int(1920 / z); im = im.crop(((1080 - w) // 2, (1920 - h) // 2, (1080 + w) // 2, (1920 + h) // 2)).resize((1080, 1920), Image.BILINEAR)
        im.save(CRU / f'{a + i:05d}.png', compress_level=1)
    shutil.rmtree(d)
def cartela(u):
    """u = segundos desde que entrou"""
    im = Image.new('RGBA', (1080, 1920)); d = ImageDraw.Draw(im); q = lambda a: max(0., 1 - math.exp(-max(0, u - a) * 11) * math.cos(max(0, u - a) * 13)) if u > a else 0
    def bloco(a, w, h, y, f):
        e = q(a)
        if e < .02: return
        b = Image.new('RGBA', (w, h)); f(ImageDraw.Draw(b)); b = b.resize((max(1, int(w * e)), max(1, int(h * e))), Image.BICUBIC); im.alpha_composite(b, (max(0, 540 - b.width // 2), y - b.height // 2)) if b.width <= 1080 else im.alpha_composite(b.crop(((b.width - 1080) // 2, 0, (b.width + 1080) // 2, b.height)), (0, y - b.height // 2))
    def titulo(d): d.rounded_rectangle([6, 6, 953, 493], 46, fill='#3b1d6e', outline='#f0c440', width=14); d.text((480, 170), 'ESTÚDIO', font=F(160), anchor='mm', fill='#ffffff'); d.text((480, 340), 'BLOCO', font=F(190), anchor='mm', fill='#ffd94a')
    def frase(d): [d.text((500, 52 + 74 * i), l, font=F(58), anchor='mm', fill='#ffffff', stroke_width=7, stroke_fill='#1a1030') for i, l in enumerate(('Sua história vira animação', 'com os SEUS personagens'))]
    def preco(d): d.rounded_rectangle([6, 6, 693, 293], 40, fill='#e0314a', outline='#ffffff', width=12); d.text((350, 122), 'R$ 60', font=F(165), anchor='mm', fill='#ffffff'); d.text((350, 240), 'pagamento único', font=F(52), anchor='mm', fill='#ffe3e7')
    def link(d): p = 1 + .0 * u; d.rounded_rectangle([6, 6, 753, 153], 74, fill='#ffd94a', outline='#1a1030', width=10); d.text((380, 80), 'TOQUE NO LINK', font=F(76), anchor='mm', fill='#1a1030')
    def nota(d): [d.text((520, 24 + 42 * i), l, font=F(31), anchor='mm', fill='#ffffff', stroke_width=4, stroke_fill='#1a1030') for i, l in enumerate(('Requer Minecraft: Java Edition e conta paga do Claude.', 'Produto independente, não oficial do Minecraft.'))]
    bloco(.02, 960, 500, 470, titulo); bloco(.22, 1000, 190, 840, frase); bloco(.42, 700, 300, 1120, preco); bloco(.65, 760, 160, int(1400 + 10 * math.sin(u * 6)), link); bloco(.30, 1040, 90, 1640, nota); return im
if __name__ == '__main__':
    for x in C['trechos']: um(x)
    k0 = N if __import__('os').environ.get('SEM_CARTELA') else round(C['cartela'] * 30)          # SEM_CARTELA=1: trocar só os trechos, sem pintar a cartela duas vezes
    for k in range(k0, N):
        f = CRU / f'{k:05d}.png'; u = (k - k0) / 30; im = Image.open(f).convert('RGB').resize((1080, 1920)); e = min(1, u / .25); im = ImageEnhance.Brightness(im.filter(ImageFilter.GaussianBlur(16 * e))).enhance(1 - .38 * e).convert('RGBA'); im.alpha_composite(cartela(u)); im.convert('RGB').save(f, compress_level=1)
    print('trechos e cartela prontos')
