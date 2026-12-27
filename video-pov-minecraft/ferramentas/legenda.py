"""Legenda de uma palavra por vez, com contorno na cor de quem fala. Grava legenda.ass na pasta da cena; finalizar.py põe no vídeo."""
from pathlib import Path
def tempo(t): return f'{int(t // 3600)}:{int(t // 60) % 60:02d}:{t % 60:05.2f}'
def cor(h): return f'&H00{h[5:7]}{h[3:5]}{h[1:3]}'.upper()
def escrever(pasta, palavras, estilos):
    """palavras: [(quem, início, fim, palavra)]; estilos: quem -> (cor do contorno, altura de 0 a 1). MAIÚSCULA sai maior."""
    l = ['[Script Info]', 'PlayResX: 1080', 'PlayResY: 1920', '', '[V4+ Styles]', 'Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV']
    for q, (c, _) in estilos.items(): l.append(f'Style: {q},Poppins ExtraBold,150,&H00FFFFFF,{cor(c)},&H80000000,0,1,11,3,5,60,60,0')
    l += ['', '[Events]', 'Format: Layer, Start, End, Style, Text']
    for q, a, b, p in palavras:
        forte = p.isupper() and len(p.strip('.,!?…')) > 1; e = min(122 if forte else 100, int(100 * 13 / max(1, len(p))) if len(p) > 11 else 999)
        l.append(f'Dialogue: 0,{tempo(a)},{tempo(b)},{q},{{\\pos(540,{int(1920 * estilos[q][1])})\\fscx{int(e * .7)}\\fscy{int(e * .7)}\\t(0,70,\\fscx{int(e * 1.08)}\\fscy{int(e * 1.08)})\\t(70,130,\\fscx{e}\\fscy{e})}}{p}')
    (Path(pasta) / 'legenda.ass').write_text('\n'.join(l) + '\n')
