// Ficha do protagonista v3 ao lado do design original e de um boneco do ref
window.TAMANHO = [3000, 1400];
const IMGS = {};
window.preparar = async () => {
  const carrega = (k, src) => new Promise((ok) => { const i = new Image(); i.onload = () => { IMGS[k] = i; ok(); }; i.onerror = () => ok(); i.src = src; });
  await carrega('orig', '../personagem/design-original.png');
  await carrega('ref', 'file:///tmp/claude-0/s/302628718078/scratchpad/cmp2/c_16.2.png');
};
window.renderFrame = (n) => {
  const c = document.getElementById('c'), ctx = c.getContext('2d');
  const g = ctx.createLinearGradient(0, 0, 0, 1400); g.addColorStop(0, '#3b2a52'); g.addColorStop(1, '#1a1226');
  ctx.fillStyle = g; ctx.fillRect(0, 0, 3000, 1400);
  if (IMGS.orig) ctx.drawImage(IMGS.orig, 20, 40, 1320 * 941 / 1671, 1320);
  if (IMGS.ref) ctx.drawImage(IMGS.ref, 2560, 120, 434 * 1.0, 770 * 1.0);
  const P = Protagonista, y = 1330, e = 1.12;
  const poses = [
    { x: 1000 },
    { x: 1400, vira: 0.45, corpoVira: 0.3, cabeca: { olharX: 0.5 } },
    { x: 1800, costas: true },
    { x: 2250, vira: 0.3, cabeca: { ...P.EXPRESSOES.determinado }, bracoD: { ombro: 1.4, cotovelo: 0.3, mao: 'aponta' }, bracoE: { ombro: 0.25, cotovelo: 0.5, mao: 'punho' }, pernaE: { quadril: 0.15 }, pernaD: { quadril: 0.12 } },
  ];
  poses.forEach((p) => P.desenhar(ctx, { y, escala: e, borda: '#B27BFF', bordaForca: 0.3, ...p, cabeca: { ...(p.cabeca || {}) } }));
};
