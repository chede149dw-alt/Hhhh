"""Modelos de item/bloco, receitas, tesouros, tags e geração de mundo. Uso: python3 ferramentas/gerar_dados.py"""
import json, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'main', 'resources'); A, D, N = f'{R}/assets/sinopartido', f'{R}/data/sinopartido', 'sinopartido:'
def g(p, o): os.makedirs(os.path.dirname(p), exist_ok=True); json.dump(o, open(p, 'w'), ensure_ascii=False, indent=1)
# ------------------------------------------------------------------ modelos de bloco
for b in ('minerio_sonante', 'minerio_sonante_ardosia', 'bloco_sonante', 'rocha_veio', 'tijolo_entalhado', 'rocha_cadente', 'nucleo_cadente'): g(f'{A}/models/block/{b}.json', dict(parent='block/cube_all', textures=dict(all=f'{N}block/{b}')))
g(f'{A}/models/block/olho_veio.json', dict(parent='block/cube_bottom_top', textures=dict(top=N + 'block/olho_veio_topo', bottom='block/polished_deepslate', side=N + 'block/olho_veio_lado')))
g(f'{A}/models/block/cristal_veio.json', dict(parent='block/cross', textures=dict(cross=N + 'block/cristal_veio')))
f = lambda t, uv=None: dict(texture=t, **({'uv': uv} if uv else {}))
def cubo(a, b, lado, topo='#topo', baixo='#base'): return {'from': a, 'to': b, 'faces': dict(north=f(lado), south=f(lado), east=f(lado), west=f(lado), up=f(topo), down=f(baixo))}
g(f'{A}/models/block/altar_sino.json', dict(parent='block/block', textures=dict(particle=N + 'block/altar_sino_lado', lado=N + 'block/altar_sino_lado', topo=N + 'block/altar_sino_topo', base='block/polished_deepslate'), elements=[cubo([1, 0, 1], [15, 3, 15], '#base', '#base'), cubo([3, 3, 3], [13, 10, 13], '#lado', '#base'), cubo([1, 10, 1], [15, 14, 15], '#lado')]))
for b in ('minerio_sonante', 'minerio_sonante_ardosia', 'bloco_sonante', 'rocha_veio', 'tijolo_entalhado', 'olho_veio', 'cristal_veio', 'altar_sino', 'rocha_cadente', 'nucleo_cadente'):
    g(f'{A}/blockstates/{b}.json', dict(variants={'': dict(model=f'{N}block/{b}')}))
    g(f'{A}/models/item/{b}.json', dict(parent=f'{N}block/{b}') if b != 'cristal_veio' else dict(parent='item/generated', textures=dict(layer0=N + 'block/cristal_veio')))
