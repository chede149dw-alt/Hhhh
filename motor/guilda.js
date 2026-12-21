// Salão da guilda (abertura): parede de tábuas, viga com placa e brasão próprio (chifres + estrela),
// quadro de missões com papéis (abas coloridas, selos de cera), quadro trancado com correntes e cadeado,
// velas, chão de tábuas em perspectiva e feixe de luz com poeira.
(function () {
  const E = window.Estilo, K = window.Pedra;
  const G = {};
  const rnd = K.rnd;

  G.parede = (ctx, x0, y0, x1, y1, op = {}) => {
    const w = op.tabua ?? 118;
    for (let i = 0, x = x0; x < x1; i++, x += w) {
      const c = E.mistura(op.cor ?? '#8a5a36', '#5a3820', rnd(i * 3.3) * 0.45);
      ctx.fillStyle = c; ctx.fillRect(x, y0, w, y1 - y0);
      ctx.save(); ctx.beginPath(); ctx.rect(x, y0, w, y1 - y0); ctx.clip();
      ctx.strokeStyle = 'rgba(60,30,14,0.35)'; ctx.lineWidth = 2.5;
      for (let k = 0; k < 4; k++) { const xx = x + 18 + k * 26 + rnd(i + k) * 8; ctx.beginPath(); ctx.moveTo(xx, y0); for (let y = y0; y < y1; y += 120) ctx.lineTo(xx + Math.sin(y * 0.01 + i + k) * 6, y); ctx.stroke(); }
      // nó da madeira
      const ny = y0 + rnd(i * 7) * (y1 - y0);
      ctx.beginPath(); ctx.ellipse(x + w * 0.5, ny, 12, 26, 0, 0, 7); ctx.stroke();
      ctx.fillStyle = 'rgba(255,220,170,0.08)'; ctx.fillRect(x + 6, y0, 10, y1 - y0);
      ctx.restore();
      ctx.fillStyle = '#2e1a0e'; ctx.fillRect(x - 3, y0, 6, y1 - y0);
    }
  };

  G.chao = (ctx, yH, yB, fx = 540) => {
    const proj = (u, v) => { const k = Math.pow(v, 1.6); return [fx + u * (0.4 + 2.8 * k), yH + (yB - yH) * k]; };
    ctx.save();
    for (let i = -10; i < 10; i++) {
      const a = proj(i * 150, 0), b = proj((i + 1) * 150, 0), c = proj((i + 1) * 150, 1), d = proj(i * 150, 1);
      ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]); ctx.lineTo(c[0], c[1]); ctx.lineTo(d[0], d[1]); ctx.closePath();
      const g = ctx.createLinearGradient(0, yH, 0, yB); g.addColorStop(0, E.mistura('#a0683e', '#6a4024', rnd(i) * 0.5)); g.addColorStop(1, E.mistura('#6a4024', '#3a2214', rnd(i) * 0.5));
      ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = '#2e1a0e'; ctx.lineWidth = 4; ctx.stroke();
      // emendas das tábuas
      for (let k = 1; k < 5; k++) { const v = (k + rnd(i * 5 + k) * 0.6) / 5.5, p = proj(i * 150, v), q = proj((i + 1) * 150, v); ctx.lineWidth = 2 + v * 4; ctx.beginPath(); ctx.moveTo(p[0], p[1]); ctx.lineTo(q[0], q[1]); ctx.stroke(); }
    }
    ctx.restore();
  };

  // brasão próprio: escudo com chifres curvos e estrela
  G.brasao = (ctx, x, y, s = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    const esc = new Path2D('M-70,-80 L70,-80 Q74,10 0,90 Q-74,10 -70,-80 Z');
    E.peca(ctx, esc, { cor: '#2a2030', linha: 6, corContorno: '#e0b44a', caixa: [-80, -90, 160, 190], textura: 0.1 });
    ctx.strokeStyle = '#e0b44a'; ctx.lineWidth = 12; ctx.lineCap = 'round';
    for (const sd of [-1, 1]) { ctx.beginPath(); ctx.moveTo(sd * 14, -10); ctx.bezierCurveTo(sd * 60, -20, sd * 64, -66, sd * 30, -60); ctx.stroke(); }
    window.Efeitos.estrela(ctx, 0, 26, 24, 1, 0);
    ctx.restore();
  };

  // papel de missão
  G.papel = (ctx, x, y, w, h, op = {}) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(op.giro ?? 0);
    const p = new Path2D(); p.moveTo(-w / 2, -h / 2); p.lineTo(w / 2, -h / 2); p.lineTo(w / 2, h / 2 - 22); p.lineTo(w / 2 - 22, h / 2); p.lineTo(-w / 2, h / 2); p.closePath();
    ctx.fillStyle = 'rgba(30,15,5,0.35)'; ctx.translate(5, 7); ctx.fill(p); ctx.translate(-5, -7);
    E.peca(ctx, p, { cor: op.cor ?? '#F3E6C8', linha: 2.5, caixa: [-w / 2, -h / 2, w, h], desloc: 6, sombraForca: 0.4, textura: 0.12 });
    if (op.aba) { ctx.fillStyle = op.aba; ctx.fillRect(-w / 2, -h / 2, w, 10); }
    ctx.fillStyle = 'rgba(90,60,40,0.5)';
    for (let k = 0; k < (op.linhas ?? 6); k++) ctx.fillRect(-w / 2 + 12, -h / 2 + 26 + k * (h / 9), w - 24 - (k % 3) * 12, 4);
    // dobra do canto
    ctx.fillStyle = '#d8c6a0'; ctx.beginPath(); ctx.moveTo(w / 2, h / 2 - 22); ctx.lineTo(w / 2 - 22, h / 2 - 22); ctx.lineTo(w / 2 - 22, h / 2); ctx.closePath(); ctx.fill();
    if (op.selo !== false) { ctx.fillStyle = op.selo ?? '#B3261E'; ctx.beginPath(); ctx.arc(w * 0.18, h * 0.3, w * 0.1, 0, 7); ctx.fill(); ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.beginPath(); ctx.arc(w * 0.16, h * 0.27, w * 0.04, 0, 7); ctx.fill(); }
    if (op.texto) { ctx.fillStyle = op.corTexto ?? '#3a2010'; ctx.font = `800 ${w * 0.22}px RC`; ctx.textAlign = 'center'; ctx.fillText(op.texto, 0, -h * 0.12); }
    ctx.restore();
  };

  // quadro de missões. op.arrancado = índice do papel que foi arrancado (sobra um rasgo), op.destaque = índice especial
  G.quadro = (ctx, x, y, op = {}) => {
    const W = 520, H = 760, cols = 4, rows = 3;
    ctx.save(); ctx.translate(x, y);
    const moldura = new Path2D(); moldura.rect(-W / 2 - 26, -H / 2 - 26, W + 52, H + 52);
    E.peca(ctx, moldura, { cor: '#5a3418', linha: 6, caixa: [-W / 2, -H / 2, W, H], textura: 0.15 });
    ctx.fillStyle = '#c9a774'; ctx.fillRect(-W / 2, -H / 2, W, H);
    ctx.fillStyle = 'rgba(80,50,20,0.25)'; for (let k = 0; k < 60; k++) ctx.fillRect(-W / 2 + rnd(k) * W, -H / 2 + rnd(k + 9) * H, 4, 4);
    const abas = ['#6BBF59', '#5AA0E0', '#A070D8', '#E0B040'];
    const pw = 108, ph = 210;
    for (let r = 0; r < rows; r++) for (let c = 0; c < cols; c++) {
      const i = r * cols + c;
      const px = -W / 2 + 70 + c * 126, py = -H / 2 + 128 + r * 248;
      if (i === op.arrancado) { // rasgo que sobrou
        ctx.fillStyle = '#efe0bf'; ctx.beginPath(); ctx.moveTo(px - pw / 2, py - ph / 2); ctx.lineTo(px + pw / 2, py - ph / 2);
        for (let k = 0; k <= 6; k++) ctx.lineTo(px + pw / 2 - (k * pw) / 6, py - ph / 2 + 24 + (k % 2 ? 10 : -4));
        ctx.closePath(); ctx.fill(); ctx.fillStyle = '#7a6a5a'; ctx.beginPath(); ctx.arc(px, py - ph / 2 + 8, 6, 0, 7); ctx.fill();
        continue;
      }
      const esp = i === op.destaque;
      G.papel(ctx, px, py, pw, ph, { aba: abas[(i + r) % 4], giro: (rnd(i) - 0.5) * 0.08, cor: esp ? '#F7E7B8' : undefined, texto: esp ? 'Lv ??' : null, selo: esp ? '#2a1a1a' : undefined, linhas: esp ? 3 : 6 });
      ctx.fillStyle = '#7a6a5a'; ctx.beginPath(); ctx.arc(px, py - ph / 2 + 8, 6, 0, 7); ctx.fill();
    }
    ctx.restore();
  };

  // quadro trancado: papéis com selo vermelho, correntes em X e cadeado
  G.quadroTrancado = (ctx, x, y) => {
    ctx.save(); ctx.translate(x, y);
    const m = new Path2D(); m.rect(-120, -370, 240, 740);
    E.peca(ctx, m, { cor: '#5a3418', linha: 6, caixa: [-120, -370, 240, 740], textura: 0.15 });
    ctx.fillStyle = '#3a2414'; ctx.fillRect(-100, -350, 200, 700);
    for (let k = 0; k < 3; k++) { G.papel(ctx, 0, -230 + k * 230, 150, 200, { selo: false, linhas: 0, cor: '#EFE6D6' }); ctx.fillStyle = '#B3261E'; ctx.beginPath(); ctx.arc(0, -230 + k * 230, 40, 0, 7); ctx.fill(); }
    K.corrente(ctx, -110, -350, 110, 350, 0, 30, { cor: '#9a9aa4', luzCor: '#ffffff' });
    K.corrente(ctx, 110, -350, -110, 350, 0, 30, { cor: '#9a9aa4', luzCor: '#ffffff' });
    const cad = new Path2D(); cad.roundRect(-36, -10, 72, 64, 10);
    ctx.strokeStyle = '#3a3030'; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(0, -10, 24, Math.PI, 0); ctx.stroke();
    E.peca(ctx, cad, { cor: '#D9A43A', linha: 4, caixa: [-40, -10, 80, 70] });
    ctx.fillStyle = '#3a2010'; ctx.beginPath(); ctx.arc(0, 18, 8, 0, 7); ctx.fill(); ctx.fillRect(-3, 18, 6, 18);
    ctx.restore();
  };

  G.vela = (ctx, x, y, t, s = 1) => {
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s);
    E.peca(ctx, new Path2D('M-14,0 L14,0 L14,-70 Q0,-76 -14,-70 Z'), { cor: '#F0E2C0', linha: 3, caixa: [-14, -76, 28, 76] });
    ctx.fillStyle = '#5a3418'; ctx.fillRect(-26, 0, 52, 10);
    const fl = Math.sin(t * 9 + x) * 3;
    const ch = new Path2D(); ch.moveTo(0, -112 + fl); ch.quadraticCurveTo(14, -84, 0, -74); ch.quadraticCurveTo(-14, -84, 0, -112 + fl);
    ctx.fillStyle = '#FFC24A'; ctx.fill(ch); ctx.fillStyle = '#FFF4C0'; ctx.beginPath(); ctx.ellipse(0, -84, 4, 7, 0, 0, 7); ctx.fill();
    E.brilho(ctx, 0, -88, 120, '#FFB040', 0.6);
    ctx.restore();
  };

  // feixe de luz diagonal com poeira
  G.feixe = (ctx, t, x, y, larg = 260, comp = 2200, ang = 0.42, a = 0.18) => {
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.globalCompositeOperation = 'lighter';
    const g = ctx.createLinearGradient(-larg / 2, 0, larg / 2, 0);
    g.addColorStop(0, 'rgba(255,210,140,0)'); g.addColorStop(0.5, `rgba(255,210,140,${a})`); g.addColorStop(1, 'rgba(255,210,140,0)');
    ctx.fillStyle = g; ctx.fillRect(-larg / 2, 0, larg, comp);
    ctx.fillStyle = 'rgba(255,230,180,0.7)';
    for (let k = 0; k < 40; k++) { const px = (rnd(k) - 0.5) * larg * 0.8, py = ((rnd(k + 3) * comp + t * 30 * (0.5 + rnd(k))) % comp); ctx.globalAlpha = 0.3 + 0.5 * Math.abs(Math.sin(t + k)); ctx.beginPath(); ctx.arc(px + Math.sin(t + k) * 10, py, 2 + rnd(k + 5) * 2.5, 0, 7); ctx.fill(); }
    ctx.restore();
  };

  // salão inteiro (mundo 1080x1920). op: arrancado, destaque, yChao
  G.salao = (ctx, t, op = {}) => {
    const yC = op.yChao ?? 1380;
    G.parede(ctx, -700, -800, 1800, yC + 4);
    // rodapé e viga
    ctx.fillStyle = '#3e2412'; ctx.fillRect(-700, yC - 40, 2500, 44);
    E.peca(ctx, new Path2D('M-700,150 L1800,150 L1800,230 L-700,230 Z'), { cor: '#6a3e1e', linha: 5, caixa: [-700, 150, 2500, 80], textura: 0.15 });
    for (const bx of [120, 960]) { ctx.fillStyle = '#4a4650'; ctx.fillRect(bx - 18, 140, 36, 100); ctx.fillStyle = '#8a8690'; ctx.beginPath(); ctx.arc(bx, 165, 6, 0, 7); ctx.arc(bx, 215, 6, 0, 7); ctx.fill(); }
    // placa
    E.peca(ctx, new Path2D('M190,160 L520,160 L520,222 L190,222 Z'), { cor: '#4a2a14', linha: 4, caixa: [190, 160, 330, 62], textura: 0.2 });
    ctx.fillStyle = '#e8c890'; ctx.font = '800 44px RC'; ctx.textAlign = 'center'; ctx.fillText('GUILDA', 355, 206);
    G.brasao(ctx, 680, 190, 1.0);
    G.quadro(ctx, 430, 720, op);
    G.quadroTrancado(ctx, 880, 720);
    for (const vx of [70, 1010]) { ctx.fillStyle = '#4a2a14'; ctx.fillRect(vx - 30, 640, 60, 14); G.vela(ctx, vx, 640, t, 1); }
    G.chao(ctx, yC, 2600, 540);
  };

  window.Guilda = G;
})();
