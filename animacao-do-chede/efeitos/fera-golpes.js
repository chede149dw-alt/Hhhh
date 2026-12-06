// VALDOR · efeitos dos ataques da fera (2D, por cima do quadro). Coordenadas em px da tela; R = escala (≈ altura da fera em px).
//   FeraFx.rastro(ctx, pts, cor)          — 3 riscos de garra seguindo o caminho da mão (pts = últimas posições, mais nova no fim)
//   FeraFx.onda(ctx, x, y, k, R)           — onda de choque no chão: anel achatado, rachaduras, pedras voando e poeira
//   FeraFx.rugido(ctx, x, y, k, R, dir)    — ondas de som saindo da boca (dir = ângulo em rad; 0 = para a direita)
//   FeraFx.poeira(ctx, x, y, k, R)         — nuvem de poeira subindo do chão
//   FeraFx.vel(ctx, x, y, k, R, lado)      — linhas de velocidade atrás de quem corre (lado = -1 rastro à esquerda)
//   FeraFx.impacto(ctx, x, y, k, R)        — estrela de impacto (quadro do golpe)
(function () {
  const TAU = Math.PI * 2;
  const rnd = (i) => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
  function rastro(ctx, pts, cor = '255,150,60') {
    if (!pts || pts.length < 3) return;
    ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const n = pts.length;
    for (let f = -1; f <= 1; f++) {
      // normal média para separar os 3 riscos
      for (let i = 1; i < n; i++) {
        const [x0, y0] = pts[i - 1], [x1, y1] = pts[i], dx = x1 - x0, dy = y1 - y0, L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L, sep = 26 * (0.4 + 0.6 * i / n);
        const a = i / n, w = 3 + 22 * a;
        const ax = x0 + nx * sep * f, ay = y0 + ny * sep * f, bx = x1 + nx * sep * f, by = y1 + ny * sep * f;
        ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(${cor},${0.32 * a})`; ctx.lineWidth = w * 2.2; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.stroke();
        ctx.globalCompositeOperation = 'source-over'; ctx.strokeStyle = `rgba(255,248,230,${0.9 * a})`; ctx.lineWidth = w * 0.45; ctx.beginPath(); ctx.moveTo(ax, ay); ctx.lineTo(bx, by); ctx.stroke();
      }
    }
    ctx.restore();
  }
  function onda(ctx, x, y, k, R) {
    if (k <= 0 || k >= 1) return;
    ctx.save();
    const e = 1 - Math.pow(1 - k, 2.2);
    // rachaduras no chão (aparecem rápido e somem devagar)
    ctx.strokeStyle = `rgba(30,18,10,${0.85 * (1 - k)})`; ctx.lineWidth = R * 0.012; ctx.lineCap = 'round';
    for (let i = 0; i < 9; i++) { const a = (i / 9) * TAU + rnd(i) * 0.4, L = R * (0.35 + rnd(i + 5) * 0.4) * Math.min(1, k * 5); ctx.beginPath(); ctx.moveTo(x, y); let px = x, py = y; for (let s = 1; s <= 4; s++) { px = x + Math.cos(a + (rnd(i * 7 + s) - 0.5) * 0.5) * L * s / 4; py = y + Math.sin(a + (rnd(i * 7 + s) - 0.5) * 0.5) * L * s / 4 * 0.3; ctx.lineTo(px, py); } ctx.stroke(); }
    // anéis achatados
    for (let j = 0; j < 3; j++) { const kk = Math.max(0, e - j * 0.12), rx = R * 1.5 * kk, a = (1 - k) * (1 - j * 0.25); if (kk <= 0) continue;
      ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,190,110,${0.5 * a})`; ctx.lineWidth = R * 0.05 * (1 - k * 0.6); ctx.beginPath(); ctx.ellipse(x, y, rx, rx * 0.22, 0, 0, TAU); ctx.stroke();
      ctx.globalCompositeOperation = 'source-over'; ctx.strokeStyle = `rgba(255,245,225,${0.7 * a})`; ctx.lineWidth = R * 0.012; ctx.beginPath(); ctx.ellipse(x, y, rx, rx * 0.22, 0, 0, TAU); ctx.stroke(); }
    // pedras voando
    for (let i = 0; i < 16; i++) { const a = Math.PI + rnd(i + 30) * Math.PI, v = R * (0.6 + rnd(i + 40) * 0.9), px = x + Math.cos(a) * v * k * 1.2 * (rnd(i) < 0.5 ? -1 : 1), py = y - Math.abs(Math.sin(a)) * v * 1.4 * k + R * 1.6 * k * k, s = R * (0.015 + rnd(i + 50) * 0.025);
      ctx.save(); ctx.translate(px, py); ctx.rotate(k * 8 * rnd(i + 60)); ctx.fillStyle = `rgba(${90 + rnd(i) * 40},${60 + rnd(i) * 30},${40},${1 - k * 0.8})`; ctx.beginPath(); ctx.moveTo(-s, -s * 0.6); ctx.lineTo(s * 0.8, -s); ctx.lineTo(s, s * 0.7); ctx.lineTo(-s * 0.7, s); ctx.closePath(); ctx.fill(); ctx.restore(); }
    poeira(ctx, x, y, k, R * 1.3);
    ctx.restore();
  }
  function poeira(ctx, x, y, k, R) {
    if (k <= 0 || k >= 1) return;
    ctx.save();
    for (let i = 0; i < 12; i++) { const s = rnd(i + 80) < 0.5 ? -1 : 1, px = x + s * R * (0.15 + rnd(i + 90) * 0.7) * (0.3 + k), py = y - R * (0.02 + rnd(i + 100) * 0.18) * k, r = R * (0.08 + rnd(i + 110) * 0.12) * (0.5 + k), a = 0.4 * (1 - k);
      const g = ctx.createRadialGradient(px, py, 0, px, py, r); g.addColorStop(0, `rgba(200,170,130,${a})`); g.addColorStop(1, 'rgba(200,170,130,0)'); ctx.fillStyle = g; ctx.fillRect(px - r, py - r, r * 2, r * 2); }
    ctx.restore();
  }
  function rugido(ctx, x, y, k, R, dir = null) {
    if (k <= 0 || k >= 1) return;
    if (dir === null) { // grito de frente para a câmera: anéis saindo da boca
      ctx.save();
      for (let j = 0; j < 5; j++) { const kk = k * 1.5 - j * 0.14; if (kk <= 0 || kk >= 1) continue; const r = R * (0.06 + kk * 0.75), a = (1 - kk);
        ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,200,120,${0.3 * a})`; ctx.lineWidth = R * 0.035 * (1 - kk * 0.7); ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.8, 0, 0, TAU); ctx.stroke();
        ctx.globalCompositeOperation = 'source-over'; ctx.strokeStyle = `rgba(255,250,235,${0.55 * a})`; ctx.lineWidth = R * 0.007; ctx.beginPath(); ctx.ellipse(x, y, r, r * 0.8, 0, 0, TAU); ctx.stroke(); }
      for (let i = 0; i < 14; i++) { const a = (i / 14) * TAU + rnd(i) * 0.3, r0 = R * (0.22 + k * 0.5), r1 = r0 + R * 0.1 * (1 - k); ctx.strokeStyle = `rgba(255,240,210,${0.55 * (1 - k)})`; ctx.lineWidth = R * 0.007; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0 * 0.8); ctx.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1 * 0.8); ctx.stroke(); }
      ctx.restore(); return;
    }
    ctx.save(); ctx.lineCap = 'round';
    for (let j = 0; j < 5; j++) { const kk = (k * 1.6 - j * 0.16); if (kk <= 0 || kk >= 1) continue; const r = R * (0.1 + kk * 0.9), a = (1 - kk) * 0.8;
      ctx.globalCompositeOperation = 'lighter'; ctx.strokeStyle = `rgba(255,220,150,${0.35 * a})`; ctx.lineWidth = R * 0.05 * (1 - kk); ctx.beginPath(); ctx.arc(x, y, r, dir - 0.75, dir + 0.75); ctx.stroke();
      ctx.globalCompositeOperation = 'source-over'; ctx.strokeStyle = `rgba(255,255,240,${0.75 * a})`; ctx.lineWidth = R * 0.012; ctx.beginPath(); ctx.arc(x, y, r, dir - 0.7, dir + 0.7); ctx.stroke(); }
    // risquinhos de força em volta
    for (let i = 0; i < 10; i++) { const a = dir + (rnd(i + 200) - 0.5) * 2.2, r0 = R * (0.25 + k * 0.8 + rnd(i) * 0.2), r1 = r0 + R * 0.12; ctx.strokeStyle = `rgba(255,240,210,${0.5 * (1 - k)})`; ctx.lineWidth = R * 0.008; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); ctx.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1); ctx.stroke(); }
    ctx.restore();
  }
  function vel(ctx, x, y, k, R, lado = -1) {
    if (k <= 0) return;
    ctx.save(); ctx.lineCap = 'round';
    for (let i = 0; i < 14; i++) { const py = y - R * (0.1 + rnd(i + 300) * 0.85), L = R * (0.3 + rnd(i + 310) * 0.6), x0 = x + lado * R * (0.25 + rnd(i + 320) * 0.4); const g = ctx.createLinearGradient(x0, py, x0 + lado * L, py); g.addColorStop(0, `rgba(255,240,220,${0.55 * k})`); g.addColorStop(1, 'rgba(255,240,220,0)'); ctx.strokeStyle = g; ctx.lineWidth = R * (0.006 + rnd(i + 330) * 0.01); ctx.beginPath(); ctx.moveTo(x0, py); ctx.lineTo(x0 + lado * L, py); ctx.stroke(); }
    ctx.restore();
  }
  function impacto(ctx, x, y, k, R) {
    if (k <= 0) return;
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    const r = R * (0.25 + 0.35 * (1 - k)), g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, `rgba(255,250,235,${0.9 * k})`); g.addColorStop(0.35, `rgba(255,190,100,${0.5 * k})`); g.addColorStop(1, 'rgba(255,140,60,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, r * 2, r * 2);
    ctx.fillStyle = `rgba(255,248,230,${0.85 * k})`; ctx.beginPath(); for (let i = 0; i < 16; i++) { const a = (i / 16) * TAU, rr = i % 2 ? r * 0.25 : r * (0.8 + rnd(i) * 0.4); ctx.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } ctx.closePath(); ctx.fill();
    ctx.restore();
  }
  // ---- v2: camadas extras (brilho, faíscas, clarão no chão, bolha de distorção) usando MagiaFx quando ele estiver carregado ----
  const M = () => window.MagiaFx;
  const rastro2 = (ctx, pts, cor = '255,150,60') => { rastro(ctx, pts, cor); if (!M() || !pts || pts.length < 3) return; const [x, y] = pts[pts.length - 1], [px, py] = pts[pts.length - 2], L = Math.hypot(x - px, y - py);
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; M().bola(ctx, x, y, 60 + L * 0.6, cor, 0.55, 1); ctx.restore(); M().faiscas(ctx, x, y, 70, pts.length * 0.13, cor, 0.9, { n: 10, abre: 3.2, ciclo: 0.5 }); };
  const onda2 = (ctx, x, y, k, R) => { if (k <= 0 || k >= 1) return;
    if (M()) { ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.translate(x, y); ctx.scale(1, 0.25); M().bola(ctx, 0, 0, R * (0.6 + 1.2 * k), '255,170,90', 0.7 * (1 - k) ** 1.5, 1.2); ctx.restore(); }
    onda(ctx, x, y, k, R);
    if (M()) { M().faiscas(ctx, x, y, R * 0.45, k * 0.9, '255,190,110', 1 - k, { n: 26, abre: 2.4, ciclo: 1 }); if (k < 0.5) M().explosao(ctx, x, y - R * 0.05, R * 0.55, k * 2, '255,200,120', { achata: 0.3 }); } };
  const rugido2 = (ctx, x, y, k, R, dir = null) => { if (k <= 0 || k >= 1) return;
    // bolha de ar comprimido (parece distorcer): disco claro com borda forte
    for (let j = 0; j < 3; j++) { const kk = k * 1.4 - j * 0.2; if (kk <= 0 || kk >= 1) continue; const r = R * (0.1 + kk * 0.95), a = (1 - kk);
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(x, y, r * 0.75, x, y, r); g.addColorStop(0, 'rgba(255,230,200,0)'); g.addColorStop(0.85, `rgba(255,230,200,${0.16 * a})`); g.addColorStop(1, 'rgba(255,230,200,0)');
      ctx.fillStyle = g; ctx.beginPath(); if (dir === null) ctx.ellipse(x, y, r, r * 0.8, 0, 0, TAU); else { ctx.moveTo(x, y); ctx.arc(x, y, r, dir - 0.8, dir + 0.8); ctx.closePath(); } ctx.fill(); ctx.restore(); }
    rugido(ctx, x, y, k, R, dir);
    if (M()) M().faiscas(ctx, x, y, R * 0.3, k * 1.2, '255,230,190', (1 - k) * 0.8, { n: 16, abre: dir === null ? 6.28 : 1.6, sobe: 0, ciclo: 1.2 }); };
  const impacto2 = (ctx, x, y, k, R) => { if (k <= 0) return; impacto(ctx, x, y, k, R); if (M()) M().explosao(ctx, x, y, R * 0.55, Math.min(0.99, 1 - k), '255,190,100'); };
  window.FeraFx = { rastro: rastro2, onda: onda2, rugido: rugido2, poeira, vel, impacto: impacto2, v1: { rastro, onda, rugido, impacto } };
})();