# ------------------------------------------------------------------ blocos das masmorras
for e in range(3): g(f'{A}/models/block/selo_{e}.json', dict(parent='block/cube_bottom_top', textures=dict(top=f'{N}block/selo_{e}', bottom='block/polished_deepslate', side='block/polished_deepslate')))
g(f'{A}/blockstates/selo.json', dict(variants={f'estado={e}': dict(model=f'{N}block/selo_{e}') for e in range(3)})); g(f'{A}/models/item/selo.json', dict(parent=f'{N}block/selo_0'))
for b in ('porta_trancada', 'barreira_de_eco'): g(f'{A}/models/block/{b}.json', dict(parent='block/cube_all', textures=dict(all=f'{N}block/{b}'))); g(f'{A}/blockstates/{b}.json', dict(variants={'': dict(model=f'{N}block/{b}')})); g(f'{A}/models/item/{b}.json', dict(parent=f'{N}block/{b}'))
for k in range(4): g(f'{A}/models/block/sineta_{k}.json', dict(parent='block/block', textures=dict(particle=f'{N}block/sineta_{k}', l=f'{N}block/sineta_{k}'), elements=[cubo(a, b, '#l', '#l', '#l') for a, b in (([3, 0, 3], [13, 3, 13]), ([4, 3, 4], [12, 9, 12]), ([5, 9, 5], [11, 13, 11]), ([7, 13, 7], [9, 15, 9]))]))
g(f'{A}/blockstates/sineta.json', dict(variants={f'nota={k}': dict(model=f'{N}block/sineta_{k}') for k in range(4)})); g(f'{A}/models/item/sineta.json', dict(parent=f'{N}block/sineta_0'))
g(f'{A}/models/block/ampulheta.json', dict(parent='block/block', textures=dict(particle=N + 'block/ampulheta_base', b=N + 'block/ampulheta_base', v=N + 'block/ampulheta_vidro'), elements=[cubo([2, 0, 2], [14, 2, 14], '#b', '#b', '#b'), cubo([2, 14, 2], [14, 16, 14], '#b', '#b', '#b')] + [cubo([x, 2, z], [x + 1, 14, z + 1], '#b', '#b', '#b') for x in (2, 13) for z in (2, 13)] + [cubo(a, b, '#v', '#v', '#v') for a, b in (([4, 2, 4], [12, 6, 12]), ([5, 6, 5], [11, 7, 11]), ([7, 7, 7], [9, 9, 9]), ([5, 9, 5], [11, 10, 11]), ([4, 10, 4], [12, 14, 12]))]))
g(f'{A}/blockstates/ampulheta.json', dict(variants={'': dict(model=f'{N}block/ampulheta')})); g(f'{A}/models/item/ampulheta.json', dict(parent=f'{N}block/ampulheta'))
# ------------------------------------------------------------------ modelos de item
for i in 'dobrao sonante_bruto lingote_sonante estilhaco_veio essencia_da_fenda fragmento_do_sino pergaminho runa_brasa runa_mare runa_penumbra runa_veio bussola_dos_reinos apito_tatuacu apito_de_osso chave_partida talisma_costela talisma_olho talisma_brasa talisma_ambar talisma_reflexo elmo_sonante peitoral_sonante calca_sonante botas_sonante'.split() + ['elixir_vida', 'elixir_mana', 'elixir_furia', 'elixir_pedra', 'unguento', 'chave_do_avesso', 'ovo_de_onca_brasa', 'coroa', 'ferro_cadente', 'lingote_cadente', 'corneta_da_fenda'] + [f'{a}_{b}' for a in ('elmo', 'peitoral', 'calca', 'botas') for b in ('veio', 'cadente')] + ['planta_' + x for x in ('casa', 'ferreiro', 'torre_mago', 'feira', 'horta', 'estalagem')]: g(f'{A}/models/item/{i}.json', dict(parent='item/generated', textures=dict(layer0=f'{N}item/{i}')))
for m in 'rastejo estilhaco lamparino corneteiro badalo vorgrun boiuna zuarana ignaroc fiandeira escudeiro vitralho ceifador toupeira mapinguari badalador caitetu sanguessu pe_virado ossado piranheira arraia_de_areia geladico cogumelargo morcegal espelhado sentinela ossamenta oraculo fornalha cupinzeira reverso harpia_trovao boto_lume cervo_do_veio'.split(): g(f'{A}/models/item/ovo_{m}.json', dict(parent='item/template_spawn_egg'))
def mao(rot, tr, s): return dict(rotation=rot, translation=tr, scale=[s, s, s])
def arma(n, esc, ty, guarda):
    base = dict(thirdperson_righthand=mao([0, -90, 55], [0, ty, .5], esc), thirdperson_lefthand=mao([0, 90, -55], [0, ty, .5], esc), firstperson_righthand=mao([0, -90, 25], [1.13, 3.2, -1.2], esc * .56), firstperson_lefthand=mao([0, 90, -25], [1.13, 3.2, -1.2], esc * .56))
    g(f'{A}/models/item/{n}.json', dict(parent='item/handheld', textures=dict(layer0=f'{N}item/{n}'), display=base, overrides=[o for t in range(4) for o in (dict(predicate={N + 'tempera': t / 3 - .01}, model=f'{N}item/{n}' + (f'_t{t}' if t else '_t0')), dict(predicate={N + 'tempera': t / 3 - .01, N + 'guarda': 1}, model=f'{N}item/{n}_guarda' + (f'_t{t}' if t else '')))]))
    for t in range(4): g(f'{A}/models/item/{n}_t{t}.json', dict(parent='item/handheld', textures=dict(layer0=f'{N}item/{n}' + (f'_t{t}' if t else '')), display=base))
    for t in (1, 2, 3): g(f'{A}/models/item/{n}_guarda_t{t}.json', dict(parent=f'{N}item/{n}_guarda', textures=dict(layer0=f'{N}item/{n}_t{t}')))
    g(f'{A}/models/item/{n}_guarda.json', dict(parent='item/handheld', textures=dict(layer0=f'{N}item/{n}'), display={**base, 'thirdperson_righthand': mao([-40, -60, 5], [2, ty, 1], esc), 'firstperson_righthand': mao([-8, -18, 62], [-4.5, 3.4, -.5], esc * .6), 'firstperson_lefthand': mao([-8, 18, -62], [-4.5, 3.4, -.5], esc * .6)}))
