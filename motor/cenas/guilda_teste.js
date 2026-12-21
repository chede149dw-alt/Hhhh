window.TAMANHO = [2160, 1920];
const LUZ = { ambiente: '#5a4038', fontes: [{ x: 700, y: 300, r: 1300, cor: '#ffd9a0', i: 0.85 }, { x: 70, y: 560, r: 420, cor: '#ffb050', i: 0.7 }, { x: 1010, y: 560, r: 420, cor: '#ffb050', i: 0.7 }] };
window.renderFrame = (n) => {
  const c = document.getElementById('c'), ctx = c.getContext('2d'), t = n / 30;
  const painel = (i, fn) => { ctx.save(); ctx.beginPath(); ctx.rect(i * 1080, 0, 1080, 1920); ctx.clip(); ctx.translate(i * 1080, 0); fn(); ctx.restore(); };
  painel(0, () => {
    Guilda.salao(ctx, t, { destaque: 6 });
    const tipos = ['arqueira', 'cavaleiro', 'mago', 'ladino', 'monge'];
    tipos.forEach((tp, i) => Figurantes.desenhar(ctx, { tipo: tp, x: 130 + i * 205, y: 1720, escala: 0.62, sem: i, costas: true, quadro: n }));
    Motor.luz(ctx, LUZ);
    Guilda.feixe(ctx, t, 900, -200, 300, 2400, 0.42, 0.16);
  });
  painel(1, () => {
    ctx.save(); ctx.translate(540, 960); ctx.scale(1.9, 1.9); ctx.translate(-430, -720);
    Guilda.salao(ctx, t, { destaque: 6 });
    Motor.luz(ctx, LUZ);
    ctx.restore();
  });
};
