// Close de rosto do protagonista (teste de qualidade do rosto e do cabelo).
window.TAMANHO = [1080, 1080];
window.renderFrame = (n) => {
  const c = document.getElementById('c'), ctx = c.getContext('2d');
  const g = ctx.createRadialGradient(540, 500, 50, 540, 540, 800);
  g.addColorStop(0, '#3a1764'); g.addColorStop(1, '#0a0614');
  ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, 1080);
  const esc = 1.9;
  Protagonista.desenhar(ctx, { x: 540, y: 520 + 844 * esc, escala: esc, cabeca: Protagonista.EXPRESSOES[window.EXPR || 'tedio'] });
};