arma('lamina_juramentada', 1.15, 6, True); arma('lanca_juramentada', 1.75, 8, True)
tp = mao([-80, 260, -40], [-1, -2, 2.5], 1.05); arco = dict(thirdperson_righthand=tp, thirdperson_lefthand=mao([-80, -280, 40], [-1, -2, 2.5], 1.05), firstperson_righthand=mao([0, -90, 25], [1.13, 3.2, 0], .66), firstperson_lefthand=mao([0, 90, -25], [1.13, 3.2, 0], .66))
g(f'{A}/models/item/arco_juramentado.json', dict(parent='item/generated', textures=dict(layer0=N + 'item/arco_juramentado'), display=arco, overrides=[dict(predicate={N + 'tempera': t / 3 - .01, **pr}, model=N + 'item/arco_juramentado' + (f'_t{t}' if t else '') + suf) for t in range(4) for pr, suf in (({}, '_0'), ({N + 'puxando': 1}, '_1'), ({N + 'puxando': 1, N + 'puxada': .6}, '_2'), ({N + 'puxando': 1, N + 'puxada': .95}, '_3'))]))
for t in range(4):
    for k in range(4):
        if t or not k: g(f'{A}/models/item/arco_juramentado' + (f'_t{t}' if t else '') + f'_{k}.json', dict(parent='item/generated', textures=dict(layer0=f'{N}item/arco_juramentado' + (f'_t{t}' if t else '') + (f'_{k}' if k else '')), display=arco))
for k in (1, 2, 3): g(f'{A}/models/item/arco_juramentado_{k}.json', dict(parent='item/generated', display=arco, textures=dict(layer0=f'{N}item/arco_juramentado_{k}')))
def pl(a, b, fr, co, la): return {'from': a, 'to': b, 'faces': dict(north=fr, south=co, east=la, west=la, up=la, down=la)}
FR, CO, LT, OU, LUZ = f('#t', [0, 0, 8, 10]), f('#t', [8, 0, 16, 10]), f('#t', [0, 10, 8, 12]), f('#t', [8, 10, 12, 14]), f('#t', [12, 10, 16, 14])
el = [pl([1, 0, 7], [15, 18, 8.4], FR, CO, LT), pl([3, -3, 7], [13, 0, 8.4], OU, CO, LT), pl([3, 18, 7], [13, 20, 8.4], OU, CO, LT), pl([0, 1, 6.6], [1.4, 17, 8.6], OU, OU, LT), pl([14.6, 1, 6.6], [16, 17, 8.6], OU, OU, LT), pl([1.4, 16.6, 6.6], [14.6, 18, 8.6], OU, OU, LT), pl([1.4, 0, 6.6], [14.6, 1.4, 8.6], OU, OU, LT), pl([7, 17.4, 6.2], [9, 19.4, 7], LUZ, LUZ, LUZ), pl([7, -2, 6.2], [9, 0, 7], LUZ, LUZ, LUZ), pl([7, 5, 8.4], [9, 12, 11], CO, CO, CO)]
b = dict(gui=mao([10, 160, 0], [0, -.4, 0], .8), ground=mao([0, 0, 0], [0, 3, 0], .5), fixed=mao([0, 180, 0], [0, 0, 0], 1), head=mao([0, 0, 0], [0, 0, 0], 1), thirdperson_righthand=mao([0, 90, 0], [0, 1, -1.5], 1), thirdperson_lefthand=mao([0, 90, 0], [0, 1, 1.5], 1), firstperson_righthand=mao([4, 172, 4], [2, -1, -2], .78), firstperson_lefthand=mao([4, 188, -4], [2, -1, -2], .78))
g(f'{A}/models/item/baluarte_juramentado.json', dict(textures=dict(t=N + 'item/baluarte_juramentado', particle=N + 'item/baluarte_juramentado'), gui_light='front', elements=el, display=b, overrides=[o for t in range(4) for o in (dict(predicate={N + 'tempera': t / 3 - .01}, model=f'{N}item/baluarte_juramentado_t{t}'), dict(predicate={N + 'tempera': t / 3 - .01, N + 'guarda': 1}, model=N + 'item/baluarte_juramentado_guarda' + (f'_t{t}' if t else '')))]))
for t in range(4): tx = N + 'item/baluarte_juramentado' + (f'_t{t}' if t else ''); g(f'{A}/models/item/baluarte_juramentado_t{t}.json', dict(textures=dict(t=tx, particle=tx), gui_light='front', elements=el, display=b))
for t in (1, 2, 3): tx = f'{N}item/baluarte_juramentado_t{t}'; g(f'{A}/models/item/baluarte_juramentado_guarda_t{t}.json', dict(parent=N + 'item/baluarte_juramentado_guarda', textures=dict(t=tx, particle=tx)))
g(f'{A}/models/item/baluarte_juramentado_guarda.json', dict(textures=dict(t=N + 'item/baluarte_juramentado', particle=N + 'item/baluarte_juramentado'), gui_light='front', elements=el, display={**b, 'thirdperson_righthand': mao([45, 135, 0], [2.5, 3, -2], 1), 'firstperson_righthand': mao([0, 180, 4], [-5.5, -2.6, -2], .72), 'firstperson_lefthand': mao([0, 180, -4], [-5.5, -2.6, -2], .72)}))
# formas secretas: entram por último na lista, então vencem a têmpera
FO = 'casca braseiro geada coral tear ossada colmeia trovao prisma vazio abismo solar fera tita rachada aureola'.split()
for base in ('lamina', 'lanca', 'arco', 'baluarte'):
    arq = f'{A}/models/item/{base}_juramentad' + ('a' if base in ('lamina', 'lanca') else 'o'); m = json.load(open(arq + '.json')); raiz = N + 'item/' + os.path.basename(arq)
    for i, fo in enumerate(FO):
        tx = f'{N}item/{base}_forma_{fo}'; pr = {N + 'forma': (i + 1) / 20 - .01}
        if base == 'arco':
            for k, extra in enumerate(({}, {N + 'puxando': 1}, {N + 'puxando': 1, N + 'puxada': .6}, {N + 'puxando': 1, N + 'puxada': .95})):
                g(f'{A}/models/item/{base}_forma_{fo}_{k}.json', dict(parent='item/generated', textures=dict(layer0=tx + (f'_{k}' if k else '')), display=arco)); m['overrides'].append(dict(predicate={**pr, **extra}, model=f'{N}item/{base}_forma_{fo}_{k}'))
        else:
            chave = dict(t=tx, particle=tx) if base == 'baluarte' else dict(layer0=tx)
            for suf, pai, extra in (('', raiz + '_t0', {}), ('_guarda', raiz + '_guarda', {N + 'guarda': 1})):
                g(f'{A}/models/item/{base}_forma_{fo}{suf}.json', dict(parent=pai, textures=chave)); m['overrides'].append(dict(predicate={**pr, **extra}, model=f'{N}item/{base}_forma_{fo}{suf}'))
    g(arq + '.json', m)
