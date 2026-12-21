// Folha de expressões do protagonista v3 (só cabeça e ombros)
window.TAMANHO = [3000, 900];
window.renderFrame = () => {
  const c = document.getElementById('c'), ctx = c.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, 0, 1000); g.addColorStop(0, '#3b2a52'); g.addColorStop(1, '#1a1226');
  ctx.fillStyle = g; ctx.fillRect(0, 0, 3000, 900);
  const P = Protagonista, X = P.EXPRESSOES;
  const lista = [['tedio', 0], ['bravo', 0], ['surpreso', 0], ['sorrisoLado', 0.25], ['determinado', -0.2], ['feliz', 0]];
  lista.forEach(([nome, vira], i) => {
    const x = 260 + i * 496, esc = 1.25;
    ctx.save(); ctx.beginPath(); ctx.rect(x - 248, 0, 496, 820); ctx.clip();
    P.desenhar(ctx, { x, y: 640 - P.CENTRO_CABECA * esc - 260, escala: esc, vira, cabeca: { ...X[nome] }, borda: '#B27BFF', bordaForca: 0.3 });
    ctx.restore();
    ctx.fillStyle = '#fff'; ctx.font = '800 40px "Roboto Condensed", sans-serif'; ctx.textAlign = 'center';
    ctx.fillText(nome, x, 870);
  });
};
