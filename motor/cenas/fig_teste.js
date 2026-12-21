window.TAMANHO = [2160, 1200];
window.renderFrame = (n) => {
  const c = document.getElementById('c'), ctx = c.getContext('2d');
  ctx.fillStyle = '#6b4a35'; ctx.fillRect(0, 0, 2160, 1200);
  const tipos = Figurantes.TIPOS;
  tipos.forEach((tp, i) => Figurantes.desenhar(ctx, { tipo: tp, x: 160 + i * 210, y: 1100, escala: 0.75, sem: i, quadro: n, expr: ['neutro', 'ri', 'debocha', 'surpreso', 'neutro'][i] }));
  tipos.forEach((tp, i) => Figurantes.desenhar(ctx, { tipo: tp, x: 1200 + i * 200, y: 1100, escala: 0.75, sem: i, costas: true, quadro: n }));
  Figurantes.desenhar(ctx, { tipo: 'cavaleiro', x: 2060, y: 1100, escala: 0.6, sem: 1, quadro: n, expr: 'ri', bracos: [0, 2.4] });
};
