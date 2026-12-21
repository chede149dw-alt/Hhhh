window.TAMANHO = [2400, 1300];
window.POSES = [
  { costas: true, bracoD: { ombro: 2.75, cotovelo: 0.35, mao: 'aberta' }, bracoE: { ombro: 0.1, cotovelo: 0.3, mao: 'bolso' } },
  { costas: true, bracoD: { ombro: 2.2, cotovelo: -0.5, mao: 'punho' }, bracoE: { ombro: 0.1, cotovelo: 0.3, mao: 'bolso' }, inclina: -0.05 },
  { vira: 0.2, cabeca: { olharY: 0.8, palpebra: 0.4, boca: 'emburrada' }, bracoD: { ombro: 0.7, cotovelo: 1.6, mao: 'punho' }, bracoE: { ombro: 0.1, cotovelo: 0.3, mao: 'bolso' } },
  { vira: 0.4, corpoVira: 0.3, cabeca: { ...Protagonista.EXPRESSOES.bravo }, pulo: 160, bracoD: { ombro: 3.0, cotovelo: 0.4, mao: 'aberta' }, bracoE: { ombro: -0.6, cotovelo: 0.8, mao: 'punho' }, pernaE: { quadril: 0.5, joelho: 1.2 }, pernaD: { quadril: -0.2, joelho: 0.9 }, inclina: -0.12 },
  { vira: 0.4, corpoVira: 0.3, cabeca: { ...Protagonista.EXPRESSOES.bravo }, pulo: 60, bracoD: { ombro: -0.5, cotovelo: 0.1, mao: 'aberta' }, bracoE: { ombro: 0.6, cotovelo: 0.6, mao: 'punho' }, pernaE: { quadril: 0.6, joelho: 0.8 }, pernaD: { quadril: -0.4, joelho: 0.4 }, inclina: 0.18 },
];
window.renderFrame = (n) => {
  const c = document.getElementById('c'), ctx = c.getContext('2d');
  ctx.fillStyle = '#4a3040'; ctx.fillRect(0, 0, 2400, 1300);
  const papel = (x) => { Guilda.papel(x, 0, 60, 110, 190, { texto: 'Lv ??', selo: '#2a1a1a', linhas: 3, giro: 0.1 }); };
  POSES.forEach((p, i) => Protagonista.desenhar(ctx, { x: 240 + i * 480, y: 1230, escala: 1.0, ...p, segura: i === 1 || i === 2 ? { D: papel } : undefined }));
};
