// Ficha do protagonista: frente, 3/4, costas e expressões.
window.TAMANHO = [2400, 1760];
window.renderFrame = (n) => {
  const c = document.getElementById('c');
  const ctx = c.getContext('2d');
  const E = Estilo, P = Protagonista;
  const g = ctx.createRadialGradient(1200, 700, 100, 1200, 800, 1500);
  g.addColorStop(0, '#3a1764'); g.addColorStop(0.6, '#180b2c'); g.addColorStop(1, '#07040d');
  ctx.fillStyle = g; ctx.fillRect(0, 0, c.width, c.height);

  const rot = (t, x, y) => { ctx.font = '800 40px RC'; ctx.fillStyle = '#F5B731'; ctx.textAlign = 'center'; ctx.fillText(t, x, y); };

  const corpo = [
    { x: 420, t: 'FRENTE', pose: {} },
    { x: 1000, t: '3/4', pose: { vira: 0.45, corpoVira: 0.6, bracoE: { ombro: 0.1, cotovelo: 0.3, mao: 'aberta' }, cabeca: { boca: 'fechada', palpebra: 0.3, olharX: 0.6 } } },
    { x: 1560, t: 'COSTAS', pose: { costas: true } },
    { x: 2080, t: 'AÇÃO', pose: { inclina: -0.06, bracoD: { ombro: 2.3, cotovelo: 0.4, mao: 'punho' }, bracoE: { ombro: 0.5, cotovelo: 1.2, mao: 'aberta' }, pernaE: { quadril: 0.3, joelho: 0.25 }, pernaD: { quadril: 0.12, joelho: 0 }, cabeca: { ...P.EXPRESSOES.bravo } } },
  ];
  for (const k of corpo) {
    E.brilho(ctx, k.x, 560, 420, '#8a3cff', 0.35);
    P.desenhar(ctx, P.mesclar({ x: k.x, y: 960, escala: 0.74 }, k.pose));
    rot(k.t, k.x, 1040);
  }
  const ex = Object.keys(P.EXPRESSOES);
  ex.forEach((nome, i) => {
    const x = 130 + i * 214, y = 1370;
    ctx.save();
    ctx.beginPath(); ctx.rect(x - 105, 1110, 210, 520); ctx.clip();
    // só a cabeça: desenha o boneco grande e recorta
    P.desenhar(ctx, { x, y: y + 844 * 0.6, escala: 0.6, cabeca: { ...P.EXPRESSOES[nome] }, bracoE: { mao: 'bolso' } });
    ctx.restore();
    ctx.font = '700 30px RC'; ctx.fillStyle = '#fff'; ctx.textAlign = 'center'; ctx.fillText(nome.toUpperCase(), x, 1690);
  });
};
