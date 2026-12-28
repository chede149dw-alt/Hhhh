"""Como as pessoas dizem cada poder, escrito do jeito que se fala em português do Brasil.

Ninguém fala nome de anime igual: "Chidori" sai "xidori" ou "tidori", "Bankai" sai "bancai" ou "bankái".
"""
FALADO = {
    "kamehameha": ["camê ramê rá", "câme râme rá", "camerramerrá", "camêamêá", "cá mê rá mê ráa", "camê camerrá"],
    "genki_dama": ["guênqui dama", "guenquidama", "gênqui dama", "guênqui damá", "djênqui dama", "guenki dáma"],
    "rasengan": ["rassengã", "razengã", "rassêngan", "rasengã", "rrassengám", "racengã"],
    "chidori": ["xidóri", "tchidóri", "xidôri", "tidóri", "tchídori", "xídori", "chidorí"],
    "shinra_tensei": ["xínra tensei", "xinrra tenssei", "xínrra tensêi", "chinra tensei", "xíra tensei", "xinra tensê"],
    "super_saiyajin": ["súper saiajin", "súper saiadjin", "súper saiajím", "super saia jin", "súper saiadjím", "súper sayajin"],
    "muralha_de_terra": ["muralha de terra", "muralha dji térra", "muralha terra", "muraia de terra"],
    "estacas_de_pedra": ["estacas de pedra", "istácas dji pédra", "estaca de pedra", "istaca de pedra"],
    "terremoto": ["terremoto", "terremôto", "terremótu", "térre moto"],
    "prisao_de_terra": ["prisão de terra", "prisão dji térra", "prizão terra", "prisãu de terra"],
    "meteoro": ["meteoro", "meteóru", "metióro", "mete óro"],
    "bola_de_fogo": ["bola de fogo", "bóla dji fôgo", "bola fogo", "bóla de fôgu"],
    "amaterasu": ["amaterassu", "amaterássu", "amaterazu", "amaterás", "amaterassú", "ama terásu"],
    "dragao_de_agua": ["dragão de água", "dragão dji água", "dragão d'água", "dragãu de ágoa"],
    "era_do_gelo": ["era do gelo", "éra do gêlo", "éra du jêlu", "a era do gelo"],
    "tornado": ["tornado", "tornádu", "tôrnado", "tornadô"],
    "kirin": ["quirin", "quírin", "kirím", "quirim", "quiríni", "quirê"],
    "final_flash": ["fáinal fléchi", "fainal flésh", "final fléchi", "fainou fléch", "finau fléchi", "fáinal flésh"],
    "makankosappo": ["macancossápo", "macancosapo", "macanco sápo", "macancossapô", "macacossápo", "macankossápu"],
    "kaioken": ["caioquen", "caiôquen", "caio quem", "caioquêm", "caiôqui", "cáioquen"],
    "teletransporte": ["teletransporte", "tele transpórte", "teletranspórtchi", "teletransporti"],
    "getsuga_tenshou": ["guetsuga tenxô", "guetissúga tenxô", "guétsuga tenxou", "guetsúga tênxo", "getsuga tenshô", "guessuga tenxô"],
    "bankai": ["bancai", "bankái", "bâncai", "ban cái", "bãncái"],
    "gomu_gomu": ["gomu gomu no pistol", "gômu gômu nô pístou", "gomo gomo no pistol", "gômu gômu no pistou", "gomugomu no pístol"],
    "haki_do_rei": ["ráqui do rei", "haqui do rei", "ráki du rêi", "raquí do rei", "áqui do rei"],
    "vazio_roxo": ["vazio roxo", "vaziu rôxu", "vazio rôcho", "vazíu rôxo"],
    "za_warudo": ["zá uarudo", "za varudo", "zá uárudo", "za uarúdo", "zauarudô", "tzá uarudo"],
    "expansao": ["expansão de domínio", "ispansão dji domíniu", "expansão do domínio", "expansão domínio"],
    "santuario": ["santuário", "santuáriu", "santoário", "santuario malevolente"],
    # pedaços do Kamehameha e da Genki Dama, que saem em duas partes
    "kame": ["camê", "câme", "camê ramê", "cá mê", "camerramê", "câme râme"],
    "ha": ["rá", "ráa", "ráaa", "rráa"],
    "vai": ["vai", "vái", "vaai", "vai vai"],
    "hadouken": ["radúquen", "radôuquem", "raduquem", "adúquen", "hadôuken", "radúqui"],
    "kienzan": ["quienzã", "quiênzan", "quienzam", "quien zã", "quiensã"],
    "clarao_solar": ["clarão solar", "clarãu solár", "clarão sola"],
    "big_bang_attack": ["bigui bengui atéqui", "big béng atáqui", "bigui bangui atáque", "big bang ataque", "bígui bêngue atéque"],
    "masenko": ["massênco", "macênco", "massenco", "mazênco", "massêncu"],
    "instinto_superior": ["instinto superior", "istinto superiô", "instintu superiór", "instinto supérior"],
    "tsukuyomi": ["tissucuiomi", "tsucuiômi", "sucuiomi", "tissúcu iômi", "tiçucuiome"],
    "susanoo": ["sussanôo", "sussanô", "suzanô", "sussa nou", "sussánoo"],
    "clones_das_sombras": ["clones das sombras", "clônis das sômbras", "clone das sombra", "clones da sombra"],
    "soco_serio": ["soco sério", "sôco sériu", "socu sério", "um soco sério"],
    "gran_rey_cero": ["gran rei cêro", "gram rei séro", "grã rei cero", "gran rêi céro", "grande rei cero"],
    "senbonzakura": ["sembonzacúra", "sembom zacura", "sembonsacúra", "senbônzacura", "sembo zacúra"],
    "quinta_marcha": ["quinta marcha", "quinta márxa", "quinta marxa"],
    "santoryu": ["santôriu", "santoriú", "santo riu", "santóriu", "santouriu"],
    "diable_jambe": ["diáble jâmbe", "diábou jambi", "diablo jambe", "diáble jam", "diabo jâmbi"],
    "punho_de_fogo": ["punho de fogo", "púnhu dji fôgo", "punho fogo", "punhu de fôgu"],
    "shambles": ["xâmbous", "xambles", "chambols", "xâmbles", "xâmbolis"],
    "oitavo_portao": ["oitavo portão", "oitavo portão", "oitavu purtão", "oitavo portão da morte", "oitavo portão, abrir", "oi tavo por tão"],
    "mestre_sapo": ["jutsu de invocação, mestre sapo", "jutsu de invocação mestre sapo", "jútisso dji invocação, mestri sapo", "jutsu di invocação mestre sápu", "djutsu de invocação, mestre sapo", "invocação, mestre sapo", "mestre sapo"],
    "kurama": ["jutsu de invocação, kurama", "jutsu de invocação kurama", "jútisso dji invocação, curama", "jutsu di invocação curâma", "djutsu de invocação, kurama", "invocação, kurama", "kurama"],
    "detroit_smash": ["detróiti ismésh", "detroit esmêsh", "detróit ismach", "detróiti smech", "ditróite isméshi"],
    "plus_ultra": ["plus últra", "plâs ultra", "plus ultrá", "plús úutra", "pluz ultra"],
    "kokusen": ["cocúsen", "cocussen", "cocuzên", "cócussen", "cocúcem"],
    "tecnica_azul": ["técnica azul", "téquinica azúu", "técnica azú", "téc nica azul"],
    "po_de_diamante": ["pó de diamante", "pó dji djiamânti", "pó diamante", "pô de diamante"],
    "escudo_aereo": ["escudo de ataque aéreo", "escudo dji ataqui aéreo", "escudo de ataque aério", "iscudo djataqui aéreo", "escudo de ataque a éreo"],
    "escudo_em_area": ["escudo em área", "iscudo em ária", "escudo em área", "escudo enhária", "escudo em á rea"],
    "mahoraga": ["general mahoraga", "mahoraga", "maoraga", "general maôraga", "marroraga", "general divino mahoraga", "general marroraga"],
    "shoryuken": ["xoriúquen", "xôriu quem", "xoriúqui", "xóriuquen", "choriúquen", "xoriuquêm"],
    "leigan": ["leigã", "lêigan", "rêigan", "leigám", "lei gã", "reigã"],
    "chamas_negras": ["chamas negras mortais", "xâmas négras mortáis", "chama negra mortal", "xamas negras mortais"],
    "forca_pegaso": ["me dê sua força, pégaso", "mi dê sua força pégaso", "me dá sua força pégaso", "me dê a sua força, pégazo", "me dê força pégaso"],
    "colera_do_dragao": ["cólera do dragão", "cólera du dragão", "a cólera do dragão", "cólera dragão"],
    "excalibur": ["ecscálibur", "iscálibur", "escalibúr", "ecscalíbur", "écscalibur", "escalíbur"],
    "execucao_aurora": ["execução aurora", "ezecução auróra", "execussão aurora", "ezecução da aurora"],
    "outra_dimensao": ["outra dimensão", "ôtra dimensão", "outra djimensão", "ôtra dimensãu"],
    "explosao_galactica": ["explosão galáctica", "isplosão galática", "explosão galática", "isplosão galátchica"],
    "corrente_de_andromeda": ["corrente de andrômeda", "correnti dji andrômeda", "corrente andrômeda", "corrente da andrômeda", "correntes de andrômeda"],
    "ave_fenix": ["ave fênix", "ávi fênis", "ave fênis", "ávi fênics", "ave fênicis"],
    "agulha_escarlate": ["agulha escarlate", "agúlha iscarlátchi", "agulha escarláti", "agulha iscarlate"],
    "relampago_de_plasma": ["relâmpago de plasma", "relâmpagu dji plásma", "relâmpago plasma", "relâmpo de plasma"],
    "punhos_espectrais": ["punhos espectrais", "púnhus ispectráis", "punho espectral", "punhos ispectrais", "punhos espectral"],
    "erga_se": ["érga-si", "erga-se", "érga se", "érgassi", "ergam-se", "érgam si"],
    "zoltraak": ["zoltráqui", "zoltraque", "zóltrac", "zoltrác", "zou tráqui"],
    "sessenta_e_quatro_palmas": ["sessenta e quatro palmas", "sessenta i quatro pálmas", "oito trigramas, sessenta e quatro palmas", "sessentiquatro palmas", "oito trigramas sessenta e quatro golpes"],
    "lotus_primaria": ["lótus primária", "lótus primaria", "lótu primária", "lótus primáriu", "a lótus primária"],
    "caixao_de_areia": ["caixão de areia", "caxão dji areia", "caixão da areia", "caxãu de aréia", "funeral do deserto"],
    "kikoho": ["quicorrô", "quicorrôu", "quicórro", "quico rô", "kikohô", "quicôrrou"],
    "muralha_de_cristal": ["muralha de cristal", "muralha dji cristau", "muralha cristal", "muraia de cristal"],
    "chifrada_solar": ["chifrada solar", "xifrada solár", "chifrada sola", "chífrada solar"],
    "estouro_da_manada": ["estouro da manada", "istôro da manada", "estoro da manada", "estouro de manada"],
    "espelho_partido": ["espelho partido", "ispêlhu partidu", "espelho partídu", "ispelho partido"],
    "mare_de_prata": ["maré de prata", "maré dji prata", "maré prata", "a maré de prata"],
    "rugido_do_meio_dia": ["rugido do meio-dia", "rujidu du mei dia", "rugido do meio dia", "rugido meio dia"],
    "jardim_de_luz": ["jardim de luz", "jardím dji luis", "jardim de lúis", "jardim luz"],
    "peso_do_mundo": ["peso do mundo", "pêzu du mundu", "o peso do mundo", "peso do mûndo"],
    "ferrao_do_crepusculo": ["ferrão do crepúsculo", "ferrãu du crepúsculu", "ferrão crepúsculo", "ferrão do crepusco"],
    "flecha_do_infinito": ["flecha do infinito", "flécha du infinitu", "flecha infinito", "fléxa do infinito"],
    "salto_da_montanha": ["salto da montanha", "sáutu da montanha", "salto montanha", "salto da montânia"],
    "rio_de_estrelas": ["rio de estrelas", "ríu dji istrelas", "rio das estrelas", "rio de estrela"],
    "cardume_celeste": ["cardume celeste", "cardúmi celésti", "cardume do céu, celeste", "cardumi celeste"],
    "ultima_estrela": ["última estrela", "úutima istrela", "a última estrela", "última istréla"],
    "raposa_boreal": ["raposa boreal", "rapôza boreau", "raposa boreau", "raposa bôreal", "a raposa boreal"],
    "armadura_aries": ["armadura de áries", "armadura dji áris", "armadura áries", "armadúra de áris"],
    "armadura_touro": ["armadura de touro", "armadura dji tôro", "armadura touro", "armadúra de tôro"],
    "armadura_gemeos": ["armadura de gêmeos", "armadura dji gêmius", "armadura gêmeos", "armadúra de gêmius"],
    "armadura_cancer": ["armadura de câncer", "armadura dji câncê", "armadura câncer", "armadúra de câncê"],
    "armadura_leao": ["armadura de leão", "armadura dji leãu", "armadura leão", "armadúra de leãu"],
    "armadura_virgem": ["armadura de virgem", "armadura dji vírgi", "armadura virgem", "armadúra de vírgi"],
    "armadura_libra": ["armadura de libra", "armadura dji líbra", "armadura libra", "armadúra de líbra"],
    "armadura_escorpiao": ["armadura de escorpião", "armadura dji iscorpião", "armadura escorpião", "armadúra de iscorpião"],
    "armadura_sagitario": ["armadura de sagitário", "armadura dji sagitáriu", "armadura sagitário", "armadúra de sagitáriu"],
    "armadura_capricornio": ["armadura de capricórnio", "armadura dji capricórniu", "armadura capricórnio", "armadúra de capricórniu"],
    "armadura_aquario": ["armadura de aquário", "armadura dji aquáriu", "armadura aquário", "armadúra de aquáriu"],
    "armadura_peixes": ["armadura de peixes", "armadura dji pêxis", "armadura peixes", "armadúra de pêxis"],
    # o chamado: sem ele nenhuma armadura vem
    "constelacao": ["venha a mim, minha constelação protetora", "venha a mim minha constelação protetora", "vem a mim, minha constelação protetora", "venha mim, minha costelação protetora", "minha constelação protetora"],
    # versos dos feitiços, na ordem
    "trovao_1": ["por ordem do meu poder", "pela ordem do meu poder", "por órdi do meu podê"],
    "trovao_2": ["decifre as leis da natureza", "e decifre as leis da natureza", "dessifri as lei da natureza", "decifra as leis da natureza"],
    "trovao_3": ["e faça o meu inimigo temer", "faça meu inimigo temer", "i faça o meu inimigo temê", "faça o meu inimigo temer"],
    "trovao_4": ["diante do raio", "djiante do ráio", "diânti do raio", "diante dos raios"],
    "trovao_5": ["trovão", "trovãu", "trovãão"],
    "abismo_1": ["eu chamo a escuridão", "eu xâmo a iscuridão", "eu chamo escuridão", "chamo a escuridão"],
    "abismo_2": ["que existia antes das estrelas", "qui izistia antes das istrelas", "que existia antes da estrela"],
    "abismo_3": ["devore a luz e devore o céu", "devóri a luz i devóri o céu", "devore a luz devore o céu"],
    "abismo_4": ["e não deixe nada de pé", "não deixe nada de pé", "i num dexa nada de pé", "e não deixa nada em pé"],
    "abismo_5": ["abismo", "abísmu", "abizmo"],
}
ANTIGOS = set(list(FALADO)[:list(FALADO).index("hadouken")])

