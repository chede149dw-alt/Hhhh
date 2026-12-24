"""Capa de Reels (1080x1920) do filme "A Chamada".

Uso: python3 scripts/chamada_capa.py <quadro.png> <saida.jpg>
Quadro tirado de ChamadaSemLegenda. Texto dentro da área 3:4 central (y 240–1680), que aparece na grade do perfil.
"""
import sys
from PIL import Image

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from heroi_capa import texto_centro, visor, W, H  # noqa: E402


def main(entrada, saida):
    base = Image.open(entrada).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    grad = Image.new("L", (1, H))
    for y in range(H):
        a = 0
        if y < 760:
            a = int(190 * (1 - y / 760) ** 1.2)
        elif y > 1350:
            a = int(130 * ((y - 1350) / (H - 1350)) ** 1.3)
        grad.putpixel((0, y), a)
    escuro = Image.new("RGBA", (W, H), (4, 22, 18, 255))
    escuro.putalpha(grad.resize((W, H)))
    base.alpha_composite(escuro)
    texto_centro(base, 250, "NUNCA", 170, (255, 255, 255), espaco=6, cor_contorno=(4, 30, 24))
    texto_centro(base, 430, "RESPONDA", 160, (255, 214, 60), contorno=13, espaco=3, cor_contorno=(4, 30, 24))
    visor(base, 1580, "CAIO LUZ?")
    base.convert("RGB").save(saida, quality=95)
    print("capa:", saida)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
