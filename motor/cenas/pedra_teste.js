// Teste de pedra + luz: 3 painéis 1080x1920 lado a lado
window.TAMANHO = [3240, 1920];
const LUZ_CAVERNA = { ambiente: '#3a2a4a', fontes: [{ x: -60, y: 700, r: 900, cor: '#ff8a3a', i: 0.9 }, { x: 1140, y: 700, r: 900, cor: '#ff8a3a', i: 0.9 }, { x: 540, y: 1250, r: 1100, cor: '#ffb070', i: 0.8 }, { x: 540, y: 1700, r: 500, cor: '#b070ff', i: 0.5, brilho: 0.25 }], neblina: [{ y: 1150, h: 200, cor: '#ff7a3a', a: 0.18 }] };
window.renderFrame = (n) => {
  const c = document.getElementById('c'), ctx = c.getContext('2d');
  const t = n / 30;
  const painel = (i, fn) => { ctx.save(); ctx.beginPath(); ctx.rect(i * 1080, 0, 1080, 1920); ctx.clip(); ctx.translate(i * 1080, 0); fn(); ctx.restore(); };
  painel(0, () => { ctx.save(); ctx.translate(540, 900); ctx.scale(2.2, 2.2); ctx.translate(275, 40); Pedra.guardiao(ctx, t, 0, 0, 1, { abre: window.ABRE ?? 0.7, acorda: 0.6 }); ctx.restore(); });
  painel(1, () => { Pedra.caverna(ctx, t, {}); Pedra.guardiao(ctx, t, 540, 760, 0.82, { abre: 1, acorda: 1 }); Protagonista.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#FF9A3C', bordaForca: 0.6, bordaDir: [0, -1] }); });
  painel(2, () => { Pedra.caverna(ctx, t, {}); Pedra.guardiao(ctx, t, 540, 760, 0.82, { abre: 1, acorda: 1 }); Protagonista.desenhar(ctx, { x: 540, y: 1640, escala: 0.42, costas: true, borda: '#FF9A3C', bordaForca: 0.6, bordaDir: [0, -1] }); Motor.luz(ctx, LUZ_CAVERNA); });
};
