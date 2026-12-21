"""Capa de Reels (1080x1920) do filme "A Bússola dos Mil Passos".

Uso: python3 scripts/bussola_capa.py <quadro.png> <saida.jpg>
O quadro vem de `node scripts/stills.mjs BussolaFilme <dir> 96 1` (Téo no ar, no lago).
Texto dentro da área 3:4 central (y 240–1680), que é o que aparece na grade do perfil.
"""
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONTE = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
W, H = 1080, 1920


def texto_centro(base, y, txt, tam, cor, contorno=14, sombra=(0, 14), cor_contorno=(40, 18, 10), espaco=0):
    f = ImageFont.truetype(FONTE, tam)
    d = ImageDraw.Draw(base)
    # mede com espaçamento entre letras
    larg = sum(d.textlength(c, font=f) for c in txt) + espaco * (len(txt) - 1)
    x0 = (W - larg) / 2
    # sombra borrada
    som = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(som)
    x = x0
    for c in txt:
        ds.text((x + sombra[0], y + sombra[1]), c, font=f, fill=(0, 0, 0, 170), stroke_width=contorno, stroke_fill=(0, 0, 0, 170))
        x += d.textlength(c, font=f) + espaco
    base.alpha_composite(som.filter(ImageFilter.GaussianBlur(10)))
    x = x0
    for c in txt:
        d.text((x, y), c, font=f, fill=cor, stroke_width=contorno, stroke_fill=cor_contorno)
        x += d.textlength(c, font=f) + espaco


def visor(base, cy, txt):
    """Visor turquesa como o da bússola no filme."""
    f = ImageFont.truetype(FONTE, 150)
    d = ImageDraw.Draw(base)
    larg = d.textlength(txt, font=f) + 34 * (len(txt) - 1)
    bw, bh = larg + 120, 210
    x0, y0 = (W - bw) / 2, cy - bh / 2
    # moldura de latão + fundo escuro
    sombra = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sombra).rounded_rectangle([x0 - 6, y0 + 10, x0 + bw + 6, y0 + bh + 22], 34, fill=(0, 0, 0, 150))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12)))
    d.rounded_rectangle([x0 - 14, y0 - 14, x0 + bw + 14, y0 + bh + 14], 40, fill=(176, 120, 48), outline=(250, 206, 120), width=5)
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 28, fill=(18, 32, 38), outline=(70, 210, 220), width=4)
    # brilho
    gl = Image.new("RGBA", base.size, (0, 0, 0, 0))
    dg = ImageDraw.Draw(gl)
    ty = cy - 98
    x = (W - larg) / 2
    for c in txt:
        dg.text((x, ty), c, font=f, fill=(90, 240, 255, 255))
        x += d.textlength(c, font=f) + 34
    base.alpha_composite(gl.filter(ImageFilter.GaussianBlur(18)))
    base.alpha_composite(gl.filter(ImageFilter.GaussianBlur(6)))
    x = (W - larg) / 2
    for c in txt:
        d.text((x, ty), c, font=f, fill=(225, 255, 255))
        x += d.textlength(c, font=f) + 34


def main(entrada, saida):
    img = Image.open(entrada).convert("RGB").resize((W, H), Image.LANCZOS)
    base = img.convert("RGBA")
    # escurece de leve o topo e a base para o texto ler bem
    grad = Image.new("L", (1, H))
    for y in range(H):
        a = 0
        if y < 700:
            a = int(120 * (1 - y / 700) ** 1.5)
        elif y > 1350:
            a = int(110 * ((y - 1350) / (H - 1350)) ** 1.3)
        grad.putpixel((0, y), a)
    escuro = Image.new("RGBA", (W, H), (20, 10, 40, 255))
    escuro.putalpha(grad.resize((W, H)))
    base.alpha_composite(escuro)

    texto_centro(base, 250, "A BÚSSOLA", 150, (255, 255, 255), espaco=4)
    texto_centro(base, 412, "DOS MIL PASSOS", 96, (255, 214, 92), contorno=12, espaco=3)
    visor(base, 1535, "1000")

    base.convert("RGB").save(saida, quality=95)
    print("capa:", saida)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
