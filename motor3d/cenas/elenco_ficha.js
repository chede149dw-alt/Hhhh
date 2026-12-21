import { desenhar, figurante, BRUTUS } from '../elenco.js';
let cv, c, W, H;
export async function preparar(o) {
  W = o.largura; H = o.altura;
  cv = document.createElement('canvas'); cv.width = W; cv.height = H; document.body.appendChild(cv);
  c = cv.getContext('2d');
}
export function renderFrame(n) {
  const g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#c9a77a'); g.addColorStop(1, '#8a6a4a');
  c.fillStyle = g; c.fillRect(0, 0, W, H);
  if (n === 0) {
    // Brutus grande + 3 expressões
    const ex = ['convencido', 'bravo', 'grita', 'dor'];
    const poses = ['guarda', 'soco', 'cruzado', 'voando'];
    for (let i = 0; i < 4; i++) {
      c.save(); c.translate(W * (0.25 + (i % 2) * 0.5), H * (0.49 + Math.floor(i / 2) * 0.48)); c.scale(0.62, 0.62);
      desenhar(c, { ...BRUTUS, expr: ex[i], bracos: poses[i], vira: i % 2 ? 0.5 : -0.3 });
      c.restore();
    }
  } else {
    // 12 figurantes
    for (let i = 0; i < 12; i++) {
      const col = i % 3, lin = Math.floor(i / 3);
      c.save(); c.translate(W * (0.18 + col * 0.32), H * (0.245 + lin * 0.245)); c.scale(0.36, 0.36);
      desenhar(c, figurante(i + n * 20));
      c.restore();
    }
  }
}
