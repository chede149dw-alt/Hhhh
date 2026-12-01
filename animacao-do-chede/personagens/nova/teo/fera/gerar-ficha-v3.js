// Ficha da fera v3 (antes x depois + vistas). Uso: node gerar-ficha-v3.js <raiz> <saida.jpg>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const raiz = process.argv[2], saida = process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message)); p.on('console', (m) => console.log(m.text()));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/personagem-base.js', 'personagens/nova/cores.js', 'personagens/nova/equipamento.js', 'personagens/nova/teo/teo.js', 'personagens/nova/teo/teo-jogo.js', 'personagens/nova/teo/teo-lobisomem-v2.js', 'personagens/nova/teo/teo-lobisomem.js', 'efeitos/valdor.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => document.fonts.load('900 98px Inter'));
  const b64 = await p.evaluate(() => {
    const W = 2800, H = 1500, c = document.getElementById('c'); c.width = W; c.height = H; const g = c.getContext('2d');
    g.fillStyle = '#E8E2D6'; g.fillRect(0, 0, W, H);
    const it = (f, v, pose, reg, ex) => ({ fabrica: f, vista: v, pose, registroPoses: reg, expressao: ex });
    const L = [
      [it('criarTeoLobisomemV2', 'frente', 'parado', 'TEO_LOBISOMEM_V2_POSES', 'raiva'), 220, 'ANTES'],
      [it('criarTeoLobisomem', 'frente', 'parado', 'TEO_LOBISOMEM_POSES', 'raiva'), 660, 'FRENTE'],
      [it('criarTeoLobisomem', 'tq', 'tq', 'TEO_LOBISOMEM_POSES', 'raiva'), 1110, '3/4'],
      [it('criarTeoLobisomem', 'perfil', 'perfil', 'TEO_LOBISOMEM_POSES', 'raiva'), 1540, 'PERFIL'],
      [it('criarTeoLobisomem', 'costas', 'costas', 'TEO_LOBISOMEM_POSES', 'raiva'), 2000, 'COSTAS'],
      [it('criarTeoLobisomem', 'frente', 'rugindo', 'TEO_LOBISOMEM_POSES', 'rugido'), 2470, 'RUGINDO'],
    ];
    for (const [item, x, txt] of L) { window.desenharItem(g, item, x, 1350, 1150); g.font = '900 40px Inter'; g.fillStyle = '#3A2A20'; g.textAlign = 'center'; g.fillText(txt, x, 1440); }
    return c.toDataURL('image/jpeg', 0.9).split(',')[1];
  });
  fs.writeFileSync(saida, Buffer.from(b64, 'base64')); await b.close();
})();
