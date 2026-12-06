# VALDOR · Estilo de animação v2 (a partir dos vídeos de referência)

Vídeos estudados: `referencias/nova/videos/ref-3d-01..04`, `ref-batalha-2..6`, `ref-batalha-luz`, `ref-parte1..4`.
Este guia vale para a Parte 7 em diante (e para refazer partes antigas, se o autor pedir).

## 1. Luz e cor (o que mais muda)
- **Cada cena tem uma cor dominante:** arena/fogo = laranja-vermelho; floresta/noite = verde-escuro e azul; cidade de dia
  = céu azul e luz quente; ciência = azul-petróleo; vida real = azul-noturno.
  No motor: `"cinema": { "paleta": "fogo" | "quente" | "frio" | "noite" | "neutro", "contraste": 0..1, "topoBase": 0..1 }`
  em cada plano do roteiro (.json).
- **Mais contraste e saturação**, sombras profundas e **topo e base da tela escurecidos** (as referências quase sempre têm
  o alto e o pé da imagem mais escuros, deixando o olho no meio).
- **Luz de contorno (contraluz) forte** nos personagens, do lado da fonte de luz (tocha, sol, letreiro): `luz: { forca: 1 }`.
- **Fontes de luz estouram** (bloom): tochas, lanternas, magias, letreiros.

## 2. Profundidade
- **Primeiro plano escuro e desfocado** passando nas bordas (samambaia, pedra, grade, tocha, ombro de alguém):
  `Cinema.primeiroPlano(ctx, 'pedras' | 'folhas' | 'grade' | 'tochas', t, { lado, forca, desfoque, cor })`.
- **Fundo desfocado** atrás de quem fala (profundidade de campo), personagem sempre nítido.
- **Sombra no chão** bem marcada, comprida, do lado oposto da luz.

## 3. Câmera (vocabulário das referências)
- **Close no rosto** para reação e fala curta (rosto ocupa 1/3 da tela).
- **Por cima do ombro** quando alguém olha algo (cartaz, inimigo, celular).
- **Câmera baixa** (de baixo para cima) para o herói e para monstros grandes.
- **De cima (zenital)** para mostrar posição, cerco, mapa.
- **Detalhe**: pés andando, mão pegando um objeto, botas, arma.
- **Silhueta contra a luz** nos momentos dramáticos.
- Corte a cada 1,5–3 s; cada plano com um movimento lento (aproximar, girar pouco, subir).

## 4. Movimento
- **Preparo → golpe rápido → passa do ponto → volta** (já no `FERA_MOV`).
- **Pose de impacto segura por 2–3 quadros** (congela no acerto) + quadro branco + número de dano.
- **Rastro de movimento** nos golpes e saltos rápidos: `Cinema.eco(ctx, camada, dx, dy)`.
- **Caminhada de verdade** (passo alternado, `caminhar: t`), nunca pose de "pernas abertas" parada.
- **Respiração e balanço** em quem está parado (juba, capa, rabo).

## 5. Interface e ciência
- Painéis de **vidro escuro com borda clara e brilho**, botões grandes, números animados.
- Ciência: fundo azul-petróleo com grade, objetos **com volume** (esferas brilhantes, desfoque de perto/longe), números
  pequenos ao lado.

## 6. Legenda
- 2–3 palavras, branca, grossa, palavra-chave em amarelo; desvia de rostos **e dos avisos na tela** (`api.rosto`).
