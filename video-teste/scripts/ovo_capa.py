"""Capa de Reels (1080x1920) do filme "O Ovo Que Não Chocou".

Uso: python3 scripts/ovo_capa.py <quadro.png> <saida.jpg>
O quadro vem de `node scripts/stills.mjs OvoSemLegenda <dir> 2540 1` (o ovo parado na frente do sorriso do Devorador).
Texto dentro da área 3:4 central (y 240–1680), que é o que aparece na grade do perfil.
"""
import sys
from PIL import Image, ImageDraw

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from heroi_capa import texto_centro, visor, W, H  # noqa: E402


def main(entrada, saida):
    img = Image.open(entrada).convert("RGB").resize((W, H), Image.LANCZOS)
    base = img.convert("RGBA")
    grad = Image.new("L", (1, H))
    for y in range(H):
        a = 0
        if y < 720:
            a = int(150 * (1 - y / 720) ** 1.4)
        elif y > 1350:
            a = int(120 * ((y - 1350) / (H - 1350)) ** 1.3)
        grad.putpixel((0, y), a)
    escuro = Image.new("RGBA", (W, H), (6, 10, 30, 255))
    escuro.putalpha(grad.resize((W, H)))
    base.alpha_composite(escuro)
    texto_centro(base, 250, "O OVO QUE", 150, (255, 255, 255), espaco=4, cor_contorno=(8, 20, 60))
    texto_centro(base, 410, "NÃO CHOCOU", 136, (255, 214, 60), contorno=13, espaco=3, cor_contorno=(8, 20, 60))
    visor(base, 1580, "NA CARA DELE!")
    base.convert("RGB").save(saida, quality=95)
    print("capa:", saida)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
