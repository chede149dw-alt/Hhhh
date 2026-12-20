// Efeitos visuais do estilo (catalogados quadro a quadro no vídeo de referência).
// Tudo depende só do tempo (t, em segundos) e de sementes fixas: o render sai sempre igual.
(function () {
  const E = window.Estilo;
  const F = {};
  const rnd = (s) => { const x = Math.sin(s * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };

  // ---------- partículas de ambiente ----------
  // brasas: sobem, tremeluzem, brilho aditivo (cenas de lava)
  F.brasas = (ctx, t, n = 60, area = [0, 0, 1080, 1920], cor = '#FF9A3C') => {
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) {
      const vel = 60 + rnd(i) * 140, vida = area[3] / vel;
      const f = ((t + rnd(i + 9) * vida) % vida) / vida;
      const x = area[0] + rnd(i + 3) * area[2] + Math.sin(t * (0.8 + rnd(i) * 1.5) + i) * 30;
      const y = area[1] + area[3] * (1 - f);
      const a = Math.sin(f * Math.PI) * (0.5 + 0.5 * Math.sin(t * 9 + i * 3));
      const r = 2 + rnd(i + 5) * 4;
      ctx.fillStyle = E.mistura(cor, '#FFE6A0', rnd(i + 7), a);
      ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
      E.brilho(ctx, x, y, r * 5, cor, a * 0.35);
    }
    ctx.restore();
  };
  // neve/gelo: cai em diagonal com vento (cenas azuis)
  F.neve = (ctx, t, n = 120, vento = 120, cor = '#DFF3FF') => {
    ctx.save();
    for (let i = 0; i < n; i++) {
      const vel = 160 + rnd(i) * 260, z = 0.4 + rnd(i + 2) * 0.9;
      const y = ((rnd(i + 1) * 2200 + t * vel * z) % 2200) - 140;
      const x = ((rnd(i + 4) * 1400 + t * vento * z + Math.sin(t + i) * 20) % 1400) - 160;
      ctx.globalAlpha = 0.35 + z * 0.4;
      ctx.strokeStyle = cor; ctx.lineWidth = 2 * z; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x - vento * 0.06 * z, y - 18 * z); ctx.stroke();
    }
    ctx.restore();
  };
  // poeira mágica: pontinhos que flutuam e piscam (cenas de sombra/roxo)
  F.poeira = (ctx, t, n = 80, cor = '#C98BFF', area = [0, 0, 1080, 1920]) => {
    ctx.save(); ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < n; i++) {
      const x = area[0] + rnd(i) * area[2] + Math.sin(t * 0.5 + i) * 26;
      const y = area[1] + ((rnd(i + 2) * area[3] - t * (10 + rnd(i) * 30)) % area[3] + area[3]) % area[3];
      const a = (0.4 + 0.6 * Math.abs(Math.sin(t * 2 + i))) * 0.8;
      const r = 1.5 + rnd(i + 3) * 3;
      ctx.fillStyle = E.mistura(cor, '#ffffff', 0.3, a);
      ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
    }
    ctx.restore();
  };
  // estrela de 5 pontas com brilho (fundo do design do autor)
  F.estrela = (ctx, x, y, r, a = 1, rot = 0) => {
    ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.rotate(rot);
    ctx.shadowColor = 'rgba(255,255,255,0.9)'; ctx.shadowBlur = r * 0.8;
    ctx.fillStyle = '#fff'; ctx.beginPath();
    for (let i = 0; i < 10; i++) { const ang = (Math.PI / 5) * i - Math.PI / 2, rr = i % 2 ? r * 0.45 : r; ctx.lineTo(Math.cos(ang) * rr, Math.sin(ang) * rr); }
    ctx.closePath(); ctx.fill(); ctx.restore();
  };

  // ---------- impacto ----------
  // quadro de impacto do ref: ~2 quadros com linhas radiais + clarão, depois faíscas e tremida
  F.quadroImpacto = (ctx, f, x, y, cor = '#FFF3D6') => { // f = 0..1 dentro dos ~3 quadros
    if (f < 0 || f > 1) return;
    ctx.save();
    ctx.fillStyle = E.mistura(cor, cor, 0, 0.55 * (1 - f));
    ctx.fillRect(0, 0, 1080, 1920);
    const n = 46;
    for (let i = 0; i < n; i++) {
      const a = (i / n) * Math.PI * 2 + rnd(i) * 0.12;
      const r0 = 160 + rnd(i + 3) * 260, r1 = 1600;
      const w = 6 + rnd(i + 1) * 22;
      ctx.fillStyle = i % 3 ? 'rgba(20,12,24,0.85)' : 'rgba(255,255,255,0.9)';
      ctx.beginPath();
      ctx.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0);
      ctx.lineTo(x + Math.cos(a + w / r1) * r1, y + Math.sin(a + w / r1) * r1);
      ctx.lineTo(x + Math.cos(a - w / r1) * r1, y + Math.sin(a - w / r1) * r1);
      ctx.closePath(); ctx.fill();
    }
    E.brilho(ctx, x, y, 420, '#ffffff', 0.9 * (1 - f));
    ctx.restore();
  };
  // faíscas com gravidade, saindo de um ponto (t = segundos desde o impacto)
  F.faiscas = (ctx, t, x, y, cor = '#FFD27A', n = 34, forca = 900, sem = 1) => {
    if (t < 0 || t > 1.2) return;
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
    for (let i = 0; i < n; i++) {
      const a = rnd(i * 3 + sem) * Math.PI * 2, v = forca * (0.35 + rnd(i + sem * 7) * 0.8);
      const px = x + Math.cos(a) * v * t, py = y + Math.sin(a) * v * t + 900 * t * t;
      const vx = Math.cos(a) * v, vy = Math.sin(a) * v + 1800 * t;
      const L = 0.022;
      const al = Math.max(0, 1 - t / (0.5 + rnd(i) * 0.7));
      ctx.strokeStyle = E.mistura(cor, '#ffffff', 0.4, al);
      ctx.lineWidth = 3 + rnd(i + 2) * 3;
      ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px - vx * L, py - vy * L); ctx.stroke();
    }
    ctx.restore();
  };
  // lascas de pedra/madeira que voam girando e caem (olho abrindo, flecha quebrando)
  F.detritos = (ctx, t, x, y, cor = '#6E6170', n = 16, forca = 600, sem = 3, tam = 22) => {
    if (t < 0 || t > 2.2) return;
    ctx.save();
    for (let i = 0; i < n; i++) {
      const a = -Math.PI / 2 + (rnd(i + sem) - 0.5) * 2.6, v = forca * (0.4 + rnd(i * 2 + sem) * 0.8);
      const px = x + Math.cos(a) * v * t, py = y + Math.sin(a) * v * t + 1400 * t * t;
      const r = tam * (0.5 + rnd(i + 11) * 0.8);
      ctx.save(); ctx.translate(px, py); ctx.rotate(t * (4 + rnd(i) * 8) * (i % 2 ? 1 : -1));
      const p = new Path2D(); const k = 5;
      for (let j = 0; j < k; j++) { const aa = (j / k) * Math.PI * 2, rr = r * (0.6 + rnd(i * 5 + j) * 0.5); j ? p.lineTo(Math.cos(aa) * rr, Math.sin(aa) * rr) : p.moveTo(Math.cos(aa) * rr, Math.sin(aa) * rr); }
      p.closePath();
      E.peca(ctx, p, { cor, linha: 2.5, caixa: [-r, -r, 2 * r, 2 * r], desloc: r * 0.35, textura: false });
      ctx.restore();
    }
    ctx.restore();
  };
  // fumaça em bolhas (bolinhas que crescem e somem)
  F.fumaca = (ctx, t, x, y, cor = '#3A3340', n = 10, sobe = 160, sem = 5, tam = 70) => {
    ctx.save();
    for (let i = 0; i < n; i++) {
      const vida = 1.6 + rnd(i + sem) * 1.4;
      const f = ((t + rnd(i * 3 + sem) * vida) % vida) / vida;
      const px = x + (rnd(i + sem * 2) - 0.5) * tam * 2 + Math.sin(t + i) * 12, py = y - f * sobe;
      const r = tam * (0.4 + f * 0.9);
      ctx.globalAlpha = Math.sin(f * Math.PI) * 0.75;
      const p = E.elipse(px, py, r, r * 0.9);
      E.peca(ctx, p, { cor, linha: 3, caixa: [px - r, py - r, 2 * r, 2 * r], desloc: r * 0.25, sombraDir: [-0.4, 1], textura: false });
    }
    ctx.restore();
  };
  // linhas de velocidade (rastro de projétil / avanço)
  F.rastro = (ctx, x1, y1, x2, y2, cor = '#6CFFB0', larg = 14, a = 1) => {
    ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round';
    const g = ctx.createLinearGradient(x1, y1, x2, y2);
    g.addColorStop(0, E.mistura(cor, cor, 0, 0)); g.addColorStop(1, E.mistura(cor, '#ffffff', 0.3, a));
    ctx.strokeStyle = g; ctx.lineWidth = larg; ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
    ctx.lineWidth = larg * 0.35; ctx.strokeStyle = 'rgba(255,255,255,' + a + ')'; ctx.stroke();
    ctx.restore();
  };

  // ---------- rachadura brilhante que cresce (antes do olho abrir / do chão quebrar) ----------
  F.rachadura = (ctx, f, x, y, largura = 500, cor = '#FF8A2A', sem = 2, galhos = 6) => {
    if (f <= 0) return;
    const n = 22, pts = [];
    for (let i = 0; i <= n; i++) {
      const u = i / n - 0.5;
      pts.push([x + u * largura, y + (rnd(i + sem) - 0.5) * 28 * (1 - Math.abs(u) * 1.2)]);
    }
    const ate = Math.max(1, Math.floor(n * Math.min(1, f) / 2));
    const meio = n / 2;
    const linha = (w, c, a) => {
      ctx.strokeStyle = c; ctx.globalAlpha = a; ctx.lineWidth = w; ctx.lineJoin = 'round'; ctx.lineCap = 'round';
      ctx.beginPath();
      for (let i = meio - ate; i <= meio + ate; i++) { const p = pts[i]; i === meio - ate ? ctx.moveTo(p[0], p[1]) : ctx.lineTo(p[0], p[1]); }
      ctx.stroke();
      for (let g = 0; g < galhos; g++) {
        const i = Math.floor(meio + (rnd(g + sem * 9) - 0.5) * 2 * ate);
        const p = pts[Math.max(0, Math.min(n, i))];
        const L = 50 + rnd(g + 4) * 90 * Math.min(1, f), a = (rnd(g + 1) > 0.5 ? 1 : -1) * (0.6 + rnd(g) * 0.9);
        ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(p[0] + Math.sin(a) * L * 0.6, p[1] + Math.cos(a) * L * (g % 2 ? -1 : 1)); ctx.stroke();
      }
    };
    ctx.save();
    linha(14, '#1a0d08', 1);
    ctx.globalCompositeOperation = 'lighter';
    linha(10, cor, 0.9);
    linha(4, '#FFF1C8', 1);
    ctx.restore();
    E.brilho(ctx, x, y, largura * 0.55 * Math.min(1, f), cor, 0.4);
  };

  // ---------- aura (coluna de energia em volta do personagem, como no design do autor) ----------
  F.aura = (ctx, t, x, yPe, altura, largura, cor = '#9D3BFF', forca = 1) => {
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';
    // colunas de "chama" ondulando
    for (let k = 0; k < 3; k++) {
      ctx.globalAlpha = forca * (0.22 - k * 0.05);
      ctx.fillStyle = k === 2 ? '#E7C6FF' : cor;
      ctx.beginPath();
      const w = largura * (1 - k * 0.22);
      ctx.moveTo(x - w, yPe);
      for (let i = 0; i <= 20; i++) {
        const u = i / 20, yy = yPe - altura * u;
        ctx.lineTo(x - w * (1 - u * 0.35) - Math.sin(u * 12 - t * 6 + k) * 22 * (1 - u * 0.3), yy);
      }
      for (let i = 20; i >= 0; i--) {
        const u = i / 20, yy = yPe - altura * u;
        ctx.lineTo(x + w * (1 - u * 0.35) + Math.sin(u * 11 - t * 6.5 + k * 2) * 22 * (1 - u * 0.3), yy);
      }
      ctx.closePath(); ctx.filter = 'blur(' + (18 - k * 5) + 'px)'; ctx.fill(); ctx.filter = 'none';
    }
    ctx.restore();
    E.brilho(ctx, x, yPe - altura * 0.45, altura * 0.6, cor, 0.35 * forca);
  };

  // círculo mágico no chão com runas girando
  F.circuloMagico = (ctx, t, x, y, r, cor = '#B26BFF', a = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.22); ctx.globalAlpha = a;
    ctx.globalCompositeOperation = 'lighter';
    ctx.strokeStyle = cor; ctx.lineWidth = 8; ctx.shadowColor = cor; ctx.shadowBlur = 30;
    ctx.beginPath(); ctx.arc(0, 0, r, 0, 7); ctx.stroke();
    ctx.lineWidth = 4; ctx.beginPath(); ctx.arc(0, 0, r * 0.82, 0, 7); ctx.stroke();
    ctx.rotate(t * 0.6);
    for (let i = 0; i < 24; i++) {
      ctx.save(); ctx.rotate((i / 24) * Math.PI * 2); ctx.translate(r * 0.91, 0);
      ctx.fillStyle = cor; ctx.fillRect(-10, -6, 20, 12); ctx.restore();
    }
    ctx.beginPath();
    for (let i = 0; i < 6; i++) { const a1 = (i / 6) * Math.PI * 2, a2 = ((i + 2) / 6) * Math.PI * 2; ctx.moveTo(Math.cos(a1) * r * 0.8, Math.sin(a1) * r * 0.8); ctx.lineTo(Math.cos(a2) * r * 0.8, Math.sin(a2) * r * 0.8); }
    ctx.lineWidth = 3; ctx.stroke();
    ctx.restore();
  };

  // corte em meia-lua (golpe): f 0..1 = varre, 1..2 = some. Desenhado com largura afinando nas pontas.
  F.corte = (ctx, f, x, y, r, ang0, giro, larg = 120, cor = '#9D4DFF', nucleo = '#F4E8FF') => {
    if (f <= 0 || f >= 2) return;
    const vai = E.saida(Math.min(1, f)), some = f > 1 ? f - 1 : 0;
    const a1 = ang0 + giro * vai, a0 = ang0 + giro * Math.min(vai, some * 1.2);
    const forma = (w) => {
      const p = new Path2D(), N = 40, fora = [], dentro = [];
      for (let i = 0; i <= N; i++) {
        const u = i / N, a = a0 + (a1 - a0) * u;
        const ww = w * Math.pow(Math.sin(Math.PI * Math.min(1, u * 1.15)), 0.7) * (0.35 + 0.65 * u);
        fora.push([x + Math.cos(a) * (r + ww / 2), y + Math.sin(a) * (r + ww / 2)]);
        dentro.push([x + Math.cos(a) * (r - ww / 2), y + Math.sin(a) * (r - ww / 2)]);
      }
      fora.forEach((q, i) => (i ? p.lineTo(q[0], q[1]) : p.moveTo(q[0], q[1])));
      dentro.reverse().forEach((q) => p.lineTo(q[0], q[1]));
      p.closePath();
      return p;
    };
    ctx.save();
    ctx.globalAlpha = 1 - some;
    ctx.fillStyle = '#16052B'; ctx.fill(forma(larg * 1.25));
    ctx.globalCompositeOperation = 'lighter';
    ctx.filter = 'blur(18px)'; ctx.fillStyle = cor; ctx.fill(forma(larg * 1.5)); ctx.filter = 'none';
    ctx.fillStyle = cor; ctx.fill(forma(larg * 0.8));
    ctx.fillStyle = nucleo; ctx.fill(forma(larg * 0.32));
    ctx.restore();
  };

  // ---------- sombra viva (poder de sombra: silhueta roxa com borda brilhante e olhos) ----------
  // desenha qualquer coisa (fn) como silhueta: roxo-escuro + contorno brilhante + olhos vermelhos opcionais
  let _cam = null;
  F.camada = (w = 1080, h = 1920) => {
    if (!_cam) { _cam = [document.createElement('canvas'), document.createElement('canvas')]; }
    for (const c of _cam) { if (c.width !== w) { c.width = w; c.height = h; } }
    return _cam;
  };
  F.silhueta = (ctx, fn, op = {}) => {
    const [a, b] = F.camada();
    const xa = a.getContext('2d'), xb = b.getContext('2d');
    xa.setTransform(1, 0, 0, 1, 0, 0); xa.clearRect(0, 0, a.width, a.height);
    xa.setTransform(ctx.getTransform());
    fn(xa);
    xa.setTransform(1, 0, 0, 1, 0, 0);
    xa.globalCompositeOperation = 'source-in';
    xa.fillStyle = op.cor || '#1B0B33'; xa.fillRect(0, 0, a.width, a.height);
    xa.globalCompositeOperation = 'source-over';
    // borda brilhante: versão desfocada e clara atrás
    xb.setTransform(1, 0, 0, 1, 0, 0); xb.clearRect(0, 0, b.width, b.height);
    xb.filter = 'blur(' + (op.brilho ?? 10) + 'px)'; xb.drawImage(a, 0, 0); xb.filter = 'none';
    xb.globalCompositeOperation = 'source-in'; xb.fillStyle = op.borda || '#9D4DFF'; xb.fillRect(0, 0, b.width, b.height);
    xb.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0);
    ctx.globalAlpha = op.alpha ?? 1;
    ctx.globalCompositeOperation = 'lighter'; ctx.drawImage(b, 0, 0); ctx.drawImage(b, 0, 0);
    ctx.globalCompositeOperation = 'source-over'; ctx.drawImage(a, 0, 0);
    ctx.restore();
  };
  // asa de morcego (sombra que abre asas). abre = 0..1
  F.asa = (ctx, x, y, lado, abre, tam = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(lado * tam, tam);
    ctx.rotate(-0.9 * (1 - abre));
    const s = 0.25 + 0.75 * abre;
    ctx.scale(s, s);
    const p = new Path2D();
    p.moveTo(0, 0);
    p.bezierCurveTo(120, -160, 300, -330, 520, -360);
    p.lineTo(500, -300);
    p.bezierCurveTo(520, -200, 540, -60, 560, 60);
    p.quadraticCurveTo(470, 0, 420, 60);
    p.quadraticCurveTo(340, -10, 280, 70);
    p.quadraticCurveTo(200, 10, 150, 80);
    p.quadraticCurveTo(80, 30, 0, 60);
    p.closePath();
    ctx.fillStyle = '#000'; ctx.fill(p);
    ctx.restore();
  };

  // ---------- pós de cinema ----------
  F.vinheta = (ctx, forca = 0.55, cor = '0,0,0') => {
    const g = ctx.createRadialGradient(540, 960, 500, 540, 960, 1250);
    g.addColorStop(0, `rgba(${cor},0)`); g.addColorStop(1, `rgba(${cor},${forca})`);
    ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, 1920);
  };
  F.grao = (ctx, q, forca = 0.06) => {
    ctx.save(); ctx.globalAlpha = forca; ctx.globalCompositeOperation = 'overlay';
    const r = E.ruido();
    ctx.translate(-(q * 37) % 256, -(q * 91) % 256);
    ctx.fillStyle = ctx.createPattern(r, 'repeat'); ctx.fillRect(0, 0, 1080 + 256, 1920 + 256);
    ctx.restore();
  };

  window.Efeitos = F;
})();
