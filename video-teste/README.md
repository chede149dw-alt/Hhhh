# Vídeos com Remotion

Vídeo vertical (1080x1920, 10 s) feito com [Remotion](https://www.remotion.dev/).

- Textos e nome da marca: `src/NovaColecao.tsx` (constantes `MARCA`, `TEMPORADA`, `PECAS`, `FRASE`)
- Cores: objeto `CORES` no mesmo arquivo
- Fontes: Playfair Display e Inter, em `public/fonts`

```bash
npm install
npm run studio   # pré-visualização no navegador
npm run render   # gera out/nova-colecao.mp4
```

## Curiosidade Minecraft

Vídeo vertical de 22 s sobre a origem do Creeper, em motion graphics no estilo pixel (arte original, sem assets do jogo).

- Cenas e textos: `src/minecraft/CuriosidadeMinecraft.tsx`
- Tempos das cenas (usados pelo vídeo e pela trilha): `src/minecraft/timing.json`
- Trilha e efeitos sintetizados: `python3 scripts/gerar_trilha.py` (gera `public/minecraft/trilha.wav`)

```bash
npx remotion render CuriosidadeMinecraft out/curiosidade-minecraft.mp4
```

## Animação em blocos (3D)

Animação 3D de 8 s no estilo blocado, com personagem e cenário originais (three.js via `@remotion/three`): o Beto caminha, pula, acena e a câmera gira no final.

- Cena, personagem, câmera e textos: `src/blocos/AnimacaoBlocos.tsx`
- Os tempos de cada ação ficam nos `interpolate(frame, [...])` do personagem e da câmera

```bash
npx remotion render AnimacaoBlocos out/animacao-blocos.mp4 --gl=angle
```
