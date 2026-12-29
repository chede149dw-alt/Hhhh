"""Gera geometrias (json) e texturas de todas as entidades. Uso: python3 ferramentas/gerar_modelos.py"""
import os, sys
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from criaturas import *
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources', 'assets', 'sinopartido')
G, T = f'{R}/geo', f'{R}/textures/entity'
from criaturas_feras import fauna, feras, guardioes
def TODAS(): return monstros() + chefes() + bichos() + fauna() + feras() + guardioes()
def tarefa(a):
    k, i, j = a
    if k == 'c': m = TODAS()[i]; m.salvar(G, T); return m.nome
    if k == 'e':
        esp, var, cores, corte, roupa = ELENCO[i]; m, P = povo(esp, var, cores=cores); m.salvar(G, T, vestir(corte, P, roupa), f'pers_{i}'); return i
    if k == 'a': m, _ = povo(i, 0, True); m.salvar(G, T); return m.nome
    m, P = povo(i, j)
    for r in ROUPAS: m.salvar(G, T, vestir(r, P), f'{m.nome}_{r}')
    import json; 
    # a geometria vem do mesmo empacotamento usado nas texturas
    cu = m.cubos; t = m.tam
    from PIL import Image
    t = Image.open(f'{T}/{m.nome}_cidadao.png').size[0] // S
    json.dump(dict(tam=t, partes=[dict(nome=n, pai=v['pai'], piv=v['piv'], rot=v['rot'], cubos=[dict(o=q['o'], t=q['t'], uv=q['uv'], inf=q['inf'], v=1 if isinstance(q['mat'], Papel) else 0) for q in cu if q['parte'] == n]) for n, v in m.partes.items()]), open(f'{G}/{m.nome}.json', 'w'), separators=(',', ':'))
    return m.nome
if __name__ == '__main__':
    os.makedirs(G, exist_ok=True); os.makedirs(T, exist_ok=True)
    n = len(TODAS())
    tr = [('c', i, 0) for i in range(n)] + [('p', e, v) for e in PELES for v in (0, 1)] + [('a', e, 0) for e in PELES if e != 'humano']
    tr += [('e', e, 0) for e in ELENCO]
    with Pool(4) as p:
        for r in p.imap_unordered(tarefa, tr): print(r, end=' ', flush=True)
    print(); print(sum(os.path.getsize(f'{T}/{f}') for f in os.listdir(T)) // 1024, 'KB em', len(os.listdir(T)), 'texturas')