# ------------------------------------------------------------------ partículas, sons
g(f'{A}/particles/brilho.json', dict(textures=[N + 'brilho'])); g(f'{A}/particles/runa.json', dict(textures=[f'{N}runa_{i}' for i in range(4)]))
g(f'{A}/sounds.json', {s: dict(subtitle=f'subtitles.sinopartido.{s}', sounds=[dict(name=N + s, stream=False, **({'attenuation_distance': 48} if s in ('badalada', 'rugido') else {}))]) for s in 'badalada aparo conjura fenda rugido esquiva nivel corrente'.split()})
# ------------------------------------------------------------------ tesouros
def it(n, w=1, a=1, b=1, fn=()): return dict(type='minecraft:item', name=n if ':' in n else N + n, weight=w, functions=([dict(function='minecraft:set_count', count=dict(type='minecraft:uniform', min=a, max=b))] if b > 1 else []) + list(fn))
def rolo(i, w): return it('pergaminho', w, fn=[dict(function='minecraft:set_components', components={N + 'feitico': i})])
def cofre(n, a, b, e): g(f'{D}/loot_table/{n}.json', dict(type='minecraft:chest', pools=[dict(rolls=dict(type='minecraft:uniform', min=a, max=b), entries=e)]))
cofre('casa', 2, 4, [it('minecraft:bread', 6, 1, 4), it('dobrao', 6, 1, 5), it('minecraft:apple', 4, 1, 3), it('minecraft:book', 2), it('elixir_vida', 2), it('minecraft:string', 3, 1, 4)])
cofre('forja', 3, 5, [it('minecraft:iron_ingot', 8, 1, 5), it('sonante_bruto', 6, 1, 4), it('dobrao', 5, 2, 8), it('lingote_sonante', 3, 1, 2), it('minecraft:coal', 6, 2, 8), it('minecraft:shield', 1)])
cofre('torre', 3, 5, [it('estilhaco_veio', 7, 2, 6), it('elixir_mana', 6, 1, 2), it('minecraft:lapis_lazuli', 5, 2, 8), rolo(7, 3), rolo(8, 2), rolo(10, 2), rolo(19, 2), rolo(20, 2), rolo(21, 1), it('minecraft:experience_bottle', 3, 1, 3)])
cofre('tesouro_real', 4, 7, [it('dobrao', 10, 8, 24), it('minecraft:diamond', 3, 1, 3), it('minecraft:gold_ingot', 6, 2, 8), it('lingote_sonante', 5, 2, 5), it('minecraft:golden_apple', 2), rolo(9, 1), rolo(12, 1), it('elixir_vida', 4, 1, 3)])
cofre('caravana', 3, 5, [it('dobrao', 9, 4, 14), it('minecraft:chain', 5, 1, 4), it('minecraft:iron_ingot', 4, 1, 4), it('elixir_vida', 4, 1, 2), it('minecraft:cooked_beef', 4, 1, 4), rolo(11, 1)])
cofre('santuario', 4, 6, [it('estilhaco_veio', 8, 3, 9), it('essencia_da_fenda', 6, 2, 5), it('elixir_mana', 5, 1, 3), rolo(9, 2), rolo(11, 2), rolo(12, 2), rolo(22, 2), rolo(23, 2), it('runa_veio', 1), it('runa_brasa', 1), it('fragmento_do_sino', 1)])
cofre('mercado', 4, 6, [it('coroa', 6, 1, 2), it('essencia_da_fenda', 6, 2, 6), it('elixir_furia', 4), it('unguento', 4, 1, 2), it('ferro_cadente', 2), it('corneta_da_fenda', 2), it('runa_penumbra', 1), rolo(10, 2), rolo(11, 2)])
cofre('masmorra', 5, 7, [it('dobrao', 9, 6, 18), it('coroa', 3), it('lingote_sonante', 6, 1, 4), it('estilhaco_veio', 6, 2, 6), it('elixir_vida', 5, 1, 3), it('elixir_mana', 4, 1, 2), it('elixir_furia', 2), it('elixir_pedra', 2), it('minecraft:golden_apple', 2), it('minecraft:diamond', 2, 1, 2), it('ferro_cadente', 2), it('runa_brasa', 1), it('runa_mare', 1), it('runa_penumbra', 1)] + [rolo(i, 1) for i in (7, 8, 9, 10, 11, 12, 19, 20, 21, 22, 23)])
cofre('masmorra_sala', 1, 2, [it('dobrao', 8, 2, 7), it('essencia_da_fenda', 6, 1, 2), it('elixir_vida', 4), it('elixir_mana', 3), it('estilhaco_veio', 4, 1, 3), it('unguento', 1)])
cofre('masmorra_chefe', 3, 4, [it('coroa', 6, 1, 3), it('ferro_cadente', 6, 1, 3), it('fragmento_do_sino', 2), it('minecraft:diamond', 4, 1, 3), it('lingote_cadente', 3), it('minecraft:enchanted_golden_apple', 1)])
def bloco(n, pool): g(f'{D}/loot_table/blocks/{n}.json', dict(type='minecraft:block', pools=[dict(rolls=1, entries=[pool])]))
seda = [dict(condition='minecraft:match_tool', predicate=dict(predicates={'minecraft:enchantments': [dict(enchantments='minecraft:silk_touch', levels=dict(min=1))]}))]
fort = dict(function='minecraft:apply_bonus', enchantment='minecraft:fortune', formula='minecraft:ore_drops')
for n in ('minerio_sonante', 'minerio_sonante_ardosia'): bloco(n, dict(type='minecraft:alternatives', children=[dict(type='minecraft:item', name=N + n, conditions=seda), it('sonante_bruto', fn=[fort])]))
bloco('cristal_veio', dict(type='minecraft:alternatives', children=[dict(type='minecraft:item', name=N + 'cristal_veio', conditions=seda), it('estilhaco_veio', 1, 1, 3, [fort])]))
bloco('nucleo_cadente', dict(type='minecraft:alternatives', children=[dict(type='minecraft:item', name=N + 'nucleo_cadente', conditions=seda), it('ferro_cadente', 1, 1, 2, [fort])]))
for n in ('bloco_sonante', 'rocha_veio', 'tijolo_entalhado', 'olho_veio', 'altar_sino', 'rocha_cadente', 'ampulheta'): bloco(n, it(n))
# ------------------------------------------------------------------ receitas
def forma(n, pad, k, c=1): g(f'{D}/recipe/{n}.json', dict(type='minecraft:crafting_shaped', category='misc', pattern=pad, key={a: dict(item=b if ':' in b else N + b) for a, b in k.items()}, result=dict(id=N + n if ':' not in n else n, count=c)))
def solta(arq, ing, n, c=1): g(f'{D}/recipe/{arq}.json', dict(type='minecraft:crafting_shapeless', category='misc', ingredients=[dict(item=i if ':' in i else N + i) for i in ing], result=dict(id=N + n, count=c)))
for t, tm in (('smelting', 200), ('blasting', 100)): g(f'{D}/recipe/lingote_sonante_{t}.json', dict(type='minecraft:' + t, category='misc', ingredient=[dict(item=N + i) for i in ('sonante_bruto', 'minerio_sonante', 'minerio_sonante_ardosia')], result=dict(id=N + 'lingote_sonante'), experience=1.0, cookingtime=tm))
L = dict(L='lingote_sonante')
forma('elmo_sonante', ['LLL', 'L L'], L); forma('peitoral_sonante', ['L L', 'LLL', 'LLL'], L); forma('calca_sonante', ['LLL', 'L L', 'L L'], L); forma('botas_sonante', ['L L', 'L L'], L); forma('bloco_sonante', ['LLL', 'LLL', 'LLL'], L)
solta('lingote_de_bloco', ['bloco_sonante'], 'lingote_sonante', 9); forma('tijolo_entalhado', ['SS', 'SS'], dict(S='minecraft:smooth_stone'), 4)
solta('elixir_vida', ['minecraft:glass_bottle', 'minecraft:sweet_berries', 'essencia_da_fenda'], 'elixir_vida'); solta('elixir_mana', ['minecraft:glass_bottle', 'minecraft:lapis_lazuli', 'estilhaco_veio'], 'elixir_mana')
forma('bussola_dos_reinos', [' E ', 'ECE', ' E '], dict(E='estilhaco_veio', C='minecraft:compass'))
for r, i in (('brasa', 'minecraft:blaze_powder'), ('mare', 'minecraft:prismarine_crystals'), ('penumbra', 'minecraft:echo_shard'), ('veio', 'cristal_veio')): forma('runa_' + r, ['EIE', 'IFI', 'EIE'], dict(E='estilhaco_veio', I=i, F='fragmento_do_sino'))
solta('dobrao', ['lingote_sonante'], 'dobrao', 5); solta('apito_de_osso', ['minecraft:bone', 'minecraft:bone', 'essencia_da_fenda'], 'apito_de_osso')
for t, tm in (('smelting', 300), ('blasting', 150)): g(f'{D}/recipe/lingote_cadente_{t}.json', dict(type='minecraft:' + t, category='misc', ingredient=dict(item=N + 'ferro_cadente'), result=dict(id=N + 'lingote_cadente'), experience=2.0, cookingtime=tm))
for a, pad in (('elmo', ['LLL', 'L L']), ('peitoral', ['L L', 'LLL', 'LLL']), ('calca', ['LLL', 'L L', 'L L']), ('botas', ['L L', 'L L'])):
    p2 = [q.replace('L', 'E') for q in pad]; r0 = p2[0]; p2[0] = r0; forma(a + '_veio', [q for q in p2[:-1]] + [p2[-1].replace('E', 'S', 1)], dict(E='estilhaco_veio', S='lingote_sonante')) ; forma(a + '_cadente', pad, dict(L='lingote_cadente'))
