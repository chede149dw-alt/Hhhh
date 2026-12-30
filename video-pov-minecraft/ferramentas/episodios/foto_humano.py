"""Mostra as versões humanas do Shed, de frente e de costas. Uso: foto_humano.py <pasta>"""
import sys; sys.path.insert(0, __file__.rsplit('/', 2)[0])
from episodio import *
from cenario import Mundo
from festa import festa
from PIL import Image
NV = 6; ep = Episodio('humano', sys.argv[1], NV, 3); SA = ep.saida; ep.hora = [(0, 4600)]; ep.som.trilhas['nada'] = np.zeros_like(ep.som.seco); Y = -40
for i in range(NV): ep.plano(i, i + 1, (0, Y + 1.72, -3.3), (0, Y + 1.46, 0), 34, 0)
for i in range(NV):
    for n, x, z, g, d, e, cab in (('f', .42, -.1, 176, [-10, 0, 7], [-10, 0, -7], [-2, -5, 4]), ('c', -.50, .25, 28, [-8, 0, 7], [-8, 0, -7], [0, -12, -4])):
        t_ = bonecos.Tela(90 + i); t_.im.paste(Image.open(RAIZ / f'entregas/shed-humano/humano{i + 1}.png').convert('RGBA'), (0, 0)); v = t_.salvar(SA, f'h{n}{i}'); v['luz'] = 12
        ep.objeto(f'h{n}{i}', v, lambda t, k, i=i, x=x, z=z, g=g, d=d, e=e, cab=cab: dict(p=[x, Y, z], giro=g, cabeca=cab, direito=d, esquerdo=e, pernas=[0, 0], brilho=0, pecas={}, respira=.3) if i <= t < i + 1 else None)
m = Mundo(9, 3300); festa(ep, m, Y); ep.cenario = m.fim(); ep.grava('XLIGHT_R=1.15\nXLIGHT_G=1.08\nXLIGHT_B=1.10\nTM_EXPOSURE=1.20\n')
