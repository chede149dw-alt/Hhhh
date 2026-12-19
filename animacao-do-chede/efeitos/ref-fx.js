// Efeitos tirados das técnicas do vídeo de referência (referencias/analise-referencia-rpg.md). Só técnica, nada copiado.
// RefFx.escuro(ctx, k, luzes)           — tela escura com "buracos" de luz: luzes = [{ x, y, r, a (0..1), cor 'r,g,b' }]
// RefFx.impacto(ctx, x, y, k, o)        — quadro de impacto: 2 quadros de tinta laranja + linhas de velocidade + estrela branca (k 0..1)
// RefFx.linhas(ctx, x, y, k, o)         — linhas de velocidade radiais (das bordas para o centro)
// RefFx.sepia(ctx, k, t)                — lembrança: sépia + vinheta + granulado + riscos de filme antigo
// RefFx.cartao(ctx, k, titulo)          — cartão creme sobre grade verde-azulada (inserção de ciência); devolve a área útil
// RefFx.solNegro(ctx, x, y, r, k, t)    — "sol negro" (o eclipse da adaga): disco preto com coroa roxa e fiapos de sombra
// RefFx.fumacinha(ctx, x, y, s, k, seed)— fumaça subindo de uma chama que apagou
// RefFx.visaoFera(ctx, k, t)            — visão da fera: tudo em tons de âmbar, linhas de tela e bordas escuras
// RefFx.numero(ctx, txt, x, y, tam, k, cor) — número gigante batendo na tela (contagem 3-2-1)
(function () {
  const W = 1080, H = 1920, TAU = Math.PI * 2;
  const rnd = (s) => { const x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); };
  const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  const camada = () => { const c = document.createElement('canvas'); c.width = W; c.height = H; return c; };
  let C1 = null, C2 = null;
  const tela1 = () => C1 || (C1 = camada()), tela2 = () => C2 || (C2 = camada());

  function escuro(ctx, k, luzes = [], o = {}) {
    if (k <= 0) return;
    const L = tela1(), g = L.getContext('2d');
    g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'source-over'; g.clearRect(0, 0, W, H);
    g.fillStyle = `rgba(${o.cor || '4,4,14'},${(o.max || 0.94) * k})`; g.fillRect(0, 0, W, H);
    g.globalCompositeOperation = 'destination-out';
    for (const l of luzes) { if (!l || l.a <= 0) continue; const gr = g.createRadialGradient(l.x, l.y, 0, l.x, l.y, l.r); gr.addColorStop(0, `rgba(0,0,0,${l.a})`); gr.addColorStop(0.45, `rgba(0,0,0,${0.6 * l.a})`); gr.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = gr; g.beginPath(); g.arc(l.x, l.y, l.r, 0, TAU); g.fill(); }
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(L, 0, 0);
    // a luz colorida de cada fonte por cima (tinge o que ela ilumina)
    ctx.globalCompositeOperation = 'screen';
    for (const l of luzes) { if (!l || l.a <= 0 || !l.cor) continue; const gr = ctx.createRadialGradient(l.x, l.y, 0, l.x, l.y, l.r * 0.8); gr.addColorStop(0, `rgba(${l.cor},${0.35 * l.a * k})`); gr.addColorStop(1, `rgba(${l.cor},0)`); ctx.fillStyle = gr; ctx.beginPath(); ctx.arc(l.x, l.y, l.r * 0.8, 0, TAU); ctx.fill(); }
    ctx.restore();
  }

  function linhas(ctx, x, y, k, o = {}) {
    if (k <= 0) return; const n = o.n || 70, cor = o.cor || '255,255,255', seed = o.seed || 1, R = Math.hypot(W, H);
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    for (let i = 0; i < n; i++) {
      const a = (i / n) * TAU + rnd(seed + i) * 0.08, r0 = (o.buraco || 260) + rnd(seed + i * 3) * 260, larg = (2 + rnd(seed + i * 7) * 10) * (o.grossura || 1);
      const c = Math.cos(a), s = Math.sin(a), p = [-s, c];
      ctx.fillStyle = `rgba(${cor},${(0.35 + 0.5 * rnd(seed + i * 5)) * k})`;
      ctx.beginPath(); ctx.moveTo(x + c * r0, y + s * r0); ctx.lineTo(x + c * R + p[0] * larg * 6, y + s * R + p[1] * larg * 6); ctx.lineTo(x + c * R - p[0] * larg * 6, y + s * R - p[1] * larg * 6); ctx.closePath(); ctx.fill();
    }
    ctx.restore();
  }

  function estrela(ctx, x, y, r, pontas = 8, giro = 0, cor = '#FFFFFF') {
    ctx.beginPath(); for (let i = 0; i < pontas * 2; i++) { const a = giro + (i / (pontas * 2)) * TAU, rr = i % 2 ? r * 0.22 : r * (0.75 + 0.25 * rnd(i)); ctx.lineTo(x + Math.cos(a) * rr, y + Math.sin(a) * rr); } ctx.closePath(); ctx.fillStyle = cor; ctx.fill();
  }

  // k: 0 → 1 ao longo de ~0,25 s. Os 2 primeiros "quadros" (k < 0,25) têm a tinta forte; depois só a estrela encolhendo
  function impacto(ctx, x, y, k, o = {}) {
    if (k < 0 || k >= 1) return; const forte = k < 0.25, tinta = o.tinta || '255,120,40';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    if (forte) {
      ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = `rgb(${tinta})`; ctx.fillRect(0, 0, W, H); ctx.globalCompositeOperation = 'source-over';
      linhas(ctx, x, y, 1, { n: 60, cor: '20,8,4', buraco: 200, seed: 7 + Math.floor(k * 8), grossura: 1.2 });
      linhas(ctx, x, y, 0.8, { n: 40, cor: '255,250,230', buraco: 240, seed: 3 + Math.floor(k * 8) });
    }
    const r = (o.r || 260) * (forte ? 1 : 1 - (k - 0.25) / 0.75);
    ctx.shadowColor = `rgba(${tinta},0.9)`; ctx.shadowBlur = 50;
    estrela(ctx, x, y, r * 1.25, 8, k * 2, `rgba(${tinta},0.85)`); estrela(ctx, x, y, r, 8, 0.2 + k * 2, '#FFFFFF');
    ctx.restore();
  }

  function sepia(ctx, k, t = 0, o = {}) {
    if (k <= 0) return;
    const L = tela2(), g = L.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'copy'; g.drawImage(ctx.canvas, 0, 0); g.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = k; ctx.filter = 'sepia(1) contrast(1.18) brightness(0.82) saturate(1.3)'; ctx.drawImage(L, 0, 0); ctx.filter = 'none';
    // vinheta marrom
    const v = ctx.createRadialGradient(W / 2, H / 2, H * 0.25, W / 2, H / 2, H * 0.68); v.addColorStop(0, 'rgba(40,24,10,0)'); v.addColorStop(1, `rgba(40,24,10,${0.75 * k})`); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
    // granulado e riscos (mudam a cada quadro)
    const q = Math.floor(t * 24);
    for (let i = 0; i < 380; i++) { const a = rnd(i * 1.3 + q * 7.7); ctx.fillStyle = a > 0.5 ? `rgba(255,240,210,${0.1 * k})` : `rgba(30,18,8,${0.12 * k})`; ctx.fillRect(rnd(i * 2.1 + q) * W, rnd(i * 3.7 + q * 1.3) * H, 3, 3); }
    for (let j = 0; j < 3; j++) if (rnd(j + q * 3.1) > 0.45) { ctx.fillStyle = `rgba(250,235,200,${0.25 * k})`; ctx.fillRect(rnd(j * 9 + q) * W, 0, 2, H); }
    if (o.borda !== false) { ctx.strokeStyle = `rgba(250,236,205,${0.6 * k})`; ctx.lineWidth = 10; ctx.strokeRect(28, 28, W - 56, H - 56); }
    ctx.restore();
  }

  function cartao(ctx, k, titulo, o = {}) {
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.fillStyle = o.fundo || '#1E6E6A'; ctx.fillRect(0, 0, W, H);
    ctx.strokeStyle = 'rgba(255,255,255,0.12)'; ctx.lineWidth = 2;
    for (let x = 0; x <= W; x += 54) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, H); ctx.stroke(); }
    for (let y = 0; y <= H; y += 54) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(W, y); ctx.stroke(); }
    const e = 1 - Math.pow(1 - cl(k), 3), x = 70, y = (o.y || 230) + 120 * (1 - e), w = W - 140, h = o.h || 1240;
    ctx.globalAlpha = cl(k * 1.5);
    ctx.shadowColor = 'rgba(0,30,30,0.5)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18;
    ctx.fillStyle = '#F6EEDB'; ctx.beginPath(); ctx.roundRect(x, y, w, h, 36); ctx.fill();
    ctx.shadowColor = 'transparent'; ctx.strokeStyle = '#2A3A3A'; ctx.lineWidth = 6; ctx.stroke();
    if (titulo) { ctx.fillStyle = '#2A3A3A'; ctx.beginPath(); ctx.roundRect(x + 40, y + 36, w - 80, 104, 52); ctx.fill(); ctx.font = '900 58px Inter'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#F6EEDB'; ctx.fillText(titulo, W / 2, y + 90); }
    ctx.restore();
    return { x, y, w, h };
  }

  function solNegro(ctx, x, y, r, k, t) {
    if (k <= 0) return;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalCompositeOperation = 'screen';
    for (const [m, a] of [[2.6, 0.18], [1.7, 0.35], [1.25, 0.8]]) { const g = ctx.createRadialGradient(x, y, r * 0.9, x, y, r * m); g.addColorStop(0, `rgba(190,120,255,${a * k})`); g.addColorStop(1, 'rgba(120,60,220,0)'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r * m, 0, TAU); ctx.fill(); }
    // raios da coroa girando devagar
    for (let i = 0; i < 24; i++) { const a = (i / 24) * TAU + t * 0.15, L = r * (1.3 + 0.5 * rnd(i) + 0.15 * Math.sin(t * 3 + i)); ctx.strokeStyle = `rgba(220,180,255,${0.35 * k})`; ctx.lineWidth = 3 + rnd(i * 3) * 5; ctx.beginPath(); ctx.moveTo(x + Math.cos(a) * r, y + Math.sin(a) * r); ctx.lineTo(x + Math.cos(a) * L, y + Math.sin(a) * L); ctx.stroke(); }
    ctx.globalCompositeOperation = 'source-over';
    const rr = r * (0.3 + 0.7 * cl(k * 1.3));
    const g = ctx.createRadialGradient(x - rr * 0.2, y - rr * 0.2, 0, x, y, rr); g.addColorStop(0, '#0A0412'); g.addColorStop(0.92, '#05020A'); g.addColorStop(1, '#2A1250'); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, rr, 0, TAU); ctx.fill();
    ctx.strokeStyle = `rgba(235,210,255,${0.9 * k})`; ctx.lineWidth = 5; ctx.beginPath(); ctx.arc(x, y, rr, 0, TAU); ctx.stroke();
    // fiapos de sombra escorrendo
    for (let i = 0; i < 9; i++) { const a = (i / 9) * TAU + t * 0.3, f = (t * 0.6 + rnd(i)) % 1, d = rr * (1 + f * 1.6); ctx.fillStyle = `rgba(20,6,40,${0.6 * k * (1 - f)})`; ctx.beginPath(); ctx.arc(x + Math.cos(a) * d, y + Math.sin(a) * d + f * r * 0.6, r * 0.18 * (1 - f * 0.5), 0, TAU); ctx.fill(); }
    ctx.restore();
  }

  function fumacinha(ctx, x, y, s, k, seed = 1) {
    if (k <= 0 || k >= 1) return; ctx.save();
    for (let i = 0; i < 6; i++) { const f = cl(k * 1.4 - i * 0.08); if (f <= 0) continue; const px = x + Math.sin(f * 5 + i + seed) * s * 0.4, py = y - f * s * 3, r = s * (0.25 + f * 0.6); ctx.fillStyle = `rgba(120,110,120,${0.35 * (1 - f)})`; ctx.beginPath(); ctx.arc(px, py, r, 0, TAU); ctx.fill(); }
    ctx.restore();
  }

  function visaoFera(ctx, k, t) {
    if (k <= 0) return;
    const L = tela2(), g = L.getContext('2d'); g.setTransform(1, 0, 0, 1, 0, 0); g.globalCompositeOperation = 'copy'; g.drawImage(ctx.canvas, 0, 0); g.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = k;
    ctx.filter = 'grayscale(1) brightness(1.7) contrast(1.25)'; ctx.drawImage(L, 0, 0); ctx.filter = 'none';
    ctx.globalCompositeOperation = 'multiply'; ctx.fillStyle = 'rgb(255,190,70)'; ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over';
    for (let y = (t * 120) % 8; y < H; y += 8) { ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.fillRect(0, y, W, 3); }
    const v = ctx.createRadialGradient(W / 2, H / 2, H * 0.22, W / 2, H / 2, H * 0.62); v.addColorStop(0, 'rgba(20,8,0,0)'); v.addColorStop(1, 'rgba(20,8,0,0.92)'); ctx.fillStyle = v; ctx.fillRect(0, 0, W, H);
    ctx.restore();
  }

  function numero(ctx, txt, x, y, tam, k, cor = '#FFFFFF') {
    if (k <= 0) return; const e = k < 0.25 ? 1.8 - 0.8 * (k / 0.25) : 1 + 0.04 * (1 - k), a = k > 0.85 ? (1 - k) / 0.15 : 1;
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.translate(x, y); ctx.scale(e, e); ctx.globalAlpha = a;
    ctx.font = `900 ${tam}px Inter`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    ctx.shadowColor = 'rgba(255,60,40,0.9)'; ctx.shadowBlur = 60; ctx.lineWidth = tam * 0.12; ctx.strokeStyle = '#2A0408'; ctx.strokeText(txt, 0, 0); ctx.shadowBlur = 0; ctx.fillStyle = cor; ctx.fillText(txt, 0, 0);
    ctx.restore();
  }

  window.RefFx = { escuro, impacto, linhas, estrela, sepia, cartao, solNegro, fumacinha, visaoFera, numero };
})();
