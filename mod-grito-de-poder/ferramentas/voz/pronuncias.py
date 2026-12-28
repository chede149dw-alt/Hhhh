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
}

"""Conversa de jogo com palavras parecidas com as dos poderes: nada aqui pode soltar golpe."""
CONVERSA = """fala galera, beleza? | corre que tem um creeper atrás de você | pega a picareta aí | eu caí na lava de novo | quem foi que caiu | caiu quem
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
macarrão com queijo | sapo na lagoa | amanhã te ajudo | amar é bom | mate essa aranha | meteu o pé | metrô lotado | meia hora esperando | teclado novo | terminou o moto
estaca zero | está com pedra na mão | está cá | escada de pedra | bloco de terra | porta de ferro | espada de madeira | arco e flecha | flash da câmera | saia daí jim
minha senhora | que isso, meu irmão | deixa comigo | bora bora bora | opa, tudo bem | valeu, falou | tô chegando | me segue lá | se inscreve no canal | ativa o sininho"""
FRASES = [f.strip() for l in CONVERSA.splitlines() for f in l.split("|") if f.strip()]
