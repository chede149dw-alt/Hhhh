// Ficha dos personagens novos da Parte 6. Uso: node gerar-ficha.js <raiz> <saida.png>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const raiz = process.argv[2], saida = process.argv[3];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  p.on('pageerror', (e) => console.error('ERRO', e.message)); p.on('console', (m) => console.log(m.text()));
  await p.goto('file://' + path.join(raiz, 'motor/palco.html'));
  for (const s of ['motor/personagem-base.js', 'personagens/nova/cores.js', 'personagens/nova/equipamento.js', 'personagens/nova/cacadores.js', 'personagens/nova/fosso.js', 'efeitos/valdor.js']) await p.addScriptTag({ path: path.join(raiz, s) });
  await p.evaluate(() => document.fonts.load('900 98px Inter'));
  const b64 = await p.evaluate(() => {
    const W = 2400, H = 1900, c = document.getElementById('c'); c.width = W; c.height = H; const g = c.getContext('2d');
    const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#120E1A'); gr.addColorStop(0.6, '#20182C'); gr.addColorStop(1, '#0C0A12'); g.fillStyle = gr; g.fillRect(0, 0, W, H);
    g.font = '900 68px Inter'; g.fillStyle = '#FFD27A'; g.textAlign = 'left'; g.fillText('PARTE 6 · PERSONAGENS NOVOS', 60, 100);
    g.font = '700 30px Inter'; g.fillStyle = '#E2D6EA'; g.fillText('A mãe do Davi (vida real), o anunciador do Fosso e o público da arena.', 60, 150);
    const painel = (x0, w, titulo, txt, cor) => {
      g.fillStyle = 'rgba(255,255,255,0.04)'; g.beginPath(); g.roundRect(x0, 200, w, 1660, 30); g.fill(); g.strokeStyle = cor; g.lineWidth = 3; g.stroke();
      g.font = '900 54px Inter'; g.fillStyle = '#FFFFFF'; g.textAlign = 'center'; g.fillText(titulo, x0 + w / 2, 270);
      g.font = '700 26px Inter'; g.fillStyle = '#E2D6EA'; const pal = txt.split(' '); let ln = '', y = 1760; for (const q of pal) { if (g.measureText(ln + q).width > w - 80) { g.fillText(ln, x0 + w / 2, y); ln = ''; y += 34; } ln += q + ' '; } g.fillText(ln, x0 + w / 2, y);
    };
    const close = (x0, w, it, bg) => { g.save(); g.beginPath(); g.roundRect(x0 + 40, 1340, w - 80, 360, 24); g.clip(); g.fillStyle = bg; g.fillRect(x0 + 40, 1340, w - 80, 360); window.desenharItem(g, it, x0 + w / 2, 1340 + 2000 * 0.98, 2000); g.restore(); g.strokeStyle = 'rgba(255,255,255,0.3)'; g.lineWidth = 3; g.beginPath(); g.roundRect(x0 + 40, 1340, w - 80, 360, 24); g.stroke(); };
    // Mãe
    { const x0 = 40, w = 760; painel(x0, w, 'MÃE DO DAVI', 'Vida real. Coque, óculos, brincos de argola, cardigã vinho. Na cena final: o capacete numa mão e a nota de R$ 8.430 na outra.', 'rgba(255,170,150,0.45)');
      Valdor.brilhoRadial(g, x0 + w / 2, 900, 520, '255,190,140', 0.16);
      const it = (v, pose, o = {}) => ({ fabrica: 'criarMae', opcoes: o, vista: v, pose });
      window.desenharItem(g, it('frente', 'parado'), x0 + 220, 1290, 880);
      window.desenharItem(g, it('tq', 'parado', { capacete: true, nota: true }), x0 + 550, 1290, 880);
      close(x0, w, it('frente', 'parado'), '#2A1E24'); }
    // Anunciador
    { const x0 = 830, w = 760; painel(x0, w, 'ANUNCIADOR DO FOSSO', 'Dentro do jogo. Cartola com faixa dourada, bigode enrolado, casaco roxo com ombreiras douradas e um megafone de cristal que acende quando ele fala.', 'rgba(190,150,255,0.45)');
      Valdor.brilhoRadial(g, x0 + w / 2, 900, 520, '170,130,255', 0.2);
      const it = (v, pose, o = {}) => ({ fabrica: 'criarAnunciador', opcoes: o, vista: v, pose });
      window.desenharItem(g, it('frente', 'parado'), x0 + 220, 1300, 820);
      window.desenharItem(g, it('tq', 'acenando', { brilho: 1 }), x0 + 550, 1300, 820);
      close(x0, w, it('frente', 'parado'), '#1E1630'); }
    // Público
    { const x0 = 1620, w = 740; painel(x0, w, 'PÚBLICO DA ARENA', 'Jogadores de todos os níveis na arquibancada, sem armas, gritando e vaiando. Os caçadores da Parte 5 mais 4 cores novas (azul, mostarda, verde, laranja).', 'rgba(255,210,120,0.45)');
      Valdor.brilhoRadial(g, x0 + w / 2, 900, 520, '255,200,120', 0.16);
      for (let i = 0; i < 8; i++) { const fila = i < 4 ? 0 : 1, col = i % 4; window.desenharItem(g, { fabrica: 'criarPublico', opcoes: { variante: i }, vista: i % 3 === 0 ? 'tq' : 'frente', pose: i % 2 ? 'acenando' : 'parado' }, x0 + 110 + col * 175, 830 + fila * 520, 420); }
      g.font = '800 30px Inter'; g.fillStyle = '#FFD27A'; g.textAlign = 'center'; g.fillText('8 variações', x0 + w / 2, 1470); }
    return c.toDataURL('image/png').split(',')[1];
  });
  fs.writeFileSync(saida, Buffer.from(b64, 'base64')); await b.close();
})();
