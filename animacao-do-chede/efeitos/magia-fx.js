// VALDOR · efeitos de magia v2 (2D, por cima do quadro, tudo determinístico pelo tempo t — o mesmo quadro sempre sai igual).
//   rgb = 'r,g,b'; k = força 0..1; R = escala em px.
//   MagiaFx.aura(ctx, x, y, R, t, rgb, k, o)       — labaredas de energia subindo (o: { larg, alt, n, centro })
//   MagiaFx.faiscas(ctx, x, y, R, t, rgb, k, o)    — faíscas com rastro, saindo do ponto e caindo (o: { n, sobe, ciclo })
//   MagiaFx.raios(ctx, x, y, R, t, rgb, k, o)      — raios de luz girando (god rays) (o: { n })
//   MagiaFx.anel(ctx, x, y, R, t, rgb, k, o)       — círculo de runas girando (o: { achata: 0.3 = no chão })
//   MagiaFx.lamina(ctx, a, b, t, rgb, k, o)        — energia correndo por uma lâmina: a = [x,y] base, b = [x,y] ponta
//   MagiaFx.explosao(ctx, x, y, R, k, rgb, o)      — explosão mágica (k 0..1 do começo ao fim): clarão, anel, estilhaços, faíscas
//   MagiaFx.particulas(ctx, x, y, w, h, t, rgb, k) — poeira de luz flutuando numa área
//   MagiaFx.clarao(ctx, k, rgb)                    — clarão colorido na tela inteira (k 0..1)
(function () {
  const TAU = Math.PI * 2;
  const rnd = (i) => { const x = Math.sin(i * 91.17 + 47.3) * 43758.5453; return x - Math.floor(x); };
  const add = (ctx) => { ctx.globalCompositeOperation = 'lighter'; };
  function bola(ctx, x, y, r, rgb, a, nucleo = 0) {
    if (r <= 0.5 || a <= 0.003) return;
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    if (nucleo > 0) g.addColorStop(0, `rgba(255,255,255,${Math.min(1, a * nucleo)})`);
    g.addColorStop(nucleo > 0 ? 0.25 : 0, `rgba(${rgb},${a})`); g.addColorStop(1, `rgba(${rgb},0)`);
    ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
  function aura(ctx, x, y, R, t, rgb, k = 1, o = {}) {
    if (k <= 0) return;
    const n = o.n || 34, larg = (o.larg || 0.5) * R, alt = (o.alt || 1) * R;
    ctx.save(); add(ctx);
    if (o.centro !== false) bola(ctx, x, y - alt * 0.35, R * 0.7, rgb, 0.22 * k);
    for (let i = 0; i < n; i++) {
      const vel = 0.5 + rnd(i) * 0.7, f = (t * vel + rnd(i + 7)) % 1, ox = (rnd(i + 13) - 0.5) * 2 * larg * (1 - f * 0.5);
      const px = x + ox + Math.sin(t * 3 + i * 1.7) * R * 0.05 * f, py = y - f * alt * (0.6 + rnd(i + 3) * 0.6);
      const r = R * (0.05 + rnd(i + 21) * 0.07) * (1 - f * 0.7), a = k * Math.sin(Math.PI * f) * 0.55;
      bola(ctx, px, py, r * 2.2, rgb, a * 0.5); bola(ctx, px, py, r, rgb, a, 0.9);
    }
    ctx.restore();
  }
  function faiscas(ctx, x, y, R, t, rgb, k = 1, o = {}) {
    if (k <= 0) return;
    const n = o.n || 26, ciclo = o.ciclo || 1.1, sobe = o.sobe === undefined ? 1 : o.sobe;
    ctx.save(); add(ctx); ctx.lineCap = 'round';
    for (let i = 0; i < n; i++) {
      const f = ((t / ciclo) + rnd(i + 31)) % 1, a = -Math.PI / 2 * sobe + (rnd(i + 41) - 0.5) * (o.abre || 2.6), v = R * (0.8 + rnd(i + 51) * 1.4);
      const pos = (ff) => [x + Math.cos(a) * v * ff, y + Math.sin(a) * v * ff + R * 1.4 * ff * ff];
      const [x1, y1] = pos(f), [x0, y0] = pos(Math.max(0, f - 0.07)), al = k * (1 - f);
      ctx.strokeStyle = `rgba(${rgb},${0.6 * al})`; ctx.lineWidth = R * 0.03; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
      ctx.strokeStyle = `rgba(255,252,240,${0.95 * al})`; ctx.lineWidth = R * 0.01; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    }
    ctx.restore();
  }
  function raios(ctx, x, y, R, t, rgb, k = 1, o = {}) {
    if (k <= 0) return;
    const n = o.n || 12;
    ctx.save(); add(ctx);
    for (let i = 0; i < n; i++) {
      const a = (i / n) * TAU + t * 0.25 * (i % 2 ? 1 : -0.6) + rnd(i) * 0.3, L = R * (0.9 + rnd(i + 5) * 0.8) * (0.85 + 0.15 * Math.sin(t * 2 + i)), w = 0.05 + rnd(i + 9) * 0.07;
      const g = ctx.createRadialGradient(x, y, 0, x, y, L); g.addColorStop(0, `rgba(${rgb},${0.35 * k})`); g.addColorStop(1, `rgba(${rgb},0)`);
      ctx.fillStyle = g; ctx.beginPath(); ctx.moveTo(x, y); ctx.arc(x, y, L, a - w, a + w); ctx.closePath(); ctx.fill();
    }
    bola(ctx, x, y, R * 0.45, rgb, 0.6 * k, 1);
    ctx.restore();
  }
  function anel(ctx, x, y, R, t, rgb, k = 1, o = {}) {
    if (k <= 0) return;
    const ach = o.achata || 1, e = 1 - Math.pow(1 - Math.min(1, k), 3);
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ach); add(ctx); ctx.lineCap = 'round';
    const r = R * e;
    const linha = (rr, w, a) => { ctx.strokeStyle = `rgba(${rgb},${a * 0.5})`; ctx.lineWidth = w * 3; ctx.beginPath(); ctx.arc(0, 0, rr, 0, TAU); ctx.stroke(); ctx.strokeStyle = `rgba(255,250,240,${a})`; ctx.lineWidth = w; ctx.beginPath(); ctx.arc(0, 0, rr, 0, TAU); ctx.stroke(); };
    linha(r, R * 0.012, 0.8 * k); linha(r * 0.78, R * 0.008, 0.6 * k);
    // runas entre os dois círculos, girando
    ctx.save(); ctx.rotate(t * 0.6);
    for (let i = 0; i < 16; i++) { ctx.save(); ctx.rotate((i / 16) * TAU); ctx.translate(r * 0.89, 0); ctx.rotate(Math.PI / 2); const s = R * 0.04;
      ctx.strokeStyle = `rgba(255,245,230,${0.85 * k})`; ctx.lineWidth = R * 0.007; ctx.beginPath();
      const tipo = i % 4; if (tipo === 0) { ctx.moveTo(-s, s); ctx.lineTo(0, -s); ctx.lineTo(s, s); } else if (tipo === 1) { ctx.arc(0, 0, s * 0.7, 0, TAU); ctx.moveTo(0, -s); ctx.lineTo(0, s); } else if (tipo === 2) { ctx.moveTo(-s, -s); ctx.lineTo(s, s); ctx.moveTo(s, -s); ctx.lineTo(-s, s); } else { ctx.moveTo(-s, 0); ctx.lineTo(s, 0); ctx.moveTo(-s * 0.5, -s); ctx.lineTo(-s * 0.5, s); ctx.moveTo(s * 0.5, -s); ctx.lineTo(s * 0.5, s); }
      ctx.stroke(); ctx.restore(); }
    ctx.restore();
    // estrela interna girando para o outro lado
    ctx.save(); ctx.rotate(-t * 0.4); ctx.strokeStyle = `rgba(${rgb},${0.7 * k})`; ctx.lineWidth = R * 0.008; ctx.beginPath();
    for (let i = 0; i <= 6; i++) { const a = (i * 2 * TAU) / 6 * 1.0; const p = (i * 5 % 6) / 6 * TAU; ctx.lineTo(Math.cos(p) * r * 0.76, Math.sin(p) * r * 0.76); } ctx.closePath(); ctx.stroke(); ctx.restore();
    ctx.restore();
    if (ach < 1) bola(ctx, x, y, R * 0.9 * e, rgb, 0.18 * k);
  }
  function lamina(ctx, a, b, t, rgb, k = 1, o = {}) {
    if (k <= 0) return;
    const dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy) || 1, nx = -dy / L, ny = dx / L;
    ctx.save(); add(ctx); ctx.lineCap = 'round';
    // brilho ao longo da lâmina
    for (const [w, al] of [[L * 0.16, 0.12], [L * 0.07, 0.25]]) { ctx.strokeStyle = `rgba(${rgb},${al * k})`; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.stroke(); }
    // pulsos de energia correndo da base até a ponta
    for (let i = 0; i < 4; i++) { const f = (t * 1.3 + i / 4) % 1, px = a[0] + dx * f, py = a[1] + dy * f; bola(ctx, px, py, L * 0.09, rgb, 0.6 * k * Math.sin(Math.PI * f), 1); }
    // labaredas saindo dos lados
    for (let i = 0; i < 18; i++) { const f = (t * (0.7 + rnd(i) * 0.6) + rnd(i + 4)) % 1, s = rnd(i + 8), side = rnd(i + 12) < 0.5 ? -1 : 1;
      const px = a[0] + dx * s + nx * side * L * 0.05 * (1 + f * 3) - (o.subir === false ? 0 : 0), py = a[1] + dy * s + ny * side * L * 0.05 * (1 + f * 3) - f * L * 0.18;
      bola(ctx, px, py, L * (0.035 + 0.03 * rnd(i + 16)) * (1 - f * 0.6), rgb, 0.55 * k * (1 - f), 0.8); }
    // estrela na ponta
    const pul = 0.7 + 0.3 * Math.sin(t * 7);
    bola(ctx, b[0], b[1], L * 0.18 * pul, rgb, 0.7 * k, 1);
    ctx.strokeStyle = `rgba(255,250,240,${0.8 * k})`; ctx.lineWidth = L * 0.008;
    for (let i = 0; i < 4; i++) { const an = (i / 4) * TAU + t * 0.8, r = L * (i % 2 ? 0.12 : 0.2) * pul; ctx.beginPath(); ctx.moveTo(b[0], b[1]); ctx.lineTo(b[0] + Math.cos(an) * r, b[1] + Math.sin(an) * r); ctx.stroke(); }
    ctx.restore();
  }
  function explosao(ctx, x, y, R, k, rgb = '255,180,90', o = {}) {
    if (k <= 0 || k >= 1) return;
    const e = 1 - Math.pow(1 - k, 2.5), f = 1 - k;
    ctx.save(); add(ctx); ctx.lineCap = 'round';
    // clarão do centro
    bola(ctx, x, y, R * (0.4 + 0.5 * e), rgb, 0.9 * f * f, 1.4);
    // anel que expande
    ctx.strokeStyle = `rgba(${rgb},${0.6 * f})`; ctx.lineWidth = R * 0.08 * f; ctx.beginPath(); ctx.ellipse(x, y, R * 1.2 * e, R * 1.2 * e * (o.achata || 1), 0, 0, TAU); ctx.stroke();
    ctx.strokeStyle = `rgba(255,252,240,${0.9 * f})`; ctx.lineWidth = R * 0.018 * f; ctx.beginPath(); ctx.ellipse(x, y, R * 1.2 * e, R * 1.2 * e * (o.achata || 1), 0, 0, TAU); ctx.stroke();
    // espinhos de luz (estilo anime)
    for (let i = 0; i < 14; i++) { const a = (i / 14) * TAU + rnd(i) * 0.4, r0 = R * 0.2 * e, r1 = R * (0.7 + rnd(i + 2) * 0.9) * e, w = R * 0.05 * f;
      ctx.fillStyle = `rgba(255,250,235,${0.8 * f})`; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1); ctx.lineTo(x + Math.cos(a + 1.57) * w, y + Math.sin(a + 1.57) * w); ctx.lineTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); ctx.lineTo(x + Math.cos(a - 1.57) * w, y + Math.sin(a - 1.57) * w); ctx.closePath(); ctx.fill(); }
    // faíscas voando
    for (let i = 0; i < 30; i++) { const a = rnd(i + 40) * TAU, v = R * (0.6 + rnd(i + 50) * 1.6), p1 = e, p0 = Math.max(0, e - 0.12), g = R * 0.6;
      const X = (p) => x + Math.cos(a) * v * p, Y = (p) => y + Math.sin(a) * v * p + g * p * p;
      ctx.strokeStyle = `rgba(${rgb},${0.7 * f})`; ctx.lineWidth = R * 0.025; ctx.beginPath(); ctx.moveTo(X(p0), Y(p0)); ctx.lineTo(X(p1), Y(p1)); ctx.stroke();
      ctx.strokeStyle = `rgba(255,255,245,${f})`; ctx.lineWidth = R * 0.008; ctx.beginPath(); ctx.moveTo(X(p0), Y(p0)); ctx.lineTo(X(p1), Y(p1)); ctx.stroke(); }
    ctx.restore();
  }
  function particulas(ctx, x, y, w, h, t, rgb, k = 1, n = 40) {
    if (k <= 0) return;
    ctx.save(); add(ctx);
    for (let i = 0; i < n; i++) { const f = (t * (0.05 + rnd(i) * 0.08) + rnd(i + 3)) % 1, px = x + rnd(i + 5) * w + Math.sin(t * 0.8 + i) * 12, py = y + h * (1 - f), r = 3 + rnd(i + 9) * 7, a = k * Math.sin(Math.PI * f) * (0.4 + 0.6 * (0.5 + 0.5 * Math.sin(t * 3 + i)));
      bola(ctx, px, py, r * 3, rgb, a * 0.35); bola(ctx, px, py, r, rgb, a, 1); }
    ctx.restore();
  }
  function clarao(ctx, k, rgb = '255,255,255') {
    if (k <= 0) return; const W = ctx.canvas.width, H = ctx.canvas.height;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); add(ctx); const g = ctx.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, H * 0.75); g.addColorStop(0, `rgba(${rgb},${0.55 * k})`); g.addColorStop(1, `rgba(${rgb},${0.15 * k})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
  }
  window.MagiaFx = { aura, faiscas, raios, anel, lamina, explosao, particulas, clarao, bola };
})();
