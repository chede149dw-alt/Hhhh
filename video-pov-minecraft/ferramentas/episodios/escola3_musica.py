"""Trilha da parte 3. Tema da série: a caixinha de música (lá, dó, mi, ré#), sempre que a culpada está por perto."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parents[1]))
from trilha import Trilha
TEMA = [('E5', 1), ('C5', 1), ('A4', 1), ('B4', 1), ('C5', 1), ('D#5', 1), ('E5', 2), ('C5', 1), ('A4', 3), ('F5', 1), ('D5', 1), ('A4', 1), ('G#4', 1), ('B4', 1), ('D5', 1), ('C5', 2), ('B4', 1), ('A4', 3)]
def compoe(arq, falas):
    tr = Trilha(108.0, 7)
    # 1. os cartazes: piano triste e violoncelo
    p = tr.parte(0, 9.7, 76, .115); ac = [('A2', ('A3', 'C4', 'E4')), ('F2', ('A3', 'C4', 'F4')), ('D2', ('A3', 'D4', 'F4'))]
    for i, (b, c) in enumerate(ac):
        T = i * 4; p.toca('piano', T, b, 4, 62); [p.toca('piano', T + .5 + k * .5, c[(0, 1, 2, 1, 2, 1, 0)[k]], 1.2, 48) for k in range(7)]; p.toca('cordas_l', T, c, 4.1, 40)
    p.linha('cello', 0, [(None, 1), ('E4', 1.5), ('D4', .5), ('C4', 1), ('A3', 3), ('C4', 1), ('D4', 1.5), ('E4', .5), ('F4', 2)], 72, 1.02); p.linha('piano', 0, [('E5', 1), ('C5', 1), ('A4', 2), (None, 4), ('F5', 1), ('D5', 1), ('A4', 2)], 66)
    # 2. conversa: pizzicato curioso e clarinete
    p = tr.parte(9.7, 16.9, 100, .085)
    for i, (b, a) in enumerate((('A2', ('E4', 'A4')), ('E2', ('D4', 'G#4')), ('A2', ('E4', 'C5')))): [p.toca('pizz', i * 4 + q, b if q % 2 == 0 else a, .4, 70 if q % 2 == 0 else 52) for q in range(4)]
    p.linha('clarinete', 0, [(None, 1), ('A4', .5), ('B4', .5), ('C5', 1), ('B4', 1), ('G#4', .5), ('A4', .5), ('B4', 1), ('E4', 2), ('A4', .5), ('C5', .5), ('E5', 1.5)], 58, .85)
    # 3. o bolo: comédia nas pontas dos pés; para no grito
    p = tr.parte(17.0, 20.35, 116, .10, True); [p.toca('pizz', q, ('C3', 'E3', 'G3', 'E3', 'F3', 'G3')[q], .35, 72) for q in range(6)]; [p.toca('pizz', q + .5, ('G4', 'E4'), .25, 48) for q in range(6)]; p.linha('fagote', 0, [('C3', .5), ('D3', .5), ('E3', .5), ('F3', .5), ('G3', 1), ('A3', .5), ('G3', .5), ('B3', 1), ('C4', .8)], 76, .7); p.linha('xilofone', 1, [('E5', .5), ('G5', .5), (None, 1), ('A5', .5), ('G5', .5), ('B5', .5), ('C6', .5)], 60, .5)
    p = tr.parte(22.0, 28.0, 108, .092)
    for q in range(11): p.toca('pizz', q, ('A2', 'E3', 'A2', 'E3', 'F2', 'C3', 'F2', 'C3', 'E2', 'B2', 'E2')[q], .35, 74); p.toca('pizz', q + .5, (('C4', 'E4'), ('C4', 'F4'), ('B3', 'D4'))[min(2, q // 4)], .25, 50)
    p.linha('fagote', 0, [('A3', .5), (None, .5), ('C4', .5), ('B3', .5), ('A3', 1), ('E3', 1), ('F3', .5), (None, .5), ('A3', .5), ('G3', .5), ('F3', 1), (None, 1), ('G#3', .5), ('B3', .5), ('D4', 1)], 72, .7); p.linha('xilofone', 2, [('A5', .5), ('E5', .5), (None, 3), ('F5', .5), ('C5', .5)], 54, .5)
    p = tr.parte(28.0, 30.0, 104, .06); [p.toca('pizz', q * .5, n, .3, 58) for q, n in enumerate(('E3', 'D#3', 'E3', None, 'G#3', 'A3'))]; p.toca('madeira', 2.8, 76, .3, 70)
    # 4. o mal-entendido: fofo, violão, celesta e flauta; silêncio depois de "gostar"
    ac = [('C3', 'E3', 'G3', 'C4'), ('A2', 'E3', 'A3', 'C4'), ('F2', 'C3', 'F3', 'A3'), ('G2', 'D3', 'G3', 'B3')]
    p = tr.parte(30.1, 38.0, 96, .098)
    for i in range(4 if False else 3):
        c = ac[i]; [p.toca('violao', i * 4 + k * .5, c[(0, 2, 3, 2, 1, 2, 3, 2)[k]], .9, 66 if k % 4 == 0 else 50) for k in range(8 if i < 2 else 5)]; p.toca('cordas', i * 4, c[1:], 4 if i < 2 else 2.4, 36)
    p.linha('flauta', 0, [('G5', 1), ('E5', .5), ('G5', .5), ('C6', 1.5), ('B5', .5), ('A5', 1), ('E5', .5), ('A5', .5), ('G5', 1), ('E5', 1), ('F5', .75), ('A5', .75), ('G5', .8)], 60, .92); p.linha('celesta', 0, [(None, 2), ('E6', .5), ('G6', .5), (None, 3), ('C6', .5), ('E6', .5)], 50)
    p = tr.parte(38.6, 43.0, 84, .088); [p.toca('violao', k * .5, ('F2', 'C3', 'F3', 'A3', 'C4', 'A3', 'G2', 'D3', 'G3', 'B3', 'D4', 'B3')[k], 1.0, 54) for k in range(12)]; p.linha('celesta', 0, [('A5', .5), ('C6', .5), ('E6', 1), ('D6', 1), ('B5', .5), ('G5', .5), ('C6', 2)], 60, 1.1); p.toca('cordas', 0, ('A3', 'C4', 'F4'), 3, 38); p.toca('cordas', 3, ('B3', 'D4', 'G4'), 3, 38)
    # 5. a letra igual: o tema da caixinha aparece
    p = tr.parte(43.0, 51.6, 88, .10); p.linha('caixinha', 1, TEMA[:9], 74, 1.4); [p.toca('cordas_l', i * 3, c, 3.1, 46) for i, c in enumerate((('A2', 'E3', 'C4'), ('A2', 'E3', 'C4'), ('F2', 'C3', 'A3'), ('E2', 'B2', 'G#3')))]; p.toca('tremolo', 7.2, ('G#4', 'A4'), 5.2, 56); p.volume('tremolo', (4.6, 20), (6.6, 105), (8.6, 40)); p.toca('timpano', 7.2, 'A2', 2, 82)
    # 6. as perguntas: suspeita; baixo que anda, piano pingando, cordas crescendo
    p = tr.parte(51.6, 66.4, 84, .095)
    for i in range(5): [p.toca('contrabaixo', i * 4 + q, (('A2', 'A2', 'C3', 'B2'), ('F2', 'F2', 'A2', 'G#2'), ('D2', 'D2', 'F2', 'E2'), ('A2', 'A2', 'C3', 'B2'), ('F2', 'F2', 'E2', 'E2'))[i][q], .8, 76) for q in range(4)]; [p.toca('pizz', i * 4 + q + .5, ('E4', 'A4') if i % 2 == 0 else ('D4', 'F4'), .25, 44) for q in range(4)]
    p.linha('piano', 1.5, [('E5', 1), ('D#5', 3), ('E5', 1), ('C5', 3), ('D5', 1), ('A4', 3), ('E5', 1), ('D#5', 3), ('C5', 1), ('B4', 2)], 60, 1.6); [p.toca('cordas_l', i * 4, c, 4.1, 50) for i, c in enumerate((('A3', 'C4'), ('A3', 'C4', 'F4'), ('A3', 'D4', 'F4'), ('A3', 'C4', 'E4'), ('G#3', 'B3', 'E4')))]; p.volume('cordas_l', (0, 40), (8, 70), (14.6, 120)); p.toca('timpano', 18.2, 'E2', 2, 80)
    # 7. naquela noite: caixinha de música torta, coro e coração batendo; corta quando a porta fecha
    p = tr.parte(66.5, 75.78, 104, .135, True); p.linha('caixinha', 1, TEMA[:17], 84, 1.5)
    for i, c in enumerate((('A2', 'E3', 'A3', 'C4'), ('A2', 'D#3', 'A3', 'C4'), ('F2', 'C3', 'A3', 'C4'), ('F2', 'D3', 'G#3', 'B3'), ('E2', 'B2', 'G#3', 'D4'), ('E2', 'B2', 'G#3', 'D4'))): p.toca('coro', i * 3, c[1:], 3.1, 58); p.toca('contrabaixo', i * 3, c[0], 3, 78); p.toca('timpano', i * 3, 'A2' if i < 4 else 'E2', .5, 60 + 7 * i); p.toca('timpano', i * 3 + .5, 'A2' if i < 4 else 'E2', .5, 44 + 7 * i)
    p.toca('tremolo', 6, ('A4', 'D#5'), 11, 60); p.volume('tremolo', (3.4, 10), (9.3, 127)); p.volume('coro', (0, 50), (9.3, 120))
    # 8. a mochila cai: susto e corda nervosa até a diretora
    p = tr.parte(76.5, 79.0, 90, .055); p.linha('piano', 0, [('A4', 1), ('C5', 1), ('E5', 1.6)], 50, 1.5)
    p = tr.parte(79.42, 90.4, 112, .105); p.toca('piano', 0, ('A1', 'A2', 'D#3'), 4, 104); p.toca('timpano', 0, 'A2', 2, 100); p.toca('tremolo', 0, ('A4', 'A#4'), 5, 78); p.volume('tremolo', (0, 110), (2.6, 30), (6, 50), (11, 115)); p.toca('tremolo', 9, ('G#4', 'D5'), 12, 62)
    for i in range(10): b, c = (('A2', 'E3'), ('A2', 'F3'), ('F2', 'C3'), ('E2', 'B2'), ('E2', 'D3'))[i // 2]; [p.toca('cello', i * 2 + q * .5, (b, c, b, c)[q], .3, 54 + 4 * i) for q in range(4)]
    p.linha('viola', 8, [('E4', 2), ('F4', 2), ('D#4', 2), ('E4', 5)], 66, 1)
    p = tr.parte(90.4, 94.8, 80, .10); p.toca('metal', 0, ('E2', 'B2', 'E3'), 2.6, 72); p.toca('piano', 0, ('E1', 'E2'), 5, 100); p.toca('timpano', 0, 'E2', 2, 104); [p.toca('timpano', 3 + q, 'E2', .6, 60) for q in range(3)]; p.toca('cordas_l', 1, ('E3', 'G#3', 'D4'), 5, 60)
    # 9. "você acredita em mim?": piano e cordas, o momento triste
    p = tr.parte(94.8, 104.82, 72, .14, True); ac = [('A2', ('E3', 'A3', 'C4', 'E4')), ('F2', ('F3', 'A3', 'C4', 'F4')), ('C3', ('G3', 'C4', 'E4', 'G4')), ('E2', ('G#3', 'B3', 'D4', 'E4'))]
    for i, (b, c) in enumerate(ac): T = i * 3; p.toca('piano', T, b, 3, 66 + 6 * i); [p.toca('piano', T + .5 * k + .5, c[(0, 1, 2, 3, 2)[k]], 1.4, 50 + 6 * i) for k in range(5)]; p.toca('cordas', T, c, 3.05, 56 + 8 * i); p.toca('contrabaixo', T, b, 3, 58 + 6 * i)
    p.linha('violino', 0, [(None, 1), ('E5', 1), ('C5', 1), ('A4', 1.5), ('C5', .5), ('F5', 1), ('E5', 1.5), ('D5', .5), ('G5', 1), ('G#5', 1), ('B5', 2.2)], 84, 1.04); p.volume('violino', (0, 60), (4, 85), (9.8, 125)); p.volume('cordas', (0, 60), (9.8, 127))
    # 10. parte 4
    p = tr.parte(104.9, 108.0, 90, .10); p.toca('timpano', 0, 'A2', 2, 110); p.toca('piano', 0, ('A1', 'A2'), 4, 100); p.toca('contrabaixo', 0, 'A2', 4.4, 70); p.linha('caixinha', 1, [('E5', .75), ('C5', .75), ('A4', 1.8)], 76, 1.4)
    tr.grava(arq, falas)
if __name__ == '__main__': compoe(sys.argv[1], [])
