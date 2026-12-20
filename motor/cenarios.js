// Cenários do episódio de teste (masmorra roxa). Mundo = 1080×1920 com margem; chão em perspectiva.
(function () {
  const E = window.Estilo, F = window.Efeitos;
  const C = {};
  const rnd = (s) => { const x = Math.sin(s * 91.7 + 13.3) * 43758.5453; return x - Math.floor(x); };

  const PEDRA = { base: '#3A3050', sombra: '#231B33', linha: '#120d1b', luz: '#5B4C78' };
  C.PEDRA = PEDRA;

  // bloco de pedra irregular com bisel claro em cima e sombra embaixo
  function bloco(ctx, x, y, w, h, s, cor = PEDRA.base) {
    const j = (k) => (rnd(s + k) - 0.5) * 8;
    const p = new Path2D();
    p.moveTo(x + 6 + j(1), y + j(2)); p.lineTo(x + w - 6 + j(3), y + j(4));
    p.lineTo(x + w + j(5), y + h * 0.5 + j(6)); p.lineTo(x + w - 4 + j(7), y + h + j(8));
    p.lineTo(x + 4 + j(9), y + h + j(10)); p.lineTo(x + j(11), y + h * 0.5 + j(12));
    p.closePath();
    const tom = E.mistura(cor, rnd(s) > 0.5 ? '#000000' : '#6b5a8a', rnd(s + 20) * 0.18);
    E.peca(ctx, p, { cor: E.toHex(tom), linha: 3, corContorno: PEDRA.linha, caixa: [x, y, w, h], desloc: 9, sombraDir: [0.3, -1], textura: 0.16 });
    // rachadurinhas
    if (rnd(s + 40) > 0.65) {
      ctx.strokeStyle = 'rgba(10,6,16,0.6)'; ctx.lineWidth = 2.5;
      const cx = x + w * (0.3 + rnd(s + 41) * 0.4), cy = y + h * 0.3;
      ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx + 12, cy + h * 0.25); ctx.lineTo(cx + 4, cy + h * 0.45); ctx.stroke();
    }
  }

  // parede de blocos
  C.parede = (ctx, x0, y0, x1, y1, op = {}) => {
    ctx.save();
    ctx.fillStyle = PEDRA.linha; ctx.fillRect(x0, y0, x1 - x0, y1 - y0);
    const bh = op.bh || 96;
    let lin = 0;
    for (let y = y0; y < y1; y += bh, lin++) {
      const bw = op.bw || 170;
      let x = x0 - (lin % 2 ? bw / 2 : 0) - rnd(lin) * 40;
      let k = 0;
      while (x < x1) {
        const w = bw * (0.75 + rnd(lin * 31 + k) * 0.55);
        bloco(ctx, x, y, w - 6, bh - 6, lin * 97 + k * 13 + (op.sem || 0), op.cor);
        x += w; k++;
      }
    }
    ctx.restore();
  };

  // chão em perspectiva (lajotas), do horizonte yH até embaixo
  C.chao = (ctx, yH, yB, fx = 540, op = {}) => {
    ctx.save();
    const g = ctx.createLinearGradient(0, yH, 0, yB);
    g.addColorStop(0, op.corLonge || '#1c1528'); g.addColorStop(1, op.corPerto || '#3b3150');
    ctx.fillStyle = g; ctx.fillRect(-600, yH, 2280, yB - yH);
    ctx.strokeStyle = 'rgba(10,6,16,0.75)'; ctx.lineWidth = 4;
    for (let i = -14; i <= 14; i++) { ctx.beginPath(); ctx.moveTo(fx + i * 30, yH); ctx.lineTo(fx + i * 260, yB); ctx.stroke(); }
    for (let k = 1; k < 12; k++) { const u = Math.pow(k / 12, 1.8); const y = yH + (yB - yH) * u; ctx.lineWidth = 2 + u * 4; ctx.beginPath(); ctx.moveTo(-600, y); ctx.lineTo(1680, y); ctx.stroke(); }
    // brilho de reflexo
    const gl = ctx.createRadialGradient(fx, yH + (yB - yH) * 0.4, 20, fx, yH + (yB - yH) * 0.4, 700);
    gl.addColorStop(0, 'rgba(160,90,255,0.18)'); gl.addColorStop(1, 'rgba(160,90,255,0)');
    ctx.fillStyle = gl; ctx.fillRect(-600, yH, 2280, yB - yH);
    ctx.restore();
  };

  // tocha com chama roxa (fogo mágico) e brilho
  C.tocha = (ctx, x, y, t, s = 1, cor = '#B56BFF') => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    // suporte
    const sup = new Path2D('M-14,0 L14,0 L8,70 L-8,70 Z');
    E.peca(ctx, sup, { cor: '#4A3B2A', linha: 3, corContorno: '#160f0a', caixa: [-14, 0, 28, 70], desloc: 5 });
    const copa = new Path2D('M-30,-16 L30,-16 L20,8 L-20,8 Z');
    E.peca(ctx, copa, { cor: '#5a4636', linha: 3, corContorno: '#160f0a', caixa: [-30, -16, 60, 24], desloc: 5 });
    // chama em 3 camadas tremulando
    ctx.globalCompositeOperation = 'lighter';
    const fl = (k, h, w, c, a) => {
      ctx.fillStyle = c; ctx.globalAlpha = a; ctx.beginPath(); ctx.moveTo(-w, -12);
      ctx.quadraticCurveTo(-w * 1.1, -h * 0.5, Math.sin(t * 9 + k) * 10, -h - Math.sin(t * 13 + k) * 10);
      ctx.quadraticCurveTo(w * 1.1, -h * 0.5, w, -12); ctx.closePath(); ctx.fill();
    };
    fl(0, 110, 30, cor, 0.7); fl(1, 80, 20, '#E2B8FF', 0.8); fl(2, 46, 11, '#ffffff', 0.9);
    ctx.globalAlpha = 1;
    ctx.restore();
    E.brilho(ctx, x, y - 60 * s, 380 * s, cor, 0.5 + Math.sin(t * 11 + x) * 0.06);
  };

  // corrente pendurada
  C.corrente = (ctx, x, y0, y1, t, s = 1) => {
    ctx.save(); ctx.strokeStyle = '#120d1b'; ctx.lineWidth = 12 * s;
    const n = Math.floor((y1 - y0) / (34 * s));
    for (let i = 0; i < n; i++) {
      const y = y0 + i * 34 * s, sw = Math.sin(t * 1.2 + i * 0.3) * i * 0.4;
      ctx.save(); ctx.translate(x + sw, y);
      ctx.strokeStyle = '#120d1b'; ctx.lineWidth = 12 * s; ctx.beginPath(); ctx.ellipse(0, 0, (i % 2 ? 6 : 13) * s, 20 * s, 0, 0, 7); ctx.stroke();
      ctx.strokeStyle = '#6c6180'; ctx.lineWidth = 5 * s; ctx.stroke();
      ctx.restore();
    }
    ctx.restore();
  };

  // névoa no chão
  C.nevoa = (ctx, t, y, cor = '150,90,230', a = 0.35) => {
    ctx.save();
    for (let i = 0; i < 6; i++) {
      const x = ((i * 260 + t * (20 + i * 6)) % 1700) - 300;
      const g = ctx.createRadialGradient(x, y + (i % 3) * 30, 10, x, y + (i % 3) * 30, 360);
      g.addColorStop(0, `rgba(${cor},${a})`); g.addColorStop(1, `rgba(${cor},0)`);
      ctx.fillStyle = g; ctx.fillRect(x - 360, y - 360, 720, 720);
    }
    ctx.restore();
  };

  // salão da masmorra completo (parede + pilares + tochas + chão + névoa)
  C.salao = (ctx, t, op = {}) => {
    const yH = op.yH ?? 1240;
    C.parede(ctx, -500, -400, 1580, yH + 10, { sem: 3 });
    // escurece o alto da parede (luz vem das tochas)
    const g = ctx.createLinearGradient(0, -400, 0, yH);
    g.addColorStop(0, 'rgba(5,2,10,0.85)'); g.addColorStop(0.6, 'rgba(5,2,10,0.25)'); g.addColorStop(1, 'rgba(5,2,10,0)');
    ctx.fillStyle = g; ctx.fillRect(-500, -400, 2080, yH + 400);
    // pilares
    for (const px of op.pilares ?? [-120, 1200]) {
      ctx.save(); ctx.translate(px, 0);
      C.parede(ctx, -110, -400, 110, yH + 40, { sem: px, bw: 110, bh: 120, cor: '#43385C' });
      ctx.fillStyle = 'rgba(0,0,0,0.35)'; ctx.fillRect(40, -400, 70, yH + 440);
      ctx.restore();
    }
    for (const [tx, ty] of op.tochas ?? [[150, 760], [930, 760]]) C.tocha(ctx, tx, ty, t, 1.2);
    if (op.correntes !== false) { C.corrente(ctx, 330, -400, 520, t); C.corrente(ctx, 760, -400, 420, t + 1); }
    C.chao(ctx, yH, 2400, 540);
    C.nevoa(ctx, t, yH + 120);
  };

  // ---------- Guardião de pedra (rosto gigante na parede) ----------
  // abre = 0..1 (olho), acorda = 0..1 (brilho/rachaduras), quebra = 0..1 (desmorona)
  C.guardiao = (ctx, t, x, y, s, op = {}) => {
    const abre = op.abre ?? 1, acorda = op.acorda ?? 1, quebra = op.quebra ?? 0;
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    // placas de pedra do rosto (polígonos), afastam quando quebra
    const placas = [
      [[-420, -380], [-140, -440], [-60, -200], [-380, -120]],
      [[-140, -440], [160, -450], [80, -210], [-60, -200]],
      [[160, -450], [430, -370], [390, -120], [80, -210]],
      [[-380, -120], [-60, -200], [-90, 60], [-430, 120]],
      [[80, -210], [390, -120], [440, 120], [100, 60]],
      [[-430, 120], [-90, 60], [-40, 330], [-380, 400]],
      [[100, 60], [440, 120], [390, 400], [40, 330]],
      [[-90, 60], [100, 60], [40, 330], [-40, 330]],
    ];
    placas.forEach((pl, i) => {
      const cx = pl.reduce((a, p) => a + p[0], 0) / 4, cy = pl.reduce((a, p) => a + p[1], 0) / 4;
      const q = E.entrada(quebra);
      const ox = cx * q * 0.6, oy = cy * q * 0.3 + q * q * 900 * (0.6 + rnd(i) * 0.6), rr = q * (rnd(i + 3) - 0.5) * 1.6;
      ctx.save(); ctx.translate(cx + ox, cy + oy); ctx.rotate(rr); ctx.translate(-cx, -cy);
      const p = new Path2D(); pl.forEach((pt, k) => (k ? p.lineTo(pt[0], pt[1]) : p.moveTo(pt[0], pt[1]))); p.closePath();
      E.peca(ctx, p, { cor: E.toHex(E.mistura('#5B5168', '#2E2638', rnd(i) * 0.4)), linha: 6, corContorno: '#120d1b', caixa: [-440, -450, 880, 850], desloc: 26, sombraDir: [0.4, -1], textura: 0.2 });
      ctx.restore();
    });
    if (quebra < 0.35) {
      const a = 1 - quebra / 0.35;
      ctx.globalAlpha = a;
      // rachaduras brilhantes laranja entre as placas
      if (acorda > 0) {
        ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a * acorda;
        ctx.strokeStyle = '#FF8A2A'; ctx.lineWidth = 9; ctx.lineJoin = 'round';
        ctx.beginPath();
        [[[-60, -200], [-90, 60], [-40, 330]], [[80, -210], [100, 60], [40, 330]], [[-380, -120], [-60, -200], [80, -210], [390, -120]]].forEach((l) => {
          l.forEach((pt, k) => (k ? ctx.lineTo(pt[0], pt[1]) : ctx.moveTo(pt[0], pt[1])));
        });
        ctx.stroke(); ctx.lineWidth = 3; ctx.strokeStyle = '#FFF0C0'; ctx.stroke();
        ctx.restore();
      }
      // dois olhos
      for (const ex of [-190, 210]) {
        ctx.save(); ctx.translate(ex, -60);
        ctx.fillStyle = '#0d0812'; ctx.beginPath(); ctx.ellipse(0, 0, 120, 74, 0, 0, 7); ctx.fill();
        if (abre > 0) {
          ctx.save(); ctx.beginPath(); ctx.ellipse(0, 0, 112, 66 * abre, 0, 0, 7); ctx.clip();
          const g = ctx.createRadialGradient(0, 0, 8, 0, 0, 110); g.addColorStop(0, '#FFF2A8'); g.addColorStop(0.45, '#FF9A2E'); g.addColorStop(1, '#B3330E');
          ctx.fillStyle = g; ctx.fillRect(-120, -80, 240, 160);
          ctx.fillStyle = '#1a0805'; ctx.beginPath(); ctx.ellipse(op.olhar ?? 0, 0, 16, 56, 0, 0, 7); ctx.fill();
          ctx.restore();
          E.brilho(ctx, 0, 0, 260, '#FF8A2A', 0.55 * abre * acorda);
        }
        // pálpebras de pedra
        ctx.strokeStyle = '#120d1b'; ctx.lineWidth = 10;
        ctx.beginPath(); ctx.ellipse(0, 0, 120, 74, 0, 0, 7); ctx.stroke();
        ctx.restore();
      }
      // boca (fenda) com brilho
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = a * acorda * 0.9;
      ctx.strokeStyle = '#FF7A1E'; ctx.lineWidth = 14; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-200, 220); ctx.lineTo(-90, 250); ctx.lineTo(0, 232); ctx.lineTo(100, 252); ctx.lineTo(210, 218); ctx.stroke();
      ctx.restore();
      ctx.globalAlpha = 1;
    }
    ctx.restore();
  };

  // porta escura com olhos vermelhos (gancho final)
  C.portaEscura = (ctx, t, x, y, s, nOlhos = 9, aparece = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const p = new Path2D('M-300,400 L-300,-200 Q-300,-460 0,-470 Q300,-460 300,-200 L300,400 Z');
    ctx.fillStyle = '#05020a'; ctx.fill(p);
    ctx.strokeStyle = '#120d1b'; ctx.lineWidth = 30; ctx.stroke(p);
    ctx.save(); ctx.clip(p);
    const g = ctx.createRadialGradient(0, 0, 10, 0, 0, 500); g.addColorStop(0, 'rgba(90,20,60,0.35)'); g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g; ctx.fillRect(-300, -470, 600, 870);
    for (let i = 0; i < nOlhos; i++) {
      const ap = E.clamp(aparece * nOlhos - i, 0, 1);
      if (ap <= 0) continue;
      const ox = (rnd(i + 4) - 0.5) * 460, oy = -260 + rnd(i + 8) * 560, sc = 0.5 + rnd(i + 2) * 0.9;
      const pis = (Math.sin(t * 0.7 + i * 2.1) > 0.97) ? 0.1 : 1;
      ctx.save(); ctx.translate(ox, oy); ctx.scale(sc, sc * ap * pis);
      ctx.globalCompositeOperation = 'lighter';
      for (const lx of [-22, 22]) {
        ctx.fillStyle = '#FF2A3A'; ctx.beginPath(); ctx.ellipse(lx, 0, 13, 7, lx < 0 ? 0.25 : -0.25, 0, 7); ctx.fill();
        E.brilho(ctx, lx, 0, 46, '#FF2A3A', 0.6);
      }
      ctx.restore();
    }
    ctx.restore();
    ctx.restore();
  };

  window.Cenarios = C;
})();
