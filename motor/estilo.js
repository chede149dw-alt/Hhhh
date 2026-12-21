// Estilo dos bonecos recortados (vídeo de referência "dungeon RPG").
// Regras tiradas da análise quadro a quadro:
//  - contorno = tom MAIS ESCURO da própria cor da peça (não é preto chapado);
//  - cor lisa + sombra suave de um lado + leve textura de papel/tecido;
//  - luz de borda colorida vinda do cenário (roxo, laranja, azul);
//  - membros desenhados em duas passadas (contorno de todas as peças, depois o recheio) para não aparecer "bola" na junta.
(function () {
  const E = {};

  // ---------- cor ----------
  E.hex = (h) => {
    h = h.replace('#', '');
    if (h.length === 3) h = h.split('').map((c) => c + c).join('');
    const n = parseInt(h, 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  };
  E.rgb = (r, g, b, a = 1) => `rgba(${r | 0},${g | 0},${b | 0},${a})`;
  E.mistura = (c1, c2, t, a = 1) => {
    const A = E.hex(c1), B = E.hex(c2);
    return E.rgb(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t, A[2] + (B[2] - A[2]) * t, a);
  };
  E.toHex = (c) => {
    if (c[0] === '#') return c;
    const m = c.match(/[\d.]+/g).map(Number);
    return '#' + m.slice(0, 3).map((v) => Math.round(v).toString(16).padStart(2, '0')).join('');
  };
  // contorno: escurece puxando pro roxo-marrom do ref
  E.contorno = (c, k = 0.58) => E.toHex(E.mistura(c, '#1c1324', k));
  E.lum = (c) => { const [r, g, b] = E.hex(E.toHex(c)); return (0.3 * r + 0.59 * g + 0.11 * b) / 255; };
  // sombra: cor clara puxa pro roxo do ref; cor escura puxa pro preto (senão a sombra fica mais clara que a peça)
  E.sombra = (c, k = 0.22) => E.toHex(E.mistura(c, E.lum(c) < 0.3 ? '#030206' : '#2a1d3d', E.lum(c) < 0.3 ? k * 1.6 : k));
  E.luz = (c, k = 0.25) => E.toHex(E.mistura(c, '#ffffff', k));

  // ---------- textura (ruído fixo, gerado 1 vez) ----------
  let _ruido = null;
  E.ruido = () => {
    if (_ruido) return _ruido;
    const c = document.createElement('canvas');
    c.width = c.height = 256;
    const x = c.getContext('2d');
    const img = x.createImageData(256, 256);
    let s = 12345;
    const r = () => ((s = (s * 16807) % 2147483647) / 2147483647);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = 128 + (r() - 0.5) * 90;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v;
      img.data[i + 3] = 255;
    }
    x.putImageData(img, 0, 0);
    _ruido = c;
    return c;
  };

  // ---------- peça ----------
  // desenha um Path2D no estilo: recheio, sombra suave, textura, luz de borda.
  // op: { cor, linha (largura), sombraDir: [dx,dy] direção da sombra, sombraForca, textura, borda: cor da luz de borda, semContorno }
  E.peca = (ctx, path, op) => {
    const cor = op.cor;
    const lw = op.linha ?? 5;
    ctx.save();
    if (!op.semContorno && !op.soRecheio) {
      ctx.lineJoin = 'round';
      ctx.lineCap = 'round';
      ctx.strokeStyle = op.corContorno || E.contorno(cor);
      ctx.lineWidth = lw * 2;
      ctx.stroke(path);
    }
    if (op.soContorno) { ctx.restore(); return; }
    ctx.fillStyle = cor;
    ctx.fill(path);
    ctx.save();
    ctx.clip(path);
    const sd = op.sombraDir || [-1, 0.6];
    const f = op.sombraForca ?? 1;
    const bb = op.caixa || [-300, -300, 600, 600];
    const d = op.desloc ?? 16;
    if (f > 0) {
      // técnica de corte único: pinta tudo de sombra e devolve a parte iluminada (a peça deslocada pra luz)
      ctx.save();
      ctx.globalAlpha = 0.6 * f;
      ctx.fillStyle = op.corSombra || E.sombra(cor, 0.3);
      ctx.fillRect(bb[0] - 400, bb[1] - 400, bb[2] + 800, bb[3] + 800);
      ctx.globalAlpha = 1;
      ctx.translate(-sd[0] * d, -sd[1] * d);
      if (E.macio) { const t = ctx.getTransform(); ctx.filter = `blur(${Math.max(0.5, d * E.macio * Math.hypot(t.a, t.b))}px)`; }
      ctx.fillStyle = cor;
      ctx.fill(path);
      ctx.filter = 'none';
      ctx.restore();
      // degradê suave por cima (claro em cima, escuro embaixo)
      const g = ctx.createLinearGradient(0, bb[1], 0, bb[1] + bb[3]);
      g.addColorStop(0, 'rgba(255,255,255,0.10)');
      g.addColorStop(0.55, 'rgba(255,255,255,0)');
      g.addColorStop(1, 'rgba(30,15,45,0.18)');
      ctx.fillStyle = g;
      ctx.fillRect(bb[0] - 400, bb[1] - 400, bb[2] + 800, bb[3] + 800);
    }
    if (op.textura !== false) {
      ctx.globalAlpha = op.textura ?? 0.07;
      ctx.globalCompositeOperation = 'overlay';
      ctx.fillStyle = ctx.createPattern(E.ruido(), 'repeat');
      ctx.fillRect(bb[0] - 400, bb[1] - 400, bb[2] + 800, bb[3] + 800);
      ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha = 1;
    }
    ctx.restore();
    // luz de borda (rim light) do lado da luz do cenário
    if (op.borda) {
      ctx.save();
      ctx.clip(path);
      ctx.globalCompositeOperation = 'lighter';
      ctx.globalAlpha = op.bordaForca ?? 0.55;
      // só do lado da luz: (peça) XOR (peça deslocada contra a luz), recortado na peça = faixa na borda iluminada
      const bw = op.bordaLargura ?? lw * 2.2;
      const dx = op.bordaDir?.[0] ?? 1, dy = op.bordaDir?.[1] ?? 0;
      const faixa = new Path2D();
      faixa.addPath(path);
      faixa.addPath(path, new DOMMatrix([1, 0, 0, 1, -dx * bw, -dy * bw]));
      ctx.fillStyle = op.borda;
      ctx.fill(faixa, 'evenodd');
      ctx.restore();
    }
    ctx.restore();
  };

  // tubo (membro) em duas passadas: contorno de todos os segmentos e depois recheio
  E.tubo = (ctx, pontos, larguras, cor, op = {}) => {
    const lw = op.linha ?? 5;
    const seg = (w, c) => {
      ctx.strokeStyle = c;
      ctx.lineCap = 'round';
      ctx.lineJoin = 'round';
      for (let i = 0; i < pontos.length - 1; i++) {
        ctx.lineWidth = (larguras[i] ?? larguras[0]) + w;
        ctx.beginPath();
        ctx.moveTo(pontos[i][0], pontos[i][1]);
        ctx.lineTo(pontos[i + 1][0], pontos[i + 1][1]);
        ctx.stroke();
      }
    };
    ctx.save();
    if (!op.soRecheio) seg(lw * 2, op.corContorno || E.contorno(cor));
    if (!op.soContorno) {
      seg(0, cor);
      // sombra do lado oposto à luz
      ctx.globalAlpha = 0.5;
      const s = op.ladoSombra ?? -1;
      ctx.strokeStyle = E.sombra(cor, 0.3);
      for (let i = 0; i < pontos.length - 1; i++) {
        const w = larguras[i] ?? larguras[0];
        const [x1, y1] = pontos[i], [x2, y2] = pontos[i + 1];
        const L = Math.hypot(x2 - x1, y2 - y1) || 1;
        const nx = -(y2 - y1) / L, ny = (x2 - x1) / L;
        ctx.lineWidth = w * 0.32;
        ctx.beginPath();
        ctx.moveTo(x1 + nx * s * w * 0.3, y1 + ny * s * w * 0.3);
        ctx.lineTo(x2 + nx * s * w * 0.3, y2 + ny * s * w * 0.3);
        ctx.stroke();
      }
    }
    ctx.restore();
  };

  // círculo/elipse em Path2D
  E.elipse = (x, y, rx, ry, rot = 0) => {
    const p = new Path2D();
    p.ellipse(x, y, rx, ry, rot, 0, Math.PI * 2);
    return p;
  };

  // brilho aditivo
  E.brilho = (ctx, x, y, r, cor, a = 1) => {
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, E.mistura(cor, cor, 0, a));
    g.addColorStop(0.35, E.mistura(cor, cor, 0, a * 0.45));
    g.addColorStop(1, E.mistura(cor, cor, 0, 0));
    ctx.fillStyle = g;
    ctx.fillRect(x - r, y - r, r * 2, r * 2);
    ctx.restore();
  };

  // aleatório com semente
  E.semente = (s) => () => ((s = (s * 16807) % 2147483647) / 2147483647);

  // suavizações
  E.suave = (t) => (t <= 0 ? 0 : t >= 1 ? 1 : t * t * (3 - 2 * t));
  E.saida = (t) => 1 - Math.pow(1 - Math.min(1, Math.max(0, t)), 3);
  E.entrada = (t) => Math.pow(Math.min(1, Math.max(0, t)), 3);
  E.estouro = (t) => { // passa do ponto e volta (pop das cartas)
    t = Math.min(1, Math.max(0, t));
    const c1 = 1.70158, c3 = c1 + 1;
    return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2);
  };
  E.lerp = (a, b, t) => a + (b - a) * t;
  E.clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  window.Estilo = E;
})();