"""Conversa de jogo com palavras parecidas com as dos poderes: nada aqui pode soltar golpe."""
CONVERSA = """tem uma raposa na neve | a raposa roubou a galinha | que frio boreal | bora real
que sol é esse | o carneiro me deu uma chifrada | olha a manada de vaca | quebrou o espelho | a maré subiu | prata e ouro | meio-dia eu almoço | meu jardim ficou bonito | que peso é esse | o fim do mundo | ferrão de abelha | flecha e arco | sobe a montanha | dá um salto aí | o rio secou | que estrela bonita | cardume de peixe | é a última vez | a última tocha
fiz uma armadura de ferro | armadura de diamante | armadura de couro | cadê a minha armadura | qual é o seu signo | sou de leão | tem um peixe no aquário | o touro correu | vem aqui, vem | olha a constelação | vidro de cristal | muralha da china
espectro no nether | punho machucado | a leitura é legal | leva o gado | o rei ganhou | chama a galera | essa roupa é negra | me dê uma espada | me dá sua picareta | faz força aí | cadê o cavalo | ele ficou com raiva | cala a boca | escala a montanha
executa o comando | a aurora boreal | outra vez isso | outra coisa | que dimensão é essa | portal da outra dimensão do nether | explodiu tudo | que explosão foi essa | a galáxia é grande | corrente de ferro | prende na corrente | ave maria | feliz ano novo
agulha e linha | que relâmpago | a tela é de plasma | e agora, e agora | ora bolas | ergue essa parede | levanta daí | sou craque | soltaram o cachorro | sessenta e quatro blocos | bate palma | quatro diamantes | escola primária | a flor de lótus
caixa de areia | caixão do vampiro | castelo de areia | quico e chaves | que corrida | churrasco hoje | o chuveiro quebrou | abre o portão da fazenda | fecha o portão | é o oitavo que eu mato | tem um sapo no pântano | olha o sapo ali | mestre, me ajuda aqui | jutsu de invocação
o meu mestre falou | eu durmo na cama | que cama é essa | cadê o meu escudo | faz um escudo aí | segura com o escudo | escudo de ferro | esse escudo é bom demais | a área tá limpa | que área é essa | sai dessa área | ataque aéreo
o general mandou atacar | em geral eu jogo assim | agora eu morei | pega o escudo na área do baú | fala galera, beleza? | corre que tem um creeper atrás de você | pega a picareta aí | eu caí na lava de novo | quem foi que caiu | caiu quem
me dá um pouco de pedra | tem terra demais no meu inventário | cadê a muralha da vila | acabou a comida, me passa um pão | o rei mandou construir uma casa
vamos pra caverna | olha o tamanho daquele dragão | bebe água, cara | que frio, tá um gelo aqui | tá pegando fogo na casa | chuta a bola pra cá | a bola é minha
o baú tá vazio | pinta de roxo | eu gosto de roxo | isso é uma prisão | preso na cadeia | a terra tremeu | o tempo parou | para o tempo aí | bate nele, bate nele
espera, espera, espera | não, não, não | cuidado aí atrás | que transporte é esse | tela preta aqui | a tela travou | super legal | super forte esse zumbi | sai já daí
o final foi muito bom | no final eu ganhei | bancário trabalha no banco | senta no banco aí | ban nele | que caro isso | o que é isso cara | a gente vai jogar amanhã
domina a área | o domínio é meu | santo deus | santa paciência | a expansão do mapa ficou boa | era uma vez um porco | era isso que eu queria | tornei a perder tudo
esse mod é muito massa | aumenta o som | abaixa o volume | meu microfone tá ligado | testando, um, dois, três | alô, alô, som | tá me ouvindo | não tô te ouvindo
cama, cadeira e mesa | come a carne | me chama lá | ama a mãe | rasga o papel | rapaz do céu | ganha essa pra mim | rá rá rá, muito engraçado | ha ha ha ha
qui nem doido | queria um diamante | química é difícil | chinelo no pé | cheiro ruim | china e japão | tensão no jogo | tem sei lá quantos | gente do céu | guerra é guerra
gueto da cidade | tem show hoje | gomo de laranja | pistola de água | no pistão eu coloquei a redstone | aqui do lado | aqui é do rei | haja paciência | macaco no sapo
que soco foi esse | soco nele | é sério isso | fala sério | que clarão foi esse | o sol tá se pondo | a quinta casa da rua | quinta feira | marcha ré | o carro na quinta
punho fechado | fogo na floresta | respira fundo | respiração boca a boca | técnica nova | o céu azul | azul e amarelo | achei diamante | pó de pedra | o pó da redstone
clone do meu irmão | a sombra da árvore | sombra e água fresca | meu instinto dizia | o superior dele | grande coisa | o rei morreu | santo antônio | meu santo | diabo de bicho
vai chover raio hoje | que trovão forte | a natureza é linda | por favor me ajuda | em ordem alfabética | o poder dele acabou | meu inimigo morreu | decifra isso aí | as estrelas do céu
tá uma escuridão aqui | apaga a luz | acende a luz | caiu no abismo da caverna | fica de pé | não deixa nada no chão | sucuri é cobra | suzana chegou | o coco caiu | coco gelado
macarrão com queijo | sapo na lagoa | amanhã te ajudo | amar é bom | mate essa aranha | meteu o pé | metrô lotado | meia hora esperando | teclado novo | terminou o moto
estaca zero | está com pedra na mão | está cá | escada de pedra | bloco de terra | porta de ferro | espada de madeira | arco e flecha | flash da câmera | saia daí jim
minha senhora | que isso, meu irmão | deixa comigo | bora bora bora | opa, tudo bem | valeu, falou | tô chegando | me segue lá | se inscreve no canal | ativa o sininho"""
FRASES = [f.strip() for l in CONVERSA.splitlines() for f in l.split("|") if f.strip()]
