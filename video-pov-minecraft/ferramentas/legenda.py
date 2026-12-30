"""Legenda de uma palavra por vez, com contorno na cor de quem fala. Grava legenda.ass na pasta da cena; finalizar.py põe no vídeo."""
from pathlib import Path
def tempo(t): return f'{int(t // 3600)}:{int(t // 60) % 60:02d}:{t % 60:05.2f}'
def cor(h): return f'&H00{h[5:7]}{h[3:5]}{h[1:3]}'.upper()
def escrever(pasta, palavras, estilos, tam=150):
    """palavras: [(quem, início, fim, palavra)]; estilos: quem -> (cor do contorno, altura de 0 a 1). MAIÚSCULA sai maior."""
    l = ['[Script Info]', 'PlayResX: 1080', 'PlayResY: 1920', '', '[V4+ Styles]', 'Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV']
    for q, (c, _) in estilos.items(): l.append(f'Style: {q},Poppins ExtraBold,{tam},&H00FFFFFF,{cor(c)},&H80000000,0,1,11,3,5,60,60,0')
    l += ['', '[Events]', 'Format: Layer, Start, End, Style, Text']
    for q, a, b, p in palavras:
        forte = p.isupper() and len(p.strip('.,!?…')) > 1; e = min(122 if forte else 100, int(100 * 13 / max(1, len(p))) if len(p) > 11 else 999)
        l.append(f'Dialogue: 0,{tempo(a)},{tempo(b)},{q},{{\\pos(540,{int(1920 * estilos[q][1])})\\fscx{int(e * .7)}\\fscy{int(e * .7)}\\t(0,70,\\fscx{int(e * 1.08)}\\fscy{int(e * 1.08)})\\t(70,130,\\fscx{e}\\fscy{e})}}{p}')
    (Path(pasta) / 'legenda.ass').write_text('\n'.join(l) + '\n')
def filme(pasta, falas, cores, letreiros=()):
    """legenda de cinema, frase por frase, embaixo; letreiros = [(início, fim, texto, tamanho, y, cor)]"""
    l = ['[Script Info]', 'PlayResX: 1920', 'PlayResY: 1080', 'WrapStyle: 0', '', '[V4+ Styles]', 'Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV', 'Style: titulo,Poppins ExtraBold,120,&H00FFFFFF,&H00101014,&H80000000,0,1,5,4,5,60,60,0']
    for q, c in cores.items(): l.append(f'Style: {q},Poppins ExtraBold,62,&H00FFFFFF,{cor(c)},&H80000000,0,1,5,2,2,160,160,96')
    l += ['', '[Events]', 'Format: Layer, Start, End, Style, MarginL, MarginR, MarginV, Effect, Text']
    for q, a, b, t in falas: l.append(f'Dialogue: 0,{tempo(a)},{tempo(b)},{q},0,0,0,,{{\\fad(60,90)}}{t}')
    for a, b, t, k, y, c in letreiros: l.append(f'Dialogue: 1,{tempo(a)},{tempo(b)},titulo,0,0,0,,{{\\an5\\pos(960,{y})\\fs{k}\\1c{cor(c)}\\fad(350,450)\\fsp2\\t(\\fsp10)}}{t}')
    (Path(pasta) / 'legenda.ass').write_text('\n'.join(l) + '\n')
def pedacos(ws, maximo=17):
    """parte a frase [[palavra, início, fim], ...] em pedaços que cabem grandes na tela"""
    r = [[]]
    for w in ws:
        if r[-1] and (len(' '.join(x[0] for x in r[-1])) + 1 + len(w[0]) > maximo or r[-1][-1][0].endswith('...')): r.append([])
        r[-1].append(w)
    return [(g[0][1], r[i + 1][0][1] if i + 1 < len(r) else g[-1][2] + .3, ' '.join(x[0] for x in g)) for i, g in enumerate(r)]
