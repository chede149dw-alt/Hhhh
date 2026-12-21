// Figurantes (aventureiros do salão), no mesmo modelo dos bonecos: cabeça redonda, ~4,5 cabeças de altura,
// tubo nos membros, contorno = cor escurecida, rosto mínimo (olhos brancos pequenos com pupila, sobrancelha, boca).
// Tipos: cavaleiro, mago, arqueira, monge, ladino. Vista de frente ou de costas.
// Coordenadas locais: pés em y=0, altura total ~1000 (cabeça centro y=-850, raio 112).
(function () {
  const E = window.Estilo;
  const N = {};
  const PELES = ['#E7B48C', '#C98E62', '#8E5A3B', '#F1C9A5'];
  const TIPOS = {
    cavaleiro: { roupa: '#9AA3B0', calca: '#6E7684', bota: '#4A505B', manto: null },
    mago: { roupa: '#5B3C96', calca: '#5B3C96', bota: '#3A2660', manto: '#5B3C96', chapeu: '#4E3385', faixa: '#E7C14A' },
    arqueira: { roupa: '#4F8A4A', calca: '#6B4E36', bota: '#4A3323', manto: '#3F7A3C' },
    monge: { roupa: '#E8DCC4', calca: '#E8DCC4', bota: '#9C8A6A', manto: '#E8DCC4' },
    ladino: { roupa: '#3B3F4A', calca: '#2C2F38', bota: '#4A3424', manto: null, escama: '#3E8F78' },
  };
  N.TIPOS = Object.keys(TIPOS);

  const pc = (ctx, path, cor, op = {}) => E.peca(ctx, path, { cor, linha: 5, caixa: [-200, -1000, 400, 1000], desloc: 18, sombraDir: op.sombraDir ?? [1, 0.4], borda: op.borda, bordaForca: op.bordaForca ?? 0.45, bordaDir: op.bordaDir, textura: 0.08, ...op });

  function rosto(ctx, f, op) {
    const ex = 34, ey = -842, olhar = op.olhar ?? 0;
    const exp = op.expr ?? 'neutro';
    ctx.lineCap = 'round';
    if (exp === 'ri') {
      ctx.strokeStyle = '#2a1a14'; ctx.lineWidth = 6;
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(s * ex, ey + 4, 11, Math.PI * 1.1, Math.PI * 1.9); ctx.stroke(); }
      const ab = 0.6 + 0.4 * Math.abs(Math.sin(f * 0.9));
      ctx.fillStyle = '#3a1410'; ctx.beginPath(); ctx.ellipse(0, -786, 30, 20 * ab, 0, 0, Math.PI); ctx.fill();
      ctx.fillStyle = '#fff'; ctx.fillRect(-22, -788, 44, 6);
    } else {
      for (const s of [-1, 1]) {
        ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(s * ex, ey, 12, 13, 0, 0, 7); ctx.fill();
        ctx.fillStyle = '#1e1410'; ctx.beginPath(); ctx.arc(s * ex + olhar * 5, ey + 1, 6.5, 0, 7); ctx.fill();
        ctx.strokeStyle = '#2a1a14'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.ellipse(s * ex, ey, 12, 13, 0, 0, 7); ctx.stroke();
      }
      ctx.strokeStyle = '#2a1a14'; ctx.lineWidth = 5;
      if (exp === 'surpreso') { ctx.fillStyle = '#3a1410'; ctx.beginPath(); ctx.ellipse(0, -782, 11, 15, 0, 0, 7); ctx.fill(); }
      else if (exp === 'debocha') { ctx.beginPath(); ctx.moveTo(-22, -786); ctx.quadraticCurveTo(4, -776, 26, -796); ctx.stroke(); }
      else { ctx.beginPath(); ctx.moveTo(-18, -784); ctx.lineTo(18, -784); ctx.stroke(); }
    }
    // sobrancelhas
    const sb = { neutro: 0, ri: -6, surpreso: -12, debocha: 4, bravo: 10 }[exp] ?? 0;
    ctx.strokeStyle = op.corSobr ?? '#3a2418'; ctx.lineWidth = 8;
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(s * (ex - 16), ey - 26 + (exp === 'debocha' && s > 0 ? -8 : sb * 0.6)); ctx.lineTo(s * (ex + 16), ey - 30 - sb * 0.4); ctx.stroke(); }
    // nariz "c"
    ctx.lineWidth = 3.5; ctx.beginPath(); ctx.arc(4, -812, 9, -Math.PI * 0.4, Math.PI * 0.5); ctx.stroke();
  }

  N.desenhar = (ctx, op) => {
    const T = TIPOS[op.tipo ?? 'cavaleiro'];
    const pele = op.pele ?? PELES[(op.sem ?? 0) % PELES.length];
    const costas = !!op.costas, f = op.quadro ?? 0;
    const b = { borda: op.borda, bordaDir: op.bordaDir, bordaForca: op.bordaForca };
    ctx.save(); ctx.translate(op.x ?? 0, op.y ?? 0); ctx.scale((op.escala ?? 1) * (op.espelho ? -1 : 1), op.escala ?? 1);
    ctx.translate(0, -(op.pulo ?? 0));
    // sombra no chão
    ctx.fillStyle = 'rgba(0,0,0,0.28)'; ctx.beginPath(); ctx.ellipse(0, 4, 150, 26, 0, 0, 7); ctx.fill();
    const respira = Math.sin(f * 0.12 + (op.sem ?? 0)) * 4;
    // pernas e botas
    for (const s of [-1, 1]) {
      E.tubo(ctx, [[s * 48, -440], [s * 52, -60]], [86], T.calca, { linha: 5 });
      pc(ctx, new Path2D(`M${s * 52 - 50},-80 Q${s * 52 - 52},0 ${s * 52},0 L${s * 52 + 58 * (costas ? 1 : 1)},0 Q${s * 52 + 64},-40 ${s * 52 + 46},-90 Z`), T.bota, b);
    }
    // manto longo (mago/monge/arqueira) atrás do corpo
    if (T.manto) {
      const comp = op.tipo === 'arqueira' ? -200 : -30;
      pc(ctx, new Path2D(`M-150,-700 Q-200,-300 -190,${comp} Q0,${comp + 30} 190,${comp} Q200,-300 150,-700 Z`), op.tipo === 'arqueira' ? '#3A6B37' : T.manto, b);
    }
    // braços (atrás do tronco na vista de costas, na frente na de frente)
    const braco = (s) => {
      const ab = op.bracos?.[s > 0 ? 1 : 0] ?? 0; // ângulo a partir de "pendurado" (positivo = abre pra fora/levanta)
      const ox = s * 150, oy = -690 + respira, a1 = 0.12 + ab, a2 = 0.08 + ab * (op.dobra ?? 0.85);
      const cx = ox + s * Math.sin(a1) * 140, cy = oy + Math.cos(a1) * 140;
      const mx = cx + s * Math.sin(a2) * 130, my = cy + Math.cos(a2) * 130;
      const cor = op.tipo === 'cavaleiro' ? '#8A93A1' : T.roupa;
      E.tubo(ctx, [[ox, oy], [cx, cy], [mx, my]], [74, 66], cor, { linha: 5 });
      const mao = new Path2D(); mao.arc(mx + s * Math.sin(a2) * 18, my + Math.cos(a2) * 18, 30, 0, 7);
      pc(ctx, mao, op.tipo === 'cavaleiro' ? '#B8C0CC' : pele, b);
    };
    if (costas) { braco(-1); braco(1); }
    // tronco
    const tronco = new Path2D(`M-150,${-720 + respira} Q-170,-560 -140,-400 Q0,-380 140,-400 Q170,-560 150,${-720 + respira} Q0,${-750 + respira} -150,${-720 + respira} Z`);
    pc(ctx, tronco, T.roupa, b);
    ctx.save(); ctx.clip(tronco);
    if (op.tipo === 'cavaleiro') {
      ctx.strokeStyle = E.contorno('#9AA3B0'); ctx.lineWidth = 6;
      for (const y of [-640, -560, -480]) { ctx.beginPath(); ctx.moveTo(-160, y); ctx.quadraticCurveTo(0, y + 26, 160, y); ctx.stroke(); }
      ctx.fillStyle = 'rgba(255,255,255,0.25)'; ctx.fillRect(-60, -720, 26, 320);
    } else if (op.tipo === 'ladino' && !costas) {
      ctx.fillStyle = T.escama; ctx.strokeStyle = '#1f5546'; ctx.lineWidth = 3;
      for (let yy = -700; yy < -400; yy += 30) for (let xx = -150; xx < 150; xx += 34) { ctx.beginPath(); ctx.arc(xx + ((yy / 30) % 2 ? 17 : 0), yy, 17, 0, Math.PI); ctx.fill(); ctx.stroke(); }
    } else if (op.tipo === 'monge') {
      ctx.strokeStyle = '#8a6a3a'; ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(-150, -470); ctx.lineTo(150, -470); ctx.stroke();
      if (!costas) { ctx.fillStyle = '#7a4a28'; for (let k = 0; k < 9; k++) { const a = Math.PI * (0.15 + k * 0.088); ctx.beginPath(); ctx.arc(Math.cos(a) * 110, -720 + Math.sin(a) * 150, 11, 0, 7); ctx.fill(); } }
    } else if (op.tipo === 'arqueira' && costas) {
      ctx.strokeStyle = '#6a4424'; ctx.lineWidth = 12; ctx.beginPath(); ctx.arc(-170, -560, 220, -0.9, 0.9); ctx.stroke();
    }
    ctx.restore();
    // ombreiras do cavaleiro
    if (op.tipo === 'cavaleiro') for (const s of [-1, 1]) pc(ctx, new Path2D(`M${s * 100},-735 Q${s * 230},-760 ${s * 215},-630 Q${s * 160},-650 ${s * 100},-640 Z`), '#B0B8C4', b);
    if (!costas) { braco(-1); braco(1); }
    // cabeça
    const cab = new Path2D(); cab.arc(0, -850 + respira, 112, 0, 7);
    ctx.save(); ctx.translate(0, respira);
    const capuz = op.tipo === 'arqueira' || op.tipo === 'ladino';
    if (op.tipo === 'cavaleiro') {
      pc(ctx, E.elipse(0, -860, 122, 128), '#A9B1BD', b);
      ctx.save(); ctx.translate(0, -respira);
      if (!costas) { ctx.fillStyle = '#1c2028'; ctx.fillRect(-80, -870, 160, 22); ctx.fillRect(-12, -870, 24, 90); }
      ctx.restore();
      pc(ctx, new Path2D('M-20,-990 Q0,-1060 20,-990 Z'), '#C94A3A', b);
    } else {
      if (capuz) pc(ctx, new Path2D('M-150,-760 Q-170,-1000 0,-1010 Q170,-1000 150,-760 Q0,-720 -150,-760 Z'), op.tipo === 'arqueira' ? '#3F7A3C' : '#2E323C', b);
      if (!costas) {
        pc(ctx, new Path2D(cab, new DOMMatrix([1, 0, 0, 1, 0, 0])), pele, b);
        rosto(ctx, f, op);
        if (op.tipo === 'monge') pc(ctx, new Path2D('M-80,-800 Q-90,-680 0,-650 Q90,-680 80,-800 Q40,-770 0,-776 Q-40,-770 -80,-800 Z'), '#EFEFEF', b);
        if (capuz) { ctx.save(); ctx.strokeStyle = E.contorno('#3F7A3C'); ctx.lineWidth = 8; ctx.beginPath(); ctx.arc(0, -850, 118, Math.PI * 1.05, Math.PI * 1.95); ctx.stroke(); ctx.restore(); }
        else if (op.tipo !== 'monge') { // cabelo curto
          pc(ctx, new Path2D('M-112,-860 Q-120,-975 0,-972 Q120,-975 112,-860 Q60,-930 0,-918 Q-60,-930 -112,-860 Z'), op.cabelo ?? '#3a2418', b);
        }
      } else {
        pc(ctx, cab, op.tipo === 'monge' ? pele : (capuz ? (op.tipo === 'arqueira' ? '#3F7A3C' : '#2E323C') : op.cabelo ?? '#3a2418'), b);
      }
      if (op.tipo === 'mago') {
        pc(ctx, new Path2D('M-170,-905 Q0,-950 170,-905 Q120,-880 0,-882 Q-120,-880 -170,-905 Z'), T.chapeu, b);
        pc(ctx, new Path2D('M-95,-915 Q-40,-1120 40,-1230 Q60,-1180 90,-1170 Q60,-1100 95,-915 Z'), T.chapeu, b);
        ctx.fillStyle = T.faixa; ctx.fillRect(-92, -950, 184, 20);
      }
    }
    ctx.restore();
    // cajado do mago com chama azul
    if (op.tipo === 'mago') {
      const sx = 200, sy = -400;
      E.tubo(ctx, [[sx, -60], [sx + 10, -1050]], [22], '#7A4E2A', { linha: 4 });
      const ch = new Path2D(); const fl = Math.sin(f * 0.6) * 8;
      ch.moveTo(sx + 10, -1170 + fl); ch.quadraticCurveTo(sx + 60, -1090, sx + 10, -1050); ch.quadraticCurveTo(sx - 40, -1090, sx + 10, -1170 + fl);
      ctx.fillStyle = '#5AB8FF'; ctx.fill(ch); E.brilho(ctx, sx + 10, -1100, 160, '#5AB8FF', 0.7);
      void sy;
    }
    ctx.restore();
  };

  window.Figurantes = N;
})();
