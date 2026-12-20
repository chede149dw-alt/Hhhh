// Telas de jogo do estilo: etiqueta "Lv", carta de level com barra, barra de vida com dano, carta de missão,
// selo de "missão completa" e a legenda de 2–4 palavras com a palavra-chave em amarelo.
(function () {
  const E = window.Estilo;
  const U = {};
  const AMARELO = '#F5B731';

  const caixaArred = (ctx, x, y, w, h, r) => {
    ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath();
  };
  U.caixaArred = caixaArred;

  // pílula escura sobre a cabeça: "Lv 1  NOME"
  U.etiqueta = (ctx, x, y, lv, nome = '', esc = 1, a = 1) => {
    ctx.save(); ctx.globalAlpha = a; ctx.translate(x, y); ctx.scale(esc, esc);
    ctx.font = '800 30px RC';
    const t1 = 'Lv ' + lv, w1 = ctx.measureText(t1).width, w2 = nome ? ctx.measureText(nome).width + 12 : 0;
    const w = w1 + w2 + 40;
    caixaArred(ctx, -w / 2, -24, w, 48, 24);
    ctx.fillStyle = 'rgba(18,12,24,0.85)'; ctx.fill();
    ctx.strokeStyle = 'rgba(255,255,255,0.22)'; ctx.lineWidth = 2; ctx.stroke();
    ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
    ctx.fillStyle = AMARELO; ctx.fillText(t1, -w / 2 + 20, 1);
    if (nome) { ctx.fillStyle = '#fff'; ctx.fillText(nome, -w / 2 + 20 + w1 + 12, 1); }
    ctx.restore();
  };

  // painel de jogo genérico (fundo azul-marinho, borda dourada) com entrada "pop" (passa do ponto e volta)
  U.painel = (ctx, t, x, y, w, h, desenho, op = {}) => {
    const e = E.estouro(E.clamp(t / (op.entrada ?? 0.28), 0, 1));
    const sai = op.saida != null ? 1 - E.saida(E.clamp((t - op.saida) / 0.2, 0, 1)) : 1;
    const s = e * sai;
    if (s <= 0.001) return;
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate((op.giro ?? 0) * (1 - e));
    ctx.shadowColor = 'rgba(0,0,0,0.6)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 16;
    caixaArred(ctx, -w / 2, -h / 2, w, h, 26);
    const g = ctx.createLinearGradient(0, -h / 2, 0, h / 2);
    g.addColorStop(0, op.cor1 || '#22304F'); g.addColorStop(1, op.cor2 || '#0E1528');
    ctx.fillStyle = g; ctx.fill();
    ctx.shadowColor = 'transparent';
    ctx.lineWidth = 7; ctx.strokeStyle = op.borda || '#C99A3B'; ctx.stroke();
    caixaArred(ctx, -w / 2 + 12, -h / 2 + 12, w - 24, h - 24, 18);
    ctx.lineWidth = 2.5; ctx.strokeStyle = 'rgba(255,255,255,0.18)'; ctx.stroke();
    desenho(ctx, w, h);
    // reflexo que passa (brilho de vidro)
    const f = E.clamp((t - 0.25) / 0.7, 0, 1);
    if (f > 0 && f < 1) {
      ctx.save(); caixaArred(ctx, -w / 2, -h / 2, w, h, 26); ctx.clip();
      ctx.globalCompositeOperation = 'lighter';
      const xx = -w + f * w * 2;
      const gg = ctx.createLinearGradient(xx - 120, 0, xx + 120, 0);
      gg.addColorStop(0, 'rgba(255,255,255,0)'); gg.addColorStop(0.5, 'rgba(255,255,255,0.25)'); gg.addColorStop(1, 'rgba(255,255,255,0)');
      ctx.fillStyle = gg; ctx.rotate(-0.3); ctx.fillRect(xx - 120, -h * 2, 240, h * 4);
      ctx.restore();
    }
    ctx.restore();
  };

  // carta de level: ícone de olho + "Lv 80" + barra que enche
  U.cartaLevel = (ctx, t, x, y, lv, op = {}) => {
    U.painel(ctx, t, x, y, 640, 300, (c, w, h) => {
      // ícone (olho de monstro)
      c.save(); c.translate(-w / 2 + 120, -22);
      c.fillStyle = '#2B1A10'; c.beginPath(); c.arc(0, 0, 70, 0, 7); c.fill();
      c.strokeStyle = '#C99A3B'; c.lineWidth = 6; c.stroke();
      const g = c.createRadialGradient(0, 0, 4, 0, 0, 50); g.addColorStop(0, '#FFE07A'); g.addColorStop(1, '#E2651B');
      c.fillStyle = g; c.beginPath(); c.ellipse(0, 0, 52, 34, 0, 0, 7); c.fill();
      c.fillStyle = '#1a0b05'; c.beginPath(); c.ellipse(0, 0, 9, 30, 0, 0, 7); c.fill();
      c.restore();
      c.font = '800 128px RC'; c.textAlign = 'left'; c.textBaseline = 'middle';
      c.lineWidth = 10; c.strokeStyle = '#0a0d18'; c.strokeText('Lv ' + lv, -w / 2 + 220, -22);
      c.fillStyle = op.corTexto || '#FFFFFF'; c.fillText('Lv ' + lv, -w / 2 + 220, -22);
      // barra
      const bx = -w / 2 + 40, by = 84, bw = w - 80, bh = 34;
      caixaArred(c, bx, by, bw, bh, 17); c.fillStyle = '#05070e'; c.fill(); c.strokeStyle = '#C99A3B'; c.lineWidth = 4; c.stroke();
      const cheio = E.saida(E.clamp((t - 0.25) / 0.8, 0, 1)) * (op.barra ?? 0.62);
      if (cheio > 0) {
        caixaArred(c, bx + 5, by + 5, (bw - 10) * cheio, bh - 10, 12);
        const gb = c.createLinearGradient(0, by, 0, by + bh); gb.addColorStop(0, '#FF8A52'); gb.addColorStop(1, '#C4321A');
        c.fillStyle = gb; c.fill();
      }
    }, op);
  };

  // barra de vida com número de dano saltando ("-9999")
  U.barraVida = (ctx, t, x, y, de, para, dano, op = {}) => {
    U.painel(ctx, t, x, y, 560, 110, (c, w, h) => {
      c.save(); c.translate(-w / 2 + 62, 0);
      c.fillStyle = '#2B1A10'; c.beginPath(); c.arc(0, 0, 34, 0, 7); c.fill(); c.strokeStyle = '#C99A3B'; c.lineWidth = 4; c.stroke();
      c.fillStyle = '#E2651B'; for (let i = 0; i < 8; i++) { const a = (i / 8) * Math.PI * 2; c.beginPath(); c.arc(Math.cos(a) * 20, Math.sin(a) * 20, 6, 0, 7); c.fill(); }
      c.restore();
      const bx = -w / 2 + 112, bw = w - 140, bh = 34;
      caixaArred(c, bx, -bh / 2, bw, bh, 17); c.fillStyle = '#05070e'; c.fill();
      const tq = op.tempoDano ?? 0.5;
      const v = t < tq ? de : E.lerp(de, para, E.saida((t - tq) / 0.35));
      const atraso = t < tq ? de : E.lerp(de, para, E.saida((t - tq - 0.3) / 0.5));
      caixaArred(c, bx + 4, -bh / 2 + 4, (bw - 8) * Math.max(0.001, atraso), bh - 8, 12); c.fillStyle = '#FFE3A1'; c.fill();
      caixaArred(c, bx + 4, -bh / 2 + 4, (bw - 8) * Math.max(0.001, v), bh - 8, 12);
      const gb = c.createLinearGradient(0, -bh / 2, 0, bh / 2); gb.addColorStop(0, '#FF5A4E'); gb.addColorStop(1, '#B01818');
      c.fillStyle = gb; c.fill();
    }, op);
    // número do dano pula pra fora da barra
    const td = t - (op.tempoDano ?? 0.5);
    if (td > 0 && td < 1.4) {
      const s = E.estouro(E.clamp(td / 0.22, 0, 1));
      ctx.save(); ctx.translate(x + 250, y - 40 - td * 60); ctx.scale(s, s); ctx.rotate(0.08);
      ctx.globalAlpha = 1 - E.clamp((td - 1.0) / 0.4, 0, 1);
      ctx.font = '800 96px RC'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.lineWidth = 12; ctx.strokeStyle = '#1a0606'; ctx.strokeText(dano, 0, 0);
      ctx.fillStyle = '#FF4436'; ctx.fillText(dano, 0, 0);
      ctx.restore();
    }
  };

  // carta de missão (papel pergaminho): título + nível; pode ser riscada e rasgar em tiras
  U.cartaMissao = (ctx, t, x, y, titulo, nivel, op = {}) => {
    const e = E.estouro(E.clamp(t / 0.3, 0, 1));
    if (e <= 0.001) return;
    ctx.save(); ctx.translate(x, y); ctx.scale(e, e); ctx.rotate(-0.04 + Math.sin(t * 1.5) * 0.01);
    const w = 600, h = 720;
    const papel = new Path2D();
    papel.moveTo(-w / 2, -h / 2);
    for (let i = 0; i <= 12; i++) papel.lineTo(-w / 2 + (w * i) / 12, -h / 2 + (i % 2 ? 8 : -4));
    for (let i = 0; i <= 14; i++) papel.lineTo(w / 2 + (i % 2 ? -8 : 4), -h / 2 + (h * i) / 14);
    for (let i = 12; i >= 0; i--) papel.lineTo(-w / 2 + (w * i) / 12, h / 2 + (i % 2 ? -10 : 4));
    for (let i = 14; i >= 0; i--) papel.lineTo(-w / 2 + (i % 2 ? 8 : -4), -h / 2 + (h * i) / 14);
    papel.closePath();
    ctx.shadowColor = 'rgba(0,0,0,0.55)'; ctx.shadowBlur = 40; ctx.shadowOffsetY = 18;
    ctx.fillStyle = '#E8D3A2'; ctx.fill(papel); ctx.shadowColor = 'transparent';
    E.peca(ctx, papel, { cor: '#E8D3A2', linha: 4, caixa: [-w / 2, -h / 2, w, h], desloc: 24, textura: 0.18, sombraDir: [-0.6, 1] });
    // manchas
    ctx.fillStyle = 'rgba(150,100,40,0.12)'; [[-150, 180, 90], [170, -200, 70], [120, 240, 60]].forEach(([a, b, r]) => { ctx.beginPath(); ctx.arc(a, b, r, 0, 7); ctx.fill(); });
    // prego
    ctx.fillStyle = '#7B4A2A'; ctx.beginPath(); ctx.arc(0, -h / 2 + 34, 16, 0, 7); ctx.fill(); ctx.strokeStyle = '#3d2210'; ctx.lineWidth = 4; ctx.stroke();
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillStyle = '#3B2614'; ctx.font = '800 150px RC'; ctx.fillText('Lv ' + nivel, 0, -170);
    ctx.fillStyle = op.corTitulo || '#2D4F8E'; ctx.font = '800 76px RC';
    titulo.split('\n').forEach((l, i) => ctx.fillText(l, 0, -10 + i * 82));
    ctx.strokeStyle = 'rgba(70,45,20,0.45)'; ctx.lineWidth = 8; ctx.lineCap = 'round';
    [170, 214, 258].forEach((yy, i) => { ctx.beginPath(); ctx.moveTo(-200, yy); ctx.lineTo(200 - i * 60, yy); ctx.stroke(); });
    // selo de cera
    ctx.fillStyle = '#B5281E'; ctx.beginPath(); ctx.arc(200, 280, 40, 0, 7); ctx.fill(); ctx.strokeStyle = '#6d120c'; ctx.stroke();
    // risco por cima (missão trocou/cancelada)
    if (op.risco != null && t > op.risco) {
      const f = E.saida(E.clamp((t - op.risco) / 0.25, 0, 1));
      ctx.strokeStyle = '#1B1020'; ctx.lineWidth = 18;
      ctx.beginPath(); ctx.moveTo(-230, -150); ctx.lineTo(-230 + 460 * f, -190 + 80 * f); ctx.stroke();
    }
    ctx.restore();
  };

  // selo grande "Missão completa"
  U.seloMissao = (ctx, t, x, y, texto = 'Missão\ncompleta', sub = '') => {
    U.painel(ctx, t, x, y, 720, sub ? 470 : 380, (c, w, h) => {
      c.textAlign = 'center'; c.textBaseline = 'middle';
      const linhas = texto.split('\n');
      linhas.forEach((l, i) => {
        c.font = '800 132px RC';
        const yy = -h / 2 + 110 + i * 130;
        c.lineWidth = 14; c.strokeStyle = '#0a0d18'; c.strokeText(l, 0, yy);
        const g = c.createLinearGradient(0, yy - 60, 0, yy + 60); g.addColorStop(0, '#FFF3B0'); g.addColorStop(1, '#F2B33A');
        c.fillStyle = g; c.fillText(l, 0, yy);
      });
      if (sub) { c.font = '800 70px RC'; c.fillStyle = '#fff'; c.fillText(sub, 0, h / 2 - 70); }
    }, { giro: -0.15 });
  };

  // legenda do ref: CAIXA ALTA, condensada e grossa, branca com contorno/sombra preta, 1 palavra em amarelo
  U.legenda = (ctx, texto, destaque = [], a = 1, y = 1000, esc = 1) => {
    if (!texto || a <= 0) return;
    ctx.save(); ctx.globalAlpha = a;
    const tam = 78 * esc;
    ctx.font = `800 ${tam}px RC`; ctx.textBaseline = 'middle';
    const pal = texto.toUpperCase().split(' ');
    const esp = tam * 0.26;
    const ws = pal.map((p) => ctx.measureText(p).width);
    let total = ws.reduce((s, w) => s + w, 0) + esp * (pal.length - 1);
    let x = 540 - total / 2;
    const dest = destaque.map((d) => d.toUpperCase());
    pal.forEach((p, i) => {
      const limpa = p.replace(/[.,!?"“”:;…]/g, '');
      ctx.lineJoin = 'round';
      ctx.shadowColor = 'rgba(0,0,0,0.85)'; ctx.shadowBlur = 16; ctx.shadowOffsetY = 6;
      ctx.lineWidth = tam * 0.16; ctx.strokeStyle = '#0b0710'; ctx.strokeText(p, x, y);
      ctx.shadowColor = 'transparent';
      ctx.fillStyle = dest.includes(limpa) ? AMARELO : '#FFFFFF';
      ctx.fillText(p, x, y);
      x += ws[i] + esp;
    });
    ctx.restore();
  };

  // quadro explicativo: moldura sobre fundo azul-petróleo quadriculado (insertos de ciência do ref)
  U.fundoInserto = (ctx, t) => {
    const g = ctx.createRadialGradient(540, 900, 100, 540, 960, 1300);
    g.addColorStop(0, '#16455A'); g.addColorStop(1, '#071C27');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 1080, 1920);
    ctx.strokeStyle = 'rgba(120,200,230,0.08)'; ctx.lineWidth = 2;
    for (let x = (t * 10) % 60; x < 1080; x += 60) { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, 1920); ctx.stroke(); }
    for (let y = 0; y < 1920; y += 60) { ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(1080, y); ctx.stroke(); }
  };

  window.UI = U;
})();