solta('coroa', ['dobrao'] , 'dobrao') if False else None
solta('coroa_trocada', ['coroa'], 'dobrao', 25)
solta('elixir_furia', ['minecraft:glass_bottle', 'minecraft:blaze_powder', 'essencia_da_fenda'], 'elixir_furia'); solta('elixir_pedra', ['minecraft:glass_bottle', 'minecraft:iron_ingot', 'essencia_da_fenda'], 'elixir_pedra'); solta('unguento', ['minecraft:bowl', 'minecraft:honey_bottle', 'estilhaco_veio'], 'unguento')
forma('ampulheta', ['LLL', 'GEG', 'LLL'], dict(L='lingote_sonante', G='minecraft:glass', E='essencia_da_fenda')); forma('chave_do_avesso', ['EFE', 'ECE', ' E '], dict(E='estilhaco_veio', F='fragmento_do_sino', C='ferro_cadente')); forma('corneta_da_fenda', ['E  ', 'BE ', ' BB'], dict(E='essencia_da_fenda', B='minecraft:bone'))
# ------------------------------------------------------------------ tags
def tag(p, v, ns=D): g(f'{ns}/tags/{p}.json', dict(replace=False, values=v))
M = f'{R}/data/minecraft'
tag('block/mineable/pickaxe', [N + i for i in ('minerio_sonante', 'minerio_sonante_ardosia', 'bloco_sonante', 'rocha_veio', 'cristal_veio', 'tijolo_entalhado', 'rocha_cadente', 'nucleo_cadente')], M); tag('block/needs_iron_tool', [N + 'minerio_sonante', N + 'minerio_sonante_ardosia', N + 'nucleo_cadente'], M)
for t, v in (('swords', ['lamina_juramentada', 'lanca_juramentada', 'baluarte_juramentado']), ('head_armor', ['elmo_sonante', 'elmo_veio', 'elmo_cadente']), ('chest_armor', ['peitoral_sonante', 'peitoral_veio', 'peitoral_cadente']), ('leg_armor', ['calca_sonante', 'calca_veio', 'calca_cadente']), ('foot_armor', ['botas_sonante', 'botas_veio', 'botas_cadente']), ('trimmable_armor', ['elmo_sonante', 'peitoral_sonante', 'calca_sonante', 'botas_sonante']), ('enchantable/bow', ['arco_juramentado'])): tag('item/' + t, [N + i for i in v], M)
tag('entity_type/can_breathe_under_water', [N + 'piranheira', N + 'boto_lume'], M); tag('entity_type/freeze_immune_entity_types', [N + 'geladico'], M)
RE = ('valmoria', 'kessendra', 'ormhald', 'igarauna')
tag('worldgen/structure/reinos', [f'{N}reino_{r}' for r in RE]); tag('worldgen/structure/caravanas', [N + 'caravana']); tag('worldgen/structure/santuarios', [N + 'santuario']); tag('worldgen/structure/mercados', [N + 'mercado'])
B = dict(valmoria='plains sunflower_plains meadow forest flower_forest birch_forest old_growth_birch_forest cherry_grove', kessendra='desert savanna savanna_plateau badlands', ormhald='snowy_plains taiga snowy_taiga old_growth_pine_taiga old_growth_spruce_taiga grove', igarauna='jungle sparse_jungle bamboo_jungle swamp dark_forest')
for r, b in B.items(): tag(f'worldgen/biome/tem_{r}', ['minecraft:' + x for x in b.split()])
tag('worldgen/biome/tem_ruinas', [f'#{N}tem_{r}' for r in RE] + ['minecraft:windswept_hills', 'minecraft:stony_peaks'])
# ------------------------------------------------------------------ geração de mundo
def est(n, lugar, bio, ada, reino=None): g(f'{D}/worldgen/structure/{n}.json', dict(type=N + 'lugar', biomes=f'#{N}{bio}', step='surface_structures', spawn_overrides=dict(monster=dict(bounding_box='full', spawns=[])), terrain_adaptation=ada, lugar=lugar, **({'reino': reino} if reino else {})))
for r in RE: est('reino_' + r, 'cidade', 'tem_' + r, 'beard_box', r)
est('caravana', 'caravana', 'tem_ruinas', 'beard_thin'); est('santuario', 'santuario', 'tem_ruinas', 'beard_thin'); est('mercado', 'mercado', 'tem_ruinas', 'beard_thin')
MT = ('cripta', 'templo', 'forja', 'raiz')
for i, (n, bi) in enumerate(zip(MT, ('plains sunflower_plains meadow forest birch_forest old_growth_birch_forest cherry_grove stony_shore', 'desert savanna savanna_plateau badlands eroded_badlands flower_forest beach', 'snowy_plains taiga snowy_taiga old_growth_pine_taiga old_growth_spruce_taiga windswept_hills windswept_gravelly_hills grove stony_peaks', 'jungle sparse_jungle bamboo_jungle swamp mangrove_swamp dark_forest windswept_forest'))):
    tag(f'worldgen/biome/tem_{n}', ['minecraft:' + x for x in bi.split()]); g(f'{D}/worldgen/structure/masmorra_{n}.json', dict(type=N + 'lugar', biomes=f'#{N}tem_{n}', step='underground_structures', spawn_overrides=dict(monster=dict(bounding_box='piece', spawns=[])), terrain_adaptation='none', lugar='masmorra', tema=i))
