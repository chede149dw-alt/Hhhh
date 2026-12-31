"""Trilha da virada: violão e assobio antes; depois dos fogos, Auld Lang Syne (melodia tradicional de 1788, domínio público) com orquestra e sinos."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parents[1]))
from trilha import Trilha
def compoe(arq, falas):
    tr = Trilha(70.5, 11); A = {'F': ('F3', 'A3', 'C4', 'F4'), 'C': ('E3', 'G3', 'C4', 'E4'), 'D': ('F3', 'A3', 'D4', 'F4'), 'B': ('F3', 'A#3', 'D4', 'F4')}; bx = dict(F='F2', C='C2', D='D2', B='A#1')
    # 1. a correria: violão animado, flauta e pizzicato
    p = tr.parte(0, 17.3, 118, .10)
    for i, c in enumerate('FBCFFDBC'): 
        if i * 4 >= 34: break
        [p.toca('violao', i * 4 + q, A[c], .4, 66 if q % 2 == 0 else 50) for q in (0, 1, 1.5, 2.5, 3)]; [p.toca('pizz', i * 4 + q, bx[c] if q == 0 else A[c][0], .5, 80) for q in (0, 2)]; [p.toca('xilofone', i * 4 + 3.5, A[c][2 + i % 2], .3, 40)]
    p.linha('flauta', 0, [(None, 1), ('C5', .5), ('D5', .5), ('F5', 1), ('A5', 1), ('G5', .5), ('F5', .5), ('D5', 1), ('F5', 2), ('E5', .5), ('F5', .5), ('G5', 1), ('C5', 2), ('A5', 1), ('G5', .5), ('F5', .5), ('A5', 2), ('C6', 1), ('A5', .5), ('F5', .5), ('G5', 2), ('F5', .5), ('G5', .5), ('A5', 1), ('F5', 1), ('D5', 1), ('F5', 2), ('D5', 1), ('E5', 1), ('G5', 2)], 58, .85)
    p = tr.parte(17.3, 19.7, 100, .11); p.toca('fagote', 0, 'F2', 1.4, 90); p.toca('fagote', 1.5, 'C2', 2, 96); p.toca('timpano', 0, 'F2', 1, 80); p.toca('timpano', 1.5, 'C2', 1, 96)
    # 2. o pedido: celesta e cordas
    p = tr.parte(19.7, 28.1, 84, .085); [p.toca('cordas', i * 3, A[c][1:], 3.1, 44) for i, c in enumerate('FDBC')]; p.linha('celesta', 0, [('A5', 1), ('C6', 1), ('F6', 1), ('E6', 1), ('D6', 1), ('A5', 1), ('A#5', 1), ('D6', 1), ('F6', 1), ('G5', 1), ('C6', 2)], 58, 1.2)
    # 3. o pavio: corda correndo cada vez mais rápido
    p = tr.parte(28.4, 36.05, 132, .11, True); [p.toca('pizz', q * .5, ('C3', 'C#3', 'D3', 'D#3', 'E3', 'F3', 'F#3', 'G3')[min(7, q // 4)], .3, 50 + q * 1.6) for q in range(33)]; p.toca('tremolo', 5, ('G4', 'A#4'), 12, 60); p.volume('tremolo', (2, 15), (7.6, 127)); [p.toca('timpano', 9 + q * .5, 'C2', .4, 50 + 5 * q) for q in range(15)]
    # 4. a virada: Auld Lang Syne
    B = 60 / 88; p = tr.parte(36.9, 62.6, 88, .165)
    M = [('F4', 1.5), ('F4', .5), ('F4', 1), ('A4', 1), ('G4', 1.5), ('F4', .5), ('G4', 1), ('A4', 1), ('F4', 1.5), ('F4', .5), ('A4', 1), ('C5', 1), ('D5', 3), ('D5', 1), ('C5', 1.5), ('A4', .5), ('A4', 1), ('F4', 1), ('G4', 1.5), ('F4', .5), ('G4', 1), ('A4', 1), ('F4', 1.5), ('D4', .5), ('D4', 1), ('C4', 1), ('F4', 4)]
    from trilha import nt
    up = lambda k: [(nt(n) + k, d) for n, d in M]; p.linha('violino', 0, up(12), 88, 1.02); p.linha('trompa', 0, up(0), 70, 1.0); p.linha('sinos', 0, up(24), 46, 1.3)
    for i, c in enumerate('FCFBFCDF'): cc = c; p.toca('cordas', i * 4, A[cc], 4.05, 70); p.toca('contrabaixo', i * 4, bx[cc] if cc != 'B' else 'A#2', 3.8, 80); p.toca('coro', i * 4, A[cc][1:], 4.05, 52); [p.toca('harpa', i * 4 + q * .5, A[cc][(0, 1, 2, 3, 2, 3, 2, 1)[q]], 1.2, 54) for q in range(8)]; p.toca('timpano', i * 4, 'F2' if cc != 'C' else 'C2', 1, 74 if i % 2 == 0 else 56)
    p.toca('sinos', 0, ('F5', 'C6', 'F6'), 4, 74); p.volume('violino', (0, 118), (7, 92), (14, 100), (22, 110)); p.volume('cordas', (0, 110), (6, 80), (15, 92), (22, 112)); p.volume('coro', (0, 110), (6, 60), (14, 70), (22, 105))
    # 5. o último foguete
    p = tr.parte(62.6, 66.6, 140, .11); p.toca('tremolo', 0, ('C5', 'E5', 'G5'), 9, 84); p.linha('xilofone', 0, [(n, .25) for n in ('C5', 'D5', 'E5', 'F5', 'G5', 'A5', 'B5', 'C6', 'D6', 'E6', 'F6', 'G6', 'A6', 'B6', 'C7')], 66, .8); p.volume('tremolo', (0, 50), (3, 125))
    p = tr.parte(66.7, 70.5, 88, .16); p.toca('cordas', 0, ('F3', 'C4', 'A4', 'F5'), 5, 84); p.toca('sinos', 0, ('F5', 'A5', 'C6'), 4, 80); p.toca('coro', 0, ('A3', 'C4', 'F4'), 5, 66); p.linha('violino', 0, [('A5', 1.5), ('G5', .5), ('F5', 3.4)], 84, 1.02); p.toca('timpano', 0, 'F2', 2, 90); p.toca('timpano', 2, 'F2', 2, 96); [p.toca('harpa', q * .25, n, 2, 60) for q, n in enumerate(('F3', 'A3', 'C4', 'F4', 'A4', 'C5', 'F5', 'A5'))]
    tr.grava(arq, falas, .45)
