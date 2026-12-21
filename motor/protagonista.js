// Protagonista v3: o bode branco do design do autor, refeito no MODELO dos bonecos do vídeo de referência.
// Proporção do ref: ~5,3 cabeças de altura, cabeça redonda pequena em relação ao corpo, pescoço visível,
// ombros estreitos, braços finos e compridos, mãos grandes com dedos, rosto mínimo no meio da cabeça.
// Do design original: focinho de bode, olhos amarelos semicerrados, marcas pretas embaixo dos olhos, presinha,
// cabelo bagunçado com franja, chifres saindo do cabelo, orelhas caídas até o ombro,
// camiseta larga rasgada, calça cargo bem larga franzida no tornozelo, patas.
// Unidade: pés em y=0, cabeça raio 95 com centro em y=-905. y cresce pra baixo.
(function () {
  const E = window.Estilo;
  const R = 95;
  const QUADRIL_Y = -430, OMBRO_Y = -720, PESCOCO_Y = -750, CAB_Y = -858, CAB_ESC = 1.12;
  const MAO_BOLSO = [80, -24];
  const CENTRO = (PESCOCO_Y - 20) + (CAB_Y - PESCOCO_Y + 20) * CAB_ESC;

  const COR = {
    pelo: '#F5F2F9', peloSombra: '#D9D1E7',
    cabelo: '#EEE9F5', cabeloSombra: '#CFC5E0', cabeloLinha: '#857A9C',
    chifre: '#ABA1BD', chifreEsc: '#6E6482',
    camisa: '#2B2633', calca: '#25212C', rebite: '#9C93AE',
    iris: '#F2C230', pupila: '#22161F', marca: '#141018', palpebra: '#2A2032',
    sobrancelha: '#9A8FB0', nariz: '#B9A6C8', boca: '#4A1C2A', lingua: '#D9677A', orelhaDentro: '#E3D6EC',
  };
  const PRETO_ROUPA = '#0e0b12';

  const POSE_PADRAO = () => ({
    x: 0, y: 0, escala: 1, vira: 0, corpoVira: 0, costas: false, inclina: 0, respira: 0, pulo: 0,
    cabeca: { rot: 0, olharX: 0, olharY: 0, palpebra: 0.42, piscar: 0, sobrE: { ang: 0.1, alt: 0 }, sobrD: { ang: 0.1, alt: 0 }, boca: 'emburrada', presa: true },
    bracoE: { ombro: 0.1, cotovelo: 0.4, mao: 'bolso' }, bracoD: { ombro: 0.1, cotovelo: 0.4, mao: 'bolso' },
    pernaE: { quadril: 0.03, joelho: 0 }, pernaD: { quadril: 0.03, joelho: 0 },
    orelhas: 0, borda: '#B27BFF', bordaForca: 0.32, bordaDir: [1, 0], luzDir: [-1, 0.5],
  });
  const mesclar = (a, b) => {
    const o = Array.isArray(a) ? a.slice() : { ...a };
    for (const k in b) {
      if (b[k] && typeof b[k] === 'object' && !Array.isArray(b[k]) && a[k] && typeof a[k] === 'object') o[k] = mesclar(a[k], b[k]);
      else o[k] = b[k];
    }
    return o;
  };
  const pc = (ctx, path, cor, op, extra = {}) => E.peca(ctx, path, {
    cor, linha: 4, caixa: extra.caixa ?? [-150, -150, 300, 300], desloc: extra.desloc ?? 12, sombraDir: op.luzDir ?? [-1, 0.5],
    borda: op.borda, bordaForca: (op.bordaForca ?? 0.5) * (extra.k ?? 1), bordaDir: op.bordaDir, textura: 0.08, ...extra,
  });
  const caminho = (pts, fechar = true) => { const p = new Path2D(); pts.forEach((q, i) => (i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1]))); if (fechar) p.closePath(); return p; };

  // ---------------- mãos (pelo branco, 4 dedos + polegar), desenhadas apontando pra +y ----------------
  function mao(ctx, tipo, lado, op) {
    const cor = COR.pelo, cc = E.contorno(cor), lw = 4;
    ctx.save();
    if (lado < 0) ctx.scale(-1, 1);
    if (tipo === 'punho') {
      const p = new Path2D('M-25,-4 C-29,16 -22,40 0,42 C24,42 31,20 28,-2 C22,-14 -18,-15 -25,-4Z');
      E.peca(ctx, p, { cor, linha: lw, caixa: [-30, -16, 60, 60], desloc: 7, borda: op.borda, bordaForca: (op.bordaForca ?? 0.5) * 0.7, bordaDir: op.bordaDir });
      ctx.strokeStyle = cc; ctx.lineWidth = 3; ctx.lineCap = 'round';
      ctx.beginPath(); [-12, 0, 12].forEach((x) => { ctx.moveTo(x, 24); ctx.lineTo(x + 1, 38); }); ctx.moveTo(-24, 8); ctx.quadraticCurveTo(-8, 18, 8, 12); ctx.stroke();
    } else {
      const dedos = tipo === 'aponta'
        ? [[2, 0, 0.02, 62, 13], [12, 6, 0.5, 26, 12], [20, 4, 0.8, 22, 12], [-20, 0, -0.95, 30, 13]]
        : [[-15, 4, -0.2, 48, 12], [-3, 6, -0.04, 54, 12], [10, 6, 0.12, 50, 12], [21, 2, 0.3, 40, 11], [-23, -4, -1.0, 32, 12]];
      const palma = new Path2D('M-25,-6 C-29,12 -24,30 -4,34 C16,36 29,22 28,4 C27,-10 -19,-16 -25,-6Z');
      const tracos = (w, c) => { ctx.strokeStyle = c; ctx.lineCap = 'round'; for (const [x, y, a, L, wd] of dedos) { ctx.lineWidth = wd + w; ctx.beginPath(); ctx.moveTo(x, y + 14); ctx.lineTo(x + Math.sin(a) * L, y + 14 + Math.cos(a) * L); ctx.stroke(); } };
      tracos(lw * 2, cc); ctx.strokeStyle = cc; ctx.lineWidth = lw * 2; ctx.stroke(palma);
      tracos(0, cor); ctx.fillStyle = cor; ctx.fill(palma);
      ctx.strokeStyle = COR.peloSombra; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-10, 10); ctx.quadraticCurveTo(0, 22, 14, 14); ctx.stroke();
    }
    ctx.restore();
  }

  // ---------------- braço ----------------
  function ik(sx, sy, tx, ty, L1, L2, dobra) {
    const dx = tx - sx, dy = ty - sy, d = Math.min(Math.hypot(dx, dy), L1 + L2 - 0.5);
    const a = Math.atan2(dy, dx), b = Math.acos(E.clamp((L1 * L1 + d * d - L2 * L2) / (2 * L1 * d), -1, 1));
    const ang = a + dobra * b;
    return [sx + Math.cos(ang) * L1, sy + Math.sin(ang) * L1];
  }
  function braco(ctx, lado, k, op, cv, fase = 'tudo') {
    const sx = lado * (104 - Math.abs(cv) * 18), sy = OMBRO_Y + 16;
    const L1 = 150, L2 = 142;
    let ex, ey, hx, hy, a1, a2;
    if (k.mao === 'bolso') {
      hx = lado * MAO_BOLSO[0]; hy = QUADRIL_Y + MAO_BOLSO[1];
      [ex, ey] = ik(sx, sy, hx, hy, L1, L2, -lado);
      a1 = Math.atan2(ex - sx, ey - sy); a2 = Math.atan2(hx - ex, hy - ey);
    } else {
      a1 = k.ombro * lado; a2 = a1 - k.cotovelo * lado;
      ex = sx + Math.sin(a1) * L1; ey = sy + Math.cos(a1) * L1;
      hx = ex + Math.sin(a2) * L2; hy = ey + Math.cos(a2) * L2;
    }
    // braço de pelo fino (tubo em duas passadas)
    if (fase !== 'manga') E.tubo(ctx, [[sx, sy], [ex, ey], [hx, hy]], [38, 33], COR.pelo, { linha: 4, ladoSombra: -lado });
    if (fase === 'tubo') return;
    if (op.borda && k.mao !== 'bolso') {
      ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.globalAlpha = (op.bordaForca ?? 0.5) * 0.55;
      ctx.strokeStyle = op.borda; ctx.lineWidth = 5; ctx.lineCap = 'round';
      const o = (op.bordaDir?.[0] ?? 1) * 13;
      ctx.beginPath(); ctx.moveTo(ex + o, ey); ctx.lineTo(hx + o, hy); ctx.stroke(); ctx.restore();
    }
    // manga larga caída (camiseta oversized), gira com o braço
    ctx.save(); ctx.translate(sx, sy); ctx.rotate(-a1 * 0.92);
    const bd = op.bordaDir ?? [1, 0];
    const opm = { ...op, bordaDir: [bd[0] * Math.cos(a1) - bd[1] * Math.sin(a1), bd[0] * Math.sin(a1) + bd[1] * Math.cos(a1)] };
    const m = caminho([[-lado * 34, -6], [-lado * 4, -20], [lado * 26, -12], [lado * 40, 10], [lado * 52, 98], [lado * 40, 90], [lado * 32, 106], [lado * 18, 92], [lado * 6, 110], [-lado * 8, 94], [-lado * 20, 106], [-lado * 30, 92], [-lado * 42, 100], [-lado * 38, 30]]);
    pc(ctx, m, COR.camisa, opm, { corContorno: PRETO_ROUPA, caixa: [-60, -40, 120, 160], desloc: 10, sombraDir: [-lado, 0.3] });
    ctx.strokeStyle = 'rgba(6,4,10,.8)'; ctx.lineWidth = 3; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(lado * 14, 10); ctx.quadraticCurveTo(lado * 24, 50, lado * 18, 86); ctx.stroke();
    if (lado > 0) { const r = new Path2D('M30,40 L37,30 L44,42 L50,34 L47,56 L34,58 Z'); ctx.fillStyle = COR.peloSombra; ctx.fill(r); ctx.strokeStyle = PRETO_ROUPA; ctx.lineWidth = 2.5; ctx.stroke(r); }
    ctx.restore();
    if (k.mao === 'bolso') {
      // beira do bolso cobrindo o pulso
      return;
    }
    const seg = op.segura?.[lado > 0 ? 'D' : 'E'];
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(-a2 + (k.giroMao || 0) * lado);
    if (seg) { ctx.save(); seg(ctx, lado); ctx.restore(); }
    mao(ctx, k.mao, lado, op);
    ctx.restore();
  }

  // ---------------- pernas: calça cargo bem larga + patas ----------------
  function pontosPerna(lado, k) {
    const hx = lado * 50, hy = QUADRIL_Y + 14;
    const q = (k.quadril ?? 0) * lado;
    const kx = hx + Math.sin(q) * 205, ky = hy + Math.cos(q) * 205;
    const dob = k.joelho ?? 0, q2 = q - dob * lado * 0.35, L2 = 184 * (1 - 0.32 * Math.sin(Math.min(1.4, dob)));
    const ax = kx + Math.sin(q2) * L2, ay = ky + Math.cos(q2) * L2;
    return { hx, hy, kx, ky, ax, ay, q, q2 };
  }
  function pata(ctx, lado, k, op, costas) {
    const { ax, ay } = pontosPerna(lado, k);
    ctx.save(); ctx.translate(ax + lado * 10, ay + 30);
    const p = new Path2D('M-66,14 C-72,-26 -40,-44 0,-44 C42,-44 74,-26 68,14 C48,26 -46,26 -66,14Z');
    pc(ctx, p, COR.pelo, op, { caixa: [-70, -44, 140, 70], desloc: 10, sombraDir: [0, -1] });
    if (!costas) { ctx.strokeStyle = E.contorno(COR.pelo); ctx.lineWidth = 3.5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(-2, -6); ctx.quadraticCurveTo(-4, 8, 0, 22); ctx.moveTo(-36, 0); ctx.lineTo(-38, 18); ctx.moveTo(34, 0); ctx.lineTo(36, 18); ctx.stroke(); }
    ctx.restore();
  }
  function calca(ctx, lado, k, op, costas) {
    const { hx, hy, kx, ky, ax, ay, q, q2 } = pontosPerna(lado, k);
    const larg = [[hx, hy, 58, q], [kx, ky, 64, (q + q2) / 2], [ax, ay - 6, 80, q2]];
    const esq = [], dir = [];
    for (const [x, y, w, a] of larg) { const nx = Math.cos(a), ny = -Math.sin(a); esq.push([x - nx * w, y - ny * w]); dir.push([x + nx * w, y + ny * w]); }
    // barra franzida (ondulada) por cima da pata
    const barra = [];
    const [bx0, by0] = dir[2], [bx1, by1] = esq[2];
    for (let i = 0; i <= 8; i++) { const u = i / 8; barra.push([bx0 + (bx1 - bx0) * u, by0 + (by1 - by0) * u + 2 + (i % 2 ? 9 : 0)]); }
    const p = caminho([esq[0], esq[1], esq[2], ...barra.slice().reverse(), dir[2], dir[1], dir[0]]);
    pc(ctx, p, COR.calca, op, { corContorno: PRETO_ROUPA, caixa: [Math.min(hx, ax) - 80, hy, 160, ay - hy + 40], desloc: 14, sombraDir: [-lado * 0.6, 0.4] });
    ctx.save(); ctx.clip(p);
    // dobras franzidas no tornozelo e no joelho
    ctx.strokeStyle = 'rgba(5,3,8,.85)'; ctx.lineWidth = 3.2; ctx.lineCap = 'round';
    ctx.beginPath();
    for (let i = 0; i < 3; i++) { const y = ay - 70 + i * 22; ctx.moveTo(ax - 50 + i * 8, y); ctx.quadraticCurveTo(ax, y + 14, ax + 46 - i * 6, y - 2); }
    ctx.moveTo(kx - 30, ky - 30); ctx.quadraticCurveTo(kx - 6, ky - 10, kx + 24, ky - 34);
    ctx.moveTo(hx + lado * 10, hy + 40); ctx.quadraticCurveTo(hx + lado * 4, hy + 110, hx + lado * 18, hy + 170);
    ctx.stroke();
    ctx.restore();
    // bolso cargo na coxa (lado de fora) e um na canela (perna direita, como no design)
    const bolso = (cx, cy, a, w, h) => {
      ctx.save(); ctx.translate(cx, cy); ctx.rotate(-a);
      const b = new Path2D(); b.rect(-w / 2, -h / 2, w, h);
      pc(ctx, b, '#2E2936', op, { corContorno: PRETO_ROUPA, caixa: [-w / 2, -h / 2, w, h], desloc: 5, k: 0.5 });
      const ab = new Path2D(); ab.rect(-w / 2 - 3, -h / 2 - 4, w + 6, h * 0.36);
      pc(ctx, ab, '#332D3C', op, { corContorno: PRETO_ROUPA, caixa: [-w / 2, -h / 2, w, h * 0.4], desloc: 4, k: 0.5 });
      ctx.fillStyle = COR.rebite; for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(s * w * 0.28, -h / 2 + h * 0.18, 4.5, 0, 7); ctx.fill(); }
      ctx.restore();
    };
    if (!costas) {
      bolso((hx * 0.55 + kx * 0.45) + lado * 40, hy * 0.55 + ky * 0.45 + 20, q, 46, 86);
      if (lado > 0) bolso((kx * 0.45 + ax * 0.55) + lado * 44, ky * 0.45 + ay * 0.55, q2, 42, 72);
    }
  }

  // ---------------- camiseta larga (cai do ombro, barra rasgada torta) ----------------
  function camiseta() {
    const N = PESCOCO_Y, Q = QUADRIL_Y;
    const p = new Path2D();
    p.moveTo(-42, N);
    p.quadraticCurveTo(0, N + 22, 42, N);
    p.quadraticCurveTo(78, N + 8, 100, N + 30);
    p.quadraticCurveTo(114, N + 52, 112, N + 100);
    p.quadraticCurveTo(116, Q - 140, 124, Q - 8);
    [[112, Q - 2], [100, Q - 14], [86, Q + 6], [70, Q - 6], [52, Q + 14], [34, Q + 2], [16, Q + 22], [-4, Q + 8], [-22, Q + 28], [-42, Q + 14], [-60, Q + 34], [-80, Q + 20], [-100, Q + 40], [-114, Q + 26], [-128, Q + 38]].forEach(([x, y]) => p.lineTo(x, y));
    p.quadraticCurveTo(-118, Q - 140, -112, N + 100);
    p.quadraticCurveTo(-114, N + 52, -100, N + 30);
    p.quadraticCurveTo(-78, N + 8, -42, N);
    p.closePath();
    return p;
  }

  // ---------------- cabeça ----------------
  function chifre(ctx, lado, v, op) {
    ctx.save(); ctx.translate(lado * R * 0.44 - v * R * 0.12, -R * 0.8); ctx.scale(lado, 1);
    const p = new Path2D('M-22,14 C-26,-30 -6,-70 30,-88 C52,-98 72,-92 80,-80 C64,-80 50,-72 42,-60 C30,-42 24,-14 26,14 Z');
    const g = ctx.createLinearGradient(0, 12, 60, -120); g.addColorStop(0, COR.chifreEsc); g.addColorStop(1, COR.chifre);
    E.peca(ctx, p, { cor: COR.chifre, linha: 4, corContorno: '#4e4562', caixa: [-26, -100, 110, 115], desloc: 8, sombraDir: [1, 0.2], borda: op.borda, bordaForca: (op.bordaForca ?? 0.5) * 0.8, bordaDir: [op.bordaDir?.[0] * lado ?? 1, op.bordaDir?.[1] ?? 0] });
    ctx.save(); ctx.clip(p); ctx.globalAlpha = 0.5; ctx.fillStyle = g; ctx.fill(p); ctx.restore();
    ctx.strokeStyle = '#5a5070'; ctx.lineWidth = 3; ctx.lineCap = 'round';
    ctx.beginPath(); [[-20, -6, 24, -2], [-18, -28, 22, -22], [-8, -48, 28, -38], [10, -66, 38, -56]].forEach(([a, b, c, d]) => { ctx.moveTo(a, b); ctx.quadraticCurveTo((a + c) / 2, b + 7, c, d); }); ctx.stroke();
    ctx.restore();
  }
  // orelha de bode: larga, chata, sai de baixo do cabelo pro lado e cai (não é tubo de coelho)
  function orelha(ctx, lado, v, op, balanco, costas) {
    ctx.save();
    ctx.translate(lado * R * 0.86 - v * R * 0.14, R * 0.02);
    ctx.rotate(-lado * (0.52 - balanco * 0.18));
    ctx.scale(lado * 0.9, 0.86);
    const p = new Path2D(`M${-R * 0.2},${-R * 0.06} C${-R * 0.36},${R * 0.34} ${-R * 0.34},${R * 0.96} ${-R * 0.08},${R * 1.42} C${R * 0.02},${R * 1.56} ${R * 0.16},${R * 1.5} ${R * 0.22},${R * 1.3} C${R * 0.34},${R * 0.92} ${R * 0.32},${R * 0.32} ${R * 0.2},${-R * 0.06} Z`);
    pc(ctx, p, COR.pelo, { ...op, bordaDir: [(op.bordaDir?.[0] ?? 1) * lado, op.bordaDir?.[1] ?? 0] }, { caixa: [-R * 0.36, -R * 0.06, R * 0.7, R * 1.6], desloc: 9, sombraDir: [-1, -0.4] });
    if (!costas) {
      const d = new Path2D(`M${-R * 0.06},${R * 0.12} C${-R * 0.18},${R * 0.46} ${-R * 0.16},${R * 0.98} ${-R * 0.02},${R * 1.26} C${R * 0.06},${R * 1.32} ${R * 0.12},${R * 1.2} ${R * 0.14},${R * 1.04} C${R * 0.18},${R * 0.7} ${R * 0.14},${R * 0.36} ${R * 0.08},${R * 0.12} Z`);
      ctx.fillStyle = COR.orelhaDentro; ctx.fill(d);
    }
    // dobra (orelha mole)
    ctx.strokeStyle = COR.peloSombra; ctx.lineWidth = 3; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-R * 0.22, R * 0.5); ctx.quadraticCurveTo(-R * 0.1, R * 0.56, R * 0.02, R * 0.5); ctx.stroke();
    ctx.restore();
  }
  // olho amarelo semicerrado (pequeno, no modelo do ref) — s = -1 esquerdo, +1 direito (na tela)
  function olho(ctx, x, y, s, k, compr, op) {
    const w = R * 0.27 * compr, h = R * 0.2;
    const pisca = Math.max(k.piscar ?? 0, k.feliz ? 1 : 0);
    const palp = E.clamp(Math.max(k.palpebra ?? 0.4, pisca), 0, 1);
    ctx.save(); ctx.translate(x, y);
    if (palp > 0.92) { // fechado: arco
      ctx.strokeStyle = COR.palpebra; ctx.lineWidth = 5; ctx.lineCap = 'round';
      ctx.beginPath(); if (k.feliz) ctx.arc(0, h * 0.4, w * 0.9, Math.PI * 1.15, Math.PI * 1.85); else { ctx.moveTo(-w, 0); ctx.quadraticCurveTo(0, h * 0.5, w, -s * 2); }
      ctx.stroke(); ctx.restore(); return;
    }
    const forma = new Path2D(); forma.moveTo(-w, 0); forma.quadraticCurveTo(-w * 0.2, -h * 1.25, w, -h * 0.15); forma.quadraticCurveTo(w * 0.3, h * 1.05, -w, 0); forma.closePath();
    ctx.fillStyle = '#ffffff'; ctx.fill(forma);
    ctx.save(); ctx.clip(forma);
    const ix = (k.olharX ?? 0) * w * 0.45, iy = (k.olharY ?? 0) * h * 0.35;
    ctx.fillStyle = COR.iris; ctx.beginPath(); ctx.arc(ix, iy, R * 0.105, 0, 7); ctx.fill();
    ctx.strokeStyle = '#b88a10'; ctx.lineWidth = 2; ctx.stroke();
    ctx.fillStyle = COR.pupila; ctx.beginPath(); ctx.arc(ix, iy, R * 0.048, 0, 7); ctx.fill();
    ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(ix + R * 0.03, iy - R * 0.035, R * 0.022, 0, 7); ctx.fill();
    // pálpebra de pelo descendo (cara de tédio do design)
    const yl = -h * 1.1 + palp * h * 1.7;
    ctx.fillStyle = COR.pelo; ctx.fillRect(-w * 1.3, -h * 2, w * 2.6, yl + h * 2 + s * 0);
    ctx.restore();
    // linha grossa da pálpebra (inclina pra fora = cansado)
    ctx.strokeStyle = COR.palpebra; ctx.lineWidth = 4.5; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(-w * 1.05, yl * 0.6 + 1); ctx.quadraticCurveTo(0, yl - 3, w * 1.05, yl * 0.75 + h * 0.15); ctx.stroke();
    ctx.lineWidth = 2.2; ctx.beginPath(); ctx.moveTo(-w * 0.85, h * 0.2); ctx.quadraticCurveTo(0, h * 0.62, w * 0.8, h * 0.14); ctx.stroke();
    ctx.restore();
  }
  function boca(ctx, x, y, tipo, presa) {
    ctx.save(); ctx.translate(x, y); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const w = R * 0.11;
    const fill = (path, cor = COR.boca) => { ctx.fillStyle = cor; ctx.fill(path); ctx.strokeStyle = '#2a0e18'; ctx.lineWidth = 3; ctx.stroke(path); };
    let presaOk = presa;
    ctx.strokeStyle = '#2a1a2e'; ctx.lineWidth = 3.5;
    switch (tipo) {
      case 'fechada': case 'p': ctx.beginPath(); ctx.moveTo(-w, 0); ctx.lineTo(w, 0); ctx.stroke(); break;
      case 'emburrada': ctx.beginPath(); ctx.moveTo(-w, 3); ctx.quadraticCurveTo(-w * 0.3, -3, 0, -1); ctx.quadraticCurveTo(w * 0.4, -4, w, 3); ctx.stroke(); break;
      case 'm': { const p = new Path2D(); p.ellipse(0, 2, w * 0.6, w * 0.38, 0, 0, 7); fill(p); presaOk = false; break; }
      case 'g': { const p = new Path2D(); p.ellipse(0, 4, w * 0.85, w * 0.7, 0, 0, 7); fill(p); ctx.fillStyle = COR.lingua; ctx.beginPath(); ctx.ellipse(0, w * 0.7, w * 0.5, w * 0.3, 0, 0, 7); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillRect(-w * 0.55, -w * 0.5, w * 1.1, w * 0.3); presaOk = false; break; }
      case 'o': { const p = new Path2D(); p.ellipse(0, 4, w * 0.5, w * 0.65, 0, 0, 7); fill(p); presaOk = false; break; }
      case 'grito': { const p = new Path2D(); p.moveTo(-w * 1.2, -4); p.quadraticCurveTo(0, -12, w * 1.2, -4); p.quadraticCurveTo(w, w * 1.6, 0, w * 1.7); p.quadraticCurveTo(-w, w * 1.6, -w * 1.2, -4); fill(p); ctx.fillStyle = COR.lingua; ctx.beginPath(); ctx.ellipse(0, w * 1.2, w * 0.6, w * 0.35, 0, 0, 7); ctx.fill(); ctx.fillStyle = '#fff'; ctx.fillRect(-w, -6, w * 2, w * 0.35); presaOk = false; break; }
      case 'sorriso': ctx.beginPath(); ctx.moveTo(-w * 1.1, -3); ctx.quadraticCurveTo(0, w * 0.9, w * 1.1, -3); ctx.stroke(); break;
      case 'sorrisoLado': ctx.beginPath(); ctx.moveTo(-w, 2); ctx.quadraticCurveTo(w * 0.2, 4, w * 1.1, -6); ctx.stroke(); break;
      case 'dentes': { const p = new Path2D(); p.roundRect(-w, -w * 0.35, w * 2, w * 0.8, 4); fill(p, '#fff'); ctx.strokeStyle = '#2a0e18'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(-w, w * 0.05); ctx.lineTo(w, w * 0.05); for (const xx of [-w * 0.5, 0, w * 0.5]) { ctx.moveTo(xx, -w * 0.35); ctx.lineTo(xx, w * 0.45); } ctx.stroke(); presaOk = false; break; }
      default: ctx.beginPath(); ctx.moveTo(-w, 0); ctx.lineTo(w, 0); ctx.stroke();
    }
    if (presaOk) { ctx.fillStyle = '#fff'; ctx.strokeStyle = '#2a1a2e'; ctx.lineWidth = 2; ctx.beginPath(); ctx.moveTo(w * 0.35, 0); ctx.lineTo(w * 0.62, 0); ctx.lineTo(w * 0.5, w * 0.55); ctx.closePath(); ctx.fill(); ctx.stroke(); }
    ctx.restore();
  }
  // mechas pontudas: lista alternando vale/ponta; as bordas de cada ponta curvam pra dentro (ponta fina, base larga)
  function mechas(p, pts, curva = 0.28, mover = true) {
    pts.forEach((q, i) => {
      if (i === 0) { if (mover) p.moveTo(q[0], q[1]); else p.lineTo(q[0], q[1]); return; }
      const a = pts[i - 1];
      // triângulo da ponta: (vale, ponta, vale)
      const ehPonta = i % 2 === 1;
      const t = ehPonta ? q : a, v1 = ehPonta ? a : pts[i - 2] ?? a, v2 = ehPonta ? (pts[i + 1] ?? q) : q;
      const cx = (v1[0] + t[0] + v2[0]) / 3, cy = (v1[1] + t[1] + v2[1]) / 3;
      const mx = (a[0] + q[0]) / 2, my = (a[1] + q[1]) / 2;
      p.quadraticCurveTo(mx + (cx - mx) * curva, my + (cy - my) * curva, q[0], q[1]);
    });
  }
  // contorno do cabelo (unidades de R): cortinas laterais até o queixo, volume bagunçado, franja em mechas
  const CAB_FORA = [
    [-0.80, 0.30], [-0.88, 0.86], [-0.98, 0.46], [-1.14, 0.80], [-1.12, 0.30], [-1.32, 0.52], [-1.14, 0.02], [-1.36, 0.12],
    [-1.14, -0.30], [-1.34, -0.30], [-1.08, -0.62], [-1.12, -0.94], [-0.82, -0.94], [-0.74, -1.26], [-0.48, -1.10], [-0.30, -1.40],
    [-0.08, -1.16], [0.14, -1.42], [0.32, -1.12], [0.58, -1.32], [0.74, -1.00], [1.06, -1.02], [1.08, -0.64], [1.34, -0.36],
    [1.14, -0.30], [1.38, 0.10], [1.14, 0.02], [1.32, 0.50], [1.12, 0.30], [1.14, 0.80], [0.98, 0.46], [0.88, 0.86], [0.80, 0.30],
  ];
  const CAB_FRANJA = [
    [0.80, -0.04], [0.70, 0.12], [0.62, -0.42], [0.50, -0.18], [0.40, -0.44], [0.28, -0.20], [0.18, -0.46], [0.05, 0.22],
    [-0.08, -0.42], [-0.22, -0.18], [-0.30, -0.46], [-0.42, -0.22], [-0.52, -0.44], [-0.62, -0.16], [-0.66, -0.40], [-0.74, 0.12], [-0.80, -0.04],
  ];
  function cabeloFrente(v) {
    const f = v * R * 0.24;
    const P = ([x, y]) => [x * R + f * E.clamp(0.6 + y * 0.5, 0.15, 1), y * R];
    const p = new Path2D();
    mechas(p, CAB_FORA.map(P), 0.2);
    mechas(p, CAB_FRANJA.map(P), 0.28, false);
    p.closePath();
    return p;
  }
  // cabelo de trás (volume atrás do rosto, caindo até o pescoço)
  function cabeloTras(v) {
    const f = v * R * 0.1;
    const pts = [[-1.10, -0.40], [-1.06, 0.92], [-0.80, 0.62], [-0.62, 1.02], [-0.40, 0.70], [-0.18, 1.06], [0.0, 0.74], [0.20, 1.06], [0.42, 0.70], [0.62, 1.02], [0.80, 0.62], [1.06, 0.92], [1.10, -0.40]]
      .map(([x, y]) => [x * R - f, y * R]);
    const p = new Path2D(); mechas(p, pts, 0.22); p.quadraticCurveTo(0, -R * 1.5, pts[0][0], pts[0][1]); p.closePath();
    return p;
  }
  // rosto: crânio redondo afinando num focinho curto (não é bola)
  function rosto(v) {
    const fx = v * R * 0.3, p = new Path2D();
    p.moveTo(0, -R);
    p.bezierCurveTo(R * 0.58, -R, R, -R * 0.6, R, -R * 0.08);
    p.bezierCurveTo(R, R * 0.32 + 0, R * 0.8 + fx * 0.5, R * 0.62, R * 0.46 + fx, R * 0.8);
    p.bezierCurveTo(R * 0.26 + fx, R * 0.94, -R * 0.26 + fx, R * 0.94, -R * 0.46 + fx, R * 0.8);
    p.bezierCurveTo(-R * 0.8 + fx * 0.5, R * 0.62, -R, R * 0.32, -R, -R * 0.08);
    p.bezierCurveTo(-R, -R * 0.6, -R * 0.58, -R, 0, -R);
    p.closePath();
    return p;
  }
  function riscosCabelo(ctx, v) {
    const f = v * 22;
    ctx.strokeStyle = COR.cabeloSombra; ctx.lineWidth = 3; ctx.lineCap = 'round';
    ctx.beginPath();
    [[-0.9, -0.5, -1.0, 0.0, -0.96, 0.5], [-0.56, -1.0, -0.5, -0.6, -0.56, -0.3], [-0.2, -1.2, -0.12, -0.7, -0.2, -0.3],
     [0.18, -1.16, 0.24, -0.7, 0.16, -0.12], [0.6, -1.0, 0.54, -0.6, 0.6, -0.34], [0.92, -0.5, 1.02, 0.0, 0.96, 0.5],
     [-1.1, -0.2, -1.2, 0.2, -1.1, 0.5], [1.1, -0.2, 1.2, 0.2, 1.08, 0.5]].forEach(([a, b, c, d, e, g]) => {
      ctx.moveTo(a * R + f, b * R); ctx.quadraticCurveTo(c * R + f, d * R, e * R + f, g * R);
    });
    ctx.stroke();
    ctx.strokeStyle = 'rgba(255,255,255,0.95)'; ctx.lineWidth = 5;
    ctx.beginPath(); ctx.arc(-R * 0.1 + f, -R * 0.5, R * 0.62, Math.PI * 1.17, Math.PI * 1.4); ctx.stroke();
    ctx.lineWidth = 3.5; ctx.beginPath(); ctx.arc(R * 0.1 + f, -R * 0.5, R * 0.62, Math.PI * 1.55, Math.PI * 1.68); ctx.stroke();
  }
  function cabeca(ctx, k, v, op, costas) {
    const hop = { ...op };
    const cOp = { corContorno: COR.cabeloLinha, desloc: 12 };
    if (costas) {
      for (const s of [-1, 1]) orelha(ctx, s, -v, hop, op.orelhas ?? 0, true);
      for (const s of [-1, 1]) chifre(ctx, s, -v, hop);
      const cab = new Path2D(); cab.arc(0, 0, R, 0, Math.PI * 2);
      pc(ctx, cab, COR.cabelo, hop, { ...cOp, caixa: [-R, -R, 2 * R, 2 * R], desloc: 14 });
      // de costas: massa de cabelo inteira, pontas caindo na nuca
      const pts = CAB_FORA.slice(1, -1).map(([x, y]) => [x * R, y * R]);
      const p = new Path2D(); mechas(p, pts);
      [[0.9, 0.86], [0.66, 0.6], [0.44, 0.98], [0.22, 0.64], [0, 1.02], [-0.22, 0.64], [-0.44, 0.98], [-0.66, 0.6], [-0.9, 0.86]].forEach(([x, y], i, a) => {
        const q = [x * R, y * R]; p.quadraticCurveTo((q[0] + (i ? a[i - 1][0] * R : pts[pts.length - 1][0])) / 2, q[1] - R * 0.12, q[0], q[1]);
      });
      p.closePath();
      pc(ctx, p, COR.cabelo, hop, { ...cOp, caixa: [-R * 1.3, -R * 1.4, R * 2.6, R * 2.4], sombraDir: [0, 1] });
      ctx.save(); ctx.clip(p); riscosCabelo(ctx, 0); ctx.restore();
      return;
    }
    // atrás de tudo: cabelo de trás, orelhas, chifres
    pc(ctx, cabeloTras(v), COR.cabeloSombra, hop, { ...cOp, caixa: [-R * 1.1, -R, R * 2.2, R * 2], sombraDir: [0, -1] });
    for (const s of [-1, 1]) orelha(ctx, s, v, hop, op.orelhas ?? 0, false);
    for (const s of [-1, 1]) chifre(ctx, s, v, hop);
    const cab = rosto(v);
    pc(ctx, cab, COR.pelo, hop, { caixa: [-R, -R, 2 * R, 1.9 * R], desloc: 14 });
    const fx = v * R * 0.42;
    // focinho: volume suave + sombra da franja na testa
    ctx.save(); ctx.clip(cab);
    ctx.fillStyle = 'rgba(200,188,220,0.32)'; ctx.beginPath(); ctx.ellipse(fx * 1.15, R * 0.52, R * 0.32, R * 0.26, 0, 0, 7); ctx.fill();
    ctx.fillStyle = 'rgba(255,255,255,0.65)'; ctx.beginPath(); ctx.ellipse(fx * 1.15 - R * 0.06, R * 0.42, R * 0.18, R * 0.08, 0, 0, 7); ctx.fill();
    ctx.save(); ctx.translate(R * 0.04, R * 0.12); ctx.fillStyle = 'rgba(186,172,212,0.7)'; ctx.fill(cabeloFrente(v)); ctx.restore();
    ctx.restore();
    // olhos
    const ey = R * 0.14, sep = R * 0.38;
    for (const s of [-1, 1]) {
      const compr = 1 - 0.32 * Math.max(0, s * v);
      const x = fx + s * sep * (1 - 0.22 * Math.abs(v)) * (s * v > 0 ? 0.92 : 1);
      olho(ctx, x, ey, s, k, compr, op);
      ctx.fillStyle = COR.marca;
      const mx = x + s * R * 0.03;
      ctx.beginPath(); ctx.moveTo(mx - R * 0.045, ey + R * 0.11); ctx.lineTo(mx + R * 0.02, ey + R * 0.11); ctx.lineTo(mx - R * 0.005, ey + R * 0.4); ctx.closePath(); ctx.fill();
      ctx.beginPath(); ctx.moveTo(mx + s * R * 0.08, ey + R * 0.1); ctx.lineTo(mx + s * R * 0.12, ey + R * 0.1); ctx.lineTo(mx + s * R * 0.11, ey + R * 0.28); ctx.closePath(); ctx.fill();
    }
    // nariz de bode + boca
    const nx = fx * 1.2;
    const nar = new Path2D(); nar.moveTo(nx - R * 0.08, R * 0.4); nar.quadraticCurveTo(nx, R * 0.36, nx + R * 0.08, R * 0.4); nar.quadraticCurveTo(nx + R * 0.02, R * 0.5, nx, R * 0.5); nar.quadraticCurveTo(nx - R * 0.02, R * 0.5, nx - R * 0.08, R * 0.4); nar.closePath();
    ctx.fillStyle = COR.nariz; ctx.fill(nar); ctx.strokeStyle = '#7a5c82'; ctx.lineWidth = 2.5; ctx.stroke(nar);
    ctx.strokeStyle = '#9a86ae'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.moveTo(nx, R * 0.51); ctx.lineTo(nx, R * 0.58); ctx.stroke();
    boca(ctx, nx, R * 0.64, k.boca, k.presa !== false);
    // cabelo da frente por cima
    const cb = cabeloFrente(v);
    pc(ctx, cb, COR.cabelo, hop, { ...cOp, caixa: [-R * 1.3, -R * 1.45, R * 2.6, R * 2.2], sombraDir: [0, 1] });
    ctx.save(); ctx.clip(cb); riscosCabelo(ctx, v); ctx.restore();
    // sobrancelhas aparecem por cima da franja (estilo anime) pra atuação continuar legível
    for (const s of [-1, 1]) {
      const x = fx + s * sep * (1 - 0.22 * Math.abs(v));
      const sb = s < 0 ? k.sobrE : k.sobrD;
      ctx.save(); ctx.translate(x + s * R * 0.02, ey - R * 0.27 - (sb?.alt ?? 0) * R * 0.09); ctx.rotate((sb?.ang ?? 0) * s);
      ctx.strokeStyle = COR.sobrancelha; ctx.globalAlpha = 0.9; ctx.lineWidth = R * 0.075; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(-R * 0.13, 0); ctx.lineTo(R * 0.13, 0); ctx.stroke();
      ctx.restore();
    }
    // mechinha rebelde (ahoge)
    ctx.strokeStyle = COR.cabeloLinha; ctx.lineWidth = 9; ctx.lineCap = 'round';
    const ah = new Path2D(); ah.moveTo(-R * 0.1, -R * 1.36); ah.bezierCurveTo(-R * 0.04, -R * 1.7, R * 0.36, -R * 1.68, R * 0.26, -R * 1.48); ah.quadraticCurveTo(R * 0.16, -R * 1.38, R * 0.1, -R * 1.5);
    ctx.stroke(ah); ctx.strokeStyle = COR.cabelo; ctx.lineWidth = 4; ctx.stroke(ah);
  }

  // ---------------- boneco inteiro ----------------
  function desenhar(ctx, poseParcial = {}) {
    const P = mesclar(POSE_PADRAO(), poseParcial);
    const cv = P.corpoVira, costas = P.costas;
    const op = { borda: P.borda, bordaForca: P.bordaForca, bordaDir: P.bordaDir, luzDir: P.luzDir, orelhas: P.orelhas, segura: poseParcial.segura };
    ctx.save();
    ctx.translate(P.x, P.y - P.pulo);
    ctx.scale(P.escala, P.escala);
    // sombra de contato
    ctx.save(); ctx.fillStyle = 'rgba(0,0,0,0.32)';
    ctx.beginPath(); ctx.ellipse(0, 10 + P.pulo / P.escala, 170 * (1 - Math.min(0.5, P.pulo / 800)), 26, 0, 0, 7); ctx.fill(); ctx.restore();
    const resp = Math.sin(P.respira * Math.PI * 2) * 0.5 + 0.5;
    // pernas
    pata(ctx, -1, P.pernaE, op, costas); pata(ctx, 1, P.pernaD, op, costas);
    calca(ctx, -1, P.pernaE, op, costas); calca(ctx, 1, P.pernaD, op, costas);
    // quadril (cós) ligando as pernas
    const qd = new Path2D(`M-112,${QUADRIL_Y - 30} L112,${QUADRIL_Y - 30} L110,${QUADRIL_Y + 60} Q0,${QUADRIL_Y + 110} -110,${QUADRIL_Y + 60} Z`);
    pc(ctx, qd, COR.calca, op, { corContorno: PRETO_ROUPA, caixa: [-112, QUADRIL_Y - 30, 224, 140], desloc: 10, k: 0.6 });
    ctx.strokeStyle = 'rgba(5,3,8,.8)'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(0, QUADRIL_Y + 30); ctx.lineTo(0, QUADRIL_Y + 96); ctx.stroke();

    ctx.save();
    ctx.translate(0, QUADRIL_Y); ctx.rotate(P.inclina); ctx.scale(1 - Math.abs(cv) * 0.14, 1 + resp * 0.01); ctx.translate(0, -QUADRIL_Y);
    const ladoLonge = cv > 0.05 ? -1 : cv < -0.05 ? 1 : 0;
    const bracoDe = (lado) => (lado < 0 ? P.bracoE : P.bracoD);
    if (ladoLonge) braco(ctx, ladoLonge, bracoDe(ladoLonge), op, cv);
    // pescoço
    const pes = new Path2D(`M-24,${PESCOCO_Y - 34} L24,${PESCOCO_Y - 34} L28,${PESCOCO_Y + 8} Q0,${PESCOCO_Y + 16} -28,${PESCOCO_Y + 8} Z`);
    pc(ctx, pes, COR.pelo, op, { caixa: [-30, PESCOCO_Y - 40, 60, 60], sombraForca: 1.3, desloc: 14, sombraDir: [0, -1] });
    // camiseta (pintada de novo em volta do pulso quando a mão está no bolso: a mão some embaixo da barra)
    const cam = camiseta();
    const pintaCam = () => {
      pc(ctx, cam, COR.camisa, op, { corContorno: PRETO_ROUPA, caixa: [-140, -750, 280, 360], desloc: 26, textura: 0.1, k: 0.5 });
      ctx.save(); ctx.clip(cam);
      ctx.strokeStyle = 'rgba(6,4,10,0.8)'; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
      ctx.beginPath();
      if (!costas) {
        // dobras caindo do ombro (pano largo) e uma diagonal puxada
        ctx.moveTo(-86, -690); ctx.quadraticCurveTo(-60, -600, -70, -440);
        ctx.moveTo(84, -686); ctx.quadraticCurveTo(64, -590, 76, -450);
        ctx.moveTo(-40, -560); ctx.quadraticCurveTo(0, -500, 30, -420);
        ctx.moveTo(-20, -660); ctx.quadraticCurveTo(-6, -620, 10, -600);
      } else {
        ctx.moveTo(-60, -680); ctx.quadraticCurveTo(-50, -560, -64, -430); ctx.moveTo(60, -680); ctx.quadraticCurveTo(48, -560, 66, -440);
      }
      ctx.stroke();
      // reflexo sutil da borda da gola
      ctx.restore();
      if (!costas) {
        ctx.strokeStyle = PRETO_ROUPA; ctx.lineWidth = 8; ctx.lineCap = 'round';
        ctx.beginPath(); ctx.moveTo(-42, -748); ctx.quadraticCurveTo(0, -724, 42, -748); ctx.stroke();
        ctx.strokeStyle = '#4A405A'; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(-38, -740); ctx.quadraticCurveTo(0, -716, 38, -740); ctx.stroke();
        const rg = new Path2D('M54,-530 L62,-542 L72,-528 L80,-538 L76,-516 L62,-512 Z');
        ctx.fillStyle = COR.peloSombra; ctx.fill(rg); ctx.strokeStyle = PRETO_ROUPA; ctx.lineWidth = 2.5; ctx.stroke(rg);
      }
    };
    pintaCam();
    for (const lado of [-1, 1]) {
      if (lado === ladoLonge) continue;
      const k = bracoDe(lado);
      if (k.mao !== 'bolso') { braco(ctx, lado, k, op, cv); continue; }
      // mão no bolso: o fim do braço some embaixo da camiseta (corte numa dobra do pano)
      const cx = lado * MAO_BOLSO[0], cy = QUADRIL_Y + MAO_BOLSO[1] - 18;
      const corte = new Path2D(); corte.moveTo(cx - 44, cy + lado * 6); corte.lineTo(cx + 44, cy - lado * 6); corte.lineTo(cx + 44, cy + 120); corte.lineTo(cx - 44, cy + 120); corte.closePath();
      const tudo = new Path2D(); tudo.rect(-3000, -3000, 6000, 6000);
      const fora = new Path2D(tudo); fora.addPath(corte);
      ctx.save(); ctx.clip(fora, 'evenodd'); braco(ctx, lado, k, op, cv); ctx.restore();
      const semCam = new Path2D(tudo); semCam.addPath(cam);
      ctx.save(); ctx.clip(corte); ctx.clip(semCam, 'evenodd'); braco(ctx, lado, k, op, cv, 'tubo'); ctx.restore();
      ctx.save(); ctx.clip(cam); ctx.strokeStyle = 'rgba(6,4,10,0.85)'; ctx.lineWidth = 3.5; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(cx - 30, cy + lado * 4 + 2); ctx.quadraticCurveTo(cx, cy + 8, cx + 30, cy - lado * 4 + 2); ctx.stroke(); ctx.restore();
    }
    // cabeça
    ctx.save();
    ctx.translate(0, PESCOCO_Y - 20); ctx.rotate(P.cabeca.rot ?? 0); ctx.scale(CAB_ESC, CAB_ESC); ctx.translate(cv * 8, CAB_Y - PESCOCO_Y + 20 - resp * 3);
    cabeca(ctx, P.cabeca, P.vira, op, costas);
    ctx.restore();
    ctx.restore();
    ctx.restore();
  }

  const EXPRESSOES = {
    tedio:      { palpebra: 0.5, sobrE: { ang: 0.08, alt: -0.3 }, sobrD: { ang: 0.08, alt: -0.3 }, boca: 'emburrada' },
    neutro:     { palpebra: 0.25, sobrE: { ang: 0, alt: 0 }, sobrD: { ang: 0, alt: 0 }, boca: 'fechada' },
    bravo:      { palpebra: 0.3, sobrE: { ang: -0.45, alt: -0.6 }, sobrD: { ang: -0.45, alt: -0.6 }, boca: 'dentes' },
    determinado:{ palpebra: 0.32, sobrE: { ang: -0.32, alt: -0.4 }, sobrD: { ang: -0.32, alt: -0.4 }, boca: 'fechada' },
    surpreso:   { palpebra: 0, sobrE: { ang: 0.18, alt: 1.1 }, sobrD: { ang: 0.18, alt: 1.1 }, boca: 'o' },
    assustado:  { palpebra: 0, sobrE: { ang: 0.4, alt: 0.9 }, sobrD: { ang: 0.4, alt: 0.9 }, boca: 'grito' },
    desconfiado:{ palpebra: 0.55, sobrE: { ang: -0.35, alt: -0.5 }, sobrD: { ang: 0.2, alt: 0.4 }, boca: 'fechada' },
    sorrisoLado:{ palpebra: 0.45, sobrE: { ang: 0.05, alt: 0.1 }, sobrD: { ang: -0.25, alt: -0.2 }, boca: 'sorrisoLado' },
    feliz:      { palpebra: 1, feliz: true, sobrE: { ang: 0.15, alt: 0.5 }, sobrD: { ang: 0.15, alt: 0.5 }, boca: 'sorriso' },
    triste:     { palpebra: 0.4, sobrE: { ang: 0.45, alt: 0.3 }, sobrD: { ang: 0.45, alt: 0.3 }, boca: 'fechada' },
    olhaCima:   { palpebra: 0.05, olharY: -1, sobrE: { ang: -0.1, alt: 0.3 }, sobrD: { ang: -0.1, alt: 0.3 }, boca: 'fechada' },
  };
  const FALA = ['p', 'm', 'g', 'm', 'p', 'fechada', 'm', 'o', 'g', 'p'];
  function bocaFalando(quadro, semente = 0) {
    const i = Math.floor((quadro + semente * 7) / 2.5);
    const s = (i * 9301 + 49297 + semente * 233) % 233280;
    return FALA[Math.floor((s / 233280) * FALA.length)];
  }
  function piscar(quadro, semente = 0) {
    const ciclo = 96 + (semente % 5) * 9;
    const f = (quadro + semente * 31) % ciclo;
    return [0, 0.6, 1, 1, 0.6][f] ?? 0;
  }

  window.Protagonista = { CENTRO_CABECA: CENTRO, R, CAB_ESC, desenhar, POSE_PADRAO, EXPRESSOES, bocaFalando, piscar, COR, mesclar };
})();