tag('worldgen/structure/masmorras', [f'{N}masmorra_{n}' for n in MT])
def conj(n, s, esp, sep, sal, ex=None): g(f'{D}/worldgen/structure_set/{n}.json', dict(structures=[dict(structure=N + i, weight=1) for i in s], placement=dict(type='minecraft:random_spread', spacing=esp, separation=sep, salt=sal, **({'exclusion_zone': dict(other_set=N + ex, chunk_count=7)} if ex else {}))))
conj('reinos', ['reino_' + r for r in RE], 34, 18, 74210331); conj('caravanas', ['caravana'], 20, 9, 51920477, 'reinos'); conj('santuarios', ['santuario'], 26, 11, 90331127, 'reinos'); conj('mercados', ['mercado'], 28, 12, 33719021, 'reinos'); conj('masmorras', ['masmorra_' + n for n in MT], 22, 10, 61120853, 'reinos')
def alvo(t, b): return dict(target=dict(predicate_type='minecraft:tag_match', tag='minecraft:' + t), state=dict(Name=N + b))
g(f'{D}/worldgen/configured_feature/minerio_sonante.json', dict(type='minecraft:ore', config=dict(size=7, discard_chance_on_air_exposure=0.1, targets=[alvo('stone_ore_replaceables', 'minerio_sonante'), alvo('deepslate_ore_replaceables', 'minerio_sonante_ardosia')])))
g(f'{D}/worldgen/placed_feature/minerio_sonante.json', dict(feature=N + 'minerio_sonante', placement=[dict(type='minecraft:count', count=7), dict(type='minecraft:in_square'), dict(type='minecraft:height_range', height=dict(type='minecraft:trapezoid', min_inclusive=dict(absolute=-40), max_inclusive=dict(absolute=56))), dict(type='minecraft:biome')]))
g(f'{D}/worldgen/configured_feature/veio.json', dict(type=N + 'veio', config={})); g(f'{D}/worldgen/placed_feature/veio.json', dict(feature=N + 'veio', placement=[dict(type='minecraft:biome')]))
# ------------------------------------------------------------------ o Avesso
g(f'{D}/dimension_type/avesso.json', dict(ultrawarm=False, natural=False, piglin_safe=False, respawn_anchor_works=False, bed_works=False, has_raids=False, has_skylight=True, has_ceiling=False, coordinate_scale=1.0, ambient_light=0.18, fixed_time=18000, logical_height=256, effects='minecraft:the_end', infiniburn='#minecraft:infiniburn_overworld', min_y=0, height=256, monster_spawn_light_level=11, monster_spawn_block_light_limit=8))
g(f'{D}/dimension/avesso.json', dict(type=N + 'avesso', generator=dict(type='minecraft:noise', settings='minecraft:floating_islands', biome_source=dict(type='minecraft:fixed', biome=N + 'avesso'))))
sp = lambda t, w, a, b: dict(type=N + t, weight=w, minCount=a, maxCount=b)
g(f'{D}/worldgen/biome/avesso.json', dict(has_precipitation=False, temperature=0.5, downfall=0.4, effects=dict(sky_color=0x1a2440, fog_color=0x1f4a58, water_color=0x3fd8c0, water_fog_color=0x0f4a48, grass_color=0x3f8f86, foliage_color=0x6a5fb0, particle=dict(options=dict(type='minecraft:warped_spore'), probability=0.006), ambient_sound='minecraft:ambient.warped_forest.loop'),
  spawners=dict(monster=[sp('estilhaco', 30, 1, 3), sp('ceifador', 18, 1, 2), sp('vitralho', 30, 2, 4), sp('lamparino', 20, 1, 2), sp('fiandeira', 18, 1, 2), sp('badalo', 8, 1, 1), sp('espelhado', 22, 1, 2)], creature=[], ambient=[], axolotls=[], underground_water_creature=[], water_creature=[], water_ambient=[], misc=[]), spawn_costs={}, carvers={},
  features=[[], [], [N + 'veio_avesso'], [], [], [], [N + 'ferro_avesso'], [], [], ['minecraft:patch_grass_forest', 'minecraft:trees_flower_forest'], []]))
g(f'{D}/worldgen/configured_feature/veio_avesso.json', dict(type=N + 'veio', config={})); g(f'{D}/worldgen/placed_feature/veio_avesso.json', dict(feature=N + 'veio_avesso', placement=[]))
g(f'{D}/worldgen/configured_feature/ferro_avesso.json', dict(type='minecraft:ore', config=dict(size=5, discard_chance_on_air_exposure=0.0, targets=[alvo('stone_ore_replaceables', 'nucleo_cadente')])))
g(f'{D}/worldgen/placed_feature/ferro_avesso.json', dict(feature=N + 'ferro_avesso', placement=[dict(type='minecraft:count', count=3), dict(type='minecraft:in_square'), dict(type='minecraft:height_range', height=dict(type='minecraft:uniform', min_inclusive=dict(absolute=10), max_inclusive=dict(absolute=150)))]))
print('ok')
