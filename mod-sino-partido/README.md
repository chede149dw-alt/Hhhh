# O Sino Partido

Mod de RPG original para **Minecraft Java 1.21.1 (Fabric)**. Um sino gigante e rachado paira no céu; a cada badalada, fendas se abrem e soltam hordas que crescem com você.

![Reino de Kessendra](fotos/kessendra.jpg)

## Instalar

1. Instale o [Fabric Loader](https://fabricmc.net/use/installer/) para a versão **1.21.1**.
2. Coloque na pasta `mods` o `sino-partido-1.0.0.jar` e a [Fabric API](https://modrinth.com/mod/fabric-api) para 1.21.1.
3. Entre num mundo **novo**, para as cidades poderem gerar. Em multijogador, o servidor e todos os jogadores precisam do mod.

## O que tem

| Sistema | Resumo |
|---|---|
| Juramentos | Guerreiro, Arqueiro, Lanceiro e Guardião, cada um com relíquia própria, combo e 3 habilidades |
| Espécies | Humano, Guará, Tatum, Arari e Jacarin, com dons e aparência próprios |
| Combate | combo de 3 golpes, defesa, aparo perfeito, esquiva com invulnerabilidade, vigor, tiro perfeito |
| Magia | 14 feitiços, lançados **falando no microfone** ou pela roda |
| Veios do dragão | linhas de energia no mundo que recuperam mana e pagam as magias mais fortes |
| Reinos | Valmória, Kessendra, Ormhald e Igaraúna: cidades com castelo, guilda, ferreiro, mago, estalagem e feira |
| Trocas | moeda (dobrão), lojas por reino e preços que caem com a reputação |
| Companheiros | cativos das caravanas de grilhões: pague o resgate ou vença os carcereiros, e quem for solto pode lutar ao seu lado |
| Hordas | ondas que escalam com o número da badalada, o seu nível e o tamanho do grupo |
| Chefes | Vorgrun, Boiúna, Zuarana e Ignaroc, com 3 fases e golpes sempre anunciados |
| Extras | contratos, runas, armadura sonante, montaria Tatuaçu, tesouros |

## Controles

| Tecla | Ação |
|---|---|
| **V** (segurar) | falar um feitiço |
| **B** (segurar) | roda de feitiços |
| **C** | lançar o feitiço preparado |
| **Alt esquerdo** | esquivar |
| **R / G / H** | habilidades (níveis 1, 5 e 12) |
| **K** | Livro do Juramentado: atributos, feitiços, reinos e guia |
| Botão direito | defender, aparar ou puxar o arco |

## Feitiços

`chama acesa` · `água calma` · `vento cortante` · `raiz funda` · `onda forte` · `estrela viva` · `chuva de fogo` · `asas do vento` · `terra firme` · `toque do sino` · `manto da noite` · `fome da sombra` · `pulso do mundo` · `dragão antigo`

A voz é reconhecida no próprio computador, sem internet, e o microfone só abre com a tecla apertada.

## Comandos (operador)

`/sino horda [número]` · `/sino proxima <segundos>` · `/sino encerrar` · `/sino nivel <n>` · `/sino chefe <nome>` · `/sino feiticos` · `/sino companheiro <espécie>` · `/sino recomecar`

## Ajustes

`config/sinopartido.json`: dias entre badaladas, dificuldade das hordas, XP, número de companheiros, sino no céu e voz.

## Desenvolver

```bash
gradle build                                   # gera build/libs/sino-partido-1.0.0.jar
ferramentas/jogar.sh testes                    # testes automáticos dentro do jogo
ferramentas/jogar.sh ui,bichos,povos           # joga sozinho e tira fotos (Linux com Xvfb)
gradle jogoReal -Proteiro=testes               # os mesmos testes no jar final
python3 ferramentas/gerar_modelos.py           # criaturas (também: gerar_arte, gerar_dados, gerar_sons, gerar_textos)
```
